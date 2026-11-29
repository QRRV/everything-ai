# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-prefill-decode. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-prefill-decode", "nl")
    C = L.checks   # de demo met het chat model, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl) en [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_read():
    quick_read = L.choice(
        "quick-read",
        question="Het geheugen van een GPU leest 2 TB per seconde. Hoe lang duurt het om 8 GB aan weights één keer te lezen?",
        options={
            "milli16": "16 milliseconden",
            "seconds": "4 seconden",
            "right": "4 milliseconden",
            "quarter": "0,25 milliseconden",
        },
        correct="right",
        why={
            "right": "8 GB / 2.000 GB per seconde = 0,004 seconden: 4 ms. Deze les laat zien dat een language model zo alle weights leest voor elk token dat het model schrijft.",
            "milli16": "16 is de 8 GB keer de 2 TB per seconde. Wat doe je met de bytes en de bytes per seconde? Zie [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl).",
            "seconds": "4 seconden deelt 8 door 2, en vergeet dat 2 TB per seconde 2.000 GB per seconde is. Hoe lang duren 8 GB met 2.000 GB per seconde? Zie [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl).",
            "quarter": "0,25 is 2 gedeeld door 8, verkeerd om. Welk getal komt bovenaan: de bytes, of de bytes per seconde? Zie [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl).",
        },
    )
    quick_read
    return (quick_read,)


@app.cell(hide_code=True)
def quick_check_batch():
    quick_batch = L.choice(
        "quick-batch",
        question="Op de verzonnen GPU leest een stap de weights in 20 ms, en kost de stap 0,1 ms extra voor elk verzoek in de batch. Hoeveel tokens per seconde krijgt een batch van 100 verzoeken?",
        options={
            "right": "3.333 tokens per seconde",
            "one": "50 tokens per seconde",
            "fixed": "5.000 tokens per seconde, alleen de weights",
            "slow": "33 tokens per seconde",
        },
        correct="right",
        why={
            "right": "Een stap duurt 20 + 100 × 0,1 = 30 ms en geeft elk van de 100 verzoeken één token: 100 / 0,030 = 3.333 tokens per seconde. Deze les kijkt in zo'n stap, en naar de reden dat het lezen van de weights het grootste deel kost.",
            "one": "50 tokens per seconde is één verzoek alleen: 1 token per 20 ms. Hoeveel tokens geeft een stap voor 100 verzoeken? Zie [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).",
            "fixed": "5.000 telt alleen de 20 ms voor het lezen van de weights. Wat voegen de 100 verzoeken toe aan elke stap? Zie [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).",
            "slow": "33 tokens per seconde is één token per 30 ms: één verzoek in een stap van 100. Hoeveel verzoeken krijgen een token in elke stap? Zie [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).",
        },
    )
    quick_batch
    return (quick_batch,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Plak een lange tekst in een chat model en vraag om een kort antwoord: het antwoord begint na een moment, en komt dan woord voor woord. Een lang antwoord duurt veel langer dan het lezen van een lange tekst. Aanbieders van language models rekenen dat verschil door in de prijs: een token dat het model schrijft kost een paar keer zoveel als een token dat het model leest. De oorzaak van dat verschil bepaalt hoe snel een model antwoordt, en wat elk antwoord kost.

    **Een voorbeeld uit het dagelijks leven.** Een vertaler werkt met een zwaar woordenboek op een plank aan de andere kant van de kamer. Om een pagina te lezen haalt de vertaler het woordenboek één keer, en zoekt alle woorden van de pagina in één keer op. Schrijven gaat anders: elk woord van de vertaling hangt af van de eerdere woorden, dus loopt de vertaler voor elk woord opnieuw naar de plank. Een pagina lezen kost één wandeling; een pagina schrijven kost een wandeling per woord.
    """)
    return


@app.cell(hide_code=True)
def predict_write():
    guess_write = L.guess(
        "write50",
        question="De demo hieronder geeft het chat model Qwen3-0.6B een prompt van 518 tokens, en laat het model een antwoord van 50 tokens schrijven. Op de computer van de course duurt het lezen van de prompt 1,4 seconden. Hoe lang duurt het schrijven van de 50 tokens, denk je?",
        options={
            "tenth": "Ongeveer 0,14 seconden: een tiende van de tokens, dus een tiende van de tijd van het lezen",
            "same": "Ongeveer 1,4 seconden: even lang als het lezen",
            "right": "Ongeveer 4,3 seconden: drie keer het lezen, voor een tiende van de tokens",
            "much": "Ongeveer 14 seconden: tien keer het lezen",
        },
        reveal="**Ongeveer 4,3 seconden**: 4,30 seconden, drie keer zo lang als het lezen van de 518 tokens van de prompt, voor 50 tokens. Per token duurde lezen 2,7 ms en schrijven 86 ms: 31 keer zo lang. *Het idee* hieronder laat zien waarom.",
    )
    guess_write
    return (guess_write,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee fasen.** Een language model beantwoordt een prompt in twee fasen. Eerst leest het model de hele prompt: alle tokens gaan samen door het model, in één keer, zoals de verzoeken van een batch in [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl). Dat heet de **prefill**. Daarna schrijft het model het antwoord token voor token, zoals in [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl): elk nieuw token gaat terug het model in om het volgende token te maken, dus kost elk token een eigen stap. Dat heet de **decode**-fase.

        **Wat elke fase leest.** De weights staan in het geheugen, ver van de plek waar de chip rekent, zoals in [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl), en bij elke doorgang door het model worden alle weights gelezen. De prefill leest de weights één keer voor alle tokens van de prompt. De decode-fase leest de weights opnieuw voor elk token dat de fase schrijft, en doet er alleen het werk van één token mee. Een stap van de decode-fase kan dus nooit korter duren dan het lezen van de weights:
        """),
        L.formula(r"\text{kortste stap} = \frac{\text{bytes van de weights}}{\text{bytes per seconde van het geheugen}}"),
        mo.md(r"""
        Om het volgende token te schrijven heeft het model ook nodig wat het model voor de eerdere tokens berekende. Dat bewaart het model uit de prefill en uit de eerdere stappen, zodat het model de prompt niet opnieuw berekent; een latere les laat zien hoe het model dat bewaart. Voor één verzoek zijn de seconden van een antwoord de tokens van de prompt met de snelheid van lezen, plus de tokens van het antwoord met de snelheid van schrijven:
        """),
        L.formula(r"\text{seconden} = \frac{\text{tokens van de prompt}}{\text{gelezen tokens per seconde}} + \frac{\text{tokens van het antwoord}}{\text{geschreven tokens per seconde}}"),
        mo.md(r"""
        Het plaatje laat de demo van deze les zien op de computer van de course: de prefill leest 518 tokens in één keer, en de decode-fase schrijft 50 tokens in 50 stappen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **prefill** | "PRIE-fil" | de eerste fase van een antwoord: het model leest alle tokens van de prompt samen, in één keer | `model(torch.tensor([prompt_ids]))` |
        | **decode** | "die-KOOD" | de tweede fase: het model schrijft het antwoord token voor token, en elke stap leest alle weights voor één nieuw token | `model(torch.tensor([[token]]))` |
        """),
        L.watch_out("Een chat model krijgt het hele gesprek als prompt: de rollen, de voorbeelden en elk eerder bericht, zoals in [Goed vragen: rollen, voorbeelden en stappen](/course/open/start-prompt-basics?lang=nl). Een lang gesprek maakt een lange prompt, en de prefill van elk nieuw antwoord leest de hele prompt."),
        L.watch_out("De decode-fase is traag door het lezen, niet door de FLOPs: een geschreven token vraagt ongeveer evenveel FLOPs als een gelezen token. Zo loont het om veel gebruikers tegelijk te bedienen, zoals in [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl): een stap van de decode-fase leest de weights dan één keer voor alle verzoeken in de batch."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je hoe lang een antwoord duurt, en waar de tijd heen gaat:

    1. Tel de tokens van de prompt en de tokens van het antwoord.
    2. Zoek de snelheid van lezen en de snelheid van schrijven: meet de twee, zoals de demo hieronder doet.
    3. De prefill duurt de tokens van de prompt gedeeld door de snelheid van lezen.
    4. De decode-fase duurt de tokens van het antwoord gedeeld door de snelheid van schrijven.
    5. Voor één verzoek schrijft de decode-fase hoogstens zoveel tokens per seconde als het geheugen alle weights in een seconde kan lezen: de bytes per seconde van het geheugen, gedeeld door de bytes van de weights.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De snelheden van de computer van de course, afgerond uit de demo hieronder: lezen met 360 tokens per seconde, schrijven met 12. Voor drie verzoeken (een korte vraag met een lang antwoord, een samenvatting van een lange tekst en een verhaal): hoe lang de prefill en de decode-fase duren. `round(x, 1)` rondt `x` af op één decimaal. Voer de cel uit.
    """)
    return


@app.cell
def example_requests():
    read_rate = 360      # tokens per seconde om de prompt te lezen, op de computer van de course
    write_rate = 12      # tokens per seconde om het antwoord te schrijven

    names = ["vraag", "samenvatting", "verhaal"]
    prompt_sizes = [30, 2000, 500]
    answer_sizes = [200, 100, 800]

    for i in range(len(names)):
        read = prompt_sizes[i] / read_rate
        write = answer_sizes[i] / write_rate
        print(names[i], "|", prompt_sizes[i], "tokens gelezen in", round(read, 1), "s |",
              answer_sizes[i], "geschreven in", round(write, 1), "s |",
              round(read + write, 1), "s in totaal")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De vraag leest de 30 tokens in een tiende van een seconde, en schrijft daarna 16,7 seconden. De samenvatting leest 20 keer zoveel tokens als er geschreven worden, en is toch langer bezig met schrijven dan met lezen: 8,3 seconden tegen 5,6. Op deze computer duurt één geschreven token even lang als 30 gelezen tokens, want 360 / 12 = 30.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_seconds():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De seconden van een antwoord

        `answer_seconds(prompt_tokens, answer_tokens, read_per_second, write_per_second)` moet teruggeven hoeveel seconden een antwoord duurt: het model leest `prompt_tokens` tokens met `read_per_second` tokens per seconde, en schrijft daarna `answer_tokens` tokens met `write_per_second`. Vervang de `...`. De check roept `answer_seconds(2000, 100, 360, 12)` aan, de samenvatting van het uitgewerkte voorbeeld, wat ongeveer `13.89` moet geven, en probeert andere verzoeken en snelheden.
        """),
        L.task("Laat `answer_seconds` de seconden van lezen en schrijven samen teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_seconds():
    box_seconds = L.code_box("seconds", lines=3)
    box_seconds
    return (box_seconds,)


@app.cell(hide_code=True)
def check_seconds(box_seconds):
    result_seconds = L.check("seconds", box_seconds.value)
    result_seconds
    return (result_seconds,)


@app.cell(hide_code=True)
def hints_seconds():
    L.hints(
        "seconds",
        [
            "Stap 3 en 4 van het recept: de prefill duurt `prompt_tokens` gedeeld door `read_per_second` seconden, en de decode-fase duurt de tokens van het antwoord gedeeld door de snelheid van schrijven. Het antwoord duurt de twee samen.",
            "Het lezen van een prompt van 100 tokens met 50 tokens per seconde duurt 2 seconden, en het schrijven van een antwoord van 30 tokens met 10 per seconde duurt 3: samen 5 seconden.",
            "`    return prompt_tokens / read_per_second + ___`",
        ],
        why="`return prompt_tokens / read_per_second + answer_tokens / write_per_second`. Voor de samenvatting: 2.000 / 360 = 5,56 seconden lezen, en 100 / 12 = 8,33 seconden schrijven: samen 13,89 seconden.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel van de tijd naar schrijven gaat

        `writing_share(prompts, answers, read_per_second, write_per_second)` moet het deel van de tijd teruggeven dat naar schrijven gaat, voor een lijst verzoeken: `prompts[i]` is het aantal tokens van de prompt van verzoek `i`, en `answers[i]` het aantal tokens van het antwoord. De loop `for i in range(len(prompts))` gaat langs de verzoeken; `reading` telt de seconden van het lezen op, en `writing` moet de seconden van het schrijven optellen. Vervang de `...`. De check roept `writing_share([500, 2000, 100], [50, 100, 300], 360, 12)` aan, wat ongeveer `0.84` moet geven, en probeert andere verzoeken.
        """),
        L.task("Laat `writing` groeien met de seconden voor het schrijven van antwoord `i`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=8)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "Stap 4 van het recept, voor elk verzoek: het antwoord van verzoek `i` heeft `answers[i]` tokens, en het model schrijft de tokens met de snelheid van schrijven. Tel de seconden van dat schrijven op bij `writing`, zoals de regel erboven de seconden van het lezen optelt bij `reading`.",
            "Twee verzoeken van 100 tokens in en 10 uit, met 100 tokens per seconde voor lezen en 10 voor schrijven: elk verzoek leest 1 seconde en schrijft 1 seconde, dus gaat de helft van de tijd naar schrijven: 0,5.",
            "`        writing = writing + ___`",
        ],
        why="`writing = writing + answers[i] / write_per_second`. De drie verzoeken lezen 1,39 + 5,56 + 0,28 = 7,22 seconden en schrijven 4,17 + 8,33 + 25 = 37,5 seconden: 37,5 / 44,72 = 0,84. De prompts hebben bijna 6 keer zoveel tokens als de antwoorden, en toch gaat de meeste tijd naar schrijven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_most():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Het snelst dat een model kan schrijven

        Elke stap van de decode-fase leest alle weights, dus krijgt één verzoek hoogstens zoveel tokens per seconde als het geheugen alle weights in een seconde kan lezen. `most_tokens_per_second(params, bytes_per_number, bandwidth)` moet dat hoogste aantal teruggeven: het model heeft `params` getallen van elk `bytes_per_number` bytes, en het geheugen leest `bandwidth` bytes per seconde. Vervang de `...`. De check roept `most_tokens_per_second(596049920, 2, 3.35e12)` aan: Qwen3-0.6B met 2 bytes per getal op een H100, met een geheugen dat 3,35 TB per seconde leest; `3.35e12` is 3,35 × 10<sup>12</sup>. Dat moet ongeveer `2810.17` geven, en de check probeert andere modellen en geheugens.
        """),
        L.task("Laat `most_tokens_per_second` het hoogste aantal tokens per seconde voor één verzoek teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_most():
    box_most = L.code_box("most", lines=4)
    box_most
    return (box_most,)


@app.cell(hide_code=True)
def check_most(box_most):
    result_most = L.check("most", box_most.value)
    result_most
    return (result_most,)


@app.cell(hide_code=True)
def hints_most():
    L.hints(
        "most",
        [
            "Stap 5 van het recept: de weights zijn `params` getallen van elk `bytes_per_number` bytes, en het geheugen leest `bandwidth` bytes per seconde. Hoe vaak per seconde kan het geheugen alle weights lezen?",
            "Een model van 1.000 getallen van elk 2 bytes neemt 2.000 bytes in. Een geheugen van 10.000 bytes per seconde leest de 2.000 bytes 5 keer per seconde: hoogstens 5 tokens per seconde.",
            "`    return bandwidth / (___)`",
        ],
        why="`return bandwidth / (params * bytes_per_number)`. Qwen3-0.6B met 2 bytes per getal neemt 1,19 GB in, en een H100 leest 3.350 GB per seconde: hoogstens 2.810 tokens per seconde voor één verzoek.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Lezen en schrijven op jouw computer

    De demo draait het chat model Qwen3-0.6B op jouw computer. De prompt is de openingsscène van een toneelstuk van Shakespeare, met de vraag wat er in de scène gebeurt. De demo meet de prefill van de prompt en 50 stappen van de decode-fase, met bij elke stap het waarschijnlijkste token, en laat zien wat het model schreef. Het model neemt ongeveer 2,4 GB geheugen in, met 4 bytes per getal. Druk op de knop; laden en meten duren ongeveer tien seconden.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label="Download Qwen3-0.6B (1,5 GB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    C.download_or_stop(get_button, {
        "ask": "*Het chat model Qwen3-0.6B staat nog niet op je computer. De knop downloadt het één keer van Hugging Face, `Qwen/Qwen3-0.6B` in een vaste versie, 1,5 GB, onder de Apache-2.0-licentie, met de tokenizer van Qwen3-0.6B-Base.*",
        "busy": "**Downloaden** {done} van {total} MB …",
        "no_net": "*Het downloaden lukte niet: Hugging Face was niet te bereiken, of de verbinding viel weg. Controleer je verbinding, en klik opnieuw.*",
        "not_pinned": "*Het downloaden lukte niet: het bestand dat binnenkwam is niet het vastgezette bestand van de course, dus heeft de course het weggegooid. Klik opnieuw; gebeurt het weer, meld het dan op GitHub.*",
        "no_room": "*Het downloaden lukte niet: er is geen ruimte op je schijf voor 1,5 GB. Maak ruimte, en klik opnieuw.*",
        "failed": "*Het downloaden lukte niet ({why}). Klik opnieuw.*",
    })
    mo.md("*Qwen3-0.6B is gedownload.*")
    return


@app.cell(hide_code=True)
def demo_controls():
    measure_button = mo.ui.run_button(label="Meet op mijn computer")
    measure_button
    return (measure_button,)


@app.cell(hide_code=True)
def demo_measure(measure_button):
    if not C.downloaded():
        _out = mo.md("*Download Qwen3-0.6B eerst, met de knop hierboven.*")
    elif not measure_button.value:
        _out = mo.md("*Druk op de knop om op jouw computer te meten.*")
    else:
        mo.output.replace(mo.md("*Qwen3-0.6B wordt geladen, en de demo meet …*"))
        _m = C.demo_or_problem()
        if _m == "memory":
            _out = mo.md(C.DEMO_TEXT[L.lang]["memory"])
        else:
            _out = mo.vstack([mo.Html(C.demo_picture(_m, L.lang)), mo.md(C.demo_say(_m, L.lang)),
                              mo.Html(C.demo_answer(_m, L.lang))])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Op de computer van de course las de prefill de 518 tokens van de prompt in 1,42 seconden (ongeveer 365 tokens per seconde), en schreef de decode-fase 50 tokens in 4,30 seconden (ongeveer 12 tokens per seconde): per token duurde schrijven 31 keer zo lang als lezen. De weights van Qwen3-0.6B nemen 2,38 GB in met 4 bytes per getal, en PyTorch leest het geheugen van deze computer met ongeveer 44 GB per seconde, met vier cores (een optelling over 1 GB). Het lezen van de weights alleen duurt dus minstens 54 ms, en een stap van de decode-fase duurde 86 ms. In de prefill duurde al het werk voor één token 2,7 ms, FLOPs inbegrepen: het grootste deel van een stap van de decode-fase is lezen. De getallen verschillen van run tot run: in vijf runs duurde lezen 1,40 tot 1,55 seconden en schrijven 4,21 tot 4,85.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_prices():
    mo.md(r"""
    ### Oefening 4. Waarom een geschreven token meer kost

    Anthropic vraagt voor een geschreven token 5 keer zoveel als voor een gelezen token, voor alle modellen van Anthropic; OpenAI vraagt 5 of 6 keer zoveel, afhankelijk van het model (volgens de prijspagina's van de twee, november 2026).
    """)
    return


@app.cell(hide_code=True)
def choice_prices_cell():
    choice_prices = L.choice(
        "prices",
        question="Waarom kost een geschreven token een aanbieder meer dan een gelezen token?",
        options={
            "longer": "Geschreven tokens zijn langer dan de tokens van een prompt",
            "right": "Elk geschreven token kost een eigen stap die alle weights leest, terwijl de tokens van een prompt één doorgang delen",
            "flops": "Een geschreven token vraagt veel meer FLOPs dan een gelezen token, omdat het model voor elk geschreven token extra layers doorrekent",
            "kept": "Het antwoord wordt bewaard op de schijven van de aanbieder, en de prompt niet",
        },
        correct="right",
        why={
            "right": "De prefill leest de weights één keer voor een hele prompt, en de decode-fase leest de weights opnieuw voor elk token dat de fase schrijft. Aanbieders bedienen veel gebruikers tegelijk, zoals in [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl): een stap leest de weights dan één keer voor een hele batch. Dat maakt het verschil kleiner dan de 31 keer van de demo; toch kost een geschreven token nog altijd meer GPU-tijd dan een gelezen token.",
            "longer": "Een token is een token, of het model het token nu leest of schrijft. Wat doet het model voor elk token dat het model schrijft?",
            "flops": "Een geschreven token gaat door dezelfde layers als een gelezen token, met ongeveer evenveel FLOPs. Wat leest elke stap van de decode-fase?",
            "kept": "Aanbieders prijzen tokens niet naar wat er bewaard wordt. Hoe vaak worden de weights gelezen voor een prompt, en hoe vaak voor een antwoord?",
        },
    )
    choice_prices
    return (choice_prices,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl) zei dat elke stap van een antwoord alle weights leest. Deze les splitste een antwoord in twee fasen: de prefill leest de weights één keer voor de hele prompt, en de decode-fase leest de weights voor elk token, zoals de bytes en de bandbreedte van [Dichtbij en snel, ver weg en traag: de geheugenhiërarchie](/course/open/sys-memory-hierarchy?lang=nl) voorspellen. De decode-fase is de loop van [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl), en de prefill leest een prompt zoals in [Goed vragen: rollen, voorbeelden en stappen](/course/open/start-prompt-basics?lang=nl). De volgende les is *TTFT, TPOT, throughput en goodput*: hoe lang een gebruiker wacht op het eerste token en tussen de tokens, en hoe een aanbieder de tokens en verzoeken van een drukke server telt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_prices, result_most, result_seconds, result_share):
    L.wrap_up(result_seconds, result_share, result_most, choice_prices)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
