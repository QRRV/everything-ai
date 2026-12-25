# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-robots-everywhere. Route: course/route/lessen/robotica.yaml. Checks, the room, the two robots, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robots-everywhere", "nl")
    C = L.checks   # the room, the robot in lanes and the bouncing robot, BOUNCE and SHARES, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl) en [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_slowest():
    quick_slowest = L.choice(
        "quick-slowest",
        question="Een lijn heeft drie robotcellen met cyclustijden van 30, 45 en 40 s. Hoeveel onderdelen maakt de lijn per uur?",
        options={
            "right": "80",
            "fastest": "120: 3600 / 30, de snelste cel",
            "sum": "31: 3600 / 115, de drie bij elkaar",
        },
        correct="right",
        why={
            "right": "Het tempo komt van de traagste cel van 45 s: 3600 / 45 = 80. In deze les gaan robots de fabriek uit, en wordt de vraag hoeveel werk een robot in huis of op het land af krijgt.",
            "fastest": "Bepaalt de snelste cel het tempo, of wacht de snelste cel op de andere cellen? Zie [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl).",
            "sum": "Elke cel werkt tegelijk aan een eigen onderdeel: komt er dan pas elke 115 s een onderdeel uit? Zie [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl).",
        },
    )
    quick_slowest
    return (quick_slowest,)


@app.cell(hide_code=True)
def quick_check_wheels():
    quick_wheels = L.choice(
        "quick-wheels",
        question="Een robot met twee aangedreven wielen draait beide wielen met 0,2 m/s, dezelfde kant op. Wat doet de robot?",
        options={
            "right": "Rijdt rechtuit met 0,2 m/s",
            "spot": "Draait op de plek, want beide wielen draaien",
            "sum": "Rijdt rechtuit met 0,4 m/s, de twee bij elkaar",
        },
        correct="right",
        why={
            "right": "De snelheid is het gemiddelde van de twee wielen, 0,2 m/s, en de robot draait zo snel als het verschil: 0. In deze les rijdt een stofzuigrobot zo rechtuit tot de robot tegen een muur botst.",
            "spot": "Om op de plek te draaien gaan de wielen elk een andere kant op: wat zegt het verschil hier? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "sum": "Is de snelheid van de robot de som van de twee wielen, of het gemiddelde? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_wheels
    return (quick_wheels,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Robots werken ook buiten fabrieken en magazijnen. In 2025 kochten bedrijven bijna 250.000 robots voor professioneel werk buiten de fabriek, bijna de helft om goederen te vervoeren, en kochten mensen bijna 34,2 miljoen robots voor in huis, vooral stofzuigrobots. Chirurgen deden dat jaar ongeveer 3,1 miljoen operaties met een robot. In deze les bekijk je robots in ziekenhuizen, op boerderijen en in huis, zie je waarom een akker of een huis moeilijker is voor een robot dan een fabriek, en vergelijk je twee stofzuigrobots: een robot in banen en een willekeurig botsende robot.

    **Een voorbeeld uit het dagelijks leven.** Als je een gazon maait, duw je de maaier in rechte banen heen en weer, elke baan naast de vorige. Niemand maait door willekeurig rond te lopen: sommige stroken maai je dan drie keer, en andere sla je over. Een willekeurig botsende stofzuigrobot doet precies dat, en krijgt de vloer toch schoon; alleen kost het meer tijd.
    """)
    return


@app.cell(hide_code=True)
def predict_bounce():
    guess_bounce = L.guess(
        "bounce",
        question="Een kamer heeft 80 cellen. Een robot in banen doet alle 80 in 80 stappen. Een willekeurig botsende robot rijdt ook 80 stappen. Welk deel van de vloer heeft deze robot gedaan?",
        options={
            "right": "Ongeveer twee derde",
            "all": "Alles, want de robot reed net zo ver als de robot in banen",
            "tenth": "Ongeveer een tiende",
        },
        reveal="**Ongeveer twee derde.** In de simulatie van deze les heeft de botsende robot na 80 stappen 52 van de 80 cellen gedaan, 65%: over sommige cellen rijdt de robot twee of drie keer, en andere mist de robot. Voor 90% zijn 165 stappen nodig, en voor de laatste cel 377.",
    )
    guess_bounce
    return (guess_bounce,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Robots in ziekenhuizen.** Een **operatierobot** houdt de instrumenten vast bij een operatie, terwijl een chirurg de robot bestuurt vanaf een console een paar meter verderop. De robot volgt de bewegingen van de handen van de chirurg, maar kleiner: bij een schaal van 3:1 beweegt 3 cm hand het instrument 1 cm, door kleine sneetjes in de huid. Ook filtert de robot de snelle trilling van elke hand eruit. De robot beslist zelf niets; de chirurg beslist. Eind 2025 hadden ziekenhuizen 11.106 da Vinci-robots van Intuitive Surgical, en chirurgen deden er dat jaar ongeveer 3,1 miljoen operaties mee. In onderzoek doen robots nu een deel van een operatie zelf: in 2025 deed een robot met de naam SRT-H zelfstandig het deel van een galblaasoperatie met klemmen en knippen, bij acht galblazen van varkens buiten het lichaam. Andere robots in ziekenhuizen rijden karren met medicijnen, maaltijden en wasgoed door de gangen.
        """),
        mo.Html(C.surgery_html(L.lang)),
        mo.md(r"""
        **Robots op het land.** Een **veldrobot** werkt buiten of in een stal: in modder, regen en wisselend zonlicht, tussen planten waarvan er geen twee hetzelfde zijn. Melkrobots zijn het grote succes: de eerste gingen in 1992 naar Nederlandse boerderijen, en in 2022 melkten bijna 5000 van de ruim 15.000 Nederlandse melkveebedrijven met robots. De koe loopt de robot in wanneer de koe wil, ongeveer 2,5 tot 3 keer per dag. Fruit plukken is veel moeilijker. In 2018 plukte de robot SWEEPER paprika's in een Nederlandse kas: 61% van de paprika's als de planten op maat van de robot gekweekt waren, met 24 s per paprika, en 18% in een gewas zoals telers het meestal kweken.

        **Robots in huis en elders.** Een **servicerobot** is een robot voor nuttig werk voor mensen of voor apparatuur, thuis of op het werk: de robot maakt schoon, draagt, wijst de weg of inspecteert. In 2018 liep de vierpotige robot ANYmal inspectierondes op een platform van TenneT op de Noordzee. De stofzuigrobot is de servicerobot in de meeste huizen. De eerste stofzuigrobots reden rechtuit tot een botsing, en draaiden dan naar een nieuwe, willekeurige richting: zo werkten de Trilobite van 2001 en de Roomba van 2002. Sinds de Roomba 980 van 2015 maken de betere een kaart van de kamer met een camera en rijden in banen.

        **Een hele vloer.** Verdeel de vloer in cellen zo breed als de robot, en schrijf na elke stap op in welke cel de robot is. Het gedane deel is het aantal verschillende cellen waar de robot geweest is, gedeeld door alle cellen van de kamer. In banen komt elke stap op een nieuwe cel, tot de vloer klaar is. Bij willekeurig botsen komen steeds meer stappen op cellen waar de robot al geweest is: het deel stijgt eerst snel, en daarna steeds langzamer.
        """),
        mo.Html(C.rooms_html(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **operatierobot** | een robot met de instrumenten van een operatie in handen, bestuurd door een chirurg vanaf een console; de robot maakt de handbewegingen kleiner en filtert de trilling eruit | — |
        | **veldrobot** | een robot voor werk buiten of in een stal, op plekken niet gebouwd voor robots, zoals akkers, kassen en boerderijen | — |
        | **servicerobot** | een robot voor nuttig werk voor mensen of apparatuur, thuis of op het werk: schoonmaken, dragen, de weg wijzen of inspecteren | `lanes` |
        """),
        L.watch_out("Banen werken alleen als de robot de eigen plek kent. Zonder kaart raakt een robot na een paar rijen uit de baan; willekeurig botsen vraagt alleen een bumper, en doet uiteindelijk toch de hele vloer."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vergelijk je hoe robots een vloer doen:

    1. Verdeel de vloer in cellen zo breed als de robot: hier 10 bij 8 cellen, elk 30 cm.
    2. Schrijf de route van de robot op: de cel `(x, y)` na elke stap, met `(0, 0)` de hoek waar de robot begint.
    3. Houd een set bij van de cellen waar de robot over gereden is: een set houdt elke cel één keer.
    4. Deel na elke stap de grootte van de set door het aantal cellen van de kamer: dat is het gedane deel.
    5. Zoek de eerste stap waarop het deel een doel haalt, zoals 90%.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 en 4 van het recept, aan het eind van een korte rit. Een kamer van 4 bij 3 cellen, `_width` en `_depth`, en 12 stappen van elke robot: `_lanes` rijdt rij na rij, en `_bounce` botst willekeurig. `set(_path)` houdt elke cel van een route één keer, en dan telt `len(_cells)` de gedane cellen, en geeft delen door `_width * _depth` het deel. De cel print voor elke robot de stappen, de gedane cellen en het deel. Voer de cel uit.
    """)
    return


@app.cell
def example_rooms():
    _width, _depth = 4, 3                    # de kamer: 4 bij 3 cellen
    _lanes = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (2, 1),
              (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (3, 2)]
    _bounce = [(0, 0), (1, 1), (2, 2), (3, 1), (2, 0), (1, 1),
               (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (2, 1)]
    for _name, _path in [("lanes", _lanes), ("bounce", _bounce)]:
        _cells = set(_path)                  # elke cel één keer
        print(_name, len(_path), len(_cells), round(len(_cells) / (_width * _depth), 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In 12 stappen doet de robot in banen alle 12 cellen; de botsende robot reed twee keer over drie cellen en doet er 9, 75%. In een grotere kamer wordt het verschil groter.

    Hieronder zet de schuif hoeveel stappen beide robots gereden hebben in de kamer van 10 bij 8 cellen, tot 400.
    """)
    return


@app.cell(hide_code=True)
def explore_steps_cell():
    explore_steps = L.explore("steps", "Gereden stappen", lambda _v: C.steps_frame(_v, L.lang),
                              start=C.START_STEPS, values=list(C.STOPS), role="",
                              task="Zoek de eerste stand waarbij de botsende robot 90% van de vloer gedaan heeft.")
    explore_steps
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 170 stappen is de botsende robot voorbij 90%: na precies 165 stappen, zoals oefening 3 vindt, meer dan twee keer de 80 stappen van de robot in banen voor de hele vloer. De laatste cel duurt tot stap 377. Een stofzuigrobot met een kaart maakt een kamer sneller schoon en op één acculading; een goedkopere robot zonder kaart rijdt gewoon langer.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_lanes():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Heen en weer

        `lanes(width, depth)` krijgt de maat van een kamer in cellen en geeft de route van een robot in banen: de cellen `(x, y)` waar de robot is, één na elke stap, vanaf de hoek `(0, 0)`. Rij 0 gaat van links naar rechts; bij de muur gaat de robot één cel omhoog en rijdt rij 1 van rechts naar links, enzovoort. `path` begint leeg, de eerste `for`-regel gaat langs de rijen `y` in `range(depth)`, en `xs` bevat `list(range(width))`: de `x` van elke cel van een rij, van links naar rechts. `y % 2` is de rest van `y` gedeeld door 2, en `y % 2 == 1` is waar bij elke tweede rij. Vervang de twee keer `...`: de omgedraaide rij, en de cel voor `path.append`. De check roept `lanes(10, 8)` aan. De check probeert nog zes andere kamers. De afbeelding tekent je route in de kamer.
        """),
        L.task("Vul de twee keer `...` in, zodat `lanes` de route van een robot in banen geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_lanes():
    box_lanes = L.code_box("lanes", lines=10)
    box_lanes
    return (box_lanes,)


@app.cell(hide_code=True)
def check_lanes(box_lanes):
    result_lanes = L.check("lanes", box_lanes.value)
    result_lanes
    return (result_lanes,)


@app.cell(hide_code=True)
def hints_lanes():
    L.hints(
        "lanes",
        [
            "Stap 1 en 2 van het recept. Welke kant op gaat rij 1, en hoe krijg je de getallen van `xs` in omgekeerde volgorde?",
            "De slice `xs[::-1]` met een stapgrootte van −1 geeft de lijst in omgekeerde volgorde. Een cel is een tuple van twee getallen, met `x` eerst.",
            "`xs = xs[::-1]`, en `path.append(___)`",
        ],
        why="`xs[::-1]` draait elke tweede rij om, voor de terugweg, en `(x, y)` is de cel van de robot: 80 cellen in 80 stappen, elk één keer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het gedane deel

        `covered(path, width, depth)` krijgt een route, de cel `(x, y)` van een robot na elke stap, en de maat van de kamer. De functie moet na elke stap het gedane deel van de kamer geven, als lijst: één deel per stap, van 0 tot 1. `seen` begint als lege set, `set()`: `seen.add(...)` stopt een cel in de set, en een set houdt elke cel één keer, hoe vaak je de cel ook toevoegt. `shares` begint leeg, en de `for`-regel gaat langs elke `cell` van de route. `len(seen)` telt de cellen in de set. Vervang de twee keer `...`: de cel voor `seen.add`, en het deel voor `shares.append`. De check roept `covered(BOUNCE, 10, 8)` aan: de eerste 240 stappen van de botsende robot. De check probeert nog vijf andere routes en kamers. De afbeelding tekent je delen over de stappen, naast de goede.
        """),
        L.task("Vul de twee keer `...` in, zodat `covered` na elke stap het gedane deel van de kamer geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=8)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "Stap 3 en 4 van het recept. Over welke cel is de robot net gereden, en hoeveel cellen heeft de kamer?",
            "`seen.add(cell)` bewaart de cel, één keer. De kamer heeft `width * depth` cellen; zet dat tussen haakjes, en Python deelt door het geheel.",
            "`seen.add(cell)`, en `shares.append(len(seen) / ___)`",
        ],
        why="`seen.add(cell)` onthoudt elke cel één keer, en `len(seen) / (width * depth)` is het gedane deel van de kamer: 65% na 80 stappen, 90% na 165 en 95% na 240.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steps_to():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Stappen tot een doel

        `steps_to(shares, goal)` krijgt het gedane deel na elke stap en een doel, zoals 0,9 voor 90%. De functie moet geven na hoeveel stappen het deel voor het eerst het doel haalt, en `None` als dat nooit gebeurt. De `for`-regel gaat langs de plekken `i` in `range(len(shares))`, en `shares[i]` is het deel na stap `i + 1`, want plek 0 bevat het deel na de eerste stap. De `return` binnen de `if` stopt de functie bij het eerste deel dat het doel haalt; `return None` komt alleen als geen enkel deel het doel haalt. Vervang de twee keer `...`. De check roept `steps_to(SHARES, 0.9)` aan: de delen van de botsende robot na elk van de 240 stappen. De check probeert nog zes andere lijsten en doelen. De afbeelding markeert je stappen op de lijn van `SHARES`.
        """),
        L.task("Vul de twee keer `...` in, zodat `steps_to` de stappen geeft tot het deel voor het eerst het doel haalt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steps_to():
    box_steps_to = L.code_box("steps_to", lines=6)
    box_steps_to
    return (box_steps_to,)


@app.cell(hide_code=True)
def check_steps_to(box_steps_to):
    result_steps_to = L.check("steps_to", box_steps_to.value)
    result_steps_to
    return (result_steps_to,)


@app.cell(hide_code=True)
def hints_steps_to():
    L.hints(
        "steps_to",
        [
            "Stap 5 van het recept. Is het doel pas gehaald als het deel groter is dan het doel, of al zodra het deel gelijk is aan het doel? En hoeveel stappen is plek `i`?",
            "`shares[i] >= goal` klopt vanaf de eerste stap waarop het deel het doel haalt. Plek 0 is de eerste stap, en plek `i` is stap `i + 1`.",
            "`if shares[i] >= goal:`, en `return ___`",
        ],
        why="`shares[i] >= goal` is voor het eerst waar op plek 164, waar het deel precies 0,9 is, en `i + 1` maakt van de plek het aantal stappen: 165.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_field():
    mo.md(r"""
    ### Oefening 4. Fruit en koeien
    """)
    return


@app.cell(hide_code=True)
def choice_field_cell():
    choice_field = L.choice(
        "field",
        question="Melkrobots werken op duizenden boerderijen, terwijl robots voor het plukken van paprika's nog getest worden. Waarom is fruit plukken zo veel moeilijker voor een robot?",
        options={
            "right": "Elke paprika hangt op een andere plek, vaak achter bladeren",
            "heavy": "Paprika's wegen meer dan de arm van een robot kan tillen, en de robot laat de meeste vallen",
            "dark": "Een kas is te donker voor een camera",
        },
        correct="right",
        why={
            "right": "Een melkrobot werkt in één box, en de koe loopt er zelf in, elke keer naar dezelfde plek. Een paprikarobot moet elke paprika tussen bladeren en stengels vinden, en elke plant groeit anders: in een gewas zoals telers het meestal kweken, plukte SWEEPER 18%.",
            "heavy": "Een paprika weegt minder dan een pak suiker: is het gewicht het probleem, of het vinden?",
            "dark": "Een kas is gebouwd om zo veel mogelijk licht binnen te laten: is te weinig licht het probleem, of wat de camera moet vinden?",
        },
    )
    choice_field
    return (choice_field,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1984 begon Joseph Engelberger, bekend van de Unimate in de fabriek, het bedrijf Transitions Research Corporation. In 1988 verkocht dat bedrijf de eerste HelpMate, een robot voor maaltijden en medicijnen in de gangen, aan Danbury Hospital. De eerste melkrobots gingen in 1992 naar Nederlandse boerderijen, en Lely bracht de Astronaut-melkrobot in 1995 op de markt. In juli 2000 liet de Amerikaanse FDA de da Vinci van Intuitive Surgical toe bij operaties door kleine sneetjes, zoals het verwijderen van een galblaas. Electrolux verkocht de Trilobite-stofzuigrobot in 2001, en iRobot de Roomba in september 2002; iRobot verkocht er meer dan 50 miljoen. In 2015 maakte de Roomba 980 met een camera een kaart van de kamer en maakte schoon in evenwijdige banen. In 2018 probeerde TenneT de vierpotige robot ANYmal uit op een platform op de Noordzee. In 2022 naaide de STAR-robot van het team van Axel Krieger aan de Johns Hopkins University twee uiteinden van een darm aan elkaar, in vier levende varkens; in 2025 deed de SRT-H van hetzelfde team zelfstandig het deel van een galblaasoperatie met klemmen en knippen. De ISO-norm 8373 van 2021 noemt een servicerobot een robot voor persoonlijk of professioneel gebruik met nuttige taken voor mensen of apparatuur. De International Federation of Robotics telt servicerobots: in 2025 werden bijna 250.000 robots verkocht voor professioneel werk, 47% om goederen te vervoeren, naast 8400 operatierobots, en bijna 34,2 miljoen robots voor in huis.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robots uit [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl) werken op plekken waar alles een vaste plaats heeft; buiten de fabriek is de plek zelf het moeilijke deel. De botsende robot rijdt rechtuit en draait zoals in [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl): één cel per stap in de eigen richting. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Humanoïde robots: de machines en de werkelijkheid*, bekijk je robots met een menselijke vorm, en wat zulke robots al wel en nog niet kunnen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_field, result_covered, result_lanes, result_steps_to):
    L.wrap_up(result_lanes, result_covered, result_steps_to, choice_field)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
