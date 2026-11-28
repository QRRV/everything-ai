# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson num-integers-floats. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("num-integers-floats", "nl")
    C = L.checks   # de bits van een float32, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl) en [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_log():
    quick_log = L.choice(
        "quick-log",
        question="Wat geeft `np.log2(8)`?",
        options={
            "right": "`3.0`, want `2 ** 3` is 8",
            "half": "`4.0`, want 8 / 2 is 4",
            "power": "`256.0`, want `2 ** 8` is 256",
            "e": "`2.08`, de log van 8 met grondtal e, wat elke log geeft",
        },
        correct="right",
        why={
            "right": "`np.log2` vraagt welke exponent van 2 het getal geeft: 2 × 2 × 2 = 8. In deze les zegt zo'n exponent van 2 hoe een float een getal bewaart.",
            "half": "8 één keer halveren geeft 4, terwijl de log vraagt hoe vaak je 2 met zichzelf vermenigvuldigt om 8 te krijgen. Hoe vaak is dat? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "power": "`2 ** 8` verheft 2 tot de macht 8: precies andersom. Welke exponent van 2 geeft 8? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "e": "De log met grondtal e is `np.log`; `np.log2` heeft grondtal 2. Welke exponent van 2 geeft 8? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
        },
    )
    quick_log
    return (quick_log,)


@app.cell(hide_code=True)
def quick_check_dtype():
    quick_dtype = L.choice(
        "quick-dtype",
        question="Wat is de dtype van `np.array([1, 2, 3.5])`?",
        options={
            "int": "`int64`, want de meeste getallen zijn geheel",
            "right": "`float64`, want één getal is een float",
            "mixed": "`int64` voor 1 en 2, en `float64` voor 3,5: elk getal houdt een eigen type",
            "text": "`str`, want de getallen verschillen",
        },
        correct="right",
        why={
            "right": "Alle getallen van een array delen één type, en één float maakt van alle getallen floats. De 64 zegt hoeveel bits elk getal inneemt: deze les laat zien wat de bits bevatten.",
            "int": "De meeste getallen zijn geheel, op één getal na. Kan een array getallen van twee types bevatten? Zie [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).",
            "mixed": "Een array heeft één dtype voor alle getallen. Welk type kan 1, 2 en 3,5 samen bevatten? Zie [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).",
            "text": "Getallen van verschillende grootte blijven getallen. Welk getaltype kan alle drie bevatten? Zie [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).",
        },
    )
    quick_dtype
    return (quick_dtype,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Alles in een computer bestaat uit bits: nullen en enen. Een getal krijgt er een vast aantal van, vaak 32 of 64, en dat heeft twee gevolgen. Een integer heeft een grootste waarde, en een berekening daar voorbij geeft een fout antwoord, vaak zonder waarschuwing. Een getal met cijfers achter de komma, zoals 0,1, wordt bijna nooit precies bewaard: de computer bewaart het dichtstbijzijnde getal dat de bits kunnen maken.

    Op 4 juni 1996 brak de eerste Ariane 5-raket ongeveer 40 seconden na de lancering uit elkaar. De besturingssoftware zette een float van 64 bits, een waarde op basis van de horizontale snelheid van de raket, om in een integer van 16 bits. De waarde was groter dan 32.767, het grootste getal dat zo'n integer kan bevatten; de omzetting mislukte, en de besturing stopte. Latere lessen bewaren de getallen van een model in 32, 16 of zelfs 4 bits: de manier van bewaren bepaalt dan hoe groot een model kan zijn, en hoe ver de uitkomsten ernaast kunnen zitten.

    **Een voorbeeld uit het dagelijks leven.** De kilometerteller van een oude auto heeft zes cijfers. Na 999.999 kilometer staat er weer 000000: er is geen plek voor een zevende cijfer. Een rekenmachine met acht cijfers toont 1 ÷ 3 als 0,3333333, en keer 3 geeft dat 0,9999999, geen 1. Een computer doet allebei: integers slaan om, en de cijfers achter de komma stoppen na een vast aantal, in grondtal 2.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="Een float32 is een float van 32 bits. Je begint bij 0 en telt er 1 bij op, steeds weer, elke keer in float32. Waar loopt het tellen vast, denk je?",
        options={
            "never": "Nooit: het tellen gaat door",
            "int": "Bij 2.147.483.647, net als een integer van 32 bits",
            "right": "Bij ongeveer 17 miljoen",
            "largest": "Bij ongeveer `3.4e38`, het grootste getal dat een float32 kan bevatten, en pas daar",
        },
        reveal="**Bij 16.777.216, ongeveer 17 miljoen.** Tot daar bevat een float32 elk geheel getal. Vanaf 16.777.216 ligt de volgende float32 2 verder: 16.777.216 + 1 valt precies in het midden, en wordt weer afgerond op 16.777.216. Het tellen staat stil, zonder foutmelding. Het idee hieronder laat zien waarom.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Integers.** Een bit is een 0 of een 1. Met 8 bits zijn er 2 × 2 × … × 2 = 256 verschillende patronen, dus kan een integer van 8 bits 256 waarden aannemen. `int8` van NumPy gebruikt de patronen voor −128 tot en met 127. Het eerste bit zegt of het getal negatief is: de helft van de patronen zijn negatieve getallen, en één patroon van de andere helft is 0, dus houdt de positieve kant één eerder op. `int16`, `int32` en `int64` werken net zo met 16, 32 en 64 bits. Een uitkomst voorbij de grootste waarde is een **integer overflow**: NumPy springt dan om naar de andere kant, zonder foutmelding, zodat 127 + 1 in `int8` −128 geeft. De eigen `int` van Python groeit zo groot als nodig; de integers van NumPy niet.

        **Floats.** Een float, een getal in **floating point**, wordt bewaard zoals een getal in wetenschappelijke notatie, met machten van 2 in plaats van 10: een teken, een exponent en een **mantisse**, als ±1,mantisse × 2 tot de macht exponent. 6 is 1,5 × 2²: exponent 2, mantisse ,5. De exponent is de macht van 2 gelijk aan of onder het getal, en de mantisse bevat de cijfers achter de komma, in grondtal 2. De 1 voor de komma is er altijd, dus worden alleen de bits erachter bewaard. **IEEE 754** is de standaard die de bits vastlegt: een `float32` heeft 1 bit voor het teken, 8 bits exponent en 23 bits mantisse, en een `float64`, de eigen float van Python, heeft 1, 11 en 52.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een vast aantal cijfers.** De 23 bits mantisse van een float32 bevatten ongeveer 7 decimale cijfers, de 52 van een float64 ongeveer 16. Tussen 1 en 2 heeft een float32 2²³ stappen, dus liggen de getallen daar 2 tot de macht −23 uit elkaar, ongeveer 0,00000012. Tussen 2 en 4 bestrijkt hetzelfde aantal stappen de dubbele lengte, dus is het gat twee keer zo groot; bij elke volgende macht van 2 verdubbelt het gat weer. Een getal tussen twee floats wordt afgerond op de dichtstbijzijnde float. De fout is dan hooguit een half gat, en dus altijd ongeveer hetzelfde kleine deel van het getal zelf, hoe groot het getal ook is.

        **0,1 in bits.** 1/3 houdt in grondtal 10 nooit op: 0,3333…. In grondtal 2 houdt 0,1 ook nooit op: 0,000110011001100…, met steeds weer 1100. Een float64 kapt het getal af na 52 bits mantisse en bewaart 0,1000000000000000055511151231257827. Gehele getallen, halven, kwarten en achtsten, zoals 3, 0,5 of 0,375, passen precies, zolang er bits genoeg zijn.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **integer overflow** | | een uitkomst voorbij de grootste of onder de kleinste waarde die de bits van een integer kunnen bevatten; NumPy springt dan om naar de andere kant | `np.int8([127]) + 1` geeft `[-128]` |
        | **floating point** | | een getal bewaren als teken, exponent en mantisse: ±1,mantisse × 2 tot de macht exponent; zo'n getal is een float | `0.1`, `np.float32(0.1)` |
        | **mantisse** | | de bits achter de komma van 1,mantisse: de significante cijfers van een float | 23 bits in `float32`, 52 in `float64` |
        | **IEEE 754** | "ai-trippel-ie zeven-vijf-vier" | de standaard die bijna elke chip volgt voor floats, voor het eerst gepubliceerd in 1985 | `float32`, `float64` |
        | `np.int8`, `np.float32` | | zetten een getal of een lijst om naar NumPy-getallen van dat type; een lijst wordt een array met dat type als dtype | `np.int8([100, 120])` |
        """),
        L.watch_out("Vergelijk twee floats nooit met `==`: twee manieren om hetzelfde getal te berekenen kunnen op naburige floats uitkomen. `math.isclose(a, b)` vraagt of twee floats gelijk zijn op een heel klein verschil na."),
        L.watch_out("De 8 exponentbits van een float32 bevatten de exponent plus 127, zodat een negatieve exponent geen eigen teken nodig heeft: 01111011 is 123, en 123 − 127 = −4. De demo laat het voor elk getal zien."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te zien hoe een getal bewaard wordt, en hoe ver het ernaast kan zitten:

    1. Kies het type: een geheel getal tussen de kleinste en de grootste waarde van een integer gaat in een integer, elk ander getal in een float.
    2. Tel voor een integer van n bits de patronen: 2 tot de macht n. De helft daarvan zijn negatieve getallen; de rest is 0 en de positieve getallen.
    3. Zoek voor een float de exponent: de macht van 2 gelijk aan of onder het getal. Het getal is 1,iets keer 2 tot de macht exponent.
    4. Het gat tot de volgende float is 2 tot de macht exponent min de bits van de mantisse. Het getal wordt afgerond op de dichtstbijzijnde float, dus zit het hooguit een half gat ernaast.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    NumPy heeft een type voor elk aantal bits. De cel telt 10 op bij drie integers van 8 bits, telt 1 op bij de float32 16.777.216, en telt 0,1 en 0,2 op in de eigen float van Python. Voer de cel uit.
    """)
    return


@app.cell
def example_numpy_bits():
    import numpy as np

    _small = np.int8([100, 120, 127])       # drie integers van 8 bits: hooguit 127
    print(_small + 10)
    _big = np.float32(16_777_216)           # een float32: exponent 24, 23 bits mantisse
    print(_big + 1 == _big)                 # is de 1 er nog?
    print(0.1 + 0.2)                        # de float van Python is een float64
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    100 + 10 geeft 110. 120 + 10 zou 130 zijn, voorbij 127: het getal springt om naar −126, wat 130 − 256 is, en 127 + 10 geeft op dezelfde manier −119. `True` zegt dat 16.777.216 + 1 in float32 nog steeds 16.777.216 is: het gat is daar 2 tot de macht 24 − 23 = 2, en de 1 wordt weggerond. En `0.30000000000000004` is geen typefout: de laatste vraag van deze les is waar de 4 aan het eind vandaan komt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_range():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De grootste integer

        `int_range(bits)` krijgt het aantal bits van een integer met een teken en geeft de kleinste en de grootste waarde terug, als tuple. `lowest = -highest - 1` staat er al: de negatieve kant reikt één verder. Vervang de `...` zodat `highest` de grootste waarde is. De check roept `int_range(8)` aan: dat moet `(-128, 127)` geven.
        """),
        L.task("Maak van `highest` de grootste waarde die een integer van `bits` bits kan bevatten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_range():
    box_range = L.code_box("range", lines=5)
    box_range
    return (box_range,)


@app.cell(hide_code=True)
def check_range(box_range):
    result_range = L.check("range", box_range.value)
    result_range
    return (result_range,)


@app.cell(hide_code=True)
def hints_range():
    L.hints(
        "range",
        [
            "`highest` is de helft van de patronen van `bits` bits, min 1 voor de 0. Het eerste bit bevat het teken, dus blijven er `bits - 1` bits over voor de grootte: hoeveel patronen geven `bits - 1` bits?",
            "Met 8 bits: 7 bits voor de grootte geven 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128 patronen, en zonder de 0 is de grootste waarde 127.",
            "`    highest = ___ - 1`",
        ],
        why="`highest = 2 ** (bits - 1) - 1`: de bits na het teken geven 2 tot de macht `bits - 1` patronen, en één patroon is 0. 8 bits bevatten −128 tot en met 127, 16 bits −32.768 tot en met 32.767, 32 bits −2.147.483.648 tot en met 2.147.483.647.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het gat tussen twee floats

        `gap(x, mantissa_bits)` krijgt een getal `x` boven 0 en de bits van de mantisse van een floattype: 23 voor float32, 52 voor float64. De functie geeft het gat tussen `x` en de volgende float terug, `2 ** (exponent - mantissa_bits)`, zoals in stap 4 van het recept. Vervang de `...` zodat `exponent` de exponent van `x` is: de macht van 2 gelijk aan of onder `x`, als geheel getal. `math` en `numpy`, als `np`, zijn al geïmporteerd. De check roept `gap(16_777_216, 23)` aan: dat moet `2` geven.
        """),
        L.task("Maak van `exponent` de macht van 2 gelijk aan of onder `x`, als geheel getal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=8)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`np.log2` geeft de exponent waarmee 2 een getal maakt, vaak met een breuk. `math.floor` rondt een breuk naar beneden af op een geheel getal. `exponent` heeft allebei nodig, de ene binnen de andere.",
            "Voor 3: `np.log2(3)` is 1,58, naar beneden afgerond 1, en 2 tot de macht 1 is 2, de macht van 2 gelijk aan of onder 3. Voor 0,1: −3,32, naar beneden afgerond −4, en 2 tot de macht −4 is 0,0625.",
            "`    exponent = math.floor(___)`",
        ],
        why="`exponent = math.floor(np.log2(x))` vindt de macht van 2 gelijk aan of onder `x`. Voor 16.777.216 met 23 bits mantisse is dat 24, en het gat 2 tot de macht 1 = 2; voor 1,0 met 52 bits is het gat 2 tot de macht −52, ongeveer `2.2e-16`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_error():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe ver een float32 ernaast zit

        `float32_errors(values)` krijgt een array `values` met float64-getallen; `numpy` is geïmporteerd als `np`. `stored = np.float32(values)` bevat dezelfde getallen als float32. Vervang de `...` zodat de functie de fout van elk getal teruggeeft als deel van het getal zelf: het bewaarde getal min het getal, gedeeld door het getal. De check roept `float32_errors(np.array([0.1, 1.5, 1000.1]))` aan: dat moet ongeveer `[1.49e-08, 0, -2.44e-08]` geven.
        """),
        L.task("Laat `float32_errors` de fout van elk getal teruggeven, als deel van dat getal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_error():
    box_error = L.code_box("error", lines=7)
    box_error
    return (box_error,)


@app.cell(hide_code=True)
def check_error(box_error):
    result_error = L.check("error", box_error.value)
    result_error
    return (result_error,)


@app.cell(hide_code=True)
def hints_error():
    L.hints(
        "error",
        [
            "De fout van elk getal is `stored` min `values`, en als deel van het getal deel je dat door `values`. Arrays doen dit voor alle getallen tegelijk.",
            "Voor 0,1: de float32 bevat 0,100000001490116, dus is de fout 0,000000001490116, en gedeeld door 0,1 is dat ongeveer `1.49e-08`.",
            "`    return ___ / values`",
        ],
        why="`return (stored - values) / values` geeft de fout van elk getal als deel van het getal zelf. Voor 0,1 is dat `1.49e-08`, voor 1,5 is het 0, want een half past precies, en geen enkele fout van een float32 komt voorbij 1 deel op 16.777.216.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Een float32, bit voor bit

    De 32 bits van een float32, zoals IEEE 754 de bits indeelt: een gevuld vakje is een 1, een open vakje een 0. Eronder staat wat de bits zeggen. Kies een getal.
    """)
    return


@app.cell(hide_code=True)
def demo_number():
    L.explore("number", "getal", lambda _v: C.frame(_v, L.lang), start=0.1, values=C.DEMO_VALUES, role="",
              task="Ga van 0,1 naar 3e38: welke getallen worden precies bewaard, en welke getallen worden afgerond?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Het getal 0,5 wordt precies bewaard, net als 3, 100 en 16.777.216: halven en gehele getallen passen in de mantisse. 0,1 wordt afgerond, en 16.777.217 valt in een gat van 2 en wordt 16.777.216, met dezelfde 32 bits. Binnen één macht van 2 verandert alleen de mantisse; de exponent gaat bij elke verdubbeling één omhoog.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_sum():
    mo.md(r"""
    ### Oefening 4. Waar de 4 vandaan komt

    In het uitgewerkte voorbeeld gaf `0.1 + 0.2` de uitkomst `0.30000000000000004`, en `0.1 + 0.2 == 0.3` geeft `False`. Een float64 bewaart 0,1 als 0,1000000000000000055511, 0,2 als 0,2000000000000000111022, en 0,3 als 0,2999999999999999888978.
    """)
    return


@app.cell(hide_code=True)
def choice_sum_cell():
    choice_sum = L.choice(
        "sum",
        question="Waarom geeft `0.1 + 0.2` de uitkomst `0.30000000000000004`?",
        options={
            "bug": "Python telt floats op met een fout die NumPy niet heeft",
            "right": "0,1 en 0,2 worden allebei iets te groot bewaard, en de optelling wordt afgerond op de float net boven de float voor 0,3",
            "digits": "Een float64 bewaart slechts 4 cijfers achter de komma, en de optelling heeft er meer nodig",
            "integer": "Python telt de twee getallen eerst op als integers van 64 bits en zet de uitkomst daarna terug om naar een float, wat elke keer een 4 aan het eind toevoegt",
        },
        correct="right",
        why={
            "right": "0,1 en 0,2 zijn in float64 elk een heel klein beetje te groot, dus is de exacte optelling 0,30000000000000001665. De dichtstbijzijnde float daarbij is 0,30000000000000004441, één float boven de float voor 0,3. Vandaar de 4, en `False` bij `==`.",
            "bug": "De float64 van NumPy geeft dezelfde 0,30000000000000004: allebei volgen IEEE 754. Wat gebeurt er met 0,1 en 0,2 voordat de getallen worden opgeteld?",
            "digits": "Een float64 bewaart ongeveer 16 cijfers, en de 4 is het 17e cijfer. Wat gebeurt er met 0,1 en 0,2 bij het bewaren?",
            "integer": "Floats worden opgeteld als floats, met exponent en mantisse. Hoe worden 0,1 en 0,2 bewaard, en hoe ver zitten de getallen ernaast?",
        },
    )
    choice_sum
    return (choice_sum,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl) was de 64 in `int64` en `float64` alleen een maat; nu weet je wat er in de bits staat. En de exponent van een float is de macht van 2 uit [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl), gevonden met `np.log2`. Een model rekent altijd in floats: elke stap wordt afgerond, en een tellende integer kan een overflow geven. De volgende les is *Hoeveel bits per getal: van FP32 tot INT4*: wat een model wint, en inlevert, als de getallen minder bits krijgen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_sum, result_error, result_gap, result_range):
    L.wrap_up(result_range, result_gap, result_error, choice_sum)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
