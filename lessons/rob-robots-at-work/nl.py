# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-robots-at-work. Route: course/route/lessen/robotica.yaml. Checks, de robots, de lijn, het magazijn, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robots-at-work", "nl")
    C = L.checks   # de robots ROBOTS en de klus JOB, de lijn LINE, het magazijn en ORDER, de standen van de schuif


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Oppakken en neerzetten: pick-and-place](/course/open/rob-pick-and-place?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cycle():
    quick_cycle = L.choice(
        "quick-cycle",
        question="Eén cyclus van een robot voor pick-and-place duurt 4 s. Hoeveel onderdelen zet de robot in een uur neer?",
        options={
            "right": "900",
            "minute": "15",
            "times": "240: 4 s voor elk van de 60 minuten",
        },
        correct="right",
        why={
            "right": "Een uur heeft 3600 s, en elke 4 s is er een onderdeel klaar: 3600 / 4 = 900. In deze les maakt een lijn van zulke cellen zo veel onderdelen als de traagste cel doorlaat.",
            "minute": "15 is 60 / 4, de onderdelen in één minuut: hoeveel seconden heeft een uur? Zie [Oppakken en neerzetten: pick-and-place](/course/open/rob-pick-and-place?lang=nl).",
            "times": "Geeft een langere cyclus meer onderdelen per uur, of minder? Zie [Oppakken en neerzetten: pick-and-place](/course/open/rob-pick-and-place?lang=nl).",
        },
    )
    quick_cycle
    return (quick_cycle,)


@app.cell(hide_code=True)
def quick_check_gantry():
    quick_gantry = L.choice(
        "quick-gantry",
        question="Een portaalrobot heeft drie schuifgewrichten haaks op elkaar, langs x, y en z. Wat geven de drie gewrichtswaarden?",
        options={
            "right": "De plek van de grijper zelf",
            "angles": "Drie hoeken, waaruit de plek nog berekend moet worden",
            "height": "Alleen de hoogte van de grijper",
        },
        correct="right",
        why={
            "right": "Elk gewricht schuift langs één as, en de drie gewrichtswaarden zijn meteen de plek van de grijper. In deze les is de portaalrobot één van vier soorten robots in een fabriek.",
            "angles": "Draait een schuifgewricht, of schuift het? Zie [Oppakken en neerzetten: pick-and-place](/course/open/rob-pick-and-place?lang=nl).",
            "height": "Welk van de drie gewrichten beweegt langs z, en wat doen de andere twee? Zie [Oppakken en neerzetten: pick-and-place](/course/open/rob-pick-and-place?lang=nl).",
        },
    )
    quick_gantry
    return (quick_gantry,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De meeste robots aan het werk lopen en praten niet. Het zijn armen in fabrieken om te lassen, te spuiten en te monteren, en robots in magazijnen met schappen en dozen. In 2025 kwamen er in fabrieken over de hele wereld 603.000 nieuwe industriële robots bij, en waren er meer dan 5 miljoen aan het werk. In juni 2025 zette Amazon de miljoenste robot aan het werk. In deze les bekijk je de soorten robots in een fabriek en kies je een robot voor een klus, reken je uit hoeveel onderdelen een lijn van robotcellen maakt, en zie je waarom magazijnen de schappen naar de mensen laten komen.

    **Een voorbeeld uit het dagelijks leven.** In een zelfbedieningsrestaurant loop je met een dienblad langs de balies voor je eten. In een sushirestaurant met een lopende band blijf je zitten, en komen de gerechten langs. De keuken is dezelfde; het verschil zit in wie er beweegt. Magazijnen maakten dezelfde stap: de schappen komen nu naar de orderpicker.
    """)
    return


@app.cell(hide_code=True)
def predict_walking():
    guess_walking = L.guess(
        "walking",
        question="In een magazijn zonder robots loopt een orderpicker met een kar van schap naar schap, voor de items van elke order. Welk deel van de werktijd gaat op aan lopen?",
        options={
            "right": "Ongeveer de helft",
            "tenth": "Ongeveer een tiende",
            "none": "Bijna niets: de meeste tijd gaat op aan items uit de schappen pakken",
        },
        reveal="**Ongeveer de helft.** Een overzicht van het onderzoek naar orderpicken uit 2007 schat het lopen op ongeveer 50% van de tijd van een orderpicker; zoeken naar de goede plek, de items pakken en het papierwerk delen de rest. Lopen voegt niets toe aan een order, en magazijnen pakken het lopen als eerste aan: met kortere routes, of met robots als schappenbrengers.",
    )
    guess_walking
    return (guess_walking,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Robots in fabrieken.** Een **industriële robot** is een robot in een fabriek om onderdelen te lassen, te spuiten, te monteren of te verplaatsen: duizenden keren per dag dezelfde cyclus, snel en precies. De meeste staan achter een hek, zodat niemand in de weg loopt. Vier soorten komen veel voor. Een arm met zes draaigewrichten reikt om dingen heen, zoals een mensenarm, en houdt het gereedschap in elke hoek: zulke armen lassen carrosserieën van auto's, met elk ongeveer 5000 puntlassen. Een **SCARA-robot** heeft twee draaigewrichten in een plat, horizontaal vlak en een schuifgewricht omhoog en omlaag: de arm geeft opzij een beetje mee en blijft van bovenaf stijf, en duwt kleine onderdelen snel op de goede plek, zoals in de elektronica. Een portaalrobot, zoals in [Oppakken en neerzetten: pick-and-place](/course/open/rob-pick-and-place?lang=nl), beweegt langs x, y en z boven een groot vlak en draagt zware lasten. Een deltarobot hangt met drie lichte armen boven een lopende band en pakt kleine, lichte dingen heel snel, zoals bonbons.
        """),
        mo.Html(C.kinds_html(L.lang)),
        mo.md(r"""
        **Robots naast mensen.** Een **cobot**, kort voor collaboratieve robot, is een industriële robot gemaakt om zonder hek naast mensen te werken. De cobot beweegt langzamer, begrenst de eigen kracht, en stopt bij een aanraking, zodat iemand aan dezelfde tafel kan werken. Een cobot tilt minder dan een arm achter een hek. De cobot neemt wel veel minder vloer in, en gaat makkelijk naar een nieuwe klus. In 2025 was 11% van de nieuwe industriële robots een cobot. Voor de keuze van een robot bij een klus kijk je hoe ver de robot moet reiken, hoe zwaar de onderdelen zijn, en hoeveel vloer er is.

        **Een lijn van cellen.** Een robotcel doet één klus aan elk onderdeel, in een vaste cyclustijd. De cellen staan in een lijn, en elke cel werkt tegelijk aan een eigen onderdeel. Er komt aan het eind zo vaak een onderdeel uit als de traagste cel toelaat: met cellen van 45, 60, 50 en 40 s elke 60 s één.

        **Robots in magazijnen.** In een magazijn zonder robots loopt een orderpicker met een kar naar de schappen. Een **autonome mobiele robot** (AMR) rijdt zelfstandig door een gebouw: met een kaart, met sensoren zoals een lidar voor mensen en obstakels, en met een eigen route om obstakels heen. De oudere AGV (*automated guided vehicle*) volgt een vast spoor van tape of draad in de vloer, en stopt als er iets in de weg staat. Kiva Systems, in 2012 gekocht door Amazon, bouwde robots om onder een schap te rijden, het schap op te tillen, en het naar een orderpicker op een station te brengen: de goederen komen naar de mens.
        """),
        mo.Html(C.warehouse_html(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **industriële robot** | een robot in een fabriek om onderdelen te lassen, te spuiten, te monteren of te verplaatsen in een vaste cyclus, meestal achter een hek | `ROBOTS` |
        | **SCARA-robot** | een arm met twee draaigewrichten in een plat vlak en een schuifgewricht omhoog en omlaag; snel in het plaatsen van onderdelen van bovenaf | `"scara"` |
        | **cobot** | een collaboratieve robot: een industriële robot gemaakt om zonder hek naast mensen te werken; beweegt langzamer en stopt bij een aanraking | `"cobot"` |
        | **autonome mobiele robot** (AMR) | een robot met een kaart en sensoren om zelfstandig door een gebouw te rijden, met een eigen route om obstakels heen | — |
        """),
        L.watch_out("Een snellere robot versnelt alleen de eigen cel. Is een andere cel trager, dan maakt de lijn niet meer onderdelen dan eerst: zoek eerst de traagste stap."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo reken je uit wat robots kunnen in een fabriek of een magazijn:

    1. Schrijf op wat de klus vraagt: hoe ver de robot moet reiken, hoe zwaar de onderdelen zijn, en hoeveel vloer er is.
    2. Houd de soorten robots met alle drie de getallen goed.
    3. Reken de cyclustijd van elke cel uit, zoals bij pick-and-place.
    4. Een lijn maakt per uur 3600 gedeeld door de langste cyclustijd aan onderdelen.
    5. Tel in een magazijn de meters van een orderpicker, en hoeveel robots een orderpicker op een station bezig houden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 5 van het recept, op een station. Robots brengen schappen naar een orderpicker op een vaste plek. Eén robot doet `_trip`, 120 s, over een schap halen en terugbrengen, en de orderpicker doet `_pick`, 6 s, over één item uit een schap pakken. De robots brengen `_robots * 3600 / _trip` schappen per uur, en de orderpicker kan `3600 / _pick` items per uur pakken: het traagste van de twee beslist, en de cel neemt de `min`. De cel print voor 1, 10, 20 en 30 robots de schappen per uur van de robots en de items van de orderpicker. Voer de cel uit.
    """)
    return


@app.cell
def example_station():
    _trip = 120                    # s om een schap te halen en terug te brengen
    _pick = 6                      # s voor de orderpicker per item
    _picker = 3600 / _pick         # items per uur zonder wachten
    for _robots in [1, 10, 20, 30]:
        _shelves = _robots * 3600 / _trip    # schappen per uur van de robots
        print(_robots, round(_shelves), round(min(_shelves, _picker)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Tot 20 robots voegt elke robot 30 items per uur toe. Vanaf 20 robots is de orderpicker het traagste deel, 600 items per uur, en extra robots staan alleen in de rij: 20 robots is een rit van 120 s gedeeld door 6 s per item. Kiva mikte in 2008 op elke 6 s een schap per orderpicker.

    Hieronder zet de schuif hoe lang één rit duurt, van 60 tot 240 s, met 20 robots. In een groter magazijn staan de schappen verder van het station.
    """)
    return


@app.cell(hide_code=True)
def explore_trip_cell():
    explore_trip = L.explore("trip", "Seconden per rit", lambda _v: C.trip_frame(_v, L.lang),
                             start=C.START_TRIP, values=list(C.TRIPS), role="",
                             task="Zoek de langste rit waarbij 20 robots de orderpicker nog bezig houden.")
    explore_trip
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Tot een rit van 120 s houden 20 robots de orderpicker bezig; bij 240 s wacht de orderpicker de helft van de tijd. Een groter magazijn heeft meer robots per station nodig, en de software van het magazijn kiest welke robot welk schap haalt. Volgens Amazon maakte een model, getraind op de eigen robots, de ritten in 2025 10% korter.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fits():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een robot voor de klus

        `fits(robots, job)` krijgt `robots`, een lijst met een dict per robot, en `job`, een dict met wat de klus vraagt. Elke robot heeft een `"name"`, een `"reach"` (het bereik in m), een `"payload"` (de last in kg), en een `"floor"`: de m² vloer van de robotcel, hek meegeteld. `job` heeft het bereik en de last van de klus, en de vloer van de werkplek. De functie moet de namen geven van de robots met alle drie goed: minstens het bereik, minstens de last, en hoogstens de vloer. `names` begint leeg, de `for`-regel gaat langs elke `robot`, en de eerste `if` controleert het bereik al; `names.append` zet een naam achteraan. Vervang de twee keer `...`, elk door een vergelijking. De check roept `fits(ROBOTS, JOB)` aan: één robot van elke soort, `"arm"`, `"scara"`, `"delta"`, `"gantry"` en `"cobot"`, en een klus met onderdelen van 5 kg in dozen aan een tafel, met een bereik van 0,6 m en 4 m² vloer. De check probeert ook vijf andere klussen en lijsten robots. De afbeelding zet je lijst naast de getallen van elke robot.
        """),
        L.task("Vul de twee keer `...` in, zodat `fits` de namen geeft van de robots voor de klus."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fits():
    box_fits = L.code_box("fits", lines=9)
    box_fits
    return (box_fits,)


@app.cell(hide_code=True)
def check_fits(box_fits):
    result_fits = L.check("fits", box_fits.value)
    result_fits
    return (result_fits,)


@app.cell(hide_code=True)
def hints_fits():
    L.hints(
        "fits",
        [
            "Stap 1 en 2 van het recept. De eerste `if` laat zien hoe het bereik gecontroleerd wordt: wat is hetzelfde voor de last, en wat gaat andersom voor de vloer?",
            "Een robot moet minstens de last van de klus tillen: `>=`. De robotcel mag hoogstens de vloer van de klus innemen: `<=`.",
            "`if robot[\"payload\"] >= job[\"payload\"]:`, en `if robot[\"floor\"] ___ job[\"floor\"]:`",
        ],
        why="`robot[\"payload\"] >= job[\"payload\"]` houdt de robots met genoeg kracht voor de onderdelen, en `robot[\"floor\"] <= job[\"floor\"]` de robots met een cel op de vloer van de klus: de SCARA-robot en de cobot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_per_hour():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De traagste cel

        `per_hour(cycles)` krijgt `cycles`, de cyclustijd van elke cel van een lijn, in seconden. De functie moet geven hoeveel onderdelen de lijn in een uur maakt. Elke cel werkt tegelijk aan een eigen onderdeel, en er komt aan het eind zo vaak een onderdeel uit als de traagste cel toelaat. `slowest` moet de cyclustijd van de traagste cel bevatten. Vervang de twee keer `...`. De check roept `per_hour(LINE)` aan: vier cellen van 45, 60, 50 en 40 s. De check probeert ook zes andere lijnen. De afbeelding tekent de cellen van `LINE`, en de tijd tussen twee onderdelen volgens je antwoord.
        """),
        L.task("Vul de twee keer `...` in, zodat `per_hour` de onderdelen geeft van de lijn in een uur."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_hour():
    box_per_hour = L.code_box("per_hour", lines=4)
    box_per_hour
    return (box_per_hour,)


@app.cell(hide_code=True)
def check_per_hour(box_per_hour):
    result_per_hour = L.check("per_hour", box_per_hour.value)
    result_per_hour
    return (result_per_hour,)


@app.cell(hide_code=True)
def hints_per_hour():
    L.hints(
        "per_hour",
        [
            "Stap 4 van het recept. Welke cel houdt de andere op: de snelste, of de traagste?",
            "De traagste cel heeft de langste cyclustijd, `max(cycles)`. Een uur heeft 3600 seconden.",
            "`slowest = max(cycles)`, en `return ___ / slowest`",
        ],
        why="`max(cycles)` is de cyclustijd van de traagste cel, 60 s, en `3600 / slowest` telt hoe vaak dat in een uur past: 60 onderdelen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_walked():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De route van een orderpicker

        `walked(picks)` krijgt `picks`, de schappen van één order, elk als `(x, depth)` in meters: `x` is de gang, gemeten langs de voorkant vanaf het station, en `depth` is hoe diep het schap in de gang staat. Elke gang heeft één schap. De functie moet geven hoeveel meter de orderpicker loopt: langs de voorkant van het station naar de verste gang en terug, en elke gang in naar het schap en weer terug. De volgorde van de lijst telt niet mee, want de orderpicker loopt de gangen op volgorde langs. `far = max(far, x)` onthoudt de verste gang tot nu toe, en `meters` telt de stukken de gangen in op. Vervang de twee keer `...`. De check roept `walked(ORDER)` aan: vier schappen, op 17, 5, 26 en 11 m langs de voorkant en 12, 9, 6 en 4 m diep. De check probeert ook zes andere orders. De afbeelding tekent de route door het magazijn, en de lengte van de route naast jouw lengte.
        """),
        L.task("Vul de twee keer `...` in, zodat `walked` de meters geeft van de orderpicker voor één order."),
    ])
    return


@app.cell(hide_code=True)
def exercise_walked():
    box_walked = L.code_box("walked", lines=8)
    box_walked
    return (box_walked,)


@app.cell(hide_code=True)
def check_walked(box_walked):
    result_walked = L.check("walked", box_walked.value)
    result_walked
    return (result_walked,)


@app.cell(hide_code=True)
def hints_walked():
    L.hints(
        "walked",
        [
            "Stap 5 van het recept. Hoe vaak loopt de orderpicker de `depth` van een gang, en hoe vaak de voorkant tot `far`?",
            "De gang in en weer uit is `2 * depth`, binnen de loop. De weg langs de voorkant naar de verste gang en terug komt één keer, na de loop.",
            "`meters = meters + 2 * depth`, en `return meters + ___`",
        ],
        why="`2 * depth` telt de weg elke gang in en weer uit, en `2 * far` de weg langs de voorkant naar de gang op 26 m en terug: 62 + 52 = 114 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_amr():
    mo.md(r"""
    ### Oefening 4. Robots met een eigen route
    """)
    return


@app.cell(hide_code=True)
def choice_amr_cell():
    choice_amr = L.choice(
        "amr",
        question="Een magazijn zet de schappen om de paar weken op een nieuwe plek, en de hele dag lopen er mensen over de vloer. Welke robots passen het best voor het vervoer van dozen?",
        options={
            "right": "AMR's, met een eigen route op een kaart",
            "agv": "AGV's op magneettape, altijd netjes op het eigen spoor",
            "belt": "Een lopende band langs de gangen, helemaal zonder bestuurder",
        },
        correct="right",
        why={
            "right": "Een AMR heeft een kaart en sensoren, en plant een eigen route: na een verhuizing van de schappen krijgt de robot een nieuwe kaart, en een persoon in de weg rijdt de robot gewoon voorbij. Een AGV heeft na elke verhuizing nieuwe tape nodig, en wacht bij een obstakel tot het weg is.",
            "agv": "De tape blijft liggen als de schappen verhuizen: wat moet er na elke verhuizing gebeuren, en wat doet een AGV met een persoon op het spoor?",
            "belt": "Een band staat op één plek: wat gebeurt er met de band als de schappen om de paar weken verhuizen?",
        },
    )
    choice_amr
    return (choice_amr,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Robots in fabrieken begonnen met de Unimate, in 1961 aan het werk in een fabriek van General Motors in New Jersey, en AGV's met de Guide-O-Matic van Barrett Electronics in 1954, een trekker langs een draad. In 1978 bouwde een team onder leiding van Hiroshi Makino aan de universiteit van Yamanashi een SCARA-robot, en vanaf 1981 verkochten bedrijven eigen versies voor het in elkaar zetten van elektronica; nu beweegt een SCARA-robot in minder dan een halve seconde 300 mm heen en terug. In 1996 bouwden J. Edward Colgate en Michael Peshkin aan Northwestern University robots om samen met een werker een last te sturen, en het woord cobot kwam van Brent Gillespie, uit het team; in december 2008 verkocht Universal Robots de UR5, een robotarm voor werk zonder hek, aan een Deens bedrijf. In magazijnen begon Mick Mountz in 2003 met Peter Wurman en Raffaello D'Andrea het bedrijf Kiva Systems, om de schappen naar de orderpicker te brengen. Amazon kocht Kiva in maart 2012 voor 775 miljoen dollar, noemde het bedrijf in 2015 Amazon Robotics, en stuurde in juni 2025 de miljoenste robot naar een magazijn in Japan. De International Federation of Robotics telt elk jaar de robots in fabrieken: in 2025 kwamen er 603.000 nieuwe bij, 59% in China, en Zuid-Korea had 1066 robots per 10.000 mensen in de industrie, tegen een wereldgemiddelde van 152.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De cyclustijd van een cel is de cyclustijd uit [Oppakken en neerzetten: pick-and-place](/course/open/rob-pick-and-place?lang=nl), en de portaalrobot en de deltarobot uit dezelfde les zijn twee van de vier soorten hier. Een lijn gaat zo snel als de traagste cel, en een station zo snel als het traagste deel: de orderpicker, of de robots. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Robots in ziekenhuizen, op het land en in huis*, bekijk je robots buiten fabrieken en magazijnen, van robots naast een chirurg tot robots als stofzuiger.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_amr, result_fits, result_per_hour, result_walked):
    L.wrap_up(result_fits, result_per_hour, result_walked, choice_amr)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
