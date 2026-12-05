# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Stable Diffusion 1.5, an open text-to-image model (CreativeML OpenRAIL-M), written out so that nothing beyond
PyTorch is needed, and made fast enough for a laptop's processor with LCM-LoRA (openrail++), which lets it make a
picture in 4 steps instead of 25 to 50. TAESD (MIT), a small decoder, shows the picture after every step. The course
does not ship them (2.3 GB): everything_ai.hub downloads their files once, at a fixed commit (FILES).

A picture is made in three parts, as in the model's own code:

- the text encoder, CLIP's (everything_ai.clip_tokenizer cuts the prompt), turns the prompt into 77 vectors of 768
  numbers;
- the denoiser, a U-Net, starts from random numbers drawn with the seed, a latent of 4 by 64 by 64 numbers for a
  picture of 512 by 512 pixels, and removes noise in steps, each time reading the 77 vectors through cross-attention;
  with classifier-free guidance it also predicts the noise for the negative prompt, and moves away from that;
- the decoder of the autoencoder turns the latent into the picture.

The names of the modules are those of the files (Hugging Face's diffusers), so that the files load without renaming
and LCM-LoRA's names find their layer. Import this module only where the model is needed: it imports PyTorch."""
import math
import time

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

from everything_ai import hub
from everything_ai.clip_tokenizer import tokenizer
from everything_ai.imagegen import ADAPTER_FILES, FILES, LCM, SD, TAESD  # noqa: F401  (the files, kept without PyTorch)
from everything_ai.models import read_safetensors

SCALE = 0.18215    # the latents of the autoencoder, times this, are what the U-Net was trained on
STEPS = 4          # steps of LCM-LoRA
GUIDANCE = 2.0     # how far classifier-free guidance moves away from the negative prompt; 1 turns it off
SIZE = 512         # pixels on each side: Stable Diffusion 1.5 was trained on 512 by 512


# --- the text encoder: CLIP ViT-L/14's, 12 layers ---------------------------------------------------------------------

class CLIPAttention(nn.Module):
    def __init__(self, d: int = 768, heads: int = 12):
        super().__init__()
        self.heads = heads
        self.q_proj, self.k_proj, self.v_proj, self.out_proj = (nn.Linear(d, d) for _ in range(4))

    def forward(self, x):
        b, n, d = x.shape
        q, k, v = (p(x).view(b, n, self.heads, -1).transpose(1, 2) for p in (self.q_proj, self.k_proj, self.v_proj))
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)   # each token sees only the tokens before it
        return self.out_proj(y.transpose(1, 2).reshape(b, n, d))


class CLIPMLP(nn.Module):
    def __init__(self, d: int = 768, hidden: int = 3072):
        super().__init__()
        self.fc1, self.fc2 = nn.Linear(d, hidden), nn.Linear(hidden, d)

    def forward(self, x):
        h = self.fc1(x)
        return self.fc2(h * torch.sigmoid(1.702 * h))   # quick GELU, as CLIP was trained


class CLIPLayer(nn.Module):
    def __init__(self, d: int = 768):
        super().__init__()
        self.layer_norm1, self.layer_norm2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.self_attn, self.mlp = CLIPAttention(d), CLIPMLP(d)

    def forward(self, x):
        x = x + self.self_attn(self.layer_norm1(x))
        return x + self.mlp(self.layer_norm2(x))


class CLIPEmbeddings(nn.Module):
    def __init__(self, vocab: int = 49408, context: int = 77, d: int = 768):
        super().__init__()
        self.token_embedding, self.position_embedding = nn.Embedding(vocab, d), nn.Embedding(context, d)


class CLIPEncoder(nn.Module):
    def __init__(self, layers: int = 12):
        super().__init__()
        self.layers = nn.ModuleList(CLIPLayer() for _ in range(layers))


class CLIPTextModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.embeddings, self.encoder, self.final_layer_norm = CLIPEmbeddings(), CLIPEncoder(), nn.LayerNorm(768)


class TextEncoder(nn.Module):
    """CLIP's text encoder: 77 token numbers in, 77 vectors of 768 numbers out, one per token."""

    def __init__(self):
        super().__init__()
        self.text_model = CLIPTextModel()

    def forward(self, ids):
        m = self.text_model
        x = m.embeddings.token_embedding(ids) + m.embeddings.position_embedding.weight[:ids.shape[1]]
        for layer in m.encoder.layers:
            x = layer(x)
        return m.final_layer_norm(x)


# --- the U-Net: 860 million parameters --------------------------------------------------------------------------------

def group_norm(channels: int, eps: float = 1e-5) -> nn.GroupNorm:
    return nn.GroupNorm(32, channels, eps=eps)


class ResnetBlock2D(nn.Module):
    """Two convolutions with a shortcut; the time of the step is added in between (not in the decoder)."""

    def __init__(self, n_in: int, n_out: int, time: int | None = 1280):
        super().__init__()
        self.norm1, self.conv1 = group_norm(n_in), nn.Conv2d(n_in, n_out, 3, padding=1)
        self.time_emb_proj = nn.Linear(time, n_out) if time else None
        self.norm2, self.conv2 = group_norm(n_out), nn.Conv2d(n_out, n_out, 3, padding=1)
        self.conv_shortcut = nn.Conv2d(n_in, n_out, 1) if n_in != n_out else None

    def forward(self, x, t=None):
        h = self.conv1(F.silu(self.norm1(x)))
        if self.time_emb_proj is not None:
            h = h + self.time_emb_proj(F.silu(t))[:, :, None, None]
        h = self.conv2(F.silu(self.norm2(h)))
        return (x if self.conv_shortcut is None else self.conv_shortcut(x)) + h


class Attention(nn.Module):
    """Attention over the positions of the latent: on themselves (self) or on the 77 vectors of the prompt (cross)."""

    def __init__(self, d: int, heads: int, context: int | None = None, bias: bool = False):
        super().__init__()
        self.heads = heads
        self.to_q = nn.Linear(d, d, bias=bias)
        self.to_k, self.to_v = nn.Linear(context or d, d, bias=bias), nn.Linear(context or d, d, bias=bias)
        self.to_out = nn.ModuleList([nn.Linear(d, d)])

    def forward(self, x, context=None):
        b, n, d = x.shape
        c = x if context is None else context
        q = self.to_q(x).view(b, n, self.heads, -1).transpose(1, 2)
        k, v = (p(c).view(b, c.shape[1], self.heads, -1).transpose(1, 2) for p in (self.to_k, self.to_v))
        y = F.scaled_dot_product_attention(q, k, v)
        return self.to_out[0](y.transpose(1, 2).reshape(b, n, d))


class GEGLU(nn.Module):
    def __init__(self, d: int, hidden: int):
        super().__init__()
        self.proj = nn.Linear(d, 2 * hidden)

    def forward(self, x):
        h, gate = self.proj(x).chunk(2, dim=-1)
        return h * F.gelu(gate)


class FeedForward(nn.Module):
    def __init__(self, d: int):
        super().__init__()
        self.net = nn.ModuleList([GEGLU(d, 4 * d), nn.Dropout(0.0), nn.Linear(4 * d, d)])

    def forward(self, x):
        return self.net[2](self.net[0](x))


class BasicTransformerBlock(nn.Module):
    def __init__(self, d: int, heads: int, context: int = 768):
        super().__init__()
        self.norm1, self.attn1 = nn.LayerNorm(d), Attention(d, heads)
        self.norm2, self.attn2 = nn.LayerNorm(d), Attention(d, heads, context)
        self.norm3, self.ff = nn.LayerNorm(d), FeedForward(d)

    def forward(self, x, context):
        x = x + self.attn1(self.norm1(x))
        x = x + self.attn2(self.norm2(x), context)
        return x + self.ff(self.norm3(x))


class Transformer2DModel(nn.Module):
    """The latent as a row of positions, through one transformer block, and back."""

    def __init__(self, channels: int, heads: int = 8):
        super().__init__()
        self.norm = group_norm(channels, eps=1e-6)
        self.proj_in, self.proj_out = nn.Conv2d(channels, channels, 1), nn.Conv2d(channels, channels, 1)
        self.transformer_blocks = nn.ModuleList([BasicTransformerBlock(channels, heads)])

    def forward(self, x, context):
        b, c, h, w = x.shape
        y = self.proj_in(self.norm(x)).flatten(2).transpose(1, 2)
        y = self.transformer_blocks[0](y, context)
        return x + self.proj_out(y.transpose(1, 2).reshape(b, c, h, w))


class Downsample2D(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.conv = nn.Conv2d(channels, channels, 3, stride=2, padding=1)

    def forward(self, x):
        return self.conv(x)


class Upsample2D(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.conv = nn.Conv2d(channels, channels, 3, padding=1)

    def forward(self, x):
        return self.conv(F.interpolate(x, scale_factor=2.0, mode="nearest"))


class Block(nn.Module):
    """A level of the U-Net: resnets, each with a transformer behind it where there is attention, and a sampler."""

    def __init__(self, ins: list[int], n_out: int, attention: bool, sampler=None, time: int | None = 1280):
        super().__init__()
        self.resnets = nn.ModuleList(ResnetBlock2D(n, n_out, time) for n in ins)
        if attention:
            self.attentions = nn.ModuleList(Transformer2DModel(n_out) for _ in ins)
        if sampler is not None:
            name = "downsamplers" if sampler is Downsample2D else "upsamplers"
            setattr(self, name, nn.ModuleList([sampler(n_out)]))


class TimestepEmbedding(nn.Module):
    def __init__(self, n_in: int = 320, d: int = 1280):
        super().__init__()
        self.linear_1, self.linear_2 = nn.Linear(n_in, d), nn.Linear(d, d)

    def forward(self, x):
        return self.linear_2(F.silu(self.linear_1(x)))


def timestep_features(t, n: int = 320):
    """The step number as n numbers: cosines and sines at frequencies from 1 down to 1/10,000."""
    freqs = torch.exp(-math.log(10000) * torch.arange(n // 2, dtype=torch.float32) / (n // 2))
    angles = t.float()[:, None] * freqs[None]
    return torch.cat([torch.cos(angles), torch.sin(angles)], dim=-1)


class UNet(nn.Module):
    """The denoiser: a latent with noise, the step and the 77 vectors of the prompt in; the noise it sees out."""

    def __init__(self):
        super().__init__()
        ch = [320, 640, 1280, 1280]
        self.conv_in = nn.Conv2d(4, 320, 3, padding=1)
        self.time_embedding = TimestepEmbedding()
        self.down_blocks = nn.ModuleList([
            Block([320, 320], 320, True, Downsample2D), Block([320, 640], 640, True, Downsample2D),
            Block([640, 1280], 1280, True, Downsample2D), Block([1280, 1280], 1280, False)])
        self.mid_block = nn.Module()
        self.mid_block.resnets = nn.ModuleList([ResnetBlock2D(1280, 1280), ResnetBlock2D(1280, 1280)])
        self.mid_block.attentions = nn.ModuleList([Transformer2DModel(1280)])
        # every resnet of the way up also gets the output of a level on the way down, beside it
        self.up_blocks = nn.ModuleList([
            Block([2560, 2560, 2560], 1280, False, Upsample2D), Block([2560, 2560, 1920], 1280, True, Upsample2D),
            Block([1920, 1280, 960], 640, True, Upsample2D), Block([960, 640, 640], 320, True)])
        self.conv_norm_out, self.conv_out = group_norm(320), nn.Conv2d(320, 4, 3, padding=1)
        assert ch == [b.resnets[-1].conv1.out_channels for b in self.down_blocks]

    def forward(self, x, t, context, features=None):
        """`features`, four maps of a T2I-Adapter (or None), are added to the way down, one at the end of each level
        before it is kept beside the way up and made smaller, as in diffusers. `features` may also be a function
        `features(level, x)` that gives the steered x of a level, for a lesson that lets the learner's code add them."""
        temb = self.time_embedding(timestep_features(t.expand(x.shape[0])))
        x = self.conv_in(x)
        skips = [x]
        for level, block in enumerate(self.down_blocks):
            for i, resnet in enumerate(block.resnets):
                x = resnet(x, temb)
                if hasattr(block, "attentions"):
                    x = block.attentions[i](x, context)
                if features is not None and i == len(block.resnets) - 1:
                    x = features(level, x) if callable(features) else x + features[level]
                skips.append(x)
            if hasattr(block, "downsamplers"):
                x = block.downsamplers[0](x)
                skips.append(x)
        m = self.mid_block
        x = m.resnets[1](m.attentions[0](m.resnets[0](x, temb), context), temb)
        for block in self.up_blocks:
            for i, resnet in enumerate(block.resnets):
                x = resnet(torch.cat([x, skips.pop()], dim=1), temb)
                if hasattr(block, "attentions"):
                    x = block.attentions[i](x, context)
            if hasattr(block, "upsamplers"):
                x = block.upsamplers[0](x)
        return self.conv_out(F.silu(self.conv_norm_out(x)))


# --- the T2I-Adapter: a sketch steers the layout ----------------------------------------------------------------------
# A small network of its own (77 million parameters, TencentARC's T2I-Adapter for sketches) turns a sketch, white lines
# on a dark picture, into four maps with the shapes of the four levels of the U-Net's way down. It runs once per picture;
# the U-Net adds the maps to its way down at every step (UNet.forward's features).

class AdapterResnetBlock(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.block1 = nn.Conv2d(channels, channels, 3, padding=1)
        self.block2 = nn.Conv2d(channels, channels, 1)

    def forward(self, x):
        return x + self.block2(F.relu(self.block1(x)))


class AdapterBlock(nn.Module):
    """A level of the adapter: half the size (but not the first), more channels where needed, and two resnets."""

    def __init__(self, n_in: int, n_out: int, down: bool):
        super().__init__()
        self.down = down
        if n_in != n_out:
            self.in_conv = nn.Conv2d(n_in, n_out, 1)
        self.resnets = nn.Sequential(AdapterResnetBlock(n_out), AdapterResnetBlock(n_out))

    def forward(self, x):
        if self.down:
            x = F.avg_pool2d(x, 2, ceil_mode=True)
        if hasattr(self, "in_conv"):
            x = self.in_conv(x)
        return self.resnets(x)


class FullAdapter(nn.Module):
    """A sketch of 1 by height by width numbers in; four maps out, of 320, 640, 1280 and 1280 channels at an eighth,
    a sixteenth, a 32nd and a 64th of its size. First every square of 8 by 8 pixels becomes 64 channels of one place
    (pixel unshuffle), as many places as the latent has."""

    def __init__(self, channels=(320, 640, 1280, 1280)):
        super().__init__()
        self.conv_in = nn.Conv2d(64, channels[0], 3, padding=1)
        self.body = nn.ModuleList([AdapterBlock(channels[0], channels[0], False)] + [
            AdapterBlock(channels[i - 1], channels[i], True) for i in range(1, len(channels))])

    def forward(self, sketch):
        x = self.conv_in(F.pixel_unshuffle(sketch, 8))
        maps = []
        for block in self.body:
            x = block(x)
            maps.append(x)
        return maps


class T2IAdapter(nn.Module):
    def __init__(self):
        super().__init__()
        self.adapter = FullAdapter()

    def forward(self, sketch):
        return self.adapter(sketch)


def read_bin(path) -> dict:
    """The tensors of a PyTorch .bin file. weights_only=True reads tensors and nothing else: a pickle file can hold
    code, and this way none of it runs."""
    return torch.load(path, map_location="cpu", weights_only=True)


# --- the decoder of the autoencoder, and TAESD -----------------------------------------------------------------------

class VAEAttention(nn.Module):
    """One head of attention over all positions of the latent, in the middle of the decoder."""

    def __init__(self, channels: int = 512):
        super().__init__()
        self.group_norm = group_norm(channels, eps=1e-6)
        self.to_q, self.to_k, self.to_v = (nn.Linear(channels, channels) for _ in range(3))
        self.to_out = nn.ModuleList([nn.Linear(channels, channels)])

    def forward(self, x):
        b, c, h, w = x.shape
        y = self.group_norm(x).flatten(2).transpose(1, 2)
        y = F.scaled_dot_product_attention(self.to_q(y)[:, None], self.to_k(y)[:, None], self.to_v(y)[:, None])[:, 0]
        return x + self.to_out[0](y).transpose(1, 2).reshape(b, c, h, w)


class Decoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv_in = nn.Conv2d(4, 512, 3, padding=1)
        self.mid_block = nn.Module()
        self.mid_block.resnets = nn.ModuleList([ResnetBlock2D(512, 512, None), ResnetBlock2D(512, 512, None)])
        self.mid_block.attentions = nn.ModuleList([VAEAttention(512)])
        self.up_blocks = nn.ModuleList([
            Block([512, 512, 512], 512, False, Upsample2D, None), Block([512, 512, 512], 512, False, Upsample2D, None),
            Block([512, 256, 256], 256, False, Upsample2D, None), Block([256, 128, 128], 128, False, None, None)])
        self.conv_norm_out, self.conv_out = group_norm(128, eps=1e-6), nn.Conv2d(128, 3, 3, padding=1)

    def forward(self, z):
        x = self.conv_in(z)
        m = self.mid_block
        x = m.resnets[1](m.attentions[0](m.resnets[0](x)))
        for block in self.up_blocks:
            for resnet in block.resnets:
                x = resnet(x)
            if hasattr(block, "upsamplers"):
                x = block.upsamplers[0](x)
        return self.conv_out(F.silu(self.conv_norm_out(x)))


class VAEDecoder(nn.Module):
    """The decoder of Stable Diffusion's autoencoder: a latent of 4 by 64 by 64 in, a picture of 512 by 512 out."""

    def __init__(self):
        super().__init__()
        self.post_quant_conv = nn.Conv2d(4, 4, 1)
        self.decoder = Decoder()

    def forward(self, latent):
        return self.decoder(self.post_quant_conv(latent / SCALE))


class TinyBlock(nn.Module):
    def __init__(self, n: int = 64):
        super().__init__()
        self.conv = nn.Sequential(nn.Conv2d(n, n, 3, padding=1), nn.ReLU(), nn.Conv2d(n, n, 3, padding=1), nn.ReLU(),
                                  nn.Conv2d(n, n, 3, padding=1))

    def forward(self, x):
        return F.relu(self.conv(x) + x)


class Clamp(nn.Module):
    def forward(self, x):
        return torch.tanh(x / 3) * 3


def tiny_decoder() -> nn.Sequential:
    """TAESD's decoder (Ollin Boer Bohan): the same latent in, a rough picture out, in a fraction of the time."""
    def up():
        return [nn.Upsample(scale_factor=2), nn.Conv2d(64, 64, 3, padding=1, bias=False)]
    return nn.Sequential(Clamp(), nn.Conv2d(4, 64, 3, padding=1), nn.ReLU(), TinyBlock(), TinyBlock(), TinyBlock(),
                         *up(), TinyBlock(), TinyBlock(), TinyBlock(), *up(), TinyBlock(), TinyBlock(), TinyBlock(),
                         *up(), TinyBlock(), nn.Conv2d(64, 3, 3, padding=1))


# --- LCM-LoRA and the steps of LCM ------------------------------------------------------------------------------------

def merge_lora(unet: UNet, lora: dict, strength: float = 1.0) -> int:
    """Add LCM-LoRA's low-rank changes to the U-Net's weights: W + up @ down * alpha / rank. Its names are the
    module's names with "_" for "." and "lora_unet_" in front. It gives how many layers changed."""
    modules = {"lora_unet_" + name.replace(".", "_"): m for name, m in unet.named_modules()}
    changed = 0
    for key in [k for k in lora if k.endswith(".lora_down.weight")]:
        base = key[:-len(".lora_down.weight")]
        down, up = lora[key].float(), lora[base + ".lora_up.weight"].float()
        rank = down.shape[0]
        alpha = float(lora[base + ".alpha"]) if base + ".alpha" in lora else rank
        weight = modules[base].weight
        delta = (up.flatten(1) @ down.flatten(1)).reshape(weight.shape) * (alpha / rank) * strength
        with torch.no_grad():
            weight += delta.to(weight.dtype)
        changed += 1
    return changed


def alphas_cumprod(train_steps: int = 1000) -> torch.Tensor:
    """How much of the picture is left at each of the 1,000 steps of training ("scaled linear", as SD 1.5)."""
    betas = torch.linspace(0.00085 ** 0.5, 0.012 ** 0.5, train_steps, dtype=torch.float64) ** 2
    return torch.cumprod(1 - betas, dim=0)


def lcm_timesteps(steps: int = STEPS, origin: int = 50, train_steps: int = 1000) -> list[int]:
    """The steps of training LCM visits: of 50 evenly spread steps, from the end, every 50/steps-th."""
    start = np.arange(1, origin + 1) * (train_steps // origin) - 1
    picks = np.floor(np.linspace(0, origin, num=steps, endpoint=False)).astype(np.int64)
    return [int(t) for t in start[::-1][picks]]


def lcm_scalings(t: int, sigma_data: float = 0.5, scaling: float = 10.0) -> tuple[float, float]:
    """How much of the latent itself and of the predicted picture LCM keeps at step t (its boundary condition)."""
    s = t * scaling
    return sigma_data ** 2 / (s ** 2 + sigma_data ** 2), s / (s ** 2 + sigma_data ** 2) ** 0.5


# --- loading and making a picture -------------------------------------------------------------------------------------

def path(part: str):
    """The downloaded file of a part, or FileNotFoundError: everything_ai.hub.download(*FILES[part]) gets it."""
    pair = {**FILES, **ADAPTER_FILES}[part]
    p = hub.pinned(*pair)
    if p is None:
        raise FileNotFoundError(f"{part} is not downloaded yet: everything_ai.hub.download(*{pair!r})")
    return p


def _build(make, state: dict) -> nn.Module:
    """The part `make()` builds, with the numbers of `state` in float32. The part is first made without numbers (on
    PyTorch's meta device) and then takes the tensors of `state` as they are, and each half-precision tensor is freed
    as soon as its float32 copy replaces it: memory never holds the part twice."""
    for name in list(state):
        state[name] = state[name].float()
    with torch.device("meta"):
        model = make()
    missing, unexpected = model.load_state_dict(state, strict=False, assign=True)
    if missing or unexpected:
        raise ValueError(f"the file does not fit: missing {missing[:3]}, unexpected {unexpected[:3]}")
    model.requires_grad_(False)
    return model.eval()


class Pipeline:
    """The three parts with LCM-LoRA merged in, in float32 on the processor. `make` makes a picture."""

    def __init__(self, threads: int | None = None):
        if threads:
            torch.set_num_threads(threads)
        self.tokenizer = tokenizer()
        self.text_encoder = _build(TextEncoder, read_safetensors(
            path("text_encoder"), skip=lambda n: n.endswith("position_ids")))
        self.unet = _build(UNet, read_safetensors(path("unet")))
        merge_lora(self.unet, read_safetensors(path("lora")))
        self.vae = _build(VAEDecoder, read_safetensors(
            path("vae"), skip=lambda n: n.startswith(("encoder.", "quant_conv."))))
        self.taesd = _build(tiny_decoder, read_safetensors(path("taesd")))
        self.alphas = alphas_cumprod()
        self.adapter = None   # the T2I-Adapter, loaded the first time a sketch asks for it

    @torch.no_grad()
    def sketch_features(self, sketch, strength: float = 1.0) -> list:
        """The T2I-Adapter's four maps for a sketch (height x width numbers from 0 to 1, white lines on a dark
        picture, as large as the picture), times `strength`: 0 leaves the picture to the prompt alone."""
        if self.adapter is None:
            self.adapter = _build(T2IAdapter, read_bin(path("adapter")))
        x = torch.as_tensor(np.asarray(sketch, dtype=np.float32))[None, None]
        return [m * strength for m in self.adapter(x)]

    @torch.no_grad()
    def encode(self, prompts: list[str]) -> torch.Tensor:
        ids = torch.tensor([self.tokenizer.ids(p) for p in prompts])
        return self.text_encoder(ids)

    @torch.no_grad()
    def preview(self, latent) -> np.ndarray:
        """TAESD's rough picture of a latent, as a height x width x 3 array of 0 to 255."""
        x = self.taesd(latent).clamp(0, 1)[0]
        return (x.permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)

    @torch.no_grad()
    def decode(self, latent) -> np.ndarray:
        """The decoder's picture of a latent, as a height x width x 3 array of 0 to 255."""
        x = (self.vae(latent) / 2 + 0.5).clamp(0, 1)[0]
        return (x.permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)

    @torch.no_grad()
    def step(self, latent, i: int, context, steps: int = STEPS, guidance: float = GUIDANCE, fresh=None, mix=None,
             features=None):
        """Step i of `steps` from `latent`: the U-Net's guess of the noise in it, made twice with guidance (for the
        negative prompt and the prompt, the two rows of `context`) and mixed by `mix` (guide unless given), LCM's
        guess of the clean latent, and for every step but the last that guess noised again with `fresh(shape)`
        (torch.randn unless given) down to the level of the next step. `features`, a sketch's maps of the
        T2I-Adapter, steer the U-Net. Gives the next latent and the guess."""
        timesteps = lcm_timesteps(steps)
        t = timesteps[i]
        x = latent.expand(context.shape[0], -1, -1, -1)
        noise = self.unet(x, torch.tensor([t]), context, features)
        if guidance > 1:
            noise = (mix or guide)(noise[0:1], noise[1:2], guidance)
        a = float(self.alphas[t])
        picture = (latent - (1 - a) ** 0.5 * noise) / a ** 0.5      # the clean latent the U-Net sees
        c_skip, c_out = lcm_scalings(t)
        denoised = c_out * picture + c_skip * latent
        if i == len(timesteps) - 1:
            return denoised, denoised
        a_next = float(self.alphas[timesteps[i + 1]])   # noise it again, down to the level of the next step
        drawn = fresh(latent.shape) if fresh is not None else torch.randn(latent.shape)
        return a_next ** 0.5 * denoised + (1 - a_next) ** 0.5 * drawn, denoised

    @torch.no_grad()
    def make(self, prompt: str, negative: str = "", seed: int = 0, steps: int = STEPS, size: int = SIZE,
             guidance: float = GUIDANCE, on_step=None, sketch=None, strength: float = 1.0, features=None) -> np.ndarray:
        """A picture of size by size pixels for a prompt. `on_step(i, latent)` hears about the latent after each
        step, for a preview. The same prompt, negative prompt, seed, steps and size give the same picture on the
        same computer. A `sketch` (size by size numbers from 0 to 1, white lines on dark) steers the layout through
        the T2I-Adapter, `strength` times its maps; or `features`, maps made before (or a function, see UNet.forward),
        steer it instead."""
        generator = torch.Generator().manual_seed(seed)
        latent = torch.randn((1, 4, size // 8, size // 8), generator=generator)
        context = self.encode([negative, prompt]) if guidance > 1 else self.encode([prompt])
        if features is None and sketch is not None:
            features = self.sketch_features(sketch, strength)
        for i in range(steps):
            latent, denoised = self.step(latent, i, context, steps, guidance, features=features,
                                         fresh=lambda shape: torch.randn(shape, generator=generator))
            if on_step is not None:
                on_step(i, denoised)
        return self.decode(latent)


def guide(noise_negative, noise_prompt, guidance: float = GUIDANCE):
    """Guidance: from the guess of the noise for the negative prompt, `guidance` times as far as the guess for the
    prompt lies from it. 1 gives the guess for the prompt, so the negative prompt does nothing."""
    return noise_negative + guidance * (noise_prompt - noise_negative)


class Parts:
    """The three parts of a Pipeline, one call each, for a lesson where the learner writes the loop that joins them
    (gen-latent-diffusion): `encode` runs the text encoder on the prompt and the negative prompt, `denoise` takes one
    of the `steps` steps of the denoiser, and `decode` runs the decoder. The fresh noise of LCM's steps comes from
    PyTorch's own random numbers, so `torch.manual_seed(seed)` before `torch.randn` of the starting noise gives the
    picture Pipeline.make gives for that seed. `mix` mixes the two guesses of the noise (guide unless given), and
    `heard(part, seconds, value)` hears about every call when it is done, with the guess of the clean latent as the
    value of a step, for a lesson's demo."""

    steps = STEPS

    def __init__(self, pipeline: "Pipeline", guidance: float = GUIDANCE, mix=None, heard=None):
        self.pipeline, self.guidance, self.mix, self.heard = pipeline, guidance, mix, heard

    def _heard(self, part: str, start: float, value) -> None:
        if self.heard is not None:
            self.heard(part, time.perf_counter() - start, value)

    def encode(self, prompt: str, negative: str = ""):
        """The text encoder: 77 vectors of 768 numbers for the negative prompt and for the prompt (only the prompt's
        without guidance), as a tensor of 2 by 77 by 768."""
        start = time.perf_counter()
        context = self.pipeline.encode([negative, prompt] if self.guidance > 1 else [prompt])
        self._heard("encode", start, context)
        return context

    def denoise(self, latent, step: int, context):
        """Step `step` of the denoiser (0 is the first, at the most noise): the latent it gives for the next step."""
        if not isinstance(latent, torch.Tensor):
            raise TypeError(f"the denoiser takes a latent, a tensor, not {type(latent).__name__}")
        if tuple(latent.shape) != (1, 4, SIZE // 8, SIZE // 8):
            raise ValueError(f"the denoiser takes a latent of 1 by 4 by {SIZE // 8} by {SIZE // 8} numbers, "
                             f"not {' by '.join(str(n) for n in latent.shape)}")
        if isinstance(step, bool) or not isinstance(step, int) or not 0 <= step < self.steps:
            raise IndexError(f"the denoiser has the steps 0 to {self.steps - 1}, not {step!r}")
        start = time.perf_counter()
        latent, guess = self.pipeline.step(latent, step, context, self.steps, self.guidance, mix=self.mix)
        self._heard("denoise", start, guess)
        return latent

    def decode(self, latent):
        """The decoder: the picture of a latent, as 512 by 512 by 3 numbers from 0 to 255."""
        start = time.perf_counter()
        pixels = self.pipeline.decode(latent)
        self._heard("decode", start, pixels)
        return pixels
