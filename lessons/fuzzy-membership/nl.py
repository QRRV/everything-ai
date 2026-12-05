# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les fuzzy-membership. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-membership", "nl")
    C = L.checks   # de termen koud, mild en warm, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ramp():
    quick_ramp = L.choice(
        "quick-ramp",
        question="Warm klimt in een rechte lijn van 0 bij 18 °C naar 1 bij 28 °C. Hoe warm is 26 °C?",
        options={
            "right": "0,8",
            "temp": "0,26",
            "edge": "1, want 26 °C ligt voorbij de scherpe grens van 25 °C",
            "half": "0,4",
        },
        correct="right",
        why={
            "right": "(26 − 18) / 10 = 0,8. Deze les tekent zulke rechte lijnen als de kanten van andere vormen, zoals een driehoek.",
            "temp": "De graad hangt af van hoe ver 26 °C boven 18 °C ligt, en niet van 26 zelf. Hoe ver is dat, op 10? Zie [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl).",
            "edge": "Een fuzzy verzameling heeft geen scherpe grens: de lijn komt pas bij 28 °C op 1. Waar op de rechte lijn ligt 26 °C? Zie [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl).",
            "half": "0,4 is de graad van 22 °C. Wat krijg je voor 26 °C met (t − 18) / 10? Zie [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl).",
        },
    )
    quick_ramp
    return (quick_ramp,)


@app.cell(hide_code=True)
def quick_check_mask():
    quick_mask = L.choice(
        "quick-mask",
        question="`degrees = np.array([-0.4, 0.5, 1.3])`, en daarna `degrees[degrees > 1] = 1`. Wat is `degrees` nu?",
        options={
            "right": "`array([-0.4,  0.5,  1. ])`",
            "both": "`array([0. , 0.5, 1. ])`",
            "all": "`array([1., 1., 1.])`",
            "error": "Een fout, want een vergelijking kan niet tussen de vierkante haken van een array staan",
        },
        correct="right",
        why={
            "right": "Alleen de waarde boven 1 verandert; voor −0,4 is een tweede boolean mask nodig. Deze les werkt met graden tussen 0 en 1.",
            "both": "De boolean mask `degrees > 1` is `True` voor één waarde. Welke waarde ligt boven 1? Zie [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl).",
            "all": "Een boolean mask links van `=` verandert alleen de waarden waar de mask `True` is. Waar is `degrees > 1` waar? Zie [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl).",
            "error": "Een vergelijking tussen de vierkante haken is een boolean mask: de vergelijking kiest waarden. Welke waarden kiest de mask hier? Zie [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl).",
        },
    )
    quick_mask
    return (quick_mask,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Mensen beschrijven de temperatuur niet met één woord. Het is koud, mild of warm, en elk woord buigt mee: heel warm, niet koud, enigszins warm, warm en vochtig. Een machine met een regel voor heel warm en droog weer (het raam gaat open) heeft al deze woorden in getallen nodig. Eén rechte lijn voor warm is niet genoeg: mild stijgt en daalt weer, en “heel” en “niet” veranderen een woord. Fuzzy logica heeft een kleine gereedschapskist voor zulke woorden: vormen voor de woorden, en eenvoudige formules voor en, of, niet en heel. Hiermee worden een paar woorden een hele woordenschat voor een computer.

    **Een voorbeeld uit het dagelijks leven.** Bij 22 °C noem je het weer mild, en een beetje warm. Beide woorden passen gedeeltelijk, tegelijk. Is het heel warm? Nauwelijks. Is het niet koud? Helemaal. Elk van deze woorden heeft een eigen graad, en elke graad volgt uit dezelfde temperatuur.
    """)
    return


@app.cell(hide_code=True)
def predict_very():
    guess_very = L.guess(
        "very",
        question="Bij 25 °C is warm 0,7. Hoe heel warm is 25 °C, denk je?",
        options={
            "right": "Minder dan 0,7",
            "more": "Meer dan 0,7",
            "same": "Precies 0,7",
            "full": "1, want 25 °C ligt voorbij de scherpe grens van warm, en telt zeker als heel warm",
        },
        reveal="**Minder dan 0,7.** Met heel als het kwadraat van de graad is 25 °C heel warm in graad 0,7 × 0,7 = 0,49. Heel vraagt meer van een temperatuur dan warm, en elke graad tussen 0 en 1 wordt kleiner; alleen 0 en 1 blijven gelijk.",
    )
    guess_very
    return (guess_very,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Vormen voor woorden.** Een **lidmaatschapsfunctie** geeft voor elke waarde de graad van een fuzzy verzameling, getekend als een lijn. Veel gebruikte vormen zijn een driehoek, zoals mild: 0 bij 10 °C, 1 bij 18 °C, weer 0 bij 26 °C, en een trapezium met een vlakke bovenkant, zoals koud of warm aan de randen. Een driehoek heeft een stijgende en een dalende kant, elk een rechte lijn; de graad is de laagste van de twee, en nooit onder 0.

    **Eén variabele, meer woorden.** Temperatuur met de woorden koud, mild en warm is een **linguïstische variabele**: een grootheid met woorden als waarden, elk met een eigen lidmaatschapsfunctie. De woorden mogen overlappen: 22 °C is tegelijk mild in graad 0,5 en warm in graad 0,4.

    **En, of, niet.** Voor twee graden a en b neemt EN het minimum, min(a, b), of het product, a × b; beide zijn een **t-norm**, een regel voor EN met de uitkomst 1 alleen als beide delen 1 zijn. OF neemt het maximum, max(a, b), en NIET neemt 1 − a. Voor mild en warm bij 22 °C: EN geeft 0,4 met het minimum en 0,2 met het product, OF geeft 0,5, en NIET mild geeft 0,5.

    **Heel en enigszins.** Een **linguïstische hedge** verandert een woord: heel neemt het kwadraat van de graad, en warm 0,4 wordt heel warm 0,16; enigszins neemt de wortel, en warm 0,4 wordt enigszins warm 0,63. Heel maakt een woord strenger, enigszins maakt het ruimer, en 0 en 1 blijven gelijk.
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
    | **lidmaatschapsfunctie** | de lijn met voor elke waarde de graad van een fuzzy verzameling | mild: een driehoek van 10 °C via 18 °C naar 26 °C |
    | **linguïstische variabele** | een grootheid met woorden als waarden, elk met een eigen lidmaatschapsfunctie | temperatuur: koud, mild, warm |
    | **t-norm** | een regel voor EN op graden, met de uitkomst 1 alleen als beide delen 1 zijn | het minimum, of het product |
    | **linguïstische hedge** | een woord als heel of enigszins, dat de graad van een ander woord verandert | heel: het kwadraat |
    | `min(a, b)`, `max(a, b)` | het kleinste en het grootste van twee getallen | `min(0.4, 0.5)` is 0,4 |
    | `degrees ** 2` | het kwadraat van elke waarde van een array | `[0.4, 0.7]` wordt `[0.16, 0.49]` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo geef je een linguïstische variabele de woorden, en combineer je deze woorden:

    1. Voor een driehoek met voeten a en c en top b is de stijgende kant (x − a) / (b − a) en de dalende kant (c − x) / (c − b).
    2. De graad is de laagste van de twee kanten, en 0 waar deze laagste kant onder 0 komt.
    3. EN is het minimum van twee graden, of het product; OF is het maximum; NIET is 1 min de graad.
    4. Heel is het kwadraat van de graad, enigszins de wortel.
    5. Met een hedge en NIET samen telt de volgorde: niet heel warm is NIET van heel warm, 1 − warm².
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 tot en met 3 van het recept voor vier temperaturen: koud (1 bij 8 °C, 0 bij 16 °C), mild als driehoek, koud en mild met het minimum, en niet mild. Voer de cel uit.
    """)
    return


@app.cell
def example_mild():
    for t in [12, 15, 18, 21]:
        cold = max(min((16 - t) / 8, 1), 0.0)   # 1 bij 8 °C, 0 bij 16 °C
        rising = (t - 10) / 8                   # mild: 0 bij 10 °C, 1 bij 18 °C
        falling = (26 - t) / 8                  # mild: 1 bij 18 °C, 0 bij 26 °C
        mild = max(min(rising, falling), 0.0)
        print(t, cold, mild, min(cold, mild), 1 - mild)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke regel toont de temperatuur, koud, mild, koud en mild, en niet mild. Bij 12 °C is het koud in graad 0,5 en mild in graad 0,25: koud en mild is 0,25, nooit meer dan de zwakste van de twee. Bij 15 °C is mild gegroeid naar 0,625 en koud gekrompen tot 0,125. Bij 18 °C is mild 1 en niet mild 0; bij 21 °C neemt de dalende kant het over, en mild is weer 0,625.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_triangle():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een driehoek

        `triangle(x, a, b, c)` geeft de graad van een driehoek met 0 bij `a`, 1 bij `b` en 0 bij `c`, voor een waarde `x`. De `return`-regel neemt al de laagste kant en houdt deze kant boven 0. Vervang de twee keer `...`: `rising`, de kant van `a` naar `b`, en `falling`, de kant van `b` naar `c`, stap 1 van het recept.

        De check roept `triangle(14, 10, 18, 26)` en `triangle(22, 10, 18, 26)` aan: voor beide moet 0,5 terugkomen. Daarna nog zeven: de top, beide voeten, een waarde onder en een boven de driehoek, en twee waarden in een scheve driehoek van 0 via 5 naar 6.
        """),
        L.task("Maak de twee kanten van de driehoek."),
    ])
    return


@app.cell(hide_code=True)
def exercise_triangle():
    box_triangle = L.code_box("triangle", lines=5)
    box_triangle
    return (box_triangle,)


@app.cell(hide_code=True)
def check_triangle(box_triangle):
    result_triangle = L.check("triangle", box_triangle.value)
    result_triangle
    return (result_triangle,)


@app.cell(hide_code=True)
def hints_triangle():
    L.hints(
        "triangle",
        [
            "In het uitgewerkte voorbeeld had mild `rising = (t - 10) / 8` en `falling = (26 - t) / 8`, met a = 10, b = 18 en c = 26.",
            "De 8 in de stijgende kant is de afstand van `a` naar `b`; de 8 in de dalende kant de afstand van `b` naar `c`. In een scheve driehoek verschillen de twee afstanden.",
            "`    rising = (x - a) / (___ - a)` en `    falling = (c - x) / (c - ___)`",
        ],
        why="`rising = (x - a) / (b - a)` is 0 bij `a` en 1 bij `b`, en `falling = (c - x) / (c - b)` is 1 bij `b` en 0 bij `c`. De laagste van de twee is de driehoek: 0,5 bij 14 °C en bij 22 °C voor mild.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_combine():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. En, of, niet

        `combine(a, b)` geeft vier manieren om twee graden `a` en `b` te combineren. Vervang de vier keer `...`: `and_min`, EN als het minimum; `and_product`, EN als het product; `or_max`, OF als het maximum; en `not_a`, NIET `a`, stap 3 van het recept.

        De check roept `combine(0.4, 0.5)` aan, warm en mild bij 22 °C: `(0.4, 0.2, 0.5, 0.6)` moet terugkomen. Daarna nog vijf: de twee graden andersom, 0 en 1, 1 en 1, twee gelijke graden, en twee ver uit elkaar.
        """),
        L.task("Geef het minimum, het product, het maximum en één min a."),
    ])
    return


@app.cell(hide_code=True)
def exercise_combine():
    box_combine = L.code_box("combine", lines=6)
    box_combine
    return (box_combine,)


@app.cell(hide_code=True)
def check_combine(box_combine):
    result_combine = L.check("combine", box_combine.value)
    result_combine
    return (result_combine,)


@app.cell(hide_code=True)
def hints_combine():
    L.hints(
        "combine",
        [
            "In het uitgewerkte voorbeeld was `min(cold, mild)` koud EN mild, en `1 - mild` NIET mild.",
            "Het maximum werkt als het minimum, met `max`; het product is `a * b`.",
            "`    and_min = ___(a, b)`, `    or_max = ___(a, b)` en `    not_a = ___ - a`",
        ],
        why="`min(a, b)` en `a * b` zijn twee t-normen: voor 0,4 en 0,5 geven de twee 0,4 en 0,2. `max(a, b)` geeft 0,5, en `1 - a` geeft 0,6. Het product is nooit groter dan het minimum.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_not_very():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Niet heel warm

        `not_very(degrees)` neemt een array `degrees` met graden, zoals hoe warm een paar temperaturen zijn, en geeft hoe goed “niet heel” bij elke graad past. Vervang de twee keer `...`: `very`, het kwadraat van elke graad, en de uitkomst, één min `very`, stap 4 en 5 van het recept.

        De check roept `not_very(np.array([0, 0.4, 0.7, 1]))` aan: een array met 1, 0,84, 0,51 en 0 moet terugkomen. Daarna nog vier: één graad, een tabel van twee rijen, twee graden van 1, en een kleine graad.
        """),
        L.task("Neem het kwadraat van elke graad, en daarna één min dat kwadraat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_not_very():
    box_not_very = L.code_box("not_very", lines=3)
    box_not_very
    return (box_not_very,)


@app.cell(hide_code=True)
def check_not_very(box_not_very):
    result_not_very = L.check("not_very", box_not_very.value)
    result_not_very
    return (result_not_very,)


@app.cell(hide_code=True)
def hints_not_very():
    L.hints(
        "not_very",
        [
            "In de tabel met nieuwe woorden neemt `degrees ** 2` het kwadraat van elke waarde van een array tegelijk.",
            "NIET is één min de graad. Hier werkt NIET op `very`, en niet op `degrees`.",
            "`    very = degrees ** ___` en `    return ___ - very`",
        ],
        why="`degrees ** 2` maakt van 0,4 0,16 en van 0,7 0,49, en `1 - very` geeft 0,84 en 0,51. `(1 - degrees) ** 2` is de andere volgorde: heel niet warm, met 0,36 en 0,09.",
    )
    return


@app.cell(hide_code=True)
def text_and():
    mo.md(r"""
    Het product en het minimum zijn het eens als een graad 0 of 1 is, en verschillen ertussen: voor 0,4 en 0,5 is het 0,2 tegen 0,4. Welke van de twee je gebruikt is een keuze van de ontwerper; het minimum komt het meest voor, en met het product tellen beide delen mee in de uitkomst.

    ### Oefening 4. Een zinnige EN
    """)
    return


@app.cell(hide_code=True)
def choice_and_cell():
    choice_and = L.choice(
        "pick_and",
        question="Een regel vraagt om warm EN vochtig weer. Het is warm in graad 0,4 en vochtig in graad 0,9. Welke van deze is een zinnige fuzzy EN?",
        options={
            "right": "0,4, het minimum",
            "max": "0,9, het maximum",
            "sum": "1,3, de som",
            "mean": "0,65, het gemiddelde van de twee graden, halverwege tussen beide",
        },
        correct="right",
        why={
            "right": "Warm en vochtig kan niet waarder zijn dan het zwakste deel, warm met 0,4. Het product (0,36) is ook een zinnige EN; beide zijn t-normen.",
            "max": "Het maximum is OF: warm of vochtig. Kan warm en vochtig waarder zijn dan warm alleen?",
            "sum": "Een graad loopt van 0 tot 1. Waar past 1,3?",
            "mean": "Met het gemiddelde geven een helemaal ware en een helemaal onware uitspraak samen 0,5. Moeten waar en onwaar samen half waar zijn?",
        },
    )
    choice_and
    return (choice_and,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Elk woord bij één temperatuur

    Stel een temperatuur in, en kijk hoe goed elk woord en elke combinatie erbij past: de drie termen, heel en enigszins warm, niet heel warm, en mild met warm. Komen je `triangle`, `combine` en `not_very` door de check, dan gebruikt de afbeelding je eigen functies.
    """)
    return


@app.cell(hide_code=True)
def explore_temp():
    explore_temp_slider = mo.ui.slider(steps=list(C.TEMPS), value=C.HERE, show_value=True, label="Temperatuur (°C)")
    explore_temp_slider
    return (explore_temp_slider,)


@app.cell(hide_code=True)
def explore_picture(box_combine, box_not_very, box_triangle, explore_temp_slider):
    mo.Html(C.explore_html(explore_temp_slider.value, L.lang, C.learner_fn("triangle", box_triangle.value),
                           C.learner_fn("combine", box_combine.value), C.learner_fn("not_very", box_not_very.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Bij 22 °C is mild 0,50 en warm 0,40, samen 0,90. Bij 14 °C is koud 0,25 en mild 0,50. Bij 30 °C past alleen warm, helemaal, en heel warm en enigszins warm zijn ook 1. De graden van de drie termen tellen zelden op tot 1, en dat hoeft ook niet.

    ### Lidmaatschapsfuncties in de praktijk

    De vormen en formules van deze les zijn de bouwstenen van elk fuzzy systeem. Ontwerpers kiezen de vorm en de hoekpunten van elke lidmaatschapsfunctie met de hand, op basis van wat deskundigen zeggen, of passen deze punten aan data aan. Driehoeken en trapezia zijn populair: eenvoudig en snel uit te rekenen. Gladdere vormen, zoals een klokvorm, komen ook voor. De volgende les zet woorden in regels: als het warm is, draait de ventilator snel.

    ### Oefening 5. Tellen graden op tot 1?
    """)
    return


@app.cell(hide_code=True)
def choice_sum_cell():
    choice_sum = L.choice(
        "add_up",
        question="Bij 22 °C is mild 0,5 en warm 0,4: samen 0,9, en niet 1. Is dat een probleem?",
        options={
            "right": "Nee: graden van verschillende woorden hoeven niet op te tellen tot 1",
            "prob": "Ja: net als kansen moeten de graden van alle woorden samen 1 zijn",
            "cold": "Ja: de ontbrekende 0,1 hoort bij koud",
            "luck": "Nee, en dat komt alleen doordat 22 °C toevallig tussen de top van mild en het punt met warm op 1 ligt",
        },
        correct="right",
        why={
            "right": "Een graad zegt hoe goed een woord past, en een temperatuur kan gedeeltelijk bij twee woorden passen, of helemaal bij het ene en ook bij het andere. Kansen van uitkomsten met elk een andere afloop tellen op tot 1; lidmaatschapsgraden hoeven dat niet.",
            "prob": "Kansen verdelen één zekerheid over uitkomsten met elk een andere afloop. Sluiten mild en warm elkaar uit bij 22 °C?",
            "cold": "Koud is 0 vanaf 16 °C. Past 22 °C wel bij koud?",
            "luck": "Bij 30 °C zijn warm en heel warm allebei 1. Tellen de graden daar op tot 1?",
        },
    )
    choice_sum
    return (choice_sum,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Warm is vaag: fuzzy verzamelingen](/course/open/fuzzy-sets?lang=nl) gaf één woord een fuzzy verzameling; hier werd het woord een van de termen van een linguïstische variabele, elk met een eigen lidmaatschapsfunctie, zoals de driehoek van mild. Het minimum of het product voor EN, het maximum voor OF, 1 min de graad voor NIET, en het kwadraat en de wortel voor heel en enigszins maken van een paar woorden een hele woordenschat. Daarna volgt *Als het warm is, draait de ventilator snel: fuzzy regels*: deze woorden worden regels, van een temperatuur naar een snelheid van de ventilator.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_and, choice_sum, result_combine, result_not_very, result_triangle):
    L.wrap_up(result_triangle, result_combine, result_not_very, choice_and, choice_sum)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
