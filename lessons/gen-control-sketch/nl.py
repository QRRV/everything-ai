# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-control-sketch. Route: course/route/lessen/generatief.yaml. Controles, de opgenomen run van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-control-sketch", "nl")
    C = L.checks   # de opgenomen run van de course van Stable Diffusion met een schets, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_unet():
    quick_unet = L.choice(
        "quick-unet",
        question="De denoiser van Stable Diffusion is een U-Net. Wat doet een U-Net met de latent?",
        options={
            "right": "Stap voor stap kleiner maken, en dan weer groter",
            "vectors": "Er 77 vectoren van 768 getallen van maken, één per token",
            "pixels": "Aan elke kant 8 keer groter maken, tot pixels",
            "same": "Even groot houden, en bij elk niveau ruis toevoegen",
        },
        correct="right",
        why={
            "right": "De weg omlaag maakt de latent in vier niveaus kleiner en de weg omhoog weer groter, tot een gok van de ruis met dezelfde grootte. In deze les gaat een tweede invoer de weg omlaag in.",
            "vectors": "Dat doet de text encoder met de prompt. Wat doet de denoiser met de latent? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
            "pixels": "Dat is het werk van de decoder, één keer, aan het eind. Wat doet de denoiser bij elke stap? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
            "same": "De ruis komt uit `torch.randn`, tussen de stappen. Wat gebeurt er in de U-Net met de grootte van de latent? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
        },
    )
    quick_unet
    return (quick_unet,)


@app.cell(hide_code=True)
def quick_check_cross():
    quick_cross = L.choice(
        "quick-cross",
        question="Hoe leest de denoiser van Stable Diffusion de prompt?",
        options={
            "right": "Elke plaats van de latent kijkt naar de vectoren van de prompt: cross-attention",
            "noise": "De prompt wordt aan het begin bij de beginruis opgeteld",
            "decoder": "De decoder leest de prompt aan het eind, na de laatste stap",
            "again": "De text encoder draait bij elke stap opnieuw en verandert zelf de latent, nog eerder dan de U-Net",
        },
        correct="right",
        why={
            "right": "Op 16 plaatsen in de U-Net kijkt elke plaats van de latent naar de 77 vectoren van de prompt en neemt op wat past. IP-Adapter zet in deze les naast elk van deze plaatsen een tweede cross-attention.",
            "noise": "De beginruis komt alleen uit de seed. Waar in de denoiser komt de prompt binnen? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
            "decoder": "De decoder maakt van de laatste latent pixels en leest geen prompt. Welk deel leest de vectoren bij elke stap? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
            "again": "De text encoder draait één keer per beeld. Hoe gebruikt de denoiser de vectoren? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
        },
    )
    quick_cross
    return (quick_cross,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een prompt zegt wat er in een beeld hoort, en nauwelijks waar. Woorden als *links* of *onderin* zijn een paar van de 77 tokens, en geen prompt kan zeggen hoe hoog een toren hoort te zijn of op welke hoogte de horizon ligt. Ontwerpers van een poster, een kamer of een scène in een game kennen de opbouw vaak eerder dan de details. ControlNet en de kleinere T2I-Adapter geven Stable Diffusion een tweede invoer, zoals een schets, de randen in een foto of een depth map: de tweede invoer stuurt de opbouw, en de prompt bepaalt de rest. IP-Adapter neemt een voorbeeldbeeld als deel van de prompt. In deze les teken je een schets met NumPy en zoek je uit waar de uitvoer van de adapter de U-Net in gaat. Daarna schrijf je de regel om de uitvoer op te tellen en maak je op je eigen computer beelden volgens je eigen schets.

    **Een voorbeeld uit het dagelijks leven.** Een kleurplaat geeft de lijnen, en wie kleurt kiest de kleuren: dezelfde plaat kan een vuurtoren bij zonsondergang worden of een toren in de sneeuw. De schets is de kleurplaat, en de prompt kiest de rest.
    """)
    return


@app.cell(hide_code=True)
def predict_time():
    _r = C.recorded()
    _lo, _hi = C.step_range()
    guess_time = L.guess(
        "time",
        question="De T2I-Adapter heeft 77 miljoen parameters, de U-Net 860 miljoen. Hoeveel langer duurde een beeld met een schets in de run van de course, met de 4 stappen?",
        options={
            "right": "Nauwelijks langer: de adapter draait één keer, in minder dan een seconde",
            "tenth": "Ongeveer een tiende langer, want de adapter is ongeveer een tiende van de U-Net",
            "double": "Ongeveer twee keer zo lang, want de U-Net leest nu twee invoeren",
            "four": "Ongeveer 4 keer zo lang, want bij elke stap draait de adapter naast de U-Net en daarna de U-Net zelf",
        },
        reveal=f"**Nauwelijks langer: de adapter draait één keer, in minder dan een seconde.** In de run van de course kostte de adapter {C.number(_r['adapter_seconds'], 'nl', 2)} seconde, één keer per beeld: de schets blijft bij elke stap gelijk, en de vier feature maps ontstaan al bij het begin en gaan bij elke stap erbij. Elke stap van de denoiser kostte tussen {C.number(_lo, 'nl', 1)} en {C.number(_hi, 'nl', 1)} seconden, met of zonder schets. Een ControlNet kost meer: de kopie van de weg omlaag van de U-Net, {C.millions('unet_down', 'nl')} miljoen parameters, draait bij elke stap.",
    )
    guess_time
    return (guess_time,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een tweede invoer.** Een **ControlNet**, een **T2I-Adapter** en een **IP-Adapter** voegen elk een tweede invoer toe aan een diffusion model dat al beelden heeft leren maken. Het model zelf blijft bevroren: de parameters veranderen niet, en alleen het nieuwe deel leert, van paren van een beeld en de tweede invoer erbij, zoals een foto en de randen erin. Het nieuwe deel is daardoor klein en goedkoop om te trainen, en één Stable Diffusion kan er veel van krijgen. Een klein getraind deel bij een bevroren model heet een adapter. Ook LCM-LoRA is een adapter: daarmee neemt de denoiser 4 stappen.
        """),
        mo.Html(C.ways_html("nl")),
        mo.md(r"""
        - **ControlNet** (Lvmin Zhang, Anyi Rao en Maneesh Agrawala van Stanford, 2023) maakt een trainbare kopie van de weg omlaag van de U-Net, met de 12 blokken en het middelste blok, en geeft de kopie de schets naast de latent. De uitkomsten van de kopie worden opgeteld bij de bevroren U-Net, op de plekken waar de weg omlaag de features doorgeeft aan de weg omhoog, elk via een **zero convolution**: een convolutie van 1 bij 1 waarvan de weights en de bias op 0 beginnen. Aan het begin van de training telt de kopie er precies niets bij op, en het model maakt dezelfde beelden als eerst; de training verschuift de nullen beetje bij beetje. Voor elke soort invoer bestaat een eigen ControlNet: randen, depth maps, rechte lijnen, segmentation maps en schetsen met de hand. De kopie draait bij elke stap naast de U-Net.
        - De **T2I-Adapter** (Chong Mou en anderen van Peking University en Tencent, 2023) is een eigen klein netwerk, met 77 miljoen parameters, ongeveer 300 MB. De adapter maakt van de schets vier feature maps, één per niveau van de weg omlaag van de U-Net, elk met de vorm van de features op dat niveau. Bij elke stap telt de U-Net de feature maps bij deze features op. De schets blijft gelijk, en de adapter draait één keer per beeld. Adapters voor meerdere invoeren werken samen door de feature maps op te tellen.
        - **IP-Adapter** (Hu Ye en anderen van Tencent AI Lab, 2023) neemt een voorbeeldbeeld als deel van de prompt: IP staat voor *image prompt*. De image encoder van CLIP maakt van het beeld vectoren, en elke cross-attention van de U-Net krijgt een tweede cross-attention ernaast, alleen voor deze vectoren: **decoupled cross-attention**. Alleen de nieuwe cross-attentions leren, 22 miljoen parameters. Een IP-Adapter werkt samen met een ControlNet, en de ControlNet voegt dan de opbouw toe.

        **Sterkte.** De U-Net kan de feature maps eerst met een getal vermenigvuldigen en dan pas optellen: de sterkte. Bij 0 doet de schets niets; bij 1 stuurt de hele feature map; daartussen stuurt de schets minder. Diffusers noemt de sterkte `adapter_conditioning_scale`, met `1.0` als standaard.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **ControlNet** | een trainbare kopie van de weg omlaag van een bevroren U-Net, met een tweede invoer zoals een schets; de uitkomsten gaan via zero convolutions naar de U-Net | een ControlNet voor randen |
        | **zero convolution** | een convolutie van 1 bij 1 waarvan de weights en de bias op 0 beginnen, zodat een nieuw deel aan het begin van de training niets toevoegt | waar een ControlNet aan de U-Net vastzit |
        | **T2I-Adapter** | een klein netwerk dat van een tweede invoer feature maps maakt met de vormen van de niveaus van de U-Net; de U-Net telt deze op bij de weg omlaag | de adapter van TencentARC voor schetsen, 77 miljoen parameters |
        | **IP-Adapter** | een toevoeging om een voorbeeldbeeld als deel van de prompt te gebruiken, via een tweede cross-attention naast elke cross-attention | een foto van een theepot in nieuwe scènes |
        | **decoupled cross-attention** | een tweede cross-attention naast elke cross-attention van de U-Net, alleen voor de vectoren van het voorbeeldbeeld | in IP-Adapter |
        | adapter | een klein getraind deel bij een bevroren model, om toe te voegen of weg te laten | LCM-LoRA, een T2I-Adapter |
        | bevroren | van een model: de parameters veranderen niet terwijl een nieuw deel leert | de U-Net van Stable Diffusion, naast een ControlNet |
        | schets | hier: witte lijnen op een donker beeld, 1 op een lijn en 0 elders, zo groot als het beeld | 512 bij 512 getallen |
        | sterkte | het getal waarmee de U-Net de feature maps vermenigvuldigt, en dan pas optelt | van 0 tot 1; `adapter_conditioning_scale` in Diffusers |
        | `sketch[a:b, c:d] = 1.0` | zet de rijen van `a` tot `b` en de kolommen van `c` tot `d` op 1, in de array zelf | `sketch[318:322, :] = 1.0` |
        | `zip(a, b)` | loopt naast elkaar door twee lijsten, telkens een paar | `for feature, map_ in zip(features, maps)` |

        De schuif loopt door de run van de course voor de vuurtoren van [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl), seed 0, met de T2I-Adapter van TencentARC voor schetsen en de schets van de course: een horizon onder het midden en de omtrek van een toren links. Bij elke stop gaan de feature maps keer een andere sterkte.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_strength_cell():
    def _frame(s):
        return C.explore_frame(float(s), L.lang)

    explore_strength = L.explore("strength", "sterkte", _frame, start=0.0, values=list(C.STRENGTHS), role="",
                                 task="Ga van sterkte 0 naar 1. Vanaf welke sterkte staat de vuurtoren in de omtrek van de schets?")
    explore_strength
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.vstack([
        mo.md(r"""
        Bij sterkte 0 is het beeld de vuurtoren uit *Binnen in Stable Diffusion*, pixel voor pixel: de feature maps keer 0 voegen niets toe. Vanaf 0,5 ligt de horizon waar de schets de horizon tekent, en vanaf 0,75 staat de vuurtoren in de omtrek. Hoe hoger de sterkte, hoe meer het beeld de schets volgt en hoe minder de prompt zelf bepaalt: bij 1 is de klif van de rotskust weg. Dezelfde schets met nog twee prompts, en de toren rechts, bij de sterktes 0,75 en 1:
        """),
        mo.Html(C.prompts_html("nl")),
        mo.md(r"""
        Bij 0,75 wordt de omtrek een toren van baksteen op een besneeuwde heuvel, een raket op een donkere vlakte en een vuurtoren rechts: de schets zegt waar, de prompt wat. Bij 1 worden de stenen toren en de raket donkere blokken. Een kale rechthoek zegt niets over ramen of een punt, en bij volle sterkte houdt het beeld zich aan de lijnen van het vak, met weinig keus voor de prompt. Meer details in de schets of een kleinere sterkte laten meer over aan de prompt. En waar de tijd heen gaat:
        """),
        mo.Html(C.times_html("nl")),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een beeld sturen met een schets via een T2I-Adapter:

    1. Teken de schets, zo groot als het beeld: 0 voor donker, 1 op een lijn.
    2. Laat de adapter één keer over de schets gaan: vier feature maps, met de vormen van de vier niveaus van de weg omlaag van de U-Net.
    3. Maak het beeld zoals eerst. Bij elke stap telt de U-Net aan het eind van elk niveau van de weg omlaag de feature map van dat niveau keer de sterkte bij de features op.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 van het recept, met de horizon van de schets van de course. De cel maakt met `np.zeros` een donkere schets van 512 bij 512 en zet met een slice 4 rijen vanaf rij 318 op 1: `sketch[318:322, :]` neemt deze rijen, en de `:` na de komma neemt elke kolom. `sketch.sum()` telt alle getallen van de schets op. Voer de cel uit.
    """)
    return


@app.cell
def example_horizon():
    import numpy as np

    sketch = np.zeros((512, 512))     # een donkere schets: overal 0
    sketch[318:322, :] = 1.0          # de horizon: rij 318 tot en met 321, elke kolom
    print(sketch.shape, sketch.sum())
    print(sketch[316:324, 0])         # rij 316 tot en met 323 van de eerste kolom
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De som is 2.048: 4 rijen van 512 enen. Rij 318 tot en met 321 zijn 1, de rijen erboven en eronder 0: een slice stopt één plaats eerder dan het tweede getal, en `318:322` neemt 4 rijen. Rij 318 ligt op 62% van de hoogte van het beeld, iets onder het midden, waar de horizon in de beelden van de course vanaf sterkte 0,5 ligt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_outline():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De omtrek van de toren

        `outline(sketch, top, left, bottom, right, width)` tekent de omtrek van een vak in `sketch`: vier stroken van `1.0`, elk `width` pixels dik, binnen de rijen van `top` tot `bottom` en de kolommen van `left` tot `right`. Net als bij een slice liggen `bottom` en `right` zelf net buiten het vak. De bovenste rand staat er al. Vervang in de andere drie regels de `...` in `sketch[...]` door de rijen en kolommen van de rand, en houd `return sketch` aan het eind.

        De check roept `outline(C.BLANK, 2, 3, 8, 10, 1)` aan: een donkere schets van 10 rijen van 12 getallen, met een vak van rij 2 tot 8 en van kolom 3 tot 10. Daarna nog vier, waaronder de toren van de schets van de course, `outline(C.HORIZON, 120, 100, 322, 160, 4)`, op een schets met alleen de horizon.
        """),
        L.task("Teken met NumPy de omtrek van een vak in een schets."),
    ])
    return


@app.cell(hide_code=True)
def exercise_outline():
    box_outline = L.code_box("outline", lines=7)
    box_outline
    return (box_outline,)


@app.cell(hide_code=True)
def check_outline(box_outline):
    result_outline = L.check("outline", box_outline.value)
    result_outline
    return (result_outline,)


@app.cell(hide_code=True)
def hints_outline():
    L.hints(
        "outline",
        [
            "Een vak heeft vier randen. De bovenste rand neemt de eerste `width` rijen van het vak vanaf `top`, over de kolommen van `left` tot `right`. De onderste rand is hetzelfde aan de andere kant.",
            "De onderste rand neemt de laatste `width` rijen tot `bottom`: van `bottom - width` tot `bottom`. De linker en de rechter rand nemen elke rij van het vak, `top:bottom`, en `width` kolommen aan de eigen kant.",
            "`    sketch[bottom - width:bottom, left:right] = 1.0`, `    sketch[top:bottom, left:___] = 1.0` en `    sketch[top:bottom, ___:right] = 1.0`",
        ],
        why="`sketch[bottom - width:bottom, left:right]`, `sketch[top:bottom, left:left + width]` en `sketch[top:bottom, right - width:right]` tekenen de andere drie randen. De hoeken krijgen twee keer een 1, en dat kan geen kwaad. Voor de toren van de course geeft dat een omtrek van 60 bij 202 pixels, 4 dik, op de horizon.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_maps():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een feature map voor elk niveau

        De weg omlaag van de U-Net heeft vier niveaus. Het eerste werkt op de grootte van de latent, 64 bij 64 plaatsen voor een beeld van 512 bij 512, met 320 kanalen; elk volgend niveau is aan elke kant half zo groot, met 640, 1.280 en 1.280 kanalen. De adapter maakt voor elk niveau één feature map van precies deze vorm, zodat de U-Net de feature map kan optellen. `map_shapes(size)` geeft de vier vormen voor een beeld van `size` bij `size` pixels, zoals `torch.randn` een vorm neemt: 1 voor de batch, de kanalen `c`, en twee keer `side`. `channels` bevat de vier aantallen kanalen, en `side` begint bij de zijde van de latent. Vervang in de loop de twee `...`: voeg de vorm met `shapes.append` toe aan `shapes`, en halveer `side` met `//`.

        De check roept `map_shapes(512)` aan. Daarna nog vijf groottes.
        """),
        L.task("Bepaal de vormen van de vier feature maps van de adapter."),
    ])
    return


@app.cell(hide_code=True)
def exercise_maps():
    box_maps = L.code_box("maps", lines=8)
    box_maps
    return (box_maps,)


@app.cell(hide_code=True)
def check_maps(box_maps):
    result_maps = L.check("maps", box_maps.value)
    result_maps
    return (result_maps,)


@app.cell(hide_code=True)
def hints_maps():
    L.hints(
        "maps",
        [
            "De eerste feature map heeft de zijde van de latent zelf: `side` nog zonder halveren. Na elke feature map is het volgende niveau half zo groot.",
            "Een vorm is een tuple: 1, de kanalen `c`, en twee keer `side`. Halveer met `//`, zodat `side` een geheel getal blijft.",
            "`        shapes.append((1, ___, side, side))` en `        side = side // ___`",
        ],
        why="`shapes.append((1, c, side, side))` en daarna `side = side // 2` geven voor 512 (1, 320, 64, 64), (1, 640, 32, 32), (1, 1280, 16, 16) en (1, 1280, 8, 8): de vormen van de feature maps uit de adapter in de run van de course, en van de features van de U-Net aan het eind van elk niveau van de weg omlaag.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De feature maps optellen

        Bij elke stap telt de U-Net aan het eind van elk niveau van de weg omlaag de feature map van dat niveau keer de sterkte bij de eigen features op. `steer(features, maps, strength)` doet dat voor elk niveau: `features` bevat de features van de U-Net op de niveaus, en `maps` de feature maps van dezelfde niveaus, in dezelfde volgorde. `zip(features, maps)` loopt naast elkaar door de twee lijsten, telkens een `feature` en de `map_` erbij; `map_` eindigt op een `_`, omdat `map` al een naam is in Python. Vervang de `...` door het gestuurde niveau, en `steered.append` voegt het niveau toe aan `steered`.

        De check roept `steer(C.FEATURES, C.MAPS, 0.5)` aan: twee niveaus van een kleine U-Net, de tensors (1,0, 2,0) en (3,0, 4,0, 5,0), met de feature maps (0,4, −0,2) en (1,0, 0,0, −1,0). Daarna de sterktes 0 en 1, vier niveaus met de vormen van een piepkleine U-Net, en de twee lijsten omgewisseld. In de demo na deze oefening draait de U-Net van de course je `steer` op elk niveau en bij elke stap.
        """),
        L.task("Tel de feature maps keer de sterkte op bij de niveaus van de U-Net."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=6)
    box_steer
    return (box_steer,)


@app.cell(hide_code=True)
def check_steer(box_steer):
    result_steer = L.check("steer", box_steer.value)
    result_steer
    return (result_steer,)


@app.cell(hide_code=True)
def hints_steer():
    L.hints(
        "steer",
        [
            "De eigen features van de U-Net blijven, en de feature map komt erbovenop. Bij sterkte 0 hoort de uitkomst `feature` zelf te zijn.",
            "Vermenigvuldig de feature map met `strength`, en tel het resultaat op bij `feature`. Twee tensors met dezelfde vorm tellen plaats voor plaats op.",
            "`        steered.append(feature + ___ * map_)`",
        ],
        why="`feature + strength * map_` geeft voor de niveaus van de check bij sterkte 0,5 (1,2, 1,9) en (3,5, 4,0, 4,5). Met de echte feature maps zijn de features van de U-Net op het eerste niveau 2 × 320 × 64 × 64, één voor de negative prompt en één voor de prompt, en de feature map is 1 × 320 × 64 × 64: met broadcasting telt PyTorch de ene feature map bij allebei op.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Maak een beeld met je eigen schets

    Zet de toren en de horizon met de schuiven, en druk op de knop: Stable Diffusion 1.5 maakt op je eigen computer een beeld volgens je schets. Je `outline` tekent de toren, en de U-Net telt de feature maps op met je `steer`. De functies van de course nemen de plaats in van je functies, zolang je functies nog niet slagen voor de check. In de run van de course kostte een beeld ongeveer {C.number(C.runs()["strength-1"]["seconds"], "nl")} seconden op een processor met vier kernen, en het model heeft ongeveer 6 GB geheugen nodig. Stond Stable Diffusion al op je computer door een eerdere les van dit domein? Dan is alleen de T2I-Adapter nog nodig, 308 MB.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label=f"Download Stable Diffusion 1.5 en de T2I-Adapter ({C.number(imagegen.size_mb(adapter=True) / 1000, 'nl', 1)} GB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    imagegen.download_or_stop(get_button, {
        "ask": "*Stable Diffusion 1.5 of de T2I-Adapter staat nog niet op je computer. De knop downloadt wat ontbreekt één keer van Hugging Face, in vaste versies: `stable-diffusion-v1-5/stable-diffusion-v1-5` onder de licentie CreativeML OpenRAIL-M, LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`) onder openrail++, TAESD (`madebyollin/taesd`) onder de MIT-licentie, en de T2I-Adapter voor schetsen (`TencentARC/t2iadapter_sketch_sd15v2`, 308 MB) onder de licentie `Apache-2.0`.*",
        "busy": "**Bezig met downloaden:** {done} van {total} MB …",
        "no_net": "*De download is niet gelukt: Hugging Face was niet bereikbaar, of de verbinding viel weg. Controleer je verbinding, en klik opnieuw.*",
        "not_pinned": "*De download is niet gelukt: het bestand dat binnenkwam is niet het vastgezette bestand van de course, en de course heeft het weggegooid. Klik opnieuw; gebeurt het weer, meld het dan op GitHub.*",
        "no_room": "*De download is niet gelukt: er is op je schijf geen ruimte voor de bestanden. Maak ruimte, en klik opnieuw.*",
        "failed": "*De download is niet gelukt ({why}). Klik opnieuw.*",
    }, adapter=True)
    mo.md("*Stable Diffusion 1.5 en de T2I-Adapter zijn gedownload.*")
    return


@app.cell(hide_code=True)
def controls_cell():
    left_slider = mo.ui.slider(0, C.SIZE - C.TOWER_WIDE - 4, step=4, value=C.TOWER[1], show_value=True, label="Linkerkant van de toren")
    top_slider = mo.ui.slider(8, 480, step=4, value=C.TOWER[0], show_value=True, label="Top van de toren")
    horizon_slider = mo.ui.slider(100, 500, step=2, value=C.HORIZON, show_value=True, label="Rij van de horizon")
    strength_slider = mo.ui.slider(0.0, 1.0, step=0.05, value=1.0, show_value=True, label="Sterkte")
    prompt_box = mo.ui.text_area(value=C.PROMPT, label="Je prompt", rows=2, full_width=True)
    seed_box = mo.ui.number(start=0, stop=1000000, value=0, label="Seed")
    make_button = mo.ui.run_button(label="Maak het beeld met mijn schets")
    mo.vstack([left_slider, top_slider, horizon_slider, strength_slider, prompt_box, seed_box, make_button])
    return horizon_slider, left_slider, make_button, prompt_box, seed_box, strength_slider, top_slider


@app.cell(hide_code=True)
def sketch_cell(box_outline, horizon_slider, left_slider, result_outline, top_slider):
    _mine = result_outline.state == "correct"
    _outline = C.learner_function(box_outline.value, "outline") if _mine else C.outline
    mo.Html(C.sketch_html(_outline, _mine, left_slider.value, top_slider.value, horizon_slider.value, L.lang))
    return


@app.cell(hide_code=True)
def demo_picture(box_outline, box_steer, horizon_slider, left_slider, make_button, prompt_box, result_outline,
                 result_steer, seed_box, strength_slider, top_slider):
    if not imagegen.downloaded(adapter=True):
        _out = mo.md("*Download eerst Stable Diffusion 1.5 en de T2I-Adapter, met de knop hierboven.*")
    elif not make_button.value:
        _out = mo.md("*Druk op de knop om het beeld met je schets te maken.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Schrijf eerst een prompt in het vak.*")
    else:
        _outline = C.learner_function(box_outline.value, "outline") if result_outline.state == "correct" else C.outline
        _mine = result_steer.state == "correct"
        _steer = C.learner_function(box_steer.value, "steer") if _mine else C.steer
        _who = "je `steer`" if _mine else "de `steer` van de course, omdat je eigen `steer` nog niet slaagt voor de check"
        _picture = mo.Html(C.demo(_outline, _steer, left_slider.value, top_slider.value, horizon_slider.value,
                                  strength_slider.value, prompt_box.value, int(seed_box.value),
                                  lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*De feature maps zijn opgeteld met {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_diffusers():
    mo.md(r"""
    ### Hetzelfde in Diffusers

    In Diffusers van Hugging Face komt een T2I-Adapter naast de delen van Stable Diffusion. Met de schets als grijs beeld ziet dat er zo uit. Je hoeft de code niet uit te voeren, want Diffusers hoort niet bij de course:

    ```python
    import torch
    from diffusers import StableDiffusionAdapterPipeline, T2IAdapter
    from PIL import Image

    adapter = T2IAdapter.from_pretrained("TencentARC/t2iadapter_sketch_sd15v2")
    pipe = StableDiffusionAdapterPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", adapter=adapter)
    sketch_image = Image.fromarray((sketch * 255).astype("uint8"))   # de schets als grijs beeld
    image = pipe("a lighthouse on a rocky coast, watercolor, at sunset", image=sketch_image,
                 adapter_conditioning_scale=1.0, generator=torch.manual_seed(0)).images[0]
    ```

    `T2IAdapter.from_pretrained` downloadt de adapter, en `StableDiffusionAdapterPipeline` zet de adapter naast de delen van Stable Diffusion. `image` is de schets, en `adapter_conditioning_scale` de sterkte: Diffusers vermenigvuldigt de feature maps van de adapter met dit getal, en de U-Net telt de uitkomst dan op, net als je `steer`. Een lijst van adapters met elk een eigen gewicht laat meerdere invoeren tegelijk sturen. De course schrijft de adapter zelf uit in PyTorch, in `everything_ai.stable_diffusion`, met dezelfde naam voor elk onderdeel: het gedownloade bestand past zonder aanpassingen.

    ### Oefening 4. Welke toevoeging?
    """)
    return


@app.cell(hide_code=True)
def choice_example_cell():
    choice_example = L.choice(
        "example",
        question="Je ontwierp een theepot en hebt één foto ervan. Je wilt beelden van deze theepot in nieuwe scènes, elk met een eigen prompt. Welke toevoeging past het best?",
        options={
            "right": "IP-Adapter, met de foto naast elke prompt",
            "sketch": "Een T2I-Adapter voor schetsen, met de omtrek van de theepot",
            "prompt": "Een langere prompt met een uitgebreide beschrijving van de theepot",
            "edges": "Een ControlNet voor randen, met de randen van de foto, zodat elk beeld de opbouw van de foto houdt",
        },
        correct="right",
        why={
            "right": "IP-Adapter leest de foto via de image encoder van CLIP en een tweede cross-attention, en de beelden nemen het uiterlijk van de theepot over, terwijl elke prompt de scène kiest. Een ControlNet erbij kan ook nog een opbouw toevoegen.",
            "sketch": "Een omtrek geeft de vorm en de plek, maar niet de kleuren of het patroon van de theepot. Welke toevoeging leest wat de foto laat zien?",
            "prompt": "Woorden komen in de buurt, maar zelden bij precies deze ene theepot. Welke toevoeging neemt de foto zelf als deel van de prompt?",
            "edges": "De randen van de foto leggen de opbouw van de foto vast in elk beeld, en de scènes kunnen nauwelijks veranderen. Welke toevoeging neemt het uiterlijk van de theepot over, en laat de scène aan de prompt?",
        },
    )
    choice_example
    return (choice_example,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De U-Net uit [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl) krijgt hier een tweede invoer: een T2I-Adapter telt feature maps op bij de weg omlaag, een ControlNet zet er een kopie van de weg omlaag naast, en een IP-Adapter zet een tweede cross-attention naast de cross-attention voor de prompt, de attention uit [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl). De prompt uit [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) zegt nog steeds wat er in het beeld komt, en de schets zegt nu waar. De schets is een array van NumPy en ontstaat met de slices uit [Delen van een array kiezen](/course/open/np-indexing?lang=nl). De ene feature map voor beide rijen van de U-Net komt uit de broadcasting van [Broadcasting](/course/open/np-broadcasting?lang=nl). De adapter laadt de gedownloade weights zoals in [Een pretrained model gebruiken](/course/open/torch-pretrained?lang=nl), terwijl Stable Diffusion de eigen weights houdt. Verderop in dit domein laat *Beelden en woorden in één ruimte: CLIP* zien hoe de image encoder en de text encoder van CLIP leerden om een beeld en het bijschrift dicht bij elkaar te zetten: de vectoren voor IP-Adapter.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_example, result_maps, result_outline, result_steer):
    L.wrap_up(result_outline, result_maps, result_steer, choice_example)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
