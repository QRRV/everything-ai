# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-literacy-at-school. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-literacy-at-school", "nl")
    C = L.checks   # breaks, share en thin_ideas, de verzonnen school, syllabi en AI-week, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Toetsen, plagiaat en AI-detectors](/course/open/soc-assessment-and-detectors?lang=nl) en [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_detectors():
    quick_detectors = L.choice(
        "quick-detectors",
        question="Een school haalt elk essay door een AI-detector. De detector merkt 1 op de 100 essays van mensen onterecht aan, en weinig leerlingen plegen fraude. Wat volgt hieruit?",
        options={
            "few": "Slechts 1 op de 100 meldingen is fout",
            "right": "Veel aangemerkte leerlingen kunnen onschuldig zijn, want leerlingen zonder fraude zijn ver in de meerderheid",
            "proof": "Een melding toont aan dat de leerling fraude pleegde",
            "talk": "Er gaat niets mis, want de detector betrapt bijna elke fraudeur, en de paar onterechte meldingen zijn later altijd op te lossen met een kort gesprek met elke leerling",
        },
        correct="right",
        why={
            "right": "Goed: 1 op de 100 van veel leerlingen zonder fraude kan net zo veel zijn als de paar betrapte fraudeurs, of meer. Kan een school een verbod op AI dan afdwingen met een detector?",
            "few": "De 1 op de 100 is het aandeel essays van leerlingen zonder fraude met een melding, niet het aandeel foute meldingen. Welke groep levert bij weinig fraudeurs de meeste meldingen? Zie [Toetsen, plagiaat en AI-detectors](/course/open/soc-assessment-and-detectors?lang=nl).",
            "proof": "Een score van een detector is een gok over een tekst, en de gok kan in beide richtingen fout zijn. Hoeveel aangemerkte leerlingen kunnen onschuldig zijn? Zie [Toetsen, plagiaat en AI-detectors](/course/open/soc-assessment-and-detectors?lang=nl).",
            "talk": "Bij weinig fraudeurs treft een groot deel van de meldingen onschuldige leerlingen, en een aangemerkte leerling kan niet makkelijk laten zien dat de tekst eigen werk is. Wat doet de basiskans hier? Zie [Toetsen, plagiaat en AI-detectors](/course/open/soc-assessment-and-detectors?lang=nl).",
        },
    )
    quick_detectors
    return (quick_detectors,)


@app.cell(hide_code=True)
def quick_check_duty():
    quick_duty = L.choice(
        "quick-duty",
        question="Een school laat de docenten lessen voorbereiden met een chatbot. Wat vraagt de plicht tot AI-geletterdheid uit de AI Act van de school, sinds de Digital Omnibus van juli 2026?",
        options={
            "cert": "Een certificaat voor elke docent",
            "right": "Maatregelen om de AI-geletterdheid van het personeel te ondersteunen, zonder vast niveau of certificaat",
            "pupils": "Een AI-examen voor elke leerling op school",
            "nothing": "Helemaal niets, want een school is een publieke instelling, en de AI Act geldt alleen voor bedrijven met zelfgebouwde AI-systemen op de markt",
        },
        correct="right",
        why={
            "right": "Goed: de school is een gebruiksverantwoordelijke, dus geldt de plicht voor het personeel; de plicht vraagt om maatregelen, niet om een niveau of een certificaat. Wie beslist wat de leerlingen over AI leren?",
            "cert": "De Commissie is duidelijk: een certificaat is niet nodig, en een eigen overzicht van de trainingen is genoeg. Wat vraagt de plicht sinds de Omnibus? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
            "pupils": "De plicht gaat over het personeel van aanbieders en gebruiksverantwoordelijken, en over anderen met AI-systemen in opdracht van de organisatie, niet over de leerlingen. Voor wie vraagt de plicht de school om AI-geletterdheid te ondersteunen? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
            "nothing": "Een gebruiksverantwoordelijke is elke organisatie met een AI-systeem onder eigen gezag in het werk, ook een school. Wat vraagt de plicht van een gebruiksverantwoordelijke? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
        },
    )
    quick_duty
    return (quick_duty,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Toetsen, plagiaat en AI-detectors](/course/open/soc-assessment-and-detectors?lang=nl) zag je dat een detector niet betrouwbaar kan zeggen wie een tekst schreef. Een school kan AI zo niet simpelweg verbieden en elke gebruiker betrappen. Wat dan? Leerlingen moeten leren wat AI is, wat AI wel en niet kan, en hoe je AI goed gebruikt: AI-geletterdheid. En scholen hebben duidelijke regels nodig: wanneer AI mag, bij welke taken, en wanneer een leerling het gebruik moet melden. In [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl) zag je de plicht voor het personeel van een organisatie; in deze les zie je wat raamwerken zeggen over wat leerlingen moeten leren: de vijf grote ideeën van AI4K12, de competenties van Long en Magerko en de raamwerken van UNESCO. Je ziet ook hoe scholen en universiteiten van een verbod op AI naar regels per taak gingen, en hoe snel deze regels veranderen. Daarna tel je het gebruik van AI tegen het beleid van een verzonnen school in, volg je een soort regel in verzonnen syllabi jaar voor jaar, en vind je de grote ideeën met te weinig lessen in een verzonnen AI-week.

    **Een voorbeeld uit het dagelijks leven.** Bij het ene vak mag een leerling AI gebruiken voor de spelling, bij een ander vak moet de leerling melden dat AI hielp bij code, en bij een derde vak mag AI helemaal niet bij een essay. Drie vakken, drie regels, één leerling.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_cite = L.guess(
        "cite",
        question="Begin 2023 vroeg ongeveer 1 op de 100 Amerikaanse syllabi aan studenten om te melden wanneer AI hielp. Welk deel van de syllabi vroeg dat eind 2025? Antwoord voordat je verder leest.",
        options={
            "n3": "Ongeveer 3 procent",
            "n10": "Ongeveer 10 procent",
            "right": "29 procent",
            "n70": "Ongeveer 70 procent, bijna allemaal",
        },
        reveal="**29 procent.** Begin 2023 vroeg 1 procent van de syllabi om AI-gebruik te vermelden, en eind 2025 was dat 29 procent, in een onderzoek van Igor Chirikov naar 31.692 syllabi, volgens Times Higher Education.",
    )
    guess_cite
    return (guess_cite,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat AI-geletterdheid is.** In 2020 lazen Duri Long en Brian Magerko 150 documenten en beschreven AI-geletterdheid als een geheel van competenties: AI kritisch beoordelen, met AI communiceren en samenwerken, en AI gebruiken als gereedschap, online, thuis en op het werk. De 17 competenties staan in groepen bij vijf vragen: wat is AI, wat kan AI, hoe werkt AI, hoe hoort AI gebruikt te worden, en hoe zien mensen AI? Een van de competenties: begrijpen dat data uitleg nodig heeft en niet zomaar voor waar aan te nemen is. De auteurs noemen de lijst zelf het begin van een gesprek.

        **Vijf grote ideeën.** In 2018 begonnen AAAI, een vereniging van AI-onderzoekers, en CSTA, een vereniging van docenten informatica, met AI4K12: een werkgroep over wat leerlingen van de kleuterschool tot het eind van de middelbare school over AI moeten leren. De poster van AI4K12 noemt vijf grote ideeën. Waarneming (*perception*): computers nemen de wereld waar met sensoren. Representatie en redeneren (*representation and reasoning*): agents houden een beeld van de wereld bij en redeneren met dit beeld. Leren (*learning*): computers kunnen leren van data. Natuurlijke interactie (*natural interaction*): intelligente agents hebben veel soorten kennis nodig om op een natuurlijke manier met mensen samen te werken en te communiceren. En maatschappelijke impact (*societal impact*): AI kan de samenleving op een goede en op een slechte manier raken. Een school kan nagaan of elk idee genoeg lessen krijgt.

        **De raamwerken van UNESCO.** In 2024 bracht UNESCO een raamwerk voor leerlingen uit, met 12 competenties in vier dimensies: *Human-centred mindset*, *Ethics of AI*, *AI techniques and applications* en *AI system design*, elk op drie niveaus, begrijpen, toepassen en maken. Volgens UNESCO mag het onderwijs, als publieke sector, geen proeftuin worden waar AI zonder kritiek wordt ingevoerd. En leerlingen horen het misverstand achter zich te laten dat AI voor alles een oplossing is. Het tweede raamwerk is voor docenten: 15 competenties in vijf dimensies, van een mensgerichte houding en ethiek tot AI-didactiek, op de niveaus verwerven, verdiepen en maken, volgens een samenvatting van INEE.

        **In Nederland.** In mei 2025 leverde SLO, het Nederlandse instituut voor het curriculum, in opdracht van het ministerie van onderwijs een concept van kerndoelen digitale geletterdheid op voor het speciaal onderwijs. Een van de zes doelen gaat over AI: leerlingen verkennen wat AI-systemen kunnen, en praten over de vraag of AI echt kan denken zoals een mens. Het ministerie beslist wanneer scholen aan de nieuwe doelen moeten voldoen. Los van wat leerlingen leren, is een school met AI-systemen in het werk een gebruiksverantwoordelijke, en zo geldt de plicht tot AI-geletterdheid uit de AI Act voor het personeel.

        **Regels voor AI.** Een **AI-beleid** zegt wanneer leerlingen of studenten AI mogen gebruiken, bij welke taken, en of een melding nodig is. Kort nadat ChatGPT eind 2022 uitkwam, blokkeerden de openbare scholen van New York de chatbot, uit angst voor fraude. In mei 2023 trok David Banks, het hoofd van de openbare scholen van de stad, het verbod in: volgens Banks zag de angst van het eerste moment over het hoofd wat generatieve AI kan betekenen voor leerlingen en docenten. Ook universiteiten kwamen in beweging. Ping Xiao en anderen bekeken in 2023 de 500 beste universiteiten van een wereldranglijst: minder dan een derde van deze universiteiten had beleid voor ChatGPT. Van deze universiteiten omarmde ongeveer 67 procent de chatbot, meer dan twee keer zo veel als het aantal met een verbod. De meeste universiteiten met een verbod bij toetsen lieten docenten ervan afwijken. In 2024 vonden Nora McDonald en anderen dat 63 procent van 116 Amerikaanse onderzoeksuniversiteiten het gebruik van generatieve AI aanmoedigt.

        **Van verboden naar regels per taak.** Igor Chirikov las 31.692 Amerikaanse syllabi van 2021 tot 2025, volgens Times Higher Education in februari 2026. De vraag om AI-gebruik te vermelden stond begin 2023 in 1 procent van de syllabi, en eind 2025 in 29 procent. Academische integriteit was in het voorjaar van 2023 de grootste zorg over AI in 63 procent van het lesmateriaal, en in het najaar van 2025 in 49 procent. De regels verschillen per taak: als een beleid schrijven of herschrijven noemt, verbiedt 79 procent van de beleidsregels AI bij deze taak, tegen 65 procent bij redeneren en problemen oplossen, 20 procent bij programmeren en 17 procent bij redigeren. Volgens Chirikov houden volledige verboden meestal geen stand, misschien omdat verboden moeilijk af te dwingen zijn. Een verbod leunt ook op detectie, en detectie is onbetrouwbaar.

        **Wat dit betekent.** AI-geletterdheid op school heeft twee kanten: wat leerlingen over AI leren, van de vijf grote ideeën tot ethiek, en de regels voor het gebruik, per taak en vaak anders van jaar tot jaar. Een leerling met een ander vak kan andere regels tegenkomen, en zo heeft elk vak een duidelijk beleid nodig: wanneer en hoe een leerling AI-gebruik meldt.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `breaks` telt hoe vaak het gebruik van AI tegen het beleid van een school ingaat. `share` geeft het percentage syllabi van één jaar met één soort regel. En `thin_ideas` geeft de grote ideeën met minder lessen dan een bepaald aantal in een AI-week.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan, uit het onderzoek van Chirikov: als een beleid een taak noemt, het aandeel beleidsregels met een verbod op AI bij deze taak, 79 procent bij schrijven of herschrijven, 65 bij redeneren en problemen oplossen, 20 bij programmeren en 17 bij redigeren. Daaronder het aandeel syllabi met de vraag om AI-gebruik te vermelden: 1 procent begin 2023, en 29 procent eind 2025.

        **De data in code.** `C.POLICY` is het AI-beleid van een verzonnen school: een dict met een regel voor elke taak, `"banned"`, `"disclose"` of `"allowed"`, zoals `C.POLICY["coding"]`, en dat is `"disclose"`. `C.USES` is een lijst van 20 keer verzonnen gebruik van AI in één groep, elk een tuple `(task, disclosed)`, met `True` als de leerling meldde dat AI hielp. `C.SYLLABI` is een lijst van 60 verzonnen syllabi van een verzonnen universiteit, 20 per jaar van 2023 tot 2025, elk een tuple `(year, kind)` met de soort `"ban"`, `"cite"` of `"none"`. `C.BIG_IDEAS` is de lijst van de vijf grote ideeën, en `C.WEEK` bevat de 8 lessen van een verzonnen AI-week, elk een tuple `(title, idea)`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-geletterdheid** | ee-ie-ge-LET-ter-heid | de competenties om AI kritisch te beoordelen, met AI te werken en AI als gereedschap te gebruiken | `C.BIG_IDEAS` |
        | **AI-beleid** | ee-ie-be-LEID | de regels van een school, een vak of een docent voor wanneer leerlingen AI mogen gebruiken, bij welke taken, en of een melding nodig is | `C.POLICY` |
        | **vijf grote ideeën van AI** | VEIF GROO-te ie-DEE-en van ee-ie | de vijf ideeën van AI4K12 voor leerlingen: waarneming, representatie en redeneren, leren, natuurlijke interactie en maatschappelijke impact; in het Engels *Five Big Ideas in AI* | `C.BIG_IDEAS` |
        | **melding** | MEL-ding | zeggen dat AI hielp bij een stuk werk, en hoe; in het Engels *disclosure* | `disclosed` |
        | **competentieraamwerk** | kom-pe-TEN-sie-raam-werk | een lijst van wat leerlingen moeten weten en kunnen, geordend in dimensies en niveaus | |
        """),
        L.watch_out("De school, het beleid, het gebruik door de leerlingen, de syllabi en de AI-week zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen."),
        L.watch_out("De cijfers van Chirikov komen uit een werkdocument over Amerikaanse syllabi, zoals een krant de cijfers bracht, en de 79, 65, 20 en 17 procent tellen alleen de beleidsregels met deze taak erin."),
        L.watch_out("Regels voor AI veranderen snel: een beleid van vorig jaar kan nu anders zijn. Kijk per vak naar de regel."),
        L.watch_out("Het Nederlandse kerndoel over AI is een concept, voor het speciaal onderwijs, en het ministerie beslist wanneer de nieuwe doelen gelden."),
        L.watch_out("De plicht tot AI-geletterdheid uit de AI Act gaat over het personeel van een school met AI-systemen, niet over wat de leerlingen leren."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om de regels voor AI van een school of een vak op te stellen of te beoordelen:

        1. Bepaal per taak of AI verboden is, mag met een melding, of gewoon mag.
        2. Zeg hoe een leerling het gebruik van AI meldt, en wat er gebeurt zonder melding.
        3. Vertrouw niet op een detector om een verbod af te dwingen.
        4. Leer wat AI is met een raamwerk zoals de vijf grote ideeën, en ga na of elk idee genoeg lessen krijgt.
        5. Bekijk de regels elk jaar opnieuw, want de tools en de praktijk veranderen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat `C.POLICY` zien, het aantal keer gebruik in `C.USES` met het eerste gebruik, het aantal syllabi in `C.SYLLABI` met de eerste syllabus, het tweede grote idee in `C.BIG_IDEAS`, en het aantal lessen in `C.WEEK` met de eerste les. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.POLICY)
    print(len(C.USES), C.USES[0])
    print(len(C.SYLLABI), C.SYLLABI[0])
    print(C.BIG_IDEAS[1])
    print(len(C.WEEK), C.WEEK[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Het beleid verbiedt AI bij `'drafting'` en `'reasoning'`; bij `'coding'` en `'research'` hoort een melding, en bij `'editing'` mag AI. `C.USES` bevat `20` keer gebruik; het eerste, `('editing', False)`, is AI bij redigeren zonder melding, en dat mag volgens het beleid. `C.SYLLABI` bevat `60` syllabi, en de eerste is `(2023, 'ban')`. Het tweede grote idee is `representation and reasoning`, en `C.WEEK` heeft `8` lessen, vanaf `('Sort fruit by photo', 'perception')`. In oefening 1 telt `breaks` het gebruik tegen het beleid in; in oefening 2 geeft `share` het percentage syllabi van een jaar met één soort regel; in oefening 3 vindt `thin_ideas` de grote ideeën met te weinig lessen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_breaks():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Gebruik tegen de regels in

        `breaks(policy, uses)` geeft hoe vaak het gebruik van AI tegen het beleid ingaat. `policy` is een dict zoals `C.POLICY`, met een regel voor elke taak, en `uses` een lijst zoals `C.USES`, met een tuple `(task, disclosed)` voor elk gebruik. Een gebruik breekt het beleid als de taak `"banned"` is, of als de taak `"disclose"` is en de leerling het gebruik niet meldde; bij `"allowed"` is elk gebruik goed. `count` begint bij `0`, en de `for`-regel gaat door `uses`: `rule` is de regel van `task` in `policy`. `count += 1` telt het gebruik mee als de voorwaarde na `if` klopt. In Python klopt `a and b` als beide kloppen, `a or b` als minstens één klopt, en `not disclosed` als `disclosed` gelijk is aan `False`. Vervang de `...` door de voorwaarde.

        De check roept eerst `breaks(C.POLICY, C.USES)` aan, en dat moet `7` geven. Daarna `breaks({"drafting": "banned", "editing": "allowed"}, [("drafting", False), ("editing", False)])`, en dat moet `1` geven. Daarna volgen meer gevallen, onder andere gevallen waarin een leerling een verboden taak meldde.
        """),
        L.task("Laat de `if` kloppen bij een verboden taak, en bij een taak met meldplicht zonder melding van de leerling."),
    ])
    return


@app.cell(hide_code=True)
def exercise_breaks():
    box_breaks = L.code_box("breaks", lines=8)
    box_breaks
    return (box_breaks,)


@app.cell(hide_code=True)
def check_breaks(box_breaks):
    result_breaks = L.check("breaks", box_breaks.value)
    result_breaks
    return (result_breaks,)


@app.cell(hide_code=True)
def hints_breaks():
    L.hints(
        "breaks",
        [
            "De voorwaarde heeft twee delen: `rule` is `\"banned\"`, of `rule` is `\"disclose\"` terwijl `disclosed` gelijk is aan `False`. Python verbindt twee voorwaarden met `or` als één genoeg is, en met `and` als beide moeten kloppen; `not disclosed` klopt als `disclosed` gelijk is aan `False`. Haakjes houden het tweede deel bij elkaar. Hoe zet je de delen samen?",
            "Reken het na voor `C.USES`: de 2 keer `\"drafting\"` en de 1 keer `\"reasoning\"` zijn verboden, en 4 keer gebruik bij `\"coding\"` en `\"research\"` was zonder melding: samen 7. Een verborgen geval is `breaks(C.POLICY, [(\"drafting\", True), (\"reasoning\", True)])`, en dat moet `2` geven.",
            "`        if rule == \"banned\" ___ (rule == \"disclose\" ___ not disclosed):`",
        ],
        why="`rule == \"banned\" or (rule == \"disclose\" and not disclosed)` telt een verboden taak altijd, en een taak met meldplicht alleen zonder melding. De check laat eerst gevallen zien zonder melding van een verboden taak, en daar geeft `rule != \"allowed\" and not disclosed` hetzelfde; alleen moet `breaks(C.POLICY, [(\"drafting\", True), (\"reasoning\", True)])` het antwoord `2` geven, niet `0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een soort regel, jaar voor jaar

        `share(syllabi, year, kind)` geeft het percentage syllabi van `year` met de regel `kind`, afgerond op een geheel getal. `syllabi` is een lijst zoals `C.SYLLABI`, met een tuple voor elke syllabus. `total` en `hits` beginnen bij `0`, en de `for`-regel gaat door `syllabi`: `y` is het jaar van een syllabus, en `rule` de soort regel. `total += 1` telt de syllabus als `y` gelijk is aan `year`, en `hits += 1` telt de syllabus als treffer als ook de voorwaarde na de tweede `if` klopt. De laatste regel maakt van de telling een percentage met `round`. Vervang de `...` door de voorwaarde.

        De check roept eerst `share(C.SYLLABI, 2023, "cite")` aan, en dat moet `5` geven. Daarna `share(C.SYLLABI, 2025, "cite")`, en dat moet `30` geven. Daarna volgen meer gevallen, onder andere met andere soorten.
        """),
        L.task("Laat de tweede `if` kloppen als de regel van de syllabus gelijk is aan `kind`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=10)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "De voorwaarde hoort waar te zijn als `rule` gelijk is aan `kind`. Python vraagt met `==` of twee waarden gelijk zijn. Wat komt er aan elke kant?",
            "Reken het na voor 2023: van de 20 syllabi heeft er 1 de regel `\"cite\"`, en 1 van de 20 is `5` procent. Een verborgen geval is `share(C.SYLLABI, 2024, \"ban\")`, en dat moet `35` geven.",
            "`            if rule ___ ___:`",
        ],
        why="`rule == kind` vergelijkt de regel van elke syllabus met de soort van deze aanroep. De check laat eerst twee gevallen zien met beide keren `\"cite\"`, en daar geeft `rule == \"cite\"` hetzelfde; alleen moet `share(C.SYLLABI, 2024, \"ban\")` het antwoord `35` geven, niet `20`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_thin_ideas():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Grote ideeën met te weinig lessen

        `thin_ideas(lessons, ideas, least)` geeft de ideeën, in de volgorde van `ideas`, met minder dan `least` lessen. `lessons` is een lijst zoals `C.WEEK`, met een tuple `(title, idea)` voor elke les, `ideas` een lijst zoals `C.BIG_IDEAS`, en `least` een getal. De eerste `for`-regel zet het idee van elke les in de lijst `covered`. De tweede `for`-regel gaat door `ideas`, en `thin.append(idea)` voegt een `idea` toe aan de lijst `thin` als de voorwaarde na `if` klopt. De methode `count` van een lijst telt hoe vaak een waarde erin staat, zoals in [Toetsen, plagiaat en AI-detectors](/course/open/soc-assessment-and-detectors?lang=nl). Vervang de `...` door de voorwaarde.

        De check roept eerst `thin_ideas(C.WEEK, C.BIG_IDEAS, 2)` aan, en dat moet `["representation and reasoning", "natural interaction"]` geven. Daarna `thin_ideas([("Maps", "representation and reasoning"), ("Maps again", "representation and reasoning")], ["learning", "representation and reasoning"], 2)`, en dat moet `["learning"]` geven. Daarna volgen meer gevallen, onder andere met andere waarden van `least`.
        """),
        L.task("Laat de `if` kloppen als minder dan `least` lessen in `covered` het idee hebben."),
    ])
    return


@app.cell(hide_code=True)
def exercise_thin_ideas():
    box_thin_ideas = L.code_box("thin_ideas", lines=10)
    box_thin_ideas
    return (box_thin_ideas,)


@app.cell(hide_code=True)
def check_thin_ideas(box_thin_ideas):
    result_thin_ideas = L.check("thin_ideas", box_thin_ideas.value)
    result_thin_ideas
    return (result_thin_ideas,)


@app.cell(hide_code=True)
def hints_thin_ideas():
    L.hints(
        "thin_ideas",
        [
            "De voorwaarde hoort waar te zijn als het idee minder dan `least` keer in `covered` staat. `covered.count(idea)` telt de lessen van het `idea`, en `<` vraagt of een getal kleiner is dan een ander getal. Hoe zet je de twee samen?",
            "Reken het na voor `C.WEEK`: `\"representation and reasoning\"` heeft geen les en `\"natural interaction\"` één, allebei minder dan `2`; `\"perception\"` en `\"societal impact\"` hebben er elk 2, en `\"learning\"` heeft er 3. Een verborgen geval is `thin_ideas(C.WEEK, C.BIG_IDEAS, 1)`, en dat moet `[\"representation and reasoning\"]` geven.",
            "`        if covered.count(idea) ___ ___:`",
        ],
        why="`covered.count(idea) < least` houdt elk idee met minder lessen dan de `least` van deze aanroep. De check laat eerst gevallen zien met beide keren `2` voor `least`, en daar geeft `covered.count(idea) < 2` hetzelfde; alleen moet `thin_ideas(C.WEEK, C.BIG_IDEAS, 1)` het antwoord `[\"representation and reasoning\"]` geven, niet `[\"representation and reasoning\", \"natural interaction\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een verzonnen middelbare school verbiedt alle AI bij huiswerk en wil het verbod afdwingen met een AI-detector. De leerlingen krijgen geen lessen over AI.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welk plan past het best bij de les?",
        options={
            "keep": "Houd het verbod en de detector, want een duidelijk verbod werkt het best",
            "right": "Stel regels per taak op, met een melding waar AI mag, en leer leerlingen wat AI is en hoe je AI goed gebruikt",
            "free": "Schaf alle regels af en laat elke leerling AI vrij gebruiken",
            "cert": "Houd het verbod, en laat elke leerling en docent een toets voor een certificaat halen, want de AI Act vraagt een school om de AI-geletterdheid van iedereen op school aan te tonen",
        },
        correct="right",
        why={
            "right": "Goed: verboden houden meestal geen stand en zijn moeilijk af te dwingen, een detector merkt onschuldige leerlingen aan, en lessen over AI helpen leerlingen om AI zelf te beoordelen. Waarom passen regels per taak beter dan één regel voor alles?",
            "keep": "Verboden houden meestal geen stand, misschien omdat verboden moeilijk af te dwingen zijn, en een detector merkt onschuldige leerlingen aan, vooral schrijvers van een tweede taal. Wat kan de school opstellen in plaats van één verbod?",
            "free": "Zonder regels weet niemand wanneer AI mag en wanneer AI het leren overneemt. Wat stellen scholen vaak op als het verbod verdwijnt?",
            "cert": "De plicht tot AI-geletterdheid uit de AI Act gaat over het personeel van een aanbieder of gebruiksverantwoordelijke; de plicht vraagt geen certificaat en zegt niets over leerlingen. Wat zou de leerlingen meer helpen?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Toetsen, plagiaat en AI-detectors](/course/open/soc-assessment-and-detectors?lang=nl) kon een detector niet beslissen wie een tekst schreef; hier zag je wat scholen in plaats daarvan doen: AI-geletterdheid leren en regels per taak opstellen. In [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl) vroeg de AI Act organisaties om de AI-geletterdheid van het personeel te ondersteunen; een school is ook zo'n organisatie, en de leerlingen hebben eigen lessen nodig. Volgens jouw `breaks` gaat het verzonnen gebruik 7 van de 20 keer tegen het verzonnen beleid in, 3 keer bij een verboden taak en 4 keer zonder de melding uit de regel. Volgens jouw `share` stijgen de verzonnen syllabi met de vraag om AI-gebruik te vermelden van 5 naar 30 procent, in de richting van de 1 en 29 procent van Chirikov. Volgens jouw `thin_ideas` heeft de verzonnen AI-week geen les over representatie en redeneren, en één over natuurlijke interactie. Hierna volgt op de route van dit domein *Informatiewanorde: mis-, des- en malinformatie, en slop*: valse en schadelijke informatie, en hoe generatieve AI er meer van maakt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_breaks, result_share, result_thin_ideas):
    L.wrap_up(result_breaks, result_share, result_thin_ideas, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
