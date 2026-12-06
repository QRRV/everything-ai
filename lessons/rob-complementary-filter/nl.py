# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-complementary-filter. Route: course/route/lessen/robotica.yaml. Checks, de metingen, de standen van de slider en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-complementary-filter", "nl")
    C = L.checks   # de wiegende robot en de twee sensoren, de standen van de slider, de blend en estimate van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl) en [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_drift():
    quick_drift = L.choice(
        "quick-drift",
        question="Een robot houdt alleen met odometry bij waar de robot is, en rijdt een uur rond. Wat gebeurt er met de fout van de schatting?",
        options={
            "right": "De fout blijft groeien",
            "same": "De fout blijft even groot, want elke stap wordt met dezelfde encoder geteld",
            "shrink": "De fout krimpt naarmate de robot verder rijdt",
        },
        correct="right",
        why={
            "right": "Elke pose bouwt voort op de vorige pose, en de fout van elke stap blijft in alle poses daarna zitten. Niets trekt de schatting terug, want odometry ziet de wereld niet.",
            "same": "Elke stap telt een eigen kleine fout op bij de pose aan het begin van de stap: wat gebeurt er na een uur met al deze kleine fouten? Zie [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl).",
            "shrink": "Odometry kent alleen de beweging van de wielen: waar zou een correctie vandaan komen? Zie [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl).",
        },
    )
    quick_drift
    return (quick_drift,)


@app.cell(hide_code=True)
def quick_check_weight():
    quick_weight = L.choice(
        "quick-weight",
        question="Twee sensoren meten dezelfde afstand. De eerste heeft een variantie van 4 en de tweede een variantie van 1. Hoeveel gewicht krijgt de tweede bij inverse-variance weighting?",
        options={
            "right": "Vier keer zo veel als de eerste",
            "quarter": "Een kwart van het gewicht van de eerste, want de variantie is een kwart",
            "same": "Even veel als de eerste",
        },
        correct="right",
        why={
            "right": "Elke meting krijgt het gewicht 1 / de variantie: 1 / 4 = 0,25 voor de eerste en 1 / 1 = 1 voor de tweede. De sensor met de kleinste variantie is de betere, en trekt vier keer zo hard.",
            "quarter": "Het gewicht is 1 gedeeld door de variantie: is een kleine variantie het teken van een goede sensor of van een slechte? Zie [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl).",
            "same": "Gelijke gewichten geven het gewone gemiddelde: moet een slechte sensor even hard trekken als een goede? Zie [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl).",
        },
    )
    quick_weight
    return (quick_weight,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl) zag je hoe bij het optellen van kleine stappen elke fout zich opstapelt. In [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl) gaf je de betere van twee sensoren meer gewicht. Deze les brengt de twee ideeën samen voor een vraag voor elke robot op twee wielen, in de lucht of op benen, vele keren per seconde: hoe ver kantel ik? De ene sensor antwoordt glad en loopt toch weg, de andere loopt nooit weg en schudt. Een complementary filter neemt het beste van beide in één regel code, en robots in balans op twee wielen, drones in de lucht en telefoons met gevoel voor de kanteling in je hand hebben allemaal zo'n antwoord nodig.

    **Een voorbeeld uit het dagelijks leven.** In elk van je oren voelen drie kleine kanaaltjes met vocht hoe snel je hoofd draait, en twee kleine organen voelen de zwaartekracht. Draai een tijdje rond en stop: het vocht beweegt nog door, en de kamer lijkt verder te draaien, tot je gevoel voor de zwaartekracht en je ogen het weer winnen. Je hersenen combineren een sensor voor snelle draaiingen met een sensor voor de richting van beneden, net als het filter in deze les.
    """)
    return


@app.cell(hide_code=True)
def predict_still():
    guess_still = L.guess(
        "still",
        question="Een robot schat de eigen kanteling met een filter: 98% van elke nieuwe schatting komt van de gyroscoop en 2% van de versnellingsmeter, 100 keer per seconde. De gyroscoop meet 0,5 graad per seconde te veel. De robot staat een minuut rechtop en helemaal stil, en de versnellingsmeter meet de hele tijd 0°. Hoeveel zit de schatting na deze minuut ernaast?",
        options={
            "right": "Ongeveer 0,25°",
            "gyro": "Ongeveer 30°, net als de gyroscoop alleen, want 98 procent komt van de gyroscoop",
            "zero": "Precies 0°",
        },
        reveal="**Ongeveer 0,25°.** De gyroscoop alleen zou in deze minuut 0,5 × 60 = 30° optellen. In het filter telt elke stap 0,98 × 0,5 × 0,01 = 0,0049° fout op, en trekt elke stap 2% van de schatting terug naar de 0° van de versnellingsmeter. De twee houden elkaar in evenwicht waar 2% van de schatting 0,0049° is: bij 0,245°. Het filter komt daar binnen een paar seconden en blijft daar, want de versnellingsmeter laat de fout niet oplopen.",
    )
    guess_still
    return (guess_still,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een **gyroscoop** meet hoe snel de robot draait, in graden per seconde. Voor de kanteling tel je de metingen op, net als de ticks in [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl): elke stap verandert de kanteling met de draaisnelheid keer de tijdstap DT. Dat gaat glad en snel. Alleen: een gyroscoop met 0,5 graad per seconde te veel telt elke seconde 0,5° extra bij de kanteling op, en na een minuut zit de kanteling 30° ernaast. De fout stapelt zich op en krimpt nooit vanzelf.

        Een **versnellingsmeter** meet versnelling. Staat de robot stil of rijdt de robot met een vaste snelheid, dan voelt de robot alleen de zwaartekracht, naar beneden gericht, en uit de richting van de zwaartekracht volgt hoe ver de robot kantelt. Deze hoek loopt nooit weg, want de zwaartekracht wijst altijd dezelfde kant op. Toch schudt elke hobbel, elke rem en elk brommen van een motor de meting een paar graden heen en weer.

        De twee sensoren gaan op tegengestelde manieren de mist in: de gyroscoop is goed over korte tijd en slecht over lange tijd, de versnellingsmeter juist andersom. Een **complementary filter** gebruikt elke sensor waar de sensor goed in is. In elke stap telt het filter de gyroscoop op, en trekt het de uitkomst een klein stukje naar de versnellingsmeter:

        ```
        angle = α · (angle + rate · DT) + (1 − α) · accel
        ```

        Met α = 0,98 komt 98% van elke nieuwe schatting van de gyroscoop en 2% van de versnellingsmeter. Een schok van de versnellingsmeter komt voor slechts 2% door, en de schatting blijft glad. En de fout van de gyroscoop kan zich niet opstapelen: elke stap sluit 2% van het gat naar de versnellingsmeter, en bij 100 stappen per seconde is een oude fout na één seconde gekrompen tot 13% (0,98¹⁰⁰ ≈ 0,13). Net als in [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl) is de uitkomst een gewogen gemiddelde van twee schattingen van dezelfde hoek, met gewichten samen 1. Nieuw is de tijd: het filter bewaart de vorige schatting en bouwt daarop voort. De twee delen vullen elkaar aan, en daar komt de naam vandaan: complementair betekent aanvullend.

        Hieronder wiegt een robot in balans op twee wielen 10° naar voren en achteren, één keer per 5 seconden. De gyroscoop meet 0,5 graad per seconde te veel, en de versnellingsmeter schudt ongeveer 3°.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        De opgetelde gyroscoop volgt elke schommeling van de robot glad, en klimt toch elke seconde 0,5°: na 10 seconden zit de hoek 4,8° ernaast, en de hoek klimt verder. De versnellingsmeter blijft rond de echte kanteling, in een wolk van ruis: gemiddeld 2,47° ernaast. Geen van beide is alleen goed genoeg.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **gyroscoop** | een sensor voor hoe snel iets draait, in graden per seconde; opgeteld geeft de gyroscoop een weglopende hoek | `rate` |
        | **versnellingsmeter** | een sensor voor versnelling; bij stilstand voelt de sensor alleen de zwaartekracht, en de richting van de zwaartekracht geeft de kanteling | `accel` |
        | **complementary filter** | een sensor goed over korte tijd combineren met een sensor goed over lange tijd: elke stap α van de opgetelde ene en 1 − α van de andere | `blend(angle, rate, accel)` |
        | α | het deel van de gyroscoop in elke stap, hier 0,98 | `ALPHA` |
        | DT | de tijd tussen twee metingen, hier 0,01 s | `DT` |
        """),
        L.watch_out("Een versnellingsmeter voelt elke versnelling, niet alleen de zwaartekracht. Remt de robot, trekt de robot op of rijdt de robot over een hobbel, dan zegt de meting dat de robot kantelt terwijl de robot rechtop staat, en het kleine deel van de versnellingsmeter houdt de schade van zulke momenten klein. En de zwaartekracht zegt niets over de kijkrichting van de robot om de verticale as: draaien op de plek verandert niets aan de zwaartekracht, en voor de koers is een andere sensor nodig, zoals een kompas."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo houd je een stabiele kanteling bij met een gyroscoop en een versnellingsmeter:

    1. Lees de twee sensoren: de draaisnelheid van de gyroscoop in graden per seconde, en de hoek van de versnellingsmeter.
    2. Tel de gyroscoop op: de vorige schatting plus de draaisnelheid keer DT.
    3. Meng: α keer deze hoek plus 1 − α keer de hoek van de versnellingsmeter.
    4. Bewaar de uitkomst als nieuwe schatting, en begin de volgende stap daar.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De vorige schatting van de robot is 10°. In deze stap meet de gyroscoop 20 graden per seconde en de versnellingsmeter 13°. De cel doet stap 2 van het recept met DT = 0,01 s, en daarna stap 3 met α = 0,98. Voer de cel uit.
    """)
    return


@app.cell
def example_blend():
    _angle = 10.0
    _rate = 20.0
    _accel = 13.0

    _gyro_angle = _angle + _rate * 0.01
    print(round(_gyro_angle, 3))

    _new = 0.98 * _gyro_angle + 0.02 * _accel
    print(round(_new, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De gyroscoop brengt de schatting van 10° naar 10,2°. De versnellingsmeter zegt 13°, 2,8° hoger, en trekt de schatting 2% van de weg mee: 0,02 × 2,8 = 0,056°, naar 10,256°. Eén schokkerige meting van de versnellingsmeter verschuift de schatting een klein beetje. Blijft het verschil stap na stap bestaan, dan trekt het verschil de schatting helemaal mee.

    Hieronder loopt het filter over alle 1000 metingen van de wiegende robot. De slider zet α, van 0, de versnellingsmeter alleen, tot 1, de opgetelde gyroscoop alleen. De gestreepte lijn is de echte kanteling, de grijze stippen de versnellingsmeter, en de doorgetrokken lijn de schatting. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_alpha_cell():
    explore_alpha = L.explore("factor", "α", lambda a: C.alpha_frame(a, L.lang), start=0.5,
                              values=list(C.ALPHAS), role="",
                              task="Zoek de α waarbij de schatting het dichtst bij de echte kanteling blijft.")
    explore_alpha
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij α = 0,98 blijft de schatting het dichtst bij de echte kanteling: gemiddeld 0,29° ernaast, tegen 2,47° voor de versnellingsmeter alleen en 2,34° voor de gyroscoop alleen. Een lagere α laat meer van het schudden door. Een hogere α geeft de fout meer tijd voordat de versnellingsmeter de fout opvangt, en bij α = 1 loopt de schatting weg. De beste α hangt af van de sensoren: een versnellingsmeter met meer ruis vraagt om een grotere α, en een gyroscoop met een snellere drift om een kleinere.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_blend():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén stap van het filter

        `blend(angle, rate, accel)` doet één stap van het complementary filter. De functie krijgt de vorige schatting `angle` in graden, de `rate` van de gyroscoop in graden per seconde en de hoek `accel` van de versnellingsmeter, en moet de nieuwe schatting geven. `ALPHA` is 0,98 en `DT` 0,01 s. Vervang de twee keer `...`: `gyro_angle`, de hoek uit de gyroscoop, en wat de functie teruggeeft, de mix van de twee hoeken. De check roept `blend(0.0, 50.0, 2.0)` aan en probeert zes andere getallen. Het plaatje laat je `blend` 1000 keer achter elkaar los op de metingen van de wiegende robot.
        """),
        L.task("Vul de twee keer `...` in, zodat `blend` één stap van het complementary filter doet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blend():
    box_blend = L.code_box("blend", lines=8)
    box_blend
    return (box_blend,)


@app.cell(hide_code=True)
def check_blend(box_blend):
    result_blend = L.check("blend", box_blend.value)
    result_blend
    return (result_blend,)


@app.cell(hide_code=True)
def hints_blend():
    L.hints(
        "blend",
        [
            "Stap 2 en 3 van het recept. Stel de schatting was 0° en de gyroscoop meet 50 graden per seconde gedurende 0,01 s: hoe ver is de robot gedraaid?",
            "`gyro_angle` is de vorige `angle` plus de `rate` keer `DT`. De uitkomst is `ALPHA` keer `gyro_angle` plus `1 - ALPHA` keer `accel`.",
            "`gyro_angle = angle + rate * DT` en `return ALPHA * gyro_angle + ___ * accel`",
        ],
        why="`angle + rate * DT` telt de gyroscoop op voor één stap, en `ALPHA * gyro_angle + (1 - ALPHA) * accel` neemt 98% daarvan en 2% van de versnellingsmeter: voor `blend(0.0, 50.0, 2.0)` 0,5° uit de gyroscoop en 0,98 · 0,5 + 0,02 · 2 = 0,53°.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_estimate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het filter over een hele rit

        `estimate(readings)` krijgt een lijst met één paar `(rate, accel)` voor elke tijdstap, en moet de schatting na elke stap geven, voor een robot met een start rechtop op 0°. De `blend` van de course staat er al. Vervang de twee keer `...`: de nieuwe `angle` na elke stap, gebouwd op de vorige hoek, en wat `angles.append` aan `angles` toevoegt. De check roept `estimate([(100.0, 0.0), (100.0, 0.0), (0.0, 10.0)])` aan en probeert zes andere lijsten, waaronder een lege en de eerste vijf van `READINGS`, de metingen van de wiegende robot. Het plaatje laat je `estimate` los op alle 1000 metingen in `READINGS`.
        """),
        L.task("Vul de twee keer `...` in, zodat `estimate` de schatting na elke stap geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_estimate():
    box_estimate = L.code_box("estimate", lines=10)
    box_estimate
    return (box_estimate,)


@app.cell(hide_code=True)
def check_estimate(box_estimate):
    result_estimate = L.check("estimate", box_estimate.value)
    result_estimate
    return (result_estimate,)


@app.cell(hide_code=True)
def hints_estimate():
    L.hints(
        "estimate",
        [
            "Stap 4 van het recept. Van welke hoek gaat elke stap uit: 0°, of de schatting uit de vorige stap?",
            "Roep `blend` aan met de huidige `angle` en de twee metingen van deze stap, en bewaar de uitkomst in `angle`. Voeg daarna de nieuwe hoek toe aan `angles`.",
            "`angle = blend(angle, rate, accel)` en `angles.append(___)`",
        ],
        why="`angle = blend(angle, rate, accel)` bouwt elke schatting op de vorige, en `angles.append(angle)` bewaart de schatting: 0,98° na de eerste meting, 1,94° na de tweede, en 2,1° als de derde 2% van de weg naar de 10° van de versnellingsmeter trekt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_trust():
    mo.md(r"""
    ### Oefening 3. Welke sensor vertrouw je?

    Negen situaties voor een robot in balans op twee wielen. Geef bij elke situatie aan welke sensor de robot moet vertrouwen: de gyroscoop, de versnellingsmeter, of geen van beide. Vraag je bij elke situatie af: gebeurt het binnen een seconde, duurt het minuten, of heeft het niets met de kanteling te maken?
    """)
    return


@app.cell(hide_code=True)
def exercise_trust():
    sort_trust = L.sort("trust")
    sort_trust
    return (sort_trust,)


@app.cell(hide_code=True)
def check_trust(sort_trust):
    result_trust = L.check("trust", sort_trust)
    result_trust
    return (result_trust,)


@app.cell(hide_code=True)
def hints_trust():
    L.hints(
        "trust",
        [
            "Vraag je bij elke situatie af: gaat het om de kanteling? En duurt het minder dan een seconde, of minuten?",
            "Snelle veranderingen van de kanteling: de gyroscoop, glad en snel. De lange termijn: de versnellingsmeter, zonder drift. Een andere sensor is nodig voor alles buiten het zicht van de zwaartekracht: daarop loopt de gyroscoop alleen weg.",
            "Snelle kanteling, kabel op de vloer en brommende motoren gaan snel. Welke drie situaties duren ___?",
        ],
        why="**Vertrouw de gyroscoop:** snelle kanteling, kabel op de vloer, brommende motoren. **Vertrouw de versnellingsmeter:** na een uur, net aan, lange helling. **Geen van beide:** naar het noorden, plek in de kamer, rijsnelheid. Een complementary filter doet de eerste twee tegelijk: de gyroscoop voor snelle veranderingen, de versnellingsmeter op de lange termijn. De koers, de plek en de snelheid vragen om een kompas, wielencoders, een camera of GPS.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_alpha():
    mo.md(r"""
    ### Oefening 4. Alleen de gyroscoop
    """)
    return


@app.cell(hide_code=True)
def choice_alpha_cell():
    choice_alpha = L.choice(
        "alpha",
        question="Wat doet het complementary filter met α = 1?",
        options={
            "right": "Het filter telt alleen de gyroscoop op, en loopt weg",
            "accel": "Het filter volgt alleen de versnellingsmeter, want α is het deel van de sensor zonder drift",
            "stop": "Het filter verandert niet meer",
        },
        correct="right",
        why={
            "right": "Met α = 1 krijgt de versnellingsmeter 1 − 1 = 0: niets trekt de schatting terug, en de fout van de gyroscoop stapelt zich op, zoals in het eerste plaatje van deze les. Op de slider zit α = 1 na 10 seconden 4,78° ernaast, en de fout groeit verder.",
            "accel": "α is het deel van de gyroscoop in elke stap: welke sensor krijgt 1 − α?",
            "stop": "De gyroscoop telt nog steeds in elke stap de draaisnelheid keer DT op: staat de hoek dan stil?",
        },
    )
    choice_alpha
    return (choice_alpha,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1852 liet de Franse natuurkundige Léon Foucault met een snel draaiend wiel in een frame zien dat de aarde draait, en gaf het instrument de naam gyroscoop, uit het Griekse *gyros*, cirkel, en *skopein*, kijken. In de twintigste eeuw hielden schepen, vliegtuigen en raketten de eigen stand bij met gyroscopen en versnellingsmeters. In 1975 vergeleek Walter T. Higgins het complementary filter met het Kalman filter, een algemenere methode voor latere lessen, in een tijdschrift over lucht- en ruimtevaart en elektronische systemen. Vanaf ongeveer 2010 kregen telefoons kleine gyroscopen op een chip, naast de versnellingsmeter in het toestel. In hetzelfde jaar beschreef Sebastian Madgwick in een rapport van de University of Bristol een filter voor de oriëntatie: hetzelfde idee in drie dimensies, met een kompas voor de koers als er een kompas is.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Waar ben ik? Odometry en gegist bestek](/course/open/rob-odometry?lang=nl) zag je hoe bij het optellen van kleine stappen elke fout zich opstapelt, en in [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl) gaf je de betere van twee sensoren meer gewicht. In deze les bracht je de twee samen: je schreef één stap van een complementary filter, liet het filter over een hele rit lopen, en vond de α voor een stabiele kanteling, glad dankzij de gyroscoop en zonder drift dankzij de versnellingsmeter. Het domein *Robotica en embodied AI* bouwt hierop voort: de volgende les, *Project: je robot houdt de eigen plek bij*, brengt odometry naar je eigen project, met een robot op een parcours en een vergelijking van de schatting met het echte pad.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_alpha, result_blend, result_estimate, result_trust):
    L.wrap_up(result_blend, result_estimate, result_trust, choice_alpha)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
