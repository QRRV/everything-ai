# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-corporate-governance. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-corporate-governance", "nl")
    C = L.checks   # independent, majority en catastrophic, het bestuur, de trust en de zorgpunten van de les, en de afbeeldingen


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
def quick_check_lines():
    quick_lines = L.choice(
        "quick-lines",
        question="Wat is in het three lines model van het IIA (2020) de rol van het bestuursorgaan?",
        options={
            "first": "Het leidt het dagelijkse werk, als eerste lijn",
            "right": "Het legt aan de belanghebbenden verantwoording af over het toezicht op de organisatie",
            "audit": "Het controleert het management, als derde lijn",
            "signs": "Niets uit zichzelf: het tekent wat het management voorstelt, en interne audit draagt al het toezicht zonder aan iemand verantwoording af te leggen",
        },
        correct="right",
        why={
            "right": "Goed: het bestuursorgaan legt aan de belanghebbenden verantwoording af over het toezicht op de organisatie. In een bedrijf is dat orgaan de raad van bestuur. Wie kiest het bestuur, en wat kan het bestuur doen als de CEO niet alles vertelt?",
            "first": "De eerste lijn leidt het werk en beheerst de risico's van het werk. Wat doet het orgaan boven de lijnen? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "audit": "Interne audit is de derde lijn, en legt verantwoording af aan het bestuursorgaan. Wat doet het bestuursorgaan zelf? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "signs": "In het model legt interne audit verantwoording af aan het bestuursorgaan, en het bestuursorgaan draagt de eindverantwoordelijkheid. Wat doet het bestuursorgaan? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_lines
    return (quick_lines,)


@app.cell(hide_code=True)
def quick_check_shadow():
    quick_shadow = L.choice(
        "quick-shadow",
        question="`shadow(usage, inventory)` gaf de AI-tools in gebruik buiten de inventaris. Wat geeft `shadow([(\"HR\", \"ChatPal\"), (\"IT\", \"CodeMate\"), (\"sales\", \"ChatPal\")], {\"CodeMate\"})`?",
        options={
            "codemate": "`{\"CodeMate\"}`",
            "right": "`{\"ChatPal\"}`, de tool zonder plek in de inventaris",
            "empty": "`set()`",
            "both": "`{\"ChatPal\", \"CodeMate\"}`, want elke tool in gebruik komt in de set, of de inventaris de tool nu noemt of niet",
        },
        correct="right",
        why={
            "right": "Goed: HR en sales gebruiken ChatPal, en alleen CodeMate staat in de inventaris. Zo'n lijst helpt een bestuur bij het toezicht op de AI van een bedrijf; wie zorgt dat het bestuur de waarheid hoort?",
            "codemate": "CodeMate staat in de inventaris, en valt zo buiten de schaduw. Welke tool is in gebruik en ontbreekt in de lijst? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "empty": "ChatPal is in gebruik, bij twee teams, en de inventaris noemt ChatPal niet. Welke tool is in gebruik en ontbreekt in de lijst? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "both": "`used - inventory` haalt de tools uit de inventaris weg. Welke tool is in gebruik en ontbreekt in de lijst? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_shadow
    return (quick_shadow,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Wetten, toezichthouders en kopers zetten een AI-bedrijf van buitenaf onder druk. Binnen het bedrijf bepaalt de structuur wie het laatste woord heeft: wie een lancering kan stoppen, wie de CEO kan ontslaan, en wie de regels van het bedrijf zelf kan veranderen. In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) gaf een organisatie de eigen AI eigenaren en drie lijnen, onder een bestuursorgaan. In een bedrijf is dat bestuursorgaan de raad van bestuur, en de eigenaren kiezen dit bestuur. Sommige bekende AI-ontwikkelaars kozen een ongewone structuur, met een non-profitorganisatie of een trust boven het bedrijf, omdat er volgens deze bedrijven ongewoon veel op het spel staat. En het personeel, met het eerste zicht op een risico, heeft een veilige manier nodig om aan de bel te trekken als de top niet ingrijpt. Je vindt de onafhankelijke bestuurders van een verzonnen bestuur, het jaar waarin een trust een meerderheid in een bestuur krijgt, en de zorgpunten van personeel met een catastrofaal risico volgens een wet van Californië.

    **Een voorbeeld uit het dagelijks leven.** In een sportclub kiezen de leden een bestuur, en het bestuur neemt een manager aan. Verzwijgt de manager problemen voor het bestuur, dan kan het bestuur een andere manager nemen. Ziet iemand van het personeel een onveilige tribune, dan moet een melding veilig zijn, bij het bestuur of bij de gemeente, zonder ontslag als straf.
    """)
    return


@app.cell(hide_code=True)
def predict_board():
    guess_board = L.guess(
        "board",
        question="Op 17 november 2023 ontsloeg het bestuur van de non-profitorganisatie van OpenAI de CEO, Sam Altman. Daarna bestond het bestuur uit vier mensen: Ilya Sutskever, Adam D'Angelo, Tasha McCauley en Helen Toner. Op 29 november 2023 meldde OpenAI de terugkeer van Sam Altman als CEO, met een nieuw eerste bestuur. Hoeveel van de vier zaten in dat bestuur? Antwoord voordat je verder leest.",
        options={
            "right": "Eén: Adam D'Angelo",
            "none": "Geen van de vier",
            "two": "Twee van de vier",
            "all": "Alle vier: een bestuur kiest de eigen leden, en zo kozen de vier na het ontslag van de CEO het nieuwe bestuur, met zichzelf erin",
        },
        reveal="**Eén: Adam D'Angelo.** Op 17 november schreef het bestuur dat de CEO volgens het bestuur niet steeds open was geweest in de communicatie met het bestuur, en Mira Murati werd tijdelijk CEO. Twaalf dagen later meldde OpenAI het nieuwe eerste bestuur: Bret Taylor als voorzitter, Larry Summers en Adam D'Angelo. Microsoft kreeg een waarnemer zonder stemrecht, en een onafhankelijke commissie van het bestuur ging toezien op een onderzoek naar de gebeurtenissen. Een paar bestuurders konden de CEO van OpenAI met één bericht ontslaan; binnen twee weken was de CEO terug en hadden drie van de vier het bestuur verlaten. In Oefening 1 kijk je wie in een bestuur onafhankelijk is.",
    )
    guess_board
    return (guess_board,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De raad van bestuur.** Een bedrijf is van de aandeelhouders, en de directie leidt het bedrijf van dag tot dag, met de CEO aan het hoofd. Daartussen zit de raad van bestuur (board of directors): een kleine groep, gekozen door de eigenaren, met het toezicht op de directie en de macht om de CEO aan te nemen en te ontslaan. In het three lines model is de raad het bestuursorgaan, met de verantwoording aan de belanghebbenden voor het toezicht op de organisatie. Van buitenaf ziet een bestuur de directie scherper; veel besturen hebben onafhankelijke bestuurders, zonder functie in het bedrijf en zonder groot belang erin. In november 2023 schreef OpenAI dat de meerderheid van het bestuur onafhankelijk was, en dat de onafhankelijke bestuurders geen aandelen in OpenAI hadden. De regels voor onafhankelijkheid verschillen per land en per beurs; het verzonnen bedrijf van de oefeningen heeft een eenvoudige eigen regel.

        **De structuur.** De keuze van het bestuur bepaalt wie het bedrijf in handen heeft. Bij OpenAI was een non-profitorganisatie het overkoepelende bestuursorgaan voor alles van OpenAI, met een commercieel bedrijf eronder; het bestuur van de non-profit, en niet de investeerders, kon de CEO ontslaan. Op 28 oktober 2025 veranderde OpenAI de structuur, na bijna een jaar overleg met de kantoren van de Attorneys General van Californië en Delaware: de non-profit heet nu OpenAI Foundation, en het commerciële bedrijf is nu een public benefit corporation met de naam OpenAI Group PBC. In Oefening 4 zoek je uit wie het bestuur van dit bedrijf benoemt.

        **Public benefit corporation.** Een public benefit corporation (PBC) is een commercieel bedrijf met een publiek belang in de statuten, en een bestuur dat ook dit belang moet meewegen. Volgens het recht van Delaware dient zo'n bedrijf een publiek belang, en werkt het verantwoord en duurzaam. Het bestuur weegt de financiële belangen van de aandeelhouders, de belangen van de mensen onder invloed van het werk van het bedrijf en het publieke belang tegen elkaar af, en minstens elke twee jaar meldt het bedrijf de aandeelhouders hoe het dit belang dient. Anthropic is er ook een, een Delaware Public Benefit Corporation, met als publiek belang de verantwoorde ontwikkeling en het onderhoud van geavanceerde AI voor het welzijn van de mensheid op lange termijn. In 2023 kreeg Anthropic er een Long-Term Benefit Trust bij: een onafhankelijke groep van vijf leden zonder financieel belang, met de macht om een deel van het bestuur te kiezen en te ontslaan. Volgens de beschrijving van de advocaten van Anthropic in oktober 2023 kiest de trust eerst één van de vijf bestuurders; dat worden er later twee en uiteindelijk drie, en hoe dan ook kiest de trust binnen 4 jaar een meerderheid van het bestuur. De aandeelhouders kunnen de regeling ook zonder de trustees veranderen, met een supermeerderheid: een meerderheid groter dan de helft, vastgelegd in de regels.

        **Klokkenluidersbescherming.** De mensen met het eerste zicht op een risico zitten vaak in het personeel. Klokkenluidersbescherming is wettelijke bescherming tegen ontslag en andere straf voor mensen met een melding van een misstand of gevaar op het werk. In de EU zegt artikel 87 van de AI Act dat richtlijn (EU) 2019/1937 geldt voor meldingen van overtredingen van de AI Act, en voor de bescherming van de melders; volgens de website artificialintelligenceact.eu geldt het artikel vanaf 2 augustus 2026. In Californië beschermt SB 53, getekend op 29 september 2025 en van kracht sinds 1 januari 2026, de werknemers van frontier-ontwikkelaars met een taak in het beoordelen, beheersen of aanpakken van risico's. Een frontier-ontwikkelaar mag zulke werknemers niet tegenhouden en niet straffen bij een melding over het werk van het bedrijf: een specifiek en groot gevaar voor de volksgezondheid of de veiligheid door een catastrofaal risico, of een overtreding van de wet. Kort gezegd is een catastrofaal risico een voorzienbaar en wezenlijk risico dat een frontier-model bijdraagt aan de dood of ernstige verwonding van meer dan 50 mensen, of aan meer dan een miljard dollar schade, bij één incident. Een grote frontier-ontwikkelaar moet ook een manier bieden om zulke zorgen anoniem binnen het bedrijf te melden, met elke maand een stand van zaken voor de melder.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De macht loopt van boven naar beneden. De eigenaren kiezen de raad van bestuur: aandeelhouders, een stichting of een trust, alleen of samen. Het bestuur houdt toezicht op de directie, en benoemt en ontslaat de CEO; de CEO en de rest van de directie leiden het bedrijf en het personeel. Onderaan gaat een melding een andere kant op: iemand van het personeel met zicht op een risico kan het risico melden bij een autoriteit, zoals een toezichthouder. Klokkenluidersbescherming zorgt dat zo'n melding de baan niet kost.

        **De data in code.** `C.BOARD` is een dict met de zeven bestuurders van een verzonnen AI-bedrijf, Lumen AI: voor elke naam een dict met de functie in het bedrijf, `"none"` voor geen functie, en het deel van het bedrijf in bezit van de bestuurder, in procenten, zoals `"Novak": {"job": "CTO", "shares": 0.5}`. Volgens de regel van Lumen AI is een bestuurder onafhankelijk zonder functie in het bedrijf en met minder dan 1 procent van de aandelen. `C.TRUST` is een lijst met vier jaren, elk een tuple van het jaar, de zetels van de trust van het bedrijf en de zetels in het bestuur, zoals `(2024, 1, 5)`; het bestuur groeit van vijf naar zeven zetels. `C.CONCERNS` is een lijst met zes zorgpunten van het personeel van een verzonnen frontier-ontwikkelaar over een model, elk een tuple van een naam, het aantal mensen met kans op dood of ernstig letsel en de schade in miljoenen dollars, allebei bij één incident, zoals `("C-1", 0, 300)`. `C.PEOPLE` is `50` en `C.MILLIONS` is `1000`, de twee drempels van SB 53: 1000 miljoen dollar is een miljard. Alles is verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **public benefit corporation** | PUB-lik BE-nuh-fit kor-puh-REE-sjun | een commercieel bedrijf met een publiek belang in de statuten, en een bestuur dat dit belang moet meewegen naast het geld van de aandeelhouders | `C.BOARD` |
        | **klokkenluidersbescherming** | KLOK-kuh-lui-ders-buh-SCHER-ming | wettelijke bescherming tegen ontslag en andere straf voor mensen met een melding van een misstand of gevaar op het werk | `C.CONCERNS` |
        | `a or b` | | `True` als `a`, `b` of allebei `True` zijn | `False or True` geeft `True` |
        | `a and b` | | `True` als `a` en `b` allebei `True` zijn | `True and False` geeft `False` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De regels voor onafhankelijke bestuurders verschillen per land en per beurs; SB 53 is hier vereenvoudigd, want de wet beschermt ook meldingen van overtredingen van de wet zelf en heeft eigen definities, en andere wetten beschermen andere meldingen. De bronnen staan hier samengevat zoals de course de bronnen op 3 december 2026 las."),
        L.watch_out("Een public benefit corporation blijft een bedrijf met winst voor de eigenaren. Anthropic schreef dat de rechtsvorm bestuurders wettelijk toestaat om publieke belangen af te wegen tegen de hoogste waarde voor de aandeelhouders, en dat de bestuurders zo niet direct verantwoording afleggen aan andere belanghebbenden."),
        L.watch_out("De course beschrijft de structuren van echte bedrijven naar de beschrijving van de bedrijven zelf en van de advocaten, en oordeelt niet over de beste structuur. Een structuur op papier zegt wie mag beslissen; november 2023 liet zien hoe snel de beslissers kunnen wisselen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit wie een AI-bedrijf in handen heeft:

    1. Zoek de rechtsvorm op: een gewoon bedrijf, een public benefit corporation, of een non-profitorganisatie met een bedrijf eronder.
    2. Zoek uit wie de raad van bestuur kiest: de aandeelhouders, een stichting, een trust of een mix, en hoe dat in de loop van de tijd verandert.
    3. Tel de onafhankelijke bestuurders, zonder functie in het bedrijf en zonder groot belang, en kijk of deze bestuurders een meerderheid van de zetels hebben.
    4. Zoek uit wie de structuur zelf kan veranderen, en met welke meerderheid.
    5. Zoek op hoe het personeel een risico kan melden: een kanaal binnen het bedrijf, en de wet met bescherming voor een melding bij een autoriteit.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat elke bestuurder zien met de functie en de aandelen, het derde jaar van de trust uit elkaar gehaald in drie namen met de zetels buiten de trust, en het derde zorgpunt met de twee drempels. Voer de cel uit.
    """)
    return


@app.cell
def example_board():
    for name, entry in C.BOARD.items():
        print(name, entry["job"], entry["shares"])
    year, trust, seats = C.TRUST[2]
    print(year, trust, seats, seats - trust)
    print(C.CONCERNS[2], C.PEOPLE, C.MILLIONS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.BOARD.items()` geeft elke bestuurder met de gegevens, en `entry["job"]` en `entry["shares"]` zoeken de functie en de aandelen op. Rivera is de CEO, met 6 procent, en Novak de CTO, met 0,5 procent; Chen en Lind hebben geen functie en geen aandelen, en Haddad heeft geen functie en 0,2 procent; Okafor en Sato hebben geen functie, met 12 en 2 procent. `year, trust, seats = C.TRUST[2]` haalt het derde jaar uit elkaar in drie namen: in 2026 kiest de trust 3 van de 7 zetels, en kiezen anderen de overige 4. `C.CONCERNS[2]` is C-3: 10 mensen in gevaar, en een schade van 1500 miljoen dollar, meer dan de 1000 van `C.MILLIONS`. In Oefening 1 vindt `independent` de onafhankelijke bestuurders; in Oefening 2 vindt `majority` het jaar waarin de trust een meerderheid kiest; in Oefening 3 vindt `catastrophic` de zorgpunten voorbij een drempel.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_independent():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Onafhankelijke bestuurders

        `independent(board)` geeft de namen van de bestuurders in `board` zonder functie in het bedrijf en met minder dan 1 procent van de aandelen. `board` is een dict zoals `C.BOARD`. `found` begint als lege lijst, en de `for` gaat door `board.items()`, met de naam van elke bestuurder in `name` en de dict met de functie en de aandelen in `entry`; als de voorwaarde na `if` klopt, voegt `found.append(name)` de naam toe. Vervang de `...` door een voorwaarde: `entry["job"]` is `"none"`, en `entry["shares"]` is kleiner dan 1.

        De check roept `independent(C.BOARD)` aan, en dat moet `["Chen", "Haddad", "Lind"]` geven. Daarna `independent({"Ito": {"job": "none", "shares": 0.4}, "Moss": {"job": "CFO", "shares": 0}, "Park": {"job": "none", "shares": 3}})`, dat `["Ito"]` moet geven. Daarna volgen meer gevallen, onder andere met een bestuurder met precies 1 procent, een leeg bestuur, en een bestuur met alleen onafhankelijke bestuurders.
        """),
        L.task("Laat de voorwaarde kloppen voor een bestuurder zonder functie en met minder dan 1 procent van de aandelen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_independent():
    box_independent = L.code_box("independent", lines=7)
    box_independent
    return (box_independent,)


@app.cell(hide_code=True)
def check_independent(box_independent):
    result_independent = L.check("independent", box_independent.value)
    result_independent
    return (result_independent,)


@app.cell(hide_code=True)
def hints_independent():
    L.hints(
        "independent",
        [
            "`entry[\"job\"] == \"none\"` vraagt of de bestuurder geen functie in het bedrijf heeft, en `entry[\"shares\"] < 1` of de bestuurder minder dan 1 procent bezit. Welk woord verbindt de twee, zodat allebei moeten kloppen?",
            "Controleer met de hand met `independent(C.BOARD)`: Chen en Lind hebben geen functie en 0 procent, en Haddad heeft geen functie en 0,2 procent. Rivera en Novak werken in het bedrijf, als CEO en CTO; Okafor en Sato hebben geen functie, met 12 en 2 procent. De check verwacht dus `[\"Chen\", \"Haddad\", \"Lind\"]`.",
            "`        if entry[\"job\"] == \"none\" ___ entry[\"shares\"] < 1:`",
        ],
        why="`entry[\"job\"] == \"none\" and entry[\"shares\"] < 1` houdt een bestuurder over zonder functie en met minder dan 1 procent van de aandelen. De check laat eerst gevallen zien waarin geen bestuurder precies 1 procent bezit, zodat een functie met `entry[\"shares\"] <= 1` pas bij de andere gevallen fout gaat, zoals bij `independent({\"Reyes\": {\"job\": \"none\", \"shares\": 1}, \"Ford\": {\"job\": \"none\", \"shares\": 0.9}})`, waarin Reyes precies 1 procent bezit.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_majority():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een trust krijgt de macht

        `majority(schedule)` geeft het eerste jaar waarin de trust meer dan de helft van de zetels in het bestuur kiest, of `0` als dat nooit gebeurt. `schedule` is een lijst zoals `C.TRUST`. De `for` gaat door `schedule`, met elk tuple uit elkaar gehaald in `year`, `trust` en `seats`; als de voorwaarde klopt, geeft `return year` meteen het jaar. Na de `for` komt `return 0`. Vervang de `...` door een voorwaarde: twee keer `trust` is meer dan `seats`, en zo kiest de trust meer dan de helft van het bestuur.

        De check roept `majority(C.TRUST)` aan, en dat moet `2027` geven. Daarna `majority([(2030, 1, 3), (2031, 2, 3)])`, dat `2031` moet geven. Daarna volgen meer gevallen, onder andere met een trust met precies de helft van een bestuur van vier, een trust met te weinig zetels voor een meerderheid, en een lege lijst.
        """),
        L.task("Laat de voorwaarde kloppen als de trust meer dan de helft van de zetels kiest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_majority():
    box_majority = L.code_box("majority", lines=6)
    box_majority
    return (box_majority,)


@app.cell(hide_code=True)
def check_majority(box_majority):
    result_majority = L.check("majority", box_majority.value)
    result_majority
    return (result_majority,)


@app.cell(hide_code=True)
def hints_majority():
    L.hints(
        "majority",
        [
            "`trust * 2` is twee keer de zetels van de trust, en `seats` bevat de zetels van het hele bestuur. Welke vergelijking vraagt of twee keer de zetels van de trust meer is dan het hele bestuur?",
            "Controleer met de hand met `majority(C.TRUST)`: in 2024 kiest de trust 1 van de 5 zetels, in 2025 2 van de 5, en in 2026 3 van de 7; elke keer is twee keer de zetels van de trust niet meer dan het bestuur. In 2027 kiest de trust 4 van de 7, en 8 is meer dan 7. De check verwacht dus `2027`.",
            "`        if trust * 2 ___ seats:`",
        ],
        why="`trust * 2 > seats` klopt als de trust meer dan de helft van de zetels kiest. De check laat eerst gevallen zien waarin de trust nooit precies de helft van de zetels heeft, zodat een functie met `>=` pas bij de andere gevallen fout gaat, zoals bij `majority([(2030, 2, 4), (2031, 3, 4)])`, waarin de trust in 2030 2 van de 4 zetels kiest: precies de helft, en geen meerderheid.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_catastrophic():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een catastrofaal risico

        SB 53 beschermt personeel met een melding van een catastrofaal risico, en de verzonnen ontwikkelaar wil weten welke zorgpunten van het personeel over een drempel gaan. `catastrophic(concerns)` geeft de namen van de zorgpunten in `concerns` met meer dan 50 mensen met kans op dood of ernstig letsel, of meer dan 1000 miljoen dollar schade. `concerns` is een lijst zoals `C.CONCERNS`. `found` begint als lege lijst, en de `for` gaat door `concerns`, met elk tuple uit elkaar gehaald in `name`, `harmed` en `damage`; als de voorwaarde klopt, voegt `found.append(name)` de naam toe. Vervang de `...` door een voorwaarde: `harmed` is meer dan 50, of `damage` is meer dan 1000.

        De check roept `catastrophic(C.CONCERNS)` aan, en dat moet `["C-2", "C-3", "C-6"]` geven. Daarna `catastrophic([("D-1", 51, 0), ("D-2", 49, 999)])`, dat `["D-1"]` moet geven. Daarna volgen meer gevallen, onder andere met één zorgpunt precies op elke drempel, een lege lijst, en twee zorgpunten voorbij een drempel.
        """),
        L.task("Laat de voorwaarde kloppen als `harmed` meer is dan 50 of `damage` meer dan 1000."),
    ])
    return


@app.cell(hide_code=True)
def exercise_catastrophic():
    box_catastrophic = L.code_box("catastrophic", lines=7)
    box_catastrophic
    return (box_catastrophic,)


@app.cell(hide_code=True)
def check_catastrophic(box_catastrophic):
    result_catastrophic = L.check("catastrophic", box_catastrophic.value)
    result_catastrophic
    return (result_catastrophic,)


@app.cell(hide_code=True)
def hints_catastrophic():
    L.hints(
        "catastrophic",
        [
            "`harmed > 50` vraagt of meer dan 50 mensen in gevaar zijn, en `damage > 1000` of de schade meer is dan 1000 miljoen dollar. Welk woord verbindt de twee, zodat één van de twee genoeg is?",
            "Controleer met de hand met `catastrophic(C.CONCERNS)`: C-2 brengt 120 mensen in gevaar, C-3 een schade van 1500 miljoen, en C-6 allebei, met 60 mensen en 2000 miljoen. C-1, C-4 en C-5 blijven op 50 mensen of minder en 1000 miljoen of minder. De check verwacht dus `[\"C-2\", \"C-3\", \"C-6\"]`.",
            "`        if harmed > 50 ___ damage > 1000:`",
        ],
        why="`harmed > 50 or damage > 1000` houdt een zorgpunt over voorbij minstens één drempel. De check laat eerst gevallen zien waarin geen zorgpunt precies op een drempel ligt, zodat een functie met `>=` pas bij de andere gevallen fout gaat, zoals bij `catastrophic([(\"E-1\", 50, 0), (\"E-2\", 0, 1000)])`, waarin E-1 precies 50 mensen heeft en E-2 precies 1000 miljoen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_foundation():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Op 28 oktober 2025 rondde OpenAI een verandering van de structuur af. De non-profitorganisatie aan het hoofd van OpenAI werd de OpenAI Foundation, en het commerciële bedrijf eronder werd OpenAI Group PBC, een public benefit corporation. Volgens OpenAI heeft de Foundation 26 procent van OpenAI Group, Microsoft ongeveer 27 procent, en huidige en vroegere werknemers en investeerders de overige 47 procent.
    """)
    return


@app.cell(hide_code=True)
def choice_foundation_cell():
    choice_foundation = L.choice(
        "foundation",
        question="Wie benoemt de leden van de raad van bestuur van OpenAI Group PBC?",
        options={
            "microsoft": "Microsoft, als grootste aandeelhouder met ongeveer 27 procent",
            "right": "De OpenAI Foundation, de non-profit, benoemt alle leden",
            "owners": "De aandeelhouders samen, elk naar de grootte van het belang",
            "states": "De Attorneys General van Californië en Delaware, als benoemers van het bestuur van elke public benefit corporation in de eigen staat",
        },
        correct="right",
        why={
            "right": "Goed: de OpenAI Foundation benoemt alle leden van de raad van bestuur van OpenAI Group. Met 26 procent bezit de Foundation minder dan Microsoft, en toch heeft de Foundation het commerciële bedrijf in handen. De macht komt van de keuze van het bestuur, en niet alleen van het grootste bezit. Welke van je drie functies kijkt naar wie de zetels kiest?",
            "microsoft": "Microsoft heeft de meeste aandelen, alleen zijn aandelen niet de enige weg naar de macht. Wie kiest het bestuur van OpenAI Group?",
            "owners": "In een gewoon bedrijf zou dat het gebruikelijke antwoord zijn. Wie kiest het bestuur van OpenAI Group?",
            "states": "De Attorneys General van Californië en Delaware overlegden bijna een jaar met OpenAI voor de verandering, alleen benoemen deze ambtenaren geen besturen. Wie kiest het bestuur van OpenAI Group?",
        },
    )
    choice_foundation
    return (choice_foundation,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) droeg een bestuursorgaan de verantwoording voor het toezicht; hier keek je wie er in zo'n orgaan zit bij een AI-bedrijf, wie het orgaan kiest, en wie van onderop aan de bel kan trekken. Volgens je `independent` zijn drie van de zeven bestuurders van Lumen AI onafhankelijk: Chen, Haddad en Lind, geen meerderheid. Volgens je `majority` kiest de trust in 2027 een meerderheid van het bestuur, een jaar later dan bij het oude bestuur van vijf. Volgens je `catastrophic` gaan drie van de zes zorgpunten over een drempel van SB 53: C-2, C-3 en C-6. De OpenAI Foundation heeft OpenAI Group in handen met minder aandelen dan Microsoft, omdat de Foundation het bestuur benoemt. Hierna volgt op de route van dit domein *Effectbeoordelingen: IAMA, FRIA en DPIA*: van wie er beslist in een AI-bedrijf naar hoe een organisatie de gevolgen van een AI-systeem afweegt voordat het systeem in gebruik gaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_foundation, result_catastrophic, result_independent, result_majority):
    L.wrap_up(result_independent, result_majority, result_catastrophic, choice_foundation)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
