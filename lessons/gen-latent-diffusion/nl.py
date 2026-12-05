# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-latent-diffusion. Route: course/route/lessen/generatief.yaml. Checks, de opgenomen run van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-latent-diffusion", "nl")
    C = L.checks   # de opgenomen run van Stable Diffusion, de vervangende delen en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl) en [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_denoiser():
    quick_denoiser = L.choice(
        "quick-denoiser",
        question="Het netwerk van de spiraal kreeg een punt met ruis en het niveau. Wat gaf het netwerk terug?",
        options={
            "right": "De gok van de ruis in het punt",
            "clean": "Het schone punt, in één stap vanaf elk niveau",
            "level": "Het niveau van het punt",
            "fresh": "Nieuwe ruis uit `torch.randn`, om door het punt te mengen voor het volgende niveau",
        },
        correct="right",
        why={
            "right": "Het netwerk gokte de ruis, en de weg terug rekende met de gok het schone punt uit. De denoiser van Stable Diffusion doet hetzelfde, in een klein beeld van getallen in plaats van een punt.",
            "clean": "De weg terug rekende het schone punt uit, maar vanuit iets wat het netwerk gaf. Wat vergeleek de loss? Zie [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl).",
            "level": "Het niveau ging erin, naast het punt. Wat kwam eruit, en waarmee vergeleek de loss de uitkomst? Zie [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl).",
            "fresh": "De weg terug van de spiraal trok helemaal geen nieuwe ruis. Wat gokte het netwerk? Zie [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl).",
        },
    )
    quick_denoiser
    return (quick_denoiser,)


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="Je houdt de prompt, de negative prompt en de instellingen, en verandert alleen de seed. Wat verandert er?",
        options={
            "right": "De willekeurige getallen waar het beeld mee begint, en daarmee het beeld",
            "prompt": "Hoe het model de prompt leest",
            "steps": "Het aantal stappen van het model",
            "nothing": "Niets, want dezelfde prompt met dezelfde instellingen geeft altijd hetzelfde beeld",
        },
        correct="right",
        why={
            "right": "De seed legt de willekeurige getallen vast waar het beeld mee begint. In deze les zie je waar de getallen naartoe gaan: een klein beeld van ruis, getrokken met `torch.randn` direct nadat de seed is gezet.",
            "prompt": "De prompt wordt bij elke seed op dezelfde manier gelezen. Wat bepaalt de seed? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
            "steps": "De stappen zijn een eigen instelling, 4 in de pipeline van de course. Wat bepaalt de seed? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
            "nothing": "Vier seeds gaven vier verschillende vuurtorens bij één prompt. Waarin verschilden de beelden? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl) ging een netwerk van pure ruis terug naar punten in een spiraal: 2 getallen per punt, 50 stappen, en de spiraal verscheen vanzelf. Een beeld van 512 bij 512 pixels heeft 786.432 getallen, de denoiser van Stable Diffusion heeft 860 miljoen parameters, en het beeld moet een prompt volgen. Stable Diffusion pakt beide aan met drie delen: een text encoder maakt van de prompt vectoren, een denoiser haalt ruis uit een klein beeld van 16.384 getallen en leest intussen de vectoren, en een decoder maakt aan het eind de pixels. Veel beeld- en videogeneratoren zijn zo gebouwd. In deze les haal je de drie delen uit elkaar, schrijf je de loop om de delen te verbinden, en laat je de loop lopen op je eigen computer.

    **Een voorbeeld uit het dagelijks leven.** Een architect probeert een huis niet uit met bakstenen. Eerst komt er een tekening, op een vel papier op kleine schaal, waar een verandering één streep met het potlood kost; een aannemer maakt er pas een huis van als de tekening klopt. Stable Diffusion tekent in een klein beeld van getallen, en de decoder is de aannemer.
    """)
    return


@app.cell(hide_code=True)
def predict_time():
    guess_time = L.guess(
        "time",
        question="In de run van de course duurde een beeld van de vuurtoren ongeveer 35 seconden. Welk deel kostte de meeste tijd?",
        options={
            "right": "De denoiser, met de 4 stappen",
            "decoder": "De decoder: de 786.432 getallen van het beeld maken",
            "encoder": "De text encoder: de prompt lezen",
            "same": "Alle drie ongeveer even lang",
        },
        reveal="**De denoiser, met de 4 stappen:** 24,9 van de 35,3 seconden, ongeveer 6 per stap. De decoder volgt op korte afstand: 10,3 seconden voor één keer, zo lang als bijna twee stappen van de denoiser, want de laatste layers van de decoder werken op alle 512 bij 512 plaatsen van het beeld, met 128 getallen of meer op elke plaats. De text encoder duurde 0,1 seconde.",
    )
    guess_time
    return (guess_time,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Diffusie in een kleine ruimte.** Een **latent diffusion model** is een diffusion model dat ruis niet uit het beeld haalt maar uit een **latent**, een klein beeld van getallen waaruit een decoder het beeld maakt. Bij Stable Diffusion 1.5 hoort bij een beeld van 512 bij 512 pixels een latent van 64 bij 64 plaatsen met 4 getallen op elke plaats, de 4 kanalen: één plaats staat voor 8 bij 8 pixels. Dat zijn 16.384 getallen in plaats van 786.432, 48 keer minder, en elke stap van de denoiser werkt op de kleine latent. In 2021 lieten Robin Rombach en collega's zien dat de beelden er nauwelijks slechter van worden.

        De latent komt uit een **autoencoder**, een netwerk dat getraind is om een beeld met de encoder te verkleinen tot een latent, en met de decoder het beeld weer te maken. Stable Diffusion gebruikt de twee helften los: het trainen verkleint de trainingsbeelden tot latents en mengt daar ruis door, en voor het maken van een beeld is slechts de decoder nodig, aan het eind. Een beeld kost drie delen:
        """),
        mo.Html(C.parts_html("nl")),
        mo.md(r"""
        - De **text encoder** maakt van de prompt vectoren, zoals de embeddings van [Embeddings: betekenis als coördinaten](/course/open/ml-embeddings-idea?lang=nl) van woorden coördinaten maken. Stable Diffusion gebruikt de text encoder van CLIP, met 123 miljoen parameters: elk van de 77 tokens van de prompt wordt een vector van 768 getallen, en elke vector weet welke woorden eromheen staan. De text encoder draait één keer per beeld, voor de prompt en voor de negative prompt.
        - De **denoiser** is een **U-Net**, een netwerk dat de input stap voor stap kleiner en daarna weer groter maakt, met 860 miljoen parameters, gebouwd uit de convoluties van [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl), en gokt de ruis in de latent, zoals het netwerk van de spiraal deed. De denoiser leest de prompt via **cross-attention**, attention waarbij het ene ding naar het andere kijkt: net als in [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl) kijkt elke plaats van de latent naar de 77 vectoren en neemt op wat erbij past, op 16 plekken in het U-Net.
        - De **decoder** van de autoencoder maakt van de laatste latent het beeld, 512 bij 512 pixels met elk 3 kleuren.

        **Guidance.** Bij elke stap gokt de denoiser de ruis twee keer: ε₋ voor de negative prompt en ε₊ voor de prompt. Guidance, met het getal g, gaat van de eerste gok voorbij de tweede:
        """),
        L.formula(r"\varepsilon = \varepsilon_- + g\,(\varepsilon_+ - \varepsilon_-)"),
        mo.md(r"""
        Met g = 1 is dat de gok voor de prompt, en doet de negative prompt niets; de pipeline van de course gebruikt g = 2.

        **Vier niveaus van duizend.** Stable Diffusion trainde met ruis op 1.000 niveaus, van 0 tot 999. Met LCM-LoRA neemt het model 4 stappen, op de niveaus 999, 759, 499 en 259. Elke stap gokt de schone latent, en mengt bij elke stap behalve de laatste verse ruis er weer door, tot het niveau van de volgende stap: bij niveau 759 is nog een deel 0,05 van het beeld over, bij 499 0,28 en bij 259 0,66. Anders dan de weg terug van de spiraal trekken deze stappen nieuwe ruis uit `torch.randn`. De seed wordt één keer gezet, voor de beginruis, en dan geeft dezelfde seed hetzelfde beeld.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **latent diffusion model** | een diffusion model dat ruis haalt uit de kleine latent van een autoencoder in plaats van uit het beeld, met een decoder om aan het eind het beeld te maken | Stable Diffusion |
        | **latent** | het kleine beeld van getallen waar de denoiser op werkt, en waaruit de decoder het beeld maakt | 1 × 4 × 64 × 64 voor een beeld van 512 bij 512 |
        | **autoencoder** | een netwerk dat de input verkleint met een encoder en weer maakt met een decoder | de autoencoder van Stable Diffusion, aan elke kant 8 keer kleiner |
        | **text encoder** | het deel dat een tekst, zoals een prompt, omzet in vectoren voor de rest van het model | de text encoder van CLIP: 77 vectoren van 768 getallen |
        | **cross-attention** | attention waarbij het ene ding naar het andere kijkt: elke plaats van de latent naar de vectoren van de prompt | in het U-Net van Stable Diffusion |
        | **Diffusers** | het package van Hugging Face voor diffusion models: een pipeline-object bevat de delen en draait de loop | `StableDiffusionPipeline` |
        | **recaptioning** | een captioning model nieuwe bijschriften laten schrijven voor de beelden waar een model op traint | de bijschriften van DALL-E 3 |
        | bijschrift | de tekst bij een beeld | de alt-tekst van een beeld op een webpagina |
        | g, guidance | hoe ver de stap gaat vanaf de gok voor de negative prompt, voorbij de gok voor de prompt | 2 in de pipeline van de course |
        | `torch.manual_seed(seed)` | zet de willekeurige getallen van PyTorch vast, zodat `torch.randn` na dezelfde seed dezelfde getallen geeft | `torch.manual_seed(0)` |
        | `latent.numel()` | het aantal getallen in een tensor | 16.384 voor de latent van 512 bij 512 |

        De schuif gaat door de run van de course met de vuurtoren van [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl), seed 0: de latent voor stap 1 en na elke stap, als de 4 kanalen in grijs, van donker bij −3,2 tot licht bij 3,2, en het beeld dat de decoder ervan maakt.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_latent_cell():
    def _frame(i):
        return C.explore_frame(int(i), L.lang)

    explore_latent = L.explore("latent", "stappen gedaan", _frame, start=0, values=C.MOMENTS, role="",
                               task="Ga van de beginruis naar stap 4. Na welke stap zie je de vuurtoren voor het eerst, in de kanalen en in het beeld van de decoder?")
    explore_latent
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.vstack([
        mo.md(r"""
        Na stap 1 staat de latent op niveau 759, waar slechts 5% beeld is, en je ziet nauwelijks iets. Na stap 2 komen de kust en de vuurtoren door de ruis heen, op niveau 499; na stap 3 zijn de kust en de vuurtoren duidelijk. Na stap 4 is de ruis weg, en lijken de kanalen op een kleine, ruwe versie van het beeld: elke plaats van de latent staat voor een stukje van 8 bij 8 pixels, en de decoder vult de details in.

        Waar de tijd heen gaat, in dezelfde run:
        """),
        mo.Html(C.times_html("nl")),
        mo.md(r"""
        Elke stap van de denoiser duurt ongeveer 6 seconden: een netwerk met 860 miljoen parameters, op 2 latents, één voor de negative prompt en één voor de prompt. Op de 786.432 getallen van het beeld zelf zou elke stap veel meer kosten.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een beeld maken met een latent diffusion model:

    1. Draai de text encoder één keer, op de prompt en de negative prompt: 2 keer 77 vectoren van 768 getallen.
    2. Zet de seed, en trek de beginruis in de vorm van de latent: 1 × 4 × 64 × 64 voor 512 bij 512 pixels.
    3. Neem de stappen van de denoiser, elk vanuit de latent van de vorige stap: gok de ruis voor de negative prompt en voor de prompt, meng de twee gokken met guidance, en stap omlaag naar het volgende niveau.
    4. Draai de decoder één keer, op de laatste latent: dat is het beeld.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept, en hoeveel getallen erin zitten. De cel zet seed 0 en trekt de beginruis van de run van de course met `torch.randn`; `latent.numel()` telt de getallen, `//` deelt tot een geheel getal, en `latent[0, :, 0, 0]` pakt de 4 kanalen van de plaats linksboven. Voer de cel uit.
    """)
    return


@app.cell
def example_latent():
    import torch

    torch.manual_seed(0)
    latent = torch.randn((1, 4, 64, 64))   # de beginruis van seed 0
    print(latent.shape, latent.numel())
    picture = 512 * 512 * 3                 # de getallen van een beeld van 512 bij 512 pixels
    print(picture, picture // latent.numel())
    print(latent[0, :, 0, 0])               # de 4 getallen van de plaats linksboven
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De latent heeft 16.384 getallen en het beeld 786.432: 48 keer meer. De verhouding is bij elke grootte hetzelfde, want het beeld heeft 3 kleuren waar de latent 4 kanalen heeft, op 8 × 8 = 64 keer meer plaatsen. De 4 getallen linksboven (−1,13, 1,95, 0,27 en −1,09) zijn het begin van de plaats waaruit de 8 bij 8 pixels linksboven van de vuurtoren komen: dezelfde beginruis als aan het begin van de schuif.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_shape():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De vorm van de latent

        `latent_shape(width, height)` krijgt de grootte van een beeld in pixels en geeft de vorm van de latent, zoals `torch.randn` een vorm neemt: 1 voor één beeld, de 4 `channels`, dan de hoogte en de breedte, elk gedeeld door de `factor` 8. Vervang de `...` na `return`. Gebruik `//`, dat deelt tot een geheel getal.

        De check roept `latent_shape(768, 512)` aan: een beeld van 768 pixels breed en 512 hoog. Daarna nog vijf groottes.
        """),
        L.task("Bepaal de vorm van de latent voor een beeld."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shape():
    box_shape = L.code_box("shape", lines=5)
    box_shape
    return (box_shape,)


@app.cell(hide_code=True)
def check_shape(box_shape):
    result_shape = L.check("shape", box_shape.value)
    result_shape
    return (result_shape,)


@app.cell(hide_code=True)
def hints_shape():
    L.hints(
        "shape",
        [
            "Stap 2 van het recept heeft deze vorm nodig. Een tensor van PyTorch bewaart een beeld als rijen en daarbinnen kolommen: de hoogte komt voor de breedte.",
            "Eén plaats van de latent staat voor 8 bij 8 pixels, en elke kant is het aantal pixels gedeeld door 8: `512 // 8` is 64. De batch van één beeld komt eerst en de kanalen daarna.",
            "`    return (1, ___, height // factor, ___ // factor)`",
        ],
        why="`(1, channels, height // factor, width // factor)` geeft (1, 4, 64, 96) voor 768 bij 512: 24.576 getallen, 48 keer minder dan de 1.179.648 getallen van het beeld. De verhouding is altijd 48: 3 kleuren tegen 4 kanalen, op 64 keer minder plaatsen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_guide():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Guidance

        Bij elke stap gokt de denoiser de ruis twee keer: `noise_negative` voor de negative prompt en `noise_prompt` voor de prompt. `guide(noise_negative, noise_prompt, guidance)` mengt de twee met de formule van *Het idee*: de functie begint bij `noise_negative` en gaat `guidance` keer het verschil `difference` van `noise_negative` naar `noise_prompt`. Vervang de twee `...`.

        De check roept `guide(C.NEG, C.POS, 2.0)` aan: twee gokken van 2 getallen, (0,2, −0,4) voor de negative prompt en (0,5, 0,1) voor de prompt. Daarna guidance 1, guidance 0, de twee gokken omgedraaid, en gokken met de vorm 1 × 4 × 2 × 2 bij guidance 7,5.
        """),
        L.task("Schrijf guidance: weg van de negative prompt, voorbij de prompt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_guide():
    box_guide = L.code_box("guide", lines=4)
    box_guide
    return (box_guide,)


@app.cell(hide_code=True)
def check_guide(box_guide):
    result_guide = L.check("guide", box_guide.value)
    result_guide
    return (result_guide,)


@app.cell(hide_code=True)
def hints_guide():
    L.hints(
        "guide",
        [
            "De stap begint bij de gok voor de negative prompt en gaat in de richting van de gok voor de prompt. Met guidance 1 moet de stap precies op `noise_prompt` uitkomen.",
            "`difference` is `noise_prompt` min `noise_negative`. Ga daarna `guidance` keer zo ver, vanaf `noise_negative`.",
            "`    difference = noise_prompt - ___` en `    return ___ + guidance * difference`",
        ],
        why="`noise_negative + guidance * (noise_prompt - noise_negative)` geeft (0,8, 0,6) bij guidance 2: vanaf de gok voor de negative prompt twee keer de weg naar de gok voor de prompt. De pipeline van de course mengt de twee gokken met deze regel, bij elke stap.",
    )
    return


@app.cell(hide_code=True)
def text_after_guide():
    mo.vstack([
        mo.md(r"""
        De haven van [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) met de negative prompt *boats*, bij drie guidances:
        """),
        mo.Html(C.guidance_html("nl")),
        mo.md(r"""
        Met guidance 1 doet de negative prompt niets: er liggen boten op het water. De denoiser hoeft dan slechts één keer per stap te gokken, en het beeld duurde 23,1 seconden in plaats van 35,4. Met guidance 2 zijn de boten weg. Met guidance 4 gaat de stap te ver: de kleuren zijn fel en de details zijn weg. Voor LCM-LoRA raadt Hugging Face een guidance tussen 1 en 2 aan.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_make():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De loop van de drie delen

        `make(prompt, negative, seed, parts)` maakt een beeld met de stappen van het recept. `parts` bevat de drie delen:

        - `parts.encode(prompt, negative)` draait de text encoder, en geeft `context`: de vectoren van de prompt en van de negative prompt;
        - `parts.denoise(latent, step, context)` neemt stap `step` van de denoiser, van 0, bij de meeste ruis, tot 3, en geeft de latent voor de volgende stap;
        - `parts.decode(latent)` draait de decoder, en geeft het beeld.

        Vervang de vier `...`. `torch.manual_seed(seed)` staat er al; de beginruis komt direct daarna, uit `torch.randn`, en het vak kent de `latent_shape` van de course. `for step in range(parts.steps)` gaat door de 4 stappen.

        De check roept `make(C.PROMPT, "", 0, C.PARTS)` aan: de vuurtoren van de schuif, met vervangende delen. Deze delen draaien geen model, maar schrijven op waarmee je `make` de delen aanroept, en in welke volgorde. Daarna nog drie prompts en seeds. In de demo na deze oefening draait je `make` met de echte delen.
        """),
        L.task("Verbind de text encoder, de denoiser en de decoder in een loop."),
    ])
    return


@app.cell(hide_code=True)
def exercise_make():
    box_make = L.code_box("make", lines=10)
    box_make
    return (box_make,)


@app.cell(hide_code=True)
def check_make(box_make):
    result_make = L.check("make", box_make.value)
    result_make
    return (result_make,)


@app.cell(hide_code=True)
def hints_make():
    L.hints(
        "make",
        [
            "Volg het recept: de text encoder één keer, voor de loop; dan de beginruis; in de loop een stap vanuit de latent van de vorige stap; en de decoder één keer, na de loop.",
            "`latent_shape(512, 512)` geeft de vorm van de beginruis, en `torch.randn` neemt de vorm. In de loop neemt de latent van `parts.denoise` de plaats in van `latent`.",
            "`    context = parts.encode(prompt, ___)`, `    latent = torch.randn(latent_shape(512, 512))`, `        latent = parts.denoise(latent, ___, context)` en `    return parts.decode(___)`",
        ],
        why="De text encoder draait één keer, de denoiser 4 keer, elke stap vanuit de latent van de vorige stap, en de decoder één keer. Met de echte delen geeft deze `make` dezelfde pixels als de beeldgenerator van [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) bij dezelfde prompt en seed.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Een beeld maken met je eigen make

    Druk op de knop, en je `make` draait met de echte delen van Stable Diffusion 1.5 op je eigen computer, met je `guide` voor guidance; zolang je functies nog niet slagen voor de check, nemen de functies van de course de plaats in. Na elk deel zie je hoe lang het duurde, en na elke stap het ruwe beeld van TAESD, de kleine decoder van [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl). In de run van de course duurden de drie delen {C.number(C.total(), "nl", 1)} seconden op een processor met vier kernen, en het model heeft ongeveer 6 GB geheugen nodig. Heb je Stable Diffusion al eerder gedownload, dan staat het model al op je computer.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label="Stable Diffusion 1.5 downloaden (2,3 GB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    imagegen.download_or_stop(get_button, {
        "ask": "*Stable Diffusion 1.5 staat nog niet op je computer. De knop downloadt het model één keer van Hugging Face, in vaste versies, 2,3 GB: `stable-diffusion-v1-5/stable-diffusion-v1-5` onder de licentie CreativeML OpenRAIL-M, LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`) onder openrail++, en TAESD (`madebyollin/taesd`) onder de MIT-licentie.*",
        "busy": "**Bezig met downloaden:** {done} van {total} MB …",
        "no_net": "*De download is niet gelukt: Hugging Face was niet bereikbaar, of de verbinding viel weg. Controleer je verbinding, en klik opnieuw.*",
        "not_pinned": "*De download is niet gelukt: het bestand dat binnenkwam is niet het vastgezette bestand van de course, en de course heeft het weggegooid. Klik opnieuw; gebeurt het weer, meld het dan op GitHub.*",
        "no_room": "*De download is niet gelukt: er is op je schijf geen ruimte voor 2,3 GB. Maak ruimte, en klik opnieuw.*",
        "failed": "*De download is niet gelukt ({why}). Klik opnieuw.*",
    })
    mo.md("*Stable Diffusion 1.5 is gedownload.*")
    return


@app.cell(hide_code=True)
def prompt_box_cell():
    prompt_box = mo.ui.text_area(value=C.PROMPT, label="Je prompt", rows=3, full_width=True)
    negative_box = mo.ui.text(value="", label="Negative prompt", full_width=True)
    seed_box = mo.ui.number(start=0, stop=1000000, value=0, label="Seed")
    make_button = mo.ui.run_button(label="Maak het beeld met mijn make")
    mo.vstack([prompt_box, negative_box, seed_box, make_button])
    return make_button, negative_box, prompt_box, seed_box


@app.cell(hide_code=True)
def demo_picture(box_guide, box_make, make_button, negative_box, prompt_box, result_guide, result_make, seed_box):
    if not imagegen.downloaded():
        _out = mo.md("*Download eerst Stable Diffusion 1.5, met de knop hierboven.*")
    elif not make_button.value:
        _out = mo.md("*Druk op de knop om het beeld te maken met je `make`.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Schrijf eerst een prompt in het vak.*")
    else:
        _mine = result_make.state == "correct"
        _make = C.learner_function(box_make.value, "make") if _mine else C.make
        _mix = C.learner_function(box_guide.value, "guide") if result_guide.state == "correct" else C.guide
        _who = "je `make`" if _mine else "de `make` van de course, want je eigen `make` slaagt nog niet voor de check"
        _picture = mo.Html(C.demo(_make, _mix, prompt_box.value, negative_box.value, int(seed_box.value),
                                  lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*Gemaakt met {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_diffusers():
    mo.md(r"""
    ### Hetzelfde in Diffusers

    **Diffusers** is het package van Hugging Face voor diffusion models: een pipeline-object bevat de delen, en één aanroep draait de hele loop van je `make`. Met LCM-LoRA ziet dat er zo uit. Je hoeft het niet te draaien, want Diffusers hoort niet bij de course:

    ```python
    import torch
    from diffusers import LCMScheduler, StableDiffusionPipeline

    pipe = StableDiffusionPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5")
    pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)   # de niveaus van de stappen van LCM
    pipe.load_lora_weights("latent-consistency/lcm-lora-sdv1-5")
    image = pipe("a lighthouse on a rocky coast, watercolor, at sunset", num_inference_steps=4,
                 guidance_scale=2.0, generator=torch.manual_seed(0)).images[0]
    ```

    `StableDiffusionPipeline.from_pretrained` downloadt de delen. `pipe.text_encoder`, `pipe.unet` en `pipe.vae` zijn de text encoder, de denoiser en de autoencoder, en `pipe.scheduler` bepaalt de niveaus van de stappen: `LCMScheduler.from_config` geeft de stappen van LCM, en `pipe.load_lora_weights` voegt LCM-LoRA toe. `num_inference_steps` is het aantal stappen, `guidance_scale` de guidance, en `.images[0]` het eerste beeld. De eigen code van de course, in `everything_ai.stable_diffusion`, schrijft dezelfde delen uit in PyTorch, met dezelfde naam voor elk deel en elke layer, en de gedownloade bestanden passen zonder aanpassingen.
    """)
    return


@app.cell(hide_code=True)
def text_training():
    mo.md(r"""
    ### Waar Stable Diffusion van leerde

    Een text encoder en een denoiser leren wat bij *a lighthouse at sunset* hoort uit beelden met een bijschrift, een tekst over wat er op het beeld staat. Stable Diffusion leerde van LAION-5B: 5,85 miljard beelden van webpagina's, elk met de alt-tekst erbij, de tekst bij een beeld op een webpagina voor wie het beeld niet kan zien; 2,32 miljard van de teksten zijn Engels. Christoph Schuhmann en collega's verzamelden de beelden uit **Common Crawl**, een archief van het web, en hielden een beeld met de tekst alleen als CLIP vond dat de tekst bij het beeld paste: een cosine similarity van minstens 0,28, voor Engels. Versie 1.5 trainde daarna nog 595.000 stappen op 512 bij 512 pixels, op een deel van LAION dat een model op schoonheid had gescoord, en bij 10% van de beelden bleef het bijschrift weg. Zo leerde de denoiser de ruis ook zonder prompt te gokken: de gok waar guidance bij begint als de negative prompt leeg is.

    Alt-teksten zijn kort, en zeggen vaak weinig over wat er op het beeld staat, of iets wat niet klopt. Een model leert dan wat mensen naast een beeld schrijven, niet wat het beeld laat zien. Voor DALL-E 3 trainden James Betker, Gabriel Goh, Li Jing en collega's bij OpenAI eerst een captioning model, lieten het voor elk trainingsbeeld een nieuw, lang bijschrift schrijven, en trainden op 95% daarvan en 5% van de oorspronkelijke bijschriften. Dat is **recaptioning**, en veel nieuwere beeldgeneratoren trainen ook op herschreven bijschriften. Recaptioning laat open wie de beelden maakte en of de beelden gebruikt mochten worden: over deze vragen ging *Bias, kopieën en vervalsingen: wat beeldgeneratoren fout doen*.

    ### Oefening 4. Betere bijschriften
    """)
    return


@app.cell(hide_code=True)
def choice_recaption_cell():
    choice_recaption = L.choice(
        "recaption",
        question="OpenAI liet een captioning model de bijschriften van de trainingsbeelden herschrijven, en trainde pas daarna DALL-E 3. Wat wint een model daarmee?",
        options={
            "right": "Het leert van wat een beeld laat zien, en volgt lange prompts beter",
            "smaller": "Een kleinere dataset, en het trainen kost minder tijd",
            "tokens": "Kortere bijschriften: passend in de 77 tokens van de text encoder",
            "rights": "Het recht om de beelden te gebruiken, want het eigen model van OpenAI schreef de nieuwe bijschriften",
        },
        correct="right",
        why={
            "right": "Alt-teksten zijn kort, zeggen vaak weinig, en kloppen soms niet. Van een lang bijschrift over wat waar op het beeld staat leert het model hoe woorden als *left of* of *three* eruitzien, en het model volgt een gedetailleerde prompt beter. DALL-E 3 trainde op 95% herschreven bijschriften.",
            "smaller": "De beelden blijven dezelfde; alleen de teksten veranderen. Wat leren langere, preciezere teksten het model?",
            "tokens": "De nieuwe bijschriften zijn langer, niet korter. Wat leert een bijschrift dat meer zegt het model?",
            "rights": "Een nieuw bijschrift verandert niets aan wie het beeld maakte. Wat leert het model van een bijschrift dat meer zegt?",
        },
    )
    choice_recaption
    return (choice_recaption,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Het netwerk van [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl) gokte de ruis in punten; de denoiser van Stable Diffusion doet hetzelfde in een latent, met verse ruis bij elke stap, en de prompt, de negative prompt, de seed en de guidance van [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) komen binnen op de plaatsen uit deze les. De text encoder maakt van woorden vectoren, zoals de embeddings van [Embeddings: betekenis als coördinaten](/course/open/ml-embeddings-idea?lang=nl), en de denoiser leest de vectoren met de attention van [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl). Het U-Net en de decoder zijn gebouwd uit de convoluties van [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl), en elk deel laadt de gedownloade gewichten, zoals in [Een pretrained model gebruiken](/course/open/torch-pretrained?lang=nl). Hierna komt *Project: je eigen beeldgenerator*: een beeldgenerator in je eigen projectmap, met een vel seeds en aantallen stappen om uit te kiezen. Later in dit domein laat *Beelden en woorden in één ruimte: CLIP* zien hoe de text encoder leerde woorden bij beelden te passen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recaption, result_guide, result_make, result_shape):
    L.wrap_up(result_shape, result_guide, result_make, choice_recaption)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
