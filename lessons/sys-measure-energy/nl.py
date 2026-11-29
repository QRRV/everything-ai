# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-measure-energy. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-measure-energy", "nl")
    C = L.checks   # de vermogensmetingen, de carbon intensities, de runs van het cijfer-MLP, de demo, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Hoeveel energie kost één antwoord?](/course/open/sys-energy-per-answer?lang=nl) en [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_wh():
    quick_wh = L.choice(
        "quick-wh",
        question="Een trainingsrun gebruikt 7.200 joule. Hoeveel wattuur is dat?",
        options={
            "kilo": "7,2 Wh: 7.200 gedeeld door 1.000",
            "right": "2 Wh: 7.200 gedeeld door 3.600 joule per wattuur",
            "minutes": "120 Wh: 7.200 gedeeld door 60 seconden",
            "times": "25.920.000 Wh: 7.200 keer 3.600, het aantal seconden in een uur",
        },
        correct="right",
        why={
            "right": "Eén wattuur is 1 watt gedurende 3.600 seconden: 3.600 joule. Dus is 7.200 joule gelijk aan 2 Wh. Deze les meet het aantal joule van je eigen training.",
            "kilo": "Delen door 1.000 geeft kilojoule. Hoeveel joule is één wattuur? Zie [Hoeveel energie kost één antwoord?](/course/open/sys-energy-per-answer?lang=nl).",
            "minutes": "Delen door 60 geeft wattminuten. Hoeveel seconden heeft een uur? Zie [Hoeveel energie kost één antwoord?](/course/open/sys-energy-per-answer?lang=nl).",
            "times": "Een wattuur is meer energie dan een joule, dus zijn het er minder. Vermenigvuldig je met 3.600, of deel je erdoor? Zie [Hoeveel energie kost één antwoord?](/course/open/sys-energy-per-answer?lang=nl).",
        },
    )
    quick_wh
    return (quick_wh,)


@app.cell(hide_code=True)
def quick_check_accuracy():
    quick_accuracy = L.choice(
        "quick-accuracy",
        question="Je cijfer-MLP leest 929 van de 1.000 testcijfers goed. Wat geeft `(pred == y_test).float().mean().item()`?",
        options={
            "right": "0,929: het deel van de testcijfers dat het MLP goed leest",
            "count": "929: het aantal goed gelezen testcijfers",
            "percent": "92,9: de accuracy in procenten",
            "miss": "0,071: het deel van de testcijfers dat het MLP fout leest, want `mean` telt de missers",
        },
        correct="right",
        why={
            "right": "`pred == y_test` is True voor elk goed gelezen cijfer, `.float()` maakt van elke True een 1, en `.mean()` geeft het deel: 0,929. Deze les telt dat als 92,9 punten.",
            "count": "`.mean()` deelt het aantal enen door het aantal cijfers. Wat geeft 929 gedeeld door 1.000? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
            "percent": "Niets in de regel vermenigvuldigt met 100. Wat geeft het gemiddelde van 929 enen en 71 nullen? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
            "miss": "`pred == y_test` is True waar de gok en het label overeenkomen. Welke cijfers geven een 1? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
        },
    )
    quick_accuracy
    return (quick_accuracy,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een schatting op papier is een begin, maar wat gebruikt je eigen training? Twee getallen geven het antwoord: hoe lang de run duurt, en hoeveel vermogen je computer intussen trekt. Tools zoals CodeCarbon en Zeus meten allebei, en papers en leaderboards zetten de resultaten voor modellen naast elkaar. Deze les laat zien hoe zo'n tool werkt, wat zo'n tool wel en niet ziet, en hoe je runs en modellen vergelijkt op energie.

    **Een voorbeeld uit het dagelijks leven.** Wil je weten wat een wasmachine gebruikt? Lees de meter in de meterkast af vlak voor een wasbeurt en vlak erna: het verschil is de energie van de wasbeurt, zolang er intussen niets anders aan stond. Processors en GPU's houden ook zo'n meter bij.
    """)
    return


@app.cell(hide_code=True)
def predict_estimate():
    guess_estimate = L.guess(
        "estimate",
        question="ML.ENERGY mat de energie van GPU's tijdens het antwoorden van AI-modellen, en vergeleek de meting met een schatting met het hoogste vermogen van de GPU (uit het datasheet) voor de hele tijd. Hoeveel zat de schatting er hoogstens naast, denk je?",
        options={
            "close": "Ongeveer goed: binnen een tiende",
            "low": "Tot de helft te laag",
            "right": "Tot 4,1 keer te hoog",
            "hundred": "Tot 100 keer te hoog, want een GPU wacht het grootste deel van de tijd",
        },
        reveal="**Tot 4,1 keer te hoog**, voor het kleine model CodeGemma 2B op H100-GPU's (Jae-Won Chung en anderen, *The ML.ENERGY Benchmark*, 2025). Een GPU trekt zelden het hoogste vermogen, en bij een klein model nog minder vaak. Een getal uit een datasheet is een plafond, geen meting.",
    )
    guess_estimate
    return (guess_estimate,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Energie is vermogen keer tijd.** Eén joule is 1 watt gedurende één seconde, dus gebruikt een computer van 40 watt in 30 seconden 40 × 30 = 1.200 joule. De tijd van een training meet je met `time.perf_counter()`: lees de klok af vlak voor en vlak na de training, zodat het laden van de data en het tekenen van plaatjes niet meetellen.

        **De energie meten.** Voor een **energiemeting** van een run is ook het vermogen nodig, en een tool heeft drie manieren om het vermogen te vinden. De tool leest een **energieteller** af: processors van Intel en AMD houden een teller bij (RAPL), en Linux toont RAPL als bestanden onder `/sys/class/powercap/`; GPU's van NVIDIA houden ook een teller bij, en programma's lezen de teller via NVML (de bibliotheek van NVIDIA). Het verschil tussen voor en na de run is de energie, net als bij de meter in de meterkast; op veel Linux-computers mag alleen de beheerder de RAPL-bestanden lezen. Of de tool neemt **vermogensmetingen**: elke paar seconden leest de tool het vermogen af, en elke meting telt tot de volgende meting. Of de tool gokt, uit het soort processor en hoe druk de processor is.

        **CodeCarbon en Zeus.** CodeCarbon (een Python-package voor iedereen) leest RAPL waar dat kan en neemt standaard elke 15 seconden een meting. Zonder toegang tot de processor gokt CodeCarbon uit de TDP (het vermogen dat de koeling volgens de maker aankan) en hoe druk de processor is, en voor een onbekende processor neemt CodeCarbon 4 watt per thread. Het geheugen schat CodeCarbon op ongeveer 5 W per module. Een GPU zonder toegang via NVML telt CodeCarbon helemaal niet mee. Zeus (van het ML.ENERGY-team van de University of Michigan) meet de tijd en de energie van GPU's. De course installeert geen van beide: in de oefeningen doe je met de hand wat deze tools doen.

        **Carbon intensity.** De **carbon intensity** van stroom is het aantal gram CO2 per kilowattuur; dat verschilt per land en per uur, met het deel van de stroom uit zon en wind. In Nederland was het in 2025 gemiddeld 262 gram per kWh, van 57 gram in het schoonste uur (op 16 september) tot 534 in het vuilste (op 22 april), volgens Electricity Maps, met de stroom uit het buitenland meegeteld. Zonder land neemt CodeCarbon het wereldgemiddelde van 475 gram. Het aantal gram van een run is het aantal kilowattuur keer de carbon intensity.

        **Energie per punt accuracy.** Een groter netwerk of een langere training koopt vaak een beetje accuracy met veel energie. Deel de energie van een run door de accuracy in punten (een accuracy van 92,9% is 92,9 punten), en je kunt runs op dezelfde taak vergelijken: de **energie per punt accuracy**.

        **Leaderboards voor energie.** Een leaderboard voor energie meet veel modellen op dezelfde manier: dezelfde taak, dezelfde hardware, dezelfde tool. Het ML.ENERGY Leaderboard geeft de GPU-energie per antwoord van elk model, gemeten met Zeus, naast de accuracy; in een onderzoek van 46 modellen op H100- en B200-GPU's (januari 2026) kostte een antwoord in de taak *problem solving* gemiddeld 4.625 joule, en een antwoord in een tekstgesprek 184. De AI Energy Score van Hugging Face (sinds februari 2025) meet de GPU-energie van 1.000 voorbeelden van een taak op H100-GPU's en geeft elk model 1 tot 5 sterren binnen de taak: het bereik van de laagste tot de hoogste energie wordt in vijf gelijke delen gesneden, en de sterren worden bij elke update opnieuw berekend.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **energiemeting** | "ee-ner-zjie-mee-ting" | de energie van een run vinden uit de tijd en het vermogen (afgelezen van een teller, uit metingen of gegokt) | `energy_wh` |
        | **energieteller** | "ee-ner-zjie-tel-ler" | een getal dat een processor of GPU bijhoudt van de gebruikte energie; voor en na afgelezen is het verschil de energie | |
        | **vermogensmeting** | "ver-moo-gens-mee-ting" | één keer het vermogen aflezen; de meting telt tot de volgende meting | `w` |
        | **carbon intensity** | "kar-bun in-ten-si-tie" | het aantal gram CO2 per kilowattuur stroom, anders per land en per uur | `intensity` |
        | **energie per punt accuracy** | "ee-ner-zjie per punt ek-ju-ruh-sie" | de energie van een run gedeeld door de accuracy in punten | `per_point` |
        """),
        L.watch_out("Vraag wat een getal meetelt. RAPL telt de processor en NVML de GPU; geen van beide telt het scherm, de rest van de computer of de koeling van een datacenter mee. Een energiemeter tussen het stopcontact en de computer telt de hele computer."),
        L.watch_out("Een gok is geen meting. Schrijf op hoe je aan het vermogen kwam: afgelezen, gemeten of gegokt uit een datasheet. Een gok uit het hoogste vermogen van een chip kan meerdere keren te hoog zijn."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om de energie van je eigen run te meten:

    1. Lees `time.perf_counter()` af vlak voor en vlak na de training: het verschil is het aantal seconden.
    2. Vind het vermogen: lees een energieteller af waar dat kan, meet het vermogen elke paar seconden, of gok, en zeg dat je gokte.
    3. Joule is watt keer seconden; deel door 3.600 voor wattuur, en nog eens door 1.000 voor kilowattuur.
    4. Vermenigvuldig het aantal kilowattuur met de carbon intensity van je stroomnet op dat uur: het aantal gram CO2.
    5. Om runs of modellen op dezelfde taak te vergelijken: deel de energie door de accuracy in punten.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het cijfer-MLP van [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl), tien epochs, met de tijd erbij. `nn.Sequential(...)` zet layers achter elkaar, dus heeft `model` dezelfde layers als `DigitsMLP(64)`, zonder eigen class. Het lezen van een energieteller lukt niet op elke computer, dus gokt de cel het vermogen zoals CodeCarbon bij een onbekende processor: 4 W per thread, met `os.cpu_count()` voor het aantal threads van je processor. De training duurt een seconde of twee. Voer de cel uit.
    """)
    return


@app.cell
def example_measure():
    import os
    import time
    import numpy as np
    import torch
    from torch import nn
    from torch.utils.data import DataLoader, TensorDataset

    # 1. de cijfers, en het MLP van het cijferproject: 784 pixels, 64 hidden units, 10 logits
    data = np.load("data/qmnist-small.npz")
    X = torch.tensor(data["train_images"], dtype=torch.float32) / 255
    y = torch.tensor(data["train_labels"], dtype=torch.int64)
    X_test = torch.tensor(data["test_images"], dtype=torch.float32) / 255
    y_test = torch.tensor(data["test_labels"], dtype=torch.int64)
    loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(784, 64), nn.ReLU(), nn.Linear(64, 10))
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=0.5)

    # 2. tien epochs, met de klok vlak voor en vlak na afgelezen
    torch.manual_seed(2)
    before = time.perf_counter()
    for epoch in range(10):
        for xb, yb in loader:
            loss = loss_fn(model(xb), yb)
            opt.zero_grad()
            loss.backward()
            opt.step()
    seconds = time.perf_counter() - before

    # 3. de accuracy op de testcijfers, in eval mode en zonder graaf
    model.eval()
    with torch.no_grad():
        accuracy = (model(X_test).argmax(dim=1) == y_test).float().mean().item()

    # 4. het vermogen, gegokt zoals CodeCarbon doet: 4 W per thread
    watts = 4 * os.cpu_count()
    joules = watts * seconds
    print("seconden:", round(seconds, 2), "  watt, gegokt:", watts)
    print("joule:", round(joules, 1), "  wattuur:", round(joules / 3600, 4))
    print("accuracy:", round(accuracy, 3), "  joule per punt:", round(joules / (100 * accuracy), 3))
    print("gram CO2 bij 262 gram per kWh:", round(joules / 3600 / 1000 * 262, 5))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Op de computer van de course (met 4 threads) duurde de training ongeveer 0,74 seconden: 16 W keer 0,74 s is ongeveer 12 joule, 0,0033 Wh, en het MLP las 929 van de 1.000 testcijfers goed, dus 0,127 joule per punt. Een waterkoker van 2.000 W gebruikt zoveel energie in minder dan een honderdste seconde. Je eigen getallen verschillen per computer, en de 4 W per thread is een gok: je processor kan minder of meer trekken.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_energy():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van vermogensmetingen naar wattuur

        Een tool met vermogensmetingen leest elke paar seconden het aantal watt af en telt elke meting zoveel seconden mee. `energy_wh(watts, every)` moet het aantal wattuur van een run teruggeven uit `watts` (een lijst van metingen in watt, één per `every` seconden). `joules` begint op 0, en de loop neemt de metingen één voor één als `w`. Vervang de `...` zodat `joules` groeit met het aantal joule van elke meting; de laatste regel maakt van joule wattuur. De check roept `energy_wh(SAMPLES, 15)` aan, met `SAMPLES = [14, 41, 43, 42, 44, 25, 42, 19]`: een training van twee minuten op een laptop, elke 15 seconden gemeten zoals CodeCarbon standaard doet, verzonnen. Dat moet `1.125` geven.
        """),
        L.task("Laat `energy_wh` het aantal wattuur van een run teruggeven uit de vermogensmetingen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_energy():
    box_energy = L.code_box("energy", lines=6)
    box_energy
    return (box_energy,)


@app.cell(hide_code=True)
def check_energy(box_energy):
    result_energy = L.check("energy", box_energy.value)
    result_energy
    return (result_energy,)


@app.cell(hide_code=True)
def hints_energy():
    L.hints(
        "energy",
        [
            "Tel bij elke meting `w` het aantal joule van de meting op bij `joules`: `w` watt gedurende `every` seconden.",
            "Twee metingen van 10 W en 20 W, elke 3 seconden één: 10 × 3 + 20 × 3 = 90 joule, en dat is 0,025 Wh.",
            "`        joules = joules + ___`",
        ],
        why="`joules = joules + w * every` telt elke meting mee voor de seconden tot de volgende meting, en telt het aantal joule op bij het aantal tot nu toe. De acht metingen van de laptop geven 4.050 joule: ongeveer 1,13 Wh.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_grams():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Gram CO2, uur voor uur

        Een lange run duurt uren, elk met een eigen carbon intensity. `grams_co2(wh, intensity)` moet het aantal gram CO2 van een run teruggeven uit twee even lange lijsten: `wh[i]` is het aantal wattuur van de run in uur `i`, en `intensity[i]` de carbon intensity van dat uur in gram per kWh. `grams` begint op 0, en de loop gaat met `range(len(wh))` door de uren als `i`. Vervang de `...` zodat `grams` groeit met het aantal gram van elk uur. De check roept `grams_co2([300, 300, 300, 150], [420, 380, 300, 260])` aan: een GPU van 300 W gedurende drie en een half uur, op een avond met steeds schonere stroom. Dat moet `369` geven.
        """),
        L.task("Laat `grams_co2` het aantal gram CO2 van een run teruggeven, uur voor uur."),
    ])
    return


@app.cell(hide_code=True)
def exercise_grams():
    box_grams = L.code_box("grams", lines=6)
    box_grams
    return (box_grams,)


@app.cell(hide_code=True)
def check_grams(box_grams):
    result_grams = L.check("grams", box_grams.value)
    result_grams
    return (result_grams,)


@app.cell(hide_code=True)
def hints_grams():
    L.hints(
        "grams",
        [
            "Tel bij elk uur `i` het aantal kilowattuur van het uur (`wh[i]` gedeeld door 1.000) keer `intensity[i]` op bij `grams`.",
            "500 Wh in een uur bij 200 gram per kWh: 0,5 kWh × 200 = 100 gram. Een tweede uur van 500 Wh bij 100 gram telt er 50 gram bij.",
            "`        grams = grams + ___ * intensity[i]`",
        ],
        why="`grams = grams + wh[i] / 1000 * intensity[i]` maakt van het aantal wattuur van elk uur kilowattuur en vermenigvuldigt dat met de carbon intensity van het uur. De run in de avond stoot 369 gram CO2 uit; dezelfde energie bij een vaste 475 gram (het wereldgemiddelde van CodeCarbon) zou 499 gram geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_point():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Joule per punt accuracy

        `per_point(joules, accuracy)` moet een dict teruggeven met voor elke run `name` in `joules` het aantal joule per punt accuracy: `joules[name]` is de energie van de run, en `accuracy[name]` de accuracy als deel van 1, zoals `0.929`; 92,9% is 92,9 punten. `result` begint leeg. Vervang de `...` zodat `result[name]` het aantal joule per punt van de run krijgt. De check roept `per_point(JOULES, ACCURACY)` aan met vier runs van het cijfer-MLP op de computer van de course, bij 16 W: `JOULES = {"mlp16": 12.0, "mlp64": 11.8, "mlp256": 49.9, "mlp1024": 78.6}` en `ACCURACY = {"mlp16": 0.902, "mlp64": 0.929, "mlp256": 0.937, "mlp1024": 0.939}`. Het getal in elke naam is het aantal hidden units. `"mlp64"` moet ongeveer `0.127` krijgen.
        """),
        L.task("Laat `per_point` het aantal joule per punt accuracy van elke run teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_point():
    box_point = L.code_box("point", lines=6)
    box_point
    return (box_point,)


@app.cell(hide_code=True)
def check_point(box_point):
    result_point = L.check("point", box_point.value)
    result_point
    return (result_point,)


@app.cell(hide_code=True)
def hints_point():
    L.hints(
        "point",
        [
            "Geef voor elke `name` aan `result[name]` de energie `joules[name]` gedeeld door het aantal punten accuracy: `accuracy[name]` keer 100.",
            "Een run van 93 joule met een accuracy van 0,93 heeft 93 punten: 93 / 93 = 1 joule per punt.",
            "`        result[name] = joules[name] / ___`",
        ],
        why="`result[name] = joules[name] / (100 * accuracy[name])` deelt de energie door het aantal punten. De haakjes tellen: zonder haakjes deelt Python door 100 en vermenigvuldigt Python daarna met de accuracy. Het MLP met 64 hidden units kost 0,127 joule per punt, het MLP met 1.024 units 0,837: 6,6 keer zoveel, voor 1 punt meer.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Elke paar seconden gemeten

    Het vermogen van de laptoptraining van twee minuten uit oefening 1, seconde voor seconde, verzonnen. Kies hoeveel seconden een tool wacht tussen twee metingen, van 1 tot 60. De dunne lijn is het vermogen per seconde; de blokken zijn wat de tool telt (elke meting tot de volgende meting). De tool telt de oppervlakte van de blokken; de energie is de oppervlakte onder de lijn.
    """)
    return


@app.cell(hide_code=True)
def demo_every():
    L.explore("every", "seconden tussen metingen", lambda _v: C.frame(_v, L.lang), start=15, values=C.DEMO_VALUES, role="",
              task="Ga van 1 naar 60 seconden: bij welke tussentijd zit de telling er het verst naast, en welk deel van de run mist de tool?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Bij 60 seconden valt de eerste meting voor het begin van de training (bij 14 W), en telt de meting een hele minuut training mee: de tool telt 0,967 Wh, 17% te weinig. Bij 15 seconden valt één meting in een korte pauze van de training, en is de telling 3,8% te laag. Een korte run krijgt weinig metingen, dus weegt één meting met pech zwaar. Een energieteller telt elk moment op: voor en na afgelezen mist de teller niets.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_stars():
    mo.md(r"""
    ### Oefening 4. Wat de sterren zeggen

    De AI Energy Score geeft binnen dezelfde taak één model voor samenvattingen 5 sterren, en een ander model 2 sterren.
    """)
    return


@app.cell(hide_code=True)
def choice_stars_cell():
    choice_stars = L.choice(
        "stars",
        question="Wat vertellen de sterren je?",
        options={
            "better": "Dat het eerste model betere samenvattingen schrijft, want de sterren beoordelen het hele model",
            "right": "Dat het eerste model minder GPU-energie gebruikte voor dezelfde 1.000 voorbeelden, vergeleken met de andere modellen van de taak",
            "half": "Dat het eerste model minder dan de helft van de energie van het tweede gebruikt, want 5 is meer dan twee keer 2",
            "forever": "Dat het eerste model bij de volgende update ook 5 sterren houdt, want de energie van een model op dezelfde taak en dezelfde GPU blijft gelijk",
        },
        correct="right",
        why={
            "right": "De sterren vergelijken GPU-energie binnen één taak, met de andere gemeten modellen. Over de kwaliteit van de samenvattingen zeggen de sterren niets: zet voor de kwaliteit de energie naast de accuracy, zoals bij de energie per punt accuracy.",
            "better": "De sterren komen alleen uit de GPU-energie. Welk getal zou zeggen hoe goed de samenvattingen zijn?",
            "half": "De sterren delen het bereik van de laagste tot de hoogste energie in vijf gelijke delen. Zeggen 5 en 2 sterren hoeveel keer zoveel het tweede model gebruikt?",
            "forever": "De sterren worden bij elke update opnieuw berekend, als er nieuwe modellen bij komen. Wat gebeurt er met een model met 5 sterren als veel nieuwe modellen nog minder gebruiken?",
        },
    )
    choice_stars
    return (choice_stars,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Hoeveel energie kost één antwoord?](/course/open/sys-energy-per-answer?lang=nl) schatte energie uit FLOPs; deze les meet energie: de seconden van een run keer het vermogen (afgelezen van een teller, gemeten of gegokt), en het aantal gram CO2 uit de carbon intensity van het stroomnet. Per punt accuracy zie je wat een beetje meer accuracy kost, zoals op de leaderboards voor energie. De volgende les is *Wat een GPU echt kost: total cost of ownership*: de energie wordt een van de kosten van een GPU, naast de prijs en het aantal jaren dat de GPU meegaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_stars, result_energy, result_grams, result_point):
    L.wrap_up(result_energy, result_grams, result_point, choice_stars)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
