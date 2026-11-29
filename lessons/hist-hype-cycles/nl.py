# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-hype-cycles. Route: course/route/lessen/mens.yaml. Checks, de reeksen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-hype-cycles", "nl")
    C = L.checks   # de reeksen van Google Books, de functies van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl) en [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="Wat veranderde er bij de statistische wending, vanaf eind jaren tachtig?",
        options={
            "rules": "Regels werden langer, en meer experts schreven tegelijk mee",
            "right": "AI stapte over van met de hand geschreven regels op kansen uit data",
            "brain": "Computers gingen het brein nadoen",
            "money": "Bedrijven stopten met betalen voor AI, en alleen universiteiten werkten nog door, nog steeds met regels met de hand",
        },
        correct="right",
        why={
            "right": "Spraakherkenning, vertalen en spamfilters gingen in data tellen, en werden beter met meer data. In deze les kijk je naar de golven van hoop en teleurstelling rond zulke omslagen.",
            "rules": "Meer regels maakten het probleem groter, want elke regel kwam nog steeds van een mens. Wat gebruikte de spraakherkenning van IBM in plaats van regels? Zie [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl).",
            "brain": "Netwerken naar het voorbeeld van het brein zijn een ander verhaal. Wat nam de plaats van regels in, bij spraakherkenning en vertalen? Zie [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl).",
            "money": "Bedrijven bleven betalen: vanaf 2006 draaide de vertaaldienst van Google op statistiek. Wat nam de plaats van de regels in? Zie [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def quick_check_plot():
    quick_plot = L.choice(
        "quick-plot",
        question="`years` en `values` zijn twee lijsten van dezelfde lengte. Welke regel tekent `values` tegen de jaren als lijngrafiek?",
        options={
            "flip": "`plt.plot(values, years)`",
            "bar": "`plt.bar(years)`",
            "right": "`plt.plot(years, values)`",
            "scatter": "`plt.scatter(years, values)`",
        },
        correct="right",
        why={
            "right": "`plt.plot` neemt eerst de x-waarden, hier de jaren langs de onderkant, en dan de y-waarden, en verbindt de punten met een lijn. In het uitgewerkte voorbeeld van deze les tekent `plt.plot` 70 jaar van een echte reeks.",
            "flip": "Dan staan de getallen langs de onderkant en de jaren langs de zijkant. Welke lijst komt eerst: de lijst langs de onderkant, of de lijst langs de zijkant? Zie [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).",
            "bar": "`plt.bar` tekent staven, en heeft voor elke staaf een hoogte nodig, naast de plaats. Welke functie verbindt punten met een lijn? Zie [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).",
            "scatter": "Een scatter plot tekent losse punten, voor paren metingen zonder volgorde. Jaren hebben een volgorde: welke soort grafiek verbindt jaren met een lijn? Zie [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).",
        },
    )
    quick_plot
    return (quick_plot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    AI staat elke dag in het nieuws: nieuwe modellen, grote beloften en meer geld dan ooit. Dat gebeurde al eerder. Twee keer zou AI binnen een paar jaar alles veranderen, en twee keer kwamen de beloften niet uit, droogde het geld op en wilden jarenlang weinig mensen nog iets over AI horen: de AI-winters. In deze les meet je zo'n opkomst en val in echte data, en zie je wat een patroon uit het verleden je over vandaag wel en niet kan vertellen.

    **Een voorbeeld uit het dagelijks leven.** Een nieuwe game, een app of een gadget: een paar weken praat iedereen erover, en het lijkt alsof alles verandert. Dan neemt het gepraat af, zijn sommige mensen teleurgesteld, en een paar jaar later gebruik je gewoon wat er overbleef, zonder ophef. Gebeurt hetzelfde met een heel vakgebied, zoals AI?
    """)
    return


@app.cell(hide_code=True)
def predict_fall():
    guess_fall = L.guess(
        "fall",
        question="In 1989 drukten Engelse boeken de woorden *artificial intelligence* ongeveer 5.900 keer per miljard paren van twee woorden: vaker dan ooit. Hoe ver was dat gedaald op het laagste punt, jaren later?",
        options={
            "tenth": "Ongeveer een tiende: tot ongeveer 5.300",
            "third": "Ongeveer een derde: tot ongeveer 3.900",
            "right": "Meer dan de helft: tot ongeveer 2.400",
            "rose": "Helemaal niet: AI bleef in het nieuws, en boeken drukten de woorden elk jaar vaker",
        },
        reveal="**Meer dan de helft.** Het laagste punt kwam in 2012, 59% onder 1989, en pas daarna gingen de woorden weer stijgen. In oefening 1 reken je deze val jaar na jaar uit; in oefening 2 vind je zelf het jaar van het laagste punt.",
    )
    guess_fall
    return (guess_fall,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Beloften.** In juli 1958 meldde The New York Times dat de Amerikaanse marine het begin van een elektronische computer had laten zien, en de marine verwachtte dat deze computer zou kunnen lopen, praten, zien, schrijven, zichzelf voortplanten en zich bewust zijn van het eigen bestaan. Het ging om het perceptron van Frank Rosenblatt. In hetzelfde jaar voorspelden Herbert Simon en Allen Newell dat een digitale computer binnen tien jaar wereldkampioen schaken zou zijn. Dat duurde tot 1997: toen versloeg Deep Blue van IBM de wereldkampioen, Garry Kasparov. In 1967 schreef Marvin Minsky dat de problemen rond het maken van AI binnen een generatie grotendeels opgelost zouden zijn.

        **De eerste winter.** De resultaten bleven achter bij de beloften. In 1969 nam het Amerikaanse Congres het Mansfield-amendement aan: militair geld mocht alleen nog naar onderzoek met een direct en duidelijk verband met een militaire taak, dus moesten onderzoekers in AI voortaan snel resultaten laten zien. In 1971 begon DARPA, het onderzoeksbureau van het Amerikaanse leger, een programma van vijf jaar om computers spraak te laten verstaan, voor ongeveer 3 miljoen dollar per jaar. In 1976 haalde het beste systeem de doelen van het programma, maar DARPA betaalde geen vervolg. In 1973 beoordeelde de wiskundige James Lighthill het onderzoek naar AI voor de Britse Science Research Council. Volgens Lighthill had geen enkel deel van het vakgebied waargemaakt wat destijds beloofd was. Methoden voor kleine problemen liepen vast op echte problemen, waar het aantal mogelijkheden te snel groeide. Na het rapport stopte Groot-Brittannië op de meeste universiteiten met geld voor onderzoek naar AI.

        **De tweede golf, en de tweede winter.** Begin jaren tachtig brachten expertsystemen het geld terug. In 1982 begon Japan het Fifth Generation-project, een plan van tien jaar voor intelligente computers, en in 1983 begon DARPA het Strategic Computing Initiative, met een plan om in tien jaar een miljard dollar uit te geven. In augustus 1984 waarschuwde een panel op de AAAI-conferentie in Austin, Texas, dat de verwachtingen te hoog waren geworden; de titel sprak van de donkere middeleeuwen van AI. Onderzoekers begonnen te spreken van een AI-winter, naar het idee van een nucleaire winter. Toen kwam de winter echt. In 1987 stortte de markt in voor Lisp-machines, speciale computers voor AI-programma's: gewone bureaucomputers waren goedkoper en snel genoeg geworden. Vanaf 1987 sneed DARPA diep in het geld voor AI, en in 1992 liepen de tien jaar van het Japanse Fifth Generation-plan af, ver onder wat het project beloofd had.

        **Het patroon.** Beide keren dezelfde stappen: grote beloften, veel geld, achterblijvende resultaten, teleurstelling, en dan een winter, tot een nieuw idee de volgende golf begint. In 1995 begon Jackie Fenn, analist bij het onderzoeksbureau Gartner, zo'n patroon te beschrijven als de **hype cycle**: een nieuwe technologie stijgt naar een top van opgeblazen verwachtingen, valt in een dal van teleurstelling, en klimt dan langzaam naar een plateau van echt gebruik. Gartner noemt vijf fasen. Voor AI was het dal een winter.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Bubbels.** Ook in een markt kan geld vooruitlopen op resultaten. Eind jaren negentig staken beleggers geld in internetbedrijven, en veel van deze bedrijven hadden nog nooit winst gemaakt. Op 10 maart 2000 sloot de NASDAQ Composite, een index vol technologieaandelen, op een record van 5.048,62. Op 9 oktober 2002 sloot de index op ongeveer 1.114: van elke 100 dollar waarde aan de top was ongeveer 78 dollar verdwenen. Dit was de dotcombubbel, en pas in april 2015 zette de index een nieuw record. Het internet zelf verdween niet.

        **Vandaag.** Vanaf 2012 begon deep learning een nieuwe golf, en nadat ChatGPT eind 2022 verscheen, stroomde er op grote schaal geld naar AI. Er is discussie over de vraag of deze golf een bubbel is; de les *Een investeringsgolf of een bubbel?* bekijkt de argumenten. Een patroon uit het verleden zegt niet wat er komt. Er is een gezegde dat vaak aan de Amerikaanse futuroloog Roy Amara wordt toegeschreven: we overschatten het effect van een technologie op korte termijn, en we onderschatten het effect op lange termijn. Het internet na 2002 is een voorbeeld van het tweede deel.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **hype cycle** | haip SAI-kul | een patroon waarin een nieuwe technologie eerst opgeblazen verwachtingen wekt, daarna teleurstelt en pas later realistische toepassingen vindt; genoemd naar een grafiek van het onderzoeksbureau Gartner | |
        | **bubbel** | BUB-bul | prijzen ver boven de waarde van wat je koopt, omdat mensen een verdere stijging verwachten, tot de prijzen vallen | |
        """),
        L.watch_out("De hype cycle is een beeld, geen wet: volgens één analyse van The Economist (2024) doorloopt ongeveer één op de vijf doorbraaktechnologieën de hele cyclus. En een telling van woorden in boeken meet aandacht, geen geld: zoek in het uitgewerkte voorbeeld de eerste winter."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een opkomst en val meten in een reeks per jaar:

    1. Zet de jaren in de ene lijst en de getallen in een andere, in dezelfde volgorde.
    2. Teken de getallen tegen de jaren, om de vorm te zien.
    3. Houd bij elk jaar het hoogste getal tot dan toe bij, en reken uit hoe ver dit jaar daaronder ligt, als deel van het hoogste getal: 0 bij een nieuwe top, 0,5 als de helft weg is.
    4. Zoek de top, en dan het laagste getal daarna: de bodem van de val, en het jaar van de bodem.
    5. Zet de jaren naast wat er gebeurde, en vraag je af wat de reeks meet: woorden in boeken, geld, of nog iets anders.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.YEARS` bevat de jaren van 1950 tot 2019, en `C.PER_BILLION` hoe vaak Engelse boeken de woorden *artificial intelligence* in elk van deze jaren drukten, per miljard paren van twee woorden, met hoofdletters en kleine letters samen. Elk getal is het gemiddelde van zeven jaren eromheen, zodat de lijn glad is. De getallen komen uit de [Google Books Ngram Viewer](https://books.google.com/ngrams): een site van Google om woorden te tellen in miljoenen boeken. De cel zoekt het jaar met het hoogste getal, en tekent de reeks. Voer de cel uit.
    """)
    return


@app.cell
def example_peak():
    import matplotlib.pyplot as plt

    _top = 0
    for _i in range(len(C.YEARS)):
        if C.PER_BILLION[_i] > C.PER_BILLION[_top]:
            _top = _i
    print(C.YEARS[_top], C.PER_BILLION[_top])

    plt.plot(C.YEARS, C.PER_BILLION)
    plt.title("artificial intelligence in boeken")
    plt.xlabel("jaar")
    plt.ylabel("per miljard paren van twee woorden")
    plt.show()
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De loop houdt `_top` bij, de index van het hoogste getal tot nu toe, en verplaatst `_top` zodra een jaar hoger is: de top ligt in 1989, op 5.921 per miljard. De grafiek toont een langzame stijging vanaf de jaren vijftig, een steile klim met de expertsystemen van begin jaren tachtig, de top, en een lange val. En de eerste winter? In de jaren zeventig blijft de lijn stijgen: boeken bleven over AI schrijven, terwijl het geld voor onderzoek werd gekort. In oefening 1 meet je de val; in oefening 2 vind je de bodem.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_drops():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe ver onder de top

        `drops(values)` krijgt een lijst getallen, één per jaar, en geeft een lijst terug met één getal per jaar: hoe ver dat jaar onder het hoogste getal tot dan toe ligt, als deel van dat hoogste getal. `result` begint leeg, en `highest` begint bij het eerste getal. De loop gaat langs de getallen. Is `v` hoger dan `highest`, dan wordt `v` de nieuwe `highest`. Vervang de `...` door hoe ver `v` onder `highest` ligt, als deel van `highest`, zodat `append` dat deel aan `result` toevoegt: 0 als `v` een nieuwe top is, 0,5 als de helft van de top weg is.

        De check roept `drops([2, 4, 2, 1, 5])` aan, en dat moet `[0.0, 0.0, 0.5, 0.75, 0.0]` geven. Daarna andere lijsten. De afbeelding laat je functie los op de echte reeks.
        """),
        L.task("Schrijf hoe ver `v` onder `highest` ligt, als deel van `highest`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drops():
    box_drops = L.code_box("drops", lines=9)
    box_drops
    return (box_drops,)


@app.cell(hide_code=True)
def check_drops(box_drops):
    result_drops = L.check("drops", box_drops.value)
    result_drops
    return (result_drops,)


@app.cell(hide_code=True)
def hints_drops():
    L.hints(
        "drops",
        [
            "`result` krijgt via `append` één getal per jaar. Dat getal is een deel: hoeveel van `highest` weg is als het getal `v` is. Bij een val ligt het deel tussen 0 en 1.",
            "Eerst de val zelf: het hoogste getal min het getal van nu. Deel de val dan door het hoogste getal, met haakjes om de val, want Python deelt eerst en trekt pas daarna af.",
            "`        result.append(___)`",
        ],
        why="`result.append((highest - v) / highest)` neemt de val, `highest - v`, en deelt de val door het hoogste getal: 2 onder een top van 4 geeft 0,5, de helft. Bij een nieuwe top is `v` gelijk aan `highest`, en is de val 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bottom():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De bodem van de val

        `bottom(values, start)` geeft de index terug van het laagste getal vanaf index `start`; zijn twee getallen even laag, dan het eerste van de twee. `best` begint bij `start`, en de loop gaat met `range` en `len` langs elke index `i` van `start` tot het eind van de lijst. Vervang de `...` door een test die waar is als het getal bij index `i` lager is dan het getal bij index `best`, zodat `best` daarheen gaat.

        De check roept `bottom([5, 9, 4, 2, 2, 6], 1)` aan, en dat moet `3` geven: vanaf index 1 is 2 het laagste getal, voor het eerst bij index 3. Daarna andere lijsten. De afbeelding roept `bottom` aan op de echte reeks, vanaf de top van 1989.
        """),
        L.task("Schrijf de test die `best` naar een lager getal verplaatst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bottom():
    box_bottom = L.code_box("bottom", lines=7)
    box_bottom
    return (box_bottom,)


@app.cell(hide_code=True)
def check_bottom(box_bottom):
    result_bottom = L.check("bottom", box_bottom.value)
    result_bottom
    return (result_bottom,)


@app.cell(hide_code=True)
def hints_bottom():
    L.hints(
        "bottom",
        [
            "`best` houdt de index bij van het laagste getal tot nu toe, en `values[best]` is dat getal. De test moet alleen waar zijn als het getal bij index `i` nog lager is.",
            "Zijn twee getallen even laag, dan moet de test onwaar zijn, zodat `best` bij het eerste van de twee blijft. Welke vergelijking van twee getallen is onwaar als de getallen gelijk zijn?",
            "`        if ___:`",
        ],
        why="`if values[i] < values[best]:` verplaatst `best` alleen naar een getal dat lager is dan alle getallen tot dan toe, dus eindigt `best` bij het eerste laagste getal. Vanaf 1989 is dat op de echte reeks het jaar 2012.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_pattern():
    mo.md(r"""
    ### Oefening 3. Wat het patroon je vertelt

    Terug naar vandaag.
    """)
    return


@app.cell(hide_code=True)
def choice_pattern_cell():
    choice_pattern = L.choice(
        "pattern",
        question="Sinds 2014 drukken boeken *artificial intelligence* weer vaker, en sinds eind 2022 stroomt er geld naar AI. Wat vertellen de twee winters uit het verleden je over vandaag?",
        options={
            "winter": "Er komt snel een derde winter, want het gebeurde al twee keer",
            "nothing": "Helemaal niets: het verleden zegt niets over vandaag",
            "right": "Leg de beloften goed naast de resultaten, zonder een winter te voorspellen",
            "different": "Er kan deze keer geen winter komen, want de technologie werkt nu en miljoenen mensen gebruiken de technologie elke dag",
        },
        correct="right",
        why={
            "right": "Het patroon is een reden om goed te kijken: welke beloften er gedaan worden, hoeveel geld erin gaat, en of de resultaten bijblijven. Een voorspelling is het niet: het internet bleef groeien nadat de dotcombubbel was geknapt.",
            "winter": "Twee keer is geen wet, en de hype cycle is een beeld, geen voorspelling. Waar kan een patroon uit het verleden nog wel goed voor zijn?",
            "nothing": "Het verleden voorspelt niet, maar het laat zien waar je op let: beloften, geld en resultaten. Wat kun je nagaan, nu je de twee winters kent?",
            "different": "Expertsystemen werkten ook, en bedrijven gebruikten deze systemen elke dag, tot de bloeitijd voorbij was. Wat sluit een werkende technologie niet uit?",
        },
    )
    choice_pattern
    return (choice_pattern,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl) nam tellen in data het over van regels, vanaf eind jaren tachtig, dwars door de tweede winter heen; in deze les zag je de golven van belofte en teleurstelling rond zulke omslagen, en mat je één golf in een echte reeks, met de grafieken van [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl). In de volgende les, *Wie schrijft de geschiedenis van AI?*, vraag je je af wie bepaalt hoe deze geschiedenis verteld wordt, en waarom dezelfde jaren voor de een op een winter lijken en voor de ander op vooruitgang.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_pattern, result_bottom, result_drops):
    L.wrap_up(result_drops, result_bottom, choice_pattern)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
