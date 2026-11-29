# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-mobile-runtimes. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-mobile-runtimes", "nl")
    C = L.checks   # de verzonnen telefoon, de modellen, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl) en [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bits():
    quick_bits = L.choice(
        "quick-bits",
        question="Een model heeft 100 miljoen parameters, en je bewaart elke parameter in INT8. Hoeveel MB neemt het model in? Een MB is 1.000.000 bytes.",
        options={
            "bits": "800 MB: 8 per parameter",
            "right": "100 MB: één byte per parameter",
            "same": "400 MB: INT8 verandert hoe precies een getal is, niet hoe groot",
            "tiny": "12,5 MB: één bit elk",
        },
        correct="right",
        why={
            "right": "INT8 bewaart elke parameter in 8 bits, één byte: 100 miljoen bytes, 100 MB. In deze les reken je uit of een model op een telefoon past.",
            "bits": "INT8 geeft elke parameter 8 bits. Hoeveel bits gaan er in een byte? Zie [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl).",
            "same": "400 MB is de grootte in FP32, met 32 bits per parameter. Hoeveel bits geeft INT8 elke parameter? Zie [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl).",
            "tiny": "Eén bit per parameter zou een formaat van 1 bit zijn. Hoeveel bits heeft INT8? Zie [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl).",
        },
    )
    quick_bits
    return (quick_bits,)


@app.cell(hide_code=True)
def quick_check_npu():
    quick_npu = L.choice(
        "quick-npu",
        question="Een telefoon heeft een CPU, een GPU en een NPU. Bij welke taak past de NPU het best?",
        options={
            "train": "Een groot language model trainen",
            "os": "Het besturingssysteem en de apps draaien",
            "games": "Een game op volle snelheid tekenen, vele beelden per seconde, met alle cores",
            "right": "Lang achter elkaar een neural network draaien op weinig energie",
        },
        correct="right",
        why={
            "right": "Een NPU is een kleine accelerator voor neural networks, gebouwd om weinig energie te gebruiken. In deze les zie je welke runtime een model aan de NPU geeft, en wanneer de NPU echt sneller antwoordt.",
            "train": "Een groot model trainen vraagt duizenden GPU's, wekenlang. Waarvoor is de NPU van een telefoon gebouwd? Zie [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl).",
            "os": "Het besturingssysteem en de apps draaien op de CPU: de chip die elk programma kan draaien. Wat doet de NPU? Zie [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl).",
            "games": "Een game tekenen is de taak van de GPU: de chip die uit chips voor games is gegroeid. Waarvoor is de NPU gebouwd? Zie [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl).",
        },
    )
    quick_npu
    return (quick_npu,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een notitie-app maakt van wat je zegt tekst. Op een server verlaat elke opname de telefoon, en in een vliegtuig doet de app het niet. Op de telefoon zelf blijft de opname privé en komt de tekst zonder netwerk, zoals bij het apparaat van *Aan de edge: apparaten, sensoren en de cloud*. Een telefoon heeft alleen een paar GB geheugen, gedeeld met elke andere app, een batterij, en drie chips: een CPU, een GPU en een NPU. En PyTorch draait niet op een telefoon: daar draait een kleiner programma het model, een runtime, en elke runtime wil het model in een eigen bestand. Deze les laat zien welke drie runtimes de meeste telefoons gebruiken, en hoe je uitrekent of je model past en hoe snel het kan antwoorden.

    **Een voorbeeld uit het dagelijks leven.** Het toetsenbord van je telefoon stelt het volgende woord voor terwijl je typt. Dat kleine language model draait op de telefoon zelf, via een runtime zoals de runtimes in deze les, en wat je typt hoeft er de telefoon niet voor te verlaten.
    """)
    return


@app.cell(hide_code=True)
def predict_tokens():
    guess_tokens = L.guess(
        "tokens",
        question="Qwen3-0.6B, een klein language model, draait in INT4 op een telefoon. De NPU van de telefoon rekent 40 keer zo snel als de CPU. Hoeveel meer tokens per seconde geeft de NPU, denk je?",
        options={
            "forty": "Ongeveer 40 keer zoveel: de NPU rekent 40 keer zo snel",
            "ten": "Ongeveer 10 keer zoveel",
            "right": "Ongeveer twee keer zoveel",
            "same": "Precies evenveel als de CPU",
        },
        reveal="**Ongeveer twee keer zoveel**: op de verzonnen telefoon van deze les kost het lezen van de 298,0 MB aan weights voor elk token 6,0 ms, op elke chip. De CPU rekent 11,9 ms aan een token, en geeft 83,9 tokens per seconde; de NPU rekent een token uit in 0,3 ms, wacht dan op het geheugen, en geeft 167,8. Je rekent beide uit in oefening 2.",
    )
    guess_tokens
    return (guess_tokens,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een eigen runtime.** Op een server draait PyTorch een model. Op een telefoon doet een kleiner programma dat: een runtime, alleen gemaakt om getrainde modellen te draaien op één soort apparaat, met weinig geheugen en energie. Drie runtimes draaien de meeste modellen op telefoons:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Runtime | Gemaakt door | Draait op | Bestand | Chips |
        |---|---|---|---|---|
        | **LiteRT** | Google; tot 4 september 2024 TensorFlow Lite geheten | Android, iOS en kleine apparaten | `.tflite` | CPU, GPU en NPU |
        | **Core ML** | Apple | iPhone, iPad en Mac | `.mlpackage` | CPU, GPU en Neural Engine |
        | **ExecuTorch** | PyTorch; de eerste volledige versie op 22 oktober 2025 | iOS, Android, kleine apparaten en laptops | `.pte` | CPU, GPU en NPU, via een backend per chip |

        Elke runtime wil het model in een eigen bestand, omgezet uit het framework waarin het model leerde. LiteRT neemt modellen uit TensorFlow, Keras, JAX en PyTorch. Het Python-pakket coremltools van Apple zet een model uit PyTorch om naar Core ML. ExecuTorch begint bij `torch.export.export`, dat de graaf van een model in PyTorch opschrijft, net als de export van [Eén bestand voor elke runtime: ONNX](/course/open/sys-onnx?lang=nl); ExecuTorch geeft elk deel aan een backend, zoals XNNPACK voor de CPU, Core ML op de apparaten van Apple, of de NPU's van Qualcomm, MediaTek en Samsung, en schrijft één `.pte`-bestand. Ook ONNX Runtime draait op telefoons. Google telde LiteRT in meer dan 100.000 apps op 2,7 miljard apparaten (september 2024); Meta draait ExecuTorch in Instagram, WhatsApp, Messenger en Facebook (oktober 2025).

        **Niet elke operatie.** Een NPU draait alleen de operaties en formaten waarvoor de maker de chip heeft gebouwd. De runtime splitst het model: wat de NPU kent gaat naar de NPU, de rest naar de CPU. Elke wissel van de ene chip naar de andere kost tijd, want de data moet gekopieerd worden, en vaak in een andere volgorde gezet. Een model met in elk blok één onbekende operatie kan met de NPU trager zijn dan op de CPU alleen: oefening 3 telt het na.

        **De verzonnen telefoon.** De getallen van deze les komen van een verzonnen telefoon van een realistische grootte. De telefoon heeft 8 GB geheugen, waarvan een app 3.000 MB voor het model mag gebruiken, en het geheugen levert 50 GB/s, gedeeld door drie chips. Elke chip rekent even snel in elk formaat dat de chip draait:

        | Chip | FLOP/s | Formaten |
        |---|---|---|
        | CPU | 0,1 biljoen | 32 bits of minder |
        | GPU | 1 biljoen | 32 bits of minder |
        | NPU | 4 biljoen | 16 bits of minder |

        **Past het?** Elke parameter neemt zoveel bits in als het formaat geeft, en een byte heeft 8 bits:
        """),
        L.formula(r"\text{MB} = \frac{\text{parameters} \times \text{bits}}{8 \times 1.000.000}"),
        mo.md(r"""
        Qwen3-0.6B heeft 596.049.920 parameters: in FP32 neemt het model 2.384,2 MB in, en past het. Een language model van 7 miljard parameters past niet, zelfs niet in INT4.

        **Hoe snel?** Voor elk antwoord rekent een chip de FLOPs van het model uit, en leest de chip elke weight één keer uit het geheugen. De chip rekent terwijl de volgende weights binnenkomen, dus bepaalt de langste van de twee het tempo:
        """),
        L.formula(r"\text{hoogstens antwoorden per seconde} = \frac{1}{\max\left(\dfrac{\text{FLOPs}}{\text{FLOP/s}},\ \dfrac{\text{MB}}{1.000 \times \text{GB/s}}\right)}"),
        mo.md(r"""
        De NPU rekent 4 biljoen FLOPs per seconde, en het geheugen levert 50 miljard bytes: 80 FLOPs per byte. Doet een model minder dan 80 FLOPs voor elke byte die het leest, dan wacht de NPU op het geheugen. De CPU rekent 0,1 biljoen FLOPs per seconde: 2 FLOPs per byte. Een language model doet voor elk token ongeveer 2 FLOPs per parameter, en leest voor elk token elke parameter: in INT4 is dat 4 FLOPs per byte.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **LiteRT** | "lait-ar-tie" | de runtime van Google voor telefoons en kleine apparaten; tot 2024 TensorFlow Lite geheten | `"model.tflite"` |
        | **Core ML** | "kor-em-el" | de runtime van Apple voor modellen op iPhone, iPad en Mac, met de CPU, de GPU en de Neural Engine | `"model.mlpackage"` |
        | **ExecuTorch** | "ek-se-kjoe-torsj" | de runtime van PyTorch voor telefoons, kleine apparaten en laptops | `"model.pte"` |
        """),
        L.watch_out("De telefoon en de getallen zijn verzonnen, van een realistische grootte. De FLOP/s van een NPU op een specificatieblad is het hoogste wat de chip kan, vaak geteld in INT8; een echt model haalt minder, en elke telefoon verschilt. Meet op de telefoons van je gebruikers."),
        L.watch_out("Een telefoon die op volle snelheid rekent wordt warm, en remt zichzelf na een minuut of zo af om af te koelen. Een test van een paar seconden is sneller dan een app die een uur draait."),
        L.watch_out("Elke runtime zet het model op een eigen manier om, en een omgezet model kan een operatie missen of net iets andere antwoorden geven. Vergelijk de antwoorden met PyTorch op echte invoer, zoals bij het ONNX-bestand van [Eén bestand voor elke runtime: ONNX](/course/open/sys-onnx?lang=nl)."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit of een model goed draait op een telefoon:

    1. Tel de parameters van het model, en reken de MB uit in het formaat dat je kiest: parameters × bits / 8 / 1.000.000. Past het in wat een app mag gebruiken?
    2. Tel de FLOPs van één antwoord, en reken voor elke chip uit hoe lang de chip rekent: FLOPs / FLOP/s; en hoe lang het lezen van de weights duurt: MB / 1.000 / GB/s.
    3. De langste van de twee bepaalt het tempo: 1 / de langste tijd geeft het hoogste aantal antwoorden per seconde.
    4. Kijk welke operaties de NPU kent. Elke wissel naar de CPU en terug kost een kopie: tel de kopieën.
    5. Kies de runtime van de telefoon: Core ML op de apparaten van Apple, LiteRT op Android, of ExecuTorch voor een model uit PyTorch op allebei. Zet het model om naar het bestand van de runtime, en test het op een echte telefoon.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Eén linear layer van 784 naar 10 getallen, in FP32, op de CPU van de verzonnen telefoon: hoeveel parameters heeft de layer, hoeveel MB neemt de layer in, en hoeveel antwoorden per seconde geeft de layer hoogstens? De layer vermenigvuldigt en telt één keer op voor elke weight: 2 FLOPs. `round(x, 3)` rondt een getal af op 3 decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_layer():
    from torch import nn

    layer = nn.Linear(784, 10)
    count = 0
    for p in layer.parameters():
        count = count + p.numel()
    size_mb = count * 4 / 1000000          # FP32: 4 bytes per parameter
    flops = 2 * 784 * 10                   # een vermenigvuldiging en een optelling per weight
    compute_s = flops / 100000000000       # de CPU van de verzonnen telefoon: 0,1 biljoen FLOP/s
    read_s = size_mb / 1000 / 50           # het geheugen: 50 GB/s
    print("parameters:", count, "  MB:", size_mb)
    print("rekenen:", round(compute_s * 1000000, 3), "µs   lezen:", round(read_s * 1000000, 3), "µs")
    print("hoogstens antwoorden per seconde:", round(1 / max(compute_s, read_s)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De layer heeft 7.850 parameters: 0,0314 MB in FP32. De CPU rekent een antwoord uit in 0,157 µs, en het lezen van de weights duurt 0,628 µs, vier keer zo lang. Dus geeft de layer hoogstens 1.592.357 antwoorden per seconde, en wacht de CPU driekwart van de tijd. Een model van deze grootte past in de cache, waar een echte telefoon het sneller leest.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_size():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De MB van een model

        `model_megabytes(model, bits)` krijgt een model uit PyTorch en het aantal bits van elke parameter. De functie moet teruggeven hoeveel MB het model inneemt. De loop gaat langs `model.parameters()`, en `p.numel()` telt de getallen in elke tensor `p`, dus is `parameters` aan het eind het aantal parameters. Vervang de `...` zodat de functie de MB teruggeeft: een byte heeft 8 bits, en een MB is 1.000.000 bytes. De check roept `model_megabytes(C.READER, 32)` aan, de digit reader in FP32, wat `0.206592` moet geven, en probeert andere modellen en formaten. `C.LAYER` is één linear layer van 784 naar 10 getallen. `C.IMAGE`, `C.QWEN` en `C.BIG` staan voor een beeldmodel voor telefoons, Qwen3-0.6B en een language model van 7 miljard parameters: deze modellen hebben evenveel parameters, zonder de getallen zelf, en nemen dus geen geheugen in.
        """),
        L.task("Geef de MB van de parameters van het model terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_size():
    box_size = L.code_box("size", lines=6)
    box_size
    return (box_size,)


@app.cell(hide_code=True)
def check_size(box_size):
    result_size = L.check("size", box_size.value)
    result_size
    return (result_size,)


@app.cell(hide_code=True)
def hints_size():
    L.hints(
        "size",
        [
            "Stap 1 van het recept: elke parameter neemt `bits` bits in, dus nemen alle parameters samen `parameters` keer `bits` bits in. Delen door 8 maakt van bits bytes, en delen door 1000000 maakt van bytes MB.",
            "Een model van 1.000 parameters in FP16: 16.000 bits, 2.000 bytes, 0,002 MB.",
            "`    return ___ / 1000000`",
        ],
        why="`return parameters * bits / 8 / 1000000`. De digit reader heeft 51.648 parameters: 1.652.736 bits in FP32, 206.592 bytes, 0,206592 MB. In INT4 neemt de digit reader 0,025824 MB in.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Antwoorden per seconde

        `most_answers_per_second(flops, megabytes, flops_per_second, gb_per_second)` krijgt de FLOPs van één antwoord, de MB van het model, de FLOP/s van een chip en de GB/s van het geheugen van de telefoon. `compute` is het aantal seconden dat de chip rekent aan één antwoord, en `reading` het aantal seconden om elke weight één keer te lezen: een GB is 1.000 MB. De chip rekent terwijl de volgende weights binnenkomen, dus bepaalt de langste van de twee het tempo. Vervang de `...` zodat `slowest` de langste tijd is; de functie geeft dan `1 / slowest` terug, het hoogste aantal antwoorden per seconde. De check roept `most_answers_per_second(2000000000, 500, 1000000000000, 50)` aan, een language model van 1 miljard parameters in INT4 op de GPU van de verzonnen telefoon, wat `100.0` moet geven, en probeert de modellen van het plaatje.
        """),
        L.task("Maak slowest de langste van de twee tijden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speed():
    box_speed = L.code_box("speed", lines=6)
    box_speed
    return (box_speed,)


@app.cell(hide_code=True)
def check_speed(box_speed):
    result_speed = L.check("speed", box_speed.value)
    result_speed
    return (result_speed,)


@app.cell(hide_code=True)
def hints_speed():
    L.hints(
        "speed",
        [
            "Stap 2 en 3 van het recept: de chip heeft `compute` seconden nodig en het geheugen `reading` seconden, en beide gebeuren tegelijk, dus duurt een antwoord zo lang als de langste van de twee. `max` geeft het grootste van twee getallen, en `slowest` bewaart het.",
            "Rekent een chip een antwoord uit in 2 ms, terwijl het lezen van de weights 10 ms duurt, dan wacht de chip bij elk antwoord 8 ms: de chip geeft 1 / 0,010 = 100 antwoorden per seconde.",
            "`    slowest = max(___)`",
        ],
        why="`slowest = max(compute, reading)`. Voor het language model van 1 miljard parameters rekent de GPU een token uit in 0,002 seconde, en het lezen van 500 MB met 50 GB/s duurt 0,01 seconde: 100 tokens per seconde, hoe snel de chip ook rekent.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Je model op de telefoon

    Kies een model en een formaat. Het plaatje laat zien hoeveel MB het model inneemt van de 3.000 MB die een app mag gebruiken, en voor elke chip van de verzonnen telefoon hoe lang de chip aan een antwoord rekent, hoe lang het lezen van de weights duurt, en hoeveel antwoorden per seconde dat hoogstens geeft. Bij een language model is een antwoord één token. De langste van de twee balken bepaalt het tempo.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    _w = C.DEMO_TEXT[L.lang]
    demo_model = mo.ui.radio(options={_w["models"][k]: k for k in C.MODELS}, value=_w["models"]["qwen"], label="Model",
                             inline=True)
    demo_bits = mo.ui.radio(options={_w["formats"][b]: b for b in C.BITS}, value=_w["formats"][4], label="Formaat",
                            inline=True)
    mo.vstack([
        demo_model,
        demo_bits,
        L.task("Begin met Qwen3-0.6B in INT4: hoeveel tokens per seconde geeft elke chip? Kies dan FP16. Kies het beeldmodel, en vergelijk de NPU met de CPU. Welke formaten van het language model van 7 miljard parameters passen?"),
    ])
    return demo_bits, demo_model


@app.cell(hide_code=True)
def demo_picture(demo_bits, demo_model):
    mo.Html(C.demo_picture(demo_model.value, demo_bits.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Qwen3-0.6B neemt in INT4 298,0 MB in, en geeft 83,9 tokens per seconde op de CPU en 167,8 op de GPU en op de NPU: het lezen kost voor elk token 6,0 ms. In FP16 neemt het model 1.192,1 MB in, en geeft elke chip 41,9 tokens per seconde: vier keer zoveel bytes, en op de GPU en de NPU een kwart van de tokens. Het beeldmodel doet in INT8 176 FLOPs voor elke byte die het leest, en geeft 166,7 plaatjes per seconde op de CPU en 6.666,7 op de NPU: hier wint de chip die het snelst rekent. In FP32 draait de NPU het beeldmodel niet. Het language model van 7 miljard parameters neemt zelfs in INT4 3.500 MB in: te groot voor de app.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_split():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een kopie bij elke wissel

        `answer_ms(op_ms, chips, copy_ms)` krijgt twee lijsten met voor elke operatie van een model, op volgorde, een getal en een naam: de ms van de operatie, en de chip waarop de operatie draait. Draait een operatie op een andere chip dan de vorige operatie, dan moet de data verhuizen, en dat kost `copy_ms`. De loop `for k in range(len(op_ms))` gaat langs de operaties en telt de ms van operatie `k` op bij `total`. Vervang de `...` door de test van een wissel, zodat `total` daar `copy_ms` bij krijgt. De eerste operatie heeft geen vorige operatie. De check roept `answer_ms([0.4, 0.5, 0.4, 0.1], ["npu", "cpu", "npu", "npu"], 2)` aan, wat `5.4` moet geven, en probeert andere modellen.
        """),
        L.task("Maak de test waar op de plekken waar de chip wisselt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_split():
    box_split = L.code_box("split", lines=8)
    box_split
    return (box_split,)


@app.cell(hide_code=True)
def check_split(box_split):
    result_split = L.check("split", box_split.value)
    result_split
    return (result_split,)


@app.cell(hide_code=True)
def hints_split():
    L.hints(
        "split",
        [
            "Stap 4 van het recept: operatie `k` kost een kopie als `chips[k]` verschilt van de chip van de vorige operatie, `chips[k - 1]`. Pas vanaf de tweede operatie is er een vorige chip, dus heeft de test ook `k > 0` nodig. `!=` is waar als twee waarden verschillen.",
            "Bij de chips `[\"npu\", \"npu\", \"cpu\", \"npu\"]` wisselt de derde operatie van de NPU naar de CPU, en de vierde weer terug: 2 kopieën.",
            "`        if k > 0 and ___:`",
        ],
        why="`if k > 0 and chips[k] != chips[k - 1]:`. Bij de chips `[\"npu\", \"cpu\", \"npu\", \"npu\"]` wisselen de tweede en de derde operatie, dus krijgen de 1,4 ms van de operaties 2 kopieën van 2 ms: 5,4 ms.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_runtime():
    mo.md(r"""
    ### Oefening 4. Eén app, twee soorten telefoons

    Een team heeft in PyTorch een model getraind voor een notitie-app. De app draait op Android-telefoons en op iPhones, en het team wil één weg van de code in PyTorch naar allebei, met de NPU van elke telefoon waar dat kan.
    """)
    return


@app.cell(hide_code=True)
def choice_runtime_cell():
    choice_runtime = L.choice(
        "runtime",
        question="Welke runtime past het best?",
        options={
            "right": "ExecuTorch: van PyTorch naar een .pte-bestand, met een backend voor elke telefoon",
            "coreml": "Core ML: één bestand dat elke telefoon kan draaien",
            "litert": "LiteRT, want alleen een runtime van Google kan de NPU van een telefoon gebruiken",
            "cloud": "Geen: stuur elke notitie naar een server, want een telefoon is te klein voor een model en te traag voor een antwoord",
        },
        correct="right",
        why={
            "right": "ExecuTorch begint bij `torch.export`, en geeft het model aan Core ML op de iPhone en aan de backend van de chipmaker op Android: één weg van PyTorch naar allebei.",
            "coreml": "Core ML draait op de apparaten van Apple: iPhone, iPad en Mac. Welke runtime draait ook op Android?",
            "litert": "Core ML gebruikt de Neural Engine van de iPhone, en ExecuTorch heeft backends voor de NPU's van meerdere chipmakers. Welke runtime begint bij PyTorch?",
            "cloud": "Het toetsenbord van je telefoon draait al een language model op de telefoon. Welke runtime brengt een model uit PyTorch naar beide soorten telefoons?",
        },
    )
    choice_runtime
    return (choice_runtime,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Eén bestand voor elke runtime: ONNX](/course/open/sys-onnx?lang=nl) exporteerde een model naar één bestand; op een telefoon wil elke runtime een eigen bestand, en ONNX Runtime is één van de mogelijkheden. [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl) maakte een model kleiner met minder bits; hier bepalen minder bits of een model past, en hoe snel een language model antwoordt. [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl) liet de NPU zien; hier wint de NPU alleen bij een model dat veel rekent voor elke byte die het leest, en dat elke operatie op de NPU draait. De volgende les is *In de browser: WebAssembly, WebGPU en WebNN*: een model draaien in een webpagina.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_runtime, result_size, result_speed, result_split):
    L.wrap_up(result_size, result_speed, result_split, choice_runtime)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
