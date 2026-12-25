# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-drones. Route: course/route/lessen/robotica.yaml. Checks, the made-up drone and field, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-drones", "nl")
    C = L.checks   # the made-up drone, its battery and camera, the field, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_level():
    quick_level = L.choice(
        "quick-level",
        question="Op de snelweg doet een auto alles zelf: sturen, de snelheid houden en op de weg letten. Vraagt het systeem erom, dan neemt de mens op de stoel binnen 10 seconden over. Welk niveau is dat?",
        options={
            "right": "Niveau 3",
            "two": "Niveau 2, want een mens moet nog overnemen",
            "four": "Niveau 4",
        },
        correct="right",
        why={
            "right": "Het systeem rijdt en let op de weg, en de mens neemt over als het systeem erom vraagt: niveau 3. Op niveau 4 brengt het systeem de auto zelf veilig tot stilstand.",
            "two": "Wie let er op niveau 2 de hele tijd op de weg? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
            "four": "Wacht een systeem op niveau 4 op een mens om over te nemen? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
        },
    )
    quick_level
    return (quick_level,)


@app.cell(hide_code=True)
def quick_check_odd():
    quick_odd = L.choice(
        "quick-odd",
        question="Een systeem van niveau 3 mag op bepaalde snelwegen rijden, tot 40 mijl per uur en alleen overdag. Hoe heten deze grenzen?",
        options={
            "right": "Het operational design domain",
            "level": "Het SAE-niveau",
            "rules": "De verkeersregels voor elke auto op deze weg",
        },
        correct="right",
        why={
            "right": "Het ODD (operational design domain) bevat de wegen, snelheden, het weer en de tijden van de dag waarin een systeem mag werken. Buiten het ODD mag het systeem niet rijden.",
            "level": "Zegt het niveau waar een systeem werkt, of wie welke taak doet? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
            "rules": "Zeggen de regels voor elke auto bij welke snelheid dit ene systeem mag rijden? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
        },
    )
    quick_odd
    return (quick_odd,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Op 14 oktober 2016 begon Rwanda met het vervoer van bloed naar ziekenhuizen per drone, met het bedrijf Zipline; in januari 2026 had Zipline meer dan 2 miljoen leveringen gedaan, op vier continenten. In de Verenigde Staten passeerden de dronebezorgingen van Walmart met Wing en Zipline in november 2026 de 2 miljoen. Boeren besproeien gewassen en brengen velden in kaart met drones: eind 2025 waren er meer dan 600.000 landbouwdrones van de fabrikant DJI in gebruik, volgens DJI zelf. Georgia Power, een Amerikaans energiebedrijf, inspecteert de hoogspanningslijnen met drones in 40% minder tijd (2024), en volgens een telling van DJI uit nieuwsberichten hielpen drones tot juli 2023 meer dan 1.000 mensen redden. Elk van deze vluchten loopt op een accu, en een accu houdt het tientallen minuten vol. In deze les reken je uit hoe lang een drone met een pakket vliegt, hoe ver de banen van een vlucht om een veld in kaart te brengen uit elkaar liggen, en hoe lang de vlucht duurt.

    **Een voorbeeld uit het dagelijks leven.** Je maait een gazon in banen, op en neer. Elke baan overlapt de vorige een beetje: zonder overlap blijft er een strook gras staan. Met een bredere maaier heb je minder banen nodig, en met meer overlap meer. Een drone vliegt hetzelfde patroon om een veld in kaart te brengen, met een camera in plaats van messen, en de accu beslist hoeveel banen de drone krijgt.
    """)
    return


@app.cell(hide_code=True)
def predict_parcel():
    guess_parcel = L.guess(
        "guess-parcel",
        question="Een drone van 1,5 kg kan 32 minuten zweven op de accu. De drone pakt een pakket van 0,5 kg op, een derde van de eigen massa. Hoe lang kan de drone nu vliegen?",
        options={
            "right": "Ongeveer 21 minuten",
            "proportional": "Ongeveer 24 minuten, een kwart minder",
            "same": "Ongeveer 30 minuten",
        },
        reveal="**Ongeveer 21 minuten.** Om te zweven duwen de rotors lucht omlaag, en om een derde meer te dragen duwen de rotors de lucht ook harder omlaag: het vermogen groeit met de massa tot de macht 1,5. `(2.0 / 1.5) ** 1.5` is 1,54: de drone heeft 54% meer vermogen nodig, 231 W in plaats van 150 W, en vliegt 20,8 minuten. Bezorgdrones dragen dan ook kleine pakketten: de drone van Zipline voor bezorging aan huis draagt 2,7 tot 3,6 kg.",
    )
    guess_parcel
    return (guess_parcel,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een vliegende robot.** Een **drone** is een luchtvaartuig zonder piloot aan boord, dat op afstand wordt bestuurd of zelf vliegt: een vliegende robot. De meeste drones zijn **multirotors**: vier, zes of acht rotors op vaste armen, en sturen gaat alleen door te veranderen hoe snel elke rotor draait. De helft van de rotors draait met de klok mee en de helft tegen de klok in, en zo heffen de draaikrachten elkaar op. Om te zweven draaien alle vier even snel. Om vooruit te vliegen gaan de achterste rotors sneller draaien: de drone kantelt met de neus omlaag, en een deel van de stuwkracht duwt de drone vooruit. Om te draaien gaan de rotors met één draairichting sneller, en het lijf draait de andere kant op. Een computer aan boord stelt de vier snelheden honderden keren per seconde bij, op basis van wat de IMU meet. Drones met vleugels, fixed-wing drones, vliegen als een klein vliegtuig: veel verder op een accu, want de vleugel draagt de drone zolang de drone vooruit beweegt; stil in de lucht hangen kan zo'n drone niet.
        """),
        mo.Html(C.rotors_html(L.lang)),
        mo.md(r"""
        **Hoe lang de drone vliegt.** Om te zweven duwen de rotors lucht omlaag, en de lucht duwt de drone omhoog. Om meer te dragen duwen de rotors de lucht sneller omlaag, en dat kost meer dan evenredig: het vermogen om te zweven groeit met de massa tot de macht 1,5. De drone van deze les weegt 1,5 kg en heeft 150 W nodig om te zweven. De accu bevat 100 Wh, wattuur, en de drone houdt een vijfde als reserve om te landen: 80 Wh gedeeld door 150 W is 0,53 uur, 32 minuten. Een grotere accu bevat meer, en weegt ook meer, en voegt minder toe dan je zou denken.

        **Banen over een veld.** Om een veld in kaart te brengen vliegt een drone op en neer in banen, met de camera recht omlaag, en maakt de drone om de paar seconden een foto. Software voegt de foto's daarna samen tot één kaart, of tot een 3D-model van de grond, en kan dat alleen waar foto's overlappen. De breedte van één foto op de grond volgt uit twee driehoeken met dezelfde vorm: de sensor van de camera is 13,2 mm breed en zit 8,8 mm achter de lens, en van 80 m hoogte is een foto 80 × 13,2 / 8,8 = 120 m breed. Met 70% overlap tussen de banen schuift elke baan op met de andere 30%: 36 m.
        """),
        mo.Html(C.survey_html(L.lang)),
        mo.md(r"""
        Echte drones voor kaarten werken net zo. De camera van de DJI Phantom 4 RTK heeft een sensor van 13,2 bij 8,8 mm en een lens van 8,8 mm, de getallen van deze les, en van 100 m hoogte beslaat elk van de 5472 pixels in de breedte 2,74 cm grond. Software voor kaarten vraagt veel overlap: Pix4D minstens 60% tussen de banen, en minstens 80% boven vlak akkerland, waar het ene stuk gewas sterk op het volgende lijkt.

        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **drone** | een luchtvaartuig zonder piloot aan boord, dat op afstand wordt bestuurd of zelf vliegt | |
        | **multirotor** | een drone met meerdere rotors op vaste armen; de drone stuurt door te veranderen hoe snel elke rotor draait | |
        | zweven | op één plek in de lucht blijven hangen | `HOVER_W` |
        | Wh | een wattuur: de energie van één watt gedurende één uur, de eenheid van een accu | `battery_wh` |
        | reserve | het deel van de accu dat de drone bewaart om veilig te landen | `RESERVE` |
        | overlap | het deel van een foto dat de volgende baan opnieuw fotografeert | `overlap` |
        """),
        L.watch_out("De drone, de accu, de camera en het veld zijn verzonnen. Het vermogen om te zweven volgt het ideaal van de momentumtheorie: echte rotors hebben meer nodig, en ook de camera en de computer gebruiken stroom. Echte vluchtplanners rekenen ook met de bochten aan het eind van elke baan, met klimmen, wind en hoe koud de accu is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo plan je een vlucht om een veld in kaart te brengen:

    1. Zoek het vermogen om te zweven met alles aan boord: het vermogen van de kale drone keer de verhouding van de massa's tot de macht 1,5.
    2. Zoek de minuten: de accu min de reserve, gedeeld door het vermogen, keer 60.
    3. Zoek de breedte van één foto op de grond, de hoogte keer de sensor gedeeld door de brandpuntsafstand; de banen liggen het deel `1 - overlap` daarvan uit elkaar.
    4. Tel de banen over de breedte van het veld, en tel het pad op: elke baan over de lengte van het veld, en een stukje tussen elke twee banen.
    5. Deel het pad door de snelheid, en vergelijk de minuten met de accu: één accu, of meer?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 en 2 van het recept, voor de drone van de les en voor dezelfde drone met een twee keer zo grote accu. De grotere accu bevat 200 Wh en weegt 0,6 kg meer: de drone weegt 2,1 kg. `_power` is het vermogen om te zweven bij 2,1 kg, en de cel print de minuten met elke accu. Voer de cel uit.
    """)
    return


@app.cell
def example_battery():
    # de drone van de les: 100 Wh bij 150 W met 20% reserve
    print(round(100 * 0.8 / 150 * 60, 1))
    # met een twee keer zo grote accu weegt de drone meer
    _power = 150 * (2.1 / 1.5) ** 1.5
    print(round(_power))
    print(round(200 * 0.8 / _power * 60, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Twee keer de accu geeft 38,6 minuten, geen 64: door de extra 0,6 kg kost zweven 248 W in plaats van 150 W. Elk extra wattuur voegt gewicht toe, en elke extra kilo kost meer vermogen dan de vorige kilo; boven een bepaalde grootte voegt een grotere accu bijna niets meer toe. Echte drones laten dezelfde grens zien. De DJI Mavic 3 Enterprise vliegt tot 45 minuten op 77 Wh, als drone voor kaarten van hoogstens 1.050 g. De Matrice 350 RTK weegt 6,47 kg met de twee accu's van 263,2 Wh en vliegt tot 55 minuten, zonder lading: bijna zeven keer de energie, voor een vijfde meer tijd.

    Hieronder voeg je wind toe aan de vlucht over het veld van deze les: 1000 bij 600 m, 60 hectare, in 28 banen van 36 m uit elkaar, bij 10 m/s. De wind waait langs de banen. De drone blijft met 10 m/s door de lucht vliegen, en in deze les houdt de accu het 32 minuten vol, wat de wind ook doet. Tegen een wind van 3 m/s in beweegt de drone met 7 m/s over de grond; met de wind mee met 13 m/s.
    """)
    return


@app.cell(hide_code=True)
def explore_wind_cell():
    explore_wind = L.explore("wind", "wind (m/s)", lambda _v: C.wind_frame(_v, L.lang),
                             start=C.START_WIND, values=list(C.WINDS), role="",
                             task="Zet de wind hoger tot één accu op is voordat het veld klaar is. Bij welke wind gebeurt dat?")
    explore_wind
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 3 m/s duurt de vlucht 32,5 minuten, en één accu van 32 minuten is net te kort. De banen met de wind mee winnen minder terug dan de banen tegen de wind in kosten: bij 7 m/s duurt een baan 10/7 keer zo lang als zonder wind, en bij 13 m/s 10/13 keer zo lang, samen 10% meer dan twee banen zonder wind. Bij 8 m/s kruipt de drone met 2 m/s tegen de wind in, en duurt de vlucht 80 minuten en drie accu's. Banen dwars op de wind kosten minder: de drone wijst een beetje de wind in en beweegt beide kanten op met 9,5 m/s over de grond. Een wind van 3 m/s is volgens het KNMI pas Beaufort 2: wind merkbaar in het gezicht. DJI noemt 12 m/s als de hoogste windsnelheid voor de Mavic 3 Enterprise.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flight_minutes():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe lang de drone vliegt

        `flight_minutes(battery_wh, mass)` krijgt de energie van een accu in wattuur en de massa van alles wat de rotors optillen, in kilogram, en moet de minuten vliegen geven. `power` moet het aantal watt zijn om te zweven: `HOVER_W` voor een drone van `DRONE_KG`, groeiend met de massa tot de macht 1,5. De `return`-regel moet de minuten geven op het deel van de accu dat de drone mag gebruiken, alles behalve `RESERVE`. Vervang de twee keer `...`. De check roept `flight_minutes(100, 2.0)` aan, de drone van de les met het pakket van 0,5 kg, en probeert er nog vijf. Het plaatje toont jouw vliegtijden voor de drone zonder lading en met drie pakketten.
        """),
        L.task("Vul de twee keer `...` in, zodat `flight_minutes` geeft hoeveel minuten een drone kan zweven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flight_minutes():
    box_flight_minutes = L.code_box("flight_minutes", lines=4)
    box_flight_minutes
    return (box_flight_minutes,)


@app.cell(hide_code=True)
def check_flight_minutes(box_flight_minutes):
    result_flight_minutes = L.check("flight_minutes", box_flight_minutes.value)
    result_flight_minutes
    return (result_flight_minutes,)


@app.cell(hide_code=True)
def hints_flight_minutes():
    L.hints(
        "flight_minutes",
        [
            "Stap 1 en 2 van het recept. `mass / DRONE_KG` zegt hoeveel keer zo zwaar als de kale drone het geheel is. Hoe verhef je een getal tot de macht 1,5 in Python?",
            "`HOVER_W * (mass / DRONE_KG) ** 1.5` geeft de watt. De bruikbare energie is `battery_wh * (1 - RESERVE)`, en wattuur gedeeld door watt geeft uren: keer 60 geeft minuten.",
            "`power = HOVER_W * (mass / DRONE_KG) ** 1.5`, en `return battery_wh * (1 - RESERVE) / power * ___`",
        ],
        why="Met het pakket is `power` gelijk aan `150 * (2.0 / 1.5) ** 1.5` = 230,9 W, en de 80 bruikbare Wh houden het 80 / 230,9 uur vol: 20,78 minuten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_lane_spacing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe ver de banen uit elkaar liggen

        `lane_spacing(altitude, overlap)` krijgt de hoogte van de drone in meter en de overlap tussen de banen als deel van 1, en moet de afstand tussen twee banen in meter geven. `footprint` moet de breedte van één foto op de grond zijn: de hoogte keer `SENSOR_MM / FOCAL_MM`, de breedte van de sensor gedeeld door de brandpuntsafstand van de camera. De `return`-regel moet het deel van `footprint` geven dat nieuw is in de volgende baan. Vervang de twee keer `...`. De check roept `lane_spacing(80, 0.7)` aan, de vlucht van de les op 80 m met 70% overlap, en probeert er nog vijf. Het plaatje tekent jouw banen over de eerste 300 m van het veld.
        """),
        L.task("Vul de twee keer `...` in, zodat `lane_spacing` het aantal meter tussen twee banen geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_lane_spacing():
    box_lane_spacing = L.code_box("lane_spacing", lines=4)
    box_lane_spacing
    return (box_lane_spacing,)


@app.cell(hide_code=True)
def check_lane_spacing(box_lane_spacing):
    result_lane_spacing = L.check("lane_spacing", box_lane_spacing.value)
    result_lane_spacing
    return (result_lane_spacing,)


@app.cell(hide_code=True)
def hints_lane_spacing():
    L.hints(
        "lane_spacing",
        [
            "Stap 3 van het recept. Het licht van de grond valt door de lens op de sensor: twee driehoeken met dezelfde vorm. De sensor van 13,2 mm zit 8,8 mm achter de lens. Hoe breed is de strook grond 80 m lager?",
            "`altitude * SENSOR_MM / FOCAL_MM` geeft de breedte van een foto, 120 m van 80 m hoogte. Met een `overlap` van 0,7 deelt de volgende baan 70% met deze baan, en schuift de baan op met de rest: `1 - overlap`.",
            "`footprint = altitude * SENSOR_MM / FOCAL_MM`, en `return footprint * ___`",
        ],
        why="Van 80 m hoogte beslaat een foto 80 × 13,2 / 8,8 = 120 m, en met 70% overlap voegt elke baan 30% daarvan toe: 36 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_survey_minutes():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe lang de vlucht duurt

        `survey_minutes(field_w, field_l, spacing, speed)` krijgt de breedte en de lengte van een veld in meter, de afstand tussen twee banen en de snelheid van de drone in m/s, en moet de minuten van de vlucht over het veld geven. De eerste regel telt de banen, `lanes`, met `math.ceil`, die naar boven afrondt: 1000 / 36 is 27,8, en zo worden het 28 banen. `path` moet het aantal meter van de hele vlucht zijn: elke baan over `field_l`, en een stukje van `spacing` tussen elke twee banen. De `return`-regel moet van de meters bij `speed` minuten maken. Vervang de twee keer `...`. De check roept `survey_minutes(1000, 600, 36.0, 10)` aan, het veld van de les bij 10 m/s, en probeert er nog vijf. Het plaatje zet jouw minuten naast accu's van 32 minuten.
        """),
        L.task("Vul de twee keer `...` in, zodat `survey_minutes` de minuten over het veld geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_survey_minutes():
    box_survey_minutes = L.code_box("survey_minutes", lines=5)
    box_survey_minutes
    return (box_survey_minutes,)


@app.cell(hide_code=True)
def check_survey_minutes(box_survey_minutes):
    result_survey_minutes = L.check("survey_minutes", box_survey_minutes.value)
    result_survey_minutes
    return (result_survey_minutes,)


@app.cell(hide_code=True)
def hints_survey_minutes():
    L.hints(
        "survey_minutes",
        [
            "Stap 4 van het recept. Teken drie banen op en neer over een veld. Hoe vaak vlieg je de lengte, en hoeveel stukjes liggen er tussen de banen?",
            "Met `lanes` banen vliegt de drone `lanes * field_l` over de lengte van het veld en `(lanes - 1) * spacing` dwars erover. Meters gedeeld door meters per seconde geeft seconden, en een minuut heeft er 60.",
            "`path = lanes * field_l + (lanes - 1) * spacing`, en `return path / speed / ___`",
        ],
        why="28 banen van 600 m en 27 stukjes van 36 m maken 17.772 m, en bij 10 m/s is dat 1.777 seconden: 29,62 minuten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_multirotor():
    mo.md(r"""
    ### Oefening 4. Rotors of vleugels
    """)
    return


@app.cell(hide_code=True)
def choice_multirotor_cell():
    choice_multirotor = L.choice(
        "multirotor",
        question="Welke taak past beter bij een multirotor dan bij een drone met vleugels, als een klein vliegtuig?",
        options={
            "right": "Een windturbineblad van dichtbij filmen",
            "field": "500 hectare akkerland in kaart brengen in één vlucht",
            "long": "Een pakket 80 km naar een ziekenhuis brengen, zo snel als het kan",
        },
        correct="right",
        why={
            "right": "Een multirotor kan stil in de lucht hangen en een meter opzij schuiven, en zo naast het blad blijven. Een drone met vleugels moet vooruit blijven bewegen om in de lucht te blijven.",
            "field": "Vraagt een groot oppervlak om stilhangen in de lucht, of om ver vliegen op één accu?",
            "long": "Vraagt een lange vlucht om stilhangen in de lucht, of om een vleugel om de drone te dragen tijdens het vliegen?",
        },
    )
    choice_multirotor
    return (choice_multirotor,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Op 24 augustus 1907 kwam de Gyroplane No. 1 van Bréguet en Richet ongeveer 0,6 m los van de grond met een mens aan boord, op vier rotors van 8 m doorsnee, in evenwicht gehouden door vier mensen op de grond; volgens sommige bronnen was het op 29 september. Op 4 mei 1924 vloog Étienne Oehmichen een toestel met vier hoofdrotors rond een gesloten parcours van 1 km in Frankrijk. Het vermogen om te zweven groeit met de stuwkracht tot de macht 1,5 volgens de momentumtheorie: William Rankine begon deze theorie in 1865 voor de schroeven van schepen, en R. E. Froude werkte de theorie in 1889 verder uit. Kleine multirotors werden speelgoed en gereedschap: in januari 2010 toonde Parrot de AR.Drone, bestuurd met een iPhone via wifi, en op 7 januari 2013 bracht DJI de Phantom uit, met GPS om op de plek te blijven. Op 19 april 2021 vloog Ingenuity op Mars, een helikopter van 1,8 kg met twee rotors op één as, met tegengestelde draairichting: volgens NASA de eerste aangedreven, bestuurde vlucht op een andere planeet. Ingenuity vloog 72 keer, de laatste keer op 18 januari 2024.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl) gaf elk zelfrijdend systeem een operational design domain; ook een drone heeft grenzen. Sinds 1 januari 2024 gelden de EU-regels voor de open categorie volledig: een drone vliegt daar lager dan 120 m en binnen het zicht van de piloot. In Nederland registreert de eigenaar zich bij de RDW zodra de drone een camera heeft of 250 g of meer weegt. [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) bracht de IMU, en een multirotor leest de IMU honderden keren per seconde om recht te blijven hangen.

    Dit is de laatste les van de basis van Robotica en embodied AI. Je zag waar robots uit bestaan, maakte van encoder ticks een pose en liet je eigen gesimuleerde robot met feedback naar een doel rijden, plande paden om obstakels, programmeerde reflexen, een state machine en een pick-and-place-cyclus, schreef een kleine physics simulator, zette wat een robot doet om in tokens, en rekende uit hoe veilig robots, robotaxi's en drones de wereld met mensen delen. Na de basis komen in dit domein: een arm naar een punt bewegen met inverse kinematica, een pose volgen met het Kalman filter, een kaart bouwen tijdens het rijden, en oefenen met de simulator MuJoCo en met ROS 2.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_multirotor, result_flight_minutes, result_lane_spacing, result_survey_minutes):
    L.wrap_up(result_flight_minutes, result_lane_spacing, result_survey_minutes, choice_multirotor)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
