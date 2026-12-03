# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-multilateral. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-multilateral", "nl")
    C = L.checks   # in_none, how_many en spread, de lidstaten van de VN, de zeven initiatieven, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sets():
    quick_sets = L.choice(
        "quick-sets",
        question="Wat gaf `dropped(before, after)`, met `before - after`?",
        options={
            "both": "De namen in allebei de sets",
            "right": "De namen in `before` zonder plek in `after`",
            "newcomers": "De namen in `after` zonder plek in `before`",
            "either": "Elke naam in minstens één van de twee sets, elke naam één keer, van A tot Z",
        },
        correct="right",
        why={
            "right": "Goed: zeven namen van Bletchley ontbraken in Parijs, onder andere de Verenigde Staten en het Verenigd Koninkrijk. Hoe vind je de landen zonder plek op elke lijst?",
            "both": "De namen in allebei de sets komen uit `before & after`. Welke namen houdt `-` over? Zie [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl).",
            "newcomers": "Dat is `after - before`, met de sets omgedraaid. Uit welke set haalt `before - after` de namen? Zie [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl).",
            "either": "Elke naam in minstens één set komt uit <code>before &#124; after</code>. Wat haalt `-` weg? Zie [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl).",
        },
    )
    quick_sets
    return (quick_sets,)


@app.cell(hide_code=True)
def quick_check_declarations():
    quick_declarations = L.choice(
        "quick-declarations",
        question="Wat geldt voor de verklaringen van de vier AI-toppen, van Bletchley Park tot New Delhi?",
        options={
            "council": "Alleen de leden van de Veiligheidsraad van de VN mogen tekenen",
            "right": "Geen enkele verklaring bindt de landen met een handtekening",
            "us": "De Verenigde Staten tekenden alle vier",
            "law": "Elke verklaring is een verdrag, dus moet een land met een handtekening de eigen wetten aanpassen",
        },
        correct="right",
        why={
            "right": "Goed: een handtekening is een belofte om samen te werken, geen wet. Als geen enkele verklaring iemand bindt, wie maakt dan regels voor AI tussen landen?",
            "council": "Tientallen landen tekenden elke verklaring, van Kenia tot Chili. Wie kon er tekenen? Zie [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl).",
            "us": "De Verenigde Staten en het Verenigd Koninkrijk tekenden niet in Parijs. Welke verklaring sloegen de Verenigde Staten over? Zie [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl).",
            "law": "Geen enkele verklaring is een verdrag. Wat belooft een handtekening onder een verklaring? Zie [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl).",
        },
    )
    quick_declarations
    return (quick_declarations,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Wie maakt de regels voor AI in de hele wereld? Niet één orgaan. In [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl) tekende bij elke top een andere groep landen. Naast de toppen heeft de OESO principes, de G7 een gedragscode, UNESCO een aanbeveling, de Afrikaanse Unie een strategie, en de VN een wetenschappelijk panel en een dialoog. Het werk van deze organen overlapt, geen enkel orgaan staat boven de andere, en veel landen doen aan geen enkel orgaan mee. In deze les werk je met de lijsten van wie waar meedoet, als een dict van sets, en tel je welke landen buiten de boot vallen.

    **Een voorbeeld uit het dagelijks leven.** Een kind in een dorp voetbalt bij een club, zwemt in het zwembad en zingt in een koor. De club, het zwembad en het koor hebben elk eigen regels, en sommige regels overlappen, zoals over veiligheid. Niemand maakt regels voor alle drie, en een kind zonder club, zwembad of koor praat over geen van deze regels mee.
    """)
    return


@app.cell(hide_code=True)
def predict_none():
    guess_none = L.guess(
        "none",
        question="In september 2024 bekeek een adviesorgaan van de VN zeven internationale initiatieven over AI buiten de VN, zoals de AI-principes van de OESO en de Bletchley Declaration. Hoeveel van de 193 lidstaten van de VN deden aan geen enkel van de zeven mee? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer 120",
            "ten": "Ongeveer 10",
            "fifty": "Ongeveer 50",
            "all": "Geen enkele: elk land doet aan minstens één initiatief mee, omdat AI alle landen aangaat",
        },
        reveal="**Ongeveer 120: 118.** Het rapport *Governing AI for Humanity* telt 118 landen in geen enkel van de zeven, vooral in het mondiale Zuiden, en 7 in alle zeven: Canada, Frankrijk, Duitsland, Italië, Japan, het Verenigd Koninkrijk en de Verenigde Staten, de landen van de G7. In Oefening 1 tel je het opnieuw met de lijsten van nu.",
    )
    guess_none
    return (guess_none,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Veel organen.** De OESO nam in mei 2019 de AI-principes aan en werkte de principes in mei 2024 bij. Op 3 december 2026 sluiten 47 deelnemers zich aan: de 38 leden van de OESO, 8 andere landen zoals Brazilië, Egypte en Singapore, en de Europese Unie. De G20 baseerde de eigen AI-principes van juni 2019 op deze principes. GPAI, het Global Partnership on AI, begon in juni 2020 met 15 oprichters en ging in juli 2024 samen met de OESO; de lijst van GPAI telt 47 landen en de EU. De G7 startte in mei 2023 het Hiroshima AI Process, en op 30 oktober 2023 verwelkomden de leiders van de G7 richtlijnen en een gedragscode voor ontwikkelaars van geavanceerde AI-systemen. In augustus 2026 telde de Friends Group van dit proces, een vrijwillig verband van landen achter de gedachte van het Hiroshima-proces, in totaal 69 landen en de EU. Op 25 november 2021 namen de 193 lidstaten van UNESCO een aanbeveling over de ethiek van AI aan, met een verbod op AI voor sociale scores en massasurveillance; de Verenigde Staten maakten op 22 juli 2025 bekend dat het land UNESCO opnieuw verlaat, vanaf december 2026.

        **De Verenigde Naties.** In september 2024 schreef het adviesorgaan van de VN over AI in het rapport *Governing AI for Humanity* dat er een tekort is aan mondiaal bestuur van AI. Het orgaan nam zeven initiatieven buiten de VN en telde: 7 landen deden aan alle zeven mee, en 118 aan geen enkel. Volgens het rapport leidt dit tot gaten in vertegenwoordiging, afstemming en uitvoering. De eerste twee aanbevelingen waren een wetenschappelijk panel en een dialoog. De Algemene Vergadering nam op 22 september 2024 het Global Digital Compact aan, als deel van het Pact for the Future, en richtte op 26 augustus 2025 met consensus allebei op: een Independent International Scientific Panel on AI, 40 experts voor drie jaar met één rapport per jaar, en een Global Dialogue on AI Governance, gestart op 25 september 2025, met een eerste sessie in Genève op 6 en 7 juli 2026 en de volgende in New York in 2027. Op 12 februari 2026 benoemde de Algemene Vergadering de 40 experts met 117 stemmen voor en 2 tegen, van de Verenigde Staten en Paraguay; Yoshua Bengio en Maria Ressa zijn de voorzitters van het panel.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een regimecomplex.** Geen enkel orgaan staat boven de andere. Emma Klein en Stewart Patrick van de Carnegie Endowment (maart 2024) noemen zo'n geheel een regimecomplex: een lappendeken van overlappende multilaterale afspraken met verschillende spelers, taken en principes. Volgens de twee onderzoekers heeft zo'n complex geen rangorde en bestaat het uit losse modules: geen enkel deel heeft gezag over een ander. Klimaatverandering, mondiale gezondheid en cyberspace kennen ook een regimecomplex. Een orgaan kan vooruit als een ander vastzit, en de prijs is regels met verschillen, dubbel werk en gaten.

        **De Global Majority.** Aubra Anthony, Lakshmee Sharma en Elina Noor van de Carnegie Endowment (april 2024) gebruiken de term Global Majority voor de demografische meerderheid van de wereldbevolking, en spreken voor landen van het mondiale Zuiden. Volgens de drie onderzoekers geldt het mondiale Zuiden vaak als een markt van gebruikers en consumenten, in plaats van als een gelijke partner bij het maken en besturen van AI. De landen van het mondiale Zuiden vragen op verschillende plekken om een stem. De Afrikaanse Unie telt 55 lidstaten en werd in september 2023 vast lid van de G20; in juli 2024 steunde de Uitvoerende Raad van de Unie in Accra een continentale AI-strategie, met een Afrikaanse blik en ontwikkeling voorop. Het Global Digital Compact vraagt om een evenwichtige en inclusieve aanpak van het bestuur van AI, gericht op risico's, en het VN-panel heeft twee voorzitters, een uit een ontwikkeld land en een uit een ontwikkelingsland.

        **De lijsten in code.** `C.CLUBS` is een dict met zeven initiatieven buiten de VN, dicht bij de keuze van het VN-rapport: `"G7"`, `"G20"`, `"OECD principles"` (de deelnemers aan de AI-principes van de OESO), `"GPAI"`, `"Bletchley"`, `"Seoul"` (de verklaring van de ministers) en `"Hiroshima friends"` (de Friends Group), in deze volgorde. Elke waarde is een frozenset met de namen van de deelnemers, zoals `"Kenya"`, `"European Union"` en `"African Union"`. `C.UN` bevat de 193 lidstaten van de VN, met korte Engelse namen zoals `"South Korea"` en `"Vietnam"`. Het VN-rapport telde de groep achter het AI-verdrag van de Raad van Europa; de course telt in plaats daarvan de Friends Group van Hiroshima.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **regimecomplex** | ree-ZJIEM-kom-pleks | een geheel van organen en afspraken over één onderwerp met overlap, zonder één orgaan bovenaan, zoals de initiatieven over AI | `C.CLUBS` |
        | **Global Majority** | GLOO-bel me-DZJO-ri-tie | de demografische meerderheid van de wereldbevolking; voor landen spreken mensen vaak van het mondiale Zuiden | |
        | `.values()` | VEL-joes | geeft de waarden van een dict, één voor één, zoals de set van elk initiatief | `for members in C.CLUBS.values():` |
        """),
        L.watch_out("Deze les is geen juridisch advies. Aansluiten bij principes of meedoen aan een groep bindt niemand: geen van deze initiatieven is een verdrag. De course las de lijsten op 3 december 2026, en lijsten veranderen: de Verenigde Staten verlaten UNESCO in december 2026, en de pagina's van GPAI noemen 46 of 47 landen; de course volgt de lijst."),
        L.watch_out("Aansluiten bij de AI-principes van de OESO is iets anders dan lid zijn van de OESO: 8 landen sluiten zich aan zonder lidmaatschap. Het VN-rapport telde een land niet mee via alleen de EU of de Afrikaanse Unie; in `C.CLUBS` zijn `\"European Union\"` en `\"African Union\"` eigen namen, buiten `C.UN`."),
        L.watch_out("118 is de telling van het VN-rapport, met een eigen zevental initiatieven en eigen datums. Met de lijsten van de course komt je telling iets anders uit."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je met een dict van sets wie waar meedoet:

    1. Zet de leden van elk initiatief in een set, en de sets in een dict, onder de naam van het initiatief.
    2. Ga met `for members in clubs.values():` langs de sets.
    3. Verzamel alle leden van alle initiatieven in één set met <code>&#124;</code>, vanaf een lege `set()`.
    4. Een land in geen enkel initiatief: in je lijst landen, en niet in deze verzamelde set.
    5. Tellen per land: begin bij 0, en tel 1 op voor elke set met het land.
    6. Tellen hoe vaak elke telling voorkomt: gebruik de telling als key, net als bij het tellen van woorden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in `C.CLUBS`? De cel toont het aantal lidstaten van de VN en het aantal initiatieven, de namen van de initiatieven op volgorde, de grootte van GPAI en of Senegal erin zit, en de leden van de G20 zonder aansluiting bij de principes van de OESO, van A tot Z. Voer de cel uit.
    """)
    return


@app.cell
def example_clubs():
    print(len(C.UN), len(C.CLUBS))
    print(list(C.CLUBS))
    print(len(C.CLUBS["GPAI"]), "Senegal" in C.CLUBS["GPAI"])
    print(sorted(C.CLUBS["G20"] - C.CLUBS["OECD principles"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `list(C.CLUBS)` geeft de keys op volgorde: `['G7', 'G20', 'OECD principles', 'GPAI', 'Bletchley', 'Seoul', 'Hiroshima friends']`. `C.CLUBS["GPAI"]` bevat `48` namen, 47 landen en de Europese Unie, en `"Senegal"` is er een van: `True`. `C.CLUBS["G20"] - C.CLUBS["OECD principles"]` geeft `['African Union', 'China', 'India', 'Indonesia', 'Russia', 'Saudi Arabia', 'South Africa']`: de zes landen uit de eigen opsomming van de OESO, en de Afrikaanse Unie. In Oefening 1 geeft `in_none` de landen in geen enkel initiatief; in Oefening 2 telt `how_many` per land aan hoeveel initiatieven het land meedoet; in Oefening 3 telt `spread` hoeveel landen meedoen aan 0, 1, 2 of meer initiatieven.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_in_none():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie doet nergens mee?

        `in_none(countries, clubs)` geeft de landen in `countries` zonder deelname aan een initiatief in `clubs`. `countries` is een set met namen, zoals `C.UN`, en `clubs` een dict met sets, zoals `C.CLUBS`. `inside` begint als een lege `set()`, en de loop gaat langs `clubs.values()`, de sets van `clubs`, één `members` per keer, en voegt de namen toe aan `inside`. Vervang de `...` door een expressie met de landen van `countries` zonder plek in `inside` als uitkomst.

        De check roept `in_none({"Bolivia", "Kenya", "Morocco", "Nepal"}, C.CLUBS)` aan, en dat moet `{"Bolivia", "Nepal"}` geven. Daarna `in_none({"Cuba", "India", "Vietnam"}, C.CLUBS)`, dat `{"Cuba"}` moet geven. Daarna volgen meer gevallen, onder andere met heel `C.UN`, een dict zonder initiatieven, en kleine dicts met een paar landen.
        """),
        L.task("Laat `in_none` de landen van `countries` zonder plek in `inside` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_none():
    box_in_none = L.code_box("in_none", lines=6)
    box_in_none
    return (box_in_none,)


@app.cell(hide_code=True)
def check_in_none(box_in_none):
    result_in_none = L.check("in_none", box_in_none.value)
    result_in_none
    return (result_in_none,)


@app.cell(hide_code=True)
def hints_in_none():
    L.hints(
        "in_none",
        [
            "Na de loop bevat `inside` elke naam in minstens één initiatief, en `countries` de landen om naar te kijken. Welk teken haalt de namen van de ene set uit de andere weg?",
            "Controleer met de hand met `in_none({\"Cuba\", \"India\", \"Vietnam\"}, C.CLUBS)`: India doet mee aan vijf initiatieven en Vietnam aan de Friends Group van Hiroshima, en Cuba aan geen enkel. De check verwacht dus `{\"Cuba\"}`.",
            "`    return countries ___ inside`",
        ],
        why="`countries - inside` houdt de landen over zonder plek in een set van `clubs`. De check laat eerst gevallen zien waarin elk land met een initiatief in de Friends Group van Hiroshima zit, de laatste set van `C.CLUBS`, zodat een functie met `members`, na de loop nog steeds deze laatste set, pas bij de andere gevallen fout gaat, zoals bij `in_none(C.UN, C.CLUBS)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_how_many():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Aan hoeveel?

        `how_many(countries, clubs)` geeft een dict met een telling voor elk land in `countries`: aan hoeveel initiatieven van `clubs` het land meedoet. Voor elk `country` begint `counts[country]` bij 0, en de binnenste loop gaat langs `clubs.values()`, één `members` per keer; als de voorwaarde na `if` klopt, gaat de telling met 1 omhoog. Vervang de `...` door deze voorwaarde: `country` is een van de namen in `members`.

        De check roept `how_many({"Nepal", "Thailand"}, C.CLUBS)` aan, en dat moet `{"Nepal": 0, "Thailand": 1}` geven. Daarna `how_many({"Haiti", "Kazakhstan", "Uzbekistan"}, C.CLUBS)`, dat `{"Haiti": 0, "Kazakhstan": 1, "Uzbekistan": 1}` moet geven. Daarna volgen meer gevallen, onder andere met heel `C.UN`, China en India, en de EU en de Afrikaanse Unie.
        """),
        L.task("Laat de voorwaarde kloppen als `country` een van de namen in `members` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_how_many():
    box_how_many = L.code_box("how_many", lines=9)
    box_how_many
    return (box_how_many,)


@app.cell(hide_code=True)
def check_how_many(box_how_many):
    result_how_many = L.check("how_many", box_how_many.value)
    result_how_many
    return (result_how_many,)


@app.cell(hide_code=True)
def hints_how_many():
    L.hints(
        "how_many",
        [
            "De voorwaarde vraagt of `country` een van de namen in de set `members` is. Welk keyword vraagt of een waarde in een set zit, zoals bij `\"Senegal\"` en GPAI in het uitgewerkte voorbeeld?",
            "Controleer met de hand met `how_many({\"Nepal\", \"Thailand\"}, C.CLUBS)`: Thailand doet alleen mee aan de Friends Group van Hiroshima, en Nepal aan geen enkel van de zeven initiatieven. De check verwacht dus `{\"Nepal\": 0, \"Thailand\": 1}`.",
            "`            if country ___ members:`",
        ],
        why="`country in members` is `True` voor elke set met het land, en elke keer gaat de telling met 1 omhoog. De check laat eerst gevallen zien waarin elk land aan hooguit één initiatief meedoet, zodat een functie met een telling van 1 in plaats van 1 erbij pas bij de andere gevallen fout gaat, zoals bij `how_many({\"China\", \"India\"}, C.CLUBS)`, met India in vijf initiatieven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_spread():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De spreiding

        `spread(counts)` maakt van een dict met tellingen, zoals de uitkomst van `how_many`, een dict met balken: voor elk aantal initiatieven, hoeveel landen dit aantal hebben. `bars` begint leeg, en de loop gaat langs `counts.values()`, de tellingen, één `number` per keer. Is `number` al een key van `bars`, dan moet de waarde met 1 omhoog; zo niet, dan krijgt de key de waarde 1. Vervang de `...` door de nieuwe waarde van `bars[number]`. `C.COUNTS` bevat de tellingen van alle 193 lidstaten, als uitkomst van `how_many(C.UN, C.CLUBS)`.

        De check roept `spread({"Bolivia": 0, "Cuba": 0, "India": 5})` aan, en dat moet `{0: 2, 5: 1}` geven. Daarna `spread({"Egypt": 3, "Kenya": 3, "Morocco": 1})`, dat `{3: 2, 1: 1}` moet geven. Daarna volgen meer gevallen, onder andere met `C.COUNTS` en een lege dict.
        """),
        L.task("Laat `bars[number]` met 1 omhooggaan bij elke herhaling van `number`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spread():
    box_spread = L.code_box("spread", lines=9)
    box_spread
    return (box_spread,)


@app.cell(hide_code=True)
def check_spread(box_spread):
    result_spread = L.check("spread", box_spread.value)
    result_spread
    return (result_spread,)


@app.cell(hide_code=True)
def hints_spread():
    L.hints(
        "spread",
        [
            "`bars[number]` bevat hoeveel landen dit `number` tot nu toe hadden. Wat moet er staan na één land meer?",
            "Controleer met de hand met `spread({\"Egypt\": 3, \"Kenya\": 3, \"Morocco\": 1})`: het getal 3 komt twee keer voor, en het getal 1 één keer. De check verwacht dus `{3: 2, 1: 1}`.",
            "`            bars[number] = bars[number] ___ 1`",
        ],
        why="`bars[number] + 1` telt één land meer voor dit getal, net als bij het tellen van woorden in een dict. De check laat eerst gevallen zien waarin elk getal hooguit twee keer voorkomt, zodat een functie met een vaste 2 in plaats van 1 erbij pas bij de andere gevallen fout gaat, zoals bij `spread(C.COUNTS)`, met 119 landen op 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_regime():
    mo.md(r"""
    ### Oefening 4. Wie heeft de leiding?

    De OESO, de G7, de Afrikaanse Unie en de VN werken elk aan regels voor AI, en sommige landen doen aan alle vier mee.
    """)
    return


@app.cell(hide_code=True)
def choice_regime_cell():
    choice_regime = L.choice(
        "regime",
        question="Welk van deze organen kan een besluit van de andere opzijzetten?",
        options={
            "un": "De VN, omdat alle 193 lidstaten erin zitten",
            "g7": "De G7, omdat de grootste AI-bedrijven in de G7-landen zitten",
            "right": "Geen enkel: elk orgaan dekt een deel, en geen enkel heeft gezag over een ander",
            "oecd": "De OESO, omdat de principes van de OESO er het eerst waren, in 2019, en de G20 de eigen principes erop baseerde",
        },
        correct="right",
        why={
            "right": "Goed: zo vormt het geheel een regimecomplex, zonder rangorde en in losse delen. Wat betekent dit voor de 119 landen zonder deelname aan een van de zeven?",
            "un": "De Algemene Vergadering kan een panel en een dialoog oprichten, en de resoluties over AI binden geen enkel lid. Wie moet akkoord gaan voordat een regel van de VN voor AI geldt?",
            "g7": "De G7 schreef een gedragscode, en organisaties volgen de code uit eigen beweging. Kunnen 7 landen regels maken voor de andere 186?",
            "oecd": "Als eerste komen geeft geen gezag: de G20 koos zelf voor de principes van de OESO. Kan een deelnemer de principes naast zich neerleggen?",
        },
    )
    choice_regime
    return (choice_regime,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-toppen en rode lijnen](/course/open/gov-ai-summits?lang=nl) bevatten sets wie welke verklaring tekende. Hier bevat een dict van sets wie aan welk initiatief meedoet. Volgens je `in_none` doen 119 van de 193 lidstaten van de VN mee aan geen enkel van de zeven initiatieven in `C.CLUBS`, dicht bij de 118 van het VN-rapport met een eigen zevental. Volgens je `how_many` en `spread` doen 7 landen mee aan alle zeven, de landen van de G7, en 27 aan drie. Geen enkel orgaan staat boven de andere, en zo is AI-governance een regimecomplex, met de landen van de Global Majority op zoek naar een stem. In *Waarom trainen miljoenen kost* reken je uit wat het trainen van een groot model kost; daarna zie je hoe landen AI proberen te besturen via de chips waarop AI draait.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_regime, result_how_many, result_in_none, result_spread):
    L.wrap_up(result_in_none, result_how_many, result_spread, choice_regime)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
