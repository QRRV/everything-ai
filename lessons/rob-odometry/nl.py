# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-odometry. Route: course/route/lessen/robotica.yaml. Checks, de robot, de standen van de slider en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-odometry", "nl")
    C = L.checks   # de robot met twee wielencoders, de standen van de slider, odometry_step en track van de course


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
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="Een robot heeft de twee wielen 0,2 m uit elkaar. Het linkerwiel draait op 0,2 m/s en het rechterwiel op 0,4 m/s. Hoe snel draait de robot?",
        options={
            "right": "1 radiaal per seconde",
            "difference": "0,2 radialen per seconde, het verschil van de twee wielen",
            "sum": "3 radialen per seconde",
        },
        correct="right",
        why={
            "right": "De robot draait met het verschil van de wielen gedeeld door de afstand tussen de wielen: (0,4 − 0,2) / 0,2 = 1 radiaal per seconde, naar links, want het rechterwiel is sneller.",
            "difference": "0,2 is een verschil in m/s, en geen hoek: waardoor deel je dit verschil voor radialen per seconde? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "sum": "3 is de som van de twee snelheden gedeeld door 0,2: zegt de som van de snelheden hoe snel de robot draait? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def quick_check_pose():
    quick_pose = L.choice(
        "quick-pose",
        question="Een robot op een vloer staat op x = 1 m en y = 2 m, en kijkt recht omhoog, langs de y-as. Wat is de pose (x, y, θ) van de robot?",
        options={
            "right": "(1; 2; π / 2)",
            "place": "(1; 2), want een pose is waar de robot is",
            "zero": "(1; 2; 0)",
        },
        correct="right",
        why={
            "right": "x en y zeggen waar de robot is, en de koers θ zegt welke kant de robot op kijkt: recht omhoog is een kwartslag naar links vanaf de x-as, π / 2 radialen.",
            "place": "Op een vloer heeft een pose drie getallen: wat zegt (1; 2) niet over de robot? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "zero": "Een koers van 0 kijkt langs de x-as: hoe ver moet de robot vanaf daar draaien om omhoog te kijken? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_pose
    return (quick_pose,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) bracht je de pose van een robot verder met de snelheden van de twee wielen. Een echte robot kent deze snelheden niet precies, maar telt wel hoe ver de wielen draaien. Deze les maakt van deze telling een schatting van de plek van de robot: na elke korte stap, en over een hele rit. Robotstofzuigers, magazijnrobots en robotmaaiers doen dit voortdurend. Het werkt goed voor een paar meter en loopt daarna weg, en de manier van weglopen laat zien waarom een robot ook andere sensoren nodig heeft: de volgende lessen voegen deze sensoren toe.

    **Een voorbeeld uit het dagelijks leven.** Loop met je ogen dicht door een bekende kamer. Je telt je stappen en voelt je bochten, en de eerste paar meter weet je goed waar je bent. Na een tijdje weet je het minder zeker, en één bocht een tikje scheef brengt je bij de verkeerde muur. Doe je je ogen open, dan weet je het weer.
    """)
    return


@app.cell(hide_code=True)
def predict_drift():
    guess_drift = L.guess(
        "drift",
        question="Een robot telt de ticks van de twee wielen om bij te houden waar de robot is. De robot rijdt tot de telling 10 m rechtdoor zegt, met even veel ticks op beide wielen. Toch is het rechterwiel 1% kleiner dan het programma denkt, en de wielen staan 0,2 m uit elkaar. Hoe ver staat de robot van de plek volgens de telling?",
        options={
            "right": "Ongeveer 2,5 m",
            "percent": "Ongeveer 10 cm, want 1 procent van 10 meter is 10 centimeter",
            "none": "Helemaal niet: beide wielen tellen even veel ticks",
        },
        reveal="**Ongeveer 2,5 m.** Voor elke meter van het linkerwiel rolt het rechterwiel 1 cm minder. Hierdoor draait de robot 0,01 / 0,2 = 0,05 radiaal per meter naar rechts, en het programma merkt niets: aan beide kanten tellen de encoders even veel ticks. Na 10 m zit de koers 0,5 radiaal ernaast, ongeveer 29°, en de robot is in een bocht naar rechts afgedreven. Na 2 m zit de robot 0,1 m ernaast, na 5 m 0,62 m en na 10 m 2,48 m: twee keer zo ver, vier keer zo veel fout. Een kleine fout in de koers groeit uit tot een grote fout in de plek.",
    )
    guess_drift
    return (guess_drift,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een wielencoder telt ticks terwijl het wiel draait: een vast aantal per omwenteling. Bij de robot van deze les heeft een wiel een omtrek van 0,36 m, en de encoder geeft 360 ticks per omwenteling: één tick is 1 mm rollen. Van deze ticks de beweging van de robot maken heet **odometry**. Het woord komt van de kilometerteller van een auto, in het Engels *odometer*; in het Grieks is *hodos* weg en *metron* maat.

        Honderd keer per seconde leest de robot hoeveel ticks elk wiel sinds de vorige meting maakte. De ticks keer de meters per tick geven hoe ver elk wiel rolde: links en rechts, in meter. Net als bij de wielsnelheden in [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) ging het midden van de robot het gemiddelde van de twee vooruit, en draaide de robot met het verschil gedeeld door de afstand W tussen de wielen:

        ```
        distance = (left + right) / 2
        turn = (right − left) / W
        ```

        Daarna gaat de pose (x, y, θ) één stap verder, met de koers θ aan het begin van de stap:

        ```
        x = x + distance · cos θ
        y = y + distance · sin θ
        θ = θ + turn
        ```

        Dit zijn de stappen van Euler van de differential drive, met de afgelegde afstanden van de wielen in plaats van de snelheden keer dt. Herhaal dit bij elke meting, telkens vanaf de pose uit de vorige stap, en de robot heeft altijd een schatting van de eigen pose. Je plek uitrekenen uit het vertrekpunt en elke beweging sinds de start (hoe ver en in welke richting) heet **gegist bestek**. Zeelieden voeren eeuwenlang op deze manier, met een kompas, een klok en een schatting van de snelheid van het schip. Odometry is gegist bestek met wielencoders. Hieronder de poses van een robot, berekend uit de ticks tijdens een rondje van 83 stappen, en hoe ver de schatting ernaast zit als het rechterwiel 1% kleiner is dan het programma denkt.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        Het rondje sluit, want elke tick is goed geteld en elk wiel is zo groot als het programma denkt. Het tweede plaatje laat zien wat er gebeurt als één getal niet klopt. Elke meter loopt de koers iets verder weg, en een scheve koers stuurt elke volgende stap de verkeerde kant op. De fout blijft niet gelijk: de fout stapelt zich op, steeds sneller, want elke pose bouwt voort op de vorige pose en houdt alle fouten van de eerdere stappen vast. Odometry is goed voor een korte rit en slecht voor een lange, tenzij iets anders de schatting verbetert.

        Fouten zijn er in soorten. Een wiel, een breedte of een encoder anders dan het programma denkt geeft bij elke rit dezelfde fout, en deze fout kun je één keer meten en verbeteren. Slippen op een natte vloer of een hobbel over een drempel komt bij toeval en verschilt per rit. Beweegt de robot terwijl de wielen stilstaan, dan merkt de odometry helemaal niets.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **odometry** | schatten hoe ver en in welke richting een robot bewoog uit hoe ver de wielen draaiden, geteld door wielencoders | `odometry_step(pose, left_ticks, right_ticks)` |
        | **gegist bestek** | uitrekenen waar je bent uit het vertrekpunt en elke beweging sinds de start; de fout van elke beweging blijft in elke positie daarna zitten | `track(ticks)` |
        | tick | één tel van een wielencoder: hier 1 mm rollen | `METERS_PER_TICK` |
        | W | de afstand tussen de twee wielen, in meter | `WIDTH` |
        """),
        L.watch_out("Odometry ziet de wereld niet. Odometry weet alleen wat de wielen deden, en merkt geen slip, hobbel of duw op. De schatting wordt ook nooit vanzelf beter: de schatting loopt alleen verder weg. Een fout in de koers richt de meeste schade aan, want deze fout stuurt elke volgende stap de verkeerde kant op."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo houd je een robot op twee wielen bij met de encoders:

    1. Reken de ticks van elk wiel om naar meter: de ticks keer de meters per tick.
    2. Het midden van de robot ging het gemiddelde van de twee afstanden vooruit. De robot draaide met het rechterwiel min het linkerwiel, gedeeld door de afstand tussen de wielen: positief bij een draai naar links.
    3. Breng de pose verder: x met de afstand keer cos θ en y met de afstand keer sin θ, met de koers aan het begin van de stap. Tel daarna de draai op bij θ.
    4. Herhaal vanaf de nieuwe pose bij elke meting. De fouten gaan mee: elke pose bouwt voort op de vorige pose.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een robot start in de oorsprong, met de neus langs de x-as. In de eerste stap telt het linkerwiel 300 ticks en het rechterwiel 260, en in de tweede stap tellen beide wielen 200 ticks. De cel doet stap 1 en 2 van het recept voor de eerste stap. Deze stap bracht het midden 0,28 m langs de x-as vooruit, want aan het begin was de koers 0, en draaide de robot met `_turn`. Daarna brengt de cel de pose 0,2 m verder in de nieuwe richting: stap 3 voor de tweede stap. Voer de cel uit.
    """)
    return


@app.cell
def example_odometry():
    import numpy as np

    _left = 300 * 0.001
    _right = 260 * 0.001
    _distance = (_left + _right) / 2
    _turn = (_right - _left) / 0.2
    print(round(_distance, 3), round(_turn, 3))

    _x = 0.28 + 0.2 * np.cos(_turn)
    _y = 0.0 + 0.2 * np.sin(_turn)
    print(round(_x, 3), round(_y, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste stap bracht het midden 0,28 m vooruit en draaide de robot 0,2 radiaal naar rechts, want het linkerwiel kwam verder. De tweede stap gaat 0,2 m in de nieuwe richting, iets rechts van de x-as, naar (0,476; −0,04). Na twee stappen denkt de robot daar te staan, en elke volgende stap begint bij deze pose.

    Hieronder rijdt de robot rechtdoor volgens de odometry: beide encoders tellen even veel ticks. Toch is het rechterwiel 1% kleiner dan het programma denkt. De slider zet hoeveel meter de robot rijdt, van 1 tot 10. De gestreepte lijn is waar de robot volgens de odometry heen ging, de doorgetrokken lijn is het echte pad, en de paarse lijn is de fout tussen de twee eindpunten. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_meters_cell():
    explore_meters = L.explore("meters", "gereden meters", lambda m: C.drive_frame(m, L.lang), start=5,
                               values=list(C.METERS), role="",
                               task="Zoek de eerste afstand waarbij de robot meer dan 1 m ernaast zit.")
    explore_meters
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 7 m zit de robot 1,22 m ernaast, na een draai van 20° waar de odometry niets van merkte. Vergelijk 5 en 10 m: 0,62 en 2,48 m. Twee keer zo ver geeft ongeveer vier keer zo veel fout, want de fout in de koers groeit met elke meter, en elke meter gaat in een richting een stukje verder ernaast. Een wiel met 1% verschil is heel gewoon: een versleten band of een band met iets minder lucht geeft dit verschil al.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_odometry():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van ticks naar een stap

        `odometry_step(pose, left_ticks, right_ticks)` krijgt de `pose` van de robot als `(x, y, heading)` en de ticks van de twee wielen in één stap, en moet de pose na deze stap geven. `METERS_PER_TICK` is 0,001 m, en `WIDTH`, de afstand tussen de wielen, 0,2 m. `left` en `right` staan er al, in meter, en de laatste regels brengen `x`, `y` en `heading` verder met `np.cos` en `np.sin`. Vervang de twee keer `...`: `distance`, hoe ver het midden van de robot ging, en `turn`, hoe ver de robot draaide in radialen, positief naar links. De check roept `odometry_step((0.0, 0.0, 0.0), 100, 120)` aan en probeert zes andere poses en aantallen ticks. Het plaatje rijdt met je functie een vierkant van 1 m, 84 stappen achter elkaar.
        """),
        L.task("Vul de twee keer `...` in, zodat `odometry_step` de ticks van één stap omrekent naar de nieuwe pose."),
    ])
    return


@app.cell(hide_code=True)
def exercise_odometry():
    box_odometry = L.code_box("odometry", lines=12)
    box_odometry
    return (box_odometry,)


@app.cell(hide_code=True)
def check_odometry(box_odometry):
    result_odometry = L.check("odometry", box_odometry.value)
    result_odometry
    return (result_odometry,)


@app.cell(hide_code=True)
def hints_odometry():
    L.hints(
        "odometry",
        [
            "Stap 1 en 2 van het recept. Als het linkerwiel 0,1 m rolde en het rechterwiel 0,12 m, hoe ver ging het punt halverwege de twee wielen dan?",
            "`distance` is het gemiddelde van `left` en `right`. `turn` is het rechterwiel min het linkerwiel, gedeeld door de afstand tussen de twee wielen.",
            "`distance = (left + right) / 2` en `turn = (right - left) / ___`",
        ],
        why="`(left + right) / 2` is hoe ver het midden van de robot ging, en `(right - left) / WIDTH` hoe ver de robot draaide: voor 100 en 120 ticks 0,11 m en (0,12 − 0,1) / 0,2 = 0,1 radiaal. Het rechterwiel komt eerst, en een rechterwiel met een langere afstand geeft een positieve draai: naar links.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_track():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Tel de hele rit op

        `track(ticks)` krijgt een lijst met één paar `(left_ticks, right_ticks)` voor elke stap van een rit, en moet elke pose geven: eerst de start `(0.0, 0.0, 0.0)`, daarna één pose na elke stap. De `odometry_step` van de course staat er al. Vervang de twee keer `...`: de nieuwe `pose` na elke stap, gebouwd op de vorige pose, en wat `poses.append` aan `poses` toevoegt. De check roept `track([(1000, 1000), (-157, 157), (1000, 1000)])` aan: 1 m rechtdoor, een kwartslag op de plek en 1 m verder. De check probeert zes andere ritten, waaronder een lege. Het plaatje laat je `track` een rondje van 82 stappen rijden.
        """),
        L.task("Vul de twee keer `...` in, zodat `track` elke pose van de rit geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_track():
    box_track = L.code_box("track", lines=8)
    box_track
    return (box_track,)


@app.cell(hide_code=True)
def check_track(box_track):
    result_track = L.check("track", box_track.value)
    result_track
    return (result_track,)


@app.cell(hide_code=True)
def hints_track():
    L.hints(
        "track",
        [
            "Stap 4 van het recept. Vanaf welke pose begint elke stap: vanaf de start, of vanaf de pose uit de vorige stap?",
            "Roep `odometry_step` aan met de huidige `pose` en de ticks van deze stap, en bewaar de uitkomst in `pose`. Voeg daarna deze nieuwe pose toe aan `poses`.",
            "`pose = odometry_step(pose, left_ticks, right_ticks)` en `poses.append(___)`",
        ],
        why="`pose = odometry_step(pose, left_ticks, right_ticks)` bouwt elke pose op de vorige pose, en `poses.append(pose)` bewaart de pose. Dit is gegist bestek: 1 m rechtdoor naar (1; 0), een kwartslag van 0,314 / 0,2 = 1,57 radiaal, en 1 m langs de y-as naar (1; 1). Een fout in één stap blijft in alle poses daarna zitten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_errors():
    mo.md(r"""
    ### Oefening 3. Waar komt de fout vandaan?

    Negen oorzaken van fouten bij een robot met odometry als enige houvast. Geef elke oorzaak de manier waarop de schatting de mist in gaat. Vraag je bij elke oorzaak af: zit de fout in elke meter op dezelfde manier, komt de fout bij toeval, of draaien de wielen helemaal niet?
    """)
    return


@app.cell(hide_code=True)
def exercise_errors():
    sort_errors = L.sort("errors")
    sort_errors
    return (sort_errors,)


@app.cell(hide_code=True)
def check_errors(sort_errors):
    result_errors = L.check("errors", sort_errors)
    result_errors
    return (result_errors,)


@app.cell(hide_code=True)
def hints_errors():
    L.hints(
        "errors",
        [
            "Vraag je bij elke oorzaak af: zit de oorzaak in elke meter van elke rit, of af en toe? En draaien de wielen terwijl de robot beweegt?",
            "Een getal in het programma anders dan bij de echte robot geeft in elke meter dezelfde fout. Slippen en hobbels komen af en toe. Staan de wielen stil terwijl de robot beweegt, dan tellen de encoders niets.",
            "Versleten band, verkeerde breedte en nieuwe encoder geven bij elke rit dezelfde fout. Welke drie oorzaken verplaatsen de robot terwijl de wielen ___?",
        ],
        why="**Elke rit dezelfde fout:** versleten band, verkeerde breedte, nieuwe encoder. **Bij toeval:** natte tegel, drempel, grind. **Encoders tellen niets:** gedragen, geduwd, lopende band. Dezelfde fout kun je één keer meten, bijvoorbeeld door een vierkant te rijden en te kijken waar de robot uitkomt, en daarna verbeteren in het programma. Fouten bij toeval en bewegingen buiten het zicht van de wielen vragen om een sensor met zicht op de wereld.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fix():
    mo.md(r"""
    ### Oefening 4. Op koers blijven
    """)
    return


@app.cell(hide_code=True)
def choice_fix_cell():
    choice_fix = L.choice(
        "fix",
        question="Een magazijnrobot rijdt de hele dag door een magazijn op odometry, en na een uur zit de robot een meter ernaast. Wat helpt het meest?",
        options={
            "right": "Af en toe de pose controleren met markeringen in zicht",
            "finer": "Een encoder met tien keer zo veel ticks per omwenteling, zodat elke millimeter telt",
            "slow": "Langzamer rijden",
        },
        correct="right",
        why={
            "right": "De fouten van odometry stapelen zich op en krimpen nooit vanzelf. Een camera voor codes op de vloer of een laser voor de muren ziet de wereld en vertelt de robot waar de robot echt is. Vanaf daar gaat de odometry verder met een kleine fout. Zo rijden veel magazijnrobots over codes op de vloer.",
            "finer": "Meer ticks maken elke stap iets fijner, en toch blijven een versleten band en een slip hetzelfde: merkt een fijnere telling dat een wiel kleiner is dan het programma denkt?",
            "slow": "Langzaam rijden geeft iets minder slip, en toch draait een wiel van 1% kleiner de robot nog steeds in elke meter: krimpt de fout ooit?",
        },
    )
    choice_fix
    return (choice_fix,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Wielomwentelingen tellen om een afstand te meten is oud. Tegen het eind van de eerste eeuw voor Christus beschreef de Romeinse architect Vitruvius een hodometer: een wiel van een kar draaide een stel tandwielen, en na elke mijl viel een steentje in een bronzen vat; aan het eind van de reis telde je de steentjes. Op zee hielden zeelieden de plek van het schip bij met gegist bestek, met een kompas voor de koers en een schatting van de snelheid. In 1578 beschreef de Engelse schrijver William Bourne de log met de loglijn: een stuk hout aan een lange lijn, overboord gegooid, en de snelheid van de aflopende lijn gaf de snelheid van het schip. In de robotica maten Johann Borenstein en Liqiang Feng in 1995 de fouten van odometry bij mobiele robots met een test onder de naam UMBmark: rij een vierkant van 4 m, met de klok mee en tegen de klok in, en kijk waar de robot uitkomt. De twee splitsten de fouten in twee soorten: bij elke rit dezelfde, zoals ongelijke wielen, en bij toeval, zoals slip. Odometry ging ook naar Mars: vanaf januari 2004 controleerden de rovers Spirit en Opportunity de odometry van de wielen met visual odometry, het volgen van de grond met een camera, op plekken waar de wielen slipten op rotsen en steile hellingen.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) bracht je de pose van een robot verder met de snelheden van de twee wielen. In deze les deed je hetzelfde met de ticks van de encoders: je rekende de ticks van één stap om naar een nieuwe pose, telde een hele rit op met gegist bestek, en zag hoe een kleine fout in de koers uitgroeit tot een grote fout in de plek. Het domein *Robotica en embodied AI* bouwt hierop voort: de volgende les, *Gyro plus zwaartekracht: een complementary filter*, combineert twee sensoren met elk een eigen manier van de mist in gaan, voor een stabiele schatting.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_fix, result_errors, result_odometry, result_track):
    L.wrap_up(result_odometry, result_track, result_errors, choice_fix)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
