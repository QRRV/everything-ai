# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-ttft-tpot. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-ttft-tpot", "nl")
    C = L.checks   # de demo met het chat model, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl) en [Een draaiend model in de gaten houden: metrics, logs en alerts](/course/open/sys-monitoring?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_prefill():
    quick_prefill = L.choice(
        "quick-prefill",
        question="Op de computer van de course leest Qwen3-0.6B een prompt met ongeveer 360 tokens per seconde. Hoe lang duurt de prefill van een prompt van 1.800 tokens?",
        options={
            "tenth": "0,2 seconde",
            "right": "Ongeveer 5 seconden",
            "write": "150 seconden, met de 12 tokens per seconde van het schrijven",
            "fifty": "Ongeveer 50 seconden",
        },
        correct="right",
        why={
            "right": "1.800 / 360 = 5 seconden. Zo lang wacht een gebruiker voordat het eerste token kan komen; deze les geeft dat wachten een naam.",
            "tenth": "0,2 is 360 gedeeld door 1.800, andersom. Wat komt boven de deelstreep: de tokens, of de tokens per seconde? Zie [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl).",
            "write": "12 tokens per seconde is de snelheid van het schrijven van het antwoord. Met welke snelheid leest de prefill de prompt? Zie [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl).",
            "fifty": "50 seconden is tien keer te lang. Hoe vaak past 360 in 1.800? Zie [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl).",
        },
    )
    quick_prefill
    return (quick_prefill,)


@app.cell(hide_code=True)
def quick_check_p99():
    quick_p99 = L.choice(
        "quick-p99",
        question="In één minuut beantwoordde een service 1.000 verzoeken. De 995 snelste duurden elk hoogstens 200 ms, en de 5 traagste 2 tot 9 seconden. Wat weet je over de p99 van deze minuut?",
        options={
            "slowest": "9 seconden: de tijd van het traagste verzoek",
            "right": "Hoogstens 200 ms, want 99 van de 100 verzoeken duurden zo lang of korter",
            "count": "990: zoveel verzoeken waren snel genoeg",
            "tail": "De 5 trage verzoeken samen, van 2 tot 9 seconden: de tail latency van de minuut",
        },
        correct="right",
        why={
            "right": "Van snel naar traag gesorteerd zijn de eerste 990 verzoeken allemaal snelle verzoeken: 99 van de 100 verzoeken duurden 200 ms of korter, dus is de p99 hoogstens 200 ms. Deze les zet grenzen op de tijd tot het eerste token en tussen de tokens, en houdt deze tijden net zo in de gaten.",
            "slowest": "Het traagste verzoek is het maximum. Onder welke tijd liggen 99 van de 100 verzoeken? Zie [Een draaiend model in de gaten houden: metrics, logs en alerts](/course/open/sys-monitoring?lang=nl).",
            "count": "De p99 is een tijd, geen aantal verzoeken. Onder welke tijd liggen 99 van de 100 verzoeken? Zie [Een draaiend model in de gaten houden: metrics, logs en alerts](/course/open/sys-monitoring?lang=nl).",
            "tail": "De tail latency is de latency van de verzoeken boven de p99, en de p99 zelf is één tijd. Onder welke tijd liggen 99 van de 100 verzoeken? Zie [Een draaiend model in de gaten houden: metrics, logs en alerts](/course/open/sys-monitoring?lang=nl).",
        },
    )
    quick_p99
    return (quick_p99,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Stel een chat model een vraag, en twee tijden bepalen hoe snel het antwoord voelt: hoe lang het duurt tot de eerste woorden verschijnen, en in welk tempo de rest volgt. Een aanbieder kijkt er van de andere kant naar. Eén server beantwoordt veel gebruikers, en hoe meer tokens de server per seconde schrijft voor alle gebruikers samen, hoe minder elk antwoord kost. De twee kanten trekken aan elkaar. Neemt een server meer gebruikers tegelijk aan, dan schrijft de server meer tokens per seconde, maar elke gebruiker wacht misschien langer. Deze les geeft beide kanten getallen: je meet wat een gebruiker voelt, en je telt wat een aanbieder uit een server haalt.

    **Een voorbeeld uit het dagelijks leven.** Een gast in een restaurant voelt twee tijden: hoe lang het duurt tot het eerste gerecht komt, en hoe lang er tussen de gerechten zit. De keuken telt hoeveel gerechten er op een avond uitgaan. Op een drukke avond kan de keuken meer gerechten uitsturen dan ooit, terwijl elke gast te lang wacht. Een goed restaurant telt dus nog iets anders: hoeveel gasten de gerechten kregen binnen de beloofde tijd.
    """)
    return


@app.cell(hide_code=True)
def predict_tenth():
    guess_tenth = L.guess(
        "tenth",
        question="De computer van de course laat gebruikers Qwen3-0.6B gebruiken, één verzoek tegelijk. Een verzoek alleen krijgt het eerste token na 1 seconde, en is klaar na 6 seconden. Elke 5 seconden komt er een nieuw verzoek binnen. Hoe lang wacht het tiende verzoek op het eerste token, denk je?",
        options={
            "one": "Ongeveer 1 seconde: even lang als wanneer het verzoek alleen is",
            "six": "Ongeveer 6 seconden: het wacht op het vorige verzoek",
            "right": "Ongeveer 10 seconden: elk verzoek wacht 1 seconde langer dan het vorige",
            "fifty": "Ongeveer 55 seconden: het wacht tot alle negen eerdere verzoeken klaar zijn, het een na het ander",
        },
        reveal="**Ongeveer 10 seconden**: de server heeft voor elk verzoek 6 seconden nodig, en elke 5 seconden komt er een nieuw verzoek, dus vindt elk verzoek de server 1 seconde langer bezig dan het vorige. Het tiende verzoek wacht 9 seconden tot de server eraan begint, en dan nog 1 seconde op het eerste token. Dit reken je uit in oefening 2.",
    )
    guess_tenth
    return (guess_tenth,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat een gebruiker voelt.** Een chatservice laat het antwoord zien terwijl het model het schrijft, token voor token: de service streamt het antwoord. Twee tijden bepalen hoe snel dat voelt. De **time to first token** (**TTFT**) is de tijd vanaf het versturen van de prompt tot het eerste token binnenkomt. Het grootste deel is de prefill van [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl), plus de tijd dat het verzoek wacht voordat de server eraan begint. De **time per output token** (**TPOT**) is de tijd tussen twee tokens na het eerste: ongeveer één stap van de decode-fase. De tussenpozen tussen de tokens zijn nooit allemaal gelijk, dus is de TPOT het gemiddelde: de tijd van het eerste token tot het laatste, gedeeld door het aantal tussenpozen. *n* tokens hebben *n* − 1 tussenpozen:
        """),
        L.formula(r"\text{TPOT} = \frac{\text{tijd van het laatste token} - \text{tijd van het eerste token}}{n - 1}"),
        mo.md(r"""
        Een heel antwoord van *n* tokens duurt dan TTFT + (*n* − 1) × TPOT. Het plaatje laat twee antwoorden van 40 tokens zien, gestreamd op de computer van de course: één na een korte prompt, en één na de lange prompt van [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat een aanbieder telt.** Een server beantwoordt veel gebruikers. De throughput, zoals in *Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde*, is het aantal tokens dat de server per seconde schrijft, over alle verzoeken samen. Toch heeft een token weinig zin voor een wachtende gebruiker als het token te laat komt. Een aanbieder belooft dus grenzen, zoals een eerste token binnen 3 seconden en hoogstens 0,1 seconde tussen twee tokens. De **goodput** telt alleen de verzoeken binnen allebei de grenzen:
        """),
        L.formula(r"\text{goodput} = \frac{\text{verzoeken binnen allebei de grenzen}}{\text{seconden}}"),
        mo.md(r"""
        **Een wachtrij.** Beantwoordt een server één verzoek tegelijk, dan begint de server aan een verzoek als het binnenkomt, of als de server weer vrij is, wat het laatst komt. Komt er sneller een nieuw verzoek dan de server een verzoek afmaakt, dan wacht elk verzoek langer dan het vorige, en telt dat wachten mee in de TTFT, zoals bij de gok hierboven. De throughput blijft dan zo hoog als het kan, en de goodput zakt: de server schrijft evenveel tokens als eerst, en de gebruikers wachten te lang.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **time to first token**, **TTFT** | "tie-tie-ef-tie" | de tijd vanaf het versturen van de prompt tot het eerste token van het antwoord binnenkomt | `times[0]` |
        | **time per output token**, **TPOT** | "tie-pot" | de gemiddelde tijd tussen twee tokens van het antwoord, na het eerste | het gemiddelde van `times[k] - times[k - 1]` |
        | **goodput** | "goed-poet" | de verzoeken per seconde binnen de beloofde tijden van een server, zoals een TTFT en een TPOT | `good / seconds` |
        """),
        L.watch_out("TTFT en TPOT meet je waar de gebruiker is. Bij een echte service telt de tijd over het netwerk mee, en ook het wachten in een wachtrij. De demo hieronder meet op je eigen computer, zonder netwerk en zonder wachtrij."),
        L.watch_out("Streamen maakt een antwoord niet sneller. Laat een service het antwoord pas zien als het af is, dan wacht de gebruiker TTFT + (*n* − 1) × TPOT voordat er één woord verschijnt; met streamen begint de gebruiker na de TTFT al te lezen."),
        L.watch_out("Schrijft een server voor veel verzoeken tegelijk, zoals in *Snel of goedkoop: de latency en de kosten van een antwoord*, dan schrijft de server meer tokens per seconde, maar duurt elke stap langer met meer verzoeken in de batch: dan groeit ook de TPOT met de drukte, niet alleen de TTFT."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo meet je wat een gebruiker voelt, en tel je wat een server klaarspeelt:

    1. Noteer het moment waarop je de prompt verstuurt, en hoeveel seconden later elk token binnenkomt.
    2. De TTFT is de tijd van het eerste token.
    3. De TPOT is de tijd van het eerste token tot het laatste, gedeeld door de tussenpozen tussen de tokens: één minder dan het aantal tokens.
    4. Voor een server met één verzoek tegelijk: een verzoek begint als het binnenkomt of als de server vrij is, wat het laatst komt; de TTFT is dat wachten plus de TTFT van het verzoek alleen.
    5. De throughput is het aantal geschreven tokens, gedeeld door de seconden. De goodput is het aantal verzoeken binnen allebei de grenzen, gedeeld door de seconden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De eerste zes tokens van de korte prompt op de computer van de course, en de tussenpozen ertussen; daarna de throughput van de server uit de gok: 10 antwoorden van 61 tokens, klaar in 96, 69 of 60 seconden, met elke 10, 7 of 5 seconden een verzoek. `round(x * 1000)` geeft `x` seconden in hele milliseconden. Voer de cel uit.
    """)
    return


@app.cell
def example_stream():
    times = [0.226, 0.305, 0.386, 0.465, 0.553, 0.708]   # seconden na het versturen van de prompt
    print("TTFT:", times[0], "s")
    for k in range(1, len(times)):
        gap = times[k] - times[k - 1]
        print("token", k, "kwam", round(gap * 1000), "ms na token", k - 1)

    tokens = [61, 61, 61, 61, 61, 61, 61, 61, 61, 61]   # de tokens van elk antwoord
    for seconds in [96, 69, 60]:
        print("10 antwoorden in", seconds, "s:", round(sum(tokens) / seconds, 1), "tokens per seconde")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De tussenpozen zijn 79, 81, 79, 88 en 155 ms: de laatste is een hapering, want af en toe duurt een stap langer. Eén tussenpoos zegt weinig, dus is de TPOT het gemiddelde over alle tussenpozen. De throughput groeit als de verzoeken sneller komen: dezelfde 610 tokens in minder tijd. Met elke 5 seconden een verzoek staat de server nooit stil, en 10,2 tokens per seconde is het meeste dat de server kan schrijven. De gok liet zien wat dat de gebruikers kost.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_tpot():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De time per output token

        `tpot(times)` krijgt `times`, een lijst met de seconden vanaf het versturen van de prompt tot elk token van een gestreamd antwoord binnenkwam: `times[0]` is het eerste token, en `times[-1]` het laatste. De functie moet de TPOT teruggeven: de gemiddelde tijd tussen twee tokens na het eerste. Vervang de `...`. De check roept `tpot([1.47, 1.56, 1.64, 1.72, 1.8])` aan, de eerste vijf tokens van de lange prompt op de computer van de course, en dat moet ongeveer `0.0825` geven; daarna probeert de check andere streams.
        """),
        L.task("Laat `tpot` de gemiddelde tijd tussen twee tokens na het eerste teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tpot():
    box_tpot = L.code_box("tpot", lines=4)
    box_tpot
    return (box_tpot,)


@app.cell(hide_code=True)
def check_tpot(box_tpot):
    result_tpot = L.check("tpot", box_tpot.value)
    result_tpot
    return (result_tpot,)


@app.cell(hide_code=True)
def hints_tpot():
    L.hints(
        "tpot",
        [
            "Stap 3 van het recept: de tokens na het eerste komen in de tijd van `times[0]` tot `times[-1]`. Hoeveel tussenpozen liggen er tussen de tokens van `times`?",
            "Tokens na 2, na 2,5, na 3 en na 3,5 seconden: van het eerste tot het laatste is 1,5 seconde, verdeeld over 3 tussenpozen: een TPOT van 0,5 seconde.",
            "`    return (times[-1] - times[0]) / (___)`",
        ],
        why="`return (times[-1] - times[0]) / (len(times) - 1)`. Voor de vijf tokens: 1,8 − 1,47 = 0,33 seconde over 4 tussenpozen, 82,5 ms. Over alle 40 tokens van dat antwoord was de TPOT 93 ms.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_queue():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wachten in een wachtrij

        `first_token_seconds(arrivals, ttft_alone, request_seconds)` moet de TTFT teruggeven van elk verzoek aan een server met één verzoek tegelijk. `arrivals[i]` is het moment waarop verzoek `i` binnenkomt, in seconden; een verzoek alleen krijgt het eerste token na `ttft_alone` seconden en is klaar na `request_seconds`. `free` is het moment waarop de server weer vrij is, eerst `0`. De loop `for i in range(len(arrivals))` gaat langs de verzoeken: `start` moet het moment worden waarop de server aan verzoek `i` begint; daarna voegt `ttfts.append(start - arrivals[i] + ttft_alone)` de TTFT toe aan de lijst `ttfts`, en noteert `free = start + request_seconds` wanneer de server klaar is met het verzoek. Vervang de `...`. De check roept `first_token_seconds([0, 5, 10, 15, 20, 25, 30, 35, 40, 45], 1, 6)` aan, de server van de gok, en dat moet `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` geven; daarna probeert de check andere verzoeken.
        """),
        L.task("Laat `start` het moment zijn waarop de server aan verzoek `i` begint."),
    ])
    return


@app.cell(hide_code=True)
def exercise_queue():
    box_queue = L.code_box("queue", lines=9)
    box_queue
    return (box_queue,)


@app.cell(hide_code=True)
def check_queue(box_queue):
    result_queue = L.check("queue", box_queue.value)
    result_queue
    return (result_queue,)


@app.cell(hide_code=True)
def hints_queue():
    L.hints(
        "queue",
        [
            "Stap 4 van het recept: `start` is het moment waarop verzoek `i` binnenkomt, of het moment waarop de server `free` is, wat het laatst komt. `max` geeft het grootste van de meegegeven getallen.",
            "Komt een verzoek binnen na 12 seconden terwijl de server bezig is tot 14, dan begint het verzoek op 14. Komt een verzoek binnen na 20 en is de server al sinds 14 vrij, dan begint het verzoek op 20.",
            "`        start = max(___)`",
        ],
        why="`start = max(arrivals[i], free)`. Met elke 5 seconden een verzoek en 6 seconden werk per verzoek begint verzoek `i` op 6 × `i` seconden en komt het binnen op 5 × `i`: het verzoek wacht `i` seconden, en krijgt het eerste token 1 seconde na de start.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_goodput():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Goodput

        `goodput(ttfts, tpots, ttft_limit, tpot_limit, seconds)` krijgt het log van een server: `ttfts[i]` en `tpots[i]` zijn de TTFT en de TPOT van verzoek `i`, in seconden. De functie moet de goodput teruggeven: het aantal verzoeken met een TTFT van hoogstens `ttft_limit` en een TPOT van hoogstens `tpot_limit`, gedeeld door `seconds`, de lengte van het log. De loop `for i in range(len(ttfts))` gaat langs de verzoeken, en `good = good + 1` telt een goed verzoek. Vervang de `...` in de `if` door de voorwaarde voor een goed verzoek. De check roept `goodput([0.8, 3.0, 1.2, 4.5, 0.9, 2.4, 6.2, 1.9], [0.06, 0.07, 0.1, 0.05, 0.14, 0.09, 0.13, 0.12], 3, 0.1, 20)` aan: acht verzoeken in 20 seconden aan een server met veel verzoeken tegelijk, met de grenzen van *Het idee*. Dat moet `0.2` geven, en daarna probeert de check andere logs.
        """),
        L.task("Laat de `if` alleen de verzoeken binnen allebei de grenzen doorlaten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_goodput():
    box_goodput = L.code_box("goodput", lines=7)
    box_goodput
    return (box_goodput,)


@app.cell(hide_code=True)
def check_goodput(box_goodput):
    result_goodput = L.check("goodput", box_goodput.value)
    result_goodput
    return (result_goodput,)


@app.cell(hide_code=True)
def hints_goodput():
    L.hints(
        "goodput",
        [
            "Stap 5 van het recept: verzoek `i` is goed als `ttfts[i]` hoogstens `ttft_limit` is, en de TPOT hoogstens de grens voor de TPOT. Python verbindt twee voorwaarden met `and`, en `<=` betekent hoogstens.",
            "Met een grens van 2 seconden voor de TTFT en 0,1 voor de TPOT is een verzoek met een TTFT van 1,5 seconde en een TPOT van 0,12 niet goed: het eerste token kwam op tijd, en de rest kwam te traag.",
            "`        if ttfts[i] <= ttft_limit and ___:`",
        ],
        why="`if ttfts[i] <= ttft_limit and tpots[i] <= tpot_limit:`. Van de acht verzoeken blijven er 4 binnen allebei de grenzen: het tweede precies op 3 seconden, het derde precies op 0,1 seconde. 4 / 20 = 0,2 verzoeken per seconde; alleen de TTFT tellen zou 0,3 geven.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Eerste tokens op jouw computer

    De demo streamt twee antwoorden van 40 tokens van het chat model Qwen3-0.6B op jouw computer: één op een korte vraag van 25 tokens, en één op de lange prompt van [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl), de openingsscène van een toneelstuk van Shakespeare in 518 tokens. De demo noteert wanneer elk token binnenkomt, tekent elk token zodra het binnen is, en laat zien wat het model schrijft. Het model heeft ongeveer 2,4 GB geheugen nodig. Druk op de knop; laden en meten duren ongeveer vijftien seconden.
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
        mo.output.replace(mo.md("*Qwen3-0.6B wordt geladen …*"))
        _m = C.demo_or_problem(lambda _html: mo.output.replace(mo.Html(_html)), L.lang)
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
    Op de computer van de course kwam het eerste token 0,23 seconden na de korte prompt, en 1,47 seconden na de lange: 6,5 keer zo lang, voor de prefill van 518 tokens in plaats van 25. De TPOT veranderde veel minder: 79 ms na de korte prompt, 93 ms na de lange. Elke stap leest alle weights, wat de prompt ook is; de stap leest ook wat het model bewaarde van de eerdere tokens, en na een lange prompt is dat meer. Een lange prompt laat de gebruiker dus vooral langer wachten op het eerste token. De getallen verschillen van run tot run: over vijf runs ging de TTFT van de lange prompt van 1,41 tot 1,52 seconden.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_matters():
    mo.md(r"""
    ### Oefening 4. Welk getal telt

    Een webwinkel stuurt op een nacht de beschrijvingen van de 10.000 producten naar een language model, voor een korte samenvatting van elk product. Niemand leest de samenvattingen voordat het ochtend is.
    """)
    return


@app.cell(hide_code=True)
def choice_matters_cell():
    choice_matters = L.choice(
        "matters",
        question="Welk getal telt het meest voor deze klus?",
        options={
            "ttft": "De TTFT: hoe snel het eerste token van elke samenvatting komt",
            "tpot": "De TPOT: hoe snel elke samenvatting na het eerste token geschreven wordt",
            "right": "De throughput: het aantal tokens per seconde over alle verzoeken samen",
            "goodput": "De goodput: de verzoeken per seconde binnen de grenzen beloofd aan een wachtende gebruiker",
        },
        correct="right",
        why={
            "right": "Hier telt alleen het totaal: alle 10.000 samenvattingen geschreven voordat het ochtend is. Een server kan dan veel verzoeken in elke batch stoppen en elk verzoek laten wachten, als de server maar veel tokens per seconde schrijft over alle verzoeken samen. In een chat tellen juist de TTFT, de TPOT en de goodput.",
            "ttft": "Niemand wacht 's nachts op het eerste token van een samenvatting. Wat bepaalt of alle 10.000 samenvattingen af zijn als het ochtend is?",
            "tpot": "Het tempo van één antwoord telt als iemand meeleest, en hier leest niemand mee. Wat bepaalt hoeveel samenvattingen er in één nacht af zijn?",
            "goodput": "Goodput telt de verzoeken binnen grenzen beloofd aan een wachtende gebruiker. Wie wacht er op deze samenvattingen?",
        },
    )
    choice_matters
    return (choice_matters,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Lezen en schrijven: prefill en decode](/course/open/sys-prefill-decode?lang=nl) splitste een antwoord in de prefill en de decode-fase: de TTFT is vooral de eerste, en de TPOT één stap van de tweede. [Een draaiend model in de gaten houden: metrics, logs en alerts](/course/open/sys-monitoring?lang=nl) hield de latency van een service in de gaten met de p99 en een alertregel; een aanbieder houdt de TTFT en de TPOT net zo in de gaten, met de beloofde grenzen. De throughput is dezelfde als in *Hoe snel is je model? FLOPs, FLOP/s en tokens per seconde*, en de goodput telt alleen de verzoeken binnen de grenzen. De volgende les is *Serving engines: vLLM, SGLang, TensorRT-LLM en llama.cpp*: hoe een server een nieuw verzoek toelaat zodra een ander verzoek klaar is, en wat dat doet met de throughput en het wachten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_matters, result_goodput, result_queue, result_tpot):
    L.wrap_up(result_tpot, result_queue, result_goodput, choice_matters)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
