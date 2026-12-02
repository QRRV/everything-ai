# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-roles. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-roles", "nl")
    C = L.checks   # roles, becomes_provider en provider_of, de partijen, wijzigingen en ketens, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_reach():
    quick_reach = L.choice(
        "quick-reach",
        question="Een bedrijf in Japan verkoopt een AI-systeem aan een ziekenhuis in België, en het ziekenhuis gebruikt het systeem daar. Bereikt de AI Act het systeem?",
        options={
            "japan": "Nee: het bedrijf zit in Japan",
            "right": "Ja: het komt in de EU op de markt en wordt er gebruikt",
            "office": "Pas als het bedrijf een kantoor in de EU opent",
            "law": "Nee, want een wet van de EU geldt alleen voor bedrijven die in een van de lidstaten gevestigd zijn, en het bedrijf in Japan heeft daar geen kantoor",
        },
        correct="right",
        why={
            "right": "Goed: de wet volgt een systeem naar waar het systeem in de EU op de markt komt, wordt gebruikt of wordt gelezen, wat het land van de maker ook is. Daarna geeft de wet elke partij plichten naar wat de partij met het systeem doet: welke partijen doen mee aan deze verkoop?",
            "japan": "Het land van de maker is geen van de drie plaatsen van artikel 2, lid 1. Waar wordt het systeem verkocht en gebruikt? Zie [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).",
            "office": "Punt a van artikel 2, lid 1, geldt voor elke aanbieder, waar de aanbieder ook gevestigd is. Waar wordt het systeem verkocht en gebruikt? Zie [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).",
            "law": "Punt a zegt het omgekeerde: een aanbieder valt onder de wet, gevestigd in de EU of in een derde land. Waar wordt het systeem verkocht en gebruikt? Zie [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).",
        },
    )
    quick_reach
    return (quick_reach,)


@app.cell(hide_code=True)
def quick_check_personal():
    quick_personal = L.choice(
        "quick-personal",
        question="Iemand gebruikt thuis een chatbot om een vakantie te plannen. Welke plichten van een gebruiksverantwoordelijke heeft deze persoon volgens de AI Act?",
        options={
            "all": "Alle plichten, want de persoon gebruikt een AI-systeem",
            "right": "Geen: zuiver persoonlijk gebruik valt erbuiten",
            "logs": "Alleen de plicht om logs te bewaren",
            "maker": "Dezelfde plichten als het bedrijf dat de chatbot maakte, want de wet maakt iedereen die een systeem aanraakt verantwoordelijk voor het hele systeem",
        },
        correct="right",
        why={
            "right": "Goed: artikel 2 sluit de plichten uit van gebruiksverantwoordelijken die AI gebruiken voor een zuiver persoonlijke activiteit buiten een beroep. Een gebruiksverantwoordelijke is één rol uit de AI Act; wat kan een partij nog meer met een systeem doen?",
            "all": "Een AI-systeem gebruiken is niet genoeg voor deze plichten: welk soort gebruik sluit artikel 2 uit? Zie [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).",
            "logs": "Logs bewaren is een plicht van een gebruiksverantwoordelijke van een systeem met een hoog risico op het werk, en deze persoon plant thuis een vakantie. Welk soort gebruik sluit artikel 2 uit? Zie [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).",
            "maker": "Het bedrijf achter de chatbot houdt de eigen plichten. Voor iemand met een zuiver persoonlijke activiteit gelden geen plichten van een gebruiksverantwoordelijke. Welk deel van artikel 2 zegt dat? Zie [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).",
        },
    )
    quick_personal
    return (quick_personal,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een systeem voor sollicitaties gaat door veel handen voordat het één sollicitatie scoort: een bedrijf ontwikkelt het, een ander bedrijf brengt het de EU binnen, een winkel verkoopt het door, en een werkgever gebruikt het. Gaat er iets mis, dan is de vraag wie wat had moeten doen. De AI Act antwoordt met rollen: de wet geeft de meeste plichten aan de aanbieder, andere plichten aan de importeur, de distributeur en de gebruiksverantwoordelijke, en zegt wanneer een partij die een systeem wijzigt de rol van aanbieder overneemt. In deze les lees je de definities van de rollen in artikel 3 en de regel van artikel 25, en schrijf je functies die een partij de rollen geven, zeggen of een wijziging een nieuwe aanbieder maakt, en een keten van wijzigingen volgen tot de aanbieder aan het eind.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een elektrische fiets. Een fabriek buiten de EU bouwt de fiets en zet het eigen merk erop, een bedrijf in Rotterdam brengt de fiets binnen, een winkel verkoopt de fiets, en een bezorgdienst rijdt er elke dag op. Elke partij staat in voor het eigen deel: de fabriek voor hoe de fiets gebouwd is, het bedrijf in Rotterdam voor het binnenbrengen van een fiets die aan de regels voldoet, de winkel voor de verkoop met de papieren erbij, en de bezorgdienst voor het rijden zoals de papieren zeggen. Zet de winkel een sterkere motor op de fiets, dan staat de winkel in voor de fiets zoals de fiets nu is.
    """)
    return


@app.cell(hide_code=True)
def predict_brand():
    guess_brand = L.guess(
        "brand",
        question="Een bedrijf in de Verenigde Staten verkoopt een cv-screener, een systeem met een hoog risico, op de markt van de EU. Een bedrijf in Rotterdam koopt de screener en verkoopt de screener onder de eigen merknaam door aan werkgevers. Wie is de aanbieder van de screener die deze werkgevers gebruiken? Antwoord voordat je verder leest.",
        options={
            "us": "Het bedrijf in de Verenigde Staten: dat ontwikkelde de screener",
            "right": "Het bedrijf in Rotterdam: de eigen naam staat erop",
            "both": "Allebei, elk voor de helft van de plichten",
            "none": "Niemand, want het bedrijf dat de screener ontwikkelde zit buiten de EU, en het bedrijf in Rotterdam verkoopt alleen een systeem door dat het niet zelf bouwde",
        },
        reveal="**Het bedrijf in Rotterdam.** Volgens artikel 25, lid 1, geldt elke distributeur, importeur, gebruiksverantwoordelijke of andere derde als aanbieder van een systeem met een hoog risico als de partij de eigen naam of het eigen merk zet op een systeem met een hoog risico dat al op de markt is gebracht of in gebruik is gesteld. Het bedrijf in Rotterdam heeft dan de plichten van een aanbieder. Het bedrijf is ook geen importeur: een importeur brengt een systeem binnen met de naam van een bedrijf buiten de EU erop. In Oefening 2 schrijf je de functie die zegt of een wijziging een nieuwe aanbieder maakt.",
    )
    guess_brand
    return (guess_brand,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie een rol heeft.** De AI Act geeft de plichten aan operatoren: volgens artikel 3, punt 8, de aanbieder, de productfabrikant, de gebruiksverantwoordelijke, de gemachtigde, de importeur en de distributeur. De partij met de meeste plichten is de aanbieder: volgens artikel 3, punt 3, een natuurlijke persoon of rechtspersoon, overheidsinstantie, agentschap of ander orgaan dat een AI-systeem ontwikkelt of laat ontwikkelen, en het onder de eigen naam of het eigen merk op de markt brengt of in gebruik stelt, tegen betaling of gratis. Op de markt brengen betekent een systeem voor het eerst in de EU aanbieden. Aan het andere eind van de keten staat de gebruiksverantwoordelijke, een partij die een AI-systeem onder eigen verantwoordelijkheid gebruikt, tenzij het om een zuiver persoonlijke activiteit gaat, zoals je zag in [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een systeem naar de gebruiksverantwoordelijke brengen.** Tussen de twee staan de partijen die een systeem de EU binnenbrengen en doorverkopen. Een importeur is in de Unie gevestigd en brengt een AI-systeem op de markt met de naam of het merk van een persoon of bedrijf uit een derde land erop. Een distributeur is een andere partij in de toeleveringsketen dan de aanbieder of de importeur, en biedt een AI-systeem in de Unie op de markt aan: de distributeur verkoopt een systeem door en is geen van de twee andere. Een aanbieder buiten de EU kan een schriftelijk mandaat geven aan een gemachtigde, een partij in de Unie, om de plichten namens de aanbieder uit te voeren. Eén partij kan meer dan één rol hebben: een ziekenhuis met een eigen systeem voor de eigen afdelingen is aanbieder en gebruiksverantwoordelijke tegelijk. Een werkzoekende met een sollicitatie in het systeem heeft geen enkele rol: de wet beschermt zulke betrokken personen en legt geen plichten van een operator op. In de course is een partij een dictionary met de keys `"makes"`, `"imports"`, `"sells"` en `"uses"`, elk `True` of `False`, en in Oefening 1 geeft `roles(party)` de lijst met de rollen van de partij.
        """),
        mo.md(r"""
        **Wanneer een partij de aanbieder wordt.** Een systeem kan veranderen nadat het op de markt is gebracht, en artikel 25 zegt wanneer de rol van aanbieder dan overgaat. Volgens lid 1 geldt elke distributeur, importeur, gebruiksverantwoordelijke of andere derde in drie gevallen als aanbieder van een systeem met een hoog risico. Volgens punt a zet de partij de eigen naam of het eigen merk op een systeem met een hoog risico dat al op de markt is gebracht of in gebruik is gesteld. Volgens punt b voert de partij een substantiële wijziging door aan een systeem met een hoog risico, en houdt het systeem een hoog risico. Volgens punt c wijzigt de partij het beoogde doel van een AI-systeem zonder hoog risico, ook van een AI-systeem voor algemene doeleinden, zodat het systeem een hoog risico krijgt. Een substantiële wijziging is een wijziging aan een AI-systeem na het op de markt brengen of in gebruik stellen, niet voorzien of gepland door de aanbieder, met invloed op het voldoen aan de eisen voor systemen met een hoog risico, of met een ander doel dan het doel waarvoor het systeem is gekeurd. Het beoogde doel is het gebruik waarvoor de aanbieder een AI-systeem bedoelt, met de context en de omstandigheden van het gebruik. Gaat de rol over, dan geldt de vorige aanbieder niet langer als aanbieder van dat specifieke systeem; de vorige aanbieder moet wel nauw samenwerken met de nieuwe en de technische documentatie, de bekende beperkingen van het systeem en de nodige technische toegang geven, tenzij de vorige aanbieder duidelijk zei dat het systeem geen systeem met een hoog risico mocht worden. Een latere les kijkt welke systemen een hoog risico hebben. In de course is een wijziging een dictionary met de keys `"party"`, `"name"`, `"substantial"`, `"purpose"`, `"high_before"` en `"high_after"`; in Oefening 2 zegt `becomes_provider(change)` of artikel 25, lid 1, de partij de aanbieder maakt, en in Oefening 3 volgt `provider_of(chain)` een keten van wijzigingen tot de aanbieder aan het eind.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **aanbieder** | AAN-bie-der | volgens de AI Act de organisatie of persoon die een AI-systeem of een AI-model voor algemene doeleinden ontwikkelt of laat ontwikkelen en het onder eigen naam op de markt brengt of in gebruik neemt; de meeste verplichtingen liggen bij de aanbieder | `"provider"` |
        | **gebruiksverantwoordelijke** | guh-BRUIKS-fer-ant-woor-duh-luh-kuh | volgens de AI Act een organisatie of persoon die een AI-systeem onder eigen verantwoordelijkheid gebruikt in een beroepsmatige context, zoals een bank die een systeem voor kredietscoring inzet; persoonlijk, niet-beroepsmatig gebruik telt niet mee | `"deployer"` |
        | **substantiële wijziging** | sub-stan-SJEE-luh WEI-zi-ging | een wijziging aan een AI-systeem na het op de markt brengen of in gebruik stellen, niet gepland door de aanbieder, met invloed op het voldoen aan de regels of op het beoogde doel; wie zo'n wijziging aan een systeem met een hoog risico doorvoert, wordt de aanbieder van het gewijzigde systeem | `change["substantial"]` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI, en de teksten zoals de teksten er op 2 december 2026 bij stonden. De keys van een partij en van een wijziging zijn een vereenvoudiging: of een bedrijf een systeem op de markt brengt, of een wijziging substantieel is, kan een jurist nodig hebben, en een contract kan de plichten van een aanbieder anders verdelen."),
        L.watch_out("De plichten bij een rol verschillen, en de meeste liggen bij de aanbieder van een systeem met een hoog risico. Een gebruiksverantwoordelijke van zo'n systeem heeft eigen plichten: volgens artikel 26 moet de gebruiksverantwoordelijke het systeem volgens de gebruiksaanwijzing gebruiken, het toezicht geven aan mensen met de nodige bekwaamheid, opleiding en bevoegdheid, en de logs van het systeem minstens zes maanden bewaren. Latere lessen kijken naar deze plichten."),
        L.watch_out("In gesprekken over AI-diensten is een aanbieder vaak het bedrijf achter het model dat je via een API aanroept. In de AI Act heeft het woord een engere betekenis: de aanbieder van een systeem is wie het systeem ontwikkelt of laat ontwikkelen en onder de eigen naam op de markt brengt. Bouwt een bedrijf een eigen app op zo'n model en verkoopt het bedrijf de app als eigen app, dan is het bedrijf de aanbieder van de app; het bedrijf achter het model blijft de aanbieder van het model."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je de rollen rond een AI-systeem:

    1. Zet op een rij wat elke partij met het systeem doet: het ontwikkelen en onder eigen naam op de markt brengen, het van buiten de EU binnenbrengen, het doorverkopen, of het op het werk gebruiken.
    2. Geef elke partij de rollen: aanbieder, importeur, distributeur (een verkoper met geen van de twee andere rollen) en gebruiksverantwoordelijke. Eén partij kan meer dan één rol hebben, of geen enkele.
    3. Bekijk bij een systeem met een hoog risico elke wijziging nadat het systeem op de markt is gebracht: een eigen naam erop, een substantiële wijziging waarna het risico hoog blijft, of een nieuw doel waardoor het risico hoog wordt. Elk daarvan maakt de partij met de wijziging de aanbieder.
    4. Volg de wijzigingen op volgorde: de laatste partij die aanbieder werd, heeft de plichten van een aanbieder, en de vorige aanbieder moet helpen met documenten en toegang.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.PARTIES` bevat zeven partijen rond een cv-screener en twee andere systemen, verzonnen door de course. Elke partij is een dictionary: `"name"` bevat de naam, en `"makes"`, `"imports"`, `"sells"` en `"uses"` bevatten `True` of `False` voor wat de partij met een systeem doet. `C.CHANGES` bevat acht wijzigingen, en `C.CHAINS` zes ketens van wijzigingen. Voer de cel uit.
    """)
    return


@app.cell
def example_parties():
    _party = C.PARTIES[0]
    print(_party)
    print(_party["makes"] and _party["sells"])
    print(not _party["imports"], not _party["makes"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Rank Labs maakt de cv-screener en verkoopt de screener, dus `_party["makes"] and _party["sells"]` geeft `True`. `not` maakt van `True` `False` en van `False` `True`: Rank Labs importeert niets, dus `not _party["imports"]` geeft `True`, en Rank Labs maakt de screener, dus `not _party["makes"]` geeft `False`. In Oefening 1 schrijf je `roles`, in Oefening 2 `becomes_provider`, en in Oefening 3 `provider_of`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_roles():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De rollen van een partij

        `roles(party)` geeft de lijst met de rollen van de partij `party`, in de volgorde `"provider"`, `"importer"`, `"distributor"`, `"deployer"`. `party` is een dictionary zoals de dictionaries in `C.PARTIES`. De lijst `found` begint leeg, en elke `if` voegt een rol toe met `found.append`: `party["makes"]` geeft `"provider"`, `party["imports"]` geeft `"importer"`, en `party["uses"]` geeft `"deployer"`. Een distributeur is een partij die het systeem verkoopt en niet de aanbieder of de importeur is. Vervang de `...` door deze voorwaarde.

        De check roept `roles({"makes": False, "imports": False, "sells": True, "uses": False})` aan, en dat moet `["distributor"]` geven. Daarna `roles({"makes": False, "imports": False, "sells": False, "uses": True})`, dat `["deployer"]` moet geven, en `roles({"makes": True, "imports": False, "sells": False, "uses": True})`, dat `["provider", "deployer"]` moet geven. Daarna meer gevallen, met de zeven partijen van `C.PARTIES` erbij.
        """),
        L.task("Maak een partij distributeur als de partij het systeem verkoopt en niet de aanbieder of de importeur is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_roles():
    box_roles = L.code_box("roles", lines=12)
    box_roles
    return (box_roles,)


@app.cell(hide_code=True)
def check_roles(box_roles):
    result_roles = L.check("roles", box_roles.value)
    result_roles
    return (result_roles,)


@app.cell(hide_code=True)
def hints_roles():
    L.hints(
        "roles",
        [
            "`party[\"sells\"]` is `True` voor een partij die het systeem in de EU op de markt aanbiedt, en `not` maakt van `True` `False`. Artikel 3, punt 7, noemt zo'n partij een distributeur als de partij niet de aanbieder of de importeur is: welke twee keys zeggen dat een partij een van deze twee is, en welk woord verbindt de drie delen?",
            "Controleer met de hand met `roles(C.PARTIES[1])`: Polder Import brengt de cv-screener van Rank Labs de EU binnen en verkoopt de screener, en is daarmee importeur; artikel 3, punt 7, sluit importeurs uit van de distributeurs. De check verwacht dus `[\"importer\"]`.",
            "`    if party[___] and not party[___] and not party[___]:`",
        ],
        why="`party[\"sells\"] and not party[\"makes\"] and not party[\"imports\"]` volgt artikel 3, punt 7: een partij die het systeem verkoopt en niet de aanbieder of de importeur is. De check laat eerst gevallen zien waarin een partij die verkoopt niets maakt en niets importeert, zodat een vergeten `not` alleen pas bij de andere gevallen fout gaat, zoals bij Rank Labs, dat de cv-screener maakt en verkoopt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_becomes():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wanneer een wijziging een nieuwe aanbieder maakt

        `becomes_provider(change)` geeft `True` als artikel 25, lid 1, de partij van de wijziging `change` de aanbieder maakt, en anders `False`. `change` is een dictionary zoals de dictionaries in `C.CHANGES`: `change["name"]` is `True` als de partij de eigen naam op het systeem zet, `change["substantial"]` bij een substantiële wijziging, `change["purpose"]` bij een nieuw beoogd doel, en `change["high_before"]` en `change["high_after"]` zeggen of het systeem een hoog risico heeft voor en na de wijziging. De eerste `if` is punt a en de tweede punt b; elke `if` stopt de functie met `return True`. Bij een systeem met al een hoog risico is een nieuw doel zelf een substantiële wijziging; de tweede `if` vangt dat op. Vervang de `...` door de voorwaarde van punt c.

        De check roept `becomes_provider({"name": False, "substantial": False, "purpose": True, "high_before": False, "high_after": True})` aan, en dat moet `True` geven. Daarna `becomes_provider({"name": True, "substantial": False, "purpose": False, "high_before": True, "high_after": True})`, dat `True` moet geven, en `becomes_provider({"name": False, "substantial": False, "purpose": False, "high_before": True, "high_after": True})`, dat `False` moet geven. Daarna meer gevallen, met de acht wijzigingen van `C.CHANGES` erbij.
        """),
        L.task("Maak de partij de aanbieder als het nieuwe doel het systeem een hoog risico geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_becomes():
    box_becomes = L.code_box("becomes_provider", lines=9)
    box_becomes
    return (box_becomes,)


@app.cell(hide_code=True)
def check_becomes(box_becomes):
    result_becomes = L.check("becomes_provider", box_becomes.value)
    result_becomes
    return (result_becomes,)


@app.cell(hide_code=True)
def hints_becomes():
    L.hints(
        "becomes_provider",
        [
            "`change` is een dictionary met de keys `\"name\"`, `\"substantial\"`, `\"purpose\"`, `\"high_before\"` en `\"high_after\"`, elk `True` of `False`. Punt c van artikel 25, lid 1, gaat over een nieuw beoogd doel waardoor een systeem een hoog risico krijgt: welke key zegt dat het doel veranderde, welke zegt wat het systeem na de wijziging is, en welk woord verbindt de twee?",
            "Controleer met de hand met `becomes_provider(C.CHANGES[6])`: Lens Shop gebruikt de fototagger voor productfoto's, een nieuw doel, en de tagger heeft voor en na geen hoog risico. De check verwacht dus `False`.",
            "`    if change[___] and change[___]:`",
        ],
        why="`change[\"purpose\"] and change[\"high_after\"]` vraagt beide delen van punt c: een nieuw doel, en een hoog risico daarna. De check laat eerst gevallen zien waarin elk nieuw doel het systeem een hoog risico geeft, zodat het weglaten van `change[\"high_after\"]` alleen pas bij de andere gevallen fout gaat, zoals bij Lens Shop en de productfoto's.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chain():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De aanbieder aan het eind van een keten

        `provider_of(chain)` geeft de naam van de aanbieder van een systeem aan het eind van een keten van wijzigingen. `chain` is een dictionary zoals de dictionaries in `C.CHAINS`: `chain["maker"]` is de partij die het systeem maakte, en `chain["changes"]` de lijst met wijzigingen nadat het systeem op de markt kwam, op volgorde. In het vak is `becomes_provider` de eigen versie van de course van Oefening 2, zodat een fout daar niet doorwerkt. `provider` begint met de maker, en de loop gaat met `for change in chain["changes"]:` door de wijzigingen; als een wijziging de partij de aanbieder maakt, geeft `provider = change["party"]` de rol door. Vervang de `...` door de vraag of deze wijziging dat doet.

        De check roept `provider_of(C.CHAINS[0])` aan, en dat moet `"Rank Labs"` geven. Daarna `provider_of(C.CHAINS[1])`, dat `"Dijk Logistics"` moet geven, en `provider_of(C.CHAINS[2])`, dat `"Rivier Bank"` moet geven. Daarna meer gevallen, met alle zes de ketens erbij.
        """),
        L.task("Geef de rol van aanbieder door aan de partij van elke wijziging die de partij volgens artikel 25, lid 1, de aanbieder maakt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chain():
    box_chain = L.code_box("provider_of", lines=7)
    box_chain
    return (box_chain,)


@app.cell(hide_code=True)
def check_chain(box_chain):
    result_chain = L.check("provider_of", box_chain.value)
    result_chain
    return (result_chain,)


@app.cell(hide_code=True)
def hints_chain():
    L.hints(
        "provider_of",
        [
            "In het vak krijgt `becomes_provider` één wijziging en geeft `True` als de partij van de wijziging de aanbieder wordt. `change` is de wijziging waar de loop is, en `change[\"party\"]` de partij die de wijziging doorvoert. Wat komt er na `if`, zodat `provider` alleen doorschuift als artikel 25 dat zegt?",
            "Controleer met de hand met `provider_of(C.CHAINS[4])`: Meer Hospital gebruikt de chatbot van Wolk AI voor spoedtriage, een nieuw doel waardoor het risico hoog wordt. De check verwacht dus `\"Meer Hospital\"`.",
            "`        if ___(___):`",
        ],
        why="`becomes_provider(change)` stelt de vraag van artikel 25, lid 1, bij elke wijziging op volgorde, en de laatste partij met een ja als antwoord is de aanbieder aan het eind. De check laat eerst gevallen zien waarin elke wijziging die de rol doorgeeft een substantiële wijziging is, zodat een voorwaarde met `change[\"substantial\"]` alleen pas bij de andere gevallen fout gaat, zoals bij de chatbot van Wolk AI.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een bank die de scorer opnieuw traint

    Gebruik de afbeeldingen van je `roles`, `becomes_provider` en `provider_of`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een bank koopt via een importeur in Amsterdam een kredietscorer, een systeem met een hoog risico, van een bedrijf in de Verenigde Staten. Daarna traint de bank de scorer opnieuw op de eigen klanten, op een manier die het bedrijf niet had gepland, en de scorer houdt een hoog risico. Wie is de aanbieder van de opnieuw getrainde scorer, en wat blijft er over voor het bedrijf?",
        options={
            "right": "De bank; het bedrijf is niet langer de aanbieder, en moet de bank helpen met documenten en toegang",
            "firm": "Het bedrijf in de Verenigde Staten, want dat ontwikkelde de scorer",
            "importer": "De importeur in Amsterdam, want de importeur bracht de scorer de EU binnen",
            "nobody": "Niemand, want de wet geldt niet meer voor een systeem met een wijziging na het op de markt brengen, tot iemand de gewijzigde versie opnieuw als nieuw systeem op de markt brengt",
        },
        correct="right",
        why={
            "right": "Goed: de bank voerde een substantiële wijziging door aan een systeem met een hoog risico, en is volgens artikel 25, lid 1, punt b, nu de aanbieder; volgens lid 2 is het bedrijf niet langer de aanbieder van dat specifieke systeem, en moet het bedrijf nauw samenwerken met de bank. Welke plichten heeft de bank nu, als aanbieder en als gebruiksverantwoordelijke?",
            "firm": "Het bedrijf ontwikkelde de scorer, en artikel 25 geeft de rol van aanbieder door na een substantiële wijziging. Wie voerde de wijziging door?",
            "importer": "Een importeur brengt een systeem de EU binnen en houdt de eigen plichten, en de wijziging kwam van een andere partij. Van wie kwam de wijziging?",
            "nobody": "De wet blijft gelden voor het gewijzigde systeem, en artikel 25 zegt wie de plichten van de aanbieder heeft. Wie voerde de wijziging door?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen](/course/open/law-ai-act-scope?lang=nl) zag je voor wie de AI Act geldt; hier zag je welke rol elke partij heeft zodra de wet geldt. Met je `roles` hebben Meer Hospital en Office Hub elk twee rollen, en heeft de werkzoekende geen rol. Met je `becomes_provider` maken vier van de acht wijzigingen een nieuwe aanbieder, allemaal wijzigingen aan een systeem met een hoog risico daarna. Met je `provider_of` gaat de rol van aanbieder over in vier van de zes ketens. In *Wanneer heeft een systeem een hoog risico?* kijk je welke systemen een hoog risico hebben, en dus wanneer artikel 25 geldt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_becomes, result_chain, result_roles):
    L.wrap_up(result_roles, result_becomes, result_chain, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
