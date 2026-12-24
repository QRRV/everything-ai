# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-pick-and-place. Route: course/route/lessen/robotica.yaml. Checks, de opstelling, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-pick-and-place", "nl")
    C = L.checks   # de opstelling, de portaalrobot, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl) en [State machines en behavior trees: hoe een robot de volgende taak kiest](/course/open/rob-behavior-trees?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_slides():
    quick_slides = L.choice(
        "quick-slides",
        question="Een robot heeft drie schuifgewrichten haaks op elkaar: één schuift langs x, één langs y en één langs z. Hoeveel vrijheidsgraden heeft de robot?",
        options={
            "right": "3, één voor elk gewricht",
            "six": "6, want de robot beweegt de grijper door de ruimte, en daar heeft een lichaam er zes",
            "one": "1, want elk gewricht schuift langs één lijn",
        },
        correct="right",
        why={
            "right": "Elk schuifgewricht laat één afstand over, en drie gewrichten laten drie getallen over: de x, y en z van de grijper. De robot kan de grijper niet draaien; daar zijn meer gewrichten voor nodig.",
            "six": "Een lichaam dat vrij in de ruimte beweegt heeft er zes, drie voor de plek en drie voor hoe het lichaam gedraaid is: kunnen drie schuiven de grijper draaien? Zie [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl).",
            "one": "Elk gewricht laat er één over, maar hoeveel gewrichten heeft de robot? Zie [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl).",
        },
    )
    quick_slides
    return (quick_slides,)


@app.cell(hide_code=True)
def quick_check_sequence():
    quick_sequence = L.choice(
        "quick-sequence",
        question="Een sequence in een behavior tree heeft drie kinderen. De eerste twee geven `\"success\"` en de derde geeft `\"running\"`. Wat geeft de sequence?",
        options={
            "right": "`\"running\"`",
            "success": "`\"success\"`, want de meeste kinderen slagen",
            "failure": "`\"failure\"`, want nog niet alle kinderen zijn geslaagd",
        },
        correct="right",
        why={
            "right": "Een sequence geeft de kinderen één voor één een tick en stopt bij het eerste kind dat niet slaagt: de sequence geeft terug wat dat kind gaf, hier `\"running\"`. Bij de volgende tick begint de sequence weer bij het eerste kind.",
            "success": "Een sequence slaagt alleen als elk kind slaagt: wat geeft het derde kind? Zie [State machines en behavior trees: hoe een robot de volgende taak kiest](/course/open/rob-behavior-trees?lang=nl).",
            "failure": "Een kind dat nog bezig is heeft niet gefaald: wat geeft een sequence als een kind `\"running\"` geeft? Zie [State machines en behavior trees: hoe een robot de volgende taak kiest](/course/open/rob-behavior-trees?lang=nl).",
        },
    )
    quick_sequence
    return (quick_sequence,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De meeste robots in fabrieken doen de hele dag één klus: iets op de ene plek oppakken en op een andere plek neerzetten. Robots halen onderdelen uit machines, leggen bonbons in dozen, zetten chips op printplaten en stapelen dozen op pallets. Dat heet **pick-and-place**. In [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl) telde je de gewrichten van een robot en rekende je uit waar de hand van een arm is, en in [State machines en behavior trees: hoe een robot de volgende taak kiest](/course/open/rob-behavior-trees?lang=nl) koos een robot de volgende taak. In deze les programmeer je de beweging zelf: een lijst punten waar de grijper langs gaat, een check dat geen beweging ergens tegenaan botst, en de tijd van één ronde. Die tijd bepaalt hoeveel onderdelen de robot in een uur verwerkt.

    **Een voorbeeld uit het dagelijks leven.** Zet je een kopje van de tafel op een plank met een rij boeken aan de voorkant, dan til je het kopje op, breng je het over de boeken heen en zet je het op de plank. Je duwt het kopje niet door de boeken. Een robot doet hetzelfde alleen als het programma dat zegt.
    """)
    return


@app.cell(hide_code=True)
def predict_cycle():
    guess_cycle = L.guess(
        "cycle",
        question="De grijper van deze les beweegt met 0,5 m/s, en sluiten of openen kost 0,25 s. De grijper brengt een onderdeel naar een plek op 0,75 m afstand in rechte lijn, over een wand ertussen, en komt terug voor het volgende onderdeel. Hoe lang duurt één ronde?",
        options={
            "right": "Bijna 5 s",
            "short": "1,5 s: 0,75 m bij 0,5 m/s",
            "back": "Ongeveer 3,5 s: 0,75 m heen, 0,75 m terug, en 0,5 s voor de grijper",
        },
        reveal="**Bijna 5 s: 4,9 s.** De grijper vliegt niet in een rechte lijn over de wand: de grijper gaat vier keer omhoog of omlaag, samen 0,7 m, en twee keer opzij, heen met het onderdeel en terug voor het volgende, samen 1,5 m. Dat is 2,2 m bij 0,5 m/s, 4,4 s, en 0,5 s voor sluiten en openen.",
    )
    guess_cycle
    return (guess_cycle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        De **end effector** is het gereedschap aan het eind van een robot: het deel dat het werk doet, zoals een grijper met twee vingers, een zuignap, een lasbrander of een verfspuit. Bij pick-and-place is de end effector een grijper of een zuignap.

        De robot van deze les is een **portaalrobot**: een portaal boven een tafel met drie schuifgewrichten haaks op elkaar. Een brug rijdt over twee rails langs x, een slede schuift over de brug langs y, en een verticale schuif beweegt de grijper langs z op en neer. De drie gewrichtswaarden zijn meteen de x, y en z van de grijper, zonder de sinussen en cosinussen van een arm met scharnieren. De robot heeft 3 vrijheidsgraden en kan de grijper niet draaien, en dat is voor deze klus ook niet nodig.

        Het programma van de robot is een lijst punten waar de end effector op volgorde langs gaat, en elk punt is een **waypoint**. Van het ene waypoint naar het volgende beweegt de robot in een rechte lijn. Eén cyclus van deze les heeft er zes:

        1. boven het onderdeel, op de **veilige hoogte** van 22 cm
        2. omlaag naar het onderdeel, waar de grijper sluit
        3. weer omhoog
        4. opzij, tot boven de plek in de doos
        5. omlaag naar de plek, waar de grijper opengaat
        6. weer omhoog

        Het onderdeel ligt op de tafel bij x = 0,2 m en y = 0,1 m, en de grijper houdt het onderdeel vast op z = 2 cm. In de doos laat de grijper los bij x = 0,8 m, y = 0,55 m en z = 7 cm. Daartussen staat de voorkant van de doos, de wand: van x = 0,5 tot 0,55 m, en 18 cm hoog. Op 22 cm hoogte gaat de onderkant van het onderdeel (2 cm onder de grijper) 2 cm over de wand heen.
        """),
        mo.Html(C.scene_html(L.lang)),
        mo.md(r"""
        Waarom al dat op en neer? De rechte beweging van waypoint 2 naar waypoint 4 is korter, maar gaat door de wand. Een punt op de rechte beweging van a naar b ligt op

        ```
        p = a + s · (b − a)
        ```

        waarbij s van 0 bij a tot 1 bij b loopt: bij s = 0,5 ligt p halverwege. Om een beweging te controleren bekijkt een robot veel punten langs de beweging, en vraagt bij elk punt of het punt in de wand ligt: x tussen 0,5 en 0,55 m, en z onder 0,18 m. Van de 21 punten hieronder (bij s = 0; 0,05; 0,1 enzovoort tot 1) ligt het punt bij s = 0,55 in de wand, op x = 0,53 m en z = 0,13 m.
        """),
        mo.Html(C.shortcut_html(L.lang)),
        mo.md(r"""
        Hoe lang duurt één cyclus? Elke rechte beweging duurt de lengte gedeeld door de snelheid, en de lengte is de afstand tussen de twee waypoints, √(Δx² + Δy² + Δz²). De grijper beweegt met 0,5 m/s, en sluiten of openen kost 0,25 s. Een cyclus begint waar de vorige eindigde, bij waypoint 6 boven de plek. De twee bewegingen opzij zijn elk 0,75 m, √(0,6² + 0,45²), en de vier bewegingen omhoog en omlaag samen 0,7 m: 2,2 m en 4,4 s, en 0,5 s voor de grijper. Dat geeft een **cyclustijd** van 4,9 s, of 3600 / 4,9 ≈ 735 onderdelen per uur.
        """),
        mo.Html(C.times_html(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **pick-and-place** | iets op de ene plek oppakken en op een andere plek neerzetten | — |
        | **end effector** | het gereedschap aan het eind van een robot dat het werk doet, zoals een grijper of een zuignap | — |
        | **portaalrobot** | een robot met drie schuifgewrichten haaks op elkaar boven een tafel: de gewrichtswaarden zijn x, y en z | — |
        | **waypoint** | een punt waar de end effector langs gaat; van het ene waypoint naar het volgende beweegt de end effector in een rechte lijn | `waypoints(part, spot, safe)` |
        | **veilige hoogte** | de hoogte waarop de grijper opzij beweegt, boven alles wat in de weg staat | `safe` |
        | **cyclustijd** | hoe lang één ronde van het programma duurt, tot de robot weer staat waar de ronde begon | `cycle_time(points, speed, grip)` |
        | s | hoe ver een punt langs een beweging ligt: 0 aan het begin, 1 aan het eind | `s` |
        | a + s · (b − a) | het punt bij s op de rechte beweging van a naar b | `a[0] + s * (b[0] - a[0])` |
        """),
        L.watch_out("Een check op punten kan een dunne wand tussen twee punten missen. Neem 11 punten op de kortere weg (bij s = 0; 0,1 enzovoort): het punt bij s = 0,5 ligt dan net voor de wand en het punt bij s = 0,6 net erachter, en de check laat de beweging door. De check van oefening 2 bekijkt 101 punten, ongeveer één per 8 mm op deze beweging. Ook kijkt de check alleen naar het midden van de grijper: een echte check geeft de wand een marge voor de vingers en voor het onderdeel tussen de vingers."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo programmeer en controleer je één cyclus:

    1. Schrijf de waypoints op: boven het onderdeel, omlaag, omhoog, opzij tot boven de plek, omlaag, omhoog. Beweeg alleen op de veilige hoogte opzij.
    2. Controleer elke rechte beweging van a naar b in de punten a + s · (b − a), voor s van 0 tot 1 in kleine stapjes: geen enkel punt mag in de wand liggen.
    3. Tel de tijden op: elke beweging duurt de lengte (`np.linalg.norm(b - a)`) gedeeld door de snelheid, en de grijper heeft tijd nodig om te sluiten en te openen. De som is de cyclustijd, en 3600 gedeeld door de cyclustijd is het aantal onderdelen per uur.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Twee hulpmiddelen voor deze les. `np.linalg.norm` van het verschil van twee punten is de afstand tussen de punten, en een afstand gedeeld door een snelheid is een tijd. En een punt op een rechte beweging: `_a[0] + _s * (_b[0] - _a[0])` loopt van de x van `_a` naar de x van `_b` als `_s` van 0 tot 1 loopt. Voer de cel uit.
    """)
    return


@app.cell
def example_tools():
    import numpy as np

    _a = (0.2, 0.1, 0.22)   # waypoint 3
    _b = (0.8, 0.55, 0.22)  # waypoint 4
    _d = np.linalg.norm(np.array(_b) - np.array(_a))
    print(round(_d, 2), round(_d / 0.5, 2))

    for _i in range(3):
        _s = _i / 2
        _x = _a[0] + _s * (_b[0] - _a[0])
        print(_s, round(_x, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De beweging opzij van waypoint 3 naar waypoint 4 is 0,75 m lang en duurt 1,5 s bij 0,5 m/s. De x gaat daarbij van 0,2 bij `_s` = 0, via 0,5 halverwege, naar 0,8 bij `_s` = 1. Met `_a[2]` en `_b[2]` in plaats van `_a[0]` en `_b[0]` geeft dezelfde regel de hoogte.

    Hieronder de robot tijdens één cyclus, van opzij en van boven. De schuif zet de tijd, van 0 tot 4,9 s in stappen van 0,1 s. Gestreept: het pad van de cyclus.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Tijd (s)", lambda _v: C.time_frame(_v, L.lang),
                             start=3.0, values=list(C.TIMES), role="",
                             task="Zoek het moment waarop de grijper om het onderdeel begint te sluiten, en het moment waarop de grijper het onderdeel in de doos loslaat.")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    De grijper is na 1,9 s bij het onderdeel en sluit in 0,25 s. Vanaf 2,15 s draagt de grijper het onderdeel: omhoog, opzij over de wand en omlaag de doos in, waar de grijper op 4,35 s begint open te gaan. De twee bewegingen opzij kosten 3 van de 4,9 s, en sluiten en openen samen 0,5 s, ongeveer een tiende van de cyclus.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_points():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De laatste drie waypoints

        `waypoints(part, spot, safe)` krijgt het onderdeel `part` en de plek `spot` als (x, y, z), waar de grijper sluit en waar de grijper opengaat, en de hoogte `safe` waarop de grijper opzij beweegt. De functie moet de zes waypoints van één cyclus geven, als een lijst van (x, y, z). De functie pakt de twee punten uit in `px`, `py`, `pz` en `sx`, `sy`, `sz`, en de eerste drie waypoints staan er al: boven het onderdeel, omlaag naar het onderdeel, en weer omhoog. Vervang de `...` door de laatste drie, met komma's ertussen: boven de plek, omlaag naar de plek, en weer omhoog. De check roept `waypoints((0.2, 0.1, 0.02), (0.8, 0.55, 0.07), 0.22)` aan, de opstelling van de les, en probeert vijf andere opstellingen. Het plaatje tekent je cyclus van opzij en van boven, en kleurt een beweging door de wand.
        """),
        L.task("Vul de `...` in, zodat `waypoints` alle zes waypoints van de cyclus geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_points():
    box_points = L.code_box("points", lines=10)
    box_points
    return (box_points,)


@app.cell(hide_code=True)
def check_points(box_points):
    result_points = L.check("points", box_points.value)
    result_points
    return (result_points,)


@app.cell(hide_code=True)
def hints_points():
    L.hints(
        "points",
        [
            "Stap 1 van het recept. De eerste drie waypoints gaan naar boven het onderdeel, omlaag naar het onderdeel en weer omhoog. Wat doen de laatste drie bij de plek?",
            "De laatste drie gebruiken `sx` en `sy` voor x en y. De hoogtes zijn `safe`, `sz` en `safe`.",
            "`(sx, sy, ___), (sx, sy, sz), (sx, sy, safe),`",
        ],
        why="`(sx, sy, safe), (sx, sy, sz), (sx, sy, safe)` doet bij de plek wat de eerste drie bij het onderdeel doen: opzij op de veilige hoogte, recht omlaag naar de plek, en recht weer omhoog. Voor de opstelling van de les: (0,8; 0,55; 0,22), (0,8; 0,55; 0,07) en (0,8; 0,55; 0,22).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hits():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Raakt een beweging de wand?

        `hits(a, b, wall)` krijgt het begin `a` en het eind `b` van een rechte beweging, als (x, y, z), en de wand `wall` als (`left`, `right`, `top`): de wand staat van x = `left` tot x = `right`, van de tafel tot z = `top`. De functie moet `True` geven als de beweging door de wand gaat, en `False` als de beweging vrij blijft. De loop gaat met `range(101)` over `i` van 0 tot 100, en `s = i / 100` loopt in stappen van 0,01 van 0 tot 1. Vervang de twee keer `...` door de `x` en de `z` van het punt bij `s`, uit `a` en `b`; de regel met `if` controleert dan of dat punt in de wand ligt. De y van een punt doet hier niet mee, want de wand loopt over de hele breedte van de tafel. De check roept `hits((0.2, 0.1, 0.02), (0.8, 0.55, 0.22), (0.5, 0.55, 0.18))` aan, de kortere weg van waypoint 2 naar waypoint 4, en probeert negen andere bewegingen en wanden. Het plaatje controleert negen bewegingen met je functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `hits` elk punt langs de beweging controleert."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hits():
    box_hits = L.code_box("hits", lines=11)
    box_hits
    return (box_hits,)


@app.cell(hide_code=True)
def check_hits(box_hits):
    result_hits = L.check("hits", box_hits.value)
    result_hits
    return (result_hits,)


@app.cell(hide_code=True)
def hints_hits():
    L.hints(
        "hits",
        [
            "Stap 2 van het recept. Bij `s = 0` is het punt `a`, en bij `s = 1` is het punt `b`. Waar ligt het punt daartussen?",
            "De x van het punt is de x van `a`, `a[0]`, plus `s` keer de afstand van `a[0]` naar `b[0]`. De hoogte is het derde getal van een punt, bij index 2.",
            "`x = a[0] + s * (___)`",
        ],
        why="`a[0] + s * (b[0] - a[0])` en `a[2] + s * (b[2] - a[2])` zijn de x en de z van het punt bij `s`. Op de kortere weg, bij s = 0,55: x = 0,2 + 0,55 · 0,6 = 0,53 m en z = 0,02 + 0,55 · 0,2 = 0,13 m, in de wand.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cycle():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe lang duurt één cyclus?

        `cycle_time(points, speed, grip)` krijgt de waypoints van een cyclus in `points`, de snelheid `speed` in m/s, en in `grip` hoeveel seconden de grijper nodig heeft om te sluiten of te openen. De functie moet geven hoeveel seconden één cyclus duurt. Een cyclus begint waar de vorige eindigde: `here` begint bij het laatste waypoint, `points[-1]`, en `total` begint met de grijper, `2 * grip`. De loop gaat de waypoints op volgorde langs, elk als een NumPy-array `p`, gemaakt met `np.array`. Vervang de twee keer `...`: de seconden van de beweging van `here` naar `p`, met `np.linalg.norm`, en waar de grijper daarna staat. De check roept `cycle_time([(0.2, 0.1, 0.22), (0.2, 0.1, 0.02), (0.2, 0.1, 0.22), (0.8, 0.55, 0.22), (0.8, 0.55, 0.07), (0.8, 0.55, 0.22)], 0.5, 0.25)` aan, de cyclus van de les, en probeert zes andere cycli. Het plaatje tekent je cyclustijd bij snelheden van 0,2 tot 1 m/s.
        """),
        L.task("Vul de twee keer `...` in, zodat `cycle_time` de tijden van alle bewegingen optelt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cycle():
    box_cycle = L.code_box("cycle", lines=12)
    box_cycle
    return (box_cycle,)


@app.cell(hide_code=True)
def check_cycle(box_cycle):
    result_cycle = L.check("cycle", box_cycle.value)
    result_cycle
    return (result_cycle,)


@app.cell(hide_code=True)
def hints_cycle():
    L.hints(
        "cycle",
        [
            "Stap 3 van het recept. Hoe lang duurt een beweging van een paar meter bij `speed` meter per seconde?",
            "De lengte van de beweging is `np.linalg.norm(p - here)`; deel de lengte door `speed`. Na de beweging staat de grijper bij `p`, en daar begint de volgende beweging.",
            "`total = total + np.linalg.norm(p - here) / ___`",
        ],
        why="`np.linalg.norm(p - here) / speed` is de tijd van één beweging, en `here = p` schuift de grijper door, zodat de volgende beweging begint waar deze eindigt. Voor de cyclus van de les: 2,2 m bij 0,5 m/s is 4,4 s, en 0,5 s voor de grijper maakt 4,9 s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_miss():
    mo.md(r"""
    ### Oefening 4. Een gemist onderdeel
    """)
    return


@app.cell(hide_code=True)
def choice_miss_cell():
    choice_miss = L.choice(
        "miss",
        question="Het programma van deze les draait de hele dag. Eén keer sluit de grijper naast het onderdeel en houdt de grijper niets vast. Wat doet de robot daarna?",
        options={
            "right": "De robot gaat door, en opent een lege grijper boven de doos",
            "retry": "De robot gaat weer omlaag en probeert het opnieuw, want de waypoints vormen samen een sequence, en een sequence stopt als een kind faalt",
            "stop": "De robot stopt, want de motoren merken dat de grijper leeg is",
        },
        correct="right",
        why={
            "right": "Een lijst waypoints wordt elke keer op dezelfde manier afgespeeld: niets in de lijst kijkt of het onderdeel er is. Om het te merken heeft de grijper een sensor nodig, zoals een schakelaar tussen de vingers of een camera, en het programma een check na het sluiten. In een behavior tree is dat een sequence van sluiten, vasthouden en wegbrengen: faalt vasthouden, dan stopt de sequence, en een fallback kan het opnieuw proberen.",
            "retry": "Kijkt er iets in de lijst waypoints naar wat de grijper vasthoudt?",
            "stop": "De motoren brengen de grijper naar het volgende waypoint: weten de motoren of er een onderdeel tussen de vingers zit?",
        },
    )
    choice_miss
    return (choice_miss,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1961 haalde een Unimate-robot in een fabriek van General Motors in New Jersey gietstukken uit een drukgietmachine. Niemand schreef er een programma voor in een taal: een medewerker bewoog de grijper naar elke plek, de robot legde de plek vast op een magnetische trommel, en daarna speelde de robot de lijst plekken af, steeds opnieuw. Fabrieksrobots leren de waypoints nog steeds doordat iemand de robot erlangs leidt, en spelen de lijst nog steeds af zonder naar het onderdeel te kijken. Na een bezoek aan een chocolademaker bouwde een team onder leiding van Reymond Clavel aan de EPFL in Lausanne begin jaren tachtig de deltarobot, om bonbons in dozen te leggen. De deltarobot heeft drie lichte armen: de armen komen bij de grijper samen en houden de grijper horizontaal, zodat de grijper snel kan bewegen. Deltarobots pakken en verpakken nu voedsel, pillen en elektronische onderdelen, met honderden grepen per minuut. Portaalrobots als de robot van deze les (drie schuiven haaks op elkaar) bestrijken grote oppervlakken, zoals een hele pallet.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl) gaf elk gewricht een robot één vrijheidsgraad; een portaalrobot heeft drie schuifgewrichten, en de gewrichtswaarden zijn meteen x, y en z. In [State machines en behavior trees: hoe een robot de volgende taak kiest](/course/open/rob-behavior-trees?lang=nl) koos een robot de volgende taak op grond van wat de robot waarnam. Een cyclus van pick-and-place is een vaste lijst waypoints, afgespeeld zonder te kijken: je schreef de laatste waypoints, controleerde een beweging op 101 punten tegen de wand, en telde de bewegingen en de grijper op tot een cyclustijd van 4,9 s. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Pratende programma's: hoe ROS 2 de software van een robot ordent*, wordt het programma van een robot een groep kleine programma's, en de programma's sturen elkaar berichten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_miss, result_cycle, result_hits, result_points):
    L.wrap_up(result_points, result_hits, result_cycle, choice_miss)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
