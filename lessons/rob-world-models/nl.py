# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-world-models. Route: course/route/lessen/robotica.yaml. Checks, het karretje, het geleerde model, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-world-models", "nl")
    C = L.checks   # het karretje, het geleerde model MODEL, de kandidaten, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Een wereld in een computer: physics simulators](/course/open/rob-simulators?lang=nl) en [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_simulators():
    quick_simulators = L.choice(
        "quick-euler",
        question="In de stap van Euler van een simulator heeft een bal hoogte `y` en snelheid `v`. Wat is de hoogte één tijdstap `dt` later?",
        options={
            "right": "`y + v * dt`",
            "dt": "`y + dt`",
            "speed": "`y + v`, want de snelheid zegt al hoe ver de bal per seconde gaat",
        },
        correct="right",
        why={
            "right": "De bal beweegt `dt` seconden met de snelheid van het begin van de stap. Een geleerd model van een karretje in deze les verplaatst de plek op dezelfde manier.",
            "dt": "Hoe ver gaat een bal in `dt` seconden, bij een snelheid van `v` meter per seconde? Zie [Een wereld in een computer: physics simulators](/course/open/rob-simulators?lang=nl).",
            "speed": "Een tijdstap is korter dan een seconde: hoe ver gaat de bal in `dt` seconden? Zie [Een wereld in een computer: physics simulators](/course/open/rob-simulators?lang=nl).",
        },
    )
    quick_simulators
    return (quick_simulators,)


@app.cell(hide_code=True)
def quick_check_regression():
    quick_regression = L.choice(
        "quick-matmul",
        question="`X` heeft vorm (20, 2), één rij per opgenomen stap, en `w` heeft vorm (2,). Wat geeft `X @ w`?",
        options={
            "right": "20 voorspellingen, één per rij",
            "two": "2 getallen, één per kolom",
            "table": "Een tabel van 20 bij 2: elk getal van `X` keer het bijbehorende gewicht",
        },
        correct="right",
        why={
            "right": "Elke rij van `X` keer `w` geeft één getal, de gewogen som van de rij. In deze les bevat een rij de snelheid van een karretje en een duw, en `w` de twee getallen van een geleerd model.",
            "two": "(20, 2) keer (2,): welk van de getallen blijft over? Zie [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl).",
            "table": "`@` vermenigvuldigt en telt op: hoeveel getallen geeft elke rij? Zie [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl).",
        },
    )
    quick_regression
    return (quick_regression,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een robot leert door te proberen, en een poging met een echte robot kost tijd, slijt de motoren en kan dingen breken. Kan een robot voorspellen wat een action doet, dan kan de robot de action eerst in gedachten proberen, en alleen de beste uitvoeren. Zo'n model van wat actions met de wereld doen heet een world model. In deze les leert een robot een model van een karretje uit 20 opgenomen stappen. Met dat model bedenkt de robot waar het karretje heen gaat, en kiest de robot de duwen om het karretje bij een doel te krijgen.

    **Een voorbeeld uit het dagelijks leven.** Je ziet het al voor je als je een auto tussen twee andere parkeert: nu insturen, en de achterkant zwaait daarheen. Je probeert de beweging eerst in gedachten, en draait pas daarna aan het stuur. Hoe verder vooruit je denkt, hoe minder zeker je bent: na één beweging weet je waar de auto staat; na vijf gok je.
    """)
    return


@app.cell(hide_code=True)
def predict_drift():
    guess_drift = L.guess(
        "drift",
        question="Een geleerd model van een karretje zit na één stap 5 millimeter per seconde naast de echte snelheid. Bij een vaste duw laat de robot het model 40 stappen vooruit bedenken, 4 seconden. Hoe ver zit de plek er dan naast?",
        options={
            "right": "Ongeveer een halve meter",
            "tiny": "Minder dan een centimeter",
            "sum": "Ongeveer 2 centimeter: 5 millimeter per seconde, 4 seconden lang",
        },
        reveal="**Ongeveer een halve meter: 50 cm.** Het model begint elke stap bij de eigen voorspelling, en een fout in één stap neemt het model mee naar de volgende stap, waar de fout groeit. Dit model verwacht iets te veel wrijving: het bedachte karretje raakt met elke stap verder achter. Na 20 stappen zit het model er 6 cm naast, na 40 stappen 50 cm.",
    )
    guess_drift
    return (guess_drift,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een model van wat actions doen.** De **state** van een robot en de omgeving is wat je nu moet weten om te voorspellen wat er komt: voor een karretje op een rails de plek `x` en de snelheid `v`. Een action verandert de state; hier is de action een duw `u`, van −1 tot 1. Een **dynamics model** voorspelt de volgende state uit de state en de action. Het model in deze les is lineair: de volgende snelheid is `a * v + c * u`, en de plek verandert met de snelheid, net als in de stap van Euler van een simulator. De getallen `a` en `c` zijn geleerd. De robot neemt 20 stappen op met willekeurige duwen, met een snelheidssensor met een kleine afwijking, en fit `a` en `c` door de gekwadrateerde fout van de voorspelde snelheden zo klein mogelijk te maken. De uitkomst is `a` = 0,941 en `c` = 0,205; de simulator van de course, hier het echte karretje, heeft 0,95 en 0,2.
        """),
        mo.Html(C.fit_html(L.lang)),
        mo.md(r"""
        **Bedenken.** Met een dynamics model kan een robot **bedenken** wat er gebeurt: begin bij de state van nu, voorspel de volgende state bij de eerste action, en geef de voorspelling weer aan het model voor de volgende action. De plekken uit het model vormen samen het bedachte pad. Elke stap begint bij een voorspelling, en niet bij een meting, en kleine fouten tellen op: dat is de halve meter uit de vraag hierboven.

        **Plannen in het model.** Om een doel te halen bedenkt de robot een paar reeksen actions, elk een **kandidaat**, en houdt de kandidaat met het bedachte einde het dichtst bij het doel. Daarna voert de robot de eerste action uit, meet de state opnieuw, en plant opnieuw vanaf daar: het model hoeft alleen een kort stuk vooruit te kloppen. PETS, uit 2018, plande zo met vijf geleerde modellen samen, en PlaNet, uit hetzelfde jaar, met camerabeelden.

        **Van een karretje naar video.** Een dynamics model van een karretje heeft twee getallen. Een **video world model** voorspelt de volgende beelden van een video uit de beelden tot nu toe en een action, zoals een beweging van een robotarm of een toets in een spel. Genie, van Google DeepMind in 2024, leerde dat uit 30.000 uur video van 2D-platformspellen, zonder labels voor de actions; Cosmos, van NVIDIA in januari 2025, uit ongeveer 20 miljoen uur video, voor robots en zelfrijdende auto's. De twee modellen bedenken op de manier van jouw `imagine`: elk voorspeld beeld gaat weer het model in.
        """),
        mo.Html(C.kinds_html(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **state** | wat je nu moet weten om te voorspellen wat er komt; voor het karretje de plek en de snelheid | `x, v` |
        | **dynamics model** | een model om de volgende state te voorspellen uit de state van nu en een action | `step(model, x, v, u)` |
        | **bedenken** | een model laten doorrekenen op de eigen voorspellingen, de ene action na de andere, zonder de echte wereld | `imagine(model, x, v, actions)` |
        | **kandidaat** | één reeks actions om in gedachten te proberen | `candidates` |
        | **video world model** | een model om de volgende beelden van een video te voorspellen uit de beelden tot nu toe en een action | — |
        """),
        L.watch_out("Zit een model bij één stap een beetje ernaast, dan kan het na veel stappen ver ernaast zitten. Plan alleen zo ver vooruit als het model dicht bij de werkelijkheid blijft, en plan na elke stap opnieuw, vanaf wat de sensoren meten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo laat je een robot in gedachten plannen met een geleerd model:

    1. Neem stappen van de robot op: de state, de action, en de state een stap later.
    2. Fit er een dynamics model op, met een kleine gekwadrateerde fout.
    3. Bedenk een reeks actions: laat het model rekenen vanaf de state van nu, elke stap op de voorspelling van de vorige stap.
    4. Bedenk elke kandidaat, en houd de kandidaat met het einde het dichtst bij het doel.
    5. Voer de eerste action uit, meet de state, en plan opnieuw vanaf daar.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept. Hier staan vijf exacte stappen van het karretje, uit de simulator: elke rij van `_X` bevat de snelheid en de duw, en `_y` bevat de snelheid een stap later. Gradient descent, zoals in [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl), zoekt de twee getallen met de beste voorspelling van `_y`; het model heeft geen bias term. De cel print de twee getallen na 10, 20 en 30 stappen. Voer de cel uit.
    """)
    return


@app.cell
def example_fit():
    import numpy as np

    # vijf stappen van het karretje: de snelheid (m/s) en de duw
    _X = np.array([[0.0, 1.0], [1.0, 1.0], [2.0, 0.0], [1.5, -1.0], [0.5, 0.5]])
    _y = np.array([0.2, 1.15, 1.9, 1.225, 0.575])   # de snelheid een stap later
    _w = np.zeros(2)                                 # de getallen a en c
    for _round in range(3):
        for _k in range(10):
            _r = _y - _X @ _w
            _grad_w = -2 * (_r @ _X) / len(_y)
            _w = _w - 0.2 * _grad_w
        print((_round + 1) * 10, round(_w[0], 3), round(_w[1], 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Na 30 stappen heeft gradient descent 0,95 en 0,2 gevonden, de getallen van de simulator: met exacte data is de fit exact. De 20 opgenomen stappen van de robot zelf komen van een snelheidssensor met een afwijking van ongeveer 2 cm/s, en geven `MODEL`: 0,941 en 0,205, dichtbij en net niet goed.

    Hieronder zet de schuif hoe ver vooruit `MODEL` een vaste duw vanuit stilstand bedenkt, van 5 tot 40 stappen. De lijn laat zien hoe ver de bedachte plek ligt van de plek van het karretje in de simulator.
    """)
    return


@app.cell(hide_code=True)
def explore_ahead_cell():
    explore_ahead = L.explore("ahead", "Stappen vooruit bedacht", lambda _v: C.horizon_frame(_v, L.lang),
                              start=C.START_HORIZON, values=list(C.HORIZONS), role="",
                              task="Zoek hoeveel stappen het model hoogstens vooruit kan bedenken en binnen 10 cm van de simulator kan blijven.")
    explore_ahead
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Het model blijft tot 20 stappen, 2 seconden, binnen 10 cm; na 40 stappen zit het model er 50 cm naast. Een robot met dit model kijkt alleen een kort stuk vooruit, en plant na elke stap opnieuw vanaf de metingen van de sensoren: de fouten krijgen geen tijd om op te stapelen. DayDreamer, uit 2022, leerde world models op vier echte robots, zonder simulator: een robot op vier poten leerde in ongeveer een uur van de rug te rollen, op te staan en te lopen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén stap van het model

        `step(model, x, v, u)` krijgt de geleerde getallen `model`, als `[a, c]`, de state van het karretje, met plek `x` en snelheid `v`, en de duw `u`. De functie moet de volgende plek en snelheid geven, `x_next, v_next`. De volgende snelheid is `a * v + c * u`, met `model[0]` als `a` en `model[1]` als `c`. De plek verandert zoals in de stap van Euler van een simulator: met `DT` keer de snelheid aan het begin van de stap, met `DT` gelijk aan 0,1 seconde. Vervang de twee keer `...`. De check roept `step(MODEL, 0.0, 1.0, 0.5)` aan, met het karretje op 0 m, een snelheid van 1 m/s en een halve duw, en probeert vijf andere states en modellen. De afbeelding tekent wat je `step` doet als je functie 30 keer achter elkaar draait, met 3 seconden een vaste duw.
        """),
        L.task("Vul de twee keer `...` in, zodat `step` de volgende plek en snelheid volgens het model geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=6)
    box_step
    return (box_step,)


@app.cell(hide_code=True)
def check_step(box_step):
    result_step = L.check("step", box_step.value)
    result_step
    return (result_step,)


@app.cell(hide_code=True)
def hints_step():
    L.hints(
        "step",
        [
            "Stap 3 van het recept, voor één stap. Het commentaar zegt hoe de volgende snelheid uit `v` en `u` ontstaat. En met welke snelheid verandert de plek in een stap van Euler?",
            "`model[0]` is `a` en `model[1]` is `c`. De plek verandert met `DT` keer `v`, de snelheid aan het begin van de stap.",
            "`v_next = model[0] * v + model[1] * u`, en `x_next = x + DT * ___`",
        ],
        why="`model[0] * v + model[1] * u` houdt 0,941 van de snelheid over en telt er 0,205 keer de duw bij op, en `x + DT * v` verplaatst het karretje 0,1 m bij een snelheid van 1 m/s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_imagine():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een pad bedenken

        `imagine(model, x, v, actions)` krijgt het model, de state om mee te beginnen, en `actions`, een lijst duwen, één per stap. De functie moet de lijst plekken volgens het model geven, één na elke duw. `path` begint leeg, en de `for`-regel gaat elke duw `u` langs. `step` is van de course zelf, net als in oefening 1. Een regel `x, v = ...` zet de twee waarden van `step` in `x` en `v`, en de volgende ronde begint dan bij de voorspelling; `path.append` zet een plek achteraan. Vervang de twee keer `...`. De check roept `imagine(MODEL, 0.0, 0.0, PUSHES)` aan, vanuit stilstand: `PUSHES` duwt 5 stappen en remt 5 stappen, `[1.0] * 5 + [-1.0] * 5`. De check probeert ook vijf andere lijsten duwen en modellen. De afbeelding tekent een langere reeks met je functie: 2 seconden duwen, en dan 2 seconden remmen.
        """),
        L.task("Vul de twee keer `...` in, zodat `imagine` de plekken volgens het model geeft, één na elke duw."),
    ])
    return


@app.cell(hide_code=True)
def exercise_imagine():
    box_imagine = L.code_box("imagine", lines=8)
    box_imagine
    return (box_imagine,)


@app.cell(hide_code=True)
def check_imagine(box_imagine):
    result_imagine = L.check("imagine", box_imagine.value)
    result_imagine
    return (result_imagine,)


@app.cell(hide_code=True)
def hints_imagine():
    L.hints(
        "imagine",
        [
            "Stap 3 van het recept. Welke functie geeft de volgende state, en met welke duw uit de lijst?",
            "`step(model, x, v, u)` geeft de volgende plek en snelheid. Het pad bewaart alleen de plek.",
            "`x, v = step(model, x, v, u)`, en daarna `path.append(___)`",
        ],
        why="`x, v = step(model, x, v, u)` laat elke ronde beginnen waar de vorige ronde eindigde, en `path.append(x)` bewaart de plek. Het model bedenkt op de eigen voorspellingen, zonder iets te meten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_plan():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Plannen in het model

        `plan(model, x, v, candidates, goal)` krijgt het model, de state van nu, `candidates`, een lijst reeksen duwen, en `goal`, de plek waar het karretje moet eindigen. De functie moet de kandidaat geven met het bedachte pad met het einde het dichtst bij `goal`. `best` begint als de eerste kandidaat, en de `for`-regel gaat elke reeks `actions` langs. `imagine` is van de course zelf, net als in oefening 2, en `[-1]` geeft het laatste element van een lijst. De `if`-regel vergelijkt `abs(end - goal)`, de afstand van `end` tot het doel, met hetzelfde voor `best`. Vervang de twee keer `...`: waar het model het karretje met `actions` aan het eind verwacht, en wat `best` wordt. De check roept `plan(MODEL, 0.0, 0.0, CANDIDATES, 2.0)` aan: de zes kandidaten duwen 4, 6, 8, 10, 12 of 14 stappen en laten het karretje dan uitrollen, 20 stappen in totaal, met een doel van 2 m. De check probeert ook zes andere doelen, states en kandidaten. De afbeelding tekent de zes bedachte kandidaten van het model en je keuze.
        """),
        L.task("Vul de twee keer `...` in, zodat `plan` de kandidaat met het einde het dichtst bij `goal` in het model geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_plan():
    box_plan = L.code_box("plan", lines=9)
    box_plan
    return (box_plan,)


@app.cell(hide_code=True)
def check_plan(box_plan):
    result_plan = L.check("plan", box_plan.value)
    result_plan
    return (result_plan,)


@app.cell(hide_code=True)
def hints_plan():
    L.hints(
        "plan",
        [
            "Stap 4 van het recept. De `if`-regel laat zien hoe het einde van `best` ontstaat: wat is hetzelfde voor `actions`?",
            "`imagine(model, x, v, actions)[-1]` is de laatste plek van het bedachte pad. Ligt de plek dichter bij het doel, dan wordt de reeks zelf `best`.",
            "`end = imagine(model, x, v, actions)[-1]`, en `best = ___`",
        ],
        why="`imagine(model, x, v, actions)[-1]` is waar het model het karretje na de laatste duw verwacht, en `best = actions` bewaart de reeks. Met 10 stappen duwen eindigt het karretje in het model op 2,01 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_dream():
    mo.md(r"""
    ### Oefening 4. Trainen in een droom
    """)
    return


@app.cell(hide_code=True)
def choice_dream_cell():
    choice_dream = L.choice(
        "dream",
        question="Een robot leert een policy alleen in het eigen world model, en probeert de policy nooit in een simulator of de echte wereld. In het model scoort de policy steeds beter. Wat is het gevaar?",
        options={
            "right": "De policy leert de fouten van het model te gebruiken",
            "slow": "De policy leert langzamer dan in de echte wereld",
            "same": "Er is geen gevaar: een policy met een goede score in het model scoort in de echte wereld net zo goed",
        },
        correct="right",
        why={
            "right": "Een policy met alleen het model als wereld vindt alles met een hoge score in het model, ook op de plekken waar het model fout zit. In World Models uit 2018 kon een policy na training in de droom van een spel valsspelen op de gebreken van het model; een willekeuriger droom maakte valsspelen zinloos. Een robot test wat de robot in het model geleerd heeft in de echte wereld, en leert het model opnieuw uit wat de robot daar ziet.",
            "slow": "Trainen in een model gaat snel: geen motoren, geen wachten. Wat gaat er mis als het model en de wereld verschillen?",
            "same": "Hoe ver zat het model ernaast na 40 stappen van de schuif?",
        },
    )
    choice_dream
    return (choice_dream,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In de techniek heet het bouwen van een model van een machine uit metingen systeemidentificatie. In maart 2018 leerde World Models, van David Ha en Jürgen Schmidhuber, modellen van twee spellen uit de beelden: een netwerk om elk beeld tot een paar getallen samen te persen, een netwerk om het volgende te voorspellen, en een kleine controller. In een spel met vuurballen om te ontwijken werd de controller helemaal in het model getraind, en hield de controller daarna ook in het echte spel stand. Later in 2018 plande PETS met vijf geleerde modellen samen, en plande PlaNet vanuit camerabeelden; Dreamer leerde in 2019 een policy in het eigen world model, voor 20 taken met beelden. In 2022 leerde DayDreamer op vier echte robots, zonder simulator. DreamerV3, in Nature in april 2025, verzamelde diamanten in Minecraft vanaf nul, zonder data van mensen. Daarna kwamen video world models. UniSim trainde in 2023 policies voor robots alleen in een geleerde videosimulator, en de policies werkten in de echte wereld. Genie leerde in februari 2024 speelbare 2D-werelden uit 30.000 uur video van spellen, en Genie 3 houdt sinds augustus 2025 werelden in 720p en 24 beelden per seconde een paar minuten samenhangend. In januari 2025 bracht NVIDIA Cosmos uit, video world models met gewichten om vrij te downloaden, en in mei 2025 leerde een humanoïde robot via DreamGen van NVIDIA 22 nieuwe gedragingen uit bedachte video's, vanuit demonstraties van één enkele taak. In juni 2025 leerde V-JEPA 2 van Meta van meer dan een miljoen uur video, daarna van minder dan 62 uur robotvideo, en plande het model pick-and-place voor robotarmen in twee onbekende labs. En in januari 2026 liet het robotbedrijf 1X een world model een video van een taak bedenken voor de eigen humanoïde robot, en zette het bedrijf de video om in actions.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Een dynamics model is een simulator, zoals in [Een wereld in een computer: physics simulators](/course/open/rob-simulators?lang=nl), alleen geleerd uit data en niet met de hand geschreven: er is ook een reality gap, en het verschil groeit naarmate het model verder vooruit bedenkt. Het model is gefit met gradient descent, zoals in [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl). Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Robots in fabrieken en magazijnen*, zie je waar robots vandaag werken, van armen om te lassen en te monteren tot robots om in magazijnen de stellingen naar mensen te brengen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_dream, result_imagine, result_plan, result_step):
    L.wrap_up(result_step, result_imagine, result_plan, choice_dream)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
