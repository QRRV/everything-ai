# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-project-picker. Route: course/route/lessen/generatief.yaml. Checks, de opgenomen run van de course, de vervangers voor de pipeline en CLIP, de demo en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai import draw
    from everything_ai.lesson import lesson, pins_or_stop

    L = lesson("gen-project-picker", "nl")
    C = L.checks   # de opgenomen run van de course, de vervangers voor de pipeline en CLIP, de demo en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Beelden en woorden in één ruimte: CLIP](/course/open/gen-clip?lang=nl) en [Sturen met een schets: ControlNet en adapters](/course/open/gen-control-sketch?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="In de CLIP van de course geven `encode_image` en `encode_text` vectoren met lengte 1. Wat is het inproduct van de vector van een beeld en de vector van een tekst?",
        options={
            "right": "De cosine similarity van de twee",
            "distance": "De afstand tussen de twee vectoren",
            "probability": "De kans dat de tekst bij het beeld past",
            "lengths": "De som van de twee lengtes: altijd 2",
        },
        correct="right",
        why={
            "right": "Bij twee vectoren met lengte 1 is het inproduct de cosinus van de hoek tussen de twee: de cosine similarity. Een beeld en een passende prompt geven in CLIP ongeveer 0,3. In deze les wordt dat getal keer 100 een score.",
            "distance": "Twee vectoren in dezelfde richting hebben een groot inproduct en een kleine afstand. Welke maat groeit als twee vectoren dezelfde kant op wijzen? Zie [Beelden en woorden in één ruimte: CLIP](/course/open/gen-clip?lang=nl).",
            "probability": "De kansen kwamen pas na softmax (over meerdere teksten tegelijk). Welk getal ging softmax in? Zie [Beelden en woorden in één ruimte: CLIP](/course/open/gen-clip?lang=nl).",
            "lengths": "Een inproduct vermenigvuldigt de getallen van twee vectoren plaats voor plaats en telt de uitkomsten op. Wat geeft dat bij twee vectoren met lengte 1? Zie [Beelden en woorden in één ruimte: CLIP](/course/open/gen-clip?lang=nl).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_strength():
    quick_strength = L.choice(
        "quick-strength",
        question="De pipeline van de course maakt een beeld met een schets bij sterkte 0,75. Wat doet de sterkte?",
        options={
            "right": "De sterkte vermenigvuldigt de feature maps van de adapter",
            "steps": "De sterkte bepaalt hoeveel stappen de schets volgen",
            "lines": "De sterkte bepaalt hoe dik de lijnen van de schets zijn",
            "share": "De sterkte bepaalt welk deel van de pixels rechtstreeks uit de schets komt, hier driekwart",
        },
        correct="right",
        why={
            "right": "De T2I-Adapter maakt vier feature maps van de schets. Bij elke stap telt de U-Net `strength` keer elke feature map op bij een eigen niveau. Bij 0 is het beeld gelijk aan het beeld zonder schets; bij 0,75 staat de toren waar de schets de toren zet.",
            "steps": "Je `steer` telde de feature maps bij elke stap op. Wat deed je `steer` met `strength`? Zie [Sturen met een schets: ControlNet en adapters](/course/open/gen-control-sketch?lang=nl).",
            "lines": "De lijnen van de schets waren bij elke sterkte 4 pixels breed. Waar kwam `strength` in je `steer`? Zie [Sturen met een schets: ControlNet en adapters](/course/open/gen-control-sketch?lang=nl).",
            "share": "Geen pixel van het beeld komt uit de schets: de schets stuurt de U-Net via feature maps. Wat vermenigvuldigde je `steer` met `strength`? Zie [Sturen met een schets: ControlNet en adapters](/course/open/gen-control-sketch?lang=nl).",
        },
    )
    quick_strength
    return (quick_strength,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Waarom

        In [Project: je eigen beeldgenerator](/course/open/gen-project-generator?lang=nl) maakte je generator één beeld per seed, en je koos met het oog uit een vel. Voor 16 beelden gaat dat goed, voor honderden niet. DALL·E (de beeldgenerator van OpenAI uit januari 2021) maakte 512 beelden bij elk bijschrift, en OpenAI liet de beste 32 van deze 512 zien, nadat CLIP de 512 opnieuw had gerangschikt. Een model als beoordelaar kan meer beelden bekijken dan jij wilt.

        In deze tweede stap van het project krijgt je generator zo'n beoordelaar. Je `score` vraagt CLIP hoe goed een beeld bij de prompt past, je `pick` maakt een paar kandidaten met verschillende seeds en houdt de kandidaat met de hoogste score, en je `keep` bewaart het beeld met alle instellingen: met de schets uit [Sturen met een schets: ControlNet en adapters](/course/open/gen-control-sketch?lang=nl) en de sterkte, en met de score. Daarna kijk je zelf of CLIP dezelfde keus maakt als jij.

        **Een voorbeeld uit het dagelijks leven.** Een fotograaf maakt dertig foto's van dezelfde zonsondergang en houdt er één. Sommige telefoons stellen bij een reeks foto's zelf de beste voor: de scherpste foto zonder gesloten ogen. Dat voorstel is snel, en het scheelt dertig foto's doorkijken. Toch weet het voorstel alleen waar het naar moest zoeken: of het de foto is waar je op hoopte, beslis je nog altijd zelf.
        """),
        draw.project_steps(["Je beeldgenerator", "Laat CLIP het beste beeld kiezen"], 1,
                           here_label="← vandaag", title="Waar je project staat: gen"),
        L.course_versions(),
    ])
    return


@app.cell(hide_code=True)
def predict_spread():
    guess_spread = L.guess(
        "spread",
        question="De course maakte de vuurtoren bij de acht seeds 0 tot 7 met steeds dezelfde prompt. CLIP gaf elk beeld een score voor deze prompt, op een schaal tot 100. Hoe ver liggen de laagste en de hoogste score uit elkaar, denk je?",
        options={
            "right": "Ongeveer 9 punten",
            "zero": "0: dezelfde prompt geeft dezelfde score",
            "one": "Ongeveer 1 punt",
            "fifty": "Ongeveer 50 punten, bijna de hele schaal van 0 tot 100",
        },
        reveal="**Ongeveer 9 punten:** van 21,8 voor seed 3 tot 30,9 voor seed 1. De score hangt af van het beeld en niet alleen van de prompt: seed 3 laat rotsen zien met een toren zo klein dat je ernaar moet zoeken, en seed 1 een vuurtoren midden in het beeld. Bij een beeld passend bij de prompt ligt de score van CLIP rond de 30; een beeld van iets anders krijgt ongeveer 10, zoals een brug verderop.",
    )
    guess_spread
    return (guess_spread,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Maak er een paar, houd het beste.** Een generator haalt het beeld uit een seed. Sommige seeds pakken beter uit dan andere. Maak in plaats van één beeld een paar **kandidaten**, met dezelfde instellingen en verschillende seeds, en laat een beoordelaar kiezen. Dit heet **best-of-N**: N kandidaten, en de kandidaat met de hoogste score blijft over. De beoordelaar hoeft zelf niet getraind te worden: CLIP weet al hoe goed een beeld bij een tekst past.

        **De CLIP score.** De image encoder van CLIP maakt een vector van het beeld en de text encoder een vector van de prompt (allebei met lengte 1). Het inproduct van de twee is de cosine similarity. De **CLIP score** is 100 keer zo veel: 28,6 voor de vuurtoren van seed 0. Het pakket TorchMetrics berekent hetzelfde getal als `CLIPScore` (met 0 voor het zeldzame beeld met een cosine similarity onder 0). Standaard gebruikt TorchMetrics wel een grotere CLIP.
        """),
        mo.Html(C.idea_html("nl")),
        mo.md(r"""
        **Het beste bewaren, met de instellingen.** `np.argmax(scores)` geeft de plaats van de hoogste score in de lijst, en de seed op deze plaats maakte de beste kandidaat. Je `make` uit [Project: je eigen beeldgenerator](/course/open/gen-project-generator?lang=nl) schreef vier instellingen, elk op een eigen regel. De beste kandidaat heeft er nu meer: de schets, de sterkte en de score. Zet alles in een dict, en een loop over `settings.items()` schrijft een regel voor elke instelling, hoeveel het er ook zijn.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **kandidaat** | een van meerdere beelden met dezelfde instellingen en een andere seed, om uit te kiezen | de vuurtoren bij seeds 0 tot 7 |
        | **best-of-N** | N kandidaten maken en de kandidaat met de hoogste score van een beoordelaar houden | 8 kandidaten, de beste bewaard |
        | **CLIP score** | 100 keer de cosine similarity van de vector van een beeld en de vector van een tekst in CLIP | 28,6 voor de vuurtoren van seed 0 |
        | `prepare(pixels)` | maakt van een beeld de tensor voor de image encoder van CLIP, met de vorm (1, 3, 224, 224) | `prepare(lighthouse)` |
        | `ids([prompt])` | de tokennummers van een lijst teksten, met de vorm (n, 77), als invoer voor de text encoder van CLIP | `ids(["a lighthouse"])` |
        | `np.argmax(scores)` | de plaats van het hoogste getal in een lijst, geteld vanaf 0 | `np.argmax([28.6, 30.9, 21.8])` geeft 1 |
        | `settings.items()` | loopt door een dict als paren van een naam en de waarde | `for name, value in settings.items():` |
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om CLIP het beste van meerdere beelden te laten kiezen:

    1. Maak een kandidaat voor elke seed, met dezelfde prompt, negative prompt, stappen en schets.
    2. Geef elke kandidaat een score: het beeld via `prepare` naar de image encoder, de prompt via `ids` naar de text encoder, en 100 keer het inproduct van de twee vectoren.
    3. Houd de kandidaat met de hoogste score: `np.argmax` geeft de plaats, en de seed op deze plaats maakte de kandidaat.
    4. Bewaar de kandidaat met elke instelling in een dict, met de score erbij: één regel `naam: waarde` per paar.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 en 4 van het recept, op drie verzonnen scores. `np.argmax` vindt de plaats van de hoogste score, `int` maakt er een gewoon geheel getal van, en de seed op deze plaats gaat met de score in een dict. De loop schrijft de dict regel voor regel. Voer de cel uit.
    """)
    return


@app.cell
def example_best():
    scores = [28.6, 30.9, 21.8]
    seeds = [4, 9, 2]
    best = int(np.argmax(scores))    # de plaats van de hoogste score
    print(best, seeds[best], max(scores))
    settings = {"seed": seeds[best], "score": max(scores)}
    for name, value in settings.items():
        print(f"{name}: {value}")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De hoogste score (30,9) staat op plaats 1 van de lijst: `np.argmax` geeft 1, en de seed op plaats 1 is 9. De plaats en de seed zijn verschillende getallen. De loop geeft de paren van de dict in de volgorde van het invullen, en elke `print` schrijft één regel, `seed: 9` en `score: 30.9`, zoals je `keep` de regels naar een bestand zal schrijven.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_score():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De score van CLIP voor een beeld

        `score(model, pixels, prompt)` geeft de score van CLIP voor hoe goed een beeld bij een prompt past. `model.encode_image(prepare(pixels))` geeft de vector van het beeld, een tensor met de vorm (1, 512), en `model.encode_text(ids([prompt]))` de vector van de prompt, ook (1, 512); `prepare` en `ids` komen uit `everything_ai.clip`, de CLIP van de course. De twee vectoren hebben al lengte 1, en `image @ text.T` is dan de cosine similarity, een tensor met de vorm (1, 1). Geef 100 keer dat getal terug als één getal, met `float(...)`. Vervang de drie `...`: `image` en `text` bewaren de twee vectoren.

        De check geeft een vervangend `model` zonder netwerk: het model speelt de vectoren uit de run van de course af. De check roept `score(model, lighthouse, "a lighthouse on a rocky coast, watercolor, at sunset")` aan. Daarin is `lighthouse` het beeld van seed 0, 160 bij 160 pixels, en er hoort ongeveer 28,63 terug te komen. Daarna nog vijf: het beeld van seed 3 met de schets, een brug met een woord erop, de brug met de eigen prompt, de vuurtoren met een andere prompt, en kleurvlakken met een eigen prompt. Klopt het, dan bewaart de check je functie in je project, als `work/projects/gen/judge.py`.
        """),
        L.task("Geef het beeld en de prompt aan de twee encoders van CLIP, en geef 100 keer het inproduct van de twee vectoren terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_score():
    box_score = L.code_box("score", lines=7)
    box_score
    return (box_score,)


@app.cell(hide_code=True)
def check_score(box_score):
    result_score = L.check("score", box_score.value)
    result_score
    return (result_score,)


@app.cell(hide_code=True)
def hints_score():
    L.hints(
        "score",
        [
            "Stap 2 van het recept. `prepare(pixels)` maakt van het beeld een tensor met de vorm (1, 3, 224, 224); `ids` krijgt een lijst teksten, en de prompt gaat tussen vierkante haken: `[prompt]`.",
            "`image @ text.T` vermenigvuldigt een rij van 512 getallen met een kolom van 512: één getal, de cosine similarity, ongeveer 0,29 voor de vuurtoren. Keer 100 is het de score, en `float` maakt van de tensor met de vorm (1, 1) een gewoon getal.",
            "`    image = model.encode_image(prepare(___))`, `    text = model.encode_text(ids([___]))` en `    return float(___ * (image @ text.T))`",
        ],
        why="`model.encode_image(prepare(pixels))` en `model.encode_text(ids([prompt]))` geven twee vectoren met lengte 1, en `float(100 * (image @ text.T))` is 100 keer de cosine similarity: 28,6 voor de vuurtoren van seed 0, en 9,9 voor een brug met dezelfde prompt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_pick(result_score):
    result_score  # opnieuw gemaakt na de check van oefening 1, en deze check bewaart je score
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Meerdere kandidaten, de beste bewaard

        `pick(pipeline, model, prompt, negative, seeds, steps, sketch, strength)` maakt een kandidaat voor elke seed in de lijst `seeds`, geeft elke kandidaat een score met je `score`, en houdt de beste. In de loop `for seed in seeds` maakt `pipeline.make(prompt, negative, seed=seed, steps=steps, sketch=sketch, strength=strength)` een kandidaat; `sketch` is een schets, of `None` voor geen schets. Voeg het beeld toe aan `pictures`, en `score(model, pixels, prompt)` aan `scores`. Zet na de loop de plaats van de hoogste score in `best`, met `int(np.argmax(scores))`, en geef drie waarden terug: de seed van de beste kandidaat, het beeld en de lijst met alle scores. Vervang de drie `...`. De regel `from gen.judge import score` importeert je `score` uit je project; zolang je eigen `score` de check nog niet haalt, neemt de `score` van de course de plaats in.

        De check geeft naast het vervangende `model` een vervangende `pipeline`: de pipeline speelt de kandidaten van de run van de course af, 160 bij 160 pixels. De check roept `pick(pipeline, model, "a lighthouse on a rocky coast, watercolor, at sunset", "", [0, 1, 2, 3, 4, 5, 6, 7], 4, sketch, 0.75)` aan. Daarin is `sketch` de schets van de course uit *Sturen met een schets* (met de toren links), en er horen seed 3, het beeld en acht scores terug te komen. Daarna nog vier: de acht seeds zonder schets, de seeds `[5, 2, 7]`, slechts de seed `[3]`, en een negative prompt. Klopt het, dan bewaart de check je functie in je project, als `work/projects/gen/pick.py`.
        """),
        L.task("Maak voor elke seed een kandidaat met een score, en geef de seed en het beeld met de hoogste score terug, met alle scores."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick():
    box_pick = L.code_box("pick", lines=13)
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
            "Stap 1 tot 3 van het recept. In de loop komen drie regels: maak het beeld, voeg het beeld toe aan `pictures`, en voeg de score toe aan `scores`.",
            "`np.argmax(scores)` is een plaats in de lijst, geteld vanaf 0. De seed op deze plaats is `seeds[best]`, en het beeld is `pictures[best]`: bij de seeds `[5, 2, 7]` is plaats 0 seed 5.",
            "`        pixels = pipeline.make(prompt, negative, seed=seed, steps=steps, sketch=___, strength=___)`, `        scores.append(score(model, ___, prompt))` en `    return seeds[___], pictures[best], scores`",
        ],
        why="De loop maakt een kandidaat per seed met elke instelling (ook de schets), en geeft elke kandidaat een score met je `score`; `best = int(np.argmax(scores))` is de plaats van de hoogste score, en `return seeds[best], pictures[best], scores` geeft de seed, het beeld en alle scores terug. Met de schets houdt CLIP seed 3, met 31,1; zonder schets seed 1, met 30,9.",
    )
    return


@app.cell(hide_code=True)
def text_eye():
    mo.md(r"""
    ### Jouw oog of dat van CLIP?

    Hier staan de acht kandidaten uit de run van de course. Kies de kandidaat om te houden, en kijk waar CLIP jouw keus zette. Zet daarna de schets aan: dezelfde acht seeds, gestuurd door de schets met de toren links, bij sterkte 0,75.
    """)
    return


@app.cell(hide_code=True)
def eye_controls():
    eye_sketch = mo.ui.switch(label="Met de schets")
    eye_pick = mo.ui.radio(options={str(s): str(s) for s in C.SEEDS}, label="De seed om te houden", inline=True)
    mo.vstack([eye_sketch, eye_pick])
    return eye_pick, eye_sketch


@app.cell(hide_code=True)
def eye_picture(eye_pick, eye_sketch):
    mo.Html(C.eye_html(eye_pick.value, eye_sketch.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_eye():
    mo.md(r"""
    Zonder schets geeft CLIP de hoogste scores aan seed 1 (30,9) en seed 2 (30,8): een vuurtoren op een klein eiland midden in het beeld. De laagste scores gaan naar seed 3 (21,8) en seed 5 (23,2), met een vuurtoren zo klein dat je ernaar moet zoeken. Tussen seed 1 en seed 2 zit minder dan een tiende punt: te weinig om te zeggen welk beeld beter is. Met de schets heeft elke kandidaat een vuurtoren waar de schets de toren zet. De scores liggen dan dichter bij elkaar, van 26,7 tot 31,1. Seed 3 (zonder schets de laagste) is nu de hoogste.

    ### Wat de score van CLIP meet

    Een score is geen smaak. De course maakte een brug met de prompt *a stone bridge over a river, oil painting* en schreef het woord LIGHTHOUSE erop:
    """)
    return


@app.cell(hide_code=True)
def bridge_picture():
    mo.Html(C.bridge_html(L.lang))
    return


@app.cell(hide_code=True)
def text_after_bridge():
    mo.md(r"""
    Voor de prompt van de vuurtoren krijgt de gewone brug 9,9 en de brug met het woord 24,0: meer dan het dubbele, zonder vuurtoren in zicht. Voor de eigen prompt zakt de brug van 32,2 naar 15,5. CLIP leerde van beelden met de tekst ernaast op het web, en op veel van deze beelden staat zelf ook tekst: een bord, een etiket, een poster. Onderzoekers van OpenAI lieten in 2021 zien dat CLIP een appel met een papiertje met *iPod* erop voor een iPod aanziet, en noemden zulke trucs *typographic attacks*. Een generator met de woorden van de prompt als tekst in het beeld kan de eigen beoordelaar op dezelfde manier misleiden.

    ### Oefening 3. Wat een hoge score zegt
    """)
    return


@app.cell(hide_code=True)
def choice_means_cell():
    choice_means = L.choice(
        "means",
        question="Je `pick` houdt de kandidaat met de hoogste score van CLIP. Wat zegt een hoge score over een beeld?",
        options={
            "right": "Dat CLIP het beeld dicht bij de woorden van de prompt vindt",
            "beauty": "Dat het beeld het mooiste van de kandidaten is",
            "mistakes": "Dat het beeld geen fouten heeft, zoals een scheve toren",
            "people": "Dat de meeste mensen het beeld zouden kiezen, want CLIP leerde van beelden gekozen door mensen",
        },
        correct="right",
        why={
            "right": "De score is de cosine similarity van twee vectoren: hoe dicht het beeld bij de prompt komt, zoals CLIP het ziet. Smaak en fouten zitten niet in dat getal, en een woord op een brug wel: de brug met LIGHTHOUSE erop kreeg 24,0. Kijk zelf naar het beeld van je `pick`.",
            "beauty": "De brug met het woord LIGHTHOUSE kreeg voor de prompt van de vuurtoren meer dan het dubbele van de gewone brug. Was deze brug mooier?",
            "mistakes": "CLIP vergelijkt het beeld met de woorden van de prompt. Zegt de prompt iets over een rechte toren?",
            "people": "CLIP leerde van beelden met de tekst ernaast op het web, niet van keuzes tussen beelden. Wat vergelijkt de score?",
        },
    )
    choice_means
    return (choice_means,)


@app.cell(hide_code=True)
def text_exercise_keep():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. Het beste bewaren met alle instellingen

        `keep(path, pixels, settings)` bewaart een beeld als `path` met `.png` erachter, en de instellingen als `path` met `.txt` erachter: één regel voor elk paar in de dict `settings`. De eerste twee regels bewaren het beeld met `save_png` en openen het tekstbestand met `open` als `f`, zoals in je `make`. Vervang de `...` door een loop `for name, value in settings.items():` met een `f.write` voor de naam, een dubbele punt, een spatie, de waarde en een nieuwe regel.

        De check roept `keep("pictures/best", sketched, settings)` aan in een eigen map. Daarin is `sketched` de kandidaat van seed 3 met de schets, en `settings` bevat de zeven instellingen: de prompt, de negative prompt, de seed 3, de stappen 4, de schets `pictures/best-sketch.png`, de sterkte 0,75 en de score 31,09. In `pictures/best.txt` horen dan zeven regels. Daarna nog drie: een dict met de vier instellingen van je `make`, één met een dubbele punt in de prompt, en één met slechts één eigen instelling. Klopt het, dan bewaart de check je functie in je project, als `work/projects/gen/keep.py`.
        """),
        L.task("Schrijf voor elke instelling in de dict één regel, met de naam en de waarde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_keep():
    box_keep = L.code_box("keep", lines=8)
    box_keep
    return (box_keep,)


@app.cell(hide_code=True)
def check_keep(box_keep):
    result_keep = L.check("keep", box_keep.value)
    result_keep
    return (result_keep,)


@app.cell(hide_code=True)
def hints_keep():
    L.hints(
        "keep",
        [
            "Stap 4 van het recept. `settings.items()` geeft paren zoals `(\"seed\", 3)`, en `for name, value in settings.items():` zet de naam in `name` en de waarde in `value`.",
            "`f.write` schrijft alleen tekst, en zet zelf geen nieuwe regel: een f-string met `\\n` aan het eind schrijft één hele regel, zoals `seed: 3`.",
            "`        for name, value in settings.___():` en `            f.write(f\"{___}: {value}\\n\")`",
        ],
        why="`for name, value in settings.items():` met `f.write(f\"{name}: {value}\\n\")` schrijft een regel per instelling: zeven voor de beste kandidaat (met de schets, de sterkte en de score), en vier voor de instellingen van je `make`. Een nieuwe instelling vraagt geen nieuwe code.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### CLIP laten kiezen uit je eigen kandidaten

    De knop start je `pick` met de echte Stable Diffusion 1.5 en CLIP op je eigen computer: je `pick` maakt een kandidaat voor elke seed vanaf de eerste seed, en geeft elke kandidaat een score met je `score`. Daarna bewaart je `keep` de beste in je project, als `work/projects/gen/pictures/` en de naam, met `.png` en `.txt`; met een schets komt de schets ernaast, als eigen PNG. Zolang je functies de check nog niet halen, nemen de functies van de course de plaats in. Een kandidaat kostte in de run van de course ongeveer {C.number(C.seconds(), "nl")} seconden, op een processor met vier kernen, en CLIP {C.number(C.recorded()["image_seconds"] * 1000, "nl")} duizendsten van een seconde extra: vier kandidaten kosten ongeveer twee minuten. Heb je Stable Diffusion, de T2I-Adapter en CLIP in eerdere lessen van dit domein gedownload, dan staan alle drie al op je computer.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label=f"Download de modellen ({C.number(C.size_mb(), 'nl')} MB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    pins_or_stop(get_button, {
        "ask": "*Stable Diffusion 1.5, de T2I-Adapter of CLIP staat nog niet op je computer. De knop downloadt wat ontbreekt één keer van Hugging Face, in vaste versies: `stable-diffusion-v1-5/stable-diffusion-v1-5` onder de licentie CreativeML OpenRAIL-M, LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`) onder openrail++, TAESD (`madebyollin/taesd`) onder de MIT-licentie, de T2I-Adapter voor schetsen (`TencentARC/t2iadapter_sketch_sd15v2`) onder de licentie `Apache-2.0`, en de ViT-B/32 van LAION uit OpenCLIP (`laion/CLIP-ViT-B-32-laion2B-s34B-b79K`) onder de MIT-licentie. Voor de oefeningen is niets hiervan nodig.*",
        "busy": "**Bezig met downloaden:** {done} van {total} MB …",
        "no_net": "*De download is niet gelukt: Hugging Face was niet bereikbaar, of de verbinding viel weg. Controleer je verbinding, en klik opnieuw.*",
        "not_pinned": "*De download is niet gelukt: het bestand dat binnenkwam is niet het vastgezette bestand van de course, en de course heeft het weggegooid. Klik opnieuw; gebeurt het weer, meld het dan op GitHub.*",
        "no_room": "*De download is niet gelukt: er is op je schijf geen ruimte voor de bestanden. Maak ruimte, en klik opnieuw.*",
        "failed": "*De download is niet gelukt ({why}). Klik opnieuw.*",
    }, C.PINS)
    mo.md("*Stable Diffusion 1.5, de T2I-Adapter en CLIP zijn gedownload.*")
    return


@app.cell(hide_code=True)
def demo_controls():
    prompt_box = mo.ui.text_area(value=C.PROMPT, label="Je prompt", rows=3, full_width=True)
    negative_box = mo.ui.text(value="", label="Negative prompt", full_width=True)
    first_box = mo.ui.number(start=0, stop=1000000, value=0, label="Eerste seed")
    count_box = mo.ui.number(start=2, stop=8, value=4, label="Kandidaten")
    steps_box = mo.ui.number(start=1, stop=8, value=4, label="Stappen")
    sketch_radio = mo.ui.radio(options={"geen": "none", "toren links": "left", "toren rechts": "right"},
                               value="toren links", label="Schets", inline=True)
    strength_box = mo.ui.number(start=0, stop=1, step=0.05, value=0.75, label="Sterkte")
    name_box = mo.ui.text(value="best", label="Naam van de bestanden")
    pick_button = mo.ui.run_button(label="Maak, kies en bewaar met mijn functies")
    mo.vstack([prompt_box, negative_box, mo.hstack([first_box, count_box, steps_box], justify="start"),
               mo.hstack([sketch_radio, strength_box], justify="start"), name_box, pick_button])
    return count_box, first_box, name_box, negative_box, pick_button, prompt_box, sketch_radio, steps_box, strength_box


@app.cell(hide_code=True)
def demo_pick(box_keep, box_pick, count_box, first_box, name_box, negative_box, pick_button, prompt_box, result_keep, result_pick, sketch_radio, steps_box, strength_box):
    if not C.downloaded():
        _out = mo.md("*Download eerst de modellen, met de knop hierboven.*")
    elif not pick_button.value:
        _out = mo.md("*Druk op de knop: je `pick` maakt de kandidaten en kiest, en je `keep` bewaart de beste.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Schrijf eerst een prompt in het vak.*")
    elif not C.good_name(name_box.value):
        _out = mo.md("*Geef de bestanden een naam van letters, cijfers, `-` en `_`, zoals `best`.*")
    else:
        _pick_mine, _keep_mine = result_pick.state == "correct", result_keep.state == "correct"
        _pick = C.learner_function(box_pick.value, "pick") if _pick_mine else C.course_function("pick")
        _keep = C.learner_function(box_keep.value, "keep") if _keep_mine else C.course_function("keep")
        _who = [("je `pick`" if _pick_mine else "de `pick` van de course, want je eigen `pick` haalt de check nog niet"),
                ("je `keep`" if _keep_mine else "de `keep` van de course, want je eigen `keep` haalt de check nog niet")]
        _picture = mo.Html(C.demo_pick(_pick, _keep, prompt_box.value, negative_box.value, int(first_box.value),
                                       int(count_box.value), int(steps_box.value), sketch_radio.value,
                                       float(strength_box.value), name_box.value,
                                       lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*Gemaakt met {_who[0]} en {_who[1]}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_remake():
    mo.md(r"""
    ### Oefening 5. Je again op een bewaard beeld
    """)
    return


@app.cell(hide_code=True)
def choice_remake_cell():
    choice_remake = L.choice(
        "remake",
        question="Je `keep` bewaarde de beste kandidaat met de schets (seed 3) met de zeven instellingen. Je `again` uit *Project: je eigen beeldgenerator* leest het bestand en maakt het beeld opnieuw. Hoeveel van de 786.432 getallen verschillen?",
        options={
            "right": "De meeste: `again` maakt het beeld zonder schets",
            "zero": "0: het bestand bevat elke instelling",
            "few": "Een paar honderd, door afronding in de adapter",
            "error": "Geen: `again` stopt met een fout bij de regel met de schets, en kan deze regel niet lezen",
        },
        correct="right",
        why={
            "right": "Je `again` leest elke regel in `settings`, maar maakt het beeld met vier instellingen: de prompt, de negative prompt, de seed en de stappen. Zonder schets geeft seed 3 de rotsen met de kleine toren, en 740.494 van de 786.432 getallen verschillen. Om het beeld opnieuw te maken moet `again` ook de schets en de sterkte lezen en doorgeven.",
            "zero": "Het bestand bevat de schets en de sterkte. Welke instellingen geeft je `again` door aan `pipeline.make`?",
            "few": "Afronding veranderde een paar getallen op een andere computer. Hier is de computer dezelfde: welke instelling laat je `again` weg?",
            "error": "Je `again` splitst elke regel bij de eerste dubbele punt en zet de waarde onder de naam in `settings`. Houdt een regel met een pad dat tegen?",
        },
    )
    choice_remake
    return (choice_remake,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Je `score` is de cosine similarity uit [Beelden en woorden in één ruimte: CLIP](/course/open/gen-clip?lang=nl), keer de schaal van CLIP. Je `pick` geeft de schets uit [Sturen met een schets: ControlNet en adapters](/course/open/gen-control-sketch?lang=nl) door aan de pipeline, en je `keep` schrijft de instellingen zoals de `make` uit [Project: je eigen beeldgenerator](/course/open/gen-project-generator?lang=nl) deed, nu voor elk aantal. Best-of-N koopt kwaliteit met tijd: acht kandidaten kosten acht keer zo veel tijd als één, en de beoordelaar ziet slechts wat CLIP leerde zien, zoals bij de brug met het woord. De volgende les, *Een spel in een model: world models en Genie 3*, gaat van losse beelden naar hele werelden: een model maakt het volgende moment van een wereld uit wat jij erin doet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_means, choice_remake, result_keep, result_pick, result_score):
    L.wrap_up(result_score, result_pick, choice_means, result_keep, choice_remake)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
