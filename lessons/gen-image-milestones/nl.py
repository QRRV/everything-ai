# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-image-milestones. Route: course/route/lessen/generatief.yaml. Checks en de tijdlijn: checks.py; de tabel: milestones.csv.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-image-milestones", "nl")
    C = L.checks   # de tabel met mijlpalen, de antwoorden van de course en de tijdlijn


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Tabellen met pandas](/course/open/data-pandas?lang=nl) en [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mask():
    quick_mask = L.choice(
        "quick-mask",
        question="`df` is een tabel met het weer van een week, met een kolom `temp`. Wat geeft `df[df[\"temp\"] > 20]`?",
        options={
            "right": "De hele rijen van de dagen warmer dan 20",
            "column": "De kolom `temp`, met alleen de getallen boven 20",
            "mask": "`True` of `False` voor elke dag",
            "count": "Het aantal dagen warmer dan 20",
        },
        correct="right",
        why={
            "right": "Het mask `df[\"temp\"] > 20` is `True` of `False` voor elke dag, en tussen de vierkante haken van `df` houdt het mask de hele rijen over waar het `True` is. In deze les houdt zo'n mask de beeldgeneratoren met open weights over.",
            "column": "Tussen de vierkante haken van `df` houdt een mask hele rijen over, met elke kolom. Wat selecteert een mask? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
            "mask": "Dat is het mask zelf, `df[\"temp\"] > 20`. Wat gebeurt er als je het mask tussen de vierkante haken van `df` zet? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
            "count": "Een mask tussen vierkante haken geeft geen getal. Wat houdt het mask over? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
        },
    )
    quick_mask
    return (quick_mask,)


@app.cell(hide_code=True)
def quick_check_boats():
    quick_boats = L.choice(
        "quick-boats",
        question="De course vroeg Stable Diffusion 1.5 om *a harbor at dawn, no boats, oil painting*. Waarom stonden er boten in het beeld?",
        options={
            "right": "In de trainingsteksten noemt een woord wat in het beeld staat",
            "tokens": "De prompt had meer dan 75 tokens, en *no* viel weg",
            "seed": "Seed 0 geeft toevallig boten, wat de prompt er verder ook over zegt",
        },
        correct="right",
        why={
            "right": "In de tekst bij een beeld op het web betekent *boats* bijna altijd dat er boten zijn, en het model leerde nooit wat *no* betekent. Waar een model van leerde bepaalt wat het model kan: dat geldt voor elke beeldgenerator in deze les.",
            "tokens": "Die prompt heeft een paar tokens, veel minder dan 75. Waar leerde het model van? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
            "seed": "Met *boats* in de negative prompt en dezelfde seed waren de boten weg. Wat leerde het model dat een woord betekent? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
        },
    )
    quick_boats
    return (quick_boats,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In januari 2021 maakte een beeldgenerator beelden van 256 bij 256 pixels die zelden echt leken; vijf jaar later maakt een beeldgenerator beelden die je moeilijk van foto's kunt onderscheiden, en de namen komen en gaan: DALL-E, Midjourney, Stable Diffusion, FLUX, Nano Banana. Weten waar elk model vandaan komt helpt je kiezen. Sommige kun je alleen via de website of app van de maker gebruiken: je prompts gaan naar de maker, en de maker beslist wat je mag maken. Andere hebben open weights: je downloadt het model en draait het op je eigen computer, zoals je met Stable Diffusion 1.5 deed in [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl). Deze les loopt de mijlpalen van 2021 tot 2026 langs, en je beantwoordt er vragen over met pandas.

    **Een voorbeeld uit het dagelijks leven.** Een gerecht in een restaurant en een gepubliceerd recept: je kunt van allebei proeven, en toch kun je alleen met het recept het gerecht thuis koken, aanpassen en aan anderen voorzetten. Een closed model is het gerecht; open weights zijn het recept, al staat er meestal niet bij waar de ingrediënten vandaan komen.
    """)
    return


@app.cell(hide_code=True)
def predict_wait():
    guess_wait = L.guess(
        "wait-sd",
        question="DALL-E 2 werd aangekondigd in april 2022, en je kon het model alleen via OpenAI gebruiken. Hoe lang duurde het tot Stable Diffusion uitkwam, een beeldgenerator met weights die iedereen kon downloaden?",
        options={
            "right": "Ongeveer 4 maanden",
            "two": "Ongeveer 2 jaar",
            "five": "Ongeveer 5 jaar",
        },
        reveal="**Ongeveer 4 maanden.** DALL-E 2 werd aangekondigd op 13 april 2022, en Stable Diffusion kwam uit op 22 augustus 2022: 131 dagen later. Het was niet hetzelfde model: Stable Diffusion kwam van andere onderzoekers, met een ander ontwerp. Toch kon iedereen met een videokaart vier maanden later zulke beelden op de eigen computer maken, terwijl DALL-E 2 closed bleef. In oefening 3 tel je zulke wachttijden zelf.",
    )
    guess_wait
    return (guess_wait,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        De course maakte een tabel met 19 mijlpalen, van DALL-E in januari 2021 tot ChatGPT Images 2.5 in september 2026: bij elke mijlpaal de datum, de maker, of de weights open zijn, en de pagina waar de datum vandaan komt. Het is een selectie: er kwamen veel meer beeldgeneratoren uit, open en closed.

        **Vier manieren om een beeld te maken.** DALL-E knipte een beeld in tokens, en een transformer voorspelde de tokens één voor één na de tokens van de prompt, zoals een language model woorden voorspelt. GLIDE, DALL-E 2 en Imagen gebruikten diffusion: het model begint bij ruis en haalt de ruis in stappen weg, op de pixels zelf. Stable Diffusion doet dat op een kleine **latent** van 64 bij 64 in plaats van 512 bij 512 pixels, en dat is veel minder werk: **latent diffusion**, het onderwerp van de les *Binnen in Stable Diffusion: text encoder, denoiser en decoder*. Stable Diffusion 3 en FLUX.1 vervingen de denoiser door een transformer. En sinds 2025 maken chat models beelden in een gesprek: je vraagt om een beeld, dan om een verandering, en nog een.

        **Open en closed.** Een **open-weights image model** heeft weights die iedereen kan downloaden en draaien, zoals Stable Diffusion, SDXL en FLUX.1 [dev]. Een **closed model** houdt de weights bij de maker: je gebruikt het model via de website, app of API van de maker, zoals bij DALL-E 2, Midjourney en Nano Banana Pro. Open betekent niet zonder voorwaarden: de licentie van FLUX.1 [dev] staat geen commercieel gebruik toe, en bij Ideogram 4.0 kost commercieel gebruik geld. En open weights zeggen niets over de training data: vaak publiceert de maker de training data niet.

        **Dagen na DALL-E.** De kolom `day` telt de dagen vanaf DALL-E, 5 januari 2021: de 594 van Stable Diffusion betekent 594 dagen later. Met hele getallen is datums vergelijken en aftrekken eenvoudig.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **open-weights image model** | een beeldgenerator met weights die iedereen kan downloaden en op de eigen computer kan draaien; de licentie kan nog voorwaarden stellen | Stable Diffusion, FLUX.2 [dev] |
        | **closed model** | een model waarvan de weights bij de maker blijven; je gebruikt het model alleen via de website, app of API van de maker | DALL-E 3, Nano Banana 2 |
        | `column.iloc[-1]` | de laatste waarde van een kolom op plaats, zoals `[-1]` het laatste element van een lijst is; `.iloc[0]` geeft de eerste | `table["name"].iloc[-1]` |
        | `column.tolist()` | de waarden van een kolom als lijst van Python | `table["name"].tolist()` |
        | `column.min()` | de kleinste waarde van een kolom | `table["day"].min()` |
        """),
        mo.accordion({"Waar de datums vandaan komen": mo.md(C.sources_md("nl"))}),
        mo.md(r"""
        De slider gaat door de jaren: elke stap voegt de mijlpalen van één jaar toe, vetgedrukt, en zegt wat er veranderde.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_years_cell():
    def _frame(year):
        return C.explore_frame(int(year), L.lang)

    explore_years = L.explore("years", "jaar", _frame, start=2021, low=C.YEARS[0], high=C.YEARS[-1], step=1, role="",
                              task="Ga door de jaren. In welk jaar komt de eerste mijlpaal met open weights, en wat verandert er in 2025?")
    explore_years
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    In de tabel komt de eerste mijlpaal met open weights in 2022, vier maanden na DALL-E 2, en vanaf dat moment staan er in de tabel open en closed models naast elkaar. De manier om beelden te maken veranderde vier keer in vijf jaar: van tokens naar diffusion op pixels, naar diffusion op een latent, naar een transformer als denoiser, en naar chat models.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om met de tabel een vraag over de mijlpalen te beantwoorden:

    1. Lees de tabel met `pd.read_csv`: een rij per mijlpaal, op volgorde van datum.
    2. Houd met een mask de nodige rijen over, zoals `table[table["weights"] == "open"]` voor de open weights.
    3. Maak de selectie kleiner met een tweede mask, op een andere kolom, zoals `day`.
    4. Neem één kolom, en daaruit wat je nodig hebt: alle waarden, de laatste met `.iloc[-1]`, of de kleinste met `.min()`.
    5. Zeg wat het antwoord betekent, en dat het over de selectie van 19 mijlpalen van de course gaat, niet over elke beeldgenerator.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 tot en met 4 van het recept, voor de open mijlpalen van 2025. De tabel staat in de map van de les. Een lijst kolomnamen tussen vierkante haken geeft een kleinere tabel, zoals in [Tabellen met pandas](/course/open/data-pandas?lang=nl), en `.head(3)` geeft de eerste drie rijen daarvan. Het commentaar met `#` zegt wat elke regel laat zien. Voer de cel uit.
    """)
    return


@app.cell
def example_table():
    import pandas as pd

    table = pd.read_csv("lessons/gen-image-milestones/milestones.csv")
    # vier kolommen van de eerste drie rijen
    print(table[["date", "day", "name", "weights"]].head(3))
    # de rijen van 2025, en daaruit de rijen met open weights
    in_2025 = table[table["year"] == 2025]
    open_2025 = in_2025[in_2025["weights"] == "open"]
    # de namen daarvan als lijst
    print(open_2025["name"].tolist())
    # de laatste naam van de kolom, en de kleinste dag
    print(open_2025["name"].iloc[-1], open_2025["day"].min())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De cel drukt drie rijen van vier kolommen af: DALL-E op dag 0, GLIDE op dag 349 en DALL-E 2 op dag 463, alle drie closed; de getallen 0, 1 en 2 links zijn de rijlabels. Dan `['Qwen-Image', 'FLUX.2']`: van de vijf mijlpalen van 2025 hebben er twee open weights. En `FLUX.2 1672`: de laatste naam, en de kleinste dag, de dag van Qwen-Image op 4 augustus 2025. `.iloc[-1]` pakt de waarde op de laatste plaats, wat het rijlabel ook is; de rijen staan op volgorde van datum, en de laatste is de nieuwste.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_open():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke modellen open weights hebben

        `open_names(table)` krijgt een tabel met mijlpalen en geeft de namen terug van de mijlpalen met open weights, als kolom. Vervang de eerste `...`, na `opened =`, door de rijen van `table` met `"open"` in `weights`, en de tweede door de kolom `name` van `opened`.

        De check roept `open_names(C.MILESTONES)` aan, de tabel van het uitgewerkte voorbeeld. Dan een tabel met verzonnen modellen, `C.MADE_UP`, en de mijlpalen die eerder kwamen dan Stable Diffusion, `C.BEFORE_SD`.
        """),
        L.task("Haal de beeldgeneratoren met open weights uit de tabel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open():
    box_open = L.code_box("open", lines=4)
    box_open
    return (box_open,)


@app.cell(hide_code=True)
def check_open(box_open):
    result_open = L.check("open", box_open.value)
    result_open
    return (result_open,)


@app.cell(hide_code=True)
def hints_open():
    L.hints(
        "open",
        [
            "Stap 2 van het recept: vergelijk de kolom `weights` met de tekst `\"open\"`. Dat geeft een mask: `True` voor elke rij met open weights.",
            "Een mask tussen de vierkante haken van een tabel houdt de rijen over waar het mask `True` is, en een kolomnaam tussen de vierkante haken van een tabel geeft de bijbehorende kolom.",
            "`    opened = table[___]` en `    return opened[___]`",
        ],
        why="`opened = table[table[\"weights\"] == \"open\"]` houdt de zeven rijen met open weights over, en `return opened[\"name\"]` geeft de namen daarvan, van Stable Diffusion tot Ideogram 4.0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_newest():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het nieuwste open model op een dag

        `newest_open(table, day)` geeft de naam van het nieuwste open-weights image model dat op dag `day` al uit was: het model dat je toen kon downloaden. `opened` bevat al de rijen met open weights. Vervang de eerste `...`, na `known =`, door de rijen van `opened` met een `day` tot en met `day`, en de tweede door de laatste naam daarvan: de rijen staan op volgorde van datum.

        De check roept `newest_open(C.MILESTONES, 1000)` aan: dag 1000 is 2 oktober 2023. Dan dag 800 in `C.MADE_UP`, de dag van Stable Diffusion 3 Medium (1254), de dag van Stable Diffusion zelf (594), en de dagen 1700 en 2072.
        """),
        L.task("Vind het nieuwste open-weights image model op een bepaalde dag."),
    ])
    return


@app.cell(hide_code=True)
def exercise_newest():
    box_newest = L.code_box("newest", lines=5)
    box_newest
    return (box_newest,)


@app.cell(hide_code=True)
def check_newest(box_newest):
    result_newest = L.check("newest", box_newest.value)
    result_newest
    return (result_newest,)


@app.cell(hide_code=True)
def hints_newest():
    L.hints(
        "newest",
        [
            "Stap 3 van het recept: een tweede mask, op de kolom `day` van `opened`. De dag `day` zelf telt mee: een model van dag `day` zelf was al uit.",
            "*Ten hoogste* betekent: ook `True` voor de dag zelf. De nieuwste staat in de laatste rij, en `.iloc[-1]` geeft de laatste waarde van een kolom.",
            "`    known = opened[opened[\"day\"] ___ day]` en `    return known[___].iloc[-1]`",
        ],
        why="`known = opened[opened[\"day\"] <= day]` houdt alleen de open modellen tot en met dag `day` over, en `return known[\"name\"].iloc[-1]` geeft de nieuwste naam daarvan: `\"SDXL\"` op dag 1000.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wait():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe lang tot open

        `wait(table, name)` geeft het aantal dagen van een mijlpaal tot de volgende in de tabel met open weights. `start` is de dag van de mijlpaal `name`, en `opened` bevat de rijen met open weights. Vervang de eerste `...`, na `later =`, door de rijen van `opened` met een `day` na `start`, en de tweede door het aantal dagen van `start` tot de kleinste `day` daarvan.

        De check roept `wait(C.MILESTONES, "DALL-E 2")` aan, de vraag van de voorspelling. Dan Imagen, DALL-E, Stable Diffusion zelf, DALL-E 3 en 4o image generation, en Model C in `C.MADE_UP`.
        """),
        L.task("Reken uit hoe lang het duurde tot het volgende model met open weights kwam."),
    ])
    return


@app.cell(hide_code=True)
def exercise_wait():
    box_wait = L.code_box("wait", lines=6)
    box_wait
    return (box_wait,)


@app.cell(hide_code=True)
def check_wait(box_wait):
    result_wait = L.check("wait", box_wait.value)
    result_wait
    return (result_wait,)


@app.cell(hide_code=True)
def hints_wait():
    L.hints(
        "wait",
        [
            "Stap 3 van het recept: een mask op de kolom `day` van `opened`, voor de dagen na `start`; de dag `start` zelf telt niet mee, want dat is de mijlpaal waar je begint.",
            "De volgende heeft de kleinste dag na `start`. Welke methode uit *Nieuwe woorden en tekens* geeft de kleinste waarde van een kolom? Een aftrekking geeft dan het aantal dagen tussen twee dagen.",
            "`    later = opened[opened[\"day\"] ___ start]` en `    return later[\"day\"].___() - start`",
        ],
        why="`later = opened[opened[\"day\"] > start]` houdt de open modellen na de mijlpaal over, en `return later[\"day\"].min() - start` geeft het aantal dagen tot de vroegste daarvan: 594 − 463 = 131 voor DALL-E 2.",
    )
    return


@app.cell(hide_code=True)
def text_latent_choice():
    mo.md(r"""
    ### Oefening 4. Een videokaart thuis
    """)
    return


@app.cell(hide_code=True)
def choice_latent_cell():
    choice_latent = L.choice(
        "latent",
        question="Stable Diffusion draaide op een videokaart thuis: volgens Stability AI was 6,9 GB geheugen nodig. Waardoor kon dat?",
        options={
            "right": "Het haalt ruis weg uit een latent van 64 bij 64, niet uit 512 bij 512 pixels",
            "data": "Het leerde van minder beelden dan DALL-E 2",
            "steps": "Het maakt een beeld in één stap in plaats van veel stappen",
            "open": "Open weights nemen minder geheugen op een videokaart in dan de weights van een closed model",
        },
        correct="right",
        why={
            "right": "Een latent van 64 bij 64 met 4 getallen per plaats bevat 16.384 getallen; een beeld van 512 bij 512 pixels met 3 kleuren bevat er 786.432, 48 keer zoveel. De denoiser werkt bij elke stap op de kleine latent, en een decoder maakt aan het eind één keer het beeld: dat is latent diffusion.",
            "data": "Stable Diffusion leerde van honderden miljoenen beelden van het web. Het aantal beelden waar een model van leerde verandert niets aan het geheugen dat het model nodig heeft om één beeld te maken. Waar werkt de denoiser bij elke stap op?",
            "steps": "Stable Diffusion deed er in 2022 tientallen stappen over; de 4 stappen van de course komen van LCM-LoRA, een latere toevoeging. Waar werkt de denoiser bij elke stap op?",
            "open": "Of weights gepubliceerd zijn zegt niets over de grootte van de weights: dezelfde weights nemen evenveel geheugen in, open of closed. Waar werkt de denoiser op?",
        },
    )
    choice_latent
    return (choice_latent,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) maakte je beelden met Stable Diffusion 1.5 op je eigen computer: dat kon omdat de weights open zijn. De masks van [Tabellen met pandas](/course/open/data-pandas?lang=nl) haalden de open modellen en de dagen uit de tabel, en `.iloc[-1]` en `.min()` pakten één waarde uit een kolom. Of de weights van een model überhaupt gepubliceerd moeten worden is de vraag van [Open weights: voor en tegen](/course/open/rai-open-weights?lang=nl). De volgende les, *Bias, kopieën en vervalsingen: wat beeldgeneratoren fout doen*, gaat over wat de modellen in deze tabel fout kunnen doen. Later in dit domein laat *Van ruis naar een beeld, stap voor stap* zien hoe diffusion werkt, en *Binnen in Stable Diffusion: text encoder, denoiser en decoder* laat de latent zien waardoor Stable Diffusion klein genoeg werd voor een computer thuis.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_latent, result_newest, result_open, result_wait):
    L.wrap_up(result_open, result_newest, result_wait, choice_latent)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
