# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-browser-inference: which way to compute a browser takes from a list in order, how long a
visitor waits for the first answer of a model that has to come over the network, and the typical time of a run without
the first one; the pictures of the learner's functions, the picture of the idea, and the demo that times one network in
the learner's own browser, in JavaScript, WebAssembly, WebGPU and WebNN.

The numbers. The browsers of exercise 1 are the sorts the lesson names, with what each had in November 2026 (see
BROWSERS). The models of exercise 2: the digit reader in FP32 (206,592 bytes of weights), the image model of
sys-mobile-runtimes in INT8 (3.4 MB) and Qwen3-0.6B in INT4 (298.02496 MB); a made-up laptop computes an answer in 0.1,
10 and 25 ms; a MB is 1,000,000 bytes and a Mbit 1,000,000 bits. The runs of exercise 3 are made up, of a realistic
size. The demo's network has 784, 512, 512 and 10 numbers in its layers, with weights from a seeded generator, and
works on 64 inputs at once; WebAssembly runs the course's own module of 240 bytes (wasm_layer), which the tests run in
Node and compare with NumPy. Every value a learner's code gives back is shown through html.escape."""
import base64
import copy
import html
import math
import struct

import anywidget
import traitlets

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-browser-inference"
LANGS = ("en", "nl")

PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together

BACKENDS = ["webnn", "webgpu", "wasm"]
NAMES = {"webnn": "WebNN", "webgpu": "WebGPU", "wasm": "WebAssembly", "js": "JavaScript"}
ORDER = ["webnn", "webgpu", "wasm"]          # the order of exercise 1: the way to the most chips first
# what each sort of browser had in November 2026: WebAssembly everywhere since 2017; WebGPU in Chrome on Windows,
# macOS and ChromeOS since 113 (May 2023), in Safari 26 (September 2025) and in Firefox on Windows since 141, not yet in
# Firefox on Linux; WebNN in no browser by default, only where it is switched on
BROWSERS = [
    ("chrome", {"webnn": False, "webgpu": True, "wasm": True}),
    ("safari", {"webnn": False, "webgpu": True, "wasm": True}),
    ("firefox", {"webnn": False, "webgpu": False, "wasm": True}),
    ("trial", {"webnn": True, "webgpu": True, "wasm": True}),
    ("old", {"webnn": False, "webgpu": False, "wasm": True}),
]

MODELS = ["reader", "image", "qwen"]
MODEL_MB = {"reader": 0.206592, "image": 3.4, "qwen": 298.02496}
ANSWER_MS = {"reader": 0.1, "image": 10, "qwen": 25}     # one answer on a made-up laptop; for Qwen3-0.6B one token
LINKS = ["phone", "home", "fiber"]
MBIT = {"phone": 20, "home": 100, "fiber": 1000}

RUNS = {   # made-up runs of one network on a laptop, in ms: the first one gets everything ready
    "wasm": [31.0, 12.4, 12.1, 12.6, 11.9, 12.0],
    "webgpu": [210.0, 2.6, 2.4, 2.5, 2.7, 2.3],
    "webnn": [95.0, 1.3, 1.2, 1.1, 1.3, 1.1],
}
RUN_ORDER = ["wasm", "webgpu", "webnn"]

SIZES = [784, 512, 512, 10]    # the network of the demo
BATCH = 64
TIMES = 6                      # runs of each way in the demo
SEED = 53


# ======== the course's answers ===============================================================================================

def pick_backend(order, available):
    for name in order:
        if available[name]:
            return name
    return "none"


def first_answer_seconds(megabytes, mbit_per_second, answer_ms):
    download = megabytes * 8 / mbit_per_second
    return download + answer_ms / 1000


def typical_ms(times):
    rest = times[1:]
    total = 0
    for t in rest:
        total = total + t
    return total / len(rest)


def facts() -> dict:
    """The numbers the texts give."""
    picks = {key: pick_backend(ORDER, has) for key, has in BROWSERS}
    waits = {(m, n): first_answer_seconds(MODEL_MB[m], MBIT[n], ANSWER_MS[m]) for m in MODELS for n in LINKS}
    typical = {k: typical_ms(RUNS[k]) for k in RUN_ORDER}
    with_first = {k: sum(RUNS[k]) / len(RUNS[k]) for k in RUN_ORDER}
    return {"picks": picks, "waits": waits, "typical": typical, "with_first": with_first}


# ======== WebAssembly: one linear layer, as a module of 240 bytes ===============================================================
# The function layer(w, b, x, y, nin, nout, batch, relu) works out y = x · wᵀ + b for `batch` rows of x, with ReLU when
# relu is 1: three loops, the same as the JavaScript of the demo. Its arguments are places in the module's memory, in
# bytes. The bytes are written here by hand, one instruction at a time, after the WebAssembly specification.

def _leb_u(n: int) -> bytes:
    out = bytearray()
    while True:
        b, n = n & 0x7F, n >> 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def _leb_s(n: int) -> bytes:
    out = bytearray()
    while True:
        b, n = n & 0x7F, n >> 7
        done = (n == 0 and not b & 0x40) or (n == -1 and b & 0x40)
        out.append(b if done else b | 0x80)
        if done:
            return bytes(out)


def _vec(items: list) -> bytes:
    return _leb_u(len(items)) + b"".join(items)


def _section(n: int, body: bytes) -> bytes:
    return bytes([n]) + _leb_u(len(body)) + body


def _name(text_: str) -> bytes:
    return _leb_u(len(text_)) + text_.encode()


def wasm_layer() -> bytes:
    i32, f32 = 0x7F, 0x7D
    W, B, X, Y, NIN, NOUT, BATCH_, RELU, S, O, I, ACC, XR, WR = range(14)   # the arguments, then the locals

    def get(k):
        return bytes([0x20]) + _leb_u(k)

    def put(k):
        return bytes([0x21]) + _leb_u(k)

    def const(n):
        return bytes([0x41]) + _leb_s(n)

    def br(depth):
        return bytes([0x0C]) + _leb_u(depth)

    def br_if(depth):
        return bytes([0x0D]) + _leb_u(depth)

    block, loop, if_, end = b"\x02\x40", b"\x03\x40", b"\x04\x40", b"\x0b"
    add, mul, shl, ge_u = b"\x6a", b"\x6c", b"\x74", b"\x4f"
    f_load, f_store, f_add, f_mul, f_max = b"\x2a\x02\x00", b"\x38\x02\x00", b"\x92", b"\x94", b"\x97"
    f_zero = b"\x43" + struct.pack("<f", 0.0)

    def place(base, *factors):    # base + (the product of the factors) · 4: the place of a float32 in bytes
        out = get(factors[0])
        for k in factors[1:]:
            out += get(k) + mul
        return get(base) + out + const(2) + shl + add

    body = b"".join([
        block, loop,                                                   # for s in range(batch)
        get(S), get(BATCH_), ge_u, br_if(1),
        place(X, S, NIN), put(XR),
        const(0), put(O),
        block, loop,                                                   # for o in range(nout)
        get(O), get(NOUT), ge_u, br_if(1),
        place(B, O), f_load, put(ACC),
        place(W, O, NIN), put(WR),
        const(0), put(I),
        block, loop,                                                   # for i in range(nin)
        get(I), get(NIN), ge_u, br_if(1),
        get(ACC), place(WR, I), f_load, place(XR, I), f_load, f_mul, f_add, put(ACC),
        get(I), const(1), add, put(I),
        br(0), end, end,
        get(RELU), if_, get(ACC), f_zero, f_max, put(ACC), end,
        get(Y), get(S), get(NOUT), mul, get(O), add, const(2), shl, add, get(ACC), f_store,
        get(O), const(1), add, put(O),
        br(0), end, end,
        get(S), const(1), add, put(S),
        br(0), end, end,
    ])
    code = _vec([_leb_u(3) + bytes([i32]), _leb_u(1) + bytes([f32]), _leb_u(2) + bytes([i32])]) + body + end
    return b"\x00asm\x01\x00\x00\x00" + b"".join([
        _section(1, _vec([b"\x60" + _vec([bytes([i32])] * 8) + _vec([])])),            # the type of layer
        _section(3, _vec([_leb_u(0)])),                                                 # one function, of that type
        _section(5, _vec([b"\x00" + _leb_u(1)])),                                       # memory: one page to begin
        _section(7, _vec([_name("layer") + b"\x00" + _leb_u(0), _name("memory") + b"\x02" + _leb_u(0)])),
        _section(10, _vec([_leb_u(len(code)) + code])),
    ])


WASM = wasm_layer()


# ======== the demo: one network, timed in the learner's own browser ============================================================

CORE_JS = r"""
// the network: layers of numbers from a seeded generator, and a batch of inputs
function eaRandom(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function eaNet(sizes, batch, seed) {
  const r = eaRandom(seed), layers = [];
  for (let k = 0; k + 1 < sizes.length; k++) {
    const nin = sizes[k], nout = sizes[k + 1], scale = Math.sqrt(2 / nin);
    const w = new Float32Array(nout * nin).map(() => (r() * 2 - 1) * scale);
    const b = new Float32Array(nout).map(() => (r() * 2 - 1) * 0.1);
    layers.push({nin, nout, w, b, relu: k + 2 < sizes.length ? 1 : 0});
  }
  const x = new Float32Array(batch * sizes[0]).map(() => r());
  return {layers, x, batch, out: batch * sizes[sizes.length - 1]};
}
// JavaScript: three loops over the numbers
async function eaJs(net) {
  return () => {
    let x = net.x;
    for (const L of net.layers) {
      const y = new Float32Array(net.batch * L.nout);
      for (let s = 0; s < net.batch; s++) {
        for (let o = 0; o < L.nout; o++) {
          let acc = L.b[o];
          const wr = o * L.nin, xr = s * L.nin;
          for (let i = 0; i < L.nin; i++) acc += L.w[wr + i] * x[xr + i];
          y[s * L.nout + o] = L.relu && acc < 0 ? 0 : acc;
        }
      }
      x = y;
    }
    return x;
  };
}
// WebAssembly: the same three loops, compiled; `bytes` is the course's module with one function, layer
async function eaWasm(net, bytes) {
  const {instance} = await WebAssembly.instantiate(bytes);
  const mem = instance.exports.memory, at = [];
  let floats = 0;
  for (const L of net.layers) {
    at.push({w: floats, b: floats + L.nout * L.nin});
    floats += L.nout * L.nin + L.nout;
  }
  const widest = Math.max(...net.layers.map(L => Math.max(L.nin, L.nout))) * net.batch;
  const one = floats, two = floats + widest;
  floats += 2 * widest;
  const pages = Math.ceil(floats * 4 / 65536) - mem.buffer.byteLength / 65536;
  if (pages > 0) mem.grow(pages);
  const f = new Float32Array(mem.buffer);
  net.layers.forEach((L, k) => { f.set(L.w, at[k].w); f.set(L.b, at[k].b); });
  return () => {
    const f = new Float32Array(mem.buffer);
    f.set(net.x, one);
    let from = one, to = two;
    net.layers.forEach((L, k) => {
      instance.exports.layer(at[k].w * 4, at[k].b * 4, from * 4, to * 4, L.nin, L.nout, net.batch, L.relu);
      [from, to] = [to, from];
    });
    return f.slice(from, from + net.out);
  };
}
// time: get ready once, then `runs` runs, each timed
async function eaTime(make, runs) {
  const t0 = performance.now();
  const run = await make();
  const ready = performance.now() - t0;
  const times = [];
  let out = null;
  for (let k = 0; k < runs; k++) {
    const t = performance.now();
    out = await run();
    times.push(performance.now() - t);
  }
  return {ready, times, out};
}
// typical: the mean of every run after the first, as exercise 3 counts it
function eaTypical(times) {
  const rest = times.slice(1);
  return rest.reduce((a, b) => a + b, 0) / rest.length;
}
// the same answers: every number within a thousandth, relative to its size
function eaSame(a, b) {
  if (!a || !b || a.length !== b.length) return false;
  for (let i = 0; i < a.length; i++) if (!(Math.abs(a[i] - b[i]) <= 1e-3 * (1 + Math.abs(b[i])))) return false;
  return true;
}
"""

BROWSER_JS = r"""
// WebGPU: one compute shader, in WGSL, that works out one number of a layer's output in each thread
const EA_WGSL = `
struct Sizes { nin: u32, nout: u32, batch: u32, relu: u32 }
@group(0) @binding(0) var<storage, read> w: array<f32>;
@group(0) @binding(1) var<storage, read> b: array<f32>;
@group(0) @binding(2) var<storage, read> x: array<f32>;
@group(0) @binding(3) var<storage, read_write> y: array<f32>;
@group(0) @binding(4) var<uniform> n: Sizes;
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) id: vec3<u32>) {
  let k = id.x;
  if (k >= n.nout * n.batch) { return; }
  let s = k / n.nout;
  let o = k % n.nout;
  var acc = b[o];
  for (var i = 0u; i < n.nin; i = i + 1u) { acc = acc + w[o * n.nin + i] * x[s * n.nin + i]; }
  if (n.relu == 1u) { acc = max(acc, 0.0); }
  y[k] = acc;
}`;
async function eaGpu(net) {
  const adapter = await navigator.gpu.requestAdapter();
  if (!adapter) throw new Error("no GPU adapter");
  const device = await adapter.requestDevice();
  const pipeline = await device.createComputePipelineAsync({
    layout: "auto", compute: {module: device.createShaderModule({code: EA_WGSL}), entryPoint: "main"}});
  const U = GPUBufferUsage;
  const filled = (data, usage) => {
    const buffer = device.createBuffer({size: Math.max(16, data.byteLength), usage, mappedAtCreation: true});
    new data.constructor(buffer.getMappedRange()).set(data);
    buffer.unmap();
    return buffer;
  };
  const widest = Math.max(...net.layers.map(L => L.nout)) * net.batch * 4;
  const input = device.createBuffer({size: net.x.byteLength, usage: U.STORAGE | U.COPY_DST});
  const one = device.createBuffer({size: widest, usage: U.STORAGE | U.COPY_SRC});
  const two = device.createBuffer({size: widest, usage: U.STORAGE | U.COPY_SRC});
  const read = device.createBuffer({size: net.out * 4, usage: U.MAP_READ | U.COPY_DST});
  const steps = net.layers.map((L, k) => ({
    groups: Math.ceil(L.nout * net.batch / 64),
    bind: device.createBindGroup({layout: pipeline.getBindGroupLayout(0), entries: [
      {binding: 0, resource: {buffer: filled(L.w, U.STORAGE)}},
      {binding: 1, resource: {buffer: filled(L.b, U.STORAGE)}},
      {binding: 2, resource: {buffer: k === 0 ? input : (k % 2 ? one : two)}},
      {binding: 3, resource: {buffer: k % 2 ? two : one}},
      {binding: 4, resource: {buffer: filled(new Uint32Array([L.nin, L.nout, net.batch, L.relu]), U.UNIFORM)}},
    ]}),
  }));
  const last = net.layers.length % 2 ? one : two;
  return async () => {
    device.queue.writeBuffer(input, 0, net.x);
    const encoder = device.createCommandEncoder();
    for (const step of steps) {
      const pass = encoder.beginComputePass();
      pass.setPipeline(pipeline);
      pass.setBindGroup(0, step.bind);
      pass.dispatchWorkgroups(step.groups);
      pass.end();
    }
    encoder.copyBufferToBuffer(last, 0, read, 0, net.out * 4);
    device.queue.submit([encoder.finish()]);
    await read.mapAsync(GPUMapMode.READ);
    const out = new Float32Array(read.getMappedRange().slice(0));
    read.unmap();
    return out;
  };
}
// WebNN: the whole network as one graph, handed to the system, which runs it on a chip of its choice
async function eaWebnn(net) {
  const context = await navigator.ml.createContext();
  const builder = new MLGraphBuilder(context);
  const desc = shape => ({dataType: "float32", shape, dimensions: shape});
  let h = builder.input("x", desc([net.batch, net.layers[0].nin]));
  for (const L of net.layers) {
    const wt = new Float32Array(L.nin * L.nout);      // the weights turned around: nin rows of nout numbers
    for (let o = 0; o < L.nout; o++) for (let i = 0; i < L.nin; i++) wt[i * L.nout + o] = L.w[o * L.nin + i];
    h = builder.add(builder.matmul(h, builder.constant(desc([L.nin, L.nout]), wt)), builder.constant(desc([L.nout]), L.b));
    if (L.relu) h = builder.relu(h);
  }
  const graph = await builder.build({y: h});
  if (typeof context.dispatch === "function") {
    const x = await context.createTensor({...desc([net.batch, net.layers[0].nin]), writable: true});
    const y = await context.createTensor({...desc([net.batch, net.layers[net.layers.length - 1].nout]), readable: true});
    return async () => {
      context.writeTensor(x, net.x);
      context.dispatch(graph, {x}, {y});
      return new Float32Array(await context.readTensor(y));
    };
  }
  return async () => (await context.compute(graph, {x: net.x}, {y: new Float32Array(net.out)})).outputs.y;
}
// what this browser has
async function eaHas() {
  const has = {js: true, wasm: typeof WebAssembly === "object", webgpu: false, webnn: "ml" in navigator};
  try { has.webgpu = !!navigator.gpu && !!(await navigator.gpu.requestAdapter()); } catch (e) { has.webgpu = false; }
  return has;
}
"""

_RENDER_JS = r"""
function render({ model, el }) {
  const w = model.get("words"), loc = model.get("locale"), keys = ["js", "wasm", "webgpu", "webnn"];
  const ms = v => (v >= 100 ? Math.round(v).toLocaleString(loc)
                            : v.toLocaleString(loc, {minimumFractionDigits: 1, maximumFractionDigits: 1})) + " ms";
  const root = document.createElement("div"); root.className = "ea-w ea-bench";
  const intro = document.createElement("p"); intro.className = "ea-muted"; intro.textContent = w.note;
  const table = document.createElement("table");
  const head = table.createTHead().insertRow();
  for (const k of ["way", "here", "first", "typical", "times", "same"]) {
    const th = document.createElement("th"); th.textContent = w.head[k]; head.appendChild(th);
  }
  const body = table.createTBody(), rows = {};
  for (const key of keys) {
    const tr = body.insertRow(), cells = {};
    for (const k of ["way", "here", "first", "typical", "times", "same"]) cells[k] = tr.insertCell();
    cells.way.textContent = w.names[key];
    cells.here.textContent = "…";
    for (const k of ["first", "typical", "times", "same"]) cells[k].textContent = "";
    rows[key] = cells;
  }
  const button = document.createElement("button"); button.textContent = w.button; button.disabled = true;
  const status = document.createElement("p"); status.className = "ea-muted"; status.textContent = w.start;
  root.append(intro, table, button, status); el.appendChild(root);
  let has = null;
  eaHas().then(found => {
    has = found;
    for (const key of keys) rows[key].here.textContent = has[key] ? w.yes : w.no;
    button.disabled = false;
  });
  button.addEventListener("click", async () => {
    button.disabled = true; status.textContent = w.busy;
    const net = eaNet(model.get("sizes"), model.get("batch"), model.get("seed"));
    const bytes = Uint8Array.from(atob(model.get("wasm")), c => c.charCodeAt(0));
    const make = {js: () => eaJs(net), wasm: () => eaWasm(net, bytes), webgpu: () => eaGpu(net), webnn: () => eaWebnn(net)};
    let ref = null, base = null;
    for (const key of keys) {
      const cells = rows[key];
      for (const k of ["first", "typical", "times", "same"]) cells[k].textContent = "";
      if (!has[key]) { cells.first.textContent = "—"; continue; }
      cells.first.textContent = "…";
      await new Promise(done => setTimeout(done, 30));     // let the page draw the dots first
      try {
        const r = await eaTime(make[key], model.get("runs"));
        const typical = eaTypical(r.times);
        if (key === "js") { ref = r.out; base = typical; }
        cells.first.textContent = ms(r.times[0]);
        cells.typical.textContent = ms(typical);
        cells.times.textContent = (base / typical).toLocaleString(loc, {maximumFractionDigits: 1}) + "×";
        cells.same.textContent = eaSame(r.out, ref) ? w.yes : w.no;
      } catch (e) {
        cells.first.textContent = w.failed.replace("{error}", (e && e.name) || "Error");
      }
    }
    status.textContent = w.done; button.disabled = false;
  });
}
export default { render };
"""

BENCH_TEXT = {
    "en": {"note": "One network of 784, 512, 512 and 10 numbers, for 64 inputs at once, 6 runs in each way. Typical: the mean of runs 2 to 6.",
           "head": {"way": "Way", "here": "In this browser", "first": "First run", "typical": "Typical",
                    "times": "× JavaScript", "same": "Same answers"},
           "names": {"js": "JavaScript", "wasm": "WebAssembly", "webgpu": "WebGPU", "webnn": "WebNN"},
           "yes": "yes", "no": "no", "button": "Measure in this browser", "busy": "Measuring…",
           "start": "The numbers come from your own browser, on your own computer: press the button.",
           "done": "Done. Press again: are the numbers the same the second time?", "failed": "did not run ({error})"},
    "nl": {"note": "Eén netwerk van 784, 512, 512 en 10 getallen, voor 64 inputs tegelijk, 6 runs op elke manier. Gewoonlijk: het gemiddelde van run 2 tot 6.",
           "head": {"way": "Manier", "here": "In deze browser", "first": "Eerste run", "typical": "Gewoonlijk",
                    "times": "× JavaScript", "same": "Zelfde antwoorden"},
           "names": {"js": "JavaScript", "wasm": "WebAssembly", "webgpu": "WebGPU", "webnn": "WebNN"},
           "yes": "ja", "no": "nee", "button": "Meet in deze browser", "busy": "Bezig met meten…",
           "start": "De getallen komen uit je eigen browser, op je eigen computer: druk op de knop.",
           "done": "Klaar. Druk nog eens: zijn de getallen de tweede keer hetzelfde?", "failed": "draaide niet ({error})"},
}


class Bench(anywidget.AnyWidget):
    """The demo: what this browser has, and the same network timed in each way it has. Nothing leaves the page."""
    _esm = CORE_JS + BROWSER_JS + _RENDER_JS
    _css = r"""
.ea-bench { font-family: var(--ea-font-ui); color: var(--ea-ink); max-width: 40rem; }
.ea-bench table { border-collapse: collapse; font-size: 0.86rem; font-variant-numeric: tabular-nums; margin: 0.4rem 0; }
.ea-bench th { text-align: left; font-weight: 600; color: var(--ea-ink-2); border-bottom: 1px solid var(--ea-line); padding: 0.25rem 0.6rem 0.25rem 0; }
.ea-bench td { border-bottom: 1px solid var(--ea-line); padding: 0.3rem 0.6rem 0.3rem 0; }
.ea-bench td:first-child { font-weight: 600; }
.ea-bench .ea-muted { color: var(--ea-ink-2); font-size: 0.86rem; margin: 0.3rem 0; }
.ea-bench button { font: inherit; font-weight: 600; color: var(--ea-ink); background: var(--ea-page); border: 1px solid var(--ea-ink);
  border-radius: 6px; padding: 0.35rem 0.85rem; cursor: pointer; margin-top: 0.4rem; }
.ea-bench button:disabled { color: var(--ea-ink-3); border-color: var(--ea-line); cursor: default; }
.ea-bench button:focus-visible { outline: 2px solid var(--ea-ink); outline-offset: 2px; }
"""
    words = traitlets.Dict({}).tag(sync=True)
    locale = traitlets.Unicode("en-US").tag(sync=True)
    wasm = traitlets.Unicode("").tag(sync=True)
    sizes = traitlets.List([]).tag(sync=True)
    batch = traitlets.Int(1).tag(sync=True)
    runs = traitlets.Int(TIMES).tag(sync=True)
    seed = traitlets.Int(SEED).tag(sync=True)


def bench(lang: str) -> Bench:
    lang = _lang(lang)
    return Bench(words=BENCH_TEXT[lang], locale={"en": "en-US", "nl": "nl-NL"}[lang],
                 wasm=base64.b64encode(WASM).decode("ascii"), sizes=SIZES, batch=BATCH, runs=TIMES, seed=SEED)


# ======== drawing ===========================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _local(text_: str, lang: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_


def whole(n: float, lang: str) -> str:
    """A whole number with its thousands marked: 1,287, in Dutch 1.287."""
    return _local(f"{int(round(n)):,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 21.6, in Dutch 21,6."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


def _trimmed(text_: str, lang: str) -> str:
    """A number without zeros at the end of its decimals: 20.0 as 20, 0.10 as 0.1; 1,000 stays 1,000."""
    point = "," if _lang(lang) == "nl" else "."
    return text_.rstrip("0").rstrip(point) if point in text_ else text_


def amount(x: float, lang: str) -> str:
    """A number as the pictures write it: whole from 10,000 on, one decimal from 1, two below 1, and more where two
    would round it to 0; without zeros at the end: 20, 0.1, 119.2, 0.0017."""
    if abs(x) >= 10000:
        return whole(x, lang)
    if abs(x) >= 1:
        return _trimmed(number(x, lang, 1), lang)
    digits = 2
    while digits < 6 and x != 0 and round(abs(x), digits) == 0:
        digits += 1
    return _trimmed(number(x, lang, digits), lang)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


_HALO = ";paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", halo: bool = False, code: bool = False) -> str:
    """A text; with a halo, a line drawn before it stops short of the letters."""
    font = "font-family:var(--ea-font-code);" if code else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{font}font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre{_HALO if halo else ""}" '
            f'xml:space="preserve">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 1.5) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'


def _circle(x: float, y: float, r: float, style: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)") -> str:
    """A line from (x1, y1) to (x2, y2) with a head at the end."""
    length = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    bx, by = x2 - 5 * ux, y2 - 5 * uy
    head = (f'<path d="M{x2:.1f},{y2:.1f} L{bx - 3 * uy:.1f},{by + 3 * ux:.1f} L{bx + 3 * uy:.1f},{by - 3 * ux:.1f} Z" '
            f'style="fill:{stroke}"/>')
    return _line(x1, y1, bx, by, stroke, 1.2) + head


_INK = "fill:var(--ea-ink)"
_INK_2 = "fill:var(--ea-ink-2)"
_BOX = "fill:none;stroke:var(--ea-ink-2);stroke-width:1"
_PICKED = "fill:none;stroke:var(--ea-ink);stroke-width:1.6"
_PICKED_OFF = "fill:none;stroke:var(--ea-loss);stroke-width:1.6"
_HAS = "fill:var(--ea-ink-2)"
_HAS_NOT = "fill:none;stroke:var(--ea-ink-3);stroke-width:1"
_WARM = "fill:var(--ea-page);stroke:var(--ea-ink-2);stroke-width:1.2"
_TRACK = "fill:var(--ea-line)"


IDEA_TEXT = {
    "en": {"page": ["web", "page"], "chips": {"cpu": "CPU", "gpu": "GPU", "npu": "NPU"},
           "how": {"wasm": "compiled code", "webgpu": "compute shaders", "webnn": "a whole graph"},
           "system": "the system's ML layer",
           "alt": "A web page computes a model in three ways: WebAssembly runs compiled code on the CPU; WebGPU runs compute shaders on the GPU; WebNN hands a whole graph to the system's ML layer, which runs it on the CPU, the GPU or the NPU."},
    "nl": {"page": ["web-", "pagina"], "chips": {"cpu": "CPU", "gpu": "GPU", "npu": "NPU"},
           "how": {"wasm": "gecompileerde code", "webgpu": "compute shaders", "webnn": "een hele graaf"},
           "system": "de ML-laag van het systeem",
           "alt": "Een webpagina rekent een model op drie manieren uit: WebAssembly draait gecompileerde code op de CPU; WebGPU draait compute shaders op de GPU; WebNN geeft een hele graaf aan de ML-laag van het systeem, en deze laag draait de graaf op de CPU, de GPU of de NPU."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = [_rect(6, 46, 58, 46, _BOX, 3)]
    parts.append(_t(35, 66, w["page"][0], 9.5, 600, "var(--ea-ink)", "middle"))
    parts.append(_t(35, 78, w["page"][1], 9.5, 600, "var(--ea-ink)", "middle"))
    chip = {"cpu": 22, "gpu": 69, "npu": 116}
    for name in ("cpu", "gpu", "npu"):
        parts.append(_rect(276, chip[name] - 11, 48, 22, _BOX, 3))
        parts.append(_t(300, chip[name] + 4, w["chips"][name], 9.5, 600, "var(--ea-ink)", "middle"))
    rows = {"wasm": 22, "webgpu": 69, "webnn": 116}
    for name in ("wasm", "webgpu", "webnn"):
        y = rows[name]
        parts.append(_arrow(66, 69, 88, y))
        parts.append(_t(92, y - 2, NAMES[name], 9.5, 600, "var(--ea-ink)"))
        parts.append(_t(92, y + 10, w["how"][name], 8.5, 400, "var(--ea-ink-2)"))
    parts.append(_arrow(186, 22, 272, 22))
    parts.append(_arrow(186, 69, 272, 69))
    parts.append(_t(229, 133, w["system"], 8, 400, "var(--ea-ink-3)", "middle"))
    for name in ("cpu", "gpu", "npu"):
        parts.append(_arrow(186, 116, 272, chip[name] + (4 if name == "cpu" else 0), "var(--ea-ink-3)"))
    return _svg(142, w["alt"], parts)


# ======== the pictures of the learner's functions =============================================================================

YOURS_TEXT = {
    "en": {
        "pick": {"title": "Your choice of way",
                 "intro": "Your `pick_backend` with the order WebNN, WebGPU, WebAssembly, for five sorts of browsers. A dot means the browser has that way; the box is what your function picks.",
                 "names": {"chrome": "Chrome on Windows", "safari": "Safari on an iPhone", "firefox": "Firefox on Linux",
                           "trial": "Chrome, WebNN on", "old": "a browser of 2019"},
                 "heads": {"webnn": "WebNN", "webgpu": "WebGPU", "wasm": "Wasm", "pick": "picks"},
                 "picks": {"webnn": "WebNN", "webgpu": "WebGPU", "wasm": "WebAssembly", "none": "none"},
                 "none": "Your `pick_backend` gives no name for these browsers yet.",
                 "right": "Every browser computes the model: two get WebGPU, one gets WebNN, and two fall back to WebAssembly, which every browser of the last years has.",
                 "off": "For {name}, your function gives {got}, and it should give {want}.",
                 "alt": "Five browsers in rows and the ways WebNN, WebGPU and WebAssembly in columns, with a dot where the browser has the way; a box marks the way your function picks, and the last column names it."},
        "download": {"title": "Your wait for the first answer",
                     "intro": "Your `first_answer_seconds` for three models on three connections, on a log scale: the digit reader in FP32, the image model in INT8 and Qwen3-0.6B in INT4. The model comes over the network the first time.",
                     "names": {"reader": "digit reader, {mb} MB", "image": "image model, {mb} MB", "qwen": "Qwen3-0.6B, {mb} MB"},
                     "links": {"phone": "phone network, 20 Mbit/s", "home": "at home, 100 Mbit/s", "fiber": "fiber, 1,000 Mbit/s"},
                     "unit": "seconds until the first answer",
                     "none": "Your `first_answer_seconds` gives no number for these models yet.",
                     "right": "On a phone network, the first answer of Qwen3-0.6B comes after 119.2 seconds: two minutes of download for a token of 25 ms. The digit reader is there within a tenth of a second on every connection.",
                     "off": "For the {name} on {link}, your function gives {got}, and it should give {want}.",
                     "alt": "Nine bars on a log scale with the seconds until the first answer of the digit reader, the image model and Qwen3-0.6B, on a phone network, at home and on fiber, as your function gives them."},
        "typical": {"title": "Your typical time",
                    "intro": "Your `typical_ms` for made-up runs of one network in three ways, on a log scale. The open dot is the first run; the line is what your function gives.",
                    "unit": "ms for a run",
                    "first": "first run",
                    "none": "Your `typical_ms` gives no number for these runs yet.",
                    "right": "Without the first run, WebGPU takes 2.5 ms and WebNN 1.2 ms: five and ten times as fast as WebAssembly with 12.2 ms. With the first run in the mean, WebGPU would take 37.1 ms and look slower than WebAssembly.",
                    "off": "For {name}, your function gives {got}, and it should give {want}.",
                    "alt": "Three rows of six dots on a log scale, the made-up runs of one network in WebAssembly, WebGPU and WebNN, with the first run as an open dot and a line at the typical time your function gives."},
    },
    "nl": {
        "pick": {"title": "Jouw keuze van manier",
                 "intro": "Je `pick_backend` met de volgorde WebNN, WebGPU, WebAssembly, voor vijf soorten browsers. Een stip betekent dat de browser deze manier heeft; het kader is wat je functie kiest.",
                 "names": {"chrome": "Chrome op Windows", "safari": "Safari op een iPhone", "firefox": "Firefox op Linux",
                           "trial": "Chrome, WebNN aan", "old": "een browser uit 2019"},
                 "heads": {"webnn": "WebNN", "webgpu": "WebGPU", "wasm": "Wasm", "pick": "kiest"},
                 "picks": {"webnn": "WebNN", "webgpu": "WebGPU", "wasm": "WebAssembly", "none": "geen"},
                 "none": "Je `pick_backend` geeft nog geen naam voor deze browsers.",
                 "right": "Elke browser rekent het model uit: twee krijgen WebGPU, één krijgt WebNN, en twee vallen terug op WebAssembly, dat elke browser van de laatste jaren heeft.",
                 "off": "Voor {name} geeft je functie {got}, en het moet {want} zijn.",
                 "alt": "Vijf browsers in de rijen en de manieren WebNN, WebGPU en WebAssembly in de kolommen, met een stip waar de browser deze manier heeft; een kader markeert de manier die je functie kiest, en de laatste kolom noemt de manier."},
        "download": {"title": "Jouw wachttijd tot het eerste antwoord",
                     "intro": "Je `first_answer_seconds` voor drie modellen op drie verbindingen, op een logschaal: de digit reader in FP32, het beeldmodel in INT8 en Qwen3-0.6B in INT4. De eerste keer komt het model over het netwerk.",
                     "names": {"reader": "digit reader, {mb} MB", "image": "beeldmodel, {mb} MB", "qwen": "Qwen3-0.6B, {mb} MB"},
                     "links": {"phone": "mobiel netwerk, 20 Mbit/s", "home": "thuis, 100 Mbit/s", "fiber": "glasvezel, 1.000 Mbit/s"},
                     "unit": "seconden tot het eerste antwoord",
                     "none": "Je `first_answer_seconds` geeft nog geen getal voor deze modellen.",
                     "right": "Op een mobiel netwerk komt het eerste antwoord van Qwen3-0.6B na 119,2 seconden: twee minuten downloaden voor een token van 25 ms. De digit reader is er op elke verbinding binnen een tiende seconde.",
                     "off": "Voor de {name} op {link} geeft je functie {got}, en het moet {want} zijn.",
                     "alt": "Negen balken op een logschaal met de seconden tot het eerste antwoord van de digit reader, het beeldmodel en Qwen3-0.6B, op een mobiel netwerk, thuis en op glasvezel, volgens je functie."},
        "typical": {"title": "Jouw gewone tijd",
                    "intro": "Je `typical_ms` voor verzonnen runs van één netwerk op drie manieren, op een logschaal. De open stip is de eerste run; de lijn is wat je functie geeft.",
                    "unit": "ms per run",
                    "first": "eerste run",
                    "none": "Je `typical_ms` geeft nog geen getal voor deze runs.",
                    "right": "Zonder de eerste run duurt WebGPU 2,5 ms en WebNN 1,2 ms: vijf en tien keer zo snel als WebAssembly met 12,2 ms. Met de eerste run in het gemiddelde zou WebGPU 37,1 ms duren en trager lijken dan WebAssembly.",
                    "off": "Voor {name} geeft je functie {got}, en het moet {want} zijn.",
                    "alt": "Drie rijen van zes stippen op een logschaal, de verzonnen runs van één netwerk in WebAssembly, WebGPU en WebNN, met de eerste run als open stip en een lijn bij de gewone tijd die je functie geeft."},
    },
}


_STOPPED = object()   # what _call gives for a function that stopped with an error


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make_):
    """make_() within a time limit; _STOPPED when it stops with an error or runs out of time."""
    try:
        return check.with_time_limit(make_, PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _real(v):
    """v as a float when it is one finite number (not a bool), else None."""
    if isinstance(v, bool):
        return None
    if hasattr(v, "item") and not isinstance(v, (int, float)):
        try:
            v = v.item()
        except (ValueError, TypeError, AttributeError, RuntimeError, NotImplementedError):
            return None
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


def _code_number(v) -> str:
    """A value the way code writes it, a number rounded to 10 figures: 23.865, not 23.865000000000002."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) < 10 ** 30:
        return str(v)
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r)) + ".0"
    return f"{r:.10g}"


def _shown(v) -> str:
    text_ = _code_number(v)
    if len(text_) > 80:
        text_ = text_[:77] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _closing(w, said) -> str:
    return _note(said, _UI if said == w["right"] else _LOSS_UI)


def _numbers(seen, calls: list):
    """The learner's numbers for `calls`, as floats, and what the function gave; None when any is not one finite
    number."""
    fn = _fn(seen)
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in calls]) if fn else _STOPPED
    if not isinstance(got, list):
        return None, got
    values = [_real(v) for v in got]
    return (None, got) if any(v is None for v in values) else (values, got)


def pick_calls() -> list:
    return [(key, (list(ORDER), dict(has))) for key, has in BROWSERS]


def pick_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["pick"]
    pairs = pick_calls()
    fn = _fn(seen)
    got = _call(lambda: [fn(*copy.deepcopy(c)) for _, c in pairs]) if fn else _STOPPED
    if not isinstance(got, list) or not all(isinstance(g, str) for g in got):
        return _none(w)
    col = {"webnn": 150, "webgpu": 196, "wasm": 242}
    parts = [_t(col[k], 12, w["heads"][k], 8.5, 600, "var(--ea-ink-2)", "middle") for k in BACKENDS]
    parts.append(_t(265, 12, w["heads"]["pick"], 8.5, 600, "var(--ea-ink-2)"))
    said = None
    for i, (key, (order, has)) in enumerate(pairs):
        y = 32 + i * 24
        want = pick_backend(order, has)
        mine = got[i]
        off = mine != want
        parts.append(_t(6, y + 4, w["names"][key], 9.5, 600, "var(--ea-ink)"))
        for k in BACKENDS:
            parts.append(_circle(col[k], y, 4, _HAS if has[k] else _HAS_NOT))
            if mine == k:
                parts.append(_rect(col[k] - 18, y - 9, 36, 18, _PICKED_OFF if off else _PICKED, 4))
        shown = w["picks"].get(mine, mine if len(mine) <= 12 else mine[:11] + "…")
        parts.append(_t(265, y + 4, shown, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)"))
        if off and said is None:
            said = w["off"].format(name=w["names"][key], got=_shown(mine), want=_shown(want))
    height = 32 + 24 * len(pairs) - 8
    body = _note(w["intro"]) + _svg(height, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


def download_calls() -> list:
    return [((m, n), (MODEL_MB[m], MBIT[n], ANSWER_MS[m])) for m in MODELS for n in LINKS]


_LOW, _HIGH = -3, 3            # the log scale of exercise 2: from 0.001 to 1,000 seconds


def download_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["download"]
    pairs = download_calls()
    values, got = _numbers(seen, [c for _, c in pairs])
    if values is None:
        return _none(w)
    left, wide = 120, 162

    def x_of(s):
        return left + (min(max(math.log10(max(s, 1e-9)), _LOW), _HIGH) - _LOW) / (_HIGH - _LOW) * wide

    parts, said = [], None
    for e in range(_LOW, _HIGH + 1):
        x = x_of(10 ** e)
        parts.append(_line(x, 4, x, 218, "var(--ea-line)", 0.6))
    for i, m in enumerate(MODELS):
        y = 6 + i * 72
        parts.append(_t(6, y + 8, w["names"][m].format(mb=amount(MODEL_MB[m], lang)), 9, 600, "var(--ea-ink)"))
        for j, n in enumerate(LINKS):
            k = i * len(LINKS) + j
            yy = y + 16 + j * 18
            want = first_answer_seconds(*pairs[k][1])
            off = not _close(values[k], want)
            parts.append(_t(6, yy + 9, w["links"][n], 8, 400, "var(--ea-ink-2)"))
            parts.append(_rect(left, yy, x_of(values[k]) - left, 11, "fill:var(--ea-loss)" if off else _INK_2, 1))
            label = amount(values[k], lang) if -1e6 < values[k] < 1e6 else _code_number(got[k])
            if len(label) > 9:
                label = label[:8] + "…"
            parts.append(_t(min(x_of(values[k]) + 4, 326 - 5.2 * len(label)), yy + 9, label, 8.5, 600,
                            "var(--ea-loss-text)" if off else "var(--ea-ink)"))
            if off and said is None:
                said = w["off"].format(name=w["names"][m].format(mb=amount(MODEL_MB[m], lang)).split(",")[0],
                                       link=w["links"][n].split(",")[0], got=_shown(got[k]), want=_shown(want))
    for e in range(_LOW, _HIGH + 1):
        parts.append(_t(x_of(10 ** e), 230, amount(10 ** e, lang), 8, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(left, 244, w["unit"], 8.5, 600, "var(--ea-ink-2)"))
    body = _note(w["intro"]) + _svg(250, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


def typical_calls() -> list:
    return [(k, (list(RUNS[k]),)) for k in RUN_ORDER]


def typical_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["typical"]
    pairs = typical_calls()
    values, got = _numbers(seen, [c for _, c in pairs])
    if values is None:
        return _none(w)
    left, wide = 92, 200

    def x_of(ms):
        return left + (min(max(math.log10(max(ms, 1e-9)), -0.3), 2.5) + 0.3) / 2.8 * wide

    parts, said = [], None
    for tick in (1, 10, 100):
        parts.append(_line(x_of(tick), 4, x_of(tick), 120, "var(--ea-line)", 0.6))
        parts.append(_t(x_of(tick), 132, amount(tick, lang), 8, 400, "var(--ea-ink-3)", "middle"))
    for i, (k, (runs,)) in enumerate(pairs):
        y = 22 + i * 38
        want = typical_ms(runs)
        off = not _close(values[i], want)
        parts.append(_t(6, y + 4, NAMES[k], 9.5, 600, "var(--ea-ink)"))
        for n, ms in enumerate(runs):
            parts.append(_circle(x_of(ms), y, 3.2, _WARM if n == 0 else _HAS))
        if i == 0:
            parts.append(_t(x_of(runs[0]), y - 8, w["first"], 7.5, 400, "var(--ea-ink-3)", "middle"))
        mark = x_of(values[i])
        stroke = "var(--ea-loss)" if off else "var(--ea-ink)"
        parts.append(_line(mark, y - 9, mark, y + 9, stroke, 1.6))
        label = amount(values[i], lang) if -1e6 < values[i] < 1e6 else _code_number(got[i])
        if len(label) > 9:
            label = label[:8] + "…"
        label += " ms"
        parts.append(_t(mark, y + 21, label, 8.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", "middle",
                        halo=True))
        if off and said is None:
            said = w["off"].format(name=NAMES[k], got=_shown(got[i]), want=_shown(want))
    parts.append(_t(left, 146, w["unit"], 8.5, 600, "var(--ea-ink-2)"))
    body = _note(w["intro"]) + _svg(152, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the exercises =======================================================================================================

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Can you replace it with your own code?",
                nl="Er staat nog een `...` in je code. Kun je de `...` vervangen door je eigen code?")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _same(a, b) -> bool:
    """The same number within one part in a billion, or the same value."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


def _pick(test: str) -> str:
    return ("def pick_backend(order, available):\n"
            "    for name in order:\n"
            f"        if {test}:\n"
            "            return name\n"
            "    return \"none\"\n")


_P_START = ("def pick_backend(order, available):\n"
            "    for name in order:\n"
            "        ...\n"
            "    return \"none\"\n")
_P = _pick("available[name]")
_P_FIRST = _pick("name")
_P_NOT = _pick("not available[name]")
_P_LAST = ("def pick_backend(order, available):\n"
           "    choice = \"none\"\n"
           "    for name in order:\n"
           "        if available[name]:\n"
           "            choice = name\n"
           "    return choice\n")


def _download(line: str) -> str:
    return ("def first_answer_seconds(megabytes, mbit_per_second, answer_ms):\n"
            f"    download = {line}\n"
            "    return download + answer_ms / 1000\n")


_D_START = _download("...")
_D = _download("megabytes * 8 / mbit_per_second")
_D_BITS = _download("megabytes / mbit_per_second")
_D_BYTES = _download("megabytes / 8 / mbit_per_second")
_D_FLIPPED = _download("mbit_per_second / (megabytes * 8)")
_D_MS = _download("megabytes * 8 / mbit_per_second / 1000")


def _typical(line: str) -> str:
    return ("def typical_ms(times):\n"
            f"    rest = {line}\n"
            "    total = 0\n"
            "    for t in rest:\n"
            "        total = total + t\n"
            "    return total / len(rest)\n")


_T_START = _typical("...")
_T = _typical("times[1:]")
_T_ALL = _typical("times")
_T_LAST = _typical("times[:-1]")
_T_TWO = _typical("times[2:]")
_T_SECOND = _typical("times[1:2]")

_PICK_CALL = (["webnn", "webgpu", "wasm"], {"webnn": False, "webgpu": True, "wasm": True})
_DOWNLOAD_CALL = (298, 100, 25)
_TYPICAL_CALL = ([180.0, 2.0, 3.0, 2.5, 2.5],)

EXERCISES = {
    "pick": FunctionBox(
        name="pick",
        function="pick_backend",
        start=_P_START,
        solution=_P,
        show=_shown,
        compare=_same,
        visible=[_PICK_CALL],
        hidden=[c for _, c in pick_calls()] + [
            (["wasm", "webgpu"], {"webnn": True, "webgpu": True, "wasm": True}),
            (["webgpu", "wasm"], {"webnn": True, "webgpu": False, "wasm": False}),
            (["webgpu"], {"webgpu": True}),
            ([], {"webnn": True}),
        ],
        first=[_DOTS],
        picture=pick_picture,
        mistakes=[
            Mistake("first", wrong=_P_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: that picks the first name of the list, whether the browser has it or not. Where does your test look in `available`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kies je de eerste naam van de lijst, of de browser deze manier nu heeft of niet. Waar kijkt je test in `available`?"),
            Mistake("not", wrong=_P_NOT,
                    en="`{call}` gives {got}, and it should give {want}: that picks the first way the browser does not have. Which way should your test let through?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kies je de eerste manier die de browser niet heeft. Welke manier moet je test doorlaten?"),
            Mistake("last", wrong=_P_LAST,
                    en="`{call}` gives {got}, and it should give {want}: that keeps the last way the browser has, the one you least want. Can the function give its answer at the first way that is there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo houd je de laatste manier uit de lijst met een stip, en juist deze manier wil je het minst. Kan de functie antwoorden bij de eerste manier die er is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with two lines: a test whether the browser has `name`, and under it the line that gives `name` back.",
                      "nl": "Vervang de `...` door twee regels: een test of de browser `name` heeft, en daaronder een regel met `return` voor `name`."},
            "arguments": {"en": "The check calls `{call}`, with a list and a dict, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(order, available)`?",
                          "nl": "De check roept `{call}` aan, met een lijst en een dict, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(order, available)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test hold only for a way the browser has?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je test alleen voor een manier die de browser heeft?"},
            "almost": {"en": "Right for this browser. But `{call}` gives {got}, and it should give {want}. Does your function look in `available`, and give no fixed name?",
                       "nl": "Goed voor deze browser. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijkt je functie in `available`, en geeft de functie geen vaste naam?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still have its two lines with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Staan de twee regels met `return` er nog?"},
            "correct": {"en": "Right in all {n} cases. This browser has no WebNN, so it gets WebGPU, the next way of the list. In the picture: which browsers fall back to WebAssembly?",
                        "nl": "Goed in alle {n} gevallen. Deze browser heeft geen WebNN, dus krijgt de browser WebGPU, de volgende manier van de lijst. In het plaatje: welke browsers vallen terug op WebAssembly?"},
        },
    ),
    "download": FunctionBox(
        name="download",
        function="first_answer_seconds",
        start=_D_START,
        solution=_D,
        show=_shown,
        compare=_same,
        visible=[_DOWNLOAD_CALL],
        hidden=[c for _, c in download_calls()] + [(0, 100, 5), (1, 8, 0), (1000, 1000, 1000)],
        first=[_DOTS],
        picture=download_picture,
        mistakes=[
            Mistake("bits", wrong=_D_BITS,
                    en="`{call}` gives {got}, and it should give {want}: that counts the MB as Mbit. A connection gives Mbit a second: how many bits go into a byte?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de MB als Mbit. Een verbinding geeft Mbit per seconde: hoeveel bits gaan er in een byte?"),
            Mistake("bytes", wrong=_D_BYTES,
                    en="`{call}` gives {got}, and it should give {want}: that divides the MB by 8. Is a MB more bits or fewer?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo deel je de MB door 8. Is een MB meer bits of minder?"),
            Mistake("flipped", wrong=_D_FLIPPED,
                    en="`{call}` gives {got}, and it should give {want}: that divides the speed by the bits. Does a bigger model take more seconds or fewer?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo deel je de snelheid door de bits. Kost een groter model meer seconden of minder?"),
            Mistake("ms", wrong=_D_MS,
                    en="`{call}` gives {got}, and it should give {want}: that divides the seconds by 1000. Bits divided by bits a second: what does that give already?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo deel je de seconden door 1000. Bits gedeeld door bits per seconde: wat geeft dat al?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the seconds of the download: the model in Mbit, divided by the Mbit a second of the connection.",
                      "nl": "Vervang de `...` door de seconden van de download: het model in Mbit, gedeeld door de Mbit per seconde van de verbinding."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(megabytes, mbit_per_second, answer_ms)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(megabytes, mbit_per_second, answer_ms)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you turn the MB into Mbit, and divide by the Mbit a second?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Maak je van de MB Mbit, en deel je door de Mbit per seconde?"},
            "almost": {"en": "Right for Qwen3-0.6B at home. But `{call}` gives {got}, and it should give {want}. Does `download` come from `megabytes` and `mbit_per_second`, and not from a fixed number?",
                       "nl": "Goed voor Qwen3-0.6B thuis. Maar `{call}` geeft {got}, en het moet {want} zijn. Komt `download` uit `megabytes` en `mbit_per_second`, en niet uit een vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return download + answer_ms / 1000`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return download + answer_ms / 1000`?"},
            "correct": {"en": "Right in all {n} cases. The 298 MB are 2,384 Mbit: 23.84 seconds at 100 Mbit/s, and then 0.025 seconds for the answer. In the picture: on which connection does the image model take more than a second?",
                        "nl": "Goed in alle {n} gevallen. De 298 MB zijn 2.384 Mbit: 23,84 seconden bij 100 Mbit/s, en dan 0,025 seconde voor het antwoord. In het plaatje: op welke verbinding duurt het beeldmodel langer dan een seconde?"},
        },
    ),
    "typical": FunctionBox(
        name="typical",
        function="typical_ms",
        start=_T_START,
        solution=_T,
        show=_shown,
        compare=_same,
        visible=[_TYPICAL_CALL],
        hidden=[c for _, c in typical_calls()] + [([5.0, 1.0],), ([7.0, 2.0, 4.0],), ([100.0, 10.0, 10.0, 10.0],),
                                                  ([3, 4, 5, 6],)],
        first=[_DOTS],
        picture=typical_picture,
        mistakes=[
            Mistake("all", wrong=_T_ALL,
                    en="`{call}` gives {got}, and it should give {want}: that counts the first run, which gets everything ready. Which runs show how fast a run usually is?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de eerste run mee, en de eerste run zet alles klaar. Welke runs laten zien hoe snel een run gewoonlijk is?"),
            Mistake("last", wrong=_T_LAST,
                    en="`{call}` gives {got}, and it should give {want}: that leaves out the last run and keeps the first. Which run is the one that gets everything ready?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo laat je de laatste run weg en houd je de eerste. Welke run zet alles klaar?"),
            Mistake("two", wrong=_T_TWO,
                    en="`{call}` gives {got}, and it should give {want}: that leaves out the first two runs. Is the second run a normal run already?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo laat je de eerste twee runs weg. Is de tweede run al een gewone run?"),
            Mistake("second", wrong=_T_SECOND,
                    en="`{call}` gives {got}, and it should give {want}: that keeps only the second run. Which runs come after the first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo houd je alleen de tweede run. Welke runs komen na de eerste?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with every run after the first one.",
                      "nl": "Vervang de `...` door elke run na de eerste."},
            "arguments": {"en": "The check calls `{call}`, with one list, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(times)`?",
                          "nl": "De check roept `{call}` aan, met één lijst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(times)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `rest` hold every run after the first, and only those?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `rest` elke run na de eerste, en verder niets?"},
            "almost": {"en": "Right for these five runs. But `{call}` gives {got}, and it should give {want}. Does `rest` come from `times`, and not from a fixed list?",
                       "nl": "Goed voor deze vijf runs. Maar `{call}` geeft {got}, en het moet {want} zijn. Komt `rest` uit `times`, en niet uit een vaste lijst?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total / len(rest)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return total / len(rest)`?"},
            "correct": {"en": "Right in all {n} cases. Without the first run of 180 ms, the four runs give 10.0 ms together: 2.5 ms each. In the picture: which way looks slowest if you count the first run?",
                        "nl": "Goed in alle {n} gevallen. Zonder de eerste run van 180 ms geven de vier runs samen 10,0 ms: 2,5 ms per run. In het plaatje: welke manier lijkt het traagst als je de eerste run meetelt?"},
        },
    ),
}

# The lesson is done when these are correct. "cache" is the choice question at the end.
REQUIRED = ["pick", "download", "typical", "cache"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("pick", _P_START, "empty", None),
    ("pick", "", "empty", None),
    ("pick", _P, "correct", None),
    ("pick", _pick("available[name] == True"), "correct", None),
    ("pick", _pick("available[name] and True"), "correct", None),
    ("pick", _P_FIRST, "wrong", "first"),
    ("pick", _P_NOT, "wrong", "not"),
    ("pick", _P_LAST, "wrong", "last"),
    ("pick", "def pick_backend(order, available):\n    return \"webgpu\"\n", "almost", None),
    ("pick", _pick("availble[name]"), "error", None),
    ("pick", _pick("available[\"wasm\"]"), "wrong", None),
    ("pick", _P.replace("(order, available)", "(order)"), "error", "arguments"),
    ("pick", _P.replace("            return name\n", "            found = name\n").replace("    return \"none\"\n", ""),
     "wrong", "no-return"),
    ("pick", _P.replace("            return name\n", "            print(name)\n").replace("    return \"none\"\n", ""),
     "wrong", "prints"),
    ("pick", _P.replace("    return \"none\"\n", "    extra = ...\n    return \"none\"\n"), "wrong", "dots-left"),
    ("pick", "x = 1\n", "wrong", "no-function"),
    ("download", _D_START, "empty", None),
    ("download", "", "empty", None),
    ("download", _D, "correct", None),
    ("download", _download("8 * megabytes / mbit_per_second"), "correct", None),
    ("download", _download("megabytes / (mbit_per_second / 8)"), "correct", None),
    ("download", _D_BITS, "wrong", "bits"),
    ("download", _D_BYTES, "wrong", "bytes"),
    ("download", _D_FLIPPED, "wrong", "flipped"),
    ("download", _D_MS, "wrong", "ms"),
    ("download", _download("23.84"), "almost", None),
    ("download", _download("megabyte * 8 / mbit_per_second"), "error", None),
    ("download", _download("megabytes * 8 * mbit_per_second"), "wrong", None),
    ("download", _D.replace("(megabytes, mbit_per_second, answer_ms)", "(megabytes, mbit_per_second)"), "error",
     "arguments"),
    ("download", _D.replace("    return download", "    seconds = download"), "wrong", "no-return"),
    ("download", _D.replace("    return download + answer_ms / 1000", "    print(download + answer_ms / 1000)"), "wrong",
     "prints"),
    ("download", _D.replace("    return download", "    extra = ...\n    return download"), "wrong", "dots-left"),
    ("download", "x = 1\n", "wrong", "no-function"),
    ("typical", _T_START, "empty", None),
    ("typical", "", "empty", None),
    ("typical", _T, "correct", None),
    ("typical", _typical("times[1:len(times)]"), "correct", None),
    ("typical", _typical("list(times[1:])"), "correct", None),
    ("typical", _T_ALL, "wrong", "all"),
    ("typical", _T_LAST, "wrong", "last"),
    ("typical", _T_TWO, "wrong", "two"),
    ("typical", _T_SECOND, "wrong", "second"),
    ("typical", "def typical_ms(times):\n    return 2.5\n", "almost", None),
    ("typical", _typical("time[1:]"), "error", None),
    ("typical", _typical("times[:1]"), "wrong", None),
    ("typical", _T.replace("(times)", "()"), "error", "arguments"),
    ("typical", _T.replace("    return total / len(rest)", "    mean = total / len(rest)"), "wrong", "no-return"),
    ("typical", _T.replace("    return total / len(rest)", "    print(total / len(rest))"), "wrong", "prints"),
    ("typical", _T.replace("    return total", "    extra = ...\n    return total"), "wrong", "dots-left"),
    ("typical", "x = 1\n", "wrong", "no-function"),
]
