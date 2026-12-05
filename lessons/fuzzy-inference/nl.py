# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les fuzzy-inference. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-inference", "nl")
    C = L.checks   # de regels van de ventilator, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_and():
    quick_and = L.choice(
        "quick-and",
        question="Mild is 0,5 en warm is 0,4. Wat is mild EN warm, met het minimum als EN?",
        options={
            "right": "0,4",
            "max": "0,5",
            "sum": "0,9",
            "product": "0,2, het product, want EN vermenigvuldigt in fuzzy logica altijd de twee graden",
        },
        correct="right",
        why={
            "right": "min(0,5, 0,4) = 0,4: nooit meer dan het zwakste deel. In deze les vuurt een regel met EN zo sterk.",
            "max": "0,5 is het maximum, OF. Kan mild en warm samen waarder zijn dan warm alleen? Zie [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl).",
            "sum": "Een graad loopt van 0 tot 1, en EN is nooit waarder dan het zwakste deel. Welke van de twee is het zwakst? Zie [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl).",
            "product": "Het product is een t-norm, en het minimum een andere; de vraag gaat over het minimum. Wat is de kleinste van 0,5 en 0,4? Zie [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl).",
        },
    )
    quick_and
    return (quick_and,)


@app.cell(hide_code=True)
def quick_check_triangle():
    quick_triangle = L.choice(
        "quick-triangle",
        question="Een driehoek is 0 bij 25, 1 bij 50 en weer 0 bij 75. Wat is de graad bij 70?",
        options={
            "right": "0,2",
            "wrong-way": "0,8",
            "rising": "1,8",
            "zero": "0, want 70 ligt voorbij de top van de driehoek, en alleen de top telt mee",
        },
        correct="right",
        why={
            "right": "70 ligt op de dalende kant: (75 − 70) / (75 − 50) = 0,2. Deze les gebruikt deze driehoek voor de middelste snelheid van een ventilator.",
            "wrong-way": "(70 − 50) / 25 = 0,8 meet vanaf de top, en de dalende kant is 1 bij de top. Hoe ver ligt 70 van de voet bij 75? Zie [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl).",
            "rising": "1,8 is de stijgende kant, (70 − 25) / 25, en de graad is de laagste van de twee kanten. Wat geeft de dalende kant? Zie [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl).",
            "zero": "De driehoek komt pas bij de voet op 0, bij 75. Waar tussen de top en de voet ligt 70? Zie [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl).",
        },
    )
    quick_triangle
    return (quick_triangle,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel machines draaien op vuistregels. Een ervaren operator weet dat een warme kamer een snelle ventilator nodig heeft en een milde kamer een middelste stand, zonder formule voor de precieze snelheid. Met fuzzy regels schrijft een ingenieur zulke kennis op in woorden, en volgt een machine deze kennis geleidelijk: geen sprong van middel naar snel bij één temperatuur, en wel een geleidelijk groeiende snelheid, terwijl de regels voor mild en warm het werk delen. Zo stuurt fuzzy logica ventilatoren, wasmachines, camera’s en treinen.

    **Een voorbeeld uit het dagelijks leven.** Wordt een kamer warmer, dan zet je de ventilator een stukje hoger, en daarna nog een stukje. Je rekent nooit een snelheid uit: je volgt vuistregels als: is het warm, dan draait de ventilator snel. Op een dag tussen mild en warm kom je ergens tussenin uit.
    """)
    return


@app.cell(hide_code=True)
def predict_speed():
    guess_speed = L.guess(
        "speed",
        question="Bij 22 °C vuurt de regel voor mild (dan middel, 50 %) met 0,5, en de regel voor warm (dan snel, 90 %) met 0,4. Welke snelheid verwacht je?",
        options={
            "right": "Tussen 50 % en 90 %, iets dichter bij 50 %",
            "half": "Precies 70 %, halverwege",
            "fast": "90 %, want het is warm",
            "strongest": "50 %, want alleen de regel met de sterkste vuring bepaalt de snelheid van de ventilator",
        },
        reveal="**Tussen 50 % en 90 %, iets dichter bij 50 %.** Weeg de snelheid van elke regel met hoe sterk de regel vuurt: (0,5 × 50 + 0,4 × 90) / (0,5 + 0,4) = 61 / 0,9, ongeveer 67,8 %. Beide regels tellen mee, en de regel met de sterkste vuring trekt harder. Dit is Sugeno inference, een van de twee methoden van deze les.",
    )
    guess_speed
    return (guess_speed,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Regels met woorden.** Een **fuzzy regel** heeft de vorm als voorwaarde, dan conclusie, met fuzzy verzamelingen aan beide kanten: als de temperatuur warm is, dan is de snelheid snel. De ventilator heeft drie regels: als koud, dan langzaam; als mild, dan middel; als warm, dan snel. Koud, mild en warm zijn de termen van de temperatuur uit de les over lidmaatschapsfuncties. De outputverzamelingen liggen over de snelheid van 0 tot 100 %: langzaam daalt van 1 bij 0 % naar 0 bij 50 %, middel is een driehoek van 25 % via 50 % naar 75 %, en snel klimt van 0 bij 50 % naar 1 bij 100 %.

    **Een regel vuurt gedeeltelijk.** Een regel vuurt zo sterk als de voorwaarde waar is. Bij 22 °C vuurt de regel voor koud met 0, de regel voor mild met 0,5 en de regel voor warm met 0,4. Een voorwaarde met EN (zoals warm en vochtig) neemt het minimum van de delen.

    **Mamdani: afkappen en samenvoegen.** Bij **Mamdani inference** kapt elke regel de eigen outputverzameling af op de hoogte waarmee de regel vuurt: middel krijgt een vlakke top op 0,5, snel een vlakke top op 0,4, en langzaam verdwijnt. Daarna gaan de afgekapte verzamelingen samen met het maximum, snelheid voor snelheid, net als bij OF. Het antwoord is een vorm: hoe goed elke snelheid past. Ebrahim Mamdani en Sedrak Assilian gebruikten zulke regels in 1975 om een kleine stoommachine te besturen.

    **Sugeno: een getal per regel.** Bij **Sugeno inference** geeft elke regel een getal, hier een snelheid: 10 % voor koud, 50 % voor mild en 90 % voor warm. Het antwoord is het gemiddelde van deze snelheden, gewogen met hoe sterk elke regel vuurt: bij 22 °C (0 × 10 + 0,5 × 50 + 0,4 × 90) / (0 + 0,5 + 0,4) = 61 / 0,9, ongeveer 67,8 %. Een regel mag ook een formule geven, zoals een snelheid berekend uit de temperatuur; Tomohiro Takagi en Michio Sugeno beschreven zulke regels in 1985.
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
    | **fuzzy regel** | een als-danregel met fuzzy verzamelingen in de voorwaarde en de conclusie | als warm, dan snel |
    | **Mamdani inference** | elke regel kapt de eigen outputverzameling af op hoe sterk de regel vuurt, en de afgekapte verzamelingen gaan samen met het maximum | middel afgekapt op 0,5 |
    | **Sugeno inference** | elke regel geeft een getal, en het antwoord is het gemiddelde, gewogen met hoe sterk elke regel vuurt | 61 / 0,9, ongeveer 67,8 % |
    | `np.maximum(a, b)` | de grootste van twee arrays op elke plek | `np.maximum(np.array([0.2, 0.5]), np.array([0.4, 0.1]))` geeft `[0.4, 0.5]` |
    | `a.sum()` | de som van alle waarden van een array | `np.array([0, 0.5, 0.4]).sum()` is 0,9 |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo maken fuzzy regels van een temperatuur een snelheid:

    1. Bepaal hoe sterk elke regel vuurt: de graad van de voorwaarde bij de temperatuur, met het minimum voor EN.
    2. Mamdani: kap elke outputverzameling af op deze hoogte; elke graad erboven wordt gelijk aan deze hoogte.
    3. Voeg de afgekapte verzamelingen samen met het maximum, snelheid voor snelheid: deze vorm is het antwoord.
    4. Sugeno: vermenigvuldig het getal van elke regel met hoe sterk de regel vuurt, tel deze producten op, en deel door de som van de sterktes.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 tot en met 3 van het recept met de hand, bij 22 °C en voor vier snelheden: de graad van elke outputverzameling, elk afgekapt op de eigen regel, en de drie samengevoegd met het maximum. Voer de cel uit.
    """)
    return


@app.cell
def example_mamdani():
    cold, mild, warm = 0.0, 0.5, 0.4   # hoe sterk de drie regels vuren bij 22 °C
    for s in [30, 50, 70, 90]:
        slow = max(min((50 - s) / 50, 1), 0.0)
        medium = max(min((s - 25) / 25, (75 - s) / 25), 0.0)
        fast = max(min((s - 50) / 50, 1), 0.0)
        joined = max(min(slow, cold), min(medium, mild), min(fast, warm))
        print(s, slow, medium, fast, joined)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke regel toont de snelheid, de graden van langzaam, middel en snel, en de samengevoegde vorm. Bij 30 % is middel 0,2, onder het afkappunt van 0,5, en middel blijft 0,2. Bij 50 % is middel 1, afgekapt op 0,5. Bij 70 % geeft middel 0,2 en snel 0,4: het maximum houdt 0,4. Bij 90 % is snel 0,8, afgekapt op 0,4.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cut():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een verzameling afkappen

        `cut(shape, strength)` neemt een array `shape` met de graden van een outputverzameling, één voor elke snelheid in `SPEEDS` (0 tot 100 %), en geeft de verzameling afgekapt op de hoogte `strength`. `cut_shape` begint als kopie, en de verzameling van de course blijft gelijk. Vervang de `...` door één regel, stap 2 van het recept: elke graad van `cut_shape` boven `strength` wordt `strength`.

        De check roept `cut(MEDIUM, 0.5)` aan, middel bij 22 °C: middel met een vlakke top op 0,5 moet terugkomen. Daarna nog vijf: snel op 0,4, langzaam op 0 en op 1, vier graden, en een tabel van twee rijen.
        """),
        L.task("Zet elke graad boven de hoogte van het afkappen op deze hoogte."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cut():
    box_cut = L.code_box("cut", lines=4)
    box_cut
    return (box_cut,)


@app.cell(hide_code=True)
def check_cut(box_cut):
    result_cut = L.check("cut", box_cut.value)
    result_cut
    return (result_cut,)


@app.cell(hide_code=True)
def hints_cut():
    L.hints(
        "cut",
        [
            "In *Warm is vaag: fuzzy verzamelingen* zette `degrees[degrees > 1] = 1` elke graad boven 1 op 1.",
            "Hier is de hoogte niet 1 en wel `strength`, en de array is `cut_shape`.",
            "`    cut_shape[cut_shape > ___] = ___`",
        ],
        why="`cut_shape[cut_shape > strength] = strength` kiest met een boolean mask elke graad boven `strength` en zet deze graad op `strength`; de graden eronder blijven gelijk. `np.minimum(shape, strength)` doet hetzelfde in één keer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_join():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De afgekapte verzamelingen samenvoegen

        `join(cuts)` neemt een lijst `cuts` met afgekapte verzamelingen en voegt deze verzamelingen samen met het maximum, snelheid voor snelheid. `joined = np.zeros_like(cuts[0])` begint als een array met nullen, met de vorm van de eerste afgekapte verzameling, en de `for`-loop gaat door `cuts`, één `cut_set` per keer. Vervang de `...`, stap 3 van het recept: de grootste van `joined` en `cut_set` bij elke snelheid.

        De check roept `join(cuts_22)` aan, de drie afgekapte verzamelingen bij 22 °C: een vorm met 0,5 bij 50 %, 0,4 bij 70 % en 0,4 bij 90 % moet terugkomen. Daarna nog vijf: de afgekapte verzamelingen bij 12 °C en bij 20 °C, één verzameling alleen, drie korte arrays, en twee tabellen van twee rijen.
        """),
        L.task("Houd bij elke snelheid de grootste van de twee graden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_join():
    box_join = L.code_box("join", lines=5)
    box_join
    return (box_join,)


@app.cell(hide_code=True)
def check_join(box_join):
    result_join = L.check("join", box_join.value)
    result_join
    return (result_join,)


@app.cell(hide_code=True)
def hints_join():
    L.hints(
        "join",
        [
            "In het uitgewerkte voorbeeld hield `max(...)` de grootste van de drie afgekapte graden bij één snelheid. Hier gaat een hele array met snelheden tegelijk.",
            "De tabel met nieuwe woorden heeft een functie met de grootste van twee arrays op elke plek.",
            "`        joined = np.___(joined, cut_set)`",
        ],
        why="`np.maximum(joined, cut_set)` houdt bij elke snelheid de grootste van wat `joined` had en de graad van `cut_set`. Na de loop bevat `joined` de grootste graad van alle afgekapte verzamelingen: het maximum, net als bij OF.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sugeno():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De snelheid volgens Sugeno

        `sugeno(strengths, speeds)` neemt een array `strengths` met hoe sterk elke regel vuurt en een array `speeds` met de snelheid van elke regel, en geeft het antwoord van Sugeno. Vervang de twee keer `...`, stap 4 van het recept: `weighted`, elke snelheid keer de sterkte, en de som van `weighted` gedeeld door de som van `strengths`.

        De check roept `sugeno(np.array([0, 0.5, 0.4]), np.array([10, 50, 90]))` aan, de ventilator bij 22 °C: ongeveer 67,78 moet terugkomen. Daarna nog vijf: alleen koud, 14 °C, alleen warm, drie gelijke sterktes, en twee regels met 0 en 100 %.
        """),
        L.task("Weeg elke snelheid met de sterkte, en deel door de som van de sterktes."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sugeno():
    box_sugeno = L.code_box("sugeno", lines=3)
    box_sugeno
    return (box_sugeno,)


@app.cell(hide_code=True)
def check_sugeno(box_sugeno):
    result_sugeno = L.check("sugeno", box_sugeno.value)
    result_sugeno
    return (result_sugeno,)


@app.cell(hide_code=True)
def hints_sugeno():
    L.hints(
        "sugeno",
        [
            "In het idee gaf (0 × 10 + 0,5 × 50 + 0,4 × 90) / (0 + 0,5 + 0,4) het getal 61 / 0,9. Boven de streep staat de som van de gewogen snelheden, eronder de som van de sterktes.",
            "`strengths * speeds` vermenigvuldigt twee arrays plek voor plek, en `.sum()` telt alle waarden van een array op.",
            "`    weighted = strengths * ___` en `    return weighted.sum() / ___.sum()`",
        ],
        why="`weighted = strengths * speeds` geeft de snelheid van elke regel keer de sterkte, en `weighted.sum() / strengths.sum()` deelt de som door het totale gewicht: 61 / 0,9, ongeveer 67,78 bij 22 °C.",
    )
    return


@app.cell(hide_code=True)
def text_fire():
    mo.md(r"""
    Een regel met twee voorwaarden vuurt zo sterk als de hele voorwaarde waar is, en een voorwaarde met EN is zo waar als het zwakste deel, met het minimum als t-norm. Daarna kapt de regel de outputverzameling af op deze hoogte, of weegt de regel het eigen getal hiermee, net als elke andere regel.

    ### Oefening 4. Een regel met EN
    """)
    return


@app.cell(hide_code=True)
def choice_fire_and_cell():
    choice_fire_and = L.choice(
        "fire_and",
        question="Een regel zegt: als warm EN vochtig, dan snel. Warm is 0,7 en vochtig is 0,4. Hoe sterk vuurt de regel, met het minimum als EN?",
        options={
            "right": "0,4",
            "warm": "0,7",
            "sum": "1,1",
            "full": "1, want beide delen van de voorwaarde zijn een beetje waar, en dat is genoeg voor een regel",
        },
        correct="right",
        why={
            "right": "De voorwaarde is zo waar als het zwakste deel: min(0,7, 0,4) = 0,4. Bij Mamdani kapt de regel snel af op 0,4; bij Sugeno weegt de regel de eigen snelheid met 0,4.",
            "warm": "0,7 is warm alleen. Kan warm en vochtig samen waarder zijn dan vochtig?",
            "sum": "Een graad loopt van 0 tot 1. Waar past 1,1?",
            "full": "Een fuzzy regel vuurt gedeeltelijk, zo sterk als de voorwaarde waar is. Hoe waar is warm en vochtig?",
        },
    )
    choice_fire_and
    return (choice_fire_and,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### De ventilator bij elke temperatuur

    Stel een temperatuur in en kijk hoe de drie regels werken: boven hoe sterk elke regel vuurt, onder de samengevoegde vorm van Mamdani en de snelheid van Sugeno als gestreepte lijn. Komen je `cut`, `join` en `sugeno` door de check, dan gebruikt de afbeelding je eigen functies.
    """)
    return


@app.cell(hide_code=True)
def explore_temp():
    explore_temp_slider = mo.ui.slider(steps=list(C.TEMPS), value=C.HERE, show_value=True, label="Temperatuur (°C)")
    explore_temp_slider
    return (explore_temp_slider,)


@app.cell(hide_code=True)
def explore_picture(box_cut, box_join, box_sugeno, explore_temp_slider):
    mo.Html(C.explore_html(explore_temp_slider.value, L.lang, C.learner_fn("cut", box_cut.value),
                           C.learner_fn("join", box_join.value), C.learner_fn("sugeno", box_sugeno.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Van 16 °C tot 18 °C vuurt alleen de regel voor mild, en Sugeno zegt 50 %. Tussen 18 °C en 26 °C delen de regels voor mild en warm het werk, en de snelheid van Sugeno klimt van 50 % naar 90 %: 58,4 % bij 20 °C en 78,2 % bij 24 °C. Het antwoord van Mamdani blijft een vorm, en een machine heeft één getal nodig: de volgende les maakt van de vorm één getal.

    ### Fuzzy regels in de praktijk

    Met fuzzy regels schrijft een ingenieur in woorden op wat een ervaren operator weet. De methode van Mamdani houdt de regels goed leesbaar, want ook de conclusies zijn woorden. De methode van Sugeno rekent sneller en geeft meteen een getal, en de getallen of formules van de regels kunnen ook aan metingen worden aangepast. Beide methoden werken hetzelfde voor regels met twee of meer inputs, zoals temperatuur en vochtigheid: elke regel vuurt zo sterk als de hele voorwaarde waar is.

    ### Oefening 5. Mamdani of Sugeno?
    """)
    return


@app.cell(hide_code=True)
def choice_compare_cell():
    choice_compare = L.choice(
        "compare",
        question="Wat geeft elke methode bij 22 °C?",
        options={
            "right": "Mamdani een vorm over alle snelheden, Sugeno één snelheid",
            "both": "Beide één snelheid, 67,8 %",
            "shape": "Beide een vorm over alle snelheden",
            "swap": "Mamdani één snelheid, waar de samengevoegde vorm het hoogst is, en Sugeno een vorm uit de snelheden van de regels",
        },
        correct="right",
        why={
            "right": "Het antwoord van Mamdani is de samengevoegde vorm: hoe goed elke snelheid past. Het antwoord van Sugeno is een gewogen gemiddelde, één getal. De volgende les maakt ook van de vorm van Mamdani één getal.",
            "both": "Mamdani voegt afgekapte verzamelingen samen met het maximum. Is de uitkomst één getal, of een graad voor elke snelheid?",
            "shape": "De regels van Sugeno geven elk een getal, en het antwoord is het gewogen gemiddelde. Is dat een vorm?",
            "swap": "Welke methode kapt verzamelingen af en voegt deze verzamelingen samen, en welke middelt getallen?",
        },
    )
    choice_compare
    return (choice_compare,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Heel warm en niet koud: lidmaatschapsfuncties en hedges](/course/open/fuzzy-membership?lang=nl) gaf woorden een vorm en combineerde graden met EN, OF en NIET; hier werden deze stukken regels. Een regel vuurt zo sterk als de voorwaarde waar is. Mamdani kapt outputverzamelingen af en voegt deze verzamelingen samen tot een vorm, en Sugeno middelt de getallen van de regels. Daarna volgt *Eén getal eruit: defuzzificatie en een fuzzy controller*: de vorm van Mamdani wordt één snelheid, en de regels gaan aan het werk in een gesimuleerde kamer.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_compare, choice_fire_and, result_cut, result_join, result_sugeno):
    L.wrap_up(result_cut, result_join, result_sugeno, choice_fire_and, choice_compare)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
