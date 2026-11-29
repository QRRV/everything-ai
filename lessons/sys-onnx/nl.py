# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-onnx. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-onnx", "nl")
    C = L.checks   # de digit reader, het ONNX-bestand, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Een model inpakken: weights, instellingen en een veilig formaat](/course/open/sys-model-package?lang=nl) en [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_package():
    quick_package = L.choice(
        "quick-package",
        question="Je geeft iemand alleen het safetensors-bestand van de digit reader. Wat is er nog meer nodig voordat PyTorch met dat bestand cijfers kan lezen?",
        options={
            "nothing": "Niets: de header noemt elke tensor, dus kan PyTorch het netwerk daaruit opbouwen",
            "right": "De class van het model, met de forward: het bestand bevat alleen weights",
            "gpu": "Een GPU van dezelfde soort als waarop het model leerde",
            "version": "Alleen de versie van de weights, uit het model registry",
        },
        correct="right",
        why={
            "right": "Het bestand bevat 10 tensors met een naam, en verder niets. De class zegt wat het netwerk met de tensors doet, in de forward. Een ONNX-bestand bevat in deze les ook de operaties.",
            "nothing": "De header geeft elke tensor een naam, een dtype en een vorm. Zegt de header ook wat het netwerk met de tensors doet? Zie [Een model inpakken: weights, instellingen en een veilig formaat](/course/open/sys-model-package?lang=nl).",
            "gpu": "De weights zijn gewone getallen: elke computer kan getallen lezen. Wat ontbreekt er om ermee te rekenen? Zie [Een model inpakken: weights, instellingen en een veilig formaat](/course/open/sys-model-package?lang=nl).",
            "version": "Een versie zegt welke weights het zijn. Wat zegt hoe je ermee rekent? Zie [Een model inpakken: weights, instellingen en een veilig formaat](/course/open/sys-model-package?lang=nl).",
        },
    )
    quick_package
    return (quick_package,)


@app.cell(hide_code=True)
def quick_check_shape():
    quick_shape = L.choice(
        "quick-shape",
        question="Het MLP van het project krijgt een batch van 32 handgeschreven cijfers. Welke vorm heeft de tensor die erin gaat?",
        options={
            "square": "(32, 28, 28): een vierkant van pixels per cijfer",
            "right": "(32, 784): één rij van 784 pixels per cijfer",
            "turned": "(784, 32): één kolom van pixels per cijfer, zoals een matrix het wil",
            "scores": "(32, 10): 10 scores per cijfer",
        },
        correct="right",
        why={
            "right": "`nn.Linear(784, hidden)` wil elk cijfer als één rij van 784 getallen, en een batch zet 32 rijen onder elkaar. In deze les neemt het bestand dat je exporteert cijfers in precies deze vorm aan.",
            "square": "De afbeeldingen zijn 28 bij 28. Toch is de eerste layer van het MLP `nn.Linear(784, hidden)`. Wat wil deze layer per cijfer? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
            "turned": "In PyTorch komt de batch eerst: één rij per voorbeeld. Hoe ligt de tensor dan? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
            "scores": "(32, 10) is wat eruit komt: 10 scores per cijfer. Wat gaat erin? Zie [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl).",
        },
    )
    quick_shape
    return (quick_shape,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    [Aan de edge: apparaten, sensoren en de cloud](/course/open/sys-edge-iot?lang=nl) zette een model op de edge gateway van een pompstation. Dat model leerde in PyTorch, op een laptop met Python. De gateway draait één programma, geschreven in C++, zonder Python, en PyTorch neemt honderden megabytes op de schijf in, vaak meer dan een gigabyte. De gateway heeft het netwerk zelf nodig, de operaties en de weights, in een bestand dat een klein programma kan draaien. In deze les schrijf je de digit reader naar zo'n bestand, kijk je erin, en draai je het bestand zonder PyTorch.

    **Een voorbeeld uit het dagelijks leven.** Een brief uit een tekstverwerker ziet er op een computer zonder dat programma soms anders uit, of gaat niet eens open. Als pdf ziet de brief er overal hetzelfde uit: een pdf beschrijft elke pagina op een vaste manier, en veel programma's kunnen een pdf tonen. Een ONNX-bestand doet hetzelfde voor een netwerk: het beschrijft elke stap van de berekening op een vaste manier, en veel programma's kunnen het draaien.
    """)
    return


@app.cell(hide_code=True)
def predict_size():
    guess_size = L.guess(
        "size",
        question="Als safetensors-bestand is de digit reader 207.424 bytes. Geëxporteerd naar ONNX bevat het bestand dezelfde weights, en ook elke operatie van het netwerk, op volgorde. Hoe groot is het ONNX-bestand, denk je?",
        options={
            "smaller": "Kleiner: ONNX pakt de weights compacter in",
            "right": "Iets groter: ongeveer 220.000 bytes",
            "double": "Ongeveer twee keer zo groot: ongeveer 415.000 bytes",
            "ten": "Ongeveer tien keer zo groot: elke operatie beschrijven kost veel meer ruimte dan de weights",
        },
        reveal="**Iets groter: ongeveer 220.000 bytes**, ongeveer 6 % meer. Bijna alles is de 51.648 weights, van 4 bytes elk: 206.592 bytes, net als in het safetensors-bestand. De 12 operaties nemen met de namen en met aantekeningen over de plek in de code van PyTorch waar elke operatie vandaan kwam ongeveer 13.000 bytes in. De precieze grootte verschilt per computer een beetje, want de aantekeningen noemen de mappen van de code. In oefening 1 schrijf je het bestand zelf.",
    )
    guess_size
    return (guess_size,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Export.** `torch.onnx.export` draait het netwerk één keer op een voorbeeldinvoer, zoals PyTorch dat zou doen, en schrijft elke operatie op volgorde op, met de weights van elke operatie. Dat is de computational graph van *Backpropagation met de hand op een kleine graaf*, nu van een heel netwerk. Dat heet **model export**: een getraind model uit het framework halen waarin het leerde, naar een bestand dat andere programma's kunnen draaien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **ONNX.** Het bestand volgt ONNX, de Open Neural Network Exchange: een lijst van ongeveer 200 standaardoperaties, elk met een vaste betekenis. `Gemm` vermenigvuldigt met een matrix van weights en telt een bias op, precies wat een linear layer doet; `Relu` maakt elk negatief getal 0; `Conv` is een convolutie, de soort layer voor afbeeldingen uit *Een pretrained model gebruiken*, en `MaxPool` maakt een plaatje kleiner; een latere les legt beide uit. Een bestand zegt welke versie van de lijst het gebruikt, de opset: de PyTorch-versie van deze course schrijft opset 20.

        **In het bestand.** `onnx.load(path)` leest een ONNX-bestand, en `model.graph.node` geeft de operaties op volgorde: de nodes van de graaf. Elke node heeft een `op_type`, de naam van de operatie, zoals `"Gemm"`; een `name` die de export verzint, zoals `"node_linear"`; en de lijsten `input` en `output`, met de namen van wat de node leest en wat de node schrijft. De weights staan in `model.graph.initializer`.

        **Draaien.** **ONNX Runtime** is een programma dat ONNX-bestanden draait: open source, van Microsoft, voor Python, C++, C#, Java en JavaScript, op servers, op telefoons en in browsers. In Python leest `onnxruntime.InferenceSession(path)` het bestand één keer in, `session.get_inputs()` geeft de naam en de vorm van elke invoer, en `session.run(None, feed)` rekent. `feed` is een dict met de naam van elke invoer als key en de getallen als value, als NumPy-array; `None` vraagt om elke uitvoer, en `run` geeft een lijst terug met één array per uitvoer. `x.numpy()` geeft de getallen van een tensor `x` als NumPy-array.

        **De batch.** De voorbeeldinvoer van een export heeft een batch van één. Uit zichzelf neemt het bestand dan alleen deze vorm aan: één rij tegelijk. `dynamic_shapes=({0: "batch"},)` maakt dimensie 0 van de invoer vrij, onder de naam `batch`: het bestand neemt dan elk aantal rijen tegelijk aan.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **model export** | "MOD-del EK-sport" | een getraind model uit het framework halen waarin het leerde, naar een bestand dat andere programma's kunnen draaien, zoals een ONNX-bestand | `torch.onnx.export(model, (example,), path)` |
        | **ONNX Runtime** | "ON-iks RUN-taim" | een programma van Microsoft dat ONNX-bestanden draait, vanuit Python, C++, C#, Java en JavaScript, op servers, op telefoons en in browsers | `onnxruntime.InferenceSession(path)` |
        """),
        L.watch_out("Niet elk netwerk laat zich zomaar exporteren. De export volgt alleen de weg van de voorbeeldinvoer door `forward`: heeft een netwerk Python-code met een andere weg voor andere invoer, zoals een `if` op de getallen in een tensor, dan staat alleen de weg van het voorbeeld in het bestand. Vergelijk het bestand met PyTorch op echte invoer, zoals oefening 3 doet."),
        L.watch_out("Het bestand bevat het netwerk, niet wat er eerst met de invoer moet gebeuren. De digit reader wil pixels van 0 tot 1 met de inkt op 1, en dat staat nog steeds nergens in het bestand: het hoort in `config.json`, ernaast, zoals in [Een model inpakken: weights, instellingen en een veilig formaat](/course/open/sys-model-package?lang=nl)."),
        L.watch_out("Eén ONNX-bestand bevat hooguit 2 GB, een grens van Protocol Buffers, het formaat waarin het bestand staat. Voor een groter model zet `torch.onnx.export` de weights in een tweede bestand met `.data` aan het eind van de naam, en dat doet de export altijd, behalve met `external_data=False`. Houd de twee bestanden bij elkaar."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een netwerk uit PyTorch zonder PyTorch te draaien:

    1. Zet het netwerk in eval mode, met `model.eval()`.
    2. Maak een voorbeeldinvoer met de vorm van één batch, zoals het netwerk een batch in PyTorch krijgt. De getallen doen er niet toe, alleen de vorm.
    3. Exporteer het netwerk met `torch.onnx.export`, met de batchdimensie vrij en alles in één bestand.
    4. Kijk erin: lees het bestand met `onnx.load`, en zet de operatie van elke node in een lijst.
    5. Draai het bestand met ONNX Runtime op echte invoer, en vergelijk de antwoorden met de antwoorden van PyTorch.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een klein netwerk: één linear layer van 3 getallen naar 2, met `torch.relu` erachter. De cel exporteert het netwerk naar `C.onnx_path("tiny.onnx")`, een bestand in je werkmap, print de graaf van het bestand als tekst met `onnx.printer.to_text`, en draait het bestand met ONNX Runtime op twee rijen, naast het netwerk in PyTorch. Voer de cel uit.
    """)
    return


@app.cell
def example_tiny():
    import onnx
    import onnxruntime
    import torch
    from torch import nn

    class Tiny(nn.Module):
        def __init__(self):
            super().__init__()
            self.layer = nn.Linear(3, 2)

        def forward(self, x):
            return torch.relu(self.layer(x))

    torch.manual_seed(0)
    tiny = Tiny()
    tiny.eval()
    path = C.onnx_path("tiny.onnx")                    # werkmap/onnx/tiny.onnx
    torch.onnx.export(tiny, (torch.zeros(1, 3),), path, dynamic_shapes=({0: "batch"},),
                      external_data=False, verbose=False)
    print(onnx.printer.to_text(onnx.load(path).graph))
    rows = torch.tensor([[1.0, 2.0, 3.0], [3.0, 2.0, 1.0]])
    session = onnxruntime.InferenceSession(path)
    print("ONNX Runtime:", session.run(None, {"x": rows.numpy()})[0].round(4))
    with torch.no_grad():
        print("PyTorch:", tiny(rows))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De tekst is de hele graaf. De invoer heet `x`, met de vorm `batch` bij 3: de naam komt van het argument van `forward`. Daarna komen de weights `layer.weight` en `layer.bias`, met de getallen erin, en twee nodes: `Gemm` voor de linear layer, en `Relu` erachter. ONNX Runtime en PyTorch geven dezelfde getallen, 0,0526 en 0,1198, en 0 waar de Relu een negatief getal 0 maakt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_export():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Exporteer de digit reader

        `export_reader(model, path)` krijgt een netwerk en het pad van het bestand dat je schrijft. De functie moet het netwerk naar dat bestand exporteren, en `path` teruggeven. `model.eval()` zet het netwerk in eval mode. `torch.onnx.export(model, (example,), path, ...)` draait `model` één keer op `example`, en schrijft het bestand: `batch = {0: "batch"}` met `dynamic_shapes=(batch,)` maakt dimensie 0 vrij, `external_data=False` houdt de weights in hetzelfde bestand, en `verbose=False` zorgt dat de export de voortgang niet print. Vervang de `...` door `example`: één invoer van de reader, een batch met één cijfer; de getallen doen er niet toe, alleen de vorm. De check roept `export_reader(C.READER, C.onnx_path("my-reader.onnx"))` aan, met `C.READER` de digit reader, en geeft het bestand met ONNX Runtime de eerste 8 testcijfers. Daarna doet de check hetzelfde met een klein MLP, `C.MLP`.
        """),
        L.task("Geef de export een voorbeeldinvoer met de goede vorm."),
    ])
    return


@app.cell(hide_code=True)
def exercise_export():
    box_export = L.code_box("export", lines=10)
    box_export
    return (box_export,)


@app.cell(hide_code=True)
def check_export(box_export):
    result_export = L.check("export", box_export.value)
    result_export
    return (result_export,)


@app.cell(hide_code=True)
def hints_export():
    L.hints(
        "export",
        [
            "Stap 2 van het recept: `example` is één invoer zoals de reader een batch in PyTorch krijgt: een batch cijfers, elk een rij van 784 pixels. De getallen doen er niet toe, alleen de vorm: een tensor met nullen uit `torch.zeros` is goed.",
            "Voor het kleine netwerk van het uitgewerkte voorbeeld, met rijen van 3 getallen, was het voorbeeld `torch.zeros(1, 3)`: een batch van 1 rij van 3 getallen.",
            "`    example = torch.zeros(___)`",
        ],
        why="`example = torch.zeros(1, 784)`: een batch van 1 cijfer van 784 pixels. De export schrijft de graaf voor rijen van 784 getallen, en `dynamic_shapes` laat het aantal rijen vrij, dus neemt het bestand 8 cijfers aan, of 1.000.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ops():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De operaties in het bestand

        `operations(path)` krijgt het pad van een ONNX-bestand. De functie moet de namen van de operaties teruggeven, op volgorde. `model = onnx.load(path)` leest het bestand, `ops` begint als lege lijst, en de loop `for node in model.graph.node` gaat de nodes op volgorde langs. Vervang de `...` door een regel die de naam van de operatie van elke `node` aan `ops` toevoegt. De check roept `operations(C.onnx_path("reader.onnx"))` aan: het bestand dat de course op dezelfde manier uit de digit reader exporteerde toen deze les openging. Dat moet `["Reshape", "Conv", "Relu", "MaxPool", "Conv", "Relu", "MaxPool", "Reshape", "Gemm", "Relu", "Gemm", "Gemm"]` geven. Daarna probeert de check drie andere bestanden.
        """),
        L.task("Voeg de naam van de operatie van elke node toe aan de lijst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ops():
    box_ops = L.code_box("ops", lines=10)
    box_ops
    return (box_ops,)


@app.cell(hide_code=True)
def check_ops(box_ops):
    result_ops = L.check("ops", box_ops.value)
    result_ops
    return (result_ops,)


@app.cell(hide_code=True)
def hints_ops():
    L.hints(
        "ops",
        [
            "Stap 4 van het recept: elke `node` heeft een veld met de naam van de operatie, zoals `\"Gemm\"`, en het idee hierboven noemt dat veld. `ops.append` voegt de naam toe aan de lijst.",
            "Voor het kleine netwerk van het uitgewerkte voorbeeld zou de lijst `[\"Gemm\", \"Relu\"]` zijn: in de geprinte graaf staat de operatie van elke node na de `=`.",
            "`        ops.append(___)`",
        ],
        why="`ops.append(node.op_type)`. De reader bevat 12 operaties: twee keer `Conv`, `Relu` en `MaxPool` voor de layers voor afbeeldingen, drie keer `Gemm` voor de linear layers, een `Relu` na de eerste daarvan, en twee keer `Reshape`.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### In het bestand

    De demo gaat de 12 operaties van `reader.onnx` van de course één voor één langs. De lijst geeft de vorm van wat er uit elke operatie komt, met `batch` voor het vrije aantal cijfers, en hoeveel weights de operatie bevat. Daaronder: wat de gekozen operatie doet, wat erin gaat, en wat eruit komt. De balk toont het deel van alle weights in het bestand.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    demo_node = mo.ui.slider(1, 12, value=1, label="Operatie", show_value=True)
    mo.vstack([
        demo_node,
        L.task("Begin bij operatie 1, en ga alle 12 langs. Waar worden de rijen van 784 pixels vierkanten van 28 bij 28, en waar weer één rij? Welke operatie bevat bijna alle weights?"),
    ])
    return (demo_node,)


@app.cell(hide_code=True)
def demo_picture(demo_node):
    mo.Html(C.demo_picture(demo_node.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    De eerste `Reshape` maakt van elke rij van 784 pixels een vierkant van 28 bij 28, de vorm die de layers voor afbeeldingen willen; de tweede maakt van de 16 kleine vierkanten van 7 bij 7 weer één rij van 784 getallen. Alleen `Conv` en `Gemm` bevatten weights. De eerste `Gemm` is de layer `hidden` en bevat 50.240 van de 51.648: 97,3 %. `Relu`, `MaxPool` en `Reshape` hebben geen eigen weights: het bestand zegt alleen welke operatie er moet gebeuren.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Draai het bestand

        `predict(path, pixels)` krijgt het pad van een ONNX-bestand en de pixels van een aantal cijfers, één rij van 784 per cijfer. De functie moet per rij het cijfer teruggeven dat het bestand leest. `session = onnxruntime.InferenceSession(path)` leest het bestand, `name = session.get_inputs()[0].name` is de naam van de invoer, en in `scores` hoort de eerste uitvoer van het bestand: 10 scores per cijfer. `scores.argmax(axis=1)` neemt in elke rij het cijfer met de hoogste score. Vervang de `...` door de scores: de eerste uitvoer van `session.run` voor de pixels, onder de naam van de invoer, zoals in het uitgewerkte voorbeeld. De check roept `predict(C.onnx_path("reader.onnx"), C.PIXELS)` aan, met `C.PIXELS` de 1.000 testcijfers, van 0 tot 1. Dat moet de cijfers 7, 2, 1, 0, 4 enzovoort geven. Daarna probeert de check andere bestanden en andere cijfers.
        """),
        L.task("Geef de sessie de pixels onder de naam van de invoer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predict():
    box_predict = L.code_box("predict", lines=9)
    box_predict
    return (box_predict,)


@app.cell(hide_code=True)
def check_predict(box_predict):
    result_predict = L.check("predict", box_predict.value)
    result_predict
    return (result_predict,)


@app.cell(hide_code=True)
def hints_predict():
    L.hints(
        "predict",
        [
            "Stap 5 van het recept: `session.run` wil als tweede argument een dict, met de naam van elke invoer als key en de getallen als value. De naam van de ene invoer van het bestand staat in `name`, en de getallen zijn `pixels`; `scores` is dan de eerste array uit `run`.",
            "Voor het kleine netwerk van het uitgewerkte voorbeeld was het tweede argument `{\"x\": rows.numpy()}`: de invoer heet `x`.",
            "`    scores = session.run(None, ___)[0]`",
        ],
        why="`scores = session.run(None, {name: pixels})[0]`. Voor de reader is `name` gelijk aan `\"x\"`, en voor het kleine MLP `\"images\"`: met de naam uit het bestand werkt de functie voor elk bestand.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_colleague():
    mo.md(r"""
    ### Oefening 4. De app van een collega

    Een collega draait je `reader.onnx` met ONNX Runtime, in een app in C#. De app leest foto's van cijfers op papier: pixels van 0 tot 255, met donkere inkt op licht papier. Het bestand draait zonder fouten. Toch leest het bestand de meeste cijfers fout.
    """)
    return


@app.cell(hide_code=True)
def choice_colleague_cell():
    choice_colleague = L.choice(
        "colleague",
        question="Wat is de meest waarschijnlijke reden?",
        options={
            "csharp": "ONNX Runtime in C# rekent anders dan ONNX Runtime in Python",
            "right": "De pixels gaan er niet in zoals de reader leerde: van 0 tot 1, met de inkt op 1",
            "export": "De export rondde de weights af: een ONNX-bestand bewaart minder cijfers per weight dan PyTorch",
            "python": "Een ONNX-bestand werkt alleen in Python: C# heeft een eigen bestand nodig",
        },
        correct="right",
        why={
            "right": "Het bestand bevat de operaties en de weights, niet wat er eerst met de pixels moet gebeuren. De app moet de pixels schalen naar 0 tot 1 en omdraaien, zodat de inkt op 1 komt; dat hoort in `config.json`, naast het bestand.",
            "csharp": "Elke ONNX Runtime doet dezelfde operaties uit dezelfde lijst, in C# net als in Python. Wat is er anders aan de pixels van de app?",
            "export": "Het bestand bewaart elke weight als float32 van 4 bytes, net als PyTorch: in oefening 3 gaf het bestand bij alle 1.000 cijfers hetzelfde cijfer als PyTorch. Wat is er anders aan de pixels van de app?",
            "python": "Het bestand draait in de app, zonder fouten: ONNX Runtime bestaat ook voor C#. Wat is er anders aan de pixels van de app?",
        },
    )
    choice_colleague
    return (choice_colleague,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Een model inpakken: weights, instellingen en een veilig formaat](/course/open/sys-model-package?lang=nl) schreef de weights naar een safetensors-bestand, en zonder de class van het model kan niemand dat bestand gebruiken; een ONNX-bestand bevat ook de operaties, dus draait het zonder de class, en zonder PyTorch. De stappen voor de invoer horen er nog steeds naast. [Aan de edge: apparaten, sensoren en de cloud](/course/open/sys-edge-iot?lang=nl) koos waar een model draait; met een ONNX-bestand komt het model op een gateway. [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl) trainde een MLP; geëxporteerd is een MLP `Gemm`, `Relu` en `Gemm`, zoals het bestand `mlp.onnx` in oefening 2 liet zien. De volgende les is *Op een telefoon: LiteRT, Core ML en ExecuTorch*: de runtimes van telefoons, met elk een eigen bestandsformaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_colleague, result_export, result_ops, result_predict):
    L.wrap_up(result_export, result_ops, result_predict, choice_colleague)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
