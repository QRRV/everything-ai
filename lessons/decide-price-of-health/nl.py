# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les decide-price-of-health. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("decide-price-of-health", "nl")
    C = L.checks   # de zes verzonnen behandelingen, de referentiewaarden, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_eu():
    quick_eu = L.choice(
        "quick-eu",
        question="De kans op regen is 0,2. Zonder paraplu heeft regen voor jou een utiliteit van 50 en een droge dag 100. Wat is de verwachte utiliteit van gaan zonder paraplu?",
        options={
            "right": "90",
            "mean": "75",
            "dry": "80",
            "swapped": "60, want regen is de slechtste uitkomst en weegt het zwaarst",
        },
        correct="right",
        why={
            "right": "0,2 × 50 + 0,8 × 100 = 10 + 80 = 90. In deze les weegt een overheid op dezelfde manier, met jaren gezondheid in plaats van paraplu's.",
            "mean": "75 is het gewone gemiddelde van 50 en 100, alsof regen even waarschijnlijk is als een droge dag. Hoe waarschijnlijk is regen hier? Zie [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl).",
            "dry": "0,8 × 100 = 80 telt alleen de droge dagen. Wat voegen de dagen met regen toe? Zie [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl).",
            "swapped": "Elke utiliteit weegt met de kans op de eigen uitkomst: 50 met de kans op regen. Welke kans hoort bij 100? Zie [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl).",
        },
    )
    quick_eu
    return (quick_eu,)


@app.cell(hide_code=True)
def quick_check_line():
    quick_line = L.choice(
        "quick-line",
        question="Een echte mail naar de spammap verplaatsen kost 3, en een spam in de inbox laten staan kost 1. Vanaf welke kans op spam moet het filter een mail verplaatsen?",
        options={
            "right": "Vanaf 0,75",
            "half": "Vanaf 0,5",
            "quarter": "Vanaf 0,25",
            "third": "Vanaf 0,33, want 1 tegen 3 is de verhouding tussen de twee prijzen",
        },
        correct="right",
        why={
            "right": "De grens ligt bij `lost` / (`lost` + `missed`) = 3 / (3 + 1) = 0,75. Daar besliste een prijs over de threshold; in deze les beslist een prijs per jaar gezondheid wat een zorgstelsel betaalt.",
            "half": "0,5 is de grens als beide fouten evenveel kosten. Welke fout kost hier meer? Zie [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl).",
            "quarter": "1 / (3 + 1) = 0,25 zet de prijs van een gemiste spam bovenaan. Welke prijs hoort boven de breukstreep? Zie [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl).",
            "third": "1 / 3 vergelijkt de prijzen met elkaar. Waar zijn verplaatsen en laten staan gemiddeld evenveel waard? Zie [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl).",
        },
    )
    quick_line
    return (quick_line,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een zorgstelsel heeft een vast budget: geld voor de ene behandeling kan niet naar een andere. In Nederland adviseert het Zorginstituut de minister over wat de basisverzekering, het basispakket, vergoedt. Het Zorginstituut vergelijkt een nieuw middel tegen kanker met een heupoperatie of een behandeling van depressie, en heeft daarbij één getal nodig dat bij alle drie past. Utiliteiten maakten dat mogelijk voor een paraplu; hier geeft een overheid een getal aan een jaar gezondheid, en aan een leven op de weg.

    **Een voorbeeld uit het dagelijks leven.** De ene fiets kost 300 euro, de andere 500, en de duurdere gaat twee jaar langer mee. De vraag is niet of 500 euro veel is, maar wat de extra 200 euro oplevert: twee jaar extra, en 100 euro per extra jaar.
    """)
    return


@app.cell(hide_code=True)
def predict_half_year():
    guess_half_year = L.guess(
        "half-year",
        question="Een nieuwe behandeling kost 50.000 euro meer dan de gewone en geeft patiënten gemiddeld een half jaar extra in volledige gezondheid. Wat kost daarmee één extra jaar in volledige gezondheid?",
        options={
            "right": "100.000 euro",
            "same": "50.000 euro",
            "quarter": "25.000 euro",
            "never": "Dat valt niet te zeggen: gezondheid heeft geen prijs, en geld kun je er niet door delen",
        },
        reveal="**100.000 euro.** 50.000 euro voor een half jaar is 50.000 / 0,5 = 100.000 euro voor een heel jaar. Deze les gaat over dat getal, de prijs van een jaar gezondheid; bij zo'n prijs vindt het Zorginstituut een behandeling te duur, zelfs bij de zwaarste ziekten.",
    )
    guess_half_year
    return (guess_half_year,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een jaar gezondheid als getal.** Een **QALY** telt een jaar in volledige gezondheid als 1, en een jaar in slechtere gezondheid als de kwaliteit ervan, een getal van 0 tot 1: een jaar met een kwaliteit van 0,5 telt als een halve QALY. De kwaliteiten komen uit vragenlijsten waarin veel mensen verschillende gezondheidssituaties tegen elkaar afwegen. De QALY's van een behandeling zijn de jaren keer de kwaliteit, bij elkaar opgeteld: twee jaar met 0,9 en daarna drie met 0,5 geven 1,8 + 1,5 = 3,3 QALY's, tegen 5 voor vijf jaar in volledige gezondheid.

        **De kosten per QALY.** Een nieuwe behandeling wordt vergeleken met de gewone: wat kost de nieuwe meer, en hoeveel QALY's voegt de nieuwe toe? De extra kosten gedeeld door de extra QALY's zijn de kosten per QALY. 40.000 euro meer voor 0,5 QALY meer is 80.000 euro per QALY.

        **Referentiewaarden.** Het Zorginstituut legt deze kosten naast een referentiewaarde: hoe zwaarder de ziektelast, hoe hoger de waarde. De ziektelast is het deel van de gezondheid dat een patiënt zonder de nieuwe behandeling door de ziekte kwijtraakt, van 0 voor niets tot 1 voor alles. Tot een ziektelast van 0,4 mag een behandeling 20.000 euro per QALY kosten, tot 0,7 hooguit 50.000 euro, en daarboven 80.000 euro. Onder 0,1 geeft het Zorginstituut geen referentiewaarde. Een zwaardere ziekte mag meer kosten per QALY, want hulp voor de ziekste patiënten telt zwaarder.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Een richtlijn, geen harde grens.** Het Zorginstituut weegt vier criteria samen: noodzakelijkheid (is de zorg nodig?), effectiviteit (werkt de zorg?), kosteneffectiviteit (is de zorg de kosten waard?) en uitvoerbaarheid (lukt het in de praktijk?). De referentiewaarde hoort bij het derde criterium, en de minister beslist. In de afbeelding kost D minder per QALY dan B en valt D toch buiten de grens, want D behandelt een lichtere ziekte.

        **Een leven op de weg.** Bij verkeersveiligheid wegen overheden maatregelen met de waarde van een statistisch leven: wat een samenleving wil betalen om één dode te voorkomen, zonder te weten wie het zou zijn. In Nederland gebruikt het KiM, het Kennisinstituut voor Mobiliteitsbeleid van de overheid, 6,3 miljoen euro, in prijzen van 2020; in de Verenigde Staten gebruikt het ministerie van Transport 14,2 miljoen dollar, voor 2025. Voorkomt een maatregel gemiddeld 0,5 doden per jaar, dan is de maatregel 0,5 × 6,3 = 3,15 miljoen euro per jaar waard. Voor kleine risico's is er de **micromort**, een kans van één op een miljoen om te overlijden: bij 6,3 miljoen euro per statistisch leven is één micromort ongeveer 6,30 euro waard.
        """),
        L.watch_out("Deze getallen zijn gemiddelden over veel mensen en laten dingen weg: hoe zeldzaam een ziekte is, wie de zorg krijgt, en dat één patiënt voor je neus je sterker raakt dan een statistisch leven. Kosten per QALY helpen om te vergelijken; de beslissing blijft mensenwerk."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **QALY** | een jaar in volledige gezondheid; een jaar in slechtere gezondheid telt als de kwaliteit ervan, van 0 tot 1 | 2 jaar met 0,9 en 3 met 0,5: 3,3 QALY's |
    | **micromort** | een kans van één op een miljoen om te overlijden | ongeveer 6,30 euro bij 6,3 miljoen euro per statistisch leven |
    | `return None` | geeft `None` terug, de waarde van Python voor niets | geen referentiewaarde onder een ziektelast van 0,1 |
    | `burden <= 0.4` | `True` als `burden` hooguit 0,4 is, de grens meegerekend | `0.4 <= 0.4` is `True` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo weeg je een nieuwe behandeling af tegen de gewone:

    1. Reken de QALY's van beide uit: de jaren van elke fase keer de kwaliteit, bij elkaar opgeteld.
    2. Trek af: wat de nieuwe meer kost, en hoeveel QALY's de nieuwe toevoegt.
    3. Deel de extra kosten door de extra QALY's: de kosten per QALY.
    4. Leg de kosten per QALY naast de referentiewaarde bij de ziektelast: tot en met deze waarde valt de behandeling erbinnen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 tot en met 3 voor een nieuwe behandeling van 52.000 euro tegen een gewone van 12.000 euro. Voer de cel uit.
    """)
    return


@app.cell
def example_treatment():
    usual = 2 * 0.8 + 3 * 0.6   # twee jaar met 0,8, daarna drie met 0,6
    new = 2 * 0.9 + 3 * 0.8
    extra = new - usual
    print(round(usual, 2), round(new, 2), round(extra, 2))
    per_qaly = (52000 - 12000) / extra
    print(round(per_qaly))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De gewone behandeling geeft 1,6 + 1,8 = 3,4 QALY's, en de nieuwe 1,8 + 2,4 = 4,2. De nieuwe voegt 0,8 QALY toe voor 40.000 euro meer: 40.000 / 0,8 = 50.000 euro per QALY. Bij een ziektelast van 0,5 is dat precies de referentiewaarde, en valt de behandeling erbinnen; bij een ziektelast van 0,3 kost de behandeling tweeënhalf keer de referentiewaarde.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_qalys():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. QALY's

        `qalys(years, quality)` krijgt de jaren van elke fase van een leven en de kwaliteit in elke fase, in dezelfde volgorde, en geeft de QALY's. `total` begint bij 0, en `for i in range(len(years))` loopt langs de fasen. Vervang de `...`: `total` plus de jaren van fase `i` keer de kwaliteit ervan.

        De check roept `qalys([2, 3], [0.9, 0.5])` aan: twee jaar met 0,9 en daarna drie met 0,5, en 3,3 moet terugkomen. Daarna nog vijf, met onder meer één lange fase in volledige gezondheid en helemaal geen fasen.
        """),
        L.task("Tel de jaren van elke fase keer de kwaliteit bij elkaar op."),
    ])
    return


@app.cell(hide_code=True)
def exercise_qalys():
    box_qalys = L.code_box("qalys", lines=5)
    box_qalys
    return (box_qalys,)


@app.cell(hide_code=True)
def check_qalys(box_qalys):
    result_qalys = L.check("qalys", box_qalys.value)
    result_qalys
    return (result_qalys,)


@app.cell(hide_code=True)
def hints_qalys():
    L.hints(
        "qalys",
        [
            "In het uitgewerkte voorbeeld was `usual` gelijk aan `2 * 0.8 + 3 * 0.6`: de jaren van elke fase keer de kwaliteit, bij elkaar opgeteld.",
            "`years[i]` is de lengte van fase `i`, en `quality[i]` de kwaliteit ervan. Elke ronde telt het product op bij wat `total` al bevat.",
            "`        total = total + ___ * quality[i]`",
        ],
        why="`total = total + years[i] * quality[i]` telt de jaren van elke fase keer de kwaliteit op bij het lopende totaal: 2 × 0,9 + 3 × 0,5 = 3,3 QALY's.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cost_per_qaly():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De kosten per QALY

        `cost_per_qaly(cost_new, cost_old, qalys_new, qalys_old)` krijgt wat de nieuwe en de gewone behandeling kosten, en de QALY's van elk. De functie geeft de kosten per QALY: stap 2 en 3 van het recept. Vervang de twee keer `...`: `extra_cost`, wat de nieuwe behandeling meer kost dan de gewone, en `extra_qalys`, de QALY's erbij. De laatste regel deelt: `return extra_cost / extra_qalys`.

        De check roept `cost_per_qaly(60000, 20000, 4.5, 4.0)` aan: 40.000 euro meer voor 0,5 QALY meer, en `80000.0` moet terugkomen. Daarna nog vijf, met onder meer een behandeling goedkoper dan de gewone.
        """),
        L.task("Deel wat de nieuwe behandeling meer kost door de QALY's erbij."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost_per_qaly():
    box_cost_per_qaly = L.code_box("cost_per_qaly", lines=4)
    box_cost_per_qaly
    return (box_cost_per_qaly,)


@app.cell(hide_code=True)
def check_cost_per_qaly(box_cost_per_qaly):
    result_cost_per_qaly = L.check("cost_per_qaly", box_cost_per_qaly.value)
    result_cost_per_qaly
    return (result_cost_per_qaly,)


@app.cell(hide_code=True)
def hints_cost_per_qaly():
    L.hints(
        "cost_per_qaly",
        [
            "In het uitgewerkte voorbeeld was `extra` gelijk aan `new - usual`, en de kosten per QALY `(52000 - 12000) / extra`.",
            "Wat de nieuwe behandeling meer kost, is de eigen prijs min de prijs van de gewone. Met de QALY's erbij gaat het net zo.",
            "`    extra_cost = cost_new - ___` en `    extra_qalys = ___ - qalys_old`",
        ],
        why="`extra_cost = cost_new - cost_old` is wat de nieuwe behandeling meer kost, en `extra_qalys = qalys_new - qalys_old` de QALY's erbij: 40.000 / 0,5 = 80.000 euro per QALY.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reference_value():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De referentiewaarde

        `reference_value(burden)` krijgt de ziektelast van een ziekte, van 0 tot 1, en geeft de referentiewaarde van het Zorginstituut in euro per QALY. De eerste `if` geeft onder 0,1 al `None` terug, en de tweede `if` vangt de ziektelasten tot en met 0,4. Vervang de drie keer `...`: de waarde tot een ziektelast van 0,4, de voorwaarde voor een ziektelast tot 0,7, en de waarde daarboven.

        De check roept `reference_value(0.85)` aan: een zware ziekte, en `80000` moet terugkomen. Daarna nog zeven, met onder meer de grenzen 0,4 en 0,7 en een ziektelast onder 0,1.
        """),
        L.task("Geef elke band van de ziektelast een eigen referentiewaarde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reference_value():
    box_reference_value = L.code_box("reference_value", lines=8)
    box_reference_value
    return (box_reference_value,)


@app.cell(hide_code=True)
def check_reference_value(box_reference_value):
    result_reference_value = L.check("reference_value", box_reference_value.value)
    result_reference_value
    return (result_reference_value,)


@app.cell(hide_code=True)
def hints_reference_value():
    L.hints(
        "reference_value",
        [
            "De functie stopt bij de eerste `return` onderweg: een ziektelast van 0,3 komt langs de eerste `if`, en stopt bij de tweede.",
            "Een ziektelast van precies 0,4 krijgt nog `20000`, en een van precies 0,7 nog `50000`. `<=` neemt de grens mee.",
            "`        return 20000`, daarna `    if burden <= ___:` en `    return ___`",
        ],
        why="Elke `if` vangt één band, van licht naar zwaar, en de laatste `return 80000` vangt elke ziektelast boven 0,7: 0,85 is een zware ziekte en krijgt 80.000 euro per QALY.",
    )
    return


@app.cell(hide_code=True)
def text_within():
    mo.md(r"""
    Je `reference_value` geeft de grens bij elke ziektelast. De afbeelding onder je check tekent de grens over alle ziektelasten van 0 tot 1.

    ### Oefening 4. Binnen de referentiewaarde?
    """)
    return


@app.cell(hide_code=True)
def choice_within_cell():
    choice_within = L.choice(
        "within",
        question="Behandeling B kost 75.000 euro per QALY, voor een ziekte met een ziektelast van 0,85. Behandeling D kost 40.000 euro per QALY, voor een ziekte met een ziektelast van 0,35. Welke valt binnen de eigen referentiewaarde?",
        options={
            "right": "Alleen B",
            "cheap": "Alleen D",
            "both": "Allebei",
            "neither": "Geen van beide, want beide kosten meer dan 20.000 euro per QALY, de laagste referentiewaarde",
        },
        correct="right",
        why={
            "right": "Bij een ziektelast van 0,85 mag B 80.000 euro per QALY kosten, en B kost 75.000: erbinnen. Bij 0,35 mag D 20.000 kosten, en D kost 40.000: het dubbele. De goedkopere behandeling valt erbuiten, want de ziekte is lichter.",
            "cheap": "D is goedkoper per QALY. Wat mag D kosten bij een ziektelast van 0,35?",
            "both": "B valt erbinnen. Welke referentiewaarde hoort bij een ziektelast van 0,35?",
            "neither": "20.000 is alleen de waarde voor de lichtere ziekten. Welke waarde hoort bij een ziektelast van 0,85?",
        },
    )
    choice_within
    return (choice_within,)


@app.cell(hide_code=True)
def text_road():
    mo.md(r"""
    Je `cost_per_qaly` en `reference_value` beslissen samen wat de basisverzekering vergoedt. Op de weg geldt een ander getal: de waarde van een statistisch leven, 6,3 miljoen euro.

    ### Oefening 5. Een veiliger kruispunt
    """)
    return


@app.cell(hide_code=True)
def choice_road_cell():
    choice_road = L.choice(
        "road",
        question="Een rotonde op een gevaarlijk kruispunt kost 2 miljoen euro per jaar en voorkomt gemiddeld 0,5 doden per jaar. Is de rotonde de kosten waard, bij een waarde van een statistisch leven van 6,3 miljoen euro?",
        options={
            "right": "Ja: de rotonde is 3,15 miljoen euro per jaar waard",
            "half": "Nee: 0,5 doden is minder dan één leven",
            "sure": "Nee: de rotonde kost 2 miljoen euro en redt niemand zeker",
            "whole": "Alleen als de rotonde minstens één hele dode per jaar voorkomt, want een half leven kun je niet redden",
        },
        correct="right",
        why={
            "right": "0,5 × 6,3 miljoen is 3,15 miljoen euro per jaar, meer dan de 2 miljoen euro aan kosten. Een flitspaal van 1 miljoen euro per jaar met 0,1 doden minder per jaar is 0,63 miljoen waard: niet de kosten waard.",
            "half": "Een statistisch leven telt kleine kansen bij veel mensen bij elkaar op. Wat is 0,5 keer 6,3 miljoen euro?",
            "sure": "Niemand weet van tevoren wie de rotonde redt, en de waarde van een statistisch leven is juist voor zo'n geval gemaakt. Wat zijn 0,5 doden per jaar waard?",
            "whole": "0,5 doden minder per jaar is één dode minder per twee jaar. Wat is dat per jaar waard, bij 6,3 miljoen euro per leven?",
        },
    )
    choice_road
    return (choice_road,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Zes behandelingen, één budget

    De zes verzonnen behandelingen uit de afbeelding komen terug, nu elk met een aantal patiënten per jaar. Kies een regel en bekijk wat de regel betaalt, wat dat per jaar kost en hoeveel QALY's het oplevert. Komen je eigen `cost_per_qaly` en `reference_value` door de checks, dan gebruikt de afbeelding je eigen functies.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_rule = mo.ui.dropdown(options=C.RULE_NAMES["nl"], value="naar ziektelast (20.000 tot 80.000)", label="Regel")
    explore_rule
    return (explore_rule,)


@app.cell(hide_code=True)
def explore_picture(box_cost_per_qaly, box_reference_value, explore_rule):
    mo.Html(C.explore_html(explore_rule.value, L.lang, C.learner_fn("cost_per_qaly", box_cost_per_qaly.value),
                           C.learner_fn("reference_value", box_reference_value.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Met de referentiewaarden naar ziektelast kosten de zes behandelingen 14,7 miljoen euro per jaar en leveren 648 QALY's op. Een vaste 50.000 euro voor elke ziekte betaalt A, D en F: 10,6 miljoen euro voor 640 QALY's, 4,1 miljoen minder voor bijna dezelfde gezondheid. Toch krijgen de patiënten van B en E, met de zwaarste ziekten, dan niets, en wordt D, voor een lichte ziekte, wel betaald. De referentiewaarden geven per QALY bewust meer uit aan de ziekste patiënten: een oordeel over wat telt, vastgelegd in een getal.

    ### Waar dit idee vandaan komt

    In 1968 schreef de econoom Thomas Schelling het essay *The Life You Save May Be Your Own*. Volgens Schelling is er geen goed antwoord op de vraag wat één bekend leven waard is; op de vraag wat mensen willen betalen voor een iets kleiner risico om te overlijden, verdeeld over veel mensen, wel. Dat is de waarde van een statistisch leven. In 1980 stelde de beslisanalist Ronald Howard de micromort voor, om over kleine risico's te praten. QALY's raakten in de jaren zeventig en tachtig in gebruik in de gezondheidseconomie. Vandaag adviseren instanties in Nederland en Engeland, zoals het Zorginstituut, met QALY's over wat de publieke zorgverzekering vergoedt.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Paraplu mee? Verwachte utiliteit](/course/open/decide-expected-utility?lang=nl) gaf elke uitkomst een utiliteit en koos de hoogste verwachte utiliteit; hier gaf een overheid een getal aan een jaar gezondheid en aan een statistisch leven, en vergeleek met deze getallen behandelingen en verkeersmaatregelen. De volgende les, *Zien, doen, verbeelden: de ladder van causaliteit*, stelt een andere vraag over zulke getallen: veroorzaakt een behandeling echt de extra gezondheid, of lijkt dat alleen zo?
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_road, choice_within, result_cost_per_qaly, result_qalys, result_reference_value):
    L.wrap_up(result_qalys, result_cost_per_qaly, result_reference_value, choice_within, choice_road)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
