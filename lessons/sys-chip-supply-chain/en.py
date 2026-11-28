# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-chip-supply-chain. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-chip-supply-chain", "en")
    C = L.checks   # the chain of an AI GPU as a graph, the demo, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en) and [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_peak():
    quick_peak = L.choice(
        "quick-peak",
        question="An NPU has a systolic array of 128 by 128 cells, and its clock gives a billion ticks per second. What is its peak?",
        options={
            "half": "About 16 TOPS: one operation per cell at each tick",
            "right": "About 33 TOPS: 2 operations per cell at each tick",
            "tick": "32,768 operations: 2 for each of 16,384 cells",
            "sum": "About 0.5 TOPS: 128 + 128 = 256 cells, each doing 2 operations at a billion ticks per second",
        },
        correct="right",
        why={
            "right": "2 × 128 × 128 = 32,768 operations per tick, times a billion ticks per second: 32,768 billion operations per second, about 33 TOPS. This lesson is about who can make such chips.",
            "half": "Each cell multiplies and adds at every tick. How many operations is that per cell? See [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en).",
            "tick": "That is what the array does in one tick. How many ticks does its clock give per second? See [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en).",
            "sum": "The cells form a grid, rows by columns, and 128 + 128 counts only one row and one column. How many cells does a grid of 128 by 128 have? See [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en).",
        },
    )
    quick_peak
    return (quick_peak,)


@app.cell(hide_code=True)
def quick_check_reach():
    quick_reach = L.choice(
        "quick-reach",
        question='`graph = {"A": ["B"], "B": ["C"], "C": [], "D": ["A"]}` is a directed graph: the list of each node holds the nodes its arrows point to. Which nodes can you reach from A along the arrows?',
        options={
            "near": "Only B: the one node in the list of A",
            "all": "A, B, C and D: all four are joined by arrows",
            "right": "B and C: from A to B, and from B on to C",
            "back": "B, C and D: D has an arrow to A, and an arrow can be walked both ways",
        },
        correct="right",
        why={
            "right": "From A an arrow goes to B, and from B one goes to C; C points nowhere. D points to A, and no arrow leads from A to D. In this lesson, a part reaches a chip only along such arrows.",
            "near": "B is one arrow away from A. Can you walk on from B? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "all": "D is joined to A by an arrow, but which way does that arrow point? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
            "back": "In a directed graph, an arrow goes one way only, like following someone on a social network. Which way does the arrow between D and A point? See [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en).",
        },
    )
    quick_reach
    return (quick_reach,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Every chip of [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en) has to be made somewhere, and the most advanced ones are made in very few places. A handful of companies design AI chips, one company in the Netherlands builds the machines that print their smallest patterns, and one company in Taiwan makes nearly all of them. When one of these links stops, every AI lab in the world waits, however much money it has. And a chip is only useful with software: the software around NVIDIA's GPUs keeps customers as strongly as the chips do. This lesson draws the chain as a graph, as in [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en), and lets a search find the links that everything hangs on.

    **An everyday example.** A town has ten bakeries, and all of them buy their flour from one mill. Ten bakeries look like plenty of choice. When the mill burns down, all ten stop baking on the same day.
    """)
    return


@app.cell(hide_code=True)
def predict_taiwan():
    guess_taiwan = L.guess(
        "taiwan",
        question="The most advanced chips are made with transistors smaller than 10 nm. In 2019, how much of the world's capacity to make such chips was in Taiwan, do you think?",
        options={
            "quarter": "About 25%, like each of the other large chip countries",
            "half": "About 50%",
            "right": "About 92%",
            "all": "About 99%: no other country could make them at all",
        },
        reveal="**About 92%**, according to a report of the Boston Consulting Group and the Semiconductor Industry Association from 2021, and almost all of it at TSMC. Nearly every advanced chip in the world came from one company on one island. The idea below shows where else the chain is that narrow.",
    )
    guess_taiwan
    return (guess_taiwan,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Many hands, few companies.** NVIDIA's H100 holds 80 billion transistors on 814 mm<sup>2</sup> of silicon, next to stacks of HBM. Before it ends up in a server, it passes through many hands: a company that designs it, machines that print its patterns onto silicon, a factory that makes it, makers of memory, and a plant that packs chip and memory together. All the companies and steps from design to finished chip are the **chip supply chain**.

        **Fabless and foundry.** NVIDIA and AMD design their chips but make none themselves: they are **fabless**. A **foundry** makes chips that others designed. For the most advanced chips, that is almost always TSMC, in Taiwan. The H100 and the B200 of NVIDIA are made there, and AMD has its GPUs for AI made there too.

        **EUV.** The smallest patterns on a chip are printed with **EUV lithography**: extreme ultraviolet light, with a wavelength of 13.5 nm, shines through a mask with the pattern onto the silicon. One company in the world makes EUV machines: ASML, in Veldhoven in the Netherlands. A machine costs about 170 million euros; the newest kind, High-NA, about 350 million.

        **Advanced packaging.** A GPU needs its HBM close by, with thousands of short wires in between. **Advanced packaging** puts several chips side by side or on top of each other in one package, with far more and far shorter connections than a circuit board can give. For the H100, TSMC places the GPU chip and its stacks of HBM side by side on a thin slab of silicon: CoWoS, chip on wafer on substrate. In 2023, TSMC could make only about 80% of the CoWoS its customers asked for. The shortage of AI chips that year was in the packaging more than in the chips.

        **Memory.** Three companies make almost all HBM: SK hynix and Samsung in South Korea, and Micron in the United States. In 2024, SK hynix made about half of it.

        **The software around it.** A chip is only useful with software. NVIDIA brought out CUDA, its platform for programming its GPUs, in 2006. Since then, libraries for matrix multiplication, convolution and attention have grown around it, along with the code and the habits of researchers, and PyTorch runs on top of them. **ROCm** is AMD's counterpart, since 2016: PyTorch has a version for it, in which the device is still called `"cuda"`, so the same code runs. **XLA**, short for accelerated linear algebra, is a compiler of Google, since 2017, that turns a whole computation into code for TPUs, GPUs and CPUs; JAX uses it, and PyTorch uses it on TPUs. Software binds customers as strongly as chips do: moving to another chip means checking that every library runs on it, and runs as fast.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **The chain as a graph.** In the picture, the chain is a directed graph, as in [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en): each company or step is a node, and an arrow from A to B means that what A makes goes on to B. Three starts stand for what every GPU needs: a design, the EUV machines that print it, and HBM. From a start, the arrows go to the companies that make it. A GPU can be made as long as every start still reaches the GPU along the arrows. A node whose loss leaves a start without a path is a weak link: one failure there stops the whole chain. To find the weak links, take each node away in turn and search from every start.

        ### New words and symbols

        | Word or symbol | Say it | What it means | In code |
        |---|---|---|---|
        | **chip supply chain** | | all the companies and steps from the design of a chip to the finished chip | `CHAIN` |
        | **fabless** | "FAB-less" | a company that designs chips and has others make them | |
        | **foundry** | "FOUN-dree" | a factory that makes chips for the companies that design them | |
        | **EUV lithography** | "E U V lith-OG-ruh-fee" | printing the smallest patterns of a chip with extreme ultraviolet light of 13.5 nm | |
        | **advanced packaging** | | putting several chips side by side or on top of each other in one package, with many short connections | |
        | **ROCm** | "rock M" | AMD's software for programming its GPUs, the counterpart of CUDA | |
        | **XLA** | "X L A" | a compiler of Google that turns a whole computation into code for TPUs, GPUs and CPUs | |
        """),
        L.watch_out("Names such as 4N or 3 nm stand for a generation of a factory's process, and no longer match the size of any part of the transistor. Compare them only within one company."),
        L.watch_out("A second factory removes a weak link only when it needs nothing the first one needs. TSMC's factory in Arizona has made chips of its 4 nm family since late 2024, with EUV machines from ASML, like every factory for such chips."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To find the weak links of a supply chain:

    1. Make a node for each company or step, with an arrow to where its product goes on.
    2. Add a start for each thing every chip needs, with arrows to the companies that make it.
    3. Take one node away, and search from every start with breadth-first search, skipping that node.
    4. When a start no longer reaches the chip, the node you took away is a weak link.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    The cell writes the chain of the picture as a dict of lists, as in [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en): the list of each node holds the nodes its arrows point to. Then, from each start, it follows the first arrow of every node until it reaches a node without arrows, and prints the path. Run the cell.
    """)
    return


@app.cell
def example_paths():
    CHAIN = {
        "design": ["NVIDIA", "AMD"],
        "EUV": ["ASML"],
        "HBM": ["SK hynix", "Samsung", "Micron"],
        "NVIDIA": ["TSMC"],
        "AMD": ["TSMC"],
        "ASML": ["TSMC"],
        "SK hynix": ["CoWoS"],
        "Samsung": ["CoWoS"],
        "Micron": ["CoWoS"],
        "TSMC": ["CoWoS"],
        "CoWoS": ["GPU"],
        "GPU": [],
    }
    for start in ["design", "EUV", "HBM"]:
        node = start
        path = [node]
        while len(CHAIN[node]) > 0:
            node = CHAIN[node][0]                  # follow the first arrow
            path.append(node)
        print(path)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Every start reaches the GPU: design through NVIDIA and TSMC, EUV through ASML and TSMC, HBM through SK hynix. All three paths pass through CoWoS, and two of them through TSMC. The first arrow is only one way: a design can also go through AMD, and HBM through Samsung or Micron. Whether a start still gets through without a node takes a search over every way, in Exercise 2.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_suppliers():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Who delivers to whom

        In `CHAIN`, the list of each node holds its customers: the nodes its arrows point to. `suppliers(graph, node)` should give back the suppliers of `node`: every node with an arrow to `node`. The function goes through `graph.items()`, with each `name` and its list `customers`, and gives back the list `found`. Replace the `...` so that every `name` whose `customers` hold `node` goes into `found`. The check calls `suppliers(CHAIN, "TSMC")`, with the `CHAIN` of the worked example: that should give `["NVIDIA", "AMD", "ASML"]`.
        """),
        L.task("Make `suppliers` give back every node with an arrow to `node`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_suppliers():
    box_suppliers = L.code_box("suppliers", lines=6)
    box_suppliers
    return (box_suppliers,)


@app.cell(hide_code=True)
def check_suppliers(box_suppliers):
    result_suppliers = L.check("suppliers", box_suppliers.value)
    result_suppliers
    return (result_suppliers,)


@app.cell(hide_code=True)
def hints_suppliers():
    L.hints(
        "suppliers",
        [
            "`customers` is the list of nodes that `name` delivers to. The word `in` asks whether a value is in a list: `\"TSMC\" in [\"CoWoS\"]` is `False`. When the test is true, add `name` with `found.append(name)`, one level further in.",
            "For TSMC: the list of NVIDIA is `[\"TSMC\"]`, which holds TSMC, so NVIDIA is a supplier. The list of SK hynix is `[\"CoWoS\"]`, which does not.",
            "`        if ___:`",
        ],
        why="`if node in customers:` with `found.append(name)` under it adds every node whose list holds `node`. CoWoS has 4 suppliers, TSMC 3, and a start none: the chain begins there.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reaches():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Does a start still get through?

        `reaches(graph, start, goal, lost)` should give back `True` when a path leads from `start` to `goal` along the arrows of `graph` without passing through `lost`, the node that dropped out, and `False` when none does. It is a breadth-first search with `from collections import deque`: `frontier` holds the nodes still to visit, and `seen` every node that was ever put on it. While `len(frontier) > 0`, the search takes `here = frontier.popleft()`, and looks at each `nxt` in `graph[here]`. `seen.add(nxt)` and `frontier.append(nxt)` put a node on the frontier. Replace the `...` with the test that lets `nxt` onto the frontier only when it is not in `seen` yet and is not the lost node. The check calls `reaches(CHAIN, "EUV", "GPU", "ASML")`: that should give `False`.
        """),
        L.task("Make `reaches` skip the lost node, and every node it has seen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reaches():
    box_reaches = L.code_box("reaches", lines=16)
    box_reaches
    return (box_reaches,)


@app.cell(hide_code=True)
def check_reaches(box_reaches):
    result_reaches = L.check("reaches", box_reaches.value)
    result_reaches
    return (result_reaches,)


@app.cell(hide_code=True)
def hints_reaches():
    L.hints(
        "reaches",
        [
            "`nxt` may go on the frontier only when it is not in `seen` yet, and when it is not `lost`. Join the two tests with `and`.",
            "From EUV, the only arrow goes to ASML. When ASML is `lost`, the frontier stays empty after EUV, and the search gives back `False`.",
            "`            if nxt not in seen and ___:`",
        ],
        why="`if nxt not in seen and nxt != lost:` never puts the lost node on the frontier, so no path can pass through it. Without ASML, EUV is cut off; without Samsung, HBM still reaches the GPU through SK hynix or Micron.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_weak():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. The weak links

        `weak_links(graph, starts, goal)` should give back every node whose loss leaves at least one start without a path to `goal`. The box begins with `reaches(graph, start, goal, lost)` of Exercise 2, filled in: `from collections import deque`, and a search that takes `here = frontier.popleft()` while `len(frontier) > 0`, and puts each new `nxt` in `seen` with `seen.add(nxt)` and on the frontier with `frontier.append(nxt)`. Below it, `weak_links` goes over every `node` in `graph` that is not one of the `starts` and not the `goal`. For each, it sets `cut = False` and asks, for each `start` in `starts`, whether that start still reaches `goal` with `node` lost. When one does not, `cut` becomes `True`, and `node` goes into `weak` with `weak.append(node)`. Replace the `...` with that test. The check calls `weak_links(CHAIN, STARTS, "GPU")`, with `STARTS = ["design", "EUV", "HBM"]`: that should give `["ASML", "TSMC", "CoWoS"]`. Then it tries `TWO_FOUNDRIES`, the chain with a second foundry and a second packaging plant.
        """),
        L.task("Make `cut` become `True` when a start no longer reaches the goal without `node`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_weak():
    box_weak = L.code_box("weak", lines=29)
    box_weak
    return (box_weak,)


@app.cell(hide_code=True)
def check_weak(box_weak):
    result_weak = L.check("weak", box_weak.value)
    result_weak
    return (result_weak,)


@app.cell(hide_code=True)
def hints_weak():
    L.hints(
        "weak",
        [
            "Call your own `reaches` with `node` as the lost node: it gives `True` while `start` still gets to `goal`. You want the opposite, which `not` gives.",
            "For TSMC, design and EUV no longer reach the GPU, so `cut` becomes `True`. For Samsung, all three starts still reach it, and `cut` stays `False`.",
            "`                if not ___:`",
        ],
        why="`if not reaches(graph, start, goal, node):` marks `node` as soon as one start is cut off. In the chain: ASML, TSMC and CoWoS. With a second foundry and a second packaging plant only ASML is left, as both foundries need its EUV machines.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### When one company drops out

    The chain of the picture, with one company gone. A broken purple border marks the company that dropped out. A start with a purple border no longer reaches the GPU, and the GPU then gets a purple border too. Choose who drops out: 0 is nobody, and 1 to 8 are NVIDIA, AMD, ASML, SK hynix, Samsung, Micron, TSMC and CoWoS.
    """)
    return


@app.cell(hide_code=True)
def demo_lost():
    L.explore("lost", "company", lambda _v: C.frame(_v, L.lang), start=0, values=C.DEMO_VALUES, role="",
              task="Go from 0 to 8: which companies cut a start off, and which ones does the chain survive?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Three of the eight companies stop the chain on their own: ASML, TSMC and CoWoS. CoWoS is TSMC's packaging, so two of the three weak links are one company, in Taiwan. The five others each have a stand-in: AMD for NVIDIA, and two other makers for each maker of HBM. The real chain has more links than this graph, such as the makers of silicon wafers and of the gases and chemicals for the factories, and some of them are just as narrow.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_software():
    mo.md(r"""
    ### Exercise 4. Why a cheaper chip is not enough

    A lab trains its models with PyTorch on NVIDIA GPUs, with CUDA underneath. AMD offers GPUs with more memory for less money, and PyTorch has a version for ROCm.
    """)
    return


@app.cell(hide_code=True)
def choice_software_cell():
    choice_software = L.choice(
        "software",
        question="What makes moving the lab to AMD the most work?",
        options={
            "right": "Libraries and code tuned for CUDA, each to be checked and tuned again on ROCm",
            "pytorch": "PyTorch only runs on NVIDIA GPUs",
            "factory": "AMD's GPUs come from another factory, so a model computes other numbers on them",
            "weights": "The models must be trained again from scratch, as weights saved on one kind of GPU cannot be read on another",
        },
        correct="right",
        why={
            "right": "PyTorch for ROCm runs most code unchanged, with the device still called `\"cuda\"`. The work is in the rest: kernels written in CUDA itself, libraries that exist only for NVIDIA, and speed that must be measured and tuned again. That work keeps many customers with NVIDIA, whatever the chips cost.",
            "pytorch": "The lab read that PyTorch has a version for ROCm, AMD's counterpart of CUDA. What still has to be checked when the same code runs on another GPU?",
            "factory": "AMD's GPUs for AI are made at TSMC too, and a matrix product gives the same numbers on both, up to rounding. Where is the real work of moving?",
            "weights": "Weights are numbers in a file, and PyTorch loads them on any device. Which part of the lab's work is tied to NVIDIA, if not the weights?",
        },
    )
    choice_software
    return (choice_software,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The chips of [Beyond the GPU: TPUs, NPUs and other chips](/course/open/sys-tpus-npus?lang=en) are designed by a few companies, made by fewer still, and kept in use by their software. The chain is a directed graph as in [Graphs: nodes, edges and paths](/course/open/math-graphs?lang=en), and a breadth-first search that skips one node finds the links everything hangs on. The next lesson is *Power and cooling: the data center*: where these chips end up, and what it takes to keep them running.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_software, result_reaches, result_suppliers, result_weak):
    L.wrap_up(result_suppliers, result_reaches, result_weak, choice_software)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
