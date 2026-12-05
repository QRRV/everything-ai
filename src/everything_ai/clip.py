# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""CLIP, a model with an image encoder and a text encoder that put a picture and a caption that belong together
close to each other (Radford and others, 2021, arXiv:2103.00020), written out so that nothing beyond PyTorch is
needed. The course uses OpenCLIP's ViT-B/32 of LAION (MIT), trained on LAION-2B, two billion pictures with the text
that stood beside them on the web: it sorts 66.6% of the test pictures of ImageNet into the right one of its 1,000
classes, without ever being trained on ImageNet.

- The image encoder is a Vision Transformer: a picture of 224 by 224 pixels is cut into 7 by 7 squares of 32 by 32
  pixels, each square becomes a token of 768 numbers, a class token is put in front, 12 transformer blocks let every
  token look at every other, and what the class token holds at the end becomes 512 numbers.
- The text encoder is a transformer for text: CLIP's tokenizer (everything_ai.clip_tokenizer, the same one as
  Stable Diffusion's) turns the text into 77 token numbers, 12 blocks with a causal mask read them, and what the end
  token holds at the end becomes 512 numbers.

Both are scaled to length 1, so that the dot product of a picture's vector and a text's vector is their cosine
similarity. The course does not ship the model (605 MB): everything_ai.hub downloads the file once, at a fixed commit.
The names of the modules are those of the file (OpenCLIP's), so that it loads without renaming. Import this module
only where the model is needed: it imports PyTorch."""
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image
from torch import nn

from everything_ai import hub, models
from everything_ai.clip_tokenizer import tokenizer

FILE = ("laion/CLIP-ViT-B-32-laion2B-s34B-b79K", "open_clip_model.safetensors")
SIZE_MB = 605
DIM = 512                  # the numbers of a picture's or a text's vector
SIZE, PATCH = 224, 32      # pixels on each side of a picture, and of a square
MEAN = (0.48145466, 0.4578275, 0.40821073)   # the colors of OpenAI's CLIP pictures, which OpenCLIP kept
STD = (0.26862954, 0.26130258, 0.27577711)


class Attention(nn.Module):
    """Attention with the queries, keys and values made by one matrix, as PyTorch's nn.MultiheadAttention keeps
    them: the first third of its rows makes the queries, the second the keys, the last the values."""

    def __init__(self, d: int, heads: int):
        super().__init__()
        self.heads = heads
        self.in_proj_weight = nn.Parameter(torch.zeros(3 * d, d))
        self.in_proj_bias = nn.Parameter(torch.zeros(3 * d))
        self.out_proj = nn.Linear(d, d)

    def forward(self, x, causal: bool = False):
        b, n, d = x.shape
        q, k, v = (t.view(b, n, self.heads, -1).transpose(1, 2)
                   for t in F.linear(x, self.in_proj_weight, self.in_proj_bias).chunk(3, dim=-1))
        y = F.scaled_dot_product_attention(q, k, v, is_causal=causal)
        return self.out_proj(y.transpose(1, 2).reshape(b, n, d))


class MLP(nn.Module):
    def __init__(self, d: int):
        super().__init__()
        self.c_fc, self.c_proj = nn.Linear(d, 4 * d), nn.Linear(4 * d, d)

    def forward(self, x):
        return self.c_proj(F.gelu(self.c_fc(x)))


class Block(nn.Module):
    def __init__(self, d: int, heads: int):
        super().__init__()
        self.ln_1, self.attn, self.ln_2, self.mlp = nn.LayerNorm(d), Attention(d, heads), nn.LayerNorm(d), MLP(d)

    def forward(self, x, causal: bool = False):
        x = x + self.attn(self.ln_1(x), causal)
        return x + self.mlp(self.ln_2(x))


class Transformer(nn.Module):
    def __init__(self, d: int, heads: int, layers: int = 12):
        super().__init__()
        self.resblocks = nn.ModuleList(Block(d, heads) for _ in range(layers))

    def forward(self, x, causal: bool = False):
        for block in self.resblocks:
            x = block(x, causal)
        return x


class ImageEncoder(nn.Module):
    """The image encoder, a ViT-B/32: pictures of (n, 3, 224, 224) in, (n, 512) out."""

    def __init__(self, d: int = 768, heads: int = 12):
        super().__init__()
        grid = SIZE // PATCH
        self.conv1 = nn.Conv2d(3, d, PATCH, PATCH, bias=False)   # each square of 32 by 32 pixels becomes 768 numbers
        self.class_embedding = nn.Parameter(torch.zeros(d))
        self.positional_embedding = nn.Parameter(torch.zeros(1 + grid * grid, d))
        self.ln_pre, self.transformer, self.ln_post = nn.LayerNorm(d), Transformer(d, heads), nn.LayerNorm(d)
        self.proj = nn.Parameter(torch.zeros(d, DIM))

    def forward(self, x):
        squares = self.conv1(x).flatten(2).transpose(1, 2)   # (n, 49, 768): the squares, row after row
        cls = self.class_embedding.expand(len(squares), 1, -1)
        t = self.ln_pre(torch.cat([cls, squares], dim=1) + self.positional_embedding)
        return self.ln_post(self.transformer(t)[:, 0]) @ self.proj


class CLIP(nn.Module):
    """OpenCLIP's ViT-B/32: 151 million parameters, 88 million in the image encoder and 63 million for text."""

    def __init__(self, vocab: int = 49408, context: int = 77, d: int = 512, heads: int = 8):
        super().__init__()
        self.visual = ImageEncoder()
        self.token_embedding = nn.Embedding(vocab, d)
        self.positional_embedding = nn.Parameter(torch.zeros(context, d))
        self.transformer, self.ln_final = Transformer(d, heads), nn.LayerNorm(d)
        self.text_projection = nn.Parameter(torch.zeros(d, DIM))
        self.logit_scale = nn.Parameter(torch.zeros(()))   # the log of how much a similarity is scaled before softmax

    def encode_image(self, pictures):
        """Pictures as `prepare` makes them, (n, 3, 224, 224): their vectors, (n, 512), each of length 1."""
        return F.normalize(self.visual(pictures), dim=-1)

    def text(self, ids):
        """Token numbers, (n, 77), as `ids` makes them: the vectors of the texts, (n, 512), before they are scaled to
        length 1. A text's vector is what the transformer made of its end token, the first token with the highest
        number (49407)."""
        x = self.token_embedding(ids) + self.positional_embedding
        x = self.ln_final(self.transformer(x, causal=True))
        return x[torch.arange(len(ids)), ids.argmax(dim=-1)] @ self.text_projection

    def encode_text(self, ids):
        """Token numbers, (n, 77), as `ids` makes them: the vectors of the texts, (n, 512), each of length 1."""
        return F.normalize(self.text(ids), dim=-1)

    def scale(self) -> float:
        """How much a cosine similarity is multiplied by before softmax: 100 for this model."""
        return float(self.logit_scale.exp())


def ids(texts: list[str]) -> torch.Tensor:
    """The token numbers of some texts, (n, 77), as the text encoder reads them."""
    t = tokenizer()
    return torch.tensor([t.ids(text) for text in texts])


def prepare(picture) -> torch.Tensor:
    """A picture (a path, a PIL image or a NumPy array of gray or RGB numbers from 0 to 255) as the image encoder
    takes it, as OpenCLIP's own preprocessing does: the shorter side resized bicubically to 224, the middle 224 by
    224, every color scaled with MEAN and STD, a float32 tensor of shape (1, 3, 224, 224). A gray picture gets three
    equal colors."""
    if isinstance(picture, np.ndarray):
        img = Image.fromarray(picture.astype(np.uint8))
    else:
        img = picture if isinstance(picture, Image.Image) else Image.open(picture)
    img = img.convert("RGB")
    w, h = img.size
    size = (round(SIZE * w / h), SIZE) if w >= h else (SIZE, round(SIZE * h / w))
    small = np.asarray(img.resize(size, Image.BICUBIC), dtype=np.float64)
    top, left = round((small.shape[0] - SIZE) / 2), round((small.shape[1] - SIZE) / 2)
    x = (small[top:top + SIZE, left:left + SIZE] / 255 - np.array(MEAN)) / np.array(STD)
    return torch.tensor(x, dtype=torch.float32).permute(2, 0, 1).unsqueeze(0)


def downloaded() -> bool:
    return hub.pinned(*FILE) is not None


def load() -> CLIP:
    """The model in eval mode, from the file everything_ai.hub downloaded. It raises FileNotFoundError when that file
    is not there yet: hub.download(*FILE) gets it."""
    path = hub.pinned(*FILE)
    if path is None:
        raise FileNotFoundError("CLIP is not downloaded yet: everything_ai.hub.download(*everything_ai.clip.FILE)")
    model = CLIP()
    model.load_state_dict(models.read_safetensors(path))
    model.requires_grad_(False)
    return model.eval()
