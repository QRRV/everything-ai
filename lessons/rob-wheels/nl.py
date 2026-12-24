# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-wheels. Route: course/route/lessen/robotica.yaml. Checks, de auto, de mecanumrobot, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-wheels", "nl")
    C = L.checks   # de auto, de mecanumrobot, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_speeds():
    quick_speeds = L.choice(
        "quick-speeds",
        question="Een robot met een differential drive heeft de twee wielen 0,2 m uit elkaar. Het linkerwiel draait op 0,2 m/s en het rechterwiel op 0,4 m/s. Hoe snel rijdt de robot, en hoe snel draait de robot?",
        options={
            "right": "0,3 m/s, en 1 radiaal per seconde naar links",
            "sum": "0,6 m/s, en 1 radiaal per seconde naar links, want beide wielen duwen de robot vooruit",
            "turn": "0,3 m/s, en 1 radiaal per seconde naar rechts",
        },
        correct="right",
        why={
            "right": "Het midden van de robot rijdt op het gemiddelde, (0,2 + 0,4) / 2 = 0,3 m/s, en de robot draait met het verschil gedeeld door de afstand tussen de wielen, (0,4 − 0,2) / 0,2 = 1 radiaal per seconde. Het rechterwiel is sneller, en de robot draait naar links.",
            "sum": "Het midden van de robot ligt halverwege de twee wielen: gaat het midden even snel als beide wielen samen? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "turn": "Het rechterwiel is het snelste: welke kant draait de robot op als het rechterwiel voorloopt? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_speeds
    return (quick_speeds,)


@app.cell(hide_code=True)
def quick_check_sideways():
    quick_sideways = L.choice(
        "quick-sideways",
        question="Waarom kan een robot met een differential drive niet zijwaarts schuiven?",
        options={
            "right": "De wielen rollen alleen langs de koers",
            "dof": "De robot heeft alleen twee vrijheidsgraden op een vloer, één voor elke motor",
            "free": "Het kleine vrije wiel houdt de robot op de plek",
        },
        correct="right",
        why={
            "right": "Een wiel rolt vooruit en achteruit en schuift niet langs de as. Beide aangedreven wielen zitten op één as: de robot kan langs de koers rijden en draaien, en voor een plek opzij draait de robot eerst.",
            "dof": "Op een vloer heeft de robot drie vrijheidsgraden: x, y en de koers. Wat beperkt de richtingen waarin de robot op elk moment kan bewegen? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "free": "Het vrije wiel draait alle kanten op en houdt niets tegen: wat laten de twee aangedreven wielen toe? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_sideways
    return (quick_sideways,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) reed een robot op twee aangedreven wielen langs de koers en draaide de robot, en voor een plek ernaast moest de robot eerst draaien. Veel robots op wielen hebben andere wielen. Een auto stuurt met de voorwielen, net als elke robot met dezelfde bouw: draaien op de plek lukt niet, en de lengte bepaalt hoe krap de bocht kan zijn. Robots in magazijnen en bij RoboCup-wedstrijden rollen vaak op wielen met kleine rolletjes langs de rand, en schuiven alle kanten op zonder te draaien. In deze les reken je uit hoe krap een auto draait, hoe ver elk voorwiel draait, en hoe snel elk van de vier wielen van zo'n robot draait voor een gegeven beweging. De wielen bepalen welke bewegingen een robot op elk moment kan maken, en elk plan voor het pad moet binnen deze bewegingen blijven.

    **Een voorbeeld uit het dagelijks leven.** Een auto kan niet zijwaarts een parkeervak naast de auto in schuiven: de bestuurder rijdt achteruit het vak in, in twee bogen, met het stuur eerst de ene kant op en daarna de andere. Een winkelwagen met vier zwenkwielen duw je zijwaarts in zo'n gat, zonder te draaien.
    """)
    return


@app.cell(hide_code=True)
def predict_uturn():
    guess_uturn = L.guess(
        "uturn",
        question="Een auto heeft 2,7 m tussen de voor- en de achteras, en draait de voorwielen hooguit 35°. De auto wil in één keer keren, in een straat van 10 m van stoeprand tot stoeprand. Past dat?",
        options={
            "right": "Nee, de auto moet één keer achteruit: keren in drie steken",
            "fits": "Ja, ruim, want de auto is korter dan 5 m en de straat is twee keer zo breed",
            "just": "Ja, met een paar centimeter over",
        },
        reveal="**Nee, de auto moet één keer achteruit.** Met de voorwielen op 35° rijdt het midden van de achteras een cirkel met een straal van 2,7 / tan 35° = 3,86 m. Het buitenste voorwiel staat verder van het middelpunt van deze cirkel: 5,38 m. Deze cirkel is 10,76 m breed, de draaicirkel van de auto, en keren in één keer kost ongeveer zoveel van stoeprand tot stoeprand: meer dan de 10 m van de straat. Keren gaat in drie steken: vooruit, achteruit en weer vooruit.",
    )
    guess_uturn
    return (guess_uturn,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een auto stuurt met de voorwielen, en de achterwielen wijzen altijd recht vooruit. Net als de wielen van een differential drive rollen de wielen van een auto vooruit en achteruit, zonder opzij te schuiven. Alle vier rollen alleen zonder schuiven als de auto om één punt draait, het middelpunt van de bocht, met de as van elk wiel gericht op dit middelpunt. De twee achterwielen delen één vaste as, en het middelpunt ligt op de lijn van de achteras: links van de auto in een bocht naar links.

        Denk aan één voorwiel in het midden van de vooras, gedraaid over de **stuurhoek** δ, de Griekse letter delta. De afstand tussen de voor- en de achteras is de **wielbasis** L. Het midden van de achteras, het midden van de vooras en het middelpunt vormen een driehoek met een rechte hoek bij de achteras, en de hoek bij het middelpunt is ook δ. De tangens van een hoek (tan) is de zijde tegenover de hoek gedeeld door de zijde ernaast:

        ```
        tan δ = L / R
        R = L / tan δ
        ```

        R is de straal van de cirkel van het midden van de achteras. Hoe groter de stuurhoek, hoe krapper de cirkel: met L = 2,7 m geeft 20° een straal van 7,42 m, en 35° geeft 3,86 m: zo ver kan de auto van de gok sturen. Een auto kan niet op de plek draaien: een straal van 0 vraagt een stuurhoek van 90°. Hieronder deze auto van boven in de krapste bocht, met de neus omhoog. De gestreepte lijnen lopen langs de assen van de wielen en komen samen in het middelpunt.
        """),
        mo.Html(C.car_html(L.lang)),
        mo.md(r"""
        De echte voorwielen staan niet in het midden. Het binnenste voorwiel staat aan de kant van de bocht, de helft van de **spoorbreedte** T dichter bij het middelpunt. De spoorbreedte is de afstand tussen het linker- en het rechterwiel. Het buitenste voorwiel staat een halve spoorbreedte verder weg. Beide assen wijzen pas naar het middelpunt als het binnenste wiel verder draait dan het buitenste:

        ```
        inner = arctan(L / (R − T / 2))
        outer = arctan(L / (R + T / 2))
        ```

        De arctangens (arctan) gaat terug van een tangens naar de hoek. Dit is **Ackermann-besturing**: stangen tussen de voorwielen draaien het binnenste wiel verder dan het buitenste. Met T = 1,6 m draait het binnenste wiel van de auto van de gok in de krapste bocht 41,5° en het buitenste 30,1°. Draaiden beide even ver, dan wezen de assen naar twee verschillende middelpunten, en schuurden de banden over de weg.

        Het buitenste voorwiel rijdt de wijdste cirkel, op √((R + T / 2)² + L²) = 5,38 m van het middelpunt. De **draaicirkel** van de auto is twee keer zo breed, 10,76 m: ongeveer de ruimte van stoeprand tot stoeprand voor keren in één keer.
        """),
        mo.Html(C.uturn_html(L.lang)),
        mo.md(r"""
        **Wielen met rolletjes.** Een gewoon wiel rolt vooruit en achteruit, en staat opzij stil. Een **omniwiel** heeft kleine vrije rolletjes langs de rand, elk op een as langs de rand. De motor laat het wiel vooruit en achteruit rollen, en opzij schuift het wiel over de rolletjes. Drie of vier omniwielen onder verschillende hoeken laten een robot alle kanten op rijden en tegelijk draaien. Een **mecanumwiel** heeft de rolletjes onder 45°. Het rolletje op de vloer rolt vrij dwars op de eigen as, en het wiel kan alleen langs deze as duwen: onder 45°, naar voren en naar één kant.
        """),
        mo.Html(C.wheels_html(L.lang)),
        mo.md(r"""
        Een mecanumrobot rolt op vier van deze wielen, in twee gespiegelde soorten. Van boven gezien lopen de rolletjes op de vloer van linksvoor en rechtsachter van linksachter naar rechtsvoor: vooruit draaiend duwen deze twee de robot naar voren en naar rechts. De rolletjes van de andere twee lopen de andere kant op, en duwen naar voren en naar links. Alle vier vooruit: de krachten opzij heffen elkaar op, en de robot rijdt rechtdoor. Linksvoor en rechtsachter achteruit en de andere twee vooruit: nu heffen de krachten naar voren en naar achteren elkaar op, en de robot schuift naar links zonder te draaien.

        De snelheid van elk wiel heeft drie delen, voor een beweging van vx vooruit en vy naar links, in m/s, en een draai ω in radialen per seconde. Elk wiel krijgt vx. Een wiel dat naar voren en naar links duwt krijgt +vy, en een wiel dat naar voren en naar rechts duwt −vy. En voor de draai krijgen de wielen links −K · ω en de wielen rechts +K · ω, net als bij een differential drive. K is de halve afstand tussen de assen plus de halve afstand tussen de zijkanten: 0,2 + 0,15 = 0,35 m voor de robot van deze les. Allebei tellen mee, want elk wiel duwt onder 45°. Eén rij per wiel, met de getallen waarmee vx, vy en ω vermenigvuldigd worden:

        | Wiel | Vooruit draaiend duwt het wiel | vx | vy | ω |
        |---|---|---|---|---|
        | linksvoor | naar voren en naar rechts | 1 | −1 | −K |
        | rechtsvoor | naar voren en naar links | 1 | 1 | K |
        | linksachter | naar voren en naar links | 1 | ? | ? |
        | rechtsachter | naar voren en naar rechts | 1 | ? | ? |

        Met de vier rijen in een matrix M geeft één matrixproduct alle vier de snelheden: M @ [vx, vy, ω]. In oefening 3 vul je de twee rijen met vraagtekens in.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **stuurhoek** | hoe ver een auto de voorwielen draait, als de hoek δ van een wiel in het midden van de vooras | `steer` |
        | **wielbasis** | L, de afstand tussen de voor- en de achteras | `wheelbase` |
        | **spoorbreedte** | T, de afstand tussen het linker- en het rechterwiel | `track` |
        | **Ackermann-besturing** | besturing waarbij het binnenste voorwiel verder draait dan het buitenste, zodat de assen van alle vier de wielen in één middelpunt samenkomen | `ackermann_angles(radius, wheelbase, track)` |
        | **draaicirkel** | de cirkel van het buitenste voorwiel bij de grootste stuurhoek; ongeveer de breedte voor keren in één keer | — |
        | **omniwiel** | een wiel met vrije rolletjes langs de rand: het wiel rolt vooruit en achteruit, en schuift opzij | — |
        | **mecanumwiel** | een wiel met vrije rolletjes onder 45°: het wiel duwt naar voren en naar één kant | `wheel_speeds(vx, vy, omega)` |
        | tan, arctan | de tangens van een hoek, en de arctangens, die van een tangens teruggaat naar de hoek | `np.tan`, `np.arctan` |
        | graden, radialen | `np.radians` zet graden om in radialen, en `np.degrees` radialen in graden | `np.radians(35)`, `np.degrees` |
        | δ, L, T, R | de stuurhoek, de wielbasis, de spoorbreedte en de straal van de bocht | `steer`, `wheelbase`, `track`, `radius` |
        """),
        L.watch_out("De vrijheid van rolletjes kost iets. Rolletjes slijten, verzamelen vuil en slippen meer dan een gewone band: het tellen van wielomwentelingen zegt een mecanumrobot minder precies waar de robot staat, en op een ruwe vloer hobbelt de robot bij elke overgang van het ene rolletje naar het volgende. Een robot zonder reden om opzij te schuiven rolt meestal op gewone wielen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo reken je uit hoe een auto of een mecanumrobot beweegt:

    1. Een auto: zet de stuurhoek om in radialen met `np.radians`. Het midden van de achteras rijdt een cirkel met een straal van R = L / tan δ.
    2. De voorwielen: het binnenste draait arctan(L / (R − T / 2)), het buitenste arctan(L / (R + T / 2)). `np.degrees` zet de hoeken terug in graden.
    3. Een mecanumrobot: neem voor elk wiel vx, tel +vy of −vy op naar de kant waar het wiel heen duwt, en tel −K · ω op aan de linkerkant of +K · ω aan de rechterkant.
    4. Zet de vier rijen in een matrix M en vermenigvuldig met de beweging: `M @ np.array([vx, vy, omega])` geeft alle vier de wielsnelheden in één keer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Drie hulpmiddelen van NumPy voor deze les. `np.tan` wil een hoek in radialen, en `np.radians` zet graden om in radialen. `np.arctan` gaat terug van een tangens naar een hoek in radialen, en `np.degrees` maakt daar graden van. En `@` vermenigvuldigt een matrix met een vector: elke rij van de matrix geeft één getal. Voer de cel uit.
    """)
    return


@app.cell
def example_tools():
    import numpy as np

    _angle = 45   # graden
    _slope = np.tan(np.radians(_angle))
    print(round(_slope, 3))

    _back = np.degrees(np.arctan(_slope))
    print(round(_back, 1))

    _rows = np.array([[1, 1], [1, -1]])
    print(_rows @ np.array([0.3, 0.1]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De tangens van 45° is 1: een helling van één meter omhoog voor elke meter opzij. `np.arctan` maakt van 1 weer π / 4 radialen, en `np.degrees` maakt daar 45° van. De eerste rij van `_rows` telt de twee getallen op, 0,3 + 0,1 = 0,4, en de tweede rij trekt het tweede getal van het eerste af, 0,3 − 0,1 = 0,2. In oefening 3 geeft een matrix met vier rijen op dezelfde manier de snelheden van vier wielen.

    Hieronder de mecanumrobot van deze les van boven, met de neus omhoog, op 0,5 m/s zonder te draaien. De schuif zet de richting van de beweging, in graden vanaf rechtdoor, tegen de klok in: 90° is naar links. De pijlen naast de wielen geven hoe snel elk wiel draait, met vooruit naar boven. Sleep de schuif.
    """)
    return


@app.cell(hide_code=True)
def explore_direction_cell():
    explore_direction = L.explore("direction", "Richting (graden)", lambda _v: C.direction_frame(_v, L.lang),
                                  start=90, values=list(C.DIRECTIONS), role="",
                                  task="Zoek de richtingen waarin twee wielen stilstaan, en de richting waarin alle vier achteruit draaien.")
    explore_direction
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 0° draaien alle vier de wielen op 0,5 m/s vooruit, en bij 180° alle vier achteruit. Bij 90° draaien linksvoor en rechtsachter achteruit en de andere twee vooruit: opzij schuiven naar links. Bij 45°, 135°, 225° en 315° staan twee wielen stil, en duwen de andere twee de robot langs de rolletjes. In elke richting draaien de twee wielen op een diagonaal even snel, want de robot draait niet: alleen een draai ω maakt verschil tussen deze twee.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_radius():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe krap draait een auto?

        `turning_radius(wheelbase, steer)` krijgt de `wheelbase` van een auto in meters en de stuurhoek `steer` in graden, en moet de straal geven van de cirkel van het midden van de achteras. Vervang de `...`, met `np.tan` en `np.radians`. De check roept `turning_radius(2.7, 35.0)` aan, de auto van de gok, en probeert zes andere auto's. Het plaatje rijdt je cirkels bij 35°, 30° en 20°.
        """),
        L.task("Vul de `...` in, zodat `turning_radius` de straal van de bocht geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_radius():
    box_radius = L.code_box("radius", lines=7)
    box_radius
    return (box_radius,)


@app.cell(hide_code=True)
def check_radius(box_radius):
    result_radius = L.check("radius", box_radius.value)
    result_radius
    return (result_radius,)


@app.cell(hide_code=True)
def hints_radius():
    L.hints(
        "radius",
        [
            "Stap 1 van het recept. Welke zijde van de driehoek van de auto is de wielbasis, en welke de straal, gezien vanuit de hoek bij het middelpunt?",
            "De tangens van de stuurhoek is de wielbasis gedeeld door de straal, en de straal is dan de wielbasis gedeeld door de tangens. `np.tan` wil de hoek in radialen.",
            "`return wheelbase / np.tan(___)`",
        ],
        why="`wheelbase / np.tan(np.radians(steer))` zet de stuurhoek om in radialen, neemt de tangens en deelt de wielbasis erdoor: voor 2,7 m en 35° is dat 2,7 / 0,700 = 3,86 m. Bij 45° is de tangens 1, en is de straal even lang als de wielbasis.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_angles():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Twee voorwielen, één middelpunt

        `ackermann_angles(radius, wheelbase, track)` krijgt de `radius` van een bocht naar links, en de `wheelbase` en `track` van de auto, en moet de hoeken van het binnenste en het buitenste voorwiel geven, in graden, zodat beide assen naar het middelpunt wijzen. Vervang de twee keer `...`: `inner` en `outer`, met `np.arctan` en `np.degrees`. De check roept `ackermann_angles(5.0, 2.7, 1.6)` aan en probeert zes andere bochten en auto's. Het plaatje tekent je voorwielen met de assen.
        """),
        L.task("Vul de twee keer `...` in, zodat `ackermann_angles` de hoeken van de twee voorwielen geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_angles():
    box_angles = L.code_box("angles", lines=9)
    box_angles
    return (box_angles,)


@app.cell(hide_code=True)
def check_angles(box_angles):
    result_angles = L.check("angles", box_angles.value)
    result_angles
    return (result_angles,)


@app.cell(hide_code=True)
def hints_angles():
    L.hints(
        "angles",
        [
            "Stap 2 van het recept. Als het midden van de auto `radius` van het middelpunt staat, hoe ver staat het binnenste voorwiel dan, gemeten langs de achteras?",
            "Het binnenste wiel staat `radius - track / 2` van het middelpunt, het buitenste `radius + track / 2`. Elke hoek is de arctangens van de wielbasis gedeeld door deze afstand.",
            "`inner = np.degrees(np.arctan(wheelbase / (radius - track / 2)))` en `outer = ___`",
        ],
        why="`np.arctan(wheelbase / (radius - track / 2))` is de hoek van het binnenste wiel in radialen, en `np.degrees` maakt er graden van; het buitenste wiel heeft `+` op dezelfde plek. Bij een straal van 5 m: arctan(2,7 / 4,2) = 32,7° en arctan(2,7 / 5,8) = 25,0°. Hoe dichter bij het middelpunt, hoe verder een wiel draait.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wheels():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Vier wielen, alle kanten op

        `wheel_speeds(vx, vy, omega)` krijgt hoe snel de mecanumrobot vooruit moet, `vx`, en naar links, `vy`, in m/s, en hoe snel de robot naar links moet draaien, `omega`, in radialen per seconde. De functie moet de snelheden van de vier wielen geven, in de volgorde linksvoor, rechtsvoor, linksachter, rechtsachter. De matrix `M` heeft één rij per wiel, met de getallen waarmee `vx`, `vy` en `omega` vermenigvuldigd worden, en de rijen van de twee voorwielen staan er al. Vervang de twee keer `...` door de rijen van de twee achterwielen, met `K`, 0,35 m, zoals in de tabel bij het idee. In de laatste regel vermenigvuldigt `@` de matrix `M` met `np.array([vx, vy, omega])`, net als in het uitgewerkte voorbeeld. De check roept `wheel_speeds(0.0, 0.3, 0.0)` aan, opzij schuiven naar links, en probeert zeven andere bewegingen. Het plaatje laat de robot rijden met je wielsnelheden: vooruit, naar links, een kwartslag, en weer vooruit.
        """),
        L.task("Vul de twee keer `...` in, zodat `wheel_speeds` de snelheden van alle vier de wielen geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_wheels():
    box_wheels = L.code_box("wheels", lines=12)
    box_wheels
    return (box_wheels,)


@app.cell(hide_code=True)
def check_wheels(box_wheels):
    result_wheels = L.check("wheels", box_wheels.value)
    result_wheels
    return (result_wheels,)


@app.cell(hide_code=True)
def hints_wheels():
    L.hints(
        "wheels",
        [
            "Stap 3 van het recept. Het wiel linksachter duwt dezelfde kant op als een van de voorwielen, en staat aan dezelfde kant als het andere: welk is welk?",
            "Het wiel linksachter duwt naar voren en naar links, net als het wiel rechtsvoor, en krijgt `1` voor `vy`; het wiel staat links en krijgt `-K` voor de draai. Het wiel rechtsachter duwt zoals linksvoor, en staat rechts.",
            "`[1, 1, -K]` voor het wiel linksachter, en `[1, ___, K]` voor het wiel rechtsachter",
        ],
        why="Het wiel linksachter duwt naar voren en naar links, `+vy`, en staat links, `-K`: `[1, 1, -K]`. Het wiel rechtsachter duwt naar voren en naar rechts, `-vy`, en staat rechts, `+K`: `[1, -1, K]`. Voor opzij schuiven naar links op 0,3 m/s zijn de vier snelheden −0,3; 0,3; 0,3 en −0,3 m/s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.md(r"""
    ### Oefening 4. Het gat in
    """)
    return


@app.cell(hide_code=True)
def choice_gap_cell():
    choice_gap = L.choice(
        "gap",
        question="Drie robots staan in een magazijn, elk met de neus naar een stelling, met een vrije plek 0,5 m links van de robot. Welke robot komt op deze plek terwijl de robot de hele tijd naar de stelling blijft kijken?",
        options={
            "right": "De robot op vier mecanumwielen",
            "car": "De robot met autobesturing, met de voorwielen helemaal naar links gedraaid",
            "diff": "De robot met een differential drive: draaien op de plek, rijden en terugdraaien gaat prima",
        },
        correct="right",
        why={
            "right": "De wielen laten de robot schuiven: linksvoor en rechtsachter draaien achteruit, de andere twee vooruit, en de robot gaat 0,5 m naar links terwijl de robot naar de stelling blijft kijken. Een auto komt er alleen door te parkeren, vooruit en achteruit, en een differential drive alleen door te draaien.",
            "car": "Met gedraaide voorwielen rijdt een auto een cirkel om een middelpunt op de lijn van de achteras: komt de auto naar links zonder ook vooruit of achteruit te rijden?",
            "diff": "Draaien op de plek draait de robot weg van de stelling: kunnen de twee wielen de robot naar links brengen terwijl de robot naar de stelling kijkt?",
        },
    )
    choice_gap
    return (choice_gap,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Besturing met een binnenste wiel dat verder draait dan het buitenste is ouder dan de auto. Erasmus Darwin, een Engelse arts, beschreef zo'n besturing voor rijtuigen in de jaren 1750. In 1816 kreeg Georg Lankensperger, rijtuigmaker aan het hof in München, een Beiers privilege voor een besturing waarbij elk voorwiel om een eigen draaipunt draait. Rudolph Ackermann, de agent van Lankensperger in Londen, nam er in 1818 patent op voor rijtuigen met vier wielen, en de naam Ackermann bleef hangen. Wielen met vrije rolletjes langs de rand gaan op zijn minst terug tot een Amerikaans patent van J. Grabowiecki uit 1919. Bengt Ilon, ingenieur bij het Zweedse bedrijf Mecanum AB, bedacht het mecanumwiel met de rolletjes onder 45°, en kreeg er in de jaren zeventig een Amerikaans patent op; de Amerikaanse marine kocht de rechten in de jaren tachtig. Mecanumwielen verplaatsen nu heftrucks, rolstoelen en robots in krappe ruimtes, waar opzij schuiven nodig is, en omniwielen rollen onder veel kleine voetbalrobots bij RoboCup: een team van Cornell University bracht omniwielen in 2000 naar de wedstrijd.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) reed een robot langs de koers en draaide de robot, en voor een plek ernaast moest de robot eerst draaien. In deze les zag je twee andere manieren om te rollen. Een auto draait de voorwielen zo dat de assen van alle vier de wielen in één middelpunt samenkomen: je rekende de straal van de bocht uit, R = L / tan δ, en de hoeken van de twee voorwielen. Een robot op mecanumwielen schuift alle kanten op: je gaf elk wiel een rij in een matrix, en één matrixproduct gaf alle vier de wielsnelheden. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Oppakken en neerzetten: pick-and-place*, gaat het van robots op wielen naar een robot boven een tafel, met een onderdeel om op te pakken en ergens anders neer te zetten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_gap, result_angles, result_radius, result_wheels):
    L.wrap_up(result_radius, result_angles, result_wheels, choice_gap)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
