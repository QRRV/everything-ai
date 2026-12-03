# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-ai-in-organizations. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-ai-in-organizations", "nl")
    C = L.checks   # shadow, users en conflicts, de tools, teams en rollen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) en [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl). Deze les bouwt ook voort op [Van idee tot afscheid: de levenscyclus van een AI-systeem](/course/open/sys-lifecycle?lang=nl) en [Principes en richtlijnen](/course/open/rai-principles?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_above():
    quick_above = L.choice(
        "quick-above",
        question="Wat gaf `above(C.REGISTER, C.APPETITE)` voor het register van PickCV?",
        options={
            "before": "Acht risico's: elk risico met een score boven 6 zonder de maatregelen",
            "right": "bias en overtrust: als enige risico's met een score boven 6 na de maatregelen",
            "all": "Alle tien risico's van het register",
            "count": "Het getal 2: hoeveel risico's na de maatregelen een score houden boven de risicobereidheid van het bedrijf",
        },
        correct="right",
        why={
            "right": "Goed: na de maatregelen scoort bias 2 × 4 = 8 en overtrust 3 × 3 = 9, allebei boven de risicobereidheid van 6. Wie houdt in een organisatie met veel AI-systemen zo'n register bij voor elk systeem?",
            "before": "De scores zonder maatregelen zijn hoger, maar `above` vermenigvuldigde `likelihood_after` met `impact_after`. Welke scores blijven na de maatregelen boven 6? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
            "all": "De meeste risico's zakken na de maatregelen naar 6 of lager. Welke twee blijven boven de risicobereidheid? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
            "count": "`above` hield rijen van het register over en gaf de risico's, zonder te tellen. Welke risico's hield `above` over? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
        },
    )
    quick_above
    return (quick_above,)


@app.cell(hide_code=True)
def quick_check_unique():
    quick_unique = L.choice(
        "quick-unique",
        question="`words` is `[\"sun\", \"rain\", \"sun\", \"fog\", \"rain\"]`. Wat geeft `sorted(set(words))`?",
        options={
            "set": "`{\"sun\", \"rain\", \"fog\"}`, een set",
            "right": "`[\"fog\", \"rain\", \"sun\"]`: elk woord één keer, van A tot Z",
            "count": "`3`",
            "all": "`[\"fog\", \"rain\", \"rain\", \"sun\", \"sun\"]`: alle vijf de woorden van A tot Z, want `sorted` houdt elk gekregen woord",
        },
        correct="right",
        why={
            "right": "Goed: `set` houdt elk woord één keer, en `sorted` zet de woorden in een lijst van A tot Z. Hoe helpt een set bij een lijst met de tools van een organisatie, hoeveel teams een tool ook gebruiken?",
            "set": "`set(words)` is een set, maar `sorted` maakt er een lijst van. In welke volgorde? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).",
            "count": "Dat is `len(set(words))`, het aantal verschillende woorden. Wat geeft `sorted` terug? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).",
            "all": "`sorted` krijgt de set, niet de lijst, en een set bevat elk woord één keer. Hoeveel woorden bevat de set? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).",
        },
    )
    quick_unique
    return (quick_unique,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) hield één register de risico's van één AI-systeem bij, en in [Van idee tot afscheid: de levenscyclus van een AI-systeem](/course/open/sys-lifecycle?lang=nl) ging één systeem van een idee tot het afscheid. Een echte organisatie heeft veel AI-systemen tegelijk, gekocht of zelf gebouwd, en in gebruik bij veel teams. De [Principes en richtlijnen](/course/open/rai-principles?lang=nl) van een organisatie zeggen wat de organisatie wil, maar niet wie wat doet. AI besturen in een organisatie draait om drie vragen: wie is verantwoordelijk, wat is er in gebruik, en wie controleert? In deze les vind je de AI-tools in gebruik buiten de lijst, zie je welke teams een tool gebruiken, en ontdek je een team met een controle op het eigen werk. De sets uit [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl) doen het werk.

    **Een voorbeeld uit het dagelijks leven.** In een restaurant maken de koks het eten, en elke kok houdt de eigen werkplek schoon. Een verantwoordelijke voor voedselveiligheid stelt de regels van de keuken op en controleert elke dag de koelkasten. Eén keer per jaar kijkt een auditor naar alles, ook naar de controles van de verantwoordelijke; de eigenaren sturen de auditor, niet de chef. Het three lines model verdeelt de rollen van een organisatie op dezelfde manier: de mensen van het werk, de mensen met oog voor de risico's, en iemand onafhankelijks.
    """)
    return


@app.cell(hide_code=True)
def predict_byoai():
    guess_byoai = L.guess(
        "byoai",
        question="In mei 2024 publiceerden Microsoft en LinkedIn een onderzoek onder 31.000 mensen in 31 landen: 75% van de kenniswerkers gebruikte AI op het werk. Hoeveel van deze AI-gebruikers namen volgens jou de eigen AI-tools mee? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer 78%: meer dan drie op de vier",
            "half": "Ongeveer de helft",
            "tenth": "Ongeveer 10%",
            "none": "Bijna niemand: mensen gebruiken de AI-tools van het bedrijf, en bedrijven blokkeren de rest",
        },
        reveal="**Ongeveer 78%.** De Work Trend Index van 2024 van Microsoft en LinkedIn is gebaseerd op een onderzoek onder 31.000 mensen in 31 landen. Daarin nam 78% van de AI-gebruikers de eigen tools mee naar het werk: Bring Your Own AI (BYOAI). Van de leidinggevenden zei 60% dat het bedrijf geen visie en geen plan had voor AI. Een tool van huis staat misschien op geen enkele lijst van de organisatie. In Oefening 1 vind je zulke tools.",
    )
    guess_byoai
    return (guess_byoai,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie is verantwoordelijk.** AI besturen begint bij rollen. Op 3 april 2025 stuurde het Amerikaanse Office of Management and Budget (OMB) memorandum M-25-21 aan de federale overheidsdiensten. Binnen 60 dagen moest elke dienst een Chief AI Officer (CAIO) hebben, om innovatie, gebruik en governance van AI te bevorderen, in overleg met de andere verantwoordelijken binnen de dienst. Binnen 90 dagen moest elke grote dienst onder de CFO Act een AI governance board instellen, met een voorzitter op het niveau van de Deputy Secretary en de CAIO als vicevoorzitter. Een bedrijf kan vergelijkbare rollen instellen: een verantwoordelijke voor AI, een commissie voor ethische vragen. Zo'n orgaan heeft een duidelijke taak en steun nodig. Op 26 maart 2019 kondigde Google een externe adviesraad aan, de Advanced Technology External Advisory Council (ATEAC), met acht leden en vier vergaderingen vanaf april. Negen dagen later schreef Google dat ATEAC in de omstandigheden van dat moment niet kon werken zoals bedoeld, en dat Google met de raad stopte en opnieuw begon.

        **Wat er in gebruik is.** Een AI-inventaris is een lijst met alle AI-systemen in gebruik of in ontwikkeling bij een organisatie, met voor elk systeem minstens de eigenaar en het doel. Volgens M-25-21 maakt elke dienst minstens één keer per jaar een inventaris van de eigen toepassingen van AI, met een openbare versie op de eigen website. De inventaris is het begin van de rest: een systeem buiten de lijst krijgt geen risicoregister, geen eigenaar en geen controles. Een beleid voor aanvaardbaar gebruik zegt welke tools mensen mogen gebruiken, en waarvoor; M-25-21 vraagt de diensten om binnen 270 dagen zo'n beleid voor generatieve AI te maken.

        **Schaduw-AI.** Schaduw-AI is AI voor het werk zonder medeweten of goedkeuring van de organisatie, zoals een chatbot in een persoonlijk account. In het onderzoek van Microsoft en LinkedIn nam 78% van de AI-gebruikers de eigen tools mee. Dat brengt risico's mee: op 2 mei 2023 meldde The Register een tijdelijk verbod op generatieve AI-tools zoals ChatGPT bij een van de grootste divisies van Samsung. Koreaanse media hadden gemeld, zonder bevestiging, dat medewerkers bedrijfsgeheimen in de chatbot hadden ingevoerd om fouten op te lossen. Het memo van Samsung noemde groeiende zorgen over de veiligheidsrisico's van generatieve AI. Een verbod neemt de behoefte aan zo'n tool niet weg; volgens de course doen een inventaris en een goedgekeurde tool voor dezelfde taak meer.

        **Drie lijnen.** In juli 2020 publiceerde het Institute of Internal Auditors (IIA) het three lines model, een update van het eigen Three Lines of Defense. Het model verdeelt rollen, geen afdelingen. Een raad van bestuur is een voorbeeld van een bestuursorgaan: het orgaan legt aan de belanghebbenden verantwoording af over het toezicht op de organisatie. Het management heeft rollen in de eerste lijn, voor het leiden van het werk, het beheer van het risico inbegrepen, en rollen in de tweede lijn, met aanvullende expertise, steun, monitoring en tegenspraak over het beheer van risico. Interne audit is de derde lijn: interne audit legt in de eerste plaats verantwoording af aan het bestuursorgaan, en staat los van de verantwoordelijkheden van het management. Interne audit geeft onafhankelijke zekerheid en advies over alles, de eerste en de tweede lijn inbegrepen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Mengen, maar niet overal.** Volgens het IIA mogen rollen van de eerste en de tweede lijn samengaan of gescheiden blijven: in een klein bedrijf controleert de bouwer van een model misschien ook de risico's. De derde lijn is anders. Pas door de onafhankelijkheid is de zekerheid van de derde lijn iets waard, dus raakt een team met een audit van het eigen werk deze waarde kwijt. Toch betekent onafhankelijkheid geen isolement: interne audit en management stemmen af. De nummers geven ook geen volgorde aan: volgens het IIA werken alle rollen tegelijk.

        **De organisatie in code.** De organisatie van de oefeningen is verzonnen door de course. `C.INVENTORY` is een set met de vier goedgekeurde AI-tools: ChatPal, CodeMate, NoteTaker en TransLite. `C.USAGE` is een lijst met twaalf paren, één voor elk team met een tool, zoals `("sales", "ChatPal")`: een tuple met eerst het team en dan de tool. `C.TEAMS` bevat de zeven teams, en `C.TOOLS` de zeven tools in gebruik of in de inventaris, van A tot Z. `C.ROLES` is een dict met vijf teams met een rol in de governance van AI, elk met een set van de eigen lijnen: `{"product team": {1}, "data science": {1, 2}, "risk office": {2}, "AI policy team": {2, 3}, "internal audit": {3}}`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-inventaris** | aa-ie-in-ven-TAA-ris | een lijst met de AI-systemen in gebruik of in ontwikkeling bij een organisatie, met voor elk systeem minstens de eigenaar en het doel | `C.INVENTORY` |
        | **schaduw-AI** | SCHAA-duw-aa-ie | AI voor het werk zonder medeweten of goedkeuring van de organisatie | wat `shadow` geeft |
        | **three lines model** | THRIE LAINS MOD-dul | een model van het IIA voor rollen: een bestuursorgaan, het management met een eerste en een tweede lijn, en interne audit als onafhankelijke derde lijn | `C.ROLES` |
        | `{...}` met waarden | | een uitgeschreven set, zoals `{"HR"}`; `set()` is een lege set, want `{}` is een lege dict | `{2, 3}` |
        | `.add` | | `s.add(x)` zet `x` in de set `s`, één keer | `used.add("ChatPal")` |
        | `-`, `&`, <code>&#124;</code> bij sets | | `a - b` is de set van de elementen in `a` en niet in `b`, `a & b` van de elementen in allebei, <code>a &#124; b</code> van de elementen in minstens één van de twee | `{"ChatPal", "PixelDraw"} - {"ChatPal"}` geeft `{"PixelDraw"}` |
        """),
        L.watch_out("Deze les is geen juridisch advies. M-25-21 geldt voor federale overheidsdiensten in de Verenigde Staten, zoals de course het memorandum op 3 december 2026 las; een bedrijf kiest de eigen rollen, tenzij een wet om bepaalde rollen vraagt."),
        L.watch_out("De drie lijnen zijn rollen, geen afdelingen: één team kan rollen hebben in de eerste en de tweede lijn. Alleen de onafhankelijkheid van de derde lijn valt niet te mengen."),
        L.watch_out("Schaduw-AI is iets anders dan verboden AI: het gaat om AI buiten het zicht van de organisatie. Een tool kan een prima keuze zijn en toch schaduw-AI zijn, tot iemand de tool in de inventaris zet."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo richt je de besturing van AI in een organisatie in:

    1. Wijs aan wie verantwoordelijk is: een bestuursorgaan voor het toezicht, en een verantwoordelijke voor AI in het management, zoals een CAIO.
    2. Maak een AI-inventaris: elk AI-systeem in gebruik of in ontwikkeling, met de eigenaar en het doel.
    3. Vraag elk team naar de eigen AI-tools, en vergelijk de antwoorden met de inventaris: een tool in gebruik buiten de lijst is schaduw-AI.
    4. Schrijf een beleid voor aanvaardbaar gebruik, zodat mensen weten welke tools mogen, en waarvoor.
    5. Geef elke rol een lijn: de eerste voor het werk en het risico van het werk, de tweede voor expertise en tegenspraak, de derde voor onafhankelijke zekerheid. Controleer of geen team in de derde lijn ook in een andere lijn werkt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in `C.USAGE`, `C.INVENTORY` en `C.ROLES`? De cel laat de eerste drie paren van `C.USAGE` zien en het aantal paren, de inventaris van A tot Z, wat `-`, `&` en <code>&#124;</code> geven voor twee kleine sets `a` en `b`, en de lijnen van het AI policy team. Voer de cel uit.
    """)
    return


@app.cell
def example_usage():
    print(C.USAGE[:3])
    print(len(C.USAGE))
    print(sorted(C.INVENTORY))
    a = {"ChatPal", "PixelDraw"}
    b = {"ChatPal", "NoteTaker"}
    print(sorted(a - b), sorted(a & b), sorted(a | b))
    print(C.ROLES["AI policy team"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste drie paren zijn `[('sales', 'ChatPal'), ('support', 'ChatPal'), ('legal', 'TransLite')]`, en het zijn er `12`. De inventaris bevat `['ChatPal', 'CodeMate', 'NoteTaker', 'TransLite']`. Bij de twee kleine sets houdt `a - b` alleen `['PixelDraw']` over en `a & b` alleen `['ChatPal']`; <code>a &#124; b</code> bevat alle drie de namen: `['ChatPal', 'NoteTaker', 'PixelDraw']`. Het AI policy team werkt in de lijnen `{2, 3}`. In Oefening 1 geeft `shadow` de tools in gebruik buiten de inventaris; in Oefening 2 geeft `users` de teams met één bepaalde tool; in Oefening 3 geeft `conflicts` de teams met werk in de derde lijn en in een andere lijn.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_shadow():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tools zonder goedkeuring

        `shadow(usage, inventory)` geeft de AI-tools in gebruik buiten de inventaris. `usage` is een lijst met paren zoals `C.USAGE`, en `inventory` een set met tools zoals `C.INVENTORY`. `used` begint als een lege `set()`, en de `for` loopt door `usage`, met telkens één `team` en één `tool`; `used.add(tool)` zet elke tool één keer in de set. Vervang de `...` door de tools in `used` zonder plek in `inventory`.

        De check roept `shadow(C.USAGE, C.INVENTORY)` aan, en dat moet `{"CVSorter", "PixelDraw", "SlideGen"}` geven. Daarna `shadow([("HR", "CVSorter"), ("IT", "CodeMate")], {"CodeMate"})`, dat `{"CVSorter"}` moet geven. Daarna volgen meer gevallen, onder andere met een tool in de inventaris zonder gebruikers, een lege lijst en een lege inventaris.
        """),
        L.task("Geef de tools in `used` zonder plek in `inventory` terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shadow():
    box_shadow = L.code_box("shadow", lines=6)
    box_shadow
    return (box_shadow,)


@app.cell(hide_code=True)
def check_shadow(box_shadow):
    result_shadow = L.check("shadow", box_shadow.value)
    result_shadow
    return (result_shadow,)


@app.cell(hide_code=True)
def hints_shadow():
    L.hints(
        "shadow",
        [
            "`used` bevat elke tool in gebruik, en `inventory` de goedgekeurde. Welk teken bij sets houdt de elementen van de eerste set over zonder plek in de tweede, zoals bij `a` en `b` in het uitgewerkte voorbeeld?",
            "Controleer met de hand met `shadow(C.USAGE, C.INVENTORY)`: zeven tools zijn in gebruik, en vier daarvan staan in de inventaris; CVSorter, PixelDraw en SlideGen niet. De check verwacht dus `{\"CVSorter\", \"PixelDraw\", \"SlideGen\"}`.",
            "`    return used ___ inventory`",
        ],
        why="`used - inventory` houdt de tools in gebruik over zonder plek in de inventaris. De check laat eerst gevallen zien waarin elke tool uit de inventaris in gebruik is, zodat een functie met `^`, voor de elementen in één van de twee sets en niet in allebei, pas bij de andere gevallen fout gaat, zoals bij `shadow([(\"HR\", \"CVSorter\")], {\"ChatPal\"})`, met ChatPal in de inventaris zonder gebruik.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_users():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie gebruikt de tool

        `users(usage, tool)` geeft de teams met één bepaalde tool. `usage` is een lijst met paren zoals `C.USAGE`, en `tool` de naam van een tool, zoals `"ChatPal"`. `teams` begint als een lege `set()`, en de `for` loopt door `usage`, met telkens één `team` en één `name`; bij elke `name` gelijk aan de tool hoort `teams` te groeien met `team`. Vervang de `...` door `teams`, samengevoegd met een set met alleen `team`.

        De check roept `users(C.USAGE, "CVSorter")` aan, en dat moet `{"HR"}` geven. Daarna `users(C.USAGE, "PixelDraw")`, dat `{"marketing"}` moet geven. Daarna volgen meer gevallen, onder andere met SlideGen en ChatPal, een tool zonder gebruikers en een lege lijst.
        """),
        L.task("Laat `teams` groeien met `team`, als set."),
    ])
    return


@app.cell(hide_code=True)
def exercise_users():
    box_users = L.code_box("users", lines=7)
    box_users
    return (box_users,)


@app.cell(hide_code=True)
def check_users(box_users):
    result_users = L.check("users", box_users.value)
    result_users
    return (result_users,)


@app.cell(hide_code=True)
def hints_users():
    L.hints(
        "users",
        [
            "`teams` is een set, en `team` een stuk tekst; `{team}` is een set met alleen `team` erin. Welk teken bij sets voegt twee sets samen tot één?",
            "Controleer met de hand met `users(C.USAGE, \"SlideGen\")`: sales en marketing gebruiken allebei SlideGen, dus groeit `teams` van `set()` naar `{\"sales\"}`, en daarna naar `{\"marketing\", \"sales\"}`. De check verwacht dus `{\"marketing\", \"sales\"}`.",
            "`            teams = teams ___ {team}`",
        ],
        why="`teams | {team}` houdt de gevonden teams vast en voegt `team` toe. De check laat eerst gevallen zien waarin één team de tool gebruikt, zodat een functie met alleen `{team}` voor `teams` pas bij de andere gevallen fout gaat, zoals bij `users(C.USAGE, \"SlideGen\")`, met alleen het laatste team als uitkomst.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_conflicts():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Je eigen werk controleren

        `conflicts(roles)` geeft de teams met werk in de derde lijn en in een andere lijn. `roles` is een dict zoals `C.ROLES`, met een team als key en de set met de lijnen van het team als value. `found` begint als een lege `set()`, en de `for` loopt door `roles.items()`, met telkens één `team` en één `lines`; bij een kloppende voorwaarde na `if` zet `found.add(team)` het team in de set. De voorwaarde begint met `3 in lines`: het team werkt in de derde lijn. Vervang de `...` door de rest: `lines` bevat meer dan één lijn.

        De check roept `conflicts(C.ROLES)` aan, en dat moet `{"AI policy team"}` geven. Daarna `conflicts({"lab": {2, 3}, "audit": {3}, "ops": {1}})`, dat `{"lab"}` moet geven. Daarna volgen meer gevallen, onder andere met een team in de eerste en de derde lijn, een lege dict en een team in alle drie de lijnen.
        """),
        L.task("Laat de voorwaarde kloppen als `lines` meer dan één lijn bevat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_conflicts():
    box_conflicts = L.code_box("conflicts", lines=7)
    box_conflicts
    return (box_conflicts,)


@app.cell(hide_code=True)
def check_conflicts(box_conflicts):
    result_conflicts = L.check("conflicts", box_conflicts.value)
    result_conflicts
    return (result_conflicts,)


@app.cell(hide_code=True)
def hints_conflicts():
    L.hints(
        "conflicts",
        [
            "`len(lines)` telt de lijnen in de set `lines`. Welke vergelijking vraagt of dat getal groter is dan 1?",
            "Controleer met de hand met `conflicts(C.ROLES)`: twee teams werken in de derde lijn. Internal audit werkt alleen daar, dus is `len(lines)` 1; het AI policy team werkt in de lijnen 2 en 3, dus is `len(lines)` 2. De check verwacht dus `{\"AI policy team\"}`.",
            "`        if 3 in lines and len(lines) ___ 1:`",
        ],
        why="`len(lines) > 1` klopt voor een team in de derde lijn met minstens één andere lijn. De check laat eerst gevallen zien waarin elk team met werk in de derde lijn en in een andere lijn ook in de tweede lijn werkt, zodat een functie met `2 in lines` pas bij de andere gevallen fout gaat, zoals bij `conflicts({\"lab\": {1, 3}, \"audit\": {3}})`, met het lab in de eerste en de derde lijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rename():
    mo.md(r"""
    ### Oefening 4. Van verdediging naar lijnen

    Tot 2020 heette het model van het IIA de Three Lines of Defense. De update van juli 2020 haalde het woord defense uit de naam.
    """)
    return


@app.cell(hide_code=True)
def choice_rename_cell():
    choice_rename = L.choice(
        "rename",
        question="Waarom haalde het IIA in 2020 het woord defense uit de naam?",
        options={
            "four": "Het model heeft nu vier verdedigingslinies, geen drie",
            "right": "Risicobeheer gaat net zo goed over kansen grijpen als over verdediging",
            "audit": "Interne audit hoeft niet meer onafhankelijk te zijn",
            "law": "Een wet in de Verenigde Staten verbood het woord defense in modellen voor governance en risicobeheer bij bedrijven",
        },
        correct="right",
        why={
            "right": "Goed: volgens het IIA gaan beslissingen op basis van risico net zo goed over kansen grijpen als over verdedigen, en volgens IIA-voorzitter Richard F. Chambers gaat risicobeheer verder dan verdediging alleen. Wat mist een organisatie zonder enig gebruik van AI, uit pure voorzichtigheid?",
            "four": "De update heeft nog steeds drie lijnen, en noemt de lijnen rollen. Wat zei het IIA over beslissingen op basis van risico?",
            "audit": "Onafhankelijkheid bepaalt nog steeds de derde lijn. Wat zei het IIA over beslissingen op basis van risico?",
            "law": "Zo'n wet bestaat niet; het IIA koos de nieuwe naam zelf. Wat zei het IIA over beslissingen op basis van risico?",
        },
    )
    choice_rename
    return (choice_rename,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) hield één register de risico's van één systeem bij; een AI-inventaris zegt welke systemen zo'n register nodig hebben. In [Van idee tot afscheid: de levenscyclus van een AI-systeem](/course/open/sys-lifecycle?lang=nl) ging één systeem van idee tot afscheid, en de inventaris volgt elk systeem op de hele weg. [Principes en richtlijnen](/course/open/rai-principles?lang=nl) zeggen wat een organisatie wil; rollen en lijnen zeggen wie het waarmaakt. De sets uit [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl) deden het telwerk. Volgens je `shadow` zijn drie tools van de verzonnen organisatie schaduw-AI: CVSorter, PixelDraw en SlideGen. Volgens je `users` is ChatPal in gebruik bij vier teams, en zitten de drie tools buiten de inventaris bij HR, marketing en sales. Volgens je `conflicts` mengt alleen het AI policy team de derde lijn met een andere lijn, en zo zou het team werk controleren met een eigen aandeel erin. Met zicht op het eigen gebruik van AI en op wie wie controleert kan een organisatie de eigen AI besturen. Hierna volgt op de route van dit domein *Wie het bouwt: diversiteit in AI-teams*: ook de mensen in deze teams bepalen wat een AI-systeem doet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_rename, result_conflicts, result_shadow, result_users):
    L.wrap_up(result_shadow, result_users, result_conflicts, choice_rename)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
