# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-simulators. Route: course/route/lessen/robotica.yaml. Checks, de bal, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-simulators", "nl")
    C = L.checks   # de bal, de exacte baan, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl) en [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_euler():
    quick_euler = L.choice(
        "quick-euler",
        question="Met stappen van Euler van 1 minuut eindigt de koffie uit de les over de methode van Euler na 10 minuten 1,34 °C onder de exacte kromme. Hoe ver eronder eindigt de koffie ongeveer met stappen van een halve minuut?",
        options={
            "right": "Ongeveer 0,66 °C",
            "same": "1,34 °C, want de stappen volgen dezelfde hellingen",
            "quarter": "Ongeveer 0,34 °C, want de fout krimpt met dt · dt",
        },
        correct="right",
        why={
            "right": "Elke stap houdt de helling van het begin vast, terwijl de kromme buigt: halve stap, ongeveer halve fout, voor twee keer zoveel werk. Stappen van een halve minuut eindigen op 45,09 °C, tegen precies 45,75 °C.",
            "same": "Kleinere stappen volgen de buigende kromme beter: blijft de fout gelijk als de stappen korter worden? Zie [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl).",
            "quarter": "Elke stap is half zo lang, en er zijn twee keer zoveel stappen: wat gebeurt er met de fout in totaal? Zie [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl).",
        },
    )
    quick_euler
    return (quick_euler,)


@app.cell(hide_code=True)
def quick_check_mjcf():
    quick_mjcf = L.choice(
        "quick-mjcf",
        question="In een MJCF-bestand (het formaat van de simulator MuJoCo) zit een body in een andere body, zonder gewricht. Wat betekent dat voor deze body?",
        options={
            "right": "Vast aan de body eromheen",
            "free": "Valt vrij, want geen gewricht houdt de body ergens aan vast",
            "root": "Wordt de wortel van de boom, want geen gewricht verbindt de body met een ouder",
        },
        correct="right",
        why={
            "right": "In MJCF zit een kind binnen de ouder, en een body zonder gewricht zit vast aan de ouder: de body beweegt alleen mee. Een simulator als MuJoCo leest deze boom om te weten wat kan bewegen, en hoe.",
            "free": "In MJCF laat een gewricht een body bewegen: wat kan een body zonder gewricht? Zie [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).",
            "root": "De body zit in een andere body: welke body is de ouder? Zie [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl).",
        },
    )
    quick_mjcf
    return (quick_mjcf,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een lerende robot maakt fouten, duizenden: de robot valt, laat dingen vallen, rijdt tegen muren. Op een echte robot kost elke fout tijd, slijtage en soms de robot zelf. Een botsing kost in een computer niets; de tijd gaat er sneller dan de klok, en veel kopieën van een robot leren naast elkaar. Robots worden dan ook eerst in simulatie ontworpen, getest en getraind. Je schrijft in deze les een kleine physics simulator voor een stuiterende bal. Je ziet wat een te grote tijdstap met de bal doet, en je maakt kennis met het verschil tussen elke simulatie en de echte wereld.

    **Een voorbeeld uit het dagelijks leven.** Een piloot oefent een motorstoring in een vluchtsimulator: een fout kost daar niets, en dezelfde storing kan op één middag honderd keer terugkomen. Toch is de simulator nooit helemaal het echte vliegtuig: een piloot vliegt nog altijd met een echt toestel voordat er passagiers aan boord gaan.
    """)
    return


@app.cell(hide_code=True)
def predict_sink():
    guess_sink = L.guess(
        "sink",
        question="Een simulator beweegt een bal in stappen van 0,1 s, en kijkt na elke stap of de bal de vloer raakt. De bal komt met 4,4 m/s bij de vloer. Wat gebeurt er bij de vloer?",
        options={
            "right": "De bal komt tientallen centimeters in de vloer terecht en stuitert dan pas",
            "exact": "De bal stopt precies op de vloer, want de simulator kijkt na elke stap",
            "through": "De bal valt door de vloer, want een stap van 0,1 s slaat het moment van contact over",
        },
        reveal="**De bal komt tientallen centimeters in de vloer terecht en stuitert dan pas.** Met 4,4 m/s gaat de bal 44 cm in 0,1 s, en de simulator kijkt pas na de stap: dan zit de bal al diep in de vloer. De bal stuitert wel, want de simulator vindt de bal onder de vloer en nog op weg naar beneden. De schuif hieronder laat zien hoeveel.",
    )
    guess_sink
    return (guess_sink,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een wereld in een computer.** Een **physics simulator** is software voor het uitrekenen van beweging, botsing en contact van lichamen in de tijd, volgens de wetten van de natuurkunde. De simulator houdt voor elk lichaam in de wereld bij waar het is en hoe snel het beweegt. Daarna zet de simulator kleine tijdstappen `dt`, en in elke stap doet de simulator drie dingen: de krachten veranderen de snelheden, de snelheden veranderen de posities, en lichamen met contact of overlap worden uit elkaar geduwd. Echte simulatoren kennen veel meer krachten dan de zwaartekracht, zoals de krachten van motoren, veren en wrijving, en lichamen draaien er ook, naast bewegen. De kring blijft wel dezelfde. MuJoCo zet 500 stappen voor elke gesimuleerde seconde, tenzij het bestand iets anders zegt: `dt` = 0,002 s. Een computer zet deze stappen sneller dan een klok tikt, en kan veel werelden naast elkaar laten lopen.

        | Simulator | Van | Waarvoor |
        |---|---|---|
        | **MuJoCo** | Emo Todorov, Tom Erez en Yuval Tassa, 2012; sinds 2021 van Google DeepMind | besturing en leren; leest MJCF en URDF; open source sinds 2022 |
        | **Isaac Sim** | NVIDIA, sinds 2018; sinds 2020 op Omniverse | natuurkunde met PhysX 5 op de GPU, en echt ogende beelden om camera's te trainen |
        | **Gazebo** | de University of Southern California, vanaf 2002; nu Open Robotics | hele robots met de sensoren erbij, een paar tegelijk |
        | **PyBullet** | Erwin Coumans en Yunfei Bai | Python voor de physics engine Bullet; stappen van 1/240 s, tenzij je andere kiest |

        **De kleinste wereld: één bal boven een vloer.** Twee getallen zeggen wat de bal doet: de hoogte `y` boven de vloer, in meters, en de snelheid `v` omhoog, in meters per seconde, negatief tijdens het vallen. Beide veranderen volgens een differentiaalvergelijking, zoals in de les over de methode van Euler: de hoogte verandert door de snelheid, dy/dt = v, en de snelheid verandert door de zwaartekracht, dv/dt = −g, met g = 9,81 meter per seconde per seconde. Eén stap van Euler van `dt` neemt allebei vanuit de waarden bij het begin van de stap:

        nieuwe `y` = `y` + `v` · `dt`  en  nieuwe `v` = `v` − g · `dt`

        **Contact.** De vloer ligt op `y` = 0. Na elke stap kijkt de simulator: is de bal onder de vloer, en gaat de bal nog omlaag? Dan stuitert de bal: de snelheid draait om en houdt een deel **e** over, `v` = −e · `v`. Met e = 1 houdt de bal de hele snelheid en komt terug op de beginhoogte; met e = 0 blijft de bal op de vloer liggen. Een bal met een deel e van de snelheid over komt terug op e · e van de hoogte. De regels van tennis vragen het volgende: een bal moet na een val van 254 cm op een blok graniet terugkomen tot tussen 135 en 147 cm, 53% tot 58%. Een tennisbal houdt zo ongeveer driekwart van de snelheid over, e ≈ 0,75. De test op de richting is belangrijk: een bal onder de vloer met al een snelheid omhoog mag niet opnieuw omdraaien, anders draait de bal terug naar beneden en blijft onder de vloer hangen.
        """),
        mo.Html(C.loop_html(L.lang)),
        mo.md(r"""
        **Een te grote tijdstap.** De simulator kijkt pas na een hele stap naar de vloer. Een bal met 4,43 m/s bij de vloer gaat 44 cm in een stap van 0,1 s, en zit diep in de vloer voordat de simulator de bal ziet. Stappen van Euler voegen ook energie toe. De energie van de bal per kilogram is g · `y` + `v`² / 2 (uit de hoogte en de snelheid). Deze energie hoort op 9,81 joule te blijven bij een bal met e = 1 en een val van 1 m. Elke stap beweegt de bal met de snelheid van het begin van de stap, terwijl de bal tijdens de stap sneller valt: bij een vrije val voegt elke stap g² · `dt`² / 2 toe, 0,48 joule per kilogram bij stappen van 0,1 s. De bal stuitert steeds hoger, en een echte bal doet dat nooit. Een halve stap voegt in totaal half zoveel energie toe, voor twee keer zoveel werk.

        **De reality gap.** Ook een simulator zonder zulke fouten is een model, met getallen gekozen door iemand: de massa van elk onderdeel, de wrijving van elk oppervlak, de e van elke stuit, de vertraging van elke motor en sensor. De echte wereld wijkt overal een beetje af: een vloer is stoffig, een motor reageert een paar milliseconden te laat, een camera geeft ruis in de beelden, een gewricht heeft speling. Al deze verschillen samen vormen de **reality gap**. Een policy uit simulatie kan leunen op precies wat de simulator fout doet, en faalt dan op de echte robot. Hieronder één val met twee waarden van e: de simulator schatte 0,9, en de echte bal houdt 0,75 over.
        """),
        mo.Html(C.gap_html(L.lang)),
        mo.md(r"""
        Twee manieren om het verschil kleiner te maken komen steeds terug. Meet de echte robot, en geef de simulator de gemeten getallen: systeemidentificatie. Of verander de getallen van de simulator willekeurig tijdens het leren van de policy, zoals de wrijving, de massa's en de vertragingen, zodat de echte wereld eruitziet als nog een variant: domain randomization.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **physics simulator** | software voor het uitrekenen van beweging, botsing en contact van lichamen in de tijd, volgens de wetten van de natuurkunde | `simulate(y, v, dt, seconds, e)` |
        | **contact** | twee lichamen met aanraking of overlap, hier de bal en de vloer | `bounce(y, v, e)` |
        | **e** | het deel van de snelheid dat een bal na een stuit overhoudt, van 0 tot 1; in de natuurkunde de restitutiecoëfficiënt | `v = -e * v` |
        | **g** | de zwaartekracht: 9,81 meter per seconde per seconde, omlaag | `G` |
        | **energie per kilogram** | g · y + v² / 2, uit hoogte en snelheid; blijft gelijk bij een bal met e = 1 | `G * y + v * v / 2` |
        | **reality gap** | de verschillen tussen een simulator en de echte wereld, met als gevolg dat een policy uit simulatie kan falen op een echte robot | — |
        """),
        L.watch_out("Een simulatie kan er goed uitzien en toch fout zijn. Controleer de simulatie zoals in de les over de methode van Euler: halveer `dt` en kijk of de uitkomst verandert, en let op een getal dat gelijk hoort te blijven, zoals de energie van een bal met e = 1. En een simulatie zonder fouten is nog steeds niet de echte wereld."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo simuleer je een lichaam dat valt en stuitert:

    1. Schrijf op wat verandert: voor elk lichaam waar het is en hoe snel het beweegt; voor de bal `y` en `v`.
    2. Kies een tijdstap: het snelste lichaam hoort in één stap slechts een klein stukje te bewegen.
    3. Verander elke stap de positie door de snelheid en de snelheid door de krachten, allebei met de waarden bij het begin van de stap: één stap van Euler.
    4. Zoek naar contact: een bal onder de vloer met een snelheid omlaag draait om, en houdt een deel e van de snelheid over.
    5. Houd de posities bij, en herhaal tot de tijd om is.
    6. Controleer: halveer de tijdstap en vergelijk, en let op de energie. Denk daarna aan de reality gap, en probeer de uitkomst ook op de echte robot.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept: hoe ver gaat de bal in één stap, op de hoogste snelheid? Na een val van t seconden is de bal g · t² / 2 gezakt, en vanaf 1 m bereikt de bal de vloer na t = √(2 · 1 / 9,81) seconde, met een snelheid van 9,81 · t. De cel rekent t en deze snelheid uit, en daarna voor vier tijdstappen het aantal centimeters per stap bij deze snelheid, en het aantal stappen voor één gesimuleerde seconde. Voer de cel uit.
    """)
    return


@app.cell
def example_step_size():
    _g, _drop = 9.81, 1.0
    _t = (2 * _drop / _g) ** 0.5   # de exacte tijd tot de vloer in seconden
    _speed = _g * _t               # de snelheid bij de vloer in meter per seconde
    print(round(_t, 3), round(_speed, 2))
    for _dt in [0.1, 0.05, 0.01, 0.002]:
        _cm = _speed * _dt * 100
        print(_dt, round(_cm, 1), round(1 / _dt))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De bal bereikt de vloer na 0,452 s, met 4,43 m/s. In één stap van 0,1 s gaat de bal 44,3 cm: diep de vloer in voordat het contact kijkt. Met 0,002 s (de stap van MuJoCo) gaat de bal 0,9 cm, bij 500 stappen voor elke gesimuleerde seconde: vijftig keer het werk van stappen van 0,1 s.

    Hieronder stelt de schuif de tijdstap in voor een bal met de hele snelheid over na een stuit, e = 1. Precies uitgerekend komt deze bal na elke stuit terug op 1 m, zoals de gestreepte baan laat zien.
    """)
    return


@app.cell(hide_code=True)
def explore_dt_cell():
    explore_dt = L.explore("dt", "Tijdstap dt (s)", lambda _v: C.dt_frame(_v, L.lang),
                           start=C.DT, values=list(C.DTS), role="",
                           task="Zoek de grootste tijdstap waarbij geen stuit in de 4 seconden meer dan 10 cm boven 1 m komt.")
    explore_dt
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Tot 0,005 s (200 stappen voor elke gesimuleerde seconde) blijven de stuiten onder 1,1 m. Bij 0,01 s komt de vierde stuit tot 1,19 m, en bij 0,1 s komt de tweede tot 2,28 m, met de bal 47 cm diep in de vloer. Elke stuit komt hoger dan de vorige, want elke stap voegt energie toe. MuJoCo zet stappen van 0,002 s als niets anders gezegd is, en PyBullet van 1/240 s, ongeveer 0,004 s; echte simulatoren gebruiken bovendien betere regels voor een stap dan de gewone methode van Euler, en zorgvuldiger contact.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fall():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén stap van de val

        `fall(y, v, dt)` krijgt de hoogte `y` van de bal boven de vloer in meters, de snelheid `v` omhoog in meters per seconde (negatief tijdens het vallen) en de tijdstap `dt` in seconden. De functie hoort de hoogte en de snelheid na één stap van Euler terug te geven. Vervang de twee keer `...`: `new_y` uit de hoogte en de snelheid, en `new_v` uit de snelheid en de zwaartekracht `G`, 9,81, allebei met de waarden bij het begin van de stap. `return new_y, new_v` geeft allebei terug als paar. De check roept `fall(1.0, -2.0, 0.1)` aan, voor een bal op 1 m met een val van 2 m/s, en probeert vier andere hoogtes, snelheden en stappen. Het plaatje neemt vijf stappen van jouw functie vanaf 1 m.
        """),
        L.task("Vul de twee keer `...` in, zodat `fall` één stap van Euler van `dt` zet voor de hoogte en de snelheid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fall():
    box_fall = L.code_box("fall", lines=7)
    box_fall
    return (box_fall,)


@app.cell(hide_code=True)
def check_fall(box_fall):
    result_fall = L.check("fall", box_fall.value)
    result_fall
    return (result_fall,)


@app.cell(hide_code=True)
def hints_fall():
    L.hints(
        "fall",
        [
            "Stap 3 van het recept. Waardoor verandert de hoogte in één stap van `dt`, en waardoor de snelheid?",
            "De hoogte verandert met de snelheid keer `dt`, de snelheid met de zwaartekracht keer `dt`, omlaag, en dan met een min. Gebruik `y` en `v` met de waarden bij het begin, en niet `new_v`.",
            "`new_v = v - ___ * dt`",
        ],
        why="`new_y = y + v * dt` en `new_v = v - G * dt` zetten één stap van Euler voor allebei. Vanaf 1 m met −2 m/s geeft één stap van 0,1 s een hoogte van 0,8 m en een snelheid van −2,981 m/s.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bounce():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De vloer

        `bounce(y, v, e)` krijgt de hoogte en de snelheid van de bal vlak na een stap, en `e`: het deel van de snelheid na een stuit. De functie hoort de hoogte en de snelheid na het contact met de vloer terug te geven. `if y < 0:` vraagt of de bal onder de vloer is. Vervang de twee keer `...`: de test of de bal nog omlaag gaat, en de nieuwe snelheid `v`, omgedraaid en `e` keer zo groot. De hoogte blijft gelijk. De check roept `bounce(-0.02, -4.4, 0.75)` aan, voor een tennisbal 2 cm onder de vloer met een snelheid van 4,4 m/s omlaag, en probeert zes andere momenten. Het plaatje laat er vier zien.
        """),
        L.task("Vul de twee keer `...` in, zodat `bounce` een bal onder de vloer met een snelheid omlaag omdraait."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bounce():
    box_bounce = L.code_box("bounce", lines=8)
    box_bounce
    return (box_bounce,)


@app.cell(hide_code=True)
def check_bounce(box_bounce):
    result_bounce = L.check("bounce", box_bounce.value)
    result_bounce
    return (result_bounce,)


@app.cell(hide_code=True)
def hints_bounce():
    L.hints(
        "bounce",
        [
            "Stap 4 van het recept. Wanneer draait een bal onder de vloer om, en hoe snel gaat de bal daarna?",
            "Een bal met een snelheid omlaag heeft `v < 0`. Na de stuit gaat de bal omhoog: het teken draait om, en de bal houdt `e` van de snelheid over. Vermenigvuldig met `-e`.",
            "`v = ___ * v`",
        ],
        why="`if v < 0:` en `v = -e * v` draaien alleen een bal om onder de vloer met nog een snelheid omlaag. Met −4,4 m/s en e = 0,75 vertrekt de bal met 3,3 m/s. Een bal onder de vloer met al een snelheid omhoog blijft zoals de bal is; nog een keer omdraaien stuurt de bal terug naar beneden, en houdt de bal onder de vloer vast.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_simulate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De loop van de simulator

        `simulate(y, v, dt, seconds, e)` krijgt de hoogte en de snelheid bij het begin, de tijdstap, hoe lang de simulatie loopt, en `e`. De functie hoort de hoogte bij het begin en na elke stap terug te geven. `heights` begint met de hoogte bij het begin, en `for i in range(round(seconds / dt))` zet één stap per `dt`: 400 stappen voor 4 s in stappen van 0,01 s. Vervang de twee keer `...` in elke stap: eerst één stap van de val met `fall`, dan het contact met `bounce`, elk met de nodige waarden; `heights.append(y)` houdt de hoogte bij. `fall` en `bounce` zijn hier de functies van de course zelf, zoals in oefening 1 en 2. De check roept `simulate(1.0, 0.0, 0.01, 4.0, 0.75)` aan, voor een tennisbal losgelaten op 1 m, en probeert vier andere ballen. Het plaatje tekent je bal.
        """),
        L.task("Vul de twee keer `...` in, zodat elke stap van `simulate` een stap van de val zet en daarna naar de vloer kijkt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_simulate():
    box_simulate = L.code_box("simulate", lines=11)
    box_simulate
    return (box_simulate,)


@app.cell(hide_code=True)
def check_simulate(box_simulate):
    result_simulate = L.check("simulate", box_simulate.value)
    result_simulate
    return (result_simulate,)


@app.cell(hide_code=True)
def hints_simulate():
    L.hints(
        "simulate",
        [
            "Stap 5 van het recept. In welke volgorde gaat één stap, en wat heeft elke functie nodig?",
            "Eerst `fall(y, v, dt)`, dan `bounce(y, v, e)`: elke functie geeft een nieuw paar terug, en dit paar gaat weer in `y, v`.",
            "`y, v = bounce(y, v, ___)`",
        ],
        why="`y, v = fall(y, v, dt)` en `y, v = bounce(y, v, e)` zetten een stap en kijken dan naar de vloer. Met stappen van 0,01 s stuitert de tennisbal tot 0,59, 0,35 en 0,21 m; met exacte natuurkunde zou de bal tot 0,56, 0,32 en 0,18 m komen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.md(r"""
    ### Oefening 4. Waarom mist de robot?
    """)
    return


@app.cell(hide_code=True)
def choice_gap_cell():
    choice_gap = L.choice(
        "gap",
        question="In een simulator leerde een robot een bal terug te slaan vlak na de derde stuit, met e = 0,9 voor de bal. Met een echte tennisbal slaat de robot elke keer te laat. Wat is de waarschijnlijkste oorzaak?",
        options={
            "right": "De reality gap: de echte bal houdt minder snelheid over, en de derde stuit komt eerder",
            "dt": "Een te grote tijdstap, want daardoor stuitert een gesimuleerde bal altijd hoger dan een echte bal",
            "practice": "Te weinig training: meer pogingen in dezelfde simulator leren de robot de echte bal",
        },
        correct="right",
        why={
            "right": "In het plaatje van het idee raakt de echte bal de vloer voor de derde keer op 1,64 s, en de gesimuleerde op 2,00 s: de robot slaat 0,36 s te laat. Meet de echte bal en geef de simulator de gemeten e, of train met veel waarden van e.",
            "dt": "Een te grote stap voegt wel energie toe: stuitert een bal met e = 0,9 bij stappen van 0,002 s (zoals in MuJoCo) als een tennisbal?",
            "practice": "Meer pogingen in dezelfde simulator leren de timing van e = 0,9 nog beter: komt de robot daarmee dichter bij de echte bal?",
        },
    )
    choice_gap
    return (choice_gap,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Robots worden al tientallen jaren eerst in computers uitgeprobeerd. In 1995 schreven Nick Jakobi, Phil Husbands en Inman Harvey aan de University of Sussex een vroeg paper over de reality gap, over regelaars voor robots uit evolutie in simulatie, en over de rol van ruis in de simulator. Andrew Howard en Nate Koenig begonnen Gazebo in 2002 aan de University of Southern California, om een paar robots tegelijk te simuleren. In 2012 presenteerden Emo Todorov, Tom Erez en Yuval Tassa MuJoCo, een physics engine voor besturing; Google DeepMind kocht MuJoCo in oktober 2021 en maakte het in mei 2022 open source. In 2017 trainden Josh Tobin, Pieter Abbeel en anderen een model op gesimuleerde beelden met willekeurige kleuren en texturen, ver van de werkelijkheid: met genoeg variatie in de simulator kan de echte wereld voor het model gewoon nog een variant lijken, schreven de onderzoekers. In 2019 draaide een robothand van OpenAI een Rubik's kubus naar de oplossing, met een model getraind in alleen simulatie, op ongeveer 13.000 jaar aan gesimuleerde ervaring. En in 2021 simuleerden Nikita Rudin en anderen aan ETH Zürich en bij NVIDIA 4.096 vierpotige ANYmal-robots tegelijk op één GPU, en leerden de robots in minder dan vier minuten lopen op een vlakke ondergrond.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Verandering in kleine stappen: differentiaalvergelijkingen](/course/open/math-euler-steps?lang=nl) zette je stappen van Euler voor één grootheid; hier stappen twee grootheden samen op, de hoogte en de snelheid, en een contact draait de bal om bij de vloer. In [Een robot in een bestand: URDF en MJCF](/course/open/rob-robot-description?lang=nl) las je het soort bestand waaruit een simulator als MuJoCo de wereld bouwt. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Voordoen en nadoen: learning from demonstration*, doe je een robot een beweging een paar keer voor, neem je het gemiddelde van de opnames, en rek je deze beweging op naar een nieuw doel.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_gap, result_bounce, result_fall, result_simulate):
    L.wrap_up(result_fall, result_bounce, result_simulate, choice_gap)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
