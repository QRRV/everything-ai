# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-profiler. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-profiler", "nl")
    C = L.checks   # het profiel van de les, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde](/course/open/sys-how-fast?lang=nl) en [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_clock():
    quick_clock = L.choice(
        "quick-clock",
        question="Twee metingen van `time.perf_counter()`, vlak voor en vlak na één aanroep van een functie, geven 3,21402 en 3,21455. Hoe lang duurde de aanroep?",
        options={
            "clock": "3,21455 seconden: de tweede meting, want de klok telt vanaf het moment dat de functie werd aangeroepen",
            "right": "530 µs: het verschil, 0,00053 seconden",
            "digits": "53 µs: de laatste cijfers, 455 min 402",
            "ms": "0,53 seconden",
        },
        correct="right",
        why={
            "right": "De klok telt in seconden: 3,21455 − 3,21402 = 0,00053 seconden, ofwel 530 µs. Alleen het verschil van twee metingen betekent iets. In deze les leest een profiler de klok rond elke bewerking van een trainingsstap.",
            "clock": "`time.perf_counter()` telt vanaf een eigen moment, niet vanaf de aanroep. Wat vertelt je hoe lang de aanroep duurde? Zie [Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde](/course/open/sys-how-fast?lang=nl).",
            "digits": "De metingen zijn in seconden, dus telt de vijfde decimaal in stappen van 10 µs. Hoeveel µs is 0,00053 seconden? Zie [Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde](/course/open/sys-how-fast?lang=nl).",
            "ms": "0,53 seconden zou een halve seconde zijn. Is het verschil van de twee metingen zo groot? Zie [Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde](/course/open/sys-how-fast?lang=nl).",
        },
    )
    quick_clock
    return (quick_clock,)


@app.cell(hide_code=True)
def quick_check_batches():
    quick_batches = L.choice(
        "quick-batches",
        question="Je MLP uit het project traint op 6.000 cijfers, in mini-batches van 64 uit een DataLoader. Hoeveel mini-batches heeft één epoch?",
        options={
            "size": "64, zoveel als er in een mini-batch passen",
            "right": "94: 93 volle en een laatste van 48",
            "exact": "93,75: 6.000 gedeeld door 64",
            "all": "6.000: de DataLoader deelt de cijfers één voor één uit, in een geschudde volgorde",
        },
        correct="right",
        why={
            "right": "6.000 / 64 = 93,75: 93 volle mini-batches bevatten 5.952 cijfers, en de laatste 48 cijfers vormen een 94e, kleinere. Deze les meet hoe lang de 94 stappen duren.",
            "size": "64 is het aantal cijfers in één mini-batch. Hoeveel daarvan passen er in 6.000 cijfers? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
            "exact": "Een mini-batch bevat hele cijfers. Wat gebeurt er met de 48 cijfers die na 93 volle mini-batches over zijn? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
            "all": "De DataLoader deelt 64 cijfers tegelijk uit, en het MLP zet één stap per mini-batch. Hoeveel stappen maken één epoch? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
        },
    )
    quick_batches
    return (quick_batches,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Twee keer zo lang trainen kost twee keer zoveel: twee keer de stroom, of twee keer de huur van de computer. Maak je een training sneller, dan moet je eerst weten waar de tijd heen gaat, en een gok zit er vaak naast: niet altijd kost het deel dat zwaar lijkt de meeste tijd. Deze les meet het, bewerking voor bewerking, in één epoch van het cijfer-MLP uit je project, en versnelt daarna het deel met de meeste tijd.

    **Een voorbeeld uit het dagelijks leven.** Het batterijscherm van een telefoon laat zien welke apps vandaag de batterij gebruikten, elk met een aandeel. Vaak staat niet bovenaan de app die je als eerste zou noemen: een kaart-app op de achtergrond kan meer gebruikt hebben dan het spel dat je een uur speelde.
    """)
    return


@app.cell(hide_code=True)
def predict_matrix():
    guess_matrix = L.guess(
        "matrix",
        question="Eén epoch van het cijfer-MLP uit het project draait op de computer van de course, met een DataLoader en mini-batches van 64. Welk deel van de tijd gaat naar de matrixproducten van de twee layers, forward en backward, denk je?",
        options={
            "most": "Ongeveer 90%: een neural network bestaat vooral uit matrixproducten, dus gaat bijna alle tijd daarheen",
            "half": "Ongeveer 50%: de helft van de tijd, de rest gaat naar de andere stappen",
            "right": "Ongeveer 12%: een achtste van de tijd",
            "none": "Minder dan 1%: op een moderne CPU kost dat geen tijd",
        },
        reveal="**Ongeveer 12%**: in het profiel van deze les nemen de twee matrixproducten 10,1 van de 83,1 ms. Bijna de helft van de tijd gaat naar het uitdelen van de mini-batches. De tijd gaat vaak ergens anders heen dan je verwacht, en dus meet je het.",
    )
    guess_matrix
    return (guess_matrix,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat een profiler meet.** Een **profiler** draait je programma en meet hoe lang elk deel duurt. PyTorch heeft er een ingebouwd: `with profile() as prof:` meet alles wat je in het blok eronder draait, bewerking voor bewerking, en `prof.key_averages()` geeft daarna één rij per soort bewerking, met de tijden van alle aanroepen opgeteld. Een rij heeft een `key` (de naam van de bewerking), een `count` (hoe vaak de bewerking draaide), de **self time** `self_cpu_time_total` (de tijd van het eigen werk van de bewerking) en de **totale tijd** `cpu_time_total` (het eigen werk plus het werk van de bewerkingen die de bewerking aanroept). Beide tijden zijn in µs.

        **Self time en totale tijd.** Bewerkingen roepen andere bewerkingen aan. `aten::linear` (de bewerking achter `nn.Linear`) roept `aten::t` aan (dat rijen en kolommen van de weights omwisselt) en `aten::addmm` (het matrixproduct, met de bias erbij opgeteld). In het profiel van deze les is de totale tijd van `aten::linear` 8,5 ms en de self time 0,3 ms: bijna alle tijd gaat naar de bewerkingen die `aten::linear` aanroept. Opgeteld tellen de totale tijden hetzelfde werk meer keren; de self times van alle rijen tellen op tot de tijd van de run, elk moment één keer. Dus gebruiken de oefeningen de self time. Het plaatje toont de rij die de mini-batches uitdeelt: van de 48,1 ms is 20,5 ms eigen werk, en de rest gaat naar `aten::select` (dat één cijfer uit de tensor pakt) en `aten::stack` (dat er 64 samenvoegt).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Namen in een profiel.** De rijen met `aten::` vooraan zijn de eigen bewerkingen van PyTorch, geschreven in C++. Andere rijen zijn labels rond een stuk Python: de DataLoader labelt het uitdelen van elke mini-batch (`enumerate(DataLoader)#_SingleProcessDataLoaderIter.__next__`), en de optimizer de stap (`Optimizer.step#SGD.step`). Je kunt ook eigen labels toevoegen: `with record_function("data"):` geeft alles in het blok eronder één rij met de naam `data`, met de totale tijd. De demo van deze les labelt zo de vier delen van een trainingsstap.

        **Meten, versnellen, opnieuw meten.** Versnel eerst de rij met de meeste self time. Met een bewerking van 7% van de tijd bespaar je hoogstens 7%, hoe snel je de bewerking ook maakt; met een bewerking van een kwart kun je een kwart besparen. De profiler maakt de run trager terwijl de profiler meet: één epoch van deze les duurt 0,065 seconden zonder profiler en 0,19 tot 0,31 seconden met. Dus vertelt de profiler waar de tijd heen gaat, en `time.perf_counter()` (zonder profiler) hoeveel sneller een verandering de run maakte.

        **Op een GPU.** Op een GPU geeft PyTorch elke bewerking door aan de GPU en gaat meteen verder met de volgende regel Python, zonder te wachten tot de GPU klaar is; de GPU werkt de bewerkingen daarna af, op volgorde. De profiler van PyTorch kan ook de tijd op de GPU vastleggen, en Nsight Systems van NVIDIA tekent een tijdlijn van wat de CPU en de GPU op elk moment deden. Het uitgewerkte voorbeeld en de demo van deze les blijven op de CPU, zodat elke computer kan meedoen.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **profiler** | "PRO-fai-ler" | een programma dat je code draait en meet hoe lang elk deel duurt | `profile()` |
        | **self time** | "self taim" | de tijd die een bewerking aan eigen werk besteedt, zonder de bewerkingen die de bewerking aanroept | `self_cpu_time_total` |
        | **totale tijd** | "toe-TAA-le tijd" | de tijd van een bewerking samen met de bewerkingen die de bewerking aanroept | `cpu_time_total` |
        """),
        L.watch_out("Vaak draaiende bewerkingen krijgen het meeste van de eigen tijd van de profiler erbij: `aten::select` draait 12.000 keer in één epoch. De aandelen van een profiel wijzen het trage deel aan; meet een versnelling zonder de profiler."),
        L.watch_out("Het eerste profiel van een programma meet ook het opstarten van de profiler: op de computer van de course kwam er 169 ms bij de eerste bewerking van de epoch. Draai eerst één keer om op te warmen, zoals het uitgewerkte voorbeeld doet, en profileer je code meer dan één keer voor je een getal vertrouwt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je waar de tijd van een training heen gaat:

    1. Draai de code één keer om op te warmen, zodat de kosten van het opstarten achter de rug zijn.
    2. Profileer een deel dat op het geheel lijkt, zoals één epoch of een paar stappen, binnen `with profile() as prof:`.
    3. Reken het aandeel van elke rij van `prof.key_averages()` in de self time uit, en kijk naar de grootste aandelen.
    4. Versnel eerst de rij met het grootste aandeel.
    5. Meet de run opnieuw zonder profiler, en profileer de run opnieuw: misschien is de traagste rij nu een andere.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Eén epoch van het cijfer-MLP uit het project, geprofileerd: de cijfers en het netwerk zoals in het project, een epoch om op te warmen, een epoch binnen `with profile() as prof:`, en elke rij met meer dan 5% van de self time, met het aandeel en hoe vaak de bewerking draaide. Het netwerk is een `nn.Sequential`: Sequential draait een lijst layers na elkaar, dus heeft het netwerk geen eigen class nodig. Het draaien duurt een seconde of twee. Voer de cel uit.
    """)
    return


@app.cell
def example_profile():
    import numpy as np
    import torch
    from torch import nn
    from torch.profiler import profile
    from torch.utils.data import DataLoader, TensorDataset

    # 1. de cijfers en het MLP uit het project, in een DataLoader die schudt
    data = np.load("data/qmnist-small.npz")
    X = torch.tensor(data["train_images"], dtype=torch.float32) / 255
    y = torch.tensor(data["train_labels"], dtype=torch.int64)
    loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(784, 64), nn.ReLU(), nn.Linear(64, 10))
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=0.5)

    def epoch():
        for xb, yb in loader:
            loss = loss_fn(model(xb), yb)
            opt.zero_grad()
            loss.backward()
            opt.step()

    # 2. opwarmen: de eerste epoch en het eerste profiel betalen voor het opstarten
    with profile():
        epoch()

    # 3. één epoch profileren
    with profile() as prof:
        epoch()

    # 4. één rij per bewerking: de self time van alle rijen, daarna elke rij boven 5% daarvan
    rows = prof.key_averages()
    total = 0
    for op in rows:
        total = total + op.self_cpu_time_total
    print("self time van de epoch:", round(total / 1000, 1), "ms in", len(rows), "rijen")
    for op in rows:
        share = 100 * op.self_cpu_time_total / total
        if share > 5:
            print(op.key, round(share, 1), "% van de tijd,", op.count, "aanroepen")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Op de computer van de course had de epoch 83,1 ms self time, in 60 rijen. Zes rijen namen meer dan 5%: het eigen werk van de DataLoader 24,6% (95 keer: één keer voor elk van de 94 mini-batches, en nog één keer om te merken dat er geen meer over zijn); `aten::select` 13,1% (12.000 keer: twee keer per cijfer, één keer voor de pixels en één keer voor het label); het matrixproduct `aten::addmm` 7,6%; `aten::cat` 7,1%; `aten::as_strided` 6,2%; en `Optimizer.step#SGD.step` 5,3%. Je computer geeft andere getallen, en dezelfde computer geeft elke keer net andere: voer de cel nog eens uit en vergelijk.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_slowest():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De traagste bewerking

        `slowest(rows)` moet de `key` teruggeven van de rij met de meeste self time. In de check is elke rij een klein object met vier attributen van een rij van `key_averages()`: `key`, `count`, `self_cpu_time_total` en `cpu_time_total`. De check schrijft zo'n rij als `Row(key, count, self time, totale tijd)`, zoals `Row("mm", 2, 300, 310)`. `best` begint bij de eerste rij, en de loop gaat als `row` door alle rijen. Vervang de `...` door een voorwaarde die waar is als `row` meer self time heeft dan `best`; dan wordt `best` gelijk aan `row`. De check roept `slowest(ROWS)` aan, met in `ROWS` de 60 rijen van één epoch op de computer van de course. Dat moet `"enumerate(DataLoader)#_SingleProcessDataLoaderIter.__next__"` geven.
        """),
        L.task("Laat `slowest` de naam teruggeven van de rij met de meeste self time."),
    ])
    return


@app.cell(hide_code=True)
def exercise_slowest():
    box_slowest = L.code_box("slowest", lines=7)
    box_slowest
    return (box_slowest,)


@app.cell(hide_code=True)
def check_slowest(box_slowest):
    result_slowest = L.check("slowest", box_slowest.value)
    result_slowest
    return (result_slowest,)


@app.cell(hide_code=True)
def hints_slowest():
    L.hints(
        "slowest",
        [
            "Vergelijk de self time van `row` (de `self_cpu_time_total`) met de self time van `best`: `best.self_cpu_time_total`. Gebruik `>` voor meer.",
            "In een tabel met `Row(\"load\", 10, 20, 900)` en `Row(\"mm\", 2, 300, 310)` is de traagste rij `\"mm\"`: 300 µs eigen werk, tegen 20 µs voor `\"load\"`, ook al heeft `\"load\"` de grootste totale tijd.",
            "`        if ___ > best.self_cpu_time_total:`",
        ],
        why="`if row.self_cpu_time_total > best.self_cpu_time_total:` houdt de rij met de meeste self time tot nu toe vast. In het profiel van de les is dat het eigen werk van de DataLoader, met 20,5 ms.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het aandeel van elke rij

        `shares(rows)` moet een dict teruggeven met het aandeel van elke rij in de self time van de hele run, in procenten, met de `key` van de rij als sleutel. De eerste loop telt de `self_cpu_time_total` van alle rijen op in `total`; de tweede loop gaat opnieuw door de rijen, als `row`, en `out` begint als een lege dict. Vervang de `...` door het aandeel van `row` in procenten. De check roept `shares(ROWS)` aan; voor de traagste rij moet dat ongeveer `24.63` geven. Aandelen van het geheel tellen op tot 100.
        """),
        L.task("Laat `shares` het aandeel van elke rij in de self time teruggeven, in procenten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=9)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "Het aandeel van `row` is de self time als deel van `total`, keer 100; het aandeel komt in `out` onder de naam van de rij: `out[row.key]`.",
            "Met `Row(\"a\", 1, 30, 30)` en `Row(\"b\", 2, 10, 50)` is `total` 40, en de aandelen zijn 30 / 40 × 100 = 75 en 10 / 40 × 100 = 25.",
            "`        out[row.key] = 100 * ___`",
        ],
        why="`out[row.key] = 100 * row.self_cpu_time_total / total` geeft elke rij het eigen deel van de self time, in procenten. De acht grootste rijen nemen samen 72%.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speedup():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Tien keer zo snel

        `after_speedup(rows, key, faster)` moet de self time van de hele run teruggeven, in µs, als alleen de bewerking met de naam `key` `faster` keer zo snel draait en elke andere bewerking gelijk blijft. De loop telt de self time van elke `row` op in `total`; de `else` telt de hele `self_cpu_time_total` van elke andere rij op. Vervang de `...` zodat `total` groeit met wat er over is van de self time van de rij met de naam `key`. De check roept `after_speedup(ROWS, "aten::addmm", 10)` aan: het matrixproduct tien keer zo snel. Dat moet ongeveer `77421.3` geven, van de 83.067 µs van de hele epoch.
        """),
        L.task("Laat `after_speedup` de self time van de run teruggeven met één bewerking `faster` keer zo snel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speedup():
    box_speedup = L.code_box("speedup", lines=9)
    box_speedup
    return (box_speedup,)


@app.cell(hide_code=True)
def check_speedup(box_speedup):
    result_speedup = L.check("speedup", box_speedup.value)
    result_speedup
    return (result_speedup,)


@app.cell(hide_code=True)
def hints_speedup():
    L.hints(
        "speedup",
        [
            "`faster` keer zo snel kost een bewerking de self time gedeeld door `faster`; tel dat op bij `total`.",
            "Tien keer zo snel kost een bewerking van 300 µs nog 30 µs: met `Row(\"mm\", 2, 300, 310)` en twee andere rijen van 20 en 40 µs gaat de run van 360 naar 90 µs.",
            "`            total = total + ___`",
        ],
        why="`total = total + row.self_cpu_time_total / faster` telt de snellere bewerking voor een tiende van de tijd mee. Tien keer zo snel bespaart aten::addmm 7% van de epoch; het eigen werk van de DataLoader zou 22% besparen.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Waar de tijd van jouw epoch heen gaat

    Het profiel wijst naar de data: het uitdelen van de mini-batches kost bijna de helft van de epoch. De demo profileert één epoch van het cijfer-netwerk op je computer, twee keer: één keer met de DataLoader van het uitgewerkte voorbeeld, en één keer met eigen slices (de 64 indices van elke mini-batch als slice van een geschudde volgorde, en alle 64 cijfers in één bewerking uit de tensors gepakt). Met `record_function` krijgt elke stap vier gelabelde delen: de data, de forward pass, de backward pass en de optimizer. Daarna meet de demo beide epochs opnieuw, zonder profiler. Druk op de knop; het meten duurt een paar seconden.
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
    Op de computer van de course duurt één epoch zonder profiler 71 ms met de DataLoader en 40 ms met eigen slices: 1,8 keer zo snel, met hetzelfde netwerk en dezelfde 94 stappen. Met de profiler aan kostte de data 51,0 ms met de DataLoader en 6,4 ms met de slices; de DataLoader pakt de 64 cijfers van een mini-batch één voor één en voegt de cijfers daarna samen. Nu is de backward pass het grootste deel: profileer de run opnieuw, en de traagste rij is een andere.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_gpu():
    mo.md(r"""
    ### Oefening 4. Een klok op een GPU

    Op een computer met een NVIDIA-GPU meet iemand één forward pass van een groter netwerk met `time.perf_counter()` vlak voor en vlak na `model(xb)`, en krijgt 0,05 ms. De profiler van PyTorch legt ook de GPU vast, en zegt dat de forward pass de GPU 2 ms bezighoudt.
    """)
    return


@app.cell(hide_code=True)
def choice_gpu_cell():
    choice_gpu = L.choice(
        "gpu",
        question="Waar komt het verschil vandaan?",
        options={
            "profiler": "De profiler heeft het mis: de profiler telt bij elke bewerking ongeveer 2 ms eigen werk op, dus klopt de 0,05 ms van de klok",
            "right": "Python gaat verder zodra het werk aan de GPU is doorgegeven, dus stopt de klok voordat de GPU klaar is",
            "fast": "De GPU deed de forward pass in 0,05 ms, en wachtte daarna 2 ms op de volgende stap",
            "cpu": "De klok meet de CPU en de profiler de GPU, en de twee lopen op verschillende snelheden",
        },
        correct="right",
        why={
            "right": "PyTorch geeft het werk door aan de GPU en gaat meteen verder; de GPU werkt het daarna af. De klok mat het doorgeven. Om werk op een GPU met een klok te meten, wacht je tot de GPU klaar is en lees je pas dan de klok opnieuw; een latere les laat zien hoe.",
            "profiler": "De profiler maakt een run trager, maar hier mat de klok iets anders. Wat doet Python meteen nadat het werk aan de GPU is doorgegeven?",
            "fast": "De profiler telt de tijd waarin de GPU werkt, niet de tijd waarin de GPU wacht. Wacht Python op de GPU voordat de klok voor de tweede keer wordt gelezen?",
            "cpu": "Allebei meten tijd, in dezelfde seconden. Wat mat de klok: het werk op de GPU, of iets wat eerder gebeurde?",
        },
    )
    choice_gpu
    return (choice_gpu,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde](/course/open/sys-how-fast?lang=nl) mat een hele stap met een klok, en [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl) trainde het cijfer-netwerk van deze les. Een profiler verdeelt de tijd van een stap over de bewerkingen, zodat je ziet waar de tijd heen gaat voor je iets verandert: hier ging bijna de helft naar het uitdelen van de mini-batches, en een andere aanpak van de data maakte de epoch 1,8 keer zo snel. De volgende les is *De compute van een trainingsrun tellen: 6ND*: hoeveel compute een hele training nodig heeft, nog voor je begint.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_gpu, result_shares, result_slowest, result_speedup):
    L.wrap_up(result_slowest, result_shares, result_speedup, choice_gpu)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
