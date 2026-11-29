# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-latency-and-cost. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-latency-and-cost", "nl")
    C = L.checks   # de verzonnen GPU, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bill():
    quick_bill = L.choice(
        "quick-bill",
        question="Een model traint 3 dagen op 16 GPU's, dag en nacht, en één GPU-uur kost 2 dollar. Wat kost de run?",
        options={
            "days": "96 dollar",
            "hours": "1.152 dollar",
            "right": "2.304 dollar",
            "more": "55.296 dollar",
        },
        correct="right",
        why={
            "right": "16 GPU's × 72 uur = 1.152 GPU-uren, en tegen 2 dollar per GPU-uur is dat 2.304 dollar. Deze les gebruikt de prijs van een GPU-uur voor iets anders: wat de tokens van een draaiend model kosten.",
            "days": "96 is 16 GPU's × 3 dagen × 2 dollar: zo reken je met GPU-dagen, niet met GPU-uren. Hoeveel uur heeft een dag? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "hours": "1.152 is het aantal GPU-uren: 16 × 3 × 24. Wat kost elk GPU-uur? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "more": "55.296 telt de 24 uur van een dag twee keer. Hoeveel GPU-uren gebruiken 16 GPU's in 3 dagen? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
        },
    )
    quick_bill
    return (quick_bill,)


@app.cell(hide_code=True)
def quick_check_same():
    quick_same = L.choice(
        "quick-same",
        question="Een run van 30.000 GPU-uren gaat van 250 naar 500 GPU's. Wat verandert er?",
        options={
            "right": "Half zo veel dagen, voor dezelfde rekening",
            "cheaper": "De helft van de kosten, in evenveel dagen",
            "both": "Half zo veel dagen en de helft van de kosten",
            "dearer": "Twee keer zoveel kosten",
        },
        correct="right",
        why={
            "right": "De GPU-uren blijven 30.000, dus blijft de rekening gelijk; twee keer zoveel GPU's maken de uren vol in de helft van de dagen. In deze les betaalt hetzelfde GPU-uur voor meer tokens als de GPU veel mensen tegelijk bedient.",
            "cheaper": "De rekening is het aantal GPU-uren keer de prijs van één GPU-uur, en de GPU-uren blijven 30.000. Wat veranderen twee keer zoveel GPU's? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "both": "Het aantal dagen halveert, terwijl de GPU-uren 30.000 blijven. Wat gebeurt er met de rekening? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "dearer": "Twee keer zoveel GPU's in de helft van de dagen gebruiken evenveel GPU-uren. Wat doet dat met de rekening? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
        },
    )
    quick_same
    return (quick_same,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een model trainen betaal je één keer; het gebruiken betaal je elke dag. Een dienst die mensen antwoordt met een language model huurt dag en nacht GPU's, en elk antwoord kost wat GPU-tijd. De mensen willen snel een antwoord, en de dienst wil dat elk token zo weinig mogelijk kost. Deze twee wensen trekken elk een andere kant op, en de keuze tussen de twee bepaalt wat een token kost: van meer dan tien dollar per miljoen tokens tot een paar cent, op dezelfde GPU.

    **Een voorbeeld uit het dagelijks leven.** Een taxi neemt je alleen mee en vertrekt meteen: snel, maar je betaalt de hele auto. Een bus neemt vijftig mensen mee voor ongeveer dezelfde brandstof, dus kost een plek veel minder; wel stopt de bus voor de anderen, en kom je iets later aan. De taxi is een GPU die één verzoek tegelijk beantwoordt; de bus is een GPU die veel verzoeken tegelijk beantwoordt.
    """)
    return


@app.cell(hide_code=True)
def predict_step():
    guess_step = L.guess(
        "step64",
        question="De demo hieronder draait een stand-in voor een language model: 8 layers van 2.048 units. Op de computer van de course duurt één stap voor 1 verzoek 1,66 ms. Hoe lang duurt één stap voor 64 verzoeken tegelijk, denk je?",
        options={
            "same": "Ongeveer 1,7 ms: de stap leest dezelfde weights",
            "twice": "Ongeveer 4 ms: twee keer zo lang",
            "right": "Ongeveer 12 ms: 7 keer zo lang, voor 64 keer zoveel werk",
            "times": "Ongeveer 106 ms: 64 keer zo lang, het ene verzoek na het andere",
        },
        reveal="**Ongeveer 12 ms**: 11,96 ms, 7,2 keer zo lang als één verzoek, voor 64 keer zoveel werk. Zo krijgen de 64 verzoeken samen bijna 9 keer zoveel uitkomsten per seconde als één verzoek alleen. Een deel van elke stap blijft gelijk, hoeveel verzoeken de stap ook bedient; *Het idee* hieronder laat zien welk deel.",
    )
    guess_step
    return (guess_step,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Eén token per stap.** Een language model schrijft een antwoord token voor token, en elk token kost één stap: één keer door het hele model. In elke stap leest de GPU alle weights van het model. Voor één enkel verzoek kost dat lezen het grootste deel van de tijd van de stap, en het werk aan dat ene token is klein in vergelijking.

        **Batching.** Een server kan de verzoeken van veel gebruikers samen door het model halen, in één batch. Elke stap leest de weights dan één keer en geeft elk verzoek in de batch één token. Dat heet **batching**. Het lezen blijft gelijk en alleen het werk voor de verzoeken groeit, dus duurt een stap met 64 verzoeken veel minder dan 64 keer zo lang als een stap met één. Een eenvoudig model van één stap:
        """),
        L.formula(r"\text{stap} = \text{vast deel} + \text{batch} \times \text{deel per verzoek}"),
        mo.md(r"""
        en de tokens per seconde van de GPU zijn de batch gedeeld door de tijd van een stap. Het plaatje laat één stap van een verzonnen GPU zien, met 20 ms om de weights te lezen en 0,1 ms voor elk verzoek.

        **Wachten.** De latency van een antwoord is de tijd die een gebruiker op het antwoord wacht. Een antwoord van 500 tokens kost 500 stappen, dus is de latency 500 keer de tijd van een stap. Een grotere batch maakt elke stap iets langer, en zo elk antwoord iets trager.

        **Kosten per token.** Een GPU kost de prijs per uur, druk bezig of niet. De **kosten per token** zijn de prijs van een uur gedeeld door de tokens die de GPU in dat uur maakt; aanbieders van language models geven de kosten per miljoen tokens:
        """),
        L.formula(r"\text{dollar per miljoen tokens} = \frac{\text{prijs per uur}}{\text{tokens per seconde} \times 3600} \times 10^{6}"),
        mo.md(r"""
        Meer tokens per seconde voor dezelfde prijs maken elk token goedkoper. Een aanbieder kiest dus: kleine batches voor snelle antwoorden, grote batches voor goedkope tokens.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **batching** | "BET-sjing" | de verzoeken van veel gebruikers samen door een model halen, zodat elke stap elk verzoek één token geeft | `batch / step_ms * 1000` |
        | **kosten per token** | "kosten per TOO-ken" | de prijs van een GPU-uur gedeeld door de tokens die de GPU in dat uur maakt, meestal per miljoen tokens | `price_per_hour / tokens_per_hour` |
        """),
        L.watch_out("Batching loont zolang de verzoeken het lezen van de weights delen. Hoe meer verzoeken, hoe zwaarder het eigen werk van elk verzoek telt: op de verzonnen GPU maakt een batch van 256 elke stap meer dan twee keer zo lang als één verzoek."),
        L.watch_out("Een GPU kost de prijs per uur ook in een uur zonder verzoeken, dus maken stille uren elk token duurder. En de kosten per token tellen alleen de GPU: stroom, mensen en de rest van de server komen erbij, zoals in [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl)."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je de latency en de kosten van een model dat mensen bedient:

    1. Zoek op hoe lang één stap duurt voor elke grootte van de batch: meet het, of gebruik een model met een vast deel en een deel per verzoek.
    2. De tokens per seconde zijn de batch gedeeld door de seconden van één stap.
    3. Een antwoord van *n* tokens kost *n* stappen: *n* keer de tijd van één stap is hoe lang een gebruiker wacht.
    4. Dollar per miljoen tokens: de prijs per uur, gedeeld door de tokens per seconde keer 3.600, keer 10<sup>6</sup>.
    5. Neem de grootste batch waarbij de antwoorden niet langer duren dan gebruikers willen wachten.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De verzonnen GPU van het plaatje, voor 2 dollar per uur: voor batches van 1, 8, 64 en 256 verzoeken de tijd van één stap, de tokens per seconde, hoe lang een antwoord van 500 tokens duurt, en wat een miljoen tokens kost. `round(x, 2)` rondt `x` af op twee decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_batches():
    price = 2          # dollar voor één uur van de GPU
    answer = 500       # tokens in één antwoord

    for batch in [1, 8, 64, 256]:
        step = 20 + 0.1 * batch                 # ms: de weights lezen, en het werk voor elk verzoek
        per_second = batch / step * 1000        # tokens per seconde, voor alle verzoeken samen
        seconds = answer * step / 1000          # hoe lang één antwoord duurt
        dollars = price / (per_second * 3600) * 10 ** 6
        print("batch", batch, "|", round(step, 1), "ms per stap |", round(per_second), "tokens/s |",
              round(seconds, 2), "s per antwoord |", round(dollars, 2), "dollar per miljoen tokens")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Eén verzoek tegelijk krijgt 50 tokens per seconde, voor 11,17 dollar per miljoen tokens. Een batch van 64 krijgt 2.424 tokens per seconde (49 keer zoveel) voor 0,23 dollar, terwijl elk antwoord 13,2 seconden duurt in plaats van 10,05. Met 256 verzoeken kost een miljoen tokens 0,10 dollar, maar duurt elk antwoord 22,8 seconden, meer dan twee keer zo lang als alleen. Hoe lang de gebruikers willen wachten bepaalt welke batch goed is, en oefening 3 kiest de batch.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De kosten van een miljoen tokens

        `cost_per_million(price_per_hour, tokens_per_second)` moet teruggeven wat een miljoen tokens kosten op een GPU die `price_per_hour` dollar per uur kost en `tokens_per_second` tokens per seconde maakt. Vervang de `...`. De check roept `cost_per_million(2, 50)` aan, ongeveer één verzoek tegelijk op de verzonnen GPU, wat ongeveer `11.11` moet geven, en probeert andere prijzen en snelheden.
        """),
        L.task("Laat `cost_per_million` de dollars voor een miljoen tokens teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("cost", lines=3)
    box_cost
    return (box_cost,)


@app.cell(hide_code=True)
def check_cost(box_cost):
    result_cost = L.check("cost", box_cost.value)
    result_cost
    return (result_cost,)


@app.cell(hide_code=True)
def hints_cost():
    L.hints(
        "cost",
        [
            "Stap 4 van het recept: in een uur maakt de GPU `tokens_per_second` tokens in elk van de 3.600 seconden. `price_per_hour` gedeeld door de tokens van dat uur geeft de kosten van één token, en een miljoen tokens kosten `10 ** 6` keer zoveel.",
            "Met 10 dollar per uur en 1 token per seconde maakt een GPU 3.600 tokens in een uur: één token kost 10 / 3.600 dollar, en een miljoen tokens ongeveer 2.778 dollar.",
            "`    return price_per_hour / (___) * 10 ** 6`",
        ],
        why="`return price_per_hour / (tokens_per_second * 3600) * 10 ** 6`. Met 50 tokens per seconde maakt de GPU 180.000 tokens in een uur: 2 dollar / 180.000 × 10<sup>6</sup> = 11,11 dollar per miljoen tokens.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De tokens per seconde van een batch

        `tokens_per_second(batch, fixed_ms, per_request_ms)` moet de tokens per seconde teruggeven van een GPU die `batch` verzoeken tegelijk bedient, als een stap `fixed_ms` ms kost om de weights te lezen en `per_request_ms` ms extra voor elk verzoek in de batch. De laatste regel rekent de ms van één stap om naar tokens per seconde. Vervang de `...` zodat `step_ms` de ms van één stap is. De check roept `tokens_per_second(64, 20, 0.1)` aan, een batch van 64 op de verzonnen GPU, wat ongeveer `2424.24` moet geven, en probeert andere GPU's.
        """),
        L.task("Laat `step_ms` de ms van één stap voor de hele batch zijn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speed():
    box_speed = L.code_box("speed", lines=5)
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
            "Stap 1 van het recept: een stap betaalt `fixed_ms` één keer, voor de hele batch, en `per_request_ms` voor elk van de `batch` verzoeken. Samen is dat `step_ms`.",
            "Met een vast deel van 5 ms en 0,5 ms per verzoek duurt een stap voor 10 verzoeken 5 + 5 = 10 ms, en geeft de stap 10 tokens: 1.000 tokens per seconde.",
            "`    step_ms = fixed_ms + ___`",
        ],
        why="`step_ms = fixed_ms + batch * per_request_ms`. Voor een batch van 64: 20 + 6,4 = 26,4 ms per stap, dus 64 / 26,4 × 1.000 = 2.424 tokens per seconde, tegen 50 voor één verzoek alleen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_batch():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Snel genoeg, en zo goedkoop mogelijk

        `largest_batch(batches, step_ms, answer_tokens, limit_seconds)` moet de grootste batch uit de lijst `batches` teruggeven waarbij antwoorden van `answer_tokens` tokens hoogstens `limit_seconds` seconden duren, of 0 als geen enkele batch past. `step_ms[i]` is hoe lang één stap duurt met `batches[i]` verzoeken tegelijk. De loop `for i in range(len(batches))` gaat van klein naar groot langs de batches, en `best` onthoudt de laatste passende batch. Vervang de `...` zodat `seconds` de duur van één antwoord is, in seconden. De check roept `largest_batch(BATCHES, STEP_MS, 500, 15)` aan, waarbij `BATCHES` gelijk is aan `[1, 2, 4, 8, 16, 32, 64, 128, 256]` en `STEP_MS` de stappen van de verzonnen GPU bevat: `[20.1, 20.2, 20.4, 20.8, 21.6, 23.2, 26.4, 32.8, 45.6]`. Dat moet `64` geven, en de check probeert andere limieten en GPU's.
        """),
        L.task("Laat `seconds` de duur van één antwoord zijn, in seconden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_batch():
    box_batch = L.code_box("batch", lines=9)
    box_batch
    return (box_batch,)


@app.cell(hide_code=True)
def check_batch(box_batch):
    result_batch = L.check("batch", box_batch.value)
    result_batch
    return (result_batch,)


@app.cell(hide_code=True)
def hints_batch():
    L.hints(
        "batch",
        [
            "Stap 3 van het recept: een antwoord van `answer_tokens` tokens kost `answer_tokens` stappen van elk `step_ms[i]` ms, en `seconds` geeft de duur daarvan in seconden.",
            "Met stappen van 20 ms duurt een antwoord van 100 tokens 2.000 ms: 2 seconden. Binnen een limiet van 2,2 seconden passen stappen tot 22 ms.",
            "`        seconds = ___ / 1000`",
        ],
        why="`seconds = step_ms[i] * answer_tokens / 1000`. Op de verzonnen GPU duurt een antwoord bij een batch van 64 precies 26,4 × 500 / 1.000 = 13,2 seconden, binnen de 15; bij 128 verzoeken duurt het 16,4 seconden, te lang. Het antwoord is dus 64.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Batching op jouw computer

    De demo draait een stand-in voor een language model op jouw computer: 8 layers van 2.048 units, zonder de delen die een token kiezen. Elke rij van een batch staat voor één verzoek, en een stap geeft elk verzoek één uitkomst, zoals een stap van een language model één token geeft. De demo meet één stap voor 1, 4, 16, 64 en 256 verzoeken tegelijk, telkens de mediaan van 20 stappen. Druk op de knop; het meten duurt een paar seconden.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    measure_button = mo.ui.run_button(label="Meet op mijn computer")
    measure_button
    return (measure_button,)


@app.cell(hide_code=True)
def demo_measure(measure_button):
    if not measure_button.value:
        _out = mo.md("*Druk op de knop om op jouw computer te meten.*")
    else:
        _m = C.demo()
        _out = mo.vstack([mo.Html(C.demo_picture(_m, L.lang)), mo.md(C.demo_say(_m, L.lang))])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Op de computer van de course duurde een stap voor één verzoek 1,66 ms (ongeveer 602 tokens per seconde) en een stap voor 64 verzoeken 11,96 ms: 7,2 keer zo lang, voor bijna 9 keer zoveel tokens per seconde. Op de verzonnen GPU maakten 64 verzoeken een stap slechts een derde langer. Een CPU doet weinig FLOPs voor elk getal dat de CPU leest, dus weegt het werk voor elk verzoek daar zwaarder; een GPU rekent veel sneller dan de GPU de weights leest, en batching loont het meest op een GPU. De getallen verschillen van run tot run: in vijf runs op de computer van de course ging de verhouding voor 64 verzoeken van 6,8 tot 8,7.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_batchapi():
    mo.md(r"""
    ### Oefening 4. De halve prijs, binnen een dag

    OpenAI en Anthropic, twee makers van language models, bieden een batch-optie: je levert veel verzoeken tegelijk in, krijgt de antwoorden binnen 24 uur, en betaalt de helft van de gewone prijs.
    """)
    return


@app.cell(hide_code=True)
def choice_batchapi_cell():
    choice_batchapi = L.choice(
        "batchapi",
        question="Waarom kunnen de makers de helft van de prijs vragen?",
        options={
            "shorter": "Antwoorden in een batch worden ingekort en bevatten zo minder tokens",
            "right": "De makers kunnen wachten op ruimte en grote, volle batches draaien, dus kost elk token minder GPU-tijd",
            "smaller": "Verzoeken in een batch gaan naar een kleiner en zwakker model, dat per token minder kost, en niemand controleert de antwoorden",
            "cool": "Een dag wachten laat de GPU's afkoelen, zodat de GPU's sneller rekenen",
        },
        correct="right",
        why={
            "right": "Met een dag de tijd kan de aanbieder stille uren en grote batches vullen. Elke stap bedient dan veel verzoeken, de GPU maakt meer tokens per uur voor dezelfde prijs, en elk token kost minder. De gebruiker betaalt met tijd: de latency gaat van seconden naar uren.",
            "shorter": "De antwoorden van een batch-optie zijn even lang als de gewone antwoorden. Wat kan de aanbieder met de verzoeken doen als er een dag de tijd is?",
            "smaller": "Een batch-optie gebruikt dezelfde modellen als de gewone optie. Wat kan de aanbieder met de GPU's doen als er een dag de tijd is?",
            "cool": "Een GPU rekent na een pauze niet sneller. Wat verandert er als een aanbieder niet meteen hoeft te antwoorden?",
        },
    )
    choice_batchapi
    return (choice_batchapi,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) berekende de prijs van een training uit de GPU-uren; deze les doet hetzelfde voor het gebruik van een model, per miljoen tokens. *Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde* liet al zien dat 100 teksten tegelijk 11 keer zoveel tekens per seconde gaven als één tekst; hier bepaalt hetzelfde effect wat een token kost, en hoe lang een gebruiker wacht. Daarmee begint de module *Inference*, over het draaien van een getraind model voor de mensen die het model gebruiken. De volgende les is *Lezen en schrijven: prefill en decode*: waarom elke stap alle weights leest, en waarom het lezen van een lang verzoek per token minder kost dan het schrijven van een lang antwoord.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_batchapi, result_batch, result_cost, result_speed):
    L.wrap_up(result_cost, result_speed, result_batch, choice_batchapi)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
