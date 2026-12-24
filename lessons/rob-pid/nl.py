# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-pid. Route: course/route/lessen/robotica.yaml. Checks, the cart on its slope, the plane over the gains and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-pid", "nl")
    C = L.checks   # the cart on its slope, the gains of the plane, the course's stops_short and pid


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_push():
    quick_push = L.choice(
        "quick-push",
        question="Een karretje rijdt met proportionele regeling, K = 2, naar het doel op 1 m. Het karretje staat nu op 0,7 m. Hoe hard duwt de motor?",
        options={
            "right": "0,6 m/s² vooruit",
            "position": "1,4 m/s² vooruit, want de duw is K keer de plek van het karretje",
            "back": "0,6 m/s² achteruit",
        },
        correct="right",
        why={
            "right": "De regelfout is 1 − 0,7 = 0,3 m, en de duw 2 × 0,3 = 0,6 m/s². De fout is positief: de duw gaat vooruit.",
            "position": "Proportionele regeling duwt K keer de regelfout: wat is de fout op 0,7 m met het doel op 1 m? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
            "back": "Het karretje staat voor het doel, en de regelfout is positief: welke kant op gaat een positieve duw? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
        },
    )
    quick_push
    return (quick_push,)


@app.cell(hide_code=True)
def quick_check_on_off():
    quick_on_off = L.choice(
        "quick-on-off",
        question="Een karretje rijdt met aan-uitregeling naar het doel: volle kracht vooruit zolang het karretje voor het doel staat, volle kracht achteruit zodra het voorbij is. Wat doet het karretje bij het doel?",
        options={
            "right": "Het blijft heen en weer voorbij schieten",
            "gentle": "Het remt rustig af, want de duw wordt kleiner als het karretje dichtbij komt",
            "short": "Het stopt net voor het doel",
        },
        correct="right",
        why={
            "right": "De duw is altijd volle kracht, 5 m/s², de ene of de andere kant op: het karretje komt met snelheid bij het doel, schiet voorbij, en de duw keert steeds weer om.",
            "gentle": "Aan-uitregeling kent twee duwen, volle kracht vooruit en volle kracht achteruit: wordt de duw kleiner bij het doel? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
            "short": "Zolang het karretje voor het doel staat, duwt de motor met volle kracht vooruit: kan het karretje daar stilstaan? Zie [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl).",
        },
    )
    quick_on_off
    return (quick_on_off,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl) bracht proportionele regeling een karretje naar het doel op een vlak spoor. Echte machines hebben het zelden zo makkelijk: een robotarm houdt een gewicht omhoog tegen de zwaartekracht in, een drone hangt in een constante wind, een auto op cruisecontrol rijdt een heuvel op. Iets wat steeds terugduwt laat proportionele regeling te kort komen, en een sterkere versterking maakt het gat kleiner, nooit dicht. Twee extra termen lossen dat op: een term voor de fouten tot nu toe, en een term voor hoe snel de fout verandert. Samen met de proportionele term vormen de twee de PID-regelaar. Een PID-regelaar houdt cruisecontrol op snelheid, drones recht en robotarmen op koers.

    **Een voorbeeld uit het dagelijks leven.** Blijft de douche net te koud, dan draai je de kraan steeds een stukje verder, zolang het water koud blijft. Wordt het water snel warmer, dan stop je met draaien nog voor het te heet wordt. Je stuurt met hoe ver het water er nu naast zit, met hoe lang het er al naast zit, en met hoe snel het verandert.
    """)
    return


@app.cell(hide_code=True)
def predict_slope():
    guess_slope = L.guess(
        "slope",
        question="Het karretje staat nu onderaan een helling, en de helling trekt het karretje 1 m/s² terug. Het karretje rijdt met proportionele regeling, K = 4, 1 m omhoog naar het doel. Waar is het karretje na 10 seconden?",
        options={
            "right": "Het staat stil, 25 cm voor het doel",
            "goal": "Op het doel, want de duw gaat door zolang er een fout is",
            "back": "Weer onderaan de helling",
        },
        reveal="**Het staat stil, 25 cm voor het doel.** Op 25 cm voor het doel is de duw 4 × 0,25 = 1 m/s², precies zo hard als de helling terugtrekt, en het karretje staat stil. Dichter bij het doel zou de duw zwakker zijn dan de helling. Het gat blijft, hoe lang je ook wacht.",
    )
    guess_slope
    return (guess_slope,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Het karretje van [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl) staat nu onderaan een helling, en het doel ligt 1 m hoger. De helling trekt het karretje 1 m/s² terug, ongeveer zo hard als een oprit met 10 cm stijging per meter. De motor duwt nog steeds hooguit 5 m/s², en wrijving haalt er nog steeds 2 m/s² af voor elke m/s.

        Met proportionele regeling en K = 4 komt het karretje omhoog en blijft het stilstaan op 25 cm voor het doel. Daar is de duw 4 × 0,25 = 1 m/s², precies zo hard als de helling terugtrekt. Dichter bij het doel zou de duw zwakker zijn dan de helling. Blijft er een regelfout over als alles tot rust is gekomen, dan is dat een **blijvende regelfout**. Een sterkere versterking maakt de fout kleiner, met K = 8 blijft er 12,5 cm over, maar geen enkele versterking maakt de fout 0.

        Een **PID-regelaar** voegt twee termen toe aan de duw:

        ```
        push = Kp · error + Ki · total + Kd · change
        ```

        De P-term (Kp · `error`) is proportionele regeling: deze term kijkt naar de fout van nu. De I-term (Ki · `total`) kijkt naar het verleden: `total` telt de fout van elke stap op, keer de lengte van een stap. Blijft het karretje te kort, dan groeit `total` steeds verder, en daarmee de duw, tot het karretje bij het doel is. De I komt van integraal, de naam in de wiskunde voor zo'n som over de tijd. De D-term (Kd · `change`) kijkt vooruit: `change` is hoe snel de fout verandert, in meter per seconde. Nadert het karretje, dan krimpt de fout, is `change` negatief en remt de D-term. De D komt van differentiëren: hoe snel de fout verandert is de afgeleide van de fout naar de tijd.

        Hieronder het karretje op de helling met alleen P, met P en I, en met alle drie, 10 seconden lang vanuit stilstand op 0.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        Met alleen P komt het karretje tot 0,86 m. Daarna zakt het iets terug en blijft het stilstaan op 25 cm voor het doel. De I-term brengt het karretje bij het doel: het schiet 6 cm voorbij en blijft vanaf 4,65 s binnen 5 cm van het doel. De D-term remt het karretje af bij het naderen: het schiet 0,7 cm voorbij en blijft vanaf 1,65 s binnen 5 cm. Op het doel is de fout 0, en duwen de P- en de D-term niets: alleen de I-term duwt nog de 1 m/s² waarmee het karretje op de helling blijft staan.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **blijvende regelfout** | de regelfout als alles tot rust is gekomen, hier 25 cm met proportionele regeling op de helling | `stops_short(gain, slope)` |
        | **PID-regelaar** | een regelaar met drie termen in de duw: de fout van nu (P), de som van de fouten tot nu toe (I) en hoe snel de fout verandert (D) | `pid(kp, ki, kd)` |
        | P-term | Kp keer de fout van nu | `kp * error` |
        | I-term | Ki keer de som van de fouten tot nu toe, elke fout keer de lengte van een stap | `ki * total` |
        | D-term | Kd keer hoe snel de fout verandert, in meter per seconde | `kd * change` |
        | Kp, Ki, Kd | de drie versterkingen van een PID-regelaar | `kp`, `ki`, `kd` |
        """),
        L.watch_out("Ver van het doel telt de I-term grote fouten op, en na het doel moet de som eerst weer krimpen voor de duw loslaat: met Ki = 4 schiet het karretje 48 cm voorbij. Dit heet integral windup. Echte regelaars begrenzen de som, of stoppen met optellen zolang de motor al met volle kracht duwt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo stuur je iets met een PID-regelaar naar een gewenste waarde, bij elke tijdstap:

    1. Meet, en bereken de regelfout: de gewenste waarde min de meting.
    2. Tel de fout keer de lengte van een stap op bij het totaal.
    3. Bereken hoe snel de fout verandert: de fout min de fout van de vorige stap, gedeeld door de lengte van een stap.
    4. Duw Kp keer de fout, plus Ki keer het totaal, plus Kd keer de verandering, hooguit wat de motor kan.
    5. Onthoud deze fout voor de volgende stap, laat één tijdstap voorbijgaan, en begin weer bij stap 1.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het karretje staat op 0,6 m, bij de vorige stap stond het 0,5 m voor het doel, en het totaal tot nu toe is 0,3. De cel doet stap 1 tot en met 4 van het recept met Kp = 4, Ki = 1, Kd = 0,5 en een stap van 0,05 s. Voer de cel uit.
    """)
    return


@app.cell
def example_step():
    _error = 1.0 - 0.6
    print(round(_error, 2))

    _total = 0.3 + _error * 0.05
    print(round(_total, 2))

    _change = (_error - 0.5) / 0.05
    print(round(_change, 2))

    _push = 4.0 * _error + 1.0 * _total + 0.5 * _change
    print(round(_push, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De fout is 0,4 m, en het totaal groeit naar 0,3 + 0,4 × 0,05 = 0,32. De fout kromp in 0,05 s met 10 cm: de verandering is −0,1 / 0,05 = −2 m/s, en het karretje nadert met 2 m/s. De P-term duwt 4 × 0,4 = 1,6 m/s², de I-term 1 × 0,32 = 0,32 m/s², en de D-term 0,5 × −2 = −1 m/s². Samen is dat 0,92 m/s², minder dan de 1 m/s² van de helling: op 40 cm voor het doel houdt de D-term het karretje al tegen. Zonder D-term zou de duw 1,92 m/s² zijn.

    Hieronder het karretje op de helling met Kp = 4 en andere waarden van Ki en Kd. Sleep de stip: van links naar rechts is Ki, van onder naar boven Kd.
    """)
    return


@app.cell(hide_code=True)
def explore_gains_cell():
    plane_gains = L.plane("gains", "Ki", "Kd", lambda _ki, _kd: C.gains_frame(_ki, _kd, L.lang), list(C.KIS), list(C.KDS),
                          start=C.START, role="", task="Zoek de Ki en Kd waarmee het karretje het snelst binnen 5 cm van het doel blijft.")
    plane_gains
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Met Ki = 0 blijft het karretje 25 cm voor het doel staan, wat Kd ook is: alleen de I-term haalt de blijvende regelfout weg. Ki = 1 met Kd = 0,5 is het snelst: vanaf 1,65 s binnen 5 cm van het doel, en hooguit 0,7 cm voorbij. Een grotere Ki brengt het karretje sneller omhoog, en de som loopt op: Ki = 4 zonder D schiet 48 cm voorbij. Een grotere Kd remt meer dan nodig: met Ki = 1 en Kd = 4 kruipt het karretje omhoog, krijgt de I-term meer tijd om te groeien, en schiet het karretje 8,1 cm voorbij. Pas na 9,15 s blijft het karretje binnen 5 cm. Ki = 0,5 is te zwak: na 10 seconden staat het karretje nog 5,6 cm voor het doel.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_short():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe ver te kort

        `stops_short(gain, slope)` krijgt de versterking `gain` van proportionele regeling en hoe hard de helling het karretje terugtrekt, `slope`, in m/s², en moet de blijvende regelfout `error` geven: hoe ver voor het doel het karretje stil komt te staan. Bij stilstand houdt de duw `gain * error` de helling precies tegen. Vervang de `...`. De check roept `stops_short(4.0, 1.0)` aan en probeert zes andere versterkingen en hellingen. Het plaatje tekent je antwoord als lijn naast het karretje met K = 4 op de helling.
        """),
        L.task("Vul de `...` in, zodat `stops_short` de blijvende regelfout geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_short():
    box_short = L.code_box("short", lines=5)
    box_short
    return (box_short,)


@app.cell(hide_code=True)
def check_short(box_short):
    result_short = L.check("short", box_short.value)
    result_short
    return (result_short,)


@app.cell(hide_code=True)
def hints_short():
    L.hints(
        "short",
        [
            "In het idee stond het karretje met K = 4 stil op 25 cm voor het doel. Wat is 4 × 0,25, en hoe hard trekt de helling?",
            "Bij stilstand is `gain * error` gelijk aan `slope`. Deel beide kanten door de `gain`.",
            "`error = ___ / gain`",
        ],
        why="`error = slope / gain`: `stops_short(4.0, 1.0)` geeft 0,25, en twee keer zo veel versterking, `stops_short(8.0, 1.0)`, geeft 0,125: de helft van de afstand, en nooit 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_pid():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een PID-regelaar

        `pid(kp, ki, kd)` rijdt het karretje `STEPS` tijdstappen de helling op, 200 stappen van `DT` = 0,05 s, en moet `positions` geven: waar het karretje na elke stap is. Het karretje begint stil op 0, het doel is `GOAL`, 1 m, en `for _ in range(STEPS)` doet elke stap één ronde van het recept. De `error` staat er al, net als `last`, de fout van de vorige stap; `cart_step(position, speed, push)` van de course laat het karretje één stap bewegen op de helling. Vervang de drie keer `...`: het nieuwe `total`, de verandering `change` van de fout, en de `push` van de drie termen met de versterkingen `kp`, `ki` en `kd`. De check roept `pid(4.0, 1.0, 0.5)` aan en probeert zes andere sets versterkingen. Het plaatje tekent waar je karretje is in `pid(4.0, 1.0, 0.5)`.
        """),
        L.task("Vul de drie keer `...` in, zodat `pid` het karretje stuurt met een PID-regelaar."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pid():
    box_pid = L.code_box("pid", lines=16)
    box_pid
    return (box_pid,)


@app.cell(hide_code=True)
def check_pid(box_pid):
    result_pid = L.check("pid", box_pid.value)
    result_pid
    return (result_pid,)


@app.cell(hide_code=True)
def hints_pid():
    L.hints(
        "pid",
        [
            "Stap 2 tot en met 4 van het recept. In de eerste stap is de fout 1 m: wat wordt `total` na één stap van 0,05 s?",
            "`total` telt er `error * DT` bij op. `change` is de `error` min `last`, gedeeld door `DT`. De `push` is `kp` keer de fout, plus `ki` keer het totaal, plus `kd` keer de verandering.",
            "`total = total + error * DT`, `change = (error - last) / DT` en `push = ___`",
        ],
        why="`total = total + error * DT` telt de fouten op, `change = (error - last) / DT` is hoe snel de fout verandert, en `push = kp * error + ki * total + kd * change` telt de drie termen op: in de eerste stap is de duw 4 × 1 + 1 × 0,05 + 0,5 × 0 = 4,05 m/s².",
    )
    return


@app.cell(hide_code=True)
def text_exercise_terms():
    mo.md(r"""
    ### Oefening 3. Welke term?

    Negen zinnen over het karretje op de helling, elk over één van de drie termen van een PID-regelaar. Geef elke zin een term. Vraag bij elke zin: hangt dit af van de fout van nu, van alle fouten tot nu toe, of van hoe snel de fout verandert?
    """)
    return


@app.cell(hide_code=True)
def exercise_terms():
    sort_terms = L.sort("terms")
    sort_terms
    return (sort_terms,)


@app.cell(hide_code=True)
def check_terms(sort_terms):
    result_terms = L.check("terms", sort_terms)
    result_terms
    return (result_terms,)


@app.cell(hide_code=True)
def hints_terms():
    L.hints(
        "terms",
        [
            "Elke term heeft drie zinnen. Vraag bij elke zin: kijkt dit naar dit moment, naar alle stappen tot nu toe, of naar de verandering sinds de vorige stap?",
            "De P-term is de versterking keer de fout van nu. De I-term telt de fouten op. De D-term is 0 zolang de fout gelijk blijft.",
            "Op dit moment, Alleen te kort en 4 × 0,25 horen bij de P-term. Welke drie horen bij de ___-term?",
        ],
        why="**P-term:** op dit moment, alleen te kort, 4 × 0,25. **I-term:** telt steeds op, houdt de helling, alle stappen tot nu toe. **D-term:** remt, niets bij stilstand, hoe snel. De P-term ziet het heden, de I-term het verleden, en de D-term de kant waar de fout op gaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_still():
    mo.md(r"""
    ### Oefening 4. Stilstaan
    """)
    return


@app.cell(hide_code=True)
def choice_still_cell():
    choice_still = L.choice(
        "still",
        question="Op de helling staat het karretje met alleen P stil op 25 cm voor het doel. Welke term van een PID-regelaar zou groeien zolang het karretje daar staat?",
        options={
            "right": "De I-term",
            "d": "De D-term, want deze term reageert als het karretje stopt",
            "p": "De P-term",
        },
        correct="right",
        why={
            "right": "Elke stap op 25 cm voor het doel telt 0,25 × 0,05 = 0,0125 op bij het totaal, en met Ki = 1 groeit de duw elke seconde met 0,25 m/s², tot het karretje doorrijdt naar het doel. De P-term blijft 4 × 0,25 = 1 m/s², en de D-term is 0 zolang de fout gelijk blijft.",
            "d": "De D-term kijkt naar hoe snel de fout verandert: hoe snel verandert de fout als het karretje stilstaat?",
            "p": "De P-term is Kp keer de fout van nu: verandert de fout als het karretje stilstaat?",
        },
    )
    choice_still
    return (choice_still,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1911 bouwde Elmer Sperry een automatische stuurinrichting voor schepen, op gevoel ontworpen en niet berekend. In 1922 schreef Nicolas Minorsky, een ingenieur geboren in Rusland en werkzaam in de Verenigde Staten, een paper over het automatisch sturen van schepen. Minorsky had gekeken hoe een roerganger stuurt: op de koersfout van nu, op de fout tot nu toe, en op hoe snel de fout verandert. Dat zijn de P, de I en de D. Bij proeven op het slagschip USS New Mexico hield sturen met P en I het schip binnen 2 graden van de koers, en met de D-term erbij binnen 1/6 graad. De marine nam het systeem niet in gebruik, omdat de bemanningen zich ertegen verzetten. In 1942 publiceerden John G. Ziegler en Nathaniel B. Nichols regels om de drie versterkingen af te stellen met een proef op de machine zelf: verhoog de P-versterking tot de machine gaat schommelen, en reken alle drie uit met deze versterking en de tijd van één schommeling.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Meten, vergelijken, bijsturen: regelen met terugkoppeling](/course/open/rob-feedback?lang=nl) bracht proportionele regeling het karretje naar het doel op een vlak spoor. Op een helling komt de regeling te kort: je rekende uit hoeveel, de blijvende regelfout, en schreef een PID-regelaar, met een I-term voor het gat en een D-term om te remmen voor het doel. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Project: naar een doel rijden*, stuurt je eigen robot naar een doel met proportionele regeling van de koers en de afstand, met de plek uit de eigen odometrie van je robot.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_still, result_pid, result_short, result_terms):
    L.wrap_up(result_short, result_pid, result_terms, choice_still)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
