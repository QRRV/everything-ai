# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-project-generator. Route: course/route/lessen/generatief.yaml. Checks, de opgenomen run van de course, de vervangende pipeline en de afbeeldingen: checks.py; het bestand dat de course in je project zet: project/gen/png.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai import draw, imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-project-generator", "nl")
    C = L.checks   # de opgenomen run van de course, de vervangende pipeline, de demo en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl) en [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_steps():
    quick_steps = L.choice(
        "quick-steps",
        question="De pipeline van de course maakt een beeld in 4 stappen. Welk deel van Stable Diffusion draait bij elke stap?",
        options={
            "right": "De denoiser, op de latent",
            "encoder": "De text encoder, op de prompt",
            "decoder": "De decoder, en de decoder maakt de pixels",
            "all": "Alle drie, één keer per stap",
        },
        correct="right",
        why={
            "right": "De text encoder draait één keer, aan het begin, en de decoder één keer, aan het eind. De denoiser zet elke stap, en een beeld met meer stappen duurt langer: in deze les zie je hoeveel langer.",
            "encoder": "De prompt blijft gelijk tijdens de stappen. Hoe vaak draaide de text encoder in de loop van `make`? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
            "decoder": "De decoder maakte de pixels uit de laatste latent. Waar in de loop van `make` draaide de decoder? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
            "all": "In de loop van `make` draaide één deel binnen de loop en twee erbuiten. Welk deel draaide binnen de loop? Zie [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl).",
        },
    )
    quick_steps
    return (quick_steps,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="In je projectmap staat het bestand `work/projects/gen/png.py`, met een functie `save_png` erin. Met welke regel kan de code van een les de functie gebruiken?",
        options={
            "right": "`from gen.png import save_png`",
            "inner": "`from png import save_png`",
            "bare": "`import save_png`",
            "open": "`open(\"work/projects/gen/png.py\")`",
        },
        correct="right",
        why={
            "right": "`gen` is het package, de map met een `__init__.py`; `png` is de module, het bestand erin. De course zet `work/projects` op het pad waar Python zoekt, en `from gen.png import save_png` vindt de functie.",
            "inner": "De module `png` staat in een map. Waar begint de naam van de import mee als een module in een package staat? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
            "bare": "`import` neemt een module, geen functie uit een module. Welke module bevat `save_png`, en in welk package? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
            "open": "`open` geeft de tekst van het bestand, niet de functie erin. Met welke opdracht kun je de code van een module gebruiken? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Waarom

        In [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) en [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl) maakte je beelden met de pipeline van de course. Een beeld waar je blij mee bent is weinig waard als je het niet opnieuw kunt maken: om één woord van de prompt te veranderen, om het met meer stappen te maken, of om iemand te laten zien hoe je het maakte. Mensen met een beeldgenerator bewaren de instellingen van elk beeld. De AUTOMATIC1111 web UI is een veelgebruikt programma voor Stable Diffusion, en het programma schrijft de instellingen in het PNG-bestand zelf, in een tekstveld met de naam `parameters`: de prompt, de negative prompt, de stappen, de seed en meer. En om te kiezen leggen mensen beelden naast elkaar: het script *X/Y/Z plot* maakt een vel met bijvoorbeeld een kolom per seed en een rij per aantal stappen.

        In dit project bouw je allebei, in je eigen projectmap: een `make` om elk beeld met de instellingen te bewaren, een `again` om een beeld opnieuw te maken uit de instellingen en te tellen wat er verschilt, en een `sheet` om beelden naast elkaar te leggen, om uit te kiezen. In de tweede stap, *Project: laat CLIP het beste beeld kiezen*, leert je generator de eigen beelden te beoordelen.

        **Een voorbeeld uit het dagelijks leven.** Een bakker probeert een nieuwe taart uit. Naast elke geslaagde taart komt een kaartje: de hoeveelheden, de oven, de tijd. Met het kaartje wordt de volgende taart precies zo, en kan iemand anders de taart ook bakken. En om de beste tijd in de oven te vinden, bakt de bakker een plaat kleine proeftaartjes en haalt er om de vijf minuten één uit: naast elkaar laten de taartjes in één oogopslag zien welke tijd werkt.
        """),
        draw.project_steps(["Je beeldgenerator", "Laat CLIP het beste beeld kiezen"], 0,
                           here_label="← vandaag", title="Waar je project staat: gen"),
    ])
    return


@app.cell(hide_code=True)
def predict_again():
    guess_again = L.guess(
        "again",
        question="De course maakte de vuurtoren bij seed 0 en 4 stappen, en maakte het beeld daarna een tweede keer met dezelfde instellingen, op dezelfde computer. Een beeld van 512 bij 512 pixels heeft 786.432 getallen. Hoeveel daarvan verschilden tussen de twee, denk je?",
        options={
            "right": "0",
            "few": "Een paar honderd, door afronding",
            "half": "Ongeveer de helft",
            "all": "Bijna allemaal, want het model trekt bij elke stap nieuwe ruis",
        },
        reveal="**0.** De seed legt elk willekeurig getal vast dat de pipeline trekt: de beginruis, en de verse ruis van elke stap. Met dezelfde prompt, negative prompt, seed en hetzelfde aantal stappen maakt dezelfde computer elk van de 786.432 getallen opnieuw. De run van de course gaf ook precies de getallen van de vuurtoren uit [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl), gemaakt door een eerdere run. Op een andere computer is dat niet zeker: zie *Hetzelfde beeld op een andere computer?* verderop.",
    )
    guess_again
    return (guess_again,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De instellingen leggen het beeld vast.** De pipeline heeft geen eigen toeval: elk willekeurig getal komt uit de seed. De **instellingen** van een beeld, de prompt, de negative prompt, de seed en het aantal stappen, leggen het beeld helemaal vast, op één computer met één versie van de software. Een uitkomst is **reproduceerbaar** als dezelfde instellingen opnieuw dezelfde uitkomst geven. Bewaar de instellingen naast een beeld, en je kunt het altijd opnieuw maken; ben je de instellingen kwijt, dan is het beeld een gelukstreffer zonder herhaling.

        **Een bestand voor de instellingen.** Je `make` bewaart een beeld als **PNG**-bestand, een soort bestand voor beelden dat elk getal precies bewaart, en schrijft de instellingen naar een tekstbestand met dezelfde naam: `lighthouse.png` en `lighthouse.txt`. Het tekstbestand heeft een regel voor elke instelling: de naam, een dubbele punt en de waarde. Je `again` leest de vier regels terug, maakt er het beeld mee, en vergelijkt het met de PNG, getal voor getal:
        """),
        mo.Html(C.idea_html("nl")),
        mo.md(r"""
        Alles in een tekstbestand is tekst: de regel `seed: 2` geeft de tekst `"2"`, en `int` maakt er weer het gehele getal 2 van. Een prompt kan zelf een dubbele punt bevatten, zoals *a travel poster: mountains*, en elke regel wordt alleen bij de eerste dubbele punt gesplitst.

        **Een vel om uit te kiezen.** Welke seed, en hoeveel stappen? Een paar beelden maken en naast elkaar bekijken gaat sneller dan raden. Een **vel** legt beelden in rijen en kolommen, elk met andere instellingen; in deze les een rij per aantal stappen en een kolom per seed. Meer stappen kosten meer tijd, want de denoiser draait één keer per stap: in de run van de course duurde een beeld 15,5 seconden bij 1 stap, 21,8 bij 2, 31,1 bij 4 en 52,2 bij 8, op een processor met vier kernen.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **instellingen** | alles waarmee een beeld gemaakt is: de prompt, de negative prompt, de seed en het aantal stappen | `seed: 2` |
        | **reproduceerbaar** | een uitkomst is reproduceerbaar als dezelfde instellingen de uitkomst opnieuw geven | de vuurtoren bij seed 0 en 4 stappen, twee keer gemaakt: 0 getallen verschillen |
        | **vel** | beelden naast elkaar in rijen en kolommen, elk met andere instellingen, om uit te kiezen | 4 seeds bij 4 aantallen stappen |
        | **PNG** | een soort bestand voor beelden dat elk getal bewaart zoals het is | `lighthouse.png` |
        | `open(path, "w")` | opent een bestand om te schrijven: een nieuw, leeg bestand, of een oud bestand dat eerst leeg wordt gemaakt | `open("pictures/lighthouse.txt", "w")` |
        | `f.write(text)` | schrijft tekst naar een open bestand; een nieuwe regel begint alleen waar de tekst `\n` heeft | `f.write("seed: 2\n")` |
        | `line.split(":", 1)` | splitst een tekst alleen bij de eerste dubbele punt, in twee stukken | `"prompt: a: b".split(":", 1)` geeft `['prompt', ' a: b']` |
        | `(a != b).sum()` | hoeveel getallen van twee arrays verschillen: `!=` geeft `True` of `False` op elke plaats, en `sum` telt de `True`'s | 0 voor twee gelijke beelden |
        | `out[r0:r1, c0:c1] = picture` | kopieert een beeld naar een deel van een grotere array: de rijen `r0` tot `r1`, de kolommen `c0` tot `c1` | een beeld op de eigen plaats in een vel |
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een beeld te maken dat je opnieuw kunt maken, en om uit te kiezen:

    1. Maak het beeld met de vier instellingen: `pipeline.make(prompt, negative, seed=seed, steps=steps)` geeft een array van 512 bij 512 bij 3 getallen.
    2. Bewaar het onder een naam, twee keer: het beeld als `naam.png`, en de instellingen als `naam.txt`, voor elke instelling één regel `naam: waarde`.
    3. Om het opnieuw te maken: lees de regels terug, splits elke regel bij de eerste dubbele punt, maak van de seed en de stappen weer gehele getallen met `int`, maak het beeld, en tel hoeveel getallen verschillen van het bewaarde beeld.
    4. Voor een vel: maak een lege array zo hoog als alle rijen en zo breed als alle kolommen, en kopieer elk beeld naar de eigen plaats: rij `r` begint `r` beelden lager, kolom `c` begint `c` beelden verder naar rechts.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 van het recept, op een regel met een dubbele punt in de prompt en op twee kleine arrays. `split(":", 1)` knipt de regel bij de eerste dubbele punt, `strip()` haalt de spaties en de nieuwe regel om de waarde weg, en `int` maakt van een tekst een geheel getal, ook met spaties en een nieuwe regel erom. `np.array` maakt twee kleine arrays van 2 bij 2 getallen, `a != b` vergelijkt de twee plaats voor plaats, en `sum()` telt de plaatsen met een verschil. Voer de cel uit.
    """)
    return


@app.cell
def example_split():
    line = "prompt: a travel poster: mountains and a lake\n"
    name, value = line.split(":", 1)    # alleen bij de eerste dubbele punt
    print(name)
    print(value.strip())
    print(int(" 2\n") + 1)              # int slaat de spatie en de nieuwe regel over
    a = np.array([[0, 255], [128, 64]])
    b = np.array([[0, 255], [128, 65]])
    print(a != b)
    print((a != b).sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De naam is `prompt`, en de waarde houdt de eigen dubbele punt: *a travel poster: mountains and a lake*. `int(" 2\n")` is 2, en er komt 3 uit. De twee arrays verschillen op één plaats, rechtsonder, waar 64 65 werd: `a != b` is alleen daar `True`, en de som van één `True` en drie keer `False` is 1. Twee beelden van 512 bij 512 pixels vergelijk je net zo, op 786.432 plaatsen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_make():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een beeld maken en met de instellingen bewaren

        `make(pipeline, path, prompt, negative, seed, steps)` maakt een beeld en bewaart het met de instellingen, onder `path`, een naam zonder uitgang zoals `"pictures/lighthouse"`. `pipeline.make(prompt, negative, seed=seed, steps=steps)` geeft het beeld. `save_png(pixels, f"{path}.png")`, uit het bestand `work/projects/gen/png.py` dat de course in je project zette, bewaart het. Daarna opent `with open(f"{path}.txt", "w") as f:` het bestand met instellingen, en elke `f.write` schrijft er tekst in: schrijf de vier regels `prompt: …`, `negative: …`, `seed: …` en `steps: …`, elk met `\n` aan het eind. Vervang de twee `...`.

        De check geeft een vervangende `pipeline` zonder model: de pipeline speelt de beelden van de run van de course af, 96 bij 96 pixels. De check roept `make(pipeline, "pictures/lighthouse", "a lighthouse on a rocky coast, watercolor, at sunset", "", 2, 4)` aan in een eigen map, en kijkt naar wat er terugkomt en naar de bestanden in `pictures/`: in `lighthouse.png` hoort het beeld van seed 2 bij 4 stappen, en in `lighthouse.txt` de vier instellingen. Daarna nog drie beelden: één met een negative prompt, één met een dubbele punt in de prompt, en één bij 1 stap. Klopt het, dan bewaart de check je functie in je project, als `work/projects/gen/make.py`.
        """),
        L.task("Maak het beeld met de vier instellingen, en schrijf de instellingen naar het bestand, elk op een eigen regel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_make():
    box_make = L.code_box("make", lines=12)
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
            "Stap 1 en 2 van het recept. `pipeline.make` krijgt eerst de prompt en de negative prompt, en de seed en de stappen met de naam.",
            "Elke `f.write` schrijft tekst, niet meer: `f.write(f\"prompt: {prompt}\\n\")` schrijft één regel, met `\\n` aan het eind. Zonder `\\n` lopen de vier regels in elkaar over.",
            "`    pixels = pipeline.make(prompt, ___, seed=seed, steps=___)` en, voor elke instelling, een regel zoals `        f.write(f\"seed: {___}\\n\")`",
        ],
        why="`pipeline.make(prompt, negative, seed=seed, steps=steps)` maakt het beeld, `save_png` bewaart het als `pictures/lighthouse.png`, en vier regels zoals `f.write(f\"seed: {seed}\\n\")` schrijven `pictures/lighthouse.txt`. De twee bestanden samen bevatten alles wat het beeld nodig heeft: de getallen, en het recept om de getallen opnieuw te maken.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_again(result_make):
    result_make  # opnieuw gemaakt na de check van oefening 1, en de check bewaart je make
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Dezelfde instellingen, hetzelfde beeld

        `again(pipeline, path)` maakt het beeld van `path` opnieuw uit het bestand met instellingen, en telt hoeveel getallen verschillen van het bewaarde beeld. `with open(f"{path}.txt") as f:` opent het bestand met instellingen om te lezen, en de `for`-loop gaat door de regels: splits elke regel bij de eerste dubbele punt, met `line.split(":", 1)`, en zet de waarde, zonder de spaties en de nieuwe regel eromheen, in `settings` onder de naam. Maak daarna het beeld met de vier instellingen, met `int` om de seed en de stappen, en geef `(pixels != read_png(f"{path}.png")).sum()` terug. Vervang de drie `...`.

        De check bewaart `pictures/lighthouse.png` en `pictures/lighthouse.txt` zoals de `make` van de course het doet, voor seed 2 en 4 stappen, en roept `again(pipeline, "pictures/lighthouse")` aan: er hoort 0 terug te komen. Daarna nog vier bewaarde beelden: een prompt met een dubbele punt erin en een negative prompt, een haven bij 2 stappen, een beeld dat met de hand veranderd is in een vierkant van 5 bij 5 pixels, en een bestand met instellingen waarin de seed met de hand veranderd is. Klopt het, dan bewaart de check je functie in je project, als `work/projects/gen/again.py`.
        """),
        L.task("Lees de instellingen terug, maak er het beeld mee, en tel hoeveel getallen verschillen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_again():
    box_again = L.code_box("again", lines=13)
    box_again
    return (box_again,)


@app.cell(hide_code=True)
def check_again(box_again):
    result_again = L.check("again", box_again.value)
    result_again
    return (result_again,)


@app.cell(hide_code=True)
def hints_again():
    L.hints(
        "again",
        [
            "Stap 3 van het recept. De regel `seed: 2` met de nieuwe regel erachter splitst bij de eerste dubbele punt in `\"seed\"` en `\" 2\\n\"`; `strip()` haalt de spatie en de nieuwe regel weg.",
            "`settings[\"seed\"]` is de tekst `\"2\"`, en `int(settings[\"seed\"])` het getal 2. `pixels != read_png(...)` is `True` waar twee getallen verschillen, en `.sum()` telt de `True`'s.",
            "`            name, value = line.split(\":\", ___)`, `            settings[name] = value.___()` en `    return (pixels != read_png(f\"{path}.png\")).___()`",
        ],
        why="`line.split(\":\", 1)` laat een dubbele punt in de prompt op de goede plaats staan, `int` maakt van de seed en de stappen weer getallen, en `(pixels != read_png(f\"{path}.png\")).sum()` telt hoeveel getallen verschillen: 0 voor de vuurtoren, 75 voor het vierkant van 5 bij 5 pixels met elk 3 getallen, en 25.917 van de 27.648 getallen van het kleine beeld van de vervangende pipeline als de seed in het bestand veranderd is.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Een beeld maken met je eigen make

    De eerste knop draait je `make` met de echte Stable Diffusion 1.5 op je eigen computer, en bewaart het beeld en de instellingen in je project, als `work/projects/gen/pictures/` en de naam, met `.png` en `.txt`. De `make` van de course neemt de plaats in zolang je `make` nog niet slaagt voor de check. Na elke stap zie je het ruwe beeld van TAESD, de kleine decoder uit [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl). De tweede knop draait je `again` op de bestanden met deze naam, of de `again` van de course tot de jouwe slaagt. Open het `.txt`-bestand in een teksteditor, verander de seed, bewaar het en druk opnieuw op de tweede knop: hoeveel getallen verschillen er nu? Heb je Stable Diffusion in een eerdere les gedownload, dan staat het model al op je computer; het laden duurde {C.number(C.recorded()["load_seconds"], "nl", 1)} seconden in de run van de course.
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
    seed_box = mo.ui.number(start=0, stop=1000000, value=2, label="Seed")
    steps_box = mo.ui.number(start=1, stop=8, value=4, label="Stappen")
    name_box = mo.ui.text(value="lighthouse", label="Naam van de bestanden")
    make_button = mo.ui.run_button(label="Maak en bewaar met mijn make")
    again_button = mo.ui.run_button(label="Maak opnieuw met mijn again")
    mo.vstack([prompt_box, negative_box, mo.hstack([seed_box, steps_box, name_box], justify="start"),
               mo.hstack([make_button, again_button], justify="start")])
    return again_button, make_button, name_box, negative_box, prompt_box, seed_box, steps_box


@app.cell(hide_code=True)
def demo_make(box_make, make_button, name_box, negative_box, prompt_box, result_make, seed_box, steps_box):
    if not imagegen.downloaded():
        _out = mo.md("*Download eerst Stable Diffusion 1.5, met de knop hierboven.*")
    elif not make_button.value:
        _out = mo.md("*Druk op de eerste knop om het beeld te maken met je `make`.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Schrijf eerst een prompt in het vak.*")
    elif not C.good_name(name_box.value):
        _out = mo.md("*Geef de bestanden een naam van letters, cijfers, `-` en `_`, zoals `lighthouse`.*")
    else:
        _mine = result_make.state == "correct"
        _make = C.learner_function(box_make.value, "make") if _mine else C.course_function("make")
        _who = "je `make`" if _mine else "de `make` van de course, want de jouwe slaagt nog niet voor de check"
        _picture = mo.Html(C.demo_make(_make, prompt_box.value, negative_box.value, int(seed_box.value),
                                       int(steps_box.value), name_box.value,
                                       lambda _html: mo.output.replace(mo.Html(_html)), L.lang))
        _out = mo.vstack([_picture, mo.md(f"*Gemaakt met {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def demo_again(again_button, box_again, name_box, result_again):
    if not imagegen.downloaded():
        _out = mo.md("")
    elif not again_button.value:
        _out = mo.md("*Druk op de tweede knop om het beeld opnieuw te maken met je `again`, uit het bestand met instellingen.*")
    elif not C.good_name(name_box.value):
        _out = mo.md("*Geef de bestanden een naam van letters, cijfers, `-` en `_`, zoals `lighthouse`.*")
    else:
        mo.output.replace(mo.md("*Het beeld wordt opnieuw gemaakt …*"))
        _mine = result_again.state == "correct"
        _again = C.learner_function(box_again.value, "again") if _mine else C.course_function("again")
        _who = "je `again`" if _mine else "de `again` van de course, want de jouwe slaagt nog niet voor de check"
        _out = mo.vstack([mo.Html(C.demo_again(_again, name_box.value, L.lang)), mo.md(f"*Opnieuw gemaakt met {_who}.*")])
    _out
    return


@app.cell(hide_code=True)
def text_other_computer():
    mo.md(r"""
    ### Hetzelfde beeld op een andere computer?

    Op je eigen computer geeft `again` 0, elke keer. Op een andere computer is dat niet zeker. De documentatie van PyTorch zegt zelf dat volledig reproduceerbare uitkomsten niet gegarandeerd zijn tussen versies van PyTorch of tussen platforms, en ook niet tussen een processor en een videokaart, zelfs met dezelfde seed. Een computer rondt na elke optelling af, en de volgorde van een som verandert het laatste cijfer: `(0.1 + 0.2) + 0.3` geeft 0.6000000000000001 en `0.1 + (0.2 + 0.3)` geeft 0.6. Een andere processor of een andere versie van PyTorch kan de 860 miljoen parameters van de denoiser in een andere volgorde optellen, en over de stappen kunnen zulke kleine verschillen een paar pixels veranderen, of soms meer. Bewaar naast de instellingen ook welk model het beeld maakte, en met welke versie van de software: de PNG-bestanden van de AUTOMATIC1111 web UI bevatten naast de seed een hash van het model, een korte vingerafdruk van het bestand.

    ### Oefening 3. Op een andere computer
    """)
    return


@app.cell(hide_code=True)
def choice_computer_cell():
    choice_computer = L.choice(
        "computer",
        question="Een vriend maakt je vuurtoren opnieuw uit je bestand met instellingen, op een laptop met een andere processor en een nieuwere PyTorch. 312 van de 786.432 getallen verschillen, elk met 1 of 2. Wat is de waarschijnlijkste oorzaak?",
        options={
            "right": "Afronding: de sommen lopen in een andere volgorde, en de laatste cijfers verschillen",
            "seed": "De seed geeft op elke computer andere willekeurige getallen, en de beginruis verschilt",
            "png": "Het PNG-bestand raakte getallen kwijt bij het kopiëren",
            "model": "Het model heeft sinds je beeld iets nieuws geleerd",
        },
        correct="right",
        why={
            "right": "Andere sommen ronden net iets anders af, en dat verandert een paar getallen met 1 of 2. Andere willekeurige getallen zouden bijna alle getallen veranderen, zoals de met de hand veranderde seed in de check van oefening 2: 25.917 van de 27.648 getallen van een klein beeld van de vervangende pipeline.",
            "seed": "Met andere beginruis wordt het een ander beeld: hoeveel getallen verschilden er toen de seed in het bestand met de hand veranderd was?",
            "png": "PNG bewaart elk getal zoals het is, en een kopie van een bestand is hetzelfde bestand. Waar kunnen twee runs met dezelfde instellingen nog meer verschillen?",
            "model": "Een gedownload model blijft hetzelfde bestand: het leert niets terwijl het beelden maakt. Wat veranderde er nog meer, met de laptop en de nieuwere PyTorch?",
        },
    )
    choice_computer
    return (choice_computer,)


@app.cell(hide_code=True)
def text_exercise_sheet():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. Een vel om uit te kiezen

        `sheet(rows)` krijgt beelden in rijen: `rows[r][c]` is het beeld in rij `r` en kolom `c`, allemaal even groot, `height` bij `width` pixels met elk `channels` getallen. De functie maakt er één beeld van: een array van `np.zeros`, zo hoog als alle rijen en zo breed als alle kolommen, met elk beeld gekopieerd naar de eigen plaats, en de plaats begint bij rij `r * height` en kolom `c * width` van `out`. De eerste regel haalt `height, width, channels` uit `rows[0][0].shape`, `dtype=rows[0][0].dtype` geeft het vel dezelfde soort getallen als de beelden, en de loops gaan met `range(len(rows))` door de rijen en met `range(len(rows[r]))` door de beelden van een rij. Vervang de `...`.

        `small_rows`, de `SMALL_ROWS` van de course, bevat 2 rijen van 3 beelden van 2 bij 2 pixels, elk in één kleur: elk getal van het eerste beeld is 10, van het tweede 20, tot 60. De check roept `sheet(small_rows)` aan, en daar hoort een array met de vorm (4, 6, 3) uit te komen, met in het eerste kanaal `[[10, 10, 20, 20, 30, 30], [10, 10, 20, 20, 30, 30], [40, 40, 50, 50, 60, 60], [40, 40, 50, 50, 60, 60]]`. Daarna vier eigen vellen: één beeld van 3 pixels hoog en 2 breed (`one_tall`), 3 rijen van 2 beelden van 2 hoog en 3 breed (`wide_3x2`), één rij van 4 beelden van 3 hoog en 2 breed (`tall_1x4`), en 4 rijen van 4 beelden van één pixel (`tiny_4x4`). Klopt het, dan bewaart de check je functie in je project, als `work/projects/gen/sheet.py`.
        """),
        L.task("Maak een lege array voor het hele vel, en kopieer elk beeld naar de eigen plaats."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sheet():
    box_sheet = L.code_box("sheet", lines=9)
    box_sheet
    return (box_sheet,)


@app.cell(hide_code=True)
def check_sheet(box_sheet):
    result_sheet = L.check("sheet", box_sheet.value)
    result_sheet
    return (result_sheet,)


@app.cell(hide_code=True)
def hints_sheet():
    L.hints(
        "sheet",
        [
            "Stap 4 van het recept. Met 2 rijen van 3 beelden van 2 bij 2 pixels is het vel 2 · 2 = 4 pixels hoog en 3 · 2 = 6 breed.",
            "`len(rows)` is het aantal rijen, `len(rows[0])` het aantal beelden in een rij. Het beeld in rij `r` en kolom `c` gaat naar de rijen `r * height` tot `(r + 1) * height` van `out`, en de kolommen `c * width` tot `(c + 1) * width`.",
            "`    out = np.zeros((len(rows) * height, ___ * width, channels), dtype=rows[0][0].dtype)` en `            out[r * height:(r + 1) * height, ___] = rows[r][c]`",
        ],
        why="`np.zeros((len(rows) * height, len(rows[0]) * width, channels), dtype=rows[0][0].dtype)` maakt ruimte voor elk beeld, met dezelfde soort getallen, en `out[r * height:(r + 1) * height, c * width:(c + 1) * width] = rows[r][c]` kopieert elk beeld naar de eigen plaats. Het vel van de course met 16 beelden van 96 bij 96 pixels wordt één beeld van 384 bij 384.",
    )
    return


@app.cell(hide_code=True)
def text_after_sheet(box_sheet, result_sheet):
    mo.vstack([
        mo.md(rf"""
        Het vel van de run van de course, de vuurtoren bij 4 seeds en 4 aantallen stappen, neergelegd door je `sheet` zodra je `sheet` slaagt voor de check, en tot dan door de `sheet` van de course. Het maken van deze 16 beelden duurde {C.number(C.sheet_seconds() / 60, "nl", 1)} minuten:
        """),
        mo.Html(C.framed_sheet(C.learner_sheet(box_sheet.value if result_sheet.state == "correct" else None), L.lang)),
        mo.md(r"""
        Kijk een kolom langs: elke seed houdt de eigen indeling, bij elk aantal stappen. Seed 0 heeft de kust links, seeds 1 en 2 een eilandje in het midden, seed 3 rotsen rechts. De stappen maken de indeling af. Bij 1 stap is het beeld een waas van strepen, bij 2 staan de vormen er al maar zacht, en bij 4 is de vuurtoren scherp. 8 stappen kosten 52 seconden in plaats van 31, en geven een beeld dat niet beter is, alleen een beetje anders: seed 0 krijgt een tweede toren, en op de rotsen van seed 3 verschijnt een vuurtoren.

        ### Oefening 5. Wat het vel laat zien
        """),
    ])
    return


@app.cell(hide_code=True)
def choice_layout_cell():
    choice_layout = L.choice(
        "layout",
        question="Wat laat het vel van de run van de course zien over de seed en het aantal stappen?",
        options={
            "right": "De seed bepaalt de indeling; meer stappen maken dezelfde indeling af",
            "more": "Meer stappen geven altijd een beter beeld",
            "colors": "De stappen bepalen de indeling, en de seed bepaalt alleen de kleuren van het beeld",
            "one": "1 stap is genoeg voor een af beeld",
        },
        correct="right",
        why={
            "right": "De seed legt de beginruis vast, en in de beginruis zit al waar de kust en de zee komen. De stappen halen de ruis weg; met LCM-LoRA zijn 4 genoeg, en 8 veranderen alleen details. Een vel met veel seeds bij weinig stappen is een snelle manier om een indeling te vinden, en daarna maak je het beeld met de gekozen seed bij 4 stappen.",
            "more": "Vergelijk de rijen van 4 en 8 stappen: is het beeld bij 8 beter, of alleen een beetje anders, voor 52 seconden in plaats van 31?",
            "colors": "Kijk één kolom langs: schuift de kust als de stappen veranderen, of als de seed verandert?",
            "one": "Kijk naar de bovenste rij: zie je de vuurtoren bij 1 stap?",
        },
    )
    choice_layout
    return (choice_layout,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De pipeline uit [Binnen in Stable Diffusion: text encoder, denoiser en decoder](/course/open/gen-latent-diffusion?lang=nl) haalt alle willekeurige getallen uit de seed, en de instellingen uit [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) leggen een beeld helemaal vast; je `again` liet het zien: 0 getallen verschillen. Je drie functies staan in je eigen package `gen`, net als de modules uit [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl), en de bestanden van je functies zijn tekst en beelden om zelf te openen. Hierna komt *Sturen met een schets: ControlNet en adapters*: de pipeline krijgt naast de prompt een tweede input, een schets voor de indeling, waar in deze les alleen de seed de indeling bepaalde. In *Project: laat CLIP het beste beeld kiezen* maakt je generator meerdere seeds en laat CLIP kiezen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_computer, choice_layout, result_again, result_make, result_sheet):
    L.wrap_up(result_make, result_again, choice_computer, result_sheet, choice_layout)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
