# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les fuzzy-sets. Route: course/route/lessen/onzekerheid.yaml. Checks, de voorspellingen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-sets", "nl")
    C = L.checks   # warm, scherp en fuzzy, de voorspellingen voor morgen, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl) en [Rekenen zonder loops](/course/open/np-vectorization?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_epistemic():
    quick_epistemic = L.choice(
        "quick-epistemic",
        question="Je gooit een punaise 1.000 keer in plaats van 100 keer. Welke onzekerheid wordt kleiner?",
        options={
            "right": "Niet weten hoe vaak de punt omhoog wijst",
            "next": "Niet weten hoe de volgende worp landt",
            "both": "Beide soorten",
            "neither": "Geen van beide, want de punaise en het aandeel blijven hetzelfde, hoe vaak je ook gooit",
        },
        correct="right",
        why={
            "right": "Het aandeel niet kennen is epistemische onzekerheid, en deze krimpt met elke worp. De volgende worp blijft toeval. Deze les voegt een derde soort niet weten toe, waarbij helemaal niets onbekend is.",
            "next": "De volgende worp kan nog alle kanten op, ook als je het aandeel precies kent. Welke van de twee neemt data weg? Zie [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl).",
            "both": "Hoe zeker ben je van de volgende worp, met een aandeel van precies 0,6? Zie [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl).",
            "neither": "Het aandeel blijft hetzelfde, en je schatting ervan wordt beter. Wat doet de spreiding van de schatting bij meer worpen? Zie [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl).",
        },
    )
    quick_epistemic
    return (quick_epistemic,)


@app.cell(hide_code=True)
def quick_check_arrays():
    quick_arrays = L.choice(
        "quick-arrays",
        question="`temps = np.array([18, 23, 28])`. Wat geeft `(temps - 18) / 10`?",
        options={
            "right": "`array([0. , 0.5, 1. ])`",
            "error": "Een fout: je kunt geen getal van een hele array aftrekken",
            "middle": "0,5, de middelste waarde",
            "tens": "`array([0, 5, 10])`",
        },
        correct="right",
        why={
            "right": "NumPy trekt 18 van elke waarde af en deelt elke waarde door 10, zonder loop. Deze les rekent op dezelfde manier uit hoe warm een hele array temperaturen is.",
            "error": "Rekenen met een array en één getal werkt op elke waarde. Wat is 23 − 18, gedeeld door 10? Zie [Rekenen zonder loops](/course/open/np-vectorization?lang=nl).",
            "middle": "De berekening geeft een uitkomst per temperatuur, en niet één voor alles samen. Hoeveel waarden komen eruit? Zie [Rekenen zonder loops](/course/open/np-vectorization?lang=nl).",
            "tens": "Dat is `temps - 18`, zonder de deling. Wat doet `/ 10` met elke waarde? Zie [Rekenen zonder loops](/course/open/np-vectorization?lang=nl).",
        },
    )
    quick_arrays
    return (quick_arrays,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel woorden hebben geen scherpe grens: warm, lang, dichtbij, snel, goedkoop. Mensen handelen de hele dag naar zulke woorden, en een machine moet er ook mee kunnen rekenen, zoals een verwarming voor een prettige kamer of een trein met een zachte rem. Een scherpe grens (warm vanaf 25 °C) maakt 24,9 °C koel en 25,0 °C warm, een verschil dat niemand voelt. Een fuzzy verzameling geeft elke temperatuur in plaats van zo'n grens een graad tussen 0 en 1. Deze graad lijkt op een kans, maar is geen kans, en wie de twee verwart trekt verkeerde conclusies: een kans zegt hoe waarschijnlijk iets is, een graad zegt hoe goed een woord past.

    **Een voorbeeld uit het dagelijks leven.** Iemand vraagt of het buiten warm is. De thermometer wijst precies 22 °C aan. Je kent de temperatuur tot op een tiende graad, en toch twijfel je: “best warm”. Je twijfel gaat niet over het weer, want het weer ken je. De twijfel gaat over het woord.
    """)
    return


@app.cell(hide_code=True)
def predict_edge():
    guess_edge = L.guess(
        "edge",
        question="Een winkel noemt een dag warm vanaf 25 °C. Maandag is het 24,9 °C en dinsdag 25,0 °C. Hoe verschillend waren de twee dagen, denk je?",
        options={
            "right": "Nauwelijks verschillend, en alleen dinsdag telt als warm",
            "far": "Heel verschillend: een koele maandag en een warme dinsdag",
            "both": "Allebei warm",
            "neither": "Geen van beide was warm, want een dag moet over de grens van 25 °C heen om als warm te tellen",
        },
        reveal="**Nauwelijks verschillend, en alleen dinsdag telt als warm.** Een scherpe grens zet 24,9 °C en 25,0 °C aan twee kanten, alsof een tiende graad alles verandert. De fuzzy verzameling van deze les geeft de twee dagen 0,69 en 0,70: allebei warm in ongeveer dezelfde graad.",
    )
    guess_edge
    return (guess_edge,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Scherp en fuzzy.** Een gewone verzameling heeft een scherpe grens: een temperatuur hoort erbij of niet, 1 of 0. "Warm vanaf 25 °C" is zo'n scherpe verzameling. Een **fuzzy verzameling** geeft elke waarde een lidmaatschapsgraad tussen 0 en 1. Voor warm: 0 bij 18 °C of kouder, 1 bij 28 °C of warmer, en een rechte lijn ertussen, en 22 °C is warm in graad (22 − 18) / 10 = 0,4. Rekenen met zulke graden, waarbij een uitspraak gedeeltelijk waar kan zijn, heet **fuzzy logica**; Lotfi Zadeh stelde fuzzy verzamelingen voor in 1965.

    **Vaag is niet onzeker.** **Vaagheid** is niet weten waar de grens van een woord ligt, terwijl er aan het ding zelf niets onbekend is. Vaagheid is geen toeval: een graad van 0,4 betekent niet dat 22 °C 4 van de 10 keer warm is. De temperatuur is bekend, en een nieuwe meting geeft weer 0,4. Een kans gaat over iets wat je nog niet weet, zoals de temperatuur van morgen. Je kunt de twee naast elkaar zetten: simuleer veel temperaturen voor morgen uit een voorspelling, en het aandeel van deze temperaturen met minstens 25 °C is de kans dat het morgen warm is volgens de scherpe grens.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("nl"))
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **fuzzy verzameling** | een verzameling waar waarden gedeeltelijk bij kunnen horen, met een lidmaatschapsgraad tussen 0 en 1 | warm: 22 °C in graad 0,4 |
    | scherpe verzameling | een gewone verzameling met een scherpe grens: elke waarde hoort erbij voor 1 of 0 | warm vanaf 25 °C |
    | **fuzzy logica** | rekenen met graden tussen 0 en 1, waarbij een uitspraak gedeeltelijk waar kan zijn | "22 °C is warm" is waar in graad 0,4 |
    | **vaagheid** | niet weten waar de grens van een woord ligt, terwijl er aan het ding zelf niets onbekend is | warm, lang, dichtbij |
    | `degrees[degrees < 0] = 0` | een boolean mask links van `=`: elke waarde van `degrees` onder 0 wordt 0, de rest blijft | `[-0.4, 0.1]` wordt `[0, 0.1]` |
    | `(forecast >= 25).mean()` | het aandeel `True`: het deel van de voorspellingen met minstens 25 | 0,176 |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo geef je een vaag woord een fuzzy verzameling, en zet je er een kans naast:

    1. Kies waar het woord begint te passen (graad 0) en waar het helemaal past (graad 1): voor warm 18 °C en 28 °C.
    2. Onder het eerste punt is de graad 0; boven het tweede is de graad 1.
    3. Ertussen klimt de graad in een rechte lijn: hoe ver de waarde boven het begin ligt, gedeeld door de afstand tussen begin en eind, (t − 18) / 10.
    4. Reken met NumPy de rechte lijn voor een hele array tegelijk uit, en zet met boolean masks alles onder 0 op 0 en alles boven 1 op 1.
    5. Tel voor een kans: het aandeel gesimuleerde uitkomsten in een scherpe verzameling is de kans op deze verzameling.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 tot en met 4 van het recept voor het woord koud, helemaal passend bij 5 °C of kouder en helemaal niet bij 15 °C of warmer, voor vijf temperaturen. Daaronder een scherpe grens: koud onder 10 °C. Voer de cel uit.
    """)
    return


@app.cell
def example_cold():
    import numpy as np

    temps = np.array([2.0, 8.0, 11.0, 15.0, 20.0])
    cold = (15 - temps) / 10   # 1 bij 5 °C, 0 bij 15 °C, een rechte lijn ertussen
    cold[cold > 1] = 1         # kouder dan 5 °C: helemaal koud
    cold[cold < 0] = 0         # warmer dan 15 °C: helemaal niet koud
    print(cold)
    print(temps < 10)          # een scherpe grens: koud onder 10 °C, True of False
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    2 °C is helemaal koud, 8 °C koud in graad 0,7, 11 °C in graad 0,4, en 15 °C en 20 °C helemaal niet. De scherpe grens noemt 8 °C koud en 11 °C niet; de fuzzy verzameling zegt dat 11 °C nog een beetje koud is. Koud neemt af als de temperatuur stijgt: deze lijn begint bij 15 en trekt de temperatuur eraf. Bij warm gaat het andersom.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_warm():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe warm is één temperatuur?

        `warm(t)` geeft hoe warm de temperatuur `t` is, van 0 tot 1. De eerste `if` regelt 18 °C of kouder al. Vervang de twee keer `...`: de test voor 28 °C of warmer, en de rechte lijn ertussen, stap 3 van het recept.

        De check roept `warm(22)` aan: 0,4 moet terugkomen. Daarna nog acht: 10 °C, 18 °C, 19 °C, 24,9 °C, 25 °C, 28 °C, 31 °C en 23,5 °C.
        """),
        L.task("Maak warm 1 vanaf 28 °C, en een rechte lijn van 18 °C tot 28 °C."),
    ])
    return


@app.cell(hide_code=True)
def exercise_warm():
    box_warm = L.code_box("warm", lines=6)
    box_warm
    return (box_warm,)


@app.cell(hide_code=True)
def check_warm(box_warm):
    result_warm = L.check("warm", box_warm.value)
    result_warm
    return (result_warm,)


@app.cell(hide_code=True)
def hints_warm():
    L.hints(
        "warm",
        [
            "De eerste `if` test `t <= 18`; de tweede test het andere eind, 28 °C of warmer.",
            "De rechte lijn is 0 bij 18 °C en 1 bij 28 °C: trek 18 van `t` af, en deel door de 10 graden tussen de twee.",
            "`    if t >= ___:` en `    return (t - ___) / 10`",
        ],
        why="`if t >= 28:` maakt alles vanaf 28 °C helemaal warm, en `(t - 18) / 10` klimt van 0 bij 18 °C naar 1 bij 28 °C: 22 °C geeft 0,4, en 24,9 °C en 25 °C geven 0,69 en 0,7.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_warm_all():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een hele array tegelijk

        `warm_all(temps)` doet hetzelfde voor een array `temps` met temperaturen, zonder loop. `degrees` is de rechte lijn voor elke temperatuur, ook buiten 18 tot 28 °C, waar de lijn onder 0 of boven 1 komt. Vervang de `...` in elke `degrees[...]` door een boolean mask, zoals in het uitgewerkte voorbeeld: elke waarde van `degrees` onder 0 wordt 0, en elke waarde boven 1 wordt 1. De boolean masks kiezen waarden op de manier van [Delen van een array kiezen](/course/open/np-indexing?lang=nl).

        De check roept `warm_all(np.array([14, 19, 22, 24.9, 25, 27, 31]))` aan: een array met 0, 0,1, 0,4, 0,69, 0,7, 0,9 en 1 moet terugkomen. Daarna nog vijf: één waarde, hele getallen, 18 en 28 °C, een tabel van twee rijen, en `np.arange(16, 33, 4)`.
        """),
        L.task("Zet elke graad onder 0 op 0 en elke graad boven 1 op 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_warm_all():
    box_warm_all = L.code_box("warm_all", lines=5)
    box_warm_all
    return (box_warm_all,)


@app.cell(hide_code=True)
def check_warm_all(box_warm_all):
    result_warm_all = L.check("warm_all", box_warm_all.value)
    result_warm_all
    return (result_warm_all,)


@app.cell(hide_code=True)
def hints_warm_all():
    L.hints(
        "warm_all",
        [
            "In het uitgewerkte voorbeeld zette `cold[cold < 0] = 0` elke waarde van `cold` onder 0 op 0.",
            "Tussen de vierkante haken komt een vergelijking met `degrees` zelf: `degrees < 0` is `True` precies waar de lijn onder 0 kwam.",
            "`    degrees[degrees < ___] = 0` en `    degrees[degrees > ___] = 1`",
        ],
        why="`degrees[degrees < 0] = 0` en `degrees[degrees > 1] = 1` veranderen alleen de waarden buiten 0 tot 1, waar deze waarden ook in de array staan en welke vorm de array ook heeft: 14 °C wordt 0 en 31 °C wordt 1, en de rest houdt de rechte lijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chance_of_warm():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De kans dat het morgen warm is

        De temperatuur van morgen is nog niet bekend. De course simuleerde een voorspelling: `forecast` is een array met 1.000 temperaturen voor morgen, rond 22 °C met een spreiding van 3 °C, afgerond op een halve graad. `chance_of_warm(forecast, edge)` geeft de kans dat het morgen warm is volgens een scherpe grens `edge`. Vervang de twee keer `...`: `reached` is `True` voor elke voorspelling op of boven `edge`, en de functie geeft het aandeel `True`, stap 5 van het recept.

        De check roept `chance_of_warm(forecast, 25)` aan: 0,176 moet terugkomen. Daarna nog vijf: de grenzen 22 °C en 30 °C, en drie korte arrays, een ervan met voorspellingen van precies 25 °C.
        """),
        L.task("Geef het aandeel voorspellingen op of boven de grens."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance_of_warm():
    box_chance_of_warm = L.code_box("chance_of_warm", lines=3)
    box_chance_of_warm
    return (box_chance_of_warm,)


@app.cell(hide_code=True)
def check_chance_of_warm(box_chance_of_warm):
    result_chance_of_warm = L.check("chance_of_warm", box_chance_of_warm.value)
    result_chance_of_warm
    return (result_chance_of_warm,)


@app.cell(hide_code=True)
def hints_chance_of_warm():
    L.hints(
        "chance_of_warm",
        [
            "In het uitgewerkte voorbeeld gaf `temps < 10` voor elke temperatuur `True` of `False`. Hier heb je op of boven `edge` nodig.",
            "Het gemiddelde van een array met `True` en `False` is het aandeel `True`, zoals in de tabel met nieuwe woorden.",
            "`    reached = forecast ___ edge` en `    return reached.___()`",
        ],
        why="`forecast >= edge` is `True` voor de 176 voorspellingen met minstens 25 °C, en `reached.mean()` maakt daar een aandeel van: 0,176. Een voorspelling van precies 25 °C telt mee, en de vergelijking is `>=`.",
    )
    return


@app.cell(hide_code=True)
def text_degree():
    mo.md(r"""
    De twee getallen van deze les lijken op elkaar: beide liggen tussen 0 en 1. Toch zeggen 0,4 voor 22 °C en 0,176 voor morgen iets anders. De 0,176 krimpt of groeit naarmate je meer over morgen weet, en morgenavond is het 0 of 1. De 0,4 blijft 0,4: dit getal zegt hoe goed het woord past bij een temperatuur, en deze temperatuur is bekend.

    ### Oefening 4. Wat zegt 0,4?
    """)
    return


@app.cell(hide_code=True)
def choice_degree_cell():
    choice_degree = L.choice(
        "degree",
        question="De thermometer in een kamer wijst precies 22 °C aan, en `warm(22)` geeft 0,4. Wat zegt deze 0,4?",
        options={
            "right": "De kamer is gedeeltelijk warm, en niets is onbekend",
            "chance": "Er is 40% kans dat de kamer warm is",
            "error": "De thermometer kan er 0,4 graad naast zitten, naar boven of naar beneden",
            "later": "Bij 4 van de 10 metingen later vandaag is de kamer warm, en bij de andere 6 metingen niet",
        },
        correct="right",
        why={
            "right": "Een lidmaatschapsgraad zegt hoe goed 22 °C bij het woord warm past. De temperatuur is bekend, en er valt niets meer te leren: een nieuwe meting geeft weer 0,4. Dat is vaagheid, en geen toeval.",
            "chance": "Een kans gaat over iets wat je nog niet weet. Wat is er aan deze kamer van 22 °C nog onbekend?",
            "error": "De thermometer wijst precies 22 °C aan, en `warm` krijgt dat getal. Waar in de functie staat iets over meten?",
            "later": "Wat geeft `warm(22)` bij elke meting, als de kamer 22 °C blijft?",
        },
    )
    choice_degree
    return (choice_degree,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Een zekerdere of een vagere voorspelling

    Stel de spreiding van de voorspelling voor morgen in, van 0 °C (morgen wordt het precies 22 °C) tot 5 °C. De afbeelding toont hoe vaak elke temperatuur voorkomt in 1.000 voorspellingen, en daaronder de kans dat het morgen de scherpe grens van 25 °C haalt naast de graad waarin 22 °C warm is. Komen je `warm_all` en `chance_of_warm` door de check, dan gebruikt de afbeelding je eigen functies.
    """)
    return


@app.cell(hide_code=True)
def explore_spread():
    explore_spread_slider = mo.ui.slider(steps=list(C.SPREADS), value=C.SPREADS[0], show_value=True,
                                         label="Spreiding van de voorspelling (°C)")
    explore_spread_slider
    return (explore_spread_slider,)


@app.cell(hide_code=True)
def explore_picture(box_chance_of_warm, box_warm_all, explore_spread_slider):
    mo.Html(C.explore_html(explore_spread_slider.value, L.lang, C.learner_fn("warm_all", box_warm_all.value),
                           C.learner_fn("chance_of_warm", box_chance_of_warm.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Met een spreiding van 0 wordt het morgen precies 22 °C: de kans op minstens 25 °C is 0, en 22 °C is nog steeds warm in graad 0,40. Met een spreiding van 3 °C is de kans 0,18, en met 5 °C 0,29, terwijl de graad van 22 °C op 0,40 blijft. Een zekerdere of minder zekere voorspelling verandert de kans, en nooit de betekenis van het woord. De twee soorten kunnen elkaar ook ontmoeten: met een spreiding is ook de graad van morgen zelf onbekend, tussen 0,20 en 0,60 voor de middelste helft van de voorspellingen bij een spreiding van 3 °C. Deze twijfel komt uit de voorspelling; de graad van elke temperatuur ligt vast.

    ### Fuzzy logica in de praktijk

    Fuzzy logica duikt op waar een machine moet handelen naar vage woorden. De metro van Sendai in Japan ging op 15 juli 1987 open met een fuzzy regelaar van Hitachi voor het rijden van de treinen, en een latere les bouwt een eigen kleine regelaar. In machine learning zijn een kans en een graad allebei getallen tussen 0 en 1, en het loont om bij elk zo'n getal te vragen welk van de twee het is.

    ### Oefening 5. Vaag of onzeker?
    """)
    return


@app.cell(hide_code=True)
def choice_vague_cell():
    choice_vague = L.choice(
        "vague",
        question="Welke van deze vragen is vaag, en niet onzeker?",
        options={
            "right": "Is een kop thee van 55 °C heet?",
            "dice": "Gooit de volgende worp met een dobbelsteen een zes?",
            "rain": "Regent het morgen in Utrecht?",
            "tack": "Welk aandeel van de worpen landt deze punaise met de punt omhoog, na pas vijf worpen?",
        },
        correct="right",
        why={
            "right": "De temperatuur van de thee is bekend: 55 °C. Onduidelijk is waar heet begint, en dat is vaagheid. Een fuzzy verzameling voor heet geeft 55 °C een graad tussen 0 en 1.",
            "dice": "Een zes komt wel of niet, en na de worp weet je het. Gaat de twijfel over een woord, of over wat er gebeurt?",
            "rain": "Morgen regent het wel of niet, en overmorgen weet je welk van de twee. Is dat de grens van een woord, of toeval?",
            "tack": "Het aandeel is een vast getal, en meer worpen laten het zien. Is dat vaagheid, of een gebrek aan data?",
        },
    )
    choice_vague
    return (choice_vague,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl) splitste onzekerheid in toeval en onwetendheid; vaagheid is een derde soort niet weten, waarbij er aan het ding zelf niets onbekend is. Een fuzzy verzameling geeft elke temperatuur een graad van warm, en met het rekenen op hele arrays uit [Rekenen zonder loops](/course/open/np-vectorization?lang=nl) en twee boolean masks rekende je de graden van een week, een maand en een tabel in één keer uit. Daarnaast zette je een kans, het aandeel voorspellingen met minstens een scherpe grens, en zag je dat een zekerdere voorspelling de kans verandert en de graad niet. De volgende les, *Heel warm en niet koud: lidmaatschapsfuncties en hedges*, geeft fuzzy verzamelingen andere vormen, en combineert deze verzamelingen met en, of en niet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_degree, choice_vague, result_chance_of_warm, result_warm, result_warm_all):
    L.wrap_up(result_warm, result_warm_all, result_chance_of_warm, choice_degree, choice_vague)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
