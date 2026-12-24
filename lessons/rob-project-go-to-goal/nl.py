# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-project-go-to-goal. Route: course/route/lessen/robotica.yaml. Checks, de functies van de course, de schuif, de afbeeldingen en het rapport: checks.py; de robot van het project: rob-project-odometry/project/robot/sim.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("rob-project-go-to-goal", "nl")
    C = L.checks   # de robot van het project, de functies van de course, de schuif, de afbeeldingen en het rapport


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Project: je robot houdt de eigen plek bij](/course/open/rob-project-odometry?lang=nl) en [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_move():
    quick_move = L.choice(
        "quick-move",
        question="Je `drive` in `work/projects/robot/drive.py` begint met `from robot import odometry, sim`. Welke regel laat de robot één tijdstap rijden en leest de ticks van de wielen?",
        options={
            "right": "`left_ticks, right_ticks = sim.move(robot, left_speed, right_speed)`",
            "update": "`left_ticks, right_ticks = odometry.update(pose, left_speed, right_speed)`",
            "bare": "`left_ticks, right_ticks = move(robot, left_speed, right_speed)`",
            "pose": "`robot[\"pose\"] = sim.move(robot, left_speed, right_speed)`, zodat de robot weet waar de robot echt staat",
        },
        correct="right",
        why={
            "right": "Goed: `sim` is de robot van je project, en `sim.move` laat de robot één tijdstap van 0,01 seconde rijden en geeft de ticks van beide wielen terug. Je `go_to` in deze les roept `sim.move` op dezelfde manier aan, met snelheden van je regelaar.",
            "update": "`odometry.update` maakt van ticks de volgende pose; de functie laat de robot niet rijden. Welke module bevat de robot zelf? Zie [Project: je robot houdt de eigen plek bij](/course/open/rob-project-odometry?lang=nl).",
            "bare": "De eerste regel importeert de module `sim`, niet de losse functie `move`. Hoe roep je een functie aan uit een module na de import? Zie [Project: je robot houdt de eigen plek bij](/course/open/rob-project-odometry?lang=nl).",
            "pose": "`sim.move` geeft ticks terug en schrijft de echte pose zelf, en je odometry leest `robot[\"pose\"]` nooit. Welke namen horen de ticks te bevatten? Zie [Project: je robot houdt de eigen plek bij](/course/open/rob-project-odometry?lang=nl).",
        },
    )
    quick_move
    return (quick_move,)


@app.cell(hide_code=True)
def quick_check_closer():
    quick_closer = L.choice(
        "quick-closer",
        question="Een karretje rijdt met proportionele regeling naar het doel. Wat doet de duw als het karretje dichter bij het doel komt?",
        options={
            "right": "De duw wordt kleiner, samen met de afstand tot het doel",
            "on-off": "De duw blijft op vol vermogen tot het karretje voorbij het doel is, en keert dan om",
            "grows": "De duw groeit, zodat het karretje op tijd aankomt",
            "same": "De duw blijft de hele weg gelijk",
        },
        correct="right",
        why={
            "right": "Goed: de duw is de versterking keer de regelfout, en krimpt mee met de fout. Je regelaar in deze les doet dit twee keer: draaien in verhouding tot de koersfout, en rijden in verhouding tot de afstand.",
            "on-off": "Dat is aan-uitregeling. Waarmee vermenigvuldigt proportionele regeling de versterking? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
            "grows": "De duw is de versterking keer de resterende afstand. Wat gebeurt er met dit product als de afstand krimpt? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
            "same": "Een duw zonder verandering kijkt nooit naar de fout. Wat vermenigvuldigt proportionele regeling met de versterking? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
        },
    )
    quick_closer
    return (quick_closer,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Waarom

        In [Project: je robot houdt de eigen plek bij](/course/open/rob-project-odometry?lang=nl) reed je robot een parcours dat vooraf vastlag: zoveel tijdstappen met deze snelheden. De robot keek nooit waar de robot was. Een robot met een plek als doel (zoals het laadstation of een tafel) moet sturen: meten waar de robot is, vergelijken met waar de robot hoort te zijn, en bijsturen, net als het karretje van [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl). In deze tweede stap van het project krijgt je robot een regelaar in `work/projects/robot/`: de robot draait naar een doel toe, rijdt erheen en stopt dichtbij, met de pose van de eigen odometry als meting. Daarna rijdt de robot naar een lijst doelen, het ene na het andere, en zie je hoe dichtbij de robot echt komt.

        **Een voorbeeld uit het dagelijks leven.** In het donker loop je in je eigen kamer naar het lichtknopje: je draait naar de plek waar je het knopje verwacht, loopt, en gaat langzamer lopen als je dichtbij komt. Klopt je idee van je eigen plek een stap niet, dan komt je hand een stap naast het knopje terecht, hoe goed je ook stuurt.
        """),
        draw.project_steps(["Je robot houdt de eigen plek bij", "Naar een doel rijden"], 1,
                           here_label="← vandaag", title="Waar je project staat: robot"),
    ])
    return


@app.cell(hide_code=True)
def predict_round():
    guess_round = L.guess(
        "round",
        question="Je robot rijdt na elkaar naar vier doelen: (2; 0), (2; 1), (0; 1) en terug naar de start, (0; 0). Bij elk doel stopt de robot zodra de odometry zegt dat de robot binnen 5 cm is. Het rechterwiel is nog steeds 1% kleiner dan het programma denkt. Hoe ver staat de robot aan het eind echt van de start?",
        options={
            "right": "Ongeveer 47 cm",
            "close": "Binnen 5 cm, want de regelaar stopt pas zo dicht bij elk doel",
            "tiny": "Ongeveer 1 cm",
            "far": "Ongeveer 2 m",
        },
        reveal="**Ongeveer 47 cm.** De regelaar stuurt op de odometry, en de odometry komt bij elk doel: volgens de eigen telling stopt de robot binnen 5 cm van elk doel, ook bij de start. Maar de odometry drijft af, net als in de eerste stap van het project: elk recht stuk draait de robot iets verder naar rechts dan de odometry denkt. Bij het laatste doel stopt de robot echt 47 cm van de start, ongeveer even ver als na het rondje van de eerste stap, met 40 cm ernaast.",
    )
    guess_round
    return (guess_round,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee regelaars in één.** Om bij een doel te komen moet de robot twee dingen bijsturen: de richting van de robot, en de afstand tot het doel. Elk krijgt een proportionele regelaar, net als in [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl). De robot draait in verhouding tot de koersfout (de hoek tussen de koers en de richting van het doel), en rijdt vooruit in verhouding tot de afstand, nooit sneller dan een topsnelheid. Met een draaiversterking van 3 draait de robot 1,5 radiaal per seconde bij een doel 0,5 radiaal naar links. Met een rijversterking van 1 rijdt de robot 0,4 m/s bij een doel op 0,4 m, en de topsnelheid van 0,5 m/s bij een doel op 2 m. Komt de robot dichterbij, dan krimpen beide fouten, en het draaien en de snelheid krimpen mee.

        **Van twee snelheden naar twee wielen.** De regelaar bepaalt hoe snel de robot vooruit rijdt, `forward`, in meter per seconde, en hoe snel de robot draait, `turn`, in radiaal per seconde. De wielen leveren dit, net als in [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl): de snelheid vooruit is het gemiddelde van de twee wielsnelheden, het draaien het verschil gedeeld door de breedte. Omgekeerd staat elk wiel een halve breedte van het midden van de robot, en rijdt het linkerwiel `forward - turn * WIDTH / 2` en het rechterwiel `forward + turn * WIDTH / 2`. Draait de robot naar links, met een positieve `turn`, dan is het rechterwiel het snelste.

        **De richting van het doel.** `np.arctan2(dy, dx)` geeft de hoek van de pijl van de robot naar het doel, de richting van het doel (in de code `bearing`): `dy` en `dx` zeggen hoe ver het doel langs y en langs x ligt. De koersfout is deze richting min de koers, teruggebracht tot tussen −π en π, zodat de robot de korte kant op draait. Een doel in richting −3 voor een robot met koers 3 geeft een verschil van −6 radiaal, bijna een hele draai naar rechts; teruggebracht is het 0,28 radiaal naar links. `np.arctan2(np.sin(a), np.cos(a))` brengt elke hoek `a` zo terug.

        **Stoppen als de robot dichtbij is.** Elke tijdstap meet de loop met de odometry de afstand tot het doel, en stopt zodra de afstand onder 5 cm komt. De snelheid krimpt met de afstand, en zonder deze stop zou de robot nog lang naar het doel blijven kruipen. Komt de robot nooit bij het doel, dan eindigt de rit na 2000 tijdstappen, 20 seconden.

        **Wat de regelaar ziet.** De pose voor de regelaar is de schatting van je odometry. De regelaar verkleint het verschil tussen deze schatting en het doel, en weet niets van de gebreken van de robot. In de figuur rijdt de robot één rondje langs vier doelen: de odometry komt bij elke ring, en de robot zelf drijft bij elk doel iets verder naar rechts af.
        """),
        mo.Html(C.idea_html(L.lang)),
        L.watch_out("De versterkingen en de topsnelheid zijn een keuze van de course voor deze robot. Een echte robot begrenst ook hoe snel elk wiel mag draaien en hoe snel de snelheid mag veranderen; de schuif hieronder laat zien waarom."),
    ])
    return


@app.cell(hide_code=True)
def text_before_play():
    mo.md(r"""
    Hieronder stuurt een robot zonder gebreken (gelijke wielen, geen slip) naar een doel links achter de robot, op (−0,5; 1), met andere draaiversterkingen. De robot begint in de oorsprong, in de richting van de x-as, met de rijversterking en de topsnelheid van de course. Verschuif de schuif.
    """)
    return


@app.cell(hide_code=True)
def explore_turn_cell():
    explore_turn = L.explore("turn", "Draaiversterking", lambda k: C.turn_frame(k, L.lang), start=3,
                             values=list(C.TURNS), role="",
                             task="Zoek de laagste draaiversterking waarmee de robot nog bij het doel komt.")
    explore_turn
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Met een draaiversterking van 0,5 of minder komt de robot nooit bij het doel: de robot rijdt op topsnelheid en draait langzaam, en cirkelt rond het doel. Met 1 komt de robot er na 5,16 seconden, met een omweg van 1,77 m; met 3, de versterking van de course, na 3,86 seconden over 1,23 m. Een nog hogere versterking levert steeds minder op en vraagt meer van de wielen: met 20 moet een wiel bij de start 4,57 m/s draaien, meer dan negen keer de topsnelheid van de robot.
    """)
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | `np.arctan2(dy, dx)` | de hoek van de pijl (dx, dy), van −π tot π | `np.arctan2(1.0, 1.0)` is 0,7854, π / 4 |
    | `bearing` | de richting van het doel, gezien vanaf de robot | een doel recht links van de oorsprong: π / 2 |
    | `error` | de koersfout: hoe ver het doel naast de koers ligt, van −π tot π, positief naar links | koers 0 en richting 0,5: fout 0,5 |
    | `TURN_GAIN` | hoe snel de robot draait voor elke radiaal koersfout | 3: 1,5 radiaal per seconde bij een fout van 0,5 |
    | `forward` en `turn` | hoe snel de robot vooruit rijdt, in m/s, en hoe snel de robot draait, in radiaal per seconde | `forward` 0,5 en `turn` 0: rechtdoor |
    | `CLOSE` | hoe dicht bij het doel de robot stopt, volgens de odometry | 0,05 m |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo rijdt een robot met terugkoppeling naar een doel, en naar een lijst doelen:

    1. Meten: neem de pose volgens je odometry.
    2. Vergelijken: de afstand tot het doel, en de koersfout tussen de koers en de richting van het doel.
    3. Stop als de afstand onder 5 cm komt.
    4. Bijsturen: draai in verhouding tot de koersfout, en rijd in verhouding tot de afstand, hooguit op topsnelheid.
    5. Maak van de twee snelheden de snelheden van het linker- en het rechterwiel, rijd één tijdstap en werk de odometry bij. Dan terug naar stap 1.
    6. Voor een lijst doelen: begin elke rit bij de laatste pose van de odometry, en noteer hoe ver van het doel de robot echt stopte.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een robot in de oorsprong kijkt in de richting van x, en het doel ligt op (1; 1): stap 2, 4 en 5 van het recept, één keer, met een draaiversterking van 3, een rijversterking van 1 en een topsnelheid van 0,5. De koers is 0, en de koersfout is hier de richting van het doel zelf; de halve breedte van de robot is 0,1 m. Het voorbeeld print drie regels: de richting van het doel, het draaien met de snelheid vooruit, en de snelheden van beide wielen. Voer de cel uit.
    """)
    return


@app.cell
def example_steer():
    import numpy as np

    # een robot in de oorsprong in de richting van x en een doel een meter langs x en y
    bearing = np.arctan2(1.0, 1.0)
    print(round(bearing, 4))
    turn = 3.0 * bearing
    forward = min(1.0 * np.linalg.norm([1.0, 1.0]), 0.5)
    print(round(turn, 4), forward)
    print(round(forward - turn * 0.1, 4), round(forward + turn * 0.1, 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het doel ligt 0,7854 radiaal, 45°, naar links, en de robot draait 2,3562 radiaal per seconde. Het doel ligt 1,41 m verderop, meer dan de 0,5 m waar de snelheid begint te zakken, en de robot rijdt vooruit op topsnelheid, 0,5 m/s. Het linkerwiel krijgt 0,5 − 2,3562 × 0,1 = 0,2644 m/s en het rechterwiel 0,7356 m/s: het rechterwiel is sneller, en de robot buigt naar links af, naar het doel. In oefening 1 schrijf je deze regelaar, in oefening 2 de loop voor de rit naar één doel, en in oefening 3 de tocht langs een lijst doelen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Je regelaar

        `steer(pose, goal)` geeft de snelheden van de twee wielen om de robot dichter bij `goal` te brengen: stap 2 en 4 van het recept, en de eerste helft van stap 5. De eerste regels importeren `np` en `sim`, de robot van je project, en geven `TURN_GAIN`, `DRIVE_GAIN` en `TOP_SPEED` een waarde. De functie pakt `pose` uit in `x`, `y` en `heading` en `goal` in `goal_x` en `goal_y`, en berekent `distance`, `bearing` en de koersfout `error`. `forward` staat er al: `min` houdt deze snelheid op hooguit `TOP_SPEED`. Vervang de drie `...`: `turn`, uit de koersfout en `TURN_GAIN`, en de snelheden `left` en `right` van de twee wielen, uit `forward`, `turn` en `sim.WIDTH`. Klopt je functie, dan komt je `steer` in je project, als `work/projects/robot/controller.py`.

        De check roept `steer((0.0, 0.0, 0.0), (1.0, 1.0))` aan: er moet `(0.2644, 0.7356)` uitkomen, net als in het uitgewerkte voorbeeld. Daarna nog vijf, met daarbij een doel achter de robot en een robot al op het eigen doel.
        """),
        L.task("Draai in verhouding tot de koersfout, en geef elk wiel de eigen snelheid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=19)
    box_steer
    return (box_steer,)


@app.cell(hide_code=True)
def check_steer(box_steer):
    result_steer = L.check("steer", box_steer.value)
    result_steer
    return (result_steer,)


@app.cell(hide_code=True)
def hints_steer():
    L.hints(
        "steer",
        [
            "Een positieve `error` betekent een doel aan de linkerkant. Om naar links te draaien moet het rechterwiel sneller rijden dan het linkerwiel.",
            "Reken na met `steer((0.0, 0.0, 0.0), (1.0, 1.0))`: `error` is 0,7854, `turn` wordt 3 × 0,7854 = 2,3562, en `forward` is 0,5. De halve breedte is 0,1 m: het linkerwiel krijgt 0,5 − 0,2356 = 0,2644 en het rechterwiel 0,7356.",
            "`    left = forward - turn * sim.WIDTH / ___`",
        ],
        why="`turn = TURN_GAIN * error` draait in verhouding tot de koersfout. `left = forward - turn * sim.WIDTH / 2` en `right = forward + turn * sim.WIDTH / 2` geven de wielen het gemiddelde `forward` en het verschil `turn * sim.WIDTH`: de robot rijdt met `forward` en draait met `turn`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_go_to(result_steer):
    result_steer  # opnieuw gemaakt na de check van oefening 1, en deze check bewaart je regelaar
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Naar één doel rijden

        `go_to(robot, pose, goal)` laat `robot` rijden van `pose`, de plek volgens de odometry, naar `goal`, en geeft elke pose van de odometry onderweg terug: stap 1 tot en met 5 van het recept. De eerste regels importeren `np` en drie modules van je project: `controller`, met je `steer`, `odometry`, met je `update` van de eerste stap, en `sim`. Verder geven de regels `CLOSE` en `MOST_STEPS` een waarde. `poses` begint met `pose`. De loop draait hooguit `MOST_STEPS` keer: `range(MOST_STEPS)` telt de keren, en `_` is een naam voor een getal zonder nut voor de loop. Elke keer pakt de loop `pose` uit in `x`, `y` en `heading` en berekent `distance`, de afstand tot het doel volgens de odometry. Vervang de twee `...`: de voorwaarde van de `if`, om de rit met `return poses` te beëindigen zodra de robot dichtbij genoeg is, en `left_speed` en `right_speed`, van je regelaar voor deze pose en dit doel. De regels daarna komen uit je `drive`: `sim.move` laat de robot één tijdstap rijden en geeft `left_ticks` en `right_ticks`, en `odometry.update` maakt de volgende pose, en deze pose gaat in `poses`. Klopt je functie, dan komt je `go_to` in je project, als `work/projects/robot/navigate.py`.

        De check roept `go_to(new_robot(0), (0.0, 0.0, 0.0), (0.5, 0.0))` aan: er moeten 230 poses uitkomen, van de start tot 0,45 m langs x. Daarna nog vier, met daarbij een robot al binnen 5 cm van het eigen doel, en een doel te ver weg voor 20 seconden.
        """),
        L.course_versions(),
        L.task("Stop zodra de robot dichtbij is, en haal de snelheden van elke stap uit je regelaar."),
    ])
    return


@app.cell(hide_code=True)
def exercise_go_to():
    box_go_to = L.code_box("go_to", lines=19)
    box_go_to
    return (box_go_to,)


@app.cell(hide_code=True)
def check_go_to(box_go_to, result_steer):
    result_steer  # opnieuw checken als oefening 1 je regelaar bewaart
    result_go_to = L.check("go_to", box_go_to.value)
    result_go_to
    return (result_go_to,)


@app.cell(hide_code=True)
def hints_go_to():
    L.hints(
        "go_to",
        [
            "`distance < CLOSE` is `True` zodra de odometry zegt dat de robot minder dan 5 cm van het doel staat; de `if` voert dan `return poses` uit, en de rit is voorbij.",
            "Reken na met het begin van `go_to(new_robot(0), (0.0, 0.0, 0.0), (0.5, 0.0))`: de robot staat 0,5 m van het doel, de loop stopt nog niet, en je regelaar geeft beide wielen 0,5 m/s, want het doel ligt recht vooruit. De robot gaat langzamer rijden als de robot dichterbij komt, en stopt op 0,45 m.",
            "`        left_speed, right_speed = controller.steer(___, goal)`",
        ],
        why="`if distance < CLOSE:` beëindigt de rit zodra de odometry binnen 5 cm van het doel is, en `left_speed, right_speed = controller.steer(pose, goal)` haalt de snelheden van deze stap uit je regelaar, met de pose van de odometry: de enige pose bekend bij de robot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tour(result_go_to, result_steer):
    result_steer, result_go_to  # opnieuw gemaakt na de checks van oefening 1 en 2, en deze checks bewaren je bestanden
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een tocht langs doelen

        `tour(robot, goals)` laat `robot` na elkaar naar elk doel van `goals` rijden, en houdt een logboek bij: stap 6 van het recept. De eerste regels importeren `np` en twee modules van je project: `measure`, met je `off` van de eerste stap, en `navigate`, met je `go_to`. `pose` begint bij de start, en `log` is leeg. Voor elk `goal` laat `navigate.go_to` de robot erheen rijden en geeft `poses` terug; daarna pakken `true_x`, `true_y` en `true_heading` de echte plek van de robot uit, `robot["pose"]`. Vervang de drie `...`. `pose` is de pose waarmee de robot stopte, en de volgende rit begint hier. `missed` is het aantal meter van de echte plek van de robot tot het doel, met `np.linalg.norm`. `drift` is het aantal meter tussen de odometry en de echte plek: het eerste getal van `measure.off`. `log.append` bewaart beide voor elk doel. Klopt je functie, dan komt je `tour` in je project, als `work/projects/robot/tour.py`.

        De check roept `tour(new_robot(0), [(0.5, 0.0), (0.5, 0.5)])` aan: er moet `[(0.0526, 0.0075), (0.0698, 0.0236)]` uitkomen. Daarna nog vier, met daarbij de vier doelen van een rondje en een tocht zonder doelen.
        """),
        L.course_versions(),
        L.task("Begin elke rit waar de vorige stopte, en noteer hoe ver de robot echt naast elk doel stopte."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tour():
    box_tour = L.code_box("tour", lines=17)
    box_tour
    return (box_tour,)


@app.cell(hide_code=True)
def check_tour(box_tour, result_go_to, result_steer):
    result_steer, result_go_to  # opnieuw checken als oefening 1 en 2 je bestanden bewaren
    result_tour = L.check("tour", box_tour.value)
    result_tour
    return (result_tour,)


@app.cell(hide_code=True)
def hints_tour():
    L.hints(
        "tour",
        [
            "`poses[-1]` is de laatste pose van een lijst: waar de robot volgens de odometry stopte.",
            "Reken na met het eerste doel van `tour(new_robot(0), [(0.5, 0.0), (0.5, 0.5)])`: de odometry stopt op 0,45 m langs x, de robot staat echt 0,0526 m van (0,5; 0), en de odometry ligt 0,0075 m van de echte plek van de robot. De eerste rij wordt `(0.0526, 0.0075)`.",
            "`        drift = measure.off(pose, robot[\"pose\"])[___]`",
        ],
        why="`pose = poses[-1]` laat de volgende rit beginnen waar deze rit volgens de odometry eindigde; `missed = np.linalg.norm([goal[0] - true_x, goal[1] - true_y])` is hoe ver van het doel de robot echt stopte; `drift = measure.off(pose, robot[\"pose\"])[0]` is hoe ver de odometry van de echte plek ligt, in meter.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### Wat je project nu kan

    Je robot rijdt nu zelf naar de doelen, met je `steer`, je `go_to` en je `tour` in je project, bovenop de odometry en de off van de eerste stap. Hieronder laat je `go_to` de robot van je project zoveel rondjes langs de vier doelen rijden als je kiest, en je `tour` zegt hoe ver van het laatste doel de robot echt stopte; een deel nog niet van jou komt van de course. Groeit de fout net als in de eerste stap? Je kunt de robot weer veranderen: open `work/projects/robot/sim.py`, zet `SMALLER` op `0.0`, bewaar het bestand, en kies de rondjes opnieuw.
    """)
    return


@app.cell(hide_code=True)
def report_choice():
    report_rounds = mo.ui.dropdown(options=C.ROUND_CHOICES["nl"], value=C.ROUND_START["nl"], label="Rondjes")
    report_rounds
    return (report_rounds,)


@app.cell(hide_code=True)
def report_picture(report_rounds, result_go_to, result_steer, result_tour):
    _r = (result_steer, result_go_to, result_tour)   # zodat deze cel na elke check draait
    mo.Html(C.report(L.lang, report_rounds.value))
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    Met de robot van de course eindigt één rondje 47 cm van de start, twee rondjes 88 cm, en vijf rondjes 1,82 m, terwijl de odometry elke keer zegt dat de robot binnen 5 cm van elk doel stopte. De regelaar deed wat de regelaar kon: de schatting kwam bij de doelen. Met `SMALLER` op 0 blijft de slip over, en één rondje eindigt 7 cm van de start.

    ### Oefening 4. Dichter bij het doel
    """)
    return


@app.cell(hide_code=True)
def choice_better_cell():
    choice_better = L.choice(
        "better",
        question="Na één rondje stopt je robot 47 cm van de start, terwijl de odometry zegt dat de robot binnen 5 cm is. Welke verandering brengt de robot zelf veel dichterbij?",
        options={
            "right": "Tel 0,99 mm voor elke tick van het rechterwiel",
            "gain": "Verhoog `TURN_GAIN` van 3 naar 10",
            "close": "Zet `CLOSE` op `0.01`, zodat de robot pas binnen 1 cm stopt",
            "slow": "Zet `TOP_SPEED` op `0.25`, zodat de regelaar twee keer zo lang heeft om bij te sturen",
        },
        correct="right",
        why={
            "right": "Goed: met het rechterwiel gemeten blijft de odometry dicht bij de echte plek, en hetzelfde rondje eindigt 7 cm van de start in plaats van 47 cm. Een regelaar brengt de robot nooit dichter bij het doel dan de meting klopt: de regelaar verkleint het verschil tussen de schatting en het doel, en volgens de odometry is dit verschil weg.",
            "gain": "Met een draaiversterking van 10 eindigt het rondje nog 43 cm van de start: de robot draait sneller naar de plek van het doel volgens de odometry. Komt de fout van het sturen, of van de meting?",
            "close": "Met `CLOSE` op 1 cm eindigt het rondje nog 40 cm van de start: de odometry komt dichter bij elk doel, en de odometry zelf ligt 39 cm van de echte plek. Wat brengt de odometry dichter bij de echte plek?",
            "slow": "Op halve snelheid eindigt het rondje nog 46 cm van de start: het rechterwiel is op elke meter even klein, en de regelaar ziet alleen de odometry. Welke fout ziet de regelaar nooit?",
        },
    )
    choice_better
    return (choice_better,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl) duwde een regelaar een karretje naar het doel, in verhouding tot de fout. Hier doet je robot dit twee keer: draaien in verhouding tot de koersfout en rijden in verhouding tot de afstand, met de pose van de eigen odometry uit [Project: je robot houdt de eigen plek bij](/course/open/rob-project-odometry?lang=nl) als meting. Je robot in `work/projects/robot/` stuurt nu zelf naar een lijst doelen, en je zag waar dit tekortschiet: een regelaar brengt de robot nooit dichter bij het doel dan de meting klopt. Het domein *Robotica en embodied AI* gaat verder met hoe een robot de weg vindt langs obstakels: de volgende les, *Een pad door de kamer: plannen op een raster*, plant een pad van vrije vakjes door een kamer, en een regelaar zoals de jouwe kan dit pad dan van punt naar punt volgen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_better, result_go_to, result_steer, result_tour):
    L.wrap_up(result_steer, result_go_to, result_tour, choice_better)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
