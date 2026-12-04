# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-digital-sovereignty. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-digital-sovereignty", "nl")
    C = L.checks   # per_person, per_person_eur en outside, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [De AI-race en de racemetafoor](/course/open/soc-ai-race?lang=nl) en [De computer van een ander: de cloud](/course/open/sys-cloud?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_race():
    quick_race = L.choice(
        "quick-race",
        question="In het racespel van de course is twee keer voorzichtig voor elke kant 3 waard en twee keer snel 1; snel gaan tegen een voorzichtige rivaal is 5 waard, en voorzichtig blijven tegen een snelle rivaal 0. Welk paar keuzes is stabiel?",
        options={
            "careful": "Twee keer voorzichtig, want dat geeft elke kant het meest",
            "right": "Twee keer snel, al krijgt elke kant slechts 1",
            "mixed": "Eén snel en één voorzichtig",
            "none": "Geen paar: elke kant wint altijd iets bij een wissel",
        },
        correct="right",
        why={
            "right": "Goed: snel is het beste antwoord op beide keuzes van de rivaal, en zo wint geen van beide kanten iets door van twee keer snel weg te wisselen, terwijl twee keer voorzichtig elk 3 zou geven. Wat kan een regio doen met een grote achterstand in zo'n race?",
            "careful": "Twee keer voorzichtig geeft elk 3, alleen geeft snel gaan tegen een voorzichtige rivaal 5, en zo wint elke kant iets bij een wissel. Waar wint geen kant iets bij een wissel? Zie [De AI-race en de racemetafoor](/course/open/soc-ai-race?lang=nl).",
            "mixed": "De voorzichtige kant krijgt 0 en zou 1 krijgen door ook snel te gaan, en wint iets bij een wissel. Welk paar houdt stand? Zie [De AI-race en de racemetafoor](/course/open/soc-ai-race?lang=nl).",
            "none": "Vanuit twee keer snel krijgt een kant bij een wissel naar voorzichtig 0 in plaats van 1, en wint niets. Welk paar is dat? Zie [De AI-race en de racemetafoor](/course/open/soc-ai-race?lang=nl).",
        },
    )
    quick_race
    return (quick_race,)


@app.cell(hide_code=True)
def quick_check_cloud():
    quick_cloud = L.choice(
        "quick-cloud",
        question="Een bedrijf in Nederland huurt GPU's in een datacenter in Frankfurt, bij een aanbieder met een Amerikaans moederbedrijf. De eigen regel van het bedrijf zegt: het datacenter en het bedrijf van de aanbieder moeten allebei in de EU zitten. Past het aanbod bij de regel?",
        options={
            "yes": "Ja: het datacenter staat in Duitsland, binnen de EU",
            "right": "Nee: het bedrijf zit in de VS, onder de Amerikaanse wet",
            "firm": "Ja, zolang het huurbedrijf zelf in de EU zit",
            "never": "Nee: data mag volgens de regels van de EU nooit uit Nederland weg",
        },
        correct="right",
        why={
            "right": "Goed: met de CLOUD Act kan een Amerikaanse rechter een Amerikaans bedrijf bevelen om data in het buitenland af te geven, en de plek van het datacenter alleen beslist het niet. Hoeveel van zulke aanbiedingen zou Europa hebben zonder Amerikaanse bedrijven?",
            "yes": "Het datacenter past, alleen vraagt de regel om allebei, en het bedrijf zit in de VS. Wat kan een Amerikaanse rechter vragen van een Amerikaans bedrijf? Zie [De computer van een ander: de cloud](/course/open/sys-cloud?lang=nl).",
            "firm": "De regel gaat over het datacenter en het bedrijf van de aanbieder, niet over het bedrijf dat huurt. Waar zit het bedrijf van de aanbieder? Zie [De computer van een ander: de cloud](/course/open/sys-cloud?lang=nl).",
            "never": "Data mag in een ander land van de EU staan; de regel vraagt alleen dat het datacenter en het bedrijf in de EU zitten. Welke van de twee zit er niet? Zie [De computer van een ander: de cloud](/course/open/sys-cloud?lang=nl).",
        },
    )
    quick_cloud
    return (quick_cloud,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [De AI-race en de racemetafoor](/course/open/soc-ai-race?lang=nl) zag je de VS en China racen om de leiding in AI, met Europa ver achter, op drie opvallende modellen in 2024. In [De computer van een ander: de cloud](/course/open/sys-cloud?lang=nl) zag je dat ook het land van het bedrijf bepaalt welke wet geldt, en dat soevereine compute compute is waarover een land of regio zelf de zeggenschap heeft. Samen roept dat een vraag op voor Europa: wat als de clouds, chips en modellen waarop Europa draait vooral in handen van anderen zijn? In september 2024 concludeerde een rapport van Mario Draghi voor de Europese Commissie dat Europa veel te weinig investeert om bij te blijven. In deze les kijk je hoe afhankelijk Europa is, wat digitale soevereiniteit betekent, en wat industriebeleid is: de chipswetten van de VS en de EU, en de AI-fabrieken van de EU. Daarna reken je in code uit wat zulke plannen per persoon betekenen, en hoeveel van een markt van elders komt.

    **Een voorbeeld uit het dagelijks leven.** Je huurt een huis. Dat is goedkoop en makkelijk, en de verhuurder repareert het dak. Alleen bepaalt de verhuurder de huur, en kan de verhuurder het huis verkopen. Kopen geeft je zeggenschap, kost in één keer veel geld, en daarna repareer je het dak zelf. Huren kan een prima keuze zijn, zolang je weet wat je doet als de verhuurder de regels verandert. Landen staan voor dezelfde keuze bij clouds, chips en modellen.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_cloud = L.guess(
        "cloud-share",
        question="In 2017 hadden Europese cloudaanbieders 29% van de cloudmarkt in Europa. Hoe groot was het aandeel van deze aanbieders in 2024? Antwoord voordat je verder leest.",
        options={
            "small": "Ongeveer 2%",
            "right": "Ongeveer 15%",
            "same": "Ongeveer 29%, net als in 2017",
            "more": "Ongeveer 45%",
        },
        reveal="**Ongeveer 15%.** Volgens Synergy Research Group daalde het aandeel van Europese aanbieders van 29% in 2017 naar 15% in 2022, en sindsdien blijft het rond 15%, terwijl de markt zelf groeide tot 61 miljard euro in 2024. Amazon, Microsoft en Google hebben samen 70% van de markt. Waar Europa nog meer van afhangt, lees je hieronder.",
    )
    guess_cloud
    return (guess_cloud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Hoe afhankelijk Europa is.** Wat volgt is de stand van december 2026. Synergy Research Group telt wie de cloud verkoopt in Europa: drie grote aanbieders uit de VS, Amazon, Microsoft en Google, hebben samen 70% van de markt. Europese aanbieders hadden in 2024 15% van de markt, tegen 29% in 2017. Voor modellen telde de AI Index in 2024 40 opvallende AI-modellen uit de VS, 15 uit China en drie uit Europa. Voor chips schrijft het rapport-Draghi dat 75 tot 90% van de capaciteit om chips te maken in Azië staat. Volgens de Raad van de EU maakt de EU in 2026 minder dan 10% van de chips ter wereld, en voor de meest geavanceerde chips hangt de EU bijna helemaal af van de VS en Azië. In een toespraak voor het Europees Parlement zei Draghi dat Europeanen meer dan 80% van de eigen digitale technologie invoeren, en dat slechts vier van de vijftig grootste techbedrijven ter wereld Europees zijn.

        **Eigen keuzes maken.** **Digitale soevereiniteit** is het vermogen van een land of regio, zoals de EU, om eigen keuzes te maken over digitale technologie en data, zonder te afhankelijk te zijn van buitenlandse bedrijven of overheden. Soevereine compute is daar een deel van: compute op eigen grondgebied en onder eigen wetten. De EU gebruikt de woorden zelf: toen de chipswet van de EU inging, stond digitale soevereiniteit in de kop van het nieuwsbericht van de Europese Commissie. Digitale soevereiniteit betekent niet alles zelf maken: geen land maakt elke chip, elke cloud en elk model alleen. De vraag is welke afhankelijkheid een risico is. Denk aan een aanbieder onder een buitenlandse wet, als bij de CLOUD Act, of aan chips uit een paar fabrieken ver weg.

        **Het rapport-Draghi.** In september 2023 vroeg Ursula von der Leyen, voorzitter van de Europese Commissie, aan Mario Draghi om een rapport over de toekomst van het Europese concurrentievermogen. Het rapport verscheen op 9 september 2024, met als belangrijkste conclusie dat Europa te weinig investeert. In een toespraak voor het Europees Parlement op 17 september 2024 noemde Draghi een bedrag: elk jaar 750 tot 800 miljard euro aan extra investeringen. Volgens het rapport moet het aandeel van investeringen in Europa met ongeveer 5 procentpunt van het bbp stijgen, tot een niveau van de jaren zestig en zeventig. Het Marshallplan, waarmee de VS na de Tweede Wereldoorlog Europa hielpen opbouwen, voegde van 1948 tot 1951 elk jaar ongeveer 1 tot 2% van het bbp toe. Volgens Draghi zou de inspanning meer dan twee keer zo groot zijn als het Marshallplan. Over technologie meldt het rapport dat het aandeel van de EU in de wereldwijde omzet van techbedrijven daalde van 22% in 2013 naar 18% in 2023, terwijl het aandeel van de VS steeg van 30% naar 38%. Voor AI stelde Draghi voor dat de EU de eigen bedrijven helpt door het unieke netwerk van supercomputers open te stellen.

        **Een industrie sturen.** **Industriebeleid** is wat een overheid doet om de economie te sturen naar industrieën naar eigen keuze: met subsidies, belastingvoordelen, publieke projecten en voorwaarden voor bedrijven. Chips zijn het duidelijkste voorbeeld in AI. Op 9 augustus 2022 tekende president Biden de Amerikaanse CHIPS and Science Act. Volgens het Witte Huis maken de VS ongeveer 10 procent van de chips ter wereld, en komt 75 procent van de wereldwijde productie uit Oost-Azië. De wet geeft 52,7 miljard dollar voor chips: 39 miljard voor fabrieken, 13,2 miljard voor onderzoek en voor de opleiding van werknemers, en de rest voor beveiliging, plus een belastingvoordeel van 25 procent op investeringen in chipfabrieken. De wet stelt een voorwaarde: bedrijven met steun bouwen geen bepaalde fabrieken in China en in andere landen waar de VS zich zorgen over maken.

        De EU Chips Act ging in op 21 september 2023. Volgens de Commissie moet de wet leiden tot meer dan 43 miljard euro aan publieke investeringen. Het doel is een verdubbeling van het aandeel van de EU op de wereldmarkt, van ongeveer 10% tot 20% in 2030. In 2025 oordeelde de Europese Rekenkamer dat de EU dat doel van 20% in 2030 zeer waarschijnlijk niet haalt. Een eigen voorspelling van de Commissie komt uit op 11,7% in 2030, tegen 9,8% in 2022, en volgens de Rekenkamer heeft de EU dringend een realistischer kijk op de eigen chipstrategie nodig. Volgens de Raad hielp de wet tot 2026 meer dan 52 miljard euro aan publieke en private investeringen los te maken, en in juni 2026 stelde de Commissie een tweede versie van de chipswet voor.

        Voor AI zelf bouwt de EU AI-fabrieken rond de eigen publieke supercomputers, via de EuroHPC Joint Undertaking. Volgens de Commissie zijn AI-fabrieken dynamische ecosystemen voor innovatie, samenwerking en ontwikkeling. In oktober 2026 waren er 19 AI-fabrieken in 16 landen, met tot 10 miljard euro via EuroHPC van 2021 tot 2027. Een daarvan staat in Groningen: het kabinet en de regio staken er 130 miljoen euro in en vroegen de EU om nog 70 miljoen, samen 200 miljoen, voor een fabriek op volle kracht begin 2027, als alles volgens plan gaat. In februari 2025 lanceerde de Commissie InvestAI, een plan om 200 miljard euro aan investeringen in AI los te maken, met een fonds van 20 miljard euro voor AI-gigafabrieken met meer dan 100.000 geavanceerde AI-processors. Een oproep om belangstelling te tonen leverde 77 voorstellen op, op 60 plekken in 16 lidstaten, en de officiële oproep verscheen in juli 2026.

        **Wat het betekent.** Een bedrag van miljarden zegt op zichzelf weinig. Twee stappen maken bedragen vergelijkbaar: zet alle bedragen in één munt, en deel elk bedrag door het aantal mensen waarvoor het bedoeld is. Dan komen de 43 miljard euro van de EU Chips Act neer op ongeveer 95 euro per Europeaan, en de 52,7 miljard dollar van de US CHIPS Act, tegen de koers van de dag van ondertekening, op ongeveer 155 euro per Amerikaan. De 800 miljard euro per jaar van het rapport-Draghi komen neer op ongeveer 1.776 euro per Europeaan, elk jaar weer. Afhankelijkheid meet je als aandeel: het deel van een markt in handen van aanbieders van buiten de eigen regio. In de cloudmarkt van Europa is dat deel 85%.

        **Van onderzoek naar code.** `per_person(amount, people)` geeft de euro's per persoon voor een bedrag `amount` in miljarden euro en een aantal mensen `people` in miljoenen. `per_person_eur(dollars, rate, people)` maakt van een bedrag in dollars eerst euro's, tegen een koers `rate` in dollars voor één euro. `outside(market, home)` telt de delen op van een markt als `C.CLOUD` in handen van aanbieders waarvan de regio niet `home` is.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan twee balken: de cloudmarkt in Europa in 2024, en de opvallende AI-modellen van 2024. In elke balk is het Europese deel omlijst en zijn de delen van buiten Europa gevuld: 85% van de markt, en 55 van de 58 modellen. Daaronder vier plannen per persoon in de eigen regio: de US CHIPS Act ongeveer 155 euro per Amerikaan, de EU Chips Act ongeveer 95 euro per Europeaan, de AI-fabrieken ongeveer 22 en InvestAI ongeveer 444. Onderaan het jaarbedrag van het rapport-Draghi: tot 1.776 euro per Europeaan, elk jaar weer.

        **De gegevens in code.** `C.EU` is `450.4`, de inwoners van de EU in miljoenen op 1 januari 2025, en `C.US` is `333.3`, de inwoners van de VS in miljoenen in 2022. `C.RATE` is `1.0234`, het aantal dollars voor één euro op 9 augustus 2022. `C.CLOUD` is `[("Amazon, Microsoft and Google", "US", 70), ("European providers", "EU", 15), ("others", "other", 15)]`: elke rij een aanbieder of een groep aanbieders, de regio van de bedrijven, en het deel van de markt in procenten. `C.MODELS` bevat de opvallende modellen van 2024 in dezelfde vorm, met een aantal modellen als deel. `C.per_person`, `C.per_person_eur` en `C.outside` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **digitale soevereiniteit** | di-gie-TAA-luh swe-vuh-REIN-ie-teit | het vermogen van een land of regio, zoals de EU, om eigen keuzes te maken over digitale technologie en data, zonder te afhankelijk te zijn van buitenlandse bedrijven of overheden | `C.outside(C.CLOUD, "EU")` |
        | **industriebeleid** | in-dus-TRIE-buh-leit | wat een overheid doet om de economie te sturen naar industrieën naar eigen keuze, met subsidies, belastingvoordelen, publieke projecten en voorwaarden, zoals de chipswetten van de VS en de EU | `C.per_person(43, C.EU)` |
        """),
        L.watch_out("Marktaandelen, aantallen modellen en de stand van elk plan zijn momentopnames: deze les geeft de stand van december 2026, en plannen als een tweede chipswet veranderen nog."),
        L.watch_out("Bedragen per persoon vergelijken de omvang van plannen, niet wat de plannen opleveren: de plannen gaan over verschillende jaren, de 43 miljard euro van de EU Chips Act bevatten geld van lidstaten, en InvestAI telt ook private investeringen mee."),
        L.watch_out("De wisselkoers van één dag maakt van dollars euro's voor een vergelijking; tegen de koers van een andere dag is het bedrag in euro anders."),
        L.watch_out("Digitale soevereiniteit is niet hetzelfde als alles zelf maken: geen land maakt elke chip, elke cloud en elk model alleen, en de vraag is welke afhankelijkheid een risico is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo weeg je een plan voor digitale soevereiniteit:

        1. Vraag over welke afhankelijkheid het plan gaat: clouds, chips, modellen of mensen.
        2. Meet de afhankelijkheid: welk deel van de markt is in handen van aanbieders van elders?
        3. Zet elk bedrag in één munt, tegen de koers van een dag naar keuze, en noem de datum.
        4. Deel door het aantal mensen waarvoor het plan bedoeld is, en zeg over welke jaren het gaat.
        5. Vraag wat meetelt: alleen publiek geld, of ook private investeringen.
        6. Vergelijk het doel met het resultaat tot nu toe, en geef elk getal een datum.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe groot zijn deze plannen, en hoe afhankelijk is Europa? De cel toont wat de EU Chips Act en InvestAI per Europeaan betekenen. Daarna wat de US CHIPS Act per Amerikaan betekent, in euro. Daarna hoeveel van de cloudmarkt in Europa, en van de opvallende modellen van 2024, van buiten Europa komt. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(round(C.per_person(43, C.EU), 2), round(C.per_person(200, C.EU), 2))
    print(round(C.per_person_eur(52.7, C.RATE, C.US), 2))
    print(C.outside(C.CLOUD, "EU"), C.outside(C.MODELS, "EU"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `95.47 444.05`: het publieke geld van de EU Chips Act komt neer op ongeveer 95 euro per Europeaan, en InvestAI, met 200 miljard euro aan publieke en private investeringen, op ongeveer 444. `154.5`: de US CHIPS Act komt neer op ongeveer 155 euro per Amerikaan, meer per persoon dan de EU Chips Act. `85 55`: 85% van de cloudmarkt in Europa is in handen van aanbieders van buiten Europa, en 55 van de 58 opvallende modellen van 2024 uit de drie regio's kwamen van buiten Europa. In oefening 1 schrijf je `per_person`, in oefening 2 `per_person_eur`, en in oefening 3 `outside`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_per_person():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Per persoon

        `per_person(amount, people)` geeft wat een bedrag per persoon betekent. `amount` is in miljarden euro, en `people` in miljoenen, zoals in `C.EU`. Een miljard is duizend miljoen: maak van het bedrag eerst miljoenen, deel daarna door de mensen, en de uitkomst is in euro per persoon. `return ...` geeft de uitkomst terug. Vervang de `...` door het bedrag in miljoenen euro, gedeeld door `people`.

        De check roept `per_person(43, C.EU)` aan, en dat moet `95.4707` geven. Daarna `per_person(800, C.EU)`, dat `1776.1989` moet geven. Daarna volgen meer gevallen, onder andere met `C.US` en kleine getallen als `per_person(1, 1)`.
        """),
        L.task("Laat `per_person` de euro's per persoon geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_person():
    box_per_person = L.code_box("per_person", lines=3)
    box_per_person
    return (box_per_person,)


@app.cell(hide_code=True)
def check_per_person(box_per_person):
    result_per_person = L.check("per_person", box_per_person.value)
    result_per_person
    return (result_per_person,)


@app.cell(hide_code=True)
def hints_per_person():
    L.hints(
        "per_person",
        [
            "`amount` is in miljarden en `people` in miljoenen, en een miljard is duizend miljoen. `*` vermenigvuldigt en `/` deelt. Hoe schrijf je `amount` in miljoenen, en waardoor deel je dat?",
            "Reken het na: `per_person(43, C.EU)` is 43 miljard euro voor 450,4 miljoen mensen: 43.000 miljoen gedeeld door 450,4 is ongeveer 95,47 euro per persoon. Een verborgen geval is `per_person(1, 1)`: een miljard euro voor een miljoen mensen, en dat moet `1000` geven.",
            "`    return amount * ___ / people`",
        ],
        why="`amount * 1000 / people` maakt van de miljarden miljoenen, duizend keer zoveel, en deelt het resultaat door de mensen, ook geteld in miljoenen, en zo is de uitkomst in euro per persoon.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_eur():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Van dollars naar euro's

        `per_person_eur(dollars, rate, people)` doet hetzelfde voor een bedrag in dollars, zoals de US CHIPS Act. `dollars` is in miljarden dollar, `rate` is wat één euro kost in dollars, zoals `C.RATE`, en `people` is in miljoenen. `euros = ...` moet van de dollars miljarden euro's maken, en `return per_person(euros, people)` geeft de euro's aan `per_person` van de course; het vak heeft deze functie al. Kost één euro 1,0234 dollar, dan is elke 1,0234 dollar één euro. Vervang de `...` door het bedrag in euro.

        De check roept `per_person_eur(52.7, C.RATE, C.US)` aan, en dat moet `154.5005` geven. Daarna `per_person_eur(13.2, C.RATE, C.US)`, dat `38.6984` moet geven. Daarna volgen meer gevallen, onder andere met andere koersen.
        """),
        L.task("Laat `per_person_eur` de dollars omrekenen naar euro's."),
    ])
    return


@app.cell(hide_code=True)
def exercise_eur():
    box_eur = L.code_box("per_person_eur", lines=4)
    box_eur
    return (box_eur,)


@app.cell(hide_code=True)
def check_eur(box_eur):
    result_eur = L.check("per_person_eur", box_eur.value)
    result_eur
    return (result_eur,)


@app.cell(hide_code=True)
def hints_eur():
    L.hints(
        "per_person_eur",
        [
            "`dollars` is het bedrag in dollars, en `rate` wat één euro kost in dollars: één euro voor elke `rate` dollar. `euros` moet het bedrag in euro bevatten, en `/` deelt. Hoe vaak past `rate` in `dollars`?",
            "Reken het na: 52,7 miljard dollar tegen 1,0234 dollar voor één euro is ongeveer 51,5 miljard euro, en dat voor 333,3 miljoen mensen is ongeveer 154,50 euro per persoon. Een verborgen geval is `per_person_eur(10, 2, 1)`: bij 2 dollar voor één euro is 10 miljard dollar 5 miljard euro, en dat moet `5000` geven.",
            "`    euros = dollars / ___`",
        ],
        why="`dollars / rate` telt hoe vaak één euro, van `rate` dollar, in het bedrag past, en zo bevat `euros` het bedrag in euro, en maakt `per_person` er euro's per persoon van.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_outside():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoeveel komt van elders?

        `outside(market, home)` telt de delen op van een markt in handen van aanbieders van buiten de regio `home`. `market` is een lijst rijen zoals `C.CLOUD`, en `for name, region, part in market:` gaat door de rijen, met de naam `name` van een aanbieder, de regio `region` en het deel `part`. `total` begint bij `0`, en `total = total + part` telt een deel op als de voorwaarde klopt. `return total` geeft de som terug. Vervang de `...` door een voorwaarde: waar als `region` niet `home` is.

        De check roept `outside(C.CLOUD, "EU")` aan, en dat moet `85` geven. Daarna `outside(C.MODELS, "EU")`, dat `55` moet geven. Daarna volgen meer gevallen, onder andere met de VS en China als thuisregio, en een lege markt.
        """),
        L.task("Laat `outside` de delen van buiten `home` optellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_outside():
    box_outside = L.code_box("outside", lines=7)
    box_outside
    return (box_outside,)


@app.cell(hide_code=True)
def check_outside(box_outside):
    result_outside = L.check("outside", box_outside.value)
    result_outside
    return (result_outside,)


@app.cell(hide_code=True)
def hints_outside():
    L.hints(
        "outside",
        [
            "`region` is de regio van de rij, en `home` de regio van waaruit je telt. `!=` is waar als twee waarden verschillen, en `==` als twee waarden gelijk zijn. Welke rijen moeten het deel optellen bij `total`?",
            "Reken het na: bij `outside(C.CLOUD, \"EU\")` tellen de rijen van de VS en van de overige aanbieders mee, 70 + 15 = 85, en de Europese rij niet. Een verborgen geval is `outside(C.CLOUD, \"US\")`: nu tellen de Europese en de overige aanbieders mee, 15 + 15, en dat moet `30` geven.",
            "`        if region ___ home:`",
        ],
        why="`region != home` is waar voor elke rij met een andere regio dan de thuisregio, en zo telt `total` de delen op van de aanbieders van elders.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Welk idee is dit?

    Een overheid betaalt een kwart van de kosten van elke nieuwe chipfabriek van een bedrijf in het eigen land. Er is één voorwaarde: het bedrijf bouwt geen nieuwe fabrieken van een bepaald soort in een rivaliserend land.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Waarvan is dit een voorbeeld?",
        options={
            "sovereign": "Soevereine compute, want de fabrieken staan op eigen grondgebied",
            "right": "Industriebeleid: de staat stuurt investeringen naar een industrie naar eigen keuze",
            "market": "Een vrije markt, waarin de staat de keuze van de plek zoals vroeger aan de bedrijven zelf overlaat",
            "cloud": "Een cloudaanbieder met chips te huur",
        },
        correct="right",
        why={
            "right": "Goed: met geld en een voorwaarde stuurt de staat waar bedrijven chipfabrieken bouwen, net als de US CHIPS Act met een belastingvoordeel van 25 procent en een voorwaarde over China. Maakt zo'n plan een land ook soevereiner?",
            "sovereign": "Soevereine compute is compute waarover een land zelf de zeggenschap heeft; hier betaalt de staat bedrijven voor het bouwen van fabrieken. Hoe heet het sturen van een industrie met geld en voorwaarden?",
            "market": "Op een vrije markt zou de staat niet betalen en geen voorwaarden stellen, en hier doet de staat allebei. Hoe heet het sturen van een industrie met geld en voorwaarden?",
            "cloud": "Niemand verhuurt hier chips: de staat betaalt een deel van de kosten van fabrieken. Hoe heet het sturen van een industrie met geld en voorwaarden?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De AI-race en de racemetafoor](/course/open/soc-ai-race?lang=nl) zag je de VS en China racen om de leiding, met Europa ver achter; hier zag je wat Europa en de VS uitgeven om bij te komen of voor te blijven, en zetten jouw `per_person` en `per_person_eur` de bedragen naast elkaar: ongeveer 95 euro per Europeaan voor de EU Chips Act, en ongeveer 155 euro per Amerikaan voor de US CHIPS Act. In [De computer van een ander: de cloud](/course/open/sys-cloud?lang=nl) hield je alleen de aanbiedingen over waarvan het datacenter en het bedrijf allebei in de EU zitten; hier liet jouw `outside` zien dat 85% van de cloudmarkt in Europa in andere handen is. Hierna volgt op de route van dit domein *Stroom en koeling: het datacenter*: wat een trainingsrun vraagt van het stroomnet en van de waterleiding.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_eur, result_outside, result_per_person):
    L.wrap_up(result_per_person, result_eur, result_outside, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
