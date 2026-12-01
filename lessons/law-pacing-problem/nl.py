# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-pacing-problem. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-pacing-problem", "nl")
    C = L.checks   # known, window en start_by, de gebruikers, tests, kosten, het budget en de duur van een wet, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_who():
    quick_who = L.choice(
        "quick-who",
        question="Een verzonnen tool sorteert cv's voor werving, een toepassing met een hoog risico volgens de AI Act. Wie doet de conformiteitsbeoordeling van de tool voordat de tool op de markt komt?",
        options={
            "body": "Een aangemelde instantie, want elk systeem met een hoog risico heeft er een nodig",
            "right": "De aanbieder zelf, met interne controle",
            "court": "Een rechter, zodra iemand schade heeft",
            "commission": "De Europese Commissie: eigen medewerkers testen elk systeem met een hoog risico voordat het systeem verkocht mag worden",
        },
        correct="right",
        why={
            "right": "Goed: bij werving, net als bij elk gebied op de lijst behalve biometrie, wijst artikel 43 naar interne controle, zodat de aanbieder het eigen systeem controleert. Wanneer moeten zulke regels gemaakt worden: vroeg, of pas als de schade duidelijk is?",
            "body": "Alleen biometrie kan een aangemelde instantie nodig hebben; bij werving gaat het om interne controle. Wie doet de controle dan? Zie [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl).",
            "court": "Een rechter komt pas na schade in beeld, en de conformiteitsbeoordeling komt voordat het systeem op de markt komt. Wie doet de beoordeling bij een tool voor werving? Zie [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl).",
            "commission": "De Commissie test niet elk systeem: bij werving gaat het om interne controle. Wie doet de controle? Zie [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl).",
        },
    )
    quick_who
    return (quick_who,)


@app.cell(hide_code=True)
def quick_check_standard():
    quick_standard = L.choice(
        "quick-standard",
        question="Een aanbieder volgt een geharmoniseerde norm over logs, met een verwijzing in het Publicatieblad. Wat levert dat op voor de eis over logs?",
        options={
            "approval": "Een goedkeuring door een aangemelde instantie",
            "nothing": "Niets, want normen zijn alleen advies",
            "right": "Een vermoeden dat aan de eis is voldaan",
            "all": "Een vermoeden dat aan alle zeven eisen is voldaan, want één vermelde norm dekt het hele systeem",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 40, lid 1, wordt van een systeem dat een vermelde geharmoniseerde norm volgt aangenomen dat het systeem voldoet aan de eisen die de norm dekt. Kunnen zulke normen bijblijven bij een technologie die elk jaar verandert?",
            "approval": "Een norm geeft geen goedkeuring van wie dan ook: wie een vermelde norm volgt, krijgt een vermoeden, voor de eisen die de norm dekt. Wat levert een norm over logs op? Zie [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl).",
            "nothing": "Een norm volgen is een keuze, en toch levert een vermelde norm iets op. Wat? Zie [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl).",
            "all": "Het vermoeden geldt per eis, alleen voor wat een norm dekt. Wat levert een norm over logs op? Zie [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl).",
        },
    )
    quick_standard
    return (quick_standard,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een nieuw AI-systeem kan binnen een paar maanden miljoenen mensen bereiken, en een wet over zo'n systeem kost jaren. Grijpt een wetgever vroeg in, dan weet de wetgever weinig over de schade; wacht de wetgever tot de schade duidelijk is, dan zit de technologie al overal en is een wijziging moeilijk. Deze les gaat over dat probleem van timing, en over de middelen van wetgevers tegen het probleem: ingrijpen voordat het bewijs compleet is, en regulatory sandboxes. De AI Act vraagt elke lidstaat om zo'n sandbox op te zetten. Zie je het probleem als getallen door de tijd, dan zie je waarom een wet over een nieuwe technologie altijd een gok is.

    **Een voorbeeld uit het dagelijks leven.** Denk aan het ontwerp van een huis. Op papier kost het verplaatsen van een muur een gum, alleen weet je nog niet hoe je in het huis gaat wonen. Woon je er eenmaal, dan weet je precies welke muur in de weg staat, maar nu betekent een muur verplaatsen bouwvakkers, stof en een flinke rekening. Een week in een huis zoals dit laat je eerder leren, nu een wijziging nog goedkoop is.
    """)
    return


@app.cell(hide_code=True)
def predict_deadline():
    guess_deadline = L.guess(
        "deadline",
        question="De AI Act zei bij de aanneming dat elke lidstaat uiterlijk op 2 augustus 2026 een regulatory sandbox voor AI in gebruik moest hebben. Wat gebeurde er met deze termijn? Antwoord voordat je verder leest.",
        options={
            "held": "De termijn bleef staan: elke lidstaat had er toen een",
            "earlier": "De termijn werd vervroegd",
            "right": "De termijn schoof een jaar op, naar 2 augustus 2027",
            "dropped": "De termijn verviel, zodat lidstaten nu zelf kiezen of er überhaupt een sandbox komt",
        },
        reveal="**De termijn schoof een jaar op.** De Digital Omnibus over AI wijzigde artikel 57, lid 1: lidstaten zorgen dat de bevoegde autoriteiten ten minste één regulatory sandbox voor AI op nationaal niveau opzetten, en de sandbox moet uiterlijk op 2 augustus 2027 werken. De Raad van de EU schreef op 30 juni 2026 dat de nieuwe verordening de termijn voor het opzetten van zulke sandboxes door de nationale autoriteiten uitstelt tot 2 augustus 2027. Zo kreeg zelfs het middel dat de wet moet helpen bijblijven meer tijd. In Oefening 3 tel je hoe lang een wet mag duren.",
    )
    guess_deadline
    return (guess_deadline,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Te vroeg of te laat.** In een boek uit 1980 beschreef David Collingridge een probleem dat elke wetgever tegenkomt bij een nieuwe technologie: een technologie onder controle houden is moeilijk, en niet zelden onmogelijk, omdat er in de vroege fase, als controle nog kan, niet genoeg bekend kan zijn over de schadelijke maatschappelijke gevolgen om controle te rechtvaardigen; en tegen de tijd dat de gevolgen duidelijk zijn, is controle duur en traag geworden. Het **Collingridge-dilemma** is het probleem, genoemd naar David Collingridge (1980), dat een nieuwe technologie in het begin makkelijk bij te sturen is, als de gevolgen nog onbekend zijn, en later moeilijk, als de gevolgen duidelijk zijn en de technologie al overal zit. Edward Parson geeft een voorbeeld met auto's: eerst zetten we miljoenen vuile auto's op de weg, en pas daarna beginnen we met schoonmaken. In de verzonnen technologie van de course groeit wat bekend is met het gebruik: duizend gebruikers gedurende een jaar leveren duizend gebruikersjaren aan bewijs over de schade op, en 160 duizend gebruikersjaren laten de schade goed genoeg zien. In Oefening 1 geeft `known(uses, needed)` per jaar het deel van het benodigde bewijs dat het gebruik tot nu toe opleverde, hooguit 1.
        """),
        mo.md(r"""
        **De wet beweegt traag.** Gary Marchant noemt een tweede probleem: nieuwe technologieën ontwikkelen zich in een steeds hoger tempo, terwijl de juridische middelen voor toezicht eerder trager worden. Wetgeving zit vaak vast, regelgeving is vaak verstard, en rechtszaken gaan soms in een slakkengang. In 2018 zei Marchant het zo: het pacing problem is dat de snelheid van technologie de snelheid van bestuur en regelgeving inhaalt. Het **pacing problem** is de achterstand die ontstaat als technologie zich sneller ontwikkelt dan wetten en toezichthouders kunnen bijhouden. Volgens de OECD vraagt elk pacing problem vooral om kortere termijnen in het hele proces van beleid maken. In de verzonnen technologie kost een wijziging 0,1 miljoen euro in jaar 0 en 14 miljoen in jaar 10, omdat de technologie zich verspreidt. Een wet kan de technologie alleen veranderen in een jaar waarin genoeg bekend is en een wijziging nog niet meer kost dan een budget, hier 5 miljoen euro. In Oefening 2 geeft `window(known, cost, enough, budget)` deze jaren: het venster. In Oefening 3 geeft `start_by(window, lag)` het laatste jaar waarin het werk aan een wet van `lag` jaar kan beginnen zodat de wet nog in het venster gaat gelden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Ingrijpen zonder volledig bewijs.** Wat moet een wetgever doen zolang er te weinig bekend is? De Verklaring van Rio uit 1992 geeft een antwoord voor het milieu: bij dreiging van ernstige of onomkeerbare schade mag het ontbreken van volledige wetenschappelijke zekerheid geen reden zijn om kosteneffectieve maatregelen tegen aantasting van het milieu uit te stellen. Het **voorzorgsbeginsel** is het beginsel dat het ontbreken van volledige wetenschappelijke zekerheid geen reden is om beschermende maatregelen uit te stellen als een activiteit ernstige schade kan veroorzaken. Het beginsel hoort bij het Europese recht: het milieubeleid van de EU berust op het voorzorgsbeginsel (artikel 191, lid 2, van het Verdrag betreffende de werking van de Europese Unie), en de Europese Commissie past het beginsel toe als het wetenschappelijke bewijs onvoldoende, niet doorslaggevend of onzeker is (COM(2000) 1). De EU kent daarnaast een innovatiebeginsel, dat vraagt wat een wet met innovatie doet: volgens de Commissie moet er bij het voorbereiden en uitvoeren van Europese wetgeving rekening gehouden worden met innovatie. In 2020 noemde de Raad van de EU de twee beginselen in één alinea, in conclusies over regulatory sandboxes. Het voorzorgsbeginsel staat een wet toe voordat het bewijs compleet is; het innovatiebeginsel vraagt een wetgever om af te wegen wat de wet innovatie kost.
        """),
        mo.md(r"""
        **Eerder leren, op kleine schaal.** Een derde antwoord haalt het leren naar voren. De Britse Financial Conduct Authority stelde in juni 2016 een regulatory sandbox open voor aanvragen; bedrijven kunnen daar innovatieve producten, diensten en bedrijfsmodellen testen op een echte markt, met passende waarborgen. De AI Act heeft een eigen vorm: artikel 3, punt 55, omschrijft een regulatory sandbox voor AI als een gecontroleerd kader, opgezet door een bevoegde autoriteit, waarin aanbieders en toekomstige aanbieders van AI-systemen een innovatief AI-systeem kunnen ontwikkelen, trainen, valideren en testen, waar nodig onder echte omstandigheden, volgens een sandboxplan, een beperkte tijd en onder toezicht. Een **regulatory sandbox** is een gecontroleerde omgeving waarin een bedrijf een innovatief AI-systeem een tijd lang kan ontwikkelen en testen onder toezicht van een toezichthouder; de toezichthouder helpt het bedrijf om aan de regels te voldoen. In de verzonnen technologie voegt een sandbox testgebruik toe in jaar 1 en 2, 40 en 60 duizend gebruikersjaren, zonder dat de technologie zich verspreidt, zodat wat bekend is eerder stijgt, nu een wijziging nog goedkoop is.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **Collingridge-dilemma** | KOL-ing-ridzj-di-LEM-ma | het probleem, genoemd naar David Collingridge (1980), dat een nieuwe technologie in het begin makkelijk bij te sturen is, als de gevolgen nog onbekend zijn, en later moeilijk, als de gevolgen duidelijk zijn en de technologie al overal zit | `window(known, cost, enough, budget)` |
        | **pacing problem** | PEE-sing PRO-bluhm | de achterstand die ontstaat als technologie zich sneller ontwikkelt dan wetten en toezichthouders kunnen bijhouden | `start_by(window, lag)` |
        | **voorzorgsbeginsel** | VOOR-zorgs-buh-ghin-suhl | het beginsel dat het ontbreken van volledige wetenschappelijke zekerheid geen reden is om beschermende maatregelen uit te stellen als een activiteit ernstige schade kan veroorzaken | `C.ENOUGH` |
        | **regulatory sandbox** | REG-joe-luh-tuh-ree SEND-boks | een gecontroleerde omgeving waarin een bedrijf een innovatief AI-systeem een tijd lang kan ontwikkelen en testen onder toezicht van een toezichthouder; de toezichthouder helpt het bedrijf om aan de regels te voldoen | `C.TESTS` |
        """),
        L.watch_out("In deze les is een sandbox een regulatory sandbox: een omgeving waarin een bedrijf een product test onder het oog van een toezichthouder. In de informatica is een sandbox iets anders: een afgesloten ruimte waarin code draait zonder de rest van een computer te bereiken. De twee delen een naam, niet een betekenis."),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 1 december 2026 bij stonden, met de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. Zulke wetten veranderen: kijk naar de tekst die geldt op de dag dat je de tekst nodig hebt. De technologie, de gebruikers en tests, het benodigde bewijs, wat een wijziging kost, het budget en hoe lang een wet duurt zijn verzonnen door de course; echt bewijs over schade groeit niet in een vast tempo met het gebruik."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te zien of een wet over een nieuwe technologie op tijd kan komen:

    1. Schat per jaar hoeveel er bekend is over de schade, als deel van wat genoeg zou zijn om op te handelen.
    2. Schat per jaar wat een wijziging van de technologie zou kosten, en hoeveel een wijziging mag kosten.
    3. Zoek het venster: de jaren waarin genoeg bekend is en een wijziging nog betaalbaar is. Is er geen venster, zoek dan naar manieren om eerder te leren, zoals een sandbox, of om op minder bewijs te handelen, zoals het voorzorgsbeginsel toestaat.
    4. Tel vanaf het venster terug met het aantal jaren dat een wet duurt, om het laatste jaar te vinden waarin het werk aan de wet moet beginnen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.USERS` bevat de duizenden gebruikers van de verzonnen technologie in elk jaar, van jaar 0 tot en met jaar 10, en `C.TESTS` de duizenden gebruikersjaren testgebruik in een sandbox. `C.COST` bevat per jaar wat een wijziging zou kosten, in miljoenen euro's. `C.NEEDED` is het gebruik dat de schade goed genoeg laat zien, `C.ENOUGH` het deel daarvan waarbij een wetgever genoeg weet, en `C.BUDGET` het meeste dat een wijziging mag kosten. Voer de cel uit.
    """)
    return


@app.cell
def example_users():
    print(C.USERS)
    print(C.TESTS)
    print(C.COST)
    print(C.NEEDED, C.ENOUGH, C.BUDGET)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Zonder sandbox loopt het gebruik in jaar 0 tot en met 5 op tot 1, 4, 12, 32, 72 en 142 duizend gebruikersjaren. In jaar 5 is 142 van de benodigde 160 een deel van 0,8875, minstens 0,8: vanaf jaar 5 is er genoeg bekend. In jaar 5 kost een wijziging echter 7 miljoen euro, meer dan het budget van 5. In jaar 4 kost een wijziging nog 4 miljoen, alleen is er dan 72 van de 160 bekend, een deel van 0,45. Zonder sandbox is geen enkel jaar laat genoeg én vroeg genoeg. Met de tests loopt het gebruik op tot 132 in jaar 3, een deel van 0,825, terwijl een wijziging dan 2 miljoen kost. In Oefening 1 reken je de delen uit, in Oefening 2 zoek je het venster, en in Oefening 3 vind je wanneer het werk aan een wet moet beginnen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_known():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat bekend is

        `known(uses, needed)` geeft per jaar het deel van het benodigde bewijs dat het gebruik tot nu toe opleverde. `uses` is een lijst met het gebruik in elk jaar, zoals `C.USERS`, en `needed` is het gebruik dat de schade goed genoeg laat zien, zoals `C.NEEDED`. `for u in uses:` loopt de jaren langs, en `total = total + u` telt `u`, het gebruik van één jaar, op bij `total`, het gebruik tot nu toe. `shares.append(...)` zet het deel van het jaar achteraan in de lijst `shares`. Een deel is het gebruik tot nu toe gedeeld door `needed`, en stopt bij 1: zodra al het benodigde bewijs binnen is, maakt meer gebruik het bewijs niet groter dan alles. `min(a, b)` geeft het kleinste van twee getallen. Vervang de `...` door het deel.

        De check roept `known([10, 20], 40)` aan, en dat moet `[0.25, 0.75]` geven. Daarna `known([5, 5, 10], 40)`, dat `[0.125, 0.25, 0.5]` moet geven, en `known([], 10)`, dat `[]` moet geven. Daarna meer gevallen, met het gebruik van de verzonnen technologie, met en zonder de tests in een sandbox, erbij.
        """),
        L.task("Geef het deel van het benodigde bewijs tot nu toe, hooguit 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_known():
    box_known = L.code_box("known", lines=8)
    box_known
    return (box_known,)


@app.cell(hide_code=True)
def check_known(box_known):
    result_known = L.check("known", box_known.value)
    result_known
    return (result_known,)


@app.cell(hide_code=True)
def hints_known():
    L.hints(
        "known",
        [
            "`total` is het gebruik tot nu toe, `needed` het gebruik dat de schade goed genoeg laat zien, en `shares` krijgt één deel per jaar. `min` geeft het kleinste van de getallen tussen de haakjes. Welke twee getallen moet `min` vergelijken?",
            "Controleer met de hand met `known([30, 20], 40)`: na jaar 0 is het gebruik tot nu toe 30, een deel van 0,75 van 40; na jaar 1 is het 50, meer dan de benodigde 40, zodat het deel bij 1 stopt. De check verwacht dus `[0.75, 1]`.",
            "`        shares.append(min(___, ___ / ___))`",
        ],
        why="`min(1, total / needed)` geeft het deel van het benodigde bewijs tot nu toe, en stopt bij 1 zodra het gebruik samen meer is dan `needed`. De check laat eerst gevallen zien waarin het gebruik samen nooit meer is dan `needed`, zodat alleen `total / needed` pas bij de andere gevallen fout gaat, zoals bij de verzonnen technologie: daar loopt het gebruik op tot 767 duizend gebruikersjaren in jaar 10.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_window():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het venster

        `window(known, cost, enough, budget)` geeft de jaren waarin een wet de technologie nog kan veranderen. `known` is een lijst met delen, zoals de lijst van je `known`, `cost` is een lijst met wat een wijziging in elk jaar zou kosten, in miljoenen euro's, zoals `C.COST`, `enough` is het deel waarbij een wetgever genoeg weet, en `budget` is het meeste dat een wijziging mag kosten. `for t in range(len(known)):` loopt de jaren langs, waarbij `range(len(known))` telt: 0, 1, 2, enzovoort, tot het laatste jaar. `years.append(t)` zet jaar `t` in de lijst `years`. Een jaar hoort bij het venster als er genoeg bekend is en een wijziging niet meer kost dan het budget. `known[t]` is het deel in jaar `t`, en `cost[t]` zijn de kosten in jaar `t`; `>=` betekent "minstens", en `<=` betekent "hooguit". Vervang de `...` door de voorwaarde.

        De check roept `window([0.5, 0.9, 1], [1, 2, 3], 0.8, 5)` aan, en dat moet `[1, 2]` geven. Daarna `window([0.9, 1], [1, 2], 0.8, 5)`, dat `[0, 1]` moet geven, en `window([0.1, 0.5], [1, 2], 0.8, 5)`, dat `[]` moet geven. Daarna meer gevallen, met de verzonnen technologie met en zonder sandbox, en wijzigingen die meer kosten dan het budget, erbij.
        """),
        L.task("Houd een jaar alleen over als er genoeg bekend is en een wijziging betaalbaar is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_window():
    box_window = L.code_box("window", lines=7)
    box_window
    return (box_window,)


@app.cell(hide_code=True)
def check_window(box_window):
    result_window = L.check("window", box_window.value)
    result_window
    return (result_window,)


@app.cell(hide_code=True)
def hints_window():
    L.hints(
        "window",
        [
            "`known[t]` is het deel in jaar `t`, en `enough` het deel waarbij genoeg bekend is; `cost[t]` zijn de kosten in jaar `t`, en `budget` het meeste dat een wijziging mag kosten. Welk woord verbindt twee voorwaarden die allebei moeten gelden?",
            "Controleer met de hand met `window([0.8, 0.9], [5, 6], 0.8, 5)`: in jaar 0 is er genoeg bekend en kost een wijziging 5, net binnen het budget; in jaar 1 is er genoeg bekend, alleen kost een wijziging 6. De check verwacht dus `[0]`.",
            "`        if ___[t] >= ___ and ___[t] <= ___:`",
        ],
        why="`known[t] >= enough and cost[t] <= budget` houdt een jaar alleen over als allebei gelden. De check laat eerst gevallen zien waarin een wijziging elk jaar betaalbaar is, zodat alleen `known[t] >= enough` pas bij de andere gevallen fout gaat, zoals bij de verzonnen technologie zonder sandbox: daar kost een wijziging al 7 miljoen euro in het jaar waarin er genoeg bekend is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_start():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wanneer het werk moet beginnen

        `start_by(window, lag)` geeft het laatste jaar waarin het werk aan een wet kan beginnen zodat de wet nog binnen het venster gaat gelden. `window` is een lijst van jaren, zoals de lijst van je `window`, en `lag` is het aantal jaren dat de wet duurt, van het begin van het werk tot de wet gaat gelden. `for year in window:` loopt de jaren van het venster langs, en `start = year - lag` is het jaar waarin het werk moet beginnen om de wet in jaar `year` te laten gelden. Het werk kan niet eerder beginnen dan jaar 0, het jaar waarin de technologie verschijnt. `latest` begint als `None`, wat hier "nog geen start" betekent, en `latest = start` houdt een mogelijke start vast; de loop gaat van vroege jaren naar late, zodat de laatste start die de loop vasthoudt de uiterlijke start is. Is er geen start mogelijk, dan blijft `latest` gelijk aan `None`: de wet komt te laat. Vervang de `...` door een voorwaarde: de start ligt niet eerder dan jaar 0.

        De check roept `start_by([5], 1)` aan, en dat moet `4` geven. Daarna `start_by([2, 6], 3)`, dat `3` moet geven, en `start_by([1, 7], 2)`, dat `5` moet geven. Daarna meer gevallen, met het venster van de verzonnen technologie met een sandbox en wetten van 1 tot 5 jaar erbij.
        """),
        L.task("Houd elke start vanaf jaar 0 over, zodat de laatste blijft staan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_start():
    box_start = L.code_box("start_by", lines=8)
    box_start
    return (box_start,)


@app.cell(hide_code=True)
def check_start(box_start):
    result_start = L.check("start_by", box_start.value)
    result_start
    return (result_start,)


@app.cell(hide_code=True)
def hints_start():
    L.hints(
        "start_by",
        [
            "`start` is het jaar waarin het werk moet beginnen voor één jaar van het venster. Welke starts zijn mogelijk, en welke komen te laat?",
            "Controleer met de hand met `start_by([3, 4], 2)`: een wet van 2 jaar kan in jaar 1 beginnen om in jaar 3 te gelden, of in jaar 2 om in jaar 4 te gelden. De laatste van de twee starts is jaar 2. De check verwacht dus `2`.",
            "`        if ___ >= ___:`",
        ],
        why="`start >= 0` houdt elke start vanaf jaar 0 over, zodat de laatste in `latest` blijft staan. De check laat eerst gevallen zien waarin slechts één start mogelijk is, zodat een functie die de eerste mogelijke start vasthoudt pas bij de andere gevallen fout gaat, zoals bij het venster van de verzonnen technologie met een sandbox, jaar 3 en 4.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sandbox():
    mo.md(r"""
    ### Oefening 4. Wat een sandbox verandert

    Gebruik de afbeeldingen van je `known`, `window` en `start_by`.
    """)
    return


@app.cell(hide_code=True)
def choice_sandbox_cell():
    choice_sandbox = L.choice(
        "sandbox",
        question="In de verzonnen technologie voegt een sandbox testgebruik toe in jaar 1 en 2. Op welke kant van het Collingridge-dilemma werkt de sandbox?",
        options={
            "right": "De sandbox leert over de schade terwijl een wijziging nog goedkoop is",
            "cost": "De sandbox maakt een wijziging in latere jaren goedkoper",
            "law": "De sandbox laat een wet minder jaren duren",
            "rules": "Bedrijven mogen tijdens de tests de regels van de AI Act overslaan, zodat de bedrijven eerder kunnen verkopen",
        },
        correct="right",
        why={
            "right": "Goed: de tests leveren bewijs in jaar 1 en 2, zodat er vanaf jaar 3 genoeg bekend is, als een wijziging 2 miljoen euro kost; de kosten van een wijziging en de duur van een wet blijven gelijk. Wat kan een wetgever doen waar geen sandbox helpt?",
            "cost": "Met een sandbox kost een wijziging evenveel als zonder: 2 miljoen in jaar 3, 7 miljoen in jaar 5. Wat schuift er in plaats daarvan naar voren?",
            "law": "Een wet van 2 jaar duurt met een sandbox nog steeds 2 jaar. Wat verandert de sandbox dan wel?",
            "rules": "Een sandbox zet de wet niet buiten werking: de tests lopen onder toezicht van een toezichthouder, met waarborgen. Wat voegt de sandbox dan wel toe?",
        },
    )
    choice_sandbox
    return (choice_sandbox,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [CE-markering: hoe Europese productwetgeving werkt](/course/open/law-ce-marking?lang=nl) zag je hoe de AI Act systemen controleert voordat de systemen op de markt komen; hier zag je waarom de timing van zulke regels lastig is. Met je `known` is er genoeg bekend vanaf jaar 5 zonder sandbox, en vanaf jaar 3 met een sandbox. Met je `window` is er zonder sandbox geen enkel jaar open, en met een sandbox jaar 3 en 4. Met je `start_by` moet het werk aan een wet van 2 jaar uiterlijk in jaar 2 beginnen, als 70% van het benodigde bewijs binnen is, en komt een wet van 5 jaar te laat. In *Het Brussel-effect* zie je hoe regels uit de EU zich over de wereld kunnen verspreiden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_sandbox, result_known, result_start, result_window):
    L.wrap_up(result_known, result_window, result_start, choice_sandbox)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
