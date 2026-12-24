# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-feedback. Route: course/route/lessen/robotica.yaml. Checks, het karretje, de standen van de slider en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-feedback", "nl")
    C = L.checks   # het karretje op het spoor, de standen van de slider, on_off en drive van de course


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
def quick_check_wheels():
    quick_wheels = L.choice(
        "quick-wheels",
        question="Een robot heeft de twee wielen 0,2 m uit elkaar. Het linkerwiel draait op 0,3 m/s en het rechterwiel op 0,1 m/s. Wat doet de robot?",
        options={
            "right": "Een cirkel naar rechts rijden",
            "left": "Een cirkel naar links rijden, want het snelste wiel trekt de robot naar links",
            "spot": "Op de plek draaien",
        },
        correct="right",
        why={
            "right": "Het midden rijdt (0,3 + 0,1) / 2 = 0,2 m/s, en de robot draait met (0,1 − 0,3) / 0,2 = −1 radiaal per seconde. Een negatieve draai gaat naar rechts, over een cirkel met een straal van 0,2 m.",
            "left": "Met een sneller rechterwiel draait de robot naar links: welk van de twee wielen is hier sneller? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "spot": "Draaien op de plek vraagt om gelijke snelheden in tegengestelde richting: draaien deze twee wielen tegen elkaar in? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_wheels
    return (quick_wheels,)


@app.cell(hide_code=True)
def quick_check_step():
    quick_step = L.choice(
        "quick-step",
        question="Een robot staat op x = 0, kijkt langs de x-as en rijdt rechtdoor met 0,5 m/s. Je zet één stap van Euler met dt = 0,1 s. Waar is de robot na deze stap?",
        options={
            "right": "Op x = 0,05 m",
            "whole": "Op x = 0,5 m, want de robot rijdt elke stap 0,5 m",
            "start": "Nog steeds op x = 0",
        },
        correct="right",
        why={
            "right": "x verandert met de snelheid v in de richting van de koers: 0 + 0,5 · cos 0 · 0,1 = 0,05 m. De koers is 0, en y blijft 0.",
            "whole": "Eén stap van Euler duurt dt: hoe ver komt de robot in 0,1 s met 0,5 m/s? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "start": "Een stap van Euler gebruikt de snelheid aan het begin van de stap, en de robot rijdt al 0,5 m/s: blijft de robot dan staan? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_step
    return (quick_step,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) koos je de snelheden van de wielen vooraf en voorspelde je het pad. Een robot met alleen zo'n plan merkt geen helling, slippend wiel of duw van opzij: de robot rijdt door volgens plan en komt ergens anders uit. Deze les sluit de kring. De robot meet de eigen plek en vergelijkt deze plek met de plek waar de robot hoort te zijn. Daarna stuurt de robot bij, vele keren per seconde. Een robotarm stopt zo op de juiste plek, een drone hangt stil in de wind, en een auto op cruisecontrol houdt de snelheid vast op een heuvel.

    **Een voorbeeld uit het dagelijks leven.** Bij het vullen van een glas aan de kraan kijk je hoe het water stijgt, vergelijk je de hoogte met hoe vol het glas moet, en draai je de kraan dicht zodra het water bijna bovenaan is. Je stuurt bij met wat je ziet, steeds opnieuw, en het glas loopt niet over.
    """)
    return


@app.cell(hide_code=True)
def predict_switch():
    guess_switch = L.guess(
        "switch",
        question="Een karretje op een recht spoor staat 1 m van het doel. De motor duwt met volle kracht vooruit zolang het karretje voor het doel staat, en met volle kracht achteruit zodra het karretje voorbij is. Wat doet het karretje in de 10 seconden na de start?",
        options={
            "right": "Het schiet steeds weer voorbij het doel",
            "stop": "Het stopt precies op het doel, want de duw keert om op het moment dat het karretje er is",
            "short": "Het stopt net voor het doel",
        },
        reveal="**Het schiet steeds weer voorbij het doel.** Het karretje komt met volle snelheid bij het doel, en een duw achteruit heeft tijd nodig om het af te remmen. Het karretje schiet 29 cm voorbij en komt terug. Daarna schiet het karretje weer voorbij, en de duw keert in 10 seconden 42 keer om. Aan het eind schudt het karretje 2,7 cm heen en weer rond het doel, en staat het nooit stil.",
    )
    guess_switch
    return (guess_switch,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Het karretje in deze les staat op een recht spoor en moet naar een plek 1 m verderop: het doel. De robot in [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) reed met de opgegeven snelheid. Dit karretje heeft gewicht: de motor zet niet de snelheid vast, de motor duwt. Een duw van 5 m/s² geeft er elke seconde 5 m/s snelheid bij, en wrijving remt af: 2 m/s² voor elke m/s waarmee het karretje rijdt. Het karretje houdt de eigen snelheid, tot de duw en de wrijving de snelheid veranderen.

        Regelen met **terugkoppeling** stuurt het karretje door steeds opnieuw te meten waar het karretje nu is. De plek waar het karretje hoort te zijn heet de **gewenste waarde**, hier het doel op 1 m. Het verschil tussen de twee is de **regelfout**:

        ```
        error = goal − position
        ```

        Een positieve regelfout betekent dat het karretje voor het doel staat, een negatieve dat het karretje voorbij is. Elke tijdstap maakt een regel van de fout een duw. Het karretje beweegt, en de volgende stap begint bij de nieuwe meting. De duw werkt altijd tegen de fout in: dat is negatieve feedback.

        De eenvoudigste regel is **aan-uitregeling**: volle kracht vooruit zolang de fout positief is, volle kracht achteruit zolang de fout negatief is. Een thermostaat werkt zo, met de verwarming aan of uit. De tweede regel is **proportionele regeling**, een duw in verhouding tot de fout:

        ```
        push = K · error
        ```

        De versterking K zegt hoe hard het karretje duwt voor elke meter fout. Ver van het doel duwt het karretje hard, dichtbij zacht, en op het doel helemaal niet. De motor duwt hooguit 5 m/s², vooruit of achteruit, wat de regel ook vraagt. Hieronder hetzelfde karretje met elk van de twee regels, 10 seconden lang vanuit stilstand op 0.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        Met aan-uitregeling komt het karretje met volle snelheid bij het doel. De duw keert om en heeft tijd nodig om het karretje af te remmen: het schiet 29 cm voorbij, komt terug, schiet weer voorbij, en de duw keert in 10 seconden 42 keer om. Aan het eind schudt het karretje 2,7 cm rond het doel, en blijft de motor wisselen tussen volle kracht vooruit en volle kracht achteruit. Met proportionele regeling en K = 2 krimpt de duw naarmate het karretje dichterbij komt: het karretje schiet hooguit 3,6 cm voorbij, en staat daarna stil op het doel.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **terugkoppeling** | een machine sturen door steeds opnieuw te meten wat de machine doet, en bij te sturen met het verschil met wat de machine hoort te doen | `drive(gain)` |
        | **gewenste waarde** | de waarde waar een regelaar naartoe stuurt, hier het doel op 1 m | `GOAL` |
        | **regelfout** | de gewenste waarde min de meting: hier hoe ver het karretje nog moet | `error` |
        | **aan-uitregeling** | volle kracht de ene of de andere kant op, volgens het teken van de regelfout | `on_off(position, goal)` |
        | **proportionele regeling** | een duw in verhouding tot de regelfout: K keer de fout | `gain * error` |
        | K | de versterking: hoe hard de regelaar duwt voor elke meter fout, in m/s² per meter | `gain` |
        """),
        L.watch_out("Een echte sensor meldt waar de robot een moment geleden was, en een echte motor reageert een moment te laat. Door zulke vertragingen schiet een kring sneller voorbij dan bij dit karretje: een versterking met een goed resultaat in een simulatie kan een echte robot laten schudden. Ingenieurs beginnen met een kleine versterking en verhogen de versterking stap voor stap."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om iets met proportionele regeling naar een gewenste waarde te sturen:

    1. Meet waar het nu is.
    2. Vergelijk: de regelfout is de gewenste waarde min de meting.
    3. Stuur bij: duw K keer de fout, hooguit wat de motor kan.
    4. Laat één tijdstap voorbijgaan, en begin weer bij stap 1.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het karretje staat op 0,4 m en rijdt 1 m/s richting het doel op 1 m. De cel doet één ronde van het recept met K = 2: de fout, de duw, en dan één tijdstap van 0,05 s, waarin de wrijving 2 m/s² afhaalt voor elke m/s. Voer de cel uit.
    """)
    return


@app.cell
def example_step():
    _position = 0.4
    _speed = 1.0

    _error = 1.0 - _position
    print(round(_error, 2))

    _push = 2.0 * _error
    print(round(_push, 2))

    _speed = _speed + (_push - 2.0 * _speed) * 0.05
    _position = _position + _speed * 0.05
    print(round(_speed, 3))
    print(round(_position, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De fout is 0,6 m, en de duw 2 × 0,6 = 1,2 m/s². De wrijving bij 1 m/s haalt er 2 m/s² af, meer dan de duw: het karretje remt af tot 0,96 m/s terwijl het nog 60 cm voor het doel staat, en schuift 4,8 cm op, naar 0,448 m. Zo komt proportionele regeling rustig aan: hoe dichterbij het karretje komt, hoe minder het duwt, en de wrijving remt de rest af.

    Hieronder het karretje met proportionele regeling bij andere versterkingen. De gestreepte lijn is het doel, de doorgetrokken lijn de plek van het karretje. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_gain_cell():
    explore_gain = L.explore("gain", "K", lambda k: C.gain_frame(k, L.lang), start=0.5,
                             values=list(C.GAINS), role="",
                             task="Zoek de versterking waarbij het karretje het snelst binnen 5 cm van het doel blijft.")
    explore_gain
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Met K = 2 blijft het karretje vanaf 2,05 s binnen 5 cm van het doel, eerder dan met elke andere versterking op de slider. Een zwakkere versterking is te zacht: met K = 0,5 staat het karretje na 10 seconden nog 6,5 cm voor het doel, en met K = 1 komt het karretje er na 4,8 s zonder voorbij te schieten. Een sterkere versterking komt sneller aan en heeft bij het doel nog snelheid over: met K = 4 schiet het karretje 15 cm voorbij, en met K = 16 zelfs 28 cm, bijna zo ver als met aan-uitregeling. Met K = 16 blijft de duw op volle kracht tot het karretje 31 cm van het doel is, en lijkt proportionele regeling bijna op aan-uitregeling.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_on_off():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Aan-uitregeling

        `on_off(position, goal)` krijgt de plek van het karretje, `position`, en het doel, `goal`, allebei in meters langs het spoor, en moet de duw van aan-uitregeling geven: `MAX_PUSH`, 5 m/s², zolang het karretje voor het doel staat, en `-MAX_PUSH` zodra het karretje voorbij is. Vervang de twee keer `...`: de regelfout `error`, en wat de functie teruggeeft als de `error` niet positief is. De check roept `on_off(0.0, 1.0)` aan en probeert zes andere plekken en doelen. Het plaatje laat je `on_off` het karretje 10 seconden sturen.
        """),
        L.task("Vul de twee keer `...` in, zodat `on_off` de duw van aan-uitregeling geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_on_off():
    box_on_off = L.code_box("on_off", lines=7)
    box_on_off
    return (box_on_off,)


@app.cell(hide_code=True)
def check_on_off(box_on_off):
    result_on_off = L.check("on_off", box_on_off.value)
    result_on_off
    return (result_on_off,)


@app.cell(hide_code=True)
def hints_on_off():
    L.hints(
        "on_off",
        [
            "Stap 2 van het recept. Het karretje staat op 0,4 m en het doel op 1 m: hoe ver moet het karretje nog, en is dat getal positief?",
            "`error` is het `goal` min de `position`. Bij een `error` van 0 of minder staat het karretje op het doel of erachter, en duwt de motor met volle kracht achteruit.",
            "`error = goal - position` en `return ___`",
        ],
        why="`error = goal - position` is positief zolang het karretje voor het doel staat, en `return -MAX_PUSH` duwt met volle kracht achteruit zodra het karretje voorbij is: `on_off(0.0, 1.0)` geeft 5, en `on_off(1.5, 1.0)` geeft −5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_drive():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De regelkring

        `drive(gain)` stuurt het karretje met proportionele regeling gedurende `STEPS` tijdstappen, 200 stappen van 0,05 s, en moet `positions` geven: waar het karretje na elke stap is. Het karretje start stilstaand op 0, het doel is `GOAL`, 1 m, en `for _ in range(STEPS)` doet elke stap één ronde van het recept. De functie `cart_step(position, speed, push)` van de course laat het karretje één tijdstap bewegen, en geeft de nieuwe `position` en `speed` terug. Vervang de twee keer `...`: de duw `push`, de `gain` keer de regelfout, en de nieuwe `position, speed` uit `cart_step`. De check roept `drive(2.0)` aan en probeert zes andere versterkingen. Het plaatje tekent waar je karretje is bij `drive(2.0)`.
        """),
        L.task("Vul de twee keer `...` in, zodat `drive` het karretje met proportionele regeling stuurt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drive():
    box_drive = L.code_box("drive", lines=10)
    box_drive
    return (box_drive,)


@app.cell(hide_code=True)
def check_drive(box_drive):
    result_drive = L.check("drive", box_drive.value)
    result_drive
    return (result_drive,)


@app.cell(hide_code=True)
def hints_drive():
    L.hints(
        "drive",
        [
            "Stap 2 en 3 van het recept, en dan stap 4. In de eerste stap staat het karretje op 0 en het doel op 1 m: hoe hard duwt een versterking van 2?",
            "`push` is de `gain` keer `GOAL` min `position`. Daarna krijgt `cart_step` de `position`, de `speed` en de `push`, en geeft de nieuwe `position` en `speed` terug.",
            "`push = gain * (GOAL - position)` en `position, speed = ___`",
        ],
        why="`push = gain * (GOAL - position)` maakt van de regelfout een duw, en `position, speed = cart_step(position, speed, push)` laat het karretje één tijdstap bewegen: in de eerste stap is de duw 2 m/s², en schuift het karretje 0,5 cm op.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_loop():
    mo.md(r"""
    ### Oefening 3. Meten, vergelijken, bijsturen

    Negen onderdelen van drie machines met een eigen regelkring: een thermostaat, een auto op cruisecontrol, en een robotstofzuiger op weg terug naar het laadstation. Zet elk onderdeel op de juiste plek in de kring. Vraag bij elk onderdeel: leest het iets af uit de wereld, rekent het een verschil uit, of verandert het wat de machine doet?
    """)
    return


@app.cell(hide_code=True)
def exercise_loop():
    sort_loop = L.sort("loop")
    sort_loop
    return (sort_loop,)


@app.cell(hide_code=True)
def check_loop(sort_loop):
    result_loop = L.check("loop", sort_loop)
    result_loop
    return (result_loop,)


@app.cell(hide_code=True)
def hints_loop():
    L.hints(
        "loop",
        [
            "Elke machine heeft één onderdeel van elke soort. Vraag bij elk onderdeel: is dit een getal van een sensor, een verschil, of iets wat de machine doet?",
            "Een thermometer, een snelheidsmeter en een camera meten. Een verschil tussen wat er is en wat er hoort te zijn is een vergelijking. Schakelen, meer brandstof en de snelheid van een wiel sturen bij.",
            "Kamerthermometer, snelheidsmeter en camerabeeld meten. Welke drie onderdelen zijn een ___?",
        ],
        why="**Meten:** kamerthermometer, snelheidsmeter, camerabeeld. **Vergelijken:** twee graden te koud, vijf te langzaam, uit koers. **Bijsturen:** verwarming aan, meer gas, sneller rechterwiel. Elke machine gaat vele keren door dezelfde kring: de thermostaat met aan-uitregeling, de cruisecontrol met meer gas bij een groter verschil.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stronger():
    mo.md(r"""
    ### Oefening 4. Een sterkere duw
    """)
    return


@app.cell(hide_code=True)
def choice_stronger_cell():
    choice_stronger = L.choice(
        "stronger",
        question="Het karretje rijdt met proportionele regeling naar het doel. Wat gebeurt er als de versterking van 2 naar 8 gaat?",
        options={
            "right": "Het schiet verder voorbij het doel",
            "fast": "Het is vier keer zo snel op het doel en blijft daar, want het duwt vier keer zo hard",
            "short": "Het stopt voor het doel",
        },
        correct="right",
        why={
            "right": "Met K = 8 is de duw bij dezelfde fout vier keer zo hard, tot de volle 5 m/s²: het karretje komt sneller aan en heeft bij het doel nog snelheid over. Het schiet 27 cm voorbij, tegen 3,6 cm met K = 2, en blijft pas vanaf 2,8 s binnen 5 cm van het doel, tegen 2,05 s.",
            "fast": "Vlak bij het doel duwt een versterking van 8 nog hard: hoe snel is het karretje bij aankomst op het doel?",
            "short": "De duw is K keer de fout: keert de duw ooit om zolang het karretje voor het doel staat?",
        },
    )
    choice_stronger
    return (choice_stronger,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In de derde eeuw voor Christus bouwde Ktesibios van Alexandrië een waterklok met een vlotter in een klein bakje: steeg het water, dan steeg de vlotter mee en sloot de toevoer af, zodat het water op dezelfde hoogte bleef en de klok gelijkmatig liep. Vroeg in de zeventiende eeuw bouwde de Nederlandse ingenieur Cornelis Drebbel, werkzaam in Engeland, een temperatuurregelaar voor broedkasten en ovens: werd het te heet, dan ging er een klep dicht. In 1788 zette James Watt een centrifugaalregulateur op een stoommachine: twee zware ballen gaan naar buiten als de machine snel draait, en knijpen dan de stoomklep dicht. Een machine met een regulateur kan heen en weer gaan tussen te snel en te langzaam, en in 1868 rekende de natuurkundige James Clerk Maxwell in de Proceedings of the Royal Society uit wanneer zo'n schommeling uitdooft en wanneer de schommeling groeit. Wanneer een correctie voorbijschiet, en hoe ver: de vraag van deze les gaat terug tot de stoommachine.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) koos je de snelheden van de wielen vooraf en voorspelde je het pad. In deze les koos het karretje de eigen duw, uit de eigen metingen: je schreef aan-uitregeling, met voorbijschieten en eindeloos schakelen, en de regelkring van proportionele regeling, rustig met de juiste versterking en voorbijschietend met een te sterke. Het domein *Robotica en embodied AI* bouwt hierop voort: de volgende les, *P, I en D: de PID-regelaar*, zet het karretje op een helling, waar proportionele regeling voor het doel blijft steken, en voegt twee delen aan de duw toe.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_stronger, result_drive, result_loop, result_on_off):
    L.wrap_up(result_on_off, result_drive, result_loop, choice_stronger)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
