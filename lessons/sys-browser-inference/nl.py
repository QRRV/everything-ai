# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-browser-inference. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-browser-inference", "nl")
    C = L.checks   # de browsers, de modellen, de runs, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_runtime():
    quick_runtime = L.choice(
        "quick-runtime",
        question="Een app voor iPhone, iPad en Mac draait het model met de runtime van Apple zelf. Welke runtime is dat, met welk bestand?",
        options={
            "litert": "LiteRT, met een .tflite-bestand, want Apple maakte LiteRT voor de eigen apparaten",
            "right": "Core ML, met een .mlpackage-bestand",
            "pte": "ExecuTorch, met een .pte-bestand",
            "onnx": "ONNX, met een .onnx-bestand",
        },
        correct="right",
        why={
            "right": "Core ML is de runtime van Apple voor iPhone, iPad en Mac, en wil een `.mlpackage`. In deze les draait een model in een webpagina: op elk apparaat met een browser.",
            "litert": "LiteRT is de runtime van Google, met een `.tflite`-bestand. Welke runtime maakt Apple? Zie [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl).",
            "pte": "ExecuTorch is de runtime van PyTorch; op een iPhone geeft ExecuTorch het model door aan de runtime van Apple. Welke runtime is dat? Zie [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl).",
            "onnx": "ONNX is een formaat voor modelbestanden dat veel runtimes lezen, en Apple heeft ONNX niet gemaakt. Welke runtime maakt Apple? Zie [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl).",
        },
    )
    quick_runtime
    return (quick_runtime,)


@app.cell(hide_code=True)
def quick_check_memory():
    quick_memory = L.choice(
        "quick-memory",
        question="Op de verzonnen telefoon gaf Qwen3-0.6B in INT4 167,8 tokens per seconde op de GPU en op de NPU, terwijl de NPU 4 keer zo snel rekent. Waarom hetzelfde aantal?",
        options={
            "heat": "De NPU wordt warm en remt af tot de snelheid van de GPU",
            "ops": "Beide chips wachten op de CPU: de CPU draait alle operaties die de chips niet kennen, met een kopie bij elke wissel",
            "right": "Het lezen van de 298,0 MB aan weights kost voor elk token 6,0 ms",
            "format": "De NPU draait geen INT4, dus draaide de runtime het model op de GPU",
        },
        correct="right",
        why={
            "right": "Beide chips rekenen een token sneller uit dan het lezen van de weights duurt, dus bepaalt het geheugen het tempo. In een browser moet het model eerst over het netwerk komen: in deze les reken je uit hoe lang dat duurt.",
            "heat": "Een echte telefoon remt wel af als het toestel warm wordt; de getallen van de verzonnen telefoon laten warmte buiten beschouwing. Wat bepaalt het tempo van een language model? Zie [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl).",
            "ops": "Qwen3-0.6B draaide elke operatie op één chip, zonder wissels. Wat doet een chip voor elk token, naast rekenen? Zie [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl).",
            "format": "De NPU van de verzonnen telefoon draait 16 bits of minder, dus ook INT4. Wat heeft een chip nog meer nodig voor elk token? Zie [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl).",
        },
    )
    quick_memory
    return (quick_memory,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een webpagina met een model erin hoeft niemand te installeren: wie de link opent heeft het model, op een laptop, een telefoon of een tablet. Wat een bezoeker intypt of de pagina laat zien blijft op het apparaat, en het rekenen kost je geen server. Alleen weet de pagina niet waar het model gaat draaien. De ene browser biedt de videokaart, de andere alleen de processor, en een derde kan het werk aan een NPU geven. En voor het eerste antwoord moet het model eerst over het netwerk komen. Deze les laat zien op welke drie manieren een browser een model kan uitrekenen, hoe een pagina een manier kiest, en hoe lang een bezoeker wacht.

    **Een voorbeeld uit het dagelijks leven.** Sommige webpagina's halen de achtergrond van een foto weg in de pagina zelf. De foto verlaat je computer niet: een klein model draait in de browser zelf, op een van de manieren uit deze les.
    """)
    return


@app.cell(hide_code=True)
def predict_download():
    guess_download = L.guess(
        "download",
        question="Qwen3-0.6B in INT4 neemt 298,0 MB in. Een bezoeker opent je pagina voor het eerst, thuis, op een verbinding van 100 Mbit/s. Hoe lang duurt het tot het eerste antwoord, denk je?",
        options={
            "bytes": "Ongeveer 3 seconden",
            "right": "Ongeveer 24 seconden",
            "token": "Ongeveer 25 ms: zo lang als één token duurt",
            "minutes": "Ongeveer 4 minuten",
        },
        reveal="**Ongeveer 24 seconden**: een verbinding telt in Mbit, bits, en een bestand in MB, bytes, en een byte heeft 8 bits. Zo zijn 298,0 MB 2.384 Mbit, en bij 100 Mbit/s duurt dat 23,8 seconden; het eerste token kost daarna 25 ms op een verzonnen laptop. Je rekent het uit in oefening 2.",
    )
    guess_download
    return (guess_download,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **JavaScript, en nog drie manieren.** Elke webpagina draait JavaScript, de taal van de browser. Voor de miljoenen vermenigvuldigingen van een neural network is JavaScript traag. Een browser kan een model op nog drie manieren uitrekenen:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Manier | Wat de pagina doorgeeft | Draait op | In browsers (november 2026) |
        |---|---|---|---|
        | **WebAssembly** | gecompileerde code, zoals een runtime in C++ | de CPU | in de vier grote browsers sinds november 2017; met SIMD, meerdere getallen in één instructie, sinds maart 2023 |
        | **WebGPU** | compute shaders: kleine programma's in WGSL, duizenden keren tegelijk uitgevoerd | de GPU | Chrome sinds mei 2023, op Android sinds januari 2024; Firefox op Windows sinds juli 2025; Safari 26 sinds september 2025; op Linux nog niet overal |
        | **WebNN** | een hele graaf van operaties, zoals `matmul`, `add` en `relu` | de chip naar keuze van het systeem: CPU, GPU of NPU | een ontwerp van het W3C; in Chrome en Edge alleen achter een schakelaar |

        WebAssembly, kortweg Wasm, is een compact formaat voor programma's: een programma in C++ of Rust, gecompileerd naar Wasm, draait in de pagina bijna even snel als een geïnstalleerd programma. Zo draait ONNX Runtime Web modellen, en Pyodide Python. WebGPU geeft een pagina de videokaart: een compute shader rekent één getal van de output van een layer uit, duizenden keren tegelijk. WebNN krijgt helemaal geen code: de pagina beschrijft het netwerk als een graaf, en de browser geeft de graaf door aan het systeem, aan Windows ML op Windows 11, aan Core ML op de apparaten van Apple, en aan LiteRT op ChromeOS, Linux en Android. Zo kan een pagina bij de NPU komen, en dat kunnen de andere twee manieren niet.

        **Vraag het eerst aan de browser.** Elke browser heeft een ander rijtje. Een pagina vraagt eerst wat er is en kiest dan: WebAssembly is er als het object `WebAssembly` bestaat, WebGPU als `navigator.gpu.requestAdapter()` een adapter geeft, en WebNN als `navigator.ml` bestaat. Dan neemt de pagina, in de eigen volgorde, de eerste manier die de browser heeft. Een library kan dat voor je doen: ONNX Runtime Web neemt een lijst op volgorde, zoals `executionProviders: ["webgpu", "wasm"]`, en Transformers.js neemt `device: "webgpu"`, met `"wasm"` als je niets opgeeft. Oefening 1 kiest de manier, in Python.

        **Eerst de download.** Op een server staat het model al klaar. In een pagina komt het model over het netwerk, de eerste keer dat een bezoeker de pagina opent. Een verbinding telt in Mbit per seconde, een bestand in MB, en een byte heeft 8 bits:
        """),
        L.formula(r"\text{seconden van de download} = \frac{\text{MB} \times 8}{\text{Mbit per seconde}}"),
        mo.md(r"""
        Na het eerste bezoek kan de browser het model bewaren in de eigen opslag, zodat de bezoeker het model één keer downloadt: Transformers.js bewaart het model in de Cache API van de browser. Chrome en Safari geven een site tot ongeveer 60% van de schijf, Firefox hoogstens 10%, en `navigator.storage.estimate()` vertelt een pagina hoeveel er nog bij mag. Raakt de schijf vol, dan mag de browser deze opslag weer leegmaken.

        **Meet op de juiste manier.** De eerste run van een manier doet meer dan rekenen: WebAssembly compileert de code, WebGPU compileert de shader en zet de buffers klaar, en WebNN bouwt de graaf voor de chip. Meet meerdere runs, en laat de eerste weg:
        """),
        L.formula(r"\text{gewoonlijk} = \frac{t_2 + t_3 + \dots + t_n}{n - 1}"),
        mo.md(r"""
        En vergelijk de antwoorden: elke manier rekent hetzelfde netwerk uit, dus moet elke manier dezelfde getallen geven, op kleine afrondingen na.

        ### Nieuwe woorden en tekens

        | Woord of teken | Zeg het | Wat het betekent | In code |
        |---|---|---|---|
        | **WebAssembly** | "web-assem-blie", of "wazm" | een compact formaat voor programma's, dat een browser bijna even snel uitvoert als een geïnstalleerd programma | `WebAssembly.instantiate(data)` |
        | **WebNN** | "web-en-en" | een manier waarop een webpagina een heel neural network aan het systeem geeft, en het systeem draait het netwerk op de CPU, de GPU of de NPU | `navigator.ml.createContext()` |
        """),
        L.watch_out("WebNN is een ontwerp. In november 2026 stond WebNN in geen enkele browser standaard aan, en de API verandert nog: in 2024 maakte `compute()` plaats voor `dispatch()`. Gebruik WebNN via een library, en houd een weg terug naar WebGPU en WebAssembly."),
        L.watch_out("WebGPU en WebNN werken alleen op een veilige pagina: een pagina via HTTPS, of vanaf je eigen computer. Op een pagina via gewoon HTTP verbergt de browser deze twee manieren."),
        L.watch_out("De browsers, modellen en runs van de oefeningen zijn verzonnen, van een realistische grootte. Dezelfde pagina draait in elke browser en op elke computer op een andere snelheid: de demo meet de jouwe."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een model in een webpagina te draaien:

    1. Vraag de browser welke manieren er zijn, en neem de eerste uit je eigen volgorde: WebNN, WebGPU, WebAssembly. Een library zoals ONNX Runtime Web of Transformers.js kan dat voor je doen.
    2. Reken uit hoe lang een eerste bezoek wacht: MB × 8 / Mbit per seconde voor de download, plus het antwoord zelf.
    3. Bewaar het model in de opslag van de browser, zodat een bezoeker het model één keer downloadt.
    4. Meet meerdere runs van elke manier, laat de eerste weg, en neem het gemiddelde van de rest.
    5. Controleer dat elke manier dezelfde antwoorden geeft.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Verzonnen gewone tijden van één netwerk op een laptop, in ms: hoeveel keer zo snel als JavaScript is elke manier? `round(x, 1)` rondt een getal af op 1 decimaal. Voer de cel uit.
    """)
    return


@app.cell
def example_speedup():
    typical = {"JavaScript": 40.0, "WebAssembly": 12.0, "WebGPU": 2.5}
    base = typical["JavaScript"]
    for way in typical:
        ms = typical[way]
        print(way, ms, "ms:", round(base / ms, 1), "keer zo snel als JavaScript")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    WebAssembly is hier 3,3 keer zo snel als JavaScript, en WebGPU 16 keer. Een echt netwerk geeft in elke browser en op elke computer andere getallen: de demo hieronder meet de jouwe.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_pick():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De eerste manier die de browser heeft

        `pick_backend(order, available)` krijgt een lijst met manieren in de volgorde van je voorkeur, en een dict met voor elke manier of de browser deze manier heeft: `True` of `False`. De functie moet teruggeven welke manier uit `order` de browser als eerste heeft, of `"none"` als de browser geen van alle heeft. De loop gaat langs de namen in `order`, één `name` per keer. Vervang de `...` door twee regels: een test of de browser `name` heeft, en daaronder een `return` die `name` teruggeeft. Bij deze `return` stopt de functie, en zo geeft de functie de eerste manier die de browser heeft. De check roept `pick_backend(["webnn", "webgpu", "wasm"], {"webnn": False, "webgpu": True, "wasm": True})` aan, wat `"webgpu"` moet geven, en probeert de browsers van het plaatje.
        """),
        L.task("Geef de naam terug van de eerste manier die de browser heeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick():
    box_pick = L.code_box("pick", lines=5)
    box_pick
    return (box_pick,)


@app.cell(hide_code=True)
def check_pick(box_pick):
    result_pick = L.check("pick", box_pick.value)
    result_pick
    return (result_pick,)


@app.cell(hide_code=True)
def hints_pick():
    L.hints(
        "pick",
        [
            "Stap 1 van het recept: `available` is een dict, dus geeft `available[\"webgpu\"]` `True` als de browser WebGPU heeft. In de loop is `name` de manier waar de loop nu is, en met `if` geeft de functie deze manier terug als de test waar is.",
            "Met de volgorde `[\"webnn\", \"wasm\"]` en een browser met alleen WebAssembly is de test onwaar voor `\"webnn\"` en waar voor `\"wasm\"`: de functie geeft `\"wasm\"` terug.",
            "`        if ___:`",
        ],
        why="`if available[name]:` en daaronder `return name`. Deze browser heeft geen WebNN, dus is de test onwaar voor `\"webnn\"` en waar voor `\"webgpu\"`, waar de functie `\"webgpu\"` teruggeeft en stopt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_download():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wachten op het eerste antwoord

        `first_answer_seconds(megabytes, mbit_per_second, answer_ms)` krijgt de MB van een model, de Mbit per seconde van een verbinding en de ms van één antwoord. De functie moet teruggeven hoeveel seconden een eerste bezoek wacht op het eerste antwoord: de download, en dan het antwoord. Vervang de `...` zodat `download` het aantal seconden van de download is: een byte heeft 8 bits, een MB is 1.000.000 bytes en een Mbit 1.000.000 bits. De functie telt er dan het antwoord bij op, in seconden. De check roept `first_answer_seconds(298, 100, 25)` aan, Qwen3-0.6B thuis, wat `23.865` moet geven, en probeert de modellen en verbindingen van het plaatje.
        """),
        L.task("Maak download het aantal seconden van de download."),
    ])
    return


@app.cell(hide_code=True)
def exercise_download():
    box_download = L.code_box("download", lines=4)
    box_download
    return (box_download,)


@app.cell(hide_code=True)
def check_download(box_download):
    result_download = L.check("download", box_download.value)
    result_download
    return (result_download,)


@app.cell(hide_code=True)
def hints_download():
    L.hints(
        "download",
        [
            "Stap 2 van het recept: `megabytes` keer 8 geeft de Mbit van het model, en dat aantal Mbit delen door `mbit_per_second` geeft seconden. `download` bewaart de seconden.",
            "Een model van 50 MB is 400 Mbit; over 20 Mbit/s duurt dat 20 seconden.",
            "`    download = ___ / mbit_per_second`",
        ],
        why="`download = megabytes * 8 / mbit_per_second`. De 298 MB van Qwen3-0.6B zijn 2.384 Mbit: 23,84 seconden bij 100 Mbit/s, en met de 0,025 seconde van het antwoord erbij geeft de functie `23.865`.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### De manieren van je browser

    De demo bouwt één netwerk van 784, 512, 512 en 10 getallen, met weights uit een generator met een vaste seed, en geeft het netwerk 64 inputs tegelijk. Eerst vraagt de demo je browser welke manieren er zijn. Druk op de knop: de demo draait het netwerk 6 keer op elk van deze manieren, en laat de eerste run zien, de gewone tijd van run 2 tot 6, hoeveel keer zo snel als JavaScript dat is, en of de antwoorden gelijk zijn aan de antwoorden van JavaScript. Alles gebeurt in je eigen browser: niets verlaat je computer.
    """)
    return


@app.cell(hide_code=True)
def demo_bench():
    mo.vstack([
        mo.ui.anywidget(C.bench(L.lang)),
        L.task("Druk op de knop. Welke manieren heeft je browser, en welke is het snelst? Druk nog eens: is de eerste run de tweede keer korter?"),
    ])
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Je getallen zijn van jou: de getallen hangen af van je browser, je processor en je videokaart. WebAssembly draait dezelfde loops als JavaScript, alleen eerst gecompileerd. Duurt de eerste run van WebGPU veel langer dan de gewone tijd? Dan ging het meeste daarvan naar het compileren van de shader en het klaarzetten van de buffers. Bij een klein netwerk kan WebGPU trager zijn dan WebAssembly: de getallen naar de GPU sturen en terug kost ook tijd. WebNN verschijnt alleen in een browser waar WebNN aanstaat.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_typical():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De gewone tijd

        `typical_ms(times)` krijgt de ms van meerdere runs van één manier, op volgorde. De eerste run zet alles klaar en mag dus niet meetellen: de functie moet het gemiddelde van elke run na de eerste teruggeven. Vervang de `...` zodat `rest` elke run na de eerste bevat. De loop telt dan elke `t` uit `rest` op bij `total`, en de functie deelt door `len(rest)`. De check roept `typical_ms([180.0, 2.0, 3.0, 2.5, 2.5])` aan, wat `2.5` moet geven, en probeert de runs van het plaatje.
        """),
        L.task("Maak rest elke run na de eerste."),
    ])
    return


@app.cell(hide_code=True)
def exercise_typical():
    box_typical = L.code_box("typical", lines=7)
    box_typical
    return (box_typical,)


@app.cell(hide_code=True)
def check_typical(box_typical):
    result_typical = L.check("typical", box_typical.value)
    result_typical
    return (result_typical,)


@app.cell(hide_code=True)
def hints_typical():
    L.hints(
        "typical",
        [
            "Stap 4 van het recept: een slice van `times` houdt een deel van de lijst. `times[2:4]` houdt de runs op plek 2 en 3; laat je het getal voor de dubbele punt weg, dan begint de slice vooraan, en laat je het getal erna weg, dan loopt de slice tot het eind. `rest` bewaart de slice.",
            "De lijst `[9.0, 1.0, 2.0]` zonder de eerste run is `[1.0, 2.0]`: een gemiddelde van 1,5.",
            "`    rest = times[___]`",
        ],
        why="`rest = times[1:]`. Zonder de eerste run van 180 ms geven de runs 2,0, 3,0, 2,5 en 2,5 samen 10,0: 2,5 ms per run.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cache():
    mo.md(r"""
    ### Oefening 4. Bezoekers die terugkomen

    Een pagina draait Qwen3-0.6B in INT4, 298,0 MB, met WebGPU. De meeste bezoekers komen elke dag terug, met een telefoon, via een mobiel netwerk van 20 Mbit/s.
    """)
    return


@app.cell(hide_code=True)
def choice_cache_cell():
    choice_cache = L.choice(
        "cache",
        question="Wat helpt deze bezoekers het meest?",
        options={
            "right": "Het model na het eerste bezoek bewaren in de opslag van de browser",
            "webnn": "Overstappen op WebNN, dat elk token sneller uitrekent",
            "first": "Alleen de eerste run meten, want op de eerste run wacht een bezoeker",
            "fp32": "Het model in FP32 opslaan, zodat de antwoorden beter kloppen en elke bezoeker de beste versie van het model krijgt",
        },
        correct="right",
        why={
            "right": "Dan downloadt een bezoeker de 298,0 MB één keer: 2 minuten op de eerste dag, en niets op de dagen erna. De browser mag de opslag nog steeds leegmaken als de schijf vol raakt, dus kijkt de pagina eerst of het model er is.",
            "webnn": "WebNN staat in geen enkele browser standaard aan, en de download duurt veel langer dan een token: 2 minuten via het mobiele netwerk. Wat bespaart een bezoeker deze download de volgende dag?",
            "first": "Meten verandert niets voor de bezoeker, en de eerste run telt het klaarzetten mee. Wat bespaart een bezoeker de 298,0 MB de volgende dag?",
            "fp32": "FP32 neemt 8 keer zoveel bytes in als INT4: 2.384,2 MB, bijna 16 minuten via het mobiele netwerk. Wat bespaart een bezoeker de download de volgende dag?",
        },
    )
    choice_cache
    return (choice_cache,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Op een telefoon: LiteRT, Core ML en ExecuTorch](/course/open/sys-mobile-runtimes?lang=nl) draaide een model met de runtime van elke telefoon; in een browser geeft WebNN het model door aan diezelfde runtimes, Core ML op de apparaten van Apple en LiteRT op Android. Op de telefoon bepaalde het geheugen het tempo van een language model; in een browser komt eerst het netwerk, want het model moet er zijn voordat het kan antwoorden. In *Je model in de browser* leest een klein netwerk cijfers in de browser met gewoon JavaScript; WebAssembly, WebGPU en WebNN zijn de snellere manieren voor een groter model. Dit is de laatste les van de basis van ML-systemen: van hoe snel een computer rekent tot een model op een server, een telefoon en een webpagina. Voorbij de basis gaat dit domein in op de kernels die een GPU snel maken, en op trainen op veel GPU's tegelijk.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_cache, result_download, result_pick, result_typical):
    L.wrap_up(result_pick, result_download, result_typical, choice_cache)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
