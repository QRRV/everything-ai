# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-high-risk. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-high-risk", "nl")
    C = L.checks   # way_out, high_risk en high_risk_names, de systemen, gebieden en taken, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_retrain():
    quick_retrain = L.choice(
        "quick-retrain",
        question="Een logistiek bedrijf gebruikt een cv-screener, een systeem met een hoog risico, en traint de screener opnieuw op een manier die de aanbieder niet had gepland; het risico van de screener blijft hoog. Wie is de aanbieder van de opnieuw getrainde screener?",
        options={
            "maker": "Het bedrijf dat de screener maakte",
            "right": "Het logistieke bedrijf, met de eigen wijziging",
            "both": "Allebei, elk voor de helft van de plichten",
            "nobody": "Niemand, want een gewijzigd systeem valt buiten de AI Act tot het bedrijf dat het systeem maakte het opnieuw controleert en als nieuwe versie op de markt brengt",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 25, lid 1, punt b, maakt een substantiële wijziging waarna het risico hoog blijft de partij met de wijziging de aanbieder. Artikel 25 geldt alleen voor systemen met een hoog risico: hoe krijgt een systeem een hoog risico?",
            "maker": "Het bedrijf dat de screener maakte is na zo'n wijziging niet langer de aanbieder, volgens artikel 25, lid 2. Wie voerde de wijziging door? Zie [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl).",
            "both": "Artikel 25 geeft de hele rol van aanbieder door, en de vorige aanbieder hoeft alleen te helpen. Wie voerde de wijziging door? Zie [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl).",
            "nobody": "De wet blijft gelden voor het gewijzigde systeem, en artikel 25 zegt wie de aanbieder is. Wie voerde de wijziging door? Zie [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl).",
        },
    )
    quick_retrain
    return (quick_retrain,)


@app.cell(hide_code=True)
def quick_check_two_roles():
    quick_two_roles = L.choice(
        "quick-two-roles",
        question="Een ziekenhuis bouwt een eigen triagesysteem en gebruikt het systeem op de spoedeisende hulp. Welke rollen heeft het ziekenhuis volgens de AI Act?",
        options={
            "deployer": "Alleen gebruiksverantwoordelijke: het gebruikt het systeem",
            "right": "Zowel aanbieder als gebruiksverantwoordelijke",
            "provider": "Alleen aanbieder",
            "none": "Geen, want een ziekenhuis dat een systeem voor de eigen afdelingen bouwt brengt het systeem nooit op de markt, en de wet geldt alleen voor systemen in de verkoop",
        },
        correct="right",
        why={
            "right": "Goed: het ziekenhuis ontwikkelt het systeem en stelt het onder eigen naam in gebruik, en gebruikt het systeem op het werk. Een aanbieder van een systeem met een hoog risico heeft de meeste plichten: heeft een systeem voor triage op de spoedeisende hulp een hoog risico?",
            "deployer": "Door het gebruik is het ziekenhuis de gebruiksverantwoordelijke, en het bouwen geeft een tweede rol. Welke rol? Zie [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl).",
            "provider": "Door het bouwen en in gebruik stellen is het ziekenhuis de aanbieder, en het gebruik op het werk geeft een tweede rol. Welke rol? Zie [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl).",
            "none": "Een systeem in gebruik stellen voor eigen gebruik telt net zo goed als het op de markt brengen. Welke twee rollen volgen daaruit? Zie [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl).",
        },
    )
    quick_two_roles
    return (quick_two_roles,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De meeste plichten van de AI Act gelden voor systemen met een hoog risico: de aanbieders moeten risico's beheersen, data van goede kwaliteit gebruiken, logs bijhouden, instructies schrijven en mensen toezicht laten houden, en de gebruiksverantwoordelijken hebben eigen plichten, zoals je zag in [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl). De eerste vraag van een bedrijf over een systeem is dan ook of het systeem een hoog risico heeft, en artikel 6 beantwoordt de vraag met twee lijsten en een uitweg. In deze les lees je artikel 6 en bijlage III, en schrijf je functies die zeggen of een systeem uit bijlage III de uitweg heeft, of een systeem een hoog risico heeft, en welke systemen in een lijst een hoog risico hebben.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een apotheek. De meeste medicijnen staan in het open schap, en sommige medicijnen staan op een lijst: deze medicijnen krijg je alleen met een recept en de vragen van de apotheker. De lijst noemt niet elke pil apart: de lijst noemt soorten medicijnen en waarvoor de medicijnen dienen, en een lichte vorm van een medicijn van de lijst kan toch in het open schap staan. Bijlage III is zo'n lijst voor AI, en artikel 6, lid 3, zegt wanneer een toepassing van de lijst toch in het open schap blijft.
    """)
    return


@app.cell(hide_code=True)
def predict_fraud():
    guess_fraud = L.guess(
        "fraud",
        question="Een bank gebruikt twee AI-systemen: het ene systeem schat of iemand met een aanvraag voor een lening de lening kan terugbetalen, het andere markeert verdachte kaartbetalingen als mogelijke fraude. Welke van de twee krijgt volgens bijlage III een hoog risico? Antwoord voordat je verder leest.",
        options={
            "both": "Allebei: de bank gebruikt beide voor de eigen klanten",
            "right": "Alleen de kredietscorer",
            "fraud": "Alleen de fraudedetector",
            "none": "Geen van beide, want een bank is een privébedrijf, en bijlage III geldt alleen voor systemen van overheden voor de eigen diensten en uitkeringen",
        },
        reveal="**Alleen de kredietscorer.** Punt 5 van bijlage III, over de toegang tot essentiële particuliere en openbare diensten en uitkeringen, noemt systemen die de kredietwaardigheid van mensen beoordelen of een kredietscore geven, behalve systemen om financiële fraude op te sporen. Een lening kan beslissen of iemand een huis kan kopen of een bedrijf kan beginnen; een fraudedetector markeert betalingen, en beslist niet wie krediet krijgt. In Oefening 2 schrijf je de functie die zegt of een systeem een hoog risico heeft.",
    )
    guess_fraud
    return (guess_fraud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee routes.** Artikel 6 geeft twee routes waarlangs een AI-systeem een hoog risico krijgt. Lid 1 geeft de eerste route, via producten: een systeem heeft een hoog risico als het systeem een veiligheidscomponent is van een product onder de harmonisatiewetgeving van de Unie in bijlage I, of zelf zo'n product is, en als een derde dat product moet beoordelen voordat het product op de markt komt. Bijlage I noemt EU-wetten over de veiligheid van producten, waaronder de wetten over speelgoed, liften en medische hulpmiddelen. Sinds de Digital Omnibus over AI is een systeem voor alleen iets anders dan veiligheid, zoals gebruikers helpen, een product beter laten werken of de kwaliteit controleren, geen veiligheidscomponent, tenzij een storing van het systeem de gezondheid of de veiligheid in gevaar brengt. Lid 2 geeft de tweede route: AI-systemen uit bijlage III hebben een hoog risico. Bijlage III noemt toepassingen in acht gebieden: biometrie; kritieke infrastructuur, zoals water, gas, elektriciteit en wegverkeer; onderwijs en beroepsopleiding; werkgelegenheid, personeelsbeheer en toegang tot zelfstandige arbeid; essentiële particuliere en openbare diensten en uitkeringen, zoals krediet en triage bij spoed; rechtshandhaving; migratie, asiel en grenstoezicht; en rechtsbedeling en democratische processen. In de course is een systeem een dictionary met de keys `"name"`, `"annex_i"`, `"third_party"`, `"area"`, `"task"` en `"profiling"`, en `C.ANNEX_III` bevat de acht gebieden als korte Engelse woorden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De uitweg.** Niet elk systeem in een gebied van bijlage III heeft een hoog risico. Artikel 6, lid 3, geeft een uitweg: een systeem uit bijlage III heeft geen hoog risico als het systeem geen aanzienlijk risico op schade voor gezondheid, veiligheid of grondrechten geeft, ook doordat het de uitkomst van een beslissing niet wezenlijk beïnvloedt. Dat is zo als het systeem alleen een van vier kleine taken doet: (a) een beperkte procedurele taak, zoals documenten op soort sorteren; (b) het resultaat verbeteren van werk dat een mens al afrondde, zoals de tekst van een rapport; (c) patronen in beslissingen opsporen, of afwijkingen van eerdere patronen, zonder het oordeel van een mens te vervangen of te beïnvloeden zonder goede menselijke controle; (d) een taak ter voorbereiding van een beoordeling, zoals dossiers ordenen. De laatste zin van het lid sluit de uitweg weer af: een systeem uit bijlage III heeft altijd een hoog risico als het systeem natuurlijke personen profileert. Profileren is persoonsgegevens gebruiken om aspecten van een persoon te beoordelen, bijvoorbeeld om te voorspellen hoe deze persoon op het werk presteert of zich gedraagt. Een aanbieder met de uitweg legt volgens artikel 6, lid 4, de beoordeling vast voordat het systeem op de markt komt, registreert het systeem, en laat de documenten zien als de autoriteiten erom vragen. In Oefening 1 zegt `way_out(system)` of een systeem deze uitweg heeft, en in Oefening 2 volgt `high_risk(system, annex_iii)` beide routes.
        """),
        mo.md(r"""
        **Wanneer de regels gelden.** In het algemeen geldt de AI Act vanaf 2 augustus 2026, en de Digital Omnibus over AI schoof de regels voor systemen met een hoog risico op naar later: vanaf 2 december 2027 voor systemen met een hoog risico volgens artikel 6, lid 2, en bijlage III, en vanaf 2 augustus 2028 voor de systemen uit bijlage I. Artikel 6, lid 5, vraagt de Commissie om richtsnoeren met praktische voorbeelden van systemen met en zonder hoog risico. Ook voor artikel 25 telt het risico: de rol van aanbieder gaat alleen over bij een systeem met een hoog risico, zoals je zag in [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl). In Oefening 3 geeft `high_risk_names(systems, annex_iii)` de namen van de systemen met een hoog risico in een lijst.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-systeem met een hoog risico** | aa-IE-sis-teem met un HOOG rie-SIE-koo | een AI-systeem dat volgens de AI Act alleen onder strenge eisen op de markt mag, omdat het gezondheid, veiligheid of grondrechten ernstig kan raken, bijvoorbeeld bij werving, onderwijs, kredietverlening of rechtshandhaving | `high_risk(system, annex_iii)` |
        | **bijlage III** | BEI-laa-guh DRIE | de bijlage van de AI Act met de toepassingen van AI waardoor een systeem een hoog risico heeft, in acht gebieden zoals werk, onderwijs, essentiële diensten en rechtshandhaving; een systeem voor zo'n toepassing kan er toch buiten vallen als het alleen een kleine taak doet en niemand profileert | `C.ANNEX_III` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI, en de teksten zoals de teksten er op 2 december 2026 bij stonden. De keys van een systeem zijn een vereenvoudiging. Soms is een jurist nodig voor de vraag of een toepassing in een gebied van bijlage III valt, of een taak beperkt is en of een systeem mensen profileert. Bijlage III noemt de toepassingen ook veel uitgebreider dan in acht woorden, met uitzonderingen zoals systemen om financiële fraude op te sporen."),
        L.watch_out("Een hoog risico betekent geen verbod. Een systeem met een hoog risico mag op de markt komen en in gebruik zijn, onder de eisen van hoofdstuk III: de aanbieder beheerst de risico's, gebruikt data van goede kwaliteit, schrijft technische documentatie, houdt logs bij, laat mensen toezicht houden en laat het systeem keuren voordat het systeem op de markt komt, en de gebruiksverantwoordelijke heeft de plichten uit de les over rollen. Alleen een paar toepassingen zijn helemaal verboden, door artikel 5."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zie je of een AI-systeem een hoog risico heeft:

    1. Kijk naar de eerste route: is het systeem een veiligheidscomponent van een product uit bijlage I, of zo'n product, en moet een derde het product keuren voordat het op de markt komt? Dan heeft het systeem een hoog risico.
    2. Zoek anders het gebied van de toepassing in bijlage III. Een toepassing buiten de acht gebieden heeft volgens artikel 6 geen hoog risico.
    3. Bij een toepassing uit bijlage III: profileert het systeem mensen? Dan heeft het systeem een hoog risico, wat de taak ook is.
    4. Profileert het systeem niemand: doet het alleen een van de vier kleine taken van artikel 6, lid 3? Dan heeft het geen hoog risico, en legt de aanbieder vast waarom. Anders heeft het systeem een hoog risico.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SYSTEMS` bevat twaalf systemen, verzonnen door de course. Elk systeem is een dictionary: `"name"` bevat de naam; `"annex_i"` en `"third_party"` zeggen of het systeem deel is van een product uit bijlage I en of een derde dat product moet keuren; `"area"` bevat het gebied van bijlage III waarin het systeem gebruikt wordt, of een lege string voor geen gebied; `"task"` bevat `"influences"` voor een systeem dat de beslissing stuurt, of een van de vier kleine taken; en `"profiling"` zegt of het systeem mensen profileert. `C.ANNEX_III` bevat de acht gebieden, en `C.TASKS` de vijf taken. Voer de cel uit.
    """)
    return


@app.cell
def example_systems():
    _system = C.SYSTEMS[10]
    print(_system)
    print(_system["area"] in C.ANNEX_III, _system["area"] in ["education", "employment"])
    print(_system["profiling"] or _system["annex_i"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De dossierordenaar (`"case indexer"`) wordt gebruikt in het gebied `"justice"`. `in` vraagt of een waarde in een lijst staat: `"justice"` is een van de acht gebieden van `C.ANNEX_III`, dus is het eerste antwoord `True`, en `"justice"` staat niet in de lijst `["education", "employment"]`, dus is het tweede antwoord `False`. `or` geeft `True` als minstens een van de twee kanten `True` is: de dossierordenaar profileert niemand en is geen product uit bijlage I, dus zijn beide kanten `False`, en het antwoord ook. `and` geeft alleen `True` als beide kanten `True` zijn, en `not` maakt van `True` een `False`. In Oefening 1 schrijf je `way_out`, in Oefening 2 `high_risk`, en in Oefening 3 `high_risk_names`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_way_out():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een uitweg uit bijlage III

        `way_out(system)` geeft `True` voor een systeem uit bijlage III met de uitweg van artikel 6, lid 3, en anders `False`. `system` is een dictionary zoals in `C.SYSTEMS`. De lijst `ways` bevat de vier kleine taken, en een systeem heeft de uitweg als de taak, `system["task"]`, een van de vier is en het systeem niemand profileert, zodat `system["profiling"]` gelijk is aan `False`. Vervang de `...` door deze voorwaarde.

        De check roept `way_out(C.SYSTEMS[7])` aan, en dat moet `True` geven. Daarna `way_out(C.SYSTEMS[1])`, dat `False` moet geven, en `way_out(C.SYSTEMS[0])`, dat `False` moet geven. Daarna meer gevallen, met de twaalf systemen van `C.SYSTEMS` en tien soorten systemen erbij.
        """),
        L.task("Geef een systeem een uitweg als de taak een van de vier in `ways` is en het systeem niemand profileert."),
    ])
    return


@app.cell(hide_code=True)
def exercise_way_out():
    box_way_out = L.code_box("way_out", lines=6)
    box_way_out
    return (box_way_out,)


@app.cell(hide_code=True)
def check_way_out(box_way_out):
    result_way_out = L.check("way_out", box_way_out.value)
    result_way_out
    return (result_way_out,)


@app.cell(hide_code=True)
def hints_way_out():
    L.hints(
        "way_out",
        [
            "`system[\"task\"]` bevat de taak van het systeem, `ways` de vier kleine taken, en `in` vraagt of een waarde in een lijst staat. `system[\"profiling\"]` is `True` voor een systeem dat mensen profileert, en de laatste zin van artikel 6, lid 3, neemt zo'n systeem de uitweg af: welk woord maakt van `True` een `False`, en welk woord verbindt de twee delen?",
            "Controleer met de hand met `way_out(C.SYSTEMS[11])`, de risicoprofiler: dit systeem bereidt een beoordeling voor de politie voor, een van de vier kleine taken, en profileert mensen, en zo neemt de laatste zin van artikel 6, lid 3, de uitweg af. De check verwacht dus `False`.",
            "`    if system[___] in ___ and not system[___]:`",
        ],
        why="`system[\"task\"] in ways and not system[\"profiling\"]` vraagt beide delen van artikel 6, lid 3: een van de vier kleine taken, en geen profilering. De check laat eerst gevallen zien waarin het enige systeem met een kleine taak niemand profileert, zodat het weglaten van `not system[\"profiling\"]` alleen pas bij de andere gevallen fout gaat, zoals bij de risicoprofiler.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_high_risk():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De twee routes van artikel 6

        `high_risk(system, annex_iii)` geeft `True` als artikel 6 het systeem `system` een hoog risico geeft, en anders `False`; `annex_iii` is een lijst met gebieden, zoals `C.ANNEX_III`. De eerste `if` is de route van bijlage I: een deel van een product dat een derde moet keuren. De tweede route is bijlage III: het gebied van het systeem, `system["area"]`, staat in `annex_iii`, en het systeem heeft geen uitweg. In het vak is `way_out` de eigen versie van de course van Oefening 1, zodat een foutje daar niet doorwerkt. Vervang de `...` door de voorwaarde van de tweede route.

        De check roept `high_risk(C.SYSTEMS[0], C.ANNEX_III)` aan, en dat moet `True` geven. Daarna `high_risk(C.SYSTEMS[2], C.ANNEX_III)`, dat `False` moet geven, en `high_risk(C.SYSTEMS[5], C.ANNEX_III)`, dat `True` moet geven. Daarna meer gevallen, met alle twaalf systemen erbij.
        """),
        L.task("Geef een systeem een hoog risico als het gebied in `annex_iii` staat en het systeem geen uitweg heeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_high_risk():
    box_high_risk = L.code_box("high_risk", lines=7)
    box_high_risk
    return (box_high_risk,)


@app.cell(hide_code=True)
def check_high_risk(box_high_risk):
    result_high_risk = L.check("high_risk", box_high_risk.value)
    result_high_risk
    return (result_high_risk,)


@app.cell(hide_code=True)
def hints_high_risk():
    L.hints(
        "high_risk",
        [
            "`system[\"area\"]` bevat het gebied van het systeem, en `in` vraagt of het gebied in de lijst `annex_iii` staat. In het vak krijgt `way_out` het systeem en geeft `True` voor een systeem met de uitweg van artikel 6, lid 3, en zo'n systeem heeft geen hoog risico: welk woord draait dat antwoord om, en welk woord verbindt de twee delen?",
            "Controleer met de hand met `high_risk(C.SYSTEMS[7], C.ANNEX_III)`, de documentsorteerder: dit systeem wordt gebruikt in het gebied `\"migration\"`, een van de acht gebieden, en sorteert alleen visumdossiers op soort, een beperkte procedurele taak, en profileert niemand. De check verwacht dus `False`.",
            "`    if system[___] in ___ and not ___(___):`",
        ],
        why="`system[\"area\"] in annex_iii and not way_out(system)` vraagt beide delen van de tweede route: een gebied van bijlage III, en geen uitweg. De check laat eerst gevallen zien waarin elk systeem in een gebied van bijlage III de beslissing stuurt, zodat het weglaten van `not way_out(system)` alleen pas bij de andere gevallen fout gaat, zoals bij de documentsorteerder.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_names():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De systemen met een hoog risico in een lijst

        `high_risk_names(systems, annex_iii)` geeft de namen van de systemen in de lijst `systems` met een hoog risico, op volgorde. In het vak is `high_risk` de eigen versie van de course van Oefening 2. Een list comprehension zoals `[n * 2 for n in numbers if n > 0]` bouwt een lijst in één regel: het deel voor `for` zegt wat er in de lijst komt, en het deel na `if` welke items blijven. Vervang de `...` door een list comprehension met `system["name"]` voor elk systeem met een hoog risico volgens `high_risk` met `annex_iii`.

        De check roept `high_risk_names(C.SYSTEMS[:3], C.ANNEX_III)` aan, en dat moet `["CV ranker", "exam grader"]` geven. Daarna `high_risk_names(C.SYSTEMS[3:5], C.ANNEX_III)`, dat `["credit scorer", "grid balancer"]` moet geven, en `high_risk_names(C.SYSTEMS[:5], ["education"])`, dat `["exam grader"]` moet geven. Daarna meer gevallen, met alle twaalf systemen en een lege lijst erbij.
        """),
        L.task("Geef de namen van de systemen in `systems` met een hoog risico volgens `high_risk`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_names():
    box_names = L.code_box("high_risk_names", lines=3)
    box_names
    return (box_names,)


@app.cell(hide_code=True)
def check_names(box_names):
    result_names = L.check("high_risk_names", box_names.value)
    result_names
    return (result_names,)


@app.cell(hide_code=True)
def hints_names():
    L.hints(
        "high_risk_names",
        [
            "In een list comprehension gaat `for system in systems` door de lijst `systems`, het deel voor `for` komt in de nieuwe lijst, hier de naam van elk systeem, en het deel na `if` beslist welke systemen blijven. In het vak krijgt `high_risk` één systeem en de lijst `annex_iii`, en geeft `True` voor een systeem met een hoog risico: wat komt er voor `for`, en wat komt er na `if`?",
            "Controleer met de hand met `high_risk_names(C.SYSTEMS[5:8], C.ANNEX_III)`: de liftbesturing en de scanlezer zijn delen van producten uit bijlage I met een keuring door een derde, en de documentsorteerder doet alleen een beperkte procedurele taak. De check verwacht dus `[\"lift controller\", \"scan reader\"]`.",
            "`    return [system[___] for system in ___ if ___(system, ___)]`",
        ],
        why="`[system[\"name\"] for system in systems if high_risk(system, annex_iii)]` houdt elk systeem met een hoog risico volgens artikel 6 over, via een van de twee routes, en geeft de naam. De check laat eerst gevallen zien waarin elk systeem in een gebied van bijlage III een hoog risico heeft en geen systeem een product uit bijlage I is, zodat een voorwaarde met alleen `system[\"area\"] in annex_iii` alleen pas bij de andere gevallen fout gaat, zoals bij de liftbesturing en de documentsorteerder.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een systeem dat sollicitanten profileert

    Gebruik de afbeeldingen van je `way_out`, `high_risk` en `high_risk_names`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een bedrijf verkoopt werkgevers een systeem dat sollicitaties leest en voor elke sollicitant uit de gegevens van de sollicitant een profiel van vaardigheden en persoonlijkheid schrijft, voor de recruiter, en de recruiter beslist daarna. Volgens het bedrijf bereidt het systeem de beslissing alleen voor. Heeft het systeem een hoog risico, en vanaf wanneer gelden de regels?",
        options={
            "right": "Ja: het profileert mensen, dus geldt de uitweg niet; vanaf 2 december 2027",
            "prepares": "Nee: het bereidt alleen de beslissing van de recruiter voor",
            "human": "Nee, want een mens neemt de laatste beslissing",
            "later": "Pas als een nationale autoriteit het systeem op een eigen lijst zet, want de AI Act laat elke lidstaat zelf zeggen welke systemen voor werving een hoog risico hebben",
        },
        correct="right",
        why={
            "right": "Goed: werving staat in punt 4 van bijlage III, en een systeem dat mensen profileert heeft volgens de laatste zin van artikel 6, lid 3, altijd een hoog risico, ook als het systeem een beslissing alleen voorbereidt. De regels gelden vanaf 2 december 2027. Welke plichten heeft het bedrijf dan als aanbieder?",
            "prepares": "Een beoordeling voorbereiden is een van de vier kleine taken, en toch geldt de uitweg niet voor een systeem dat mensen profileert (de laatste zin van artikel 6, lid 3). Wat doet dit systeem met de gegevens van elke sollicitant?",
            "human": "Een mens met de laatste beslissing haalt een systeem niet uit bijlage III; de uitweg vraagt naar de taak en naar profilering. Wat doet dit systeem met de gegevens van elke sollicitant?",
            "later": "Bijlage III hoort bij de AI Act zelf, en is in elke lidstaat hetzelfde. Bij welk gebied van bijlage III hoort werving?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen](/course/open/law-ai-act-roles?lang=nl) zag je wie welke rol heeft rond een AI-systeem; hier zag je wanneer een systeem een hoog risico heeft, en dus wanneer de zwaarste plichten van deze rollen gelden. Met je `way_out` hebben vier van de tien soorten systemen een uitweg uit bijlage III, de vier kleine taken zonder profilering. Met je `high_risk` hebben zeven van de twaalf systemen een hoog risico, twee via bijlage I en vijf via bijlage III. Met je `high_risk_names` staat de risicoprofiler op de lijst, hoewel het systeem alleen een beoordeling voorbereidt, omdat het mensen profileert. In *Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes* kijk je naar plichten voor systemen met en zonder hoog risico.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_high_risk, result_names, result_way_out):
    L.wrap_up(result_way_out, result_high_risk, result_names, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
