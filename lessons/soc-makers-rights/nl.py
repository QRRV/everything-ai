# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-makers-rights. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-makers-rights", "nl")
    C = L.checks   # writer_ok, replica_ok en shares, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [AI als creatief gereedschap, en nieuwe kunstvormen](/course/open/soc-creative-tool?lang=nl), en een vraag over [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_walk():
    quick_walk = L.choice(
        "quick-walk",
        question="In `walk` is een beeld `(1 - t) * a + t * b`. Wat is het beeld bij `t` 0,25 voor één vierkant met 0 (leeg) in `a` en 8 (donkerst) in `b`?",
        options={
            "half": "4",
            "right": "2: driekwart van 0, plus een kwart van 8",
            "six": "6",
            "quarter": "0,25: het deel van `b` zelf, want `t` zegt hoe ver de wandeling tussen de twee werken gekomen is",
        },
        correct="right",
        why={
            "right": "Goed: na een kwart van de weg is driekwart van `a` over en is een kwart van `b` gekomen. Wat is het beeld bij `t` 0,75?",
            "half": "4 is halverwege, bij `t` 0,5, en een kwart van de weg is minder ver. Wat is een kwart van 8? Zie [AI als creatief gereedschap, en nieuwe kunstvormen](/course/open/soc-creative-tool?lang=nl).",
            "six": "6 is driekwart van 8, het beeld bij `t` 0,75. Welk deel van `b` geeft `t` 0,25? Zie [AI als creatief gereedschap, en nieuwe kunstvormen](/course/open/soc-creative-tool?lang=nl).",
            "quarter": "`t` is het deel van `b`, niet de waarde: het beeld bevat een kwart van de waarde van `b`. Wat is een kwart van 8? Zie [AI als creatief gereedschap, en nieuwe kunstvormen](/course/open/soc-creative-tool?lang=nl).",
        },
    )
    quick_walk
    return (quick_walk,)


@app.cell(hide_code=True)
def quick_check_book():
    quick_book = L.choice(
        "quick-book",
        question="Kris schrijft de tekst van een prentenboek, zet de pagina's in volgorde, en maakt elk plaatje met prompts in Midjourney. Wat kan Kris volgens het Amerikaanse Copyright Office registreren?",
        options={
            "all": "Het hele boek, ook de plaatjes",
            "right": "De tekst en de volgorde van de pagina's, niet de plaatjes",
            "none": "Niets",
            "pictures": "Alleen de plaatjes, want de prompts van Kris zijn het creatieve deel van het boek",
        },
        correct="right",
        why={
            "right": "Goed: net als bij Zarya of the Dawn zijn de tekst en de ordening menselijk auteurschap, en plaatjes van alleen prompts niet. Wat zou Kris met de plaatjes moeten doen om een deel ervan te claimen?",
            "all": "Bij Zarya of the Dawn registreerde het Office de tekst en de ordening, niet de beelden van Midjourney. Welke delen maakte Kris? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
            "none": "AI gebruiken voor sommige delen neemt de delen van een mens niet weg. Welke delen van het boek zijn het werk van Kris? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
            "pictures": "Volgens het Office zijn alleen prompts niet genoeg: een mens moet genoeg van de expressie bepalen. Welke delen bepaalde Kris? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
        },
    )
    quick_book
    return (quick_book,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI als creatief gereedschap, en nieuwe kunstvormen](/course/open/soc-creative-tool?lang=nl) maakte je een generatief werk, en zag je hoe een verkoop van kunst gemaakt met AI protest van kunstenaars opriep. In [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) zocht je uit welke delen van een werk gemaakt met AI beschermd kunnen zijn, en waarom alleen prompts niet genoeg zijn. Deze les vraagt wat de makers van de werken waarvan een model leerde terug mogen vragen. Kort na de eerste open beeldmodellen vonden kunstenaars de eigen naam terug in prompts, getypt om beelden in de stijl van de kunstenaar te krijgen. Volgens de schilder Greg Rutkowski begon het voor veel kunstenaars op een bedreiging van de loopbaan te lijken. Kunstenaars vragen om drie dingen, toestemming, vermelding en vergoeding, en sommigen beschermen het eigen werk met gereedschap om te verstoren wat een model ervan leert. In 2023 staakten schrijvers en acteurs in Hollywood maandenlang, voor een deel om AI, en wonnen regels voor het gebruik ervan. Daarna schrijf je twee van deze regels als code, toets je gevallen eraan, en verdeel je een fonds onder makers.

    **Een voorbeeld uit het dagelijks leven.** Een buur ziet je elke ochtend brood bakken en leert je recept uit het hoofd. Daarna opent de buur aan de overkant een bakkerij met brood net als het jouwe, onder een bord met jouw naam erop. Moest de buur het eerst aan je vragen? Hoort jouw naam op het bord? En hoort een deel van het geld naar jou te gaan?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_prompts = L.guess(
        "prompts",
        question="In september 2022 volgde de site Lexica meer dan 10 miljoen beelden en prompts gemaakt met Stable Diffusion. Hoe vaak was de naam van de fantasyschilder Greg Rutkowski in een prompt gebruikt, en de naam van Pablo Picasso? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer 900 keer voor Rutkowski, en 2.000 keer voor Picasso",
            "same": "Allebei ongeveer 2.000 keer",
            "right": "Ongeveer 93.000 keer voor Rutkowski, en 2.000 keer of minder voor Picasso",
            "most": "Meer dan 5 miljoen keer voor Rutkowski: één op de twee prompts noemde een kunstenaar, meestal Rutkowski, tegen een paar duizend keer voor Picasso",
        },
        reveal="**Ongeveer 93.000 keer.** Volgens MIT Technology Review was de naam van Greg Rutkowski op 16 september 2022 ongeveer 93.000 keer als prompt gebruikt, meer dan 46 keer zo vaak als Michelangelo, Pablo Picasso of Leonardo da Vinci, met elk ongeveer 2.000 prompts of minder. Rutkowski vreesde voor het werk van een leven: het internet zou zo vol raken met kunst gemaakt met AI dat het eigen werk niet meer te vinden zou zijn. Hieronder lees je wat kunstenaars vragen, en wat schrijvers en acteurs wonnen.",
    )
    guess_prompts
    return (guess_prompts,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie is de auteur?** Wat volgt is de stand zoals de bronnen er op 4 december 2026 bij stonden, en het is geen juridisch advies. Het recht beantwoordt een deel van de vraag: in de Verenigde Staten kan alleen beschermd zijn wat een mens bepaalde, en alleen prompts zijn niet genoeg. Kunst vraagt meer. Van wie is een beeld gemaakt met een model: van de persoon met de prompts, van de mensen achter het model, of van de vele makers van de werken waarvan het model leerde? En is het origineel, als alles uit wat het model zag komt? In april 2023 won Boris Eldagsen de categorie Creative van de Sony World Photography Awards met een beeld gemaakt met DALL-E 2, en weigerde de prijs, want AI is volgens Eldagsen geen fotografie. Eldagsen gaf zulke beelden een eigen naam, promptografie: gemaakt met prompts, terwijl fotografie gemaakt wordt met licht.

        **Stijlimitatie.** **Stijlimitatie** is met AI nieuw werk maken in de herkenbare stijl van één bepaalde maker, door de maker in een prompt te noemen of door een model verder te trainen op het werk van de maker; papers noemen het style mimicry. Een maker bouwt een stijl in jaren op, en een model kan de stijl in seconden nadoen, na training op werken zonder toestemming van de maker. In september 2022 was de naam van Greg Rutkowski op Lexica ongeveer 93.000 keer als prompt gebruikt, en volgens MIT Technology Review hadden kunstenaars geen keus: het werk zat in de database, en eruit halen kon niet.

        **Toestemming, vermelding en vergoeding.** Wat kunstenaars vragen komt neer op drie woorden, **toestemming, vermelding en vergoeding**: vraag het voordat je op een werk traint, noem de maker, en betaal. In oktober 2024 begon de componist Ed Newton-Rex het Statement on AI Training, binnen enkele dagen getekend door ongeveer 20.000 mensen. De verklaring zegt in één zin dat werk van makers zonder licentie gebruiken om generatieve AI te trainen een grote, onrechtvaardige bedreiging is voor het inkomen van de mensen achter deze werken, en niet toegestaan mag worden. In de gebruikersstudies van Glaze verwachtte 53% van de kunstenaars minder of geen werk meer online te zetten, voor zover dat nog niet gebeurd was, en 55% verwachtte dat dit de loopbaan zou schaden. Goed betalen is moeilijk. In oktober 2022 begon de beeldbank Shutterstock een fonds voor de makers van de beelden waarop modellen trainden, en het bedrag in het fonds zou in verhouding staan tot de waarde van de overeenkomst over de dataset. Een onderzoeker van CQUniversity waarschuwde dat niemand kan zeggen hoeveel één werk een model leerde, dat er misschien nooit een manier komt om dat precies te meten, en dat een vergoeding nog geen rechtvaardige vergoeding is.

        **Glaze en Nightshade.** Sommige makers beschermen het eigen werk zelf. Glaze, van de University of Chicago (2023), laat kunstenaars nauwelijks zichtbare verstoringen aan beelden toevoegen: kleine veranderingen, voor mensen bijna onzichtbaar, waardoor een model dat op de beelden traint een andere stijl leert. In gebruikersstudies met meer dan 1.000 kunstenaars vond 92% de verstoringen klein genoeg om de waarde van het werk niet te schaden. Nightshade (2023) gaat verder: beelden die er gewoon uitzien en een model iets verkeerds leren over een woord, zodat minder dan 100 ervan een prompt van Stable Diffusion SDXL kunnen bederven, als laatste verdediging tegen scrapers die verzoeken om niet te verzamelen negeren. Beide zijn gratis, en Glaze werd in een jaar meer dan 2,3 miljoen keer gedownload. Toch zijn het geen sloten: in 2024 liet een studie van Robert Hönig en anderen zien dat eenvoudige methoden, zoals beelden opschalen, zulke bescherming ongedaan kunnen maken, en concludeerde de studie dat gereedschap op basis van zulke verstoringen kunstenaars niet betrouwbaar kan beschermen tegen misbruik van generatieve AI. Het team van Glaze gaf toe dat de aanval veel effect had op de bescherming van versie 1 van Glaze, en bracht een sterkere versie uit.

        **Hollywood, 2023.** In 2023 staakten de schrijvers van de Writers Guild of America (WGA) 148 dagen, van 2 mei tot 27 september, en de acteurs van SAG-AFTRA 118 dagen, van 14 juli tot 9 november, voor een deel om AI. Het contract van de schrijvers liep tot 1 mei 2026 en gaf vier regels. AI mag geen literair materiaal schrijven of herschrijven. Materiaal gemaakt door AI geldt niet als bronmateriaal, en zo wordt een schrijver met een script van AI behandeld als de eerste schrijver van het scenario, met de vermelding en het loon van een eerste schrijver. Een schrijver mag kiezen om AI te gebruiken, met toestemming van het bedrijf, alleen mag het bedrijf de schrijver niet verplichten om AI te gebruiken. En het bedrijf moet de schrijver vertellen of materiaal voor de schrijver gemaakt is door AI. Over training hield de vakbond alleen het recht om te zeggen dat AI trainen op het werk van de schrijvers verboden is. Op 5 december 2023 keurden de acteurs het eigen contract goed met 78,33% van de stemmen, met gedetailleerde regels voor geïnformeerde toestemming en vergoeding bij het gebruik van AI. Een acteur moet toestemming geven voor een digitale replica: een kopie van de acteur gemaakt met een computer. Voor een replica gemaakt tijdens het werk is het loon niet minder dan wat de acteur anders betaald had gekregen. Veranderingen in de postproductie, zoals cosmetische aanpassingen, ruisonderdrukking of timing, vragen geen toestemming. Maakt een studio een synthetische acteur, helemaal gemaakt met een computer, dan moet de studio het de vakbond melden. Niets in het contract verbiedt AI te trainen op de opnames van de acteurs. In 2026 keurden beide vakbonden nieuwe contracten tot 2030 goed, met 90,38% en 91,42% van de stemmen; het contract van de acteurs bouwt voort op de AI-regels van 2023, en beperkt synthetische acteurs verder.

        **Wat het betekent.** Zulke regels kun je precies opschrijven. Elke regel zegt wanneer iets mag, als voorwaarden verbonden met `and`, `or` en `not`, soms met een uitzondering, en een geval houdt zich aan de regel of breekt de regel. Een regel als code schrijven laat zien waar de woorden ruimte laten: is precies betalen wat iemand toekomt genoeg, en helpt vertellen als de studio AI eist? Ook vergoeden is een keuze: een fonds kan verdelen naar het aantal werken, naar de waarde van elke overeenkomst, of gelijk, en niemand kan precies meten wat één werk een model leerde.

        **Van onderzoek naar code.** `writer_ok(case)` zegt voor een geval bij een studio, als dict, of het geval zich houdt aan de twee regels over het gebruik van AI van het contract van de schrijvers: de studio verplicht geen AI, en materiaal gemaakt door AI wordt verteld. `replica_ok(use)` zegt voor een gebruik van een digitale replica, als dict, of het gebruik zich houdt aan de regel van het contract van de acteurs: alleen postproductie, of toestemming en een loon van minstens wat het werk had opgebracht als de acteur het zelf had gedaan. `shares(counts, pool)` verdeelt het geld `pool` onder makers, in verhouding tot het aantal werken van elke maker in `counts`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de twee stakingen van 2023 over de maanden: de 148 dagen van de schrijvers en de 118 van de acteurs, waarvan 75 dagen samen. Daaronder een tijdlijn van makers en modellen, van de 93.000 prompts met de naam van Greg Rutkowski in 2022 tot de nieuwe contracten van 2026.

        **De gegevens in code.** `C.STUDIO` bevat vijf verzonnen gevallen bij een studio, elk een dict met de keys `"required"`, `"ai_made"` en `"told"`, zoals `{"required": False, "ai_made": True, "told": False}` voor een concept gemaakt door AI waarover de schrijver niets hoort. `C.USES` bevat vijf verzonnen gebruiken van een replica, elk met de keys `"post"`, `"consent"`, `"paid"` en `"owed"`, de laatste twee in Amerikaanse dollar. `C.FUND` is `{"A": 2000, "B": 1000, "C": 600, "D": 300, "E": 100}`: vijf verzonnen makers, elk met het aantal werken waarvan een model leerde, en `C.POOL` is `10000`, het geld om te verdelen. `C.writer_ok`, `C.replica_ok` en `C.shares` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **toestemming, vermelding en vergoeding** | toe-STEM-ming, ver-MEL-ding en ver-GOE-ding | wat makers vragen als iemand een model op het werk van de makers traint: eerst vragen, de maker noemen, en betalen | `C.shares(C.FUND, C.POOL)` |
        | **stijlimitatie** | STEIL-ie-mie-taa-tsie | met AI nieuw werk maken in de herkenbare stijl van één bepaalde maker, door de maker in een prompt te noemen of door een model verder te trainen op het werk van de maker; papers noemen het style mimicry | `"Greg Rutkowski" in prompt` |
        """),
        L.watch_out("De regels zijn van één moment: deze les geeft de contracten van 2023 zoals de bronnen er op 4 december 2026 over schreven, de nieuwe contracten lopen van 2026 tot 2030, en niets hiervan is juridisch advies."),
        L.watch_out("Een contract bindt alleen wie het tekende: de AI-regels van de WGA en SAG-AFTRA gelden voor werk voor de studio's in deze afspraken, niet voor elke schrijver, acteur of kunstenaar op de wereld."),
        L.watch_out("Gereedschap als Glaze verandert wat een model van een beeld leert; het haalt het beeld niet van het web, en eenvoudige methoden kunnen het ongedaan maken."),
        L.watch_out("Een fonds verdelen naar het aantal werken is één keuze van vele: niemand kan precies meten hoeveel één werk een model leerde."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo schrijf je een regel uit een contract als code, en toets je een gebruik van het werk van een maker:

        1. Lees wie de regel beschermt, en wat de regel vraagt, in de woorden van het contract.
        2. Maak van elke voorwaarde een vraag met ja of nee als antwoord, een key van een dict.
        3. Zet een uitzondering voorop, zoals postproductie, en verbind de andere voorwaarden met `and`, `or` en `not`.
        4. Toets de regel op gevallen, ook op de grens, zoals een loon van precies wat iemand toekomt.
        5. Stel bij elk gebruik van het werk van een maker de drie vragen: gaf de maker toestemming, wordt de maker genoemd, en wordt de maker betaald?
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Houdt een concept gemaakt door AI waarover de schrijver niets hoort zich aan de regels van de schrijvers, mag een replica de helft betaald krijgen, en hoe verdeelt het fonds van de course 10.000? De cel toont wat `C.writer_ok` zegt van het tweede geval van de studio, `C.STUDIO[1]` (geteld vanaf 0), wat `C.replica_ok` zegt van het derde gebruik van een replica, `C.USES[2]`, en de delen van `C.FUND`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.writer_ok(C.STUDIO[1]))
    print(C.replica_ok(C.USES[2]))
    print(C.shares(C.FUND, C.POOL))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `False`: de studio gaf de schrijver een concept gemaakt door AI en zweeg erover, en dat breekt de regel over vertellen. `False`: de acteur gaf toestemming, alleen is de helft van wat het werk had opgebracht minder dan het contract toestaat. `{'A': 5000.0, 'B': 2500.0, 'C': 1500.0, 'D': 750.0, 'E': 250.0}`: 10.000 verdeeld over 4.000 werken is 2,50 per werk, en zo krijgt maker A, met 2.000 werken, 5.000, en maker E, met 100 werken, 250. In oefening 1 schrijf je `writer_ok`, in oefening 2 `replica_ok`, en in oefening 3 `shares`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_writer():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De regels van de schrijvers

        `writer_ok(case)` zegt of een geval bij een studio zich houdt aan de regels over AI van het contract van de schrijvers van 2023. `case` is een dict zoals de gevallen in `C.STUDIO`. `required = case["required"]` is `True` als de studio de schrijver verplicht om AI te gebruiken, `ai_made = case["ai_made"]` is `True` als materiaal voor de schrijver gemaakt is door AI, en `told = case["told"]` is `True` als de studio dat aan de schrijver vertelde. De regels: de studio mag AI niet verplichten, en materiaal gemaakt door AI moet verteld worden; als geen materiaal door AI gemaakt is, valt er niets te vertellen. `not` maakt van `True` `False`, `and` vraagt om beide kanten, en `or` om één ervan. `return ...` geeft het antwoord terug, `True` of `False`. Vervang de `...` door de regel.

        De check roept `writer_ok({"required": False, "ai_made": True, "told": False})` aan, en dat moet `False` geven. Daarna `writer_ok({"required": False, "ai_made": True, "told": True})`, dat `True` moet geven. Daarna volgen meer gevallen, onder andere zonder AI, met een studio die AI eist en het vertelt, en met een dict met een extra key, zoals `writer_ok({"required": False, "ai_made": False, "told": False})`.
        """),
        L.task("Laat `writer_ok` zich aan beide regels van het contract van de schrijvers houden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_writer():
    box_writer = L.code_box("writer_ok", lines=6)
    box_writer
    return (box_writer,)


@app.cell(hide_code=True)
def check_writer(box_writer):
    result_writer = L.check("writer_ok", box_writer.value)
    result_writer
    return (result_writer,)


@app.cell(hide_code=True)
def hints_writer():
    L.hints(
        "writer_ok",
        [
            "`required`, `ai_made` en `told` zijn elk `True` of `False`. De studio mag AI niet verplichten: wat geeft `not required`? En materiaal gemaakt door AI moet verteld worden: welke van `told` en `not ai_made` moet gelden, minstens één of allebei?",
            "Reken het na: in het eerste geval van de check is AI niet verplicht, alleen is materiaal gemaakt door AI niet verteld, en zo breekt het geval de regel over vertellen en moet het `False` geven. Een verborgen geval is `writer_ok({\"required\": False, \"ai_made\": False, \"told\": False})`: nergens AI, en zo valt er niets te vertellen, en dat moet `True` geven.",
            "`    return not required and (___ or not ai_made)`",
        ],
        why="`not required and (told or not ai_made)` houdt zich aan beide regels: de studio verplicht geen AI, en de schrijver hoorde het, of geen materiaal is door AI gemaakt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_replica():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een digitale replica

        `replica_ok(use)` zegt of een gebruik van een digitale replica zich houdt aan de regel van het contract van de acteurs van 2023. `use` is een dict zoals de gebruiken in `C.USES`, met de keys `"post"` (`True` voor alleen een verandering in de postproductie), `"consent"` (`True` als de acteur toestemming gaf), `"paid"` (wat de acteur voor het gebruik betaald krijgt) en `"owed"` (wat de acteur betaald had gekregen om het werk zelf te doen). `if use["post"]:` komt eerst: een verandering in de postproductie vraagt geen toestemming, en zo geeft `return True` meteen `True` terug. Voor elk ander gebruik moet de acteur toestemming geven, en mag het loon niet minder zijn dan wat de acteur toekomt. `>=` betekent minstens: `5 >= 5` is `True`. Vervang de `...` door de regel voor elk ander gebruik.

        De check roept `replica_ok({"post": False, "consent": True, "paid": 1200, "owed": 1200})` aan, en dat moet `True` geven. Daarna `replica_ok({"post": False, "consent": True, "paid": 600, "owed": 1200})`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere met postproductie, een acteur zonder toestemming en een loon net onder wat de acteur toekomt, zoals `replica_ok({"post": False, "consent": False, "paid": 1500, "owed": 1200})`.
        """),
        L.task("Laat `replica_ok` om de toestemming en om het loon vragen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_replica():
    box_replica = L.code_box("replica_ok", lines=5)
    box_replica
    return (box_replica,)


@app.cell(hide_code=True)
def check_replica(box_replica):
    result_replica = L.check("replica_ok", box_replica.value)
    result_replica
    return (result_replica,)


@app.cell(hide_code=True)
def hints_replica():
    L.hints(
        "replica_ok",
        [
            "`use[\"consent\"]` is `True` als de acteur toestemming gaf, en `use[\"paid\"]` en `use[\"owed\"]` zijn bedragen. Het contract vraagt om beide: de toestemming, en een loon van niet minder dan wat de acteur toekomt. Welke vergelijking zegt dat `use[\"paid\"]` minstens `use[\"owed\"]` is?",
            "Reken het na: in het eerste geval van de check gaf de acteur toestemming en krijgt de acteur 1.200 van 1.200, precies wat de acteur toekomt, en dat is niet minder, en zo moet het `True` geven. Een verborgen geval is `replica_ok({\"post\": False, \"consent\": False, \"paid\": 1500, \"owed\": 1200})`: meer betaald dan nodig, alleen gaf de acteur nooit toestemming, en zo moet het `False` geven.",
            "`    return use[\"consent\"] and use[\"paid\"] ___ use[\"owed\"]`",
        ],
        why="`use[\"consent\"] and use[\"paid\"] >= use[\"owed\"]` vraagt om beide delen van de regel: de acteur gaf toestemming, en het loon is minstens wat het werk had opgebracht als de acteur het zelf had gedaan.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een fonds voor makers

        `shares(counts, pool)` verdeelt het geld `pool` onder makers, naar het aantal werken van elke maker waarvan een model leerde. `counts` is een dict zoals `C.FUND`, met een aantal werken voor elke maker. `total = sum(counts.values())` telt alle werken op, want `counts.values()` geeft de getallen van de dict. `out = {}` begint een lege dict, `for name in counts:` gaat de makers langs, `out[name] = ...` zet het deel van `name` erin, en `return out` geeft alle delen terug. Een maker met een kwart van de werken krijgt een kwart van de pot. Vervang de `...` door het deel van `name`.

        De check roept `shares({"A": 3, "B": 1}, 100)` aan, en dat moet `{"A": 75, "B": 25}` geven. Daarna `shares({"A": 1, "B": 1, "C": 2}, 40)`, dat `{"A": 10, "B": 10, "C": 20}` moet geven. Daarna volgen meer gevallen, onder andere zonder makers, met een pot van 0 en met delen met cijfers achter de komma, zoals `shares({"A": 1, "B": 2}, 10)`.
        """),
        L.task("Laat `shares` elke maker het deel van de pot geven dat past bij het deel van de werken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=7)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "`out[name]` is het deel van de maker `name`, `counts[name]` de werken van deze maker, `total` alle werken, en `pool` het geld. Welk deel van alle werken hoort bij `name`, en waarmee vermenigvuldig je dat deel?",
            "Reken het na: in `shares({\"A\": 3, \"B\": 1}, 100)` zijn er 4 werken, en zo heeft A er 3 van de 4 en krijgt A driekwart van 100, en dat is 75. Een verborgen geval is `shares({\"A\": 1, \"B\": 2}, 10)`: A heeft een derde van de werken, en zo moet het `{\"A\": 3.3333, \"B\": 6.6667}` geven.",
            "`        out[name] = pool * counts[name] / ___`",
        ],
        why="`pool * counts[name] / total` geeft elke maker het deel van de pot dat past bij het deel van de werken: de werken van `name`, gedeeld door alle werken, keer het geld.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Gevraagd, genoemd, betaald?

    Een beeldbedrijf traint een model op het online portfolio van een illustrator, zonder te vragen. De gebruikers van het bedrijf typen de naam van de illustrator in prompts om de stijl te krijgen. Later zet het bedrijf de illustrator op een lijst van de kunstenaars in de gegevens, en betaalt niets.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke van toestemming, vermelding en vergoeding kreeg de illustrator?",
        options={
            "all": "Alle drie",
            "right": "Alleen vermelding, zonder toestemming en zonder vergoeding",
            "none": "Geen: een lijst met namen is geen vermelding",
            "two": "Toestemming en vermelding: het portfolio stond online voor iedereen, en de naam staat op de lijst naast de gegevens",
        },
        correct="right",
        why={
            "right": "Goed: de naam staat op de lijst, alleen vroeg niemand iets, en betaalde niemand. Welk gereedschap had de illustrator voor de training kunnen gebruiken, en hoe zeker zou dat zijn?",
            "all": "De illustrator werd genoemd, alleen: werd de illustrator voor de training gevraagd, of erna betaald?",
            "none": "Een lijst met namen geeft geen toestemming en geen loon, alleen zegt de lijst wel van wie het werk was. Is de makers noemen geen soort vermelding?",
            "two": "Een portfolio online is er om bekeken te worden, niet om op te trainen, en niemand vroeg iets. Welke van de drie vraagt om een vraag voor de training?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI als creatief gereedschap, en nieuwe kunstvormen](/course/open/soc-creative-tool?lang=nl) zag je wat kunstenaars met AI maken. In [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) zocht je uit wat het recht in zo'n werk beschermt. Hier zag je wat de makers van de werken waarvan een model leerde vragen: toestemming, vermelding en vergoeding, tegen stijlimitatie, met gereedschap zoals Glaze en Nightshade om de training te verstoren, en methoden om dat ongedaan te maken. Je `writer_ok` schreef de regels van de schrijvers, gewonnen in 2023 na 148 dagen staken: van de vijf gevallen bij de studio houden twee zich eraan. Je `replica_ok` schreef de regel van de acteurs, gewonnen na 118 dagen: van de vijf gebruiken van een replica houden drie zich eraan. En je `shares` verdeelde een fonds van 10.000 tegen 2,50 per werk, één manier van vele om makers te betalen. Hierna volgt op de route van dit domein *Maakt AI cultuur eenvormig?*: wat er met cultuur gebeurt als veel mensen teksten en beelden maken met dezelfde paar modellen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_replica, result_shares, result_writer):
    L.wrap_up(result_writer, result_replica, result_shares, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
