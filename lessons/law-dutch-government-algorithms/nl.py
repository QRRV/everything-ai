# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-dutch-government-algorithms. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-dutch-government-algorithms", "nl")
    C = L.checks   # missing, reclaim en to_do, de besluiten, ouders en vereisten van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wie houdt toezicht op algoritmes in Nederland](/course/open/law-dutch-supervision?lang=nl) en [Automatisch over mensen beslissen](/course/open/rai-automated-decisions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_supervisor():
    quick_supervisor = L.choice(
        "quick-supervisor",
        question="Welke toezichthouder zou volgens het ontwerp van de uitvoeringswet van de AI Act toezicht houden op een AI-systeem waarmee een gemeente over uitkeringen beslist?",
        options={
            "rdi": "De RDI",
            "right": "De AP, de Autoriteit Persoonsgegevens",
            "afm": "De AFM en DNB",
            "audit": "De Algemene Rekenkamer, want een gemeente hoort bij de overheid",
        },
        correct="right",
        why={
            "right": "Goed: beslissen over uitkeringen valt onder de hoog-risico AI-systemen van bijlage III, en het ontwerp geeft het meeste van bijlage III aan de AP. Welke regels moet de gemeente zelf volgen als de gemeente met zo'n systeem besluit?",
            "rdi": "De RDI en de ILT zouden toezicht houden op AI in kritieke infrastructuur, zoals het stroomnet, niet op uitkeringen. Wie krijgt het meeste van bijlage III? Zie [Wie houdt toezicht op algoritmes in Nederland](/course/open/law-dutch-supervision?lang=nl).",
            "afm": "De AFM en DNB zouden toezicht houden op AI van financiële instellingen, zoals banken en verzekeraars, en een gemeente is geen financiële instelling. Wie krijgt het meeste van bijlage III? Zie [Wie houdt toezicht op algoritmes in Nederland](/course/open/law-dutch-supervision?lang=nl).",
            "audit": "De Algemene Rekenkamer controleert de rijksoverheid, geen gemeenten, en is geen markttoezichthouder: de Rekenkamer rapporteert aan het parlement. Wie krijgt het meeste van bijlage III? Zie [Wie houdt toezicht op algoritmes in Nederland](/course/open/law-dutch-supervision?lang=nl).",
        },
    )
    quick_supervisor
    return (quick_supervisor,)


@app.cell(hide_code=True)
def quick_check_letter():
    quick_letter = L.choice(
        "quick-letter",
        question="Een brief zegt: \"Uw uitkering stopt op 1 maart. U kunt binnen zes weken bezwaar maken, op het adres hieronder.\" Wat heeft iemand nog nodig om goed bezwaar te maken?",
        options={
            "phone": "Een telefoonnummer",
            "date": "De datum van de brief",
            "right": "De reden van het besluit",
            "lawyer": "Een advocaat, want niemand mag zonder advocaat bezwaar maken tegen een besluit van de overheid",
        },
        correct="right",
        why={
            "right": "Goed: zonder de reden weet iemand niet welk feit of welke regel te betwisten is. Welke delen heeft een Nederlands besluit volgens de wet nodig?",
            "phone": "Een telefoonnummer helpt, maar zegt niet wat te betwisten is. Wat laat de brief weg dat iemand nodig heeft om tegen het besluit in te gaan? Zie [Automatisch over mensen beslissen](/course/open/rai-automated-decisions?lang=nl).",
            "date": "De datum telt voor de zes weken, maar zegt niet wat te betwisten is. Wat laat de brief weg dat iemand nodig heeft om tegen het besluit in te gaan? Zie [Automatisch over mensen beslissen](/course/open/rai-automated-decisions?lang=nl).",
            "lawyer": "In Nederland mag iedereen zonder advocaat bezwaar maken tegen een besluit. Wat laat de brief weg dat iemand nodig heeft om tegen het besluit in te gaan? Zie [Automatisch over mensen beslissen](/course/open/rai-automated-decisions?lang=nl).",
        },
    )
    quick_letter
    return (quick_letter,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Als een Nederlands bestuursorgaan over je beslist, bijvoorbeeld een uitkering stopt, een vergunning weigert of een beurs terugvordert, helpt er vaak een algoritme mee, en soms beslist het algoritme zelf. In [Automatisch over mensen beslissen](/course/open/rai-automated-decisions?lang=nl) zag je wat iemand nodig heeft om zo'n besluit aan te vechten, en in [Wie houdt toezicht op algoritmes in Nederland](/course/open/law-dutch-supervision?lang=nl) wie controleert of de regels nageleefd worden. Deze les gaat over de regels zelf: wat het Nederlandse bestuursrecht vraagt van elk besluit van de overheid, wie of wat het besluit ook voorbereidt, en hoe het Algoritmekader deze en andere regels voor overheidsalgoritmes bundelt. In deze les schrijf je een functie die de ontbrekende delen van een besluit vindt, een functie die een toeslag terugvordert naar verhouding van wat er misging, en een functie die de vereisten voor een rol in een fase van de levenscyclus kiest.

    **Een voorbeeld uit het dagelijks leven.** Een docent die je essay een onvoldoende geeft moet kunnen zeggen welke criteria je essay miste, en hoe je om een tweede blik kunt vragen. "De computer zei het" telt niet als reden, en een cijfer dat je niet kunt controleren evenmin. Een besluit van de overheid werkt net zo, met meer op het spel: geld, een huis, een vergunning.
    """)
    return


@app.cell(hide_code=True)
def predict_reclaim():
    guess_reclaim = L.guess(
        "reclaim",
        question="Een ouder, door de course bedacht, kreeg 8.000 euro kinderopvangtoeslag voor een jaar, en kon niet aantonen dat 400 van de 10.000 euro kosten van de kinderopvang betaald waren. Hoeveel vorderde de Belastingdienst tot oktober 2019 in de regel terug? Antwoord voordat je verder leest.",
        options={
            "right": "Alle 8.000 euro",
            "unpaid": "400 euro",
            "share": "320 euro",
            "nothing": "Niets, want 400 euro is slechts een klein deel van de kosten",
        },
        reveal="**Alle 8.000 euro**: tot oktober 2019 las de hoogste bestuursrechter de wet als alles of niets. Een ouder die niet alle kosten van de kinderopvang had betaald verloor in beginsel het hele recht op de toeslag, en het hele voorschot moest terug. Toen ging de rechter om: de Belastingdienst mag de toeslag nu verlagen in plaats van op nul te zetten. In oefening 2 bereken je wat een evenredige regel bij deze ouder zou terugvorderen: 320 euro.",
    )
    guess_reclaim
    return (guess_reclaim,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De Awb.** De Algemene wet bestuursrecht, de Awb, een wet van 1992, bevat de algemene regels voor hoe Nederlandse bestuursorganen besluiten: een gemeente, een ministerie, de Belastingdienst, de Dienst Uitvoering Onderwijs (DUO). Een besluit over iemand moet berusten op een deugdelijke motivering (artikel 3:46), of het besluit nu een uitkering toekent of een vergunning weigert. De motivering staat bij het besluit, samen met, waar het kan, het wettelijk voorschrift waarop het besluit berust (artikel 3:47). Het bestuursorgaan moet het besluit zorgvuldig voorbereiden: het verzamelt de kennis over de relevante feiten en de belangen die het nodig heeft (artikel 3:2). Waar de regel ruimte laat, weegt het deze belangen af, en het nadeel voor de betrokkenen mag niet onevenredig zijn aan de doelen van het besluit (artikel 3:4). Ten slotte zegt het besluit wie bezwaar kan maken, binnen welke termijn en waar (artikel 3:45); de termijn is zes weken. De afbeelding laat deze vijf delen zien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De beginselen van behoorlijk bestuur.** Plichten zoals deze horen bij de algemene beginselen van behoorlijk bestuur, waaraan een rechter elk besluit van de overheid toetst. Een deel staat in de Awb: zorgvuldigheid (artikel 3:2), een bevoegdheid alleen gebruiken voor het doel waarvoor de bevoegdheid gegeven is (artikel 3:3), evenredigheid (artikel 3:4) en motivering (artikelen 3:46 en 3:47). Andere komen van de rechters: het gelijkheidsbeginsel, dat gelijke gevallen gelijk behandelt, het vertrouwensbeginsel, dat een overheid aan duidelijke toezeggingen houdt, en het rechtszekerheidsbeginsel. Een rechter kan een besluit vernietigen dat een van deze beginselen schendt.
        """),
        mo.md(r"""
        **Als een algoritme besluit.** Geen van deze regels vervalt als software het besluit voorbereidt of neemt. Op 17 mei 2017 deed de Afdeling bestuursrechtspraak van de Raad van State, de hoogste bestuursrechter, uitspraak over vergunningen die het rekenprogramma AERIUS had berekend. De Afdeling zag dat een buitenstaander niet in zo'n programma kan kijken, en zo de uitkomst niet goed kan betwisten. Een bestuursorgaan dat met zo'n programma besluit moet dus de keuzes, gegevens en aannames openbaar maken, volledig, tijdig en uit eigen beweging, zodat anderen deze met redenen kunnen betwisten. In augustus 2018 vroeg de Afdeling advisering van de Raad van State om de zorgvuldigheid en de motivering strenger te lezen nu de overheid digitaal wordt. In de toeslagenaffaire richtte een strenge regel op grote schaal schade aan: tot oktober 2019 verloor een ouder die niet kon aantonen dat alle kosten betaald waren de hele toeslag, de regel van alles of niets. In twee uitspraken uit oktober 2019 las de rechter de wet minder streng: de Belastingdienst mag de toeslag nu verlagen, en in bijzondere omstandigheden geheel of gedeeltelijk afzien van terugvordering. Een wetsvoorstel om de waarborgen van de Awb te versterken, in 2024 in consultatie, zou evenredigheid ook laten gelden waar een wet geen ruimte laat, en vragen om een motivering die mensen begrijpen; volgens antwoorden van de regering op Kamervragen van 21 oktober 2026 gaat het voorstel eind 2027 naar het parlement. Regels in de Awb speciaal voor algoritmes zijn er nog niet: in juli 2025 besloot de regering na een consultatie deze regels verder te onderzoeken, nadat wetenschappers een plicht hadden voorgesteld om in begrijpelijke taal uit te leggen welke gegevens en welke beslisregels een besluit gebruikte.
        """),
        mo.md(r"""
        **Het Algoritmekader.** Het Algoritmekader is een website van het ministerie van Binnenlandse Zaken en Koninkrijksrelaties (BZK), gemaakt als hulpmiddel voor overheden die algoritmes gebruiken, AI inbegrepen. Het begon in juni 2023 als rapport en heet sinds 2024 het Algoritmekader; de nieuwste versie verscheen op 24 maart 2026. Het bundelt de vereisten die wetten zoals de AI Act, de AVG en de Awb aan overheidsalgoritmes stellen, 62 op de dag dat de course het las, met maatregelen die helpen om aan deze vereisten te voldoen, en hulpmiddelen. Het ordent de vereisten per onderwerp, zoals transparantie en menselijke controle, per rol, zoals de jurist en de ontwikkelaar, en per fase van de levenscyclus, genummerd van 0 tot 8, van de verantwoordelijkheden van de organisatie en de analyse van het probleem tot het uitfaseren van het algoritme. Twee vereisten komen uit de Awb: zorgvuldig besluiten, en duidelijk kunnen uitleggen waarom en hoe een algoritme tot een besluit leidt. De website zegt dat het overzicht niet volledig is. De vereisten binden omdat de wetten achter de vereisten binden; de maatregelen zijn advies.
        """),
        mo.md(r"""
        **De data.** `C.DECISIONS` bevat vijf besluiten die de course bedacht, elk een dict met de keys `"outcome"`, `"rule"`, `"facts"`, `"reason"` en `"objection"`: de uitkomst, de regel, de feiten, de reden en het bezwaar, met een leeg stuk tekst, `""`, voor een deel dat het besluit weglaat. `C.PARTS` bevat de vier delen om te toetsen: `["rule", "facts", "reason", "objection"]`. `C.PARENTS` bevat vijf ouders die de course bedacht, elk met een kinderopvangtoeslag voor een jaar, de kosten van de kinderopvang in dat jaar en het deel van de kosten dat de ouder als betaald kan aantonen, alles in euro. `C.REQUIREMENTS` bevat zes vereisten in de stijl van het Algoritmekader, elk een dict met de keys `"roles"` en `"phases"`: de rollen en de fasen, een keuze van de course. `C.ROLES` bevat de vier rollen, en `C.PHASES` de namen van de negen fasen, van `C.PHASES[0]` tot `C.PHASES[8]`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **Awb** (Algemene wet bestuursrecht) | aa-wee-BEE | de Nederlandse wet, van 1992, met de algemene regels voor hoe bestuursorganen besluiten: een besluit berust op een deugdelijke motivering met de regel en de feiten, is zorgvuldig voorbereid, geeft geen onevenredig nadeel, en zegt hoe je bezwaar maakt | `missing(decision, parts)` |
        | **algemene beginselen van behoorlijk bestuur** | al-ge-MEE-ne be-GIN-se-len van be-HOOR-lek be-STUUR | de beginselen waaraan een rechter elk besluit van de overheid toetst, zoals zorgvuldigheid, motivering, evenredigheid, gelijkheid, vertrouwen en rechtszekerheid; een deel staat in de Awb, de rest komt van de rechters | `reclaim(benefit, costs, paid)` |
        | **Algoritmekader** | al-go-RIT-me-kaa-der | een website van het ministerie van BZK voor overheden die algoritmes gebruiken, AI inbegrepen: de vereisten van de wet, maatregelen om aan deze vereisten te voldoen, en hulpmiddelen, per onderwerp, rol en fase van de levenscyclus | `to_do(requirements, role, phase)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de course deze bronnen op 2 december 2026 las. Het wetsvoorstel om de Awb te versterken is nog geen wet, en kan nog veranderen. De vijf delen van een besluit zijn een vereenvoudiging van de course: een echt besluit wordt beoordeeld op de hele motivering, en de ruimte om belangen af te wegen hangt af van de regel."),
        L.watch_out("De evenredige regel van `reclaim` is een regel van de course zelf. De rechter schreef in 2019 geen formule voor: de rechter zei dat de Belastingdienst de toeslag mag verlagen in plaats van op nul te zetten, en in bijzondere omstandigheden mag afzien van terugvordering. De vereisten in `C.REQUIREMENTS` zijn bedacht in de stijl van het Algoritmekader; gebruik voor echt werk de website zelf."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een besluit van een Nederlands bestuursorgaan te toetsen, met of zonder algoritme genomen:

    1. Noemt het besluit het wettelijk voorschrift waarop het berust? (artikel 3:47 van de Awb)
    2. Noemt het de feiten, en zijn deze feiten zorgvuldig verzameld? (artikelen 3:2 en 3:46)
    3. Zegt het waarom deze feiten volgens deze regel tot deze uitkomst leiden? (artikel 3:46)
    4. Als de regel ruimte laat: zijn de belangen afgewogen, en is het nadeel in verhouding tot het doel? (artikel 3:4)
    5. Zegt het wie bezwaar kan maken, waar en binnen welke termijn? (artikel 3:45; de termijn is zes weken)
    6. Voor het bestuursorgaan zelf: welke vereisten van het Algoritmekader gelden voor je rol, in deze fase van de levenscyclus?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.vstack([
        mo.md(r"""
        ### Uitgewerkt voorbeeld

        De cel neemt de gestopte uitkering uit `C.DECISIONS`, laat de uitkomst zien, vergelijkt de regel en de feiten met `""`, en laat `C.PARTS` zien. Daarna rekent de cel het deel van de kosten uit dat de ouder van de gok niet betaalde, en bekijkt de cel één vereiste van `C.REQUIREMENTS`: de rollen, of fase 4 een van de fasen is, en de naam van deze fase in `C.PHASES`. Voer de cel uit.
        """),
    ])
    return


@app.cell
def example_benefit():
    benefit = C.DECISIONS["benefit stopped"]
    print(benefit["outcome"])
    print(benefit["rule"] == "", benefit["facts"] == "")
    print(C.PARTS)
    print((10000 - 9600) / 10000)
    care = C.REQUIREMENTS["decide with care"]
    print(care["roles"], 4 in care["phases"], C.PHASES[4])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `benefit["rule"] == ""` geeft `True`: het besluit zegt dat de uitkering stopt, maar niet volgens welke regel. `benefit["facts"] == ""` geeft `False`: het besluit noemt wel een feit, een inkomen van 2.150 euro per maand. Zonder de regel kan niemand zien of dit inkomen te hoog is. De ouder van de gok kon 400 van 10.000 euro kosten niet aantonen, een deel van `0.04`. `care["roles"]` geeft een lijst, en `4 in care["phases"]` vraagt of `4` een van de getallen in de lijst `care["phases"]` is: dat klopt, en `C.PHASES[4]` is `development`, de fase van het ontwikkelen. In oefening 1 geeft `missing` de lege delen van een besluit; in oefening 2 geeft `reclaim` hoeveel van een toeslag terug moet volgens een evenredige regel; in oefening 3 geeft `to_do` de vereisten voor een rol in een fase.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat ontbreekt er aan het besluit?

        `missing(decision, parts)` geeft een lijst met de delen die een besluit leeg laat. `decision` is een dict zoals in `C.DECISIONS`, met `""` voor een deel dat het besluit weglaat, en `parts` is een lijst met de delen om te toetsen, zoals `C.PARTS`. De startcode loopt met een for-loop elk deel `part` van `parts` af, en zet het met `append` in de lijst `gaps` als de voorwaarde geldt; na de for-loop geeft de functie `gaps` terug. Vervang de `...` door een voorwaarde die `True` is als `decision` het deel `part` leeg laat.

        De check roept `missing(C.DECISIONS["grant reclaimed"], C.PARTS)` aan, en dat moet `["rule", "facts", "reason", "objection"]` geven. Daarna `missing(C.DECISIONS["permit refused"], C.PARTS)`, dat `[]` moet geven. Daarna volgen meer gevallen, onder andere met de gestopte uitkering en een kortere lijst met delen.
        """),
        L.task("Laat de voorwaarde van `missing` gelden als `decision` het deel `part` leeg laat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=7)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "`decision[part]` geeft wat `decision` bij het deel `part` zegt, zoals de feiten, en `\"\"` is een leeg stuk tekst. Welke vergelijking is `True` als deze twee hetzelfde zijn?",
            "Controleer met de hand met `C.DECISIONS[\"grant reclaimed\"]`: dit besluit geeft alleen de uitkomst, en de regel, de feiten, de reden en het bezwaar zijn allemaal `\"\"`. De check verwacht dus alle vier de delen van `C.PARTS`: `[\"rule\", \"facts\", \"reason\", \"objection\"]`.",
            "`        if decision[___] == ___:`",
        ],
        why="`decision[part] == \"\"` is `True` als het besluit het deel van deze ronde van de for-loop leeg laat. De check laat eerst gevallen zien waarin een besluit elk deel leeg laat of geen enkel deel, zodat `decision[\"rule\"] == \"\"`, dat in elke ronde naar de regel kijkt, pas bij de andere gevallen fout gaat, zoals bij de gestopte uitkering, met wel de feiten maar niet de regel.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reclaim():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel moet er terug?

        `reclaim(benefit, costs, paid)` geeft hoeveel een ouder van een kinderopvangtoeslag terugbetaalt, volgens een evenredige regel van de course: hetzelfde deel van de toeslag als het deel van de kosten dat niet betaald is. `benefit` is de toeslag voor het jaar in euro, `costs` de kosten van de kinderopvang in dat jaar, en `paid` het deel van de kosten dat de ouder als betaald kan aantonen. De startcode geeft `0` terug als `paid` gelijk aan `costs` is of meer, en rekent anders `unpaid` uit, het deel van de kosten dat niet betaald is. Vervang de `...` door het deel van `benefit` dat past bij het deel van `costs` dat `unpaid` is.

        De check roept `reclaim(8000, 10000, 0)` aan, en dat moet `8000.0` geven. Daarna `reclaim(8000, 10000, 10000)`, dat `0` moet geven. Daarna volgen meer gevallen, onder andere met de ouder van de gok.
        """),
        L.task("Laat `reclaim` het deel van `benefit` geven dat past bij het onbetaalde deel van `costs`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reclaim():
    box_reclaim = L.code_box("reclaim", lines=6)
    box_reclaim
    return (box_reclaim,)


@app.cell(hide_code=True)
def check_reclaim(box_reclaim):
    result_reclaim = L.check("reclaim", box_reclaim.value)
    result_reclaim
    return (result_reclaim,)


@app.cell(hide_code=True)
def hints_reclaim():
    L.hints(
        "reclaim",
        [
            "`unpaid` is het deel van de kosten dat niet betaald is, `costs` alle kosten, en `benefit` de hele toeslag. Een aandeel is een deel gedeeld door het geheel: welk deel van `benefit` moet terug?",
            "Controleer met de hand met `reclaim(8000, 10000, 0)`: er is niets betaald, dus is `unpaid` alle `10000`, het onbetaalde deel is `10000 / 10000`, en dat is `1.0`, dus gaat de hele toeslag terug. De check verwacht dus `8000.0`.",
            "`    return ___ * ___ / ___`",
        ],
        why="`benefit * unpaid / costs` neemt het deel van de toeslag dat past bij het deel van de kosten dat niet betaald is. De check laat eerst gevallen zien waarin de ouder niets of alles betaalde, zodat `benefit`, de hele toeslag, pas bij de andere gevallen fout gaat, zoals bij de ouder van de gok: volgens de regel van alles of niets van voor 2019 gaat er 8.000 euro terug, volgens de evenredige regel 320.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_to_do():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke vereisten zijn nu van jou?

        `to_do(requirements, role, phase)` geeft een lijst met de vereisten die voor een rol in een fase van de levenscyclus gelden. `requirements` is een dict zoals `C.REQUIREMENTS`, met voor elk vereiste een dict met de keys `"roles"`, een lijst met rollen, en `"phases"`, een lijst met nummers van fasen. `role` is een rol, zoals `"lawyer"`, en `phase` een getal van 0 tot 8. De startcode loopt met een for-loop elke naam `name` van `requirements` af. Bij elke naam neemt de code de dict van het vereiste als `requirement`, en zet de code `name` met `append` in de lijst `names` als de voorwaarde geldt; na de for-loop geeft de functie `names` terug. Vervang de `...` door een voorwaarde die `True` is als `role` een van de rollen van `requirement` is en `phase` een van de fasen.

        De check roept `to_do(C.REQUIREMENTS, "project lead", 2)` aan, en dat moet `["decide with care", "explain the decision", "assess privacy risks", "human oversight"]` geven. Daarna `to_do(C.REQUIREMENTS, "policy", 4)`, dat `["decide with care", "no discrimination"]` moet geven. Daarna volgen meer gevallen, onder andere met de jurist in fase 1 en een rol die bij geen enkel vereiste hoort.
        """),
        L.task("Laat de voorwaarde van `to_do` gelden als `role` en `phase` allebei bij `requirement` passen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_do():
    box_to_do = L.code_box("to_do", lines=8)
    box_to_do
    return (box_to_do,)


@app.cell(hide_code=True)
def check_to_do(box_to_do):
    result_to_do = L.check("to_do", box_to_do.value)
    result_to_do
    return (result_to_do,)


@app.cell(hide_code=True)
def hints_to_do():
    L.hints(
        "to_do",
        [
            "`requirement[\"roles\"]` geeft de lijst met rollen van het vereiste, en `requirement[\"phases\"]` de lijst met nummers van fasen. `in` vraagt of een waarde in een lijst staat: staat `role` in de ene lijst, en `phase` in de andere? Allebei moeten gelden.",
            "Controleer met de hand met `to_do(C.REQUIREMENTS, \"policy\", 4)`: \"decide with care\" heeft `\"policy\"` onder de rollen en `4` onder de fasen, en \"no discrimination\" ook; elk ander vereiste heeft geen van beide. De check verwacht dus `[\"decide with care\", \"no discrimination\"]`.",
            "`        if ___ in requirement[___] and ___ in requirement[___]:`",
        ],
        why="`role in requirement[\"roles\"] and phase in requirement[\"phases\"]` is alleen `True` als de rol en de fase allebei passen. De check laat eerst gevallen zien waarin elk vereiste bij allebei past of bij geen van beide, zodat `or`, of een voorwaarde op alleen de rol, pas bij de andere gevallen fout gaat, zoals bij de jurist in fase 1, met nog niets te doen voor de archivering.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Waarom het programma openen?

    In de uitspraak van 17 mei 2017 over het rekenprogramma AERIUS zei de Afdeling bestuursrechtspraak van de Raad van State dat een bestuursorgaan dat met zo'n programma besluit, de keuzes, gegevens en aannames achter het programma openbaar moet maken, volledig, tijdig en uit eigen beweging.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Waarom vroeg de rechter hierom?",
        options={
            "reuse": "Zodat andere bestuursorganen het programma kunnen hergebruiken",
            "right": "Zodat de betrokkenen het besluit kunnen controleren en met redenen kunnen betwisten",
            "source": "Omdat de AVG eist dat elk programma van de overheid open source is",
            "court": "Zodat de rechter zelf elke berekening opnieuw kan doen, want rechters moeten elk getal controleren voordat een vergunning gegeven mag worden",
        },
        correct="right",
        why={
            "right": "Goed: wie een vergunning wil betwisten, kan niet in het programma kijken, en niemand kan ingaan tegen keuzes en gegevens die niet te zien zijn. Welk artikel van de Awb vraagt om een deugdelijke motivering?",
            "reuse": "Hergebruik kan een goed idee zijn, maar het ging de rechter om de mensen die het besluit raakt. Wat konden deze mensen niet zolang niemand in het programma kon kijken?",
            "source": "De AVG eist zoiets niet, en de rechter baseerde de uitspraak niet op de AVG. Wat kon iemand die de vergunning wilde betwisten niet?",
            "court": "Rechters doen niet elke berekening opnieuw. De rechter vroeg om openheid voor de partijen. Wat kon iemand die de vergunning wilde betwisten niet?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Automatisch over mensen beslissen](/course/open/rai-automated-decisions?lang=nl) zag je wat iemand nodig heeft om een besluit aan te vechten; hier zag je dat de Nederlandse wet het vraagt van elk besluit van de overheid, genomen door een mens of door een algoritme. In [Wie houdt toezicht op algoritmes in Nederland](/course/open/law-dutch-supervision?lang=nl) zag je wie de regels controleert; de Awb en de algemene beginselen van behoorlijk bestuur zijn de regels waaraan een rechter één besluit toetst. Je `missing` vond dat slechts één van de vijf besluiten elk deel geeft. Volgens je `reclaim` betalen de vijf ouders samen 11.860 euro terug, waar alles of niets 28.000 euro zou nemen. Volgens je `to_do` heeft een ontwikkelaar iets te doen in zes van de negen fasen, zoals het Algoritmekader de vereisten per rol en fase ordent. In *Drie manieren om AI te reguleren: de EU, de VS en China* vergelijk je de regels van Nederland en de EU met de regels van twee andere grote machten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_missing, result_reclaim, result_to_do):
    L.wrap_up(result_missing, result_reclaim, result_to_do, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
