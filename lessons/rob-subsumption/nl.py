# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-subsumption. Route: course/route/lessen/robotica.yaml. Checks, de kamer, de robot en de drie niveaus, de ritten, de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-subsumption", "nl")
    C = L.checks   # de kamer en de robot, wander, follow_wall, avoid en subsume van de course, en de ritten


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) en [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sensor():
    quick_sensor = L.choice(
        "quick-sensor",
        question="Een robot meet hoe ver de muur voor de robot weg is. Wat voor sensor doet dat?",
        options={
            "right": "Een exteroceptieve sensor",
            "proprio": "Een proprioceptieve sensor",
            "encoder": "Een wielencoder, een teller van hoe ver elk wiel gedraaid is",
        },
        correct="right",
        why={
            "right": "De sensor meet de wereld rond de robot, de muur, en niet de robot zelf.",
            "proprio": "Een proprioceptieve sensor meet de robot zelf, zoals hoe ver de wielen gedraaid zijn: hoort een muur bij de robot? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
            "encoder": "Een wielencoder telt de ticks van een wiel: zegt dat waar een muur staat? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
        },
    )
    quick_sensor
    return (quick_sensor,)


@app.cell(hide_code=True)
def quick_check_spot():
    quick_spot = L.choice(
        "quick-spot",
        question="Een robot op twee wielen rijdt met v = 0 m/s en ω = 1,5 rad/s. Wat doet de robot?",
        options={
            "right": "De robot draait op de plek",
            "circle": "De robot rijdt een cirkel met een straal van 1,5 m",
            "straight": "De robot rijdt met 1,5 m/s rechtdoor en draait helemaal niet",
        },
        correct="right",
        why={
            "right": "Zonder snelheid vooruit draait de robot alleen: 1,5 rad per seconde, zonder van de plek te komen.",
            "circle": "Een cirkel vraagt om een snelheid vooruit en een draaisnelheid: wat is v hier? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "straight": "ω is de draaisnelheid en v de snelheid vooruit: welke van de twee is 0? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_spot
    return (quick_spot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In de klassieke cyclus van sense-plan-act maakt een robot eerst een kaart van de wereld, plant daarna elke beweging en voert pas dan het plan uit. Zo'n robot is zo goed als de kaart, en de wereld verandert steeds. Veel robots kunnen voor een groot deel van het werk zonder kaart: een robotstofzuiger botst tegen de poot van een stoel, draait en rijdt verder, en maakt de rand van een kamer schoon door de muren te volgen. **Behavior-based robotics** bouwt een robot uit eenvoudige gedragingen: elk een korte regel van wat de sensoren meten naar wat de motoren doen. Dat is **reactive control**, zonder model van de wereld ertussen. Stapel je een paar van zulke regels in niveaus, met een hoger niveau boven een lager, dan krijg je een robot met zinnig gedrag in een kamer waar de robot nooit eerder was.

    **Een voorbeeld uit het dagelijks leven.** Op de fiets trap je door zonder erbij na te denken. Een kuil in de weg laat je eromheen sturen. Rijdt er vlak voor je een auto de weg op, dan rem je, wat je benen ook aan het doen waren. Remmen gaat boven trappen, en voor niets hiervan is een kaart nodig.
    """)
    return


@app.cell(hide_code=True)
def predict_walls():
    guess_walls = L.guess(
        "walls",
        question="Een robot in een kamer met een doos heeft drie niveaus van gedrag, elk een paar regels code, en geen kaart of plan: rijd rechtdoor, volg een muur rechts, en draai weg van wat dichtbij voor de robot is. Wat doet de robot in 60 s?",
        options={
            "right": "De robot rijdt langs de muren zonder iets te raken",
            "box": "De robot rijdt binnen een paar seconden tegen de doos",
            "spin": "De robot draait steeds weer op de plek, want de drie regels spreken elkaar tegen",
        },
        reveal="**De robot rijdt langs de muren zonder iets te raken.** Rondrijden brengt de robot recht naar de doos. Dichter dan 0,4 m draait ontwijken de robot op de plek naar links; de muur volgen houdt de doos daarna rechts, tot de doos ophoudt en rondrijden de robot naar de muur bovenaan brengt. Vanaf daar volgt de robot de muren, en in 60 s gaat de robot bijna één keer de kamer rond, over 14,0 m. Geen enkele regel zegt dat de robot langs de muren moet rijden: dat komt uit de drie niveaus samen.",
    )
    guess_walls
    return (guess_walls,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        De robot van deze les is rond, 30 cm breed, zo groot als een robotstofzuiger. De robot rijdt in een kamer van 4 bij 3 m met een doos van 50 bij 50 cm, en start op (0,8; 0,8) met koers 0,3 rad. De robot heeft drie afstandssensoren, elk met een kegel: naar links, recht vooruit en naar rechts. De kegel vooruit is 60° breed, de twee aan de zijkant 30°. Elke sensor geeft de kleinste afstand langs 7 stralen, tot 2 m, en de meting `seen` is een dict zoals `{"left": 1.5, "ahead": 1.47, "right": 0.8}`. Tien keer per seconde leest de robot de sensoren en kiest een paar snelheden (v, ω), net als in [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).

        De besturing bestaat uit drie **gedragingen**, op elkaar gestapeld in niveaus:

        - niveau 0, **rondrijden**: stelt altijd voor om met 0,3 m/s rechtdoor te rijden;
        - niveau 1, **de muur volgen**: stelt bij een muur binnen 0,8 m rechts voor om met 0,25 m/s langs de muur te rijden, verder dan 0,45 m naar de muur toe en dichter dan 0,3 m van de muur af;
        - niveau 2, **ontwijken**: stelt bij iets dichter dan 0,4 m voor de robot voor om met 1,5 rad/s op de plek naar links te draaien.

        Elk niveau leest zelf de sensoren en stelt een paar snelheden voor, of heeft niets te zeggen: `None`. Een niveau met een voorstel gaat boven elk niveau eronder: de robot rijdt het voorstel van het hoogste niveau met een voorstel. Dat is de kern van de **subsumption architecture** van Rodney Brooks: een hoger niveau neemt het over van de niveaus eronder. Geen niveau kent een kaart, een plan of de andere niveaus: dit is reactive control, rechtstreeks van de sensoren naar de wielen.

        Hieronder de niveaus, en drie ritten van 60 s: alleen niveau 0, niveau 0 en 2, en alle drie. De kleur van het spoor laat zien welk niveau rijdt; een blauwe stip is een draai op de plek door ontwijken.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        Alleen niveau 0 rijdt na 4,4 s recht tegen de doos. Met niveau 2 erboven draait de robot weg zodra er iets dichter dan 0,4 m voor de robot is, 36 keer in 60 s: de robot kaatst van muur naar muur, over 16,0 m, zonder iets te raken. Met alle drie de niveaus rijdt de muur volgen 79% van de tijd: de robot volgt de doos aan de rechterkant, vindt de muur bovenaan en rijdt langs de muren bijna één keer de kamer rond, over 14,0 m.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **behavior-based robotics** | de besturing van een robot opbouwen uit eenvoudige gedragingen, elk een reactie op de sensoren, in plaats van uit een kaart en een plan | |
        | **reactive control** | besturing rechtstreeks van wat de sensoren nu meten naar de motoren, zonder model van de wereld ertussen | |
        | gedraging | een korte regel van wat de sensoren meten naar een voorstel voor de motoren | `avoid(seen)` |
        | niveau | de plek van een gedraging in de stapel: een hoger niveau gaat boven de niveaus eronder | |
        | **subsumption architecture** | de manier van Rodney Brooks om gedragingen in niveaus te stapelen, met een hoger niveau boven een lager | `subsume(proposals)` |
        | voorstel | het paar snelheden (v, ω) van een niveau voor de robot, of `None` | `(0.0, 1.5)` |
        | `is not None` | `True` als een waarde iets anders is dan `None` | `x is not None` |
        """),
        L.watch_out("Het woord layer betekent in deze course twee dingen. Brooks noemde zulke niveaus layers, en veel teksten over robots doen dat nog steeds. In de lessen over neural networks is een layer één stap van een netwerk. De twee hebben niets met elkaar te maken: deze les zegt niveau."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een robot te besturen met gedragingen in niveaus:

    1. Lees de drie sensoren: elke sensor geeft de kleinste afstand langs de stralen, tot 2 m.
    2. Geef de meting aan elk niveau: elk niveau stelt een paar snelheden (v, ω) voor, of geeft `None` met niets te zeggen.
    3. Ga vanaf niveau 0 omhoog: elk voorstel anders dan `None` vervangt het vorige voorstel. Zo blijft het voorstel van het hoogste niveau met een voorstel over; zonder enig voorstel blijft de robot staan.
    4. Rijd dat paar één stap van Euler van 0,1 s.
    5. Doe dat opnieuw, tien keer per seconde.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel doet drie kleine stukjes van het recept: de meting van de sensor vooruit voor stap 1, één stap van Euler van een draai op de plek voor stap 4, en de test van stap 3 op een lijst voorstellen. Voer de cel uit.
    """)
    return


@app.cell
def example_steps():
    import math

    _rays = [0.52, 0.47, 0.44, 0.43, 0.45, 0.49, 0.56]
    print(min(_rays))

    _x, _y, _heading = 1.87, 1.09, 0.3
    _v, _w = 0.0, 1.5
    _x = _x + _v * math.cos(_heading) * 0.1
    _y = _y + _v * math.sin(_heading) * 0.1
    _heading = _heading + _w * 0.1
    print(_x, _y, round(_heading, 2))

    _proposals = [(0.3, 0.0), None, (0.0, 1.5)]
    print(_proposals[1] is not None, _proposals[2] is not None)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De sensor vooruit meet de kleinste van de zeven stralen: 0,43 m. Een draai op de plek met v = 0 en ω = 1,5 rad/s verandert x en y niet, en draait de koers in één stap 0,15 rad verder: van 0,3 naar 0,45 rad. Van de drie voorstellen heeft niveau 1 niets te zeggen: `is not None` geeft `False` voor niveau 1, en `True` voor niveau 2.

    Hieronder de rit met alle drie de niveaus, van de start tot 60 s: het spoor in de kleur van het niveau dat de robot reed, de robot in de kleur van het niveau dat nu rijdt, en de kegels van de drie sensoren, elk zo ver als de sensor meet. Eronder wat de sensoren meten en welk niveau wint. Sleep de schuif.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Tijd (s)", lambda _v: C.time_frame(_v, L.lang), start=0.0,
                             values=list(C.TIMES), role="",
                             task="Zoek een paar momenten waarop ontwijken de robot draait: wat meet de sensor vooruit dan?")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij de start is een muur 0,80 m naar rechts, net binnen bereik van de muur volgen: dat niveau stuurt een tiende seconde naar de muur toe, en daarna rijdt rondrijden recht naar de doos. Op 3,7 s neemt ontwijken het over, 0,37 m van de doos, en draait de robot op de plek naar links. De muur volgen houdt de doos daarna rechts, langs de linkerkant van de doos, tot de doos op 6,7 s ophoudt en rondrijden doorrijdt naar de muur bovenaan. Vanaf 9,8 s rijdt de muur volgen langs de muren van de kamer. In elke hoek draait ontwijken de robot een paar keer naar links, en in 60 s gaat de robot bijna één keer de kamer rond. De muur volgen rijdt 79% van de tijd, rondrijden 12% en ontwijken 9%.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_avoid():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Ontwijken

        `avoid(seen)` is niveau 2. De functie krijgt `seen`, een dict met wat de drie sensoren meten, in meters: `seen["left"]`, `seen["ahead"]` en `seen["right"]`. Bij iets dichter dan `NEAR` = 0,4 m voor de robot moet de functie voorstellen om met `TURN` = 1,5 rad/s op de plek naar links te draaien: een paar (v, ω) zonder snelheid vooruit. Anders heeft de functie niets te zeggen, en geeft de laatste regel `None`. Vervang de twee keer `...`: de test, en het paar. De check roept `avoid({"left": 1.5, "ahead": 0.35, "right": 0.6})` aan en probeert vijf andere metingen. Het plaatje laat jouw `avoid` de robot 60 s lang besturen, boven `wander` van de course.
        """),
        L.task("Vul de twee keer `...` in, zodat `avoid` de robot wegdraait van wat dichtbij voor de robot is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_avoid():
    box_avoid = L.code_box("avoid", lines=10)
    box_avoid
    return (box_avoid,)


@app.cell(hide_code=True)
def check_avoid(box_avoid):
    result_avoid = L.check("avoid", box_avoid.value)
    result_avoid
    return (result_avoid,)


@app.cell(hide_code=True)
def hints_avoid():
    L.hints(
        "avoid",
        [
            "Welke van de drie metingen in `seen` zegt hoe dichtbij iets voor de robot is, en met welk getal vergelijk je de meting?",
            "De test vergelijkt `seen[\"ahead\"]` met `NEAR`. Op de plek draaien is een paar met snelheid 0 en draaisnelheid `TURN`: positief, en daarmee naar links.",
            "`if seen[\"ahead\"] < NEAR:` en `return ___`",
        ],
        why="`if seen[\"ahead\"] < NEAR:` en `return (0.0, TURN)`: 0,35 m voor de robot is dichter dan 0,4 m, en `avoid` stelt voor om met 1,5 rad/s op de plek naar links te draaien. Met 1,2 m voor de robot geeft `avoid` `None`, en komt een lager niveau aan de beurt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_subsume():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Subsume

        `subsume(proposals)` krijgt de voorstellen `proposals` van de niveaus in een lijst, van niveau 0 vooraan tot het hoogste niveau achteraan: een paar (v, ω) van een niveau met een voorstel, `None` van een niveau met niets te zeggen. De functie moet de `action` geven: het paar voor de robot, het voorstel van het hoogste niveau met een voorstel. `action` begint als `(0.0, 0.0)`, stilstaan, voor als geen enkel niveau iets voorstelt, en de loop `for proposal in proposals` gaat de niveaus één voor één omhoog. Vervang de twee keer `...`: de test of `proposal` niet `None` is, en wat `action` dan wordt. De check roept `subsume([(0.3, 0.0), (0.25, -0.4), (0.0, 1.5)])` aan en probeert acht andere lijsten. Het plaatje laat de robot 60 s rijden met de drie niveaus van de course en jouw `subsume`.
        """),
        L.task("Vul de twee keer `...` in, zodat `subsume` het voorstel van het hoogste niveau met een voorstel geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_subsume():
    box_subsume = L.code_box("subsume", lines=8)
    box_subsume
    return (box_subsume,)


@app.cell(hide_code=True)
def check_subsume(box_subsume):
    result_subsume = L.check("subsume", box_subsume.value)
    result_subsume
    return (result_subsume,)


@app.cell(hide_code=True)
def hints_subsume():
    L.hints(
        "subsume",
        [
            "Stap 3 van het recept, en het derde stukje van het uitgewerkte voorbeeld: wat gaf `is not None` voor een paar, en wat voor `None`?",
            "De loop gaat vanaf niveau 0 omhoog. Een `proposal` anders dan `None` wordt de `action`; een hoger niveau met een voorstel vervangt de `action` later in de loop weer.",
            "`if proposal is not None:` en `action = ___`",
        ],
        why="`if proposal is not None:` en `action = proposal`: het laatste voorstel anders dan `None` is het voorstel van het hoogste niveau met een voorstel. Voor `[(0.3, 0.0), (0.25, -0.4), (0.0, 1.5)]` wint ontwijken: `(0.0, 1.5)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_follow():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De muur volgen

        `follow_wall(seen)` is niveau 1: met de meting `seen` houdt de functie een muur rechts van de robot, met `SPEED` = 0,25 m/s, tussen `CLOSE` = 0,3 m en `WIDE` = 0,45 m van de muur. `right` is wat de sensor rechts meet. Verder dan `FAR` = 0,8 m heeft het niveau geen muur om te volgen, en niets te zeggen. Verder dan `WIDE` stuurt het niveau naar rechts, naar de muur toe; dichter dan `CLOSE` stuurt het niveau naar links, van de muur af; allebei met `BEND` = 0,4 rad/s. Een positieve draaisnelheid draait de robot naar links. Daartussen rijdt de robot rechtdoor: `(SPEED, 0.0)`. Vervang de drie keer `...`. De check roept `follow_wall({"left": 2.0, "ahead": 1.1, "right": 0.6})` aan en probeert zeven andere metingen. Het plaatje laat de robot 60 s rijden met jouw `follow_wall` tussen `wander` en `avoid` van de course.
        """),
        L.task("Vul de drie keer `...` in, zodat `follow_wall` een muur rechts houdt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_follow():
    box_follow = L.code_box("follow_wall", lines=18)
    box_follow
    return (box_follow,)


@app.cell(hide_code=True)
def check_follow(box_follow):
    result_follow = L.check("follow_wall", box_follow.value)
    result_follow
    return (result_follow,)


@app.cell(hide_code=True)
def hints_follow():
    L.hints(
        "follow_wall",
        [
            "Welk niveau mag rijden als `follow_wall` niets te zeggen heeft? Wat geeft een niveau met niets te zeggen?",
            "Ver van elke muur geeft het niveau `None`. Naar rechts sturen gaat met een negatieve draaisnelheid: `-BEND`, naar de muur toe. Naar links sturen gaat met `BEND`, van de muur af.",
            "`return None`, `return (SPEED, -BEND)` en `return (SPEED, ___)`",
        ],
        why="`return None`, `return (SPEED, -BEND)` en `return (SPEED, BEND)`: 0,6 m van de muur is verder dan 0,45 m, en de robot stuurt met 0,25 m/s naar rechts, naar de muur toe. Ver van elke muur laat `None` rondrijden aan het stuur.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_order():
    mo.md(r"""
    ### Oefening 4. Twee niveaus omwisselen
    """)
    return


@app.cell(hide_code=True)
def choice_order_cell():
    choice_order = L.choice(
        "order",
        question="In de robot van de course is `avoid` niveau 2 en `follow_wall` niveau 1. Wat gebeurt er als je de twee omwisselt, zodat `follow_wall` het hoogste niveau is?",
        options={
            "right": "De robot rijdt tegen een muur",
            "same": "Niets verandert, want de twee niveaus stellen nooit op hetzelfde moment iets voor",
            "stop": "De robot stopt voor de eerste muur",
        },
        correct="right",
        why={
            "right": "Bij een muur schuin voor de robot is de muur tegelijk voor en rechts van de robot. De muur volgen stelt dan voor om langs de muur te rijden, en wint als hoogste niveau van ontwijken: de robot draait nooit weg, en botst na 11,3 s tegen de muur bovenaan.",
            "same": "Welke niveaus stellen iets voor bij een muur tegelijk voor en rechts van de robot?",
            "stop": "Welk niveau zou de robot laten stilstaan, en welk niveau wint naast een muur?",
        },
    )
    choice_order
    return (choice_order,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1986 beschreef Rodney Brooks van MIT de subsumption architecture in een tijdschrift van IEEE over robotica en automatisering. In plaats van één programma voor meten, plannen en dan handelen kreeg een robot niveaus van eenvoudige gedragingen, elk rechtstreeks verbonden met de sensoren en de motoren. Elk nieuw niveau kwam bovenop een werkende robot, en kon het overnemen van de niveaus eronder. Brooks bouwde eind jaren tachtig bij MIT de robot Allen, met sonar als afstandssensor en odometrie aan boord. Het laagste niveau van Allen vermeed contact met voorwerpen, het volgende niveau zwierf doelloos rond zonder obstakels te raken, en het derde verkende de omgeving: anders dan in deze les zat ontwijken daar onderaan. Uit hetzelfde lab kwam Genghis, een robot met zes poten: Genghis liep met niveaus zoals opstaan, een eenvoudige gang, een poot optillen en gestuurd rondsluipen. In 2002 vroegen Joseph Jones en Philip Mass voor iRobot een patent aan op een stofzuigrobot volgens behavior-based robotics: een arbiter kiest welk gedrag de besturing krijgt, met onder meer spiraalsgewijs over één plek rijden, een muur volgen en van obstakels afketsen.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) maten sensoren de wereld rond een robot, en in [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) bracht een paar snelheden de pose verder. Hier maakten drie gedragingen van een meting elk rechtstreeks een paar snelheden, en in niveaus op elkaar gestapeld brachten de drie een robot langs de muren van een kamer, zonder kaart en zonder plan. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *State machines en behavior trees: hoe een robot de volgende taak kiest*, wisselt een robot tussen hele taken, zoals schoonmaken en terugrijden naar het laadstation.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_order, result_avoid, result_follow, result_subsume):
    L.wrap_up(result_avoid, result_subsume, result_follow, choice_order)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
