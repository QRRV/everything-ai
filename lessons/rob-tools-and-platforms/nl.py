# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-tools-and-platforms. Route: course/route/lessen/robotica.yaml. Checks, the platforms, the leader, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-tools-and-platforms", "nl")
    C = L.checks   # the platforms, the leader and the follower, the stops of the slider, the course's functions


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_dof():
    quick_dof = L.choice(
        "quick-dof",
        question="Een URDF-bestand heeft zeven gewrichten: vier van het type `revolute`, één `continuous`, één `prismatic` en één `fixed`. Hoeveel vrijheidsgraden beschrijft het bestand?",
        options={
            "right": "6",
            "four": "4, want alleen de gewrichten van het type `revolute` draaien",
            "seven": "7, één voor elk gewricht in het bestand",
        },
        correct="right",
        why={
            "right": "Elk bewegend gewricht geeft één vrijheidsgraad: vier draaien binnen grenzen, één draait zonder grenzen en één schuift. Alleen het gewricht van het type `fixed` geeft er geen. De SO-101-arm uit deze les heeft zes motoren: vijf gewrichten en een grijper.",
            "four": "Een wiel aan een gewricht van het type `continuous` en een onderdeel aan een `prismatic` gewricht bewegen ook: hoeveel bewegingen geeft elk van beide? Zie [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).",
            "seven": "Een `fixed` gewricht houdt twee schakels aan elkaar vast: welke beweging laat het toe? Zie [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).",
        },
    )
    quick_dof
    return (quick_dof,)


@app.cell(hide_code=True)
def quick_check_tree():
    quick_tree = L.choice(
        "quick-tree",
        question="In een URDF-bestand heeft het gewricht `elbow` de regels `<parent link=\"upper_arm\"/>` en `<child link=\"forearm\"/>`. Welke schakel hangt aan welke?",
        options={
            "right": "`forearm` hangt aan `upper_arm`",
            "reverse": "`upper_arm` hangt aan `forearm`, want een kind houdt de ouder omhoog",
            "joint": "Allebei hangen aan `elbow`, de ouder van elke schakel bij het gewricht",
        },
        correct="right",
        why={
            "right": "De kindschakel van een gewricht hangt aan de ouderschakel. Software als MoveIt 2 en Drake leest de boom uit het bestand, om te weten welk deel beweegt als een gewricht draait.",
            "reverse": "Welk deel beweegt als de elleboog draait: de onderarm of de bovenarm? Zie [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).",
            "joint": "Een gewricht is geen onderdeel op zich, en er hangt niets aan: wat verbindt een gewricht? Zie [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).",
        },
    )
    quick_tree
    return (quick_tree,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl) las je het bestand dat een robot beschrijft. De rest van de software schrijft ook niemand vanaf nul: gratis tools plannen de bewegingen van een arm, rijden een mobiele robot naar een doel, simuleren een robot, of nemen op wat een mens voordoet en trainen daar een model op. En om te oefenen heb je geen lab meer nodig: twee kleine armen kosten ongeveer zoveel als een goedkope telefoon. Je leert in deze les deze tools en robots kennen. Je kiest een robot bij een doel en een budget, en je ziet hoe een arm, met de hand bewogen, een tweede arm bestuurt, en hoe je zo vastlegt wat een robot moet leren.

    **Een voorbeeld uit het dagelijks leven.** Wie leert koken, smeedt geen pannen en verbouwt geen graan. Je koopt een goedkope pan, meel en een kookboek van een ander, en je steekt de tijd in het koken zelf.
    """)
    return


@app.cell(hide_code=True)
def predict_lag():
    guess_lag = L.guess(
        "lag",
        question="Twee armen van dezelfde bouw: je draait de eerste snel met de hand, en 30 keer per seconde stuurt een programma de hoeken naar de tweede arm, waarvan de motoren hooguit 6° per dertigste van een seconde mogen draaien. Wat doet de tweede arm terwijl je hand snel beweegt?",
        options={
            "right": "Achteropraken, en weer bijkomen zodra je hand vertraagt",
            "same": "Precies meebewegen met de eerste arm, want de tweede krijgt elke hoek meteen, 30 keer per seconde",
            "stop": "Meteen stoppen, want de eerste arm vraagt meer dan de motoren mogen",
        },
        reveal="**Achteropraken, en weer bijkomen zodra je hand vertraagt.** Elke dertigste van een seconde draait de tweede arm naar de hoek van de eerste, met hooguit 6°: draait je hand sneller, dan groeit het verschil, en vertraagt je hand, dan haalt de tweede arm het verschil in. De schuif hieronder laat zien hoeveel.",
    )
    guess_lag
    return (guess_lag,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Niemand begint vanaf nul.** De software van een robot bestaat uit onderdelen van anderen, gratis gedeeld. Vier ervan kom je steeds weer tegen:

        | Tool | Voor | Wat het doet |
        |---|---|---|
        | **MoveIt 2** | armen | plant hoe een arm naar een doel beweegt zonder iets te raken, en berekent de gewrichtshoeken bij een plek van de hand; draait op ROS 2 |
        | **Nav2** | mobiele robots | rijdt een mobiele robot naar een doel op een kaart, en stuurt om obstakels heen; draait op ROS 2 |
        | **Drake** | armen, benen, handen | simuleert robots en optimaliseert de bewegingen vanuit een model van de natuurkunde; een library voor Python en C++, van MIT en Toyota Research Institute |
        | **LeRobot** | leren | neemt op wat een mens een robot voordoet, bewaart dat als dataset, en traint er modellen op in PyTorch; van Hugging Face, gemaakt voor goedkope armen |

        MoveIt 2, Nav2 en Drake beginnen bij een robotbeschrijving, zoals in de les over URDF: MoveIt 2 leest de URDF van de robot via ROS 2, Nav2 gebruikt de transform tree (door ROS 2 uit de URDF gebouwd), en Drake leest URDF-bestanden zelf.

        **Goedkope robots om mee te oefenen.** Een robot om thuis of in een cursus mee te oefenen kost geen fortuin meer:

        - De **SO-101** is een arm met zes kleine motoren (vijf gewrichten en een grijper) om zelf te printen op een 3D-printer en in elkaar te zetten. De arm komt als paar: een leader en een follower. Een bouwpakket met de twaalf motoren en de elektronica voor allebei kostte in 2025 220 dollar, en de geprinte onderdelen ongeveer 35 dollar extra. Het is de opvolger van de SO-100, van The Robot Studio met Hugging Face.
        - De **Duckiebot** rijdt op één camera door een Duckietown: een stadje van wegen met rijstroken, borden en verkeerslichten, met badeendjes als inwoners. Het begon in 2016 in een vak aan het MIT, voor ongeveer 150 dollar per robot; in 2026 vroeg de winkel 429 dollar, zonder de computer.
        - De **TurtleBot 4** is een mobiele robot op een ronde basis (een iRobot Create 3) met een lidar, een dieptecamera en een Raspberry Pi met ROS 2. Bij de lancering in 2022 kostte de Lite 1.195 dollar en de gewone 1.850 dollar.
        - De **RoboRacer** (tot voor kort F1TENTH) is een raceauto op een tiende van de echte grootte, met een lidar en een NVIDIA Jetson als computer. Het begon in 2016 aan de University of Pennsylvania, en teams racen ermee in wedstrijden over de hele wereld.

        Wat je wilt oefenen en wat je kunt uitgeven bepalen welke robot past: een arm, rijden op een camera, of rijden met een lidar. In de eerste oefening kiest een functie het goedkoopste platform voor een doel binnen een budget.
        """),
        mo.Html(C.platforms_html(L.lang)),
        mo.md(r"""
        **Een leader en een follower.** Steeds vaker leren robots van wat een mens voordoet: een model leert van opnames van de taak. De gewone manier om een arm een taak voor te doen is **teleoperation**: een mens bestuurt de robot op afstand. De SO-101 doet dat als **leader-follower-arm**: twee armen van dezelfde bouw. De motoren van de leader duwen niet, want het koppel staat uit: een hand beweegt de leader vrij, en de motoren melden alleen de hoek van elk gewricht. De motoren van de follower duwen wel. Vele keren per seconde leest een programma de zes hoeken van de leader, en stuurt de hoeken als doel naar de follower; de follower draait erheen. Eerst kalibreer je allebei de armen: je zet elke arm in het midden van het bereik en beweegt elk gewricht door het hele bereik, zodat dezelfde stand op beide armen dezelfde getallen geeft.
        """),
        mo.Html(C.pair_html(L.lang)),
        mo.md(r"""
        Een motor van de SO-101 meldt de eigen stand als een getal van 0 tot 4095 voor een hele omwenteling: 4096 stapjes van ongeveer 0,09°. De follower kan niet naar een nieuwe hoek springen. De motoren hebben een topsnelheid, en LeRobot kan voor de veiligheid ook begrenzen hoe ver een doel mag liggen van waar een motor nu staat, met de instelling `max_relative_target`. Stel dat het programma 30 keer per seconde een nieuw doel stuurt, één keer per **frame**. Met een grens van `step` graden per frame draait de follower elk frame over het verschil met de leader, maar nooit verder dan `step`. Beweegt de hand snel, dan raakt de follower achter; staat de hand stil, dan haalt de follower de leader in.

        **Een opname.** Het programma bewaart elk frame terwijl de mens stuurt, zoals in een film: het nummer, de tijd, wat de robot waarneemt en wat de mens vroeg. Wat de robot waarneemt zijn de hoeken van de follower, de **state**, en de beelden van de camera's; wat de mens vroeg zijn de hoeken van de leader, de **action**. Drie frames uit de opname van de schuif hieronder, bij 30 frames per seconde, voor het eerste gewricht:

        | `frame_index` | `timestamp` | `observation.state` | `action` |
        |---|---|---|---|
        | 9 | 0,3 | 13,0 | 15,0 |
        | 10 | 0,333 | 19,0 | 24,8 |
        | 11 | 0,367 | 25,0 | 35,2 |

        Uit veel van zulke opnames leert een model later welke action bij welke state past; een latere les laat zien hoe.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **MoveIt 2** | software op ROS 2 om de bewegingen van een arm te plannen zonder iets te raken | — |
        | **Nav2** | de navigatiesoftware van ROS 2, om een mobiele robot naar een doel te rijden | — |
        | **Drake** | een library om robots te simuleren en de bewegingen te optimaliseren | — |
        | **LeRobot** | een library van Hugging Face om op te nemen wat een mens een robot voordoet, en daar modellen op te trainen | — |
        | **teleoperation** | een mens bestuurt een robot op afstand, bijvoorbeeld met een tweede arm | — |
        | **leader-follower-arm** | twee armen van dezelfde bouw: de leader beweeg je met de hand, de follower doet de leader na | `follow(leader, step)` |
        | **frame** | één moment van een opname, zoals in een film | `frames.append(frame)` |
        | **state, action** | wat de robot in een frame waarneemt, en wat de mens vroeg | `"observation.state"`, `"action"` |
        """),
        L.watch_out("Een frame is hier één moment van een opname, zoals in een film, en geen assenstelsel zoals in de transform tree. En een prijs in de figuur is een momentopname: bouwpakketten veranderen, en de prijs van de Duckiebot is zonder de computer."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo oefen je met een goedkope robot, en neem je op wat de robot moet leren:

    1. Kies een doel, zoals een arm, rijden op een camera of rijden met een lidar, en een budget.
    2. Neem het goedkoopste platform dat het doel kan en hooguit het budget kost.
    3. Gebruik bestaande tools: MoveIt 2 voor armen, Nav2 om te rijden, Drake om te simuleren en te optimaliseren, LeRobot om op te nemen en te leren.
    4. Kalibreer de leader en de follower. Lees daarna elk frame de hoeken van de leader, en laat de follower erheen draaien, met hooguit `step` graden.
    5. Bewaar elk frame: het nummer, de tijd in seconden, de hoeken van de follower als state en de hoeken van de leader als action.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De zes motoren van een leader melden getallen van 0 tot 4095. Met 2048 als midden van elk gewricht zet de cel elk getal om in graden: 4096 stapjes zijn 360°. Voer de cel uit.
    """)
    return


@app.cell
def example_ticks():
    _readings = {"shoulder_pan": 2048, "shoulder_lift": 1365, "elbow_flex": 2731,
                 "wrist_flex": 2048, "wrist_roll": 3072, "gripper": 2300}
    for _name, _ticks in _readings.items():
        _degrees = (_ticks - 2048) * 360 / 4096
        print(_name, _ticks, round(_degrees, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `shoulder_lift` meldt 1365, 683 stapjes onder het midden: −60,0°. `wrist_roll` meldt 3072, een kwartslag boven het midden: 90,0°. In zulke graden krijgt de follower de doelen.

    Hieronder de leader van de opname: de hand draait het eerste gewricht van 0° naar 60° tussen 0,2 s en 0,5 s, en terug naar 20° tussen 1,1 s en 1,4 s. De schuif stelt in hoe ver de follower in één frame mag draaien, bij 30 frames per seconde, van 2° tot 12°.
    """)
    return


@app.cell(hide_code=True)
def explore_step_cell():
    explore_step = L.explore("step", "Grens per frame (°)", lambda _v: C.step_frame(_v, L.lang),
                             start=6, values=list(C.STEPS), role="",
                             task="Zoek de kleinste grens waarbij de follower nooit meer dan 5° achter de leader raakt.")
    explore_step
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 9° per frame (270° per seconde) loopt de follower nooit meer dan 3° achter de leader; bij 8° raakt de follower 6° achter. In het snelste deel van de draai beweegt de hand de leader 10,4° in één frame: met een lagere grens raakt de follower daar achter, en haalt de leader weer in zodra de hand vertraagt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_pick():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Kies een platform

        `pick(platforms, goal, budget)` krijgt een lijst platforms, elk een dict met `"name"`, `"price"` in dollar en `"can"`: een lijst van wat je erop kunt oefenen, zoals `"lidar"`. De functie moet de naam geven van het goedkoopste platform dat `goal` kan en hooguit `budget` kost, of `None` als er geen is. `choice` begint als `None` en `lowest` als het budget, en de loop gaat over de platforms als `p`. Vervang de twee keer `...`: de test of `goal` in de lijst `p["can"]` zit, en de test of de prijs van `p` hooguit `lowest` is. Komt een platform door beide, dan wordt het de `choice`, en de prijs ervan de nieuwe `lowest`. De check roept `pick(PLATFORMS, "lidar", 1500)` aan, met de vier platforms uit de figuur, en probeert zeven andere doelen en budgetten. De afbeelding toont je keuzes voor vier ervan.
        """),
        L.task("Vul de twee keer `...` in, zodat `pick` het goedkoopste platform geeft voor het doel binnen het budget."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick():
    box_pick = L.code_box("pick", lines=11)
    box_pick
    return (box_pick,)


@app.cell(hide_code=True)
def check_pick(box_pick):
    result_pick = L.check("pick", box_pick.value)
    result_pick
    return (result_pick,)


@app.cell(hide_code=True)
def hints_pick():
    L.hints(
        "pick",
        [
            "Stap 2 van het recept. Welke twee dingen moet een platform hebben om de keuze te worden?",
            "`goal in p[\"can\"]` vraagt of de lijst het doel bevat. Vergelijk de prijs met `lowest`, niet met `budget`: `lowest` begint bij het budget en zakt met elk platform dat wint.",
            "`if p[\"price\"] ___ lowest:`",
        ],
        why="`if goal in p[\"can\"]:` en `if p[\"price\"] <= lowest:` laten een platform alleen winnen als het het doel kan en niet duurder is dan het beste tot nu toe. Voor een lidar en 1.500 dollar wint de TurtleBot 4 Lite, voor 1.195 dollar; de TurtleBot 4 kost 1.850 dollar.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_follow():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De follower

        `follow(leader, step)` krijgt `leader` (de hoek van één gewricht van de leader in elk frame) en `step` (hoe ver de follower in één frame hooguit mag draaien). De functie moet de hoek van de follower in elk frame geven. `follower` begint bij de eerste hoek van de leader, en de loop gaat over de hoeken van de leader als `goal`. Vervang de twee keer `...`: het verschil `gap` van `follower` naar `goal`, en waar `follower` staat na een draai over `gap`. De regel ertussen houdt `gap` met `max` en `min` tussen `-step` en `step`, en `path.append` bewaart de hoek van elk frame in `path`. De check roept `follow(LEADER, 6)` aan, voor de leader van de schuif bij 6° per frame, en probeert vijf andere leaders en grenzen. De afbeelding tekent je follower naast de leader.
        """),
        L.task("Vul de twee keer `...` in, zodat `follow` de follower naar de leader draait, met hooguit `step` per frame."),
    ])
    return


@app.cell(hide_code=True)
def exercise_follow():
    box_follow = L.code_box("follow", lines=12)
    box_follow
    return (box_follow,)


@app.cell(hide_code=True)
def check_follow(box_follow):
    result_follow = L.check("follow", box_follow.value)
    result_follow
    return (result_follow,)


@app.cell(hide_code=True)
def hints_follow():
    L.hints(
        "follow",
        [
            "Stap 4 van het recept. Hoe ver is de follower van het doel, en waar staat de follower na één draai?",
            "Het verschil is het doel min waar de follower nu staat. Na de regel met `max` en `min` draait de follower over dat verschil: tel het op bij `follower`.",
            "`gap = goal - ___`",
        ],
        why="`gap = goal - follower` en `follower = follower + gap` draaien de follower naar de leader, met hooguit `step` per frame. Bij 6° per frame raakt de follower tijdens de snelle draai van de hand tot 16° achter, en is de follower op 0,57 s weer bij de leader.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_record():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De opname

        `record(leader, follower, fps)` krijgt de hoeken van de leader en de follower in elk frame, en `fps`, het aantal frames per seconde. De functie moet de opname geven: een lijst met één dict per frame, zoals in de tabel bij het idee. De loop gaat met `range(len(leader))` over de framenummers `i`, `frame` krijgt vier ingangen, en `frames.append` bewaart het frame. Vervang de twee keer `...`: de tijd van frame `i` in seconden, en de action van dat frame. De check roept `record(LEADER, FOLLOWER, 30)` aan, voor de opname van de schuif bij 30 frames per seconde, en probeert drie andere opnames. De afbeelding tekent de action van je frames bij de tijd van elk frame.
        """),
        L.task("Vul de twee keer `...` in, zodat `record` van elk frame de tijd en de action bewaart."),
    ])
    return


@app.cell(hide_code=True)
def exercise_record():
    box_record = L.code_box("record", lines=14)
    box_record
    return (box_record,)


@app.cell(hide_code=True)
def check_record(box_record):
    result_record = L.check("record", box_record.value)
    result_record
    return (result_record,)


@app.cell(hide_code=True)
def hints_record():
    L.hints(
        "record",
        [
            "Stap 5 van het recept. Hoeveel seconden na het begin komt frame `i`, en welke arm zegt wat de mens vroeg?",
            "Elk frame duurt 1 / `fps` seconde, en frame `i` komt `i` van zulke stukjes na het begin. De action is de hoek van de leader in hetzelfde frame.",
            "`\"timestamp\": i / ___,`",
        ],
        why="`\"timestamp\": i / fps` en `\"action\": leader[i]` geven elk frame de tijd en wat de leader vroeg. Bij 30 frames per seconde komt frame 60 op 2 s: 61 frames van 0 s tot 2 s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tool():
    mo.md(r"""
    ### Oefening 4. Welke tool?
    """)
    return


@app.cell(hide_code=True)
def choice_tool_cell():
    choice_tool = L.choice(
        "tool",
        question="Een mobiele robot moet door een kantoor naar het laadstation rijden, en om stoelen heen sturen als mensen de stoelen verschuiven. Welke van de vier tools doet dat?",
        options={
            "right": "Nav2",
            "moveit": "MoveIt 2, want het plant bewegingen zonder iets te raken",
            "lerobot": "LeRobot, want het leert de rit uit opnames van een mens aan het stuur",
        },
        correct="right",
        why={
            "right": "Nav2 rijdt een mobiele robot naar een doel op een kaart, en stuurt om obstakels heen, ook als de obstakels bewegen. MoveIt 2 doet hetzelfde soort plannen voor de gewrichten van een arm.",
            "moveit": "MoveIt 2 plant de gewrichten van een arm: welke tool rijdt een mobiele robot naar een doel?",
            "lerobot": "LeRobot kan een rit leren, na veel opnames: welke tool rijdt vandaag al naar een doel op een kaart, zonder opnames?",
        },
    )
    choice_tool
    return (choice_tool,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Een arm met de hand bewegen terwijl een tweede arm de beweging nadoet: dat idee is ouder dan lerende robots. Vanaf 1947 werkte Raymond Goertz bij het Argonne National Laboratory in de Verenigde Staten aan het hanteren van radioactief materiaal vanachter een muur. In 1949 kreeg Goertz patent op een mechanische manipulator met twee armen: de arm aan de kant van de bediener ging met de hand, en de arm achter de muur maakte dezelfde bewegingen. Tegen 1954 volgde een elektrische versie. In 2023 presenteerden Tony Zhao, Vikash Kumar, Sergey Levine en Chelsea Finn ALOHA: twee paren leader- en follower-armen voor minder dan 20.000 dollar, met opnames van 50 keer per seconde; na 50 demonstraties stopte het model in 96% van de pogingen een batterij in een gleuf. Hetzelfde jaar bouwden Philipp Wu en anderen in Berkeley GELLO: een leader op de halve grootte van de bestuurde robotarm, voor minder dan 300 dollar. Hugging Face bracht LeRobot uit in mei 2024. Remi Cadene (eerder bij Tesla) noemde het doel: LeRobot moest voor robotica worden wat de Transformers-library is voor NLP. In september 2025 waren er al meer dan 16.000 datasets gedeeld in het formaat van LeRobot.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl) las je het bestand dat een robot beschrijft; MoveIt 2, Nav2 en Drake beginnen bij zo'n bestand. Hier koos je een platform bij een doel en een budget. Je liet een follower een leader nadoen met een begrensde snelheid, en je bewaarde een opname van states en actions. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Een wereld in een computer: physics simulators*, schrijf je een kleine simulator voor een stuiterende bal, en zie je waarom robots eerst in een computer worden uitgeprobeerd.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_tool, result_follow, result_pick, result_record):
    L.wrap_up(result_pick, result_follow, result_record, choice_tool)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
