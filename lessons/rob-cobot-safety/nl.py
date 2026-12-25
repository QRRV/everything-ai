# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-cobot-safety. Route: course/route/lessen/robotica.yaml. Checks, the limits of ISO/TS 15066, the times of the robot of the lesson, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-cobot-safety", "nl")
    C = L.checks   # HUMAN, REACH, TOP, LIMITS, BUMP, the times of the robot of the lesson, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Afstand, blik en uiterlijk: robots tussen mensen](/course/open/rob-among-people?lang=nl) en [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_stop():
    quick_stop = L.choice(
        "quick-stop",
        question="Een robot staat 2,5 m van een persoon en moet op 1,2 m van de persoon stoppen. Hoe ver rijdt de robot?",
        options={
            "right": "1,3 m",
            "keep": "1,2 m: de afstand om te houden",
            "sum": "3,7 m: de afstand plus de afstand om te houden",
        },
        correct="right",
        why={
            "right": "De robot rijdt de afstand tot de persoon min de afstand om te houden: 2,5 − 1,2 = 1,3 m. In deze les hangt de afstand om te houden ook af van de snelheid van de robot en van hoe snel de robot kan stoppen.",
            "keep": "Is 1,2 m de afstand om te rijden, of de afstand tot de persoon aan het eind? Zie [Afstand, blik en uiterlijk: robots tussen mensen](/course/open/rob-among-people?lang=nl).",
            "sum": "Rijdt de robot langs de persoon heen, of stopt de robot eerder? Zie [Afstand, blik en uiterlijk: robots tussen mensen](/course/open/rob-among-people?lang=nl).",
        },
    )
    quick_stop
    return (quick_stop,)


@app.cell(hide_code=True)
def quick_check_cobot():
    quick_cobot = L.choice(
        "quick-cobot",
        question="Wat maakt een cobot anders dan een industriële robot achter een hek?",
        options={
            "right": "Mag naast mensen werken, zonder hek",
            "faster": "Beweegt sneller, en zo is het werk aan tafel eerder klaar",
            "heavier": "Tilt zwaardere onderdelen dan een arm achter een hek",
        },
        correct="right",
        why={
            "right": "Een cobot is gebouwd om zonder hek naast mensen te werken: de cobot beweegt langzamer, beperkt de kracht en stopt bij een aanraking. In deze les reken je uit hoe langzaam en hoe zacht dat moet.",
            "faster": "Beweegt een cobot sneller of langzamer dan een arm achter een hek? Zie [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl).",
            "heavier": "Tilt een cobot meer of minder dan een arm achter een hek? Zie [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl).",
        },
    )
    quick_cobot
    return (quick_cobot,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een cobot werkt aan dezelfde tafel als een mens: de cobot geeft onderdelen aan, houdt een stuk vast terwijl de persoon het vastschroeft, of pakt dozen in. Zonder hek houdt niets de persoon buiten het bereik van de arm, en zo moet de robot zelf zorgen dat er nooit iemand gewond raakt. Dat kan op twee manieren: genoeg afstand houden om op tijd te stoppen als een persoon dichtbij komt, of zo zacht bewegen dat een aanraking geen pijn doet. Allebei draait het om getallen: hoe snel een mens loopt, hoe snel de robot de persoon opmerkt en remt, en hoe hard een aanraking mag zijn op elk deel van het lichaam. In deze les reken je uit welke afstand een robot nodig heeft om op tijd te stoppen, welke snelheid een robot hoogstens mag hebben op een bepaalde afstand, en welke kracht hoogstens mag op een deel van het lichaam.

    **Een voorbeeld uit het dagelijks leven.** Op de snelweg houdt een bestuurder afstand tot de voorligger. Hoe harder beide auto's rijden, hoe groter het gat moet zijn: de bestuurder heeft eerst even tijd nodig om de remlichten te zien, en dan heeft de auto ruimte nodig om te stoppen. Een gat van twee seconden groeit vanzelf mee met de snelheid. Een robot naast een mens werkt net zo: hoe sneller de robot beweegt, hoe meer ruimte de robot nodig heeft.
    """)
    return


@app.cell(hide_code=True)
def predict_walk():
    guess_walk = L.guess(
        "walk",
        question="Een persoon loopt met 1,6 m/s naar een robot toe. De robot heeft 0,1 s nodig om de persoon op te merken en 0,4 s om te stoppen. Hoe ver loopt de persoon intussen?",
        options={
            "right": "0,8 m, bijna een meter",
            "short": "0,16 m: alleen de tijd om op te merken telt",
            "long": "1,6 m: één seconde lopen",
        },
        reveal="**0,8 m, bijna een meter.** De persoon loopt door tot de robot stilstaat: 0,1 + 0,4 = 0,5 s, en 1,6 m/s × 0,5 s = 0,8 m. De veiligheidsnormen gaan uit van 1,6 m/s voor iemand op weg naar een machine. Wacht een robot met stoppen tot de persoon dichtbij is, dan stopt de robot te laat.",
    )
    guess_walk
    return (guess_walk,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vier manieren.** Sinds 2006 beschrijft de veiligheidsnorm voor industriële robots, ISO 10218, hoe een robot met een mens in dezelfde ruimte mag werken, en de editie van 2011 noemde vier manieren. De robot stopt en wacht zolang de persoon in de gedeelde ruimte is: een *safety-rated monitored stop*. De persoon leidt de robot met de hand. De robot let op de afstand tot de persoon, en remt af of stopt op tijd: **speed and separation monitoring**. Of de robot is zo licht, langzaam en zacht dat een aanraking onder vaste grenzen voor kracht en druk blijft: **power and force limiting**. In februari 2016 voegde de technische specificatie ISO/TS 15066 de getallen voor de laatste twee toe, het onderwerp van deze les.

        **Afstand houden.** Bij *speed and separation monitoring* meet een sensor waar de persoon is, zoals een laserscanner op de vloer of een camera boven de tafel. De robot heeft even tijd nodig om de persoon op te merken, de reactietijd T_r: een veiligheidslaserscanner meldt een persoon binnen ongeveer 0,07 tot 0,1 s. Dan remt de robot, en dat kost de stoptijd T_s: tot ongeveer 0,4 s voor een cobot zoals de UR5. Intussen loopt de persoon door, en de normen gaan uit van 1,6 m/s voor iemand van wie niemand de snelheid meet. De **beschermende scheidingsafstand** is de kleinste afstand waarop de robot nog kan stoppen voordat de persoon de robot bereikt. Voor een robot met een vaste snelheid v_r telt de afstand vier delen op: wat de persoon loopt, v_h × (T_r + T_s); wat de robot doorrijdt tot het remmen begint, v_r × T_r; wat de robot aflegt tijdens het remmen, v_r × T_s / 2 bij gelijkmatig remmen; en een marge C, voor een hand voorbij de rand van het zicht van de sensor en voor fouten van de sensor. Deze les gebruikt een marge van 0,2 m, zoals bij een camera boven een tafel. Bij een scanner op de vloer loopt er een heel lichaam binnen, en daar vraagt de veiligheidsnorm ISO 13855 uit 2024 een marge van 1,2 m.
        """),
        mo.Html(C.parts_html(L.lang)),
        mo.md(r"""
        **Afremmen.** Draai de som om, en je vindt de hoogste snelheid voor de robot op een bepaalde afstand. Haal eraf wat de persoon loopt en de marge: de overgebleven ruimte is voor de robot, en de robot legt daarvan v_r × (T_r + T_s / 2) af. Deel de ruimte door T_r + T_s / 2, en je hebt de snelheid. Voor de robot van de les is er dichterbij dan 1 m geen ruimte meer, en staat de robot stil; vanaf 1,3 m mag de robot de topsnelheid van 1 m/s halen; daartussen groeit de snelheid mee met de afstand. Een echte cobot doet dit vele keren per seconde, met de afstand volgens de sensor.
        """),
        mo.Html(C.speed_html(L.lang)),
        mo.md(r"""
        **Zacht aanraken.** Bij *power and force limiting* mag de robot een persoon aanraken, maar nooit te hard. ISO/TS 15066 geeft grenzen voor elk deel van het lichaam, in newton voor de kracht en in newton per vierkante centimeter voor de druk. Bij klemmen kan het lichaamsdeel niet weg, zoals een hand klem tegen de tafel: dan mag de kracht hoogstens 140 N zijn op de hand, 65 N op het gezicht en 220 N op de dij. Bij een korte stoot kan het lichaamsdeel wel weg, en dan mag de kracht twee keer zo groot zijn, behalve op de schedel, het voorhoofd en het gezicht: daar mag een stoot niet harder zijn dan klemmen. De grenzen voor de druk zijn gebaseerd op een onderzoek aan de Universiteit van Mainz van 2011 tot 2014: onderzoekers drukten een klein puntje op 29 plekken van het lichaam van 100 gezonde vrijwilligers, tot het pijn begon te doen. Een grens voor de kracht en de mate van meegeven van het lichaamsdeel bepalen samen hoe snel een robot mag bewegen: een arm met een effectieve massa van 10 kg mag een hand raken met hoogstens ongeveer 1,4 m/s.
        """),
        mo.Html(C.limits_html(L.lang)),
        mo.md(r"""
        **Wat het betekent.** Geen van beide manieren maakt een robot uit zichzelf veilig. Een cobot met een mes of een scherpe plaat metaal in de grijper kan iemand ook bij een kleine kracht verwonden. Sinds februari 2025 spreekt de nieuwe editie van ISO 10218 van *collaborative applications* in plaats van *collaborative robots*: de veiligheid van samenwerken hangt af van de robot, het gereedschap, het onderdeel en de taak samen. Een cobot gaat pas aan het werk na een controle van de hele taak, een meting van de stoptijden en een keuze van de snelheden en afstanden.

        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **speed and separation monitoring** | de robot let op de afstand tot een persoon, en remt af of stopt op tijd | `allowed_speed` |
        | **beschermende scheidingsafstand** | de kleinste afstand waarop een robot nog kan stoppen voordat een persoon de robot bereikt: wat de persoon loopt, wat de robot doorrijdt en remt, en een marge | `separation` |
        | **power and force limiting** | de robot mag een persoon aanraken, maar blijft onder vaste grenzen voor kracht en druk voor elk deel van het lichaam | `LIMITS` |
        | T_r, T_s | de reactietijd en de stoptijd van de robot, in seconden | `t_react`, `t_stop` |
        """),
        L.watch_out("De getallen in deze les zijn voorbeelden. Een echte robotcel gebruikt de stoptijden gemeten aan deze robot, met dit gereedschap en deze last, de marges van de eigen sensor en de grenzen van de geldende norm, en iemand controleert de hele cel voordat er mensen in werken."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo reken je uit hoe dicht een cobot bij een persoon mag komen:

    1. Zoek de reactietijd T_r van de sensor en de robot, en de stoptijd T_s van de robot.
    2. Reken uit hoe ver de persoon intussen loopt: 1,6 m/s × (T_r + T_s).
    3. Tel op wat de robot aflegt: de snelheid × T_r tot het remmen begint, en de snelheid × T_s / 2 tijdens het remmen.
    4. Tel de marge voor de sensor op: de som is de beschermende scheidingsafstand.
    5. Houd de kracht onder de grens voor het deel van het lichaam, als de robot de persoon mag raken: een korte stoot mag twee keer zo hard als klemmen, behalve op het hoofd.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept, voor drie robots. `_robots` bevat de reactietijd en de stoptijd van elke robot, in seconden, en de `for`-regel haalt elk paar uit elkaar in `_react` en `_stop`. `_walk` is hoe ver een persoon met 1,6 m/s loopt tot de robot stilstaat. De cel print beide tijden en de afstand afgerond op twee decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_walk():
    _robots = [(0.1, 0.3), (0.1, 0.4), (0.2, 0.5)]    # reactietijd en stoptijd in s
    for _react, _stop in _robots:
        _walk = 1.6 * (_react + _stop)    # zoveel meter loopt de persoon intussen
        print(_react, _stop, round(_walk, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Een robot met 0,1 s om een persoon op te merken en 0,3 s om te stoppen laat de persoon 0,64 m dichterbij komen; met 0,4 s remmen 0,8 m. De traagste robot heeft met 0,2 s en 0,5 s alleen al voor het lopen 1,12 m nodig: elke tiende seconde kost 16 cm.

    Hieronder zet de schuif de snelheid van de robot van de les, met een reactietijd van 0,1 s en een stoptijd van 0,4 s; een persoon staat op 1,2 m.
    """)
    return


@app.cell(hide_code=True)
def explore_speed_cell():
    explore_speed = L.explore("speed", "Snelheid van de robot", lambda _v: C.speed_frame(_v, L.lang),
                              start=C.START_SPEED, values=list(C.STOPS), role="",
                              task="Zoek de hoogste snelheid waarbij de robot nog op tijd stopt voor de persoon op 1,2 m.")
    explore_speed
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Stilstaand heeft de robot 1 m nodig: 0,8 m voor de lopende persoon en 0,2 m marge. Elke 0,1 m/s komt er 0,03 m bij: 0,01 m doorrijden en 0,02 m remmen. Tot 0,6 m/s heeft de robot hoogstens 1,18 m nodig en stopt op tijd; op 0,7 m/s is 1,21 m nodig, meer dan de 1,2 m tot de persoon. Van de snelheden op de schuif is 0,6 m/s de hoogste waarbij de robot op tijd stopt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_separation():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De beschermende scheidingsafstand

        `separation(v_robot, t_react, t_stop)` krijgt de snelheid van de robot in m/s, de reactietijd en de stoptijd in seconden, en moet de beschermende scheidingsafstand in meters geven. `HUMAN` is de loopsnelheid van de persoon, 1,6 m/s, en `REACH` de marge, 0,2 m. `walk` is hoe ver de persoon loopt tot de robot stilstaat, `drive` hoe ver de robot op volle snelheid doorrijdt tot het remmen begint, en `brake` hoe ver de robot tijdens het remmen aflegt, gemiddeld op halve snelheid. Vervang de twee keer `...`: de tweede tijd in `walk`, en de tijd in `drive`. De `return`-regel telt de vier delen op. De check roept `separation(1.0, 0.1, 0.4)` aan en probeert zes andere robots. Het plaatje toont de afstand volgens jouw functie bij vijf snelheden.
        """),
        L.task("Vul de twee keer `...` in, zodat `separation` de beschermende scheidingsafstand van een robot geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_separation():
    box_separation = L.code_box("separation", lines=7)
    box_separation
    return (box_separation,)


@app.cell(hide_code=True)
def check_separation(box_separation):
    result_separation = L.check("separation", box_separation.value)
    result_separation
    return (result_separation,)


@app.cell(hide_code=True)
def hints_separation():
    L.hints(
        "separation",
        [
            "Stap 2 en 3 van het recept. De persoon loopt door tot de robot stilstaat. Welke twee tijden duurt dat?",
            "De persoon loopt tijdens de reactietijd en de stoptijd. De robot rijdt alleen tijdens de reactietijd op volle snelheid door, en de regel van `brake` telt de stoptijd mee.",
            "`walk = HUMAN * (t_react + t_stop)`, en `drive = v_robot * ___`",
        ],
        why="`HUMAN * (t_react + t_stop)` is 1,6 × 0,5 = 0,8 m, `v_robot * t_react` is 1 × 0,1 = 0,1 m, en `brake` telt 1 × 0,4 / 2 = 0,2 m op: met de marge van 0,2 m wordt dat 1,3 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_allowed_speed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De hoogste snelheid op een afstand

        `allowed_speed(distance, t_react, t_stop)` krijgt de afstand tot de persoon in meters en de twee tijden in seconden, en moet de hoogste snelheid geven, in m/s, waarbij de robot nog op tijd stopt. `room` is de `distance` min wat de persoon loopt, `HUMAN * (t_react + t_stop)`, en min de marge `REACH`: de overgebleven ruimte voor de robot. De robot legt de snelheid keer `t_react` af tot het remmen begint, en de snelheid keer `t_stop / 2` tijdens het remmen; `speed` is `room` gedeeld door de som van deze twee tijden. Vervang de twee keer `...`. De `return`-regel houdt de snelheid tussen 0 (stilstaan) en `TOP`, de topsnelheid van de robot van 1 m/s: `max` geeft het grootste van twee getallen en `min` het kleinste. De check roept `allowed_speed(1.15, 0.1, 0.4)` aan en probeert zes andere afstanden en tijden. Het plaatje tekent de snelheid volgens jouw functie bij elke afstand van 0,6 tot 2 m.
        """),
        L.task("Vul de twee keer `...` in, zodat `allowed_speed` de hoogste snelheid geeft waarbij de robot nog op tijd stopt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_allowed_speed():
    box_allowed_speed = L.code_box("allowed_speed", lines=6)
    box_allowed_speed
    return (box_allowed_speed,)


@app.cell(hide_code=True)
def check_allowed_speed(box_allowed_speed):
    result_allowed_speed = L.check("allowed_speed", box_allowed_speed.value)
    result_allowed_speed
    return (result_allowed_speed,)


@app.cell(hide_code=True)
def hints_allowed_speed():
    L.hints(
        "allowed_speed",
        [
            "Stap 3 van het recept, omgedraaid. Tijdens welke tijd rijdt de robot op volle snelheid, en tijdens welke tijd gemiddeld op de helft?",
            "De robot legt `speed * t_react` af tot het remmen begint en `speed * t_stop / 2` tijdens het remmen; samen moet dat in `room` passen.",
            "`speed = room / (t_react + ___)`",
        ],
        why="`room` is 1,15 − 0,8 − 0,2 = 0,15 m, en `t_react + t_stop / 2` is 0,1 + 0,2 = 0,3 s: 0,15 / 0,3 = 0,5 m/s, tussen 0 en `TOP`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_max_force():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De krachtgrens van een lichaamsdeel

        `max_force(region, bump)` krijgt een lichaamsdeel, zoals `"hand"`, en `bump`: `True` voor een korte stoot, waarbij het lichaamsdeel weg kan, en `False` voor klemmen. De functie moet de hoogste toegestane kracht geven, in newton. `LIMITS` bevat de grens voor klemmen op zes lichaamsdelen, zoals `"face": 65` en `"hand": 140`, en `BUMP` hoeveel keer harder een stoot mag zijn op elk lichaamsdeel: 1 op het gezicht en de schedel, 2 op de andere vier. `force` begint als de grens voor klemmen: de key komt tussen de vierkante haken van `LIMITS[...]`. De `if`-regel maakt `force` groter bij een stoot. Vervang de twee keer `...`. De check roept `max_force("face", True)` aan en probeert zes andere lichaamsdelen en aanrakingen. Het plaatje toont de grenzen volgens jouw functie voor alle zes lichaamsdelen.
        """),
        L.task("Vul de twee keer `...` in, zodat `max_force` de hoogste toegestane kracht op een lichaamsdeel geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_max_force():
    box_max_force = L.code_box("max_force", lines=6)
    box_max_force
    return (box_max_force,)


@app.cell(hide_code=True)
def check_max_force(box_max_force):
    result_max_force = L.check("max_force", box_max_force.value)
    result_max_force
    return (result_max_force,)


@app.cell(hide_code=True)
def hints_max_force():
    L.hints(
        "max_force",
        [
            "Stap 5 van het recept. `LIMITS` is een dict met de lichaamsdelen als keys. Welke naam bevat het lichaamsdeel?",
            "`LIMITS[region]` is de grens voor klemmen, en `BUMP[region]` zegt hoeveel keer harder een stoot mag zijn op dat lichaamsdeel.",
            "`force = LIMITS[region]`, en `force = force * ___`",
        ],
        why="`LIMITS[\"face\"]` is 65 en `BUMP[\"face\"]` is 1: een stoot op het gezicht mag 65 N zijn, niet harder dan klemmen. Op de hand mag een stoot 140 × 2 = 280 N zijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ssm():
    mo.md(r"""
    ### Oefening 4. Een persoon komt dichtbij
    """)
    return


@app.cell(hide_code=True)
def choice_ssm_cell():
    choice_ssm = L.choice(
        "ssm",
        question="Een persoon staat op 1,15 m van de robot van de les. De robot gaat 1 m/s en heeft 1,3 m nodig om op tijd te stoppen. Wat moet de robot doen?",
        options={
            "right": "Afremmen tot de robot binnen 1,15 m kan stoppen",
            "touch": "Even snel blijven: niemand heeft de robot geraakt",
            "off": "Uitschakelen tot iemand de robot met de hand herstart",
        },
        correct="right",
        why={
            "right": "Bij *speed and separation monitoring* remt de robot af naarmate de persoon dichterbij komt: op 1,15 m is 0,5 m/s langzaam genoeg om op tijd te stoppen, zoals in oefening 2. Dichterbij dan 1 m staat de robot stil, en de robot gaat vanzelf weer verder als de persoon wegloopt.",
            "touch": "Heeft de robot de ruimte om te stoppen nodig voor een aanraking, of erna?",
            "off": "Zet *speed and separation monitoring* de robot voorgoed stil, of remt de robot af zolang de persoon dichtbij is?",
        },
    )
    choice_ssm
    return (choice_ssm,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Op 25 januari 1979 kwam Robert Williams, een arbeider van 25 in een gieterij van Ford in Flat Rock (Michigan), om het leven door een klap van een robot voor het ophalen van onderdelen uit een opslagrek: de vroegst bekende dood door een robot. Op 4 juli 1981 stapte Kenji Urada, een onderhoudsmonteur van 37 in een fabriek van Kawasaki in Akashi (Japan), over een hek om een kapotte robot te bekijken, en kwam om, klem tegen een machine. In 1986 verscheen de Amerikaanse veiligheidsnorm voor industriële robots, ANSI/RIA R15.06, en in 1992 de internationale ISO 10218; allebei hielden mensen vooral weg van bewegende robots, achter hekken en poorten. Samenwerken kwam in 2006 in ISO 10218, de editie van 2011 noemde de vier manieren, en ISO/TS 15066 voegde in februari 2016 de getallen voor snelheid en kracht toe. In juni 2015 overleed een arbeider van 22 van een extern bedrijf in een fabriek van Volkswagen in Baunatal (Duitsland), in de kooi van een robot, bij het opbouwen van de robot met het team. Sinds 5 februari 2025 bevat de nieuwe editie van ISO 10218 zelf het grootste deel van ISO/TS 15066.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robot uit [Afstand, blik en uiterlijk: robots tussen mensen](/course/open/rob-among-people?lang=nl) houdt een beleefde afstand; naast een persoon aan het werk moet de afstand ook veilig zijn, en de afstand groeit met de snelheid van de robot. De cobots uit [Robots in fabrieken en magazijnen](/course/open/rob-robots-at-work?lang=nl) werken zonder hek, want de cobots houden deze afstand, of raken zacht genoeg aan. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les deel je zelfrijdende auto's in naar hoeveel de auto's zelf doen, in *Wie rijdt er? De niveaus van automatisch rijden*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_ssm, result_allowed_speed, result_max_force, result_separation):
    L.wrap_up(result_separation, result_allowed_speed, result_max_force, choice_ssm)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
