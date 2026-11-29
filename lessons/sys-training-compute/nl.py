# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-training-compute. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-training-compute", "nl")
    C = L.checks   # de 6ND-vuistregel, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Waar de tijd heen gaat: een profiler](/course/open/sys-profiler?lang=nl) en [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_timer():
    quick_timer = L.choice(
        "quick-timer",
        question="De profiler van PyTorch maakt een run trager terwijl de profiler meet. Je wilt weten hoeveel seconden één epoch van je training duurt. Wat gebruik je?",
        options={
            "self": "De self time van alle rijen van een profiel, opgeteld",
            "right": "`time.perf_counter()` voor en na de epoch, zonder profiler",
            "slowest": "De totale tijd van de traagste rij van een profiel",
            "count": "De `count` van de rij van de DataLoader, keer de tijd van één stap in een profiel van één stap",
        },
        correct="right",
        why={
            "right": "De profiler vertelt waar de tijd heen gaat, en `time.perf_counter()` (zonder profiler) hoe lang de run duurt. Zo meet deze les een epoch, om te weten hoeveel FLOPs per seconde je computer echt doet.",
            "self": "De self times tellen op tot de geprofileerde epoch, en de profiler maakte de epoch trager: 0,19 tot 0,31 seconden, waar de epoch zonder profiler 0,065 seconden duurde. Wat meet de run zonder de run trager te maken? Zie [Waar de tijd heen gaat: een profiler](/course/open/sys-profiler?lang=nl).",
            "slowest": "De traagste rij is één deel van de epoch, gemeten met de profiler aan. Wat geeft de tijd van de hele epoch? Zie [Waar de tijd heen gaat: een profiler](/course/open/sys-profiler?lang=nl).",
            "count": "Een profiel meet met de profiler aan, en daarmee wordt elke stap trager. Wat meet de epoch zoals de epoch zonder profiler draait? Zie [Waar de tijd heen gaat: een profiler](/course/open/sys-profiler?lang=nl).",
        },
    )
    quick_timer
    return (quick_timer,)


@app.cell(hide_code=True)
def quick_check_hours():
    quick_hours = L.choice(
        "quick-hours",
        question="Een trainingsrun gebruikt 8 GPU's gedurende 10 dagen, dag en nacht. Hoeveel GPU-uren is dat?",
        options={
            "days": "80 GPU-uren",
            "one": "240 GPU-uren",
            "right": "1.920 GPU-uren",
            "more": "19.200 GPU-uren",
        },
        correct="right",
        why={
            "right": "8 GPU's × 10 dagen × 24 uur = 1.920 GPU-uren. Deze les rekent de GPU-uren van een run uit voordat de run begint, uit de FLOPs die de run nodig heeft.",
            "days": "80 telt GPU-dagen: 8 GPU's gedurende 10 dagen. Hoeveel uur heeft een dag? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "one": "240 zijn de uren van één GPU: 10 dagen × 24 uur. Hoeveel GPU's draaiden er tegelijk? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "more": "19.200 is tien keer te veel. Hoeveel uur draaien 8 GPU's in 10 dagen? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
        },
    )
    quick_hours
    return (quick_hours,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Voordat een trainingsrun begint, wil je weten hoe lang de run duurt en wat de run kost: een minuut op je laptop, een nacht op een gehuurde GPU, of meer dan je kunt betalen. Labs plannen runs van maanden op duizenden GPU's, en je eigen runs plan je op dezelfde manier, met één vuistregel en drie getallen: de grootte van het model, het aantal voorbeelden waarop het model traint, en hoeveel FLOPs per seconde je computer echt doet.

    **Een voorbeeld uit het dagelijks leven.** Voor een lange autorit reken je de tijd uit met de afstand en de snelheid: 300 km met 100 km per uur duurt 3 uur. Onderweg rijd je nooit de hele tijd 100, dus tel je tijd op voor verkeer en stops. Een trainingsrun werkt net zo: de FLOPs zijn de afstand en de FLOP/s van een GPU de snelheid, en het verkeer bepaalt welk deel van de snelheid een run echt haalt.
    """)
    return


@app.cell(hide_code=True)
def predict_counted():
    guess_counted = L.guess(
        "counted",
        question="In *Waarom AI GPU's gebruikt, en dezelfde code op de jouwe* telde je ongeveer 6 FLOPs per weight per voorbeeld voor een trainingsstap: ongeveer 20 miljoen voor een mini-batch van 64 cijfers in het cijfer-netwerk. PyTorch kan tellen hoeveel FLOPs een stap echt doet. Wat telt PyTorch voor één stap van 64 cijfers, denk je?",
        options={
            "same": "Ongeveer 20 miljoen: de telling klopt precies voor zo'n netwerk",
            "more": "Ongeveer 40 miljoen: de stap van de optimizer kost nog eens zoveel",
            "right": "Ongeveer 13 miljoen: twee derde daarvan",
            "less": "Ongeveer 2 miljoen: PyTorch slaat het meeste werk over",
        },
        reveal="**Ongeveer 13 miljoen**: 13.090.816 FLOPs, twee derde van de 19,5 miljoen van de vuistregel. De eerste layer van het cijfer-netwerk krijgt de cijfers zelf, niet de uitvoer van een andere layer, dus geeft de eerste layer geen gradiënt terug: de backward pass kost daar 2 FLOPs per weight, geen 4. En de eerste layer heeft 50.176 van de 50.890 parameters. *Het idee* hieronder laat zien waar elke FLOP heen gaat.",
    )
    guess_counted
    return (guess_counted,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De 6ND-vuistregel.** Trainen op één voorbeeld kost ongeveer 6 FLOPs voor elke parameter: 2 voor de forward pass (elke weight doet één vermenigvuldiging en één optelling) en 4 voor de backward pass (elke weight wordt twee keer gebruikt: één keer voor de eigen gradiënt en één keer om de gradiënt terug te geven aan de eerdere layer). Voor een model met *N* parameters en *D* voorbeelden kost de training dan ongeveer
        """),
        L.formula(r"\text{FLOPs} \approx 6 \cdot N \cdot D"),
        mo.md(r"""
        Dit is de **6ND-vuistregel**. *D* telt elk voorbeeld waarop het model traint, epochs meegeteld: 10 epochs over 6.000 cijfers is *D* = 60.000. Bij een language model telt *D* tokens. De stap van de optimizer komt één keer per mini-batch, niet één keer per voorbeeld, en voegt een paar FLOPs per parameter per stap toe: te weinig om mee te tellen.

        **Van FLOPs naar dagen.** De specificaties van een GPU geven het hoogste aantal FLOP/s van de GPU: een A100 doet hoogstens 312 biljoen FLOP/s met de getallen waarmee grote runs trainen. Een echte run haalt een deel daarvan, bij grote runs ongeveer 30 tot 50%. Llama 2 70B heeft 70 miljard parameters en trainde op 2 biljoen tokens: bij 312 biljoen FLOP/s zou dat 747.863 GPU-uren kosten, en de paper meldt 1.720.320 GPU-uren op A100-GPU's, dus haalde de run ongeveer 43%. De tijd van een run is de FLOPs gedeeld door wat alle GPU's samen echt doen in een seconde:
        """),
        L.formula(r"\text{seconden} = \frac{6 \cdot N \cdot D}{\text{FLOP/s} \times \text{deel} \times \text{GPU's}}"),
        mo.md(r"""
        Met twee keer zoveel GPU's duurt een run ongeveer half zo lang, voor dezelfde GPU-uren, en de GPU-uren keer de prijs van één GPU-uur geven de rekening.

        **Een compute budget.** Omgedraaid vertelt de vuistregel wat er in een **compute budget** past (de FLOPs, GPU-uren of het geld dat je aan een run kunt besteden): *D* = budget / (6 · *N*). Met hetzelfde budget traint een twee keer zo groot model op half zoveel voorbeelden.

        **De vuistregel controleren.** De vuistregel telt voor de backward pass 4 FLOPs per parameter, in elke layer. De eerste layer van een netwerk krijgt echter de voorbeelden zelf, en een voorbeeld heeft geen gradiënt nodig, dus slaat PyTorch de gradiënt naar het voorbeeld over. Het plaatje laat zien wat trainen op één voorbeeld kost voor elke weight: in een layer na een andere layer, en in de eerste layer. Voor het cijfer-netwerk (de eerste layer heeft 50.176 van de 50.890 parameters) is de telling twee derde van de vuistregel; hoe meer layers een netwerk heeft, hoe dichter de telling bij de vuistregel komt. `FlopCounterMode` uit `torch.utils.flop_counter` telt de FLOPs van alles wat je uitvoert binnen `with FlopCounterMode(display=False) as counter:`, en `counter.get_total_flops()` geeft het totaal. De telling omvat de matrixproducten; de bias, de ReLU, de loss en de stap van de optimizer voegen ongeveer 1% toe.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **6ND-vuistregel** | "zes-en-dee-ee-vuistregel" | een model van *N* parameters trainen op *D* voorbeelden kost ongeveer 6 · *N* · *D* FLOPs | `6 * n * d` |
        | **compute budget** | "kom-pjoet budzjet" | de FLOPs, GPU-uren of het geld dat je aan een run kunt besteden | `budget / (6 * n)` |
        | *D* | "dee" | het aantal voorbeelden waarop een model traint, epochs meegeteld: tokens bij een language model | `examples * epochs` |
        """),
        L.watch_out("Met het hoogste aantal FLOP/s van een GPU is een schatting altijd te kort: geen echte run haalt zoveel. Gebruik een deel, uit een korte run van jezelf of uit een verslag zoals de 43% van Llama 2."),
        L.watch_out("*D* telt elke keer dat het model de data doorloopt: in 10 epochs telt elk cijfer 10 keer mee."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo schat je een trainingsrun in voordat de run begint:

    1. Tel de parameters *N*, en de voorbeelden *D* waarop het model traint: de voorbeelden in de data keer de epochs.
    2. Vermenigvuldig: 6 · *N* · *D* FLOPs.
    3. Deel door de FLOP/s van één GPU, door het deel daarvan dat je verwacht te halen, en door het aantal GPU's: dat is de tijd in seconden, en gedeeld door 24 · 3.600 de tijd in dagen.
    4. Vermenigvuldig de uren met het aantal GPU's voor de GPU-uren, en de GPU-uren met de prijs van één GPU-uur voor de rekening.
    5. Tel na een korte eerste run de FLOPs van de run, meet de tijd, en stel het deel bij.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het cijfer-netwerk uit het project, gecontroleerd met de vuistregel: tel de parameters, laat `FlopCounterMode` één trainingsstap van 64 cijfers tellen, en meet één epoch met `time.perf_counter()`, om te zien hoeveel FLOPs per seconde je computer echt doet. `p.numel()` geeft het aantal getallen in de tensor `p`, en `X[:64]` de eerste 64 cijfers. Het netwerk is een `nn.Sequential`: Sequential voert een lijst layers na elkaar uit. Het uitvoeren duurt een paar seconden. Voer de cel uit.
    """)
    return


@app.cell
def example_count():
    import time
    import numpy as np
    import torch
    from torch import nn
    from torch.utils.data import DataLoader, TensorDataset
    from torch.utils.flop_counter import FlopCounterMode

    # 1. de cijfers en het MLP uit het project, in een DataLoader die schudt
    data = np.load("data/qmnist-small.npz")
    X = torch.tensor(data["train_images"], dtype=torch.float32) / 255
    y = torch.tensor(data["train_labels"], dtype=torch.int64)
    loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(784, 64), nn.ReLU(), nn.Linear(64, 10))
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=0.5)

    def step(xb, yb):
        loss = loss_fn(model(xb), yb)
        opt.zero_grad()
        loss.backward()
        opt.step()

    # 2. de parameters N, en één stap van 64 cijfers, geteld door PyTorch
    params = 0
    for p in model.parameters():
        params = params + p.numel()
    with FlopCounterMode(display=False) as counter:
        step(X[:64], y[:64])
    counted = counter.get_total_flops() / 64     # FLOPs voor één cijfer
    print("parameters:", params)
    print("FLOPs voor één cijfer, volgens de vuistregel:", 6 * params, " geteld:", round(counted))

    # 3. één epoch, gemeten: de FLOPs die je computer echt doet in een seconde
    start = time.perf_counter()
    for xb, yb in loader:
        step(xb, yb)
    seconds = time.perf_counter() - start
    print("één epoch:", round(seconds, 3), "seconden")
    print("miljarden FLOP/s:", round(counted * len(X) / seconds / 10 ** 9, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het cijfer-netwerk heeft 50.890 parameters, dus geeft de vuistregel 305.340 FLOPs voor één cijfer; PyTorch telt er 204.544, twee derde daarvan. Op de computer van de course duurde één epoch ongeveer 0,083 seconden: ongeveer 14,8 miljard FLOP/s, minder dan 4% van de 413 miljard FLOP/s van een product van twee matrices van 512 × 512 in *Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde*. Twee dingen nemen de rest: het uitdelen van de mini-batches (bijna de helft van de epoch in [Waar de tijd heen gaat: een profiler](/course/open/sys-profiler?lang=nl)) en matrices die te klein zijn om de computer bezig te houden, zoals de demo hieronder meet. Je computer geeft andere getallen, en dezelfde computer geeft elke keer iets andere: voer de cel opnieuw uit en vergelijk.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flops():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De FLOPs van een run

        `train_flops(n_params, n_examples, epochs)` moet de FLOPs van een trainingsrun volgens de 6ND-vuistregel teruggeven: een model van `n_params` parameters, `epochs` epochs getraind over `n_examples` voorbeelden. Vervang de `...`. De check roept `train_flops(50890, 6000, 10)` aan (tien epochs van het cijfer-netwerk), en dat moet `18320400000` geven; daarna probeert de check andere runs, waaronder GPT-3.
        """),
        L.task("Laat `train_flops` de FLOPs van de run teruggeven: 6 voor elke parameter, voor elk voorbeeld, in elke epoch."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flops():
    box_flops = L.code_box("flops", lines=3)
    box_flops
    return (box_flops,)


@app.cell(hide_code=True)
def check_flops(box_flops):
    result_flops = L.check("flops", box_flops.value)
    result_flops
    return (result_flops,)


@app.cell(hide_code=True)
def hints_flops():
    L.hints(
        "flops",
        [
            "Stap 2 van het recept: 6 FLOPs voor elk van de `n_params` parameters, voor elk van de `n_examples` voorbeelden, en dat nog eens voor elk van de `epochs`.",
            "Voor een model van 1.000 parameters, 100 voorbeelden en 1 epoch: 6 · 1.000 · 100 = 600.000 FLOPs. Met 3 epochs drie keer zoveel: 1.800.000.",
            "`    return ___ * epochs`",
        ],
        why="`return 6 * n_params * n_examples * epochs`: 6 FLOPs per parameter per voorbeeld, en *D* is de voorbeelden keer de epochs. Tien epochs van het cijfer-netwerk: 6 · 50.890 · 60.000 = 18.320.400.000, ongeveer 18,3 miljard.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_days():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel dagen?

        `train_days(flops, flop_per_second, share, gpus)` moet teruggeven hoeveel dagen een run van `flops` FLOPs duurt op `gpus` GPU's, elk met hoogstens `flop_per_second` FLOP/s, waarvan de run het deel `share` haalt, zoals `0.4`. De laatste regel deelt de FLOPs door `per_second` en maakt van de seconden dagen. Vervang de `...` door de FLOPs die alle GPU's samen echt doen in één seconde. De check roept `train_days(3.15e23, 312e12, 0.4, 1024)` aan: GPT-3 op 1.024 A100-GPU's. `3.15e23` is hoe Python 3,15 × 10<sup>23</sup> schrijft, en `312e12` is 312 × 10<sup>12</sup>. Dat moet ongeveer `28.53` geven, en de check probeert andere runs.
        """),
        L.task("Maak van `per_second` de FLOPs die alle GPU's samen echt doen in één seconde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_days():
    box_days = L.code_box("days", lines=5)
    box_days
    return (box_days,)


@app.cell(hide_code=True)
def check_days(box_days):
    result_days = L.check("days", box_days.value)
    result_days
    return (result_days,)


@app.cell(hide_code=True)
def hints_days():
    L.hints(
        "days",
        [
            "Stap 3 van het recept: één GPU doet echt de eigen `flop_per_second` keer het deel `share`, en `per_second` telt alle `gpus` samen.",
            "Een GPU van 100 FLOP/s met een deel van 0,5 doet echt 50 FLOP/s, en 4 zulke GPU's samen 200. Een run van 1.000 FLOPs duurt dan 5 seconden.",
            "`    per_second = ___ * gpus`",
        ],
        why="`per_second = flop_per_second * share * gpus`. Op 1.024 A100-GPU's met elk echt 0,4 · 312 biljoen FLOP/s duren de 3,15 × 10<sup>23</sup> FLOPs van GPT-3 2.464.881 seconden: 28,5 dagen, of 701.122 GPU-uren.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Tellen zoals PyTorch

        `step_flops(sizes, batch)` moet de FLOPs van één trainingsstap van een MLP teruggeven, met de groottes van de layers in `sizes` (zoals `[784, 64, 10]`) en een mini-batch van `batch` voorbeelden, geteld zoals `FlopCounterMode` telt. De loop `for i in range(len(sizes) - 1)` gaat langs de layers, en layer `i` heeft `weights` weights. Elke weight kost 2 FLOPs per voorbeeld in elk van de `passes`: 2 voor de eerste layer (de eerste layer geeft geen gradiënt terug) en 3 voor elke andere layer. Vervang de `...` zodat `flops` groeit met de FLOPs van layer `i`. De check roept `step_flops([784, 64, 10], 64)` aan, en dat moet `13090816` geven; daarna probeert de check andere netwerken.
        """),
        L.task("Laat `flops` groeien met de FLOPs van elke layer, voor de hele mini-batch."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=11)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "Elk van de `weights` van een layer kost 2 FLOPs per voorbeeld, voor elk van de `batch` voorbeelden, in elk van de `passes`; tel dat op bij `flops`.",
            "Een eerste layer van 10 × 5 = 50 weights, met een mini-batch van 1, kost 2 · 50 · 1 · 2 = 200 FLOPs. Met 4 voorbeelden 800.",
            "`        flops = flops + ___`",
        ],
        why="`flops = flops + 2 * weights * batch * passes`. Voor het cijfer-netwerk kost de eerste layer 2 · 50.176 · 64 · 2 = 12.845.056 FLOPs en de tweede 2 · 640 · 64 · 3 = 245.760, samen 13.090.816: wat PyTorch telt. De vuistregel geeft 6 · 50.890 · 64 = 19.541.760.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Hoeveel van je computer een stap gebruikt

    De vuistregel geeft pas dagen als je het deel kent. De demo meet het deel op je computer voor het cijfer-netwerk met vier breedtes van de hidden layer: 16, 64, 256 en 1.024 units. Voor elke breedte telt `FlopCounterMode` één trainingsstap van 64 cijfers, en meet `time.perf_counter()` 30 zulke stappen, zonder DataLoader, zodat de data geen tijd kost. De demo meet ook een product van twee matrices van 512 × 512, zoals in *Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde*, als lijn om mee te vergelijken. Druk op de knop; het meten duurt een paar seconden.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    measure_button = mo.ui.run_button(label="Meet op mijn computer")
    measure_button
    return (measure_button,)


@app.cell(hide_code=True)
def demo_measure(measure_button):
    if not measure_button.value:
        _out = mo.md("*Druk op de knop om op je computer te meten.*")
    else:
        _m = C.demo()
        _out = mo.vstack([mo.Html(C.demo_picture(_m, L.lang)), mo.md(C.demo_say(_m, L.lang))])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Op de computer van de course haalde een stap met 16 hidden units 12,2 miljard FLOP/s (3% van de 441 miljard FLOP/s van het product van 512 × 512), en een stap met 1.024 hidden units 187,5 miljard FLOP/s, 43%. Kleine matrices laten het grootste deel van de computer stilstaan, en elke bewerking kost wat tijd om te beginnen, hoe weinig werk de bewerking ook heeft. Een klein model haalt dus een veel kleiner deel dan een groot model, en een deel gemeten op één model zegt weinig over een model dat tien keer zo breed is. De getallen verschuiven ook van run tot run: op de computer van de course ging het product alleen al van 304 naar 600 miljard FLOP/s in vijf runs. Meet meer dan één keer voordat je met een deel plant.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_budget():
    mo.md(r"""
    ### Oefening 4. Een compute budget

    Je compute budget is de FLOPs van 10 epochs van het cijfer-netwerk: ongeveer 18,3 miljard volgens de 6ND-vuistregel. Een netwerk met een hidden layer van 256 units heeft vier keer zoveel parameters.
    """)
    return


@app.cell(hide_code=True)
def choice_budget_cell():
    choice_budget = L.choice(
        "budget",
        question="Hoeveel epochs over de 6.000 cijfers passen er volgens de vuistregel in hetzelfde budget voor het grotere netwerk?",
        options={
            "ten": "10 epochs: een budget telt epochs, geen parameters",
            "forty": "40 epochs: vier keer zoveel parameters leren vier keer zo snel",
            "five": "5 epochs: half zoveel cijfers",
            "right": "2,5 epochs: een kwart zoveel cijfers",
        },
        correct="right",
        why={
            "right": "De vuistregel: FLOPs = 6 · N · D. Met vier keer N en dezelfde FLOPs is D een kwart: 15.000 cijfers, 2,5 epochs. In tijd kost het grotere netwerk op de computer van de course minder dan vier keer zoveel, want de bredere layer gebruikt meer van de computer, zoals de demo liet zien. Alleen een run kan laten zien of 2,5 epochs van het grote netwerk beter werken dan 10 epochs van het kleine.",
            "ten": "De FLOPs van een epoch groeien met de parameters: een epoch van het grotere netwerk kost vier keer zoveel. Hoeveel zulke epochs passen in hetzelfde budget?",
            "forty": "Elke parameter kost 6 FLOPs per voorbeeld, dus kosten meer parameters meer FLOPs voor elk cijfer. Hoeveel epochs van vier keer de kosten passen in het budget?",
            "five": "Vier keer zoveel parameters maken elke epoch vier keer zo duur, niet twee keer. Wat is een kwart van 10 epochs?",
        },
    )
    choice_budget
    return (choice_budget,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Waar de tijd heen gaat: een profiler](/course/open/sys-profiler?lang=nl) liet zien waar de tijd van een run heen gaat terwijl de run draait; de 6ND-vuistregel vertelt al voor de start hoeveel werk er is, en de GPU-uren en de rekening uit [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) volgen daaruit. De vuistregel heeft een deel nodig, en de demo liet zien dat het deel afhangt van de grootte van de matrices. Daarmee is de module over snel trainen af. De volgende les is *Snel of goedkoop: de latency en de kosten van een antwoord*: wat een model kost als mensen het model gebruiken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_budget, result_count, result_days, result_flops):
    L.wrap_up(result_flops, result_days, result_count, choice_budget)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
