# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-car-sensors-maps. Route: course/route/lessen/robotica.yaml. Checks, the made-up street with its poles and the scan, the stops of the plane and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-car-sensors-maps", "nl")
    C = L.checks   # the made-up street, its poles, the scan of the lidar, the stops of the plane


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Auto's zonder bestuurder: robotaxi's vandaag](/course/open/rob-robotaxis?lang=nl) en [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_roads():
    quick_roads = L.choice(
        "quick-roads",
        question="Een vloot robotaxi's heeft 2,5 ongelukken per miljoen mijl, en mensen hebben 2,1 op alle wegen samen. Wat moet je weten voordat je de robotaxi's minder veilig noemt?",
        options={
            "right": "Op welke wegen beide reden",
            "speed": "Hoe hard de robotaxi's kunnen rijden",
            "maker": "Welk bedrijf de robotaxi's bouwde, en waar",
        },
        correct="right",
        why={
            "right": "Stadsstraten hebben meer ongelukken per mijl dan snelwegen, en robotaxi's rijden vooral in steden. Een zuivere vergelijking zet mensen op de wegen van de robotaxi's zelf.",
            "speed": "Zegt de topsnelheid van een auto op welke wegen de mijlen gereden zijn? Zie [Auto's zonder bestuurder: robotaxi's vandaag](/course/open/rob-robotaxis?lang=nl).",
            "maker": "Verandert de maker hoeveel ongelukken mensen op dezelfde wegen zouden hebben? Zie [Auto's zonder bestuurder: robotaxi's vandaag](/course/open/rob-robotaxis?lang=nl).",
        },
    )
    quick_roads
    return (quick_roads,)


@app.cell(hide_code=True)
def quick_check_fusion():
    quick_fusion = L.choice(
        "quick-fusion",
        question="Een positie van GPS heeft een variantie van 4 m², en een positie van de wielencoders een variantie van 1 m². Welke telt met inverse-variance weighting het zwaarst mee in de gecombineerde positie?",
        options={
            "right": "De wielencoders",
            "gps": "GPS, want de variantie is groter",
            "same": "Allebei even zwaar: je neemt het gewone gemiddelde",
        },
        correct="right",
        why={
            "right": "Elke meting krijgt het gewicht 1 / de variantie: 1 voor de wielencoders en 0,25 voor GPS, en op dit moment tellen de encoders vier keer zo zwaar.",
            "gps": "Betekent een grote variantie een meting om op te vertrouwen, of een meting met veel spreiding? Zie [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl).",
            "same": "Moet een sensor met vier keer zoveel spreiding even hard trekken als de andere sensor? Zie [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl).",
        },
    )
    quick_fusion
    return (quick_fusion,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    GPS in een telefoon zit onder open hemel meestal binnen zo'n 4,9 m van de echte plek, en bij gebouwen, bruggen en bomen verder ernaast (GPS.gov). Een rijstrook op een Amerikaanse snelweg is 12 voet breed, ongeveer 3,7 m. Met GPS alleen weet een auto niet op welke rijstrook de auto rijdt, en een zelfrijdende auto moet de eigen plek weten tot op centimeters: om op de rijstrook te blijven, om bij de streep te stoppen en om te weten welk verkeerslicht voor de auto geldt. Robotaxi's, zoals de auto's van Waymo, hebben camera's, radars en lidars aan boord, en rijden met een gedetailleerde kaart van de stad, eerst door het bedrijf zelf in kaart gebracht. De auto's vinden de eigen plek door wat de lidar ziet te vergelijken met deze kaart. In deze les draai en verschuif je een lidarscan tot de scan op een kaart past, en vind je de plek van een auto veel nauwer dan GPS kan.

    **Een voorbeeld uit het dagelijks leven.** Je komt in een stad de trap van een metrostation op. Je kent de stad van een kaart, maar je weet niet welke kant je op kijkt. Je kijkt om je heen: aan de ene kant een kerktoren, aan de andere kant een brug. Je draait de kaart in je hoofd tot de kerk en de brug op papier kloppen met wat je ziet, en je weet waar je staat en welke kant je op kijkt. Een zelfrijdende auto doet hetzelfde met palen, stoepranden en muren.
    """)
    return


@app.cell(hide_code=True)
def predict_close():
    guess_close = L.guess(
        "guess-close",
        question="Een auto vergelijkt wat de lidar ziet met een HD map, een kaart tot op een paar centimeter. Hoe nauw kan de auto de eigen plek vinden?",
        options={
            "right": "Tot op ongeveer 10 cm",
            "meter": "Tot op ongeveer een meter, zoals een goede GPS-ontvanger",
            "five": "Tot op ongeveer 5 m, zoals de GPS in een telefoon",
        },
        reveal="**Tot op ongeveer 10 cm.** In 2007 vergeleken Jesse Levinson, Michael Montemerlo en Sebastian Thrun van Stanford de metingen van de lasers op een auto met een kaart van het wegdek, en vonden de plek van de auto tot op ongeveer 10 cm: meer dan tien keer zo nauw als GPS met de wielen en een IMU. In 2016 schreef Waymo dat de auto's van Waymo de eigen plek op de weg weten tot op 10 cm. In de verzonnen straat van deze les past de scan op de goede plek gemiddeld tot op 0,03 m.",
    )
    guess_close
    return (guess_close,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie soorten ogen.** Een zelfrijdende auto kijkt met drie soorten sensoren naar buiten. Camera's zien kleur: lijnen op de weg, borden, en of een licht op rood staat. Radars zenden radiogolven uit en meten de afstand en de snelheid van wat de golven terugkaatst, ook in mist en regen. Lidars meten met laserlicht de afstand tot punten rondom, tot op centimeters: een point cloud, vele keren per seconde. Sinds augustus 2026 kan iedereen een rit maken in auto's met de zesde generatie van de Waymo Driver, met 13 camera's, 4 lidars en 6 radars; de robotaxi's van Tesla in Austin rijden alleen met camera's. Sensor fusion combineert de drie, want elke sensor ziet wat de andere missen.
        """),
        mo.Html(C.sensors_html(L.lang)),
        mo.md(r"""
        **Een kaart met elke stoeprand.** Een **HD map** (high-definition map) is een kaart voor zelfrijdende auto's tot op een paar centimeter: waar elke rijstrook loopt, waar de stoepranden, zebrapaden, borden en verkeerslichten staan, en de palen en muren in het zicht van een lidar. Waymo rijdt in een nieuwe stad eerst elke straat af en bouwt een eigen kaart, met de hoogte van elke stoeprand en de precieze plek van elk verkeerslicht en elk stopbord; vergelijken met deze kaart geeft de plek van de auto op de weg tot op 10 cm, schreef Waymo in 2016. Mobileye bouwt kaarten uit de camera's van gewone auto's met chips van Mobileye: 34,5 miljard mijl aan gegevens over de weg, van meer dan 8 miljoen auto's in 2025. Niet elk bedrijf gebruikt HD maps: Wayve en XPeng zeggen dat de eigen auto's zonder HD maps rijden. Wayve begon op 2 september 2026 met ritten via Uber in Londen, met een bestuurder aan boord, en XPeng bouwt robotaxi's in China. Met de kaart weet de auto wat er buiten het zicht ligt, zoals een bocht in de rijstrook achter een vrachtwagen, en voor welke rijstrook elk verkeerslicht geldt.

        **Map matching.** De lidar ziet punten rond de auto, in het eigen assenstelsel van de auto: x naar voren en y naar links. Stel dat je de pose van de auto kent: de x, y en koers op de kaart. Draai je de punten met de koers en verschuif je de punten met x en y, dan komen de punten op de palen en muren van de kaart terecht. **Map matching** draait dat om: probeer poses, en houd de pose waarbij de scan het best op de kaart past. Als maat neem je voor elk punt de afstand tot het dichtstbijzijnde punt van de kaart, en het gemiddelde van al deze afstanden: de pasfout. Bij de goede pose ligt de pasfout dicht bij 0.
        """),
        mo.Html(C.match_html(L.lang)),
        mo.md(r"""
        GPS geeft de eerste gok, en de kaart maakt van meters centimeters. Elke scan begint bij de pose van de vorige scan, en de auto hoeft alleen dichtbij te zoeken, tien keer per seconde of vaker; sensor fusion combineert de uitkomst daarna met de wielen en de IMU. De palen en muren staan er nog gewoon in een tunnel zonder GPS of in een straat met verse sneeuw over de strepen.

        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **HD map** | een kaart voor zelfrijdende auto's tot op een paar centimeter, met rijstroken, stoepranden, borden, verkeerslichten en de palen voor de lidar | `MAP` |
        | **map matching** | de plek van een auto vinden door wat de sensoren zien te draaien en te verschuiven tot het zo goed mogelijk op een kaart past | `best_pose` |
        | pose | waar een auto is en welke kant de auto op wijst: x, y en de koers in radialen | `(x, y, heading)` |
        | pasfout | voor elk punt van een scan de afstand tot het dichtstbijzijnde punt van de kaart; het gemiddelde van al deze afstanden | `fit_error` |
        """),
        L.watch_out("De straat, de palen en de scan van deze les zijn verzonnen en plat, met zeven palen. Een echte lidar geeft per rondje honderdduizend punten of meer, in 3D, en een echte auto vergelijkt deze punten met muren, stoepranden en de weg zelf. In navigatie-apps betekent map matching ook: een GPS-spoor op de dichtstbijzijnde weg van een kaart leggen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je met een lidar en een HD map waar een auto is:

    1. Begin met een eerste gok: x en y van GPS, de koers van het kompas of van de pose van zojuist.
    2. Draai de punten van de lidar met de gegokte koers, en verschuif de punten dan met de gegokte x en y: nu liggen de punten op de kaart.
    3. Zoek voor elk punt de afstand tot het dichtstbijzijnde punt van de kaart; het gemiddelde van al deze afstanden is de pasfout.
    4. Probeer veel gokken rond de eerste gok, en houd de gok met de kleinste pasfout.
    5. Doe het opnieuw bij elke nieuwe scan, vanaf de laatste pose, en combineer de uitkomst met de andere sensoren.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 3 van het recept, voor een auto met koers 0, recht door de straat, zodat de punten alleen verschoven hoeven te worden. De lidar van de auto ziet twee palen van de kaart. `_poles` bevat waar de palen op de kaart staan, `_scan` waar de lidar de palen ziet vanuit de auto, en `_guess` waar GPS de auto neerzet. `_seen` verschuift de scan met de gok, en de cel print hoe ver elk punt van de eigen paal terechtkomt, in x en y en als afstand. Voer de cel uit.
    """)
    return


@app.cell
def example_shift():
    import numpy as np

    # twee palen op de HD map in meters
    _poles = np.array([[10.0, 5.0], [14.0, -5.0]])
    # dezelfde twee palen in de scan vanuit de auto
    _scan = np.array([[-8.0, 6.5], [-4.0, -3.5]])
    # GPS: de auto staat op x 18.5 en y -0.5 met koers 0
    _guess = np.array([18.5, -0.5])
    # de scan op de kaart als GPS klopt
    _seen = _scan + _guess
    print(_seen - _poles)
    print(np.round(np.linalg.norm(_seen - _poles, axis=1), 2))
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Beide punten komen 0,5 m te ver naar voren en 1 m te ver naar links van de eigen paal terecht: voor allebei hetzelfde, en de gok zit er precies zoveel naast. De auto staat op x 18,0 en y −1,5, op de rechterrijstrook, terwijl GPS de auto op de streep tussen de twee rijstroken zette, 1,12 m verderop. Hier reed de auto recht, en wist je welke paal bij welk punt hoort. In de scan van de oefeningen staat de auto een beetje gedraaid, en niets zegt bij welke paal een punt hoort: oefening 1 voegt de draai toe, oefening 2 neemt de dichtstbijzijnde paal, en oefening 3 probeert veel gokken.

    Hieronder sleep je een gegokte plek over de straat. De koers klopt al, 0,1 radiaal, en de zeven open cirkels zijn de scan van de oefeningen.
    """)
    return


@app.cell(hide_code=True)
def explore_place_cell():
    explore_place = L.plane("place", "x (m)", "y (m)", lambda _x, _y: C.place_frame(_x, _y, L.lang),
                            list(C.XS), list(C.YS), start=C.START_PLACE, role="",
                            task="Sleep de gok tot elke open cirkel op een paal ligt. Waar staat de auto?")
    explore_place
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Op x 18,0 en y −1,5 liggen de punten gemiddeld 0,03 m van de palen: de laatste paar centimeter zijn ruis van de lidar. Bij een halve meter ernaast in elke richting is de fout al ongeveer 0,5 m: de pasvorm is scherp, veel scherper dan de 3,5 m van de gok van GPS. De koers telt even zwaar: een draai van 0,1 radiaal verschuift een paal op 20 m afstand met 2 m, en de verre palen leggen de koers vast. Oefening 3 probeert dan ook draaien.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_to_map():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De scan op de kaart

        `to_map(scan, pose)` krijgt de punten van een scan als rijen (x, y), gezien vanuit de auto, en een pose `(x, y, heading)`, en moet de punten op de kaart geven. De eerste regel haalt `x`, `y` en `heading` uit `pose`, en `R` is de rotatiematrix van de koers, gemaakt met `np.cos` en `np.sin`. `turned` moet elke rij draaien, en de `return`-regel moet de gedraaide punten naar de plek van de auto schuiven. Vervang de twee keer `...`, met `np` waar je dat nodig hebt. De check roept `to_map(SCAN, (20.5, 1.0, 0.2))` aan, de scan bij de eerste gok `GUESS`, en probeert er nog vijf. Het plaatje toont waar jouw functie de scan neerzet.
        """),
        L.task("Vul de twee keer `...` in, zodat `to_map` de scan draait met de koers en naar de auto verschuift."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_map():
    box_to_map = L.code_box("to_map", lines=7)
    box_to_map
    return (box_to_map,)


@app.cell(hide_code=True)
def check_to_map(box_to_map):
    result_to_map = L.check("to_map", box_to_map.value)
    result_to_map
    return (result_to_map,)


@app.cell(hide_code=True)
def hints_to_map():
    L.hints(
        "to_map",
        [
            "Stap 2 van het recept: eerst draaien, dan verschuiven. Met de punten als rijen: hoe draaide de les over coördinaten alle punten tegelijk?",
            "`scan @ R.T` draait elke rij met de koers, en `np.array([x, y])` erbij optellen verschuift elke rij met dezelfde x en y, met broadcasting.",
            "`turned = scan @ R.T`, en `return turned + ___`",
        ],
        why="`scan @ R.T` draait elk punt met de koers, zoals `R @ p` één punt `p` draait, en `+ np.array([x, y])` schuift daarna elke rij naar de plek van de auto op de kaart.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fit_error():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe ver van de kaart

        `fit_error(points, landmarks)` krijgt punten op de kaart en de punten van de kaart zelf, allebei als rijen (x, y), en moet de pasfout geven: voor elk punt de afstand tot het dichtstbijzijnde punt van de kaart, en het gemiddelde van al deze afstanden. De `for`-regel neemt steeds één punt `p`; `gaps` moet de afstand van `p` tot elk punt van de kaart bevatten, met `np.linalg.norm` en `axis=1`, en `nearest` verzamelt telkens de kleinste afstand, met `.min()`. Vervang de twee keer `...`. De check roept `fit_error(AT_GUESS, MAP)` aan: `AT_GUESS` is de scan op de kaart bij de eerste gok, de uitkomst van oefening 1, en `MAP` de tien palen van de straat. De check probeert er nog vijf. Het plaatje tekent om elk punt een cirkel zo wijd als de afstand volgens jouw functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `fit_error` de gemiddelde afstand tot het dichtstbijzijnde punt van de kaart geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fit_error():
    box_fit_error = L.code_box("fit_error", lines=7)
    box_fit_error
    return (box_fit_error,)


@app.cell(hide_code=True)
def check_fit_error(box_fit_error):
    result_fit_error = L.check("fit_error", box_fit_error.value)
    result_fit_error
    return (result_fit_error,)


@app.cell(hide_code=True)
def hints_fit_error():
    L.hints(
        "fit_error",
        [
            "Stap 3 van het recept. `landmarks - p` trekt het punt in één keer af van elk punt van de kaart. Hoe krijg je de lengte van elke rij?",
            "`np.linalg.norm(landmarks - p, axis=1)` geeft één afstand per punt van de kaart. Het dichtstbijzijnde punt is het punt met de kleinste afstand, en `.min()` geeft het kleinste getal van een array.",
            "`gaps = np.linalg.norm(landmarks - p, axis=1)`, en `nearest.append(___)`",
        ],
        why="Voor elk punt geeft `np.linalg.norm(landmarks - p, axis=1)` de afstand tot alle tien palen, en `gaps.min()` de afstand tot de dichtstbijzijnde paal; bij de eerste gok is het gemiddelde van de zeven `3.62`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_best_pose():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De beste gok

        `best_pose(scan, landmarks, guesses)` krijgt een scan, de punten van de kaart en een lijst met poses om te proberen, en moet de pose geven waarbij de scan het best past. De `for`-regel neemt steeds één `pose`, en `errors` moet de pasfout krijgen van de scan, op de kaart gezet bij deze pose; `to_map` en `fit_error` zijn de eigen versies van de course uit oefening 1 en 2. De `return`-regel moet de gok nemen op de plek van de kleinste fout, en `np.argmin` geeft deze plek. Vervang de twee keer `...`. De check roept `best_pose(SCAN, MAP, GUESSES)` aan: `GUESSES` bevat 845 poses, om de halve meter tot 3 m rond de eerste gok, naar elke kant, met vijf koersen. De check probeert er nog vier. Het plaatje toont de scan bij de pose van jouw functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `best_pose` de gok met de kleinste pasfout geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_best_pose():
    box_best_pose = L.code_box("best_pose", lines=6)
    box_best_pose
    return (box_best_pose,)


@app.cell(hide_code=True)
def check_best_pose(box_best_pose):
    result_best_pose = L.check("best_pose", box_best_pose.value)
    result_best_pose
    return (result_best_pose,)


@app.cell(hide_code=True)
def hints_best_pose():
    L.hints(
        "best_pose",
        [
            "Stap 4 van het recept. Hoe krijg je de pasfout bij één pose? Zet de scan eerst op de kaart bij deze pose, en meet dan.",
            "`to_map(scan, pose)` zet de scan op de kaart, en `fit_error(..., landmarks)` meet hoe ver de scan van de punten van de kaart ligt. `np.argmin(errors)` geeft de plek van de kleinste fout in de lijst.",
            "`errors.append(fit_error(to_map(scan, pose), landmarks))`, en `return guesses[___]`",
        ],
        why="Van de 845 gokken heeft `(18.0, -1.5, 0.1)` de kleinste pasfout, 0,03 m; de beste andere gokken liggen een halve meter verderop, met ongeveer 0,5 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_light():
    mo.md(r"""
    ### Oefening 4. Welke sensor
    """)
    return


@app.cell(hide_code=True)
def choice_light_cell():
    choice_light = L.choice(
        "light",
        question="Het verkeerslicht verderop springt op rood. Welke sensor van een zelfrijdende auto ziet dat het licht rood is?",
        options={
            "right": "De camera",
            "lidar": "De lidar, want de lidar meet tot op centimeters waar het licht hangt",
            "radar": "De radar, want de radar werkt ook in mist",
        },
        correct="right",
        why={
            "right": "Alleen de camera ziet kleur. De HD map vertelt de auto waar elk verkeerslicht hangt en voor welke rijstrook het licht geldt, en zo weet de camera waar de auto moet kijken.",
            "lidar": "Ziet een lidar welke kleur iets heeft?",
            "radar": "Kan een radar rood van groen onderscheiden?",
        },
    )
    choice_light
    return (choice_light,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In april 1991 publiceerden Yang Chen en Gérard Medioni, en in februari 1992 Paul Besl en Neil McKay, manieren om de ene verzameling gemeten punten op een andere te passen: neem voor elk punt het dichtstbijzijnde punt van de andere verzameling, zoals oefening 2 doet, draai en verschuif om de punten dichter bij elkaar te brengen, en herhaal tot de pasvorm niet meer beter wordt. Besl en McKay gaven de methode de naam iterative closest point. In 1999 beschreven Frank Dellaert, Dieter Fox, Wolfram Burgard en Sebastian Thrun Monte Carlo-lokalisatie: veel gokken van de pose van een robot tegelijk volgen, en de gokken houden waarbij past wat de sensoren zien. In 2005 won Stanley van Stanford de DARPA Grand Challenge door de woestijn, met vijf lidars op het dak, en in de Urban Challenge van 2007 hadden vijf van de zes auto's aan de finish een draaiende Velodyne-lidar met 64 lasers. In datzelfde jaar richtten Levinson, Montemerlo en Thrun drie lasers op de weg. De metingen vergeleken de onderzoekers met een kaart van hoe fel het wegdek infrarood licht terugkaatst, en zo vonden de onderzoekers de plek van de auto tot op ongeveer 10 cm.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Twee sensoren met ruis weten meer dan één: sensor fusion](/course/open/rob-sensor-fusion?lang=nl) combineerde sensoren met elk een eigen soort fout; hier geven een lidar en een HD map samen de plek van een auto tot op centimeters, waar GPS alleen meters ernaast zit. [Auto's zonder bestuurder: robotaxi's vandaag](/course/open/rob-robotaxis?lang=nl) telde de ongelukken van robotaxi's; de eigen plek op de kaart vinden doen deze auto's tien keer per seconde. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Drones: vliegende robots aan het werk*, reken je uit hoe lang een drone op de accu vliegt en plan je de banen van een vlucht om een veld te fotograferen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_light, result_best_pose, result_fit_error, result_to_map):
    L.wrap_up(result_to_map, result_fit_error, result_best_pose, choice_light)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
