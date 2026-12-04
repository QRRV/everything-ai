# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ghost-work. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ghost-work", "nl")
    C = L.checks   # hourly, with_unpaid en share_below, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_behind():
    quick_behind = L.choice(
        "quick-behind",
        question="`scores` bevat `[[\"A\", 99.0], [\"B\", 93.5], [\"C\", 95.0], [\"D\", 90.0]]`: vier talen, elk met de score van een model als percentage van de score in het Engels. Wat geeft `behind(scores, 95)`?",
        options={
            "count": "`2`",
            "right": "`[\"B\", \"D\"]`: de twee onder 95, niet de taal precies op 95",
            "edge": "`[\"B\", \"C\", \"D\"]`",
            "above": "`[\"A\", \"C\"]`, want `behind` houdt de talen over met een score op of boven de grens, en laat de talen weg met een score eronder",
        },
        correct="right",
        why={
            "right": "Goed: `93.5` en `90.0` liggen onder 95, en `95.0` ligt precies op de grens, en zo niet eronder. Wat zou `behind(scores, 96)` geven?",
            "count": "`2` is het aantal talen onder de grens, en `behind` geeft de namen. Welke namen? Zie [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl).",
            "edge": "Taal C scoort precies `95.0`, op de grens. Ligt dat onder 95? Zie [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl).",
            "above": "`behind` houdt de talen over met een score onder de grens, de talen waarin een model minder goed werkt. Welke talen zijn dat hier? Zie [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl).",
        },
    )
    quick_behind
    return (quick_behind,)


@app.cell(hide_code=True)
def quick_check_reach():
    quick_reach = L.choice(
        "quick-reach",
        question="Met `C.CLASSES` geeft `speaker_share` ongeveer `0.33` vanaf klasse 5, `0.55` vanaf klasse 4, `0.69` vanaf klasse 3, `0.73` vanaf klasse 2, `0.87` vanaf klasse 1 en `1.0` vanaf klasse 0. Wat geeft `reach(C.CLASSES, 0.7)`?",
        options={
            "three": "`3`",
            "right": "`2`: vanaf klasse 2 hebben de klassen `0.73` van de sprekers",
            "share": "`0.73`",
            "low": "`0`, want `reach` zoekt de laagste klasse, en pas vanaf klasse 0 bevatten de klassen elke spreker van de wereld",
        },
        correct="right",
        why={
            "right": "Goed: vanaf klasse 3 is het deel `0.69`, net onder `0.7`, en vanaf klasse 2 is het deel `0.73`. Wat zou `reach(C.CLASSES, 0.9)` geven?",
            "three": "Vanaf klasse 3 is het deel `0.69`, en dat ligt net onder `0.7`. Welke klasse haalt het als eerste? Zie [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl).",
            "share": "`0.73` is het deel van de sprekers, en `reach` geeft een klasse. Welke klasse? Zie [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl).",
            "low": "`reach` geeft de hoogste klasse, van boven naar beneden, met een deel van minstens `0.7`. Welke klasse is dat? Zie [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl).",
        },
    )
    quick_reach
    return (quick_reach,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl) zag je wie profiteert van AI en wie erbuiten valt: een kwart van de wereld is niet online, en modellen werken in een paar talen veel beter dan in de duizenden andere. Deze les kijkt naar mensen op een andere manier buiten beeld: de mensen achter het werk van AI, onzichtbaar voor de gebruikers. Voordat een model een kat herkent, hebben mensen duizenden foto's gelabeld. Voordat een chatbot beleefd antwoordt, hebben mensen de antwoorden beoordeeld en teksten vol geweld en misbruik gemarkeerd. Veel van dit werk gaat in heel kleine taken naar mensen over de hele wereld, per taak betaald, vaak ver onder een minimumloon. Daarna meet je het zelf: wat een lijst taken per uur oplevert, wat er overblijft met de onbetaalde tijd erbij, en welk deel van de werkers minder verdient dan een minimumloon.

    **Een voorbeeld uit het dagelijks leven.** Een student verdient online wat geld met het labelen van foto's, voor een paar cent per foto. Een taak levert 5 cent op en kost een minuut, alleen kost het zoeken naar de volgende taak ook tijd, en af en toe wijst de opdrachtgever een taak af en betaalt niets. Wat verdient deze student echt in een uur?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_median = L.guess(
        "median",
        question="In een onderzoek uit 2018 bekeken Kotaro Hara en anderen 3,8 miljoen taken van 2676 werkers op Amazon Mechanical Turk, een platform voor heel kleine betaalde taken, en rekenden uit wat de werkers per uur verdienden, met de onbetaalde tijd erbij. Wat was het mediaan uurloon? Antwoord voordat je verder leest.",
        options={
            "five": "Ongeveer 5 dollar",
            "right": "Ongeveer 2 dollar",
            "minimum": "Ongeveer 7,25 dollar, het federale minimumloon van de Verenigde Staten",
            "high": "Meer dan 11 dollar: de gemiddelde opdrachtgever betaalt meer, en zo verdienen de meeste werkers ongeveer evenveel",
        },
        reveal="**Ongeveer 2 dollar.** Hara en anderen vonden een mediaan van 1,77 dollar per uur en een gemiddelde van 3,13, met de tijd voor het zoeken naar taken en voor afgewezen werk erbij. Slechts 4% van de werkers verdiende meer dan 7,25 dollar per uur, het federale minimumloon van de Verenigde Staten. Hieronder zie je waar dit verschil vandaan komt, en wie dit werk doet.",
    )
    guess_median
    return (guess_median,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Ghost work.** **Ghost work** is het menselijke werk achter AI en andere geautomatiseerde diensten, onzichtbaar voor de gebruikers: mensen labelen afbeeldingen en tekst, beoordelen de antwoorden van modellen, schrijven spraak uit en controleren berichten. Mary L. Gray en Siddharth Suri schreven erover in het boek *Ghost Work* (2019). Volgens Gray wordt zulk werk vaak verkocht als de magische knop van het internet, een knop met resultaat zonder mensen. Veel ervan is **microwerk**: een grote klus in heel kleine taken geknipt, zoals één foto labelen of één antwoord controleren, op een platform aangeboden aan iedereen online en per taak betaald, vaak met een paar cent. De opdrachtgever beslist of het werk goed genoeg is, en een afgewezen taak levert niets op.

        **Wat het oplevert.** In 2018 publiceerden Kotaro Hara en anderen een onderzoek naar 3.808.020 taken van 2676 werkers op Amazon Mechanical Turk, van 2014 tot 2017. Het onbetaalde werk telden de onderzoekers mee als werktijd: de tijd voor het zoeken naar taken, voor taken met een afwijzing en voor taken zonder inzending. Met deze tijd erbij was het mediaan uurloon 1,77 dollar en het gemiddelde 3,13. Van alle werkers verdienden er 111, 4%, meer dan 7,25 dollar per uur, het federale minimumloon van de Verenigde Staten. De gemiddelde opdrachtgever betaalt meer dan 11 dollar per uur, alleen plaatsen de opdrachtgevers met een lager loon veel meer werk. Een onderzoek van de ILO, de arbeidsorganisatie van de Verenigde Naties, ondervroeg ongeveer 3500 werkers in 75 landen op vijf platforms voor microwerk, in 2015 en 2017. Gemiddeld verdienden de werkers tussen 2 en 6,5 dollar per uur. Per uur besteedden de werkers gemiddeld 20 minuten aan onbetaald werk, zoals taken zoeken en onbetaalde tests maken. Bijna negen op de tien hadden weleens werk afgewezen gekregen, zonder loon. En voor één op de drie werkers was dit werk de belangrijkste bron van inkomen.

        **De mensen achter een chatbot.** In januari 2023 meldde Billy Perrigo van TIME dat werkers van het bedrijf Sama in Nairobi, Kenia, tekstfragmenten labelden voor OpenAI, zodat een detector kon leren om geweld, haatzaaiende taal en seksueel misbruik uit de chatbot van OpenAI te filteren. Het werk betekende de hele dag beschrijvingen van zulke schade lezen. De werkers verdienden netto ongeveer 1,32 tot 2 dollar per uur, afhankelijk van ervaring en prestaties, terwijl OpenAI 12,50 dollar per uur aan Sama betaalde, volgens Sama voor alle kosten. Drie werkers zeiden 150 tot 250 tekstfragmenten te lezen en te labelen in een dienst van negen uur; volgens Sama ging het om 70 fragmenten per dienst, niet om 250. OpenAI liet TIME weten de mentale gezondheid van het eigen personeel en van de mensen van contractanten heel serieus te nemen. Sama stopte in februari 2022 met het werk, acht maanden eerder dan in de contracten stond.

        **Wat het betekent.** De data waar een model van leert, en de feedback voor betere antwoorden, komen van mensen. Als een bedrijf zegt dat de AI vanzelf werkt, helpen drie vragen: wie doet het verborgen werk, wat levert het per uur op met de onbetaalde tijd erbij, en hoe worden de werkers beschermd tegen schokkende inhoud? Een prijs per taak zegt weinig zolang je niet weet hoe lang een taak duurt. Het bedrag van een bedrijf aan een contractant zegt weinig over het loon van de werkers.

        **Van onderzoek naar code.** `hourly(tasks)` geeft het loon per uur van een lijst taken, over alle tijd van de taken, met de afgewezen taken erbij. `with_unpaid(earned, hours, unpaid)` geeft het loon per uur als `unpaid` minuten per betaald uur meetellen als werktijd. `share_below(wages, minimum)` geeft het deel van de werkers met een loon per uur onder `minimum`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan het loon per uur op Amazon Mechanical Turk en bij Sama in Nairobi, naast wat opdrachtgevers en OpenAI betaalden, met een lijn bij het federale minimumloon van de Verenigde Staten. Daaronder de 20 onbetaalde minuten per betaald uur van de werkers in het onderzoek van de ILO, gemiddeld.

        **De gegevens in code.** `C.TASKS` bevat een verzonnen uur microwerk: 11 taken, elk als een paar van het loon in dollar en de tijd in seconden, zoals `[0.10, 240]`; de taak `[0.00, 300]` werd afgewezen en leverde niets op. `C.WAGES` bevat het verzonnen loon per uur van 25 werkers, van het laagste naar het hoogste loon, met de mediaan en het gemiddelde van Hara en anderen: 1,77 en 3,13 dollar. `C.hourly`, `C.with_unpaid` en `C.share_below` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **ghost work** | GOOST wurk | het menselijke werk achter AI en andere geautomatiseerde diensten, onzichtbaar voor de gebruikers, zoals data labelen, antwoorden beoordelen en berichten controleren | |
        | **microwerk** | MIE-kroo-werk | een grote klus in heel kleine taken geknipt, op een platform aangeboden aan iedereen online en per taak betaald | `C.TASKS` |
        """),
        L.watch_out("Een prijs per taak zegt weinig: tel alle tijd, met de afgewezen taken en het zoeken naar werk."),
        L.watch_out("Een gemiddelde verbergt de spreiding: het gemiddelde van 3,13 dollar ligt boven de mediaan van 1,77, door een paar werkers met een veel hoger loon."),
        L.watch_out("Wat een bedrijf aan een contractant betaalt, krijgen de werkers niet: 12,50 dollar per uur ging naar Sama, en 1,32 tot 2 dollar naar de werkers."),
        L.watch_out("De getallen komen uit onderzoek van 2014 tot 2017 en een nieuwsbericht uit 2023; platforms en lonen veranderen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo vind je uit wat ghost work oplevert:

        1. Zoek uit welke taken mensen achter het systeem doen: labelen, antwoorden beoordelen, inhoud controleren.
        2. Verzamel wat elke taak oplevert en hoe lang de taak duurt, met de afgewezen taken erbij.
        3. Deel al het loon door alle uren: het loon per uur.
        4. Tel de onbetaalde tijd erbij, zoals taken zoeken en onbetaalde tests, en deel opnieuw.
        5. Vergelijk het loon per uur met het minimumloon in het land van de werkers.
        6. Vraag hoe de werkers beschermd worden tegen schokkende inhoud, en bij wie de werkers terechtkunnen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat levert het verzonnen uur microwerk per uur op, wat blijft er over met 20 onbetaalde minuten per betaald uur, en welk deel van de verzonnen werkers verdient minder dan 7,25 dollar per uur? De cel toont `C.hourly` van `C.TASKS` en `C.with_unpaid` met 1,80 dollar voor één betaald uur en 20 onbetaalde minuten, allebei afgerond op twee decimalen, en `C.share_below` van `C.WAGES` bij `7.25`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(round(C.hourly(C.TASKS), 2))
    print(round(C.with_unpaid(1.8, 1, 20), 2))
    print(C.share_below(C.WAGES, 7.25))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `1.8`: het verzonnen uur van 11 taken levert 1,80 dollar per uur op, met de 300 seconden van de afgewezen taak erbij. `1.35`: met 20 onbetaalde minuten per betaald uur, zoals in het onderzoek van de ILO, zakt het loon per werkuur naar 1,35 dollar. `0.96`: 24 van de 25 verzonnen werkers verdienen minder dan 7,25 dollar per uur, zoals ongeveer 96% in de gegevens van Hara en anderen. In oefening 1 schrijf je `hourly`, in oefening 2 `with_unpaid`, en in oefening 3 `share_below`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_hourly():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat levert een uur op?

        `hourly(tasks)` geeft het loon per uur van een lijst taken. `tasks` is een lijst paren, zoals `C.TASKS`, en elk paar bevat het loon `pay` van een taak in dollar en de duur `seconds` in seconden; een afgewezen taak heeft een `pay` van `0.0`. `earned = sum(pay for pay, seconds in tasks)` telt het loon op: `for pay, seconds in tasks` geeft de twee waarden van elk paar een naam, en `sum` telt op wat voor `for` staat. Dit is een generator expression: een list comprehension zonder de vierkante haken, met waarden recht naar `sum`. `hours = ...` moet alle tijd van de taken bevatten, in uren, en `earned / hours` geeft het loon per uur. Vervang de `...` door een `sum` zoals bij `earned`, gedeeld door de seconden van een uur.

        De check roept `hourly([[0.5, 1800], [0.25, 900]])` aan, en dat moet `1` geven. Daarna `hourly([[0.1, 120], [0.2, 240], [0.3, 360]])`, dat `3` moet geven. Daarna volgen meer gevallen, onder andere met afgewezen taken, één taak en een taak van minder dan een minuut, zoals `hourly(C.TASKS)`.
        """),
        L.task("Laat `hours` alle `seconds` van de taken in `tasks` bevatten, omgerekend naar uren."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hourly():
    box_hourly = L.code_box("hourly", lines=5)
    box_hourly
    return (box_hourly,)


@app.cell(hide_code=True)
def check_hourly(box_hourly):
    result_hourly = L.check("hourly", box_hourly.value)
    result_hourly
    return (result_hourly,)


@app.cell(hide_code=True)
def hints_hourly():
    L.hints(
        "hourly",
        [
            "`hours` moet alle tijd van de taken bevatten, in uren. Schrijf een `sum` zoals bij `earned`: ga `tasks` langs met `for pay, seconds in tasks`, en hou deze keer `seconds` over, niet `pay`. Een afgewezen taak kostte ook tijd. Hoeveel seconden heeft een uur?",
            "Reken het na: in `hourly([[0.1, 120], [0.2, 240], [0.3, 360]])` leveren de taken 0,60 dollar op en duren de taken 720 seconden, 0,2 uur, en zo moet het `3` geven. Een verborgen geval is `hourly([[0.0, 600], [0.5, 600]])`: de afgewezen taak levert niets op en kost toch 600 seconden, en zo moet 0,50 dollar in een derde uur `1.5` geven.",
            "`    hours = ___ / 3600`",
        ],
        why="`sum(seconds for pay, seconds in tasks) / 3600` telt de seconden van elke taak op, ook van de afgewezen taken, en een uur heeft 3600 seconden.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_with_unpaid():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Met de onbetaalde tijd

        `with_unpaid(earned, hours, unpaid)` geeft het loon per uur met de onbetaalde tijd erbij. `earned` is wat een werker verdiende in dollar, `hours` het aantal betaalde uren, en `unpaid` het aantal onbetaalde minuten per betaald uur, zoals de 20 minuten uit het onderzoek van de ILO. `total = ...` moet alle werktijd bevatten in uren: elk betaald uur van 60 minuten, plus de `unpaid` minuten bij dat uur. `earned / total` geeft dan het loon per werkuur. Vervang de `...` door `hours` keer de minuten van een betaald uur met de onbetaalde minuten erbij, gedeeld door 60.

        De check roept `with_unpaid(1.8, 1, 20)` aan, en dat moet `1.35` geven. Daarna `with_unpaid(6.0, 1, 30)`, dat `4` moet geven. Daarna volgen meer gevallen, onder andere met meer betaalde uren, geen onbetaalde tijd en een heel onbetaald uur per betaald uur, zoals `with_unpaid(3.6, 2, 20)`.
        """),
        L.task("Laat `total` de betaalde `hours` bevatten plus `unpaid` minuten per betaald uur, alles in uren."),
    ])
    return


@app.cell(hide_code=True)
def exercise_with_unpaid():
    box_with_unpaid = L.code_box("with_unpaid", lines=4)
    box_with_unpaid
    return (box_with_unpaid,)


@app.cell(hide_code=True)
def check_with_unpaid(box_with_unpaid):
    result_with_unpaid = L.check("with_unpaid", box_with_unpaid.value)
    result_with_unpaid
    return (result_with_unpaid,)


@app.cell(hide_code=True)
def hints_with_unpaid():
    L.hints(
        "with_unpaid",
        [
            "`total` moet alle werktijd bevatten, in uren. Elk van de `hours` kost 60 betaalde minuten en nog `unpaid` minuten. Hoeveel minuten is één betaald uur met de onbetaalde minuten, hoeveel minuten kosten alle `hours` samen, en hoe maak je van minuten uren?",
            "Reken het na: in `with_unpaid(6.0, 1, 30)` is één betaald uur met 30 onbetaalde minuten 90 minuten, 1,5 uur, en zo moet het `4` geven. Een verborgen geval is `with_unpaid(3.6, 2, 20)`: twee betaalde uren, elk met 20 onbetaalde minuten, maken 160 minuten, ongeveer 2,67 uur, en zo moet het `1.35` geven.",
            "`    total = hours * ___ / 60`",
        ],
        why="`hours * (60 + unpaid) / 60` geeft elk betaald uur de 60 minuten plus de onbetaalde minuten, en rekent de minuten om naar uren.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_below():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Onder het minimumloon

        `share_below(wages, minimum)` geeft het deel van de werkers met een loon per uur onder `minimum`. `wages` is een lijst met het loon per uur van elke werker, zoals `C.WAGES`. `low = [...]` moet elk loon onder `minimum` bevatten, en `len(low) / len(wages)` geeft het deel. Vervang de `...` door een comprehension met elke `wage` in `wages` onder `minimum`.

        De check roept `share_below(C.WAGES, 7.25)` aan, en dat moet `0.96` geven. Daarna `share_below([1.5, 3.0, 8.0, 2.5], 2.8)`, dat `0.5` moet geven. Daarna volgen meer gevallen, onder andere met andere minimumlonen, een loon precies op het minimum en een minimum boven elk loon, zoals `share_below(C.WAGES, 6.9)`.
        """),
        L.task("Laat `low` elke `wage` in `wages` onder `minimum` bevatten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_below():
    box_share_below = L.code_box("share_below", lines=4)
    box_share_below
    return (box_share_below,)


@app.cell(hide_code=True)
def check_share_below(box_share_below):
    result_share_below = L.check("share_below", box_share_below.value)
    result_share_below
    return (result_share_below,)


@app.cell(hide_code=True)
def hints_share_below():
    L.hints(
        "share_below",
        [
            "`low` moet elk loon onder het minimum bevatten. Ga `wages` langs met `for wage in wages`, hou `wage` over, en vergelijk na een `if` elke `wage` met `minimum`. Ligt een loon precies op het minimum eronder?",
            "Reken het na: in `share_below([1.5, 3.0, 8.0, 2.5], 2.8)` liggen de lonen 1,5 en 2,5 onder 2,8, twee van de vier, en zo moet het `0.5` geven. Een verborgen geval is `share_below([5.0], 5.0)`: het enige loon ligt precies op het minimum, en niet eronder, en zo moet het `0` geven.",
            "`    low = [wage for wage in wages if ___]`",
        ],
        why="`wage for wage in wages if wage < minimum` houdt elk loon onder het minimum over; een loon precies op het minimum ligt er niet onder.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fair():
    mo.md(r"""
    ### Oefening 4. Een prijs per taak

    Een bedrijf wil 100.000 foto's laten labelen voor een model, via een platform voor microwerk, en betaalt per taak.
    """)
    return


@app.cell(hide_code=True)
def choice_fair_cell():
    choice_fair = L.choice(
        "fair",
        question="Wat moet het bedrijf nagaan voordat het bedrijf de prijs per taak vaststelt?",
        options={
            "cents": "Of de prijs per taak past bij wat andere opdrachtgevers betalen",
            "choice": "Niets: de werkers kiezen de taken zelf",
            "right": "Hoe lang een taak echt duurt, zodat het loon per uur, met de onbetaalde tijd erbij, minstens het minimumloon haalt in het land van de werkers",
            "auto": "Niets, want een prijs per taak klopt vanzelf: snelle werkers verdienen meer per uur, langzame werkers minder, en gemiddeld krijgt elke werker ongeveer het uurloon uit het plan van de opdrachtgever",
        },
        correct="right",
        why={
            "right": "Goed: een prijs per taak zegt weinig zolang je niet weet hoe lang een taak duurt, met het zoeken, de afwijzingen en de onbetaalde tests erbij. Hoe kan het bedrijf uitzoeken hoe lang een taak duurt?",
            "cents": "Andere opdrachtgevers betalen misschien net zo weinig: volgens Hara en anderen plaatsen de opdrachtgevers met een lager loon veel meer werk. Wat levert de prijs per taak per uur op?",
            "choice": "Veel werkers hebben weinig andere mogelijkheden: voor één op de drie in het onderzoek van de ILO was dit werk de belangrijkste bron van inkomen. Maakt een keuze tussen lage prijzen het loon genoeg?",
            "auto": "In de gegevens van Hara en anderen was de mediaan 1,77 dollar per uur, en slechts 4% van de werkers verdiende meer dan 7,25. Maakt een prijs per taak het loon per uur hoog genoeg?",
        },
    )
    choice_fair
    return (choice_fair,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie valt erbuiten? Toegankelijkheid en de digitale kloof](/course/open/soc-digital-divide?lang=nl) zag je wie buiten de voordelen van AI valt. Hier zag je de mensen achter het werk van AI, buiten beeld: de werkers met het labelen van data, het beoordelen van antwoorden en het controleren van inhoud, vaak voor een paar cent per taak. Je `hourly` liet zien dat het verzonnen uur van 11 taken 1,80 dollar oplevert, en dat drie verzonnen werkers tussen 1,40 en 1,97 dollar per uur verdienen. Je `with_unpaid` liet zien dat 20 onbetaalde minuten per betaald uur 1,80 dollar laten zakken naar 1,35. En je `share_below` liet zien dat 24 van de 25 verzonnen werkers minder dan 7,25 dollar per uur verdienen, zoals in de gegevens van Hara en anderen. Hierna komt op de route van dit domein *Autonome wapens en betekenisvolle menselijke controle*: wapens met een eigen keuze van doelwitten en aanvallen, en wat er nodig is om een mens de baas te laten blijven.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_fair, result_hourly, result_share_below, result_with_unpaid):
    L.wrap_up(result_hourly, result_with_unpaid, result_share_below, choice_fair)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
