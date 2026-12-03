# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-safety-culture. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-safety-culture", "nl")
    C = L.checks   # normal, silent en decider, de systemen, meldingen en crew van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_lines():
    quick_lines = L.choice(
        "quick-lines",
        question="Welke rol hoort in het three lines model van het IIA bij de derde lijn?",
        options={
            "work": "Het werk doen en de risico's ervan dragen",
            "right": "Onafhankelijke zekerheid geven, zoals de interne audit",
            "board": "Verantwoording afleggen aan belanghebbenden, zoals een raad van bestuur",
            "all": "Het AI-beleid schrijven, de tweede lijn controleren en modellen bouwen zodra de eerste lijn te veel werk heeft, zolang één team over alles de leiding houdt",
        },
        correct="right",
        why={
            "right": "Goed: de derde lijn is waardevol door de onafhankelijkheid. Lijnen en audits zien alleen wat mensen melden: wat gebeurt er met de problemen zonder melding?",
            "work": "Dat is de eerste lijn, bij het management. Welke lijn kijkt van buitenaf naar alle andere? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "board": "Dat is het bestuursorgaan, boven de lijnen. Welke lijn kijkt van buitenaf naar alle andere? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "all": "Een team met al dat werk kan het eigen werk niet controleren. Welke lijn kijkt van buitenaf naar alle andere? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_lines
    return (quick_lines,)


@app.cell(hide_code=True)
def quick_check_conflicts():
    quick_conflicts = L.choice(
        "quick-conflicts",
        question="`conflicts(roles)` gaf de teams met werk in de derde lijn en in een andere lijn. Wat geeft `conflicts({\"audit\": {3}, \"lab\": {1, 3}, \"ops\": {1, 2}})`?",
        options={
            "audit": "`{\"audit\"}`",
            "right": "`{\"lab\"}`, het enige team in de derde lijn en een andere lijn",
            "ops": "`{\"lab\", \"ops\"}`",
            "none": "`set()`, want een team telt pas mee bij werk in alle drie de lijnen, en geen van deze teams werkt in alle drie",
        },
        correct="right",
        why={
            "right": "Goed: het lab werkt in de eerste en de derde lijn, en ops werkt helemaal niet in de derde lijn. Rollen op papier zijn één ding; durft iemand in zo'n team te zeggen dat er bijna iets misging?",
            "audit": "Audit werkt alleen in de derde lijn, en blijft zo onafhankelijk. Welk team mengt de derde lijn met een andere? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "ops": "Ops werkt in twee lijnen, maar niet in de derde. Welk team mengt de derde lijn met een andere? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "none": "Eén andere lijn is genoeg voor een conflict. Welk team mengt de derde lijn met een andere? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_conflicts
    return (quick_conflicts,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Beleid, inventarissen en audits zien alleen wat er binnenkomt. Lekt een model bijna privégegevens, of gaat een testrun bijna live, dan beslissen de mensen met dat voorval voor ogen of iemand ervan hoort, en de vorige keer dat iemand iets meldde, weegt mee in de beslissing. In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) kreeg AI in een organisatie rollen, beleid en drie lijnen. Deze les gaat over wat deze dingen in de praktijk laat werken: waarom ongelukken in complexe systemen in zekere zin normaal zijn, hoe sommige organisaties toch zelden falen, en wat een veiligheidscultuur vraagt van een team dat AI bouwt. Je vindt de systemen waar kleine fouten zich kunnen opstapelen, de teams zonder enige melding van wat bijna misging, en de rol met de beslissing bij iets onverwachts.

    **Een voorbeeld uit het dagelijks leven.** Stel: in een keuken schreeuwt de kok bij elk gevallen bord. Dan zegt niemand iets over de wiebelende plank. In een andere keuken vraagt de kok waardoor het bord viel. Daar wijst iemand naar de plank, en de plank wordt vastgezet voordat er iets op iemands hoofd valt.
    """)
    return


@app.cell(hide_code=True)
def predict_asrs():
    guess_asrs = L.guess(
        "asrs",
        question="Sinds 1976 kunnen piloten, luchtverkeersleiders en anderen in de luchtvaart veiligheidsproblemen melden bij het Aviation Safety Reporting System (ASRS), vrijwillig en vertrouwelijk. Hoeveel meldingen heeft het systeem tot nu toe verzameld? Antwoord voordat je verder leest.",
        options={
            "right": "Meer dan 2 miljoen",
            "few": "Ongeveer 20.000",
            "some": "Ongeveer 200.000",
            "rare": "Ongeveer 2000, omdat mensen in de luchtvaart zelden een probleem melden zonder een ongeluk als gevolg",
        },
        reveal="**Meer dan 2 miljoen.** NASA beheert ASRS, en de Amerikaanse luchtvaartautoriteit, de FAA, betaalt het systeem. ASRS noemt zichzelf een vrijwillig en vertrouwelijk meldsysteem zonder straf: analisten van ASRS behandelen elke melding vertrouwelijk en halen de namen eruit, en de FAA beschermt melders tegen het intrekken van een vergunning en tegen een boete. De meeste meldingen gaan niet over ongelukken, maar over bijna-ongelukken. Elke melding is een gratis les. In Oefening 2 vind je de teams van een verzonnen AI-bedrijf zonder een enkele near miss in de meldingen.",
    )
    guess_asrs
    return (guess_asrs,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Normal accidents.** In het boek *Normal Accidents* (1984) stelde de socioloog Charles Perrow dat sommige ongelukken in een systeem ingebouwd zitten. Het boek kijkt naar twee eigenschappen. Interacties zijn complex als twee of meer losse fouten elkaar op onverwachte manieren kunnen raken, zoals een recensie van het boek het samenvat. Een koppeling is strak als het ene onderdeel meteen op het andere reageert, zonder speling: zo'n systeem reageert snel op een verstoring, al kan de reactie rampzalig zijn. In een systeem met allebei raken twee of meer fouten elkaar onverwacht, door de complexe interacties, en volgt een kettingreactie van fouten, door de strakke koppeling. Perrow zag het ongeluk in de kerncentrale bij Three Mile Island in 1979 als zo'n normal accident: in een complex systeem zijn sommige fouten met geen enkele planning te voorkomen. Een losse koppeling is het omgekeerde: zo'n systeem vangt schokken, fouten en druk tot verandering op zonder uit balans te raken.

        **High-reliability organizations.** Toch doen sommige organisaties gevaarlijk werk met heel weinig ongelukken. Karl Weick en Kathleen Sutcliffe bestudeerden zulke high-reliability organizations, zoals vliegdekschepen, kerncentrales en brandweerploegen, en noemden vijf gewoonten: aandacht voor fouten, terughoudendheid met simpele verklaringen, gevoel voor wat er op de werkvloer gebeurt, veerkracht, en luisteren naar wie de meeste kennis heeft. De eerste betekent: elke kleine misser zien als waarschuwing, met aanmoediging om fouten te melden en aandacht voor elke fout. Een near miss is een gebeurtenis met kans op schade zonder echte schade, en in zo'n organisatie een les in plaats van een geheim. De laatste betekent: de beslissing ligt bij wie een probleem het best kent, en niet bij wie de hoogste rang heeft; volgens Weick en Sutcliffe hoort rang niet de enige grond te zijn voor de beslissing bij een onverwachte gebeurtenis.

        **Veiligheidscultuur.** De gedeelde houding en gewoonten waardoor mensen veiligheid serieus nemen, problemen zonder angst melden, en veiligheid boven snelheid stellen als veiligheid en snelheid botsen, heten samen een veiligheidscultuur. Voor AI vraagt het AI Risk Management Framework van het Amerikaanse standaardeninstituut NIST (2023) om zo'n cultuur: volgens GOVERN 4 zetten teams in een organisatie zich in voor een cultuur met aandacht en openheid over AI-risico's. Onderdeel 1 van GOVERN 4 vraagt om kritisch denken en een houding met veiligheid voorop, en onderdeel 3 om werkwijzen voor het testen van AI, het herkennen van incidenten en het delen van informatie.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Perrow tekende een grafiek met opzij de interacties, van lineair tot complex, en omhoog de koppeling, van los tot strak. Een recensie van het boek plaatst het postkantoor bij de hoek van lineair en los, bedrijven voor onderzoek en ontwikkeling bij complex en los, dammen bij lineair en strak, en kerncentrales bij complex en strak. De course gaf vier AI-systemen een plek op dezelfde grafiek, met scores van 0 tot 10, naar eigen oordeel. Een spamfilter doet één ding tegelijk, en een mens kan altijd in de map met spam kijken. Een chatassistent is complex, alleen leest een mens elk antwoord voordat er iets mee gebeurt. Een trading bot en een coding agent met eigen wijzigingen op live servers zijn complex en handelen meteen: deze twee staan in de gearceerde hoek, bij de kerncentrale.

        **De data in code.** `C.SYSTEMS` is een dict met een dict voor elk systeem, op naam, met de keys `"complexity"` en `"coupling"`, elk een score van 0 tot 10. `C.LINE` is `5`. `C.TEAMS` is de set van de vijf teams van een verzonnen AI-bedrijf, en `C.REPORTS` een lijst met de meldingen van deze teams in één kwartaal, elk een tuple met een team en een soort, zoals `("evals", "near miss")`. `C.CREW` is een dict met voor elke rol van de crew met dienst een dict met de `"rank"` (5 is de hoogste) en de `"years"`: een dict met de jaren ervaring met elke soort probleem, `"outage"` (een storing), `"bias"` en `"leak"` (een lek). Alles is verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **normal accident** | NOR-mul EK-sie-dunt | een ongeluk uit het systeem zelf, door complexe interacties en een strakke koppeling, zodat fouten elkaar op een onvoorziene manier raken en zich verspreiden | `C.SYSTEMS["nuclear plant"]` |
        | **high-reliability organization** | hai-ri-lai-e-BI-li-tie or-ge-nai-ZEE-sjun | een organisatie met gevaarlijk werk en heel weinig ongelukken, door voortdurend te letten op kleine fouten en te luisteren naar wie de meeste kennis heeft | `C.CREW` |
        | **veiligheidscultuur** | VEI-lig-heits-kul-tuur | de gedeelde houding en gewoonten waardoor mensen veiligheid serieus nemen, problemen zonder angst melden, en veiligheid boven snelheid stellen als veiligheid en snelheid botsen | `C.REPORTS` |
        | **near miss** | NIER MIS | een gebeurtenis met kans op schade, zonder echte schade; in het Nederlands ook een bijna-ongeluk | `("evals", "near miss")` |
        | `a and b` | | `True` als `a` en `b` allebei `True` zijn | `True and False` geeft `False` |
        """),
        L.watch_out("De grafiek van Perrow plaatst soorten systemen op oordeel, niet op metingen, en de scores van de AI-systemen hier zijn een oordeel van de course. Het gaat om de twee vragen voor elk systeem: kunnen fouten elkaar onverwacht raken, en is er tijd en speling om in te grijpen?"),
        L.watch_out("Weinig meldingen is niet hetzelfde als weinig problemen. Een team zonder meldingen kan veilig werken, of kan geleerd hebben dat melden meer kost dan oplevert."),
        L.watch_out("Deze les is geen juridisch advies. Het framework van NIST is vrijwillig; de bronnen staan hier samengevat zoals de course de bronnen op 3 december 2026 las."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo bouw je een veiligheidscultuur rond een AI-systeem:

    1. Vraag bij elk systeem of fouten elkaar onverwacht kunnen raken, en of er tijd en speling is om in te grijpen; zijn beide antwoorden slecht, voeg dan speling toe, zoals een mens met een akkoord voordat een handeling effect heeft.
    2. Maak melden makkelijk en veilig: meld near misses en incidenten, en houd de melder uit de problemen.
    3. Let op stilte: een team zonder near misses in de meldingen is een vraag, geen goed teken.
    4. Spreek vooraf af wie beslist bij een onverwacht probleem: wie het probleem het best kent, los van de rang.
    5. Deel wat je leert van incidenten en near misses, binnen de organisatie en, waar het kan, daarbuiten.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat de twee scores van de kerncentrale en de lijn zien, de scores van elk systeem op de grafiek, de vijfde melding in `C.REPORTS` uit elkaar gehaald in twee namen, de teams van A tot Z, en de rang van de director met de jaren ervaring bij een storing. Voer de cel uit.
    """)
    return


@app.cell
def example_safety():
    plant = C.SYSTEMS["nuclear plant"]
    print(plant["complexity"], plant["coupling"], C.LINE)
    for name, entry in C.SYSTEMS.items():
        print(name, entry["complexity"], entry["coupling"])
    team, kind = C.REPORTS[4]
    print(team, "|", kind)
    print(sorted(C.TEAMS))
    print(C.CREW["director"]["rank"], C.CREW["director"]["years"]["outage"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De kerncentrale scoort 9 en 9, allebei boven de lijn van 5. Van de andere systemen hebben de trading bot (7 en 9) en de coding agent (8 en 6) ook beide scores op 5 of meer; de dam (2 en 8) heeft een strakke koppeling met lineaire interacties, en het onderzoekslab (8 en 2) en de chatassistent (7 en 3) zijn complex met een losse koppeling. `team, kind = C.REPORTS[4]` haalt de vijfde melding uit elkaar in twee namen: deploy meldde een incident. De vijf teams zijn `['data', 'deploy', 'evals', 'support', 'training']`. De director heeft rang 5, de hoogste, en 1 jaar ervaring met een storing. In Oefening 1 vindt `normal` de systemen in de hoek van normal accidents; in Oefening 2 vindt `silent` de teams zonder near misses in de meldingen; in Oefening 3 vindt `decider` de rol met de meeste kennis van een probleem.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_normal():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. In de hoek van normal accidents

        `normal(systems, line)` geeft de namen van de systemen in `systems` met complexe interacties en een strakke koppeling: beide scores op `line` of meer. `systems` is een dict zoals `C.SYSTEMS`, en `line` een getal. `found` begint als een lege lijst, en de `for` loopt door `systems.items()`, met de naam van elk systeem in `name` en de dict van het systeem in `entry`; bij een kloppende voorwaarde na `if` voegt `found.append(name)` de naam toe. Vervang de `...` door een voorwaarde: `entry["complexity"]` is minstens `line`, en `entry["coupling"]` is minstens `line`.

        De check roept `normal(C.SYSTEMS, 5)` aan, en dat moet `["nuclear plant", "trading bot", "coding agent"]` geven. Daarna `normal({"warehouse robot": {"complexity": 6, "coupling": 8}, "self-driving car": {"complexity": 8, "coupling": 9}}, 7)`, dat `["self-driving car"]` moet geven. Daarna volgen meer gevallen, onder andere met de lijn op 7, een systeem precies op de lijn en een lege dict.
        """),
        L.task("Laat de voorwaarde kloppen als beide scores minstens `line` zijn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_normal():
    box_normal = L.code_box("normal", lines=7)
    box_normal
    return (box_normal,)


@app.cell(hide_code=True)
def check_normal(box_normal):
    result_normal = L.check("normal", box_normal.value)
    result_normal
    return (result_normal,)


@app.cell(hide_code=True)
def hints_normal():
    L.hints(
        "normal",
        [
            "`entry[\"complexity\"] >= line` vraagt of de interacties complex genoeg zijn, en `entry[\"coupling\"] >= line` of de koppeling strak genoeg is. Welk woord verbindt de twee, zodat een systeem allebei nodig heeft?",
            "Controleer met de hand met `normal(C.SYSTEMS, 5)`: de kerncentrale scoort 9 en 9, de trading bot 7 en 9, en de coding agent 8 en 6. De dam scoort 2 en 8, met lineaire interacties; het onderzoekslab (8 en 2) en de chatassistent (7 en 3) hebben een losse koppeling, en het postkantoor en de spamfilter scoren op allebei lage cijfers. De check verwacht dus `[\"nuclear plant\", \"trading bot\", \"coding agent\"]`.",
            "`        if entry[\"complexity\"] >= line ___ entry[\"coupling\"] >= line:`",
        ],
        why="`entry[\"complexity\"] >= line and entry[\"coupling\"] >= line` houdt de systemen met beide scores op `line` of meer. De check laat eerst gevallen zien waarin geen score precies op de lijn ligt, zodat een functie met `>` pas bij de andere gevallen fout gaat, zoals bij `normal(C.SYSTEMS, 7)`, met precies 7 voor de interacties van de trading bot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_silent():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Stille teams

        `silent(reports, teams)` geeft de teams in `teams` zonder een enkele near miss in de meldingen. `reports` is een lijst zoals `C.REPORTS`, en `teams` een set zoals `C.TEAMS`. `speaking` begint als een lege `set()`, en de `for` loopt door `reports`, en haalt elke tuple uit elkaar in `team` en `kind`; bij een kloppende voorwaarde zet `speaking.add(team)` het team in `speaking`. Aan het eind geeft `teams - speaking` de teams buiten `speaking`. Vervang de `...` door een voorwaarde: `kind` is `"near miss"`.

        De check roept `silent(C.REPORTS, C.TEAMS)` aan, en dat moet `{"deploy", "training"}` geven. Daarna `silent([("ops", "near miss"), ("ml", "incident")], {"legal", "ml", "ops"})`, dat `{"legal", "ml"}` moet geven. Daarna volgen meer gevallen, onder andere met een melding van een andere soort, een lege lijst en een team met meldingen van beide soorten.
        """),
        L.task("Laat de voorwaarde kloppen als de melding een near miss is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_silent():
    box_silent = L.code_box("silent", lines=7)
    box_silent
    return (box_silent,)


@app.cell(hide_code=True)
def check_silent(box_silent):
    result_silent = L.check("silent", box_silent.value)
    result_silent
    return (result_silent,)


@app.cell(hide_code=True)
def hints_silent():
    L.hints(
        "silent",
        [
            "`kind` bevat de soort van een melding, zoals `\"incident\"`. Welke vergelijking vraagt of `kind` precies `\"near miss\"` is?",
            "Controleer met de hand met `silent(C.REPORTS, C.TEAMS)`: evals meldde twee near misses, data twee en support één, en deze drie teams komen in `speaking`. Deploy meldde drie incidenten en geen near miss, en training meldde niets. De check verwacht dus `{\"deploy\", \"training\"}`.",
            "`        if kind ___ \"near miss\":`",
        ],
        why="`kind == \"near miss\"` zet een team in `speaking` zodra het team één near miss meldt. De check laat eerst gevallen zien waarin elke melding een near miss of een incident is, zodat een functie met `kind != \"incident\"` pas bij de andere gevallen fout gaat, zoals bij `silent([(\"ops\", \"idea\"), (\"ml\", \"near miss\")], {\"ml\", \"ops\"})`, met een idee als melding van ops.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decider():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wie er beslist

        In een high-reliability organization gaat de beslissing over een onverwacht probleem naar wie het probleem het best kent, niet naar wie de hoogste rang heeft. `decider(crew, problem)` geeft de rol in `crew` met de meeste jaren ervaring met `problem`; bij een gelijke stand de eerste van deze rollen in `crew`. `crew` is een dict zoals `C.CREW`, en `problem` de naam van een probleem, zoals `"outage"`. `best` begint als een lege tekst `""` en `most` als `-1`; de `for` loopt door `crew.items()`, met elke rol in `role` en de dict van de rol in `entry`, en `years = entry["years"][problem]` is de ervaring met het probleem. Bij een kloppende voorwaarde gaat de rol naar `best`, en het aantal jaren naar `most`. Vervang de `...` door een voorwaarde: `years` is meer dan `most`.

        De check roept `decider(C.CREW, "outage")` aan, en dat moet `"on-call engineer"` geven. Daarna `decider(C.CREW, "bias")`, dat `"data scientist"` moet geven. Daarna volgen meer gevallen, onder andere met een lek, twee rollen met evenveel jaren en een lege dict.
        """),
        L.task("Laat de voorwaarde kloppen als de rol meer jaren ervaring met het probleem heeft dan het hoogste aantal tot nu toe."),
    ])
    return


@app.cell(hide_code=True)
def exercise_decider():
    box_decider = L.code_box("decider", lines=10)
    box_decider
    return (box_decider,)


@app.cell(hide_code=True)
def check_decider(box_decider):
    result_decider = L.check("decider", box_decider.value)
    result_decider
    return (result_decider,)


@app.cell(hide_code=True)
def hints_decider():
    L.hints(
        "decider",
        [
            "`years` is de ervaring van deze rol met het probleem, en `most` het hoogste aantal jaren van de eerdere rollen. Welke vergelijking vraagt of deze rol alle eerdere rollen verslaat?",
            "Controleer met de hand met `decider(C.CREW, \"outage\")`: de director heeft 1 jaar, de team lead 4, de security officer 2, de on-call engineer 6 en de data scientist 0. `best` wordt eerst de director, dan de team lead, dan de on-call engineer, en blijft daar. De check verwacht dus `\"on-call engineer\"`.",
            "`        if years ___ most:`",
        ],
        why="`years > most` geeft de beslissing alleen aan een rol met meer jaren dan elke eerdere rol. De check laat eerst gevallen zien waarin geen twee rollen evenveel jaren hebben, zodat een functie met `>=` pas bij de andere gevallen fout gaat, zoals bij `decider({\"night shift\": {\"rank\": 1, \"years\": {\"outage\": 3}}, \"day shift\": {\"rank\": 2, \"years\": {\"outage\": 3}}}, \"outage\")`, met de night shift als eerste.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_uber():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Op 18 maart 2018 reed in Tempe, Arizona, een testauto van Uber Advanced Technologies Group (ATG), bestuurd door het eigen systeem, een voetganger dood. Het systeem zag de voetganger 5,6 seconden voor de botsing, maar het ontwerp liet noodremmen om een botsing te verzachten niet toe, en de operator met de taak om in te grijpen keek naar een telefoon. In het rapport van 19 november 2019 noemde de NTSB, de Amerikaanse onderzoeksraad voor transport, drie tekortkomingen van Uber ATG als bijdrage aan het ongeluk, alle drie een gevolg van een gebrekkige veiligheidscultuur.
    """)
    return


@app.cell(hide_code=True)
def choice_uber_cell():
    choice_uber = L.choice(
        "uber",
        question="Wat raadde de NTSB Uber ATG aan?",
        options={
            "stop": "Voorgoed stoppen met testen van zelfrijdende auto's",
            "right": "Een systeem voor veiligheidsmanagement, met veiligheidsbeleid, risicobeheer, borging en bevordering van veiligheid",
            "staff": "De operators vervangen door zorgvuldigere mensen",
            "none": "Niets voor Uber ATG zelf: alle aanbevelingen gingen naar de federale dienst voor verkeersveiligheid, naar de staat Arizona en naar de vereniging van rijbewijsinstanties van de staten",
        },
        correct="right",
        why={
            "right": "Goed: aanbeveling H-19-52 vraagt Uber ATG om een systeem voor veiligheidsmanagement bij het testen van zelfrijdende systemen af te maken, met minstens veiligheidsbeleid, beheer van veiligheidsrisico's, borging van veiligheid en bevordering van veiligheid. Een cultuur verandert niet op bevel; zo'n systeem maakt er gewoonten van, zoals risico's beoordelen voor een test en melden wat bijna misging. Welke van je drie functies had naar de operator met de blik op de telefoon gevraagd?",
            "stop": "De NTSB zocht naar veiliger testen, niet naar een einde. Kwamen de tekortkomingen uit een cultuur, wat zou de cultuur veranderen?",
            "staff": "De NTSB noemde het toezicht van het bedrijf op de operators, niet alleen de ene operator. Kwamen de tekortkomingen uit een cultuur, wat zou de cultuur veranderen?",
            "none": "Ook deze drie kregen aanbevelingen, en één ging naar Uber ATG zelf. Kwamen de tekortkomingen uit de cultuur van het bedrijf, wat zou de cultuur veranderen?",
        },
    )
    choice_uber
    return (choice_uber,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) gaven rollen, beleid en drie lijnen AI een plek in een organisatie; hier bepaalde een veiligheidscultuur of deze rollen op tijd van problemen horen. Volgens je `normal` staan drie van de acht systemen op de grafiek van Perrow in de hoek van normal accidents: de kerncentrale, de trading bot en de coding agent, met kans op fouten met elkaar en een kettingreactie voordat iemand ingrijpt. Volgens je `silent` meldden twee van de vijf teams van het verzonnen bedrijf geen enkele near miss: deploy, met drie incidenten, en training, met helemaal niets. Volgens je `decider` beslist de on-call engineer bij een storing, de data scientist bij bias en de security officer bij een lek, terwijl de director, met de hoogste rang, bij geen van de drie beslist. Het ongeluk met de testauto van Uber ATG laat zien wat een gebrekkige veiligheidscultuur kost, en de NTSB antwoordde met een systeem voor veiligheidsmanagement. Hierna volgt op de route van dit domein *AI inkopen: leveranciers en contracten*: veel AI in een organisatie komt van buiten, en een contract bepaalt wat de organisatie mag weten en eisen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_uber, result_decider, result_normal, result_silent):
    L.wrap_up(result_normal, result_silent, result_decider, choice_uber)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
