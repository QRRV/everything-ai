# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-fast-frugal. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-fast-frugal", "nl")
    C = L.checks   # de take-the-best en de boom van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Kwijtraken weegt zwaarder: prospect theory](/course/open/cog-prospect-theory?lang=nl) en [Tabellen met pandas](/course/open/data-pandas?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_prospect():
    quick_prospect = L.choice(
        "quick-prospect",
        question="Hoe zwaar weegt 100 kwijtraken in prospect theory tegenover 100 winnen?",
        options={
            "same": "Even zwaar",
            "half": "Half zo zwaar",
            "right": "Ongeveer 2,25 keer zo zwaar",
            "expected": "Precies zo zwaar als de verwachtingswaarde zegt, omdat even grote winst en even groot kwijtraken tegen elkaar wegvallen",
        },
        correct="right",
        why={
            "right": "Goed: Tversky en Kahneman maten een loss aversion van 2,25. Mensen wegen niet alles zoals een regel van verwachtingswaarde dat zou doen; in deze les zie je dat een eenvoudige regel toch goed kan kiezen.",
            "same": "Zo werkt de verwachtingswaarde. Welke factor maten Tversky en Kahneman voor kwijtraken? Zie [Kwijtraken weegt zwaarder: prospect theory](/course/open/cog-prospect-theory?lang=nl).",
            "half": "Kwijtraken weegt zwaarder dan winnen, niet lichter. Met welke factor? Zie [Kwijtraken weegt zwaarder: prospect theory](/course/open/cog-prospect-theory?lang=nl).",
            "expected": "De verwachtingswaarde behandelt de twee gelijk, en mensen doen dat niet. Welke factor maten Tversky en Kahneman voor kwijtraken? Zie [Kwijtraken weegt zwaarder: prospect theory](/course/open/cog-prospect-theory?lang=nl).",
        },
    )
    quick_prospect
    return (quick_prospect,)


@app.cell(hide_code=True)
def quick_check_pandas():
    quick_pandas = L.choice(
        "quick-pandas",
        question="`towns` is een DataFrame met een kolom `eredivisie` van 0 en 1. Wat geeft `towns[towns[\"eredivisie\"] == 1]`?",
        options={
            "column": "De kolom `eredivisie`",
            "right": "De rijen waarin `eredivisie` 1 is, met alle kolommen",
            "mask": "`True` of `False` voor elke rij",
            "count": "Het aantal rijen waarin `eredivisie` 1 is, omdat een mask tussen vierkante haken telt hoeveel rijen overblijven",
        },
        correct="right",
        why={
            "right": "Goed: het mask tussen de vierkante haken houdt hele rijen over. In deze les houd je zo de rijen van twee gemeenten over.",
            "column": "Eén kolom krijg je met de naam tussen de vierkante haken. Wat houdt een mask daartussen over? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
            "mask": "Dat geeft `towns[\"eredivisie\"] == 1` alleen. Wat gebeurt er als dat mask tussen de vierkante haken van de DataFrame staat? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
            "count": "Een mask telt niet; het houdt rijen over. Hoe krijg je dan het aantal rijen? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
        },
    )
    quick_pandas
    return (quick_pandas,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Artsen, piloten en brandweermensen beslissen vaak snel, met slechts een deel van de informatie. *Heuristieken en biases* zag zulke vuistregels als bronnen van fouten. Een andere kijk zegt dat een eenvoudige regel die de meeste informatie negeert even goed kan voorspellen als een model dat alles weegt, en bij nieuwe gevallen soms beter. Voor AI telt dat net zo. Een model dat de data nauw volgt doet het bij nieuwe data soms slechter dan een eenvoudiger model. Een arts kan een korte regel zelf volgen en nakijken, en vertrouwt zo'n regel makkelijker. In deze les leer je ecologische rationaliteit, take-the-best en fast-and-frugal trees kennen. Met Python schrijf je take-the-best voor de vraag welke van twee Nederlandse gemeenten meer inwoners heeft, en de fast-and-frugal tree van een ziekenhuis.

    **Een voorbeeld uit het dagelijks leven.** Je kiest in een onbekende stad het restaurant waar mensen zitten en stopt dan met zoeken, in plaats van elke menukaart en elke recensie te lezen.
    """)
    return


@app.cell(hide_code=True)
def predict_new():
    guess_new = L.guess(
        "new",
        question="Twee methodes leren van 16 van de 32 grootste Nederlandse gemeenten welke aanwijzingen bij veel inwoners horen: take-the-best, met één aanwijzing tegelijk, en een model dat alle vier de aanwijzingen weegt. Daarna kiezen beide bij paren van de andere 16 welke gemeente meer inwoners heeft. Welke van de twee kiest vaker goed? Antwoord voordat je erover nadenkt.",
        options={
            "weights": "Het model dat alle aanwijzingen weegt, met grote voorsprong",
            "right": "Take-the-best",
            "same": "Allebei precies even vaak",
            "coin": "Geen van beide doet het beter dan een munt, omdat 16 gemeenten te weinig zijn om iets van te leren",
        },
        reveal="**Take-the-best.** In de eigen berekening van deze les, gemiddeld over 200 willekeurige splitsingen van de gemeenten, koos take-the-best bij 67,7% van de paren van de andere 16 goed, en het model dat alle aanwijzingen weegt bij 62,0%. Ook bij Duitse steden vergeleken Gerd Gigerenzer en Daniel Goldstein zulke methodes. Tot verrassing van de twee onderzoekers koos take-the-best daar even vaak goed als elke andere methode, en vaker dan sommige.",
    )
    guess_new
    return (guess_new,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Welke stad is groter?** In 1996 stelden de psychologen Gerd Gigerenzer en Daniel Goldstein vragen als: welke stad heeft meer inwoners, Hamburg of Keulen? De omgeving bestond uit de 83 Duitse steden met meer dan 100.000 inwoners na de hereniging van Duitsland, met het aantal inwoners als doelvariabele. Dat geeft 3.403 paren. Het aantal inwoners kent iemand zelden, wel vaak een paar aanwijzingen: of een stad de hoofdstad van het land is, een team in de hoogste voetbalcompetitie heeft, of een universiteit. De validiteit van een aanwijzing is hoe vaak de aanwijzing naar de grotere stad wijst, geteld over de paren waarin de ene stad de aanwijzing heeft en de andere niet: 100% voor de hoofdstad van het land, 87% voor een voetbalteam en 71% voor een universiteit.

        **Neem de beste, negeer de rest.** De heuristiek van de twee, **take-the-best**, volgt het motto *take the best, ignore the rest*: bekijk de aanwijzingen van de hoogste validiteit naar de laagste, en stop zodra een aanwijzing verschil maakt. Kies de stad met de aanwijzing; maakt geen enkele aanwijzing verschil, kies dan willekeurig. Er wordt niets opgeteld: één goede reden beslist. Gigerenzer en Goldstein vergeleken take-the-best met methodes die alle aanwijzingen wegen, zoals een meervoudige regressie, een lineaire regressie op alle aanwijzingen tegelijk. Gemiddeld over de tests van de twee koos take-the-best bij 65,8% van de paren goed, de regressie bij 65,7%, en het tellen van de aanwijzingen van elke stad (tallying) bij 65,6%.

        **De 32 grootste Nederlandse gemeenten.** Deze les gebruikt een eigen versie: de 32 Nederlandse gemeenten met meer dan 100.000 inwoners op 1 januari 2025, van het Centraal Bureau voor de Statistiek (CBS). Dat geeft 496 paren, met vier aanwijzingen: de hoofdstad van het land (alleen Amsterdam, validiteit 100%), een club in de Eredivisie van 2024-25 (77,3%), de zetel van een universiteit (75,3%) en een provinciehoofdstad (65,2%). Over alle paren van de 32 kiest take-the-best bij 70,5% van de paren goed, het tellen van de aanwijzingen bij 70,2%, en een lineaire regressie op de vier aanwijzingen bij 71,1%. Die regressie is afgesteld op dezelfde 32 gemeenten. Take-the-best bekijkt gemiddeld 2,73 van de 4 aanwijzingen per paar. De afbeelding volgt take-the-best bij Breda en Haarlem.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Afstellen en voorspellen.** Goed kiezen tussen nieuwe gevallen is moeilijker dan tussen de gevallen waarop een model is afgesteld. Gigerenzer en Henry Brighton (2009) beschrijven 20 studies van Czerlinski en collega's (1999), waarin het model op de ene helft van de data werd afgesteld en op de andere helft getest. Gemiddeld over alle datasets voorspelde het tellen van aanwijzingen beter dan meervoudige regressie, en de regressie paste zich te sterk aan de data aan. De zwaartes volgen ook toevallige patronen van de helft waarop de regressie is afgesteld; daarover gaat een latere les, *Overfitting en underfitting*. Take-the-best bekeek gemiddeld slechts 2,4 aanwijzingen, en één goede reden gaf vaker een goede conclusie dan meervoudige regressie of het tellen van aanwijzingen. De Nederlandse gemeenten laten hetzelfde patroon zien. Bij afstellen op 16 en testen op de andere 16 kiest de lineaire regressie gemiddeld over 200 willekeurige splitsingen bij 62,0% van de paren goed, take-the-best bij 67,7% en het tellen bij 70,2%.

        **Ecologische rationaliteit.** Gigerenzer en Goldstein gaan uit van Herbert Simon. Volgens Simon moeten systemen die informatie verwerken meestal satisficen in plaats van optimaliseren: stoppen bij de eerste optie die goed genoeg is. De twee benadrukken dat de begrensde rationaliteit van Simon twee kanten heeft, een cognitieve en een ecologische. Begrensde rationaliteit is zo goed mogelijk kiezen binnen grenzen aan tijd, geheugen en informatie. Gigerenzer en Brighton voegen toe: heuristieken zijn efficiënte denkprocessen die informatie negeren. De studie van **ecologische rationaliteit** onderzoekt in welke omgevingen een strategie slaagt of faalt, en waarom. Volgens de twee is de rationaliteit van heuristieken daarmee ecologisch, niet logisch. In de eigen lezing van deze les past take-the-best bij een omgeving waarin de beste aanwijzing veel beter is dan de rest. Wegen meerdere zwakkere aanwijzingen samen vaak zwaarder, dan werkt optellen beter.

        **Een boom in het ziekenhuis.** Green en Mehr (1997) onderzochten hoe artsen in een plattelandsziekenhuis met 100 bedden 292 patiënten met een vermoedelijk acuut ischemisch hartprobleem, een hartaanval of de dreiging daarvan, naar de hartbewaking (coronary care unit, CCU) of naar een gewoon bed op een verpleegafdeling stuurden. Een voorspellend instrument voor hartziekte berekende voor de artsen een kans uit meerdere factoren. Ook de eenvoudige regel van Green en Mehr heet take the best: positief als de patiënt (1) veranderingen in het ST-segment heeft, of (2) pijn op de borst als hoofdklacht, en in dat tweede geval nog één andere factor. ST-veranderingen zijn een teken op het ECG, de lijn van de elektrische activiteit van het hart. Geschreven als drie vragen met elk een uitgang is de regel een **fast-and-frugal tree**. Typerend voor fast-and-frugal trees is dat minstens één mogelijk antwoord op elke vraag naar een uitgang leidt. Green en Mehr vonden dat een expliciete berekening van kansen niet nodig was om beslissingen te veranderen, en concludeerden dat het aanleren van eenvoudige beslisstrategieën onnodig gebruik van de CCU zou kunnen terugdringen.
        """),
        mo.Html(C.tree_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **ecologische rationaliteit** | ee-koo-LOO-gie-se raa-sjoo-naa-lie-TEIT | de opvatting dat de kwaliteit van een beslisstrategie afhangt van de omgeving waarin je de strategie gebruikt: een eenvoudige heuristiek die informatie negeert kan de betere keuze zijn als de opbouw van de heuristiek past bij de opbouw van de omgeving | — |
        | **take-the-best** | teek-dhe-BEST | een heuristiek om te kiezen welke van twee opties ergens meer van heeft: je bekijkt ja-of-nee-aanwijzingen één voor één van de meest betrouwbare naar de minst betrouwbare, je stopt bij de eerste aanwijzing waarin de twee verschillen en je kiest de optie met de aanwijzing; verschilt geen enkele aanwijzing, dan gok je | `take_the_best(a, b)` |
        | **fast-and-frugal tree** | fast-end-FROE-gul TRIE | een regel voor een beslissing met één ja-of-nee-vraag tegelijk en een uitgang bij elke vraag: minstens één antwoord op elke vraag eindigt in een beslissing, zodat de regel stopt zodra dat kan | `place(st, pain, other)` |
        """),
        L.watch_out("Minder is niet altijd meer. Gigerenzer en Brighton schrijven dat *less-is-more* niet betekent dat je het beter doet naarmate je minder informatie gebruikt. Het hangt van de omgeving af welke methode wint: bij de nieuwe Nederlandse gemeenten doet tellen het best, en in de 20 studies deed take-the-best dat."),
        L.watch_out("Validiteit is hier een eigenschap van een aanwijzing: hoe vaak de aanwijzing de goede kant op wijst als de aanwijzing verschilt. In onderzoeksmethoden betekent validiteit of een meting meet wat de meting hoort te meten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om met take-the-best te kiezen welke van twee ergens meer van heeft:

    1. Kies ja-of-nee-aanwijzingen, en een verzameling gevallen met een bekend antwoord.
    2. Tel voor elke aanwijzing, over de paren waarin de aanwijzing verschilt, hoe vaak de kant met de aanwijzing meer heeft: dat deel is de validiteit.
    3. Zet de aanwijzingen op volgorde, van de hoogste validiteit naar de laagste.
    4. Bekijk bij een nieuw paar de aanwijzingen in deze volgorde, en stop bij de eerste waarin de twee verschillen.
    5. Kies de kant met de aanwijzing; verschilt geen enkele aanwijzing, dan gok je.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 tot en met 5 van het recept voor Breda en Haarlem, met de tabel van de 32 gemeenten in `data/dutch-municipalities-2025.csv`. De lijst `cues` bevat de vier aanwijzingen in volgorde van validiteit, en `iloc[0]` pakt de ene rij die een mask overhoudt. De loop stopt met `break` bij de eerste aanwijzing die verschilt, en de laatste regel print het aantal inwoners, om de keuze na te kijken. Voer de cel uit.
    """)
    return


@app.cell
def example_towns():
    import pandas as pd

    towns = pd.read_csv("data/dutch-municipalities-2025.csv")
    print(towns.shape)
    cues = ["national_capital", "eredivisie", "university", "provincial_capital"]
    breda = towns[towns["municipality"] == "Breda"].iloc[0]
    haarlem = towns[towns["municipality"] == "Haarlem"].iloc[0]
    for cue in cues:
        print(cue, breda[cue], haarlem[cue])
        if breda[cue] != haarlem[cue]:
            break
    print(breda["population"], haarlem["population"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De tabel heeft 32 rijen en 7 kolommen, `(32, 7)`. De eerste aanwijzing is voor beide gelijk, `0` en `0`, dus gaat de loop door. Bij de tweede heeft Breda een club in de Eredivisie en Haarlem niet, dus stopt take-the-best en kiest Breda, zonder naar de laatste twee aanwijzingen te kijken. Breda heeft `188779` inwoners en Haarlem `168743`: de keuze is goed. Tellen zou voor elk één aanwijzing vinden, de club voor Breda en de provinciehoofdstad voor Haarlem, en gokken. In Oefening 1 schrijf je take-the-best als functie.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_ttb():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Take-the-best

        `take_the_best(a, b)` krijgt de aanwijzingen van twee gemeenten als lijsten `a` en `b` van 0 en 1, in volgorde van validiteit. De functie geeft `"a"` of `"b"` terug voor de gemeente die take-the-best kiest, of `"guess"` als geen enkele aanwijzing verschilt. De `for`-loop gaat langs de plaatsen `i` van de aanwijzingen, met `range` en `len`, en de eerste `if` stopt als `a` de aanwijzing heeft en `b` niet. Vervang de `...` door de test die stopt voor `b`.

        De check roept `take_the_best([0, 0, 0, 1], [0, 1, 0, 0])` aan, Haarlem tegen Breda, wat `"b"` moet geven, `take_the_best([0, 1, 1, 0], [0, 1, 0, 1])`, Tilburg tegen Zwolle, wat `"a"` moet geven, en `take_the_best([0, 1, 1, 1], [0, 1, 1, 1])`, Utrecht tegen Groningen, wat `"guess"` moet geven. Daarna andere lijsten, sommige met meer of minder aanwijzingen. De afbeelding laat je functie los op alle paren van de 32 gemeenten en op nieuwe gemeenten, naast tellen en het wegen van alle aanwijzingen.
        """),
        L.task("Schrijf de test die stopt voor b."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ttb():
    box_ttb = L.code_box("ttb", lines=8)
    box_ttb
    return (box_ttb,)


@app.cell(hide_code=True)
def check_ttb(box_ttb):
    result_ttb = L.check("ttb", box_ttb.value)
    result_ttb
    return (result_ttb,)


@app.cell(hide_code=True)
def hints_ttb():
    L.hints(
        "ttb",
        [
            "Take-the-best stopt voor `b` als `b` de aanwijzing heeft en `a` niet. Met aanwijzingen van 0 en 1 vergelijk je `b[i]` met `a[i]`, de twee waarden op plaats `i`, zoals de eerste `if` dat voor `a` doet.",
            "Reken de tweede aanroep na: op plaats 0 zijn beide waarden 0, en op plaats 1 zijn beide 1, dus gaat de functie door; op plaats 2 heeft `a` een 1 en `b` een 0, en de eerste `if` geeft `\"a\"` terug. De tweede `if` moet alleen waar zijn als de twee waarden andersom zijn.",
            "`        if ___:`",
        ],
        why="`b[i] > a[i]` is alleen waar als `b` de aanwijzing heeft en `a` niet: dan verschilt de aanwijzing, en stopt take-the-best en kiest `b`. Zijn de twee waarden gelijk, dan gaat de loop door naar de volgende aanwijzing.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De boom van de hartbewaking

        `place(st, pain, other)` volgt de boom van Green en Mehr voor één patiënt. `st` is 1 als het ECG ST-veranderingen laat zien, `pain` is 1 als pijn op de borst de hoofdklacht is, en `other` is 1 als er minstens één andere factor is; anders is elk 0. De functie geeft `"ccu"` terug voor de hartbewaking of `"bed"` voor een gewoon bed. De eerste en de derde vraag staan er al. Vervang de `...` door de voorwaarde van de tweede uitgang.

        De check roept `place(1, 0, 0)` aan, wat `"ccu"` moet geven, `place(0, 1, 1)`, wat `"ccu"` moet geven, en `place(0, 1, 0)`, wat `"bed"` moet geven. Daarna de andere soorten patiënten. De afbeelding laat voor alle 8 soorten zien waar je boom de patiënt heen stuurt.
        """),
        L.task("Schrijf de voorwaarde van de tweede uitgang."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=9)
    box_place
    return (box_place,)


@app.cell(hide_code=True)
def check_place(box_place):
    result_place = L.check("place", box_place.value)
    result_place
    return (result_place,)


@app.cell(hide_code=True)
def hints_place():
    L.hints(
        "place",
        [
            "De tweede vraag van de boom is of pijn op de borst de hoofdklacht is. Bij het antwoord nee gaat de patiënt meteen naar een gewoon bed. `pain` is 1 voor ja en 0 voor nee. Schrijf de voorwaarde met `pain`.",
            "Reken de derde aanroep na, `place(0, 1, 0)`: geen ST-veranderingen, dus stuurt de eerste vraag de patiënt door; pijn op de borst, dus stuurt de tweede vraag de patiënt ook door; geen andere factor, dus geeft de laatste regel `\"bed\"` terug.",
            "`    if ___:`",
        ],
        why="`pain == 0` is waar bij een patiënt zonder pijn op de borst als hoofdklacht: dat antwoord is een eigen uitgang, naar een gewoon bed, wat de andere factoren ook zijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_where():
    mo.md(r"""
    ### Oefening 3. Waar take-the-best past

    Gebruik het idee van ecologische rationaliteit voor de aanwijzingen zelf.
    """)
    return


@app.cell(hide_code=True)
def choice_where_cell():
    choice_where = L.choice(
        "where",
        question="In welke omgeving verwacht je dat take-the-best het slechtst doet tegenover een model dat alle aanwijzingen weegt?",
        options={
            "few": "Als er weinig gevallen zijn om de zwaartes op af te stellen",
            "right": "Als de aanwijzingen ongeveer even goed zijn, en twee zwakkere samen vaak zwaarder wegen dan de beste",
            "fast": "Als een beslissing snel genomen moet worden",
            "spread": "Als één aanwijzing veel beter is dan alle andere, en de zwakkere aanwijzingen zelden de andere kant op wijzen als de beste verschilt, ook samen niet",
        },
        correct="right",
        why={
            "right": "Goed: take-the-best stopt bij de eerste aanwijzing die verschilt, en ziet zo nooit twee zwakkere aanwijzingen die de andere kant op wijzen. Zijn de aanwijzingen ongeveer even goed, dan werkt optellen beter; steekt één aanwijzing erboven uit, dan kost stoppen weinig. Dat is ecologische rationaliteit: de vraag is waar een strategie past.",
            "few": "Bij weinig gevallen volgen de zwaartes van een model toevallige patronen, zoals bij de 16 gemeenten van deze les, en doet een eenvoudige regel weinig onder voor het model. Waar kost stoppen bij één aanwijzing het meest?",
            "fast": "Weinig tijd pleit voor een regel die vroeg stopt; dat zegt niets over hoe vaak de keuzes goed zijn. Waar kost stoppen bij één aanwijzing het meest?",
            "spread": "Dan is de beste aanwijzing bijna altijd goed, en bekijkt take-the-best juist de beste aanwijzing als eerste. Waar kost stoppen bij één aanwijzing het meest?",
        },
    )
    choice_where
    return (choice_where,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Kwijtraken weegt zwaarder: prospect theory](/course/open/cog-prospect-theory?lang=nl) weken mensen af van de regel van de verwachtingswaarde; deze les vraagt waar een eenvoudige regel het betere gereedschap is. Met [Tabellen met pandas](/course/open/data-pandas?lang=nl) las je de tabel van de gemeenten en hield je met een mask de rijen van Breda en Haarlem over. *Heuristieken en biases* liet heuristieken zien als bronnen van fouten, en *Overfitting en underfitting* legt uit waarom de zwaartes van een model toeval kunnen volgen. In *Geheugensystemen: van een moment tot een leven lang* zie je hoe mensen kennis bewaren, de aanwijzingen van deze les inbegrepen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_where, result_place, result_ttb):
    L.wrap_up(result_ttb, result_place, choice_where)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
