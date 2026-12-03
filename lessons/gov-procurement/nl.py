# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-procurement. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-procurement", "nl")
    C = L.checks   # complete, late en alarm, de leveranciers, incidenten en weken van de les, en de afbeeldingen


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
def quick_check_inventory():
    quick_inventory = L.choice(
        "quick-inventory",
        question="Wat moet volgens memorandum M-25-21 elk federaal agentschap in de VS minstens één keer per jaar doen met de AI-toepassingen in gebruik?",
        options={
            "approve": "Elke toepassing opnieuw laten goedkeuren door de Chief AI Officer",
            "right": "Een inventaris maken, en een openbare versie op de eigen website zetten",
            "stop": "De toepassingen zonder gebruikers stoppen",
            "bought": "Niets voor de gekochte systemen: een inventaris noemt alleen de AI uit eigen bouw, want de leveranciers houden zelf een lijst bij",
        },
        correct="right",
        why={
            "right": "Goed: elk agentschap moet minstens jaarlijks een inventaris van de AI-toepassingen maken, en een gekocht AI-systeem van een leverancier hoort er ook bij. Wie controleert wat zo'n leverancier aanlevert?",
            "approve": "De Chief AI Officer leidt AI in het agentschap; de jaarlijkse taak is wel een lijst. Wat maakt elk agentschap van de AI-toepassingen? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "stop": "Het memo vraagt eerst om te weten wat er in gebruik is. Wat maakt elk agentschap van de AI-toepassingen? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "bought": "Een gekocht systeem is ook in gebruik, en een systeem buiten de lijst krijgt geen eigenaar en geen controles. Wat maakt elk agentschap van de AI-toepassingen? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_inventory
    return (quick_inventory,)


@app.cell(hide_code=True)
def quick_check_users():
    quick_users = L.choice(
        "quick-users",
        question="`users(usage, tool)` gaf de teams met één bepaalde tool. Wat geeft `users([(\"HR\", \"ChatPal\"), (\"IT\", \"CodeMate\"), (\"sales\", \"ChatPal\")], \"ChatPal\")`?",
        options={
            "hr": "`{\"HR\"}`",
            "right": "`{\"HR\", \"sales\"}`, de twee teams met ChatPal",
            "it": "`{\"IT\"}`",
            "all": "`{\"HR\", \"IT\", \"sales\"}`, want de set groeit met elk team in de lijst, los van de tool van het team",
        },
        correct="right",
        why={
            "right": "Goed: HR en sales gebruiken ChatPal, en IT gebruikt CodeMate. Komt ChatPal van een leverancier, wie in deze teams merkt het dan als de antwoorden slechter worden?",
            "hr": "HR is het eerste team met ChatPal, alleen loopt de `for` verder. Welke teams gebruiken ChatPal? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "it": "IT gebruikt CodeMate, een andere tool. Welke teams gebruiken ChatPal? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "all": "De set groeit alleen als de tool van een paar de gevraagde tool is. Welke teams gebruiken ChatPal? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_users
    return (quick_users,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De meeste organisaties bouwen AI niet zelf: een organisatie koopt AI, als dienst, als model of verwerkt in een product. In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) kwam de AI van een organisatie in een inventaris, met eigenaren en lijnen. Een systeem van een leverancier heeft hetzelfde nodig, en meer: de koper kan niet in het systeem kijken, en blijft toch verantwoordelijk voor het gebruik. Deze les gaat over AI inkopen met zorg: wat je een leverancier vraagt voor de aankoop, wat er in het contract komt, en hoe je blijft opletten zodra het systeem draait. Je vindt de leveranciers met elk gevraagd document, de incidenten met een te late melding van de leverancier, en de week waarin de antwoorden van een gekochte chatbot om ingrijpen vragen.

    **Een voorbeeld uit het dagelijks leven.** Huur je een aannemer in, dan bekijk je eerst eerder werk, leg je in de afspraak vast wat er gebeurt als er iets kapotgaat, en controleer je het werk onderweg, en niet pas op de laatste dag. Lekt het dak, dan worden je gasten niet nat in het huis van de aannemer, maar in jouw huis.
    """)
    return


@app.cell(hide_code=True)
def predict_deployer():
    guess_deployer = L.guess(
        "deployer",
        question="Een ziekenhuis koopt een AI-systeem met een hoog risico van een leverancier. Wie moet volgens artikel 26 van de AI Act zorgen voor gebruik volgens de gebruiksaanwijzing? Antwoord voordat je verder leest.",
        options={
            "right": "Het ziekenhuis, als gebruiksverantwoordelijke",
            "provider": "De leverancier, als aanbieder",
            "authority": "De nationale markttoezichthouder",
            "nobody": "Niemand in het bijzonder: een gebruiksaanwijzing is advies van de leverancier, en een koper mag de aanwijzingen volgen of niet, zolang de koper betaalt",
        },
        reveal="**Het ziekenhuis, als gebruiksverantwoordelijke.** Volgens artikel 26 nemen gebruiksverantwoordelijken van AI-systemen met een hoog risico passende technische en organisatorische maatregelen, zodat het gebruik van zulke systemen past bij de gebruiksaanwijzing. Daarnaast geeft een gebruiksverantwoordelijke het menselijk toezicht aan mensen met de nodige bekwaamheid, opleiding en bevoegdheid. Verder hoort een gebruiksverantwoordelijke het systeem in de gaten te houden, de aanbieder in te lichten als er iets misgaat, het gebruik te stoppen bij een risico, en de logs minstens zes maanden te bewaren. Voor de systemen met een hoog risico uit bijlage III gelden deze plichten vanaf 2 december 2027. Met de aankoop van een systeem gaat de verantwoordelijkheid voor het gebruik niet over naar de leverancier. In Oefening 3 blijft een verzonnen stad letten op een gekochte chatbot.",
    )
    guess_deployer
    return (guess_deployer,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Derdenrisico.** Een risico door software, data of een dienst van iemand buiten de organisatie heet een derdenrisico, in het Engels third-party risk. Het AI Risk Management Framework van het Amerikaanse standaardeninstituut NIST (2023) geeft dit risico een eigen plek. Volgens GOVERN 6 heeft een organisatie beleid en procedures voor de risico's en voordelen van software en data van derden, en volgens onderdeel 2 van GOVERN 6 zijn er noodprocessen voor storingen of incidenten in data of AI-systemen van derden: een plan voor de dag dat een gekocht systeem faalt. Een koper ziet minder van een gekocht systeem dan van een eigen systeem, en een gekocht systeem kan zonder aankondiging veranderen. Over gekochte AI bij federale agentschappen in de VS noemde de Amerikaanse rekenkamer GAO de zorg dat leveranciers modellen trainen op gebrekkige data, en dat de prestaties van een model na verloop van tijd achteruitgaan.

        **AI-inkoop.** AI kopen, van de keuze wat je koopt en bij wie tot de voorwaarden van de overeenkomst, heet AI-inkoop, in het Engels AI procurement. In memorandum M-25-22 van april 2025 vraagt het Amerikaanse Office of Management and Budget federale agentschappen om AI met zorg te kopen, zoals GAO het samenvat (13 april 2026). Voor de gunning horen leveranciers kennisoverdracht te bieden, data en modellen mee te geven naar een andere partij, duidelijke licentievoorwaarden te geven en open te zijn over de prijs. Agentschappen krijgen ook het advies om voorgestelde AI-oplossingen te testen voor de gunning, om te begrijpen wat de oplossingen wel en niet kunnen. Documenten vertellen wat een leverancier belooft; een test op je eigen gevallen laat zien wat het systeem voor jou doet.

        **Het contract.** Bij de gunning horen agentschappen voorwaarden in het contract op te nemen over het gebruik van overheidsdata, intellectueel eigendom, privacy en leveranciersafhankelijkheid. Leveranciersafhankelijkheid, in het Engels vendor lock-in, betekent: overstappen naar een andere leverancier kost zoveel, dat de koper vastzit. Volgens de course regelt een contract voor AI ook hoe snel de leverancier een incident meldt, en geeft het de koper het recht om te controleren, een auditrecht. In Europa publiceerde een gemeenschap van publieke inkopers van de EU op 5 maart 2025 bijgewerkte modelcontractbepalingen voor AI, de MCC-AI: een volledige versie voor AI met een hoog risico, afgestemd op de AI Act, en een lichte versie voor andere AI. Volgens IAPP volgen de bepalingen grotendeels de eisen van de AI Act voor AI-systemen met een hoog risico. Het blijft een model, geen wet: bedrijven en overheden zijn niet wettelijk verplicht om de MCC-AI te gebruiken.

        **Na de livegang.** Na de gunning horen agentschappen effectief toezicht te houden op het systeem, in lijn met de voorwaarden van het contract. Een contract helpt alleen met controle: blijven de antwoorden goed genoeg, komen incidenten op tijd binnen, en wat gebeurt er als het misgaat? Een koper kan veel werk overlaten aan een leverancier, maar niet de verantwoordelijkheid voor wat het systeem doet met de mensen voor wie het werkt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De drie stappen naast elkaar. Voor de aankoop vraagt de koper elke leverancier om dezelfde documenten: volgens de course minstens documentatie, een testrapport, de databronnen en een beveiligingsaudit. In het contract legt de koper vast hoe incidenten gemeld worden, het recht om te controleren, wat er met de eigen data gebeurt, en hoe de koper kan overstappen. Na de livegang neemt de koper steekproeven van de antwoorden, toetst de koper het aandeel aan de grens uit het contract, en grijpt de koper in als het aandeel eronder blijft. Onder alle drie loopt dezelfde lijn: de koper blijft verantwoordelijk voor het gebruik van het systeem.

        **De data in code.** Een verzonnen stad koopt een chatbot voor vragen van inwoners. `C.ASKED` is de set met de vier documenten van het verzoek van de stad aan elke leverancier: `"documentation"`, `"test report"`, `"data sources"` en `"security audit"`. `C.OFFERS` is een dict met voor elk van de vijf leveranciers met een bod de set met ingeleverde documenten. `C.LIMITS` is een dict met het aantal uren voor de melding van een incident volgens het contract: `24` bij `"serious"` en `72` bij `"minor"`. `C.INCIDENTS` is een lijst met de incidenten van de eerste maanden, elk een tuple met een naam, een ernst en het aantal uren tot de melding van de leverancier, zoals `("I-1", "minor", 30)`. `C.WEEKLY` is een lijst met acht weken na de livegang, elk een tuple met de week en het aandeel goede antwoorden in een steekproef, in procenten, zoals `(1, 91)`; `C.FLOOR` is `87`, de ondergrens uit het contract. Alles is verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-inkoop** | AA-ie-IN-koop | AI kopen: kiezen wat, bij wie en op welke voorwaarden, en blijven opletten na de aankoop | `C.OFFERS` |
        | **derdenrisico** | DER-dun-rie-sie-koo | een risico door software, data of een dienst van iemand buiten de organisatie | `C.INCIDENTS` |
        | `a and b` | | `True` als `a` en `b` allebei `True` zijn | `True and False` geeft `False` |
        """),
        L.watch_out("Deze les is geen juridisch advies. Artikel 26 van de AI Act geldt voor gebruiksverantwoordelijken van AI-systemen met een hoog risico, M-25-22 voor federale agentschappen in de VS, en de modelbepalingen van de EU voor niemand, tenzij een contract de bepalingen overneemt; de bronnen staan hier samengevat zoals de course de bronnen op 3 december 2026 las."),
        L.watch_out("Een contract is hier een afspraak tussen een koper en een leverancier. In programmeren betekent contract iets anders: de beloften van een functie over wat de functie aanneemt en teruggeeft."),
        L.watch_out("Een volledige set documenten bewijst niet dat een systeem werkt. Documenten zeggen wat je moet testen; een test op je eigen gevallen laat zien of het systeem voor jou werkt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo koop je een AI-systeem met zorg:

    1. Zet het systeem in de AI-inventaris, met een eigenaar binnen je eigen organisatie.
    2. Vraag voor de aankoop elke leverancier om dezelfde documenten, zoals documentatie, een testrapport, de databronnen en een beveiligingsaudit, en test het systeem op eigen gevallen.
    3. Leg in het contract vast hoe snel de leverancier een incident meldt, je recht om te controleren, wat er met je data mag gebeuren, en hoe je kunt overstappen naar een andere leverancier.
    4. Neem na de livegang steekproeven van het werk van het systeem, vergelijk de uitkomst met de eisen uit het contract, en spreek vooraf af wanneer je ingrijpt.
    5. Houd een plan klaar voor de dag dat het systeem faalt, en onthoud: de verantwoordelijkheid voor het gebruik blijft bij jou.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat de gevraagde documenten van A tot Z zien, de documenten van elke leverancier, het derde incident uit elkaar gehaald in drie namen met de grens bij de ernst, en de vijfde week met de ondergrens. Voer de cel uit.
    """)
    return


@app.cell
def example_buying():
    print(sorted(C.ASKED))
    for name, documents in C.OFFERS.items():
        print(name, sorted(documents))
    name, severity, hours = C.INCIDENTS[2]
    print(name, severity, hours, C.LIMITS[severity])
    print(C.WEEKLY[4], C.FLOOR)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `sorted(C.ASKED)` zet de vier gevraagde documenten op volgorde van A tot Z. Alder levert precies deze vier in, en Cedar levert er ook een bias-audit bij; Birch mist de databronnen en de beveiligingsaudit, Elm mist de documentatie, en Maple levert alleen een demo en een prijslijst in. `name, severity, hours = C.INCIDENTS[2]` haalt het derde incident uit elkaar in drie namen: I-3, een ernstig incident, gemeld na 40 uur, terwijl `C.LIMITS[severity]` 24 uur toestaat. `C.WEEKLY[4]` is de vijfde week: 86 procent goed, onder de ondergrens van 87. In Oefening 1 vindt `complete` de leveranciers zonder ontbrekend document; in Oefening 2 vindt `late` de incidenten met een te late melding; in Oefening 3 vindt `alarm` de week waarin de stad ingrijpt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_complete():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Niets ontbreekt

        `complete(offers, required)` geeft de namen van de leveranciers in `offers` met elk document van `required`. `offers` is een dict zoals `C.OFFERS`, en `required` een set zoals `C.ASKED`. `found` begint als een lege lijst, en de `for` loopt door `offers.items()`, met de naam van elke leverancier in `name` en de set met documenten in `documents`; bij een kloppende voorwaarde na `if` voegt `found.append(name)` de naam toe. Vervang de `...` door een voorwaarde: geen enkel document van `required` ontbreekt in `documents`, en zo heeft de set met ontbrekende documenten 0 items.

        De check roept `complete(C.OFFERS, C.ASKED)` aan, en dat moet `["Alder", "Cedar"]` geven. Daarna `complete({"Fir": {"test report"}, "Hazel": {"security audit", "test report"}}, {"security audit", "test report"})`, dat `["Hazel"]` moet geven. Daarna volgen meer gevallen, onder andere met alleen de documentatie als verzoek, een leverancier met vier ongevraagde documenten en een lege dict.
        """),
        L.task("Laat de voorwaarde kloppen als er geen document van `required` ontbreekt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_complete():
    box_complete = L.code_box("complete", lines=7)
    box_complete
    return (box_complete,)


@app.cell(hide_code=True)
def check_complete(box_complete):
    result_complete = L.check("complete", box_complete.value)
    result_complete
    return (result_complete,)


@app.cell(hide_code=True)
def hints_complete():
    L.hints(
        "complete",
        [
            "`documents` bevat wat een leverancier inlevert, en `required` het verzoek van de koper. Welk teken voor sets houdt de items van `required` buiten `documents` over, en wat hoort `len` bij deze set te tellen?",
            "Controleer met de hand met `complete(C.OFFERS, C.ASKED)`: Alder levert de vier documenten in, en Cedar levert deze vier en een bias-audit in. Birch mist twee documenten, Elm mist de documentatie, en Maple mist alle vier. De check verwacht dus `[\"Alder\", \"Cedar\"]`.",
            "`        if len(required ___ documents) == 0:`",
        ],
        why="`len(required - documents) == 0` houdt een leverancier over zonder ontbrekend gevraagd document. De check laat eerst gevallen zien waarin een leverancier met evenveel documenten als gevraagd ook de goede documenten heeft, zodat een functie met `len(documents) >= len(required)` pas bij de andere gevallen fout gaat, zoals bij `complete({\"Oak\": {\"brochure\", \"demo\", \"price list\", \"video\"}}, C.ASKED)`, met vier documenten van Oak en geen enkel gevraagd document.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_late():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Te laat

        `late(incidents, limits)` geeft de namen van de incidenten in `incidents` met een melding van de leverancier na de toegestane tijd uit het contract. `incidents` is een lijst zoals `C.INCIDENTS`, en `limits` een dict zoals `C.LIMITS`. `found` begint als een lege lijst, en de `for` loopt door `incidents`, en haalt elke tuple uit elkaar in `name`, `severity` en `hours`; bij een kloppende voorwaarde voegt `found.append(name)` de naam toe. Vervang de `...` door een voorwaarde: `hours` is meer dan de grens in `limits` voor `severity`.

        De check roept `late(C.INCIDENTS, C.LIMITS)` aan, en dat moet `["I-3", "I-4"]` geven. Daarna `late([("J-1", "serious", 25), ("J-2", "minor", 25)], C.LIMITS)`, dat `["J-1"]` moet geven. Daarna volgen meer gevallen, onder andere met twee meldingen precies op de grens, andere grenzen en een lege lijst.
        """),
        L.task("Laat de voorwaarde kloppen als `hours` meer is dan de grens voor `severity`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_late():
    box_late = L.code_box("late", lines=7)
    box_late
    return (box_late,)


@app.cell(hide_code=True)
def check_late(box_late):
    result_late = L.check("late", box_late.value)
    result_late
    return (result_late,)


@app.cell(hide_code=True)
def hints_late():
    L.hints(
        "late",
        [
            "`limits[severity]` zoekt de grens op bij de ernst van dit incident, zoals 24 bij `\"serious\"`, en `hours` bevat de duur van de melding in uren. Welke vergelijking vraagt of de melding meer uren kostte dan deze grens?",
            "Controleer met de hand met `late(C.INCIDENTS, C.LIMITS)`: I-3 is ernstig en kostte 40 uur, meer dan 24; I-4 is klein en kostte 90 uur, meer dan 72. I-1 en I-6 zijn klein en kostten 30 en 70 uur; I-2 en I-5 zijn ernstig en kostten 20 en 6 uur. De check verwacht dus `[\"I-3\", \"I-4\"]`.",
            "`        if hours ___ limits[severity]:`",
        ],
        why="`hours > limits[severity]` houdt een incident over met een melding na meer uren dan de grens. De check laat eerst gevallen zien waarin geen enkele melding precies even lang duurde als de grens, zodat een functie met `>=` pas bij de andere gevallen fout gaat, zoals bij `late([(\"K-1\", \"serious\", 24), (\"K-2\", \"minor\", 72)], C.LIMITS)`, met twee meldingen net op tijd.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_alarm():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Twee weken onder de grens

        Eén week onder de grens kan pech in de steekproef zijn; het verzonnen contract laat de stad ingrijpen na twee weken op rij. `alarm(weekly, floor)` geeft de eerste week met al twee weken op rij een aandeel goede antwoorden onder `floor`, of `0` als dat nooit gebeurt. `weekly` is een lijst zoals `C.WEEKLY`, en `floor` een getal. `previous` bevat het aandeel van de vorige week, en begint op `100`; de `for` loopt door `weekly`, en haalt elke tuple uit elkaar in `week` en `accuracy`. Bij een kloppende voorwaarde geeft `return week` meteen de week; anders bewaart `previous = accuracy` het aandeel van deze week voor de volgende ronde. Na de `for` volgt `return 0`. Vervang de `...` door een voorwaarde: `previous` zit onder `floor`, en `accuracy` zit onder `floor`.

        De check roept `alarm(C.WEEKLY, 87)` aan, en dat moet `6` geven. Daarna `alarm([(1, 70), (2, 60), (3, 50)], 65)`, dat `3` moet geven. Daarna volgen meer gevallen, onder andere met een tweede week onder de grens hoger dan de eerste, een grens zonder enige week eronder en een lege lijst.
        """),
        L.task("Laat de voorwaarde kloppen als deze week en de vorige week allebei onder `floor` zitten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_alarm():
    box_alarm = L.code_box("alarm", lines=8)
    box_alarm
    return (box_alarm,)


@app.cell(hide_code=True)
def check_alarm(box_alarm):
    result_alarm = L.check("alarm", box_alarm.value)
    result_alarm
    return (result_alarm,)


@app.cell(hide_code=True)
def hints_alarm():
    L.hints(
        "alarm",
        [
            "`previous < floor` vraagt of de vorige week onder de grens zat, en `accuracy < floor` of deze week eronder zit. Welk woord verbindt de twee, zodat allebei moeten kloppen?",
            "Controleer met de hand met `alarm(C.WEEKLY, 87)`: week 1 tot en met 4 scoren 91, 90, 92 en 89, allemaal 87 of meer. Week 5 scoort 86, onder de grens, alleen zat week 4 er niet onder; week 6 scoort 84, en week 5 zat ook onder de grens. De check verwacht dus `6`.",
            "`        if previous < floor ___ accuracy < floor:`",
        ],
        why="`previous < floor and accuracy < floor` laat het alarm afgaan als deze week en de vorige week allebei onder de grens zitten. De check laat eerst gevallen zien waarin de tweede week onder de grens steeds lager is dan de eerste, zodat een functie met `accuracy < previous` pas bij de andere gevallen fout gaat, zoals bij `alarm([(1, 80), (2, 85), (3, 90)], 87)`, met week 2 onder de grens en toch hoger dan week 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_aircanada():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een passagier vroeg de chatbot op de website van Air Canada naar rouwtarieven, goedkopere tarieven voor een reis na een overlijden in de familie. Volgens de chatbot kon een aanvraag binnen 90 dagen na de uitgifte van het ticket. Een link in het antwoord van de chatbot ging naar de pagina over rouwreizen, en volgens deze pagina gold het beleid niet meer na afloop van de reis. De passagier boekte en vroeg achteraf om het goedkopere tarief, zonder succes. In de zaak Moffatt v. Air Canada, met een uitspraak op 14 februari 2024, hoorde het Civil Resolution Tribunal van British Columbia, een tribunaal voor kleine geschillen, het verweer van Air Canada: de maatschappij kon niet aansprakelijk zijn voor informatie van eigen agenten, bedienden of vertegenwoordigers, een chatbot inbegrepen.
    """)
    return


@app.cell(hide_code=True)
def choice_aircanada_cell():
    choice_aircanada = L.choice(
        "aircanada",
        question="Wat besliste het tribunaal?",
        options={
            "maker": "De maker van de chatbot moest betalen, als bouwer van het systeem",
            "right": "Air Canada moest betalen: de maatschappij is verantwoordelijk voor alle informatie op de eigen website, de antwoorden van de chatbot inbegrepen",
            "nobody": "Niemand hoefde te betalen: het antwoord van een chatbot is geen belofte",
            "link": "Air Canada moest betalen, alleen omdat de website geen link naar het goede beleid had; met zo'n link had het antwoord van de chatbot voor het tribunaal helemaal niet meegeteld",
        },
        correct="right",
        why={
            "right": "Goed: het tribunaal zag een onzorgvuldige onjuiste voorstelling van zaken, noemde het verweer opmerkelijk, en schreef dat het voor Air Canada duidelijk hoorde te zijn: de maatschappij is verantwoordelijk voor alle informatie op de eigen website. Air Canada moest 812,02 Canadese dollar betalen: 650,88 aan schadevergoeding, 36,14 aan rente en 125 aan kosten. De uitspraak zegt niet wie de chatbot bouwde; voor de passagier maakte het niet uit. Welke van je drie functies had een chatbot met slechtere antwoorden opgemerkt?",
            "maker": "De uitspraak zegt niet eens wie de chatbot bouwde. Wie staat in voor wat de website van een luchtvaartmaatschappij de passagiers vertelt?",
            "nobody": "De passagier vertrouwde op het antwoord, en het tribunaal vond dat redelijk. Wie staat in voor wat de website van een luchtvaartmaatschappij de passagiers vertelt?",
            "link": "De chatbot linkte wel naar de goede pagina, en dat hielp Air Canada niet. Wie staat in voor wat de website van een luchtvaartmaatschappij de passagiers vertelt?",
        },
    )
    choice_aircanada
    return (choice_aircanada,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) kwam de AI van een organisatie in een inventaris, met eigenaren en lijnen; hier kwam een deel van deze AI van buiten, en bleef de verantwoordelijkheid binnen. Volgens je `complete` leveren twee van de vijf leveranciers elk gevraagd document van de stad in: Alder en Cedar. Volgens je `late` kregen twee van de zes incidenten een te late melding: I-3, 16 uur over de grens, en I-4, 18 uur over de grens. Volgens je `alarm` grijpt de stad in week 6 in, na twee weken onder de ondergrens van 87. Air Canada merkte wat het kost om een chatbot op de eigen website te behandelen als iets van een ander: het tribunaal hield de maatschappij verantwoordelijk voor de antwoorden. Hierna volgt op de route van dit domein *Wie bestuurt een AI-bedrijf? Bestuur, structuur en klokkenluiders*: van de kopers van AI naar de bedrijven achter AI, en wie deze bedrijven kan stoppen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_aircanada, result_alarm, result_complete, result_late):
    L.wrap_up(result_complete, result_late, result_alarm, choice_aircanada)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
