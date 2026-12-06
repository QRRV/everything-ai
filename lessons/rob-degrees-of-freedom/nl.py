# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-degrees-of-freedom. Route: course/route/lessen/robotica.yaml. Checks, de arm, de doos, de stops van de slider en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-degrees-of-freedom", "nl")
    C = L.checks   # de arm van twee delen, de doos ernaast, de stops van de slider, grubler en hand van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Motoren en grijpers: hoe een robot dingen beweegt](/course/open/rob-actuators?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gear():
    quick_gear = L.choice(
        "quick-gear",
        question="Een motor draait 1200 omw/min achter een overbrenging van 40:1. Hoe snel draait het gewricht?",
        options={
            "right": "30 omw/min",
            "times": "48.000 omw/min, want de overbrenging vermenigvuldigt de snelheid van de motor met 40",
            "same": "1200 omw/min",
        },
        correct="right",
        why={
            "right": "Een overbrenging van 40:1 laat het gewricht 40 keer zo langzaam draaien als de motor, met zo'n 40 keer het koppel: 1200 / 40 = 30 omw/min.",
            "times": "Een overbrenging ruilt snelheid in voor koppel: draait het gewricht sneller of langzamer dan de motor? Zie [Motoren en grijpers: hoe een robot dingen beweegt](/course/open/rob-actuators?lang=nl).",
            "same": "Dan zou de overbrenging niets doen: wat doet een verhouding van 40:1 met de snelheid? Zie [Motoren en grijpers: hoe een robot dingen beweegt](/course/open/rob-actuators?lang=nl).",
        },
    )
    quick_gear
    return (quick_gear,)


@app.cell(hide_code=True)
def quick_check_glass():
    quick_glass = L.choice(
        "quick-glass",
        question="Een robot moet grote glasplaten van een stapel tillen. Welke grijper past het best?",
        options={
            "right": "Een zuignap",
            "fingers": "Twee harde vingers, want glas is hard genoeg om aan de randen in te knijpen",
            "soft": "Zachte vingers",
        },
        correct="right",
        why={
            "right": "Een glasplaat heeft een grote, vlakke en gladde kant: precies wat een zuignap nodig heeft. Vingers zouden onder de plaat moeten komen, of in de dunne rand moeten knijpen.",
            "fingers": "Glas is hard en breekt onder een kneep op één plek: welke grijper houdt een vlakke, gladde kant vast? Zie [Motoren en grijpers: hoe een robot dingen beweegt](/course/open/rob-actuators?lang=nl).",
            "soft": "Zachte vingers nemen wat kneust of brokkelt: komen deze vingers om een grote, platte plaat heen? Zie [Motoren en grijpers: hoe een robot dingen beweegt](/course/open/rob-actuators?lang=nl).",
        },
    )
    quick_glass
    return (quick_glass,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Motoren en grijpers: hoe een robot dingen beweegt](/course/open/rob-actuators?lang=nl) draaide een motor één gewricht. Een robot heeft veel gewrichten, wielen of propellers. Om een robot te sturen moet je eerst weten op hoeveel manieren de robot kan bewegen. Een trein beweegt op één manier langs het spoor, een robotstofzuiger op drie manieren over de vloer, en een drone op zes manieren door de lucht. Een platte arm met twee scharnieren heeft twee getallen nodig, één hoek per scharnier. In deze les tel je de vrijheidsgraden van armen, voertuigen en mechanismen van staven. Je berekent met sinussen en cosinussen waar de hand van een arm van twee delen staat, en tekent elke stand van deze arm als één punt in een vierkant: de configuration space.

    **Een voorbeeld uit het dagelijks leven.** Een deur draait in de scharnieren, en één getal zegt waar elk deel van de deur is: hoe ver de deur openstaat. Een lade schuift, en weer is één getal genoeg. Een stuk op een schaakbord heeft er twee nodig, de kolom en de rij, en een potlood op tafel heeft er drie nodig: twee voor de plek, en één voor de kant waar de punt naar wijst.
    """)
    return


@app.cell(hide_code=True)
def predict_loop():
    guess_loop = L.guess(
        "four-bar",
        question="Vier staven zijn met vier scharnieren verbonden tot een gesloten vierhoek, en één van de staven zit vast aan de grond. Bij elk scharnier kunnen de twee verbonden staven draaien. Op hoeveel onafhankelijke manieren kan deze vierhoek bewegen?",
        options={
            "right": "Op één manier",
            "four": "Op vier manieren: één per scharnier, want elk scharnier kan los van de andere draaien",
            "none": "Helemaal niet: een gesloten vierhoek is star",
        },
        reveal="**Op één manier.** De drie beweegbare staven hebben in het vlak elk 3 vrijheden, samen 9: twee voor de plek van een staaf, en één voor de richting. Elk scharnier pint twee staven op één punt aan elkaar vast en neemt 2 van deze vrijheden: 9 − 4 · 2 = 1. Draai aan één scharnier, en de andere drie moeten volgen. Deze vierhoek heet een vierstangenmechanisme, en machines gebruiken het om de ene beweging in een andere om te zetten.",
    )
    guess_loop
    return (guess_loop,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        De **vrijheidsgraden** van een robot, kort DoF, zijn het aantal getallen dat je nodig hebt om precies te zeggen waar alle onderdelen zijn. Een lichaam op een plat tafelblad heeft er drie: x en y voor de plek, en één hoek voor de richting. Vrij in de ruimte heeft een lichaam er zes: x, y en z, en drie hoeken voor hoe het lichaam gedraaid is.

        Robots bewegen dankzij gewrichten. Een **draaigewricht** is een scharnier: de twee verbonden delen kunnen alleen om één as draaien, zoals een deur in de scharnieren. Eén getal geeft de stand van het gewricht: de hoek. Een **schuifgewricht** laat de twee verbonden delen alleen langs één lijn schuiven, zoals een lade, en één getal geeft hoe ver: de afstand. Elk van de twee laat één vrijheid over en neemt de rest weg.

        Tel bij een plat mechanisme van lichamen en gewrichten eerst 3 vrijheden voor elk lichaam dat kan bewegen. De grond blijft staan, net als het onderstel van de robot, en telt mee als lichaam zonder vrijheden. Elk gewricht neemt daarna weg wat het niet overlaat: een scharnier laat 1 van de 3 over en neemt er 2. Dat is de **formule van Grübler**:

        ```
        vrijheidsgraden = 3 · (lichamen − 1) − de som van (3 − f) over alle gewrichten
        ```

        Hier telt de grond mee bij de lichamen, en f is het aantal vrijheden dat een gewricht overlaat. Een arm van twee delen heeft 3 lichamen, de grond, de bovenarm en de onderarm, en 2 scharnieren: 3 · 2 − 2 · 2 = 2. In de ruimte heeft elk lichaam 6 vrijheden en neemt elk gewricht 6 − f: dezelfde formule met 6 op de plaats van 3.

        Bij de arm zijn deze twee getallen de schouderhoek θ1 en de elleboogshoek θ2, gemeten vanaf de bovenarm. Elk paar (θ1, θ2) is één stand van de arm, en al deze standen samen vormen de **configuration space** van de arm: een vierkant van alle hoeken van −180° tot 180°, waarin elk punt één stand van de hele arm is. Het vierkant loopt aan de randen rond, want 180° en −180° zijn dezelfde hoek. De plek van de hand volgt met sinussen en cosinussen uit de twee hoeken: de elleboog ligt L1 van de schouder in de richting θ1, en de hand ligt L2 van de elleboog in de richting θ1 + θ2.

        ```
        elleboog = (L1 · cos θ1, L1 · sin θ1)
        hand     = elleboog + (L2 · cos(θ1 + θ2), L2 · sin(θ1 + θ2))
        ```

        Hieronder een arm met een bovenarm van 0,5 m en een onderarm van 0,4 m, bij θ1 = 30° en θ2 = 60°, en dezelfde stand als één punt van de configuration space.
        """),
        mo.Html(C.arm_html(L.lang)),
        mo.md(r"""
        De onderarm wijst naar 30° + 60° = 90°, recht omhoog. Een paar machines met het aantal vrijheidsgraden:

        | Machine | Vrijheidsgraden | Hoe |
        |---|---|---|
        | deur | 1 | één scharnier |
        | arm van twee delen in een vlak | 2 | twee scharnieren |
        | robotstofzuiger op de vloer | 3 | x, y en de kant waar de robot naar kijkt |
        | industriële robotarm | 6 | zes draaigewrichten achter elkaar |
        | drone | 6 | vrij in de lucht |
        | menselijke arm, van schouder tot pols | 7 | drie in de schouder, één in de elleboog, drie in de onderarm en de pols |

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **vrijheidsgraden** | het aantal getallen dat je nodig hebt om precies te zeggen waar alle onderdelen van een robot of een voorwerp zijn; kort DoF | `grubler(bodies, freedoms)` |
        | **draaigewricht** | een scharnier: de twee verbonden delen kunnen alleen om één as draaien; één vrijheidsgraad, een hoek | `theta1` |
        | **schuifgewricht** | een gewricht waarbij de twee verbonden delen alleen langs één lijn kunnen schuiven; één vrijheidsgraad, een afstand | — |
        | **formule van Grübler** | de vrijheidsgraden van een plat mechanisme: 3 voor elk lichaam behalve de grond, min 3 − f voor elk gewricht dat f vrijheden overlaat | `3 * (bodies - 1)` |
        | **configuration space** | de ruimte van alle standen van een robot, waarin één punt vastlegt waar elk onderdeel is; bij een arm van twee delen het vierkant van alle paren hoeken | `(theta1, theta2)` |
        | θ1, θ2 | de schouderhoek en de elleboogshoek van de arm; θ2 telt vanaf de bovenarm | `theta1`, `theta2` |
        """),
        L.watch_out("Vrijheidsgraden zijn niet hetzelfde als motoren. Een robotstofzuiger heeft twee wielmotoren en drie vrijheidsgraden op de vloer: de robot komt op elke plek, in elke richting, en kan toch niet zijwaarts rijden. En een vierhoek van staven heeft vier scharnieren en beweegt op één manier."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om de vrijheidsgraden te tellen en de hand van de arm te plaatsen:

    1. Tel de lichamen, de grond meegerekend, en geef elk lichaam behalve de grond 3 vrijheden in het vlak, of 6 in de ruimte.
    2. Trek voor elk gewricht af wat het neemt: 3 min het aantal vrijheden dat het overlaat, 2 bij een scharnier of een schuifgewricht.
    3. Het aantal vrijheidsgraden is wat overblijft. Bij 0 is het mechanisme een star frame.
    4. Zet bij een arm van twee delen de graden om in radialen met `* np.pi / 180`. De elleboog ligt `L1` van de schouder in de richting θ1, en de hand `L2` van de elleboog in de richting θ1 + θ2.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De arm van het plaatje: de grond, de bovenarm en de onderarm, verbonden door twee scharnieren. De cel doet stap 1, 2 en 3 van het recept, en berekent daarna de plek van de elleboog bij θ1 = 30°, afgerond op drie decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_dof():
    import numpy as np

    _bodies = 3
    _hinges = 2

    _free = 3 * (_bodies - 1)
    _taken = _hinges * (3 - 1)
    print(_free, _taken, _free - _taken)

    _a1 = 30 * np.pi / 180
    print(round(0.5 * np.cos(_a1), 3), round(0.5 * np.sin(_a1), 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De twee beweegbare lichamen hebben 6 vrijheden, de twee scharnieren nemen er 4, en er blijven 2 vrijheidsgraden over. De elleboog staat op (0,433; 0,25): 0,5 · cos 30° en 0,5 · sin 30°. De hand ligt 0,4 m verder, in de richting van 90°.

    Niet elk punt van de configuration space is bruikbaar. Hieronder staat een doos naast de arm, van 0,3 tot 0,7 m rechts van de schouder en net daaronder. De schouder blijft op 30°, en de slider zet de elleboogshoek. In de configuration space is elke stand grijs waarin een deel van de arm in de doos zit. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_elbow_cell():
    explore_elbow = L.explore("elbow", "elleboogshoek", lambda e: C.elbow_frame(e, L.lang), start=60,
                              values=list(C.ELBOWS), role="",
                              task="Zoek de elleboogshoeken waarbij de onderarm de doos raakt.")
    explore_elbow
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij −120° en −90° buigt de onderarm omlaag de doos in, en ligt de ring in het grijs. Bij de andere waarden van de slider blijft de arm vrij. De brede grijze band links in het vierkant is waar de bovenarm zelf in de doos zit: bij een schouderhoek van zo'n −45° tot −2° is elke elleboogshoek verboden. In de configuration space is de hele arm één punt en de doos een gebied om buiten te blijven. De arm bewegen zonder iets te raken wordt dan een pad zoeken voor één punt om het grijs heen. Verderop in dit domein doet een planner precies dat.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_grubler():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tellen met de formule van Grübler

        `grubler(bodies, freedoms)` krijgt het aantal lichamen `bodies` van een plat mechanisme, de grond meegerekend, en een lijst `freedoms` met voor elk gewricht hoeveel vrijheden het overlaat: 1 voor een scharnier of een schuifgewricht. De functie moet het aantal vrijheidsgraden geven. Vul de twee keer `...` in: `free`, de vrijheden van alle lichamen behalve de grond, en wat elk gewricht met `f` vrijheden bij `taken` optelt. De functie geeft `free - taken` terug. De check roept `grubler(4, [1, 1, 1, 1])` aan, de vierhoek van staven van de gok, en probeert zes andere mechanismen, waaronder een deur, een driehoek van staven en een puck op ijs zonder gewricht. Het plaatje toont voor alle zeven je eigen telling naast de telling van de course.
        """),
        L.task("Vul de twee keer `...` in, zodat `grubler` het aantal vrijheidsgraden van een plat mechanisme geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_grubler():
    box_grubler = L.code_box("grubler", lines=9)
    box_grubler
    return (box_grubler,)


@app.cell(hide_code=True)
def check_grubler(box_grubler):
    result_grubler = L.check("grubler", box_grubler.value)
    result_grubler
    return (result_grubler,)


@app.cell(hide_code=True)
def hints_grubler():
    L.hints(
        "grubler",
        [
            "Stap 1 en 2 van het recept. Hoeveel vrijheden heeft een lichaam in het vlak, en welk lichaam heeft er geen?",
            "`free` is 3 keer het aantal lichamen min 1, voor de grond. Een gewricht met `f` vrijheden neemt er `3 - f`, en `taken` telt dat op over alle gewrichten.",
            "`free = 3 * (bodies - 1)` en `taken = taken + (___ - f)`",
        ],
        why="`3 * (bodies - 1)` geeft elk lichaam behalve de grond de 3 vrijheden in het vlak, en `taken + (3 - f)` telt op wat elk gewricht neemt. Voor de vierhoek van staven: 9 − 4 · 2 = 1, één vrijheidsgraad. De driehoek van staven komt uit op 3 · 2 − 3 · 2 = 0: deze driehoek kan helemaal niet bewegen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hand():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Waar is de hand?

        De arm van het plaatje heeft een bovenarm `L1` van 0,5 m en een onderarm `L2` van 0,4 m. `hand(theta1, theta2)` krijgt de schouderhoek `theta1` en de elleboogshoek `theta2` in graden, en moet geven waar de hand is. De elleboog staat er al: `a1` zet `theta1` om in radialen, en `elbow_x` en `elbow_y` plaatsen de elleboog met `np.cos` en `np.sin`. Vul de drie keer `...` in: `a2`, de richting van de onderarm in radialen, en de `x` en `y` van de hand. Denk eraan dat `theta2` telt vanaf de bovenarm. De check roept `hand(30, 60)` aan, de arm van het plaatje, en probeert zes andere standen, waaronder de gestrekte en de dubbelgevouwen arm. Het plaatje tekent je hand bij elke waarde van de slider.
        """),
        L.task("Vul de drie keer `...` in, zodat `hand` geeft waar de hand van de arm is."),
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
            "Stap 4 van het recept. Welke kant wijst de onderarm op, als de bovenarm naar `theta1` wijst en de elleboog de onderarm nog `theta2` verder draait?",
            "`a2` is `theta1 + theta2`, omgezet in radialen zoals bij `a1`. De hand ligt `L2` van de elleboog in deze richting: tel `L2 * np.cos(a2)` op bij `elbow_x`, en `L2 * np.sin(a2)` bij `elbow_y`.",
            "`a2 = (theta1 + theta2) * np.pi / 180`, `x = elbow_x + L2 * np.cos(a2)` en `y = ___ + L2 * np.sin(a2)`",
        ],
        why="`(theta1 + theta2) * np.pi / 180` is de richting van de onderarm in radialen: bij 30 en 60 graden is dat 90 graden, recht omhoog. `elbow_x + L2 * np.cos(a2)` en `elbow_y + L2 * np.sin(a2)` gaan vanaf de elleboog op (0,433; 0,25) 0,4 m in deze richting, naar de hand op (0,433; 0,65).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.md(r"""
    ### Oefening 3. Hoeveel getallen?

    Geef elk van de negen dingen het aantal vrijheidsgraden, als één star lichaam: een auto telt als één lichaam, en het draaien van de wielen telt niet mee. Vraag bij elk ding: beweegt het langs één lijn, over een plat vlak, of vrij door lucht of water?
    """)
    return


@app.cell(hide_code=True)
def exercise_count():
    sort_count = L.sort("count")
    sort_count
    return (sort_count,)


@app.cell(hide_code=True)
def check_count(sort_count):
    result_count = L.check("count", sort_count)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "Vraag bij elk ding waar het kan zijn: overal langs één lijn, overal op een plat vlak, of overal in de lucht of het water? Tel dan hoeveel getallen je nodig hebt, de richting meegerekend.",
            "Langs een lijn zegt één getal waar iets is. Op een plat vlak heb je er twee nodig voor de plek en één voor de richting. In lucht of water drie voor de plek en drie voor hoe het ding gedraaid is.",
            "De trein, de lift en de lade krijgen 1; de drone, de onderzeeboot en de ___ krijgen 6. Wat blijft er over voor 3?",
        ],
        why="**1 vrijheidsgraad:** de trein, de lift, de lade. **3 vrijheidsgraden:** de auto op een parkeerterrein, de robotstofzuiger, de puck op ijs. **6 vrijheidsgraden:** de drone, de onderzeeboot, de gegooide bal. Langs een spoor, een schacht of een rail is één getal genoeg. Op een plat vlak zijn x, y en een richting nodig. Vrij in lucht of water drie getallen voor de plek en drie hoeken voor hoe het lichaam gedraaid is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_six():
    mo.md(r"""
    ### Oefening 4. Zes gewrichten
    """)
    return


@app.cell(hide_code=True)
def choice_six_cell():
    choice_six = L.choice(
        "six",
        question="De meeste industriële robotarmen hebben zes draaigewrichten. Waarom zes?",
        options={
            "right": "Drie getallen leggen vast waar de grijper is, en drie hoe de grijper gedraaid is",
            "load": "Zes gewrichten delen de last, zodat elke motor kleiner kan",
            "computer": "Zes is het hoogste aantal gewrichten dat één besturing tegelijk aankan; een zevende gewricht zou een tweede computer vragen",
        },
        correct="right",
        why={
            "right": "De grijper moet een voorwerp van elke kant kunnen pakken: elke plek binnen bereik halen, met drie getallen, en elke draaiing aannemen, met nog drie. Dat zijn zes vrijheidsgraden, één per gewricht. Een arm met minder gewrichten haalt niet elke stand. Een arm met zeven gewrichten haalt dezelfde stand op meer dan één manier, net als de menselijke arm.",
            "load": "Gewrichten delen het werk inderdaad, maar zou een zevende gewricht elke motor dan nog kleiner maken? Hoeveel getallen heeft de stand van de grijper nodig?",
            "computer": "Er bestaan armen met zeven gewrichten, en slangrobots met nog veel meer: wat heeft zes dan met de grijper te maken?",
        },
    )
    choice_six
    return (choice_six,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Het tellen van de vrijheidsgraden van een mechanisme gaat terug tot de negentiende eeuw, toen ingenieurs mechanismen van staven en scharnieren voor machines ontwierpen. De formule van deze les draagt de namen van Pafnuty Chebyshev, Martin Grübler en Karl Kutzbach. Grübler (1851–1935) gaf van 1900 tot 1921 les in mechanica aan de technische hogeschool van Dresden, en was een van de grondleggers van de leer van mechanismen; in 1917 schreef Grübler een boek over hoe mechanismen in het vlak bewegen. In 1983 liet Tomás Lozano-Pérez van MIT zien hoe je de bewegingen van een robot plant in de configuration space: de robot wordt één punt, en elk obstakel een gebied om dit punt buiten te houden. Planners voor armen en mobiele robots werken nog altijd zo.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Motoren en grijpers: hoe een robot dingen beweegt](/course/open/rob-actuators?lang=nl) draaide een motor één gewricht. In deze les telde je op hoeveel manieren een hele robot kan bewegen: 3 vrijheden voor elk lichaam in het vlak, min wat elk gewricht neemt. Je berekende de plek van de hand van een arm van twee delen uit de twee hoeken, en zag de arm en een doos als één punt en een gebied in de configuration space. Het domein *Robotica en embodied AI* bouwt hierop voort: een planner zoekt een pad door de configuration space, en de volgende les, *Sturen met twee wielen: de kinematica van een mobiele robot*, volgt een robot met drie vrijheidsgraden op de vloer en slechts twee wielen om mee te sturen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_six, result_count, result_grubler, result_hand):
    L.wrap_up(result_grubler, result_hand, result_count, choice_six)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
