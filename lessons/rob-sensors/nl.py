# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-sensors. Route: course/route/lessen/robotica.yaml. Checks, de kamer, de scans, de figuren en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-sensors", "nl")
    C = L.checks   # de kamer en de lidarscans, de gyroscoop, de figuren, ticks_to_meters en scan_to_points van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Armen, wielen, poten en vleugels: soorten robots](/course/open/rob-kinds-of-robots?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_plan():
    quick_plan = L.choice(
        "quick-plan",
        question="Een grijper van siliconen staat op een vaste voet en plukt aardbeien. Welke lichaamsbouw krijgt de grijper met de vragen van het recept op volgorde?",
        options={
            "right": "Een soft robot",
            "arm": "Een robotarm, want de voet blijft op één plek staan en beweegt nooit rond",
            "wheels": "Een robot op wielen of rupsbanden",
        },
        correct="right",
        why={
            "right": "De eerste vraag van het recept gaat over het materiaal, en siliconen buigt overal mee. De vraag over het materiaal komt eerder dan de vraag over de voet.",
            "arm": "De voet blijft wel op één plek, maar welke vraag stelt het recept eerst? Zie [Armen, wielen, poten en vleugels: soorten robots](/course/open/rob-kinds-of-robots?lang=nl).",
            "wheels": "De grijper beweegt helemaal niet zelf rond: welke vraag stelt het recept eerst? Zie [Armen, wielen, poten en vleugels: soorten robots](/course/open/rob-kinds-of-robots?lang=nl).",
        },
    )
    quick_plan
    return (quick_plan,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question='`dog = {"material": "hard", "base": "moving", "rotors": 0, "legs": 4, "wheels": 0}`. Wat geeft `dog["legs"] > 0`?',
        options={
            "right": "`True`",
            "four": "`4`",
            "false": "`False`, want de hond heeft geen wielen om op te rijden",
        },
        correct="right",
        why={
            "right": '`dog["legs"]` is 4, en 4 > 0 is `True`: de hond is een legged robot.',
            "four": '`dog["legs"]` alleen geeft 4. Wat maakt de vergelijking `> 0` van het getal 4? Zie [Armen, wielen, poten en vleugels: soorten robots](/course/open/rob-kinds-of-robots?lang=nl).',
            "false": 'De vergelijking vraagt naar de key `"legs"`, niet naar `"wheels"`: wat staat er onder `"legs"`? Zie [Armen, wielen, poten en vleugels: soorten robots](/course/open/rob-kinds-of-robots?lang=nl).',
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De robots van [Armen, wielen, poten en vleugels: soorten robots](/course/open/rob-kinds-of-robots?lang=nl) waren lichamen. Een lichaam alleen doet niets nuttigs: een robot moet weten hoeveel meter er gereden is, welke kant de neus op wijst en wat er in de weg staat. De lijnvolger had twee lichtsensoren. Een robotstofzuiger heeft er veel meer: schakelaars in de bumper, sensoren aan de onderkant om de rand van een trap te zien, tellers op de wielen, een gyroscoop, en bij veel modellen een draaiende laser bovenop. Elke sensor geeft getallen, en elk soort getal moet omgerekend worden naar iets bruikbaars voor de robot, zoals meters, graden of punten in een kamer. In deze les sorteer je sensoren in sensoren voor de robot zelf en sensoren voor de wereld, reken je de ticks van een wielencoder om naar meters, maak je van een lidarscan een point cloud, en lees je de gyroscoop van een IMU.

    **Een voorbeeld uit het dagelijks leven.** Een telefoon weet hoe je het toestel vasthoudt dankzij een piepkleine versnellingsmeter: kantel de telefoon op de zijkant, en het scherm draait mee.
    """)
    return


@app.cell(hide_code=True)
def predict_glass():
    guess_glass = L.guess(
        "glass",
        question="Een robot met een lidar rijdt naar een gesloten glazen deur. Wat meet de lidar meestal in de richting van de deur?",
        options={
            "right": "Wat er achter het glas staat, of niets",
            "door": "De afstand tot de deur, net als bij een muur",
            "error": "Een fout: een lidar merkt wanneer het licht door glas gaat, en meldt dat",
        },
        reveal="**Wat er achter het glas staat, of niets.** Het meeste laserlicht gaat recht door helder glas, en de lidar meet de afstand tot wat er achter de deur staat, of krijgt helemaal geen licht terug. Voor de robot is de deur er niet. Alleen een straal recht op het glas kaatst soms terug. Robots in gebouwen met veel glas hebben vaak ook een ultrasone sensor: geluid kaatst wel terug op glas.",
    )
    guess_glass
    return (guess_glass,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een sensor maakt van iets in de echte wereld een getal. Robotsensoren zijn er in twee soorten. Een **proprioceptieve sensor** meet de robot zelf: hoe ver de wielen gedraaid zijn, hoe snel de robot draait, de hoek van elk gewricht, hoeveel lading de accu nog heeft. Een **exteroceptieve sensor** meet de wereld rond de robot: hoe ver de muur weg is, wat er voor de robot staat, waar op aarde de robot is.

        Een **wielencoder** zit op de as van een wiel en telt ticks: met 360 ticks per omwenteling is één tick één graad van het wiel. Eén omwenteling rolt de robot één omtrek van het wiel ver, 2 · π · r, en ticks / 360 · 2 · π · r is hoe ver de robot gerold is. Achteruit draaien telt de ticks terug.

        Een **IMU** (inertial measurement unit) bevat een gyroscoop en een versnellingsmeter. De gyroscoop meet hoe snel de robot draait, in graden per seconde. De versnellingsmeter meet hoe de robot optrekt, afremt en kantelt, in m/s², en voelt ook de zwaartekracht: zo weet een robot waar onder is.

        Een **lidar** stuurt een puls laserlicht uit en meet hoe lang het licht over heen en terug doet; de tijd geeft de afstand. De lidar draait rond, en één rondje geeft een afstand bij elke hoek: een scan. Een straal met hoek a en afstand d eindigt op x = d · cos a en y = d · sin a, in het eigen assenstelsel van de robot met x recht vooruit en y naar links. Alle punten samen zijn een **point cloud**: hier plat, één x en y per straal. Een lidar met veel stralen boven elkaar geeft een point cloud in 3D, met ook een z voor elk punt.

        Een **radar** doet hetzelfde met radiogolven. Een radar ziet grover dan lidar. Radar blijft werken in mist, regen en donker, en meet daarbij hoe snel iets dichterbij komt. Een camera geeft een raster van pixels, veel getallen tegelijk, en voor wat er op het beeld staat is een model nodig. GPS geeft buiten een plek op aarde tot op een paar meter, en werkt binnen niet.
        """),
        mo.Html(C.sensors_html(L.lang)),
        mo.md(r"""
        | Sensor | Meet | Geeft |
        |---|---|---|
        | wielencoder | de robot zelf | ticks: hele getallen, omhoog of omlaag geteld |
        | IMU | de robot zelf | hoe snel de robot draait, in °/s, en hoe de robot optrekt, in m/s² |
        | lidar | de wereld | een afstand in m bij elke hoek, vele keren per seconde |
        | radar | de wereld | afstanden en snelheden, grover, door mist en regen heen |
        | camera | de wereld | een raster van pixels, 30 of meer beelden per seconde |
        | GPS | de wereld | een plek op aarde tot op een paar meter, buiten |

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **proprioceptieve sensor** | een sensor voor de robot zelf, zoals een wielencoder of een gyroscoop | |
        | **exteroceptieve sensor** | een sensor voor de wereld rond de robot, zoals een lidar of een camera | |
        | **wielencoder** | een sensor op de as van een wiel; telt in ticks hoe ver het wiel gedraaid is | `TICKS_PER_TURN` |
        | **IMU** | inertial measurement unit: een gyroscoop en een versnellingsmeter in één, voor draaien en optrekken | |
        | **lidar** | een sensor met een ronddraaiende laser; meet bij elke hoek de afstand uit de tijd van het licht | `DISTANCES` |
        | **radar** | een sensor voor afstanden en snelheden met radiogolven, grover dan lidar, en door mist heen | |
        | **point cloud** | de punten van een scan, als array met één rij (x, y) per punt, of (x, y, z) in 3D | `np.array([x, y]).T` |
        """),
        L.watch_out("Het woord encoder betekent in deze course twee dingen. Hier is een encoder een sensor op een wiel: een teller van ticks. In de lessen over neural networks is een encoder het deel van een netwerk dat de invoer omzet in getallen. De twee hebben niets met elkaar te maken."),
        mo.md(r"""
        Sensoren geven metingen in de tijd. De gyroscoop hieronder geeft 10 metingen per seconde, terwijl de robot stilstaat, één seconde draait en weer stilstaat. Elke meting is een draaisnelheid, in graden per seconde.
        """),
        mo.Html(C.gyro_html(L.lang)),
        mo.md(r"""
        Een meting keer 0,1 s is hoe ver de robot in dat tiende van een seconde draaide, en de stukjes samen geven de hele draai: hier 89,98°, een kwartslag. De kleine schommelingen zijn ruis, en elke sensor heeft ruis; de som telt de ruis ook op.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo maak je van de metingen van een sensor iets bruikbaars voor een robot:

    1. Zoek uit wat de sensor meet, en in welke eenheid: ticks, graden per seconde, meters bij een hoek.
    2. Reken de metingen om naar de eenheid van je keuze: ticks / 360 geeft omwentelingen, en omwentelingen · 2 · π · r geeft meters.
    3. Neem voor een afstand d bij een hoek a: x = d · cos a en y = d · sin a, in het eigen assenstelsel van de robot.
    4. Doe stap 2 of 3 met NumPy-arrays voor alle metingen tegelijk.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een wiel met een straal van 5 cm, een encoder met 360 ticks per omwenteling, en 180 getelde ticks. Daarna één lidarstraal met hoek π / 2, recht naar links, met een treffer op 2 m afstand. De cel doet stap 2 van het recept voor de ticks en stap 3 voor de straal, en rondt af op drie decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_sensors():
    import numpy as np

    _ticks_per_turn = 360
    _radius = 0.05
    _ticks = 180
    _turns = _ticks / _ticks_per_turn
    print(round(_turns * 2 * np.pi * _radius, 3))

    _angle = np.pi / 2
    _distance = 2.0
    print(round(_distance * np.cos(_angle), 3), round(_distance * np.sin(_angle), 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    180 ticks zijn een halve omwenteling, en de helft van 31,4 cm is 0,157 m. De straal naar links komt uit op `0.0` en `2.0`: de cosinus van π / 2 is 0, en vooruit komt er niets bij; de sinus is 1, en de hele 2 m gaat naar links. Zonder afronden was x een piepklein getal geweest, zoals `1.2e-16`, en geen 0: π / 2 is in een computer niet exact.

    Het plaatje hieronder is een kamer van bovenaf, met de robot bij het midden, met de neus naar rechts. De lidar stuurt stralen uit op gelijke hoeken rondom, en elke straal eindigt waar de straal een muur of de kast raakt. Tussen twee stralen ziet de lidar niets. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_rays_cell():
    explore_rays = L.explore("rays", "graden tussen twee stralen", lambda s: C.rays_frame(s, L.lang), start=10,
                             values=list(C.STEPS), role="",
                             task="Zoek het grootste aantal graden tussen twee stralen waarbij de lidar de tafelpoot nog ziet.")
    explore_rays
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 10° tussen twee stralen zijn er 36 stralen, en de tafelpoot van 5 cm blijft onzichtbaar: op 1,3 m van de robot liggen de stralen 23 cm uit elkaar. Bij 5° liggen de stralen nog 11,5 cm uit elkaar. Pas vanaf 2° raken stralen de tafelpoot. Een robot met een route op basis van deze scan rijdt er recht tegenaan. Echte lidars sturen elke graad of vaker een straal uit, vele keren per seconde, en een dunne poot of een kabel op de vloer kan er nog steeds tussendoor glippen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_kinds():
    mo.md(r"""
    ## Zelf doen

    ### Oefening 1. Tien sensoren

    Zet elke sensor in een van de twee groepen. Vraag je bij elke sensor af: meet de sensor een deel van de robot, of iets buiten de robot?
    """)
    return


@app.cell(hide_code=True)
def exercise_kinds():
    sort_kinds = L.sort("kinds")
    sort_kinds
    return (sort_kinds,)


@app.cell(hide_code=True)
def check_kinds(sort_kinds):
    result_kinds = L.check("kinds", sort_kinds)
    result_kinds
    return (result_kinds,)


@app.cell(hide_code=True)
def hints_kinds():
    L.hints(
        "kinds",
        [
            "Vraag je per sensor af waardoor de meting verandert: door de robot zelf, of door iets in de wereld rond de robot?",
            "De wielencoder, de hoeksensor en de accumeter meten delen van de robot. De gyroscoop en de versnellingsmeter voelen hoe de robot zelf draait en optrekt.",
            "Vijf meten de robot zelf. Welke van de andere vijf sluit pas een schakelaar als de robot ergens tegenaan rijdt, en waar komen de signalen van GPS vandaan?",
        ],
        why="**Proprioceptief:** de wielencoder, de gyroscoop, de versnellingsmeter, de hoeksensor, de accumeter. **Exteroceptief:** de lidar, de camera, de botssensor, de GPS-ontvanger, de lichtsensor. De botssensor en de lichtsensor zitten op de robot, en toch meten beide sensoren iets buiten de robot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ticks():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Van ticks naar meters

        `ticks_to_meters(ticks)` krijgt een aantal ticks van een wielencoder en moet geven hoe ver het wiel gerold is, in meters. Het vak kent `TICKS_PER_TURN`, 360, en `RADIUS`, de straal van het wiel, 0,05 m. Vervang de twee keer `...`: `turns`, hoeveel omwentelingen van het wiel de ticks zijn, en hoe ver één omwenteling de robot rolt. De check roept `ticks_to_meters(720)` aan, en probeert zes andere aantallen, waaronder 0 en een negatief aantal, voor een wiel met een draai achteruit. Het plaatje tekent je functie van 0 tot 1800 ticks.
        """),
        L.task("Vul de twee keer `...` in, zodat `ticks_to_meters` ticks omrekent naar omwentelingen en omwentelingen naar meters."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ticks():
    box_ticks = L.code_box("ticks", lines=7)
    box_ticks
    return (box_ticks,)


@app.cell(hide_code=True)
def check_ticks(box_ticks):
    result_ticks = L.check("ticks", box_ticks.value)
    result_ticks
    return (result_ticks,)


@app.cell(hide_code=True)
def hints_ticks():
    L.hints(
        "ticks",
        [
            "Stap 2 van het recept: hoeveel omwentelingen zijn 720 ticks, met 360 ticks per omwenteling? En hoe ver rolt een wiel in één omwenteling?",
            "Deel de ticks door `TICKS_PER_TURN` voor de omwentelingen. Eén omwenteling rolt de robot één omtrek van het wiel ver: 2 · π · `RADIUS`.",
            "`turns = ticks / TICKS_PER_TURN` en dan `return turns * 2 * np.pi * ___`",
        ],
        why="`ticks / TICKS_PER_TURN` telt omwentelingen, en `turns * 2 * np.pi * RADIUS` vermenigvuldigt het aantal met de afstand van één omwenteling, 0,314 m. Voor 720 ticks zijn dat 2 omwentelingen, 0,628 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_points():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een scan als point cloud

        `scan_to_points(angles, distances)` krijgt een lidarscan als twee arrays, per straal één hoek in radialen en één afstand in meters, en moet de point cloud geven: een array met één rij (x, y) per straal. Vervang de drie keer `...`: `x` en `y` voor alle stralen tegelijk, en de array voor `return`, met één rij per straal. De check roept `scan_to_points(np.array([0.0, np.pi / 2, np.pi]), np.array([2.0, 1.0, 1.5]))` aan, drie stralen: vooruit, naar links en naar achteren. Daarna probeert de check `scan_to_points(ANGLES, DISTANCES)`, de 36 stralen in de kamer van de slider, en drie andere scans, waaronder een lege. Het plaatje tekent je punten in de kamer.
        """),
        L.task("Vul de drie keer `...` in, zodat `scan_to_points` één rij (x, y) per straal geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_points():
    box_points = L.code_box("points", lines=8)
    box_points
    return (box_points,)


@app.cell(hide_code=True)
def check_points(box_points):
    result_points = L.check("points", box_points.value)
    result_points
    return (result_points,)


@app.cell(hide_code=True)
def hints_points():
    L.hints(
        "points",
        [
            "Stap 3 van het recept voor elke straal tegelijk: met arrays vermenigvuldigt `distances * np.cos(angles)` elke afstand met de cosinus van de bijbehorende hoek.",
            "`np.array([x, y])` heeft twee rijen, één met alle x en één met alle y. Een point cloud wil het andersom: één rij per straal.",
            "`x = distances * np.cos(angles)`, `y = distances * np.sin(angles)` en `return np.array([x, y]).___`",
        ],
        why="`distances * np.cos(angles)` en `distances * np.sin(angles)` doen stap 3 van het recept voor elke straal tegelijk, en `np.array([x, y]).T` maakt van de twee rijen één rij (x, y) per straal, vorm (36, 2) voor de kamer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_standing():
    mo.md(r"""
    ### Oefening 4. Een versnellingsmeter in rust
    """)
    return


@app.cell(hide_code=True)
def choice_standing_cell():
    choice_standing = L.choice(
        "standing",
        question="Een robot staat stil op een vlakke tafel. De versnellingsmeter meet langs de as recht omhoog. Wat meet de versnellingsmeter?",
        options={
            "right": "Ongeveer 9,8 m/s², omhoog",
            "zero": "0 m/s², want de robot beweegt niet, en niets aan de robot trekt op of remt af",
            "down": "Ongeveer 9,8 m/s², omlaag, naar de vloer",
        },
        correct="right",
        why={
            "right": "Een versnellingsmeter voelt de duw tegen het vallen. Op de tafel duwt de tafel de robot omhoog tegen de zwaartekracht in, en de meting is ongeveer 9,8 m/s² omhoog. In vrije val zou de meting 0 zijn. Zo weet een robot, of een telefoon, waar onder is.",
            "zero": "In vrije val zou de meting 0 zijn. Op de tafel houdt iets de robot omhoog tegen de zwaartekracht in: wat voelt de versnellingsmeter daarvan?",
            "down": "De zwaartekracht trekt omlaag, en toch voelt de versnellingsmeter vooral de duw tegen het vallen: welke kant duwt de tafel op?",
        },
    )
    choice_standing
    return (choice_standing,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1852 liet Léon Foucault met een snel draaiend wiel in een frame zien dat de aarde draait, en noemde het apparaat een gyroscoop. De gyroscoop in een IMU is nu een chip van een paar millimeter, zonder draaiend wiel. In 1971, tijdens de missie Apollo 15, mat een laserhoogtemeter vanuit een baan om de maan de hoogte van het maanoppervlak met de tijd van laserlicht. In 2005 won de auto Stanley van Stanford University de DARPA Grand Challenge, 212 km door de Mojavewoestijn zonder bestuurder, met vijf lidars op het dak, een camera, twee radars, GPS en een IMU.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robots van [Armen, wielen, poten en vleugels: soorten robots](/course/open/rob-kinds-of-robots?lang=nl) hadden een lichaam; in deze les kregen de robots zintuigen, elk met een eigen soort getal. Het domein *Robotica en embodied AI* zet deze metingen aan het werk: de ticks van twee wielen vertellen hoe ver en welke kant een robot op reed, de gyroscoop helpt de schatting goed te houden, en de point cloud van een lidar wordt een kaart. De volgende les, *Motoren en grijpers: hoe een robot dingen beweegt*, kijkt naar de andere kant van de cyclus: wat van een opdracht beweging maakt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_standing, result_kinds, result_points, result_ticks):
    L.wrap_up(result_kinds, result_ticks, result_points, choice_standing)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
