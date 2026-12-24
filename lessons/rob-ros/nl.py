# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-ros. Route: course/route/lessen/robotica.yaml. Checks, het karretje als vier nodes, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-ros", "nl")
    C = L.checks   # het karretje als vier nodes, de transform tree, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_push():
    quick_push = L.choice(
        "quick-push",
        question="Een karretje staat op 0,6 m, het doel ligt op 1 m, en proportionele regeling heeft een versterking K = 2. Hoe hard duwt de motor?",
        options={
            "right": "0,8 m/s², vooruit",
            "where": "1,2 m/s² vooruit, K keer de plek van het karretje",
            "error": "0,4 m/s² vooruit, even groot als de regelfout",
        },
        correct="right",
        why={
            "right": "De regelfout is het doel min de plek van het karretje, 1 − 0,6 = 0,4 m, en de duw is K keer de fout: 2 · 0,4 = 0,8 m/s². In deze les rekent een apart programma dit uit bij elke nieuwe meting.",
            "where": "K keer de plek zou het hardst duwen als het karretje al op het doel staat: welk verschil vermenigvuldigt proportionele regeling met K? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
            "error": "0,4 m is de regelfout zelf: wat doet de versterking K met de fout? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
        },
    )
    quick_push
    return (quick_push,)


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="Een regelaar met terugkoppeling stuurt het karretje in tijdstappen van 0,05 s. Wat doet de regelaar bij elke stap?",
        options={
            "right": "Meten, vergelijken met de gewenste waarde, en bijsturen",
            "plan": "Een plan van de start volgen, zonder te meten, zodat er geen sensor nodig is",
            "end": "Eén keer meten, aan het eind van de rit, en de volgende rit bijsturen",
        },
        correct="right",
        why={
            "right": "Meten waar het karretje is, vergelijken met de gewenste waarde, bijsturen met een duw, en opnieuw beginnen met een nieuwe meting. In deze les worden meten, bijsturen en de motor aansturen elk een eigen programma.",
            "plan": "Een plan zonder meten merkt geen helling of slippend wiel: wat doet regelen met terugkoppeling bij elke stap? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
            "end": "Met één meting aan het eind krijgt de hele rit geen correctie: hoe vaak meet het karretje de eigen plek? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In de eerdere lessen was het programma van een robot één functie: meten, beslissen, bewegen. Een echte robot draait tientallen programma's tegelijk. Een robot in een magazijn heeft een programma voor de laserscanner, een voor de wielen, een om uit te rekenen waar de robot op de kaart staat, een om een pad te plannen, een om te sturen, een voor de motoren en een om alles op een scherm te tonen. De software van de scanner komt van het ene bedrijf, de planner van een ander, en het sturen schrijf je misschien zelf. **ROS 2**, het Robot Operating System 2, is opensourcesoftware waarmee veel robots zulke programma's laten samenwerken. In deze les bouw je een kleine versie van de kern in Python, met het karretje uit [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl), en zoek je op waar een punt ligt via de assenstelsels van een robot.

    **Een voorbeeld uit het dagelijks leven.** Een radiozender zendt het programma uit op één frequentie, en elke radio op deze frequentie speelt het programma af. De zender weet niet wie er luistert, en een uitgezette radio houdt de zender niet tegen. Een tweede zender zendt op een eigen frequentie.
    """)
    return


@app.cell(hide_code=True)
def predict_crash():
    guess_crash = L.guess(
        "crash",
        question="De software van een karretje is verdeeld over vier programma's, en de programma's sturen elkaar berichten: een meet waar het karretje is, een rekent de duw uit, een stuurt de motor aan, en een schrijft alles in een logboek. Na 3 s crasht het programma van het logboek. Wat doet het karretje?",
        options={
            "right": "Het rijdt naar het doel, net als eerst",
            "stop": "Het stopt meteen, want de berichten tussen de andere programma's gaan via het logboek",
            "wait": "Het stopt even later, want het meetprogramma wacht op het logboek",
        },
        reveal="**Het rijdt naar het doel, net als eerst.** Het meetprogramma stuurt het bericht naar wie er luistert, en wacht op niemand; de andere programma's weten niet eens dat er een logboek is. Alleen het logboek stopt, na 120 van de 400 regels.",
    )
    guess_crash
    return (guess_crash,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Ondanks de naam is ROS 2 geen besturingssysteem: ROS 2 draait bovenop een besturingssysteem, meestal Linux, als een verzameling libraries en tools om de software van een robot op te bouwen uit losse programma's.

        Elk van deze programma's is een **node**: een programma met één taak, zoals de laserscanner uitlezen of de motoren aansturen. Nodes roepen geen functies van elkaar aan. Nodes sturen elkaar berichten: kleine pakketjes gegevens met vaste velden, zoals een afstand in meters. Een bericht gaat over een **topic**: een kanaal met een naam, zoals `/scan` of `/position`. Een node publiceert een bericht op een topic, en elke node met een abonnement op dat topic krijgt een kopie. Dit is **publish-subscribe**: de publicerende node weet niet wie er luistert, of dat er iemand luistert, en een abonnee weet niet wie er publiceert. Een topic draagt een stroom: een laserscanner publiceert tien of meer scans per seconde.

        Hieronder het karretje uit [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl) als vier nodes. Elke 0,05 s meet de node `sensor` waar het karretje is, en publiceert de plek op `/position`. De node `controller` is geabonneerd op `/position`: `controller` rekent de duw uit met K = 2 en publiceert de duw op `/push`. De node `motors` is geabonneerd op `/push`, en duwt het karretje tot de volgende duw binnenkomt. De node `logger` is op beide topics geabonneerd en schrijft elk bericht op.
        """),
        mo.Html(C.graph_html(L.lang)),
        mo.md(r"""
        In de code van deze les zegt een lijst abonnementen welke node naar welk topic luistert, met één paar (node, topic) per abonnement:

        ```
        SUBSCRIPTIONS = [("controller", "/position"), ("logger", "/position"),
                         ("motors", "/push"), ("logger", "/push")]
        ```

        Een bericht afgeven bij de nodes met een abonnement op het topic is de taak van de **middleware**, de software onder de nodes. ROS 2 gebruikt DDS, de Data Distribution Service: een standaard om gegevens uit te wisselen tussen programma's, ook tussen computers in een netwerk. De nodes vinden elkaar zelf in het netwerk, zonder centraal programma. Voor een nieuwe node (zoals een scherm met de plek van het karretje) is één abonnement meer nodig, en de andere nodes veranderen niet. Bij een crash van de logger rijdt het karretje door, precies zoals in de les over terugkoppeling: het karretje schiet 3,6 cm voorbij het doel en staat daarna stil op 1 m.

        **Nog twee manieren van praten.** Niet alles is een stroom. Een **service** is een vraag met één antwoord: een node stuurt een verzoek en krijgt één antwoord terug, zoals bij een verzoek om de kaart. Een **action** is voor een lange taak: een node stuurt een doel, zoals naar het laadstation rijden, krijgt onderweg feedback, zoals de resterende afstand, en aan het eind een resultaat; de node kan het doel ook halverwege afbreken. In ROS 2 is een action zelf gebouwd uit services en topics.
        """),
        mo.Html(C.talk_html(L.lang)),
        mo.md(r"""
        **Waar is alles? De transform tree.** Elk deel van een robot heeft een eigen assenstelsel, net als in [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl). De laserscanner ziet een muur 1 m recht vooruit in het eigen assenstelsel; de planner moet weten waar de muur op de kaart staat. ROS 2 bewaart de assenstelsels van een robot in een **transform tree**, met de library tf2: elk assenstelsel heeft één ouder, en een matrix om coördinaten van het assenstelsel om te zetten naar de ouder. De assenstelsels van de robot in deze les:

        - `map`: de kaart van het gebouw, de wortel van de boom
        - `odom`: de plek vanaf waar de robot de wielomwentelingen telt, 0,5 m van de oorsprong van de kaart
        - `base_link`: het midden van de robot, met x recht vooruit; `base_link` staat op (2; 1) in `odom`, een kwartslag gedraaid
        - `laser`: de scanner, 0,2 m voor het midden
        - `camera`: een camera 0,1 m achter het midden, met de blik naar achteren

        In code geeft een dict elk assenstelsel de ouder en de matrix, gemaakt met `frame_matrix(x, y, theta)` uit de les over coördinaten: de matrix van een assenstelsel op (x; y), gedraaid over theta.

        ```
        TREE = {"odom": ("map", frame_matrix(0.5, 0.0, 0.0)),
                "base_link": ("odom", frame_matrix(2.0, 1.0, np.pi / 2)),
                "laser": ("base_link", frame_matrix(0.2, 0.0, 0.0)),
                "camera": ("base_link", frame_matrix(-0.1, 0.0, np.pi))}
        ```

        Wil je weten waar een punt van de laser op de kaart ligt? Begin dan bij `laser` en ga omhoog door de boom tot de wortel: vermenigvuldig met de matrix naar `base_link`, dan met de matrix naar `odom`, en dan met de matrix naar `map`. Het punt 1 m voor de laser, (1; 0), is (1,2; 0) in `base_link`, (2; 2,2) in `odom` en (2,5; 2,2) op de kaart.
        """),
        mo.Html(C.tree_html(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **ROS 2** | het Robot Operating System 2: libraries en tools om de software van een robot te bouwen uit nodes, en de nodes sturen elkaar berichten; geen besturingssysteem | — |
        | **node** | in ROS 2: een programma met één taak, en een node praat alleen via berichten met andere nodes | `"controller"` |
        | **topic** | een kanaal met een naam, voor berichten van één soort; elke abonnee krijgt elk bericht op het topic | `"/position"` |
        | **publish-subscribe** | een node publiceert op een topic zonder te weten wie er luistert, en elke node met een abonnement op het topic krijgt een kopie | `deliver(subscriptions, topic, message)` |
        | **middleware** | de software onder de nodes, voor het afgeven van elk bericht bij de abonnees; in ROS 2 is dat DDS | — |
        | **service** | een verzoek met één antwoord, zoals een verzoek om de kaart | — |
        | **action** | een lange taak: een doel, feedback onderweg en een resultaat, halverwege af te breken | — |
        | **transform tree** | de assenstelsels van een robot in een boom: elk assenstelsel heeft één ouder en een matrix naar de ouder; tf2 houdt de boom bij | `TREE` |
        """),
        L.watch_out("Elders in de course is een node ook een punt in een tekening van punten met lijnen ertussen; in ROS 2 is een node een programma. En een action in ROS 2 is een lange taak met feedback, en niet de action van een agent in reinforcement learning: één zet in één stap."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo bouw je de software van een robot uit nodes:

    1. Verdeel de software over nodes, elk met één taak: een node krijgt een bericht, doet de eigen taak, en geeft de berichten terug om te publiceren.
    2. Geef elke stroom berichten een topic, en laat elke node zich abonneren op de topics voor de eigen taak.
    3. Bezorg elk bericht bij elke node met een abonnement op het topic, en bij geen enkele andere.
    4. Gebruik een service voor een vraag met één antwoord, en een action voor een lange taak met feedback.
    5. Geef elk deel van de robot een assenstelsel, met de ouder en de matrix naar de ouder. Zet een punt op de kaart door te vermenigvuldigen met de matrices van het eigen assenstelsel omhoog tot de wortel.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Twee hulpmiddelen voor deze les. Een `for`-loop over de paren van de abonnementen, met een `if`, pikt de nodes met een abonnement op één topic eruit. En een punt in homogene coördinaten, (x; y; 1), gaat met `@` van het ene assenstelsel naar het volgende: hier het punt 1 m voor de laser, eerst naar `base_link` en dan naar `odom`, met beide matrices uitgeschreven. Voer de cel uit.
    """)
    return


@app.cell
def example_nodes():
    import numpy as np

    _subscriptions = [("controller", "/position"), ("logger", "/position"),
                      ("motors", "/push"), ("logger", "/push")]
    for _node, _topic in _subscriptions:
        if _topic == "/push":
            print(_node, "krijgt de duw")

    _laser = np.array([[1.0, 0.0, 0.2], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    _base = np.array([[0.0, -1.0, 2.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]])
    _p = np.array([1.0, 0.0, 1.0])   # 1 m voor de laser
    print(_laser @ _p)
    print(_base @ _laser @ _p)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De paren met `/push` horen bij `motors` en `logger`: deze twee krijgen de duw, en `controller` niet. Het punt 1 m voor de laser is (1,2; 0; 1) in `base_link`, 0,2 m verder van het midden, en (2; 2,2; 1) in `odom`: de kwartslag draait de x-as van de robot naar de y-as van `odom`, en de verschuiving telt (2; 1) erbij op. Lees `_base @ _laser @ _p` van rechts naar links: eerst de laser, dan de robot.

    Hieronder de vier nodes tijdens de rit. De schuif zet de tijd, van 0 tot 5 s in stappen van 0,1 s, en elk topic laat het bericht van dat moment zien.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Tijd (s)", lambda _v: C.time_frame(_v, L.lang),
                             start=1.0, values=list(C.TIMES), role="",
                             task="Zoek het moment waarop de duw negatief wordt: het karretje is voorbij het doel, en de motoren remmen.")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    De duw is 2 m/s² bij de start, met het karretje 1 m van het doel, en wordt kleiner naarmate het karretje dichterbij komt. Op 2,4 s is het karretje net voorbij 1 m, en de duw wordt negatief: de motoren remmen. Elke stap van 0,05 s gaan er twee berichten uit, en elk bericht komt bij twee nodes: in 10 s zijn dat 400 berichten, 800 keer bezorgd, en 400 regels in het logboek.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_deliver():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een bericht bezorgen

        `deliver(subscriptions, topic, message)` krijgt de abonnementen `subscriptions`, een lijst paren (node, topic), en één bericht `message`, gepubliceerd op `topic`. De functie moet geven wat de middleware met het bericht doet: een lijst met een paar (node, bericht) voor elke node met een abonnement op dat topic. De loop gaat langs de paren als `node` en `wanted`, het gewenste topic van de node, en `out` verzamelt de paren. Vervang de twee keer `...`: de test of `wanted` het `topic` van het bericht is, en het paar voor `out` met `out.append`. De check roept `deliver(SUBSCRIPTIONS, "/position", 0.43)` aan, voor het karretje van de les, en probeert zes andere berichten en lijsten. Het plaatje deelt met je functie vier berichten uit, in een robot met zes nodes.
        """),
        L.task("Vul de twee keer `...` in, zodat `deliver` het bericht bezorgt bij elke node met een abonnement op het topic."),
    ])
    return


@app.cell(hide_code=True)
def exercise_deliver():
    box_deliver = L.code_box("deliver", lines=8)
    box_deliver
    return (box_deliver,)


@app.cell(hide_code=True)
def check_deliver(box_deliver):
    result_deliver = L.check("deliver", box_deliver.value)
    result_deliver
    return (result_deliver,)


@app.cell(hide_code=True)
def hints_deliver():
    L.hints(
        "deliver",
        [
            "Stap 3 van het recept. Welke abonnementen horen bij het topic van dit bericht?",
            "`wanted == topic` is `True` bij een abonnement op dit topic. De node krijgt een paar: de eigen naam, en het bericht.",
            "`out.append((node, ___))`",
        ],
        why="`wanted == topic` pikt de abonnementen op dit topic eruit, en `out.append((node, message))` geeft elk van deze nodes het bericht. Bij `/position` krijgen `controller` en `logger` 0,43, en `motors` (alleen geabonneerd op `/push`) krijgt niets.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_controller():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De node controller

        `controller(position)` is de node `controller` van het karretje. De node krijgt elk bericht op `/position` (de plek van het karretje in meters) en moet de berichten geven om te publiceren, als lijst paren (topic, bericht): hier één, de duw van proportionele regeling op `/push`. `GOAL` is het doel, 1 m, en `GAIN` de versterking K = 2. Vervang de twee keer `...`: de duw `push`, `GAIN` keer de regelfout, en het topic van de motoren. De check roept `controller(0.0)` aan, voor het karretje in stilstand bij de start, en probeert vijf andere plekken. Het plaatje laat het karretje 10 s rijden met je node in plaats van de node van de course.
        """),
        L.task("Vul de twee keer `...` in, zodat `controller` de duw publiceert op het topic van de motoren."),
    ])
    return


@app.cell(hide_code=True)
def exercise_controller():
    box_controller = L.code_box("controller", lines=8)
    box_controller
    return (box_controller,)


@app.cell(hide_code=True)
def check_controller(box_controller):
    result_controller = L.check("controller", box_controller.value)
    result_controller
    return (result_controller,)


@app.cell(hide_code=True)
def hints_controller():
    L.hints(
        "controller",
        [
            "Stap 1 van het recept. Wat duwt proportionele regeling, en naar welk topic luisteren de motoren?",
            "De regelfout is `GOAL - position`, en de duw is `GAIN` keer de fout. De motoren zijn geabonneerd op `/push`.",
            "`push = GAIN * (___)`",
        ],
        why="`GAIN * (GOAL - position)` is de duw van proportionele regeling, en `\"/push\"` het topic van de motoren. Je node weet niet wie er luistert: de motoren en de logger hebben zich elk zelf geabonneerd op `/push`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_where():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Omhoog door de transform tree

        `where(tree, frame, point)` krijgt een transform tree `tree`, een assenstelsel `frame` en een punt `point` (x; y) in dat assenstelsel. De functie moet geven waar het punt ligt in de wortel van de boom, zoals `map`. De boom `tree` is een dict zoals `TREE` hierboven: per assenstelsel de ouder en de matrix `T` van het assenstelsel naar de ouder. Het punt `p` begint in homogene coördinaten, gemaakt met `np.array`. De loop `for _ in range(len(tree))` gaat hooguit één stap omhoog per assenstelsel, en `if frame in tree` stopt bij de wortel, want de wortel heeft geen ouder. Vervang de twee keer `...`: het punt in de coördinaten van de ouder `parent`, en het assenstelsel voor de volgende stap. Aan het eind geeft `p[:2]` de x en de y. De check roept `where(TREE, "laser", (1.0, 0.0))` aan, voor het punt 1 m voor de laser, en probeert acht andere assenstelsels, punten en bomen. Het plaatje zet met je functie op de kaart wat de laser en de camera zien.
        """),
        L.task("Vul de twee keer `...` in, zodat `where` het punt van assenstelsel naar ouder brengt, tot aan de wortel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_where():
    box_where = L.code_box("where", lines=12)
    box_where
    return (box_where,)


@app.cell(hide_code=True)
def check_where(box_where):
    result_where = L.check("where", box_where.value)
    result_where
    return (result_where,)


@app.cell(hide_code=True)
def hints_where():
    L.hints(
        "where",
        [
            "Stap 5 van het recept. Hoe gaat een punt van een assenstelsel naar de ouder, en waar is het punt na deze stap?",
            "De matrix `T` werkt op het punt: `T @ p`. Na de stap is het punt in de coördinaten van `parent`, en daar begint de volgende stap.",
            "`p = T @ p` en `frame = ___`",
        ],
        why="`T @ p` brengt het punt van `frame` naar `parent`, en `frame = parent` gaat één stap omhoog in de boom. Bij de laser wordt (1; 0) eerst (1,2; 0) in `base_link`, dan (2; 2,2) in `odom` en (2,5; 2,2) op de kaart.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_talk():
    mo.md(r"""
    ### Oefening 4. Topic, service of action?
    """)
    return


@app.cell(hide_code=True)
def choice_talk_cell():
    choice_talk = L.choice(
        "talk",
        question="Een schoonmaakrobot moet naar het laadstation rijden, en dat duurt tot een minuut. Een app op een telefoon stuurt de robot erheen en laat zien hoe ver de robot nog moet; de app mag de rit ook afbreken. Welke manier van praten past?",
        options={
            "right": "Een action: een doel, feedback onderweg, en een resultaat",
            "service": "Een service: de app vraagt één keer, en krijgt één antwoord als de robot bij het station is",
            "topic": "Een topic: de app publiceert het station als doel, en de robot is op het topic geabonneerd",
        },
        correct="right",
        why={
            "right": "Een action stuurt een doel en meldt tijdens het rijden hoe ver de robot nog moet. Aan het eind komt er een resultaat, en halverwege kan de app de action afbreken. Nav2, de navigatiesoftware voor ROS 2, biedt rijden naar een doel precies zo aan: als action.",
            "service": "Een service antwoordt één keer, aan het eind: hoe laat de app dan de resterende afstand zien, of breekt de app de rit af?",
            "topic": "Een topic stuurt berichten één kant op, zonder antwoord: hoe hoort de app dat de robot bij het station is?",
        },
    )
    choice_talk
    return (choice_talk,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In het robotlab van Ken Salisbury aan Stanford University zagen twee studenten (Eric Berger en Keenan Wyrobek) hoe het ene lab na het andere dezelfde robotsoftware opnieuw schreef. Volgens Wyrobek wilden de twee af van een kringloop waarin 90 procent van het werk een kopie was van wat iemand anders al had gedaan. Het bedrijf Willow Garage in Palo Alto nam het werk over, en op 7 november 2007 kreeg de code de naam ROS. Willow Garage bouwde de PR2-robot eromheen en gaf exemplaren aan onderzoekslabs, op voorwaarde dat de labs het eigen werk eraan als open source deelden. ROS 2 werd opnieuw gebouwd op DDS, voor robots in producten, voor meerdere robots in één netwerk en zonder centraal programma; de eerste volledige versie, Ardent, kwam uit in december 2017. ROS 1 bereikte op 31 mei 2025 het einde van de ondersteuning, en in mei 2026 kwam een nieuwe versie van ROS 2 uit, Lyrical Luth.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl) deed één functie het meten, vergelijken en duwen. Hier is dezelfde loop verdeeld over vier nodes, de nodes sturen elkaar berichten over twee topics, en het karretje rijdt precies hetzelfde. Je schreef wat de middleware met een bericht doet, de node voor de duw, en de weg omhoog door een transform tree om wat een laser ziet op de kaart te zetten, met de matrices uit [Verschuiven, draaien en schalen: coördinaten en transformaties](/course/open/math-coordinates-rotation?lang=nl). Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Een robot in een bestand: URDF en MJCF*, beschrijft een bestand waar een robot uit bestaat, de links en de gewrichten, en de boom van assenstelsels komt uit dat bestand.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_talk, result_controller, result_deliver, result_where):
    L.wrap_up(result_deliver, result_controller, result_where, choice_talk)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
