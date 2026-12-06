# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-kinds-of-robots. Route: course/route/lessen/robotica.yaml. Checks, de robots, de figuur en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-kinds-of-robots", "nl")
    C = L.checks   # de robots als dicts, body_plan en in_order van de course, de figuur van de vijf soorten lichaamsbouw


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Waarnemen, denken, doen: een gesimuleerde robot volgt een lijn](/course/open/rob-line-follower?lang=nl) en [Dictionaries](/course/open/py-dicts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="De robot uit de les over de lijn had twee lichtsensoren, een regel en twee motoren. Wat zijn de actuatoren?",
        options={
            "right": "De twee motoren aan de wielen",
            "sensors": "De twee lichtsensoren",
            "rule": "De regel `turn = k * (left - right)`, want de regel bepaalt elke draai van de robot",
        },
        correct="right",
        why={
            "right": "Een actuator laat de robot bewegen, en de motoren draaien de wielen. De lichtsensoren meten, en de regel bepaalt wat de robot met de metingen doet.",
            "sensors": "De lichtsensoren meten hoe donker de vloer is: laten de sensoren de robot bewegen? Zie [Waarnemen, denken, doen: een gesimuleerde robot volgt een lijn](/course/open/rob-line-follower?lang=nl).",
            "rule": "De regel bepaalt hoe snel de robot draait, en beweegt zelf niets: welk deel van de robot draait de wielen? Zie [Waarnemen, denken, doen: een gesimuleerde robot volgt een lijn](/course/open/rob-line-follower?lang=nl).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question='`speeds = {"vacuum": 0.3, "drone": 15.0}`. Wat is `speeds["drone"]`?',
        options={
            "right": "`15.0`",
            "first": "`0.3`",
            "place": '`1`: de plek van `"drone"` in de dict, geteld vanaf 0',
        },
        correct="right",
        why={
            "right": 'Vierkante haken met een key geven de waarde onder de key: onder `"drone"` staat `15.0`.',
            "first": '`0.3` is de waarde onder `"vacuum"`, de eerste key: naar welke key vragen de vierkante haken? Zie [Dictionaries](/course/open/py-dicts?lang=nl).',
            "place": 'Een dict zoekt een waarde op met de key, niet met een plek: wat staat er onder de key `"drone"`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).',
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De robot uit [Waarnemen, denken, doen: een gesimuleerde robot volgt een lijn](/course/open/rob-line-follower?lang=nl) reed op twee wielen over een vlakke vloer. Dat lichaam bepaalde al veel, nog voordat de robot iets waarnam of bedacht: waar de robot kon komen, hoe snel, en waar de robot zou vastlopen. Een robotarm in een autofabriek last elke dag honderden carrosserieën en verplaatst de voet nooit. Een robothond loopt de trappen van een centrale op, en een drone fotografeert een akker van bovenaf. Iemand koos elk van deze lichamen voor een taak, en het lichaam bepaalt welke taken een robot überhaupt kan doen. In deze les leer je de vijf soorten lichaamsbouw van de meeste robots kennen. Je deelt robots in naar lichaamsbouw en houdt de soorten in code uit elkaar met de dicts uit [Dictionaries](/course/open/py-dicts?lang=nl). Tot slot zet je drie mijlpalen van de robotica op volgorde van jaar.

    **Een voorbeeld uit het dagelijks leven.** Een robotstofzuiger maakt de hele benedenverdieping van een huis schoon en stopt bij de eerste tree van de trap: met een tree van 18 cm kunnen de wielen niets.
    """)
    return


@app.cell(hide_code=True)
def predict_legs():
    guess_legs = L.guess(
        "legs",
        question="Een robot loopt op zes poten. Hoeveel poten moeten minstens op de grond staan om stil te staan zonder om te vallen, zoals een kruk?",
        options={
            "right": "3",
            "two": "2",
            "all": "Alle zes: elke poot in de lucht laat de robot wiebelen",
        },
        reveal="**3.** Drie voeten buiten één rechte lijn vormen een driehoek, en de robot staat stil zolang het gewicht boven deze driehoek zit, zoals een kruk op drie poten. Op 2 voeten heeft de robot alleen een lijn om op te staan, en het kleinste duwtje kiept de robot om. Een robot op zes poten kan er drie tegelijk optillen en op de andere drie blijven staan: zo loopt de robot zonder ooit te hoeven balanceren. Een robot op twee benen heeft nooit drie voeten op de grond, en moet daardoor de hele tijd in evenwicht blijven.",
    )
    guess_legs
    return (guess_legs,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Het lichaam van een robot bepaalt waar de robot kan komen en wat de robot aankan. De meeste robots hebben een van vijf soorten lichaamsbouw.

        Een **robotarm** blijft op één plek: starre schakels met gewrichten op een vaste voet, met een grijper of gereedschap aan het eind. Een robotarm last, spuit verf en tilt dozen, snel en precies. Een arm komt alleen bij wat binnen armlengte ligt.

        Een **mobiele robot** verplaatst zichzelf: op wielen of rupsbanden, op poten of door de lucht. De meeste mobiele robots rijden op wielen of rupsbanden: eenvoudig, goedkoop en zuinig op een vlakke vloer, en één hoge tree kan een robot op wielen al tegenhouden. Een **legged robot** loopt: over stenen en de trap op, en moet bij elke stap in evenwicht blijven. Een **vliegende robot** vliegt, meestal op rotors, zoals een drone: muren en sloten houden een vliegende robot niet tegen, en de robot blijft alleen in de lucht zolang de accu het volhoudt, eerder minuten dan uren.

        Een **soft robot** is gemaakt van materiaal dat overal buigt, zoals siliconen, vaak bewogen door delen met lucht te vullen. Een soft robot pakt een aardbei zonder de vrucht te kneuzen, en wringt zich door kieren waar een harde robot vastloopt. Soft zegt waarvan een robot gemaakt is, niet hoe de robot beweegt: een zachte grijper staat stil, een zachte kruiper beweegt.
        """),
        mo.Html(C.plans_html(L.lang)),
        mo.md(r"""
        | Lichaamsbouw | Goed in | Loopt vast als |
        |---|---|---|
        | robotarm | sterk, snel en precies werk op één plek | het werk buiten bereik van de arm ligt |
        | op wielen of rupsbanden | vlakke vloeren en wegen, goedkoop en zuinig | er een trap of een hoge tree komt |
        | legged robot | trappen, stenen en ruw terrein | de robot het evenwicht kwijtraakt; op een vlakke vloer kost lopen meer energie dan rijden |
        | vliegende robot | elke plek bereiken, en van bovenaf kijken | de accu bijna leeg is, de last zwaar is of het hard waait |
        | soft robot | breekbare dingen, smalle kieren, werk vlak bij mensen | de last zwaar is, of het werk snel en precies moet |

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **robotarm** | een robot van starre schakels met gewrichten op een vaste voet, met een grijper of gereedschap aan het eind | `"base": "fixed"` |
        | **mobiele robot** | een zichzelf verplaatsende robot: op wielen of rupsbanden, op poten of door de lucht | `"base": "moving"` |
        | **legged robot** | een mobiele robot op poten, voor trappen en ruw terrein | `"legs"` |
        | **vliegende robot** | een mobiele robot in de lucht, zoals een drone met rotors | `"rotors"` |
        | **soft robot** | een robot van materiaal dat overal buigt, zoals siliconen, vaak bewogen met lucht | `"material": "soft"` |
        """),
        L.watch_out("Soft en mobiel kunnen samengaan. Soft gaat over waarvan een robot gemaakt is; de andere vier soorten lichaamsbouw gaan over waar en hoe de robot beweegt. Een zachte kruiper is soft en beweegt, en een robothond van hard metaal is legged. In deze les telt een robot van zacht materiaal eerst als soft, waar de robot ook mee beweegt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Stel vier vragen in deze volgorde, en stop bij het eerste ja. Zo vind je de lichaamsbouw van een robot:

    1. Is de robot gemaakt van materiaal dat overal buigt? Dan is het een soft robot.
    2. Blijft de voet op één plek? Dan is het een robotarm.
    3. Heeft de robot rotors? Dan is het een vliegende robot.
    4. Heeft de robot poten? Dan is het een legged robot.
    5. Vier keer nee: de robot rijdt, een mobiele robot op wielen of rupsbanden.

    De volgorde beslist bij een robot met twee van deze dingen. Vier poten met aan elke poot een wiel tellen hier als legged, want vraag 4 komt eerder dan stap 5.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    In code is een robot een dict met vijf keys: `"material"` (`"hard"` of `"soft"`), `"base"` (`"fixed"` of `"moving"`), en hoeveel `"rotors"`, `"legs"` en `"wheels"` de robot heeft. De cel beschrijft de lasrobot en de robotstofzuiger, en stelt over elk van de twee de vraag van stap 2. Daarna zet de cel drie mijlpalen op volgorde met `sorted`, elk een paar van een jaar en een naam; `sorted` vergelijkt paren op het eerste getal. Voer de cel uit.
    """)
    return


@app.cell
def example_robots():
    _welder = {"material": "hard", "base": "fixed",
               "rotors": 0, "legs": 0, "wheels": 0}
    _vacuum = {"material": "hard", "base": "moving",
               "rotors": 0, "legs": 0, "wheels": 2}

    for _name, _robot in [("lasrobot", _welder), ("robotstofzuiger", _vacuum)]:
        if _robot["base"] == "fixed":
            print(_name, "blijft op één plek: een robotarm")
        else:
            print(_name, "verplaatst zichzelf op", _robot["wheels"], "wielen")

    print(sorted([(2000, "ASIMO"), (1961, "Unimate"), (1966, "Shakey")]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De lasrobot heeft `"base": "fixed"`, en de `if` geeft de lasrobot de robotarm. De stofzuiger beweegt, en de `else` leest hoeveel wielen de stofzuiger heeft: 2. `sorted` zette het paar van 1961 vooraan en het paar van 2000 achteraan, en elke naam hield het eigen jaar. Een hele `body_plan` vraagt bij de stofzuiger eerst naar zacht materiaal, rotors en poten, en pas dan naar de wielen: dat doe je zelf, in oefening 2.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_plans():
    mo.md(r"""
    ## Zelf doen

    ### Oefening 1. Tien robots

    Zet elke robot in de groep van de eigen lichaamsbouw. De vragen uit het recept helpen: eerst zacht materiaal, dan een voet op één plek, dan waarmee de robot beweegt.
    """)
    return


@app.cell(hide_code=True)
def exercise_plans():
    sort_plans = L.sort("plans")
    sort_plans
    return (sort_plans,)


@app.cell(hide_code=True)
def check_plans(sort_plans):
    result_plans = L.check("plans", sort_plans)
    result_plans
    return (result_plans,)


@app.cell(hide_code=True)
def hints_plans():
    L.hints(
        "plans",
        [
            "Stel bij elke robot de vragen uit het recept, in volgorde: waarvan is de robot gemaakt, blijft de voet op één plek, en waarmee beweegt de robot?",
            "De lasrobot en de operatierobot komen nooit van de plek. De aardbeiengrijper staat ook stil, en is van siliconen: welke vraag komt eerst?",
            "Armen: de lasrobot en de operatierobot. Soft: de aardbeiengrijper en de kruiper. Welke van de andere zes rijden, welke lopen, en welke vliegt er?",
        ],
        why="**Robotarm:** de lasrobot, de operatierobot. **Op wielen of rupsbanden:** de robotstofzuiger, de magazijnrobot, de Marsrover. **Legged:** de robothond, de robot op twee benen. **Vliegend:** de drone boven een akker. **Soft:** de aardbeiengrijper, de zachte kruiper.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_body():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Lichaamsbouw in code

        `body_plan(robot)` krijgt een robot als dict, zoals `WELDER`, en moet de lichaamsbouw geven als een van vijf namen: `"soft"`, `"arm"`, `"aerial"`, `"legged"` of `"wheels"`. De functie stelt de vragen uit het recept in deze volgorde, en de eerste vraag en de laatste stap staan er al. Vervang de drie keer `...`: de waarde van `"base"` voor een robot op één plek, de naam voor een robot met rotors, en de vraag of een robot poten heeft. De check roept `body_plan(WELDER)` aan, en probeert zeven andere robots van de course. Twee daarvan: `TRACKED`, op rupsbanden, zonder wielen, poten of rotors, en `WHEEL_LEGS`, vier poten met aan elke poot een wiel. Het plaatje laat je functie los op tien robots.
        """),
        L.task("Vul de drie keer `...` in, zodat `body_plan` de vier vragen uit het recept op volgorde stelt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_body():
    box_body = L.code_box("body-plan", lines=11)
    box_body
    return (box_body,)


@app.cell(hide_code=True)
def check_body(box_body):
    result_body = L.check("body-plan", box_body.value)
    result_body
    return (result_body,)


@app.cell(hide_code=True)
def hints_body():
    L.hints(
        "body-plan",
        [
            "Een robotarm blijft op één plek. Welke van de twee waarden van `\"base\"` zegt dat: `\"fixed\"` of `\"moving\"`?",
            "Een robot met rotors vliegt, en krijgt `\"aerial\"`. Een robot heeft poten als `robot[\"legs\"]` groter is dan 0.",
            "`if robot[\"base\"] == \"fixed\":`, dan `return \"aerial\"` na de rotors, en `if robot[\"___\"] > 0:` boven `\"legged\"`",
        ],
        why="`robot[\"base\"] == \"fixed\"` haalt de armen eruit, `return \"aerial\"` geeft de robots met rotors een naam, en `robot[\"legs\"] > 0` vindt de robots met poten. Een robot met vier keer nee rijdt op wielen of rupsbanden, en de laatste regel kan `\"wheels\"` geven zonder vraag.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_order():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Mijlpalen op volgorde

        `in_order(milestones)` krijgt een lijst mijlpalen, elk een paar van een jaar en een naam, zoals `MILESTONES`: `[(2000, "ASIMO"), (1961, "Unimate"), (1966, "Shakey")]`. De functie moet alleen de namen teruggeven, van het vroegste jaar tot het laatste. Elke ronde geeft de loop één paar als `year` en `name`. Vervang de twee keer `...`: waar de loop doorheen gaat, met het vroegste jaar eerst, en wat er elke keer in `names` gaat. De check roept `in_order(MILESTONES)` aan, en probeert vijf andere lijsten, met een lege lijst erbij. Het plaatje zet `TIMELINE` op een lijn van jaren, met jouw volgorde: de drie mijlpalen en nog twee, SCARA, een arm voor snelle assemblage uit 1978, en Stanley, een zelfrijdende auto in een woestijnrace van 2005.
        """),
        L.task("Laat `in_order` de namen van de mijlpalen geven, van het vroegste jaar tot het laatste."),
    ])
    return


@app.cell(hide_code=True)
def exercise_order():
    box_order = L.code_box("in-order", lines=6)
    box_order
    return (box_order,)


@app.cell(hide_code=True)
def check_order(box_order):
    result_order = L.check("in-order", box_order.value)
    result_order
    return (result_order,)


@app.cell(hide_code=True)
def hints_order():
    L.hints(
        "in-order",
        [
            "Het uitgewerkte voorbeeld zette drie paren op volgorde met één functie. Welke functie, en op welk van de twee delen van een paar vergelijkt deze functie?",
            "`sorted(milestones)` zet de paren op volgorde van jaar. Van elk paar gaat alleen de naam de lijst in.",
            "`for year, name in sorted(___):` en dan `names.append(name)`",
        ],
        why="`sorted(milestones)` vergelijkt de paren op het eerste getal, het jaar, en de loop komt de paren dan tegen van het vroegste jaar tot het laatste; `names.append(name)` bewaart van elk paar alleen de naam.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stairs():
    mo.md(r"""
    ### Oefening 4. Een robot voor de nachtronde
    """)
    return


@app.cell(hide_code=True)
def choice_stairs_cell():
    choice_stairs = L.choice(
        "stairs",
        question="Een chemische fabriek wil een robot voor een ronde elke nacht, om de meters af te lezen. De ronde gaat stalen trappen op en af en over smalle looppaden tussen buizen, binnen, onder lage plafonds. Welke lichaamsbouw past het best?",
        options={
            "right": "Een legged robot",
            "wheels": "Een robot op wielen, want wielen zijn eenvoudiger, goedkoper en zuiniger dan poten",
            "aerial": "Een vliegende robot",
            "arm": "Een robotarm op een rail langs de looppaden",
        },
        correct="right",
        why={
            "right": "De trappen sluiten wielen uit, de buizen en de lage plafonds laten weinig ruimte om de hele nacht te vliegen, en een arm heeft een rail langs de hele ronde nodig. Poten nemen de trappen en passen op de looppaden. Robothonden lopen zulke rondes in echte fabrieken.",
            "wheels": "Op een vlakke vloer zijn wielen eenvoudiger en goedkoper, en deze ronde gaat trappen op en af: wat doet één tree met een robot op wielen?",
            "aerial": "Een drone komt over de trappen, en toch zijn de looppaden smal, hangen de plafonds dicht boven de vloer en duurt de ronde de hele nacht: hoe lang houdt een accu een drone in de lucht?",
            "arm": "Een arm reikt alleen zo ver als de eigen lengte, en heeft een rail langs elke trap en elk looppad nodig: welke lichaamsbouw draagt zichzelf de hele ronde rond?",
        },
    )
    choice_stairs
    return (choice_stairs,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1954 vroeg George Devol octrooi aan voor een programmeerbare arm om dingen van de ene plek naar de andere te brengen, en bouwde de arm met Joseph Engelberger als Unimate. In 1961 begon een Unimate in een fabriek van General Motors in Ewing Township, New Jersey: de arm haalde hete metalen onderdelen uit een drukgietmachine. Van 1966 tot 1972 reed Shakey bij het Stanford Research Institute (SRI) op wielen tussen kamers, keek met een camera en een afstandsmeter, en plande de eigen bewegingen; de zoekmethode A\*, van Peter Hart, Nils Nilsson en Bertram Raphael uit 1968, kwam uit dat werk voort. Op 31 oktober 2000 liet Honda ASIMO zien, een robot op twee benen. ASIMO liep en nam trappen. In 2018 stopte Honda de ontwikkeling.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robot uit [Waarnemen, denken, doen: een gesimuleerde robot volgt een lijn](/course/open/rob-line-follower?lang=nl) was een mobiele robot op twee wielen: op de vlakke vloer was dat lichaam genoeg, en één tree had de robot tegengehouden. De robots van deze les waren dicts, zoals in [Dictionaries](/course/open/py-dicts?lang=nl), key voor key gelezen. Het domein *Robotica en embodied AI* komt op elke soort lichaamsbouw terug: hoe wielen sturen, hoe een arm een punt bereikt, hoe poten lopen en hoe drones vliegen. De volgende les, *Wat een robot voelt en ziet: sensoren en sensordata*, gaat over wat robots meten, en over de getallen van elke sensor.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_stairs, result_body, result_order, result_plans):
    L.wrap_up(result_plans, result_body, result_order, choice_stairs)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
