# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-actuators. Route: course/route/lessen/robotica.yaml. Checks, de tandwielen, de arm, de overbrengingen en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-actuators", "nl")
    C = L.checks   # de tandwielen, de arm van de slider, de overbrengingen, geared en pick_ratio van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ticks():
    quick_ticks = L.choice(
        "quick-ticks",
        question="Een wielencoder telt 360 ticks per omwenteling van het wiel, en de teller staat op 90. Hoe ver is het wiel gedraaid?",
        options={
            "right": "Een kwart omwenteling",
            "ninety": "90 omwentelingen, want de encoder telt één tick voor elke hele omwenteling van het wiel",
            "half": "Een halve omwenteling",
        },
        correct="right",
        why={
            "right": "90 van de 360 ticks is 90 / 360 = 0,25 omwenteling: een kwart. Bij een wiel met een straal van 5 cm rolt de robot daarmee 7,9 cm.",
            "ninety": "Eén tick is een klein stukje van een omwenteling: hoeveel ticks gaan er in één hele omwenteling? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
            "half": "Een halve omwenteling is 180 ticks: welk deel van 360 is 90? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
        },
    )
    quick_ticks
    return (quick_ticks,)


@app.cell(hide_code=True)
def quick_check_outside():
    quick_outside = L.choice(
        "quick-outside",
        question="Welke van deze sensoren is een exteroceptieve sensor?",
        options={
            "right": "Een lidar",
            "gyro": "Een gyroscoop, want de gyroscoop meet hoe snel de robot draait in de ruimte eromheen",
            "encoder": "Een wielencoder",
        },
        correct="right",
        why={
            "right": "Een lidar meet de afstand tot de muren en de dingen rond de robot: de wereld buiten de robot.",
            "gyro": "De gyroscoop draait mee met de robot: meet de gyroscoop de robot zelf, of iets daarbuiten? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
            "encoder": "Een wielencoder telt hoe ver een wiel van de robot is gedraaid: is dat de robot zelf, of de wereld? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
        },
    )
    quick_outside
    return (quick_outside,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) kreeg de robot zintuigen. Waarnemen is één kant van de cyclus van sense-plan-act; de andere kant is handelen. Een robotarm in een fabriek tilt een doos op, een robotstofzuiger laat de wielen draaien, een robothand sluit zich om een aardbei: telkens maakt een actuator van een opdracht een beweging. Een elektromotor draait duizenden keren per minuut en duwt zwak, en een gewricht moet langzaam draaien en een zware last houden. In deze les zie je wat een overbrenging daaraan doet, reken je uit met welke overbrenging een motor een last houdt, sorteer je voorwerpen naar de grijper met de beste pasvorm, en kies je de actuator voor een robotpoot.

    **Een voorbeeld uit het dagelijks leven.** Op een fiets maakt de lichtste versnelling een steile helling makkelijk: je trapt snel, en het wiel draait langzaam met veel kracht. In de zwaarste versnelling brengt elke omwenteling van de trappers je ver, en wegrijden kost veel moeite.
    """)
    return


@app.cell(hide_code=True)
def predict_spin():
    guess_spin = L.guess(
        "spin",
        question="Een motor draait 3000 omw/min (omwentelingen per minuut) met een koppel van 0,5 N·m: zo hard draait de motor. De motor drijft een gewricht aan via een overbrenging van 50:1. Zonder wrijving: wat krijgt het gewricht?",
        options={
            "right": "60 omw/min en 25 N·m",
            "same": "3000 omw/min en 25 N·m, want een overbrenging verhoogt alleen het koppel en verandert de snelheid niet",
            "fast": "150000 omw/min en 0,01 N·m",
        },
        reveal="**60 omw/min en 25 N·m.** Een overbrenging van 50:1 laat het gewricht één keer draaien bij elke 50 omwentelingen van de motor: 3000 / 50 = 60 omw/min. Het gewricht levert snelheid in en wint koppel: 0,5 · 50 = 25 N·m. Een overbrenging kan niet van allebei meer geven: de overbrenging ruilt het een voor het ander. In een echte overbrenging kost wrijving tussen de tanden een deel van het koppel, vaak een tiende of meer.",
    )
    guess_spin
    return (guess_spin,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Het **koppel** zegt hoe hard iets draait. Duw tegen een deur vlak bij de scharnieren en de deur beweegt amper; duw even hard bij de klink en de deur zwaait open. Dezelfde kracht doet meer op grotere afstand van de as: koppel is de kracht keer de afstand tot de as, in newtonmeter, N·m. De zwaartekracht trekt aan elke kilogram met een kracht van 9,81 newton. Een doos van 2 kg aan het eind van een arm van 0,5 m trekt met 2 · 9,81 = 19,62 N, en draait de arm omlaag met 19,62 · 0,5 = 9,81 N·m. Om de doos recht te houden moet het gewricht met minstens dat koppel terugduwen.

        Een elektromotor draait snel, vaak duizenden omwentelingen per minuut (omw/min), met weinig koppel. Een overbrenging helpt: een klein tandwiel op de motor drijft een groter tandwiel op het gewricht aan. De **overbrengingsverhouding** zegt hoe vaak de motor ronddraait voor één omwenteling van het gewricht. Bij een overbrengingsverhouding van n:1 draait het gewricht n keer zo langzaam, met n keer het koppel. Kortweg heet dat een overbrenging van n:1. Wrijving tussen de tanden kost een deel van het koppel: in deze les 10%, en 0,9 komt erdoor. Hieronder een overbrenging van 3:1.
        """),
        mo.Html(C.gears_html(L.lang)),
        mo.md(r"""
        Een grote overbrengingsverhouding heeft een prijs. Het gewricht wordt langzamer, en ook stijf: een duw tegen de arm kan de motor niet terugdraaien, en een stoot gaat recht in de tanden van de tandwielen. Robots gebruiken verschillende soorten actuatoren:

        | Actuator | Hoe het werkt | Goed in | Te vinden in |
        |---|---|---|---|
        | elektromotor met overbrenging | een motor draait, en tandwielen maken de beweging langzaam en sterk | precies, goedkoop, makkelijk te sturen | de meeste robotarmen, robotstofzuigers |
        | hydraulisch | olie onder hoge druk duwt een zuiger | grote kracht uit een klein onderdeel | graafmachines, de Unimate van 1961, Atlas tot 2024 |
        | pneumatisch | lucht onder druk duwt een zuiger of vult een zachte vinger | snel, goedkoop, zacht | grijpers, zuignappen, zachte robots |
        | series elastic actuator | een motor met overbrenging, en een veer tussen de overbrenging en de last | meet kracht, vangt stoten zacht op | robotarmen naast mensen, lopende robots |
        | quasi-direct drive | een grote motor met een kleine overbrengingsverhouding, 10:1 of minder | laat zich terugduwen, voelt de grond | robothonden, springende robots |

        Een **series elastic actuator** zet een veer tussen de overbrenging en de last. De rek van de veer geeft aan hoe hard het gewricht duwt, en de veer vangt een stoot op: handig voor een robotarm naast mensen. Een **quasi-direct drive** werkt andersom: een grote motor met een kleine overbrengingsverhouding. Een duw tegen het gewricht draait de motor terug, en de stroom door de motor geeft aan hoe hard de duw was. Een robot op poten landt op zulke poten en voelt de grond erdoorheen.

        Aan het eind van een arm zit een **grijper**, de hand van de robot. Twee harde vingers sluiten om iets kleins en stevigs, zoals een bout. Een zuignap zuigt de lucht onder zich weg en houdt zich vast aan een vlakke, gladde kant, zoals de bovenkant van een doos. Zachte vingers van siliconen, gebogen door luchtdruk, sluiten zacht om een aardbei of een broodje. Een hand met vijf vingers kan veel meer, en is veel lastiger te bouwen en te sturen.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **koppel** | hoe hard iets draait: een kracht keer de afstand tot de as, in newtonmeter (N·m) | `torque` |
        | **overbrengingsverhouding** | hoe vaak de motor ronddraait voor één omwenteling van het gewricht; n:1 maakt het gewricht n keer zo langzaam en n keer zo sterk | `ratio` |
        | **grijper** | de hand aan het eind van een robotarm, zoals twee vingers, een zuignap of zachte vingers | |
        | **series elastic actuator** | een motor met overbrenging en een veer tussen de overbrenging en de last; de veer meet kracht en vangt stoten op | |
        | **quasi-direct drive** | een actuator met een grote motor en een kleine overbrengingsverhouding; een duw tegen het gewricht draait de motor terug | |
        """),
        L.watch_out("Koppel is geen kracht. Een kracht is in newton (N); een koppel is een kracht keer een afstand, in newtonmeter (N·m). Dezelfde doos vraagt twee keer zoveel koppel aan het eind van een twee keer zo lange arm."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kies je een overbrenging voor een gewricht:

    1. Reken het koppel voor de last uit: massa · 9,81 · de afstand tot het gewricht.
    2. Zoek de snelheid en het koppel van de motor op.
    3. Bij een overbrenging van n:1 draait het gewricht n keer zo langzaam als de motor, met koppel · n · 0,9.
    4. Neem de kleinste overbrenging met minstens het koppel van stap 1: elke grotere overbrenging maakt het gewricht alleen langzamer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een doos van 2 kg aan het eind van een arm van 0,5 m, en de motor van hierboven, 3000 omw/min en 0,5 N·m, achter een overbrenging van 10:1. De cel doet eerst stap 1 van het recept en daarna stap 3, en rondt af op twee decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_gearbox():
    _mass = 2.0
    _arm = 0.5
    print(round(_mass * 9.81 * _arm, 2))

    _motor_rpm = 3000
    _motor_torque = 0.5
    _ratio = 10
    print(_motor_rpm / _ratio, round(_motor_torque * _ratio * 0.9, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De last vraagt 9,81 N·m, en achter 10:1 krijgt het gewricht 4,5 N·m, minder dan de helft. De arm zakt door. Snel draait de arm wel: 300 omw/min, vijf omwentelingen per seconde.

    Het plaatje hieronder toont dezelfde arm, doos en motor, met het koppel op het gewricht als balk en het koppel voor de last als gestreepte lijn. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_ratio_cell():
    explore_ratio = L.explore("ratio", "overbrenging", lambda r: C.arm_frame(r, L.lang), start=10,
                              values=list(C.SLIDER_RATIOS), role="",
                              task="Zoek de kleinste overbrenging waarbij de arm de doos recht houdt.")
    explore_ratio
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 20:1 krijgt het gewricht 9 N·m, net te weinig voor de nodige 9,81. Vanaf 30:1 houdt de arm de doos: 13,5 N·m, bij 100 omw/min. Bij 100:1 houdt de arm de doos ruim, bij 30 omw/min: meer dan drie keer zo langzaam. Stap 4 van het recept kiest 30:1. Zonder wrijving zou 20:1 10 N·m geven en net genoeg zijn: de verloren 10% beslist.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_geared():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Door een overbrenging

        `geared(rpm, torque, ratio)` krijgt de snelheid van een motor in omw/min, het koppel in N·m en de overbrenging, en moet de snelheid en het koppel op het gewricht teruggeven. Het vak kent `EFFICIENCY`, 0,9: het deel van het koppel dat door de tandwielen komt. Vervang de twee keer `...`: `joint_rpm` en `joint_torque`. De functie geeft allebei terug met `return joint_rpm, joint_torque`. De check roept `geared(3000, 0.5, 50)` aan, en probeert vijf andere motoren en overbrengingen, waaronder een overbrenging van 1 en een stilstaande motor. Het plaatje tekent je koppel op het gewricht bij overbrengingen van 1 tot 100.
        """),
        L.task("Vul de twee keer `...` in, zodat `geared` de snelheid en het koppel op het gewricht geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_geared():
    box_geared = L.code_box("geared", lines=6)
    box_geared
    return (box_geared,)


@app.cell(hide_code=True)
def check_geared(box_geared):
    result_geared = L.check("geared", box_geared.value)
    result_geared
    return (result_geared,)


@app.cell(hide_code=True)
def hints_geared():
    L.hints(
        "geared",
        [
            "Stap 3 van het recept: een overbrenging van 50:1 maakt het gewricht 50 keer zo langzaam. Wat doet de overbrenging met het koppel?",
            "Deel `rpm` door `ratio` voor de snelheid. Vermenigvuldig `torque` met `ratio`, en dan met `EFFICIENCY` voor de wrijving.",
            "`joint_rpm = rpm / ratio` en `joint_torque = torque * ratio * ___`",
        ],
        why="`rpm / ratio` maakt het gewricht `ratio` keer zo langzaam, en `torque * ratio * EFFICIENCY` maakt het gewricht `ratio` keer zo sterk, min de 10% aan wrijving. Bij 3000 omw/min en 0,5 N·m achter 50:1 is dat 60 omw/min en 22,5 N·m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ratio():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De kleinste overbrenging met genoeg koppel

        `pick_ratio(mass, arm, motor_torque)` krijgt een last van `mass` kg aan het eind van een arm van `arm` m en een motor met een koppel van `motor_torque` N·m, en moet de kleinste overbrenging teruggeven waarmee de arm de last recht houdt. Het vak kent `G`, 9,81, `EFFICIENCY`, 0,9, en `RATIOS`, de overbrengingen om uit te kiezen, de kleinste eerst: 5, 10, 20, 30, 50 en 100. Vervang de twee keer `...`: `needed`, het koppel voor de last, en de toets in de `if`: geeft deze `ratio` genoeg koppel op het gewricht? Met `return None` eindigt de functie als geen enkele overbrenging genoeg is. De check roept `pick_ratio(2.0, 0.5, 0.5)` aan, de arm van de slider, en probeert vijf andere lasten en motoren, waaronder een last te zwaar voor elke overbrenging. Het plaatje tekent het koppel van elke overbrenging in `RATIOS` en markeert de keuze van je functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `pick_ratio` de kleinste overbrenging voor de last geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ratio():
    box_ratio = L.code_box("ratio", lines=9)
    box_ratio
    return (box_ratio,)


@app.cell(hide_code=True)
def check_ratio(box_ratio):
    result_ratio = L.check("ratio", box_ratio.value)
    result_ratio
    return (result_ratio,)


@app.cell(hide_code=True)
def hints_ratio():
    L.hints(
        "ratio",
        [
            "Stap 1 van het recept geeft `needed`. In de loop stap 3 en 4: welk koppel krijgt het gewricht met deze `ratio`, en is dat genoeg?",
            "`needed` is `mass` keer `G` keer `arm`. Vergelijk in de `if` `motor_torque * ratio * EFFICIENCY` met `needed`: minstens evenveel is genoeg.",
            "`needed = mass * G * arm` en `if motor_torque * ratio * EFFICIENCY >= ___:`",
        ],
        why="`mass * G * arm` is het koppel voor de last, 9,81 N·m voor 2 kg op 0,5 m. `RATIOS` loopt van klein naar groot, en de eerste `ratio` met `motor_torque * ratio * EFFICIENCY >= needed` is de kleinste overbrenging voor de last: 30:1, met 13,5 N·m. Is geen enkele genoeg, dan eindigt de loop en geeft de functie `None`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_grippers():
    mo.md(r"""
    ### Oefening 3. Een grijper voor elk voorwerp

    Geef elk voorwerp de grijper met de beste pasvorm. Vraag bij elk voorwerp: heeft het een vlakke, gladde kant voor een zuignap? En wat doet een harde kneep ermee?
    """)
    return


@app.cell(hide_code=True)
def exercise_grippers():
    sort_grippers = L.sort("grippers")
    sort_grippers
    return (sort_grippers,)


@app.cell(hide_code=True)
def check_grippers(sort_grippers):
    result_grippers = L.check("grippers", sort_grippers)
    result_grippers
    return (result_grippers,)


@app.cell(hide_code=True)
def hints_grippers():
    L.hints(
        "grippers",
        [
            "Stel bij elk voorwerp twee vragen: heeft het een vlakke, gladde kant voor een zuignap? En wat gebeurt er als harde vingers erin knijpen?",
            "De doos, de glasplaat en de envelop hebben een vlakke, gladde kant. De aardbei, het broodje en de perzik raken beschadigd door een harde kneep.",
            "De zuignap krijgt de doos, de glasplaat en de envelop; zachte vingers krijgen de aardbei, het broodje en de ___. Wat blijft er over voor twee harde vingers?",
        ],
        why="**Een zuignap:** de kartonnen doos, de glasplaat, de envelop. **Twee harde vingers:** de bout, de reageerbuis, de schroevendraaier. **Zachte vingers:** de aardbei, het broodje, de perzik. De glasplaat is te breed voor vingers en de envelop te dun, en de bout en de reageerbuis zijn te klein en te rond voor een zuignap.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_leg():
    mo.md(r"""
    ### Oefening 4. Een poot om op te landen
    """)
    return


@app.cell(hide_code=True)
def choice_leg_cell():
    choice_leg = L.choice(
        "leg",
        question="Een lopende robot landt bij elke stap op de poten, en de grond duwt hard terug. Welke actuator past het best in de knieën?",
        options={
            "right": "Een grote motor met een kleine overbrenging",
            "high": "Een kleine motor met een overbrenging van 100:1, want een hoge overbrenging geeft het meeste koppel",
            "rigid": "Elke motor, als de poot maar zo stijf mogelijk is en nooit meegeeft",
        },
        correct="right",
        why={
            "right": "Een grote motor geeft genoeg koppel met een kleine overbrenging, 10:1 of minder: een quasi-direct drive. De landing duwt het gewricht terug, de motor geeft een beetje mee, net als je eigen knie, en de stroom door de motor vertelt de robot hoe hard de landing was. Achter 100:1 zou de stoot recht in de tandwielen gaan.",
            "high": "100:1 geeft koppel genoeg, maar kan de grond zo'n gewricht terugduwen bij het neerkomen van de voet? Waar gaat de stoot heen?",
            "rigid": "Een stijve poot vangt de hele stoot in één keer op: wat doet dat met de tandwielen, en met de robot?",
        },
    )
    choice_leg
    return (choice_leg,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1961 ging de robotarm Unimate aan het werk in een fabriek van General Motors in New Jersey, waar de arm hete metalen onderdelen uit een gietmachine haalde; hydrauliek bewoog de arm. In 1995 beschreven Gill Pratt en Matthew Williamson van MIT de series elastic actuator: een veer tussen de motor en de last, zodat de robot de eigen kracht kan meten en een stoot kan opvangen. In 2015 won een team van de TU Berlin de Amazon Picking Challenge, een wedstrijd waarin robots spullen uit magazijnstellingen pakten, met een zuignap aan een robotarm. In april 2024 nam Boston Dynamics afscheid van de hydraulische robot Atlas en toonde een nieuwe Atlas, alleen aangedreven door elektromotoren.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) kreeg de robot zintuigen; in deze les kreeg de robot spieren en handen. Waarnemen en handelen zijn de twee kanten van de cyclus van sense-plan-act. Het domein *Robotica en embodied AI* bouwt op allebei: de motoren van twee wielen laten een robot rijden, de encoders tellen hoe ver elk wiel draaide, en een regelaar vergelijkt dat met de plek waar de robot hoort te zijn en stuurt de motoren opnieuw. De volgende les keert terug naar de sensoren: in *Twee sensoren met ruis weten meer dan één: sensor fusion* vertellen twee sensoren samen meer dan elk apart.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_leg, result_geared, result_grippers, result_ratio):
    L.wrap_up(result_geared, result_ratio, result_grippers, choice_leg)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
