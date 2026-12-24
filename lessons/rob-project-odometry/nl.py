# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-project-odometry. Route: course/route/lessen/robotica.yaml. Checks, de functies van de course, de afbeeldingen en het rapport: checks.py; de robot van de course in je project: project/robot/sim.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("rob-project-odometry", "nl")
    C = L.checks   # de gesimuleerde robot, de functies van de course, de afbeeldingen en het rapport


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl) en [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="Bij één meting draait het linkerwiel van een robot 100 ticks en het rechterwiel 120, met 1 mm per tick en 0,2 m tussen de wielen. Hoe draait de robot?",
        options={
            "right": "0,1 radiaal naar links",
            "clockwise": "0,1 radiaal naar rechts",
            "twenty": "20 radialen naar links",
            "small": "0,02 radiaal naar links, de 20 extra ticks van het rechterwiel keer 1 mm",
        },
        correct="right",
        why={
            "right": "Goed: het rechterwiel rolt 0,02 m verder dan het linkerwiel, en 0,02 / 0,2 = 0,1 radiaal, naar links. Je odometry in deze les draait de robot op dezelfde manier, één meting tegelijk.",
            "clockwise": "Het wiel met de langste weg zit aan de buitenkant van de bocht. Welk wiel rolde hier verder? Zie [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl).",
            "twenty": "De 20 extra ticks worden eerst meters: 20 × 1 mm = 0,02 m. Wat krijg je als je dat deelt door de 0,2 m tussen de wielen? Zie [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl).",
            "small": "0,02 m is hoeveel verder het rechterwiel rolt, en de draai deelt dat door de afstand tussen de wielen. Wat is 0,02 / 0,2? Zie [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="Een check bewaart je functie `update` als `work/projects/robot/odometry.py`. Welke regel importeert deze module in een ander bestand van je project?",
        options={
            "right": "`from robot import odometry`",
            "suffix": "`import odometry.py`",
            "work": "`from work.projects import robot`",
            "flip": "`from odometry import robot`, met eerst de module en daarna de map",
        },
        correct="right",
        why={
            "right": "Goed: Python zoekt in `work/projects/`, vindt daar het package `robot` met de module `odometry` erin, en `odometry.update(...)` roept dan je functie aan. Je `drive` in deze les importeert je odometry op deze manier.",
            "suffix": "Een import noemt een module zonder `.py`, en de module zit in een package. Welk package bevat `odometry.py`? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
            "work": "Python zoekt zelf al in `work/projects/`, en de import begint bij het package daarin en hoort de module binnen te halen. Welke module bevat `update`? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
            "flip": "Na `from` komt het package, na `import` de module erin. Welke van de twee is de map? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Waarom

        In [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl) werkte je odometry op ticks uit een lijst van de course, en de course vertelde je waar de robot echt was. Een echte robot geeft de ticks één meting tegelijk, tijdens het rijden, en niemand vertelt de robot waar de robot echt is. In dit project bouw je dat in je eigen projectmap, `work/projects/robot/`, met de modules uit [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl). De course geeft je een gesimuleerde robot op twee wielen, en jij schrijft de odometry, een loop om de robot over een parcours te laten rijden, en een functie voor hoe ver de schatting ernaast zit. In de tweede stap, *Project: naar een doel rijden*, rijdt je robot met de eigen odometry naar een doel.

        **Een voorbeeld uit het dagelijks leven.** Een sporthorloge telt je passen en vermenigvuldigt het aantal met de lengte van één pas, en weet zo hoe ver je liep. Zet je kortere passen dan het horloge denkt, op een steil pad omhoog, dan wijst het horloge een grotere afstand aan dan je echt liep, met elke pas een beetje meer. Het horloge merkt niets: het telt alleen.
        """),
        draw.project_steps(["Je robot houdt de eigen plek bij", "Naar een doel rijden"], 0,
                           here_label="← vandaag", title="Waar je project staat: robot"),
    ])
    return


@app.cell(hide_code=True)
def predict_lap():
    guess_lap = L.guess(
        "lap",
        question="Je robot rijdt een rondje van 6 meter: 2 m rechtdoor, een kwartslag naar links, 1 m, een kwartslag, en hetzelfde nog een keer, terug naar de start. Het rechterwiel is 1% kleiner dan het programma denkt. Hoe ver staat de robot aan het eind van het rondje van de plek volgens de odometry?",
        options={
            "right": "Ongeveer 40 cm",
            "none": "Helemaal niet: de odometry ziet elke tick",
            "six": "Ongeveer 6 cm, 1 procent van de 6 meter van het rondje",
            "meter": "Ongeveer 2 m",
        },
        reveal="**Ongeveer 40 cm.** Een kleiner rechterwiel rolt minder ver dan de ticks zeggen. Op elk recht stuk draait de robot daardoor een beetje naar rechts zonder dat de odometry het merkt, en in elke bocht draait de robot een beetje minder naar links dan de odometry denkt. Na één rondje kijkt de robot zo'n 21° verder naar rechts dan de odometry zegt, en een koers ernaast stuurt elke volgende meter een beetje opzij: de fout in de plek groeit sneller dan 1% van de afstand. Volgens de odometry zelf staat de robot weer bij de start.",
    )
    guess_lap
    return (guess_lap,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De robot in je project.** De course zet een gesimuleerde robot in je project, in `work/projects/robot/sim.py`. De robot heeft twee wielen, 0,2 m uit elkaar, en op elk wiel een encoder: elke millimeter draaien geeft één tick. `new_robot()` maakt een robot, en `move(robot, left_speed, right_speed)` laat de robot één tijdstap van 0,01 seconde rijden, met elke snelheid in meter per seconde, en geeft de ticks van beide wielen tijdens deze stap terug. De echte plek van de robot staat in `robot["pose"]`, als x, y en koers. Je odometry leest deze plek nooit, net zoals een echte robot de eigen plek nooit weet. Net als een echte robot heeft de gesimuleerde robot gebreken buiten het zicht van de encoders: het rechterwiel is 1% kleiner dan het programma denkt, en beide wielen slippen bij toeval een beetje.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Odometry als loop.** Een robot geeft niet aan het eind van een rit alle ticks in één keer. Elke tijdstap vraagt je loop aan `move` de ticks van deze stap, en je `update` maakt er de volgende pose van, net als in de les over odometry: de afstand is het gemiddelde van wat de twee wielen rolden, de draai is het verschil gedeeld door de 0,2 m tussen de wielen, en de robot gaat de afstand langs de oude koers en draait pas daarna. De poses uit de loop vormen het pad volgens de robot. Het rondje van de course duurt 1600 tijdstappen: 16 seconden.

        **Hoe ver ernaast.** Aan het eind vergelijk je twee poses, de schatting en de echte plek. De afstand tussen de punten zegt hoeveel meter de schatting ernaast zit: `np.linalg.norm` van de verschillen in x en in y. Het verschil van de koersen keer 180 / π is het aantal graden waarmee de schatting verder naar links kijkt dan de robot. Bij een echte robot komt de echte plek van buitenaf, zoals van een meetlint of een camera aan het plafond; in de simulatie staat de echte plek in `robot["pose"]`.

        In de figuur tekent de odometry een keurige rechthoek en eindigt bij de start. De robot buigt op elk recht stuk een beetje naar rechts af, en eindigt 0,4 m verderop, op (−0,12; 0,38).
        """),
        L.watch_out("De gebreken van de gesimuleerde robot zijn een keuze van de course: een rechterwiel 1% kleiner dan het programma denkt, en in elke tijdstap een willekeurige slip van elk wiel van ongeveer 2% van deze stap. Een echte robot heeft meer soorten, zoals een hobbel in de vloer."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Betekenis | Voorbeeld |
    |---|---|---|
    | `robot/sim.py` | in je project: de gesimuleerde robot van de course | `from robot import sim` |
    | `move(robot, left_speed, right_speed)` | laat de robot één tijdstap rijden en geeft de ticks van beide wielen terug | `move(robot, 0.5, 0.5)` geeft `(5, 5)` |
    | `robot["pose"]` | de echte plek van de gesimuleerde robot: x, y en koers | `(0.0, 0.0, 0.0)` bij de start |
    | `LAP` | het parcours van de robot: (linkersnelheid, rechtersnelheid, tijdstappen) per stuk | `(0.5, 0.5, 400)`: 2 m rechtdoor |
    | `np.linalg.norm(v)` | de lengte van een vector v | `np.linalg.norm([0.3, 0.4])` is 0,5 |
    | `180 / np.pi` | maakt van radialen graden | 0,1 radiaal is ongeveer 5,73° |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo houdt een robot de eigen plek bij, en zo zie je hoe goed dat lukt:

    1. Begin de schatting bij de pose van de start: (0; 0; 0).
    2. Laat de robot elke tijdstap rijden en lees de ticks van beide wielen.
    3. Reken de ticks om naar meters, en de meters naar een afstand en een draai.
    4. Verplaats de schatting de afstand langs de koers, en draai de schatting daarna.
    5. Vergelijk aan het eind de schatting met de echte plek: de afstand tussen de punten, en het verschil van de koersen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een nieuwe robot rijdt drie tijdstappen rechtdoor, met 0,5 meter per seconde voor beide wielen: stap 2 van het recept, drie keer. Daarna print het voorbeeld de echte plek van de robot, de x en de koers. Voer de cel uit.
    """)
    return


@app.cell
def example_robot():
    # drie tijdstappen rechtdoor met een nieuwe robot
    robot = C.new_robot()
    for step in range(3):
        print(C.move(robot, 0.5, 0.5))
    x, y, heading = robot["pose"]
    print(round(x, 4), round(heading, 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke tijdstap tellen beide encoders 5 ticks: 0,5 m/s keer 0,01 s is 5 mm. Na drie stappen zou een odometry 15 mm rechtdoor zeggen, met koers 0. De robot zelf rolde 14,8 mm en draaide 0,0009 radiaal naar rechts: het rechterwiel is een beetje kleiner, en beide wielen slipten een beetje. Na drie stappen zie je het verschil nog niet; na de 1600 stappen van een rondje is het 40 cm. In oefening 1 schrijf je de odometry, in oefening 2 de loop voor het rijden, en in oefening 3 de functie voor de vergelijking van de schatting met de echte plek.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Je odometry

        `update(pose, left_ticks, right_ticks)` geeft de pose na één meting van de encoders: stap 3 en 4 van het recept. De eerste regels importeren `np` en `sim`, de robot van je project, en je odometry gebruikt de eigen getallen van de robot, `sim.METERS_PER_TICK` en `sim.WIDTH`. De functie haalt `pose` uit elkaar in `x`, `y` en `heading`. Daarna rekent de functie de ticks om naar de meters `left` en `right`, en berekent `distance` en `turn`. Vervang de twee `...` door de nieuwe `x` en de nieuwe `y`: elk de oude waarde plus `distance` langs de oude `heading`. De `return` draait de robot pas daarna, met `heading + turn`. Je `update` komt in je project zodra het klopt, als `work/projects/robot/odometry.py`.

        De check roept `update((0.0, 0.0, 0.0), 100, 120)` aan: daar moet `(0.11, 0, 0.1)` uit komen. Daarna nog vier metingen, waaronder één van een robot in de richting van de y-as.
        """),
        L.task("Verplaats x en y de afstand langs de oude koers."),
    ])
    return


@app.cell(hide_code=True)
def exercise_update():
    box_update = L.code_box("update", lines=15)
    box_update
    return (box_update,)


@app.cell(hide_code=True)
def check_update(box_update):
    result_update = L.check("update", box_update.value)
    result_update
    return (result_update,)


@app.cell(hide_code=True)
def hints_update():
    L.hints(
        "update",
        [
            "Een robot met koers 0 kijkt in de richting van de x-as: `np.cos(0)` is 1 en `np.sin(0)` is 0, en een stap telt `distance` op bij `x` en niets bij `y`.",
            "Controleer met de hand met `update((0.0, 0.0, 0.0), 100, 120)`: het linkerwiel rolt 0,1 m en het rechterwiel 0,12 m, en `distance` is 0,11 en `turn` 0,1. Met koers 0 verwacht de check `(0.11, 0, 0.1)`.",
            "`    x = x + distance * np.___(heading)`",
        ],
        why="`x = x + distance * np.cos(heading)` en `y = y + distance * np.sin(heading)` verplaatsen de robot `distance` langs de koers aan het begin van de meting; `heading + turn` in de `return` draait de robot pas daarna.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_drive(result_update):
    result_update  # opnieuw gemaakt na de check van oefening 1: deze check bewaart je odometry
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een parcours rijden

        `drive(robot, commands)` laat `robot` rijden volgens `commands` en geeft elke pose van je odometry terug: stap 1 tot en met 4 van het recept. De eerste regel importeert twee modules van je project: `odometry`, met je `update` uit oefening 1, en `sim`. Elk commando is een tuple van `left_speed`, `right_speed` en `steps`, het aantal tijdstappen van dit commando. `pose` begint bij de start, en `poses` bewaart de start. Voor elk commando draait de binnenste loop één keer per tijdstap: `range(steps)` telt de tijdstappen, en `_` is een naam voor een getal zonder nut voor de loop. Vervang de twee `...`: `left_ticks` en `right_ticks`, de ticks van `sim.move(robot, left_speed, right_speed)` voor deze stap, en de volgende `pose`, uit `odometry.update` met de laatste pose. Je `drive` komt in je project zodra het klopt, als `work/projects/robot/drive.py`.

        De check roept `drive(new_robot(0), [(0.5, 0.5, 3)])` aan: daar moeten vier poses rechtdoor uit komen, de start en één voor elke stap. Daarna nog vijf ritten, waaronder een bocht naar rechts, een parcours zonder commando's en het hele `LAP`.
        """),
        L.course_versions(),
        L.task("Lees elke tijdstap de ticks en maak er de volgende pose van."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drive():
    box_drive = L.code_box("drive", lines=13)
    box_drive
    return (box_drive,)


@app.cell(hide_code=True)
def check_drive(box_drive, result_update):
    result_update  # opnieuw checken als oefening 1 je odometry bewaart
    result_drive = L.check("drive", box_drive.value)
    result_drive
    return (result_drive,)


@app.cell(hide_code=True)
def hints_drive():
    L.hints(
        "drive",
        [
            "`sim.move(robot, left_speed, right_speed)` laat de robot één tijdstap rijden en geeft twee getallen terug, de ticks van het linkerwiel en van het rechterwiel; `left_ticks, right_ticks = ...` zet deze getallen in twee namen.",
            "Controleer met de hand met `drive(new_robot(0), [(0.5, 0.5, 3)])`: in elke stap draaien beide wielen 0,5 × 0,01 m = 5 mm, 5 ticks. De check verwacht vier poses: `(0, 0, 0)`, en dan 5, 10 en 15 mm langs x.",
            "`            pose = odometry.update(___, left_ticks, right_ticks)`",
        ],
        why="`left_ticks, right_ticks = sim.move(robot, left_speed, right_speed)` laat de robot één tijdstap rijden en leest de encoders; `pose = odometry.update(pose, left_ticks, right_ticks)` maakt van deze ticks de volgende pose, vanaf de laatste pose.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_off():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe ver ernaast

        `off(estimate, truth)` vergelijkt twee poses: stap 5 van het recept. `estimate` is de plek volgens je odometry, `truth` de echte plek. De functie haalt beide uit elkaar: `x`, `y` en `heading` van de schatting, `true_x`, `true_y` en `true_heading` van de echte plek, en `np` is NumPy. Vervang de twee `...`. `meters` is de afstand tussen de twee punten: `np.linalg.norm` van de verschillen in x en in y. `degrees` is het aantal graden waarmee de schatting verder naar links kijkt dan de robot: de koers van de schatting min de echte koers, keer `180 / np.pi`. Je `off` komt in je project zodra het klopt, als `work/projects/robot/measure.py`.

        De check roept `off((1.0, 2.0, 0.5), (1.3, 2.4, 0.3))` aan: daar moet `(0.5, 11.4592)` uit komen. Daarna nog vijf paren, waaronder het eind van één rondje van je robot.
        """),
        L.task("Geef de afstand tussen de twee punten en het verschil van de koersen in graden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_off():
    box_off = L.code_box("off", lines=9)
    box_off
    return (box_off,)


@app.cell(hide_code=True)
def check_off(box_off):
    result_off = L.check("off", box_off.value)
    result_off
    return (result_off,)


@app.cell(hide_code=True)
def hints_off():
    L.hints(
        "off",
        [
            "`np.linalg.norm` van een lijst getallen is de lengte van deze vector: `np.linalg.norm([0.3, 0.4])` is 0,5, de lange zijde van een rechthoekige driehoek met zijden 0,3 en 0,4.",
            "Controleer met de hand met `off((1.0, 2.0, 0.5), (1.3, 2.4, 0.3))`: de punten verschillen 0,3 in x en 0,4 in y en liggen 0,5 m uit elkaar, en de koersen verschillen 0,2 radiaal, 0,2 × 180 / π ≈ 11,46°. De check verwacht `(0.5, 11.4592)`.",
            "`    meters = np.linalg.norm([x - true_x, ___])`",
        ],
        why="`np.linalg.norm([x - true_x, y - true_y])` is de afstand tussen de twee punten, en `(heading - true_heading) * 180 / np.pi` het verschil van de koersen in graden: positief als de schatting verder naar links kijkt dan de robot.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### Wat je project nu kan

    Je project bevat nu je odometry, je drive en je off. Hieronder laat je `drive` de robot van je project het rondje rijden, zo vaak als je kiest, en zegt je `off` hoe ver de schatting aan het eind ernaast zit; een deel dat je nog niet hebt gemaakt komt van de course. Groeit de fout zoals je verwacht? Je kunt de robot ook veranderen: open `work/projects/robot/sim.py`, zet `SMALLER` op `0.0`, bewaar het bestand, kies opnieuw het aantal rondjes, en kijk wat er van de fout over is.
    """)
    return


@app.cell(hide_code=True)
def report_choice():
    report_laps = mo.ui.dropdown(options=C.LAP_CHOICES["nl"], value=C.LAP_START["nl"], label="Rondjes")
    report_laps
    return (report_laps,)


@app.cell(hide_code=True)
def report_picture(report_laps, result_drive, result_off, result_update):
    _r = (result_update, result_drive, result_off)   # zodat deze cel na elke check opnieuw draait
    mo.Html(C.report(L.lang, report_laps.value))
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    Met de robot van de course eindigt één rondje 0,4 m en 21,3° ernaast, twee rondjes 0,78 m en 40,2°, en vijf rondjes 1,78 m en 99,9°. Elke keer zegt de odometry dat de robot weer bij de start staat. De fout in de koers groeit met ongeveer 20° per rondje, want elk rondje heeft hetzelfde kleinere wiel, en de fout in meters groeit mee. Met `SMALLER` op 0 blijft alleen de slip over, en slip komt bij toeval: een rondje eindigt dan een paar centimeter ernaast.

    ### Oefening 4. Een betere schatting
    """)
    return


@app.cell(hide_code=True)
def choice_calibrate_cell():
    choice_calibrate = L.choice(
        "calibrate",
        question="De meeste fout komt van het rechterwiel, 1% kleiner dan het programma denkt. Welke verandering maakt de odometry na één rondje veel beter?",
        options={
            "right": "Meet het rechterwiel één keer en tel 0,99 mm voor elke tick van dit wiel",
            "slow": "Rijd het rondje op halve snelheid",
            "twice": "Rijd het rondje twee keer en neem het gemiddelde van de twee schattingen",
            "fine": "Tel tien keer zoveel ticks per omwenteling, en de encoders zien elke tiende millimeter",
        },
        correct="right",
        why={
            "right": "Goed: met 0,99 mm voor elke tick van het rechterwiel eindigt hetzelfde rondje 2 cm en 2,3° ernaast, in plaats van 40 cm en 21,3°. Wat overblijft is de slip, en slip komt bij toeval: geen meting van het wiel haalt slip weg. Een fout met in elke meter dezelfde grootte kun je één keer meten en uit de odometry halen.",
            "slow": "Op halve snelheid eindigt het rondje nog steeds 39 cm ernaast: het rechterwiel is in elke meter even klein. Komt de fout van de snelheid, of van het wiel?",
            "twice": "Beide rondjes hebben hetzelfde kleinere wiel, en beide schattingen zeggen dat de robot weer bij de start staat. Wat geeft het gemiddelde van twee schattingen met dezelfde fout?",
            "fine": "Met een tick van 0,1 mm eindigt het rondje nog steeds 40 cm ernaast: de encoders tellen het draaien fijner, en het wiel rolt nog steeds 1% minder dan elke omwenteling zegt. Komt de fout van het tellen, of van het wiel?",
        },
    )
    choice_calibrate
    return (choice_calibrate,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl) telde je odometry ticks op uit een lijst van de course. Hier geeft je robot de ticks één tijdstap tegelijk tijdens het rijden, en zag je de schatting wegdrijven van een echte plek buiten het zicht van de robot zelf. [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl) liet zien hoe een check je code bewaart; hier gebruikt de ene module van je project de andere, want je `drive` importeert je `update`, en `work/projects/robot/` bevat je odometry, je drive en je off. In de tweede stap, *Project: naar een doel rijden*, stuurt je robot met de eigen odometry naar een doel. Het domein *Robotica en embodied AI* bouwt hierop voort: de volgende les, *Meten, vergelijken, bijsturen: regelen met terugkoppeling*, laat zien hoe een robot reageert op het verschil tussen de echte plek en de plek waar de robot hoort te zijn.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_calibrate, result_drive, result_off, result_update):
    L.wrap_up(result_update, result_drive, result_off, choice_calibrate)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
