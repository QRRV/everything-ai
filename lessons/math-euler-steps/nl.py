# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les math-euler-steps. Route: course/route/lessen/robotica.yaml. Checks, figuren en de slider: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("math-euler-steps", "nl")
    C = L.checks   # de koffie, cooling en euler van de course, de figuren en de slider over de tijdstap


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Drie korte vragen over [De afgeleide als helling](/course/open/math-slope?lang=nl) en [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_slope():
    quick_slope = L.choice(
        "quick-slope",
        question="De temperatuur van een kopje zakt in 2 minuten van 60 °C naar 56 °C. Wat is de helling over deze 2 minuten, in °C per minuut?",
        options={
            "right": "−2",
            "drop": "−4, de hele daling van de temperatuur",
            "positive": "2, want een helling zegt hoeveel iets verandert",
        },
        correct="right",
        why={
            "right": "De verandering is 56 − 60 = −4 °C, gedeeld door de 2 minuten: −2 °C per minuut. De helling is negatief, want de temperatuur daalt.",
            "drop": "−4 °C is de hele verandering, en een helling deelt de verandering door de tijd: in hoeveel minuten zakte de temperatuur? Zie [De afgeleide als helling](/course/open/math-slope?lang=nl).",
            "positive": "De temperatuur daalt, en een helling houdt dat teken: is de verandering 56 − 60 positief of negatief? Zie [De afgeleide als helling](/course/open/math-slope?lang=nl).",
        },
    )
    quick_slope
    return (quick_slope,)


@app.cell(hide_code=True)
def quick_check_derivative():
    quick_derivative = L.choice(
        "quick-derivative",
        question="Wat zegt de afgeleide van een kromme in één punt?",
        options={
            "right": "Hoe steil de kromme daar is",
            "value": "Hoe hoog de kromme daar is",
            "total": "Hoeveel de kromme in totaal gestegen is, vanaf het begin tot dat punt",
        },
        correct="right",
        why={
            "right": "De afgeleide is de helling van de kromme in dat punt: hoe snel de kromme daar stijgt of daalt, per stap langs de as.",
            "value": "De hoogte van de kromme is de waarde van de functie zelf; de afgeleide zegt hoe de functie daar verandert. Hoe snel stijgt of daalt de kromme daar? Zie [De afgeleide als helling](/course/open/math-slope?lang=nl).",
            "total": "De stijging vanaf het begin is het verschil van twee waarden, en de afgeleide kijkt naar één punt en de punten vlak ernaast: wat meet de afgeleide daar? Zie [De afgeleide als helling](/course/open/math-slope?lang=nl).",
        },
    )
    quick_derivative
    return (quick_derivative,)


@app.cell(hide_code=True)
def quick_check_exp():
    quick_exp = L.choice(
        "quick-exp",
        question="Wat geeft `np.exp(-0.1 * np.arange(3))`, afgerond op drie decimalen?",
        options={
            "right": "`[1, 0.905, 0.819]`",
            "powers": "`[0, -0.1, -0.2]`",
            "tenth": "`[1, 0.9, 0.8]`, elke keer een tiende minder",
        },
        correct="right",
        why={
            "right": "`np.arange(3)` is 0, 1 en 2, en het resultaat is e tot de macht 0, −0,1 en −0,2: 1, 0,905 en 0,819, elke waarde 0,905 keer de vorige.",
            "powers": "Dat zijn de machten zelf, en `np.exp` verheft e tot elke macht: wat is e tot de macht 0? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "tenth": "Bijna, maar e tot de macht −0,1 is 0,905, iets meer dan 0,9, en elke volgende waarde is 0,905 keer de vorige: wat doet een macht van e? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
        },
    )
    quick_exp
    return (quick_exp,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een kop koffie koelt af, bacteriën groeien, een robot rijdt, een veer trekt terug: vaak weet je hoe snel iets verandert, en niet waar het straks is. De snelheid van een auto zegt waar de auto een moment later is; koffie koelt sneller af naarmate het kopje heter is. Natuurkundige simulaties, weersverwachtingen, computerspellen en de software van elke bewegende robot berekenen de toekomst uit zo'n regel, in kleine stapjes, vele keren per seconde. De methode is steeds hetzelfde: zet vanuit wat je nu weet een kleine stap in de richting van de regel, en kijk opnieuw.

    **Een voorbeeld uit het dagelijks leven.** Je auto rijdt 72 km/u, dat is 20 m per seconde. Waar ben je over 3 seconden? Ongeveer 60 m verder: de snelheid van nu keer een korte tijd. Dat is één stap van de methode uit deze les.
    """)
    return


@app.cell(hide_code=True)
def predict_cooling():
    guess_cooling = L.guess(
        "how-warm",
        question="Een kop koffie van 90 °C staat in een kamer van 20 °C. Op dit moment koelt de koffie 7 °C per minuut af. Hoe warm is de koffie na 10 minuten?",
        options={
            "line": "20 °C: 7 °C per minuut, 10 minuten lang, haalt er 70 °C af",
            "right": "Ongeveer 46 °C",
            "warm": "Ongeveer 83 °C",
        },
        reveal="**Ongeveer 46 °C.** De 7 °C per minuut geldt bij 90 °C. De koffie koelt af met 0,1 keer het verschil met de kamer: bij 60 °C is dat 4 °C per minuut, bij 30 °C 1 °C per minuut. Hoe dichter bij de kamer, hoe langzamer het afkoelen gaat: na 10 minuten is het kopje 45,75 °C, en het komt nooit helemaal op 20 °C. Een differentiaalvergelijking is een regel voor hoe snel iets verandert, vanuit wat het nu is.",
    )
    guess_cooling
    return (guess_cooling,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een **differentiaalvergelijking** zegt hoe snel een grootheid verandert, vanuit wat de grootheid nu is. Voor de koffie, met T de temperatuur in °C en t de tijd in minuten:

        ```
        dT/dt = −0,1 · (T − 20)
        ```

        dT/dt is de afgeleide van T naar de tijd, zoals in [De afgeleide als helling](/course/open/math-slope?lang=nl): de helling van de kromme van de temperatuur, in °C per minuut. De vergelijking geeft T niet zelf, alleen de helling bij elke temperatuur: bij 90 °C is de helling −7, bij 20 °C is de helling 0, en onder 20 °C is de helling positief, zodat een koud drankje opwarmt. De vergelijking oplossen betekent de kromme T(t) vinden met overal deze helling, met 90 °C bij t = 0 als begin.

        Voor deze vergelijking is de kromme precies bekend: T(t) = 20 + 70 · e^(−0,1 · t), met e tot een macht uit [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl). Bij t = 0 geeft de formule 20 + 70 = 90; de kromme daalt eerst snel, dan steeds langzamer, en komt zo dicht bij 20 als je wilt zonder 20 te halen. De meeste differentiaalvergelijkingen hebben geen formule als deze, bijvoorbeeld de vergelijkingen van een rijdende en draaiende robot. Een computer lost zulke vergelijkingen dan in stappen op.

        De **methode van Euler** lost een differentiaalvergelijking op in stappen. Kies een kleine **tijdstap** dt, hier in minuten. Bereken vanuit de waarde van nu de helling met de vergelijking, en ga dt lang langs deze helling, alsof de helling gelijk blijft:

        ```
        T_nieuw = T + helling · dt
        ```

        Doe daarna hetzelfde vanuit de nieuwe waarde. Elke stap volgt een rechte lijn met de helling bij het begin van de stap, en kijkt daarna opnieuw naar de helling. In de figuur stappen van 5 minuten: de eerste gaat van 90 °C met −7 °C per minuut, 5 minuten lang, naar 55 °C. Bij 55 °C is de helling −3,5, en de volgende stap gaat naar 37,5 °C.
        """),
        L.watch_out("De tijdstap en de snelheid hebben dezelfde tijdseenheid nodig. De koffie koelt per minuut af met 0,1 keer het verschil, en `dt` staat dan in minuten: een stap van 30 seconden is `dt = 0.5`, niet `dt = 30`."),
    ])
    return


@app.cell(hide_code=True)
def figure_steps():
    mo.Html(C.steps_html(L.lang))
    return


@app.cell(hide_code=True)
def text_sizes():
    mo.md(r"""
    **Kleine en grote stappen.** Elke stap gaat langs een rechte lijn terwijl de echte kromme buigt, en de stappen eindigen daardoor een beetje ernaast, hier onder de kromme. Met kleinere stappen wordt de fout kleiner: na 10 minuten geven stappen van 1 minuut 44,41 °C, stappen van een halve minuut 45,09 °C en stappen van een tiende minuut 45,62 °C, tegen exact 45,75 °C. Halve stap, ongeveer halve fout, en tien keer zoveel stappen voor een tiende van de fout: meer werk. Te grote stappen schieten door. Met dt = 15 minuten gaat de eerste stap van 90 °C met −7 °C per minuut naar 90 − 105 = −15 °C, kouder dan de kamer, en de volgende stap warmt de koffie weer op.

    Beweeg de slider om de tijdstap dt te kiezen, van een halve minuut tot 25 minuten. De grafiek toont de koffie over een uur: gestreept de exacte kromme, doorgetrokken de stappen van Euler, met de kamer van 20 °C als dunne lijn. Daaronder: wat de stappen doen.
    """)
    return


@app.cell(hide_code=True)
def explore_dt_cell():
    explore_dt = L.explore("dt", "dt in minuten", lambda v: C.steps_frame(v, L.lang), start=2, values=list(C.DTS),
                           role="", task="Beweeg de slider van 0,5 tot 25 minuten. Bij welke tijdstap komen de stappen voor het eerst onder 20 °C, en bij welke lopen de stappen weg?")
    explore_dt
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Tot 10 minuten zakken de stappen naar 20 °C, net als de koffie, verder onder de kromme naarmate de stap groter is. Bij precies 10 minuten landt de eerste stap op 20 °C: −7 °C per minuut, 10 minuten lang. Tussen 10 en 20 minuten schieten de stappen door en slingeren terug, elke keer een beetje minder; bij 20 minuten slingeren de stappen eeuwig tussen 90 °C en −50 °C, en daarboven is elke slinger groter dan de vorige. Elke stap vermenigvuldigt het verschil met de kamer met 1 − 0,1 · dt: bij dt = 15 is dat −0,5, bij dt = 25 is het −1,5, en een factor onder −1 laat de stappen weglopen. Echte solvers houden de stap klein genoeg, of halveren dt en kijken of de uitkomst dan nog verandert.
    """)
    return


@app.cell(hide_code=True)
def text_kinds():
    mo.md(r"""
    **Eén loop voor elke vergelijking.** Het maakt de stappen niet uit wat de vergelijking zegt. Bacteriën groeien per uur met 0,5 keer het aantal: dP/dt = 0,5 · P. Hoe meer bacteriën, hoe sneller de groei. Een medicijn verdwijnt uit het bloed met 0,2 keer de hoeveelheid per uur, dM/dt = −0,2 · M: hoe minder er over is, hoe langzamer het gaat. De koffie wordt naar een doel getrokken, de kamer. In code is elk van de drie een functie met de snelheid van verandering bij een waarde, en één loop zet de stappen voor alle drie: `value = value + rate(value) * dt`. Een functie is ook een waarde: `euler(cooling, 90.0, 2.0, 5)` geeft de functie `cooling` zelf aan `euler`, zonder haakjes, en `euler` roept de functie aan als `rate(value)`. Hieronder elk van de drie in stappen van Euler naast de exacte kromme: ook bij groei blijven de stappen onder de kromme, want elke stap houdt de snelheid van het begin, terwijl de echte snelheid tijdens de stap stijgt.
    """)
    return


@app.cell(hide_code=True)
def figure_kinds():
    mo.Html(C.kinds_html(L.lang))
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord of teken | Wat het betekent | In code |
    |---|---|---|
    | **differentiaalvergelijking** | een regel voor hoe snel een grootheid verandert, vanuit wat de grootheid nu is, zoals dT/dt = −0,1 · (T − 20) | `cooling(T)` |
    | **methode van Euler** | een differentiaalvergelijking in stappen oplossen: ga vanuit de waarde van nu één tijdstap langs de helling, en kijk dan opnieuw | `value = value + rate(value) * dt` |
    | **tijdstap** | hoe lang één stap van de methode van Euler duurt, in de tijdseenheid van de snelheid | `dt` |
    | dT/dt | de afgeleide van T naar de tijd: hoe snel T verandert, per tijdseenheid | `cooling(T)` |
    | e^(−0,1 · t) | e tot de macht −0,1 keer t: krimpt naar 0 als t groeit | `np.exp(-0.1 * t)` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een differentiaalvergelijking oplossen met de methode van Euler:

    1. Schrijf de vergelijking als een functie `rate(value)` met de snelheid van verandering bij deze waarde.
    2. Kies een beginwaarde en een tijdstap `dt`, in dezelfde tijdseenheid als de snelheid.
    3. Herhaal: `value = value + rate(value) * dt`, en bewaar elke waarde in een lijst. Na n stappen is de tijd n · dt.
    4. Halveer `dt` en los opnieuw op: verandert de uitkomst nauwelijks, dan is de stap klein genoeg.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De koffie in stappen van 2 minuten, vijf stappen: 10 minuten. De cel bewaart elke waarde in een lijst, en berekent daarna de exacte kromme op dezelfde tijden in één keer, met `np.arange` en `np.exp` op een hele array. Voer de cel uit.
    """)
    return


@app.cell
def example_coffee():
    import numpy as np


    # de koffie: hoe snel de koffie afkoelt bij temperatuur T, in graden per minuut
    def _cooling(T):
        return -0.1 * (T - 20.0)


    # 1. stappen van Euler van 2 minuten vanaf 90 graden, vijf stuks: 10 minuten
    _dt = 2.0
    _T = 90.0
    _steps = [_T]
    for _i in range(5):
        _T = _T + _cooling(_T) * _dt
        _steps.append(_T)

    # 2. de exacte kromme op dezelfde tijden, voor de hele array in één keer
    _t = np.arange(0, 11, 2)
    _exact = 20 + 70 * np.exp(-0.1 * _t)

    print(_t)
    print(np.round(_steps, 2))
    print(np.round(_exact, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De stappen gaan 90; 76; 64,8; 55,84; 48,67 en 42,94: elke stap houdt 0,8 keer het verschil met de kamer over, eerst 70, dan 56, dan 44,8, enzovoort. De exacte kromme zit na 2 minuten op 77,31 en na 10 minuten op 45,75. De stappen blijven eronder, 2,81 °C na 10 minuten, want elke stap houdt de helling van het begin, terwijl het echte afkoelen tijdens de stap trager wordt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cooling():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De koffie als functie

        `cooling(T)` moet geven hoe snel de koffie afkoelt bij temperatuur `T`, in graden per minuut: de differentiaalvergelijking dT/dt = −0,1 · (T − 20) in Python. Vervang de `...`. De check roept `cooling(90.0)` aan, met −7 als goede uitkomst, en probeert vijf andere temperaturen, waaronder de kamer en een drankje kouder dan de kamer.
        """),
        L.task("Laat `cooling` −0,1 keer het verschil tussen `T` en 20 °C geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cooling():
    box_cooling = L.code_box("cooling", lines=4)
    box_cooling
    return (box_cooling,)


@app.cell(hide_code=True)
def check_cooling(box_cooling):
    result_cooling = L.check("cooling", box_cooling.value)
    result_cooling
    return (result_cooling,)


@app.cell(hide_code=True)
def hints_cooling():
    L.hints(
        "cooling",
        [
            "De vergelijking zegt het al: −0,1 keer (T − 20). Welk deel heeft haakjes nodig?",
            "Bij 90 °C is het verschil met de kamer 70, en −0,1 keer 70 is −7. Bij 20 °C is het verschil 0.",
            "`return -0.1 * (T - ___)`",
        ],
        why="`-0.1 * (T - 20.0)` is de differentiaalvergelijking zelf: door de haakjes trekt Python eerst af, en door het minteken koelt koffie af zolang de koffie warmer is dan de kamer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_euler():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De methode van Euler

        `euler(rate, start, dt, steps)` moet vanaf `start` een aantal van `steps` stappen van Euler zetten, elk `dt` lang, en een lijst teruggeven met `start` en de waarde na elke stap: `steps + 1` waarden. `rate` is een functie, zoals `cooling`. Vervang de twee keer `...`: de nieuwe `value`, en wat `values` bewaart. De `cooling`, `growth` en `decay` van de course staan klaar om te proberen. De check roept `euler(cooling, 90.0, 2.0, 5)` aan, het uitgewerkte voorbeeld, en probeert zes andere gevallen, waaronder `growth`, `decay`, doorschietende stappen en helemaal geen stappen.
        """),
        L.task("Laat elke stap `rate(value) * dt` bij `value` optellen, en bewaar de nieuwe waarde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_euler():
    box_euler = L.code_box("euler", lines=9)
    box_euler
    return (box_euler,)


@app.cell(hide_code=True)
def check_euler(box_euler):
    result_euler = L.check("euler", box_euler.value)
    result_euler
    return (result_euler,)


@app.cell(hide_code=True)
def hints_euler():
    L.hints(
        "euler",
        [
            "Stap 3 van het recept. In het uitgewerkte voorbeeld staat `_T = _T + _cooling(_T) * _dt`: hoe heten `_T`, `_cooling` en `_dt` hier?",
            "`rate(value)` is de helling bij de waarde van nu, en `dt` hoe lang de stap duurt. Na de stap bevat `value` de nieuwe waarde: de waarde voor de lijst.",
            "`value = value + rate(value) * ___` en `values.append(___)`",
        ],
        why="`value + rate(value) * dt` gaat één tijdstap langs de helling bij de waarde van nu, en `values.append(value)` bewaart de nieuwe waarde: de lijst bevat `start` en één waarde per stap.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_error():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Kleinere stappen, kleinere fout

        `error_after(dt)` moet geven hoe ver stappen van Euler van `dt` minuten na 10 minuten onder de exacte kromme eindigen. De course zet `euler` en `cooling` voor je klaar, met dezelfde uitkomsten als de jouwe. Vervang de twee keer `...`: `steps` is het aantal stappen van `dt` minuten in 10 minuten, als geheel getal met `round`, en `exact_end` is 20 + 70 · e^(−0,1 · 10), met `np.exp`. `euler_end` staat er al: de laatste waarde van de stappen, met `[-1]`. De check roept `error_after(1.0)` aan, met ongeveer 1,34 als goede uitkomst, en probeert zes andere tijdstappen, van 0,1 tot 10 minuten.
        """),
        L.task("Tel de stappen in 10 minuten, bereken de exacte waarde na 10 minuten, en geef het verschil terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_error():
    box_error = L.code_box("error-after", lines=8)
    box_error
    return (box_error,)


@app.cell(hide_code=True)
def check_error(box_error):
    result_error = L.check("error-after", box_error.value)
    result_error
    return (result_error,)


@app.cell(hide_code=True)
def hints_error():
    L.hints(
        "error-after",
        [
            "10 minuten in stappen van 2 minuten is 5 stappen; in stappen van een halve minuut 20. Hoe reken je zulke aantallen uit met 10 en `dt`?",
            "`10 / dt` geeft een float, zoals `20.0`, en `range` heeft een geheel getal nodig: `round(10 / dt)` geeft `20`. De exacte kromme bij t = 10 is `20 + 70 * np.exp(-0.1 * 10)`.",
            "`steps = round(10 / ___)` en `exact_end = 20 + 70 * np.exp(-0.1 * ___)`",
        ],
        why="`round(10 / dt)` stappen van `dt` minuten duren samen 10 minuten, en `20 + 70 * np.exp(-0.1 * 10)` is de exacte 45,75 °C op dat moment: het verschil is hoe ver de stappen onder de kromme eindigen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_big():
    mo.md(r"""
    ### Oefening 4. Een te grote stap
    """)
    return


@app.cell(hide_code=True)
def choice_big_cell():
    choice_big = L.choice(
        "too-big",
        question="Dezelfde koffie, vanaf 90 °C, in stappen van Euler van 25 minuten. Wat doen de stappen?",
        options={
            "right": "De stappen slingeren om 20 °C, elke stap verder weg",
            "land": "Na één stap zitten de stappen op 20 °C, en blijven daar",
            "follow": "De stappen volgen de exacte kromme, alleen met minder punten onderweg",
        },
        correct="right",
        why={
            "right": "Elke stap vermenigvuldigt het verschil met de kamer met 1 − 0,1 · 25 = −1,5: van 90 °C naar −85 °C, dan naar 177,5 °C. Elke slinger is 1,5 keer de vorige, en de stappen lopen weg.",
            "land": "Dat gebeurt bij stappen van precies 10 minuten, waar 1 − 0,1 · 10 = 0. Bij 25 minuten gaat de eerste stap 25 minuten lang met −7 °C per minuut: waar eindigt de eerste stap?",
            "follow": "Een stap houdt de helling van het begin de hele stap vast, en bij 90 °C is dat −7 °C per minuut: waar is de koffie na 25 minuten zo?",
        },
    )
    choice_big
    return (choice_big,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1701 publiceerde Isaac Newton zonder naam een kort stuk in de *Philosophical Transactions* van de Royal Society, over hoe hete dingen afkoelen: een heet ding geeft warmte af naar verhouding van hoeveel warmer het is dan de lucht eromheen. De koffie uit deze les volgt deze afkoelingswet. Leonhard Euler beschreef de methode van kleine stappen in *Institutiones calculi integralis* (1768), een boek over het oplossen van vergelijkingen van verandering. Rond 1900 vonden Carl Runge en Martin Kutta manieren om binnen één stap meerdere keren naar de helling te kijken; zulke stappen volgen de kromme veel beter met hetzelfde aantal stappen. Runge-Kutta-methoden horen nog steeds bij de solvers van simulators.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De helling uit [De afgeleide als helling](/course/open/math-slope?lang=nl) is nu een regel: een differentiaalvergelijking geeft de helling bij elke waarde, en de methode van Euler volgt de regel stap voor stap, langs een rechte lijn met de helling bij het begin van elke stap. De exacte kromme van de koffie is e tot een macht, zoals in [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl). Stappen van 1 minuut houden elke minuut 0,9 keer het verschil met de kamer over, en de exacte kromme e^(−0,1) ≈ 0,905: dat kleine verschil is de hele fout. In het domein *Robotica en embodied AI* gaan de plek van een robot en de richting van de voorkant met zulke stappen vooruit, vele keren per seconde. In de volgende les tel je op hoeveel onafhankelijke manieren een robot kan bewegen: *Op hoeveel manieren kan het bewegen? Vrijheidsgraden*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_big, result_cooling, result_error, result_euler):
    L.wrap_up(result_cooling, result_euler, result_error, choice_big)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
