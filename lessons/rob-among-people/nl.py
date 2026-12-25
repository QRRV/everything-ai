# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-among-people. Route: course/route/lessen/robotica.yaml. Checks, the zones of Hall, the scene of the exercises, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-among-people", "nl")
    C = L.checks   # ZONES, the robot and the person of the exercises, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) en [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_heading():
    quick_heading = L.choice(
        "quick-heading",
        question="Een robot staat in de oorsprong met een koers van π / 2. Welke kant kijkt de robot op?",
        options={
            "right": "Omhoog, langs de y-as",
            "x-axis": "Naar rechts, langs de x-as",
            "degrees": "Bijna naar rechts: π / 2 is slechts 1,57 graden",
        },
        correct="right",
        why={
            "right": "Een koers is een hoek vanaf de x-as, tegen de klok in, in radialen: 0 is naar rechts en π / 2, een kwartslag, is omhoog. In deze les reken je de koers uit waarmee een robot naar een persoon kijkt.",
            "x-axis": "Welke koers kijkt langs de x-as: 0, of een kwartslag van π / 2? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "degrees": "Is een koers in graden of in radialen, en hoeveel graden is π / 2 radialen? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_heading
    return (quick_heading,)


@app.cell(hide_code=True)
def quick_check_proof():
    quick_proof = L.choice(
        "quick-proof",
        question="Welk getal laat het best zien dat een humanoïde robot een hele dienst kan werken?",
        options={
            "right": "Uren gemeten bij een klant, met een datum",
            "video": "Een video van de robot met een taak op een beurs",
            "claim": "Het aantal uren van de maker voor één accu",
        },
        correct="right",
        why={
            "right": "Uren echt werk bij een klant, met een datum, laten zien wat de robot deed. Een humanoïde robot heeft de vorm van een mens; in deze les zie je wat mensen verwachten van een robot tussen mensen: de afstand, de blik en hoe menselijk de robot eruitziet.",
            "video": "Laat een video van één taak zien hoeveel uur de robot werkt, dag na dag? Zie [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).",
            "claim": "Wie noemt dat getal, en is het gemeten in een echte dienst? Zie [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).",
        },
    )
    quick_proof
    return (quick_proof,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een robot tussen mensen moet meer doen dan het doel halen. In een gang passeert de robot mensen; in een ziekenhuis wacht de robot naast een bed, en soms stopt de robot om iemand iets te vragen. Mensen houden zonder nadenken afstand van elkaar, lezen waar een ander naar kijkt, en verwachten hetzelfde van een robot. Een bezorgrobot met een stop op 30 cm van je voeten voelt onbeleefd of eng, ook als de robot je nooit raakt. In deze les zoek je de zone van een afstand, reken je de koers uit waarmee een robot naar een persoon kijkt, en bepaal je waar een robot moet stoppen: op een beleefde afstand, met de neus naar de persoon.

    **Een voorbeeld uit het dagelijks leven.** Bij een geldautomaat wacht de volgende in de rij een paar passen terug, niet vlak achter je schouder. Niemand heeft deze regel ooit opgeschreven, en iedereen merkt het als iemand de regel breekt. Een robot merkt uit zichzelf niets: de afstand om te houden moet in de code staan.
    """)
    return


@app.cell(hide_code=True)
def predict_friends():
    guess_friends = L.guess(
        "friends",
        question="Edward T. Hall mat hoe ver mensen uit elkaar staan in een gesprek met vrienden. Ongeveer hoe ver is dat?",
        options={
            "right": "Een halve meter tot 1,2 meter",
            "close": "Minder dan een halve meter",
            "far": "Twee tot drie meter, een paar passen",
        },
        reveal="**Een halve meter tot 1,2 meter.** Hall noemde dit de persoonlijke zone, voor vrienden en familie. Dichterbij dan ongeveer een halve meter ligt de intieme zone, voor de mensen het dichtst bij iemand; mensen zonder een goede band blijven verder weg, vanaf 1,2 m. Hall mat deze afstanden bij volwassenen in het noordoosten van de Verenigde Staten.",
    )
    guess_friends
    return (guess_friends,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Afstand.** **Human-robot interaction** is het onderzoek naar en ontwerp van hoe mensen en robots communiceren en samenwerken: via spraak, gebaren, aanraking en een gedeelde ruimte. Een deel daarvan is afstand. In de jaren 60 beschreef de antropoloog Edward T. Hall hoe mensen de ruimte om zich heen gebruiken, en noemde de studie hiervan **proxemics**. Hall deelde de afstanden in vier zones in: intiem, tot ongeveer 0,46 m (18 inch), voor de mensen het dichtst bij iemand; persoonlijk, tot 1,2 m (4 voet), voor vrienden en familie; sociaal, tot 3,7 m (12 voet), voor mensen zonder een goede band, zoals aan een balie of een bureau; en publiek, vanaf 3,7 m, de afstand tussen een spreker en het publiek. Hall mat deze afstanden bij volwassenen in het noordoosten van de Verenigde Staten, en schreef dat de afstanden per cultuur verschillen; ook de persoon en de plek maken verschil.
        """),
        mo.Html(C.zones_html(L.lang)),
        mo.md(r"""
        **Mensen en robots.** Ook rond robots houden mensen zulke zones aan, al zijn het niet altijd dezelfde. In een onderzoek van Walters en anderen uit 2005 liepen 28 volwassenen naar een robot van 1,1 m hoog met het uiterlijk van een machine: ongeveer 4 van de 10 kwamen dichterbij dan 0,45 m, in de intieme zone, en de rest stopte in de persoonlijke of de sociale zone. Takayama en Pantofaru vonden in 2009 dat mensen met huisdieren, of met ervaring met robots, een robot dichterbij laten komen. En in een onderzoek van Mumm en Mutlu uit 2011 hielden mensen met een hekel aan een robot meer afstand bij een blik van de robot.

        **Blik.** Een mens kijkt naar de weg vooruit en naar het voorwerp om te pakken, en anderen lezen de blik. Twee mensen kijken soms naar hetzelfde en weten dat van elkaar: gedeelde aandacht, in het Engels joint attention. Een robot kan de blik op dezelfde manier gebruiken. In een spel van Mutlu en anderen uit 2009 had een robot in het geheim één van 14 voorwerpen op een tafel gekozen, en mensen zochten het voorwerp met vragen met ja of nee als antwoord; als de robot twee keer kort naar de keuze keek, hadden mensen minder vragen nodig. In een gangonderzoek uit 2020 begrepen mensen een robot met een draaiend hoofd, als teken voor de kant om te passeren, beter dan een robot met een knipperlicht. Een robot met iets te zeggen draait zich eerst naar de bedoelde persoon: een koers, in radialen.

        **Uiterlijk.** In 1970 schreef de Japanse robotica-ingenieur Masahiro Mori een kort essay over hoe mensen zich voelen bij robots met een steeds menselijker uiterlijk. Mori verwachtte dat mensen een robot sympathieker vinden naarmate de robot menselijker lijkt, tot op zekere hoogte: iets bijna, maar net niet menselijks voelt griezelig, en de waardering zakt diep weg, tot een echt mens weer hoog scoort. Mori noemde de dip de **uncanny valley**. In de eerste figuur van het essay staat een industriële robot linksonder, een speelgoedrobot halverwege de eerste heuvel, een prothesehand vlak bij de bodem van de vallei en een gezond mens rechtsboven. Beweging maakt de heuvels en de vallei dieper, schreef Mori: een prothesehand in beweging voelt nog griezeliger. Mori raadde ontwerpers aan om op de eerste heuvel te mikken: een gematigde gelijkenis, en mensen vinden de robot dan heel sympathiek. De kromme is niet gemeten: in 2012 noemde Mori de kromme een intuïtie, meer een advies aan ontwerpers dan een wetenschappelijke uitspraak. Later onderzoek heeft het idee getoetst. In 2016 lieten Mathur en Reichling mensen 80 foto's van echte robotgezichten beoordelen, en vonden de dip: de waardering zakte onder neutraal voor gezichten dicht bij menselijk, en steeg weer voor de meest menselijke.
        """),
        mo.Html(C.valley_html(L.lang)),
        mo.md(r"""
        **Wat het betekent voor een robot.** Drie dingen tellen voor een robot tussen mensen: een afstand passend bij de taak, een blik naar de bedoelde persoon, en een uiterlijk passend bij wat de robot is. Alle drie zijn te meten en in code vast te leggen: een afstand in meters, een koers in radialen, en een ontwerp zonder te doen alsof de robot een mens is.

        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **human-robot interaction** | het onderzoek naar en ontwerp van hoe mensen en robots communiceren en samenwerken, via spraak, gebaren, aanraking en een gedeelde ruimte | — |
        | **proxemics** | de studie van hoe mensen de afstand tot elkaar gebruiken; Hall deelde de afstanden in vier zones in: intiem, persoonlijk, sociaal en publiek | `ZONES` |
        | **uncanny valley** | de dip in hoe sympathiek mensen een robot vinden als de robot bijna, maar net niet, menselijk lijkt; een idee van Mori uit 1970 | — |
        | `np.arctan2(dy, dx)` | de hoek van de richting `(dx, dy)`, vanaf de x-as en tegen de klok in, in radialen van −π tot π | `np.arctan2` |
        """),
        L.watch_out("De zones van Hall zijn gemiddelden voor één groep mensen, in één land, in de jaren 60. Een robot op een andere plek of bij kinderen heeft misschien andere afstanden nodig, en de mensen rond de robot weten welke."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo laat je een robot beleefd naar een persoon toe rijden:

    1. Zoek het verschil met de persoon, dx en dy, en de afstand: de norm van (dx, dy).
    2. Zoek de zone bij de afstand op: intiem, persoonlijk, sociaal of publiek.
    3. Kies de afstand om te stoppen: voor een onbekende persoon buiten de persoonlijke zone, 1,2 m of meer.
    4. Rijd over de rechte lijn naar de persoon, de afstand min de afstand om te houden, en stop.
    5. Draai naar de persoon: de koers np.arctan2(dy, dx).
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 van het recept, voor vier mensen rond een robot in de oorsprong, (0, 0). `_people` bevat de plek van elke persoon, als (x, y) in meters, en de `for`-regel haalt elke plek uit elkaar in `_x` en `_y`. Met de robot in de oorsprong is het verschil met een persoon de plek van de persoon zelf, en zo is `np.linalg.norm([_x, _y])` de afstand `_gap`. `_gap < 1.2` zegt of de persoon dichterbij staat dan 1,2 m: in de persoonlijke zone of nog dichterbij. De cel print de plek, de afstand afgerond op twee decimalen, en `True` of `False`. Voer de cel uit.
    """)
    return


@app.cell
def example_gaps():
    import numpy as np

    _people = [(0.3, 0.2), (1.0, 0.6), (2.4, 1.8), (6.0, 0.0)]
    for _x, _y in _people:
        _gap = np.linalg.norm([_x, _y])     # meters vanaf de robot in de oorsprong
        print(_x, _y, round(_gap, 2), _gap < 1.2)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste persoon staat op 0,36 m, in de intieme zone, en de tweede op 1,17 m, net in de persoonlijke zone. De derde staat op 3 m, in de sociale zone, en de vierde op 6 m, in de publieke zone: in elke zone één persoon.

    Hieronder zet de schuif de afstand waarop de robot stopt; de robot begint op 5 m van een persoon en rijdt recht naar de persoon toe.
    """)
    return


@app.cell(hide_code=True)
def explore_stop_cell():
    explore_stop = L.explore("stop", "Afstand om te stoppen", lambda _v: C.stop_frame(_v, L.lang),
                             start=C.START_STOP, values=list(C.STOPS), role="",
                             task="Zoek de kleinste afstand waarbij de robot buiten de persoonlijke zone blijft.")
    explore_stop
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Op 0,2 en 0,4 m stopt de robot in de intieme zone, en van 0,6 tot 1 m in de persoonlijke zone. Vanaf 1,2 m blijft de robot in de sociale zone, en op 4 m staat de robot in de publieke zone, te ver voor een gesprek. Een robot voor een gesprek met een onbekende stopt in de sociale zone, tussen 1,2 en 3,7 m.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_zone():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De zone van een afstand

        `zone(distance)` krijgt een afstand in meters en moet de naam van de zone van Hall geven. `ZONES` bevat de eerste drie zones als paren, zoals `("personal", 1.2)`: een naam en een grens, de afstand waar de zone ophoudt. De `for`-regel haalt elk paar uit elkaar in `name` en `edge`, van de dichtstbijzijnde zone naar buiten. Vervang de twee keer `...`: waar `distance` onder moet blijven om in de zone te vallen, en wat de functie dan teruggeeft. Een afstand voorbij alle drie de grenzen ligt in de publieke zone: `return "public"`. Een afstand precies op een grens hoort bij de volgende zone, met `<`. De check roept `zone(1.5)` aan en probeert zes andere afstanden. De afbeelding tekent de zones volgens je functie voor 1,5 m en voor de vier mensen uit het uitgewerkte voorbeeld.
        """),
        L.task("Vul de twee keer `...` in, zodat `zone` de zone van Hall bij een afstand geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_zone():
    box_zone = L.code_box("zone", lines=6)
    box_zone
    return (box_zone,)


@app.cell(hide_code=True)
def check_zone(box_zone):
    result_zone = L.check("zone", box_zone.value)
    result_zone
    return (result_zone,)


@app.cell(hide_code=True)
def hints_zone():
    L.hints(
        "zone",
        [
            "Stap 2 van het recept. De zones lopen van dichtbij naar ver weg. Wanneer ligt een afstand in een zone: onder de grens, of erboven?",
            "`distance < edge` klopt voor de eerste zone voorbij de afstand, en de `name` van deze zone is het antwoord.",
            "`if distance < edge:`, en `return ___`",
        ],
        why="`distance < edge` vindt de eerste zone voorbij de afstand, en `return name` geeft de naam: 1,5 m ligt niet onder 0,46 of 1,2, wel onder 3,7, en zo valt 1,5 m in de sociale zone.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_facing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Naar de persoon kijken

        `facing(robot, person)` krijgt de plek van de robot en de plek van de persoon, als `(x, y)` in meters, en moet de koers geven waarmee de robot naar de persoon kijkt: in radialen, 0 naar rechts en π / 2 omhoog. `dx` is hoe ver de persoon rechts van de robot staat, en `dy` hoe ver omhoog. `np.arctan2(dy, dx)` geeft de hoek van de richting `(dx, dy)`, vanaf de x-as en tegen de klok in, van −π tot π; let op de volgorde, eerst `dy`. Vervang de twee keer `...`: wat `dy` van `person[1]` aftrekt, en welk verschil eerst komt in `np.arctan2`. De check roept `facing((1.0, 0.5), (3.0, 2.0))` aan: de persoon 2 m naar rechts en 1,5 m omhoog. De check probeert zes andere plekken. De afbeelding tekent de robot, de persoon en de koers volgens je functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `facing` de koers geeft waarmee de robot naar de persoon kijkt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_facing():
    box_facing = L.code_box("facing", lines=8)
    box_facing
    return (box_facing,)


@app.cell(hide_code=True)
def check_facing(box_facing):
    result_facing = L.check("facing", box_facing.value)
    result_facing
    return (result_facing,)


@app.cell(hide_code=True)
def hints_facing():
    L.hints(
        "facing",
        [
            "Stap 5 van het recept. `dx` trekt de x van de robot af van de x van de persoon. Wat trekt `dy` af van de y van de persoon?",
            "`dy` trekt `robot[1]`, de y van de robot, af van `person[1]`. `np.arctan2` krijgt eerst hoe ver omhoog, en dan hoe ver naar rechts.",
            "`dy = person[1] - robot[1]`, en `return np.arctan2(___, dx)`",
        ],
        why="`dy = person[1] - robot[1]` is 1,5 m omhoog, en `np.arctan2(dy, dx)` maakt van 1,5 m omhoog en 2 m naar rechts 0,6435 radialen: 36,9 graden links van de x-as.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_approach():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Stoppen op een beleefde afstand

        `approach(robot, person, stop)` krijgt de plek van de robot, de plek van de persoon en de afstand `stop` om te houden, en moet geven waar de robot stopt, met de koers naar de persoon: `(x, y, heading)`. `dx` en `dy` zijn als in oefening 2, en `gap` is de afstand tot de persoon, `np.linalg.norm` van `[dx, dy]`. De robot rijdt over de rechte lijn naar de persoon: van elke gereden meter gaat `dx / gap` naar rechts en `dy / gap` omhoog. Vervang de twee keer `...`: hoe ver `go` de robot rijdt, uit `gap` en `stop`. De `return`-regel verplaatst de robot dan `go` meter over de lijn, en draait de robot met `np.arctan2(dy, dx)`. Staat de persoon dichterbij dan `stop`, dan is `go` negatief en rijdt de robot achteruit. De check roept `approach((1.0, 0.5), (3.0, 2.0), 1.2)` aan en probeert zes andere robots, mensen en afstanden. De afbeelding tekent de weg en de pose volgens je functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `approach` geeft waar de robot stopt, `stop` meter van de persoon, met de neus naar de persoon."),
    ])
    return


@app.cell(hide_code=True)
def exercise_approach():
    box_approach = L.code_box("approach", lines=10)
    box_approach
    return (box_approach,)


@app.cell(hide_code=True)
def check_approach(box_approach):
    result_approach = L.check("approach", box_approach.value)
    result_approach
    return (result_approach,)


@app.cell(hide_code=True)
def hints_approach():
    L.hints(
        "approach",
        [
            "Stap 4 van het recept. De persoon staat `gap` meter verderop, en de robot moet eindigen op `stop` meter van de persoon. Hoe ver rijdt de robot?",
            "De robot rijdt de afstand tot de persoon min de afstand om te houden: `gap` min `stop`, 2,5 − 1,2 = 1,3 m in de check.",
            "`go = gap - ___`",
        ],
        why="`go = gap - stop` rijdt 1,3 van de 2,5 m. `dx / gap` en `dy / gap` zijn 0,8 en 0,6, en zo gaat de robot 1,04 m naar rechts en 0,78 m omhoog, naar (2,04; 1,28), op 1,2 m van de persoon.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_design():
    mo.md(r"""
    ### Oefening 4. Het uiterlijk van een robot
    """)
    return


@app.cell(hide_code=True)
def choice_design_cell():
    choice_design = L.choice(
        "design",
        question="Een robot rijdt de hele dag door een ziekenhuisgang, tussen patiënten en bezoekers. Welk ontwerp past bij het advies van Mori?",
        options={
            "right": "Duidelijk een machine, met een simpele, vriendelijke vorm",
            "skin": "Bijna menselijk, met huid, haren en een bewegend gezicht",
            "any": "Elke vorm, want mensen letten na een dag niet meer op het uiterlijk",
        },
        correct="right",
        why={
            "right": "Mori raadde ontwerpers aan op de eerste heuvel te mikken: een robot om sympathiek te vinden, met een uiterlijk passend bij wat de robot is. Een gezicht met bijna menselijke bewegingen loopt het risico van de vallei, en beweging maakt de vallei dieper. In de gang houdt de robot ook afstand, en draait de robot zich naar de persoon bij een gesprek.",
            "skin": "Waar op de kromme van Mori komt een robot terecht met een bijna, maar net niet, menselijk uiterlijk?",
            "any": "Schreef Mori dat uiterlijk er niet meer toe doet, of dat sommige uiterlijken mensen onrustig maken?",
        },
    )
    choice_design
    return (choice_design,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Hall gaf de studie van afstanden tussen mensen in 1963 de naam proxemics, in teksten zoals een stuk in het tijdschrift American Anthropologist over een manier om de afstand en de hoek tussen twee mensen op te schrijven, en beschreef de vier zones in het boek The Hidden Dimension uit 1966. Masahiro Mori schreef het essay over de uncanny valley in 1970, in het Japanse tijdschrift Energy; een Engelse vertaling verscheen in 2012. De eerste conferentie over human-robot interaction (HRI) was in maart 2006 in Salt Lake City, met ongeveer 150 mensen. In dat jaar bouwde het lab van Hiroshi Ishiguro de Geminoid HI-1, een androïde naar het evenbeeld van Ishiguro. Op 5 juni 2014 presenteerde SoftBank Pepper, een robot met een rond hoofd en een scherm op de borst, duidelijk een machine; de productie stopte in 2020.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robot uit [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) rijdt en draait met twee wielen; tussen mensen houdt de robot ook afstand en kijkt de robot naar de bedoelde persoon, met de koers van `np.arctan2`. De robots uit [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl) hebben bewust een menselijke vorm, en de uncanny valley is een reden om voorzichtig te zijn met een gezicht. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Veilig naast een robot werken: snelheid, afstand en kracht*, reken je uit hoe ver een robot nodig heeft om op tijd te stoppen als een persoon dichtbij komt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_design, result_approach, result_facing, result_zone):
    L.wrap_up(result_zone, result_facing, result_approach, choice_design)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
