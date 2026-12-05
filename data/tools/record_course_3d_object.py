# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/course-3d-object.json, data/course-3d-object.npz and data/course-3d-object/picture.jpg, the object of
gen-3d-assets: a picture of a toy lighthouse made by Stable Diffusion 1.5 with LCM-LoRA in float32 with the course's
code (everything_ai.stable_diffusion), turned into a mesh once by TripoSR (Stability AI and Tripo AI, MIT), and made
small for the lesson. It runs in three parts, because TripoSR needs packages the course does not use.

1. `picture`, in the course's environment, with the image generator downloaded (everything_ai.imagegen.download()):
   makes the picture of PROMPT, NEGATIVE and SEED at 4 steps and 512 by 512 pixels, keeps it as a JPEG of 320 by 320
   pixels (quality 90) and as a PNG in the work folder, with its seconds and the SHA-256 of its pixels.

       uv run python data/tools/record_course_3d_object.py picture WORK

2. `mesh`, in an environment with PyTorch, transformers, omegaconf, einops and PyMCubes, with TripoSR's code checked
   out at TRIPOSR_CODE and its files of TRIPOSR_FILES in one folder (config.yaml, model.ckpt, and the config.json of
   facebook/dino-vitb16 saved as dino-config.json):

       python data/tools/record_course_3d_object.py mesh WORK TRIPOSR_CHECKOUT TRIPOSR_FILES

   It cuts the object out of its blue background (a pixel is background where its blue is BLUE_GAP above the mean
   of its red and the larger of red and green, and it touches the border), puts it on gray at 85% of the frame as
   TripoSR's own run.py does, runs TripoSR, and takes the surface with marching cubes at RESOLUTION points per side
   (PyMCubes in place of torchmcubes, which needs a compiler). The surface goes to the work folder (raw.npz), with
   the cut-out as TripoSR saw it (outline.npy) and the seconds (raw.json).

3. `keep`, in an environment with fast_simplification:

       python data/tools/record_course_3d_object.py keep WORK

   It keeps the largest connected part, makes it FACES triangles with fast_simplification, turns it into the
   course's axes (x to the right, y up, z toward the camera), turns every triangle counterclockwise seen from
   outside, centers it and scales it so that its largest coordinate is 1. It checks the direction by drawing the
   outline of the mesh seen from the front, the back, mirrored and from the side, and comparing it with the cut-out.

The checkpoint names the weights of DINO's ViT the way transformers 4 did; transformers 5 renamed them, so they are
renamed on loading (RENAME). Nothing else in TripoSR changes.
"""
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
import types
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "course-3d-object.json"
MESH = ROOT / "data" / "course-3d-object.npz"
FOLDER = ROOT / "data" / "course-3d-object"
PROMPT = "a small toy lighthouse with red and white stripes, on a plain bright blue background, product photo, full view"
NEGATIVE = "table, floor, wall, room, shadow, cropped, sky, sea"
SEED = 3
STEPS = 4
TILE = 320                 # pixels on each side of the kept picture
BLUE_GAP = 30.0            # how much bluer than red and green a pixel of the background is
RATIO = 0.85               # the share of the frame the object fills, as in TripoSR's run.py
RESOLUTION = 160           # points per side of the grid for marching cubes
THRESHOLD = 25.0           # the density of the surface, TripoSR's default
FACES = 1500               # triangles of the kept mesh
TRIPOSR_CODE = {"repo": "https://github.com/VAST-AI-Research/TripoSR", "commit": "107cefdc244c39106fa830359024f6a2f1c78871"}
TRIPOSR_FILES = {"repo": "stabilityai/TripoSR", "revision": "5b521936b01fbe1890f6f9baed0254ab6351c04a",
                 "model.ckpt": "429e2c6b22a0923967459de24d67f05962b235f79cde6b032aa7ed2ffcd970ee",
                 "dino": {"repo": "facebook/dino-vitb16", "revision": "f205d5d8e640a89a2b8ef0369670dfc37cc07fc2"}}
RENAME = [(r"encoder\.layer\.(\d+)\.attention\.attention\.query", r"layers.\1.attention.q_proj"),
          (r"encoder\.layer\.(\d+)\.attention\.attention\.key", r"layers.\1.attention.k_proj"),
          (r"encoder\.layer\.(\d+)\.attention\.attention\.value", r"layers.\1.attention.v_proj"),
          (r"encoder\.layer\.(\d+)\.attention\.output\.dense", r"layers.\1.attention.o_proj"),
          (r"encoder\.layer\.(\d+)\.intermediate\.dense", r"layers.\1.mlp.fc1"),
          (r"encoder\.layer\.(\d+)\.output\.dense", r"layers.\1.mlp.fc2"),
          (r"encoder\.layer\.(\d+)\.", r"layers.\1.")]


def _cpu() -> str:
    try:
        for line in open("/proc/cpuinfo", encoding="utf-8"):
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine()


def _code() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""


def picture(work: Path) -> None:
    os.environ.setdefault("EAI_WORK", tempfile.mkdtemp())
    sys.path.insert(0, str(ROOT / "src"))
    import torch
    from everything_ai import hub, stable_diffusion
    FOLDER.mkdir(exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    pipeline = stable_diffusion.Pipeline()
    load = round(time.perf_counter() - start, 1)
    start = time.perf_counter()
    pixels = pipeline.make(PROMPT, NEGATIVE, seed=SEED, steps=STEPS)
    seconds = round(time.perf_counter() - start, 1)
    Image.fromarray(pixels).save(work / "picture.png")
    Image.fromarray(pixels).resize((TILE, TILE), Image.LANCZOS).save(FOLDER / "picture.jpg", quality=90)
    revisions = {f"{repo}/{name}": hub.PINNED[(repo, name)]["revision"] for repo, name in stable_diffusion.FILES.values()}
    out = {"picture": {"model": stable_diffusion.SD, "lora": stable_diffusion.LCM, "revisions": revisions, "dtype": "float32",
                       "prompt": PROMPT, "negative": NEGATIVE, "seed": SEED, "steps": STEPS, "size": stable_diffusion.SIZE,
                       "guidance": stable_diffusion.GUIDANCE, "tile": TILE, "load_seconds": load, "seconds": seconds,
                       "sha256": hashlib.sha256(pixels.tobytes()).hexdigest(), "machine": f"{_cpu()}, {os.cpu_count()} cores",
                       "threads": torch.get_num_threads(), "torch": torch.__version__, "code": _code()}}
    (work / "picture.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(out["picture"]["seconds"], out["picture"]["sha256"], flush=True)


def cut_out(rgb: np.ndarray) -> np.ndarray:
    """True on the object: everything that is not blue background reached from the border, holes filled, one part."""
    from scipy import ndimage
    f = rgb.astype(np.float32)
    blue = f[..., 2] - np.maximum(f[..., 0], f[..., 1]) * 0.5 - f[..., 0] * 0.5 > BLUE_GAP
    lab, _ = ndimage.label(blue)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fore = ndimage.binary_fill_holes(~np.isin(lab, list(border)))
    fore = ndimage.binary_opening(fore, iterations=2)
    lab, n = ndimage.label(fore)
    if n > 1:
        fore = lab == 1 + int(np.argmax(ndimage.sum(fore, lab, range(1, n + 1))))
    return fore


def _stand_ins() -> None:
    """torchmcubes needs a compiler: PyMCubes gives the same surface. rembg and imageio are not used here."""
    import mcubes
    import torch

    def marching_cubes(volume, threshold):
        verts, faces = mcubes.marching_cubes(volume.detach().cpu().numpy().astype(np.float64), float(threshold))
        verts = np.ascontiguousarray(verts[:, [2, 1, 0]]).astype(np.float32)   # torchmcubes' order of axes
        return torch.from_numpy(verts), torch.from_numpy(faces.astype(np.int64))

    sys.modules["torchmcubes"] = types.SimpleNamespace(marching_cubes=marching_cubes)
    sys.modules["rembg"] = types.ModuleType("rembg")
    sys.modules["imageio"] = types.ModuleType("imageio")
    load = torch.load

    def renamed(*args, **kwargs):
        kwargs["weights_only"] = True
        state = load(*args, **kwargs)
        out = {}
        for key, value in state.items():
            for pattern, replacement in RENAME:
                new = re.sub(pattern, replacement, key)
                if new != key:
                    key = new
                    break
            out[key] = value
        return out

    torch.load = renamed


def _tidy(points: np.ndarray, faces: np.ndarray):
    used = np.unique(faces)
    new = -np.ones(len(points), np.int64)
    new[used] = np.arange(len(used))
    return points[used], new[faces]


def _largest_part(points: np.ndarray, faces: np.ndarray):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    n = len(points)
    rows = np.concatenate([faces[:, 0], faces[:, 1], faces[:, 2]])
    cols = np.concatenate([faces[:, 1], faces[:, 2], faces[:, 0]])
    count, label = connected_components(coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n)), directed=False)
    per_face = label[faces[:, 0]]
    sizes = np.bincount(per_face)
    points, faces = _tidy(points, faces[per_face == int(np.argmax(sizes))])
    return points, faces, int((sizes > 0).sum())


def _outline(points: np.ndarray, faces: np.ndarray, size: int) -> np.ndarray:
    xy = points[:, :2] * [1, -1]
    xy = (xy - xy.min(axis=0)) / (xy.max(axis=0) - xy.min(axis=0)) * (size - 1)
    im = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(im)
    for t in faces:
        draw.polygon([(float(x), float(y)) for x, y in xy[t]], fill=255)
    return np.array(im) > 127


def mesh(work: Path, checkout: Path, files: Path) -> None:
    import torch
    _stand_ins()
    sys.path.insert(0, str(checkout))
    import tsr.models.tokenizers.image as tokenizer
    tokenizer.hf_hub_download = lambda repo_id, filename: str(files / "dino-config.json")
    import transformers
    from tsr.system import TSR
    from tsr.utils import resize_foreground

    assert hashlib.sha256((files / "model.ckpt").read_bytes()).hexdigest() == TRIPOSR_FILES["model.ckpt"]
    rgb = np.array(Image.open(work / "picture.png").convert("RGB"))
    fore = cut_out(rgb)
    rgba = Image.fromarray(np.dstack([rgb, (fore * 255).astype(np.uint8)]))
    framed = resize_foreground(rgba, RATIO)
    a = np.array(framed).astype(np.float32) / 255.0
    gray = a[:, :, :3] * a[:, :, 3:4] + (1 - a[:, :, 3:4]) * 0.5
    cond = Image.fromarray((gray * 255.0).astype(np.uint8))
    np.save(work / "outline.npy", np.array(framed)[:, :, 3])
    start = time.perf_counter()
    model = TSR.from_pretrained(str(files), config_name="config.yaml", weight_name="model.ckpt")
    model.renderer.set_chunk_size(8192)
    load = time.perf_counter() - start
    start = time.perf_counter()
    with torch.no_grad():
        codes = model([cond], device="cpu")
    run = time.perf_counter() - start
    start = time.perf_counter()
    surface = model.extract_mesh(codes, True, resolution=RESOLUTION, threshold=THRESHOLD)[0]
    extract = time.perf_counter() - start
    np.savez(work / "raw.npz", points=np.asarray(surface.vertices, np.float32), faces=np.asarray(surface.faces, np.int32))
    info = {"triposr_code": TRIPOSR_CODE, "triposr_files": TRIPOSR_FILES, "transformers": transformers.__version__,
            "torch": torch.__version__, "machine": f"{_cpu()}, {os.cpu_count()} cores", "blue_gap": BLUE_GAP,
            "object_share": round(float(fore.mean()), 3), "ratio": RATIO, "resolution": RESOLUTION, "threshold": THRESHOLD,
            "parameters": int(sum(p.numel() for p in model.parameters())), "load_seconds": round(load, 1),
            "run_seconds": round(run, 1), "extract_seconds": round(extract, 1),
            "raw_points": int(len(surface.vertices)), "raw_faces": int(len(surface.faces))}
    (work / "raw.json").write_text(json.dumps(info, indent=1) + "\n", encoding="utf-8")
    print(info, flush=True)


def keep(work: Path) -> None:
    import fast_simplification
    out = json.loads((work / "picture.json").read_text(encoding="utf-8"))
    info = json.loads((work / "raw.json").read_text(encoding="utf-8"))
    raw = np.load(work / "raw.npz")
    points, faces = raw["points"].astype(np.float32), raw["faces"].astype(np.int64)
    points, faces, parts = _largest_part(points, faces)
    kept = len(faces)
    p, f = fast_simplification.simplify(points, faces.astype(np.int32), target_reduction=1 - FACES / len(faces))
    points, faces = _tidy(np.asarray(p, np.float64), np.asarray(f, np.int64))
    points = points[:, [1, 2, 0]]   # TripoSR: x toward the camera, y to the right, z up
    a, b, c = points[faces[:, 0]], points[faces[:, 1]], points[faces[:, 2]]
    volume = float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)
    if volume < 0:   # every triangle counterclockwise seen from outside
        faces = faces[:, [0, 2, 1]]
    edges = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1)
    _, shared = np.unique(edges, axis=0, return_counts=True)
    points = points - (points.min(axis=0) + points.max(axis=0)) / 2
    scale = float(np.abs(points).max())
    points = points / scale
    alpha = np.load(work / "outline.npy") > 127
    ys, xs = np.nonzero(alpha)
    size = 256
    cut = Image.fromarray(alpha[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.uint8) * 255)
    target = np.array(cut.resize((size, size))) > 127
    overlap = {}
    for name, seen in {"front": points, "back": points * [-1, 1, -1], "mirrored": points * [-1, 1, 1],
                       "side": points[:, [2, 1, 0]]}.items():
        drawn = _outline(seen, faces, size)
        overlap[name] = round(float((drawn & target).sum() / (drawn | target).sum()), 3)
    np.savez_compressed(MESH, points=points.astype(np.float32), faces=faces.astype(np.int16))
    info.update({"parts": parts, "kept_faces": kept, "faces_wanted": FACES, "points": int(len(points)),
                 "faces": int(len(faces)), "closed": bool((shared == 2).all()), "turned_around": volume < 0,
                 "scale": round(scale, 4), "outline_overlap": overlap})
    out["mesh"] = info
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(info, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "picture":
        picture(Path(sys.argv[2]))
    elif sys.argv[1] == "mesh":
        mesh(Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]))
    else:
        keep(Path(sys.argv[2]))
