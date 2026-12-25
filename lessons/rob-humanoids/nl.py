# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-humanoids. Route: course/route/lessen/robotica.yaml. Checks, the battery, the shift, the needs, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-humanoids", "nl")
    C = L.checks   # the battery, HOUR, the shift, NEEDS and SHOWN, the counts of 2025, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Robots in ziekenhuizen, op het land en in huis](/course/open/rob-robots-everywhere?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_share():
    quick_share = L.choice(
        "quick-share",
        question="Een stofzuigrobot rijdt 25 stappen in een kamer van 20 cellen en komt op 15 verschillende cellen. Welk deel van de vloer heeft de robot gedaan?",
        options={
            "right": "0,75",
            "steps": "1,25: 25 stappen voor 20 cellen",
            "ratio": "0,6: 15 cellen in 25 stappen",
        },
        correct="right",
        why={
            "right": "15 verschillende cellen van de 20: 15 / 20 = 0,75. In deze les deel je op dezelfde manier: de wattuur van een accu door de watt van een robot, en dan weet je hoeveel uur de accu meegaat.",
            "steps": "Telt een cel waar de robot twee keer overheen rijdt ook twee keer? Zie [Robots in ziekenhuizen, op het land en in huis](/course/open/rob-robots-everywhere?lang=nl).",
            "ratio": "Is het gedane deel een deel van de stappen, of van de cellen van de kamer? Zie [Robots in ziekenhuizen, op het land en in huis](/course/open/rob-robots-everywhere?lang=nl).",
        },
    )
    quick_share
    return (quick_share,)


@app.cell(hide_code=True)
def quick_check_scale():
    quick_scale = L.choice(
        "quick-scale",
        question="Een operatierobot werkt op een schaal van 3:1, en de hand van de chirurg beweegt 6 cm. Hoe ver beweegt het instrument?",
        options={
            "right": "2 cm",
            "bigger": "18 cm: 3 keer de hand",
            "same": "6 cm, want de robot kopieert de hand precies",
        },
        correct="right",
        why={
            "right": "Bij 3:1 beweegt 3 cm hand het instrument 1 cm, en 6 cm hand het instrument 2 cm. Een operatierobot doet wat de handen van een chirurg doen; in deze les gaat het om robots voor zelfstandig werk.",
            "bigger": "Maakt de robot de bewegingen van de hand groter of kleiner? Zie [Robots in ziekenhuizen, op het land en in huis](/course/open/rob-robots-everywhere?lang=nl).",
            "same": "Wat verandert een schaal van 3:1 aan de beweging? Zie [Robots in ziekenhuizen, op het land en in huis](/course/open/rob-robots-everywhere?lang=nl).",
        },
    )
    quick_scale
    return (quick_scale,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Robots met de vorm van een mens zijn de robots uit het nieuws. Makers beloven robots voor hele diensten in fabrieken en voor het huishouden, en noemen accu-uren, prijzen en bestellingen. De tellingen verschillen: voor 2025 telden de analisten van Counterpoint ongeveer 16.000 geïnstalleerde robots van deze soort in de wereld, en de International Federation of Robotics ongeveer 7000 verkochte, veel daarvan zonder productief werk. Niemand telt hoeveel er betaald werk doen. In deze les reken je uit hoe lang een accu meegaat bij een bepaald vermogen, hoeveel uur van een dienst van 8 uur een robot dan werkt, en wat zo'n robot nog moet laten zien om een hele dienst te werken.

    **Een voorbeeld uit het dagelijks leven.** Een telefoon belooft op de doos tot 20 uur video. Dat getal geldt voor één ding, video bij weinig helderheid, gemeten door de maker; met een fel scherm en de camera aan is de accu veel eerder leeg. De looptijd van een robot werkt net zo: het getal geldt bij één vermogen, en een robot gebruikt meer als de robot met een doos loopt dan als de robot stilstaat.
    """)
    return


@app.cell(hide_code=True)
def predict_battery():
    guess_battery = L.guess(
        "battery",
        question="De robot van Tesla uit 2022 had een accu van 2300 Wh en gebruikte ongeveer 500 W bij stevig lopen. Hoe lang gaat de accu mee bij 500 W?",
        options={
            "right": "Ongeveer 4,6 uur",
            "ten": "Ongeveer 46 uur",
            "day": "Een hele werkdag, zoals Tesla in 2022 zei",
        },
        reveal="**Ongeveer 4,6 uur.** 2300 Wh / 500 W = 4,6 uur. Dezelfde accu gaat bij ongeveer 100 W, zittend, 23 uur mee. Tesla had het over werk voor ongeveer een hele dag: hoeveel uur dat is, hangt af van hoeveel van de dag de robot loopt.",
    )
    guess_battery
    return (guess_battery,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een robot met de vorm van een mens.** Een **humanoïde robot** is een robot met ruwweg de vorm van een mens: een romp, twee armen, een hoofd en meestal twee benen. De reden voor deze vorm is de wereld waar de robot moet werken: fabrieken, magazijnen en huizen zijn gebouwd voor mensen, met trappen, planken op armhoogte, deurklinken en gereedschap voor handen. Een robot met een menselijke vorm zou daar kunnen werken zonder dat het gebouw verandert. De prijs: twee benen zijn lastig in balans te houden en kosten de hele tijd energie, en handen met veel gewrichten zijn moeilijk sterk en betrouwbaar te maken.

        **Wattuur en watt.** Een accu bevat energie, in **wattuur** (Wh): een accu van 2300 Wh kan een uur lang 2300 watt leveren, of tien uur lang 230 watt. Een robot gebruikt vermogen, in **watt** (W): de energie per uur. Uren = Wh / W, en dezelfde accu van 2300 Wh gaat bij 500 W 4,6 uur mee en bij 100 W 23 uur. Een robot verandert de hele tijd van vermogen, want lopen met een doos kost meer dan stilstaan. Het vermogen dat telt is het gemiddelde over het werk, met elke taak gewogen naar de duur: 40 minuten lopen bij 500 W wegen vier keer zo zwaar als 10 minuten wachten.
        """),
        mo.Html(C.hours_html(L.lang)),
        mo.md(r"""
        **Laden of wisselen.** Met een lege accu stopt de robot met werken. Sommige robots gaan naar een lader: Figure 03 van het bedrijf Figure laadt met 2 kW via spoelen in de voeten, als de robot op een standaard stapt. Andere robots wisselen de accu: de nieuwe Atlas van Boston Dynamics wisselt de eigen accu in minder dan drie minuten, volgens Boston Dynamics in januari 2026. Elk uur aan de lader is een uur zonder werk.

        **Beweringen en metingen.** De meeste getallen over humanoïde robots komen van de makers, en een maker noemt het beste geval: Figure noemt 5 uur voor Figure 03 bij de hoogste prestaties, en 2300 Wh in 5 uur is gemiddeld 460 W. Een video laat zien dat een robot een taak één keer kan doen, en niet hoe vaak de taak op een dag lukt, en sommige video's tonen robots bestuurd door een mens: op het evenement van Tesla in oktober 2024 schonken Optimus-robots drankjes in, deels op afstand bestuurd. De zeldzamere getallen komen van klanten. BMW schreef in februari 2026 dat een Figure 02 tien maanden van 2025 in de fabriek in Spartanburg werkte: ongeveer 1250 uur in bedrijf, meer dan 90.000 onderdelen verplaatst voor meer dan 30.000 auto's. Bij diensten van tien uur is 1250 uur ongeveer 125 diensten, minder dan de werkdagen van tien maanden. Tesla had ongeveer 10.000 Optimus-robots gepland voor 2025; in januari 2026 zei Elon Musk dat Optimus nog in de onderzoeksfase zat.

        **Humanoïde robots tellen.** De tellingen voor 2025 lopen van ongeveer 7000 tot 18.000, afhankelijk van wie wat telt: geleverde, geïnstalleerde of verkochte robots. Veel gingen naar onderzoekslabs, of naar het verzamelen van data om robots te trainen. Meer dan 80% ging naar China, volgens Counterpoint.
        """),
        mo.Html(C.counts_html(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **humanoïde robot** | een robot met ruwweg de vorm van een mens: een romp, twee armen, een hoofd en meestal twee benen, voor werk op plekken en met gereedschap gemaakt voor mensen | — |
        | **wattuur** (Wh) | de energie in een accu: 2300 Wh levert een uur lang 2300 watt | `battery_wh` |
        | **watt** (W) | het vermogen van een robot: de energie per uur | `watts` |
        """),
        L.watch_out("Een looptijd geldt bij één vermogen. Vraag bij welk vermogen de looptijd gemeten is, door wie, en wanneer: in een demo of in een dienst bij een klant."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om na te gaan of een robot een hele dienst kan werken:

    1. Zoek de accu op in wattuur, en het vermogen van elke taak van de robot in watt, met de minuten van de taak.
    2. Weeg elk vermogen naar de minuten: het gemiddelde vermogen is de energie van alle taken gedeeld door alle minuten.
    3. Deel de wattuur door het gemiddelde vermogen: zo lang gaat één accu mee, in uren.
    4. Loop de dienst door: een accu werk, dan de uren aan de lader, tot de dienst voorbij is.
    5. Zet wat het werk vraagt naast wat de robot bij een klant heeft laten zien, en maak een lijst van wat nog ontbreekt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 van het recept, voor één accu bij vier vermogens. `_battery` is 2300 Wh, de accu van Figure 03 volgens Figure, en de `for`-regel gaat langs vier gemiddelde vermogens `_watts`, van 100 W, ongeveer het vermogen van een zittende robot, tot 800 W. `_hours` is de accu gedeeld door het vermogen, en `_hours >= 5` zegt of de accu de 5 uur van Figure haalt. De cel toont het vermogen, de uren afgerond op één decimaal, en `True` of `False`. Voer de cel uit.
    """)
    return


@app.cell
def example_battery():
    _battery = 2300                     # wattuur: Figure 03 volgens Figure
    for _watts in [100, 300, 500, 800]:
        _hours = _battery / _watts      # uren = Wh / W
        print(_watts, round(_hours, 1), _hours >= 5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Bij 100 en 300 W gaat de accu langer mee dan 5 uur; bij 500 W 4,6 uur, en bij 800 W minder dan 3. De 5 uur van Figure gelden tot gemiddeld 460 W.

    Hieronder zet de schuif het gemiddelde vermogen van een robot met deze accu in een dienst van 8 uur: de ene robot laadt 2 uur als de accu leeg is, en de andere robot wisselt de accu in 3 minuten.
    """)
    return


@app.cell(hide_code=True)
def explore_watts_cell():
    explore_watts = L.explore("watts", "Gemiddeld vermogen", lambda _v: C.watts_frame(_v, L.lang),
                              start=C.START_WATTS, values=list(C.STOPS), role="",
                              task="Zoek het hoogste gemiddelde vermogen waarbij de robot met laden nog alle 8 uur werkt.")
    explore_watts
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Tot 250 W gaat één accu de hele dienst mee: 2300 / 250 = 9,2 uur. Vanaf 300 W werkt de robot met laden minder dan 8 uur, en van 400 tot 750 W werkt de robot 6 uur, wat het vermogen ook is: één accu werk, 2 uur aan de lader, en een tweede accu voor de rest van de dienst. Met een wissel in 3 minuten werkt de robot bij elk vermogen 7,9 uur of meer. Elk uur aan de lader is een uur van de dienst zonder werk, en zo komt het dat Atlas en Walker S2 de eigen accu wisselen. Snel laden helpt ook: volgens Agility gaat de Digit 5, aangekondigd in september 2026, 90 minuten mee op een accu en laadt de accu in 9 minuten weer op, meer dan 20 uur werk in een dag van 24 uur.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_average_watts():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het gemiddelde vermogen

        `average_watts(tasks)` krijgt de taken van een robot als een lijst paren, zoals `(500, 40)` voor 40 minuten lopen met een doos bij 500 W, en moet het gemiddelde vermogen over alle minuten samen geven. `energy` en `minutes` beginnen op 0, en de `for`-regel haalt elk paar uit elkaar in `watts` en `length`. Een taak gebruikt in elk van de `length` minuten `watts` watt. Vervang de twee keer `...`: wat een taak optelt bij `energy`, in wattminuten, en wat de taak optelt bij `minutes`. `return energy / minutes` geeft dan het gemiddelde in watt. De check roept `average_watts(HOUR)` aan: een uur met 40 minuten lopen met een doos bij 500 W, 10 minuten pakken bij 300 W en 10 minuten wachten bij 100 W. De check probeert ook zes andere lijsten. De afbeelding tekent het uur, met jouw gemiddelde naast het goede.
        """),
        L.task("Vul de twee keer `...` in, zodat `average_watts` het gemiddelde vermogen van de taken geeft, elke taak gewogen naar de minuten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_average_watts():
    box_average_watts = L.code_box("average_watts", lines=8)
    box_average_watts
    return (box_average_watts,)


@app.cell(hide_code=True)
def check_average_watts(box_average_watts):
    result_average_watts = L.check("average_watts", box_average_watts.value)
    result_average_watts
    return (result_average_watts,)


@app.cell(hide_code=True)
def hints_average_watts():
    L.hints(
        "average_watts",
        [
            "Stap 2 van het recept. Hoeveel energie kosten 40 minuten bij 500 W, in wattminuten, en hoeveel minuten telt de taak erbij op?",
            "Energie is vermogen maal tijd: een taak telt `watts * length` wattminuten op. Elke taak telt de eigen `length` op bij de minuten, en niet 1.",
            "`energy = energy + watts * length`, en `minutes = minutes + ___`",
        ],
        why="`watts * length` weegt elk vermogen naar de minuten, en `length` telt de minuten op: 24.000 wattminuten in 60 minuten is gemiddeld 400 W, en het gewone gemiddelde van de drie vermogens geeft 300.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_worked():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Uren werk in een dienst

        `worked(battery_wh, watts, charge, shift)` krijgt een accu in wattuur, een gemiddeld vermogen in watt, de uren aan de lader en de uren van een dienst, en moet geven hoeveel uur van de dienst de robot werkt. `run` is hoeveel uur één accu meegaat, `hours` telt de uren werk, en `left` de resterende uren van de dienst. De `for`-regel herhaalt hoogstens 100 keer, één keer per accu, en `cycle` telt mee: `range(100)` is genoeg voor elke dienst van de check. Elke keer stopt de `if`-regel de functie met `return hours` als de dienst voorbij is; anders werkt de robot `min(run, left)` uur, de kleinste van de twee, want een accu kan langer meegaan dan de dienst, en daarna gaat `left` omlaag. Vervang de twee keer `...`: hoeveel uur één accu meegaat, en hoeveel uur van de dienst over is na één accu en één keer laden. De check roept `worked(2300, 400, 2, 8)` aan: de accu van Figure 03 bij 400 W, met 2 uur aan de lader. De check probeert ook zes andere robots en diensten. De afbeelding tekent de dienst, met jouw uren werk.
        """),
        L.task("Vul de twee keer `...` in, zodat `worked` de uren werk in een dienst geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_worked():
    box_worked = L.code_box("worked", lines=11)
    box_worked
    return (box_worked,)


@app.cell(hide_code=True)
def check_worked(box_worked):
    result_worked = L.check("worked", box_worked.value)
    result_worked
    return (result_worked,)


@app.cell(hide_code=True)
def hints_worked():
    L.hints(
        "worked",
        [
            "Stap 3 en 4 van het recept. Hoeveel uur gaat 2300 Wh mee bij 400 W? En welke twee dingen gaan na elke accu van de dienst af?",
            "Uren = Wh / W: `battery_wh / watts`. Na een accu is de dienst de uren werk kwijt, `run`, en de uren aan de lader, `charge`.",
            "`run = battery_wh / watts`, en `left = left - ___`",
        ],
        why="`battery_wh / watts` is 5,75 uur op één accu, en `left - run - charge` haalt de accu en het laden eraf: na 5,75 uur werk en 2 uur aan de lader is er nog 0,25 uur van de dienst over, in totaal 6 uur werk.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_still_to_show():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Nog te laten zien

        `still_to_show(needs, shown)` krijgt twee dicts met dezelfde namen: `needs` zegt wat het werk van een robot vraagt voor elk ding, en `shown` wat de robot in echt werk bij een klant heeft laten zien, 0 als niemand het mat. De functie moet een lijst geven met de namen waarvan de robot nog niet genoeg heeft laten zien, in de volgorde van `needs`. `missing` begint leeg, de `for`-regel gaat langs elke `name` van `needs`, en `shown[name]` is wat de robot voor `name` liet zien. Vervang de twee keer `...`: wat het werk vraagt voor `name`, en wat `missing.append(...)` toevoegt. De check roept `still_to_show(NEEDS, SHOWN)` aan: het werk vraagt 8 uur werk in een dienst, 99% van de taken goed en 26 weken bij een klant, en de robot werkt 6 van de 8 uur, doet 99% van de taken goed en werkte nog geen week bij een klant. De check probeert ook zes andere soorten werk en robots. De afbeelding zet elke eis naast wat de robot liet zien.
        """),
        L.task("Vul de twee keer `...` in, zodat `still_to_show` een lijst geeft van wat de robot nog moet laten zien."),
    ])
    return


@app.cell(hide_code=True)
def exercise_still_to_show():
    box_still_to_show = L.code_box("still_to_show", lines=7)
    box_still_to_show
    return (box_still_to_show,)


@app.cell(hide_code=True)
def check_still_to_show(box_still_to_show):
    result_still_to_show = L.check("still_to_show", box_still_to_show.value)
    result_still_to_show
    return (result_still_to_show,)


@app.cell(hide_code=True)
def hints_still_to_show():
    L.hints(
        "still_to_show",
        [
            "Stap 5 van het recept. Wanneer ontbreekt er nog iets: als de robot minder heeft laten zien dan het werk vraagt, of evenveel? En wat komt er op de lijst, het getal of de naam?",
            "`needs[name]` is wat het werk vraagt voor `name`. Een eis waar de robot precies aan voldoet telt als gehaald: `<` en niet `<=`; de lijst bevat namen.",
            "`if shown[name] < needs[name]:`, en `missing.append(___)`",
        ],
        why="`shown[name] < needs[name]` klopt voor de uren, 6 van 8, en voor de weken, 0 van 26, en niet voor 99% van 99%: de robot moet nog `[\"hours\", \"weeks\"]` laten zien.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_evidence():
    mo.md(r"""
    ### Oefening 4. Wat telt als bewijs
    """)
    return


@app.cell(hide_code=True)
def choice_evidence_cell():
    choice_evidence = L.choice(
        "evidence",
        question="Een maker zegt dat de eigen humanoïde robot hele diensten in een fabriek kan werken. Wat laat het best zien dat de robot dat ook doet?",
        options={
            "right": "Gewerkte uren in de fabriek van een klant, met een datum",
            "video": "Een video waarin de robot zonder te stoppen een overhemd vouwt",
            "spec": "De accu in Wh op de website van de maker",
        },
        correct="right",
        why={
            "right": "Uren werk, geteld bij een klant en met een datum, zeggen wat de robot in echte diensten deed: BMW schreef dat een Figure 02 in 2025 ongeveer 1250 uur in de fabriek werkte. Een video toont een taak één keer, en een accu in Wh zegt hoeveel energie de robot meedraagt, en niet hoe lang de robot werkt bij het echte vermogen.",
            "video": "Een video laat zien dat de robot één keer een overhemd kan vouwen: zegt de video hoe vaak het lukt in een dienst van 8 uur, en of er een mens aan de knoppen zat?",
            "spec": "Een accu in Wh zegt hoeveel energie de robot meedraagt: hoeveel uur gaat de accu mee, zonder het vermogen van de robot aan het werk?",
        },
    )
    choice_evidence
    return (choice_evidence,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Tussen 1970 en 1973 bouwde een groep van vier labs aan de Waseda-universiteit in Tokio, met daarbij het lab van Ichiro Kato, de WABOT-1: de robot liep op twee benen, pakte en droeg dingen met de handen, en sprak Japans. Honda onthulde ASIMO eind 2000, na meer dan tien jaar werk aan lopende robots; Honda stopte in 2018 met de ontwikkeling, en ASIMO gaf in maart 2022 de laatste demonstraties. In juli 2013 liet DARPA de hydraulische Atlas van Boston Dynamics zien voor de Robotics Challenge, waarin robots op een nagebouwde rampplek een auto moesten besturen, deuren openen en een ladder op klimmen. Agility Robotics liet Digit zien in februari 2019 en verkocht Digit vanaf januari 2020, met Ford als eerste klant. Op de AI Day van augustus 2021 kondigde Tesla een humanoïde robot aan; op het podium stond een mens in een wit pak. Figure werd opgericht in 2022. In april 2024 zette Boston Dynamics de hydraulische Atlas stil en liet een elektrische zien, en in juni 2024 sloot GXO een contract om Digits als dienst te huren voor een magazijn in Georgia. In 2025 verkocht de maker UBTech 1079 humanoïde robots, volgens de eigen jaarcijfers aan de beurs van Hongkong, en de International Federation of Robotics telde ongeveer 7000 verkochte humanoïde robots in de wereld.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robots uit [Robots in ziekenhuizen, op het land en in huis](/course/open/rob-robots-everywhere?lang=nl) doen elk één klus op één soort plek; een humanoïde robot moet veel klussen doen op plekken gebouwd voor mensen. Ook daar telt de accu: een willekeurig botsende stofzuigrobot heeft meer tijd nodig, en meer van de accu, om een kamer te doen. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Races en toernooien: hoe wedstrijden de robotica vooruit helpen*, zie je hoe races en toernooien met een duidelijke taak en een score robots vooruit helpen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_evidence, result_average_watts, result_still_to_show, result_worked):
    L.wrap_up(result_average_watts, result_worked, result_still_to_show, choice_evidence)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
