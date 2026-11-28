# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-bits-per-number. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-bits-per-number", "nl")
    C = L.checks   # de formaten, het MLP van de course, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Hoe een computer een getal bewaart: integers en floats](/course/open/num-integers-floats?lang=nl) en [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mantissa():
    quick_mantissa = L.choice(
        "quick-mantissa",
        question="Een float32 heeft 8 exponentbits en 23 bits voor de mantisse. Wat bepalen de 23 bits van de mantisse?",
        options={
            "right": "Hoe dicht twee naburige float32-getallen bij elkaar liggen",
            "largest": "Hoe groot een float32 kan worden",
            "sign": "Of een float32 negatief of positief is",
            "count": "Hoeveel float32-getallen tegelijk in het geheugen van een GPU passen",
        },
        correct="right",
        why={
            "right": "De mantisse bevat de cijfers achter de komma: 23 bits geven tussen 1 en 2 stappen van 1 deel op 8,4 miljoen, ongeveer 7 cijfers. In deze les nemen formaten met minder bits voor de mantisse grotere stappen.",
            "largest": "Hoe groot een float kan worden hangt af van de hoogste macht van 2 in het formaat. Welk deel van de bits bevat de macht? Zie [Hoe een computer een getal bewaart: integers en floats](/course/open/num-integers-floats?lang=nl).",
            "sign": "Eén bit van de 32 bevat het teken. Wat bevatten de 23 bits na de exponent? Zie [Hoe een computer een getal bewaart: integers en floats](/course/open/num-integers-floats?lang=nl).",
            "count": "Hoeveel getallen er passen hangt af van het geheugen en van de bytes per getal, 4 voor elke float32. Wat bepalen de 23 bits binnen één getal? Zie [Hoe een computer een getal bewaart: integers en floats](/course/open/num-integers-floats?lang=nl).",
        },
    )
    quick_mantissa
    return (quick_mantissa,)


@app.cell(hide_code=True)
def quick_check_read():
    quick_read = L.choice(
        "quick-read",
        question="Een model van 16 GB uit het HBM van een H100 lezen duurt ongeveer 4,8 ms. Bewaard in de helft van de bytes: hoe lang duurt het lezen dan?",
        options={
            "same": "Nog steeds 4,8 ms: de bandbreedte blijft gelijk",
            "right": "Ongeveer 2,4 ms: de helft van de bytes kost de helft van de tijd",
            "double": "Ongeveer 9,6 ms, want elk getal moet worden uitgepakt",
            "quarter": "Ongeveer 1,2 ms, een kwart: de bytes halveren, en het HBM leest twee keer zo snel",
        },
        correct="right",
        why={
            "right": "De leestijd is het aantal bytes gedeeld door de bandbreedte: 8 GB bij 3,35 TB/s is ongeveer 2,4 ms. Minder bits per getal maken een model sneller te lezen, niet alleen kleiner.",
            "same": "De bandbreedte blijft 3,35 TB/s, terwijl het aantal bytes halveert. Wat is 8 GB gedeeld door 3,35 TB/s? Zie [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl).",
            "double": "Het uitpakken gebeurt dicht bij de cores, en het lezen uit het HBM kost de tijd. Hoe lang duurt de helft van de bytes? Zie [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl).",
            "quarter": "Het HBM leest met dezelfde 3,35 TB/s, wat het formaat ook is. Hoe lang duurt de helft van de bytes dan? Zie [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl).",
        },
    )
    quick_read
    return (quick_read,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De getallen van een model nemen geheugen in, en het lezen kost tijd. Een model van 8 miljard parameters neemt in FP32, 4 bytes per getal, 32 GB in: meer dan de meeste GPU's hebben. Met 16 bits per getal is het 16 GB, met 4 bits 4 GB, klein genoeg voor een laptop. En in [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl) kostte de helft van de bytes de helft van de leestijd. Minder bits maken een model dus tegelijk kleiner en sneller. De prijs: elk getal wordt grover afgerond, en een getal boven het grootste getal van een formaat past niet meer. Deze les weegt de prijs op een echt model: het MLP van [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).

    **Een voorbeeld uit het dagelijks leven.** Een weerbericht zegt 21 graden, niet 21,37: om een jas te kiezen zijn twee cijfers genoeg, en het weerbericht leest sneller. Een thermometer tot 50 graden is prima voor het weer, maar nutteloos in een oven. Een getalformaat maakt allebei de keuzes: hoeveel cijfers een getal houdt, en hoe ver de getallen reiken.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="Het MLP van de course voor de handgeschreven cijfers leest 929 van de 1.000 testcijfers goed, met elke weight in FP32. Daarna wordt elke weight in 4 bits bewaard in plaats van 32. Hoeveel testcijfers leest het MLP nu goed, denk je?",
        options={
            "chance": "Ongeveer 100: niet beter dan gokken",
            "half": "Ongeveer 500: de helft van de patronen gaat verloren",
            "right": "Nog steeds ongeveer 925",
            "more": "Meer dan 929: afronden haalt ruis uit de weights, dus wordt het MLP beter",
        },
        reveal="**926, drie minder dan in FP32.** Een achtste van het geheugen kost 3 van de 1.000 cijfers. Het idee hieronder laat zien hoe 4 bits überhaupt een weight kunnen bevatten: als een geheel getal van −7 tot 7, keer één schaal voor de hele layer.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee dingen die een formaat bepaalt.** Een float verdeelt de bits over een teken, een exponent en een mantisse, zoals in [Hoe een computer een getal bewaart: integers en floats](/course/open/num-integers-floats?lang=nl). De exponentbits bepalen het **bereik**: hoe groot en hoe klein een getal kan worden en nog passen. De bits van de mantisse bepalen de **numerieke precisie**: hoe dicht twee naburige getallen bij elkaar liggen, en zo hoeveel cijfers een getal houdt. Een formaat met minder bits moet iets van het een of het ander opgeven.

        **Vier float-formaten.** **FP32** is de float32 die je kent: 1 tekenbit, 8 exponentbits en 23 bits voor de mantisse, ongeveer 7 cijfers, tot 3,4 × 10<sup>38</sup>. PyTorch gebruikt FP32 tenzij je een ander formaat kiest. **FP16** heeft 1, 5 en 10 bits: ongeveer 3 cijfers, terwijl de 5 exponentbits stoppen bij 65.504. Zo past 300 × 300 niet meer, en een heel klein getal zoals 1e-8 wordt 0. **BF16**, de brain float van Google Brain, houdt de 8 exponentbits van FP32 en zo ook het bereik, met slechts 7 bits voor de mantisse: ongeveer 2 cijfers. Grote modellen worden meestal in BF16 getraind. **TF32** heeft 1, 8 en 10 bits: GPU's van NVIDIA sinds de A100 (2020) gebruiken TF32 binnen een matrixvermenigvuldiging van tensors in FP32, met het bereik van FP32 en de stappen van FP16, terwijl de tensors in het geheugen FP32 blijven.

        **Gehele getallen met een schaal.** **INT8** en **INT4** bewaren helemaal geen exponent. Elke weight van een layer wordt een geheel getal, van −127 tot 127 in INT8 of van −7 tot 7 in INT4, en de layer houdt één **schaal**, één float: de weight is ongeveer dat gehele getal keer de schaal. De schaal wordt zo gekozen dat de weight met de grootste afstand tot 0 op 127 of 7 uitkomt; elke andere weight wordt gedeeld door de schaal en afgerond op het dichtstbijzijnde gehele getal. Weights zo omzetten in kleine gehele getallen heet quantization; een latere les gaat erop in. Twee getallen in INT4 passen in één byte.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat het MLP inneemt.** Het MLP heeft 50.890 getallen: 50.816 weights en 74 biases. In FP32 nemen de getallen 203,6 KB in, in BF16 of FP16 101,8 KB. In INT8 nemen de weights 50,8 KB in, en met de biases en de twee schalen in FP32 neemt het MLP 51,1 KB in; in INT4 25,7 KB, een achtste.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **bereik** | | hoe groot en hoe klein een getal van een formaat kan worden; bepaald door de exponentbits | |
        | **numerieke precisie** | | hoe dicht twee naburige getallen van een formaat bij elkaar liggen, en zo hoeveel cijfers een getal houdt; bepaald door de bits van de mantisse | |
        | **FP32** | "ef-pee-tweeëndertig" | een float van 32 bits: 1, 8 en 23; het formaat dat PyTorch gebruikt tenzij je een ander kiest | `torch.float32` |
        | **FP16** | "ef-pee-zestien" | een float van 16 bits met 5 exponentbits: ongeveer 3 cijfers, tot 65.504 | `torch.float16` |
        | **BF16** | "bee-ef-zestien" | een float van 16 bits met de 8 exponentbits van FP32: hetzelfde bereik, met ongeveer 2 cijfers | `torch.bfloat16` |
        | **TF32** | "tee-ef-tweeëndertig" | 1, 8 en 10 bits: wat GPU's van NVIDIA sinds de A100 gebruiken binnen een matrixvermenigvuldiging van tensors in FP32 | `torch.set_float32_matmul_precision("high")` |
        | **INT8**, **INT4** | "int acht", "int vier" | een weight als geheel getal van −127 tot 127, of van −7 tot 7, keer één schaal voor de hele layer | `torch.int8` |
        | `x.dtype`, `x.to(torch.bfloat16)` | | het formaat van de tensor `x`, en een kopie van `x` in een ander formaat | `x.to(torch.float16)` |
        | `x.element_size()` | | het aantal bytes van één getal van de tensor `x` | `2` in FP16 |
        """),
        L.watch_out("FP16 geeft een overflow zonder waarschuwing: een waarde boven 65.504 wordt `inf`, net als elke uitkomst die daaruit volgt, en `inf - inf` geeft `nan`, geen getal. Waar de GPU BF16 ondersteunt is een model in 16 bits veiliger in BF16."),
        L.watch_out("De biases en de schalen blijven in FP32: het zijn er weinig, dus kost dat weinig geheugen, en de cijfers blijven heel. Voor het hele model is INT4 zo iets meer dan 4 bits per getal."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te kiezen hoeveel bits per getal een model krijgt:

    1. Tel de getallen van het model en vermenigvuldig met het aantal bits per getal, gedeeld door 8: dat geeft de bytes.
    2. Kies om te rekenen en te trainen een float-formaat: BF16 als waarden groot kunnen worden, FP16 als waarden ruim onder 65.504 blijven en het extra cijfer nodig hebben.
    3. Zoek voor een integer-formaat de schaal van elke layer: de grootste afstand van een weight tot 0, gedeeld door 127 voor INT8 of 7 voor INT4.
    4. Bewaar elke weight als het dichtstbijzijnde gehele getal keer de schaal, en meet wat het model nog goed doet.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    PyTorch bewaart elke tensor in een formaat: de dtype. De cel bewaart drie getallen in FP32, FP16 en BF16, en print voor elk formaat het aantal bytes per getal met `element_size()`, de bewaarde getallen, en het eerste getal keer zichzelf. Voer de cel uit.
    """)
    return


@app.cell
def example_formats():
    import torch

    _x = torch.tensor([300.0, 1 / 3, 1e-8])          # drie getallen, in FP32
    for _fmt in (torch.float32, torch.float16, torch.bfloat16):
        _small = _x.to(_fmt)                          # dezelfde getallen in een ander formaat
        print(_fmt, _small.element_size(), _small.tolist(), (_small[0] * _small[0]).item())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `element_size()` geeft 4 bytes per getal in FP32 en 2 in beide formaten van 16 bits. 300 past precies in alle drie. 1/3 houdt in FP32 7 cijfers, en FP16, met 10 bits voor de mantisse, komt er dichter bij dan BF16 met 7: 0,33325 tegen 0,33398. 1e-8 ligt onder het bereik van FP16 en wordt `0.0`, terwijl BF16 het getal nog bevat. En 300 × 300 = 90.000 ligt boven 65.504: FP16 geeft `inf`, en BF16 geeft 90.112, het dichtstbijzijnde getal dat de 7 bits van de mantisse kunnen maken.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_largest():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het grootste getal van een formaat

        `largest(exponent_bits, mantissa_bits)` geeft het grootste getal dat een float-formaat kan bevatten. De regel met `return` staat er al: met elk bit van de mantisse een 1 is het getal net onder 2, `2 - 2 ** -mantissa_bits`, keer 2 tot de macht van de hoogste exponent, `top`. De exponentbits bevatten de exponent plus een vaste verschuiving, 127 voor de 8 bits van FP32, zodat een negatieve exponent geen eigen teken nodig heeft. Het patroon met alleen enen is gereserveerd voor `inf`, waardoor de hoogste exponent gelijk is aan de verschuiving: 127 voor FP32, 15 voor de 5 bits van FP16. Vervang de `...` zodat `top` de hoogste exponent is voor `exponent_bits` bits. De check roept `largest(5, 10)` aan, voor FP16: dat moet `65504` geven.
        """),
        L.task("Maak van `top` de hoogste exponent van een formaat met `exponent_bits` exponentbits."),
    ])
    return


@app.cell(hide_code=True)
def exercise_largest():
    box_largest = L.code_box("largest", lines=4)
    box_largest
    return (box_largest,)


@app.cell(hide_code=True)
def check_largest(box_largest):
    result_largest = L.check("largest", box_largest.value)
    result_largest
    return (result_largest,)


@app.cell(hide_code=True)
def hints_largest():
    L.hints(
        "largest",
        [
            "`top` is de verschuiving: 127 voor 8 exponentbits en 15 voor 5. Elk is 1 minder dan een macht van 2: welke macht, bij `exponent_bits` bits?",
            "127 = 2 × 2 × 2 × 2 × 2 × 2 × 2 − 1: 2 tot de macht 7, min 1, en 7 = 8 − 1. En 15 is 2 tot de macht 4, min 1, met 4 = 5 − 1.",
            "`    top = ___ - 1`",
        ],
        why="`top = 2 ** (exponent_bits - 1) - 1`: de helft van de patronen van de exponentbits, min 1, zoals bij de grootste integer in *Hoe een computer een getal bewaart: integers en floats*. FP16 reikt tot 65.504, BF16 tot ongeveer `3.39e38` en FP32 tot ongeveer `3.40e38`: dezelfde 8 exponentbits, en zo bijna even ver.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_scale():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Eén schaal voor een layer

        `scale_of(w, bits)` krijgt een tensor `w` met de weights van een layer en een aantal bits, en geeft de schaal van de layer in een integer-formaat terug. `top`, het grootste gehele getal van het formaat, staat er al: 127 voor 8 bits, 7 voor 4 bits. Vervang de `...` zodat de functie de schaal teruggeeft: de grootste afstand van een weight tot 0, gedeeld door `top`. De check roept `scale_of(torch.tensor([0.5, -1.25, 0.75, 1.0]), 8)` aan: dat moet ongeveer `0.009843` geven.
        """),
        L.task("Laat `scale_of` de grootste afstand van een weight tot 0 teruggeven, gedeeld door `top`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scale():
    box_scale = L.code_box("scale", lines=4)
    box_scale
    return (box_scale,)


@app.cell(hide_code=True)
def check_scale(box_scale):
    result_scale = L.check("scale", box_scale.value)
    result_scale
    return (result_scale,)


@app.cell(hide_code=True)
def hints_scale():
    L.hints(
        "scale",
        [
            "`w.abs()` geeft voor elke weight de afstand tot 0, en de methode `max()` van een tensor geeft het grootste getal. Deel dat door `top`.",
            "Van de vier weights ligt −1,25 het verst van 0, op 1,25, en 1,25 / 127 is ongeveer 0,009843. Met deze schaal wordt −1,25 gelijk aan −127, en 1,0 wordt 1,0 / 0,009843 = 101,6, afgerond 102.",
            "`    return ___ / top`",
        ],
        why="`return w.abs().max() / top` geeft de schaal. Voor de hidden layer van het MLP van de course in INT4 is de schaal 0,049: de weight met de grootste afstand tot 0 (0,34) komt op 7 uit, en elke weight dichter bij 0 dan 0,024, een halve stap, wordt 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stored():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een getal in 16 bits

        `stored(x, dtype)` krijgt een tensor `x` in FP32 en een formaat `dtype`, zoals `torch.float16` of `torch.bfloat16`, en geeft terug wat de getallen van `x` worden in het formaat `dtype`. Vervang de `...` zodat `small` de getallen van `x` in het formaat `dtype` bevat; de regel met `return` zet `small` met `.to(torch.float32)` weer in FP32, zodat je kunt vergelijken. `torch` is al geïmporteerd. De check roept `stored(torch.tensor([300.0, 1 / 3, 1e-8]), torch.float16)` aan: dat moet `[300, 0.33325, 0]` geven.
        """),
        L.task("Laat `small` de getallen van `x` in het formaat `dtype` bevatten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stored():
    box_stored = L.code_box("stored", lines=7)
    box_stored
    return (box_stored,)


@app.cell(hide_code=True)
def check_stored(box_stored):
    result_stored = L.check("stored", box_stored.value)
    result_stored
    return (result_stored,)


@app.cell(hide_code=True)
def hints_stored():
    L.hints(
        "stored",
        [
            "`small` moet een kopie van `x` zijn in een ander formaat. Elke tensor heeft de methode `to`: `x.to(torch.float16)` geeft een kopie van `x` in FP16, en hier staat het formaat in `dtype`.",
            "In FP16 wordt 1/3 dan 0,33325 en 1e-8 wordt 0; in BF16 0,33398 en `1.0012e-08`.",
            "`    small = x.___`",
        ],
        why="`small = x.to(dtype)` bewaart de getallen in het formaat `dtype`. In FP16 wordt 70.000 `inf` en 1e-8 wordt 0; BF16 houdt allebei, met minder cijfers.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Het MLP in minder bits

    Het MLP van [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl), op dezelfde manier getraind als daar, bewaard in acht formaten: FP32, BF16, en de integer-formaten INT8 tot en met INT2, elk met één schaal per layer. Links de 784 weights van één hidden neuron als plaatje, oranje voor positief en grijs voor negatief; rechts het geheugen van het MLP, hoeveel van de 1.000 testcijfers het MLP goed leest, en hoeveel waarden een weight kan aannemen. Kies het aantal bits per weight.
    """)
    return


@app.cell(hide_code=True)
def demo_bits():
    L.explore("bits", "bits per weight", lambda _v: C.frame(_v, L.lang), start=32, values=C.DEMO_BITS, role="",
              task="Ga van 32 bits naar 2: waar begint het MLP minder cijfers goed te lezen?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Tot en met 3 bits leest het MLP ongeveer evenveel cijfers goed als in FP32, met een fractie van het geheugen: het neuron houdt het patroon, met minder tinten. Pas bij 2 bits valt het MLP uit elkaar: dan kan een weight slechts 3 waarden aannemen. Grote open modellen worden op dezelfde manier gedeeld, vaak met 4 of 8 bits per weight.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_two():
    mo.md(r"""
    ### Oefening 4. Waarom het bij 2 bits misgaat

    In de demo leest het MLP in INT3 925 testcijfers goed, en in INT2 534.
    """)
    return


@app.cell(hide_code=True)
def choice_two_cell():
    choice_two = L.choice(
        "two",
        question="Waarom valt het MLP uit elkaar bij 2 bits per weight?",
        options={
            "memory": "13 KB is te weinig geheugen voor de patronen van 64 hidden neuronen",
            "right": "Elke weight is −1, 0 of 1 keer de schaal, en bijna elke hidden weight wordt 0",
            "inf": "In 2 bits geven de grootste weights een overflow naar oneindig, zoals 90.000 in FP16",
            "noise": "Afronden op 2 bits voegt willekeurige ruis toe aan elke weight, en de ruis groeit met elk bit dat ontbreekt, tot de ruis elk patroon overstemt",
        },
        correct="right",
        why={
            "right": "Met 2 bits is `top` gelijk aan 1, dus is de schaal de grootste afstand tot 0 zelf, 0,34. Elke weight dichter bij 0 dan 0,17 wordt afgerond op 0: 98% van de hidden weights. Wat overblijft zijn een paar grote weights en de biases, genoeg voor 534 cijfers.",
            "memory": "Dezelfde 64 neuronen passen in 13 KB; de vraag is wat elke weight nog zegt. Hoeveel waarden kan een weight in 2 bits aannemen?",
            "inf": "Integer-formaten hebben geen exponent en geen `inf`: de grootste weight komt uit op 1 keer de schaal. Waar komen alle kleinere weights uit?",
            "noise": "Afronden is niet willekeurig: elke weight gaat naar het dichtstbijzijnde gehele getal keer de schaal. Welk geheel getal ligt in 2 bits voor de meeste weights het dichtst bij?",
        },
    )
    choice_two
    return (choice_two,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Het teken, de exponent en de mantisse van [Hoe een computer een getal bewaart: integers en floats](/course/open/num-integers-floats?lang=nl) komen hier terug in minder bits: de exponentbits bepalen het bereik, de bits van de mantisse de cijfers. Minder bytes per getal betekent minder om te lezen, het knelpunt van [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl). En het MLP van [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl) leest met een achtste van het geheugen nog 926 van de 1.000 testcijfers goed. De volgende les is *Meer dan de GPU: TPU's, NPU's en andere chips*: chips die alleen voor AI gebouwd zijn, vaak met BF16 en INT8 ingebouwd.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_two, result_largest, result_scale, result_stored):
    L.wrap_up(result_largest, result_scale, result_stored, choice_two)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
