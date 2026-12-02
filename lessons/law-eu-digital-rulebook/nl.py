# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-eu-digital-rulebook. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-eu-digital-rulebook", "nl")
    C = L.checks   # very_large, gatekeeper en overdue, de zes diensten, de zes bedrijven en de zeven incidenten, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_office():
    quick_office = L.choice(
        "quick-office",
        question="Wie houdt sinds de Digital Omnibus over AI toezicht op een AI-systeem dat deel uitmaakt van een zeer groot onlineplatform, volgens artikel 75 van de AI Act?",
        options={
            "national": "De markttoezichthouder van het land waar de aanbieder gevestigd is",
            "right": "Het AI-bureau van de Europese Commissie",
            "notified": "Een aangemelde instantie",
            "nobody": "Niemand: een platform valt alleen onder de DSA",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 75 is alleen het AI-bureau bevoegd voor een AI-systeem dat een zeer groot onlineplatform of een zeer grote onlinezoekmachine is, of daar deel van uitmaakt. Welke wet bepaalt of een platform zeer groot is?",
            "national": "Een markttoezichthouder houdt toezicht op de meeste AI-systemen; artikel 75 maakt wel een uitzondering voor zeer grote platforms. Wie houdt daar toezicht op? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "notified": "Een aangemelde instantie controleert sommige systemen met een hoog risico voordat de systemen op de markt komen, en houdt geen toezicht. Wie dan wel? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "nobody": "Een platform kan tegelijk onder de DSA en de AI Act vallen. Welke instantie noemt artikel 75? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
        },
    )
    quick_office
    return (quick_office,)


@app.cell(hide_code=True)
def quick_check_and_or():
    quick_and_or = L.choice(
        "quick-and-or",
        question="Wat laat dit programma zien?\n\n```python\nturnover, value, users = 9, 40, 30\nprint(turnover >= 7.5 or value >= 75 and users >= 45)\n```",
        options={
            "left": "`False`, omdat Python van links naar rechts leest",
            "error": "Een foutmelding",
            "right": "`True`, omdat `and` eerst gaat",
            "users": "`False`, omdat `users` onder 45 ligt",
        },
        correct="right",
        why={
            "right": "Goed: Python verbindt eerst met `and`, dus de regel leest als `turnover >= 7.5 or (value >= 75 and users >= 45)`, en `turnover >= 7.5` is `True`. In deze les heeft een bedrijf de omzet of de beurswaarde nodig, en ook genoeg gebruikers: waar komen de haakjes dan?",
            "left": "Python gaat niet zomaar van links naar rechts: `and` komt eerst, en dan `or`. Welk deel verbindt `and` als eerste? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "error": "Vergelijkingen geven `True` of `False`, en `and` en `or` verbinden de uitkomsten zonder foutmelding. Welke van de twee gaat eerst? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "users": "`users >= 45` is `False`, maar `and` verbindt het alleen met `value >= 75`. Wat verbindt `or` dan? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
        },
    )
    quick_and_or
    return (quick_and_or,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) zag je wie de AI Act handhaaft. Een AI-product valt vaak onder meerdere EU-wetten tegelijk. Een chatbot die op het web zoekt, de feed van een sociaal netwerk, een slimme speaker met een spraakassistent: elk product heeft eigen plichten, uit wetten die helemaal niet over AI gaan. Sinds 31 augustus 2026 is ChatGPT een zeer grote onlinezoekmachine volgens de Digital Services Act, naast wat de AI Act vraagt. In deze les controleer je of een dienst zeer groot is volgens de DSA, of een bedrijf een poortwachter is volgens de DMA, en met welke meldingen de maker van een verbonden product te laat is volgens de Cyber Resilience Act.

    **Een voorbeeld uit het dagelijks leven.** Een restaurant volgt regels voor voedselveiligheid, voor brandveiligheid, voor het personeel en voor het terras, elk uit een andere wet en gecontroleerd door een andere instantie. Een digitaal product werkt net zo: de AI Act is één regelboek naast andere.
    """)
    return


@app.cell(hide_code=True)
def predict_chatgpt():
    guess_chatgpt = L.guess(
        "chatgpt",
        question="Op 31 augustus 2026 wees de Europese Commissie ChatGPT aan als zeer grote onlinezoekmachine volgens de DSA, een status vanaf gemiddeld 45 miljoen maandelijks actieve afnemers in de EU. Hoeveel meldde OpenAI voor de zoekfunctie van ChatGPT, over de zes maanden tot en met maart 2026? Antwoord voordat je verder leest.",
        options={
            "just": "Ongeveer 46 miljoen, net boven de grens",
            "right": "Ongeveer 159 miljoen",
            "billion": "Ongeveer 1 miljard",
            "none": "Geen: een chatbot kan volgens de DSA geen zoekmachine zijn, hoeveel gebruikers er ook zijn",
        },
        reveal="**Ongeveer 159 miljoen.** Volgens Euronews had de zoekfunctie van ChatGPT gemiddeld ongeveer 159 miljoen maandelijks actieve gebruikers in de EU in de zes maanden tot en met maart 2026, zoals OpenAI meldde. De Commissie wees ChatGPT aan als zeer grote onlinezoekmachine, en Reddit en Roblox als zeer grote onlineplatforms, en gaf de drie diensten vier maanden om aan de regels te voldoen, tot januari 2027.",
    )
    guess_chatgpt
    return (guess_chatgpt,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vier wetten naast de AI Act.** De AI Act gaat over AI-systemen en AI-modellen. Andere EU-wetten gaan over de diensten en producten waarin AI draait: de Digital Services Act (DSA) over onlineplatforms en zoekmachines, de Digital Markets Act (DMA) over de grootste digitale bedrijven, de dataverordening (Data Act) over de data van verbonden producten, en de Cyber Resilience Act (CRA), ook cyberweerbaarheidsverordening genoemd, over de beveiliging van producten met digitale elementen, ook software. Elke wet heeft eigen plichten, data en boetes. De afbeelding laat zien wat elke wet vraagt, stand op 2 december 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De DSA: zeer grote platforms.** De DSA geldt sinds 17 februari 2024 voor alle onlineplatforms. Een platform met recommender systems legt in de algemene voorwaarden de belangrijkste parameters van de recommender systems uit, en de opties om de parameters te veranderen (artikel 27). Een platform of zoekmachine met gemiddeld minstens 45 miljoen maandelijks actieve afnemers in de EU is zeer groot (artikel 33). Het aantal is een gemiddelde over de afgelopen zes maanden, en aanbieders publiceren het aantal. De Commissie wijst elk zeer groot platform aan met een besluit, en de extra plichten gelden vier maanden later. De eerste 19 kwamen in april 2023, onder andere Google Search, YouTube, Facebook, Instagram, TikTok en Amazon Store; op 31 augustus 2026 volgde ChatGPT als zeer grote onlinezoekmachine, met Reddit en Roblox als zeer grote onlineplatforms. Een zeer groot platform moet de systeemrisico's van de dienst opsporen en beoordelen, maatregelen nemen, minstens één keer per jaar een audit krijgen, een openbaar archief van de advertenties bijhouden, en bij elk recommender system minstens één optie zonder profilering bieden (artikel 38).
        """),
        mo.md(r"""
        **Onderzoekers, en boetes.** Volgens artikel 40 krijgen goedgekeurde onderzoekers data van zeer grote platforms om systeemrisico's te bestuderen. Een gedelegeerde handeling van 2 juli 2025 regelt hoe: een digitaledienstencoördinator, de toezichthouder van een lidstaat, moet onderzoekers eerst goedkeuren, voordat de onderzoekers interne data zien. De Commissie kan een zeer groot platform een boete geven van maximaal 6% van de totale wereldwijde jaaromzet (artikel 74). De eerste boete volgens de DSA kwam op 5 december 2025: 120 miljoen euro voor X, voor het misleidende ontwerp van het blauwe vinkje, voor het archief van advertenties, en omdat onderzoekers geen toegang kregen tot openbare data.
        """),
        mo.md(r"""
        **De DMA: poortwachters.** De DMA is van toepassing sinds 2 mei 2023. Volgens artikel 3 geldt een bedrijf als poortwachter bij een omzet in de EU van minstens 7,5 miljard euro in elk van de afgelopen drie boekjaren, of een beurswaarde van minstens 75 miljard euro in het laatste boekjaar; bij dezelfde kernplatformdienst, zoals een zoekmachine, een sociaal netwerk of een appwinkel, in minstens drie lidstaten; en bij minstens 45 miljoen maandelijks actieve eindgebruikers en 10.000 jaarlijks actieve zakelijke gebruikers in de EU, in elk van de afgelopen drie jaar. Een bedrijf kan aanvoeren dat het ondanks de getallen geen poortwachter hoort te zijn, en de Commissie kan ook een kleiner bedrijf aanwijzen. De Commissie wees er zeven aan: Alphabet, Amazon, Apple, Booking, ByteDance, Meta en Microsoft. Een van de regels: poortwachters mogen de eigen producten of diensten niet hoger rangschikken dan producten of diensten van andere bedrijven. Een overtreding kost maximaal 10% van de wereldwijde omzet, en maximaal 20% bij herhaling. Op 23 april 2025 gaf de Commissie Apple een boete van 500 miljoen euro en Meta een boete van 200 miljoen euro.
        """),
        mo.md(r"""
        **De dataverordening: data van verbonden producten.** De dataverordening is van toepassing sinds 12 september 2025. Een auto of een slim huishoudapparaat is een verbonden product: het product maakt data tijdens het gebruik. De gebruiker krijgt de data gratis, rechtstreeks of via de vraag aan de gegevenshouder om de data te delen met een derde naar keuze, zoals een reparateur of de maker van een app, maar niet met een poortwachter volgens de DMA (artikel 5). Ook de derde heeft grenzen: met de data mag de derde geen concurrerend verbonden product ontwikkelen. Vanaf 12 januari 2027 mogen clouddiensten geen kosten meer rekenen voor een overstap naar een andere aanbieder. De Digital Omnibus, voorgesteld in november 2025, zou de dataverordening veranderen; op 2 december 2026 is de Digital Omnibus een standpunt van de Raad, en nog geen wet.
        """),
        mo.md(r"""
        **De CRA: veilige verbonden producten.** De Cyber Resilience Act geldt voor alle producten met digitale elementen op de EU-markt, hardware en software, zoals routers, camera's en apps; een app met een AI-model is er ook een. Sinds 11 september 2026 meldt een maker een actief uitgebuite kwetsbaarheid of een ernstig incident via één meldplatform aan het computerbeveiligingsteam (CSIRT) van de lidstaat en aan ENISA, het EU-agentschap voor cyberbeveiliging. De maker stuurt binnen 24 uur nadat de maker het weet een vroegtijdige waarschuwing, en binnen 72 uur een volledige kennisgeving. Een eindverslag volgt, bij een kwetsbaarheid uiterlijk 14 dagen nadat er een oplossing is. De belangrijkste plichten gelden vanaf 11 december 2027: producten moeten dan aan de beveiligingseisen voldoen, en de CE-markering laat zien dat een product voldoet.
        """),
        mo.md(r"""
        **De wetten in Python.** `C.VLOP_USERS` is `45_000_000`. `C.SERVICES` bevat zes onlinediensten, bedacht door de course, elk een dictionary met `"name"`, `"kind"`, dat `"platform"` of `"search engine"` is, en `"months"`, de actieve afnemers in de EU in elk van de afgelopen zes maanden. `C.DMA` bevat de grenzen voor een poortwachter, `{"turnover": 7.5, "value": 75, "countries": 3, "users": 45_000_000, "business": 10_000}`, met de omzet en de beurswaarde in miljarden euro. `C.FIRMS` bevat zes bedrijven, bedacht door de course, elk met een `"name"` en dezelfde keys als `C.DMA`: de kleinste omzet in de EU en de kleinste aantallen gebruikers van de afgelopen drie jaar, en de beurswaarde van het laatste jaar. `C.DEADLINES` is `{"early warning": 24, "notification": 72}`, de uren die een maker heeft voor elke melding, en `C.INCIDENTS` bevat zeven incidenten, bedacht door de course, elk met `"name"`, het product, `"hours"`, de uren sinds de maker het wist, en `"sent"`, de lijst met verstuurde meldingen.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **Digital Services Act** | DIJ-ih-tul SUR-vih-sez EKT | de EU-wet uit 2022 over onlineplatforms en zoekmachines: hoe de diensten met illegale inhoud omgaan en de recommender systems uitleggen, en, bij de zeer grote, hoe de diensten met systeemrisico's omgaan | `C.VLOP_USERS` |
        | **Digital Markets Act** | DIJ-ih-tul MAR-kits EKT | de EU-wet uit 2022 met regels voor de grootste digitale bedrijven, de poortwachters, zoals een verbod om de eigen producten boven producten van anderen te zetten | `C.DMA` |
        | **zeer groot onlineplatform** | zeer GROOT ON-lain-plat-form | een onlineplatform met gemiddeld 45 miljoen of meer maandelijks actieve afnemers in de EU, aangewezen door de Commissie, met meer plichten volgens de DSA; een zoekmachine van dezelfde omvang is een zeer grote onlinezoekmachine | `very_large(service)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden: aanwijzingen, boetes en data veranderen, en de Digital Omnibus kan de dataverordening veranderen. Zoek de huidige tekst van een wet op voordat je erop vertrouwt."),
        L.watch_out("De checks van de course zijn eenvoudiger dan de wetten. De Commissie wijst zeer grote platforms en poortwachters aan met een besluit, een bedrijf kan bezwaar maken tegen de getallen, en de CRA kent meer meldingen en uitzonderingen dan de twee in `C.DEADLINES`."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit welke van de vier wetten iets vraagt van een AI-product, zoals de course de wetten vereenvoudigt:

    1. Zoek uit wat het product is: een onlineplatform of zoekmachine, een dienst van een groot digitaal bedrijf, een verbonden product, of een product met digitale elementen, zoals een app.
    2. Neem bij een platform of zoekmachine het gemiddelde van de actieve afnemers in de EU over de afgelopen zes maanden; vanaf 45 miljoen kan de Commissie de dienst als zeer groot aanwijzen.
    3. Controleer bij een bedrijf de grenzen voor een poortwachter: de omzet of de beurswaarde, minstens drie lidstaten, 45 miljoen eindgebruikers en 10.000 zakelijke gebruikers.
    4. Laat bij een verbonden product de gebruikers de data van het product krijgen, en deel de data met een derde naar keuze, zolang de derde geen poortwachter is.
    5. Meld bij een product met digitale elementen een actief uitgebuite kwetsbaarheid met een vroegtijdige waarschuwing binnen 24 uur en een kennisgeving binnen 72 uur.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel laat chirp zien, de eerste van de zes diensten van de course, de grens van de DSA naast de grenzen van de DMA, nest, het tweede bedrijf, en de termijnen van de CRA naast de router. Voer de cel uit.
    """)
    return


@app.cell
def example_rulebook():
    print(C.SERVICES[0])
    print(C.VLOP_USERS, C.DMA)
    print(C.FIRMS[1])
    print(C.DEADLINES, C.INCIDENTS[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Chirp, `{'name': 'chirp', 'kind': 'platform', 'months': [50000000, 48000000, 47000000, 46000000, 44000000, 45000000]}`, had in één maand 44 miljoen afnemers, maar het gemiddelde over de zes maanden is ongeveer 46,7 miljoen, boven `45000000`. Nest, `{'name': 'nest', 'turnover': 9, 'value': 20, 'countries': 27, 'users': 60000000, 'business': 50000}`, heeft een beurswaarde ver onder 75 miljard euro, en toch een omzet van 9 miljard, boven `7.5`, en genoeg landen en gebruikers. De router, `{'name': 'router', 'hours': 30, 'sent': []}`, heeft na 30 uur nog niets verstuurd: voorbij de 24 uur van de vroegtijdige waarschuwing, en binnen de 72 uur van de kennisgeving. In Oefening 1 zegt `very_large` of een dienst zeer groot is; in Oefening 2 zegt `gatekeeper` of een bedrijf een poortwachter is; in Oefening 3 geeft `overdue` de meldingen waarmee een maker te laat is.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_very_large():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Is deze dienst zeer groot?

        `very_large(service)` zegt of de dienst `service` zeer groot is volgens de DSA, zoals de course de wet vereenvoudigt: het gemiddelde aantal actieve afnemers over de afgelopen zes maanden is minstens 45 miljoen. In het vak is `VLOP_USERS` gegeven, met dezelfde waarde als `C.VLOP_USERS`. De functie begint `total` op `0`, en telt de `users` van elke maand van `service["months"]` erbij op. Vervang de `...` door een voorwaarde die `True` is als het gemiddelde van de maanden, het totaal gedeeld door het aantal maanden, minstens `VLOP_USERS` is.

        De check roept `very_large(C.SERVICES[0])` aan, en dat moet `True` geven. Daarna `very_large(C.SERVICES[1])`, en dat moet `False` geven. Daarna `very_large(C.SERVICES[2])`, en dat moet `True` geven. Daarna volgen meer gevallen, onder andere met pixa, forum, askbot en een dienst net onder 45 miljoen.
        """),
        L.task("Laat `very_large` `True` geven als het gemiddelde van de zes maanden minstens `VLOP_USERS` is, en `False` als het gemiddelde lager is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_very_large():
    box_very_large = L.code_box("very_large", lines=6)
    box_very_large
    return (box_very_large,)


@app.cell(hide_code=True)
def check_very_large(box_very_large):
    result_very_large = L.check("very_large", box_very_large.value)
    result_very_large
    return (result_very_large,)


@app.cell(hide_code=True)
def hints_very_large():
    L.hints(
        "very_large",
        [
            "`total` bevat de som van de maanden, en `len` geeft hoeveel maanden `service` onder `\"months\"` heeft. Welk teken vraagt of een getal minstens `VLOP_USERS` is?",
            "Controleer met de hand met `very_large(C.SERVICES[2])`: stall heeft een totaal van 270 miljoen over zes maanden, een gemiddelde van precies 45 miljoen. De check verwacht dus `True`.",
            "`    return total / ___(service[___]) >= ___`",
        ],
        why="`total / len(service[\"months\"]) >= VLOP_USERS` is `True` als het gemiddelde 45 miljoen haalt, gelijk telt mee. De check laat eerst gevallen zien waarin de laatste maand aan dezelfde kant van de lijn ligt als het gemiddelde, zodat alleen naar de laatste maand kijken pas bij de andere gevallen fout gaat, zoals bij `very_large(C.SERVICES[3])`, pixa.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gatekeeper():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Is dit bedrijf een poortwachter?

        `gatekeeper(firm)` zegt of het bedrijf `firm` de grenzen voor een poortwachter volgens de DMA haalt, zoals de course artikel 3 vereenvoudigt. In het vak is `DMA` gegeven, met dezelfde waarde als `C.DMA`. De functie berekent drie voorwaarden: `big`, de omvang van het bedrijf; `wide`, minstens drie landen; en `many`, genoeg eindgebruikers en zakelijke gebruikers. De functie geeft `True` als alle drie gelden. Vervang de `...` door een voorwaarde die `True` is als `firm` minstens de omzet van `DMA` heeft, of minstens de beurswaarde.

        De check roept `gatekeeper(C.FIRMS[0])` aan, en dat moet `True` geven. Daarna `gatekeeper(C.FIRMS[1])`, en dat moet `True` geven. Daarna `gatekeeper(C.FIRMS[2])`, en dat moet `False` geven. Daarna volgen meer gevallen, onder andere met comet, local, quiet en een bedrijf precies op elke grens.
        """),
        L.task("Laat `big` `True` zijn als het bedrijf de omzet of de beurswaarde van een poortwachter heeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gatekeeper():
    box_gatekeeper = L.code_box("gatekeeper", lines=6)
    box_gatekeeper
    return (box_gatekeeper,)


@app.cell(hide_code=True)
def check_gatekeeper(box_gatekeeper):
    result_gatekeeper = L.check("gatekeeper", box_gatekeeper.value)
    result_gatekeeper
    return (result_gatekeeper,)


@app.cell(hide_code=True)
def hints_gatekeeper():
    L.hints(
        "gatekeeper",
        [
            "`big` gaat over de omvang van het bedrijf: `firm` en `DMA` hebben de omzet onder `\"turnover\"` en de beurswaarde onder `\"value\"`. Welk woord verbindt twee voorwaarden als één van de twee genoeg is?",
            "Controleer met de hand met `gatekeeper(C.FIRMS[1])`: nest heeft een omzet van 9 miljard, boven 7,5, een beurswaarde van 20 miljard, 27 landen, 60 miljoen eindgebruikers en 50.000 zakelijke gebruikers. De check verwacht dus `True`.",
            "`    big = firm[___] >= DMA[___] ___ firm[___] >= DMA[___]`",
        ],
        why="`firm[\"turnover\"] >= DMA[\"turnover\"] or firm[\"value\"] >= DMA[\"value\"]` is `True` als één van de twee groot genoeg is. De check laat eerst gevallen zien waarin de omzet alleen beslist, zodat alleen naar de omzet vragen pas bij de andere gevallen fout gaat, zoals bij `gatekeeper(C.FIRMS[3])`, comet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_overdue():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke meldingen zijn te laat?

        `overdue(case)` geeft de meldingen van `DEADLINES` waarmee de maker in het incident `case` te laat is, in de volgorde van `DEADLINES`: de meldingen die niet verstuurd zijn terwijl er meer uren voorbij zijn dan de termijn. In het vak is `DEADLINES` gegeven, met dezelfde waarde als `C.DEADLINES`. De functie begint met een lege lijst `late` en gaat langs elke `report` van `DEADLINES`; met `late.append` voegt de functie de melding aan `late` toe. Vervang de `...` door een voorwaarde die `True` is als `report` ontbreekt bij de meldingen die `case` verstuurde, en de uren van `case` meer zijn dan de termijn van `report`.

        De check roept `overdue(C.INCIDENTS[0])` aan, en dat moet `["early warning"]` geven. Daarna `overdue(C.INCIDENTS[1])`, en dat moet `["early warning", "notification"]` geven. Daarna `overdue(C.INCIDENTS[2])`, en dat moet `[]` geven. Daarna volgen meer gevallen, onder andere met de camera, de waterkoker, het horloge en een product dat alleen de kennisgeving verstuurde.
        """),
        L.task("Laat `overdue` elke niet verstuurde melding geven waarvan de termijn voorbij is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overdue():
    box_overdue = L.code_box("overdue", lines=7)
    box_overdue
    return (box_overdue,)


@app.cell(hide_code=True)
def check_overdue(box_overdue):
    result_overdue = L.check("overdue", box_overdue.value)
    result_overdue
    return (result_overdue,)


@app.cell(hide_code=True)
def hints_overdue():
    L.hints(
        "overdue",
        [
            "`case` heeft de verstuurde meldingen onder `\"sent\"` en de uren onder `\"hours\"`, en `DEADLINES[report]` is de termijn van `report`. Welke twee woorden vragen of `report` ontbreekt in een lijst, en welk woord verbindt twee voorwaarden die allebei moeten gelden?",
            "Controleer met de hand met `overdue(C.INCIDENTS[2])`: de lamp heeft na 24 uur nog niets verstuurd, en binnen 24 uur telt uur 24 zelf nog mee. De check verwacht dus `[]`.",
            "`        if report ___ in case[___] and case[___] > DEADLINES[___]:`",
        ],
        why="`report not in case[\"sent\"] and case[\"hours\"] > DEADLINES[report]` houdt elke niet verstuurde melding over waarvan de termijn voorbij is. De check laat eerst gevallen zien waarin nog niets verstuurd is, zodat de verstuurde meldingen overslaan pas bij de andere gevallen fout gaat, zoals bij `overdue(C.INCIDENTS[3])`, de camera.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een videoplatform met een model

    Een videoplatform vraagt wat de DSA betekent voor de feed.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een videoplatform heeft gemiddeld 60 miljoen maandelijks actieve afnemers in de EU, en de Commissie wees het platform aan als zeer groot. Het platform ordent elke feed met een model dat getraind is op wat elke kijker bekeek. Wat vraagt de DSA van het platform?",
        options={
            "nothing": "Niets: de DSA gaat alleen over illegale inhoud",
            "right": "De systeemrisico's beoordelen, en een feed zonder profilering bieden",
            "time": "Iedereen eerst de nieuwste video's laten zien, en het model uitzetten",
            "dma": "Elke gebruiker om toestemming vragen volgens de DMA, want een platform met 45 miljoen gebruikers is altijd ook een poortwachter",
        },
        correct="right",
        why={
            "right": "Goed: een zeer groot platform moet de systeemrisico's beoordelen en beperken, en volgens artikel 38 bij het recommender system minstens één optie zonder profilering bieden. Wat vraagt artikel 27 van elk platform, groot of klein?",
            "nothing": "De DSA vraagt platforms ook om de recommender systems uit te leggen, en zeer grote platforms om met systeemrisico's om te gaan. Wat vraagt artikel 38?",
            "time": "De DSA verbiedt het model niet: de wet vraagt om minstens één extra optie. Om welke optie vraagt artikel 38?",
            "dma": "Een poortwachter heeft ook een grote omzet of beurswaarde nodig, en de Commissie wijst poortwachters aan volgens de DMA, niet volgens de DSA. Wat vraagt de DSA zelf?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) handhaafden het AI-bureau en de nationale toezichthouders de AI Act; hier gelden nog vier wetten voor de diensten en producten waarin AI draait, en de Commissie handhaaft de DSA en de DMA zelf bij de grootste bedrijven. Met je `very_large` zijn chirp, stall, forum en askbot zeer groot: stall precies op 45 miljoen, en pixa niet, hoewel de laatste maand ver boven de grens ligt. Met je `gatekeeper` zijn atlas, nest en comet poortwachters: nest met de omzet, comet met de beurswaarde. Met je `overdue` zijn de router, de speaker en de camera te laat met een melding, en is de lamp net op tijd. In *Mensenrechten en AI: het verdrag van de Raad van Europa, het EVRM en het Handvest* zie je op welke rechten al deze wetten rusten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_gatekeeper, result_overdue, result_very_large):
    L.wrap_up(result_very_large, result_gatekeeper, result_overdue, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
