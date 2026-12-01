# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-machine-creativity. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-machine-creativity", "nl")
    C = L.checks   # novelty en creative, de verzonnen melodieën en beoordelingen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Kan een machine iets nieuws maken? Het bezwaar van Lovelace](/course/open/phil-lovelace-objection?lang=nl) en [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_new():
    quick_new = L.choice(
        "quick-new",
        question="Een verzonnen programma schrijft een melodie. Voor het programma is de melodie nieuw, terwijl een componist dezelfde melodie al in 1850 schreef. Is de melodie van het programma in de woorden van Margaret Boden P-creatief of H-creatief?",
        options={
            "h": "H-creatief, want het programma hoorde de oude melodie nooit",
            "right": "P-creatief: nieuw voor het programma, niet voor de geschiedenis",
            "both": "Allebei, want de melodie is nieuw voor het programma",
            "neither": "Geen van beide, want een machine kan alleen doen wat wij opdragen, zoals Lovelace schreef",
        },
        correct="right",
        why={
            "right": "Goed: nieuw voor wie het bedenkt is P-creatief, en H-creatief vraagt om nieuw voor de hele geschiedenis. Hoe zou een programma weten of een melodie nieuw is voor de geschiedenis?",
            "h": "H-creatief vraagt om nieuw voor de hele geschiedenis, en de componist van 1850 was eerder. Welk woord past bij nieuw alleen voor de maker? Zie [Kan een machine iets nieuws maken? Het bezwaar van Lovelace](/course/open/phil-lovelace-objection?lang=nl).",
            "both": "Nieuw voor het programma maakt de melodie P-creatief, en H-creatief vraagt meer: nieuw voor de hele geschiedenis, en de componist van 1850 was eerder. Welk woord blijft over? Zie [Kan een machine iets nieuws maken? Het bezwaar van Lovelace](/course/open/phil-lovelace-objection?lang=nl).",
            "neither": "Dat is het bezwaar van Lovelace, en de twee woorden van Boden staan daar los van: de woorden vragen voor wie de melodie nieuw is. Welke soort vraagt alleen om nieuw voor de maker? Zie [Kan een machine iets nieuws maken? Het bezwaar van Lovelace](/course/open/phil-lovelace-objection?lang=nl).",
        },
    )
    quick_new
    return (quick_new,)


@app.cell(hide_code=True)
def quick_check_distance():
    quick_distance = L.choice(
        "quick-distance",
        question="Hoe ver liggen de vectoren `[1, 2]` en `[4, 6]` uit elkaar?",
        options={
            "squares": "25, de som van de kwadraten",
            "plus": "7, door 3 en 4 op te tellen",
            "right": "5, de lengte van het verschil `[3, 4]`",
            "cosine": "Ongeveer 1, want de twee vectoren wijzen bijna dezelfde kant op",
        },
        correct="right",
        why={
            "right": "Goed: het verschil is `[3, 4]`, en de lengte daarvan is de wortel uit 9 + 16. Hoe ver ligt een kopie van een melodie van de melodie zelf af?",
            "squares": "9 + 16 = 25 is de som van de kwadraten, en de afstand is de wortel daaruit. Wat is de wortel uit 25? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "plus": "3 + 4 telt de verschillen op, en de afstand kwadrateert eerst elk verschil, telt de kwadraten op en neemt de wortel. Wat geeft dat? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "cosine": "Dat is de cosine similarity: alleen de richting telt daarin mee. Hoe lang is het verschil, `[3, 4]`? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
        },
    )
    quick_distance
    return (quick_distance,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Kan een machine iets nieuws maken? Het bezwaar van Lovelace](/course/open/phil-lovelace-objection?lang=nl) zag je dat nieuw alleen nog niet creatief is. Tegenwoordig schrijven programma's op verzoek verhalen, gedichten en melodieën. Deze les laat zien welke soorten creativiteit Margaret Boden onderscheidt, en twee getallen waarmee onderzoekers beoordelen wat een programma maakt: hoe nieuw het is, en hoe goed. Hoe nieuw meet je met een afstand, zoals in [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).

    **Een voorbeeld uit het dagelijks leven.** Een muziekapp schrijft "een gloednieuwe melodie" in de stijl van je keuze. Het klinkt fris. Is de melodie echt nieuw, of een bekende melodie met één noot anders?
    """)
    return


@app.cell(hide_code=True)
def predict_poems():
    guess_poems = L.guess(
        "poems",
        question="Porter en Machery (2024) lieten lezers zonder speciale kennis van poëzie gedichten zien van echte dichters, en gedichten van ChatGPT in de stijl van dezelfde dichters. Bij elk gedicht zeiden de lezers of een mens of AI het had geschreven. Hoe vaak hadden de lezers gelijk? Antwoord voordat je verder leest.",
        options={
            "quarter": "Ongeveer één keer op de vier",
            "right": "Iets minder dan de helft van de keren",
            "most": "Ongeveer drie keer op de vier",
            "all": "Bijna altijd, want AI-gedichten zijn makkelijk te herkennen aan saaie rijmen",
        },
        reveal="**Iets minder dan de helft van de keren: 46,6% van de oordelen was goed.** Volgens de samenvatting van het paper herkenden de lezers AI-gedichten minder vaak dan bij gokken, en hielden de lezers AI-gedichten vaker voor het werk van een mens dan de gedichten van echte dichters. De reden volgens de auteurs: AI-gedichten kregen hogere cijfers voor eigenschappen als ritme en schoonheid. Lezers vinden een gedicht misschien mooi, of houden het voor het werk van een mens, en toch zegt dat nog niet of het gedicht nieuw is.",
    )
    guess_poems
    return (guess_poems,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie soorten.** Voor Boden (1998) is een creatief idee nieuw, verrassend en waardevol, en nieuw voor de maker (P-creatief) of voor de hele geschiedenis (H-creatief). Boden onderscheidt daarna drie soorten. De eerste soort bestaat uit nieuwe, onwaarschijnlijke combinaties van bekende ideeën: **combinatorische creativiteit** is iets nieuws maken door bekende ideeën op een onbekende manier samen te voegen, zoals een beeldspraak, een collage of een woordgrap. De tweede soort vindt nieuwe ideeën door een ruimte van mogelijkheden met vaste regels te verkennen, zoals een nieuwe melodie in een bekende stijl. De derde soort verandert de ruimte zelf, zodat er nieuwe structuren kunnen ontstaan: **transformationele creativiteit** is de regels van een stijl veranderen, zodat eerder onmogelijke dingen te maken zijn; exploratieve creativiteit vindt juist iets nieuws binnen de regels.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Waar AI goed in is.** Boden schreef dat er computermodellen van creativiteit bestaan van alle drie de soorten, en dat de modellen van de tweede, exploratieve soort tot dan toe het succesvolst waren. Het moeilijke deel komt volgens Boden na het maken: voor AI is het makkelijker om nieuwe ideeën te bedenken dan om automatisch te beoordelen of de ideeën iets waard zijn. Ook een veranderde ruimte biedt geen garantie: na een verandering van de ruimte zijn de nieuwe structuren misschien helemaal niet interessant of waardevol.
        """),
        mo.md(r"""
        **Hoe nieuw is het?** Graeme Ritchie (2007) stelde voor om een programma te beoordelen op wat het maakt, met twee vragen als kern. Nieuwheid: hoe sterk verschilt het gemaakte werk van bestaande voorbeelden uit hetzelfde genre? Kwaliteit: hoe goed is het gemaakte werk als voorbeeld van het genre? De bestaande voorbeelden vormen de inspiring set, bijvoorbeeld alle relevante werken bekend bij de makers van het programma. Een output uit de inspiring set noemt Ritchie een heruitvinding. Een **novelty score** is een getal voor hoe nieuw een output is, vaak de afstand tot de dichtstbijzijnde bekende voorbeelden; het zegt niets over of de output goed is. Lehman en Stanley (2011) lieten een programma alleen naar nieuwheid zoeken, met deze score: de gemiddelde afstand van een punt tot de k dichtstbijzijnde buren. In het doolhof van Lehman en Stanley was het gedrag de eindplek van een gesimuleerde robot, en k was 15. Met k = 1 is de score de afstand tot het dichtstbijzijnde bekende voorbeeld.
        """),
        mo.md(r"""
        **Hoe goed is het, en voor wie?** Kwaliteit beoordelen meestal mensen. Doshi en Hauser (2024) lieten 293 schrijvers een kort verhaal schrijven, zonder AI, met één idee van GPT-4, of met maximaal vijf, en 600 andere mensen beoordeelden de verhalen. Met vijf ideeën beschikbaar kregen de verhalen 8,1% hogere cijfers voor nieuwheid en 9,0% voor bruikbaarheid, en bij de schrijvers met een lage score op een creativiteitstest 10,7% en 11,5%. De auteurs maten ook hoe sterk de verhalen op elkaar leken, met de cosine similarity van lijsten getallen voor de verhalen. Verhalen met ideeën van AI leken meer op elkaar dan verhalen van mensen alleen. Elk verhaal werd beter, en samen besloegen de verhalen minder terrein: als groep leverden de schrijvers minder verschillende nieuwe inhoud op. In Oefening 1 geeft `novelty(tune, known)` de afstand van een melodie tot de dichtstbijzijnde bekende melodie, en in Oefening 2 vraagt `creative(novel, value, min_novel, min_value)` om allebei: genoeg nieuwheid en genoeg waarde.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **combinatorische creativiteit** | kom-bie-naa-TOO-rie-sə kree-aa-tie-vie-TEIT | iets nieuws maken door bekende ideeën op een onbekende manier samen te voegen, zoals een beeldspraak, een collage of een woordgrap | — |
        | **transformationele creativiteit** | trans-formaa-sjoo-NEE-lə kree-aa-tie-vie-TEIT | de regels van een stijl veranderen, zodat eerder onmogelijke dingen te maken zijn; exploratieve creativiteit vindt juist iets nieuws binnen de regels | — |
        | **novelty score** | NOV-əl-tie skoor | een getal voor hoe nieuw een output is, vaak de afstand tot de dichtstbijzijnde bekende voorbeelden; het zegt niets over of de output goed is | `novelty(tune, known)` |
        """),
        L.watch_out("De zes bekende melodieën, de acht melodieën van de generator, de cijfers van luisteraars, de drempels van 2 en 6, de melodieën van het uitgewerkte voorbeeld en het programma van Oefening 3 zijn verzonnen door de course. De studies en de getallen daaruit zijn echt, zoals de 293 schrijvers van Doshi en Hauser en de 46,6% van Porter en Machery."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo beoordeel je met twee getallen wat een programma maakt:

    1. Verzamel de bekende voorbeelden: waar het programma van leerde, of wat de makers kenden.
    2. Geef elke output een novelty score: de afstand tot het dichtstbijzijnde bekende voorbeeld. Een kopie scoort 0.
    3. Laat mensen de waarde van elke output beoordelen, en houd dat getal los van de nieuwheid.
    4. Tel een output alleen mee als beide getallen de drempel halen, en kijk naar wat de getallen missen, zoals een bekende melodie één toon hoger.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Melodie B uit de afbeeldingen tegen bekende melodie 1: dezelfde vijf noten, behalve de laatste, een 3 in plaats van een 1. De `for`-loop gaat met `range(len(tune))` door de noten en telt de kwadraten van de verschillen op in `total`, en `total ** 0.5` neemt de wortel, zoals in [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl). Voer de cel uit.
    """)
    return


@app.cell
def example_distance():
    tune = [1, 3, 5, 3, 3]
    other = [1, 3, 5, 3, 1]
    total = 0
    for i in range(len(tune)):
        total = total + (tune[i] - other[i]) ** 2
    print(total, total ** 0.5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Alleen de laatste noot verschilt, met 2, zodat `total` 4 is en de afstand 2,0. In Oefening 1 draait deze loop één keer voor elke bekende melodie, en kiest je `novelty` de juiste afstand. In Oefening 2 zet je de nieuwheid tegen de waarde.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_novelty():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe nieuw is een melodie?

        `novelty(tune, known)` geeft de novelty score van een melodie: de afstand tot de dichtstbijzijnde bekende melodie. `tune` is een lijst van noten, en `known` is een lijst van bekende melodieën. Voor elke melodie `other` in `known` rekent de functie `total` uit met de loop van het uitgewerkte voorbeeld, over de noten `i` in `range(len(tune))`, en voegt de afstand met `distances.append(total ** 0.5)` toe aan `distances`. Vervang de `...` door de kleinste van de `distances`.

        De check roept `novelty([1, 2, 3], [[1, 2, 3], [5, 5, 5]])` aan, en dat moet `0.0` geven: een kopie. Daarna `novelty([4, 4], [[1, 0], [8, 8]])`, dat `5.0` moet geven, en `novelty([2, 6], [[2, 2], [5, 2]])`, dat `4.0` moet geven. Daarna meer gevallen, met de acht melodieën uit de afbeelding erbij.
        """),
        L.task("Geef de afstand tot de dichtstbijzijnde bekende melodie: de kleinste van de afstanden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_novelty():
    box_novelty = L.code_box("novelty", lines=9)
    box_novelty
    return (box_novelty,)


@app.cell(hide_code=True)
def check_novelty(box_novelty):
    result_novelty = L.check("novelty", box_novelty.value)
    result_novelty
    return (result_novelty,)


@app.cell(hide_code=True)
def hints_novelty():
    L.hints(
        "novelty",
        [
            "`distances` bevat één afstand voor elke bekende melodie. `min` geeft het kleinste getal van een lijst, zoals `max` het grootste. De regel met `return` geeft het getal terug.",
            "Controleer met de hand met `novelty([0, 0], [[6, 8], [3, 4]])`: de afstanden zijn 10 en 5, en het dichtstbijzijnde bekende voorbeeld ligt op afstand 5. De check verwacht dus `5.0`.",
            "`    return ___`",
        ],
        why="`min(distances)` geeft de kleinste afstand: de bekende melodie het dichtst bij `tune`. De check laat eerst gevallen zien waarin het dichtstbijzijnde bekende voorbeeld vooraan in de lijst staat, zodat een functie met alleen `distances[0]` pas bij de andere gevallen fout gaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_creative():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Nieuw en goed

        `creative(novel, value, min_novel, min_value)` geeft voor elke output `True` als de output volgens twee getallen creatief is: de nieuwheid is minstens `min_novel`, en de waarde minstens `min_value`. `novel` en `value` zijn lijsten met één score per output, zodat `novel[i]` en `value[i]` bij output `i` horen. De functie bouwt de lijst in één regel, voor elke `i` in `range(len(novel))`. Vervang de `...` door een voorwaarde: output `i` is nieuw genoeg en goed genoeg.

        De check roept `creative([3, 1], [8, 9], 2, 6)` aan, en dat moet `[True, False]` geven. Daarna `creative([4, 5], [5, 7], 2, 6)`, dat `[False, True]` moet geven, en `creative([0.5, 3, 6], [2, 7, 9], 2, 6)`, dat `[False, True, True]` moet geven. Daarna meer gevallen, met de acht melodieën uit de afbeelding erbij.
        """),
        L.task("Tel een output alleen mee als de nieuwheid en de waarde allebei de drempel halen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_creative():
    box_creative = L.code_box("creative", lines=3)
    box_creative
    return (box_creative,)


@app.cell(hide_code=True)
def check_creative(box_creative):
    result_creative = L.check("creative", box_creative.value)
    result_creative
    return (result_creative,)


@app.cell(hide_code=True)
def hints_creative():
    L.hints(
        "creative",
        [
            "`novel[i] >= min_novel` is `True` als output `i` nieuw genoeg is, en `value[i]` is de waarde van output `i`, met als drempel `min_value`. `and` geeft alleen `True` als de voorwaarden aan beide kanten `True` zijn. De lijst gaat over elke `i` in `range(len(novel))`, en `return` geeft de lijst terug.",
            "Controleer met de hand met `creative([2, 6], [9, 3], 2, 6)`: de eerste output ligt precies op de drempel voor nieuwheid, 2, en heeft een waarde van 9; de tweede is nieuw, alleen ligt de waarde van 3 onder 6. De check verwacht dus `[True, False]`.",
            "`    return [___ for i in range(len(novel))]`",
        ],
        why="`novel[i] >= min_novel and value[i] >= min_value` vraagt om allebei: nieuw genoeg en goed genoeg. Met `>` valt een output precies op een drempel af. De check laat eerst gevallen zien zonder output precies op een drempel, en `>` gaat pas bij de andere gevallen fout.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_kind():
    mo.md(r"""
    ### Oefening 3. Welke soort?

    Gebruik de drie soorten creativiteit van Boden.
    """)
    return


@app.cell(hide_code=True)
def choice_kind_cell():
    choice_kind = L.choice(
        "kind",
        question="Een verzonnen programma heeft de regels van een stijl van melodieën geleerd. Het programma houdt zich aan de regels en schrijft nieuwe melodieën in delen van de stijl waar nog niemand iets had geprobeerd. Welke soort creativiteit van Boden is dat?",
        options={
            "combinational": "Combinatorisch: het voegt twee bekende ideeën samen",
            "transformational": "Transformationeel: het verandert de regels van de stijl",
            "right": "Exploratief: een nieuwe plek binnen de regels",
            "none": "Geen van de drie, want een programma dat regels volgt, doet alleen wat het werd opgedragen",
        },
        correct="right",
        why={
            "right": "Goed: de regels blijven gelijk, en het programma vindt nieuwe plekken binnen de regels. Boden vond zulke programma's het succesvolst; telt een melodie tegen een regel van de stijl als een mislukking of als een verandering van de regels?",
            "combinational": "Combinatorische creativiteit voegt bekende ideeën uit verschillende hoeken samen, en dit programma blijft binnen één stijl. Wat doet een programma dat nieuwe plekken binnen de regels vindt?",
            "transformational": "Het programma houdt zich aan de regels, en transformationele creativiteit verandert de regels. Wat doet een programma dat nieuwe plekken binnen de regels vindt?",
            "none": "Dat is het bezwaar van Lovelace, en de soorten van Boden staan daar los van: Boden telde computermodellen van alle drie de soorten. Wat doet een programma dat nieuwe plekken binnen de regels vindt?",
        },
    )
    choice_kind
    return (choice_kind,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Kan een machine iets nieuws maken? Het bezwaar van Lovelace](/course/open/phil-lovelace-objection?lang=nl) zag je dat nieuw alleen nog niet creatief is. Hier mat je nieuw en goed apart. Met je `novelty` scoort de kopie A 0 en het rommeltje D 6,6, en met je `creative` zijn C, E, F en H nieuw genoeg en goed genoeg. Toch is H bekende melodie 2, één toon hoger: een afstand tussen noten hoort dat niet, en het derde woord van Boden, verrassend, heeft hier helemaal geen getal. Zoals in [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) is de afstand de wortel uit de som van de gekwadrateerde verschillen. De waarde kwam van cijfers van mensen, en in *Waar labels vandaan komen* kijk je waar zulke labels vandaan komen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_kind, result_novelty, result_creative):
    L.wrap_up(result_novelty, result_creative, choice_kind)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
