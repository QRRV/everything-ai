# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-what-is-agi. Route: course/route/lessen/mens.yaml. Checks, the six systems and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-what-is-agi", "nl")
    C = L.checks   # the six systems, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_game():
    quick_game = L.choice(
        "quick-game",
        question="Wat moet de ondervrager doen in het imitatiespel van Turing?",
        options={
            "chess": "De machine verslaan in een partij schaak",
            "right": "Twee verborgen spelers uit elkaar houden met schriftelijke vragen",
            "build": "Een denkende machine bouwen",
            "feel": "Uitzoeken of de machine gevoelens heeft, door naar de bouw vanbinnen te kijken en naar pijn te vragen",
        },
        correct="right",
        why={
            "right": "Goed: Turing verving de vraag of machines kunnen denken door een spel dat je kunt spelen. In deze les zie je een vraag die het spel openlaat: even goed als een mens in wat, en in hoeveel dingen?",
            "chess": "Schaken is een spel dat een programma kan winnen zonder een woord te zeggen. Wat doet de ondervrager in het spel van Turing? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
            "build": "De ondervrager stelt alleen vragen en beoordeelt de antwoorden. Wat moet de ondervrager uitzoeken? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
            "feel": "Turing liet vragen over de binnenkant rusten; het spel kijkt alleen naar schriftelijke antwoorden. Wat moet de ondervrager doen? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
        },
    )
    quick_game
    return (quick_game,)


@app.cell(hide_code=True)
def quick_check_share():
    quick_share = L.choice(
        "quick-share",
        question="Een beoordelaar gokt bij elke ronde welke speler de machine is. In welk deel van de rondes kiest de beoordelaar goed?",
        options={
            "none": "In geen enkele ronde",
            "right": "In ongeveer de helft van de rondes",
            "seventy": "In 70 procent van de rondes",
            "all": "In alle rondes, want bij genoeg herhalingen wordt elke gok op den duur goed",
        },
        correct="right",
        why={
            "right": "Goed: met twee spelers is een gok de helft van de keren goed, net als een munt. In deze les zie je andere tests die mensen voorstelden: niet voor denken, wel voor algemene intelligentie.",
            "none": "Ook blind gokken treft de machine af en toe. Hoe vaak, met twee spelers? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
            "seventy": "De 70 procent komt uit de voorspelling van Turing over beoordelaars na vijf minuten vragen, niet uit gokken. Hoe vaak is een gok goed met twee spelers? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
            "all": "Elke gok is op zichzelf goed of fout, en meer rondes veranderen daar niets aan. Hoe vaak is een gok goed met twee spelers? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
        },
    )
    quick_share
    return (quick_share,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een schaakprogramma kan elke mens verslaan met schaken, en kan je niet vertellen wat een kopje is. Een chatbot kan een gedicht schrijven, en kan geen overhemd opvouwen. Zijn zulke systemen intelligent, en zo niet, wat dan wel? Mensen spreken over algemene kunstmatige intelligentie, AGI, en het charter van OpenAI zet AGI in de missie, terwijl niemand het eens is over wat AGI precies is. In deze les zie je smalle AI, AGI en superintelligentie, twee tests die mensen voor AGI voorstelden, en het woord AI-complete. Je schrijft twee functies: de eerste somt de taken op waarbij een systeem het niveau van een geoefend mens haalt, en de tweede noemt een systeem smal, algemeen of super.

    **Een voorbeeld uit het dagelijks leven.** Een rekenmachine vermenigvuldigt sneller dan wie ook, en een kind van drie is in bijna al het andere veel beter: de keuken vinden, een stem herkennen, een nieuw spel leren. Niemand noemt de rekenmachine intelligenter dan het kind. Heel goed zijn in één ding is iets anders dan goed zijn in veel dingen.
    """)
    return


@app.cell(hide_code=True)
def predict_coffee():
    guess_coffee = L.guess(
        "coffee",
        question="Wat is moeilijker voor een machine: de beste mensen verslaan met schaken, of een huis binnenlopen waar de machine nog nooit was en een kop koffie zetten?",
        options={
            "chess": "Schaken: dat vraagt diep nadenken",
            "right": "De koffie: dat vraagt veel verschillende vaardigheden tegelijk",
            "same": "Allebei even moeilijk",
            "neither": "Geen van beide is nog moeilijk: machines doen allebei al tientallen jaren, thuis en op toernooien",
        },
        reveal="**De koffie.** Programma's schaken al tientallen jaren op het niveau van de beste mensen, en zo'n programma kan verder niets. Koffie zetten in een vreemd huis vraagt lopen, kijken, de keuken vinden, een koffiezetapparaat herkennen, en omgaan met kopjes en water. Steve Wozniak zei in 2007 dat robots elk één ding aardig goed doen, en dat we nooit zullen zien dat een robot een kop koffie zet. Anderen maakten van de opmerking later een test voor algemene intelligentie.",
    )
    guess_coffee
    return (guess_coffee,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Smalle AI.** De meeste AI-systemen zijn smal: goed in één taak of een beperkt aantal taken, zoals schaken, tekst vertalen of spraak herkennen, en niet in staat om zomaar taken daarbuiten aan te pakken. Geen enkel schaakprogramma kan een auto besturen, hoe goed het programma ook schaakt, en een zelfrijdende auto kan niet schaken. Er is discussie over de vraag of de chatbots van nu nog smal zijn: chatbots schrijven, vertalen, leggen uit en plannen, en falen toch bij dingen die een kind makkelijk vindt.

        **Algemeen.** Algemene kunstmatige intelligentie, AGI, zou de meeste denktaken van mensen kunnen leren en uitvoeren, op menselijk niveau of beter. Niemand gaf een definitie die iedereen aanneemt. Het charter van OpenAI spreekt van zeer zelfstandige systemen die mensen overtreffen in het meeste economisch waardevolle werk. Shane Legg en Marcus Hutter verzamelden veel definities van intelligentie, en vatten de definities samen in één zin: intelligentie meet hoe goed een agent doelen haalt in veel verschillende omgevingen. In al deze definities draait het om het woord algemeen: niet één taak, maar veel taken, ook nieuwe.

        **Super.** Nick Bostrom schreef in 1998 over superintelligentie: een intellect dat veel slimmer is dan de beste menselijke breinen, op vrijwel elk gebied, ook wetenschappelijke creativiteit, algemene wijsheid en sociale vaardigheden. Zo'n systeem bestaat niet, en mensen zijn het oneens over de vraag of het ooit zou kunnen bestaan.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Tests.** Als niemand het eens is over een definitie, hoe zou je AGI dan herkennen? Voor denken stelde Turing een schriftelijk gesprek voor. Nils Nilsson stelde in 2005 iets anders voor: vervang de Turingtest door wat Nilsson de employment test noemde, een banentest. Een AI-programma haalt de test als het programma het gewone werk van mensen kan doen, en de vooruitgang meet je aan het deel van de banen dat machines goed genoeg doen. Uit de opmerking van Wozniak over koffie groeide een kleinere test. Sam Adams, Ben Goertzel en anderen beschreven later een robot die een onbekend huis binnenloopt en een kop koffie zet, en noemden deze Wozniaktest een enkel, speciaal geval van de banentest van Nilsson: koffie zetten is één baan tussen veel andere.

        **AI-complete.** Sommige problemen lijken alles tegelijk te vragen. De Jargon File is een woordenboek van programmeursjargon en noemt een probleem AI-complete als je voor de oplossing intelligentie op menselijk niveau nodig hebt, met als voorbeelden zien zoals een mens ziet, en een taal begrijpen en spreken zoals een mens. John Mallery schreef het woord in 1988 toe aan Fanya Montalvo; het woord is gemaakt naar analogie van een term uit de informatica. Het woord is informeel. Niemand kan bewijzen dat een probleem AI-complete is. Tekst vertalen gold ooit als voorbeeld, en de chatbots van nu vertalen vrij goed, terwijl nog steeds de vraag is of de chatbots algemeen zijn.

        **En nu?** Mensen kijken naar dezelfde chatbot en noemen de chatbot smal, bijna algemeen, of een eerste stap naar AGI: er is geen definitie en geen test waarover iedereen het eens is. De regel van de course in Oefening 2 trekt één lijn tussen smal en algemeen. Een andere regel zou de lijn ergens anders trekken, en dat is precies het probleem.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **smalle AI** | SMAL-le aa-IE | AI die goed is in één taak of een beperkt aantal taken, zoals gezichten herkennen of schaken, en niet zomaar taken daarbuiten aankan | `matched` |
        | **algemene kunstmatige intelligentie** | AL-ge-mee-ne kunst-MAA-ti-ge in-tel-li-GEN-sie | AGI in het kort: AI die de meeste denktaken van mensen kan leren en uitvoeren, op menselijk niveau of beter, in plaats van maar in een paar taken goed te zijn | `kind` |
        | **superintelligentie** | SUU-per-in-tel-li-GEN-sie | een hypothetische intelligentie die op vrijwel elk gebied, ook wetenschap, strategie en sociale vaardigheden, veel beter is dan de beste mensen | `"super"` |
        | **banentest** | BAA-nen-test | de test van Nils Nilsson voor AI op menselijk niveau: kunnen machines de banen van mensen doen, en welk deel van de banen? | — |
        | **koffietest** | KOF-fie-test | een test naar een opmerking van Steve Wozniak: kan een robot een huis binnenlopen waar de robot nooit was, en een kop koffie zetten? | — |
        | **AI-complete** | aa-ie-kom-PLIET | gezegd van een probleem dat even moeilijk is als AI zelf; wie het oplost, heeft algemene intelligentie op menselijk niveau nodig, zoals vaak gezegd wordt van perfect vertalen of verhalen begrijpen | — |
        """),
        L.watch_out("De scores van de course zijn verzonnen om het idee te laten zien, en de huishoudrobot en de superintelligentie bestaan niet. Echte systemen hebben geen enkele score per taak: de vertaalkwaliteit van een chatbot hangt af van de talen, de tekst en de test."),
        L.watch_out("Algemeen betekent niet goed in alles, en smal betekent niet zwak: een smal schaakprogramma verslaat elke mens met schaken. De twee woorden gaan over hoeveel soorten taken een systeem kan, niet over hoe goed het systeem één taak doet."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te vragen of een systeem smal, algemeen of super is:

    1. Kies de taken: hoe meer soorten taken, en hoe nieuwer voor het systeem, hoe beter de test.
    2. Kies het niveau: een geoefend mens, de gemiddelde mens of de beste mensen.
    3. Meet bij elke taak of het systeem dat niveau haalt.
    4. Tel: bij hoeveel taken haalt het systeem het niveau, en bij hoeveel gaat het systeem er ver bovenuit?
    5. Zeg welke regel de lijn trok, want een andere regel kan een ander antwoord geven.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.CHESS_PROGRAM` is een van de zes systemen van de course: een dictionary met een score voor elke taak, als percentage van een geoefend mens. Een score van 100 is het niveau van een geoefend mens. De `for` gaat langs elke `task`, en print de taak en de score. Voer de cel uit.
    """)
    return


@app.cell
def example_scores():
    for task in C.CHESS_PROGRAM:
        print(task, C.CHESS_PROGRAM[task])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het schaakprogramma scoort `400` bij schaken, vier keer een geoefend mens, en `0` of `10` bij al het andere. Dat is smalle AI: bovenmenselijk in één taak, en niets bij de andere taken. In Oefening 1 somt je `matched` de taken op waarbij een systeem een niveau haalt; in Oefening 2 noemt je `kind` een systeem smal, algemeen of super.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_matched():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Waar een systeem het niveau van mensen haalt

        `matched(scores, level)` geeft de lijst met taken waarbij een systeem `level` haalt. `scores` is een dictionary: elke key is een taak, en de waarde bij de key is de score van het systeem bij de taak. `tasks` begint als lege lijst. De `for` gaat langs elke `task` in `scores`, en `tasks.append(task)` voegt een taak toe aan de lijst. `return tasks` geeft de lijst. Vervang de `...` door de voorwaarde: de score bij deze `task` is minstens `level`.

        De check roept `matched(CHESS_PROGRAM, 100)` aan, wat `["chess"]` moet geven, en `matched(CHATBOT, 100)`, wat `["translate", "write", "plan"]` moet geven. `CHESS_PROGRAM` en `CHATBOT` zijn `C.CHESS_PROGRAM` en `C.CHATBOT`; de getallen zijn van de course zelf. Daarna de andere systemen, andere niveaus en een lege dictionary. De afbeelding laat de zes systemen zien bij de zes taken, met de taken die je `matched` noemt.
        """),
        L.task("Voeg elke taak toe met een score van minstens het niveau."),
    ])
    return


@app.cell(hide_code=True)
def exercise_matched():
    box_matched = L.code_box("matched", lines=7)
    box_matched
    return (box_matched,)


@app.cell(hide_code=True)
def check_matched(box_matched):
    result_matched = L.check("matched", box_matched.value)
    result_matched
    return (result_matched,)


@app.cell(hide_code=True)
def hints_matched():
    L.hints(
        "matched",
        [
            "`scores[task]` is de score bij deze `task`, en `level` het niveau dat gehaald moet worden. Welke vergelijking na `if` geeft `True` als de score minstens het niveau is, het niveau zelf meegeteld?",
            "Reken het tweede geval met de hand uit: de chatbot scoort `110` bij vertalen, `105` bij schrijven en precies `100` bij plannen, en minder bij de andere taken. Welke van deze taken halen `100`?",
            "`        if ___:`",
        ],
        why="`scores[task] >= level` is `True` vanaf het niveau, dus telt een score van precies 100 mee: een geoefend mens haalt het niveau van een geoefend mens. Smalle systemen krijgen een korte lijst, en een algemeen systeem zou een lange lijst krijgen, wat de taken ook zijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_kind():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Smal, algemeen of super?

        `kind(scores, level)` geeft `"narrow"`, `"general"` of `"super"`. De course heeft een regel nodig, want niemand is het over een regel eens, en kiest deze: super als het systeem bij elke taak twee keer `level` haalt, algemeen als het systeem `level` haalt bij meer dan de helft van de taken, en anders smal. De `for` gaat langs elke `task`, en telt in `above` de taken op `level` of hoger, en in `far` de taken op twee keer `level` of hoger. `if far == len(scores)` geeft `"super"`. Vervang de `...` door de voorwaarde voor `"general"`: `above` is meer dan de helft van het aantal taken, `len(scores)`.

        De check roept `kind(CHATBOT, 100)` aan, wat `"narrow"` moet geven, en `kind(ROBOT, 100)`, wat `"general"` moet geven. `ROBOT` is `C.ROBOT`, een huishoudrobot die niet bestaat. Daarna de andere systemen, andere niveaus en andere dictionary's. De afbeelding laat de zes systemen zien met wat je `kind` geeft.
        """),
        L.task("Geef \"general\" als meer dan de helft van de taken het niveau haalt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_kind():
    box_kind = L.code_box("kind", lines=14)
    box_kind
    return (box_kind,)


@app.cell(hide_code=True)
def check_kind(box_kind):
    result_kind = L.check("kind", box_kind.value)
    result_kind
    return (result_kind,)


@app.cell(hide_code=True)
def hints_kind():
    L.hints(
        "kind",
        [
            "`above` is het aantal taken op het niveau, en `len(scores)` het aantal taken. Hoe schrijf je na `if` dat `above` meer is dan de helft van `len(scores)`? Vermenigvuldigen met `2` houdt breuken buiten de deur.",
            "Reken het eerste geval met de hand uit: de chatbot haalt het niveau bij `3` van de `6` taken. Is 3 meer dan de helft van 6?",
            "`    if ___:`",
        ],
        why="`above * 2 > len(scores)` is `True` als meer dan de helft van de taken op het niveau zit. De chatbot blijft met drie van de zes smal; met één taak meer zou de chatbot algemeen zijn. Een andere course zou de lijn ergens anders kunnen leggen, en daar gaat het om: AGI heeft geen definitie waarover iedereen het eens is, dus trekt elke test een eigen lijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_complete():
    mo.md(r"""
    ### Oefening 3. AI-complete

    Wat betekent het als je een probleem AI-complete noemt?
    """)
    return


@app.cell(hide_code=True)
def choice_complete_cell():
    choice_complete = L.choice(
        "complete",
        question="Sommige mensen noemen het begrijpen van elk verhaal AI-complete. Wat wordt daarmee bedoeld?",
        options={
            "hard": "Dat het het moeilijkste probleem van AI is",
            "solved": "Dat een AI het probleem al voltooid heeft",
            "right": "Dat je voor een oplossing algemene intelligentie op het niveau van een mens nodig hebt",
            "proof": "Dat wiskundigen bewezen hebben dat geen machine het ooit kan oplossen, zoals bij sommige problemen in de informatica",
        },
        correct="right",
        why={
            "right": "Goed: een AI-complete probleem zou menselijke intelligentie als geheel vragen, geen enkele speciale truc. Het woord is informeel: niemand bewijst het, en sommige voorbeelden van vroeger bleken makkelijker dan gedacht.",
            "hard": "Veel problemen zijn moeilijk zonder dat er een hele geest voor nodig is. Wat zou de oplossing van een AI-complete probleem vragen?",
            "solved": "Complete gaat hier over hoe moeilijk het probleem is, naar analogie van een woord uit de informatica, niet over af zijn. Wat zou de oplossing van zo'n probleem vragen?",
            "proof": "Het woord is informeel: niemand heeft een bewijs dat een probleem AI-complete is. Wat bedoelt iemand er dan mee?",
        },
    )
    choice_complete
    return (choice_complete,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl) verving Turing een vage vraag door een spel. In deze les zag je dezelfde zet terug: niemand is het eens over wat AGI is, dus stellen mensen tests voor, zoals de banentest van Nilsson en de koffietest. Je `matched` somde de taken op waarbij een systeem het niveau van mensen haalt, en je `kind` trok een lijn tussen smal en algemeen, met de chatbot er vlak naast. In *Levels of AGI: prestatie en algemeenheid* zie je een manier om systemen in een rooster met twee assen te plaatsen in plaats van op één lijn.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_complete, result_kind, result_matched):
    L.wrap_up(result_matched, result_kind, choice_complete)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
