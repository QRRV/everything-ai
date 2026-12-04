# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-who-bears-the-cost. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-who-bears-the-cost", "nl")
    C = L.checks   # first_year, covered en net, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grams():
    quick_grams = L.choice(
        "quick-grams",
        question="Een datacenter haalt elk jaar 10 miljoen kWh uit een stroomnet met 200 gram CO2 per kWh, zoals het Nederlandse stroomnet in 2024. Hoeveel CO2 brengt de stroom elk jaar mee?",
        options={
            "low": "200 ton, de grammen van het stroomnet",
            "right": "2.000 ton: 10 miljoen kWh keer 200 gram",
            "high": "20.000 ton",
            "none": "Niets, als het bedrijf elders evenveel groene stroom koopt als het gebruikt, zoals veel grote techbedrijven doen",
        },
        correct="right",
        why={
            "right": "Goed: 10 miljoen kWh keer 200 gram is 2 miljard gram, en een ton is een miljoen gram: 2.000 ton. Wie merkt deze CO2, en wie merkt het stroomnet en het water van het datacenter zelf?",
            "low": "De grammen gelden voor elke kWh, en het datacenter haalt er 10 miljoen. Hoeveel ton is 10 miljoen keer 200 gram? Zie [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl).",
            "high": "10 miljoen kWh keer 200 gram is 2 miljard gram, en een ton is een miljoen gram. Hoeveel ton is dat? Zie [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl).",
            "none": "Elders gekochte stroom verandert de grammen niet van het stroomnet waar het datacenter de stroom uit haalt. Wat geeft dit stroomnet voor 10 miljoen kWh bij 200 gram? Zie [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl).",
        },
    )
    quick_grams
    return (quick_grams,)


@app.cell(hide_code=True)
def quick_check_share():
    quick_share = L.choice(
        "quick-share",
        question="Datacenters gebruiken 1,5% van de stroom van de wereld. De stroom van datacenters groeit elk jaar 15%, en de stroom van de wereld 4%. Wat gebeurt er met het aandeel van datacenters?",
        options={
            "points": "Het stijgt elk jaar 11 procentpunten",
            "right": "Het stijgt, elk jaar met ongeveer 10,6% van zichzelf",
            "same": "Het blijft 1,5%",
            "falls": "Het daalt, want de stroom van de wereld is veel groter dan de stroom van datacenters",
        },
        correct="right",
        why={
            "right": "Goed: elk jaar wordt het aandeel vermenigvuldigd met 1,15 en gedeeld door 1,04, ongeveer 1,11 keer, en zo wordt 1,5% na een jaar ongeveer 1,66%. Waar zou je deze groei het sterkst merken?",
            "points": "Een aandeel groeit met een factor, niet met het verschil van de groeicijfers in punten: 1,5% keer 1,15 en dan gedeeld door 1,04. Wat is deze factor? Zie [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl).",
            "same": "Het aandeel blijft alleen gelijk als beide even snel groeien. Wat gebeurt er als datacenters sneller groeien? Zie [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl).",
            "falls": "De grootte van het geheel beslist niet, de twee groeicijfers wel: het aandeel wordt vermenigvuldigd met 1,15 en gedeeld door 1,04. Welke van de twee is groter? Zie [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl).",
        },
    )
    quick_share
    return (quick_share,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl) telde je wat alle datacenters van de wereld vragen: 415 TWh stroom in 2024, ongeveer 1,5% van alle stroom, CO2 afhankelijk van het stroomnet op de plek, miljarden liters water, en mineralen zoals gallium. Een aandeel van de wereld zegt alleen weinig over één plek. Deze les vraagt waar de kosten terechtkomen, en wie deze kosten draagt. Waarom draagt één klein land een groot deel van de last? Hoe laat de EU datacenters en AI-modellen melden hoeveel energie en water er nodig is? En kan AI elders meer CO2 besparen dan het zelf kost? Daarna reken je in code uit in welk jaar datacenters voor het eerst een gegeven deel van de stroom van een land gebruikten, welk deel van de stroom een meldplicht ziet, en wat het netto-effect van AI op CO2 is.

    **Een voorbeeld uit het dagelijks leven.** Langs een dorp komt een nieuwe snelweg. Automobilisten uit het hele land gebruiken de weg en winnen tijd. Het lawaai, de grond voor de weg en de opstoppingen bij de afrit zijn voor het dorp. De waarde van de weg hangt af van wie je het vraagt, en van de vraag of iemand het lawaai meet. Een groot datacenter werkt net zo: de gebruikers zitten overal, terwijl het stroomnet, het water en de grond lokaal zijn.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_local = L.guess(
        "local-share",
        question="Welk deel van de gemeten stroom van Ierland gebruikten datacenters in 2024? Antwoord voordat je verder leest.",
        options={
            "world": "Ongeveer 2%, dicht bij de 1,5% van de wereld",
            "some": "Ongeveer 7%",
            "right": "Ongeveer 22%",
            "half": "Ongeveer 45%, bijna de helft",
        },
        reveal="**Ongeveer 22%.** Datacenters gebruikten in 2024 22% van de gemeten stroom van Ierland, tegen 5% in 2015, volgens het CSO, het statistiekbureau van het land: meer dan alle huishoudens in steden samen, met 18%. Wereldwijd gebruiken datacenters ongeveer 1,5% van alle stroom. Hieronder lees je waarom, en wie de last draagt.",
    )
    guess_local
    return (guess_local,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Waar de last valt.** Wat volgt is de stand van december 2026. Datacenters staan vaak dicht bij elkaar, op plekken met grond, een sterk stroomnet, snelle verbindingen en een koel klimaat, en Ierland is het duidelijkste geval in Europa. Het CSO is het statistiekbureau van Ierland. Volgens het CSO steeg het aandeel van datacenters in de gemeten stroom van 5% in 2015 naar 22% in 2024. Een GWh is een miljoen kWh. Datacenters gebruikten 6.969 van de 31.903 GWh van alle gemeten klanten: 5,6 keer zoveel als in 2015. Huishoudens in steden gebruikten 18% van de gemeten stroom, en huishoudens op het platteland 10%: datacenters gebruikten meer dan alle woningen in de Ierse steden samen. Volgens de Irish Examiner steeg het aandeel in 2025 naar 23%. Ierland gebruikte in 2024 7.303 GWh meer dan in 2015, en daarvan gingen 5.731 GWh naar datacenters: 78,5%. De gebruikers zitten in heel Europa en de rest van de wereld; het stroomnet, het water en de grond zijn Iers. Een nieuw datacenter concurreert op een bijna vol stroomnet met nieuwe woningen en bedrijven om dezelfde aansluiting, en een sterker stroomnet wordt meestal betaald via de rekeningen van iedereen met een aansluiting.

        **Energierapportage.** **Energierapportage** is de plicht om te meten en te publiceren hoeveel energie en water een datacenter of een AI-model gebruikt, zodat anderen kunnen controleren, vergelijken en plannen. In de EU bracht de Europese richtlijn voor energie-efficiëntie van 2023 deze plicht voor datacenters met een geïnstalleerd IT-vermogen van minstens 500 kW, zo legt de Ierse overheid uit. De eerste melding moest uiterlijk 15 september 2024 binnen zijn, over het jaar 2023; sindsdien melden de beheerders elk jaar uiterlijk 15 mei, aan een Europese databank. Volgens het advocatenkantoor CMS gaat het om 24 indicatoren, onder andere de energie, het water, de hergebruikte restwarmte, het aandeel groene stroom, en afgeleide getallen zoals PUE en WUE. Deze indicatoren worden gepubliceerd op het niveau van de EU en van elk land: het publiek ziet totalen, niet één datacenter. Op 21 september 2026 stelde de Europese Commissie een gemeenschappelijk beoordelingssysteem voor datacenters boven 500 kW voor: de eerste duurzaamheidslabels voor afzonderlijke datacenters worden in 2027 verwacht. De EU wil de capaciteit van de eigen datacenters tot 2035 verdrievoudigen, en zo weegt de regel elk jaar zwaarder. Voor AI-modellen zelf vraagt de AI Act de aanbieder van een AI-model voor algemene doeleinden om onder andere het bekende of geschatte stroomgebruik van het model vast te leggen; bij een onbekend stroomgebruik mag de schatting uitgaan van de gebruikte rekenkracht.

        **AI voor duurzaamheid.** **AI voor duurzaamheid** is het gebruik van AI om elders energie of uitstoot te verminderen, zoals bij verwarming, vervoer of industrie, afgewogen tegen de energie en de CO2 van de AI zelf. Het IEA geeft voorbeelden. In gebouwen kan een slimmere sturing van verwarming, ventilatie en airco ongeveer 10% energie besparen; in het vervoer besparen betere routes en een betere rijstijl 5 tot 10%. Samen kan breed gebruik van bestaande AI-toepassingen volgens het IEA in 2035 1.400 Mt CO2 besparen, waarbij een Mt een miljoen ton is: ongeveer vier keer wat het IEA in het basisscenario verwachtte voor alle datacenters in 2035, en drie keer zoveel als in een scenario waarin AI sneller doorbreekt. Voorlopig stoten datacenters volgens het IEA ongeveer 180 Mt CO2 per jaar uit. Het IEA waarschuwt twee keer. Ten eerste is het brede gebruik van deze toepassingen nog lang niet zeker. Ten tweede hoeft een besparing niet te blijven: een terugslag kan de besparing tenietdoen. Een terugslag (of reboundeffect) is het deel van een besparing dat verdwijnt omdat de besparing zelf mensen meer laat gebruiken. Zelfrijdende auto's maken reizen makkelijk, en dan stappen mensen misschien van de trein over op de auto, en gaat de energie van het zuiniger rijden op aan meer rijden. AI voor duurzaamheid is de ene kant van een weegschaal; de andere kant is de duurzaamheid van AI zelf: de eigen stroom, het eigen water en de eigen CO2.

        **Wat het betekent.** Drie sommen wegen deze kosten. Het aandeel van datacenters in één land laat jaar na jaar zien wanneer datacenters een grote gebruiker werden: loop de jaren af en stop bij het eerste aandeel van minstens een niveau. Een meldplicht met een grens ziet alleen de datacenters op of boven de grens: tel de stroom van de melders tegenover de stroom van allemaal. En AI voor duurzaamheid telt netto: wat bespaard wordt, min het deel dat een terugslag opeet, min de CO2 van de AI zelf.

        **Van onderzoek naar code.** `first_year(rows, level)` gaat door de rijen van een land, elk een jaar met de GWh van datacenters en van alle klanten, en geeft het eerste jaar waarin datacenters minstens `level` procent gebruikten, of `None` als dat nooit gebeurde. `covered(centers, limit)` geeft in procenten het deel van de stroom van de datacenters van een regio dat komt van datacenters met een IT-vermogen van minstens `limit` kW. `net(saved, rebound, own)` geeft wat er na een terugslag over is van een besparing van CO2, min de CO2 `own` van de AI zelf.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan het aandeel van datacenters in de gemeten stroom van Ierland voor elk jaar van 2015 tot 2024, uitgerekend uit de GWh van het CSO, met de 18% van de huishoudens in steden in 2024 als gestippelde lijn; daaronder de 1,5% van de wereld. In het midden de meldplicht van de EU in vier regels. Onderaan, in miljoenen tonnen CO2 per jaar, wat AI in 2035 bij breed gebruik zou kunnen besparen, tegenover wat datacenters in 2024 uitstootten en in 2035 naar verwachting uitstoten; een gestippelde balk is een mogelijkheid of een verwachting.

        **De gegevens in code.** `C.IRELAND` is een lijst van rijen zoals `(2024, 6969, 31903)`: een jaar, de GWh van datacenters en de GWh van alle gemeten klanten, van 2015 tot 2024. `C.CENTERS` bevat acht verzonnen datacenters, elk een rij zoals `("A", 60000, 440000)`: een naam, het IT-vermogen in kW en de stroom van een jaar in MWh. `C.LIMIT` is `500`, de grens van de meldplicht in kW. `C.SAVED` is `1400`, `C.OWN_2024` is `180` en `C.OWN_2035` is `350`, in miljoenen tonnen CO2. `C.WORLD_SHARE` is `1.5`. `C.first_year`, `C.covered` en `C.net` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **energierapportage** | ee-ner-ZJIE-rap-por-taa-zje | de plicht om te meten en te publiceren hoeveel energie en water een datacenter of een AI-model gebruikt, zoals de jaarlijkse meldingen van datacenters vanaf 500 kW in de EU, en het stroomgebruik dat de AI Act vraagt van een model voor algemene doeleinden | `C.covered(C.CENTERS, C.LIMIT)` |
        | **AI voor duurzaamheid** | aa-IE voor DUUR-zaam-heid | het gebruik van AI om elders energie of uitstoot te verminderen, zoals bij verwarming of vervoer, afgewogen tegen de energie en de CO2 van de AI zelf en tegen een terugslag | `C.net(C.SAVED, 0, C.OWN_2035)` |
        """),
        L.watch_out("De getallen zijn van één moment: deze les geeft de stand van december 2026, en de meldplicht, het beoordelingssysteem en de AI Act zijn jong, en zo kunnen de details nog veranderen."),
        L.watch_out("Het CSO drukt de aandelen af in hele procenten: de 22% van 2024 is 21,84%, en de 18% van 2022 is 17,67%. Een afgerond aandeel kan een niveau halen dat het echte aandeel niet haalt."),
        L.watch_out("De 1.400 miljoen ton van het IEA is een mogelijkheid, geen voorspelling: breed gebruik is nodig, en een terugslag kan er een deel van opeten."),
        L.watch_out("Totalen per land zeggen weinig over één datacenter, en een serverruimte onder 500 kW meldt helemaal niets."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo weeg je wie de kosten van AI draagt:

        1. Zoek op waar de datacenters staan, en het aandeel in het lokale stroomnet, niet alleen het aandeel in de wereld.
        2. Volg dit aandeel jaar na jaar, en zeg wanneer het een belangrijk niveau haalde, zoals alle woningen in steden.
        3. Kijk welke datacenters moeten melden, en wat de meldingen laten zien: één datacenter of alleen totalen.
        4. Zoek bij een claim dat AI energie bespaart de besparing, de terugslag en de CO2 van de AI zelf op.
        5. Weeg het netto-effect, en zeg wie wint en wie betaalt.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wanneer werden datacenters in Ierland een grote gebruiker, wat ziet een meldplicht, en wat blijft er over van wat AI zou kunnen besparen? De cel toont het eerste jaar waarin datacenters minstens 10% van de gemeten stroom van Ierland gebruikten, en minstens 20%. Daarna het deel van de stroom van de verzonnen regio dat een grens van 500 kW ziet, en een grens van 10.000 kW. Daarna het netto-effect van een mogelijke besparing van 1.400 miljoen ton door AI, tegenover de 350 van datacenters in 2035, zonder terugslag en met een terugslag van de helft. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.first_year(C.IRELAND, 10), C.first_year(C.IRELAND, 20))
    print(round(C.covered(C.CENTERS, C.LIMIT), 2), round(C.covered(C.CENTERS, 10000), 2))
    print(round(C.net(C.SAVED, 0, C.OWN_2035)), round(C.net(C.SAVED, 0.5, C.OWN_2035)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `2020 2023`: datacenters gebruikten in 2020 voor het eerst minstens een tiende van de gemeten stroom van Ierland, en in 2023 minstens een vijfde. `99.27 87.57`: in de verzonnen regio gebruiken de vijf datacenters van minstens 500 kW 99,27% van de stroom, en de twee van minstens 10.000 kW nog 87,57%. Een meldplicht voor grote datacenters ziet bijna alle stroom, ook al melden drie van de acht datacenters nooit iets. `1050 350`: zonder terugslag zou AI in 2035 1.050 miljoen ton CO2 meer besparen dan datacenters uitstoten; eet een terugslag de helft van de besparing op, dan blijft er 350 over. In oefening 1 schrijf je `first_year`, in oefening 2 `covered`, en in oefening 3 `net`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_first_year():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het eerste jaar boven een niveau

        `first_year(rows, level)` geeft het eerste jaar waarin datacenters minstens `level` procent van de stroom van een land gebruikten. `rows` is een lijst zoals `C.IRELAND`, en `for year, dc_gwh, total_gwh in rows:` gaat erdoor, met het jaar `year`, de GWh van datacenters, `dc_gwh`, en de GWh van alle klanten, `total_gwh`. `if ...:` test de rij. Klopt de test, dan geeft `return year` meteen dat jaar terug, en stopt de herhaling. Haalt geen enkele rij het niveau, dan eindigt de herhaling, en zegt `return None` dat geen enkel jaar het haalde. In Python test `>=` op minstens. Vervang de `...` door de test: het aandeel van datacenters in procenten, minstens `level`.

        De check roept `first_year(C.IRELAND, 10)` aan, en dat moet `2020` geven. Daarna `first_year(C.IRELAND, 20)`, dat `2023` moet geven. Daarna volgen meer gevallen, onder andere met een niveau dat nooit gehaald wordt en een aandeel van precies het niveau, zoals `first_year([(2030, 25, 100)], 25)`.
        """),
        L.task("Laat `first_year` het eerste jaar op of boven het niveau vinden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_first_year():
    box_first_year = L.code_box("first_year", lines=6)
    box_first_year
    return (box_first_year,)


@app.cell(hide_code=True)
def check_first_year(box_first_year):
    result_first_year = L.check("first_year", box_first_year.value)
    result_first_year
    return (result_first_year,)


@app.cell(hide_code=True)
def hints_first_year():
    L.hints(
        "first_year",
        [
            "`dc_gwh` is de stroom van datacenters in een jaar en `total_gwh` de stroom van alle klanten, beide in GWh; `level` is een percentage, zoals 20. Een aandeel in procenten is 100 keer het deel gedeeld door het geheel, en `>=` test op minstens. Wat test je?",
            "Reken het na: in 2020 gebruikten de datacenters van Ierland 3.028 van de 27.056 GWh, en 100 keer 3.028 gedeeld door 27.056 is ongeveer 11,19, minstens 10, terwijl 2019 9,39 gaf; zo geeft `first_year(C.IRELAND, 10)` het jaar `2020`. Een verborgen geval is `first_year(C.IRELAND, 22)`: in 2024 was het aandeel 21,84, net onder 22, en dat moet `None` geven.",
            "`        if 100 * dc_gwh / ___ >= level:`",
        ],
        why="`100 * dc_gwh / total_gwh >= level` rekent voor de rij het aandeel van datacenters in procenten uit en test of het minstens het niveau is: zo geeft de eerste rij met een aandeel van minstens het niveau het eigen jaar.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat een meldplicht ziet

        `covered(centers, limit)` geeft in procenten het deel van de stroom van de datacenters van een regio dat een meldplicht ziet. `centers` is een lijst zoals `C.CENTERS`, en `for name, it_kw, mwh in centers:` gaat erdoor, met de naam `name` van een datacenter, het IT-vermogen in kW, `it_kw`, en de stroom van een jaar in MWh, `mwh`. `total` telt de MWh van allemaal op, en `reported` alleen de MWh van de datacenters met een meldplicht: `reported = reported + mwh` draait alleen als de test na `if` klopt. `return 100 * reported / total` geeft het deel terug. De regel van de EU geldt vanaf 500 kW, en zo meldt ook een datacenter van precies 500 kW. Vervang de `...` door de test: het IT-vermogen van het datacenter, minstens `limit`.

        De check roept `covered(C.CENTERS, 500)` aan, en dat moet `99.2653` geven. Daarna `covered(C.CENTERS, 10000)`, dat `87.5696` moet geven. Daarna volgen meer gevallen, onder andere met een grens van 0 en een datacenter van precies de grens, zoals `covered([("X", 500, 100), ("Y", 100, 100)], 500)`.
        """),
        L.task("Laat `covered` de stroom tellen van elk datacenter met een meldplicht."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=9)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "`it_kw` is het IT-vermogen van een datacenter in kW, en `limit` het vermogen vanaf waar de plicht geldt. De regel zegt minstens, en zo meldt ook een datacenter van precies de grens. Welke test klopt voor een datacenter op of boven de grens?",
            "Reken het na: bij 500 kW melden A, B, C, D en E, met 440.000, 150.000, 62.000, 12.000 en 4.800 MWh, samen 668.800 van de 673.750 MWh van alle acht: 99,27%. Een verborgen geval is `covered([(\"X\", 500, 100), (\"Y\", 100, 100)], 500)`: X zit precies op de grens en meldt, en dat moet `50` geven.",
            "`        if it_kw >= ___:`",
        ],
        why="`it_kw >= limit` laat een datacenter meetellen als het IT-vermogen minstens de grens is: zo telt `reported` de stroom op van elk datacenter met een meldplicht, ook de datacenters van precies de grens.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_net():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Het netto-effect

        `net(saved, rebound, own)` weegt AI voor duurzaamheid. `saved` is de besparing van CO2 door AI elders, in miljoenen tonnen, `rebound` het deel van deze besparing dat een terugslag opeet, zoals `0.5` voor de helft, en `own` de CO2 van de AI zelf. Bij een terugslag van 0,5 blijft de helft van de besparing over; bij 0,25 driekwart. `return ...` geeft het netto-effect terug: positief als AI meer bespaart dan het kost, negatief als het meer kost. Vervang de `...` door wat er van de besparing overblijft, min `own`.

        De check roept `net(1400, 0, 350)` aan, en dat moet `1050` geven. Daarna `net(1400, 0.5, 350)`, dat `350` moet geven. Daarna volgen meer gevallen, onder andere met een terugslag zo groot dat het netto-effect negatief is, zoals `net(1400, 0.9, 350)`.
        """),
        L.task("Laat `net` het netto-effect van AI op CO2 geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_net():
    box_net = L.code_box("net", lines=3)
    box_net
    return (box_net,)


@app.cell(hide_code=True)
def check_net(box_net):
    result_net = L.check("net", box_net.value)
    result_net
    return (result_net,)


@app.cell(hide_code=True)
def hints_net():
    L.hints(
        "net",
        [
            "`saved` is de besparing van CO2 door AI, `rebound` het deel ervan dat een terugslag opeet, en `own` de CO2 van de AI zelf. Eet een terugslag het deel `rebound` van de besparing op, dan blijft het deel `1 - rebound` over. Wat blijft er over van `saved`, en wat haal je er dan af?",
            "Reken het na: bij `net(1400, 0.5, 350)` blijft de helft van 1.400 over, 700, en 700 min 350 is 350. Een verborgen geval is `net(1400, 0.9, 350)`: een tiende van 1.400 blijft over, 140, en 140 min 350 is -210, en dat moet `-210` geven: AI kost dan meer CO2 dan het bespaart.",
            "`    return saved * (1 - ___) - own`",
        ],
        why="`saved * (1 - rebound) - own` houdt het deel van de besparing over na de terugslag en haalt de CO2 van de AI zelf eraf: het netto-effect ligt onder nul als AI meer kost dan het bespaart.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Wie draagt het?

    Een bedrijf bouwt een datacenter in een klein land. De gebruikers wonen in heel Europa. Het datacenter neemt een vijfde van de stroom van het land, terwijl alle datacenters van de wereld samen ongeveer 1,5% van de stroom van de wereld gebruiken.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke uitspraak over de kosten klopt?",
        options={
            "spread": "De kosten worden verdeeld over alle gebruikers, overal in Europa",
            "right": "De gebruikers zitten overal; het stroomnet, het water en de grond zijn lokaal",
            "small": "Weinig: 1,5% van de stroom van de wereld is te klein om mee te tellen",
            "green": "Helemaal geen, zolang het bedrijf elders in Europa voor elke kWh groene stroom inkoopt",
        },
        correct="right",
        why={
            "right": "Goed: de dienst reist via internet naar gebruikers overal, terwijl het stroomnet, het water en de grond van het datacenter horen bij het land en de plek waar het staat. Wat zou het land terug kunnen vragen, zoals meldingen van de energie en het water?",
            "spread": "De gebruikers betalen voor de dienst, alleen blijven het belaste stroomnet, het gebruikte water en de ingenomen grond op één plek. Wie woont daar?",
            "small": "1,5% is het aandeel van de wereld; hier neemt het datacenter een vijfde van de stroom van één land. Welk stroomnet merkt dat?",
            "green": "Groene stroom van elders telt op papier, alleen moet het lokale stroomnet nog steeds een vijfde van de stroom van het land dragen, en het water en de grond blijven lokaal. Wie draagt deze kosten?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Energie, water en mineralen](/course/open/soc-energy-water-minerals?lang=nl) telde je wat alle datacenters van de wereld vragen: 415 TWh stroom in 2024, en CO2, water en mineralen afhankelijk van de plek. Hier zag je waar het terechtkomt. Je `first_year` vond dat datacenters vanaf 2023 minstens een vijfde van de gemeten stroom van Ierland gebruikten, ver boven de 1,5% van de wereld. Je `covered` liet zien dat een meldplicht vanaf 500 kW bijna alle stroom van een regio ziet, ook al meldt niet elk datacenter. En je `net` woog wat AI zou kunnen besparen tegen de eigen CO2 en een terugslag: bij een terugslag van 75% weegt de 1.400 miljoen ton van het IEA niet meer op tegen de 350 van datacenters in 2035. Hierna volgt op de route van dit domein *AI als creatief gereedschap, en nieuwe kunstvormen*: hoe kunstenaars met AI schetsen, variëren en optreden, en welke nieuwe kunstvormen er ontstaan.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_covered, result_first_year, result_net):
    L.wrap_up(result_first_year, result_covered, result_net, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
