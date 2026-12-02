# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-enforcement. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-enforcement", "nl")
    C = L.checks   # top_fine, max_fine en enforcer, de maxima, de bedrijven, de modellen en systemen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_school():
    quick_school = L.choice(
        "quick-school",
        question="In de lokalen van een school leiden camera's uit de gezichten van leerlingen af of de leerlingen opletten. In welk risiconiveau van de AI Act valt dat?",
        options={
            "high": "Hoog risico, zoals alle emotieherkenning",
            "right": "Verboden: het leest emoties op school, zonder medische reden",
            "allowed": "Toegestaan met minder regels: niemand wordt geïdentificeerd",
            "police": "Alleen verboden als de school de beelden deelt met de politie, want de verboden van artikel 5 gaan alleen over rechtshandhaving",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 5, lid 1, punt f, is emotieherkenning op het werk en op school verboden, tenzij het systeem een medisch doel of een veiligheidsdoel heeft. Wie controleert of een school zich aan dit verbod houdt?",
            "high": "Emotieherkenning heeft op de meeste plekken een hoog risico, maar op het werk en op school gaat artikel 5 verder. Wat zegt punt f? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
            "allowed": "Het verbod van punt f gaat over emoties lezen, of er nu iemand wordt geïdentificeerd of niet. Wat zegt punt f? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
            "police": "Alleen punt h gaat over rechtshandhaving; het verbod op emotieherkenning geldt op het werk en op school voor iedereen. Wat zegt punt f? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
        },
    )
    quick_school
    return (quick_school,)


@app.cell(hide_code=True)
def quick_check_replay():
    quick_replay = L.choice(
        "quick-replay",
        question="Een dag na rellen doorzoekt de politie de opnamen van de straatcamera's met gezichtsherkenning, om de verdachten te vinden. In welk risiconiveau van de AI Act valt dat?",
        options={
            "forbidden": "Verboden: gezichtsherkenning door de politie",
            "right": "Hoog risico: punt h gaat over live identificatie",
            "allowed": "Toegestaan met minder regels: het is verificatie",
            "scrape": "Verboden, want opnamen doorzoeken op gezichten telt als het ongericht scrapen van gezichtsafbeeldingen volgens punt e",
        },
        correct="right",
        why={
            "right": "Goed: punt h van artikel 5 verbiedt live identificatie in het openbaar, en identificatie achteraf op opnamen heeft een hoog risico volgens punt 1 van bijlage III. Bij wie zou je een klacht kunnen indienen als je denkt dat de politie de regels brak?",
            "forbidden": "Punt h verbiedt live identificatie in een openbare ruimte, met drie uitzonderingen; een zoektocht achteraf, op opnamen, is niet live. Wat zegt punt h over het moment? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
            "allowed": "Verificatie bevestigt dat één persoon is wie diegene zegt te zijn; deze zoektocht vergelijkt de gezichten van veel mensen met een lijst. In welk risiconiveau valt identificatie achteraf? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
            "scrape": "Punt e gaat over een gezichtendatabase bouwen door zonder doel gezichten te verzamelen; deze zoektocht zoekt bepaalde verdachten. Wat zegt punt h over het moment? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
        },
    )
    quick_replay
    return (quick_replay,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In de lessen over de AI Act tot nu toe las je wat de wet verbiedt, welke systemen een hoog risico hebben en wat mensen moeten horen. Een regel telt pas als iemand de regel controleert, en als breken meer kost dan naleven. In [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl) zag je de verboden over gezichten en lichamen; in deze les ontdek je wie de verboden controleert, hoe hoog een boete kan worden, en wat je zelf kunt doen als een AI-systeem over jou beslist. Je schrijft functies voor de maxima van artikel 99 en voor wie toezicht houdt op een model of een systeem.

    **Een voorbeeld uit het dagelijks leven.** Een parkeerboete van 100 euro doet een student pijn, terwijl een groot bedrijf de boete betaalt zonder het te merken. Wil een boete een bedrijf echt tegenhouden, dan moet de boete meegroeien met het bedrijf. De AI Act koppelt de boetes aan wat een bedrijf in een jaar verkoopt.
    """)
    return


@app.cell(hide_code=True)
def predict_giant():
    guess_giant = L.guess(
        "giant",
        question="Een bedrijf dat wereldwijd voor 100 miljard euro per jaar verkoopt, brengt een systeem op de markt dat artikel 5 verbiedt. Wat is de hoogste boete die de AI Act toestaat? Antwoord voordat je verder leest.",
        options={
            "fixed": "35 miljoen euro, voor iedereen hetzelfde",
            "right": "7 miljard euro, 7% van de wereldwijde omzet",
            "eu": "7% van alleen de verkoop in de EU",
            "warning": "Alleen een waarschuwing de eerste keer, want de AI Act geeft elk bedrijf één kans om een verboden systeem van de markt te halen",
        },
        reveal="**7 miljard euro.** Artikel 99, lid 3, stelt het maximum voor het breken van een verbod uit artikel 5 op 35 miljoen euro of 7% van de totale wereldwijde jaaromzet van het vorige boekjaar, en het hoogste van de twee geldt. 7% van 100 miljard is 7 miljard euro, tweehonderd keer het vaste bedrag. Voor zo'n bedrijf zouden 35 miljoen euro gewoon kosten van het zakendoen zijn. In Oefening 1 schrijf je de functie voor dit maximum.",
    )
    guess_giant
    return (guess_giant,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie controleert.** Volgens artikel 70 richt elk EU-land minstens één aanmeldende autoriteit en minstens één markttoezichthouder op of wijst het land zulke instanties aan, en wordt een markttoezichthouder het centrale contactpunt; de contactgegevens moesten uiterlijk 2 augustus 2025 openbaar zijn. Een markttoezichthouder controleert of de AI-systemen op de markt de AI Act volgen: de toezichthouder kan documenten opvragen, boetes opleggen en een systeem van de markt laten halen. De Europese Commissie houdt zelf toezicht op de aanbieders van AI-modellen voor algemene doeleinden, zoals een large language model, via het AI-bureau: volgens artikel 64 bouwt de Commissie via het AI-bureau kennis en capaciteit op het gebied van AI op. Sinds de Digital Omnibus over AI is het AI-bureau volgens artikel 75 ook als enige bevoegd voor twee groepen AI-systemen: een systeem dat gebouwd is op een AI-model voor algemene doeleinden van dezelfde aanbieder, en een systeem dat een zeer groot onlineplatform of een zeer grote onlinezoekmachine is of daar deel van uitmaakt. De eerste groep kent uitzonderingen, en de uitzonderingen blijven bij de landen: systemen in producten uit bijlage I, zoals speelgoed; in kritieke infrastructuur; voor rechtshandhaving, grenstoezicht en financiële instellingen; en voor de rechtspraak. Bij de CE-markering kwam je aangemelde instanties tegen: aangemelde instanties controleren sommige systemen met een hoog risico voordat de systemen op de markt komen, en houden geen toezicht op de markt. In de course bevat `C.ITEMS` veertien modellen en systemen, en de afbeelding laat zien wie wat doet.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Boetes.** Volgens artikel 99 bepaalt elk land zelf de sancties, en de sancties moeten doeltreffend, evenredig en afschrikkend zijn; de wet legt in drie stappen een maximum voor de boetes vast. Het breken van een verbod uit artikel 5 kost tot 35 miljoen euro of 7% van de totale wereldwijde jaaromzet van het vorige boekjaar, en het hoogste van de twee geldt. Een andere plicht breken kost tot 15 miljoen euro of 3%, bijvoorbeeld een plicht van een aanbieder of een gebruiksverantwoordelijke, of een plicht uit artikel 50. Onjuiste, onvolledige of misleidende informatie geven aan de autoriteiten of aan aangemelde instanties kost tot 7,5 miljoen euro of 1%. Het zijn maxima: de autoriteit weegt hoe ernstig de overtreding was en hoe lang de overtreding duurde, hoe groot het bedrijf is, of het bedrijf meewerkte, en of het bedrijf opzettelijk handelde. Artikel 99 geldt sinds 2 augustus 2025. De Commissie beboet aanbieders van AI-modellen voor algemene doeleinden zelf, tot 3% of 15 miljoen euro, het hoogste van de twee, volgens artikel 101, vanaf 2 augustus 2026. In de course bevat `C.RULES` de drie maxima van artikel 99, in miljoenen euro. In Oefening 1 geeft `top_fine(kind, turnover)` het maximum voor een groot bedrijf.
        """),
        mo.md(r"""
        **Kleine bedrijven.** Artikel 99, lid 6, draait de regel om voor het midden- en kleinbedrijf, het mkb (in de wettekst kmo's), start-ups inbegrepen: elke boete gaat tot het percentage of het bedrag, en het laagste van de twee geldt. In de EU heeft een mkb-bedrijf minder dan 250 werknemers en een omzet van hoogstens 50 miljoen euro, of een balanstotaal van hoogstens 43 miljoen. De Digital Omnibus over AI voegde lid 6 bis toe voor kleine midcaps: bedrijven die geen mkb-bedrijf zijn, minder dan 750 werknemers hebben en een omzet van hoogstens 150 miljoen euro hebben, of een balanstotaal van hoogstens 129 miljoen. Voor kleine midcaps geldt het laagste van de twee bij lid 4 en lid 5, maar niet bij de verboden van lid 3. In de course is een bedrijf een dictionary met de keys `"name"`, `"turnover"` en `"size"`, en bevat `C.FIRMS` er acht. In Oefening 2 volgt `max_fine(kind, firm)` lid 6 en lid 6 bis, en in Oefening 3 zegt `enforcer(item)` wie toezicht houdt op een model of een systeem.
        """),
        mo.md(r"""
        **Klachten en uitleg.** Volgens artikel 85 kan iedereen een klacht indienen bij een markttoezichthouder: elke natuurlijke of rechtspersoon met redenen om aan te nemen dat de wet is overtreden. De toezichthouder neemt klachten mee in de controles, en volgens artikel 75a kan ook het AI-bureau na een klacht een onderzoek openen. Een klacht vervangt geen rechter: andere bestuursrechtelijke en gerechtelijke wegen blijven open. Artikel 86 geeft een recht op uitleg. Neemt een gebruiksverantwoordelijke een besluit op basis van de output van een systeem met een hoog risico uit bijlage III, behalve de kritieke infrastructuur van punt 2, en heeft het besluit rechtsgevolgen of raakt het iemand op een vergelijkbaar ingrijpende manier die diegene schadelijk vindt voor gezondheid, veiligheid of grondrechten, dan kan diegene de gebruiksverantwoordelijke vragen om duidelijke en zinvolle uitleg over de rol van het AI-systeem in de besluitvorming, en over de belangrijkste elementen van het besluit. Artikel 86 geldt alleen waar ander EU-recht, zoals de AVG, dat recht nog niet geeft.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **markttoezichthouder** | MARKT-toe-zicht-hou-der | een nationale instantie die controleert of AI-systemen op de markt aan de AI Act voldoen; de instantie kan documentatie opvragen, boetes opleggen en bevelen een systeem terug te halen | `"national"` |
        | **AI-bureau** | aa-IE-buu-roo | het onderdeel van de Europese Commissie dat toezicht houdt op AI-modellen voor algemene doeleinden en, sinds de Digital Omnibus over AI, op sommige AI-systemen die op zulke modellen zijn gebouwd, en dat de handhaving van de AI Act ondersteunt | `"office"` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI, en de teksten zoals de teksten er op 2 december 2026 bij stonden. De bedragen zijn maxima, geen prijzen: een echte boete hangt af van de zaak, en elk land maakt binnen de maxima eigen regels. De verdeling van het toezicht is vereenvoudigd: het AI-bureau houdt toezicht op aanbieders, en op een gebruiksverantwoordelijke alleen als de gebruiksverantwoordelijke bij hetzelfde bedrijf hoort als de aanbieder."),
        L.watch_out("Een omzet is wat een bedrijf in een jaar verkoopt, niet de winst. De percentages van artikel 99 gaan over de totale wereldwijde jaaromzet: een bedrijf met een klein kantoor in de EU riskeert nog steeds een deel van alles wat het bedrijf over de hele wereld verkoopt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je het maximum van een boete, en wie toezicht houdt:

    1. Welke regel is gebroken? Een verbod uit artikel 5 valt onder lid 3, een andere plicht onder lid 4, en foute informatie onder lid 5.
    2. Neem het percentage van de totale wereldwijde jaaromzet van het vorige boekjaar.
    3. Bij een groot bedrijf is het maximum het hoogste van het bedrag en dat deel.
    4. Bij een mkb-bedrijf is het maximum het laagste van de twee; bij een kleine midcap het laagste bij lid 4 en lid 5, en het hoogste bij een verbod.
    5. Is het een AI-model voor algemene doeleinden, een zeer groot platform of een zeer grote zoekmachine, of een systeem op een model van dezelfde aanbieder buiten de uitzonderingen? Dan houdt het AI-bureau toezicht; in alle andere gevallen doet een markttoezichthouder van een land dat.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.RULES` bevat de drie maxima van artikel 99: voor elke soort overtreding, `"ban"`, `"duty"` en `"info"`, een dictionary met `"amount"`, het vaste bedrag in miljoenen euro, en `"percent"`, het percentage van de omzet. `C.FIRMS` bevat acht bedrijven, verzonnen door de course: `"name"` bevat de naam, `"turnover"` de totale wereldwijde jaaromzet van het vorige boekjaar in miljoenen euro, en `"size"` is `"sme"` voor een mkb-bedrijf, `"smc"` voor een kleine midcap of `"large"`. Voer de cel uit.
    """)
    return


@app.cell
def example_fines():
    _rule = C.RULES["duty"]
    _firm = C.FIRMS[3]
    print(_rule, _firm)
    print(_firm["turnover"] * _rule["percent"] / 100)
    print(max(4, 9), min(4, 9))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.RULES["duty"]` is zelf een dictionary, dus geeft `_rule["percent"]` de waarde `3`. De cameramaker is een kleine midcap met een omzet van 120 miljoen euro, en 3% van 120 miljoen is `120 * 3 / 100`: je vermenigvuldigt met het percentage en deelt door 100, en dat geeft `3.6`, of 3,6 miljoen euro. `max` geeft het hoogste van twee getallen, en `min` het laagste, dus drukt de laatste regel `9 4` af. Bij een andere plicht is 3,6 miljoen minder dan 15 miljoen, dus is het maximum van de cameramaker volgens lid 6 bis 3,6 miljoen euro, waar een groot bedrijf met dezelfde omzet tot 15 miljoen riskeert. In Oefening 1 schrijf je `top_fine`, in Oefening 2 `max_fine`, en in Oefening 3 `enforcer`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_top_fine():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het maximum voor een groot bedrijf

        `top_fine(kind, turnover)` geeft het maximum van artikel 99 voor een groot bedrijf, in miljoenen euro. `kind` is `"ban"`, `"duty"` of `"info"`, en `turnover` is de totale wereldwijde jaaromzet van het vorige boekjaar, in miljoenen euro. In het vak is `RULES` de tabel van de course met de drie maxima, dezelfde als `C.RULES`: `amount` bevat het vaste bedrag, en `percent` het percentage. Vervang de `...` door een expressie die het hoogste geeft van `amount` en `percent` procent van `turnover`.

        De check roept `top_fine("ban", 2000)` aan, en dat moet `140` geven. Daarna `top_fine("duty", 1000)`, dat `30` moet geven, en `top_fine("info", 5000)`, dat `50` moet geven. Daarna meer gevallen, met omzetten van 1 miljoen tot 100 miljard euro erbij.
        """),
        L.task("Laat `top_fine` het hoogste geven van het vaste bedrag en het percentage van de omzet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_top_fine():
    box_top_fine = L.code_box("top_fine", lines=5)
    box_top_fine
    return (box_top_fine,)


@app.cell(hide_code=True)
def check_top_fine(box_top_fine):
    result_top_fine = L.check("top_fine", box_top_fine.value)
    result_top_fine
    return (result_top_fine,)


@app.cell(hide_code=True)
def hints_top_fine():
    L.hints(
        "top_fine",
        [
            "`amount` is het vaste bedrag in miljoenen euro, en `percent` het percentage van de omzet. Een percentage van `turnover` is `turnover` keer `percent`, gedeeld door 100, en `max` geeft het hoogste van twee getallen: welke twee getallen horen tussen de haakjes?",
            "Controleer met de hand met `top_fine(\"ban\", 100)`, een bedrijf met een omzet van 100 miljoen euro: 7% van 100 miljoen is 7 miljoen, minder dan het vaste bedrag van 35 miljoen. De check verwacht dus `35`.",
            "`    return ___(amount, turnover * ___ / ___)`",
        ],
        why="`max(amount, turnover * percent / 100)` geeft het hoogste van de twee maxima, zoals artikel 99 vraagt. De check laat eerst gevallen zien waarin het percentage altijd boven het bedrag ligt, zodat het weglaten van `max` en het bedrag alleen pas bij de andere gevallen fout gaat, zoals bij een bedrijf met een omzet van 100 miljoen euro.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_max_fine():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Kleine bedrijven

        `max_fine(kind, firm)` geeft het maximum voor het bedrijf `firm`, een dictionary zoals in `C.FIRMS`, en `turnover` bevat `firm["turnover"]`. `firm["size"]` is `"sme"` voor een mkb-bedrijf, `"smc"` voor een kleine midcap en `"large"` voor een groot bedrijf. In het vak geeft `low_fine(kind, turnover)` het laagste van het bedrag en het percentage, en `top_fine(kind, turnover)` het hoogste: allebei functies van de course zelf, zodat een foutje in Oefening 1 niet doorwerkt. Vervang de `...` door de voorwaarde voor het laagste van de twee: een mkb-bedrijf, of een kleine midcap als `kind` niet `"ban"` is.

        De check roept `max_fine("ban", C.FIRMS[6])` aan, en dat moet `140` geven. Daarna `max_fine("ban", C.FIRMS[1])`, dat `2.8` moet geven, en `max_fine("duty", C.FIRMS[5])`, dat `24` moet geven. Daarna meer gevallen, met alle acht bedrijven van `C.FIRMS` en alle drie de soorten erbij.
        """),
        L.task("Geef de voorwaarde voor het laagste van de twee: een mkb-bedrijf, of een kleine midcap bij een overtreding die geen verbod is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_max_fine():
    box_max_fine = L.code_box("max_fine", lines=6)
    box_max_fine
    return (box_max_fine,)


@app.cell(hide_code=True)
def check_max_fine(box_max_fine):
    result_max_fine = L.check("max_fine", box_max_fine.value)
    result_max_fine
    return (result_max_fine,)


@app.cell(hide_code=True)
def hints_max_fine():
    L.hints(
        "max_fine",
        [
            "`firm[\"size\"]` bevat de grootte van het bedrijf, en `==` vraagt of de grootte `\"sme\"` of `\"smc\"` is. `kind != \"ban\"` vraagt of de overtreding geen verbod is: welk woord verbindt de twee delen bij een kleine midcap, en welk woord maakt een mkb-bedrijf of dat paar genoeg?",
            "Controleer met de hand met `max_fine(\"ban\", C.FIRMS[3])`, de cameramaker: een kleine midcap met een omzet van 120 miljoen euro. Lid 6 bis laat de verboden buiten, dus geldt het hoogste van 35 miljoen en 8,4 miljoen. De check verwacht dus `35`.",
            "`    if firm[___] == ___ or firm[___] == ___ and kind != ___:`",
        ],
        why="`firm[\"size\"] == \"sme\" or firm[\"size\"] == \"smc\" and kind != \"ban\"` vraagt lid 6 en lid 6 bis tegelijk: een mkb-bedrijf krijgt altijd het laagste van de twee, een kleine midcap alleen bij lid 4 en lid 5. Python verbindt met `and` voordat het met `or` verbindt, dus zijn er geen haakjes nodig. De check laat eerst gevallen zien waarin geen bedrijf een kleine midcap is, zodat het weglaten van het tweede deel, of van de uitzondering voor verboden, alleen pas bij de andere gevallen fout gaat, zoals bij de cameramaker.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_enforcer():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wie houdt toezicht

        `enforcer(item)` geeft `"office"` als het AI-bureau toezicht houdt op het model of systeem `item`, en `"national"` als een markttoezichthouder van een land dat doet. `item` is een dictionary zoals in `C.ITEMS`. De eerste `if` geeft al `"office"` voor een AI-model voor algemene doeleinden, waarbij `item["what"]` gelijk is aan `"model"`, en voor een zeer groot platform of een zeer grote zoekmachine, waarbij `item["platform"]` gelijk is aan `True`. `item["own_model"]` is `True` voor een systeem dat gebouwd is op een AI-model voor algemene doeleinden van dezelfde aanbieder, en `item["area"]` bevat het terrein van een uitzondering, een van `excepted`, of `""` voor geen. Vervang de `...` door de voorwaarde van de tweede groep: een systeem op een model van dezelfde aanbieder, buiten de uitzonderingen.

        De check roept `enforcer(C.ITEMS[1])` aan, en dat moet `"office"` geven. Daarna `enforcer(C.ITEMS[2])`, dat `"national"` moet geven, en `enforcer(C.ITEMS[0])`, dat `"office"` moet geven. Daarna meer gevallen, met alle veertien modellen en systemen van `C.ITEMS` erbij.
        """),
        L.task("Geef de voorwaarde van de tweede groep: een systeem op een model van dezelfde aanbieder, buiten de uitzonderingen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_enforcer():
    box_enforcer = L.code_box("enforcer", lines=8)
    box_enforcer
    return (box_enforcer,)


@app.cell(hide_code=True)
def check_enforcer(box_enforcer):
    result_enforcer = L.check("enforcer", box_enforcer.value)
    result_enforcer
    return (result_enforcer,)


@app.cell(hide_code=True)
def hints_enforcer():
    L.hints(
        "enforcer",
        [
            "`item[\"own_model\"]` is `True` voor een systeem op een AI-model voor algemene doeleinden van dezelfde aanbieder. `item[\"area\"]` bevat het terrein van een uitzondering, en `not in` vraagt of een waarde ontbreekt in de lijst `excepted`: welk woord verbindt de twee delen?",
            "Controleer met de hand met `enforcer(C.ITEMS[5])`, de fotozoeker van de politie: gebouwd op een model van dezelfde aanbieder, maar voor rechtshandhaving, een van de uitzonderingen. De check verwacht dus `\"national\"`.",
            "`    if item[___] and item[___] not in ___:`",
        ],
        why="`item[\"own_model\"] and item[\"area\"] not in excepted` vraagt beide delen van artikel 75, lid 1, punt a: een systeem op een model van dezelfde aanbieder, en geen van de uitzonderingen. De check laat eerst gevallen zien waarin geen systeem op een terrein van een uitzondering valt, zodat het weglaten van `item[\"area\"] not in excepted` alleen pas bij de andere gevallen fout gaat, zoals bij de fotozoeker van de politie.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een geweigerde lening

    Artikel 86 gaat niet over boetes, maar over iemand die een systeem met een hoog risico tegenkomt. Inschatten hoe waarschijnlijk het is dat iemand een lening terugbetaalt, staat in punt 5 van bijlage III.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een bank weigert je lening nadat een systeem met een hoog risico heeft ingeschat hoe waarschijnlijk het is dat je de lening terugbetaalt. Wat mag je volgens artikel 86 vragen, en aan wie?",
        options={
            "right": "Uitleg over de rol van het systeem, van de bank",
            "code": "De broncode van het systeem, van de aanbieder",
            "nothing": "Niets: een medewerker van de bank tekende het besluit",
            "fine": "Een boete voor de bank, uitbetaald aan jou, want een lening weigeren met een systeem met een hoog risico breekt de AI Act",
        },
        correct="right",
        why={
            "right": "Goed: de bank is de gebruiksverantwoordelijke, en artikel 86 geeft je recht op duidelijke en zinvolle uitleg over de rol van het systeem en de belangrijkste elementen van het besluit. Waar kun je terecht als je denkt dat de bank de AI Act brak?",
            "code": "Artikel 86 vraagt om uitleg, niet om code, en de uitleg komt van de gebruiksverantwoordelijke die het besluit nam. Wie nam hier het besluit?",
            "nothing": "Artikel 86 gaat over een besluit dat een gebruiksverantwoordelijke neemt op basis van de output van een systeem met een hoog risico, en zo nam de bank het besluit. Wat mag je de bank vragen?",
            "fine": "Een boete gaat naar de staat, binnen de maxima van artikel 99, en een systeem met een hoog risico mag gebruikt worden als het systeem de regels volgt. Wat mag je de bank vragen?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl) zag je welke toepassingen van gezichten en lichamen de AI Act verbiedt; hier zag je wat het breken van zo'n verbod kan kosten, en wie het controleert. Met je `top_fine` geeft het percentage de doorslag boven een omzet van 500 miljoen euro bij een verbod of een andere plicht, en boven 750 miljoen bij foute informatie. Met je `max_fine` nemen 13 van de 24 maxima van `C.FIRMS` het laagste van de twee: de chatbotstart-up riskeert hoogstens 140.000 euro bij een verbod, en de webwinkel 140 miljoen. Met je `enforcer` houdt het AI-bureau toezicht op vijf van de veertien modellen en systemen, en de landen op de andere negen. In *De AVG en AI: modellen, grondslagen en handhaving* zie je hoe de regels voor gegevensbescherming van de EU gelden voor AI, en hoe toezichthouders al optraden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_enforcer, result_max_fine, result_top_fine):
    L.wrap_up(result_top_fine, result_max_fine, result_enforcer, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
