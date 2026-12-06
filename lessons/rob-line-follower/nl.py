# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-line-follower. Route: course/route/lessen/robotica.yaml. Checks, de baan, de figuren en de slider: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("rob-line-follower", "nl")
    C = L.checks   # de baan, de gesimuleerde robot, de sensoren, regel en motoren van de course, de figuren en de slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl) en [Leren van rewards](/course/open/rl-what-is-rl?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_frame():
    quick_frame = L.choice(
        "quick-frame",
        question="Een robot staat op (1, 0) in een kamer en kijkt naar boven: 90 graden tegen de klok in vanaf de x-as. Een stoelpoot staat 1 m recht voor de robot. Waar staat de stoelpoot in de kamer?",
        options={
            "right": "(1, 1)",
            "ahead": "(2, 0)",
            "origin": "(0, 1): gedraaid, en nog steeds gemeten vanaf de oorsprong",
        },
        correct="right",
        why={
            "right": "In het eigen assenstelsel van de robot staat de stoelpoot op (1, 0). Na een draaiing over 90 graden is dat (0, 1). Verschoven naar de plek van de robot, (1, 0), wordt het (1, 1).",
            "ahead": "(2, 0) ligt 1 m verder langs de x-as van de kamer. De robot kijkt naar boven: welke kant is voor de robot recht vooruit? Zie [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl).",
            "origin": "(0, 1) is het punt na de draaiing over 90 graden, nog steeds gemeten vanaf de oorsprong van de kamer: wat komt er na de draaiing? Zie [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl).",
        },
    )
    quick_frame
    return (quick_frame,)


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="Wat geeft het environment bij reinforcement learning terug na elke action van de agent?",
        options={
            "right": "Een reward en de nieuwe situatie",
            "policy": "Een nieuwe policy",
            "end": "Niets tot het allerlaatst, als het zegt of de agent gewonnen heeft",
        },
        correct="right",
        why={
            "right": "Het environment voert de action uit en verandert. Daarna geeft het environment de nieuwe situatie en een reward terug, en kiest de agent opnieuw.",
            "policy": "De policy is de manier waarop de agent kiest, en de agent leert de policy zelf: wat komt er na elke stap terug van het environment? Zie [Leren van rewards](/course/open/rl-what-is-rl?lang=nl).",
            "end": "Soms komt de enige reward pas aan het eind, en toch ziet de agent na elke stap de nieuwe situatie: wat geeft het environment elke keer terug? Zie [Leren van rewards](/course/open/rl-what-is-rl?lang=nl).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een robotstofzuiger, een zelfrijdende grasmaaier, een robotarm voor het lassen van autodeuren en een auto zonder bestuurder doorlopen allemaal dezelfde cyclus, vele keren per seconde. Meet de wereld met sensoren, beslis wat er moet gebeuren, en laat de motoren even draaien. Meet daarna opnieuw, want de wereld is veranderd, deels door wat de robot zelf deed. Deze cyclus maakt van een machine een robot. Het is de cyclus van agent en environment uit [Leren van rewards](/course/open/rl-what-is-rl?lang=nl), met een lichaam. In deze les bouw je de hele cyclus voor een eenvoudige robot: twee wielen, twee lichtsensoren en een donkere lijn op de vloer. De robot heeft de draaiing en de verschuiving uit [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl) nodig om te weten waar de sensoren op de vloer zitten.

    **Een voorbeeld uit het dagelijks leven.** Fiets je langs een witte streep op de weg, dan plan je niet de hele rit: je kijkt, stuurt een beetje bij naar de streep, en kijkt opnieuw.
    """)
    return


@app.cell(hide_code=True)
def predict_which_k():
    guess_which_k = L.guess(
        "which-k",
        question="Een robot volgt een donkere lijn met twee lichtsensoren en stuurt met `turn = k * (left - right)`: hoe donkerder de vloer onder de ene sensor is dan onder de andere, hoe harder de robot naar de donkere kant draait, en k zegt hoe hard. Bij welke waarden van k blijft de robot een hele ronde op de lijn: 1, 4 of 32?",
        options={
            "right": "1 en 4",
            "all": "Alle drie: hoe harder de robot draait, hoe beter de robot de lijn volgt",
            "big": "Alleen 32",
        },
        reveal="**1 en 4.** Met k = 32 is elke draai zo sterk dat de sensoren voorbij de lijn schieten, en de draai terug brengt de sensoren nog verder: binnen een seconde is de robot de lijn kwijt. Met k = 0,5 draait de robot te weinig, en raakt de lijn na 4,6 s kwijt in een scherpe bocht. Van 1 tot 8 volgt de robot de hele ronde.",
    )
    guess_which_k
    return (guess_which_k,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een **robot** is een machine met een lichaam, gebouwd om waar te nemen, te beslissen en te handelen: de machine meet de wereld, kiest wat er moet gebeuren, en beweegt zichzelf of andere dingen. AI met zo'n lichaam, echt of gesimuleerd, waarmee de AI leert en handelt, heet **embodied AI**. Een **sensor** meet iets aan de robot of de wereld, zoals licht, een afstand of de hoek van een wiel, als een getal dat een computer kan lezen. Een **actuator** laat de robot bewegen, zoals een elektromotor. Daartussen zit het programma dat beslist.

        De klassieke manier om dat programma in te delen is de cyclus van **sense-plan-act**: meet met de sensoren, beslis wat er moet gebeuren, voer het uit met de actuatoren, en begin opnieuw. Het plan is hier één enkele regel; deze les noemt de middelste stap dan ook denken: waarnemen, denken, doen.

        **De robot van deze les** rijdt op twee wielen, elk met een eigen motor, met 0,3 m per seconde. De robot kijkt omlaag met twee lichtsensoren, 8 cm voor het midden en 2,5 cm links en rechts daarvan. Elke sensor meet hoe donker de vloer eronder is: 1 midden op de lijn, 0 op de lichte vloer ernaast, en iets ertussenin aan de rand van de lijn. De lijn is ongeveer 3 cm breed.

        **Waarnemen.** De sensoren zitten op vaste punten in het eigen assenstelsel van de robot: x recht vooruit, y naar links. Om de vloer te lezen moeten deze punten in de kamer staan: draai de punten over de hoek θ van de voorkant van de robot, en verschuif de punten daarna naar de plek van de robot, (x, y). **Denken.** De regel `turn = k * (left - right)` geeft hoe snel de robot draait, in radialen per seconde, positief naar links. Donkerder links betekent dat de lijn links ligt, en de robot draait naar links; gelijke metingen betekenen dat de robot op de lijn zit, en dan rijdt de robot rechtdoor. **Doen.** De motoren laten de robot één tijdstap van 0,05 s rijden: 1,5 cm rechtdoor, en een draai van `turn` maal 0,05 s. Daarna begint de cyclus opnieuw, 20 keer per seconde.
        """),
        mo.Html(C.robot_html(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **robot** | een machine met een lichaam: de machine meet de wereld, kiest wat er moet gebeuren, en beweegt zichzelf of andere dingen | |
        | **embodied AI** | AI met een lichaam, echt of gesimuleerd, waarmee de AI leert en handelt in een fysieke wereld | |
        | **sensor** | een apparaat dat iets meet aan de robot of de wereld, zoals licht of een afstand, als een getal dat een computer kan lezen | `left`, `right` |
        | **actuator** | het onderdeel dat een robot laat bewegen, zoals een elektromotor, aangestuurd door het programma | `move` |
        | **sense-plan-act** | de cyclus van een robot: meet met de sensoren, beslis wat er moet gebeuren, voer het uit met de actuatoren, en begin opnieuw | |
        | k | hoe sterk de regel draait: `turn` is k maal het verschil van de twee metingen | `k` |
        """),
        draw.flow(
            [("Robot", ["denkt: de regel maakt", "van twee metingen een draai"]),
             ("Vloer", ["de robot staat nu", "ergens anders"])],
            forward=["doen:\nde motoren"],
            back=["waarnemen: hoe\ndonker de vloer is"],
            title="Eén stap van de cyclus, 20 keer per seconde"),
        L.watch_out("De robot ziet de lijn nooit, alleen twee getallen. De regel neemt gewoon aan dat donkerder links betekent dat de lijn links ligt: met de twee sensoren omgewisseld stuurt dezelfde regel van de lijn weg."),
        mo.md(r"""
        Het plaatje toont de baan van bovenaf, een gesloten donkere lijn van ongeveer 3,7 m breed, en de weg van de robot vanaf de start bovenaan, met de voorkant naar links, met de k van de slider. De robot rijdt 30 s, een hele ronde, of tot 3 s nadat de robot de lijn kwijt is: meer dan 15 cm van het midden van de lijn. Beweeg de slider.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_gain_cell():
    explore_gain = L.explore("gain", "k", lambda k: C.track_frame(k, L.lang), start=4, values=list(C.KS), role="",
                             task="Zoek de kleinste k waarmee de robot de hele ronde volgt, en de grootste. Wat gaat er mis onder en boven deze waarden?")
    explore_gain
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Van 1 tot 8 volgt de robot de hele ronde. Daaronder draait de robot te weinig voor de scherpe bochten. Bij 16 blijft de robot op de lijn, en slingert de robot de hele weg heen en weer. Vanaf 24 schiet elke draai verder door dan de vorige, en binnen ongeveer een seconde is de robot weg. Zelfs een regel zo eenvoudig als deze heeft een gebied van k dat werkt, en de bochten van de baan bepalen hoe breed dat gebied is.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Eén stap van de cyclus van een robot:

    1. Waarnemen: zet de punten van de sensoren van het eigen assenstelsel van de robot over naar de kamer, met een draaiing over θ en een verschuiving naar (x, y), en meet daar de vloer.
    2. Denken: maak met de regel van de metingen een opdracht, hier `turn = k * (left - right)`.
    3. Doen: rijd één tijdstap `dt` met snelheid `v`: x groeit met v · cos θ · dt en y met v · sin θ · dt, en θ groeit met `turn` maal dt.
    4. Begin opnieuw bij stap 1, met de nieuwe x, y en θ.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een rechte lijn langs de x-as, en de robot 2 cm links ervan, recht langs de lijn. `_darkness` geeft hoe donker de vloer op elk punt is, uit de afstand tot de lijn langs y: `1 / (1 + (y / 0.016) ** 4)` is 1 midden op de lijn, 0,5 op 1,6 cm ervan, en nog maar ongeveer 0,14 op 2,5 cm. De cel doorloopt de cyclus 12 stappen lang, 0,6 s, met de drie stappen van het recept in het commentaar. Elke `print` toont de stap, hoe ver de robot van de lijn is in cm, de twee metingen en `turn`. Voer de cel uit.
    """)
    return


@app.cell
def example_loop():
    import numpy as np

    # de vloer: een rechte donkere lijn langs de x-as, ongeveer 3 cm breed
    def _darkness(points):
        return 1 / (1 + (points[:, 1] / 0.016) ** 4)

    # de twee sensoren in het assenstelsel van de robot: 8 cm vooruit, 2,5 cm opzij
    _ahead = np.array([[0.08, 0.025], [0.08, -0.025]])
    _x, _y, _theta = 0.0, 0.02, 0.0   # 2 cm links van de lijn, recht langs de lijn
    _k, _v, _dt = 4.0, 0.3, 0.05

    for _step in range(12):
        # 1. waarnemen: waar de sensoren in de kamer zijn, en hoe donker de vloer daar is
        _c, _s = np.cos(_theta), np.sin(_theta)
        _rot = np.array([[_c, -_s], [_s, _c]])
        _left, _right = _darkness(_ahead @ _rot.T + np.array([_x, _y]))
        # 2. denken: draai naar de donkere kant
        _turn = _k * (_left - _right)
        print(_step, round(_y * 100, 1),
              round(_left, 2), round(_right, 2), round(_turn, 2))
        # 3. doen: een klein stukje rechtdoor, en een draai
        _x = _x + _v * np.cos(_theta) * _dt
        _y = _y + _v * np.sin(_theta) * _dt
        _theta = _theta + _turn * _dt
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Aan het begin staat de rechter sensor bijna op de lijn en meet 0,99, en de linker meet 0,02: `turn` is −3,9, naar rechts, naar de lijn toe. Na de eerste stap is de robot naar de lijn gedraaid, en vanaf stap 2 stuurt de robot terug naar links, elke stap iets minder. Na 12 stappen is de robot 1 mm van de lijn, en de twee metingen zijn bijna gelijk, 0,16 en 0,13. Midden op de lijn meten beide sensoren 0,14, en is `turn` 0.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_sensors():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Waar de sensoren zitten

        `sensors(x, y, theta)` moet de twee sensoren in de kamer geven, voor een robot op (`x`, `y`) met de voorkant in de richting `theta`: één rij per sensor, de linker eerst. `ahead` bevat de sensoren in het eigen assenstelsel van de robot. Vervang de `...`: draai beide rijen van `ahead` over `theta` met de `rotation` van de course, en verschuif de rijen daarna naar (`x`, `y`) met `np.array([x, y])`. De `turn_and_move` uit [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl) is er ook. De check roept `sensors(1.0, 0.5, np.pi / 2)` aan, een robot op (1; 0,5) met de voorkant naar boven, en probeert vijf andere plekken en hoeken. Het plaatje laat een ronde zien met je sensoren.
        """),
        L.task("Geef de twee punten van `ahead` terug, gedraaid over `theta` en verschoven naar (`x`, `y`)."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sensors():
    box_sensors = L.code_box("sensors", lines=8)
    box_sensors
    return (box_sensors,)


@app.cell(hide_code=True)
def check_sensors(box_sensors):
    result_sensors = L.check("sensors", box_sensors.value)
    result_sensors
    return (result_sensors,)


@app.cell(hide_code=True)
def hints_sensors():
    L.hints(
        "sensors",
        [
            "*Het idee* zegt het al: eerst draaien over θ, dan verschuiven naar (x, y). Met de punten als rijen: welk matrixproduct draait alle punten in één keer?",
            "`ahead @ rotation(theta).T` draait beide rijen, en broadcasting telt daarna `np.array([x, y])` bij elke rij op.",
            "`return ahead @ rotation(theta).___ + np.array([x, y])`",
        ],
        why="`ahead @ rotation(theta).T` draait elke rij over `theta`, zoals `rotation(theta) @ p` één punt draait, en `+ np.array([x, y])` verschuift daarna beide naar de plek van de robot. `turn_and_move(ahead, theta, np.array([x, y]))` geeft hetzelfde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De regel

        `steer(left, right, k)` krijgt de twee metingen, `left` en `right`, en het getal `k`, en moet de draai geven: `k` maal het verschil, links min rechts. Positief is een draai naar links, en een donkerdere vloer links moet een positieve draai geven. Vervang de `...`. De check roept `steer(0.8, 0.2, 4.0)` aan en probeert vijf andere metingen, waaronder twee gelijke. Het plaatje laat een ronde zien met je regel.
        """),
        L.task("Laat `steer` de waarde `k * (left - right)` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=4)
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
            "Welke kant moet de robot op draaien als de linker sensor 0,8 meet en de rechter 0,2: links of rechts? En is dat een positieve of een negatieve draai?",
            "Het verschil `left - right` is positief als de linkerkant donkerder is; `k` maakt het groter of kleiner.",
            "`return k * (___ - right)`",
        ],
        why="`k * (left - right)` is positief als de vloer links donkerder is, en dan draait de robot naar links, naar de lijn toe; als beide sensoren hetzelfde meten, is de draai 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_move():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Eén stap van de motoren

        `move(x, y, theta, turn)` moet geven waar de robot na één tijdstap is: `new_x`, `new_y` en `new_theta`. De robot rijdt met `V`, 0,3 m per seconde, recht vooruit in de richting `theta`, gedurende `DT`, 0,05 s, en draait met `turn` radialen per seconde. Vervang de drie `...`: recht vooruit langs `theta` is `np.cos(theta)` langs x en `np.sin(theta)` langs y. De check roept `move(0.0, 0.5, np.pi, 2.0)` aan, de start van de ronde, en probeert vijf andere gevallen. Het plaatje laat een ronde zien met je motoren.
        """),
        L.task("Rijd `V * DT` in de richting `theta`, en verander `theta` met `turn * DT`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_move():
    box_move = L.code_box("move", lines=8)
    box_move
    return (box_move,)


@app.cell(hide_code=True)
def check_move(box_move):
    result_move = L.check("move", box_move.value)
    result_move
    return (result_move,)


@app.cell(hide_code=True)
def hints_move():
    L.hints(
        "move",
        [
            "Hoe ver rijdt de robot in 0,05 s met 0,3 m per seconde? En hoeveel daarvan gaat langs x, voor een robot met de voorkant in de richting `theta`?",
            "Langs x schuift de robot `V * np.cos(theta) * DT` op, langs y `V * np.sin(theta) * DT`, en de hoek verandert met `turn * DT`.",
            "`new_x = x + V * np.cos(theta) * DT`, `new_y = y + V * np.___(theta) * DT` en `new_theta = theta + ___ * DT`",
        ],
        why="Het punt (cos θ, sin θ) is de richting van de voorkant van de robot, en `V * DT` langs deze richting brengt de robot 1,5 cm vooruit; `theta + turn * DT` draait de robot daarna voor de volgende stap.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bigger():
    mo.md(r"""
    ### Oefening 4. Een sterkere regel
    """)
    return


@app.cell(hide_code=True)
def choice_bigger_cell():
    choice_bigger = L.choice(
        "bigger",
        question="De robot volgt met k = 4 de hele ronde. Wat gebeurt er als je k tien keer zo groot maakt, 40?",
        options={
            "right": "De robot slingert over de lijn, elke stap harder, en raakt de lijn kwijt",
            "better": "De robot volgt de lijn beter, want de robot reageert sneller op elk klein verschil",
            "same": "Niets: de robot draait hoe dan ook naar de lijn",
        },
        correct="right",
        why={
            "right": "Met k = 40 geeft een klein verschil al een grote draai, en de sensoren schieten voorbij de lijn; de draai terug is nog groter. In de simulatie van de course raakt de robot de lijn na 0,6 s kwijt.",
            "better": "Sneller reageren helpt alleen zolang de draai klein genoeg blijft: wat doet een draai van 40 keer het verschil in één stap van 0,05 s?",
            "same": "De draai wijst nog steeds naar de lijn, en is tien keer zo groot: wat doet zo'n grote draai in één stap van 0,05 s?",
        },
    )
    choice_bigger
    return (choice_bigger,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robot vond de sensoren op de vloer met de draaiing en de verschuiving uit [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl): punten in het eigen assenstelsel, gedraaid over θ en verschoven naar (x, y). De cyclus van de robot is de cyclus van agent en environment uit [Leren van rewards](/course/open/rl-what-is-rl?lang=nl): de policy is hier een regel van jezelf, en er wordt nog niets geleerd. Het domein *Robotica en embodied AI* gaat veel verder: sensoren met ruis, slippende wielen, bijhouden waar een robot is, regels om naar elk doel te sturen, kaarten en plannen, en leren van voorbeelden en van rewards. Met *Toon verdieping* aan komt nu *Spam of niet: naive Bayes*, waarin getelde woorden berichten in spam en ok indelen. In de volgende les, *Wat een paper, een preprint en peer review zijn*, ga je zelf onderzoek lezen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_bigger, result_move, result_sensors, result_steer):
    L.wrap_up(result_sensors, result_steer, result_move, choice_bigger)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
