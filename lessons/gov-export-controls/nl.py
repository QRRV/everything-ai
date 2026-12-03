# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-export-controls. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-export-controls", "nl")
    C = L.checks   # tpp, under en aggregate, de chips, de grenzen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_flop():
    quick_flop = L.choice(
        "quick-flop",
        question="Wat gaf `training_flop(C.DEEPSEEK, C.RATE)`?",
        options={
            "hours": "2.788.000 GPU-uren: de drie delen opgeteld",
            "right": "Ongeveer 3,4 × 10²⁴ FLOP: de GPU-uren van alle drie de delen, keer 3600, keer het tempo",
            "last": "Alleen de FLOPs van het laatste deel, de 5000 GPU-uren post-training",
            "rules": "Een lijst met de regels met een grens onder de compute van DeepSeek-V3: een lege lijst, want 3,4 × 10²⁴ zit onder allebei de grenzen",
        },
        correct="right",
        why={
            "right": "Goed: de compute van een training is het aantal GPU-uren, keer 3600, keer het werk van elke GPU per seconde. Wat zou een regel tellen om de ene chip van de andere te onderscheiden?",
            "hours": "Het optellen van de GPU-uren was alleen een deel van het werk. Waarmee vermenigvuldigde `training_flop` de uren? Zie [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl).",
            "last": "Een functie zonder `total` houdt alleen het laatste deel over, en de goede functie telt alle drie de delen op. Wat houdt `total + hours * 3600 * rate` vast? Zie [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl).",
            "rules": "De regels over de grens kwamen uit `rules_crossed`. Wat voor waarde gaf `training_flop` terug? Zie [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl).",
        },
    )
    quick_flop
    return (quick_flop,)


@app.cell(hide_code=True)
def quick_check_above():
    quick_above = L.choice(
        "quick-above",
        question="Wat gaf `above(C.MODELS, 1e25)`?",
        options={
            "below": "De zes modellen onder de grens, van BERT-Large tot Llama 3.1 70B",
            "right": "`{\"Llama 3.1 405B\"}`: als enige van de zeven boven 10²⁵",
            "all": "Alle zeven modellen",
            "count": "Het getal 1: hoeveel van de zeven modellen meer trainingscompute hebben dan 10²⁵ FLOP, als int",
        },
        correct="right",
        why={
            "right": "Goed: één grens, één getal per model, en een set met de namen erboven. Kan een grens voor chips op dezelfde manier werken?",
            "below": "De modellen onder de grens laat een regel met rust. Welke kant van de grens houdt `flop > threshold` over? Zie [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl).",
            "all": "De meeste van de zeven kostten veel minder dan 10²⁵ FLOP. Welk model ging over de grens van de AI Act? Zie [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl).",
            "count": "`above` zette namen in een `set()` zonder te tellen. Wat verzamelde `names.add(name)`? Zie [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl).",
        },
    )
    quick_above
    return (quick_above,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl) zag je waarom compute een drukmiddel is: chips zijn dingen, gemaakt op weinig plekken, en je kunt chips tellen. Een drukmiddel werkt pas als iemand het gebruikt. Sinds oktober 2022 doen de Verenigde Staten dat met exportcontroles. Een bedrijf heeft een vergunning nodig voor de verkoop van de meest geavanceerde AI-chips aan China, en voor de machines om deze chips te maken, en krijgt er meestal geen. Zo'n regel heeft één getal per chip nodig, en een grens. Chipmakers ontwerpen dan chips net onder de grens, en de regel schuift op. In deze les reken je dit getal uit voor echte chips. Je ziet hoe ver chips onder een grens blijven, en telt het getal op voor een heel datacenter.

    **Een voorbeeld uit het dagelijks leven.** Een pakketdienst rekent een hogere prijs vanaf 2 kilo. Winkels pakken een pakket al snel in tot 1,95 kilo, net onder de grens. De dienst kan de grens verlagen, of ook iets anders gaan meten, zoals de grootte van een pakket. Chipmakers en de regels voor chips spelen hetzelfde spel, met de total processing performance in de rol van het aantal kilo's.
    """)
    return


@app.cell(hide_code=True)
def predict_h20():
    guess_h20 = L.guess(
        "h20",
        question="In oktober 2022 trokken de Verenigde Staten de grens voor AI-chips bij een total processing performance van 4800. In 2024 bracht Nvidia de H20 uit voor China. Waar ligt de H20, denk je? Antwoord voordat je verder leest.",
        options={
            "right": "Op ongeveer de helft van de grens: rond 2400",
            "just": "Net onder de grens: rond 4700",
            "tenth": "Ver eronder: rond 500",
            "above": "Boven de grens: Nvidia verkoopt de chip met een vergunning, net als de andere chips van het bedrijf",
        },
        reveal="**Op ongeveer de helft: 2368.** Volgens de getallen van Tom's Hardware uit februari 2024 doet de H20 per seconde 148 biljoen rekenstappen met 16 bits, en 296 biljoen met 8 bits: 148 × 16 en 296 × 8 geven allebei 2368. Dat ligt ook net onder 2400, waar sinds november 2023 een van de grenzen voor een melding begint. Zo'n chip ontstaat niet toevallig: volgens CSET ontwikkelden chipontwerpers legaal chips onder de grenzen van de controle. In Oefening 1 reken je dit getal zelf uit.",
    )
    guess_h20
    return (guess_h20,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Exportcontroles.** Een exportcontrole is een regel met een vergunningsplicht voor de verkoop van bepaalde goederen of technologie aan het buitenland, of een verbod op deze verkoop. In de Verenigde Staten houdt BIS, de dienst voor exportcontrole van het Amerikaanse ministerie van Handel, de lijst met gecontroleerde goederen bij. Op 7 oktober 2022 kondigde BIS regels aan om China minder kans te geven op geavanceerde chips. De regels gingen ook over de machines om geavanceerde chips te maken. Het doel volgens BIS: voorkomen dat China zulke chips gebruikt voor geavanceerde militaire systemen, waaronder massavernietigingswapens. De controles op chips gingen in op 21 oktober 2022.

        **Eén getal per chip.** Een regel heeft een maat nodig, na te rekenen door iedereen: de total processing performance, kortweg TPP. De regel definieert de TPP als 2 × MacTOPS × de bitlengte van de rekenstap. MacTOPS telt hoeveel biljoen multiply-accumulate-stappen een chip per seconde hooguit kan doen: een vermenigvuldiging gevolgd door een optelling, de meest voorkomende rekenstap in een neural network. Een datasheet telt een multiply-accumulate als twee rekenstappen, dus is 2 × MacTOPS gewoon het aantal biljoen rekenstappen per seconde op een datasheet. De bitlengte is het aantal bits van elk getal in de rekenstap: 32 voor een float32, 16 of 8 voor de kleinere formaten van AI-chips. Een chip met twee keer zoveel rekenstappen met 8 bits als met 16 bits krijgt voor allebei dezelfde TPP. Een chip kan met meerdere bitlengtes werken, en de regel neemt de hoogste TPP daarvan. De regel telt dichte getallen (dense): sommige datasheets geven getallen met sparsity, een truc om de helft van de vermenigvuldigingen over te slaan, en deze getallen zijn twee keer zo groot.

        **Grenzen en omwegen.** In 2022 viel een chip onder de controle vanaf een TPP van 4800, als de chip ook een bepaalde snelheid van de verbindingen tussen chips haalde: de interconnect bandwidth. Nvidia maakte toen versies van de chips met tragere verbindingen: de A800, met NVLink op 400 GB/s, en de H800, een H100 met ongeveer gehalveerde verbindingen. Volgens CSET ontwikkelden chipontwerpers legaal chips onder de grenzen van de controle. Op 17 oktober 2023 kondigde BIS een update aan, van kracht sinds 17 november 2023. De update haalde de interconnect bandwidth uit de regel, en zo viel de A800, met een TPP van 4992, voortaan onder de regel. Ook kwam er een tweede maat bij: de performance density, de TPP gedeeld door de oppervlakte van de chip in vierkante millimeters. Volgens BIS moet deze maat toekomstige omwegen voorkomen. Sinds 17 november 2023 valt een chip onder de controle bij een TPP van 4800 of meer, of bij een TPP van 1600 of meer en een performance density van 5,92 of meer. Voor sommige chips net onder deze grenzen is een melding nodig.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Bereik in het buitenland.** De regels van de Verenigde Staten reiken ook tot goederen gemaakt buiten de Verenigde Staten. De Entity List noemt bedrijven en organisaties met een vergunningsplicht voor bijna alles onder de Amerikaanse exportregels; de regels van 2022 golden voor 28 bedrijven en organisaties uit China op de Entity List. Een foreign direct product rule brengt een product uit het buitenland onder Amerikaanse regels, als het product gemaakt is met bepaalde Amerikaanse technologie, software of gereedschappen. De regels van 2022 brachten twee nieuwe regels van deze soort, en volgens BIS breidde het pakket het bereik van de Amerikaanse exportregels (de EAR) uit naar bepaalde geavanceerde computerproducten uit het buitenland.

        **Nederland en Japan.** Veel machines om chips te maken komen niet uit de Verenigde Staten, zoals de machines van ASML in Veldhoven. Nederland heeft sinds 1 september 2023 een nationale exportcontrolemaatregel voor geavanceerde machines om chips te maken. Vanaf 7 september 2024 valt een groter deel van de DUV-lithografiemachines (diep-ultraviolet) onder de maatregel, en vanaf 1 april 2025 ook bepaalde meet- en inspectieapparatuur. De maatregel geldt voor export naar elke bestemming buiten de EU. Volgens de regering beoordeelt de overheid elke aanvraag per geval: de maatregel is geen exportverbod. Vanaf 23 juli 2023 legde het Japanse ministerie METI exportregels op voor 23 soorten geavanceerde apparatuur om halfgeleiders te maken; export naar China heeft een specifieke vergunning nodig.

        **De regels blijven schuiven.** Op 15 januari 2025 publiceerde BIS de AI Diffusion Rule, met een indeling van de landen van de wereld in groepen (tiers), elk met eigen regels voor het krijgen van geavanceerde chips. De regel zou gelden vanaf 15 mei 2025, maar op 13 mei 2025 kondigde het ministerie van Handel de intrekking aan. Sinds 15 januari 2026 beoordeelt BIS vergunningen voor China en Macau per geval, in plaats van met een vermoeden van weigering, voor de Nvidia H200 en gelijkwaardige chips: chips met een TPP onder 21.000 en een geheugenbandbreedte onder 6500 GB/s. Hooguit de helft van het totaal van zo'n product mag naar China en Macau, en een onafhankelijk lab test elke zending. Sinds 19 november 2026 geldt een interim final rule, met een formele intrekking van de AI Diffusion Rule en de tiers. De regel kijkt ook naar hele datacenters: geen geavanceerde chips naar een datacenter met toegang tot meer dan 12 miljoen aggregate TPP voor bedrijven met een hoofdkantoor in China, een ander land van Country Group D:5, of Macau. Aggregate TPP is de som van de TPP van alle chips in het datacenter. Ook vijf andere landen hebben voortaan een vergunning nodig: Indonesië, Maleisië, Singapore, Thailand en Brazilië.

        **De getallen in code.** `C.FORMATS` is een dict met vijf chips. Voor elke chip bevat de dict een tweede dict, met een bitlengte als key en het aantal biljoen dichte rekenstappen per seconde bij deze bitlengte als waarde, zoals de makers of anderen deze getallen publiceerden; de course halveerde de getallen met sparsity van Nvidia. `C.FORMATS["H20"]` is `{8: 296, 16: 148, 64: 1}`. `C.TPPS` bevat de TPP van elke chip, berekend door de course uit deze getallen. `C.LINE` is `4800`, `C.H200_LINE` is `21000`, en `C.SITE` is `12000000`, de aggregate TPP van de regel voor datacenters van november 2026.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **exportcontrole** | eks-port-kon-TRO-le | een regel met een vergunningsplicht of een verbod voor de verkoop van bepaalde goederen of technologie aan het buitenland | `C.LINE` |
        | **total processing performance** (TPP) | TOO-tul PRO-ses-sing pur-FOOR-muns | 2 × MacTOPS × de bitlengte: het aantal biljoen rekenstappen per seconde van een chip keer het aantal bits van elk getal, de hoogste over alle bitlengtes | `C.TPPS` |
        | **bitlengte** | BIT-leng-te | het aantal bits van elk getal in een rekenstap, zoals 8, 16 of 32 | de keys van `C.FORMATS["H20"]` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De course las de regels zoals de regels op 3 december 2026 waren. Exportcontroles op chips veranderen vaak, soms binnen een paar maanden, en een vergunning hangt ook af van de koper, het land en het gebruik."),
        L.watch_out("Een foreign direct product rule heeft niets te maken met de productregel voor afgeleiden in de wiskunde: product betekent hier een gemaakt voorwerp."),
        L.watch_out("TPP is een maat van de regels, geen maat voor de snelheid van een training: geheugen, de verbindingen tussen chips en de software tellen ook mee. De H20 heeft een veel kleinere TPP dan de H100, maar meer geheugenbandbreedte: 4,0 TB/s tegen 3,35 TB/s."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo houd je chips tegen een grens:

    1. Zoek het aantal rekenstappen per seconde van een chip bij elke bitlengte op, in een datasheet. Neem de dichte getallen: halveer een getal met sparsity.
    2. Vermenigvuldig elk getal met de bitlengte.
    3. Houd de hoogste over: dat is de TPP van de chip.
    4. Vergelijk de TPP met de grens, zoals 4800: vanaf de grens valt een chip onder de controle. Een chip met minder blijft eronder, met de grens min de TPP.
    5. Voor een groep chips, zoals een datacenter: vermenigvuldig de TPP van elke soort chip met het aantal, en tel alles op. Dat is de aggregate TPP.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat staat er in `C.FORMATS` en `C.TPPS`? De cel laat de getallen van de H100 zien, de TPP bij de drie bitlengtes, de TPP van alle vijf de chips, de grenzen `C.LINE`, `C.H200_LINE` en `C.SITE`, en of de H20 onder de grens van 4800 blijft. Voer de cel uit.
    """)
    return


@app.cell
def example_formats():
    print(C.FORMATS["H100"])
    print(1979 * 8, 989.5 * 16, 67 * 64)
    print(C.TPPS)
    print(C.LINE, C.H200_LINE, C.SITE)
    print(C.TPPS["H20"] < C.LINE)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De H100 doet per seconde `1979` biljoen rekenstappen met 8 bits, `989.5` biljoen met 16 bits en `67` biljoen met 64 bits. Keer de bitlengtes geeft dat `15832`, `15832.0` en `4288`: Python schrijft een float met `.0`. De hoogste is 15.832, de TPP van de H100, meer dan drie keer de grens. `C.TPPS` bevat `{'A800': 4992, 'H20': 2368, 'H100': 15832, 'H200': 15832, 'MI325X': 20880}`, de grenzen zijn `4800 21000 12000000`, en `True` zegt dat de H20 onder 4800 blijft. In Oefening 1 rekent `tpp` de TPP van een chip uit; in Oefening 2 geeft `under` hoe ver chips onder een grens blijven; in Oefening 3 telt `aggregate` de TPP van een datacenter op.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_tpp():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén getal per chip

        `tpp(formats)` geeft de total processing performance van een chip. `formats` is een dict zoals `C.FORMATS["H20"]`, met een bitlengte als key en het aantal biljoen rekenstappen per seconde bij deze bitlengte als waarde. `best` begint bij 0, en de loop gaat door `formats.items()`, één `bits` en `tera_ops` per keer; als `value` groter is dan `best`, wordt `best` gelijk aan `value`. Vervang de `...` door de waarde van `value`: het aantal biljoen rekenstappen per seconde keer de bitlengte.

        De check roept `tpp(C.FORMATS["H20"])` aan, en dat moet `2368` geven. Daarna `tpp(C.FORMATS["MI325X"])`, dat `20880` moet geven. Daarna volgen meer gevallen, onder andere met de H100, een lege dict, en een verzonnen chip zonder rekenstappen met 8 bits.
        """),
        L.task("Maak van `value` de TPP bij deze bitlengte."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tpp():
    box_tpp = L.code_box("tpp", lines=8)
    box_tpp
    return (box_tpp,)


@app.cell(hide_code=True)
def check_tpp(box_tpp):
    result_tpp = L.check("tpp", box_tpp.value)
    result_tpp
    return (result_tpp,)


@app.cell(hide_code=True)
def hints_tpp():
    L.hints(
        "tpp",
        [
            "`value` is de TPP bij één bitlengte. `tera_ops` is het aantal biljoen rekenstappen per seconde, en `bits` de bitlengte van elk getal, en de regel vermenigvuldigt de twee. Welk teken vermenigvuldigt in Python?",
            "Controleer met de hand met `tpp(C.FORMATS[\"H20\"])`: 296 × 8 is 2368, 148 × 16 is ook 2368, en 1 × 64 is slechts 64. De check verwacht dus `2368`.",
            "`        value = tera_ops ___ bits`",
        ],
        why="`tera_ops * bits` geeft de TPP bij één bitlengte, en de `if` houdt de hoogste over. De check laat eerst gevallen zien waarin de hoogste TPP uit rekenstappen met 8 bits komt, zodat een functie met een vaste 8 pas bij de andere gevallen fout gaat, zoals bij `tpp({16: 300, 32: 100})`, een verzonnen chip zonder rekenstappen met 8 bits.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_under():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Net onder de grens

        `under(tpps, line)` geeft voor elke chip onder `line` hoe ver de chip onder de grens blijft. `tpps` is een dict zoals `C.TPPS`, met de naam van een chip als key en de TPP als waarde. `room` begint als een lege dict, en de loop gaat door `tpps.items()`, één `name` en `value` per keer; als de voorwaarde na `if` klopt, slaat `room[name] = line - value` op hoe ver de chip onder de grens blijft. Vervang de `...` door deze voorwaarde: `value` is kleiner dan `line`. Een chip met precies de grens valt onder de controle en blijft niet onder de grens.

        De check roept `under(C.TPPS, 4800)` aan, en dat moet `{"H20": 2432}` geven. Daarna `under(C.TPPS, 21000)`, dat `{"A800": 16008, "H20": 18632, "H100": 5168, "H200": 5168, "MI325X": 120}` moet geven. Daarna volgen meer gevallen, onder andere met een chip met precies de grens, een grens van 1600, en een lege dict.
        """),
        L.task("Laat de voorwaarde kloppen als `value` kleiner is dan `line`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_under():
    box_under = L.code_box("under", lines=7)
    box_under
    return (box_under,)


@app.cell(hide_code=True)
def check_under(box_under):
    result_under = L.check("under", box_under.value)
    result_under
    return (result_under,)


@app.cell(hide_code=True)
def hints_under():
    L.hints(
        "under",
        [
            "De voorwaarde vergelijkt twee getallen: `value`, de TPP van één chip, en `line`. Welk teken vraagt of het eerste kleiner is dan het tweede, net als in de laatste regel van het uitgewerkte voorbeeld?",
            "Controleer met de hand met `under(C.TPPS, 4800)`: van de vijf chips heeft alleen de H20 minder dan 4800, met 2368, en 4800 - 2368 is 2432. De check verwacht dus `{\"H20\": 2432}`.",
            "`        if value ___ line:`",
        ],
        why="`value < line` klopt voor elke chip met minder dan de grens; een chip met precies de grens valt onder de regel. De check laat eerst gevallen zien waarin geen enkele chip precies op de grens zit, zodat een functie met `<=` pas bij de andere gevallen fout gaat, zoals bij `under({\"A\": 4800, \"B\": 4000}, 4800)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_aggregate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een heel datacenter

        `aggregate(counts, tpps)` geeft de aggregate TPP van een groep chips: de som van de TPP van alle chips in de groep. `counts` is een dict met de naam van een chip als key en het aantal van deze chip als waarde, zoals `{"H100": 1000}`; `tpps` is een dict zoals `C.TPPS`. `total` begint bij 0, en de loop gaat door `counts.items()`, één `name` en `count` per keer. Vervang de `...` door de bijdrage van deze soort chip: `count` chips, elk met de TPP `tpps[name]`.

        De check roept `aggregate({"H100": 1, "H20": 1}, C.TPPS)` aan, en dat moet `18200` geven. Daarna `aggregate({"MI325X": 1}, C.TPPS)`, dat `20880` moet geven. Daarna volgen meer gevallen, onder andere met 1000 H100-chips, een mix van H200- en H20-chips, en een lege dict.
        """),
        L.task("Laat `total` groeien met de TPP van alle chips van deze soort."),
    ])
    return


@app.cell(hide_code=True)
def exercise_aggregate():
    box_aggregate = L.code_box("aggregate", lines=6)
    box_aggregate
    return (box_aggregate,)


@app.cell(hide_code=True)
def check_aggregate(box_aggregate):
    result_aggregate = L.check("aggregate", box_aggregate.value)
    result_aggregate
    return (result_aggregate,)


@app.cell(hide_code=True)
def hints_aggregate():
    L.hints(
        "aggregate",
        [
            "`count` zegt hoeveel chips van deze soort er zijn, en `tpps[name]` geeft de TPP van één chip. Wat voegen `count` chips samen toe aan `total`?",
            "Controleer met de hand met `aggregate({\"H100\": 1000}, C.TPPS)`: één H100 heeft een TPP van 15.832, en 1000 H100-chips samen 15.832.000. De check verwacht dus `15832000`.",
            "`        total = total + count ___ tpps[name]`",
        ],
        why="`count * tpps[name]` geeft de TPP van alle chips van één soort. De check laat eerst gevallen zien waarin elke soort chip één keer voorkomt, zodat een functie met alleen `tpps[name]` pas bij de andere gevallen fout gaat, zoals bij `aggregate({\"H100\": 1000}, C.TPPS)`, waar 1000 chips als één chip zouden tellen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reach():
    mo.md(r"""
    ### Oefening 4. Regels met bereik in het buitenland

    Een Amerikaanse regel kan een fabriek in een ander land niet zomaar bevelen geven, en toch reiken de regels van 2022 tot chips gemaakt in het buitenland.
    """)
    return


@app.cell(hide_code=True)
def choice_reach_cell():
    choice_reach = L.choice(
        "reach",
        question="Hoe reiken de Amerikaanse regels van 2022 tot chips gemaakt buiten de Verenigde Staten?",
        options={
            "own": "De Verenigde Staten bezitten de chipfabrieken in andere landen",
            "right": "Via foreign direct product rules: een chip uit het buitenland met Amerikaanse technologie of gereedschappen valt onder Amerikaanse regels",
            "pact": "Elk land tekende een verdrag om de Amerikaanse regels voor handel te volgen",
            "list": "Via de Entity List, een lijst met elke chip zonder toestemming voor export naar China, waar de chip ook gemaakt wordt, met de TPP en de maker",
        },
        correct="right",
        why={
            "right": "Goed: met zo'n regel neemt Amerikaanse technologie Amerikaanse regels mee, in de chips gemaakt met deze technologie. Wat betekent dit voor een fabriek in het buitenland met Amerikaanse gereedschappen?",
            "own": "Een land heeft geen eigen fabriek nodig om regels voor de fabriek te stellen. Wat gebruiken fabrieken in het buitenland uit de Verenigde Staten?",
            "pact": "Zo'n verdrag bestaat niet; Nederland en Japan maakten eigen maatregelen. Wat gebruiken fabrieken in het buitenland uit de Verenigde Staten?",
            "list": "De Entity List noemt bedrijven en organisaties, geen chips. Hoe bereiken Amerikaanse regels een chip uit een fabriek in het buitenland met Amerikaanse technologie?",
        },
    )
    choice_reach
    return (choice_reach,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Chips als drukmiddel: governance van rekenkracht](/course/open/gov-chips-as-leverage?lang=nl) trokken regels een grens bij de compute van een training; hier trekken exportcontroles een grens bij de rekenkracht van een chip. Volgens je `tpp` heeft de H20 een TPP van 2368, ongeveer de helft van de grens van 4800, en de MI325X 20.880. Volgens je `under` blijft van `C.TPPS` alleen de H20 onder 4800, en blijven alle vijf onder de 21.000 van de regel voor de H200 van januari 2026, de MI325X met slechts 120. Volgens je `aggregate` heeft een datacenter met 1000 H100-chips een aggregate TPP van 15.832.000, boven de 12 miljoen van de regel van november 2026. Een grens op één getal lokt chips net onder de grens uit, en zo blijven de regels schuiven. Hierna volgt op de route van dit domein *Meer dan een model: wat een ML-systeem is*: een model heeft veel meer nodig dan chips voordat het model werkt voor de gebruikers.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_reach, result_aggregate, result_tpp, result_under):
    L.wrap_up(result_tpp, result_under, result_aggregate, choice_reach)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
