# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-exposure-and-starters. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-exposure-and-starters", "nl")
    C = L.checks   # exposure, rank_of en gap, de verzonnen taken, risico's en veranderingen in banen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Net als stoom en elektriciteit? AI als general-purpose technology](/course/open/soc-general-purpose-technology?lang=nl) en [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gpt():
    quick_gpt = L.choice(
        "quick-gpt",
        question="Een verzonnen bedrijf reorganiseert rond een nieuwe technologie. De gemeten productiviteit zakt eerst, en stijgt een paar jaar later tot boven het oude niveau. Hoe heet deze vorm?",
        options={
            "paradox": "De Solow-paradox, want de productiviteit zakt",
            "right": "De productiviteits-J-curve: eerst verborgen investeringen, later de opbrengst",
            "failure": "Een teken van een mislukte technologie",
            "gpt": "Een general-purpose technology, want elke technologie met eerst een lagere en daarna een hogere productiviteit is er per definitie een",
        },
        correct="right",
        why={
            "right": "Goed: zolang het bedrijf werk steekt in reorganiseren en opleiden, blijft de gemeten productie achter; zodra deze investeringen iets opleveren, stijgt de productie sneller. Welke bedrijven of banen merken een nieuwe technologie het eerst?",
            "paradox": "De Solow-paradox gaat over een hele economie: een technologie is overal, en toch groeit de productiviteit traag. Welke naam past bij een dip en daarna een stijging in één bedrijf? Zie [Net als stoom en elektriciteit? AI als general-purpose technology](/course/open/soc-general-purpose-technology?lang=nl).",
            "failure": "De productiviteit stijgt tot boven het oude niveau, dus was de dip niet het einde. Wat kan de dip geweest zijn? Zie [Net als stoom en elektriciteit? AI als general-purpose technology](/course/open/soc-general-purpose-technology?lang=nl).",
            "gpt": "Een general-purpose technology is in gebruik in bijna elke bedrijfstak en wordt steeds beter; een dip en een stijging in één bedrijf maken een technologie nog niet tot zo'n technologie. Welke naam past bij de vorm? Zie [Net als stoom en elektriciteit? AI als general-purpose technology](/course/open/soc-general-purpose-technology?lang=nl).",
        },
    )
    quick_gpt
    return (quick_gpt,)


@app.cell(hide_code=True)
def quick_check_groupby():
    quick_groupby = L.choice(
        "quick-groupby",
        question="Een tabel `df` heeft de kolommen `sky` en `temp`. Wat geeft `df.groupby(\"sky\")[\"temp\"].mean()`?",
        options={
            "one": "Eén getal: de gemiddelde temperatuur van alle dagen",
            "count": "Het aantal dagen met elke soort lucht",
            "right": "De gemiddelde temperatuur voor elke soort lucht, één getal per groep",
            "rows": "Alle rijen van de tabel, gesorteerd op lucht, elke dag met de eigen temperatuur, van de koudste soort lucht tot de warmste",
        },
        correct="right",
        why={
            "right": "Goed: `groupby(\"sky\")` zet de rijen met dezelfde lucht bij elkaar, `[\"temp\"]` kiest de kolom, en `.mean()` geeft één getal voor elke groep. In deze les zijn de groepen banen, en de getallen de scores van de taken. Wat zou `.count()` geven?",
            "one": "`df[\"temp\"].mean()` zou één getal geven; `groupby(\"sky\")` splitst eerst de rijen. Hoeveel getallen komen eruit? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "count": "Tellen gaat met `.count()` of `.size()`; deze code eindigt op een andere methode. Wat geeft `.mean()` voor elke groep? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "rows": "`groupby` geeft één rij voor elke groep, niet alle rijen. Wat doet `.mean()` met de temperaturen van één groep? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
        },
    )
    quick_groupby
    return (quick_groupby,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Net als stoom en elektriciteit? AI als general-purpose technology](/course/open/soc-general-purpose-technology?lang=nl) zag je dat een general-purpose technology tientallen jaren nodig kan hebben om zichtbaar te worden in de cijfers van een hele economie. Alleen raakt zo'n technologie niet elke baan op dezelfde manier. Welke banen raakt AI het meest, en waar worden de eerste gevolgen zichtbaar? Economen antwoorden met een blootstellingsindex: een score voor elke taak van een baan, en uit deze scores één getal per baan. Je bouwt met [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) zelf zo'n index, vergelijkt de index met een oudere index van automatiseringsrisico, en zoekt uit in welke leeftijdsgroep de verandering in banen het eerst zichtbaar wordt.

    **Een voorbeeld uit het dagelijks leven.** Een bakkerij koopt een machine om deeg te kneden. De bakker blijft deeg vormen, bakken en verkopen; alleen het kneden verandert. Toch neemt de bakkerij dit jaar geen nieuwe leerling aan, want kneden was de taak voor beginners. Het eerste teken van de machine is geen vertrekkende bakker: het eerste teken is een lege plek voor een beginner.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_first = L.guess(
        "first",
        question="Sinds eind 2022 verspreiden AI-tools om te schrijven en te programmeren zich snel. Een studie van loongegevens in de Verenigde Staten keek naar de banen met de hoogste blootstelling aan AI. Waar daalde de werkgelegenheid het eerst? Antwoord voordat je verder leest.",
        options={
            "old": "Bij oudere werkenden, want nieuwe tools leren gaat moeilijker",
            "right": "Bij jonge werkenden van 22 tot en met 25 jaar in de meest blootgestelde banen",
            "all": "Gelijk over alle leeftijden en alle banen",
            "manual": "In banen met werk met de handen, zoals koks en elektriciens, want AI nam de planning van de werkdag over",
        },
        reveal="**Bij jonge werkenden in de meest blootgestelde banen.** In loongegevens van miljoenen werkenden in de Verenigde Staten zagen Erik Brynjolfsson, Bharat Chandar en Ruyu Chen dat de werkgelegenheid van werkenden van 22 tot en met 25 jaar in banen met een hoge blootstelling aan AI 19 procent onder het verwachte niveau ligt, terwijl het aantal oudere werkenden in dezelfde banen groeide. In Oefening 3 vergelijkt `gap` banen met een hoge en een lage blootstelling binnen één leeftijdsgroep.",
    )
    guess_first
    return (guess_first,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Blootstelling.** Welke banen raakt AI? Economen gokken niet per baan: een baan valt uiteen in taken, elke taak krijgt een score, en de scores samen geven één getal per baan. Dit getal is de **blootstelling aan AI** van de baan: hoeveel van het werk AI zou kunnen doen of versnellen. Een blootstellingsindex zet dit getal op een rij voor veel banen. Een hoge blootstelling zegt niet dat een baan verdwijnt; een hoge blootstelling zegt dat veel van het werk kan veranderen.

        **Van hele banen naar taken.** In 2013 wilden de economen Carl Benedikt Frey en Michael Osborne de kans op automatisering door computers schatten voor 702 beroepen. Elk heel beroep kreeg één kans dat machines het beroep overnemen, het automatiseringsrisico, en de conclusie was dat ongeveer 47 procent van alle werkgelegenheid in de Verenigde Staten risico liep. Latere studies keken naar taken: een baan is een bundel taken, en AI neemt zelden alle taken over.

        **Taken met een score.** In 2023 publiceerden Tyna Eloundou, Sam Manning, Pamela Mishkin en Daniel Rock *GPTs are GPTs*, een woordspeling: language models zoals GPT-4 als general-purpose technology. De vier gebruikten O*NET, de Amerikaanse database van beroepen met de taken en activiteiten van elk beroep. Mensen gaven elke activiteit een score met een beoordelingsschema, een vaste lijst regels voor een score, en GPT-4 paste hetzelfde schema toe. Een taak telt als blootgesteld als een large language model de tijd voor de taak minstens halveert. Volgens de schatting kan bij ongeveer 80 procent van de Amerikaanse werkenden minstens 10 procent van de taken veranderen door large language models, en bij ongeveer 19 procent van de werkenden minstens de helft van de taken. Blootstelling is hier een mogelijkheid: wat een model zou kunnen doen, niet wat werkgevers ermee doen.

        **Gebruik, niet alleen mogelijkheid.** De **Anthropic Economic Index** van 10 februari 2025 keek naar het echte gebruik van AI, in miljoenen gesprekken met de chatbot Claude. De eerste bevinding: het gebruik zit vooral bij softwareontwikkeling en schrijftaken. Bij ongeveer 36 procent van de beroepen kwam AI voor bij minstens een kwart van de taken, en bij slechts ongeveer 4 procent bij minstens driekwart van de taken. Het gebruik viel uiteen in hulp en overname: bij 57 procent van de taken hielp AI mensen, augmentatie, en bij 43 procent nam AI de taak over, automatisering.

        **Waar het eerst zichtbaar wordt.** Een blootstellingsindex zegt waar verandering kan komen; loongegevens laten zien waar de verandering kwam. Erik Brynjolfsson, Bharat Chandar en Ruyu Chen van het Stanford Digital Economy Lab keken naar loongegevens van ADP, een grote Amerikaanse salarisverwerker, met miljoenen werkenden in de Verenigde Staten. De studie heet *Canaries in the Coal Mine?*: een verwijzing naar de kanaries in oude kolenmijnen. Een kanarie reageerde als eerste op slechte lucht, en waarschuwde zo de mijnwerkers. In de versie van 12 augustus 2026 ligt de werkgelegenheid van jonge werkenden van 22 tot en met 25 jaar in banen met een hoge blootstelling aan AI 19 procent onder het verwachte niveau, in banen zoals softwareontwikkeling en klantenservice. Dit is een relatieve daling, gemeten tegen een vergelijking. In dezelfde banen groeide elke oudere leeftijdsgroep, met tot 11 procent voor werkenden van 35 tot en met 40 jaar. De dalingen zitten vooral waar AI werk automatiseert, en hetzelfde patroon zien de auteurs niet in banen waar AI werkenden aanvult.

        **Waarom de jongeren?** Een waarschijnlijke verklaring, geen meting: beginners doen vaak de taken met de eenvoudigste uitleg en overdracht, dezelfde taken waar AI goed in is, terwijl ervaren werkenden kennis meebrengen, en zulke kennis is moeilijk op te schrijven. Een bedrijf met AI voor zulke taken kan gewoon minder beginners aannemen. Niemand hoeft ontslagen te worden om de daling zichtbaar te maken.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `exposure` maakt een blootstellingsindex: de gemiddelde score van de taken van elke baan, met `groupby`. `rank_of` geeft de plaats van een baan in een index, om het oude automatiseringsrisico te vergelijken met de nieuwe blootstelling: welke banen ruilen van plaats? En `gap` vergelijkt binnen één leeftijdsgroep de gemiddelde verandering in banen met een hoge blootstelling met de gemiddelde verandering in banen met een lage blootstelling.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Boven de vijf verzonnen taken van de boekhouder met de scores: 1 voor facturen invoeren en bankafschriften afstemmen, en 0,5 voor belastingaangiftes voorbereiden, vragen van klanten beantwoorden en bonnetjes nakijken. De blootstelling van de baan is het gemiddelde van de vijf scores: 0,7. Onder de verzonnen gemiddelde verandering in het aantal werkenden, in procent, voor twee leeftijdsgroepen: bij 22 tot en met 25 jaar kromp het aantal in banen met een hoge blootstelling met 9 procent, en groeide het aantal in banen met een lage blootstelling met 5; bij 35 tot en met 40 jaar groeiden banen met een hoge blootstelling met 7, en banen met een lage blootstelling met 5.

        **De data in code.** `C.TASKS` is een tabel met de kolommen `job`, `task` en `score`: vijf verzonnen taken voor elk van zes verzonnen banen, 30 rijen. Een score is 1 als een language model op eigen kracht de tijd van de taak kan halveren, 0,5 als dit lukt met extra software eromheen, en 0 als dit niet lukt. `C.RISK` is een dict met een verzonnen automatiseringsrisico voor elke baan, in de geest van Frey en Osborne, zoals `C.RISK["cashier"]`, en dat is `0.95`. `C.EXPOSURE` is de blootstellingsindex van `C.TASKS`, ook een dict, zoals `C.EXPOSURE["writer"]`, en dat is `0.8`. `C.STARTERS` is een tabel met de kolommen `age`, `job`, `exposure` en `change`: voor vier leeftijdsgroepen en zes banen, drie met een blootstelling `"high"` en drie met `"low"`, de verzonnen verandering in het aantal werkenden van eind 2022 tot medio 2025, in procent. `C.AGES` bevat de vier leeftijdsgroepen. De banen hebben Engelse namen in de data, zoals `"bookkeeper"` voor boekhouder, `"cashier"` voor kassamedewerker, `"nurse"` voor verpleegkundige, `"programmer"` voor programmeur, `"truck driver"` voor vrachtwagenchauffeur en `"writer"` voor schrijver.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **blootstelling aan AI** | BLOOT-stel-ling aan aa-IE | hoeveel van het werk in een baan AI zou kunnen doen of versnellen; dit getal zegt nog niet of de baan krimpt | `C.EXPOSURE` |
        | **blootstellingsindex** | BLOOT-stel-lings-in-deks | één getal per baan, gemaakt uit scores per taak, zoals de gemiddelde score van de taken | `exposure` |
        | **taak** | TAAK | één stuk van het werk in een baan, zoals facturen invoeren | `C.TASKS` |
        | **automatiseringsrisico** | au-too-maa-tie-ZEE-rings-rie-zie-koo | de kans dat machines een hele baan overnemen, zoals Frey en Osborne in 2013 schatten | `C.RISK` |
        | **O*NET** | OO-net | de Amerikaanse database van beroepen met de taken en activiteiten, gebruikt door veel studies naar blootstelling | |
        | **beoordelingsschema** | be-OOR-de-lings-sgee-maa | een vaste lijst regels voor een score, zodat iedereen op dezelfde manier scoort | |
        | **starter** | STAR-ter | iemand aan het begin van een loopbaan, hier van 22 tot en met 25 jaar | `C.STARTERS` |
        | **procentpunt** | pro-SENT-punt | het verschil tussen twee percentages: van een daling van 9 procent naar een groei van 5 is 14 procentpunt | `gap` |
        """),
        L.watch_out("De taken, scores, risico's en veranderingen in banen zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen. De echte studies geven honderden beroepen en duizenden taken een score."),
        L.watch_out("Blootstelling betekent niet dat banen verdwijnen. Een baan met een hoge blootstelling kan krimpen of groeien, of alleen veranderen: dit hangt af van de vraag of AI de taken overneemt of erbij helpt, en van wat er gebeurt met prijzen en met de vraag naar het werk. De Canaries-studie vond de dalingen waar AI werk automatiseert, en niet waar AI werkenden aanvult."),
        L.watch_out("Een studie naar een verandering in volle gang is een momentopname. De schatting van de Canaries-studie ging van 13 procent met data tot en met juli 2025 naar 16 procent met data tot en met september 2025, en naar 19 procent in de versie van 12 augustus 2026. Kijk naar de datum, en naar de vergelijking achter een getal."),
        L.watch_out("Loongegevens laten zien waar de werkgelegenheid veranderde, maar niet uit zichzelf waarom: in dezelfde jaren veranderde nog meer. Een patroon in data is een sterke aanwijzing, geen garantie dat AI de oorzaak was."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om na te gaan welke banen AI raakt, en waar het eerst zichtbaar wordt:

        1. Splits elke baan in taken, zoals de activiteiten in O*NET.
        2. Geef elke taak een score met een beoordelingsschema: kan AI de taak doen, of veel sneller maken?
        3. Maak van de scores per baan een blootstellingsindex, zoals het gemiddelde.
        4. Vergelijk de index met andere indexen, zoals het automatiseringsrisico: welke banen ruilen van plaats?
        5. Kijk in echte data wie het eerst iets merkt: vergelijk banen met een hoge en een lage blootstelling binnen één leeftijdsgroep, en volg deze banen in de tijd.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel telt de rijen van de twee tabellen en neemt de gemiddelde score van alle taken. Daarna laat de cel het automatiseringsrisico en de blootstelling van de kassamedewerker zien. Tot slot houdt de cel de rijen van de jongste leeftijdsgroep over, en telt de banen per soort blootstelling. Voer de cel uit.
    """)
    return


@app.cell
def example_exposure():
    print(len(C.TASKS), len(C.STARTERS))
    print(C.TASKS["score"].mean())
    print(C.RISK["cashier"], C.EXPOSURE["cashier"])

    young = C.STARTERS[C.STARTERS["age"] == "22-25"]
    print(young.groupby("exposure").size())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.TASKS` heeft 30 rijen, vijf taken voor elk van de zes banen, en `C.STARTERS` heeft er 24, zes banen in elk van de vier leeftijdsgroepen. De gemiddelde score van alle taken is `0.5`. De kassamedewerker heeft een automatiseringsrisico van `0.95`, het hoogste van de zes, en toch een blootstelling van slechts `0.3`: de oude index en de nieuwe zijn het oneens. `young` houdt de rijen van de leeftijdsgroep `"22-25"` over, en `.size()` telt 3 banen met een blootstelling `"high"` en 3 met `"low"`. In Oefening 1 maakt `exposure` de index; in Oefening 2 vindt `rank_of` de plaats van een baan in twee indexen; in Oefening 3 vergelijkt `gap` de twee soorten banen binnen één leeftijdsgroep.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_exposure():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een blootstellingsindex

        `exposure(tasks)` geeft de blootstelling van elke baan: de gemiddelde score van de taken, afgerond op 2 decimalen, als dict met de baan als key. `tasks` is een tabel zoals `C.TASKS`, met de kolommen `job`, `task` en `score`. `per_job` hoort één getal voor elke baan te bevatten; daarna rondt `per_job.round(2)` elk getal af op 2 decimalen, en maakt `dict` er een dict van. Vervang de `...` door het gemiddelde van de kolom `score` voor elke waarde van `job`.

        De check roept eerst `exposure(C.TASKS)` aan, en dat moet `{"bookkeeper": 0.7, "cashier": 0.3, "nurse": 0.2, "programmer": 0.6, "truck driver": 0.4, "writer": 0.8}` geven. Daarna volgen meer gevallen, onder andere met tabellen met minder taken per baan.
        """),
        L.task("Maak van `per_job` de gemiddelde score van de taken van elke baan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_exposure():
    box_exposure = L.code_box("exposure", lines=4)
    box_exposure
    return (box_exposure,)


@app.cell(hide_code=True)
def check_exposure(box_exposure):
    result_exposure = L.check("exposure", box_exposure.value)
    result_exposure
    return (result_exposure,)


@app.cell(hide_code=True)
def hints_exposure():
    L.hints(
        "exposure",
        [
            "`per_job` bevat één getal voor elke baan. `groupby` groepeert de rijen van `tasks` op een kolom, hier `job`; daarna kies je de kolom `score`, en neem je met `mean` het gemiddelde in elke groep. Welke kolom komt tussen de ronde haakjes, en welke tussen de vierkante?",
            "Controleer met de hand voor de schrijver: de scores van de taken zijn 1, 1, 1, 0 en 1, samen 4, en 4 gedeeld door 5 taken is 0,8. Een verborgen geval heeft een kok met slechts drie taken: de scores zijn 0 en 0,5 en weer 0. Dat is samen 0,5, en 0,5 gedeeld door 3 taken is 0,17.",
            "`    per_job = tasks.groupby(___)[___].mean()`",
        ],
        why="`tasks.groupby(\"job\")[\"score\"].mean()` deelt de som van de scores van elke baan door het aantal taken van deze baan. De check laat eerst `C.TASKS` zien, met vijf taken voor elke baan, dus geeft delen door 5 daar hetzelfde; toch moet `exposure` voor de kok met drie taken `0.17` geven, en geen `0.1`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rank_of():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Twee indexen, twee ranglijsten

        `rank_of(index, job)` geeft de plaats van `job` als je de banen van `index` rangschikt met de hoogste waarde bovenaan: plaats 1 voor de hoogste. `index` is een dict zoals `C.EXPOSURE` of `C.RISK`, met een baan als key en een getal als waarde, en `job` is een baan zoals `"programmer"`. `place` begint bij 1. De loop gaat elke baan `other` in de index langs, en elke baan met een hogere waarde zet `job` een plaats verder naar achteren. Banen met dezelfde waarde delen een plaats. Vervang de `...` door een voorwaarde: de waarde van `other` in `index` is hoger dan de waarde van `job`.

        De check roept eerst `rank_of(C.EXPOSURE, "programmer")` aan, en dat moet `3` geven. Daarna `rank_of(C.RISK, "programmer")`, en dat moet `4` geven. Daarna volgen meer gevallen, onder andere met banen met dezelfde waarde.
        """),
        L.task("Laat de voorwaarde kloppen als `other` een hogere waarde in `index` heeft dan `job`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rank_of():
    box_rank_of = L.code_box("rank_of", lines=7)
    box_rank_of
    return (box_rank_of,)


@app.cell(hide_code=True)
def check_rank_of(box_rank_of):
    result_rank_of = L.check("rank_of", box_rank_of.value)
    result_rank_of
    return (result_rank_of,)


@app.cell(hide_code=True)
def hints_rank_of():
    L.hints(
        "rank_of",
        [
            "`index[other]` is de waarde van de baan `other`, `index[job]` de waarde van `job`, en `place` de plaats tot nu toe. Welk teken zegt dat een getal hoger is dan een ander getal?",
            "Controleer met de hand met `rank_of({\"a\": 0.5, \"b\": 0.5, \"c\": 0.2}, \"b\")`: geen enkele baan heeft een hogere waarde dan `\"b\"`, dus is de plaats 1, samen met `\"a\"`. En `\"c\"` komt na twee banen, dus is de plaats 3.",
            "`        if index[other] ___ index[job]:`",
        ],
        why="`index[other] > index[job]` telt alleen de banen met een hogere waarde, dus delen banen met dezelfde waarde een plaats. De check laat eerst indexen zien zonder twee banen met dezelfde waarde, dus geeft meetellen van andere banen met een gelijke waarde daar hetzelfde; toch moet `rank_of({\"a\": 0.5, \"b\": 0.5, \"c\": 0.2}, \"b\")` de waarde `1` geven, en geen `2`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Waar het eerst zichtbaar wordt

        `gap(table, age)` geeft voor één leeftijdsgroep de gemiddelde verandering in banen met een hoge blootstelling min de gemiddelde verandering in banen met een lage blootstelling, in procentpunten, afgerond op 1 decimaal. `table` is een tabel zoals `C.STARTERS`, en `age` een leeftijdsgroep zoals `"22-25"`. `rows` houdt de rijen van deze leeftijdsgroep over, en `means` bevat, met `groupby` en `mean`, de gemiddelde `change` voor elke waarde van `exposure`: één getal voor `"high"`, en één voor `"low"`. Net als een dict geeft `means` het getal van een groep als je het label van de groep tussen vierkante haken zet. Onder nul deden banen met een hoge blootstelling het slechter dan banen met een lage blootstelling. Vervang de `...` door het gemiddelde van `"high"` min het gemiddelde van `"low"`.

        De check roept eerst `gap(C.STARTERS, "22-25")` aan, en dat moet `-14.0` geven. Daarna `gap(C.STARTERS, "26-30")`, en dat moet `-5.0` geven. Daarna volgen meer gevallen, onder andere met de oudere leeftijdsgroepen.
        """),
        L.task("Trek de gemiddelde verandering van de banen met een lage blootstelling af van de gemiddelde verandering van de banen met een hoge blootstelling."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=5)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`means` bevat de gemiddelde verandering van elke groep, `\"high\"` en `\"low\"` zijn de labels, en `round` rondt de kloof af op 1 decimaal. Hoe zoek je het getal van één label op in `means`?",
            "Controleer met de hand voor de leeftijdsgroep 35-40: de banen met een hoge blootstelling veranderden met 8, 6 en 7 procent, gemiddeld 7; de banen met een lage blootstelling met 5, 6 en 4, gemiddeld 5. De kloof is 7 min 5, en dat is `2.0`: op deze leeftijd groeiden de banen met een hoge blootstelling meer.",
            "`    return round(means[___] - means[___], 1)`",
        ],
        why="`means[\"high\"] - means[\"low\"]` ligt onder nul als de banen met een hoge blootstelling het slechter deden, en boven nul als deze banen het beter deden. De check laat eerst de twee jongste leeftijdsgroepen zien, met het kleinste gemiddelde in de groep `\"high\"`, dus geeft het kleinste gemiddelde min het grootste daar hetzelfde; toch moet `gap(C.STARTERS, \"35-40\")` de waarde `2.0` geven, en geen `-2.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een verzonnen nieuwssite schrijft dat een nieuwe studie schrijvers rekent tot de banen met de hoogste blootstelling aan AI, en concludeert dat de meeste schrijvers binnen een paar jaar het werk kwijtraken. Een schrijver uit je omgeving leest het bericht, en vraagt of het tijd is om van loopbaan te wisselen.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat zegt een blootstellingsindex over deze zaak?",
        options={
            "doom": "Wissel nu: een hoge blootstelling betekent dat de baan verdwijnt",
            "right": "De index zegt hoeveel taken AI kan raken, niet of de baan krimpt; kijk wat er met banen gebeurt, eerst bij starters",
            "safe": "Er verandert niets, want een index is slechts een gok",
            "young": "Alleen jonge schrijvers hoeven zich zorgen te maken, want de Canaries-studie laat zien dat elke blootgestelde baan de komende jaren minder starters aanneemt, en dat oudere werkenden in elke baan veilig zijn",
        },
        correct="right",
        why={
            "right": "Goed: een blootstellingsindex meet wat AI zou kunnen doen met de taken van een baan, niet wat er met de baan gebeurt. De Canaries-studie vond dalingen waar AI werk automatiseert, en niet waar AI werkenden aanvult. Bij welke taken van een schrijver zou AI helpen, en welke taken blijven?",
            "doom": "Blootstelling gaat over de taken binnen het bereik van AI, niet over verdwijnende banen. Wat bepaalt verder of een baan krimpt?",
            "safe": "Een index is een schatting, en toch zag de Canaries-studie echte veranderingen in banen met een hoge blootstelling. Wie merkte het eerst iets?",
            "young": "De studie vond gemiddeld een daling bij jonge werkenden in blootgestelde banen, in de data tot nu toe; een voorspelling voor elke baan is dit niet. Wat zegt de studie over banen waar AI werkenden aanvult?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Net als stoom en elektriciteit? AI als general-purpose technology](/course/open/soc-general-purpose-technology?lang=nl) keek je hoe traag een general-purpose technology zichtbaar wordt in een hele economie; hier keek je welke banen zo'n technologie raakt en wie het eerst iets merkt, met de groepen van [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl). Volgens je `exposure` heeft de verzonnen schrijver de hoogste blootstelling, 0,8, en de verpleegkundige de kleinste, 0,2. Volgens je `rank_of` staat de kassamedewerker eerste in het verzonnen automatiseringsrisico en pas vijfde in blootstelling, en de schrijver juist vijfde in risico en eerste in blootstelling. Volgens je `gap` deden banen met een hoge blootstelling het bij 22 tot en met 25 jaar 14 procentpunt slechter dan banen met een lage blootstelling, en bij 35 tot en met 40 jaar 2 procentpunt beter. Hierna volgt op de route van dit domein *Maakt AI werk sneller? Studies naar productiviteit*: wat experimenten meten als mensen met AI werken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_exposure, result_gap, result_rank_of):
    L.wrap_up(result_exposure, result_rank_of, result_gap, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
