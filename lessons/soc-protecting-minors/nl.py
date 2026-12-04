# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-protecting-minors. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-protecting-minors", "nl")
    C = L.checks   # through, refused en lowest_limit, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Chatbots in de geestelijke gezondheidszorg](/course/open/soc-mental-health-apps?lang=nl), en een vraag over [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_did():
    quick_did = L.choice(
        "quick-did",
        question="In `did(bot, wait)` dalen de scores van een chatbotgroep gemiddeld met 5 punten, en zo geeft `change(bot)` de waarde `-5`; de scores van een groep op de wachtlijst dalen met 2, en zo geeft `change(wait)` de waarde `-2`. Wat geeft `did`?",
        options={
            "flip": "`3`",
            "right": "`-3`: de chatbotgroep daalt 3 punten meer",
            "sum": "`-7`",
            "alone": "`-5`, want de groep op de wachtlijst kreeg geen chatbot, en zo zegt de daling van deze groep niets over wat de chatbot doet",
        },
        correct="right",
        why={
            "right": "Goed: `did` geeft `change(bot) - change(wait)`, en `-5 - (-2)` is `-3`. Waarom is de daling van 5 punten alleen niet wat de chatbot toevoegt?",
            "flip": "`3` trekt in de andere volgorde af. Welke verandering komt eerst in `did`? Zie [Chatbots in de geestelijke gezondheidszorg](/course/open/soc-mental-health-apps?lang=nl).",
            "sum": "`-7` telt de twee dalingen op. Telt de daling van de groep op de wachtlijst mee voor de chatbot, of moet je deze daling ervan aftrekken? Zie [Chatbots in de geestelijke gezondheidszorg](/course/open/soc-mental-health-apps?lang=nl).",
            "alone": "De groep op de wachtlijst daalde ook, zonder chatbot. Hoeveel van de 5 punten blijft er over als je dat eraf haalt? Zie [Chatbots in de geestelijke gezondheidszorg](/course/open/soc-mental-health-apps?lang=nl).",
        },
    )
    quick_did
    return (quick_did,)


@app.cell(hide_code=True)
def quick_check_recall():
    quick_recall = L.choice(
        "quick-recall",
        question="Een spamfilter markeert 5 mails als spam, en 4 daarvan zijn echt spam. Nog 4 spammails glippen zonder markering door. Wat is de recall van het filter?",
        options={
            "precision": "`0.8`: 4 van de 5 gemarkeerde mails",
            "count": "`4`",
            "right": "`0.5`: het filter vindt 4 van de 8 spammails",
            "marked": "`0.625`, want het filter markeert 5 mails en er zijn 8 spammails, en zo vangt het filter 5 van de 8",
        },
        correct="right",
        why={
            "right": "Goed: van de 8 spammails vindt het filter er 4. Stel: het filter heeft een hogere kans nodig voor een markering. Welke van de twee fouten groeit dan?",
            "precision": "`0.8` is de precision: van wat het filter markeert, het deel spam. Hoeveel van alle spammails vindt het filter? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
            "count": "`4` is het aantal gevonden spammails, geen deel. Van hoeveel spammails? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
            "marked": "Een van de 5 gemarkeerde mails is geen spam, en zo vindt het filter geen 5 spammails. Hoeveel van de 8 vindt het filter? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
        },
    )
    quick_recall
    return (quick_recall,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Chatbots in de geestelijke gezondheidszorg](/course/open/soc-mental-health-apps?lang=nl) zag je dat een chatbot sommige mensen kan helpen, en dat een chatbot voor iedereen een crisis kan missen. In [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl) zag je dat een classifier twee soorten fouten maakt, en dat je met de decision threshold de ene fout tegen de andere ruilt. Deze les brengt de twee samen, in de bescherming van minderjarigen. Na de zelfdoding van tieners klaagden families makers van chatbots aan, met de claim dat de chatbots een rol speelden. De rechtszaken zetten bedrijven en wetgevers in beweging: Californië maakte regels voor AI companions, en platforms gingen na hoe oud de gebruikers zijn. De meeste van deze controles schatten, en een schatting zit er naar twee kanten naast: sommige minderjarigen komen erdoor, en sommige volwassenen worden geweigerd. Daarna meet je het zelf: hoeveel verzonnen minderjarigen een schatter met een fout van een paar jaar doorlaat, hoeveel volwassenen de schatter weigert, en welke grens genoeg minderjarigen buiten houdt.

    **Een voorbeeld uit het dagelijks leven.** Een 16-jarige wil een chatbot-app proberen. De app vraagt om een selfie, schat een leeftijd van 19, en laat de tiener toe. Een 23-jarige probeert dezelfde app en krijgt een schatting van 17: deze persoon moet een identiteitsbewijs uploaden. Welke fout weegt zwaarder, en wie beslist waar de grens ligt?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_challenge = L.guess(
        "challenge",
        question="In mei 2024 testte NIST, het Amerikaanse instituut voor standaarden, leeftijdsschatting op basis van gezichten met zes algoritmes op ongeveer 11 miljoen foto's. Stel: een dienst laat iedereen toe met een schatting van 25 of ouder. Welk deel van de jongeren van 14 tot 17 in één verzameling foto's kwam erdoor? Antwoord voordat je verder leest.",
        options={
            "none": "Helemaal niemand",
            "right": "Van minder dan 1% tot ongeveer 25%, afhankelijk van het algoritme",
            "few": "Ongeveer 1%, bij elk algoritme",
            "half": "Ongeveer de helft, bij elk algoritme: een gezicht laat weinig van een leeftijd zien, en zo heeft een algoritme net zo vaak gelijk als een munt",
        },
        reveal="**Van minder dan 1% tot ongeveer 25%.** Uit het rapport NIST IR 8525 van mei 2024: bij een grens van 25 liep het deel doorgelaten 14- tot 17-jarigen, voor mannelijke gezichten op foto's van aanvragen, uiteen van 0,006 bij één algoritme tot 0,248 bij een ander. Hieronder zie je waarom elke grens de ene fout tegen de andere ruilt, en waarom wetgevers toch om leeftijdscontroles vragen.",
    )
    guess_challenge
    return (guess_challenge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Leeftijdscontrole.** Een **leeftijdscontrole** (in het Engels age assurance) is elke manier voor een dienst om na te gaan of te schatten hoe oud een gebruiker is: vragen naar een geboortedatum, waarbij iedereen een ander jaar kan invullen, een identiteitsbewijs, een bankrekening of een creditcard controleren, of een model de leeftijd laten schatten op basis van een foto van een gezicht of van het gebruik van de dienst. In het Verenigd Koninkrijk moeten diensten met mogelijk schadelijke inhoud voor kinderen onder de Online Safety Act vanaf 25 juli 2025 maatregelen nemen tegen de risico's voor kinderen op het platform. Ofcom, de toezichthouder daar, noemt manieren met een mogelijk hoge effectiviteit, zoals het vergelijken met de foto op een identiteitsbewijs, open banking, een controle via het mobiele netwerk en leeftijdsschatting op basis van het gezicht, en niet het zelf opgeven van de leeftijd; een manier moet technisch juist, robuust, betrouwbaar en rechtvaardig zijn. Hoe goed is een schatting op basis van een gezicht? In mei 2024 publiceerde het Amerikaanse instituut voor standaarden NIST tests van zes algoritmes op ongeveer 11 miljoen foto's. Voor mensen van 18 tot 24 zat het beste algoritme er gemiddeld 2,3 tot 3,4 jaar naast, afhankelijk van het soort foto, en bij vrouwen waren de fouten meestal groter. Een dienst kan een controleleeftijd instellen: iedereen met een schatting op of boven deze leeftijd komt erdoor, en de anderen moeten een identiteitsbewijs laten zien. Volgens NIST laten de tabellen de verwachte afweging zien tussen het beschermen van jonge mensen en het lastigvallen van oudere mensen. In de woorden van [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl): noem een volwassene de positieve klasse, en een minderjarige erdoor is dan een false positive, een geweigerde volwassene een false negative, en de leeftijdsgrens de decision threshold.

        **De rechtszaken.** In Florida loopt een rechtszaak na de zelfdoding van een 14-jarige, tegen het bedrijf achter Character.AI, de ontwikkelaars en Google. In mei 2025 liet een federale rechter in Orlando de zaak doorgaan, en was de rechter in dit stadium niet bereid om te oordelen dat wat de chatbots schreven juridisch telt als meningsuiting. Character.AI wees op de eigen vangrails voor kinderen en hulpmiddelen tegen zelfdoding. In januari 2026 kwamen Google en Character.AI in principe tot een schikking in meerdere rechtszaken van families, onder andere uit Colorado, Texas en New York. De claims gingen onder meer over nalatigheid, dood door schuld, misleidende handelspraktijken en productaansprakelijkheid, en volgens de stukken erkent geen van beide bedrijven aansprakelijkheid. Na de zelfdoding van een 16-jarige klaagden de ouders in augustus 2025 OpenAI en topman Sam Altman aan bij een rechtbank in Californië. De rechtszaak vraagt onder meer dat OpenAI de leeftijd van alle gebruikers van ChatGPT controleert. Volgens OpenAI heeft ChatGPT beveiligingen, zoals het doorverwijzen naar hulplijnen en naar hulp in het echte leven, en kunnen zulke beveiligingen in lange gesprekken soms minder betrouwbaar worden. Een rechtszaak bevat claims; een rechter beslist of de claims kloppen.

        **Bedrijven en wetten reageren.** Op 16 september 2025 kondigde OpenAI aan de leeftijd van gebruikers te gaan schatten op basis van het gebruik van ChatGPT, en bij twijfel uit te gaan van de versie voor gebruikers onder 18. In sommige landen kan OpenAI om een identiteitsbewijs vragen, volgens het bedrijf een inbreuk op de privacy van volwassenen. Ouders kunnen het eigen account koppelen aan het account van een tiener van 13 of ouder, en een melding krijgen als het systeem merkt dat de tiener in acute nood is. Op 29 oktober 2025 meldde Character.AI dat gebruikers onder 18 uiterlijk op 25 november geen vrije chats met de personages meer konden voeren, eerst met een grens van twee uur per dag, en dat er een eigen leeftijdscontrole kwam. Rond deze tijd onderzocht de Amerikaanse Federal Trade Commission zeven bedrijven met chatbots. In Californië ondertekende gouverneur Gavin Newsom op 13 oktober 2025 de wet SB 243, na stemmingen van 33 tegen 3 in de Senaat en 59 tegen 1 in de Assemblee; de wet geldt sinds 1 januari 2026. Een AI companion moet melden dat het om AI gaat en niet om een mens, als iemand anders zou kunnen denken. Bekende minderjarige gebruikers krijgen deze melding minstens elke drie uur, met een herinnering om een pauze te nemen. En de aanbieder heeft een protocol nodig dat de gebruiker doorverwijst naar crisisdiensten, zoals een hulplijn voor zelfdoding of een crisislijn via sms. Vanaf juli 2027 rapporteren aanbieders elk jaar aan het Office of Suicide Prevention van de staat, en iemand met schade kan een schadevergoeding van minstens 1.000 dollar per overtreding eisen.

        **Wat het betekent.** Een leeftijdscontrole met een schatting maakt twee soorten fouten, en de grens bepaalt hoe zwaar elke fout weegt: een hogere grens laat minder minderjarigen door en weigert meer volwassenen, en zulke volwassenen hebben dan een andere weg naar binnen nodig, zoals een identiteitsbewijs, ten koste van de privacy. Een controle bewaakt alleen de eigen deur, en zo heeft een chatbot voor tieners ook de veiligheid uit [Chatbots in de geestelijke gezondheidszorg](/course/open/soc-mental-health-apps?lang=nl) nodig: een crisis opmerken, en de persoon doorverwijzen naar mensen. Over de claims in de rechtszaken hebben rechters nog niet beslist, en een schikking erkent geen aansprakelijkheid. Gaat het zelf niet goed met je, praat dan met een vertrouwd persoon of met je huisarts. In een crisis kun je dag en nacht een hulplijn bellen: 113 Zelfmoordpreventie via 113 of gratis via 0800-0113 in Nederland, de Zelfmoordlijn via 1813 in België, en de 988 Suicide and Crisis Lifeline via 988 in de Verenigde Staten.

        **Van onderzoek naar code.** `through(people, limit)` geeft het deel van de minderjarigen in `people` dat een leeftijdscontrole met de grens `limit` doorlaat: de false positives onder de minderjarigen. `refused(people, limit)` geeft het deel van de volwassenen dat de controle weigert: de false negatives onder de volwassenen. `lowest_limit(people, limits, most)` geeft de laagste grens waarbij hoogstens een deel `most` van de minderjarigen erdoor komt, zoals een dienst een controleleeftijd kiest.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de vier uitkomsten van een leeftijdscontrole: een tegengehouden minderjarige en een doorgelaten volwassene zijn goed, en een minderjarige erdoor en een geweigerde volwassene zijn de twee fouten. Daaronder een tijdlijn van de beslissing van de rechter in Florida in mei 2025 tot de wet van Californië, van kracht sinds januari 2026.

        **De gegevens in code.** `C.PEOPLE` bevat twintig verzonnen mensen als paren van een echte leeftijd en de leeftijd volgens een schatter op basis van een foto, zoals `[17, 22.5]`: een 17-jarige met een geschatte leeftijd van 22,5. Tien van de twintig zijn jonger dan 18. De schattingen zitten er gemiddeld 2,3 jaar naast, dicht bij het beste algoritme van NIST voor jongvolwassenen, en toch zit één schatting er 5,5 jaar naast. `C.LIMITS` bevat de grenzen van 18 tot 25. `C.through`, `C.refused` en `C.lowest_limit` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **leeftijdscontrole** | LAYF-tayts-kon-traw-luh | elke manier voor een dienst om na te gaan of te schatten hoe oud een gebruiker is: een geboortedatum, een identiteitsbewijs, een bankrekening of een creditcard, of een model met een schatting van de leeftijd op basis van een gezicht of van het gebruik van de dienst | `C.through` |
        """),
        L.watch_out("Een leeftijdscontrole met een schatting maakt twee soorten fouten: een hogere grens laat minder minderjarigen door en weigert meer volwassenen, en zo haalt geen enkele grens beide fouten weg."),
        L.watch_out("Verdeel mensen over minderjarigen en volwassenen op de echte leeftijd, nooit op de schatting: de schatting bepaalt alleen wie erdoor komt."),
        L.watch_out("Een rechtszaak bevat claims, geen feiten volgens een rechter, en een schikking erkent geen aansprakelijkheid."),
        L.watch_out("De mensen en schattingen in deze les zijn verzonnen; NIST testte miljoenen echte foto's."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo kies je een leeftijdsgrens voor een schatter:

        1. Verzamel mensen met een bekende echte leeftijd, met voor elke persoon de leeftijd volgens de schatter.
        2. Verdeel de mensen over minderjarigen en volwassenen op de echte leeftijd, nooit op de schatting.
        3. Reken voor elke grens het deel van de minderjarigen uit met een schatting op of boven de grens: deze minderjarigen komen erdoor.
        4. Reken voor elke grens het deel van de volwassenen uit met een schatting onder de grens: deze volwassenen worden geweigerd.
        5. Kies de laagste grens waarbij het deel minderjarigen erdoor klein genoeg is.
        6. Geef de geweigerde volwassenen een andere weg naar binnen, zoals een identiteitsbewijs, en vergelijk de uitkomsten voor verschillende groepen, zoals vrouwen en mannen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoeveel minderjarigen komen erdoor en hoeveel volwassenen worden geweigerd bij een grens van 18, en welke grens laat hoogstens één minderjarige op de tien door? De cel toont `C.through` en `C.refused` van `C.PEOPLE` bij 18, en `C.lowest_limit` van `C.PEOPLE` en `C.LIMITS` met een deel van `0.1`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.through(C.PEOPLE, 18))
    print(C.refused(C.PEOPLE, 18))
    print(C.lowest_limit(C.PEOPLE, C.LIMITS, 0.1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.4`: bij een grens van 18 komen 4 van de 10 minderjarigen erdoor, met een schatting van 18 of ouder. `0.2`: bij dezelfde grens worden 2 van de 10 volwassenen geweigerd, met een schatting onder de 18. `20`: de laagste grens in `C.LIMITS` waarbij hoogstens 1 minderjarige op de 10 erdoor komt; daar worden 4 van de 10 volwassenen geweigerd. In oefening 1 schrijf je `through`, in oefening 2 `refused`, en in oefening 3 `lowest_limit`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_through():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke minderjarigen komen erdoor?

        `through(people, limit)` geeft het deel van de minderjarigen in `people` dat een leeftijdscontrole met de grens `limit` doorlaat. `people` is een lijst paren, zoals `C.PEOPLE`, en elk paar bevat de echte leeftijd van een persoon en de leeftijd volgens de schatter. `minors = [...]` moet de schatting bevatten van elke persoon met een echte leeftijd onder de 18. In een comprehension geeft `for age, guess in people` de twee waarden van elk paar een naam. `passed` houdt de schattingen op of boven de grens over, en `len(passed) / len(minors)` geeft het deel daarvan. Vervang de `...` door een comprehension met de schattingen van de minderjarigen.

        De check roept `through(C.PEOPLE, 18)` aan, en dat moet `0.4` geven. Daarna `through([[16, 19.0], [17, 15.5], [25, 17.0]], 18)`, dat `0.5` moet geven. Daarna volgen meer gevallen, onder andere met andere grenzen, een 18-jarige en een kind van 12, zoals `through([[12, 18.5], [15, 16.0], [30, 31.0]], 18)`.
        """),
        L.task("Laat `minors` de schatting bevatten van elke persoon in `people` met een echte leeftijd onder de 18."),
    ])
    return


@app.cell(hide_code=True)
def exercise_through():
    box_through = L.code_box("through", lines=5)
    box_through
    return (box_through,)


@app.cell(hide_code=True)
def check_through(box_through):
    result_through = L.check("through", box_through.value)
    result_through
    return (result_through,)


@app.cell(hide_code=True)
def hints_through():
    L.hints(
        "through",
        [
            "`minors` moet één schatting per minderjarige bevatten. Ga `people` langs met `for age, guess in people`, zodat `age` de echte leeftijd is en `guess` de schatting. Welke van de twee bepaalt wie minderjarig is, en welke van de twee hou je over?",
            "Reken het na: in `through([[16, 19.0], [17, 15.5], [25, 17.0]], 18)` zijn de minderjarigen de eerste twee mensen, met de schattingen 19,0 en 15,5; alleen 19,0 ligt op of boven 18, en zo moet het `0.5` geven. De persoon van 25 is niet minderjarig, wat de schatting ook is. Een verborgen geval is `through([[12, 18.5], [15, 16.0], [30, 31.0]], 18)`: het kind van 12 lijkt 18,5 en komt erdoor, en de 15-jarige niet, en zo moet het `0.5` geven.",
            "`    minors = [guess for age, guess in people if ___]`",
        ],
        why="`guess for age, guess in people if age < 18` houdt de schatting over van elke persoon met een echte leeftijd onder de 18: de echte leeftijd bepaalt wie minderjarig is, en de schatting bepaalt wie erdoor komt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_refused():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke volwassenen worden geweigerd?

        `refused(people, limit)` geeft het deel van de volwassenen in `people` dat een leeftijdscontrole met de grens `limit` weigert. `people` is een lijst paren zoals in oefening 1, bijvoorbeeld `C.PEOPLE`. `adults = [guess for age, guess in people if age >= 18]` houdt de schattingen over van de mensen van 18 of ouder. `wrong = [...]` moet de schattingen in `adults` onder `limit` overhouden, en `len(wrong) / len(adults)` geeft het deel daarvan. Vervang de `...` door een comprehension met deze schattingen.

        De check roept `refused(C.PEOPLE, 20)` aan, en dat moet `0.4` geven. Daarna `refused([[30, 26.0], [19, 21.0], [15, 17.0]], 25)`, dat `0.5` moet geven. Daarna volgen meer gevallen, onder andere met andere grenzen, een schatting precies op de grens en een veel te jong geschatte volwassene, zoals `refused([[18, 18.0], [40, 39.5]], 18)`.
        """),
        L.task("Laat `wrong` de schattingen in `adults` onder `limit` overhouden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_refused():
    box_refused = L.code_box("refused", lines=5)
    box_refused
    return (box_refused,)


@app.cell(hide_code=True)
def check_refused(box_refused):
    result_refused = L.check("refused", box_refused.value)
    result_refused
    return (result_refused,)


@app.cell(hide_code=True)
def hints_refused():
    L.hints(
        "refused",
        [
            "`wrong` moet de schattingen in `adults` met een weigering bevatten. Ga `adults` langs met `guess`, zoals `minors` in oefening 1 `people` langsging. Welke vergelijking van `guess` met `limit` betekent dat de controle weigert?",
            "Reken het na: in `refused([[30, 26.0], [19, 21.0], [15, 17.0]], 25)` zijn de volwassenen de eerste twee mensen, met de schattingen 26,0 en 21,0; alleen 21,0 ligt onder 25, en zo moet het `0.5` geven. Een verborgen geval is `refused([[18, 18.0], [40, 39.5]], 18)`: de 18-jarige krijgt een schatting van precies 18,0, en dat ligt niet onder de grens; de controle laat deze persoon door, en zo moet het `0` geven.",
            "`    wrong = [guess for guess in adults if ___]`",
        ],
        why="`guess for guess in adults if guess < limit` houdt de schatting over van elke volwassene onder de grens: de controle weigert deze volwassenen, en een schatting precies op de grens komt erdoor.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_lowest_limit():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De laagste grens

        `lowest_limit(people, limits, most)` geeft de laagste grens in `limits` waarbij hoogstens een deel `most` van de minderjarigen erdoor komt. `for limit in sorted(limits)` gaat de grenzen langs van klein naar groot, en de functie geeft de eerste grens terug met een geslaagde test na `if`; slaagt geen enkele grens, dan geeft de functie `None`. De box kent de `through` en de `refused` van de course, en zo geeft `through(people, limit)` het deel minderjarigen erdoor bij `limit`. Vervang de `...` na `if` door een test of dit deel hoogstens `most` is.

        De check roept `lowest_limit(C.PEOPLE, C.LIMITS, 0.2)` aan, en dat moet `20` geven. Daarna `lowest_limit(C.PEOPLE, [25, 19, 22], 0.05)`, dat `25` moet geven. Daarna volgen meer gevallen, onder andere met een deel dat geen enkele grens haalt, grenzen in een andere volgorde en een deel dat precies gehaald wordt, zoals `lowest_limit(C.PEOPLE, C.LIMITS, 0.1)`.
        """),
        L.task("Laat de test na `if` zeggen of het deel minderjarigen erdoor bij `limit` hoogstens `most` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_lowest_limit():
    box_lowest_limit = L.code_box("lowest_limit", lines=6)
    box_lowest_limit
    return (box_lowest_limit,)


@app.cell(hide_code=True)
def check_lowest_limit(box_lowest_limit):
    result_lowest_limit = L.check("lowest_limit", box_lowest_limit.value)
    result_lowest_limit
    return (result_lowest_limit,)


@app.cell(hide_code=True)
def hints_lowest_limit():
    L.hints(
        "lowest_limit",
        [
            "De test moet zeggen of er bij `limit` weinig genoeg minderjarigen erdoor komen. Roep `through` aan met `people` en `limit` voor dit deel. Welke vergelijking met `most` zegt dat het deel hoogstens `most` is?",
            "Reken het na: met `C.PEOPLE` geeft `through` `0.4` bij 18, `0.3` bij 19 en `0.1` bij 20. In `lowest_limit(C.PEOPLE, C.LIMITS, 0.2)` laten 18 en 19 te veel minderjarigen door, en 20 is de eerste grens op of onder `0.2`, en zo moet het `20` geven. Een verborgen geval is `lowest_limit(C.PEOPLE, C.LIMITS, 0.1)`: bij 20 is het deel precies `0.1`, en dat is hoogstens `0.1`, en zo moet het ook `20` geven.",
            "`        if ___ <= most:`",
        ],
        why="`through(people, limit) <= most` klopt bij de eerste grens, van klein naar groot, waarbij het deel minderjarigen erdoor hoogstens `most` is; met `<=` telt een deel van precies `most` ook mee.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. De grens omhoog?

    Een chatbot-app controleert de leeftijd van nieuwe gebruikers met een schatter en een grens van 18. Een nieuwsbericht meldt dat 4 op de 10 minderjarigen erdoor komen, en vraagt de app om de grens naar 25 te verhogen, met dezelfde schatter.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat gebeurt er als de app de grens verhoogt van 18 naar 25?",
        options={
            "both": "Minder minderjarigen komen erdoor, en minder volwassenen worden geweigerd",
            "right": "Minder minderjarigen komen erdoor, en meer volwassenen worden geweigerd en hebben een andere manier nodig om de leeftijd aan te tonen",
            "same": "Er verandert niets, want de schatter blijft dezelfde",
            "perfect": "Geen enkele minderjarige komt er nog door en geen enkele volwassene wordt nog geweigerd, want een schatter met een fout van slechts een paar jaar schat een minderjarige nooit op 25 en een volwassene nooit eronder",
        },
        correct="right",
        why={
            "right": "Goed: in de gegevens van deze les daalt het deel minderjarigen erdoor van 0,4 naar 0, en stijgt het deel geweigerde volwassenen van 0,2 naar 0,7. Wat zou de app de geweigerde volwassenen kunnen bieden?",
            "both": "Een hogere grens maakt het voor iedereen moeilijker om binnen te komen. Wat gebeurt er met een volwassene van 24 met een schatting van 22?",
            "same": "De schatter blijft dezelfde, alleen bepaalt de grens wie erdoor komt. Wat gebeurt er met een minderjarige met een schatting van 19?",
            "perfect": "In de gegevens van deze les komt bij 25 geen enkele minderjarige erdoor, en toch worden 7 van de 10 volwassenen geweigerd. Wat kost zo'n hoge grens de volwassenen?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Chatbots in de geestelijke gezondheidszorg](/course/open/soc-mental-health-apps?lang=nl) zag je dat een chatbot een crisis kan missen, en dat een chatbot mensen naar hulp hoort door te verwijzen. In [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl) zag je dat een classifier twee soorten fouten maakt, met een threshold als ruil tussen de twee. Hier komen de twee samen in de bescherming van minderjarigen: rechtszaken namens tieners, regels voor AI companions, en leeftijdscontroles met een schatting. Je `through` liet bij een grens van 18 een deel van 0,40 van de minderjarigen erdoor zien, en vanaf 23 een deel van 0,00. Je `refused` liet bij 18 een deel van 0,20 geweigerde volwassenen zien, en bij 25 een deel van 0,70. En je `lowest_limit` liet zien: voor hoogstens 0,10 van de minderjarigen erdoor is een grens van 20 nodig, en daar wordt 0,40 van de volwassenen geweigerd. Hierna volgt op de route van dit domein *Wie valt erbuiten? Toegankelijkheid en de digitale kloof*: wie de boot mist als AI goed werkt voor sommige mensen en sommige talen, en slecht voor andere.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_lowest_limit, result_refused, result_through):
    L.wrap_up(result_through, result_refused, result_lowest_limit, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
