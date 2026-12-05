# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-clip. Route: course/route/lessen/generatief.yaml. Controles, de opgenomen run van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson, pins_or_stop

    L = lesson("gen-clip", "nl")
    C = L.checks   # de opgenomen run van de course van CLIP op Fashion-MNIST, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) en [Veel klassen: softmax](/course/open/ml-softmax?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="Twee vectoren hebben allebei lengte 1. Wat is de cosine similarity van de twee?",
        options={
            "right": "Het inproduct van de twee",
            "difference": "De lengte van het verschil",
            "one": "Altijd 1, omdat beide lengte 1 hebben",
            "mean": "De som van alle getallen, gedeeld door het aantal getallen in elke vector",
        },
        correct="right",
        why={
            "right": "De cosine similarity is het inproduct gedeeld door beide lengtes, en bij lengtes van 1 valt er niets te delen. CLIP schaalt elke vector om precies deze reden naar lengte 1.",
            "difference": "De lengte van het verschil is de afstand tussen de twee, en groeit naarmate de vectoren meer verschillen. Waar deel je het inproduct door? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "one": "De lengte zegt niets over de richting: twee vectoren met lengte 1 kunnen dezelfde kant op wijzen, haaks op elkaar staan of tegengesteld wijzen. Wat meet de hoek? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "mean": "Dat is een gemiddelde van getallen, en de tweede vector doet niet mee. Hoe combineert de cosine similarity twee vectoren? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_softmax():
    quick_softmax = L.choice(
        "quick-softmax",
        question="Softmax maakt van de scores (2, 1, 0) kansen. Wat gebeurt er als je de scores eerst keer 10 doet?",
        options={
            "right": "De hoogste score krijgt bijna alle kans",
            "same": "Niets: softmax geeft dezelfde kansen",
            "closer": "De kansen komen dichter bij elkaar",
            "ten": "Elke kans wordt 10 keer zo groot, zodat de kansen samen 10 zijn in plaats van 1",
        },
        correct="right",
        why={
            "right": "Softmax kijkt naar de verschillen tussen de scores: keer 10 groeien de verschillen van 1 naar 10, en e tot de macht 10 is ongeveer 22.000. CLIP doet de similarities om deze reden keer 100.",
            "same": "Softmax verandert niet als je bij elke score hetzelfde getal optelt, maar vermenigvuldigen verandert de verschillen. Wat doet dat met de kansen? Zie [Veel klassen: softmax](/course/open/ml-softmax?lang=nl).",
            "closer": "Dat gebeurt als je de scores deelt. Wat gebeurt er met de verschillen als je vermenigvuldigt? Zie [Veel klassen: softmax](/course/open/ml-softmax?lang=nl).",
            "ten": "Softmax deelt door de som van alle machten van e, en de kansen tellen altijd op tot 1. Wat verandert er wel? Zie [Veel klassen: softmax](/course/open/ml-softmax?lang=nl).",
        },
    )
    quick_softmax
    return (quick_softmax,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een classifier leert een vaste lijst klassen uit beelden met labels. Een klasse erbij vraagt nieuwe beelden met dat label, en opnieuw trainen. CLIP leerde van 400 miljoen beelden met de tekst ernaast op het web, en zet beelden en teksten in één ruimte van 512 getallen. Elke tekst kan dan een klasse zijn: vergelijk een beeld met *a photo of a bag* en met *a photo of a coat*, en de dichtstbijzijnde tekst wint. Dezelfde ruimte vindt de beelden bij een tekst, geeft een cijfer voor hoe goed een gemaakt beeld bij de prompt past, en gaf Stable Diffusion 1.5 de text encoder. In deze les vergelijk je beelden en teksten met cosine similarity, sorteer je 1.000 beelden van kleding in klassen waar CLIP nooit op getraind is, en doorzoek je de beelden met je eigen woorden.

    **Een voorbeeld uit het dagelijks leven.** Ook zonder ooit in een schoenenwinkel te werken vind je in de schappen een sandaal met dunne bandjes, zonder lijst van wat de winkel verkoopt: een leven lang dingen zien en de namen horen heeft de woorden en het uiterlijk van dingen aan elkaar gekoppeld. CLIP leerde dat verband uit beelden met het bijschrift erbij.
    """)
    return


@app.cell(hide_code=True)
def predict_accuracy():
    _plain, _inverted = C.result("plain", "photo")["right"], C.result("inverted", "photo")["right"]
    guess_accuracy = L.guess(
        "accuracy",
        question="CLIP is nooit getraind op Fashion-MNIST of de tien klassen. Hoeveel van de 1.000 testbeelden sorteert CLIP goed met de tien teksten *a photo of a T-shirt* tot en met *a photo of an ankle boot*?",
        options={
            "right": "Ongeveer 8 op de 10",
            "chance": "Ongeveer 1 op de 10, zoals bij gokken",
            "half": "Ongeveer de helft",
            "all": "Bijna alle 1.000, want CLIP zag miljarden beelden van kleding",
        },
        reveal=f"**Ongeveer 8 op de 10.** In de run van de course sorteerde CLIP er {_plain} van de 1.000 goed ({C.percent(_plain / 1000, 'nl')}) zoals Fashion-MNIST de beelden heeft (lichte kleding op donker), en {_inverted} ({C.percent(_inverted / 1000, 'nl')}) met de beelden omgekeerd: donkere kleding op wit, zoals in een webwinkel. Ter vergelijking: een diep MLP leest ongeveer 85% goed na training op 6.000 van deze beelden, zoals in het project van de course over Fashion-MNIST. CLIP deed het zonder één voorbeeld om op te trainen.",
    )
    guess_accuracy
    return (guess_accuracy,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee encoders.** **CLIP** (Alec Radford en collega's bij OpenAI, 2021) heeft een **image encoder** en een text encoder. De image encoder van de CLIP van de course is een **Vision Transformer** (een transformer voor een beeld als rij vierkantjes): een beeld van 224 bij 224 pixels gaat in 7 bij 7 vierkantjes van 32 bij 32 pixels, elk vierkantje wordt een token, en een transformer van 12 blokken kijkt naar alle tokens. De text encoder is een transformer voor tekst: de tokens van een tekst gaan erin (elk token kijkt slechts naar zichzelf en eerdere tokens), en de vector van de tekst is wat het end token aan het eind bevat. Elke encoder eindigt in 512 getallen, geschaald naar lengte 1, zodat het inproduct van de vector van een beeld en de vector van een tekst de cosine similarity van de twee is.
        """),
        mo.Html(C.encoders_html("nl")),
        mo.md(r"""
        **Leren van paren.** CLIP leerde van 400 miljoen beelden met de tekst ernaast op het web: een bijschrift, een alt-tekst, een titel. Elke stap van de training neemt een batch paren (32.768 in de paper over CLIP) en berekent de similarity van elk beeld met elk bijschrift: een tabel van 32.768 bij 32.768. Voor elk beeld is het eigen bijschrift de goede klasse tussen alle bijschriften van de batch, en voor elk bijschrift het eigen beeld: een cross-entropy over elke rij en over elke kolom. Dit is **contrastive learning**: bij elkaar horende paren gaan naar elkaar toe, alle andere paren uit elkaar. De similarities gaan keer een schaal de softmax in, en het model leert ook de schaal zelf, tot een maximum van 100. De CLIP van de course is de ViT-B/32 van LAION uit OpenCLIP: een open kopie, getraind op LAION-2B (twee miljard paren van het web) met batches van 79.000 paren. Het model sorteert 66,6% van de testbeelden van ImageNet in de goede klasse van de 1.000, zonder ooit op ImageNet getraind te zijn.
        """),
        mo.Html(C.batch_html("nl")),
        mo.md(r"""
        **Zero-shot classification.** Schrijf voor elke klasse een tekst, zoals *a photo of a bag*, en vergelijk een beeld met elke tekst: de klasse van de meest gelijkende tekst wint, en softmax over de similarities keer 100 geeft de kansen. Dit is **zero-shot classification**: sorteren in klassen waar het model nooit op getraind is, met slechts de namen. Andersom is zoeken: vergelijk één tekst met veel beelden, en de beelden met de hoogste similarity passen het best bij de tekst.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **CLIP** | een model met een image encoder en een text encoder, getraind op beelden met het bijschrift erbij, zodat een beeld en het bijschrift vergelijkbare vectoren krijgen | ViT-B/32 van OpenCLIP, 151 miljoen parameters |
        | **image encoder** | het deel van een model voor beelden en tekst dat een beeld omzet in een vector | een Vision Transformer van 88 miljoen parameters |
        | **zero-shot classification** | invoer in klassen sorteren zonder training op de klassen, met slechts de namen of een beschrijving | *a photo of a bag* voor de klasse tas |
        | **contrastive learning** | leren door bij elkaar horende paren naar elkaar toe te trekken en de andere paren uit elkaar te duwen | de batches van CLIP met 32.768 paren |
        | **Vision Transformer** | een transformer voor een beeld als rij vierkantjes, met elk vierkantje als token | ViT-B/32: vierkantjes van 32 bij 32 pixels |
        | bijschrift | de tekst bij een beeld | *a shoe with a high heel* |
        | schaal | het getal waarmee CLIP elke cosine similarity vermenigvuldigt, als invoer voor de softmax | 100 |
        | `x.norm(dim=1, keepdim=True)` | de lengte van elke rij van `x`, als kolom, zodat `x / x.norm(dim=1, keepdim=True)` elke rij naar lengte 1 schaalt | 5 voor de rij (3, 4) |
        | `a @ b.T` | het inproduct van elke rij van `a` met elke rij van `b`: een tabel met een rij voor elke rij van `a` | `pictures @ texts.T` |
        | `torch.softmax(x, dim=1)` | de softmax van elke rij van `x`: elke rij telt op tot 1 | `torch.softmax(100 * sims, dim=1)` |
        | `torch.topk(x, k)` | de `k` grootste getallen van `x`, de grootste eerst, in `.values`, en de plaatsen in `.indices` | `torch.topk(scores, 5).indices` |

        De schuif gaat door de run van de course: de 1.000 testbeelden van Fashion-MNIST, met drie soorten tekst voor de tien klassen, en de beelden onveranderd of omgekeerd. Elke tabel telt voor elke echte klasse (een rij) hoe vaak CLIP elke klasse koos (een kolom): de goede keuzes liggen op de diagonaal.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_texts_cell():
    def _frame(stop):
        return C.explore_frame(stop, L.lang)

    explore_texts = L.explore("texts", "teksten en beelden", _frame, start=2, values=[1, 2, 3, 4, 5, 6], role="",
                              task="Ga van stand 1 naar 6. Wat helpt meer: andere woorden rond de naam, of omgekeerde beelden? En welke klassen haalt CLIP steeds door elkaar?")
    explore_texts
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    De woorden rond de naam doen ertoe. *a photo of a* sorteert 4 punten meer goed dan de naam alleen, en *a low resolution gray photo of a* (een tekst over wat deze beelden zijn) nog 4 meer bij de onveranderde beelden. In de paper over CLIP verhoogde de tekst *A photo of a {label}.* de score op ImageNet met 1,3 punt, en het gemiddelde van de vectoren van 80 zulke teksten per klasse met nog 3,5. De beelden doen er ook toe: omgekeerd (donkere kleding op wit) sorteert CLIP 7 tot 9 punten meer goed met de naam alleen of *a photo of a*, en de beste van de zes is *a photo of a* met de omgekeerde beelden. De fouten zitten vooral bij de bovenkleding: T-shirt, overhemd, trui en jas lijken op elkaar bij 28 bij 28 pixels. In de beste van de zes gaat een broek, een tas of een sandaal bijna nooit fout.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Beelden sorteren of doorzoeken met CLIP:

    1. Maak van elk beeld een vector met de image encoder, en van elke tekst met de text encoder.
    2. Schaal elke vector naar lengte 1.
    3. Vermenigvuldig: `pictures @ texts.T` is de tabel van cosine similarities, met een rij voor elk beeld en een kolom voor elke tekst.
    4. Sorteren: neem de softmax van elke rij keer 100, en de klasse met de hoogste kans.
    5. Zoeken: neem de kolom van één tekst, en de beelden met de hoogste getallen erin.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Eén beeld en twee teksten. `C.picture_vector(245)` geeft de vector van de image encoder voor beeld 245 van de testbeelden (een kleine tas), en `C.text_vector` de vector van de text encoder voor een tekst, allebei nog niet geschaald. De cel print de lengte van elke vector en schaalt alle drie naar lengte 1; daarna print de cel de twee cosine similarities. `torch.stack` zet de twee similarities in één tensor, en de laatste regel geeft de softmax keer 100. Voer de cel uit.
    """)
    return


@app.cell
def example_vectors():
    import torch

    picture = C.picture_vector(245)                  # beeld 245, een kleine tas
    bag = C.text_vector("a photo of a bag")          # twee teksten
    boot = C.text_vector("a photo of an ankle boot")
    print(picture.shape, picture.norm(), bag.norm(), boot.norm())
    picture, bag, boot = picture / picture.norm(), bag / bag.norm(), boot / boot.norm()
    print(picture @ bag, picture @ boot)
    print(torch.softmax(100 * torch.stack([picture @ bag, picture @ boot]), dim=0))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        De vector van het beeld heeft een lengte van ongeveer 10,9, de vectoren van de twee teksten ongeveer 9,5: nog niet 1. Na het schalen heeft het beeld een similarity van 0,240 met *a photo of a bag* en van 0,190 met *a photo of an ankle boot*. Dat ligt dicht bij elkaar, en zo zijn de similarities van CLIP: van de 1.000 beelden met de tien teksten *a photo of a …* liggen alle 10.000 similarities tussen 0 en 0,3. Keer 100 wordt het verschil van 0,05 een verschil van 5, en softmax geeft de tas 99,3%. Zonder de schaal zou het 51,2% tegen 48,8% zijn. En alle tien klassen, met de similarities zelf en keer 100:
        """),
        mo.Html(C.scale_html("nl")),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_similarities():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een tabel van similarities

        `similarities(pictures, texts)` krijgt de vectoren van `pictures`, één rij per beeld, en van `texts`, één rij per tekst, zoals de encoders de vectoren maakten, met elke lengte. De functie moet de tabel van cosine similarities teruggeven: een rij voor elk beeld, een kolom voor elke tekst. De eerste regel schaalt elke rij van `pictures` naar lengte 1, met `pictures.norm(dim=1, keepdim=True)`. Vervang de twee `...`: schaal `texts` op dezelfde manier, en geef de tabel terug.

        De check roept `similarities(C.SMALL_PICTURES, C.SMALL_TEXTS)` aan: twee beelden van twee getallen, (3, 4) en (1, 0), en drie teksten, (1, 0), (0, 2) en (1, 1). Daarna nog vier, waaronder de batch uit *Het idee*, `similarities(C.BATCH_PICTURES, C.BATCH_CAPTIONS)`, met 512 getallen in elke vector.
        """),
        L.task("Bereken de cosine similarity van elk beeld met elke tekst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_similarities():
    box_similarities = L.code_box("similarities", lines=4)
    box_similarities
    return (box_similarities,)


@app.cell(hide_code=True)
def check_similarities(box_similarities):
    result_similarities = L.check("similarities", box_similarities.value)
    result_similarities
    return (result_similarities,)


@app.cell(hide_code=True)
def hints_similarities():
    L.hints(
        "similarities",
        [
            "Een rij met lengte 1 is de rij gedeeld door de eigen lengte. De eerste regel doet dat voor alle beelden tegelijk; `texts` heeft dezelfde regel nodig.",
            "Na het schalen is het inproduct van de rij van een beeld en de rij van een tekst de cosine similarity. `@` met een getransponeerde tensor, `.T`, geeft elke rij van de ene met elke rij van de andere.",
            "`    texts = texts / texts.norm(dim=1, keepdim=True)` en `    return pictures @ ___`",
        ],
        why="`texts / texts.norm(dim=1, keepdim=True)` schaalt elke tekst naar lengte 1, en `pictures @ texts.T` geeft een tabel met een rij voor elk beeld: voor het kleine voorbeeld (0,6; 0,8; 0,99) en (1,0; 0,0; 0,71). Zonder `keepdim=True` vormen de lengtes een rij in plaats van een kolom, en gaat het delen mis, of stopt het met een fout.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_zero_shot():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Kansen voor de klassen

        `zero_shot(sims, scale)` krijgt een tabel `sims` van cosine similarities, een rij voor elk beeld en een kolom voor elke klasse, en het getal `scale`. De functie moet voor elk beeld de kansen van de klassen teruggeven: de softmax van elke rij van de tabel keer `scale`, zodat elke rij optelt tot 1. `import torch` staat er al. Vervang de `...` door de kansen, met `torch.softmax(x, dim=1)`.

        De check roept `zero_shot(C.SIMS, 100)` aan: twee beelden en drie klassen, met de similarities (0,24; 0,19; 0,18) en (0,20; 0,21; 0,23). Daarna nog vier, waaronder `zero_shot(C.FASHION_SIMS, 100)`: de similarities van de 1.000 beelden met de teksten *a photo of a …*.
        """),
        L.task("Maak kansen van de similarities met softmax en de schaal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_zero_shot():
    box_zero_shot = L.code_box("zero_shot", lines=5)
    box_zero_shot
    return (box_zero_shot,)


@app.cell(hide_code=True)
def check_zero_shot(box_zero_shot):
    result_zero_shot = L.check("zero_shot", box_zero_shot.value)
    result_zero_shot
    return (result_zero_shot,)


@app.cell(hide_code=True)
def hints_zero_shot():
    L.hints(
        "zero_shot",
        [
            "De rij van elk beeld moet kansen worden met een som van 1. Welke kant op moet de softmax: langs een rij, of langs een kolom?",
            "Vermenigvuldig eerst de hele tabel met `scale`, en neem dan de softmax over `dim=1`, de klassen van elk beeld.",
            "`    return torch.softmax(___ * sims, dim=1)`",
        ],
        why="`torch.softmax(scale * sims, dim=1)` geeft (0,991; 0,007; 0,002) en (0,042; 0,114; 0,844) voor de twee beelden van de check: keer 100 wordt een verschil van 0,05 tussen twee similarities een verschil van 5, en e tot de macht 5 is ongeveer 150.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_search():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Zoeken met een tekst

        `search(text, pictures, k)` krijgt de vector van één tekst, `text`, met lengte 1, en de vectoren van `pictures`, één rij per beeld, met lengte 1. De functie moet de nummers van de `k` best passende beelden teruggeven, het beste eerst. Vervang de twee `...`: `scores`, de cosine similarity van elk beeld met de tekst, en de plaatsen van de `k` hoogste scores, met `torch.topk(x, k)` en `.indices`. `import torch` staat er al.

        De check roept `search(C.TEXT, C.POINTS, 2)` aan: de tekst (0,6; 0,8) en vier beelden van twee getallen, (1, 0), (0, 1), (0,6; 0,8) en (−1, 0). Daarna nog vijf, waaronder `search(C.HEEL, C.PICTURES, 5)`: de tekst *a shoe with a high heel* over de 1.000 beelden.
        """),
        L.task("Vind de best passende beelden bij een tekst, het beste eerst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_search():
    box_search = L.code_box("search", lines=6)
    box_search
    return (box_search,)


@app.cell(hide_code=True)
def check_search(box_search):
    result_search = L.check("search", box_search.value)
    result_search
    return (result_search,)


@app.cell(hide_code=True)
def hints_search():
    L.hints(
        "search",
        [
            "Alle vectoren hebben lengte 1, en de score van een beeld is het inproduct met de tekst. `pictures @ text` geeft één getal voor elke rij van `pictures`.",
            "`torch.topk(scores, k)` geeft de `k` hoogste scores in `.values` en de plaatsen (de nummers van de beelden) in `.indices`, de hoogste eerst.",
            "`    scores = pictures @ text` en `    return torch.topk(scores, k).___`",
        ],
        why="`pictures @ text` geeft de scores (0,6; 0,8; 1,0; −0,6) voor de vier beelden van de check, en `torch.topk(scores, 2).indices` geeft `tensor([2, 1])`: beeld 2 wijst dezelfde kant op als de tekst, beeld 1 bijna.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Zoeken en sorteren met je eigen woorden

    Na de download van CLIP draaien de cellen hieronder de text encoder op je computer, op je eigen woorden: in de run van de course kostte een tekst ongeveer {C.number(C.per_picture("text"), "nl")} duizendste seconde. De vectoren van de 1.000 beelden komen uit de run van de course, en de image encoder hoeft niet te draaien. Je `search` vindt de beelden bij een tekst, en je `similarities` en `zero_shot` sorteren de 1.000 beelden met tien eigen teksten; de functies van de course nemen de plaats in tot je eigen functies door de checks komen. CLIP leerde van Engelse tekst: schrijf in het Engels.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label=f"Download CLIP ({C.number(605, 'nl')} MB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    pins_or_stop(get_button, {
        "ask": "*CLIP staat nog niet op je computer. De knop downloadt CLIP één keer van Hugging Face, 605 MB, in een vaste versie: de ViT-B/32 van LAION uit OpenCLIP (`laion/CLIP-ViT-B-32-laion2B-s34B-b79K`), onder de MIT-licentie. De oefeningen hebben CLIP niet nodig.*",
        "busy": "**Bezig met downloaden:** {done} van {total} MB …",
        "no_net": "*De download is niet gelukt: Hugging Face was niet bereikbaar, of de verbinding viel weg. Controleer je verbinding, en klik opnieuw.*",
        "not_pinned": "*De download is niet gelukt: het bestand dat binnenkwam is niet het vastgezette bestand van de course, en de course heeft het weggegooid. Klik opnieuw; gebeurt het weer, meld het dan op GitHub.*",
        "no_room": "*De download is niet gelukt: er is op je schijf geen ruimte voor 605 MB. Maak ruimte, en klik opnieuw.*",
        "failed": "*De download is niet gelukt ({why}). Klik opnieuw.*",
    }, [C.FILE])
    mo.md("*CLIP is gedownload.*")
    return


@app.cell(hide_code=True)
def controls_cell():
    query_box = mo.ui.text(value="a dress with long sleeves", label="Je tekst", full_width=True)
    search_button = mo.ui.run_button(label="Doorzoek de 1.000 beelden")
    classes_box = mo.ui.text_area(value=C.class_lines(), label="Je tien teksten, één per klasse, in deze volgorde", rows=10, full_width=True)
    classes_button = mo.ui.run_button(label="Sorteer de 1.000 beelden met mijn teksten")
    mo.vstack([query_box, search_button, classes_box, classes_button])
    return classes_box, classes_button, query_box, search_button


@app.cell(hide_code=True)
def demo_search_cell(box_search, query_box, result_search, search_button):
    if C.model() is None:
        _out = mo.md("*Download eerst CLIP, met de knop hierboven.*")
    elif not search_button.value:
        _out = mo.md("*Druk op de knop om met je tekst te zoeken.*")
    else:
        _mine = result_search.state == "correct"
        _search = C.learner_function(box_search.value, "search") if _mine else C.search
        _out = mo.Html(C.demo_search(query_box.value, _search, _mine, L.lang))
    _out
    return


@app.cell(hide_code=True)
def demo_classes_cell(box_similarities, box_zero_shot, classes_box, classes_button, result_similarities, result_zero_shot):
    if C.model() is None:
        _out = mo.md("*Download eerst CLIP, met de knop hierboven.*")
    elif not classes_button.value:
        _out = mo.md("*Druk op de knop om de beelden met je tien teksten te sorteren.*")
    else:
        _mine = {"similarities": result_similarities.state == "correct", "zero_shot": result_zero_shot.state == "correct"}
        _sims = C.learner_function(box_similarities.value, "similarities") if _mine["similarities"] else C.similarities
        _zero = C.learner_function(box_zero_shot.value, "zero_shot") if _mine["zero_shot"] else C.zero_shot
        _out = mo.Html(C.demo_classes(classes_box.value, _sims, _zero, _mine, L.lang))
    _out
    return


@app.cell(hide_code=True)
def text_open_clip():
    mo.md(r"""
    ### Hetzelfde in OpenCLIP

    In OpenCLIP (het pakket van LAION voor CLIP-modellen) kost hetzelfde model een paar regels. Je hoeft de code niet uit te voeren, want OpenCLIP hoort niet bij de course:

    ```python
    import open_clip
    import torch
    from PIL import Image

    model, _, preprocess = open_clip.create_model_and_transforms(
        "ViT-B-32", pretrained="laion2b_s34b_b79k")
    tokenizer = open_clip.get_tokenizer("ViT-B-32")
    image = preprocess(Image.open("bag.png")).unsqueeze(0)
    text = tokenizer(["a photo of a bag", "a photo of an ankle boot"])
    with torch.no_grad():
        image_features = model.encode_image(image, normalize=True)
        text_features = model.encode_text(text, normalize=True)
        probs = (100 * image_features @ text_features.T).softmax(dim=-1)
    ```

    `create_model_and_transforms` downloadt hetzelfde bestand als de course, en geeft `preprocess`, voor een beeld van 224 bij 224 pixels met geschaalde kleuren. Met `normalize=True` geven beide encoders vectoren met lengte 1, en de laatste regel is je `similarities` en je `zero_shot` in één. De eigen code van de course (in `everything_ai.clip`) schrijft het model uit in PyTorch met de naam van OpenCLIP voor elke layer, zodat het gedownloade bestand zonder aanpassingen past; de vectoren zijn tot op een miljoenste gelijk aan de vectoren van Transformers van Hugging Face.

    ### Oefening 4. Donker op wit
    """)
    return


@app.cell(hide_code=True)
def choice_dark_cell():
    choice_dark = L.choice(
        "dark",
        question="Met de beelden omgekeerd (donkere kleding op wit) sorteerde CLIP er 853 van de 1.000 goed in plaats van 765. Wat verklaart dat het best?",
        options={
            "right": "Kleding op het web staat meestal op wit",
            "information": "Omgekeerde beelden bevatten meer informatie",
            "trained": "CLIP is getraind op omgekeerde Fashion-MNIST",
            "dark": "De image encoder ziet alleen donkere pixels, en lichte kleding op donker komt er nauwelijks door",
        },
        correct="right",
        why={
            "right": "Webwinkels tonen kleding op wit, en CLIP leerde van zulke beelden met het bijschrift erbij. Zero-shot classification werkt het best op beelden zoals de beelden waar het model van leerde.",
            "information": "Omkeren wisselt licht en donker, en elke pixel houdt de eigen informatie. Hoe zagen de beelden eruit waar CLIP van leerde?",
            "trained": "CLIP is nooit getraind op Fashion-MNIST: dat betekent zero-shot hier. Waar zou CLIP veel beelden van kleding op wit gezien hebben?",
            "dark": "De image encoder leest elke pixel (licht of donker) met dezelfde convolutie van 32 bij 32. Wat verschilt er tussen de twee vormen voor een model met het web als leerstof?",
        },
    )
    choice_dark
    return (choice_dark,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De text encoder uit [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl) komt uit een CLIP: Stable Diffusion 1.5 leest de prompt met de text encoder van CLIP ViT-L/14 van OpenAI, getraind op beelden met het bijschrift erbij zoals in deze les. De similarity van een beeld en een tekst is de cosine similarity uit [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl), en de kansen van de klassen zijn de softmax uit [Veel klassen: softmax](/course/open/ml-softmax?lang=nl), met de similarities keer 100 als scores. Verderop in dit domein geeft *Project: laat CLIP het beste beeld kiezen* je beeldgenerator een keurmeester: de generator maakt een paar beelden met verschillende seeds, en CLIP houdt het beeld dat het best bij de prompt past.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_dark, result_search, result_similarities, result_zero_shot):
    L.wrap_up(result_similarities, result_zero_shot, result_search, choice_dark)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
