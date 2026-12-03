# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-general-purpose-technology. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-general-purpose-technology", "nl")
    C = L.checks   # first_year, era_growth en j_curve, de verzonnen aandelen, index en plannen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Taken, geen banen: automatisering en augmentatie](/course/open/soc-tasks-not-jobs?lang=nl) en [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tasks():
    quick_tasks = L.choice(
        "quick-tasks",
        question="AI helpt een verzonnen vertaler om eerste versies twee keer zo snel te vertalen, en de vertaler controleert elke versie nog steeds en maakt elke versie zelf af. Hoe heet dit in de taakbenadering?",
        options={
            "automation": "Automatisering, want AI doet een deel van het werk",
            "right": "Augmentatie: de vertaler houdt de taak, en AI maakt de taak sneller",
            "neither": "Geen van beide, want er verdwijnt geen taak",
            "job": "Automatisering van het hele beroep, want een vertaler met twee keer zo snelle eerste versies is straks voor geen enkele taak meer nodig",
        },
        correct="right",
        why={
            "right": "Goed: bij augmentatie houden mensen een taak en helpt een technologie om de taak sneller of beter te doen; bij automatisering neemt een machine de taak over. Waar kunnen de vrijgekomen uren van de vertaler heen?",
            "automation": "AI doet een deel van het werk, terwijl de vertaler de taak houdt en elke versie afmaakt. Welk woord past bij een taak in handen van mensen? Zie [Taken, geen banen: automatisering en augmentatie](/course/open/soc-tasks-not-jobs?lang=nl).",
            "neither": "Er verdwijnt geen taak, wel gaat er een twee keer zo snel, en dit heeft een eigen naam. Welke naam? Zie [Taken, geen banen: automatisering en augmentatie](/course/open/soc-tasks-not-jobs?lang=nl).",
            "job": "Eén taak gaat sneller; de andere taken van het beroep, zoals praten met klanten, blijven. Waar kijkt de taakbenadering naar? Zie [Taken, geen banen: automatisering en augmentatie](/course/open/soc-tasks-not-jobs?lang=nl).",
        },
    )
    quick_tasks
    return (quick_tasks,)


@app.cell(hide_code=True)
def quick_check_plot():
    quick_plot = L.choice(
        "quick-plot",
        question="Wat tekent `plt.plot([1899, 1923], [4, 53])`?",
        options={
            "flip": "Een lijn van (4, 1899) naar (53, 1923)",
            "bars": "Twee staven, 1899 en 1923 hoog",
            "right": "Een lijn van het punt (1899, 4) naar het punt (1923, 53)",
            "four": "Vier losse punten, één voor elk van de vier getallen in de twee lijsten, zonder lijn ertussen",
        },
        correct="right",
        why={
            "right": "Goed: `plt.plot` neemt eerst de x-waarden, hier de jaren langs de onderkant, en daarna de y-waarden, en verbindt de punten met een lijn. In het uitgewerkte voorbeeld tekent `plt.plot` het verzonnen aandeel van elektromotoren. Welke lijst maak je langer om het jaar 1927 toe te voegen?",
            "flip": "`plt.plot` neemt eerst de x-waarden, en daarna de y-waarden. Welke lijst komt langs de onderkant? Zie [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).",
            "bars": "Staven komen van `plt.bar`; `plt.plot` tekent iets anders. Welke soort grafiek verbindt punten met een lijn? Zie [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).",
            "four": "`plt.plot` koppelt de eerste lijst aan de tweede, één punt per paar, en verbindt de punten met een lijn. Hoeveel paren zijn er? Zie [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl).",
        },
    )
    quick_plot
    return (quick_plot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Taken, geen banen: automatisering en augmentatie](/course/open/soc-tasks-not-jobs?lang=nl) keek je naar wat AI doet met de taken van één beroep. Alleen: wanneer wordt een nieuwe technologie zichtbaar in de cijfers van een hele economie? De stoommachine, elektriciteit en de computer veranderden bijna elk soort werk, en toch duurde het telkens tientallen jaren voordat de gemeten productiviteit steeg. Met [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl) en je kennis van functies vind je het jaar waarin een technologie een niveau van gebruik haalde, reken je uit hoe snel de productiviteit groeide in elk tijdvak, en boots je na waarom de productiviteit eerst kan zakken en daarna stijgen.

    **Een voorbeeld uit het dagelijks leven.** Een café stapt over op een nieuw bestelsysteem. In de eerste weken helpt het café minder klanten per uur dan eerst: het personeel leert het systeem, en het café verandert de weg van een bestelling van de toonbank naar de keuken. Maanden later helpt het café meer klanten per uur dan ooit. Het nieuwe systeem vroeg nieuwe manieren van werken, en pas toen leverde het iets op.
    """)
    return


@app.cell(hide_code=True)
def predict_half():
    guess_half = L.guess(
        "half",
        question="In 1899 dreven elektromotoren minder dan 5 procent van de machines in fabrieken in de Verenigde Staten aan. Wanneer was dat net iets meer dan de helft? Antwoord voordat je verder leest.",
        options={
            "soon": "Rond 1905, binnen een paar jaar",
            "right": "Begin jaren 1920",
            "late": "Rond 1950, na de Tweede Wereldoorlog",
            "never": "Nooit, want stoommachines bleven voor fabrieken goedkoper, helemaal tot vandaag",
        },
        reveal="**Begin jaren 1920.** De economisch historicus Paul David vond dat elektromotoren in 1899 minder dan 5 procent van de machines in fabrieken aandreven, en pas begin jaren 1920 net iets meer dan de helft, veertig jaar na de eerste openbare elektriciteitscentrale. In Oefening 1 vindt `first_year` het jaar waarin een aandeel voor het eerst een niveau haalt.",
    )
    guess_half
    return (guess_half,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **General-purpose technologies.** Sommige technologieën veranderen bijna elke bedrijfstak. In 1992 schreven de economen Timothy Bresnahan en Manuel Trajtenberg dat hele tijdperken van groei draaien op een paar belangrijke technologieën, met de naam General Purpose Technologies, afgekort GPT's. Zo'n technologie is alomtegenwoordig: veel bedrijfstakken gebruiken de technologie als bouwsteen. De technologie kan uit zichzelf steeds beter worden. En verbeteringen in de technologie maken uitvindingen in de bedrijfstakken met deze technologie lonender. De voorbeelden in de publicatie: de stoommachine en de elektromotor hebben deze rol in het verleden misschien gespeeld. Vaak komt de computer erbij, en in 2017 rekenden Erik Brynjolfsson, Daniel Rock en Chad Syverson ook AI tot deze groep.

        **Overal, behalve in de cijfers.** Productiviteit is productie per gewerkt uur: hoeveel een economie maakt met één uur werk. In de jaren 1980 verspreidden computers zich door kantoren, en toch waren computers in de cijfers nauwelijks te zien. Op 12 juli 1987 schreef de econoom Robert Solow in de New York Times Book Review dat je het computertijdperk overal zag, behalve in de productiviteitscijfers. Dit raadsel, een technologie overal en toch een trage groei van de productiviteit, heet de Solow-paradox, of de **productiviteitsparadox**.

        **De dynamo.** In 1990 keek de economisch historicus Paul David terug naar elektriciteit. In 1899 leverden elektromotoren in de Verenigde Staten minder dan 5 procent van de mechanische aandrijving in fabrieken, de kracht achter de machines. Tot begin jaren 1920 deed elektriciteit weinig voor de groei van de productiviteit in fabrieken, en op dat moment was nog maar net iets meer dan de helft van de aandrijving elektrisch. Dat was veertig jaar na de opening van de eerste openbare elektriciteitscentrale. Volgens David kwam de winst pas toen fabrieken rond elektriciteit opnieuw werden ingericht, met een motor bij elke machine, een nieuwe indeling en nieuwe manieren van werken. Stoom ging ook traag: Nicholas Crafts vond in 2004 dat stoom in Groot-Brittannië voor 1830 weinig bijdroeg aan de groei, en de grootste invloed had ongeveer honderd jaar na de beroemde uitvinding van Watt.

        **Vertraging en de J-curve.** In 2017 stelden Brynjolfsson, Rock en Syverson vast dat de gemeten groei van de productiviteit in tien jaar gehalveerd was, terwijl AI steeds beter werd. Van de verklaringen woog vertraging volgens de drie waarschijnlijk het zwaarst. Net als de dynamo vraagt AI eerst andere veranderingen: het volle effect komt pas na golven van aanvullende vernieuwingen. Bedrijven moeten reorganiseren, mensen opleiden en nieuwe manieren van werken bedenken, en deze aanpassingen, organisatieveranderingen en nieuwe vaardigheden zijn te zien als een soort immaterieel kapitaal. Immaterieel kapitaal is wat een bedrijf opbouwt zonder fysieke vorm, zoals nieuwe processen en kennis. In 2021 voegden de drie eraan toe dat de nationale rekeningen deze investeringen vaak slecht meten. Bij zulke investeringen blijft de gemeten productie eerst achter bij de echte productie; zodra de investeringen iets opleveren, stijgt de gemeten productiviteit sneller. Eerst een dip, dan een stijging: de drie noemen dit de productiviteits-J-curve. Voor computerhardware en software in de Verenigde Staten kwam de totale factorproductiviteit na een correctie voor deze investeringen eind 2017 uit op 15,9 procent boven de officiële cijfers. Totale factorproductiviteit, kortweg TFP, meet hoeveel een economie maakt met al het werk en alle machines samen.

        **Van geschiedenis naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `first_year` vindt het eerste jaar waarin een aandeel in gebruik een niveau haalt, zoals de helft: hoe lang de verspreiding van een technologie duurde. `era_growth` rekent uit hoe snel een productiviteitsindex per jaar groeide in een tijdvak, om tijdvakken te vergelijken, zoals Solow en David deden. En `j_curve` bootst een bedrijf na met een deel van het werk in reorganiseren: dit werk levert niets op voor de statistiek, en toch verhoogt elk jaar ervan de productie in alle latere jaren.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Boven het verzonnen aandeel van elektromotoren in de aandrijving van fabrieken, getekend door de twee getallen van Paul David: onder 5 procent in 1899, en net over de helft begin jaren 1920. De lijn gaat in 1923 over de helft, 24 jaar na 1899. Onder de gemeten productiviteit van het verzonnen bedrijf met het plan `"steady"`, jaar voor jaar: een dip tot 85 in jaar 3 tijdens het reorganiseren, in jaar 5 weer boven 100, en aan het eind 130. Deze vorm is de J-curve.

        **De data in code.** `C.YEARS` bevat de jaren van 1899 tot en met 1927, met vier jaar ertussen, en `C.ELECTRIC` het verzonnen aandeel van elektromotoren in de aandrijving van fabrieken in elk van deze jaren, in procent. `C.COMPUTER_YEARS` en `C.COMPUTERS` doen hetzelfde voor een verzonnen aandeel werkenden met een computer op het werk, van 1975 tot en met 2005. `C.INDEX` is een dict met een verzonnen productiviteitsindex, productie per gewerkt uur met 1950 op 100, zoals `C.INDEX[1973]`, en dat is `160`. `C.PLANS` bevat de plannen van drie verzonnen bedrijven, `"steady"`, `"big"` en `"none"`: voor elk van 8 jaren het aandeel van het werk in reorganiseren, zoals `C.PLANS["big"]`, en dat is `[0.0, 0.3, 0.3, 0.0, 0.0, 0.0, 0.0, 0.0]`. `C.PAYOFF` is `50`, de opbrengst in de afbeeldingen.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **general-purpose technology** | DZJE-nuh-rul PUR-pus tek-NO-luh-dzjie | een technologie in gebruik in bijna elke bedrijfstak, steeds beter, en een bron van lonende nieuwe uitvindingen, zoals de stoommachine, elektriciteit en de computer | |
        | **productiviteit** | pro-duk-tie-vie-TEIT | productie per gewerkt uur: hoeveel er gemaakt wordt met één uur werk | `C.INDEX` |
        | **index** | IN-deks | een getal voor een verandering ten opzichte van een beginjaar, hier op 100 | `C.INDEX[1950]` |
        | **Solow-paradox** | SOO-loo-paa-raa-doks | een technologie is overal, en toch groeit de productiviteit traag: de winst komt jaren later | |
        | **vertraging** | ver-TRAA-ging | de tijd tussen de verspreiding van een technologie en de zichtbare winst in de cijfers | |
        | **aanvullende vernieuwing** | AAN-vul-len-de ver-NIEU-wing | een verandering als voorwaarde voor de opbrengst van een technologie, zoals een nieuwe indeling, nieuwe vaardigheden of een nieuwe manier van werken | |
        | **immaterieel kapitaal** | im-maa-tee-rie-EEL kaa-pie-TAAL | wat een bedrijf opbouwt zonder fysieke vorm, zoals nieuwe processen, opleiding en kennis, en de statistiek telt dit slecht | `C.PLANS` |
        | **productiviteits-J-curve** | pro-duk-tie-vie-TEITS-JEE-kur-vuh | de gemeten productiviteit zakt eerst zolang bedrijven in immaterieel kapitaal investeren, en stijgt daarna tot boven het oude niveau | `j_curve` |
        """),
        L.watch_out("De aandelen van elektromotoren en computers, de index en de bedrijven zijn verzonnen door de course: de lijn van elektromotoren gaat door de twee getallen van David, en de rest toont de ideeën van de bronnen, geen metingen. De groei per jaar van `era_growth` is een eenvoudig gemiddelde, de groei van het tijdvak gedeeld door het aantal jaren; economen laten groei meestal jaar na jaar op zichzelf voortbouwen, met een iets kleiner getal als uitkomst."),
        L.watch_out("Economen korten general-purpose technology af tot GPT, dezelfde drie letters als in ChatGPT, met daar een andere betekenis. Deze course schrijft de term voluit, om de twee uit elkaar te houden."),
        L.watch_out("Een J-curve is geen belofte. Het model laat zien waarom een dip voor een winst kan komen; of de winst komt, hangt af van de vraag of de technologie en het reorganiseren werken. Een dip alleen zegt niets, in geen van beide richtingen, en de geschiedenis van stoom en elektriciteit voorspelt niet wat AI gaat doen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om na te gaan wanneer een general-purpose technology zichtbaar wordt in de cijfers:

        1. Zoek uit wanneer de technologie zich verspreidde: het eerste jaar waarin het aandeel in gebruik een niveau haalde, zoals de helft.
        2. Meet de productiviteit als groei per jaar, in tijdvakken voor, tijdens en na de verspreiding.
        3. Zoek naar de vertraging: de groei kan jaren traag blijven terwijl de technologie zich verspreidt.
        4. Zoek naar de verborgen investeringen: reorganiseren, opleiden en nieuwe manieren van werken, en de statistiek telt deze niet als productie.
        5. Verwacht een dip voor een stijging bij grote investeringen van deze soort, en kijk later of de stijging kwam.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat het eerste en het zevende jaar van de elektromotoren zien met de aandelen. Daarna deelt de cel twee standen van de index op elkaar, en laat het plan van het bedrijf `"big"` zien. Tot slot tekent de cel het aandeel van elektromotoren als lijngrafiek. Voer de cel uit.
    """)
    return


@app.cell
def example_shares():
    import matplotlib.pyplot as plt

    print(C.YEARS[0], C.ELECTRIC[0])
    print(C.YEARS[6], C.ELECTRIC[6])
    print(C.INDEX[1995] / C.INDEX[1973])
    print(C.PLANS["big"])

    plt.plot(C.YEARS, C.ELECTRIC)
    plt.title("elektromotoren in fabrieken")
    plt.xlabel("jaar")
    plt.ylabel("aandeel van de aandrijving, in %")
    plt.show()
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        In 1899 is het verzonnen aandeel `4` procent, en in 1923 `53`: de twee getallen van Paul David, onder 5 procent en net over de helft. `C.INDEX[1995] / C.INDEX[1973]` geeft `1.25`: van 1973 tot 1995 groeide de index tot 1,25 keer de stand van 1973, een groei van 25 procent. Het bedrijf met het plan `"big"` steekt in jaar 2 en 3 telkens 30 procent van het werk in reorganiseren, en daarna niets meer. De grafiek toont een trage start en een steilere klim: de weg van 4 procent naar over de helft duurde 24 jaar. In Oefening 1 vindt `first_year` zulke jaren; in Oefening 2 maakt `era_growth` van een verhouding als `1.25` een groei per jaar; in Oefening 3 rekent `j_curve` uit wat een plan doet met de gemeten productiviteit.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_first_year():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wanneer werd een niveau gehaald?

        `first_year(years, shares, level)` geeft het eerste jaar waarin een aandeel `level` haalt, of `None` als het aandeel dit niveau nooit haalt. `years` is een lijst met jaren zoals `C.YEARS`, `shares` een lijst zoals `C.ELECTRIC` met een aandeel in procent voor elk jaar, en `level` een aandeel zoals `50`. Met `range(len(years))` gaat de loop de posities `i` van de lijsten langs, van het eerste jaar tot het laatste; zodra de voorwaarde klopt, geeft `return years[i]` dat jaar. Na de loop volgt `return None`. Vervang de `...` door een voorwaarde: het aandeel van jaar `i` haalt `level`, met een aandeel op of boven dit niveau.

        De check roept eerst `first_year(C.YEARS, C.ELECTRIC, 50)` aan, en dat moet `1923` geven. Daarna `first_year(C.YEARS, C.ELECTRIC, 25)`, en dat moet `1915` geven. Daarna volgen meer gevallen, onder andere met de computers, een aandeel precies op het niveau en een niveau dat de reeks nooit haalt.
        """),
        L.task("Laat de voorwaarde kloppen zodra het aandeel van jaar i het niveau haalt."),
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
            "`shares[i]` is het aandeel in het jaar op positie `i`, `level` het niveau om te halen, en `years[i]` het jaar zelf. Welk teken zegt dat een getal minstens zo groot is als een ander getal?",
            "Controleer met de hand met `first_year(C.YEARS, C.ELECTRIC, 14)`: de aandelen beginnen met 4, 8 en dan 14, in 1907. Een aandeel van precies 14 haalt een niveau van 14, dus verwacht de check `1907`.",
            "`        if shares[i] ___ level:`",
        ],
        why="`shares[i] >= level` klopt vanaf het eerste jaar met een aandeel op of boven het niveau. De check laat eerst niveaus zien waar geen aandeel precies op uitkomt, dus geeft `>` daar hetzelfde; toch moet `first_year(C.YEARS, C.ELECTRIC, 14)` de waarde `1907` geven, en geen `1911`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_era_growth():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe snel groeide de productiviteit?

        `era_growth(index, start, end)` geeft de gemiddelde groei per jaar van een productiviteitsindex van het jaar `start` tot het jaar `end`, in procent, afgerond op 2 decimalen. `index` is een dict zoals `C.INDEX`, met een jaar als key en de stand van de index als waarde, en `start` en `end` zijn jaren zoals `1950` en `1973`. `years` is de lengte van het tijdvak. `growth` is de groei over het hele tijdvak, in procent: de stand aan het eind gedeeld door de stand aan het begin, min 1, keer 100. Van 100 naar 160 is `1.6` keer zo veel, een groei van 60 procent. `round(growth / years, 2)` verdeelt deze groei over de jaren. Vervang de `...` door de stand van `end` gedeeld door de stand van `start`.

        De check roept eerst `era_growth(C.INDEX, 1950, 1973)` aan, en dat moet `2.61` geven. Daarna `era_growth(C.INDEX, 1950, 1995)`, en dat moet `2.22` geven. Daarna volgen meer gevallen, onder andere met tijdvakken met een latere start.
        """),
        L.task("Deel de stand van de index bij end door de stand bij start."),
    ])
    return


@app.cell(hide_code=True)
def exercise_era_growth():
    box_era_growth = L.code_box("era_growth", lines=5)
    box_era_growth
    return (box_era_growth,)


@app.cell(hide_code=True)
def check_era_growth(box_era_growth):
    result_era_growth = L.check("era_growth", box_era_growth.value)
    result_era_growth
    return (result_era_growth,)


@app.cell(hide_code=True)
def hints_era_growth():
    L.hints(
        "era_growth",
        [
            "`index[end]` is de stand van de index in het jaar `end`, `index[start]` de stand in het jaar `start`, en `growth` de groei over het hele tijdvak. Welk teken geeft hoeveel keer zo groot het ene getal is als het andere?",
            "Controleer met de hand met `era_growth(C.INDEX, 1995, 2005)`: de index gaat van 200 naar 260, en 260 gedeeld door 200 is 1,3, een groei van 30 procent. Verdeeld over 10 jaar is dat `3.0` procent per jaar.",
            "`    growth = 100 * (index[end] ___ index[start] - 1)`",
        ],
        why="`index[end] / index[start]` zegt hoeveel keer zo groot de index aan het eind is als aan het begin. De check laat eerst tijdvakken zien met een start in 1950, bij een index van 100, dus geeft delen door 100 daar hetzelfde; toch moet `era_growth(C.INDEX, 1973, 1995)` de waarde `1.14` geven, en geen `4.55`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_j_curve():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Waarom de productiviteit eerst zakt

        `j_curve(invest, payoff)` geeft de gemeten productiviteit van een verzonnen bedrijf in elk jaar, als lijst. `invest` is een plan zoals `C.PLANS["steady"]`: voor elk jaar het aandeel van het werk in reorganiseren, werk zonder opbrengst voor de statistiek. `payoff` is een getal zoals `50`: de punten gemeten productiviteit erbij in elk later jaar voor één heel jaar reorganiseren. `stock` telt de aandelen van de eerdere jaren op, en begint bij `0`; `measured` begint als lege lijst. In elk jaar is `now` de productiviteit van dat jaar: `100 * (1 - share)` voor het werk met nog wel productie, plus de opbrengst van de eerdere jaren. `measured.append` voegt deze waarde toe aan de lijst, afgerond op 1 decimaal met `round`. Vervang de `...` door deze opbrengst: `payoff` punten voor elk heel jaar in `stock`.

        De check roept eerst `j_curve(C.PLANS["steady"], 50)` aan, en dat moet `[100.0, 90.0, 85.0, 95.0, 115.0, 130.0, 130.0, 130.0]` geven. Daarna `j_curve(C.PLANS["big"], 50)`, en dat moet `[100.0, 70.0, 85.0, 130.0, 130.0, 130.0, 130.0, 130.0]` geven. Daarna volgen meer gevallen, onder andere met andere opbrengsten en met een leeg plan.
        """),
        L.task("Tel de opbrengst op van elk heel jaar reorganiseren in stock."),
    ])
    return


@app.cell(hide_code=True)
def exercise_j_curve():
    box_j_curve = L.code_box("j_curve", lines=9)
    box_j_curve
    return (box_j_curve,)


@app.cell(hide_code=True)
def check_j_curve(box_j_curve):
    result_j_curve = L.check("j_curve", box_j_curve.value)
    result_j_curve
    return (result_j_curve,)


@app.cell(hide_code=True)
def hints_j_curve():
    L.hints(
        "j_curve",
        [
            "`stock` bevat de opgetelde aandelen reorganiseren van de eerdere jaren, `payoff` de opbrengst van één heel jaar ervan, en `share` het aandeel van dit jaar. `now` is de productiviteit van dit jaar. Welk teken vermenigvuldigt twee getallen?",
            "Controleer met de hand met `j_curve(C.PLANS[\"steady\"], 20)` in jaar 3: het aandeel is 0,2, en het werk met productie geeft 80; de 0,1 van jaar 2 voegt 20 keer 0,1 toe, 2 punten. Samen is dat 82,0.",
            "`        now = 100 * (1 - share) + payoff ___ stock`",
        ],
        why="`payoff * stock` telt `payoff` punten op voor elk heel jaar reorganiseren in de eerdere jaren. De check laat eerst een opbrengst van 50 zien, dus geeft `50 * stock` daar hetzelfde; toch moet `j_curve(C.PLANS[\"steady\"], 20)` de waarde `[100.0, 90.0, 82.0, 86.0, 100.0, 112.0, 112.0, 112.0]` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een verzonnen bedrijf voert een AI-systeem in voor het kantoorwerk. Een jaar later is de productie per uur lager dan eerst: het personeel besteedt uren aan opleiding, en het bedrijf verandert de weg van het werk van het ene team naar het volgende. Een manager wil het project stoppen.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat zegt de productiviteits-J-curve over deze zaak?",
        options={
            "stop": "Stoppen: een systeem met een lagere productiviteit werkt niet",
            "right": "De dip kan de prijs van het reorganiseren zijn, en de cijfers tellen dit niet; kijk later of de opbrengst komt",
            "ignore": "Productiviteitscijfers doen er niet toe bij een nieuwe technologie",
            "always": "Doorgaan wat er ook gebeurt, want elke general-purpose technology levert uiteindelijk iets op, voor elk bedrijf met zo'n technologie",
        },
        correct="right",
        why={
            "right": "Goed: zolang een bedrijf werk steekt in opleiden en reorganiseren, blijft de gemeten productie achter; de opbrengst komt pas later, als er een opbrengst komt. Een dip alleen zegt niets, in geen van beide richtingen, dus helpt het om vooraf te zeggen wat het bedrijf verwacht, en wanneer. Welke van je functies laat zo'n dip zien?",
            "stop": "Een dip kan de prijs zijn van investeringen buiten de cijfers, zoals opleiding en nieuwe manieren van werken. Wat komt er volgens de J-curve na de dip?",
            "ignore": "De cijfers doen ertoe, op het juiste moment: tijdens het reorganiseren missen de cijfers de investeringen. Wanneer zou je opnieuw meten?",
            "always": "Een J-curve is geen belofte: een technologie kan in een bedrijf ook niets opleveren. Wat zou je later nagaan?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Taken, geen banen: automatisering en augmentatie](/course/open/soc-tasks-not-jobs?lang=nl) keek je naar de taken van één beroep; hier keek je naar een hele economie over tientallen jaren, met de grafieken van [Getallen tekenen: lijngrafiek, scatter plot en staafdiagram](/course/open/py-plotting?lang=nl). Volgens je `first_year` ging het verzonnen aandeel van elektromotoren in 1923 over de helft, 24 jaar na 1899, en het aandeel van computers in 2000. Volgens je `era_growth` groeide de verzonnen index van 1950 tot 1973 met 2,61 procent per jaar, van 1973 tot 1995 met slechts 1,14, en van 1995 tot 2005 met 3,0. Volgens je `j_curve` zakt het bedrijf met het plan `"big"` tot 70 en het bedrijf met `"steady"` tot 85, en allebei eindigen op 130. Hierna volgt op de route van dit domein *Welke banen zijn blootgesteld, en waar het eerst zichtbaar wordt*: welke banen AI het meest raakt, en waar de gevolgen het eerst te zien zijn.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_era_growth, result_first_year, result_j_curve):
    L.wrap_up(result_first_year, result_era_growth, result_j_curve, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
