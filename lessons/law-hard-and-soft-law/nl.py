# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-hard-and-soft-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-hard-and-soft-law", "nl")
    C = L.checks   # who_writes, applies en techniques_named, de regels, sectoren en teksten, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Mens en machine: wat moeilijk is voor wie, en wat de AI Act verbiedt](/course/open/soc-people-and-machines?lang=nl) en [Principes en richtlijnen](/course/open/rai-principles?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_level():
    quick_level = L.choice(
        "quick-level",
        question="De AI Act deelt toepassingen van AI in vier risiconiveaus in. Wat bepaalt het niveau van een toepassing?",
        options={
            "tech": "De techniek binnenin, zoals deep learning",
            "right": "Wat de toepassing mensen kan aandoen",
            "size": "De grootte van de maker",
            "users": "Hoeveel mensen in de EU het systeem elke dag gebruiken, opgeteld over alle lidstaten",
        },
        correct="right",
        why={
            "right": "Goed: hetzelfde soort model kan onschuldig zijn in een spel en een hoog risico hebben bij werving. Waarom zou een wet naar de toepassing kijken, en niet naar de techniek?",
            "tech": "De AI Act kijkt naar waarvoor een systeem gebruikt wordt, niet naar hoe het systeem binnenin werkt. Wat kan hetzelfde model in een spel, en bij werving? Zie [Mens en machine: wat moeilijk is voor wie, en wat de AI Act verbiedt](/course/open/soc-people-and-machines?lang=nl).",
            "size": "Ook een kleine maker kan een systeem voor werving bouwen, en het niveau volgt dan uit de toepassing. Wat bepaalt het niveau? Zie [Mens en machine: wat moeilijk is voor wie, en wat de AI Act verbiedt](/course/open/soc-people-and-machines?lang=nl).",
            "users": "Een systeem met weinig gebruikers kan toch beslissen wie een lening krijgt. Wat bepaalt het niveau? Zie [Mens en machine: wat moeilijk is voor wie, en wat de AI Act verbiedt](/course/open/soc-people-and-machines?lang=nl).",
        },
    )
    quick_level
    return (quick_level,)


@app.cell(hide_code=True)
def quick_check_meanings():
    quick_meanings = L.choice(
        "quick-meanings",
        question="Jobin, Ienca en Vayena vergeleken 84 documenten met principes voor AI. Wat vonden de drie over een woord als transparantie?",
        options={
            "rare": "Weinig documenten noemden het woord",
            "right": "De meeste noemden het woord, met verschillende betekenissen",
            "same": "Elk document gaf het woord dezelfde betekenis",
            "law": "De meeste documenten maakten er een wettelijke plicht van, met een boete voor elk bedrijf dat de plicht schendt",
        },
        correct="right",
        why={
            "right": "Goed: 73 van de 84 noemden transparantie, en de documenten vulden het woord verschillend in. Wat zou een principe als transparantie bindend kunnen maken?",
            "rare": "Transparantie was het principe dat het vaakst genoemd werd, in 73 van de 84 documenten. Waarin verschilden de documenten? Zie [Principes en richtlijnen](/course/open/rai-principles?lang=nl).",
            "same": "De woorden kwamen overeen, de betekenissen niet. Wat vroeg transparantie in verschillende documenten? Zie [Principes en richtlijnen](/course/open/rai-principles?lang=nl).",
            "law": "Jobin, Ienca en Vayena telden welke principes de documenten noemen, en hoe de documenten de principes invullen. Wat vonden de drie over de betekenissen? Zie [Principes en richtlijnen](/course/open/rai-principles?lang=nl).",
        },
    )
    quick_meanings
    return (quick_meanings,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Mens en machine: wat moeilijk is voor wie, en wat de AI Act verbiedt](/course/open/soc-people-and-machines?lang=nl) leerde je de AI Act kennen, een wet met boetes. In [Principes en richtlijnen](/course/open/rai-principles?lang=nl) zag je principes die veel organisaties noemen, maar zonder een rechter erachter. Beide zijn regels voor AI, maar van een andere soort. Drie dingen bepalen wat een regel kan: of iemand de regel moet volgen, wie de regel schrijft en voor welke sectoren de regel geldt. Deze les geeft je de woorden om de soorten uit elkaar te houden, zodat je elke nieuwe regel voor AI kunt lezen en plaatsen.

    **Een voorbeeld uit het dagelijks leven.** Het verkeer kent dezelfde soorten regels. De maximumsnelheid is wet: de politie kan je beboeten. De eigen regel van een wielerclub om achter elkaar te rijden bindt alleen de leden, en de club handhaaft de regel zelf. En het advies om in het donker opvallende kleren te dragen bindt niemand, en toch volgen veel mensen het advies.
    """)
    return


@app.cell(hide_code=True)
def predict_definition():
    guess_definition = L.guess(
        "definition",
        question="In 2021 definieerde het voorstel van de Europese Commissie voor de AI Act AI met een lijst van technieken in een bijlage: machine learning, benaderingen op basis van logica en kennis, en statistische benaderingen. Wat gebeurde er met de lijst in de definitieve AI Act van 2024? Antwoord voordat je verder leest.",
        options={
            "kept": "De lijst bleef ongewijzigd",
            "longer": "De lijst groeide, met de technieken van latere jaren",
            "right": "De lijst verdween uit de definitie: het artikel noemt geen techniek",
            "separate": "De lijst verhuisde naar een aparte wet over AI-technieken, en de Commissie werkt de wet elk jaar bij",
        },
        reveal="**De lijst verdween uit de definitie.** Artikel 3, lid 1, van de AI Act beschrijft wat een systeem doet: een systeem op basis van een machine, ontworpen om met verschillende niveaus van autonomie te werken, dat uit de ontvangen input afleidt hoe het output genereert. Er staat geen techniek in. Helemaal verdwenen is de lijst niet: overweging 12, een van de toelichtingen aan het begin van de wet, noemt benaderingen op basis van machine learning en benaderingen op basis van logica en kennis als voorbeelden. Bijlage I van de wet is nu een lijst van andere wetten, over producten als speelgoed, machines en medische hulpmiddelen.",
    )
    guess_definition
    return (guess_definition,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Hard en soft.** **Hard law** is bindend recht, gemaakt of gesteund door de staat, waarvan een rechter of toezichthouder de regels kan afdwingen met sancties, zoals een EU-verordening als de AI Act. **Soft law** zijn regels die juridisch niet bindend zijn maar wel gedrag sturen, zoals richtsnoeren, principes, gedragscodes en normen. De OESO is een organisatie van regeringen en laat beide soorten zien. Besluiten van de Raad van de OESO zijn juridisch bindend voor alle leden, behalve voor leden die zich bij het aannemen onthouden. Aanbevelingen zijn juridisch niet bindend: een aanbeveling is een politieke toezegging, met de verwachting dat de landen de principes zo goed mogelijk uitvoeren. De OESO-principes voor AI uit [Principes en richtlijnen](/course/open/rai-principles?lang=nl) zijn zo'n aanbeveling. Kenneth Abbott en Duncan Snidal (2000) zien hard en soft als de uiteinden van drie schalen, niet als twee hokjes. Hard betekent: precieze, juridisch bindende verplichtingen, met de uitleg en de handhaving bij een derde, zoals een rechter. Soft betekent: allerlei combinaties van minder precieze regels, een minder strikte verplichting en minder overdracht aan een derde. Zo kan een regel binden en toch vaag zijn. De schaal van hoe precies een regel is loopt van een regel op basis van principes, met een doel als rechtvaardigheid en de details voor wie de regel toepast, tot een regel met precieze eisen. Waarom kies je soft law? Soft law is makkelijker te bereiken, en biedt een manier om met onzekerheid om te gaan: bij een techniek die snel verandert, gaat een principe met ruimte erin langer mee dan een gedetailleerde regel.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wie de regels schrijft.** Cary Coglianese en Evan Mendelson (2010) zetten traditionele regulering, waarbij de staat de regels schrijft en handhaaft, tegenover vormen waarin de partijen onder de regels een deel van het werk doen. In 2003 spraken het Europees Parlement, de Raad en de Commissie af wat twee van deze vormen betekenen. **Zelfregulering** is als een sector of bedrijf zelf regels opstelt en handhaaft zonder dat een wet dat eist, zoals het eigen gebruiksbeleid van een AI-bedrijf: bedrijven en organisaties stellen onder elkaar en voor zichzelf gezamenlijke richtsnoeren op. **Coregulering** is als een wet de doelen vastlegt en het aan partijen in het veld, zoals bedrijven en normalisatie-instellingen, overlaat uit te werken hoe de doelen gehaald worden; normen en praktijkcodes onder de AI Act zijn voorbeelden. In de woorden van 2003 vertrouwt een wet het halen van de doelen, door de wetgever vastgelegd, toe aan zulke partijen. De afspraak stelde ook een grens: deze vormen zijn niet bedoeld voor gevallen waarin grondrechten of belangrijke politieke keuzes op het spel staan.
        """),
        mo.md(r"""
        **Coregulering in de AI Act.** Europese normen, opgesteld door CEN en CENELEC op verzoek van de Commissie, vullen de technische eisen van de wet in; in juni 2021 richtten de twee een gezamenlijke commissie voor AI op, JTC 21. Een norm volgen is een keuze: volgens Verordening 1025/2012 is een norm een technische specificatie waaraan voldoen niet verplicht is. Toch geldt een systeem met een hoog risico dat de normen volgt waar de wet naar verwijst als in overeenstemming met de eisen (artikel 40). De praktijkcode voor AI-modellen voor algemene doeleinden van 10 juli 2025 is een vrijwillig hulpmiddel, ontwikkeld door 13 onafhankelijke experts met inbreng van meer dan 1000 belanghebbenden; bedrijven die de code ondertekenen, kunnen met de code aantonen dat de wet nageleefd wordt. Coglianese en Mendelson noemen nog een vorm: metaregulering. In de woorden van de course verplicht de wet een bedrijf dan een eigen systeem op te zetten om risico's te beheersen, en controleert de wet dat systeem in plaats van elke beslissing. De AI Act doet dat ook, in artikel 9: voor AI-systemen met een hoog risico moet een systeem voor risicobeheer worden vastgesteld, uitgevoerd, gedocumenteerd en in stand gehouden.
        """),
        mo.md(r"""
        **Voor welke sectoren.** Een horizontale regel geldt voor alle sectoren tegelijk. De AI Act is horizontaal, en de AVG, de EU-wet over persoonsgegevens, ook: beide gelden of een systeem nu in de zorg, de financiën of het vervoer werkt. Een sectorale regel geldt voor één sector, zoals Verordening (EU) 2017/745 over medische hulpmiddelen. De twee soorten stapelen: bijlage I van de AI Act noemt productwetten, waaronder de wetten over speelgoed, over machines en over medische hulpmiddelen, en AI in zo'n product valt onder beide. In Oefening 2 zegt `applies(rule, sector)` of een regel geldt in een sector.

        **Neutraal over de techniek.** **Techniekneutraliteit** is het beginsel dat een wet regelt wat een systeem doet en welke gevolgen dat heeft, en niet één bepaalde technologie, zodat de wet niet veroudert als de techniek verandert. Overweging 15 van de AVG zegt het ronduit: de bescherming van mensen hoort technologisch neutraal te zijn en niet af te hangen van de gebruikte technieken, om te voorkomen dat de regels makkelijk te omzeilen zijn. Noemt een wet technieken, dan is de wet te ontwijken met een andere techniek, en moet de wet bij elke nieuwe techniek veranderen. De AI Act haalde de lijst uit de definitie, zoals de voorspelling liet zien, maar is niet overal neutraal: de praktijkcode hierboven bestaat omdat de wet eigen regels heeft voor één soort model. In Oefening 1 zegt `who_writes(writers)` wie een regel schrijft, en in Oefening 3 vindt `techniques_named(text, techniques)` welke technieken een wettekst noemt.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **hard law** | HAARD loo | bindend recht, gemaakt of gesteund door de staat, waarvan een rechter of toezichthouder de regels kan afdwingen met sancties, zoals een EU-verordening als de AI Act | `"binding": True` |
        | **soft law** | SOFT loo | regels die juridisch niet bindend zijn maar wel gedrag sturen, zoals richtsnoeren, principes, gedragscodes en normen; hard law is bindend recht met sancties | `"binding": False` |
        | **zelfregulering** | ZELF-ree-ghuu-lee-ring | als een sector of bedrijf zelf regels opstelt en handhaaft zonder dat een wet dat eist, zoals het eigen gebruiksbeleid van een AI-bedrijf | `"self-regulation"` |
        | **coregulering** | KOO-ree-ghuu-lee-ring | als een wet de doelen vastlegt en het aan partijen in het veld, zoals bedrijven en normalisatie-instellingen, overlaat uit te werken hoe de doelen gehaald worden; normen en praktijkcodes onder de AI Act zijn voorbeelden | `"co-regulation"` |
        | **techniekneutraliteit** | tech-NIEK-neu-traa-lie-teit | het beginsel dat een wet regelt wat een systeem doet en welke gevolgen dat heeft, en niet één bepaalde technologie, zodat de wet niet veroudert als de techniek verandert | `techniques_named(text, techniques)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 1 december 2026 bij stonden, met de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. Zulke wetten veranderen: kijk naar de tekst die geldt op de dag dat je de tekst nodig hebt. De twee codes van een sector, de vijf sectoren en de lijst van zes technieken zijn verzonnen door de course. Ook de schrijvers en sectoren van elke echte regel in `C.RULES` zijn een korte lezing van de course."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een regel voor AI te plaatsen:

    1. Bindt de regel? Kijk wie de regel kan afdwingen: een rechter of toezichthouder met sancties maakt de regel hard law; zonder zo iemand is de regel soft law, hoe breed mensen de regel ook volgen.
    2. Wie schrijft de regel? De staat alleen, de staat en het veld samen (coregulering), of de sector alleen (zelfregulering).
    3. Voor welke sectoren geldt de regel? Alle tegelijk (horizontaal), of één (sectoraal); zet alle regels voor je sector op een rij, want de regels stapelen.
    4. Hoe precies is de regel, en noemt de regel een techniek? Een principe laat ruimte om in te vullen; een lijst van technieken moet bij elke nieuwe techniek veranderen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.RULES` is een lijst van acht regels voor AI, elk een dict. `rule["binding"]` is `True` bij hard law, en `rule["sectors"]` is de string `"all"` bij een regel voor elke sector, of een lijst van sectoren. Voer de cel uit.
    """)
    return


@app.cell
def example_rules():
    for rule in C.RULES:
        print(rule["name"], rule["binding"], rule["sectors"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste drie regels binden, en vijf van de acht gelden in alle sectoren. De Verordening medische hulpmiddelen (in de uitvoer Medical Device Regulation) bindt en geldt in één sector; de OESO-principes voor AI binden niemand en gelden in alle sectoren. Het zijn twee aparte vragen: of een regel bindt, en waar de regel geldt. In Oefening 1 deel je de regels in naar wie de regels schrijft, in Oefening 2 zeg je waar elke regel geldt, en in Oefening 3 zoek je technieken in wetteksten.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_who_writes():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie schrijft de regel?

        `who_writes(writers)` zegt aan de hand van de schrijvers van een regel wie de regel schrijft. `writers` is een lijst met één element voor elke partij die de regel schrijft: `"state"` voor de staat, en `"sector"` voor een partij uit het veld, zoals een bankenvereniging of een normalisatie-instelling. `public` is `True` als de staat bij de schrijvers hoort, en `private` als de sector erbij hoort. De functie geeft `"co-regulation"` als de staat en de sector allebei schrijven, `"self-regulation"` als de sector schrijft zonder de staat, en `"state"` als de staat alleen schrijft. Vervang de `...` door een voorwaarde: de staat en de sector schrijven de regel allebei.

        De check roept `who_writes(["state"])` aan, en dat moet `"state"` geven. Daarna `who_writes(["sector"])`, dat `"self-regulation"` moet geven, en `who_writes(["state", "sector"])`, dat `"co-regulation"` moet geven. Daarna meer gevallen, met de acht regels uit de afbeelding en twee schrijvers uit de sector erbij.
        """),
        L.task("Geef alleen coregulering als de staat en de sector allebei schrijven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_who_writes():
    box_who_writes = L.code_box("who_writes", lines=9)
    box_who_writes
    return (box_who_writes,)


@app.cell(hide_code=True)
def check_who_writes(box_who_writes):
    result_who_writes = L.check("who_writes", box_who_writes.value)
    result_who_writes
    return (result_who_writes,)


@app.cell(hide_code=True)
def hints_who_writes():
    L.hints(
        "who_writes",
        [
            "`public` en `private` zijn elk `True` of `False`. Coregulering vraagt om allebei tegelijk: welk woord verbindt twee voorwaarden die allebei moeten gelden?",
            "Controleer met de hand met `who_writes([\"sector\", \"sector\"])`: twee schrijvers, allebei uit de sector, en geen staat. De check verwacht dus `\"self-regulation\"`.",
            "`    if ___ and ___:`",
        ],
        why="`public and private` is alleen `True` als de staat en de sector allebei schrijven. Twee schrijvers zijn niet genoeg. De check laat eerst gevallen zien waarin elke regel met twee schrijvers de staat en de sector heeft, zodat `len(writers) > 1` pas bij de andere gevallen fout gaat, zoals bij twee schrijvers uit de sector.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_applies():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Waar geldt de regel?

        `applies(rule, sector)` zegt of een regel geldt in een sector. `rule` is een dict zoals in `C.RULES`, en `sector` is een string zoals `"health"`. Bij een regel voor elke sector is `rule["sectors"]` de string `"all"`; bij een sectorale regel is het een lijst, zoals `["health"]`. Geldt de voorwaarde, dan geeft de functie meteen `True`; na de `if` zoekt `return sector in rule["sectors"]` de sector op in de lijst. Vervang de `...` door een voorwaarde: de regel geldt in alle sectoren.

        De check roept `applies({"name": "AI Act", "binding": True, "writers": ["state"], "sectors": "all"}, "health")` aan, en dat moet `True` geven. Daarna `applies({"name": "Medical Device Regulation", "binding": True, "writers": ["state"], "sectors": ["health"]}, "finance")`, dat `False` moet geven, en `applies({"name": "code of a bank association", "binding": False, "writers": ["sector"], "sectors": ["finance"]}, "finance")`, dat `True` moet geven. Daarna meer gevallen, met alle acht regels uit de afbeelding in alle vijf sectoren erbij.
        """),
        L.task("Laat een regel voor alle sectoren overal gelden, bindend of niet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_applies():
    box_applies = L.code_box("applies", lines=5)
    box_applies
    return (box_applies,)


@app.cell(hide_code=True)
def check_applies(box_applies):
    result_applies = L.check("applies", box_applies.value)
    result_applies
    return (result_applies,)


@app.cell(hide_code=True)
def hints_applies():
    L.hints(
        "applies",
        [
            "`rule[\"sectors\"]` bevat de sectoren van de regel: de string `\"all\"`, of een lijst. Welke vergelijking zegt dat het de string `\"all\"` is? Hier speelt niet mee of de regel bindt.",
            "Controleer met de hand met `applies({\"name\": \"OECD AI Principles\", \"binding\": False, \"writers\": [\"state\"], \"sectors\": \"all\"}, \"hiring\")`: de principes binden niemand, en toch gelden de principes in elke sector. De check verwacht dus `True`.",
            "`    if ___ == \"all\":`",
        ],
        why="`rule[\"sectors\"] == \"all\"` vraagt waar een regel geldt, niet of de regel bindt: ook soft law zoals de OESO-principes voor AI geldt in elke sector. De check laat eerst gevallen zien waarin elke regel voor alle sectoren bindt, zodat een voorwaarde met een vraag naar het binden pas bij de andere gevallen fout gaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_techniques():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Noemt de tekst een techniek?

        `techniques_named(text, techniques)` geeft, in de volgorde van de lijst `techniques`, elke techniek die een wettekst noemt. `techniques` bevat namen in kleine letters, zoals `"deep learning"`, en `text` is de hele tekst. De loop gaat met `for technique in techniques:` door de lijst, en `found.append(technique)` voegt een techniek toe aan `found`. `in` zegt of een string in een andere string staat. Een wettekst begint een zin met een hoofdletter, zoals in "Machine learning approaches", en `"Machine learning".lower()` geeft `"machine learning"`. Vervang de `...` door een voorwaarde: de techniek staat in de tekst, met of zonder hoofdletters.

        De check roept `techniques_named("a system based on deep learning", ["deep learning", "expert systems"])` aan, en dat moet `["deep learning"]` geven. Daarna `techniques_named("rules written by experts, with no learning", ["deep learning", "expert systems"])`, dat `[]` moet geven, en `techniques_named("expert systems and deep learning together", ["deep learning", "expert systems"])`, dat `["deep learning", "expert systems"]` moet geven. Daarna meer gevallen, met de vijf wetteksten uit de afbeelding en hoofdletters erbij.
        """),
        L.task("Houd elke techniek die de tekst noemt, met of zonder hoofdletters."),
    ])
    return


@app.cell(hide_code=True)
def exercise_techniques():
    box_techniques = L.code_box("techniques", lines=7)
    box_techniques
    return (box_techniques,)


@app.cell(hide_code=True)
def check_techniques(box_techniques):
    result_techniques = L.check("techniques", box_techniques.value)
    result_techniques
    return (result_techniques,)


@app.cell(hide_code=True)
def hints_techniques():
    L.hints(
        "techniques",
        [
            "`technique` is één naam uit de lijst, in kleine letters, en `text` is de hele tekst. Welke van de twee hoort in de andere te staan? En wat doet een hoofdletter aan het begin van de tekst met de vergelijking?",
            "Controleer met de hand met `techniques_named(\"Deep learning for images\", [\"deep learning\"])`: de tekst begint met een hoofdletter D, en noemt toch deep learning. De check verwacht dus `[\"deep learning\"]`.",
            "`        if ___ in ___.lower():`",
        ],
        why="`technique in text.lower()` zoekt de techniek in de tekst in kleine letters, zodat ook \"Machine learning\" aan het begin van een zin meetelt. De check laat eerst gevallen zien waarin elke tekst in kleine letters staat, zodat een functie zonder `.lower()` pas bij de andere gevallen fout gaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_form():
    mo.md(r"""
    ### Oefening 4. Welke vorm past?

    Gebruik wat de afspraak van 2003 zegt over co- en zelfregulering.
    """)
    return


@app.cell(hide_code=True)
def choice_form_cell():
    choice_form = L.choice(
        "form",
        question="Een verzonnen land wil regels voor AI-systemen die beslissen wie een uitkering krijgt. De rechten van de aanvragers staan op het spel. Welke vorm past het best?",
        options={
            "self": "Een eigen code van de uitkeringsinstanties",
            "right": "Een bindende wet, geschreven en gehandhaafd door de staat",
            "co": "Doelen in een wet, met de details overgelaten aan een code van de sector",
            "oecd": "Alleen de OESO-principes voor AI, want de regeringen van veel landen zijn het daar al over eens",
        },
        correct="right",
        why={
            "right": "Goed: volgens de afspraak van 2003 passen co- en zelfregulering niet als grondrechten of belangrijke politieke keuzes op het spel staan. Wie zou controleren of de instanties de wet volgen?",
            "self": "Een eigen code van de instanties bindt niemand wettelijk, en de instanties handhaven de code zelf. Welke vorm kan een rechter afdwingen, als de rechten van aanvragers op het spel staan?",
            "co": "Coregulering laat de details over aan het veld, en de afspraak van 2003 sluit coregulering uit als grondrechten op het spel staan. Welke vorm blijft over?",
            "oecd": "De OESO-principes voor AI zijn een aanbeveling, en een aanbeveling is juridisch niet bindend. Wat gebeurt er als een instantie een principe negeert?",
        },
    )
    choice_form
    return (choice_form,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Mens en machine: wat moeilijk is voor wie, en wat de AI Act verbiedt](/course/open/soc-people-and-machines?lang=nl) leerde je de risicopiramide van de AI Act kennen; hier zag je wat voor regel de wet is: hard law voor alle sectoren, met normen en een praktijkcode, samen met het veld geschreven. In [Principes en richtlijnen](/course/open/rai-principles?lang=nl) hadden principes geen rechter achter zich; hier kregen de principes een naam: soft law. Met je `who_writes` komen 4 van de 8 regels van de staat alleen, 2 uit coregulering en 2 uit zelfregulering, en alle 3 bindende regels komen van de staat. Met je `applies` gelden 7 van de 8 regels in de zorg, want de horizontale regels komen bovenop de regels van de sector zelf. Met je `techniques_named` noemt de lijst uit 2021 5 van de 6 technieken, de definitieve definitie geen enkele. In *Reguleren naar risico: vooraf of achteraf* zie je hoe een wet de zwaarste regels legt waar de verwachte schade het grootst is.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_form, result_applies, result_techniques, result_who_writes):
    L.wrap_up(result_who_writes, result_applies, result_techniques, choice_form)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
