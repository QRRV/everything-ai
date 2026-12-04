# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-concentration. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-concentration", "nl")
    C = L.checks   # hhi, level en merged, de aandelen in de cloud, de verzonnen markten, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) en [Welke AI-tool waarvoor](/course/open/start-ai-tools-landscape?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cost():
    quick_cost = L.choice(
        "quick-cost",
        question="Eén trainingsrun gebruikt 8 GPU's gedurende 10 uur, een andere run 80 GPU's gedurende 1 uur, allebei tegen 2 dollar per GPU-uur. Welke run kost meer?",
        options={
            "eighty": "De run op 80 GPU's, met tien keer zoveel GPU's",
            "eight": "De run op 8 GPU's, met tien keer zoveel uren",
            "right": "Geen van beide: allebei 80 GPU-uur, en allebei 160 dollar",
            "size": "Dat weet je niet: de kosten hangen af van de grootte van het model en van de data, niet van de GPU's en de uren",
        },
        correct="right",
        why={
            "right": "Goed: de kosten zijn de GPU-uren keer de prijs, en meer GPU's maken een run korter, niet goedkoper. Wie kan miljoenen GPU-uren betalen?",
            "eighty": "De run op 80 GPU's duurt slechts 1 uur. Hoeveel GPU-uren gebruikt elke run? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "eight": "De run op 8 GPU's duurt langer, alleen met minder GPU's tegelijk. Hoeveel GPU-uren gebruikt elke run? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "size": "De grootte van het model en de data bepalen hoeveel GPU-uren een run nodig heeft, en hier staan de GPU's en de uren er al. Hoeveel GPU-uren heeft elke run? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
        },
    )
    quick_cost
    return (quick_cost,)


@app.cell(hide_code=True)
def quick_check_paste():
    quick_paste = L.choice(
        "quick-paste",
        question="Je plakt een tekst in een chatassistent in je browser, en dezelfde tekst in een model met open weights op je eigen laptop. Waar gaat de tekst in elk geval heen?",
        options={
            "both": "In allebei de gevallen naar de computers van de aanbieder",
            "right": "Bij de assistent naar de computers van de aanbieder; bij het model met open weights blijft de tekst op je laptop",
            "browser": "Nergens: een chat blijft in je browser",
            "maker": "Bij het model met open weights naar het bedrijf achter het model, want zo'n model meldt alles wat het leest; bij de assistent blijft de tekst in je browser tot je het tabblad sluit",
        },
        correct="right",
        why={
            "right": "Goed: een chatassistent draait op de computers van de aanbieder, en zo komt elke geplakte tekst bij de aanbieder terecht. Wat betekent het als een paar aanbieders de teksten van miljoenen mensen krijgen?",
            "both": "Een model met open weights draait op je eigen computer. Waar gaat de tekst dan heen? Zie [Welke AI-tool waarvoor](/course/open/start-ai-tools-landscape?lang=nl).",
            "browser": "Een chatassistent in een browser stuurt wat je typt naar de computers van de aanbieder, waar het model draait. En waar gaat de tekst heen bij het model op je laptop? Zie [Welke AI-tool waarvoor](/course/open/start-ai-tools-landscape?lang=nl).",
            "maker": "Met een model met open weights op je eigen computer blijft de tekst bij jou, en een chatassistent draait op de computers van de aanbieder. Hoe zit het precies? Zie [Welke AI-tool waarvoor](/course/open/start-ai-tools-landscape?lang=nl).",
        },
    )
    quick_paste
    return (quick_paste,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) kostte één trainingsrun van een groot model alleen al aan GPU-uren miljoenen dollars. In [Welke AI-tool waarvoor](/course/open/start-ai-tools-landscape?lang=nl) kwamen de chatassistenten van veel mensen van een handvol bedrijven, en wat je plakt gaat naar de computers van deze bedrijven. En in [Filterbubbels en polarisatie](/course/open/soc-filter-bubbles?lang=nl) bepaalden een paar platforms wat mensen in feeds te zien kregen. Wie heeft dan de macht in AI? In deze les zie je wat de grootste modellen nodig hebben. Je meet met één getal hoe geconcentreerd een markt is, en je maakt kennis met twee vormen van kritiek op hoe een paar bedrijven data over alle anderen verzamelen.

    **Een voorbeeld uit het dagelijks leven.** In een dorp met één bakker bepaalt de bakker de prijs, en koop je daar brood of helemaal niet. In een dorp met tien bakkers moet elke bakker op de andere negen letten.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_cloud = L.guess(
        "cloud",
        question="Veel bedrijven huren computers voor AI in de cloud. Welk deel van de wereldwijde markt voor cloudinfrastructuur hadden de drie grootste aanbieders, Amazon, Microsoft en Google, samen in het derde kwartaal van 2025? Antwoord voordat je verder leest.",
        options={
            "fifth": "Ongeveer 20%",
            "two": "Ongeveer 40%",
            "right": "Ongeveer 63%",
            "most": "Ongeveer 90%, want er is bijna geen andere aanbieder meer",
        },
        reveal="**Ongeveer 63%.** Volgens Synergy Research Group, dat deze markt volgt, kwam in het derde kwartaal 63% van de uitgaven van bedrijven aan cloudinfrastructuur terecht bij Amazon, Microsoft en Google samen. Alle aanbieders samen ontvingen in dat kwartaal 106,9 miljard dollar.",
    )
    guess_cloud
    return (guess_cloud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Compute, data en talent.** De grootste modellen vragen drie dingen, en maar weinig bedrijven hebben alle drie. Het eerste is compute, in Nederlandse beleidsteksten rekenkracht: duizenden GPU's, maandenlang. Het AI Now Institute schrijft dat AI zich het afgelopen decennium steeds meer op een grotere schaal richtte, en dat de compute ligt bij een klein handjevol bedrijven met de zeggenschap over deze middelen. Anderen huren de compute van deze bedrijven: kleine bedrijven moeten volgens AI Now tegoed voor compute of andere afspraken met Big Tech regelen. Het tweede is data: tekst, beelden en wat mensen online doen, en een bedrijf met veel gebruikers verzamelt daar veel van. Het derde is talent: er zijn weinig mensen met de kennis om zulke modellen te bouwen en te trainen, en deze mensen gaan naar de plek met de compute. Volgens AI Now is talent zo een grote drempel om de markt te betreden, door de hoge kosten van compute.

        **Marktconcentratie.** **Marktconcentratie** zegt hoeveel van een markt in handen is van een paar bedrijven. Neem de cloud, waar bedrijven computers per uur huren. In het derde kwartaal van 2025 hadden Amazon, Microsoft en Google wereldwijd een marktaandeel van 29%, 20% en 13%. Daarna volgen veel kleinere aanbieders. Google staat op plek drie en is nog altijd bijna vier keer zo groot als Alibaba op plek vier. Synergy geeft de drie samen 63%; de afgeronde aandelen zijn samen 62, en deze les rekent daarmee.

        **De Herfindahl-index.** Hoe vang je concentratie in één getal? Het Amerikaanse ministerie van Justitie gebruikt de **Herfindahl-index**, of HHI: je kwadrateert het marktaandeel van elk bedrijf op de markt, en telt de uitkomsten op. De aandelen tellen in procenten, en zo telt een bedrijf met 30% voor 30 × 30 = 900 punten. Het ministerie geeft een voorbeeld: een markt van vier bedrijven met 30, 30, 20 en 20 procent heeft een HHI van 2.600. De index haalt 10.000 punten als één bedrijf de hele markt in handen heeft, 100 × 100, en komt dicht bij 0 als een markt over heel veel kleine bedrijven verdeeld is. Door het kwadraat tellen grote bedrijven veel zwaarder: één bedrijf van 30% telt voor 900 punten, en negen bedrijven van 10% samen ook.

        **Wanneer een markt geconcentreerd is.** De twee Amerikaanse diensten voor mededinging zijn het ministerie van Justitie en de Federal Trade Commission. Volgens deze diensten is een markt met een HHI van 1.000 tot en met 1.800 punten matig geconcentreerd, en boven 1.800 punten sterk geconcentreerd. Onder 1.000 geeft het ministerie geen naam; deze les noemt dat gering.

        **Fusies.** Bij een fusie tellen de aandelen van twee bedrijven op, en de index stijgt met twee keer het product van de twee aandelen: twee bedrijven van 15% worden één bedrijf van 30%, en 225 + 225 punten worden 900, een stijging van 450. Bij een fusie met een stijging van meer dan 100 punten in een sterk geconcentreerde markt gaan de diensten ervan uit dat de fusie de marktmacht vergroot: meer macht over prijzen en klanten, tenzij de bedrijven het tegendeel laten zien.

        **Surveillancekapitalisme.** Macht zit niet alleen in marktaandelen. Shoshana Zuboff, hoogleraar aan Harvard, beschrijft in het boek *The Age of Surveillance Capitalism* (2019) wat sommige bedrijven doen met wat mensen online doen. Zuboff noemt het **surveillancekapitalisme**: het eenzijdig opeisen van de privé-ervaringen van mensen als gratis grondstof, om er gedragsdata van te maken. Bedrijven rekenen met deze data, maken er voorspellingen van, en verkopen deze voorspellingen op markten voor toekomstig gedrag: een bedrijf voorspelt wat mensen gaan doen, en verkoopt deze voorspellingen, bijvoorbeeld aan adverteerders. Volgens Zuboff leerde Google het eerst om meer gedragsdata te verzamelen dan nodig was voor de diensten.

        **Datakolonialisme.** Nick Couldry en Ulises Mejias spreken in het boek *The Costs of Connection* (2019) van **datakolonialisme**: een opkomende orde waarin bedrijven het menselijk leven toe-eigenen, om er doorlopend data uit te halen voor winst. De twee auteurs vergelijken het met het kolonialisme van vroeger: in plaats van natuurlijke grondstoffen en arbeid wordt nu het menselijk leven toegeëigend, door het om te zetten in data. De data van velen stromen naar een paar bedrijven.

        **Wat het betekent.** Een paar bedrijven hebben de compute, veel van de gebruikers en daarmee de data, en veel van de mensen achter de grootste modellen. Marktaandelen en de Herfindahl-index maken één deel van deze macht meetbaar. Volgens de grenzen van het ministerie van Justitie is de cloud als geheel matig geconcentreerd, terwijl drie bedrijven samen 63% hebben, en de index hangt af van hoe je de markt afbakent. Surveillancekapitalisme en datakolonialisme zijn kritiek van een andere soort: kritiek op wat bedrijven doen met wat bedrijven over mensen verzamelen, en geen index meet dat.

        **Van onderzoek naar code.** De course maakt hier drie functies van. `hhi` geeft de Herfindahl-index van een markt, uit een dict met bedrijven en aandelen in procenten. `level` zegt hoe geconcentreerd een markt is volgens de index: `"high"` (sterk), `"moderate"` (matig) of `"low"` (gering). En `merged` geeft de aandelen van een markt nadat twee bedrijven fuseren.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Het gestippelde kader van 100 bij 100 staat voor een markt in handen van één bedrijf: 10.000 punten. Elk van de drie grootste cloudaanbieders krijgt een vierkant met het aandeel als zijde, en zo is de oppervlakte van het vierkant het aandeel in het kwadraat: Amazon 841 punten, Microsoft 400 en Google 169, samen 1.410. De overige 38% van de markt is verdeeld over veel bedrijven. Alibaba, de grootste daarvan, heeft ongeveer 3 tot 4%, want Google is bijna vier keer zo groot; zelfs als vierkanten van 4 bij 4, het grootst mogelijke, voegen de overige bedrijven hoogstens 148 punten toe. Zo ligt de hele markt tussen 1.410 en 1.558 punten, in het matige deel van de schaal, terwijl drie bedrijven samen 63% hebben.

        **De gegevens in code.** `C.CLOUD` is de dict `{"Amazon": 29, "Microsoft": 20, "Google": 13}`: de afgeronde aandelen van de drie grootste cloudaanbieders in het derde kwartaal van 2025, in procenten. `C.REST` is `38`, de rest van de markt volgens deze aandelen. `C.TREES` bevat een verzonnen markt van zeven bedrijven met namen van bomen, `C.FOUR` het voorbeeld van het ministerie van Justitie met vier bedrijven van 30, 30, 20 en 20 procent, en `C.TEN` tien verzonnen bedrijven van elk 10%. `C.HIGH` is `1800` en `C.MODERATE` is `1000`, de grenzen; `C.RISE` is `100`, de stijging waar de diensten op letten in een sterk geconcentreerde markt, en `C.MONOPOLY` is `10000`, de index van een markt met één bedrijf.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **marktconcentratie** | MARKT-kon-sen-TRAA-tsie | hoeveel van een markt in handen is van een paar bedrijven | `C.CLOUD` |
        | **Herfindahl-index** (HHI) | HER-fin-dahl-IN-deks | de som van de gekwadrateerde marktaandelen, in procenten, van alle bedrijven op een markt: van bijna 0 tot 10.000 punten | `hhi(shares)` |
        | **surveillancekapitalisme** | sur-vee-JAN-sə-kaa-pie-taa-LIS-mə | de naam van Zuboff voor het opeisen van wat mensen doen als grondstof voor data, en het verkopen van voorspellingen op basis daarvan | |
        | **datakolonialisme** | DAA-taa-koo-loo-nie-aa-LIS-mə | de naam van Couldry en Mejias voor het wegnemen van data uit het leven van mensen voor winst, vergeleken met het kolonialisme van vroeger | |
        """),
        L.watch_out("`C.CLOUD` bevat afgeronde aandelen van één kwartaal, en alleen van de drie grootste aanbieders. De bedrijven in `C.TREES` en `C.TEN`, en de fusies in de oefeningen, zijn verzonnen door de course."),
        L.watch_out("De index hangt af van hoe je de markt afbakent: de cloud als geheel, alleen GPU's om te trainen, of één land. Dezelfde bedrijven kunnen een klein aandeel hebben in een brede markt en een groot aandeel in een smalle markt."),
        L.watch_out("Een index boven 1.800 bewijst niet dat bedrijven macht misbruiken, en een index onder 1.000 bewijst niet dat bedrijven dat niet kunnen. De grenzen zijn een eerste teken, voor de diensten van de Verenigde Staten."),
        L.watch_out("Surveillancekapitalisme en datakolonialisme zijn kritiek: de namen zeggen wat de auteurs zien in hoe bedrijven data gebruiken. Het zijn geen metingen, zoals de Herfindahl-index."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je hoeveel macht een paar bedrijven hebben in een deel van AI:

        1. Benoem de markt: wat er verkocht wordt, aan wie, en waar.
        2. Zoek de aandelen van de bedrijven op, en het aandeel van de grootste samen.
        3. Reken de Herfindahl-index uit: kwadrateer elk aandeel in procenten, en tel de kwadraten op.
        4. Vergelijk de index met de grenzen: onder 1.000, van 1.000 tot en met 1.800, en boven 1.800.
        5. Tel bij een fusie de twee aandelen op, en kijk hoeveel de index stijgt.
        6. Kijk verder dan het getal: wie heeft de compute, de data en de mensen, en wat doen bedrijven met wat bedrijven verzamelen?
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe komt het voorbeeld van het ministerie van Justitie op 2.600? De cel kwadrateert een aandeel van 30 en een aandeel van 20, en telt de kwadraten van alle vier de bedrijven op. Daarna toont de cel `C.CLOUD` en `C.REST`, en telt de kwadraten van de drie grootste cloudaanbieders op. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(30 * 30, 20 * 20)
    print(30 * 30 + 30 * 30 + 20 * 20 + 20 * 20)
    print(C.CLOUD, C.REST)
    print(29 * 29 + 20 * 20 + 13 * 13)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Elk bedrijf van 30% telt voor `900` punten en elk bedrijf van 20% voor `400`, en zo geven de vier bedrijven `2600`: boven 1.800, sterk geconcentreerd. De drie grootste cloudaanbieders tellen voor 841, 400 en 169 punten, samen `1410`: matig geconcentreerd, en de rest van de markt voegt hoogstens 148 punten toe. In oefening 1 doet `hhi` dit voor elke markt; in oefening 2 geeft `level` het niveau van een index; in oefening 3 voegt `merged` twee bedrijven van een markt samen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_hhi():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De Herfindahl-index

        `hhi(shares)` geeft de Herfindahl-index van een markt. `shares` is een dict met de naam van elk bedrijf als key en het aandeel in procenten als waarde, zoals `C.CLOUD`. In de startcode begint `total` bij `0`, en de `for`-regel gaat door de paren van `shares.items()`: `firm` is de naam van een bedrijf, en `share` het aandeel. Elk bedrijf telt het aandeel in het kwadraat op bij `total`. Vervang de `...` door wat één bedrijf bijdraagt.

        De check roept `hhi(C.CLOUD)` aan, en dat moet `1410` geven. Daarna `hhi(C.TREES)`, dat `1550` moet geven. Daarna volgen meer gevallen, onder andere met een markt van één bedrijf en een lege markt.
        """),
        L.task("Laat `hhi` het kwadraat van elk aandeel optellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hhi():
    box_hhi = L.code_box("hhi", lines=6)
    box_hhi
    return (box_hhi,)


@app.cell(hide_code=True)
def check_hhi(box_hhi):
    result_hhi = L.check("hhi", box_hhi.value)
    result_hhi
    return (result_hhi,)


@app.cell(hide_code=True)
def hints_hhi():
    L.hints(
        "hhi",
        [
            "In de `for`-regel bevat `share` het aandeel van één bedrijf, in procenten. De index telt de aandelen in het kwadraat op: elk aandeel keer zichzelf. In Python verheft `**` een getal tot een macht, en zo is `5 ** 2` gelijk aan `25`. Wat telt één bedrijf op bij `total`?",
            "Reken het na: `C.CLOUD` bevat 29, 20 en 13, en 29 × 29 is 841, 20 × 20 is 400 en 13 × 13 is 169, samen 1.410. Een verborgen geval is `hhi({\"Solo\": 100})`, een markt van één bedrijf: dat moet `10000` geven.",
            "`        total = total + share ___ 2`",
        ],
        why="`share ** 2` is het aandeel keer zichzelf, en zo telt elk bedrijf het aandeel in het kwadraat op bij `total`, en de som is de Herfindahl-index. `share * share` geeft hetzelfde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_level():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe geconcentreerd?

        `level(index)` zegt hoe geconcentreerd een markt is volgens de Herfindahl-index `index`: `"high"` boven 1.800, `"moderate"` van 1.000 tot en met 1.800, en `"low"` onder 1.000. De startcode geeft al `"high"` terug als `index > 1800`, en `"low"` aan het eind. De tweede `if` draait alleen voor een index van 1.800 of minder, want voor de rest gaf de eerste `if` al een antwoord. Vervang de `...` na de tweede `if` door de vergelijking voor een matig geconcentreerde markt.

        De check roept `level(1410)` aan, en dat moet `"moderate"` geven. Daarna `level(500)`, dat `"low"` moet geven. Daarna volgen meer gevallen, onder andere met de grenzen 1.000 en 1.800 zelf.
        """),
        L.task("Laat `level` `\"moderate\"` geven van 1.000 tot en met 1.800."),
    ])
    return


@app.cell(hide_code=True)
def exercise_level():
    box_level = L.code_box("level", lines=7)
    box_level
    return (box_level,)


@app.cell(hide_code=True)
def check_level(box_level):
    result_level = L.check("level", box_level.value)
    result_level
    return (result_level,)


@app.cell(hide_code=True)
def hints_level():
    L.hints(
        "level",
        [
            "De eerste `if` gaf al `\"high\"` terug voor elke `index` boven 1.800, en zo hoeft de tweede `if` alleen te zeggen waar matig begint. Telt 1.000 zelf als matig, en welke vergelijking telt 1.000 mee: `>` of `>=`?",
            "Reken het na: 1.410 is minstens 1.000, en zo geeft `level(1410)` `\"moderate\"`; 500 is minder, en dan gaat de functie verder naar `return \"low\"`. Een verborgen geval is `level(1000)`: het ministerie van Justitie telt 1.000 als matig, en dat moet `\"moderate\"` geven.",
            "`    if index ___ 1000:`",
        ],
        why="`index >= 1000` is waar vanaf 1.000 zelf, en de eerste `if` nam alles boven 1.800 al, en zo geeft `level` `\"moderate\"` van 1.000 tot en met 1.800. De check toont eerst gevallen ver van de grens, en daar geeft `index > 1000` hetzelfde; alleen moet `level(1000)` `\"moderate\"` geven, niet `\"low\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_merged():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een fusie

        `merged(shares, a, b)` geeft de aandelen van een markt nadat de bedrijven met de namen `a` en `b` fuseren: het samengevoegde bedrijf houdt de naam `a`, en `b` verdwijnt. In de startcode begint `out` als een lege dict, en de `for`-regel kopieert elke `firm` met de `share` uit `shares.items()` naar `out`, behalve `b`: `if firm != b` slaat `b` over, want `!=` is waar als twee waarden verschillen. Daarna krijgt `out[a]` het aandeel van het samengevoegde bedrijf. Vervang de `...` door dat aandeel: de aandelen van `a` en `b` samen.

        De check roept `merged(C.TREES, "Cedar", "Elm")` aan, en dat moet `{"Ash": 20, "Birch": 20, "Cedar": 30, "Oak": 10, "Pine": 10, "Yew": 10}` geven. Daarna `merged(C.CLOUD, "Microsoft", "Google")`, dat `{"Amazon": 29, "Microsoft": 33}` moet geven. Daarna volgen meer gevallen, onder andere met een fusie van de enige twee bedrijven van een markt.
        """),
        L.task("Maak `out[a]` gelijk aan de aandelen van `a` en `b` samen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_merged():
    box_merged = L.code_box("merged", lines=8)
    box_merged
    return (box_merged,)


@app.cell(hide_code=True)
def check_merged(box_merged):
    result_merged = L.check("merged", box_merged.value)
    result_merged
    return (result_merged,)


@app.cell(hide_code=True)
def hints_merged():
    L.hints(
        "merged",
        [
            "`shares` bevat nog elk bedrijf, ook `b`, terwijl `out` geen `b` heeft. Zoek het aandeel van `a` en het aandeel van `b` op in `shares`, met vierkante haken, en tel de twee op. Wat komt er na `out[a] =`?",
            "Reken het na: in `C.TREES` heeft Cedar 15 en Elm 15, en zo heeft het samengevoegde Cedar 30. Een verborgen geval is `merged({\"A\": 60, \"B\": 40}, \"A\", \"B\")`: de twee bedrijven worden één bedrijf, en dat moet `{\"A\": 100}` geven.",
            "`    out[a] = shares[a] ___ shares[b]`",
        ],
        why="`shares[a] + shares[b]` telt het aandeel van `b` op bij dat van `a`, en zo heeft het samengevoegde bedrijf allebei, en tellen de aandelen van de markt nog op tot hetzelfde totaal.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een gratis app voor routes houdt elke dag bij waar de gebruikers heen gaan. De maker voorspelt met de ritten waar mensen straks zijn, en verkoopt winkels de kans om een advertentie te tonen aan iedereen in de buurt, volgens de voorspelling van de app.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke omschrijving past het best bij de les?",
        options={
            "high": "Een sterk geconcentreerde markt, want de app heeft veel gebruikers",
            "right": "Surveillancekapitalisme: gedrag als grondstof opgeëist en als voorspelling verkocht",
            "fuse": "Een fusie, want de maker en de winkels werken samen",
            "hygiene": "Privacyhygiëne: de gebruikers kozen zelf om de ritten te delen, na een controle van wat de app met elke rit doet, en lieten weg wat niet voor iedereen bedoeld is",
        },
        correct="right",
        why={
            "right": "Goed: de ritten zijn gedragsdata, en de voorspellingen op basis daarvan gaan naar winkels, zoals Zuboff het beschrijft. Welke bedrijven kunnen zulke data van miljoenen mensen verzamelen?",
            "high": "De Herfindahl-index kijkt naar de aandelen van de bedrijven op een markt, en dit geval zegt niets over andere bedrijven. Wat doet de maker met de ritten van de gebruikers?",
            "fuse": "Hier fuseert niemand: de winkels kopen advertenties, en de bedrijven blijven apart. Wat doet de maker met de ritten van de gebruikers?",
            "hygiene": "Privacyhygiëne is wat een gebruiker doet bij het delen; hier gaat het om wat de maker doet met de ritten. Hoe noemde de les dat?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) kostte één trainingsrun miljoenen dollars aan GPU-uren; hier zag je dat weinig bedrijven zoveel compute hebben, en dat drie bedrijven 63% van de cloud verhuren. In [Welke AI-tool waarvoor](/course/open/start-ai-tools-landscape?lang=nl) ging wat je in een chatassistent plakt naar de aanbieder; hier noemen critici het opeisen van wat mensen doen als grondstof surveillancekapitalisme. In [Filterbubbels en polarisatie](/course/open/soc-filter-bubbles?lang=nl) leerde een feed van wat mensen aanklikten; zulke kliks zijn het soort gedragsdata waar Zuboff over schrijft. Volgens jouw `hhi` geven de drie grootste cloudaanbieders 1.410 punten; volgens jouw `level` is dat matig geconcentreerd; en volgens jouw `merged` zou een verzonnen fusie van Microsoft en Google de index 520 punten laten stijgen, tot 1.930: sterk geconcentreerd. Hierna volgt op de route van dit domein *Open of gesloten: modellen als machtsvraag*: of open modellen de macht uit deze les spreiden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_hhi, result_level, result_merged):
    L.wrap_up(result_hhi, result_level, result_merged, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
