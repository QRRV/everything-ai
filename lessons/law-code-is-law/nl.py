# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-code-is-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-code-is-law", "nl")
    C = L.checks   # cost, share en overblocked, de boete, de kans, de prijs, de schaamte, de gebruikers, de opdrachten, de verboden woorden en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_version():
    quick_version = L.choice(
        "quick-version",
        question="Het volgen van de EU-regels buiten de EU kostte de verzonnen vertaalapp 16 miljoen euro per jaar, en een tweede versie 20 miljoen. Wat deed de app?",
        options={
            "two": "Twee versies houden",
            "right": "Eén versie die overal de EU-regels volgt",
            "leave": "De EU overslaan",
            "law": "Eerst andere landen vragen om de EU-regels over te nemen, zodat de app ook de 16 miljoen euro kon besparen",
        },
        correct="right",
        why={
            "right": "Goed: één versie kostte 16 miljoen euro per jaar, minder dan de 20 miljoen van een tweede versie, zodat 80 miljoen gebruikers buiten de EU de EU-regels kregen. Stuurt alleen de wet wat mensen en bedrijven doen?",
            "two": "Twee versies zouden 20 miljoen euro per jaar kosten, meer dan de 16 miljoen euro van de EU-regels buiten de EU. Wat is dan goedkoper? Zie [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl).",
            "leave": "De EU overslaan is de derde uitweg, zoals Meta in 2024 deed met een model; voor de app, met 40 miljoen gebruikers in de EU, was één versie goedkoper. Welke versie? Zie [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl).",
            "law": "Het bedrijf had geen andere landen nodig: één versie die overal de EU-regels volgt was al goedkoper. Wat deed de app? Zie [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl).",
        },
    )
    quick_version
    return (quick_version,)


@app.cell(hide_code=True)
def quick_check_conditions():
    quick_conditions = L.choice(
        "quick-conditions",
        question="Welke hiervan is een voorwaarde van Bradford voor het Brussel-effect?",
        options={
            "money": "Regels over geld",
            "weak": "Zelden gehandhaafde regels",
            "right": "Inelastische doelen, zoals de kopers op een markt",
            "treaty": "Een verdrag dat bedrijven in het buitenland verplicht de EU-regels te volgen, getekend door elk land dat handel drijft met de EU",
        },
        correct="right",
        why={
            "right": "Goed: kopers op een markt kunnen niet weg van de regels van de markt, en geld kan naar een ander land. Volgen bedrijven een regel overal, dan bereikt de regel mensen ver van Brussel; wat reikt er nog zo ver?",
            "money": "Geld is een elastisch doel: geld kan naar een ander land, zodat een regel over geld zich minder makkelijk verspreidt. Welke doelen blijven? Zie [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl).",
            "weak": "Bradford noemt de capaciteit om regels te maken en te handhaven, en strenge regels, onder de voorwaarden. En de doelen? Zie [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl).",
            "treaty": "Het Brussel-effect heeft geen verdrag nodig: bedrijven kiezen zelf om de EU-regels elders te volgen, en landen kiezen zelf om de regels over te nemen. Welke voorwaarde is het dan? Zie [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl).",
        },
    )
    quick_conditions
    return (quick_conditions,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Wetten als de AI Act sturen wat bedrijven en mensen met AI doen. Toch wordt veel van wat je met een AI-systeem wel en niet kunt al beslist voordat een wet iets te zeggen krijgt: door de code. Een chatbot weigert een opdracht, een beeldgenerator blokkeert een woord, een app biedt alleen de keuzes waar de makers aan dachten. Zie je code als een van vier krachten die gedrag sturen, dan kun je per kracht vragen wat de kracht kost, wie erdoor tegengehouden wordt en wie beslist hoe de kracht werkt. In deze les reken je uit wat een boete waard is als weinig mensen gepakt worden, hoeveel mensen een weigering in de code tegenhoudt, en welke onschuldige opdrachten een woordfilter blokkeert.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een straat waar kinderen spelen. Een bord met een maximumsnelheid werkt alleen als bestuurders zich eraan houden of als de politie controleert, en de politie is er zelden. Een verkeersdrempel remt elke auto af, elke keer, zonder dat iemand kijkt, en vraagt niet waarom een bestuurder haast heeft. Volgens Lawrence Lessig hebben verkeersdrempels hetzelfde doel als een maximumsnelheid of een norm tegen te hard rijden; alleen werken drempels door de architectuur te veranderen.
    """)
    return


@app.cell(hide_code=True)
def predict_scunthorpe():
    guess_scunthorpe = L.guess(
        "scunthorpe",
        question="In april 1996 probeerde iemand uit het Engelse stadje Scunthorpe zich aan te melden bij de onlinedienst AOL. AOL gebruikte een filter tegen onfatsoenlijke woorden. Wat gebeurde er? Antwoord voordat je verder leest.",
        options={
            "right": "Het filter weigerde de naam van de stad",
            "proof": "AOL vroeg om een bewijs van adres",
            "fine": "Het aanmelden ging zonder problemen",
            "abroad": "AOL weigerde iedereen van buiten de VS, omdat het filter alleen Amerikaans Engels kende en Britse woorden niet kon beoordelen",
        },
        reveal="**Het filter weigerde de stad.** Volgens een bericht in The RISKS Digest van 25 april 1996 vulde de gebruiker de woonplaats Scunthorpe in, en het aanmeldprogramma van AOL met een filter tegen onfatsoenlijke woorden accepteerde de combinatie niet. In de naam van de stad zit een grof woord verstopt, en het filter keek alleen naar de letters, niet naar de betekenis. De gebruiker kon zich aanmelden door de stad als Sconthorpe te typen. Zo'n woordfilter is code die voor iedereen tegelijk beslist, en in Oefening 3 tel je wat zo'n filter zonder reden blokkeert.",
    )
    guess_scunthorpe
    return (guess_scunthorpe,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vier krachten.** In het artikel "The Law of the Horse" uit 1999 schreef de jurist Lawrence Lessig dat gedrag geregeld wordt door vier soorten beperkingen. De wet beveelt mensen zich op een bepaalde manier te gedragen en dreigt met straf als mensen niet gehoorzamen. Sociale normen, de ongeschreven regels van een groep, werken bijna net zo: ook normen dreigen met straf achteraf, en een gemeenschap handhaaft de normen, geen regering. Markten regelen via de prijs. En met architectuur bedoelt Lessig de fysieke wereld zoals je de wereld aantreft, ook als iemand de wereld al zo gemaakt heeft. Volgens Lessig regelen de vier samen. De **vier modaliteiten** zijn de vier krachten die volgens Lawrence Lessig regelen wat mensen doen: de wet, sociale normen, de markt en architectuur. In het boek *Code: Version 2.0* uit 2006 tekent Lessig een stip voor iedereen die geregeld wordt: de wet, sociale normen, de markt en architectuur regelen samen het zielige stipje, en de regulering van het stipje is de som van de vier beperkingen. Een boete telt alleen voor zover mensen gepakt worden, zodat in de verzonnen wet van de course een boete van 200 euro met een kans van 2 op 100 om gepakt te worden minder telt dan het volle bedrag. In Oefening 1 geeft `cost(fine, chance, price, shame)` wat een daad kost onder de wet, de markt en de normen samen.
        """),
        mo.md(r"""
        **Code is law.** Lessig zag dat de architectuur op internet software is: de code, ofwel de software en hardware van cyberspace, legt beperkingen op aan wat je kunt doen. *Code: Version 2.0* vat het samen in drie woorden: "code is law". **Code is law** is het idee van Lawrence Lessig dat de code van software regelt wat mensen kunnen doen, net als een wet, omdat de code bepaalt wat er mogelijk is. Wet en normen straffen achteraf, en alleen als iemand gepakt wordt; code werkt al voordat iemand iets doet, voor iedereen, en niemand hoeft gepakt te worden. In een voetnoot uit 1999 schrijft Lessig dat er geen beperking vooraf of straf achteraf nodig is om iemand ervan te weerhouden door een bakstenen muur te lopen. AI-systemen hebben zulke muren. Over GPT-4 schreef OpenAI dat de aanpak onder meer bestaat uit het model trainen om bepaalde opdrachten te weigeren, naast toezicht op overtredingen van de gebruiksregels. In de course is `possible` `True` als de verzonnen beeldgenerator een afbeelding maakt, en `False` als de code van de generator weigert. In Oefening 2 geeft `share(benefits, cost, possible)` het deel van de gebruikers dat toch doorgaat.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Grof, en door iemand gekozen.** Een muur houdt iedereen tegen, ook iemand met een goede reden om erdoor te gaan. Het filter van Scunthorpe keek naar letters en niet naar betekenis. Een rechter kan wegen wat een opdracht betekent, alleen komt een rechter pas achteraf, bij de paar gevallen die tot een rechtbank komen. Code heeft ook auteurs. In Harvard Magazine schreef Lessig in 2000 dat mensen de code schrijven, en dat de keuze tussen code en wet een keuze over waarden wordt. Wie een filter schrijft beslist welke woorden het filter verbiedt, en de mensen die het filter blokkeert kunnen de regel vaak niet zien of er bezwaar tegen maken. In de course bevat een dictionary opdrachten aan de beeldgenerator, met `True` voor een opdracht die de course schadelijk vindt en `False` voor een onschuldige opdracht. In Oefening 3 geeft `overblocked(requests, words)` de onschuldige opdrachten die een filter van verboden woorden blokkeert.
        """),
        mo.md(r"""
        **De wet kan code sturen.** Een wetgever kan ook via een andere kracht werken. Volgens Lessig wordt architectuur een instrument van de wet als de wet zelf minder zou bereiken. Artikel 25 van de AVG, de Europese wet over persoonsgegevens en privacy, vraagt om gegevensbescherming door ontwerp: de verwerkingsverantwoordelijke moet passende technische en organisatorische maatregelen nemen, zodat standaard alleen de voor elk doel noodzakelijke persoonsgegevens verwerkt worden. En volgens artikel 50, lid 2, van de AI Act moeten aanbieders van AI-systemen die synthetische audio, beelden, video of tekst maken zorgen dat de uitvoer in een machineleesbaar formaat gemarkeerd wordt en als kunstmatig gemaakt of gemanipuleerd te herkennen is. De regel geldt vanaf 2 augustus 2026; systemen die al eerder op de markt waren kregen van de Digital Omnibus over AI tot 2 december 2026. Oefening 4 vraagt via welke van de vier krachten zo'n regel werkt.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **vier modaliteiten** | VEER moo-daa-lie-TEI-tun | de vier krachten die volgens Lawrence Lessig regelen wat mensen doen: de wet, sociale normen, de markt en architectuur | `cost(fine, chance, price, shame)` |
        | **code is law** | KOOD iz LOO | het idee van Lawrence Lessig dat de code van software regelt wat mensen kunnen doen, net als een wet, omdat de code bepaalt wat er mogelijk is | `possible` |
        """),
        L.watch_out("In deze les is een norm een sociale norm: een ongeschreven regel van een groep, zoals de andere passagiers om toestemming vragen voordat je in een auto een sigaret opsteekt, het voorbeeld van Lessig zelf. In de wiskunde is een norm iets anders: de lengte van een vector. De twee delen een naam, geen betekenis."),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 2 december 2026 bij stonden, met de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. De beeldgenerator, de gebruikers, de boete, de kans om gepakt te worden, de prijs, de schaamte, de opdrachten en de verboden woorden zijn verzonnen door de course; echte mensen wegen een boete zelden zo netjes af, en een echt filter is meer dan een lijst woorden."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zie je hoe gedrag gestuurd wordt, en door wie:

    1. Noem de vier krachten op het gedrag: welke wet, welke sociale normen, welke prijs en welke architectuur, in software de code.
    2. Vraag bij wet en normen hoe vaak de kracht toeslaat: een boete telt alleen voor zover mensen gepakt worden, en afkeuring alleen waar anderen het zien.
    3. Vraag bij de code wie erdoor tegengehouden wordt: iedereen, tegelijk en zonder dat iemand gepakt wordt, ook mensen met een goede reden.
    4. Vraag wie de code schrijft en wie de code kan controleren, en of een wet de code stuurt, zoals de AI Act doet bij het markeren van wat AI maakt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.FINE` is de verzonnen boete voor een nepnieuwsfoto, in euro, `C.CHANCE` de kans dat een maker gepakt wordt, `C.PRICE` wat de verzonnen beeldgenerator vraagt voor een afbeelding, en `C.SHAME` wat de afkeuring van anderen een maker kost, uitgedrukt in euro. `C.BENEFITS` bevat wat het maken van de nepfoto elk van tien verzonnen gebruikers waard is, in euro. Voer de cel uit.
    """)
    return


@app.cell
def example_fine():
    print(C.FINE, C.CHANCE, C.PRICE, C.SHAME)
    print(C.BENEFITS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Bij een kans van 2 op 100 om gepakt te worden telt een boete van 200 euro voor 200 × 0,02 = 4 euro. Met de prijs van 1 euro en de schaamte van 3 kost het maken van de nepfoto een maker 4 + 1 + 3 = 8 euro. Voor vijf van de tien gebruikers is de foto meer dan 8 euro waard: 9, 10, 14, 25 en 40. Zonder de wet zou de foto 4 euro kosten, en zouden zeven gebruikers de foto maken, zodat de boete er twee tegenhoudt. Bij een kans van 10 op 100 telt de boete voor 20 euro. In Oefening 1 reken je uit wat de foto kost, in Oefening 2 hoeveel gebruikers de foto toch maken, en in Oefening 3 wat een woordfilter zonder reden blokkeert.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat een nepfoto kost

        `cost(fine, chance, price, shame)` geeft wat het maken van de nepfoto een maker kost, in euro, onder drie van de vier krachten. `fine` is de boete in euro, `chance` de kans om gepakt te worden, van 0 tot 1, `price` wat de generator vraagt voor een afbeelding, en `shame` wat de afkeuring van anderen de maker kost. `law`, `market` en `norms` bevatten wat elke kracht kost, en de laatste regel telt de drie op. Een boete telt alleen voor zover makers gepakt worden: bij een kans van 0,5 verwacht een maker de helft van de boete te betalen. Vervang de `...` door wat de wet kost.

        De check roept `cost(10, 1, 2, 3)` aan, en dat moet `15` geven. Daarna `cost(0, 1, 5, 0)`, dat `5` moet geven, en `cost(4, 1, 0, 1)`, dat `5` moet geven. Daarna meer gevallen, met de verzonnen wet en kansen onder 1 erbij.
        """),
        L.task("Laat de wet het deel van de boete kosten dat een maker verwacht te betalen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("cost", lines=6)
    box_cost
    return (box_cost,)


@app.cell(hide_code=True)
def check_cost(box_cost):
    result_cost = L.check("cost", box_cost.value)
    result_cost
    return (result_cost,)


@app.cell(hide_code=True)
def hints_cost():
    L.hints(
        "cost",
        [
            "`fine` is de boete in euro, en `chance` de kans om gepakt te worden, van 0 tot 1. `law` is wat de wet een maker gemiddeld kost. Hoe krijg je het deel van de boete dat een maker verwacht te betalen?",
            "Controleer met de hand met `cost(100, 0.5, 0, 0)`: de helft van de makers wordt gepakt, zodat een maker de helft van de boete van 100 euro verwacht te betalen, en de prijs en de schaamte zijn 0. De check verwacht dus `50`.",
            "`    law = ___ * ___`",
        ],
        why="`fine * chance` geeft het deel van de boete dat een maker verwacht te betalen. De check laat eerst gevallen zien waarin elke maker gepakt wordt, zodat `fine` alleen pas bij de andere gevallen fout gaat, zoals bij de verzonnen wet: daar worden 2 op de 100 makers gepakt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie de foto toch maakt

        `share(benefits, cost, possible)` geeft het deel van de gebruikers dat de foto maakt, als getal van 0 tot 1. `benefits` is een lijst met wat de foto elke gebruiker waard is, in euro, zoals `C.BENEFITS`; `cost` is wat de foto een gebruiker kost, de uitkomst van een `cost` als de jouwe; en `possible` is `True` als de generator de foto maakt en `False` als de code van de generator weigert. De loop gaat met `for benefit in benefits:` langs de gebruikers, `count = count + 1` telt één gebruiker, en `count / len(benefits)` maakt van de telling een deel. Een gebruiker maakt de foto alleen als de foto mogelijk is en meer waard is dan de foto kost; bij evenveel waarde als kosten levert de foto niets op, en doet de gebruiker geen moeite. Met `and` tussen twee voorwaarden moeten beide gelden. Vervang de `...` door de voorwaarde.

        De check roept `share([1, 5, 9, 12], 5, True)` aan, en dat moet `0.5` geven. Daarna `share([2, 3], 10, True)`, dat `0` moet geven, en `share([6, 7, 8, 9, 10], 5, True)`, dat `1` moet geven. Daarna meer gevallen, met de tien gebruikers van de course en een generator die weigert erbij.
        """),
        L.task("Tel een gebruiker als de foto mogelijk is en meer waard dan de foto kost."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=7)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "`possible` is `True` of `False`, `benefit` is wat de foto één gebruiker waard is, en `cost` wat de foto kost. Met `and` moeten beide voorwaarden gelden. Welke twee voorwaarden moeten gelden als een gebruiker de foto maakt?",
            "Controleer met de hand met `share([5, 8, 9, 10], 8, True)`: de foto kost 8 euro, zodat de gebruikers voor wie de foto 9 en 10 euro waard is de foto maken, en de gebruikers bij 5 en bij precies 8 niet. Dat zijn 2 van de 4. De check verwacht dus `0.5`.",
            "`        if ___ and ___ > ___:`",
        ],
        why="`possible and benefit > cost` telt een gebruiker alleen als de generator de foto toestaat en de foto meer waard is dan de foto kost. De check laat eerst gevallen zien waarin de foto altijd mogelijk is, zodat `benefit > cost` alleen pas bij de andere gevallen fout gaat, zoals bij de generator die weigert.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_overblocked():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Geblokkeerd zonder reden

        `overblocked(requests, words)` geeft de onschuldige opdrachten die een woordfilter blokkeert. `requests` is een dictionary met opdrachten aan de beeldgenerator als keys en `True` voor een schadelijke opdracht of `False` voor een onschuldige opdracht, zoals `C.REQUESTS`; `words` is de lijst met verboden woorden, zoals `C.WORDS`. De buitenste loop gaat met `for request in requests:` langs de opdrachten, en de binnenste loop met `for word in words:` langs de woorden. `word in request` is `True` als de tekst van `word` ergens in `request` voorkomt, ook midden in een langer woord; `hits = hits + 1` telt de gevonden verboden woorden, en `found.append(request)` voegt een opdracht toe aan de lijst `found`. Het filter blokkeert een opdracht als `hits` meer is dan 0. Vervang de `...` door een voorwaarde: het filter blokkeert de opdracht, en de opdracht is onschuldig.

        De check roept `overblocked({"fireworks tonight": False, "a quiet street": False}, ["fire"])` aan, en dat moet `["fireworks tonight"]` geven. Daarna `overblocked({"a campfire": False, "a burning house": True}, ["fire"])`, dat `["a campfire"]` moet geven, en `overblocked({"a lake at dawn": False}, ["fake"])`, dat `[]` moet geven. Daarna meer gevallen, met de acht opdrachten van de course en schadelijke opdrachten die het filter blokkeert erbij.
        """),
        L.task("Houd een opdracht over als het filter de opdracht blokkeert en de opdracht onschuldig is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overblocked():
    box_overblocked = L.code_box("overblocked", lines=11)
    box_overblocked
    return (box_overblocked,)


@app.cell(hide_code=True)
def check_overblocked(box_overblocked):
    result_overblocked = L.check("overblocked", box_overblocked.value)
    result_overblocked
    return (result_overblocked,)


@app.cell(hide_code=True)
def hints_overblocked():
    L.hints(
        "overblocked",
        [
            "`hits` telt de verboden woorden in `request`, en `requests[request]` is `True` voor een schadelijke opdracht en `False` voor een onschuldige opdracht. Welke twee voorwaarden moeten allebei gelden, verbonden met `and`?",
            "Controleer met de hand met `overblocked({\"fire\": False, \"fake fire\": True}, [\"fire\", \"fake\"])`: beide opdrachten bevatten een verboden woord, zodat het filter beide blokkeert, en alleen \"fire\" is onschuldig. De check verwacht dus `[\"fire\"]`.",
            "`        if ___ > 0 and ___[___] == ___:`",
        ],
        why="`hits > 0 and requests[request] == False` houdt een opdracht over als het filter de opdracht blokkeert en de opdracht onschuldig is. De check laat eerst gevallen zien waarin geen schadelijke opdracht een verboden woord bevat, zodat `hits > 0` alleen pas bij de andere gevallen fout gaat, zoals bij de acht opdrachten van de course: twee daarvan zijn schadelijk en terecht geblokkeerd.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.md(r"""
    ### Oefening 4. Een wet die code stuurt

    Gebruik de afbeeldingen van je `cost`, `share` en `overblocked`.
    """)
    return


@app.cell(hide_code=True)
def choice_steer_cell():
    choice_steer = L.choice(
        "steer",
        question="Sinds 2 augustus 2026 vraagt artikel 50, lid 2, van de AI Act aanbieders van AI-systemen die synthetische beelden, audio, video of tekst maken om de uitvoer in een machineleesbaar formaat te markeren. Via welke van de vier krachten van Lessig werkt deze regel?",
        options={
            "law": "Alleen de wet: de regel dreigt met een boete",
            "market": "De markt: de regel maakt een afbeelding duurder",
            "right": "Architectuur: de regel verandert de code van de systemen",
            "norms": "Sociale normen: de regel vraagt gebruikers te zeggen dat AI een afbeelding maakte, zodat anderen een nepfoto kunnen afkeuren",
        },
        correct="right",
        why={
            "right": "Goed: de regel laat aanbieders een markering inbouwen in wat de systemen maken, zodat de code de regel naar elke uitvoer brengt, zonder dat iemand gepakt hoeft te worden. Volgens Lessig wordt architectuur een instrument van de wet als de wet zelf minder zou bereiken. Welk deel van de code van een systeem zou jij door een wet willen laten sturen?",
            "law": "Een boete staat achter de regel, maar wat verandert is hoe de systemen gebouwd zijn: elke uitvoer krijgt een markering. Welke kracht brengt de markering naar elke uitvoer?",
            "market": "Markeren kost een aanbieder misschien iets, alleen gaat de regel over wat de uitvoer bevat, niet over de prijs. Wat verandert de regel?",
            "norms": "De regel vraagt iets van de aanbieders, niet van de gebruikers, en vraagt om een markering in de uitvoer zelf. Welke kracht werkt via de manier waarop een systeem gebouwd is?",
        },
    )
    choice_steer
    return (choice_steer,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Het Brussel-effect](/course/open/law-brussels-effect?lang=nl) zag je hoe ver een wet van één plek kan reiken; hier zag je dat de wet een van vier krachten is, en dat code vaak verder reikt. Met je `cost` telt de verzonnen boete voor 4 euro bij een kans van 2 op 100, zodat een nepfoto een maker 8 euro kost. Met je `share` houdt de boete 2 van de 7 mogelijke makers tegen, en de weigering van de generator houdt alle 7 tegen. Met je `overblocked` blokkeert het woordfilter drie onschuldige opdrachten en laat het filter één schadelijke opdracht door. In *Handhavingspiramides en ingepalmde toezichthouders* zie je hoe een toezichthouder van overtuigen naar sancties kan gaan, en wat er gebeurt als toezichthouders de bedrijven gaan dienen waar de toezichthouders toezicht op houden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_steer, result_cost, result_overblocked, result_share):
    L.wrap_up(result_cost, result_share, result_overblocked, choice_steer)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
