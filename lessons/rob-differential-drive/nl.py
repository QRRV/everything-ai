# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-differential-drive. Route: course/route/lessen/robotica.yaml. Checks, de robot, de standen van de slider en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-differential-drive", "nl")
    C = L.checks   # de robot met twee wielen, de standen van de slider, speeds en step van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl) en [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_vacuum():
    quick_vacuum = L.choice(
        "quick-vacuum",
        question="Hoeveel vrijheidsgraden heeft een robotstofzuiger op een vlakke vloer?",
        options={
            "right": "Drie",
            "two": "Twee, één voor elke wielmotor, want elke motor geeft een manier van bewegen erbij",
            "six": "Zes",
        },
        correct="right",
        why={
            "right": "x en y voor de plek, en één hoek voor de richting waarin de robot kijkt: drie getallen, met twee wielmotoren.",
            "two": "Tel de getallen, en niet de motoren: hoeveel getallen zeggen waar een lichaam op een vlakke vloer is? Zie [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl).",
            "six": "Zes hoort bij een lichaam vrij in de lucht of in water: komt een robotstofzuiger los van de vloer? Zie [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl).",
        },
    )
    quick_vacuum
    return (quick_vacuum,)


@app.cell(hide_code=True)
def quick_check_tank():
    quick_tank = L.choice(
        "quick-tank",
        question="Een tank bevat 10 liter water, en er stroomt 2 liter per minuut uit. Je zet één stap van Euler met een tijdstap van 0,5 minuut. Hoeveel water zit er na deze stap nog in?",
        options={
            "right": "9 liter",
            "minute": "8 liter, want er stroomt elke minuut 2 liter uit",
            "half": "9,5 liter",
        },
        correct="right",
        why={
            "right": "Een stap van Euler telt de snelheid van verandering keer de tijdstap erbij op: 10 + (−2) · 0,5 = 9 liter.",
            "minute": "Dit is een stap van een hele minuut: hoe lang duurt één stap hier? Zie [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl).",
            "half": "Dan zou er in de stap 0,5 liter uit stromen: wat vermenigvuldig je met de tijdstap? Zie [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl).",
        },
    )
    quick_tank
    return (quick_tank,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl) had een robotstofzuiger drie vrijheidsgraden op de vloer en twee wielmotoren. In [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl) bracht een stap van Euler een grootheid verder met de snelheid van verandering. Deze les brengt de twee samen. Een robot met twee aangedreven wielen stuurt door de wielen met verschillende snelheden te laten draaien. Uit de twee snelheden reken je uit hoe snel de robot rijdt en hoe snel de robot draait, en met stappen van Euler waar de robot heen gaat: een rechte lijn, een cirkel of een draai op de plek. Robotstofzuigers, magazijnrobots en elektrische rolstoelen rijden zo, en de volgende lessen bouwen hierop voort: een robot houdt bij waar de robot is, en stuurt naar een doel.

    **Een voorbeeld uit het dagelijks leven.** Een graafmachine op rupsbanden heeft geen stuur. Voor een bocht naar links laat de bestuurder de rechterrups sneller lopen dan de linker, en voor een draai op de plek lopen de twee rupsen in tegengestelde richting. Een elektrische rolstoel stuurt op dezelfde manier, met twee grote wielen met elk een eigen motor.
    """)
    return


@app.cell(hide_code=True)
def predict_circle():
    guess_circle = L.guess(
        "circle",
        question="Een robot heeft de twee wielen 0,2 m uit elkaar. Het linkerwiel draait op 0,1 m/s en het rechterwiel op 0,3 m/s, en beide houden deze snelheid. Welk pad rijdt de robot?",
        options={
            "right": "Een cirkel, steeds opnieuw",
            "spiral": "Een spiraal naar binnen, met elke ronde dichter bij het middelpunt",
            "line": "Een rechte lijn, een beetje naar links",
        },
        reveal="**Een cirkel, steeds opnieuw.** De robot rijdt op het gemiddelde van de twee wielen, (0,1 + 0,3) / 2 = 0,2 m/s, en draait met het verschil gedeeld door de afstand tussen de wielen, (0,3 − 0,1) / 0,2 = 1 radiaal per seconde. Beide getallen blijven gelijk, en de robot blijft even snel draaien: een cirkel met een straal van 0,2 / 1 = 0,2 m, één keer rond in 2π / 1 ≈ 6,3 seconden. Het rechterwiel is sneller, en de cirkel gaat naar links.",
    )
    guess_circle
    return (guess_circle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een robot met een **differential drive** heeft twee wielen op één as, elk met een eigen motor, en één of twee kleine losse wielen: deze wielen houden de robot overeind. De robot stuurt door de twee wielen met verschillende snelheden te laten draaien. Noem de snelheid van het linkerwiel l en van het rechterwiel r, in meter per seconde, en de afstand tussen de wielen W. Het midden van de robot rijdt dan op het gemiddelde van de twee snelheden, en de robot draait met het verschil gedeeld door W:

        ```
        v = (l + r) / 2
        ω = (r − l) / W
        ```

        v is in meter per seconde, en ω, de Griekse letter omega, in radialen per seconde. Met een sneller rechterwiel is ω positief en draait de robot naar links, tegen de klok in: dezelfde kant op als hoeken in de coördinaten van het vlak. Dit is de **kinematica** van de robot: hoe de snelheden van de wielen de beweging van de robot worden, zonder de krachten erachter.

        De plek van de robot vraagt om drie getallen, de drie vrijheidsgraden op de vloer: de x en y van het midden, en de **koers** θ, de richting waarin de robot kijkt, als hoek in radialen vanaf de x-as. Samen vormen deze drie getallen de **pose** (x, y, θ) van de robot. De pose verandert in de tijd: x en y veranderen met de snelheid v in de richting θ, en θ verandert met de snelheid ω. Een stap van Euler met een tijdstap dt brengt de pose verder:

        ```
        x = x + v · cos θ · dt
        y = y + v · sin θ · dt
        θ = θ + ω · dt
        ```

        Elke stap gebruikt de koers aan het begin van de stap, zoals elke stap van Euler de snelheid van verandering aan het begin gebruikt. Met vaste wielsnelheden blijven v en ω gelijk. Gelijke snelheden geven ω = 0: een rechte lijn. Gelijke snelheden in tegengestelde richting geven v = 0: een draai op de plek. Elk ander paar rijdt een cirkel met een straal van v / ω. Hieronder de robot van boven, met het linkerwiel op 0,1 en het rechterwiel op 0,3 m/s, en drie paden van tien seconden, elk vanaf een eigen start.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        De cirkel heeft een straal van 0,2 m, met het middelpunt 0,2 m links van het midden van de robot. De spiraal laat zien wat veranderende snelheden doen: het linkerwiel blijft op 0,3 m/s en het rechterwiel versnelt van 0,05 naar 0,3 m/s, ω krimpt tot 0, en de cirkel vouwt open tot de robot rechtdoor rijdt. Een paar paren wielsnelheden, met W = 0,2 m:

        | Links | Rechts | v (m/s) | ω (rad/s) | Pad |
        |---|---|---|---|---|
        | 0,2 | 0,2 | 0,2 | 0 | rechtdoor |
        | 0,1 | 0,3 | 0,2 | 1 | cirkel naar links, straal 0,2 m |
        | 0,3 | 0,1 | 0,2 | −1 | cirkel naar rechts, straal 0,2 m |
        | −0,2 | 0,2 | 0 | 2 | op de plek, naar links |

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **differential drive** | een manier om een robot aan te drijven met twee wielen op één as, elk met een eigen motor: gelijke snelheden rijden rechtdoor, verschillende snelheden draaien | `speeds(left, right)` |
        | **kinematica** | hoe de snelheden van de wielen of de gewrichten van een robot de beweging van de robot worden, zonder de krachten erachter | `v`, `omega` |
        | **koers** | de richting waarin een robot kijkt, als hoek in radialen vanaf de x-as; een draai naar links is positief | `heading` |
        | **pose** | waar een robot is en welke kant de robot op kijkt: op een vloer de x en y van het midden en de koers | `(x, y, heading)` |
        | v, ω | hoe snel het midden van de robot rijdt, in m/s, en hoe snel de robot draait, in radialen per seconde | `v`, `omega` |
        | W | de afstand tussen de twee wielen, in meter | `WIDTH` |
        """),
        L.watch_out("De formules gaan ervan uit dat de wielen rollen zonder te slippen. Op een dik vloerkleed, een natte vloer of een helling slipt een wiel een beetje, en de echte robot raakt van het berekende pad af. Een robot met alleen de wielen als houvast raakt langzaam kwijt waar de robot is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo volg je een robot met twee aangedreven wielen:

    1. Het midden van de robot rijdt op het gemiddelde van de twee wielsnelheden: dit is v.
    2. De robot draait met het verschil, het rechterwiel min het linkerwiel, gedeeld door de afstand tussen de wielen: dit is ω, positief bij een draai naar links.
    3. Breng de pose één stap van Euler van dt seconden verder: x met v · cos θ · dt, y met v · sin θ · dt, en θ met ω · dt.
    4. Herhaal stap 3 zolang de robot rijdt. Met vaste snelheden is het pad een cirkel met een straal van v / ω, of een rechte lijn als ω 0 is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De robot van de gok: wielen 0,2 m uit elkaar, het linkerwiel op 0,1 m/s en het rechterwiel op 0,3 m/s. De cel doet stap 1 en 2 van het recept, en rekent daarna de straal van de cirkel uit en hoeveel seconden één ronde duurt. Voer de cel uit.
    """)
    return


@app.cell
def example_drive():
    import numpy as np

    _left = 0.1
    _right = 0.3
    _width = 0.2

    _v = (_left + _right) / 2
    _omega = (_right - _left) / _width
    print(round(_v, 3), round(_omega, 3))

    _radius = _v / _omega
    print(round(_radius, 3), round(2 * np.pi / _omega, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De robot rijdt 0,2 m/s en draait 1 radiaal per seconde: een cirkel met een straal van 0,2 m, één keer rond in 6,28 seconden, want een hele draai is 2π radialen.

    Hieronder blijft het linkerwiel op 0,2 m/s, en de slider zet de snelheid van het rechterwiel, van −0,2 tot 0,4 m/s. Het paneel toont het pad van de robot in acht seconden, vanaf de oorsprong, met de neus omhoog. De open stip is de start, en de robot staat aan het eind van het pad. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_right_cell():
    explore_right = L.explore("right", "rechterwiel (m/s)", lambda r: C.right_frame(r, L.lang), start=0.3,
                              values=list(C.RIGHTS), role="",
                              task="Zoek de snelheid waarbij de robot rechtdoor rijdt, en de snelheid waarbij de robot op de plek draait.")
    explore_right
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 0,2 m/s draaien beide wielen even snel, en de robot rijdt rechtdoor: 1,6 m in acht seconden. Bij −0,2 m/s draait het rechterwiel even snel achteruit als het linkerwiel vooruit: v = 0, en de robot draait op de plek. Bij 0 m/s staat het rechterwiel stil, en de robot draait eromheen. Hoe meer de twee snelheden verschillen, hoe kleiner de cirkel, en het snellere wiel bepaalt de kant: een sneller rechterwiel draait de robot naar links.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_speeds():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe snel rijdt en draait de robot?

        `speeds(left, right)` krijgt de snelheden van het linker- en het rechterwiel in m/s, en moet geven hoe snel de robot rijdt en hoe snel de robot draait. De afstand tussen de wielen is `WIDTH`, 0,2 m. Vervang de twee keer `...`: `v`, de snelheid van het midden van de robot, en `omega`, hoe snel de robot draait in radialen per seconde, positief naar links. De check roept `speeds(0.1, 0.3)` aan, de robot van de gok, en probeert zes andere paren, waaronder twee gelijke snelheden en twee tegengestelde. Het plaatje rijdt zes seconden met je `v` en `omega`, voor drie paren wielsnelheden.
        """),
        L.task("Vul de twee keer `...` in, zodat `speeds` geeft hoe snel de robot rijdt en hoe snel de robot draait."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speeds():
    box_speeds = L.code_box("speeds", lines=6)
    box_speeds
    return (box_speeds,)


@app.cell(hide_code=True)
def check_speeds(box_speeds):
    result_speeds = L.check("speeds", box_speeds.value)
    result_speeds
    return (result_speeds,)


@app.cell(hide_code=True)
def hints_speeds():
    L.hints(
        "speeds",
        [
            "Stap 1 en 2 van het recept. Rijdt het ene wiel 0,1 m/s en het andere 0,3 m/s, hoe snel gaat dan het punt halverwege?",
            "`v` is het gemiddelde van `left` en `right`. `omega` is het rechterwiel min het linkerwiel, gedeeld door de afstand tussen de twee.",
            "`v = (left + right) / 2` en `omega = (right - left) / ___`",
        ],
        why="`(left + right) / 2` is de snelheid van het midden van de robot, halverwege de wielen, en `(right - left) / WIDTH` is hoe snel de robot draait: voor 0,1 en 0,3 m/s is dat 0,2 m/s en (0,3 − 0,1) / 0,2 = 1 radiaal per seconde. Het rechterwiel komt eerst, en een sneller rechterwiel geeft een positieve draai: naar links.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Stap voor stap

        `step(pose, left, right)` krijgt de `pose` van de robot als `(x, y, heading)` en de snelheden van de twee wielen, en moet de pose `DT` seconden later geven, met `DT` 0,1 s. `v` en `omega` staan er al, uitgerekend uit `left`, `right` en `WIDTH` zoals in oefening 1. Vervang de drie keer `...`: hoe ver `x`, `y` en `heading` veranderen in één stap van Euler, met `np.cos` en `np.sin` van de koers. De check roept `step((0.0, 0.0, np.pi / 2), 0.1, 0.3)` aan, de robot op de oorsprong met de neus omhoog, en probeert zes andere poses en snelheden. Het plaatje zet zestig van je stappen, zes seconden, voor drie paren wielsnelheden.
        """),
        L.task("Vul de drie keer `...` in, zodat `step` de pose van de robot één stap van Euler verder brengt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=13)
    box_step
    return (box_step,)


@app.cell(hide_code=True)
def check_step(box_step):
    result_step = L.check("step", box_step.value)
    result_step
    return (result_step,)


@app.cell(hide_code=True)
def hints_step():
    L.hints(
        "step",
        [
            "Stap 3 van het recept. Hoe ver komt de robot in één stap van `DT` seconden op de snelheid `v`, en in welke richting?",
            "De robot gaat `v * DT` meter in de richting `heading`: het deel `np.cos(heading)` daarvan gaat naar `x`, en `np.sin(heading)` naar `y`. De koers draait met `omega * DT`.",
            "`x = x + v * np.cos(heading) * DT`, `y = y + v * np.sin(heading) * DT` en `heading = heading + ___`",
        ],
        why="`v * np.cos(heading) * DT` en `v * np.sin(heading) * DT` brengen de robot `v * DT` meter verder in de richting waarin de robot kijkt, en `omega * DT` draait de robot. Met de neus omhoog is de koers π / 2, met een cosinus van 0 en een sinus van 1: op 0,2 m/s gaat de robot 0,02 m omhoog en draait de robot 0,1 radiaal naar links.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_paths():
    mo.md(r"""
    ### Oefening 3. Welk pad?

    Negen momenten uit het leven van een robotstofzuiger, elk met de snelheden van de twee wielen in m/s, en de wielen 0,2 m uit elkaar. Geef elk paar het pad dat de robot rijdt zolang de robot deze snelheden houdt. Vraag je bij elk paar af: zijn de twee snelheden gelijk, gelijk met tegengestelde tekens, of geen van beide?
    """)
    return


@app.cell(hide_code=True)
def exercise_paths():
    sort_paths = L.sort("paths")
    sort_paths
    return (sort_paths,)


@app.cell(hide_code=True)
def check_paths(sort_paths):
    result_paths = L.check("paths", sort_paths)
    result_paths
    return (result_paths,)


@app.cell(hide_code=True)
def hints_paths():
    L.hints(
        "paths",
        [
            "Reken voor elk paar v en ω uit, of kijk naar de twee snelheden: zijn de twee gelijk, gelijk met tegengestelde tekens, of geen van beide?",
            "Gelijke snelheden geven ω = 0: de robot draait niet. Tegengestelde snelheden geven v = 0: de robot rijdt niet. Elk ander paar rijdt en draait tegelijk.",
            "Links 0,3 en rechts 0,3, links −0,2 en rechts −0,2, en links 0,05 en rechts 0,05 rijden een rechte lijn. Welke drie paren hebben een gemiddelde van ___?",
        ],
        why="**Rechte lijn:** links 0,3 en rechts 0,3; links −0,2 en rechts −0,2; links 0,05 en rechts 0,05. **Draaien op de plek:** links −0,2 en rechts 0,2; links 0,3 en rechts −0,3; links −0,1 en rechts 0,1. **Cirkel:** links 0,1 en rechts 0,3; links 0,3 en rechts 0,1; links 0 en rechts 0,2. Gelijke snelheden geven ω = 0, ook achteruit en ook langzaam, en tegengestelde snelheden geven v = 0. Met één wiel stil rijdt de robot een cirkel om dat wiel, met een straal van de halve afstand tussen de wielen: 0,1 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sideways():
    mo.md(r"""
    ### Oefening 4. Zijwaarts
    """)
    return


@app.cell(hide_code=True)
def choice_sideways_cell():
    choice_sideways = L.choice(
        "sideways",
        question="Een robotstofzuiger moet 30 cm links van de huidige plek uitkomen, en dezelfde kant op kijken als nu. Hoe komt de robot daar?",
        options={
            "right": "Op de plek naar links draaien, 30 cm rijden, terug naar rechts draaien",
            "slide": "In één keer 30 cm zijwaarts schuiven, want een robot op een vloer heeft drie vrijheidsgraden",
            "cannot": "Met twee wielen komt de robot daar niet",
        },
        correct="right",
        why={
            "right": "De twee wielen kunnen de robot alleen vooruit of achteruit laten rijden langs de koers, en de robot laten draaien. Voor een stap opzij draait de robot een kwartslag op de plek, en daarna rijdt de robot 30 cm en draait terug. Elke pose op de vloer is bereikbaar, alleen niet in elke richting tegelijk: op elk moment kan de robot op twee manieren bewegen.",
            "slide": "Drie vrijheidsgraden zeggen waar de robot kan uitkomen, en niet in welke richting de robot op elk moment kan bewegen: kan een wiel zijwaarts rollen?",
            "cannot": "Elke pose op de vloer is te bereiken met draaien en rijden: wat als de robot eerst draait?",
        },
    )
    choice_sideways
    return (choice_sideways,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Sturen met twee rupsbanden of twee wielen op verschillende snelheden is oud: rupstrekkers, tanks en graafmachines sturen al meer dan honderd jaar zo, en elektrische rolstoelen doen hetzelfde met twee wielen. In de robotica zijn de formules van deze les een gangbaar eerste model van een mobiele robot op wielen. In 2002 bracht iRobot de Roomba uit, een robotstofzuiger op twee aangedreven wielen met een differential drive. Robotstofzuigers, magazijnrobots en veel onderzoeksrobots rijden nog steeds zo: twee motoren, twee wielen en een los wiel zijn goedkoop, en de robot kan ermee op de plek draaien.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Op hoeveel manieren kan het bewegen? Vrijheidsgraden](/course/open/rob-degrees-of-freedom?lang=nl) had een robotstofzuiger drie vrijheidsgraden en twee wielmotoren, en in [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl) bracht een stap van Euler een grootheid verder met de snelheid van verandering. In deze les rekende je twee wielsnelheden om naar hoe snel een robot rijdt en draait. Daarna bracht je de pose stap voor stap verder met de methode van Euler, en voorspelde je het pad: een rechte lijn, een cirkel of een draai op de plek. Het domein *Robotica en embodied AI* bouwt hierop voort: de volgende les, *Waar ben ik? Odometrie en gegist bestek*, zet dezelfde stappen met de gemeten wielsnelheden van een robot, om bij te houden waar de robot is.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_sideways, result_paths, result_speeds, result_step):
    L.wrap_up(result_speeds, result_step, result_paths, choice_sideways)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
