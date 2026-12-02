# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-scope. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-scope", "nl")
    C = L.checks   # reaches, exception en covered, de twaalf systemen, de 27 lidstaten, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl) en [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_force():
    quick_force = L.choice(
        "quick-force",
        question="De AI Act trad op 1 augustus 2024 in werking. Welke delen van de wet golden op deze dag?",
        options={
            "all": "Alle delen",
            "right": "Geen enkel deel: het eerste deel gold vanaf 2 februari 2025",
            "bans": "Alleen de verboden praktijken",
            "high": "De regels voor systemen met een hoog risico, want om deze regels stelde de Commissie de wet in de eerste plaats voor",
        },
        correct="right",
        why={
            "right": "Goed: in werking treden is iets anders dan gelden, en het eerste deel, de verboden praktijken, gold pas een half jaar later. Een bedrijf vraagt eerst nog iets anders: geldt de wet wel voor het bedrijf?",
            "all": "Door in werking te treden werd de verordening deel van het recht van de EU; de delen gaan pas later gelden, in stappen. Welk deel kwam eerst, en wanneer? Zie [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl).",
            "bans": "De verboden praktijken kwamen eerst, maar niet op deze dag: vanaf welke dag golden de verboden praktijken? Zie [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl).",
            "high": "De regels voor een hoog risico kwamen als laatste, nadat de Digital Omnibus de regels verschoof. Welk deel gold eerst, en vanaf wanneer? Zie [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl).",
        },
    )
    quick_force
    return (quick_force,)


@app.cell(hide_code=True)
def quick_check_infers():
    quick_infers = L.choice(
        "quick-infers",
        question="Twee thermostaten springen aan bij 19 °C. De ene gebruikt een getal dat iemand instelde, de andere vond de 19 in een logboek van eerdere dagen. Welke is een AI-systeem volgens de definitie van de AI Act?",
        options={
            "both": "Allebei, want de twee doen hetzelfde",
            "right": "De thermostaat met de 19 uit het logboek, want deze leidt af",
            "neither": "Geen van beide",
            "set": "De thermostaat met het getal dat iemand instelde, want iemand koos het getal met zorg en het systeem doet precies wat de persoon wilde",
        },
        correct="right",
        why={
            "right": "Goed: de definitie kijkt naar hoe een systeem aan de output komt, en een regel die iemand schreef leidt niets af. De definitie is de eerste vraag van deze les; wat beslist verder of de wet geldt?",
            "both": "Beide springen aan bij 19 °C; de definitie kijkt naar hoe elke thermostaat bij het getal komt. Welke leidt af? Zie [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl).",
            "neither": "Een van de twee vond het getal in data. Bij welk woord van de definitie past dat? Zie [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl).",
            "set": "Een regel die iemand schreef is het ene geval dat de definitie uitsluit, hoe zorgvuldig het getal ook gekozen is. Welke leidt af? Zie [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl).",
        },
    )
    quick_infers
    return (quick_infers,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een wet heeft grenzen. Voordat een bedrijf vraagt aan welke regels van de AI Act het moet voldoen, moet het bedrijf weten of de wet wel geldt: is wat het maakt een AI-systeem, bereikt het systeem de EU, en zet een van de uitzonderingen het systeem buiten de wet? Een bedrijf in Canada kan onder de wet vallen zonder kantoor in de EU, en een leger in Frankrijk valt erbuiten. In deze les lees je het artikel over de reikwijdte, artikel 2, en schrijf je functies die zeggen of de wet een systeem bereikt, welke uitzondering een systeem buiten de wet zet, en voor welke systemen uit een lijst de wet geldt.

    **Een voorbeeld uit het dagelijks leven.** Denk aan de regels van een zwembad. De regels gelden voor iedereen in het water, waar iemand ook woont, en voor een club uit een andere stad die het bad een avond huurt. Voor een zwembad in de tuin van de buren gelden de regels niet, en de badmeesters trainen 's ochtends vroeg met eigen regels. Om te weten of een regel voor jou geldt, kijk je naar waar je zwemt en wat je daar doet, niet naar waar je vandaan komt.
    """)
    return


@app.cell(hide_code=True)
def predict_canada():
    guess_canada = L.guess(
        "canada",
        question="Een bedrijf in Canada draait een AI-systeem op eigen servers in Canada. Het systeem geeft een score aan mensen die een lening aanvragen, voor een bank in Spanje, en de bank gebruikt de scores. Geldt de AI Act voor het bedrijf? Antwoord voordat je verder leest.",
        options={
            "no": "Nee: het bedrijf zit in Canada",
            "office": "Alleen als het bedrijf een kantoor in de EU heeft",
            "right": "Ja: de output wordt in de EU gebruikt",
            "never": "Nee: het systeem bleef in Canada, en een wet van de EU kan alleen bereiken wat er op de grond van de lidstaten gebeurt",
        },
        reveal="**Ja.** Artikel 2, lid 1, punt c, noemt aanbieders en gebruiksverantwoordelijken in een derde land als de output van het AI-systeem in de Unie wordt gebruikt. Overweging 22 geeft de reden: voorkomen dat bedrijven om de verordening heen werken, en mensen in de Unie goed beschermen. Zonder dit punt kon een bedrijf buiten de wet blijven door het werk net over de grens te doen. In Oefening 1 schrijf je de functie die zegt of de wet een systeem bereikt.",
    )
    guess_canada
    return (guess_canada,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat telt.** De wet begint bij een definitie. In [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl) las je de definitie deel voor deel: volgens artikel 3, punt 1, is een AI-systeem "een op een machine gebaseerd systeem dat is ontworpen om met verschillende niveaus van autonomie te werken", dat uit de input die het krijgt afleidt hoe het output maakt, zoals voorspellingen, content, aanbevelingen of beslissingen. De definitie volgt de definitie van de OESO, waarvan de lidstaten in november 2023 een herziene versie goedkeurden. Een systeem met alleen regels die mensen schreven leidt niets af en is geen AI-systeem. In de data van de course zegt de key `"infers"` of een systeem afleidt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Waar de wet geldt.** Artikel 2 legt de reikwijdte vast. Het eerste lid somt op voor wie de wet geldt. Eerst voor aanbieders die in de Unie AI-systemen op de markt brengen of in gebruik stellen, of AI-modellen voor algemene doeleinden op de markt brengen, of de aanbieders nu in de Unie of in een derde land gevestigd zijn. Dan voor gebruiksverantwoordelijken die in de Unie gevestigd zijn of zich in de Unie bevinden. En dan voor aanbieders en gebruiksverantwoordelijken in een derde land, als de output van het AI-systeem in de Unie wordt gebruikt. Een aanbieder maakt een systeem en brengt het op de markt, een gebruiksverantwoordelijke gebruikt het op het werk; een latere les gaat over deze rollen. De lijst gaat verder met importeurs, distributeurs, makers van producten, vertegenwoordigers en betrokken personen in de Unie. **Territoriale reikwijdte** betekent de plaatsen en partijen waarvoor een wet geldt; de AI Act geldt voor wie een AI-systeem in de EU op de markt brengt, waar de aanbieder ook gevestigd is, voor wie het systeem in de EU op het werk gebruikt, en voor bedrijven buiten de EU als de output van het systeem in de EU wordt gebruikt. Deze lijst noemt niet de plaats waar de maker van een systeem zit. In de course is een systeem een dictionary met de keys `"maker"`, `"market"`, `"user"` en `"output"`, elk met een land, en in Oefening 1 zegt `reaches(system, eu)` of de wet het systeem bereikt.
        """),
        mo.md(r"""
        **Waar de wet niet geldt.** Hetzelfde artikel noemt uitzonderingen. De wet geldt niet op terreinen buiten het Unierecht, en niet voor AI-systemen die alleen voor militaire doeleinden, defensie of nationale veiligheid op de markt komen, in gebruik worden gesteld of worden gebruikt, door wie dan ook. Het woord alleen telt: een dronecamera die aan een leger en aan boeren wordt verkocht is niet alleen voor het leger, en de politie is geen nationale veiligheid. Ook geldt de wet niet voor AI-systemen of modellen die speciaal zijn ontwikkeld en in gebruik gesteld met wetenschappelijk onderzoek en ontwikkeling als enig doel, en niet voor onderzoek, testen en ontwikkeling voordat een systeem op de markt komt; testen onder reële omstandigheden valt wel onder de wet. Iemand die AI gebruikt voor een zuiver persoonlijke activiteit buiten een beroep heeft geen van de plichten van een gebruiksverantwoordelijke, terwijl de maker van het systeem de eigen plichten houdt. Vrije opensourcesystemen vallen buiten de wet, tenzij een systeem als AI-systeem met een hoog risico op de markt komt of in gebruik wordt gesteld, of onder artikel 5 of 50 valt. Artikel 5 bevat de verboden praktijken, en artikel 50 de transparantieplichten, zoals een chatbot die moet zeggen dat het een AI is. In Oefening 2 geeft `exception(system)` de uitzondering die een systeem buiten de wet zet, en in Oefening 3 zet `covered(systems, eu)` de drie vragen samen.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **territoriale reikwijdte** | tee-rie-too-rie-AA-luh REIK-wij-tuh | de plaatsen en partijen waarvoor een wet geldt; de AI Act geldt voor wie een AI-systeem in de EU op de markt brengt, waar de aanbieder ook gevestigd is, voor wie het systeem in de EU op het werk gebruikt, en voor bedrijven buiten de EU als de output van het systeem in de EU wordt gebruikt | `reaches(system, eu)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI, en de teksten zoals de teksten er op 2 december 2026 bij stonden. De keys en de doelen in de data van de course zijn een vereenvoudiging: of een systeem in de EU op de markt komt, of alleen voor militaire doeleinden wordt gebruikt, kan een vraag voor een jurist zijn."),
        L.watch_out("Buiten de AI Act is niet buiten elke wet. Artikel 2 zegt dat de wet niets afdoet aan de Europese regels over persoonsgegevens, zoals de AVG, en een systeem dat de AI Act niet bereikt kan nog steeds onder deze regels vallen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit of de AI Act voor een systeem geldt:

    1. Kijk naar de definitie: leidt het systeem af hoe het output maakt, of volgt het alleen regels die mensen schreven?
    2. Kijk of het systeem de EU bereikt: komt het in de EU op de markt, zit de gebruiker in de EU, of wordt de output in de EU gebruikt? De plaats van de maker telt niet.
    3. Kijk naar de uitzonderingen: alleen militair, defensie of nationale veiligheid; alleen wetenschappelijk onderzoek; vrije open source, zolang het systeem geen hoog risico heeft, geen verboden praktijk is en geen transparantieplicht heeft.
    4. Alleen bij ja, ja en nee geldt de wet voor het systeem; dan zegt het risiconiveau welke regels gelden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SYSTEMS` bevat twaalf systemen, verzonnen door de course. Elk systeem is een dictionary: `"maker"`, `"market"`, `"user"` en `"output"` bevatten een land, `"infers"` zegt of het systeem afleidt, `"purpose"` waar het systeem voor is, `"open_source"` of het systeem vrije open source is, en `"risk"` het niveau in de risicopiramide. `C.EU` is een lijst van de 27 lidstaten van de EU. De landen en de namen van de systemen zijn Engels, net als in de code, zoals `"Spain"` (Spanje) en `"credit scores"` (kredietscores). Voer de cel uit.
    """)
    return


@app.cell
def example_systems():
    _system = C.SYSTEMS[1]
    print(_system)
    print(len(C.EU))
    print(_system["maker"] in C.EU, _system["output"] in C.EU)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het bedrijf dat de kredietscores maakt zit in Canada, en `_system["maker"] in C.EU` geeft `False`. Een bank in Spanje gebruikt de scores, en `_system["output"] in C.EU` geeft `True`: volgens punt c van artikel 2, lid 1, bereikt de wet het systeem. `in` werkt op een lijst zoals op een dictionary: het vraagt of de waarde een van de elementen is. In Oefening 1 schrijf je `reaches`, in Oefening 2 `exception`, en in Oefening 3 `covered`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_reaches():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Bereikt de wet het systeem

        `reaches(system, eu)` geeft `True` als de AI Act het systeem `system` bereikt, en anders `False`. `system` is een dictionary zoals de systemen in `C.SYSTEMS`, en `eu` is een lijst met landen, zoals `C.EU`. De loop gaat door een lijst met keys met `for key in ...:`, `system[key]` is het land onder de key `key`, en `system[key] in eu` vraagt of dat land in de EU ligt; zodra een land in de EU ligt, stopt `return True` de functie. Van de vier keys `"maker"`, `"market"`, `"user"` en `"output"` passen er alleen drie bij een punt van artikel 2, lid 1. Vervang de `...` door de lijst met deze drie keys.

        De check roept `reaches({"maker": "Japan", "market": "Italy", "user": "Italy", "output": "Italy"}, ["Italy", "Spain"])` aan, en dat moet `True` geven. Daarna `reaches({"maker": "Canada", "market": "Canada", "user": "Canada", "output": "Spain"}, ["Italy", "Spain"])`, dat `True` moet geven, en `reaches({"maker": "Italy", "market": "Canada", "user": "Canada", "output": "Canada"}, ["Italy", "Spain"])`, dat `False` moet geven. Daarna meer gevallen, met de twaalf systemen van `C.SYSTEMS` erbij.
        """),
        L.task("Geef de drie keys waarvan het land een systeem onder de wet brengt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reaches():
    box_reaches = L.code_box("reaches", lines=6)
    box_reaches
    return (box_reaches,)


@app.cell(hide_code=True)
def check_reaches(box_reaches):
    result_reaches = L.check("reaches", box_reaches.value)
    result_reaches
    return (result_reaches,)


@app.cell(hide_code=True)
def hints_reaches():
    L.hints(
        "reaches",
        [
            "`system[key]` is het land onder `key`, en `system[key] in eu` vraagt of dat land in de EU ligt. Welke drie van de vier keys `\"maker\"`, `\"market\"`, `\"user\"` en `\"output\"` passen bij de drie punten van artikel 2, lid 1: op de markt brengen, een gebruiksverantwoordelijke in de EU, en output die in de EU wordt gebruikt?",
            "Controleer met de hand met `reaches(C.SYSTEMS[9], C.EU)`, de routeplanner: een bedrijf in Portugal gebruikt de routeplanner, al werd het systeem in de Verenigde Staten gekocht en wordt de output in Brazilië gebruikt. De check verwacht dus `True`.",
            "`    for key in [\"market\", ___, ___]:`",
        ],
        why="`[\"market\", \"user\", \"output\"]` bevat de drie plaatsen van artikel 2, lid 1: de markt van punt a, de gebruiker van punt b en de output van punt c. De check laat eerst gevallen zien waarin de markt en de gebruiker in hetzelfde land liggen, zodat het weglaten van een van de twee alleen pas bij de andere gevallen fout gaat, zoals bij de routeplanner van een bedrijf in Portugal.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_exception():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke uitzondering geldt

        `exception(system)` geeft welke uitzondering uit artikel 2 het systeem `system` buiten de AI Act zet, of `"no exception"`. `system["purpose"]` zegt waar het systeem voor is: `"military"` voor alleen militair, defensie of nationale veiligheid, `"research"` voor alleen wetenschappelijk onderzoek, en `"mixed"` voor militair en civiel gebruik, en `"police"` of `"work"` voor de rest; de eerste `if` geeft deze twee uitzonderingen al, met `return system["purpose"]`. `system["open_source"]` is `True` voor een vrij opensourcesysteem, en `system["risk"]` is het risiconiveau: `"unacceptable"`, `"high"`, `"limited"` of `"minimal"` (onaanvaardbaar, hoog, beperkt of minimaal). Open source zet een systeem alleen buiten de wet als het systeem geen hoog risico heeft, geen verboden praktijk is en geen transparantieplicht heeft, en dat is alleen bij minimaal risico. Vervang de `...` door de voorwaarde voor de uitzondering `"open source"`.

        De check roept `exception({"purpose": "work", "open_source": True, "risk": "minimal"})` aan, en dat moet `"open source"` geven. Daarna `exception({"purpose": "work", "open_source": True, "risk": "high"})`, dat `"no exception"` moet geven, en `exception({"purpose": "work", "open_source": False, "risk": "minimal"})`, dat `"no exception"` moet geven. Daarna meer gevallen, met de twaalf systemen van `C.SYSTEMS` en elk risiconiveau erbij.
        """),
        L.task("Laat een opensourcesysteem alleen bij minimaal risico gaan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_exception():
    box_exception = L.code_box("exception", lines=7)
    box_exception
    return (box_exception,)


@app.cell(hide_code=True)
def check_exception(box_exception):
    result_exception = L.check("exception", box_exception.value)
    result_exception
    return (result_exception,)


@app.cell(hide_code=True)
def hints_exception():
    L.hints(
        "exception",
        [
            "`system[\"open_source\"]` is `True` of `False`, en `system[\"risk\"]` is een van `\"unacceptable\"`, `\"high\"`, `\"limited\"` en `\"minimal\"`. Artikel 2, lid 12, laat een opensourcesysteem gaan, tenzij het systeem een hoog risico heeft, een verboden praktijk is of een transparantieplicht heeft: welk niveau blijft er over, en welk woord verbindt de twee voorwaarden?",
            "Controleer met de hand met `exception(C.SYSTEMS[7])`, de open chatbot: de chatbot is open source, en toch moet een chatbot zeggen dat het een AI is: het risico is `\"limited\"`. De check verwacht dus `\"no exception\"`.",
            "`    if system[___] and system[___] == ___:`",
        ],
        why="`system[\"open_source\"] and system[\"risk\"] == \"minimal\"` laat een open systeem alleen bij minimaal risico gaan. De check laat eerst gevallen zien waarin een open systeem een minimaal of een hoog risico heeft, zodat `!= \"high\"` in plaats van `== \"minimal\"` alleen pas bij de andere gevallen fout gaat, zoals bij de open chatbot, met een beperkt risico.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Voor welke systemen de wet geldt

        `covered(systems, eu)` geeft de namen van de systemen in de lijst `systems` waarvoor de AI Act geldt: een systeem dat afleidt, dat de wet bereikt, en waarvoor geen uitzondering geldt. In het vak zijn `reaches` en `exception` de eigen versies van de course van Oefening 1 en 2, zodat een fout daar niet doorwerkt. De loop gaat door de systemen met `for system in systems:`, `system["infers"]` zegt of een systeem afleidt, en `names.append(system["name"])` voegt de naam toe aan de lijst `names`. Vervang de `...` door de voorwaarde voor een systeem waarvoor de wet geldt.

        De check roept `covered(C.SYSTEMS[:4], C.EU)` aan, de eerste vier systemen, en dat moet `["CV screener", "credit scores"]` geven. Daarna `covered(C.SYSTEMS[4:8], C.EU)`, dat `["drone camera", "open chatbot"]` moet geven, en `covered(C.SYSTEMS[8:11], ["Poland"])`, dat `["police risk score"]` moet geven. Daarna meer gevallen, met alle twaalf systemen erbij.
        """),
        L.task("Houd elk systeem dat afleidt, dat de wet bereikt en waarvoor geen uitzondering geldt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=7)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "`system[\"infers\"]` is `True` voor een systeem dat afleidt, `reaches(system, eu)` zegt of de wet het systeem bereikt, en `exception(system)` geeft `\"no exception\"` als er geen uitzondering geldt. Welk woord verbindt de drie, zodat alle drie moeten kloppen?",
            "Controleer met de hand met `covered(C.SYSTEMS[11:], C.EU)`, alleen de thermostaat: de thermostaat bereikt de EU en heeft geen uitzondering, maar volgt een regel die iemand schreef en leidt niets af. De check verwacht dus `[]`.",
            "`        if system[___] and reaches(___, ___) and exception(___) == ___:`",
        ],
        why="`system[\"infers\"] and reaches(system, eu) and exception(system) == \"no exception\"` stelt de drie vragen op volgorde. De check laat eerst gevallen zien waarin elk systeem afleidt, zodat het weglaten van `system[\"infers\"]` alleen pas bij de andere gevallen fout gaat, zoals bij de thermostaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Waar het systeem wordt gebruikt

    Gebruik de afbeeldingen van je `reaches`, `exception` en `covered`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een bedrijf in Utrecht maakt een systeem dat sollicitaties sorteert, en verkoopt het alleen aan werkgevers in Canada, en de werkgevers gebruiken het systeem daar. Een bedrijf in Canada maakt hetzelfde soort systeem en verkoopt het aan werkgevers in Duitsland. Wat zegt artikel 2, lid 1, over de twee?",
        options={
            "right": "De wet bereikt het systeem uit Canada, verkocht in Duitsland, en volgens de drie punten niet dat uit Utrecht",
            "dutch": "Alleen het systeem uit Utrecht valt onder de wet, want de maker zit in de EU",
            "both": "Allebei vallen onder de wet, want een systeem voor sollicitaties heeft overal een hoog risico",
            "neither": "Geen van beide valt onder de wet, want de wet geldt alleen voor bedrijven die in de EU gevestigd zijn en de systemen ook in de EU verkopen, en dat doet geen van de twee bedrijven",
        },
        correct="right",
        why={
            "right": "Goed: de wet volgt een systeem naar waar het systeem in de EU op de markt komt, wordt gebruikt of wordt gelezen, wat het land van de maker ook is, en het systeem uit Utrecht staat op geen van de drie punten. Welke vragen komen hierna voor het systeem uit Canada, nu de wet het systeem bereikt?",
            "dutch": "Het land van de maker is geen van de drie plaatsen van artikel 2, lid 1. Waar komt elk systeem op de markt, en waar wordt het gebruikt?",
            "both": "Een hoog risico zegt welke regels gelden zodra de wet geldt, niet waar de wet geldt. Welk van de twee systemen komt in de EU op de markt?",
            "neither": "Punt a zegt het omgekeerde voor aanbieders: het maakt niet uit of een aanbieder in de Unie of in een derde land gevestigd is. Welk van de twee systemen wordt in de EU verkocht?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl) zag je vanaf welke dag elk deel van de AI Act geldt, en in [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl) wat als AI-systeem telt; hier zag je voor wie en waar de wet geldt. Met je `reaches` bereiken elf van de twaalf systemen de EU, vijf daarvan met een maker buiten de EU. Met je `exception` zet open source een systeem alleen bij minimaal risico buiten de wet. Met je `covered` geldt de wet voor zeven van de twaalf systemen. In *Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen* kijk je wie welke plichten heeft zodra de wet geldt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_covered, result_exception, result_reaches):
    L.wrap_up(result_reaches, result_exception, result_covered, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
