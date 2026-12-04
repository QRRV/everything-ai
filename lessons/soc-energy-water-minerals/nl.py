# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-energy-water-minerals. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-energy-water-minerals", "nl")
    C = L.checks   # per_year, share_in en intensity, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) en [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hhi():
    quick_hhi = L.choice(
        "quick-hhi",
        question="Eén land raffineert 95% van het gallium ter wereld, een metaal voor chips; de rest komt van raffinaderijen elders, elk veel kleiner. Wat zegt de Herfindahl-index van deze markt?",
        options={
            "largest": "Ongeveer 95, het grootste aandeel",
            "right": "Minstens 9.025 punten: sterk geconcentreerd",
            "moderate": "Tussen 1.000 en 1.800 punten: matig geconcentreerd",
            "unknown": "Nog niets, want de index heeft elk aandeel van de markt nodig, tot de kleinste raffinaderij aan toe",
        },
        correct="right",
        why={
            "right": "Goed: 95 in het kwadraat is al 9.025, en de andere aandelen tellen daar alleen bij op: de markt zit ver boven 1.800. Wat betekent het voor de makers van chips als één land bijna al het gallium raffineert?",
            "largest": "De index telt de kwadraten van de aandelen op, en het grootste aandeel alleen geeft al 95 keer 95. Hoeveel punten is dat? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
            "moderate": "Het grootste aandeel alleen geeft al 95 keer 95 punten, en de andere aandelen tellen daar alleen bij op. Aan welke kant van 1.800 ligt dat? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
            "unknown": "De andere aandelen kunnen de index alleen hoger maken, en zo geeft het grootste aandeel alleen een ondergrens: 95 keer 95. Aan welke kant van 1.800 ligt dat? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
        },
    )
    quick_hhi
    return (quick_hhi,)


@app.cell(hide_code=True)
def quick_check_pue():
    quick_pue = L.choice(
        "quick-pue",
        question="De computers van een trainingsrun gebruiken 2.000.000 kWh, in een datacenter met een PUE van 1,5. Hoeveel kWh haalt de run uit het stroomnet?",
        options={
            "divide": "1.333.333 kWh, gedeeld door de PUE",
            "right": "3.000.000 kWh: de kWh van de computers keer de PUE",
            "same": "2.000.000 kWh, want de PUE telt alleen de koeling en niet de computers zelf",
            "add": "3.500.000 kWh",
        },
        correct="right",
        why={
            "right": "Goed: de PUE deelt alle energie uit het stroomnet door de energie van de computers, en zo levert het stroomnet 1,5 keer 2.000.000 kWh. De CO2 van deze kWh hangt af van het stroomnet, zoals je hieronder ziet. Waar zou je bouwen om weinig CO2 uit te stoten?",
            "divide": "De PUE deelt alle energie uit het stroomnet door de energie van de computers, en zo levert het stroomnet meer dan de computers gebruiken, niet minder. Wat doe je met de PUE? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
            "same": "De PUE deelt alle energie uit het stroomnet, koeling meegeteld, door de energie van de computers. Hoeveel levert het stroomnet dan? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
            "add": "De PUE is een factor, geen bedrag om op te tellen: alle energie uit het stroomnet gedeeld door de energie van de computers. Wat vermenigvuldig je met de PUE? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
        },
    )
    quick_pue
    return (quick_pue,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) zag je dat weinig bedrijven de compute hebben voor de grootste modellen, en mat je met de Herfindahl-index hoe geconcentreerd een markt is. In [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl) rekende je de GPU-uren van één run om naar kilowatturen, en met PUE en WUE wat de run vraagt van het stroomnet en van de waterleiding. Deze les zoomt uit van één run naar alle datacenters van de wereld. Hoeveel stroom gebruiken datacenters, en hoe snel groeit dat? Hoeveel CO2 brengt deze stroom mee, en waarom hangt dat af van de plek van een datacenter? En wat hebben datacenters nodig aan water en aan mineralen, zoals gallium, waarvan één land bijna alles raffineert? Daarna reken je in code de groei per jaar uit, het aandeel van datacenters in de stroom van de wereld, en de grammen CO2 per kWh van een stroomnet.

    **Een voorbeeld uit het dagelijks leven.** Je laadt een elektrische auto op. De auto zelf stoot niets uit, alleen komt de stroom ergens vandaan: uit een kolencentrale, een gascentrale, een kerncentrale of een windpark. Dezelfde lading brengt veel meer CO2 mee in een land met veel kolen dan in een land met veel wind of kernenergie. De auto blijft hetzelfde; het stroomnet maakt het verschil. Bij een datacenter werkt het net zo.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_clean = L.guess(
        "clean-share",
        question="Welk deel van de stroom van de datacenters van de wereld kwam in 2024 uit hernieuwbare bronnen, zoals wind, zon en waterkracht? Antwoord voordat je verder leest.",
        options={
            "small": "Ongeveer 7%",
            "right": "Ongeveer 27%",
            "half": "Ongeveer 57%, meer dan de helft",
            "most": "Ongeveer 87%",
        },
        reveal="**Ongeveer 27%.** Volgens het Internationaal Energieagentschap gaven hernieuwbare bronnen in 2024 27% van de stroom van datacenters, aardgas 26% en kernenergie 15%. Het IEA verwacht dat hernieuwbare bronnen in 2030 ongeveer de helft geven. De CO2 van een kWh hangt af van de mix van het stroomnet, zoals je hieronder leest.",
    )
    guess_clean
    return (guess_clean,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Hoeveel stroom.** Wat volgt is de stand van december 2026. Het Internationaal Energieagentschap (IEA) telt de stroom van de datacenters van de wereld in terawattuur, TWh: een TWh is een miljard kWh. In het rapport *Energy and AI* van april 2025 kwam het IEA voor 2024 op 415 TWh, ongeveer 1,5% van al het stroomverbruik ter wereld. Voor 2030 verwachtte het IEA 945 TWh, ongeveer wat Japan nu per jaar aan stroom gebruikt. AI drijft de groei: servers voor AI gebruikten in 2024 15% van de energie van datacenters, en het verbruik van deze servers groeit het snelst. In 2026 schreef het IEA in *Key questions on energy and AI* dat de stroom van datacenters in 2025 met 17% groeide, tot 485 TWh, en verwacht het IEA nog steeds ongeveer een verdubbeling, van 485 TWh in 2025 naar 950 TWh in 2030: rond 3% van de stroomvraag van de wereld. De VS, Europa en China gebruiken 85% van deze stroom. Tot 2030 verwacht het IEA dat het verbruik van datacenters in de VS met 130% groeit, in China met 170% en in Europa met 70%.

        **Groei op groei.** Van 415 TWh naar 945 TWh in zes jaar is elk jaar 14,7% meer: elk jaar groeit bovenop het voorgaande jaar, en zo geeft een groei van 14,7%, zes keer bovenop elkaar, samen een factor van ongeveer 2,28. De stroom van de wereld groeit ook. Volgens Ember, een onderzoeksgroep op het gebied van energie, groeide de stroomvraag van de wereld in 2024 met 4%, of 1.172 TWh. Datacenters groeien sneller dan de wereld, en zo stijgt het aandeel van datacenters: als beide het eigen tempo houden, van 1,5% in 2024 naar ongeveer 2,7% in 2030. Vanuit de wereld gezien is dat nog bescheiden: volgens het IEA zijn datacenters tot 2030 goed voor ongeveer 10 procent van de groei van de stroomvraag van de wereld, minder dan elektromotoren in de industrie. Vanuit één plek gezien kan het veel zijn: een groot datacenter heeft een sterke aansluiting op het stroomnet nodig, en volgens het IEA kunnen grenzen van het stroomnet ongeveer een vijfde van de geplande datacenters voor 2030 vertragen.

        **Hoe schoon een kWh is.** De **CO2-intensiteit van het stroomnet** is het aantal gram CO2 dat een stroomnet uitstoot voor elke geleverde kWh, in gram CO2 per kWh. De CO2-intensiteit hangt af van de mix van bronnen achter de stroom. Volgens de medianen van het IPCC, het klimaatpanel van de Verenigde Naties, uit 2014 stoot kolen over het hele leven van een centrale ongeveer 820 gram CO2 per kWh uit, gas 490, zonne-energie 48, waterkracht 24, kernenergie 12 en wind op land 11. Volgens Ember gaf kolen in 2024 34,4% van de stroom van de wereld, tegen 40,8% in 2007, gas 22%, waterkracht 14,3%, kernenergie 9%, wind 8,1% en zon 6,9%; het aandeel van fossiele bronnen daalde tot 59,1%. Geef elke bron het eigen aandeel van een kWh, en de mix van de wereld komt uit op ongeveer 399 gram per kWh. In de EU gaven hernieuwbare bronnen bijna de helft van de stroom, 47%, kernenergie 24% en kolen 9,8%, en daar komt de mix uit op ongeveer 172 gram. Ember telt zelf wat de centrales uitstoten tijdens bedrijf, en komt voor de wereld op 473 gram CO2 per kWh, 2,3% minder dan een jaar eerder.

        **Waar een datacenter staat.** Tussen landen zijn de verschillen nog groter. Volgens RTE, de beheerder van het Franse stroomnet, stootte Frankrijk in 2025 19,6 gram CO2 per opgewekte kWh uit, ver vooruit op de meeste andere landen, dankzij kernenergie en waterkracht. Voor de EU met Zwitserland, Noorwegen en het Verenigd Koninkrijk erbij was het gemiddelde 175 gram per kWh. Volgens het CBS gaf Nederlandse stroom in 2024 200 gram CO2 per kWh. Dezelfde trainingsrun, met dezelfde PUE, brengt in Nederland ongeveer tien keer zoveel CO2 mee als in Frankrijk. Voor alle datacenters samen telde het IEA 180 miljoen ton CO2 in 2024, en in 2026 verwachtte het IEA rond 350 miljoen ton in 2035, ongeveer 2% van de uitstoot van de stroomsector van de wereld. Grote techbedrijven kopen veel hernieuwbare stroom: volgens het IEA was de techsector in 2025 goed voor ongeveer 40% van alle contracten van bedrijven voor de inkoop van hernieuwbare stroom.

        **Water.** Datacenters gebruiken water om de computers te koelen, zoals je zag bij WUE. Rystad Energy, een bedrijf dat energie bestudeert, schat dat datacenters in 2025 direct 222 miljard liter water voor koeling gebruikten, en dat kan in 2030 groeien tot bijna 644 miljard liter, bijna drie keer zoveel. Down To Earth, dat de schattingen meldde, voegt toe dat deze cijfers alleen het koelwater zelf tellen. De centrales voor de stroom gebruiken ook water. De Universiteit van de Verenigde Naties telt dat water wel mee, en komt in een rapport voor 2030 op maximaal 9,3 biljoen liter, net zoveel als de jaarlijkse huishoudelijke waterbehoefte van 1,3 miljard mensen.

        **Mineralen.** Chips, servers, kabels en batterijen hebben mineralen nodig, volgens het IEA onder meer koper, aluminium, silicium, gallium, zeldzame aardmetalen en mineralen voor batterijen. Voor sommige mineralen is één land dominant: China raffineert 95% van het gallium, en in 2030 kan de vraag van datacenters naar gallium oplopen tot een tiende van het huidige aanbod. Een markt met één aandeel van 95% heeft een Herfindahl-index van minstens 9.025, ver boven 1.800.

        **Wat het betekent.** Drie sommen maken van deze getallen antwoorden. Een groei per jaar maakt periodes van verschillende lengte vergelijkbaar: de factor voor alle jaren, `end / start`, is de factor voor één jaar, voor elk jaar één keer vermenigvuldigd. Een aandeel volgt uit twee groeicijfers: elk jaar groeit het deel in het eigen tempo en het geheel in het tempo van de wereld. En de grammen per kWh van een stroomnet volgen uit de mix: elke bron telt het eigen aandeel van een kWh op, keer de eigen grammen.

        **Van onderzoek naar code.** `per_year(start, end, years)` geeft als fractie, zoals `0.147`, de groei per jaar die een bedrag van `start` naar `end` brengt in een aantal jaren `years`. `share_in(share, dc_rate, world_rate, years)` volgt het aandeel van datacenters in de stroom van de wereld, in procenten, jaar na jaar, als datacenters per jaar met `dc_rate` groeien en de wereld met `world_rate`. `intensity(mix)` telt de grammen CO2 per kWh op van een mix als `C.WORLD`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de stroom van de datacenters van de wereld in 2024, 2025 en 2030, de laatste balk gestippeld omdat het een verwachting is: elk jaar 14,7% meer. In het midden de mix van het stroomnet in 2024 voor de wereld en voor de EU: een deel voor elke bron, zo breed als het aandeel, kolen en gas gevuld, en rechts de grammen CO2 per kWh volgens de medianen van het IPCC, ongeveer 399 voor de wereld en 172 voor de EU. Het gestippelde eind van elke balk is de rest van de bronnen. Onderaan het water voor koeling in 2025 tegenover 2030, en het aandeel van China in het raffineren van gallium.

        **De gegevens in code.** `C.WORLD` is `[("coal", 34.4, 820), ("gas", 22, 490), ("hydro", 14.3, 24), ("nuclear", 9, 12), ("wind", 8.1, 11), ("solar", 6.9, 48)]`: elke rij een bron, het aandeel in de stroom van de wereld in 2024 in procenten, en de grammen CO2 per kWh volgens de medianen van het IPCC. `C.EU` bevat de mix van de EU in dezelfde vorm. `C.TWH_2024` is `415`, `C.TWH_2025` is `485`, `C.TWH_2030` is `945` en `C.TWH_2030_NEW` is `950`, in TWh. `C.SHARE` is `1.5`, het aandeel van datacenters in de stroom van de wereld in 2024 in procenten, `C.GROWTH` is `0.147`, de groei per jaar tot 2030, en `C.WORLD_GROWTH` is `0.04`, de groei van de stroom van de wereld in 2024. `C.per_year`, `C.share_in` en `C.intensity` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **CO2-intensiteit van het stroomnet** | see-oo-TWEE-in-ten-sie-teit van het STROOM-net | het aantal gram CO2 dat een stroomnet uitstoot voor elke geleverde kWh; hangt af van de mix van bronnen, zoals kolen, gas, wind en kernenergie | `C.intensity(C.WORLD)` |
        """),
        L.watch_out("De getallen zijn metingen en verwachtingen van één moment: deze les geeft de stand van december 2026, het IEA verhoogde de eigen getallen tussen 2025 en 2026, en een verwachting voor 2030 kan er nog ver naast zitten."),
        L.watch_out("De medianen van het IPCC tellen het hele leven van een centrale en zijn voor elk land gelijk, terwijl Ember telt wat de centrales uitstoten tijdens bedrijf; en de rijen hier laten de rest van de bronnen weg, 5,3% van de stroom van de wereld. Zo geeft de mix van de wereld hier ongeveer 399 gram per kWh en bij Ember 473."),
        L.watch_out("Een aandeel van de wereld zegt weinig over één plek: datacenters zijn tot 2030 goed voor ongeveer een tiende van de groei van de stroom van de wereld, alleen kunnen een paar grote datacenters een lokaal stroomnet en de lokale aanvoer van water zwaar belasten."),
        L.watch_out("Tellingen van water verschillen in wat meetelt: de 222 miljard liter van Rystad Energy tellen alleen het koelwater op de locatie, terwijl de Universiteit van de Verenigde Naties ook het water van de centrales meetelt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo weeg je wat datacenters van de wereld vragen:

        1. Zoek de stroom op, met het jaar en de bron, en zeg of het een meting of een verwachting is.
        2. Maak van twee bedragen een groei per jaar, om periodes van verschillende lengte te vergelijken.
        3. Vergelijk deze groei met de groei van alle stroom: het aandeel stijgt alleen als datacenters sneller groeien.
        4. Zoek de mix van het stroomnet op de plek van een datacenter, en reken de grammen CO2 per kWh uit.
        5. Vermenigvuldig de kWh met deze grammen voor de CO2.
        6. Tel ook het water en de mineralen, en zeg wat elk getal meetelt.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe snel groeit de stroom van datacenters, welk deel van de stroom van de wereld nemen datacenters, en hoe schoon is het stroomnet? De cel toont de groei per jaar van 2024 tot 2030, en vanaf 2025 volgens de nieuwere cijfers. Daarna het aandeel van datacenters in 2030, als datacenters 14,7% per jaar groeien en de wereld 4%. Daarna de grammen CO2 per kWh van de mix van de wereld en van de EU. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(round(C.per_year(C.TWH_2024, C.TWH_2030, 6), 4), round(C.per_year(C.TWH_2025, C.TWH_2030_NEW, 5), 4))
    print(round(C.share_in(C.SHARE, C.GROWTH, C.WORLD_GROWTH, 6), 2))
    print(round(C.intensity(C.WORLD), 1), round(C.intensity(C.EU), 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.147 0.1439`: van 415 naar 945 TWh in zes jaar is elk jaar 14,7% meer, en de nieuwere cijfers geven vanaf 2025 14,4% per jaar. `2.7`: bij deze groeicijfers stijgt het aandeel van datacenters van 1,5% naar ongeveer 2,7% van de stroom van de wereld in 2030; het IEA zelf verwacht rond 3%. `398.6 171.9`: de mix van de wereld geeft ongeveer 399 gram CO2 per kWh, en de mix van de EU, met meer kernenergie, wind en zon, ongeveer 172. Voor de 415 TWh van 2024 komt de mix van de wereld uit op ongeveer 165 miljoen ton CO2, 415 miljard kWh keer 399 gram, dicht bij de 180 miljoen ton van het IEA. In oefening 1 schrijf je `per_year`, in oefening 2 `share_in`, en in oefening 3 `intensity`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_per_year():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Groei per jaar

        `per_year(start, end, years)` geeft als fractie, zoals `0.147`, de groei per jaar die een bedrag van `start` naar `end` brengt in een aantal jaren `years`. Elk jaar groeit bovenop het voorgaande jaar, en zo wordt het bedrag elk jaar met dezelfde factor vermenigvuldigd. De factor voor alle jaren samen is `end / start`. De factor voor één jaar is het getal dat, `years` keer met zichzelf vermenigvuldigd, `end / start` geeft: in Python is `x ** (1 / n)` dat getal voor een `x` en een `n`, zoals `9 ** (1 / 2)` gelijk is aan `3.0`. `return ...` geeft de groei terug. Vervang de `...` door de factor voor één jaar, min 1, want bij een groei van 0,147 hoort een factor van 1 plus 0,147.

        De check roept `per_year(415, 945, 6)` aan, en dat moet `0.147` geven. Daarna `per_year(485, 950, 5)`, dat `0.1439` moet geven. Daarna volgen meer gevallen, onder andere met een daling en één enkel jaar, zoals `per_year(200, 100, 1)`.
        """),
        L.task("Laat `per_year` de groei per jaar geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_year():
    box_per_year = L.code_box("per_year", lines=3)
    box_per_year
    return (box_per_year,)


@app.cell(hide_code=True)
def check_per_year(box_per_year):
    result_per_year = L.check("per_year", box_per_year.value)
    result_per_year
    return (result_per_year,)


@app.cell(hide_code=True)
def hints_per_year():
    L.hints(
        "per_year",
        [
            "`start` en `end` zijn de bedragen, en `years` het aantal jaren. `end / start` is de factor voor alle jaren, `**` verheft een getal tot een macht, en `x ** (1 / n)` is het getal dat, `n` keer met zichzelf vermenigvuldigd, `x` geeft. Hoe kom je van de factor voor één jaar bij de groei?",
            "Reken het na: bij `per_year(415, 945, 6)` is 945 / 415 ongeveer 2,28, en de factor van één jaar, 1 plus 0,147, zes keer met zichzelf vermenigvuldigd is ook ongeveer 2,28: de groei is ongeveer 0,147. Een verborgen geval is `per_year(1, 8, 3)`: 2 keer 2 keer 2 is 8, de factor voor één jaar is 2, en dat moet `1` geven, een groei van 100% per jaar.",
            "`    return (end / start) ** (1 / ___) - 1`",
        ],
        why="`(end / start) ** (1 / years) - 1` zoekt de factor voor één jaar die, `years` keer met zichzelf vermenigvuldigd, de factor voor alle jaren geeft, en haalt er 1 af: zo blijft de groei per jaar over, zoals 0,147.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_in():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het aandeel, jaar na jaar

        `share_in(share, dc_rate, world_rate, years)` volgt het aandeel van datacenters in de stroom van de wereld, in procenten. `share` begint als het aandeel van het eerste jaar, zoals `1.5`. Elk jaar wordt de stroom van datacenters vermenigvuldigd met `1 + dc_rate`, en alle stroom van de wereld met `1 + world_rate`. Een aandeel is een deel gedeeld door het geheel: wordt het deel met het ene getal vermenigvuldigd en het geheel met het andere, dan wordt het aandeel met het eerste getal vermenigvuldigd en door het tweede gedeeld. `for year in range(years):` gaat één keer rond voor elk jaar, met `year` als teller, en `share = ...` geeft `share` de waarde voor het volgende jaar. `return share` geeft de laatste waarde terug. Vervang de `...` door het aandeel van het jaar erna.

        De check roept `share_in(1.5, 0.147, 0.04, 6)` aan, en dat moet `2.6994` geven. Daarna `share_in(1.5, 0.147, 0.147, 6)`, dat `1.5` moet geven. Daarna volgen meer gevallen, onder andere met nul jaren en een wereld zonder groei.
        """),
        L.task("Laat `share_in` het aandeel jaar na jaar volgen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_in():
    box_share_in = L.code_box("share_in", lines=5)
    box_share_in
    return (box_share_in,)


@app.cell(hide_code=True)
def check_share_in(box_share_in):
    result_share_in = L.check("share_in", box_share_in.value)
    result_share_in
    return (result_share_in,)


@app.cell(hide_code=True)
def hints_share_in():
    L.hints(
        "share_in",
        [
            "`share` is het aandeel van dit jaar, `dc_rate` de groei van datacenters en `world_rate` de groei van de stroom van de wereld. De stroom van datacenters wordt elk jaar vermenigvuldigd met `1 + dc_rate`, en het geheel met `1 + world_rate`. Wat gebeurt er met een deel gedeeld door een geheel als beide groeien?",
            "Reken het na: in het eerste jaar van `share_in(1.5, 0.147, 0.04, 6)` wordt het aandeel 1,5 keer (1 + 0,147) gedeeld door (1 + 0,04), ongeveer 1,65%, en na zes zulke jaren ongeveer 2,70%. Een verborgen geval is `share_in(10, 1, 0, 2)`: datacenters verdubbelen elk jaar en de wereld blijft gelijk, en zo wordt 10 eerst 20 en dan 40, en dat moet `40` geven.",
            "`        share = share * (1 + dc_rate) / (1 + ___)`",
        ],
        why="`share * (1 + dc_rate) / (1 + world_rate)` vermenigvuldigt het aandeel met de groei van het deel en deelt het door de groei van het geheel: het aandeel stijgt alleen als datacenters sneller groeien dan de wereld.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_intensity():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Gram CO2 per kWh

        `intensity(mix)` geeft de grammen CO2 per kWh van een stroomnet. `mix` is een lijst rijen zoals `C.WORLD`, en `for source, share, per_kwh in mix:` gaat door de rijen, met de naam `source` van een bron, het aandeel `share` in de stroom in procenten, en de grammen CO2 per kWh, `per_kwh`. Elke bron maakt alleen het eigen aandeel van elke kWh: een bron met een aandeel van 50% maakt een halve kWh, en geeft de helft van de eigen grammen. `grams` begint bij `0`, en `grams = grams + ...` telt op wat elke bron geeft. `return grams` geeft de som terug. Vervang de `...` door de grammen van één bron: het aandeel als fractie, keer de grammen per kWh.

        De check roept `intensity([("coal", 60, 820), ("gas", 40, 490)])` aan, en dat moet `688` geven. Daarna `intensity([("wind", 50, 11), ("solar", 50, 48)])`, dat `29.5` moet geven. Daarna volgen meer gevallen, onder andere met `C.WORLD`, `C.EU` en een mix van één bron.
        """),
        L.task("Laat `intensity` de grammen van elke bron optellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_intensity():
    box_intensity = L.code_box("intensity", lines=6)
    box_intensity
    return (box_intensity,)


@app.cell(hide_code=True)
def check_intensity(box_intensity):
    result_intensity = L.check("intensity", box_intensity.value)
    result_intensity
    return (result_intensity,)


@app.cell(hide_code=True)
def hints_intensity():
    L.hints(
        "intensity",
        [
            "`share` is het aandeel van een bron in procenten, en `per_kwh` de grammen CO2 per kWh van de bron. `grams` telt op wat elke bron geeft. Een aandeel van 34,4 procent is 0,344 van elke kWh: `/` deelt en `*` vermenigvuldigt. Hoeveel gram telt één bron op?",
            "Reken het na: bij `intensity([(\"coal\", 60, 820), (\"gas\", 40, 490)])` telt kolen 0,6 keer 820 op, 492 gram, en gas 0,4 keer 490, 196 gram, samen 688. Een verborgen geval is een mix van alleen kolen, voor 100%: dat moet `820` geven.",
            "`        grams = grams + share / ___ * per_kwh`",
        ],
        why="`share / 100 * per_kwh` maakt van het aandeel in procenten een fractie van elke kWh en vermenigvuldigt de fractie met de grammen van de bron, en zo telt `grams` de CO2 van elke bron op voor één kWh van de mix.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Waar moet het staan?

    Een bedrijf plant een datacenter dat elk jaar 100 miljoen kWh stroom uit het stroomnet haalt. Het bedrijf kan bouwen in een regio met een stroomnet van 400 gram CO2 per kWh, of in een regio met 30 gram, met dezelfde computers en dezelfde PUE.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat doet de keuze van de plek met de CO2 van de stroom per jaar?",
        options={
            "nothing": "Niets, want de kWh zijn gelijk",
            "right": "Ongeveer 40.000 tegen 3.000 ton CO2 per jaar",
            "small": "Ongeveer 400 tegen 30 ton",
            "servers": "Minder dan betere servers zouden besparen, want de computers gebruiken toch de meeste stroom",
        },
        correct="right",
        why={
            "right": "Goed: 100 miljoen kWh keer 400 gram is 40.000 ton CO2, en keer 30 gram 3.000 ton: dezelfde computers brengen op het eerste stroomnet meer dan dertien keer zoveel CO2 mee. Wat zou je nog meer wegen bij de keuze van de plek, zoals het water?",
            "nothing": "De kWh zijn gelijk, alleen brengt elke kWh de grammen van het eigen stroomnet mee: 400 op de ene plek en 30 op de andere. Hoeveel ton is dat voor 100 miljoen kWh?",
            "small": "100 miljoen kWh keer 400 gram is 40 miljard gram, en een ton is een miljoen gram. Hoeveel ton is dat?",
            "servers": "Betere servers besparen een deel van de kWh, alleen bepaalt het stroomnet de grammen van elke overgebleven kWh, hier 400 tegen 30. Hoeveel ton geeft elke plek?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) mat je met de Herfindahl-index hoe weinig bedrijven de compute in handen hebben; hier zag je hetzelfde bij mineralen: China raffineert 95% van het gallium, een index van minstens 9.025. In [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl) rekende je uit wat één run vraagt van het stroomnet en van de waterleiding; hier schaalden jouw `per_year` en `share_in` dat op naar alle datacenters: elk jaar 14,7% meer stroom, en een aandeel dat stijgt van 1,5% naar ongeveer 2,7% in 2030. Jouw `intensity` liet zien dat de plek de CO2 bepaalt: ongeveer 399 gram per kWh op het stroomnet van de wereld, en ongeveer 172 op het stroomnet van de EU. Hierna volgt op de route van dit domein *Wie draagt de kosten? Lokale gevolgen, rapportage en AI voor duurzaamheid*: waar deze kosten terechtkomen, en wie de rekening betaalt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_intensity, result_per_year, result_share_in):
    L.wrap_up(result_per_year, result_share_in, result_intensity, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
