# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-robot-description. Route: course/route/lessen/robotica.yaml. Checks, the robots as URDF texts, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robot-description", "nl")
    C = L.checks   # the robots as URDF texts, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Pratende programma's: hoe ROS 2 de software van een robot ordent](/course/open/rob-ros?lang=nl) en [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tree():
    quick_tree = L.choice(
        "quick-tree",
        question="In de transform tree van een robot hangt `laser` aan `base_link`, en `base_link` aan `odom`. Wat heeft elk assenstelsel, behalve de wortel?",
        options={
            "right": "Precies één ouder, en een matrix naar de ouder",
            "two": "Twee ouders, aan elke kant één, zodat een punt beide kanten op kan",
            "all": "Een matrix naar elk ander assenstelsel in de boom, en geen ouder",
        },
        correct="right",
        why={
            "right": "Elk assenstelsel behalve de wortel hangt aan één ouder, met de matrix van het assenstelsel naar de ouder. In deze les komt dezelfde soort boom uit een bestand: de onderdelen van een robot en de gewrichten ertussen.",
            "two": "Welke kant gaat een punt met twee ouders op, op weg naar de wortel? Zie [Pratende programma's: hoe ROS 2 de software van een robot ordent](/course/open/rob-ros?lang=nl).",
            "all": "Met een matrix naar elk ander assenstelsel houdt elk onderdeel tientallen matrices bij: hoe zet tf2 een punt op de kaart? Zie [Pratende programma's: hoe ROS 2 de software van een robot ordent](/course/open/rob-ros?lang=nl).",
        },
    )
    quick_tree
    return (quick_tree,)


@app.cell(hide_code=True)
def quick_check_dof():
    quick_dof = L.choice(
        "quick-dof",
        question="Een arm heeft vijf gewrichten op een rij: vier draaiende gewrichten en één schuivend gewricht, elk op één manier. Hoeveel vrijheidsgraden heeft de arm?",
        options={
            "right": "5",
            "four": "4, want alleen draaiende gewrichten tellen mee",
            "ten": "10, twee per gewricht: de plek en de draaiing",
        },
        correct="right",
        why={
            "right": "In een keten zonder kringen voegt elk gewricht één beweging toe: één voor een draaiend gewricht, één voor een schuivend gewricht. In deze les tel je de vrijheidsgraden in een bestand.",
            "four": "Een schuivend gewricht beweegt de hand ook: op hoeveel manieren? Zie [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl).",
            "ten": "De plek van een gewricht verandert niet als de arm beweegt: hoeveel getallen bepalen de stand van een gewricht met één draaias? Zie [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl).",
        },
    )
    quick_dof
    return (quick_dof,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Pratende programma's: hoe ROS 2 de software van een robot ordent](/course/open/rob-ros?lang=nl) wist de transform tree waar de laser zit: 0,2 m voor het midden van de robot. Iemand moest dat opschrijven, en nog veel meer: hoe lang de bovenarm is, welke kant elk gewricht op draait, hoe ver het gewricht mag draaien, hoe elk onderdeel eruitziet en hoe zwaar het onderdeel is. De planner heeft het nodig om de arm te bewegen zonder de robot zelf te raken, de simulator om de arm onder de zwaartekracht te laten vallen, en het scherm om de arm te tekenen. In plaats van een eigen kopie per programma lezen alle programma's één bestand: een **robotbeschrijving**. In deze les lees je zo'n bestand met Python. Je vindt de boom van de onderdelen en gewrichten, telt de vrijheidsgraden en rekent uit waar de hand is.

    **Een voorbeeld uit het dagelijks leven.** Een bouwpakketkast komt met een lijst van de onderdelen en een tekening van welk onderdeel op welk onderdeel past: de zijkant op de bodem met vier pennen, de deur aan de zijkant met twee scharnieren. Iedereen kan met deze lijst dezelfde kast bouwen, zonder de kast ooit gezien te hebben.
    """)
    return


@app.cell(hide_code=True)
def predict_loop():
    guess_loop = L.guess(
        "loop",
        question="Een kring van vier stangen met vier scharnieren (zoals in de les over vrijheidsgraden) is gesloten. URDF, het robotbestand van ROS, schrijft elk gewricht als een ouder-onderdeel en een kind-onderdeel, en elk onderdeel heeft hooguit één ouder. Kan een URDF-bestand de kring beschrijven?",
        options={
            "right": "Nee: elk onderdeel heeft één ouder, en een kring past niet",
            "yes": "Ja: het vierde scharnier wijst gewoon terug naar de eerste stang, en de kring is rond",
            "fixed": "Ja, mits alle vier de scharnieren vastzitten, zodat niets beweegt",
        },
        reveal="**Nee: elk onderdeel heeft één ouder, en een kring past niet.** Met één ouder per onderdeel vormen de onderdelen een boom: vanaf elk onderdeel leidt één weg naar de wortel. In een kring heeft de laatste stang een tweede ouder nodig. Software met een kring laat één scharnier buiten de boom en voegt het scharnier toe als extra regel, of gebruikt een formaat met ruimte voor een kring, zoals MJCF hieronder.",
    )
    guess_loop
    return (guess_loop,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een robotbeschrijving zegt waar een robot uit bestaat, met twee soorten dingen. Een **schakel** (in URDF: `link`) is een star onderdeel, zoals de basis, de bovenarm of een wiel. Een **gewricht** (`joint`) verbindt twee schakels, een ouder en een kind, en zegt hoe het kind ten opzichte van de ouder mag bewegen. Elk gewricht heeft:

        - een type: `revolute` draait om een as binnen grenzen, `continuous` draait zonder grenzen (zoals een wiel), `prismatic` schuift langs een as, en `fixed` beweegt helemaal niet
        - een ouderschakel en een kindschakel
        - een oorsprong: de plek van het gewricht, in het assenstelsel van de ouderschakel
        - een as: waar het kind om draait, of waarlangs het kind schuift
        - grenzen: hoe ver het gewricht mag bewegen, en met hoeveel kracht en snelheid

        Een schakel kan ook vastleggen hoe de schakel eruitziet, welke vorm een planner controleert op botsingen, en hoe zwaar de schakel is. Deze les laat dat weg.

        **URDF** (Unified Robot Description Format) is de robotbeschrijving van ROS: een bestand in XML. Hier de arm uit [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl) als URDF-bestand, met een bovenarm van 0,5 m, een onderarm van 0,4 m en een hand aan een vaste pols. De arm ligt plat op een tafel, en beide gewrichten draaien om de z-as, `0 0 1`; de grenzen staan in radialen.

        ```xml
        <robot name="arm">
          <link name="base"/>
          <link name="upper_arm"/>
          <link name="forearm"/>
          <link name="hand"/>
          <joint name="shoulder" type="revolute">
            <parent link="base"/>
            <child link="upper_arm"/>
            <origin xyz="0 0 0"/>
            <axis xyz="0 0 1"/>
            <limit lower="-1.57" upper="1.57" effort="10" velocity="2"/>
          </joint>
          <joint name="elbow" type="revolute">
            <parent link="upper_arm"/>
            <child link="forearm"/>
            <origin xyz="0.5 0 0"/>
            <axis xyz="0 0 1"/>
            <limit lower="-2.5" upper="2.5" effort="10" velocity="2"/>
          </joint>
          <joint name="wrist" type="fixed">
            <parent link="forearm"/>
            <child link="hand"/>
            <origin xyz="0.4 0 0"/>
          </joint>
        </robot>
        ```

        XML schrijft een boom van **elementen**. Een element begint met een tag, zoals `<joint>`, en eindigt met `</joint>`, of sluit zichzelf af, zoals `<link name="base"/>`. In de tag heeft een element **attributen**: `name="elbow"` en `type="revolute"` zijn twee attributen van een gewricht. Tussen begin en eind staan de kind-elementen, zoals `<parent>` en `<origin>`.

        Python leest XML met de module `xml.etree.ElementTree`, geïmporteerd als `ET`. `ET.fromstring(text)` leest een tekst en geeft het buitenste element, hier `<robot>`. `robot.findall("joint")` geeft de kind-elementen met de naam `joint`, in de volgorde van het bestand; `joint.find("parent")` geeft het eerste kind-element met de naam `parent`; en `joint.get("type")` geeft de waarde van een attribuut, altijd als tekst: `"revolute"`, of `"0.5 0 0"` voor de oorsprong van de elleboog.

        **De kinematische boom.** Elk gewricht heeft één ouder en één kind, en elke schakel op één na is het kind van precies één gewricht. De schakels vormen dan een boom, de **kinematische boom**: de wortel is de enige schakel zonder ouder, hier `base`, en vanaf elke schakel leidt één weg terug naar de wortel. ROS maakt van deze boom de transform tree: het programma `robot_state_publisher` leest het URDF-bestand en de hoeken van de gewrichten, en publiceert het assenstelsel van elke schakel. Hieronder de boom van een mobiele robot met een arm (uit de oefeningen): tien schakels en negen gewrichten.
        """),
        mo.Html(C.tree_html(L.lang)),
        mo.md(r"""
        **Vrijheidsgraden uit het bestand.** Elk bewegend gewricht voegt één vrijheidsgraad toe: een gewricht van type `revolute`, `continuous` of `prismatic` staat elk één beweging toe, een `fixed` gewricht geen enkele. De arm heeft drie gewrichten, en de pols zit vast: 2 vrijheidsgraden, net als in de les over vrijheidsgraden. De mobiele robot heeft twee wielen, twee gewrichten in de arm en twee vingers: 6.

        **Waar is de hand?** Elk gewricht geeft een assenstelsel: op de oorsprong van het gewricht in het assenstelsel van de ouderschakel, gedraaid over de hoek van het gewricht. Vermenigvuldig langs een keten de matrices van de assenstelsels uit [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl), vanaf de wortel naar buiten: `T = F(shoulder) · F(elbow) · F(wrist)`, met de namen van de gewrichten uit het bestand. De hand zit in de oorsprong van het laatste assenstelsel, T · (0; 0; 1). Met de schouder op 30° en de elleboog op 60° is dat (0,43; 0,65), hetzelfde punt als met sinus en cosinus.
        """),
        mo.Html(C.arm_html(L.lang)),
        mo.md(r"""
        **MJCF** is het formaat van MuJoCo, een simulator voor de bewegingen van robots. Ook MJCF is XML, maar MJCF schrijft de boom anders op: een kind-body zit in de ouder-body, en een gewricht in een body zegt hoe deze body ten opzichte van de ouder beweegt. Dezelfde arm in MJCF:

        ```xml
        <mujoco model="arm">
          <worldbody>
            <body name="upper_arm">
              <joint name="shoulder" type="hinge" axis="0 0 1" range="-90 90"/>
              <geom type="capsule" fromto="0 0 0 0.5 0 0" size="0.02"/>
              <body name="forearm" pos="0.5 0 0">
                <joint name="elbow" type="hinge" axis="0 0 1" range="-143 143"/>
                <geom type="capsule" fromto="0 0 0 0.4 0 0" size="0.02"/>
                <body name="hand" pos="0.4 0 0"/>
              </body>
            </body>
          </worldbody>
        </mujoco>
        ```

        De bovenste body heet `worldbody`: dat is de wereld zelf. Een `geom` geeft een body een vorm, hier een staaf met een straal van 2 cm. Een body zonder gewricht (zoals `hand`) zit vast aan de ouder: een vast gewricht is in MJCF gewoon geen gewricht. MJCF schrijft hoeken in graden, tenzij het bestand iets anders zegt: de grenzen zijn hier −90 tot 90 en −143 tot 143. De gewrichten heten `hinge` (draait), `slide` (schuift), `ball` (draait alle kanten op, 3 vrijheidsgraden) en `free` (een vrij bewegende body, 6). MuJoCo leest ook URDF-bestanden, en één MJCF-bestand kan een hele scène bevatten: de vloer, een tafel, lampen, motoren en sensoren.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **robotbeschrijving** | een bestand dat zegt waar een robot uit bestaat: de schakels en de gewrichten ertussen, vaak met vormen en massa's | `ARM` |
        | **schakel** (`link`) | een star onderdeel van een robot, zoals de basis, een bovenarm of een wiel | `<link name="base"/>` |
        | **gewricht** (`joint`) | verbindt een ouderschakel en een kindschakel, en zegt hoe het kind mag bewegen: type, oorsprong, as en grenzen | `<joint type="revolute">` |
        | **URDF** | het Unified Robot Description Format van ROS: een robotbeschrijving in XML, waarin elke schakel aan één ouder hangt | — |
        | **MJCF** | het XML-formaat van de simulator MuJoCo, waarin een kind-body in de ouder-body zit | `<body>` |
        | **kinematische boom** | de schakels en gewrichten van een robot als boom: één wortel, en één ouder voor elke andere schakel | `parents(ARM)` |
        | **element, attribuut** | een element van XML loopt van de begintag tot de eindtag en kan andere elementen bevatten; een attribuut is een naam met een waarde in de tag | `joint.get("type")` |
        """),
        L.watch_out("Een schakel (`link`) van een robot is een star onderdeel en geen link op een webpagina; een gewricht is de verbinding tussen twee schakels, geen onderdeel op zichzelf. En `get` geeft een tekst: `\"0.5 0 0\"` is één tekst en nog geen drie getallen, tot `numbers` er drie getallen van maakt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een robot uit een URDF-bestand te lezen:

    1. Lees de tekst met `ET.fromstring`: dat geeft het element `<robot>`.
    2. Ga langs de gewrichten met `findall("joint")`. Lees een attribuut met `get`, en een kind-element (zoals `<parent>` of `<origin>`) met `find`.
    3. Tel de vrijheidsgraden: één voor elk gewricht met een ander type dan `fixed`.
    4. Bouw de kinematische boom: bij elk gewricht hangt de kindschakel aan de ouderschakel.
    5. Vermenigvuldig langs een keten het assenstelsel van elk gewricht, op de oorsprong en gedraaid over de hoek, vanaf de wortel naar buiten. De hand zit in de oorsprong van het laatste assenstelsel.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een deur in een muur, met één gewricht: het scharnier, dat de deur tot 1,6 rad open mag zetten. `ET.fromstring` leest de tekst, en de loop print van elk gewricht de naam en het type, de ouder en het kind, en de bovengrens. Voer de cel uit.
    """)
    return


@app.cell
def example_door():
    import xml.etree.ElementTree as ET

    _text = """<robot name="door">
      <link name="wall"/>
      <link name="door"/>
      <joint name="hinge" type="revolute">
        <parent link="wall"/>
        <child link="door"/>
        <limit lower="0" upper="1.6" effort="5" velocity="1"/>
      </joint>
    </robot>"""
    _robot = ET.fromstring(_text)
    print(_robot.get("name"))
    for _joint in _robot.findall("joint"):
        _parent = _joint.find("parent").get("link")
        _child = _joint.find("child").get("link")
        print(_joint.get("name"), _joint.get("type"))
        print(_parent, "->", _child)
        print(_joint.find("limit").get("upper"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De robot heet `door`, en het enige gewricht heet `hinge` en draait: `revolute`. Het gewricht verbindt `wall` (de ouder) met `door` (het kind): de deur hangt aan de muur. `get` geeft elke waarde als tekst, ook `"1.6"`: om ermee te rekenen, maak je er een getal van met `float`.

    Hieronder de arm uit het bestand met de schouder op 30°. De schuif zet de elleboog, van −140° tot 140° in stappen van 10°; de gestreepte boog laat zien hoe ver het bestand de elleboog laat draaien.
    """)
    return


@app.cell(hide_code=True)
def explore_elbow_cell():
    explore_elbow = L.explore("elbow", "Elleboog (°)", lambda _v: C.elbow_frame(_v, L.lang),
                              start=60, values=list(C.ELBOWS), role="",
                              task="Zoek de hoek van de elleboog waarbij de hand tot de x-as zakt, op y = 0.")
    explore_elbow
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Op −70° zakt de hand tot (0,74; −0,01), net voorbij de x-as. Het bestand stopt de elleboog bij 2,5 rad (143°) naar elke kant: iets verder, en de onderarm zou op de bovenarm vouwen. Een planner leest deze grens uit het bestand en vraagt de elleboog nooit om meer.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_dof():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tel de vrijheidsgraden

        `dof(urdf)` krijgt de tekst van een URDF-bestand, `urdf`, en moet de vrijheidsgraden geven: het aantal bewegende gewrichten. `ET.fromstring` leest de tekst in `robot`, de loop gaat langs elementen als `joint`, en `count` telt. Vervang de twee keer `...`: de naam van de elementen voor `robot.findall`, en de test of het type van `joint` verschilt van `"fixed"`, met `!=`. De check roept `dof(ARM)` aan, voor de arm van de les, en probeert zes andere robots, waaronder de mobiele robot `ROVER` en een doos zonder gewrichten. Het plaatje telt met je functie zes robots.
        """),
        L.task("Vul de twee keer `...` in, zodat `dof` elk bewegend gewricht telt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dof():
    box_dof = L.code_box("dof", lines=11)
    box_dof
    return (box_dof,)


@app.cell(hide_code=True)
def check_dof(box_dof):
    result_dof = L.check("dof", box_dof.value)
    result_dof
    return (result_dof,)


@app.cell(hide_code=True)
def hints_dof():
    L.hints(
        "dof",
        [
            "Stap 3 van het recept. Welke elementen hebben een type, en welk type beweegt niet?",
            "`robot.findall(\"joint\")` geeft de gewrichten. `joint.get(\"type\")` geeft het type als tekst, zoals `\"revolute\"` of `\"fixed\"`.",
            "`if joint.get(\"type\") ___ \"fixed\":`",
        ],
        why="`findall(\"joint\")` gaat langs de gewrichten, en `joint.get(\"type\") != \"fixed\"` telt elk bewegend gewricht. In de arm bewegen de schouder en de elleboog, en de pols zit vast: 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_parents():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De kinematische boom

        `parents(urdf)` moet de kinematische boom van een URDF-bestand geven als dict: voor elke schakel met een ouder de naam van deze ouder. `ET.fromstring` leest de tekst in `robot`, en de loop gaat langs de gewrichten als `joint`; `parent` leest het attribuut `link` van het element `<parent>`. Vervang de twee keer `...`: de naam van de kindschakel `child`, op dezelfde manier gelezen uit het element `<child>`, en de waarde voor `out[child]`. De wortel hangt nergens aan en krijgt geen plek in `out`. De check roept `parents(ARM)` aan, voor de arm van de les, en probeert zes andere robots. Het plaatje tekent de boom van `ROVER` met de ouder volgens je functie bij elke schakel.
        """),
        L.task("Vul de twee keer `...` in, zodat `parents` bij elke schakel de ouder geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_parents():
    box_parents = L.code_box("parents", lines=12)
    box_parents
    return (box_parents,)


@app.cell(hide_code=True)
def check_parents(box_parents):
    result_parents = L.check("parents", box_parents.value)
    result_parents
    return (result_parents,)


@app.cell(hide_code=True)
def hints_parents():
    L.hints(
        "parents",
        [
            "Stap 4 van het recept. Welk element van een gewricht noemt de kindschakel, en aan welke schakel hangt het kind?",
            "`joint.find(\"child\").get(\"link\")` geeft de naam van de kindschakel. Het kind hangt aan `parent`.",
            "`out[child] = ___`",
        ],
        why="`child = joint.find(\"child\").get(\"link\")` en `out[child] = parent`: elk gewricht voegt één schakel aan de boom toe. In de arm hangt `upper_arm` aan `base`, `forearm` aan `upper_arm` en `hand` aan `forearm`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hand():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Waar is de hand?

        `hand(urdf, angles)` krijgt het URDF-bestand van een arm met gewrichten in één keten, en `angles`, een dict met de hoek van elk draaiend gewricht, in radialen. De functie moet geven waar het eind van de arm ligt, (x; y), in het assenstelsel van de wortel. `ET.fromstring` leest het bestand in `robot`. `T` begint als het assenstelsel van de wortel, `frame_matrix(0.0, 0.0, 0.0)`: `frame_matrix(x, y, theta)` geeft de matrix van een assenstelsel op (x; y), gedraaid over theta, net als in de les over coördinaten. Bij elk `joint` maakt `numbers` van de tekst van de oorsprong de getallen `x, y, _`, en `angles.get(...)` geeft de hoek `theta`: dit werkt als `get` bij een element, en geeft `0.0` voor een gewricht zonder hoek, zoals de vaste pols. Vervang de `...`: `T` keer het assenstelsel van dit gewricht. De `return` neemt met `np.array` de oorsprong van het laatste assenstelsel en houdt x en y. De check roept `hand(ARM, {"shoulder": np.pi / 6, "elbow": np.pi / 3})` aan, voor de arm op 30° en 60°, en probeert zeven andere hoeken en armen. Het plaatje zet met je functie de hand op negen hoeken van de elleboog.
        """),
        L.task("Vul de `...` in, zodat `hand` de assenstelsels van de gewrichten vermenigvuldigt vanaf de wortel naar buiten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hand():
    box_hand = L.code_box("hand", lines=13)
    box_hand
    return (box_hand,)


@app.cell(hide_code=True)
def check_hand(box_hand):
    result_hand = L.check("hand", box_hand.value)
    result_hand
    return (result_hand,)


@app.cell(hide_code=True)
def hints_hand():
    L.hints(
        "hand",
        [
            "Stap 5 van het recept. Aan welke kant van `T` komt het assenstelsel van het volgende gewricht?",
            "Het assenstelsel van een gewricht is `frame_matrix(x, y, theta)`. Het gewricht zit in het assenstelsel van de vorige schakel, en komt rechts van `T`.",
            "`T = T @ ___`",
        ],
        why="`T = T @ frame_matrix(x, y, theta)` voegt één gewricht aan de keten toe, vanaf de wortel naar buiten. In de arm draait de schouder 30°, de elleboog zit 0,5 m verder langs de bovenarm en draait nog 60°, en de pols voegt 0,4 m toe: de hand op (0,43; 0,65).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wheel():
    mo.md(r"""
    ### Oefening 4. Welk gewricht voor een wiel?
    """)
    return


@app.cell(hide_code=True)
def choice_wheel_cell():
    choice_wheel = L.choice(
        "wheel",
        question="Een wiel van een mobiele robot mag eindeloos doordraaien, zo ver als de robot rijdt. Welk type gewricht past bij het wiel in een URDF-bestand?",
        options={
            "right": "`continuous`: het wiel draait, zonder grenzen",
            "revolute": "`revolute`, met de grenzen −3,14 en 3,14: een halve slag naar elke kant",
            "prismatic": "`prismatic`, want het wiel beweegt de robot vooruit langs een lijn",
        },
        correct="right",
        why={
            "right": "Een `continuous` gewricht draait zonder grenzen om de as: een `revolute` gewricht zonder `lower` en `upper`. De mobiele robot `ROVER` uit de oefeningen heeft er twee, één per wiel.",
            "revolute": "Na een halve slag vooruit stopt de grens het wiel: hoe ver kan de robot dan rijden?",
            "prismatic": "Een `prismatic` gewricht schuift het wiel langs de as, ten opzichte van de robot: schuift het wiel ten opzichte van de robot, of draait het wiel?",
        },
    )
    choice_wheel
    return (choice_wheel,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    De ontwikkelaars van ROS brachten URDF in 2009 uit. Vanaf het begin had het formaat een grens, en de documentatie van ROS noemt de grens zelf: alleen boomstructuren passen erin, en daarmee vallen alle parallelle robots af. Een parallelle robot (zoals een deltarobot voor het pakken van onderdelen van een lopende band) houdt de grijper vast met meerdere armen tegelijk, en heeft dan kringen. MuJoCo, van Emanuel Todorov, Tom Erez en Yuval Tassa, werd in 2012 gepresenteerd met een eigen formaat, MJCF, waarin een body in de ouder zit en een extra beperking een kring kan sluiten. DeepMind kocht MuJoCo in oktober 2021 en maakte de software gratis, en in 2022 werd MuJoCo open source. In 2024 stelden Matthew Chignoli, Jean-Jacques Slotine, Patrick Wensing en Sangbae Kim URDF+ voor, een uitbreiding voor kringen: de huidige URDF kan robots volgens de vier alleen beschrijven als kinematische boom.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Pratende programma's: hoe ROS 2 de software van een robot ordent](/course/open/rob-ros?lang=nl) zei de transform tree waar elk onderdeel van een robot zit. Hier komt de boom uit een bestand. Je las een URDF-bestand met de XML-parser van Python, telde de vrijheidsgraden zoals in [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl), vond bij elke schakel de ouder, en zette de hand van de arm op de juiste plek door de assenstelsels van de gewrichten te vermenigvuldigen vanaf de wortel naar buiten. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Gereedschap en goedkope robots om mee te oefenen*, zie je de software voor zulke bestanden, zoals MoveIt 2 voor armen en Nav2 voor mobiele robots, en robots goedkoop genoeg om mee te oefenen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_wheel, result_dof, result_hand, result_parents):
    L.wrap_up(result_dof, result_parents, result_hand, choice_wheel)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
