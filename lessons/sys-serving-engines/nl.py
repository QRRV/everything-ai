# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-serving-engines. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-serving-engines", "nl")
    C = L.checks   # de verzonnen serving engine, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_queue():
    quick_queue = L.choice(
        "quick-queue",
        question="Een server beantwoordt één verzoek tegelijk en heeft voor elk verzoek 6 seconden nodig. Elke 5 seconden komt er een nieuw verzoek. Wat gebeurt er met de TTFT van de verzoeken, het ene na het andere?",
        options={
            "same": "Die blijft gelijk: elk verzoek heeft 6 seconden nodig",
            "right": "Elk verzoek wacht 1 seconde langer dan het vorige verzoek",
            "half": "Die halveert: de server wordt sneller na het opwarmen",
            "tpot": "Alleen de TPOT groeit, omdat de server voor meer verzoeken tegelijk schrijft",
        },
        correct="right",
        why={
            "right": "De server heeft 6 seconden nodig voor elk verzoek, en elke 5 seconden komt er een nieuw, dus vindt elk verzoek de server 1 seconde langer bezet dan het vorige verzoek. In deze les wachten verzoeken op dezelfde manier tot een batch klaar is.",
            "same": "6 seconden is het werk voor één verzoek. Hoe lang wacht een verzoek als het vorige verzoek nog niet klaar is? Zie [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl).",
            "half": "Niets in deze server wordt sneller. Wat gebeurt er als verzoeken sneller komen dan de server de verzoeken afmaakt? Zie [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl).",
            "tpot": "Deze server beantwoordt één verzoek tegelijk, dus blijft de TPOT gelijk. Wat gebeurt er met het wachten op het eerste token? Zie [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl).",
        },
    )
    quick_queue
    return (quick_queue,)


@app.cell(hide_code=True)
def quick_check_goodput():
    quick_goodput = L.choice(
        "quick-goodput",
        question="In één minuut schrijft een server meer tokens per seconde dan ooit, en zakt de goodput. Wat is er gebeurd?",
        options={
            "right": "Meer verzoeken wachtten te lang op het eerste token of tussen twee tokens",
            "faster": "Elk verzoek kreeg het eerste token sneller dan eerst",
            "units": "Er ging niets mis: goodput is de throughput, geteld in verzoeken in plaats van in tokens",
            "tokens": "De antwoorden werden langer, en goodput telt tokens per verzoek",
        },
        correct="right",
        why={
            "right": "De goodput telt alleen de verzoeken binnen de beloofde grenzen voor de TTFT en de TPOT. Een drukke server kan meer tokens schrijven dan ooit terwijl meer gebruikers te lang wachten. In deze les verhoogt continuous batching allebei de getallen.",
            "faster": "Eerdere eerste tokens zouden de goodput verhogen. Welke verzoeken telt de goodput? Zie [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl).",
            "units": "De throughput telt alle tokens, en de goodput alleen de verzoeken binnen de grenzen. Welke verzoeken laat de goodput weg? Zie [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl).",
            "tokens": "De goodput telt verzoeken, geen tokens. Welke verzoeken telt de goodput? Zie [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl).",
        },
    )
    quick_goodput
    return (quick_goodput,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een chatdienst heeft duizenden gebruikers tegelijk, en een GPU kost per uur evenveel of de GPU nu voor één gebruiker schrijft of voor vierenzestig. In *Snel of goedkoop: de latency en de kosten van een antwoord* liet batching één stap een token schrijven voor elk verzoek in de batch, voor weinig meer dan de kosten van één verzoek. Alleen verschillen antwoorden in lengte: de ene gebruiker vraagt om ja of nee, de andere om een heel opstel. Zet je beide in één batch, dan is het korte antwoord ruim eerder klaar dan het lange. Wat gebeurt er met de plek van het korte antwoord, en met de wachtende gebruikers? Deze les laat zien welke uitweg elke serving engine nu neemt, en welke engine waarvoor gemaakt is.

    **Een voorbeeld uit het dagelijks leven.** Een kapsalon heeft vier stoelen. Eén manier om de zaak te leiden: laat vier klanten binnen, en laat de volgende vier pas binnen als alle vier klaar zijn. Een snelle knipbeurt laat de stoel dan leeg terwijl een lange behandeling doorgaat, en de klanten buiten wachten. De andere manier: de volgende klant gaat zitten zodra er een stoel vrij is. Met dezelfde stoelen en dezelfde mensen worden meer klanten geholpen, en niemand wacht op de langzaamste behandeling.
    """)
    return


@app.cell(hide_code=True)
def predict_fifth():
    guess_fifth = L.guess(
        "fifth",
        question="Een server begint een batch van vier verzoeken, met antwoorden van 20, 30, 40 en 400 tokens. Elke stap geeft elk verzoek in de batch één token, en de batch blijft bij elkaar tot alle vier de antwoorden klaar zijn. Net na het begin van de batch komt er een vijfde verzoek binnen. Na hoeveel stappen krijgt dat verzoek het eerste token, denk je?",
        options={
            "one": "Na 20 stappen: zodra het kortste antwoord klaar is",
            "sum": "Na 490 stappen: als de batch alle 490 tokens geschreven heeft, één voor één",
            "right": "Na 400 stappen: als het langste antwoord klaar is",
            "mean": "Na ongeveer 123 stappen: de gemiddelde lengte van de vier antwoorden",
        },
        reveal="**Na 400 stappen**: blijft een batch bij elkaar, dan houdt de batch de plekken tot het langste antwoord klaar is. De antwoorden van 20, 30 en 40 tokens zijn vroeg klaar, en de plekken van deze antwoorden schrijven de rest van de 400 stappen niets, terwijl het vijfde verzoek buiten wacht. Met continuous batching, uit *Het idee*, kreeg het verzoek na 20 stappen de eerste vrije plek.",
    )
    guess_fifth
    return (guess_fifth,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Static batching.** Een server maakt een batch van de verzoeken die wachten, zoveel als er plek is: het aantal plekken. Elke stap geeft elk verzoek in de batch één token. Met **static batching** blijft de batch bij elkaar tot het langste antwoord klaar is, en pas daarna begint de volgende batch. Een kort antwoord is vroeg klaar, en de plek van dat antwoord schrijft de rest van de batch niets. Een batch duurt zoveel stappen als het langste antwoord, en zo groot is het deel van de plekken dat een token schrijft:
        """),
        L.formula(r"\text{bezet deel} = \frac{\text{tokens van alle antwoorden}}{\text{plekken} \times \text{stappen}}"),
        mo.md(r"""
        **Continuous batching.** Met **continuous batching** kijkt de server na elke stap naar de batch: een verzoek met een klaar antwoord gaat eruit, en een wachtend verzoek neemt in de volgende stap de vrije plek. Geen enkele plek wacht op het langste antwoord. Het plaatje toont acht verzoeken, A tot en met H, met 4 plekken: een rij per plek, en voor elk verzoek een balk van de stap waarin het erbij komt tot het laatste token. Met static batching wachten E tot en met H tot A na 7 stappen klaar is, en duren de acht antwoorden samen 13 stappen; met continuous batching komt E erbij in stap 2, zodra B klaar is, en zijn alle acht klaar na 10 stappen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Serving engines.** Een **serving engine** is het programma dat een language model voor veel gebruikers tegelijk draait: het neemt verzoeken aan, zet de verzoeken met continuous batching in batches, houdt bij hoeveel geheugen elk antwoord nodig heeft, en streamt de tokens terug. Vier worden in 2026 het meest gebruikt, en alle vier zijn gratis te gebruiken, met openbare code:

        | Engine | Gemaakt door | Gemaakt voor |
        |---|---|---|
        | vLLM | UC Berkeley, 2023 | veel gebruikers, op GPU's van verschillende makers; vLLM bewaart wat het model voor elk token opslaat in kleine blokken, zodat er geen geheugen vastligt voor tokens die nooit komen, en er meer verzoeken in een batch passen |
        | SGLang | LMSYS, 2024 | ook veel gebruikers; SGLang bewaart wat het model voor het begin van een prompt uitrekende, zodat een prompt met hetzelfde begin dat deel van de prefill overslaat |
        | TensorRT-LLM | NVIDIA, 2023 | de meeste snelheid uit GPU's van NVIDIA: het programma zet een model om in code voor één soort GPU van NVIDIA, en draait op niets anders |
        | llama.cpp | Georgi Gerganov, 2023 | één of een paar gebruikers op een gewone computer, een laptop of een telefoon, met of zonder GPU; de weights staan er in minder bytes, zodat een model minder geheugen nodig heeft |

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **static batching** | "STE-tik BET-sjing" | batching waarbij een batch de plekken houdt tot het langste antwoord klaar is, en de volgende batch wacht | `lengths[first:first + slots]` |
        | **continuous batching** | "kon-TIN-joe-us BET-sjing" | batching waarbij na elke stap de klare verzoeken uit de batch gaan en wachtende verzoeken de vrije plekken nemen | `left` zonder de klare verzoeken |
        | **serving engine** | "SUR-ving EN-dzjin" | een programma dat een language model voor veel gebruikers tegelijk draait, met continuous batching, zoals vLLM | — |
        """),
        L.watch_out("De oefeningen en de demo laten de prefill weg: een verzoek schrijft het eerste token in de stap waarin het erbij komt. In een echte engine neemt een nieuw verzoek de prefill mee in deze stap, en zo duurt de stap langer voor elk verzoek in de batch. Engines zoals vLLM verdelen een lange prompt over een paar stappen, zodat de andere verzoeken niet lang hoeven te wachten."),
        L.watch_out("De server van llama.cpp doet ook aan continuous batching, met een paar plekken. Deze server is gemaakt voor één computer en een paar gebruikers; vLLM, SGLang en TensorRT-LLM zijn gemaakt voor GPU-servers met veel gebruikers."),
        L.watch_out("Serving engines veranderen snel: de snelste van nu kan volgend jaar ingehaald zijn, en elke engine krijgt nieuwe trucs. Continuous batching zit in alle vier, en het idee blijft."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te vinden in welke stap elk verzoek het eerste token krijgt, en hoeveel tokens per seconde een server schrijft:

    1. Schrijf op hoeveel tokens elk antwoord krijgt, in de volgorde waarin de verzoeken kwamen, en hoeveel plekken een batch heeft.
    2. Static batching: neem de verzoeken per `slots` tegelijk. Een batch begint zodra de vorige batch klaar is, en duurt zoveel stappen als het langste antwoord.
    3. Continuous batching: geef aan het begin van elke stap elke vrije plek aan het volgende wachtende verzoek. In elke stap schrijft elk verzoek in de batch één token, en een verzoek met een klaar antwoord gaat eruit.
    4. Komt een verzoek in stap *s* erbij met een antwoord van *n* tokens, dan schrijft het verzoek in stap *s* tot en met *s* + *n* − 1: de stap na het laatste token is *s* + *n*.
    5. De tokens per seconde zijn de tokens van alle antwoorden, gedeeld door de seconden tot het laatste antwoord klaar is: de stap na het laatste token, keer de tijd van een stap.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Vier verzoeken die tegelijk wachten, met antwoorden van 4, 1, 1 en 2 tokens, en 2 plekken. Met static batching zijn de batches de eerste twee verzoeken en de laatste twee: `range(0, 4, 2)` telt 0 en 2, waar elke batch begint. Een list comprehension kan eindigen met `if`: `[n for n in lengths if n >= 2]` houdt alleen de antwoorden van 2 tokens of meer. Voer de cel uit.
    """)
    return


@app.cell
def example_batches():
    import numpy as np

    lengths = [4, 1, 1, 2]                      # de tokens van elk antwoord, op volgorde
    for first in range(0, len(lengths), 2):     # waar elke batch van 2 begint
        print("batch", lengths[first:first + 2], "duurt", max(lengths[first:first + 2]), "stappen")
    print("antwoorden van 2 tokens of meer:", [n for n in lengths if n >= 2])
    print("tokens van alle antwoorden:", np.sum(lengths))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste batch duurt 4 stappen, zo lang als het antwoord van 4 tokens; het antwoord van 1 token is na 1 stap klaar, en de plek van dat antwoord schrijft 3 stappen niets. De tweede batch begint bij stap 4 en duurt nog 2 stappen: 6 stappen voor 8 tokens, terwijl 2 plekken in 6 stappen 12 tokens konden schrijven. Met continuous batching komt het derde verzoek erbij in stap 1 en het vierde in stap 2, en zijn alle vier klaar na 4 stappen: 8 tokens in 8 plekstappen, geen enkele leeg.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_static():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Static batching

        `static_starts(lengths, slots)` krijgt `lengths`, de tokens van het antwoord op elk wachtend verzoek, en `slots`, het aantal plekken in een batch. De functie moet voor elk verzoek de stap teruggeven waarin het in de batch komt, met static batching. De loop `for first in range(0, len(lengths), slots)` gaat de batches langs: `batch` bevat de antwoorden van één batch, en de binnenste loop `for k in range(len(batch))` voert `starts.append(step)` één keer uit voor elk verzoek in de batch. Vervang de `...` zodat `step` de stap wordt waarop de volgende batch begint. De check roept `static_starts([6, 2, 8, 3, 1, 5, 2, 4, 3, 2], 4)` aan, tien verzoeken A tot en met J met 4 plekken, wat `[0, 0, 0, 0, 8, 8, 8, 8, 13, 13]` moet geven, en probeert andere verzoeken.
        """),
        L.task("Laat `step` de stap worden waarop de volgende batch begint."),
    ])
    return


@app.cell(hide_code=True)
def exercise_static():
    box_static = L.code_box("static", lines=10)
    box_static
    return (box_static,)


@app.cell(hide_code=True)
def check_static(box_static):
    result_static = L.check("static", box_static.value)
    result_static
    return (result_static,)


@app.cell(hide_code=True)
def hints_static():
    L.hints(
        "static",
        [
            "Stap 2 van het recept: de volgende batch begint zodra deze batch klaar is, en een batch duurt zoveel stappen als het langste antwoord. `step` is waar deze batch begon, en `max` geeft het grootste getal in een lijst.",
            "Begint een batch bij stap 10, met antwoorden van 3, 9 en 2 tokens, dan is de batch na 9 stappen klaar: de volgende batch begint bij stap 19.",
            "`        step = step + ___`",
        ],
        why="`step = step + max(batch)`. De eerste batch van A tot en met D duurt 8 stappen, zo lang als C; E tot en met H beginnen bij stap 8 en duren 5 stappen, zo lang als F; I en J beginnen bij stap 13 en zijn 3 stappen later klaar: 16 stappen in totaal.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_continuous():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Continuous batching

        `continuous_starts(lengths, slots)` moet dezelfde lijst teruggeven, met continuous batching. `left` bevat voor elk verzoek in de batch de tokens die het verzoek nog moet schrijven. Aan het begin van elke stap geeft de binnenste `while` vrije plekken aan wachtende verzoeken: `starts.append(step)` noteert de stap waarin het volgende verzoek erbij komt, en `left.append(lengths[len(starts) - 1])` zet het antwoord in de batch. Daarna schrijft de stap één token voor elk verzoek in `left`. Vervang de `...` door wat `left` na de stap bevat: één token minder voor elk verzoek, zonder de verzoeken die klaar zijn. De buitenste `while` stopt zodra elk verzoek erbij gekomen is. De check roept `continuous_starts([6, 2, 8, 3, 1, 5, 2, 4, 3, 2], 4)` aan, wat `[0, 0, 0, 0, 2, 3, 3, 5, 6, 8]` moet geven, en probeert andere verzoeken.
        """),
        L.task("Laat `left` na deze stap bevatten hoeveel tokens elk verzoek nog moet schrijven, zonder de verzoeken die klaar zijn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_continuous():
    box_continuous = L.code_box("continuous", lines=12)
    box_continuous
    return (box_continuous,)


@app.cell(hide_code=True)
def check_continuous(box_continuous):
    result_continuous = L.check("continuous", box_continuous.value)
    result_continuous
    return (result_continuous,)


@app.cell(hide_code=True)
def hints_continuous():
    L.hints(
        "continuous",
        [
            "Stap 3 van het recept: elk verzoek in `left` schrijft in deze stap één token, dus heeft een verzoek met nog `n` tokens er daarna `n - 1`. Welke verzoeken hebben na deze stap niets meer te schrijven? Deze verzoeken horen niet in de lijst te blijven.",
            "Een batch met nog 3, 1 en 5 tokens schrijft voor elk verzoek één token: dan zijn er nog 2, 0 en 4 over, en het verzoek met 0 gaat eruit. De lijst wordt `[2, 4]`.",
            "`        left = [n - 1 for n in left if ___]`",
        ],
        why="`left = [n - 1 for n in left if n > 1]`. B is na 2 stappen klaar, dus komt E erbij in stap 2; D en E zijn klaar na stap 2, dus komen F en G erbij in stap 3. Alle tien antwoorden zijn klaar na 10 stappen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_throughput():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Tokens per seconde

        `tokens_per_second(starts, lengths, step_ms)` krijgt de stappen waarin de verzoeken erbij komen, zoals je functies de stappen geven, de tokens van de antwoorden, en de ms van één stap. De functie moet teruggeven hoeveel tokens per seconde de server schrijft, van de eerste stap tot het laatste antwoord klaar is. `np.array(starts) + np.array(lengths)` telt de twee lijsten getal voor getal op, dus is `ends[k]` de stap na het laatste token van verzoek `k`. Vervang de `...` zodat `seconds` de tijd is tot het laatste antwoord klaar is, in seconden; de laatste regel deelt `np.sum(lengths)`, alle tokens, door `seconds`. De code begint met `import numpy as np`, net als het uitgewerkte voorbeeld. De check roept `tokens_per_second([0, 0, 0, 0, 8, 8, 8, 8, 13, 13], [6, 2, 8, 3, 1, 5, 2, 4, 3, 2], 20)` aan, static batching van de tien verzoeken met een stap van 20 ms, wat `112.5` moet geven, en probeert continuous batching en andere verzoeken.
        """),
        L.task("Laat `seconds` de tijd zijn tot het laatste antwoord klaar is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_throughput():
    box_throughput = L.code_box("throughput", lines=7)
    box_throughput
    return (box_throughput,)


@app.cell(hide_code=True)
def check_throughput(box_throughput):
    result_throughput = L.check("throughput", box_throughput.value)
    result_throughput
    return (result_throughput,)


@app.cell(hide_code=True)
def hints_throughput():
    L.hints(
        "throughput",
        [
            "Stap 5 van het recept: de server schrijft tot het antwoord dat het laatst eindigt klaar is, en dat hoeft niet het laatste verzoek in de lijst te zijn. De stap van dat antwoord keer `step_ms` geeft `seconds` in ms; gedeeld door 1000 in seconden.",
            "Eindigen de antwoorden na stap 6, 9 en 7, met stappen van 25 ms, dan schrijft de server 9 stappen lang: 225 ms, of 0,225 seconde.",
            "`    seconds = ___ * step_ms / 1000`",
        ],
        why="`seconds = max(ends) * step_ms / 1000`. Static batching: 16 stappen van 20 ms, 0,32 seconde, voor 36 tokens: 112,5 tokens per seconde. Continuous batching: 10 stappen, 0,2 seconde, 180 tokens per seconde.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Een drukke serving engine

    De demo draait een verzonnen serving engine op de verzonnen GPU van *Snel of goedkoop: de latency en de kosten van een antwoord*: een stap duurt 20 ms, plus 0,1 ms voor elk verzoek in de batch. 400 verzonnen verzoeken komen willekeurig binnen, in het tempo dat je kiest, met antwoorden van 6 tot 915 tokens, de meeste kort. De engine handelt de verzoeken één keer af met static batching en één keer met continuous batching, en tekent voor elk moment hoeveel plekken een token schrijven. Onder elke strook: hoe lang een verzoek gemiddeld op het eerste token wachtte, en hoeveel verzoeken het eerste token binnen 3 seconden kregen, de grens uit [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl). Net als in de oefeningen blijft de prefill weg.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    demo_rate = mo.ui.slider(start=1, stop=12, step=1, value=4, label="Verzoeken per seconde", show_value=True)
    demo_slots = mo.ui.slider(steps=[8, 16, 32, 64], value=32, label="Plekken in de batch", show_value=True)
    mo.vstack([
        demo_rate,
        demo_slots,
        L.task("Begin bij 4 verzoeken per seconde en 32 plekken, en vergelijk de twee manieren. Zet de verzoeken daarna op 1 per seconde: houdt static batching het nu bij? Zet de verzoeken op 12: vanaf hoeveel verzoeken per seconde raakt continuous batching met 32 plekken achter, en wat doen 64 plekken?"),
    ])
    return demo_rate, demo_slots


@app.cell(hide_code=True)
def demo_picture(demo_rate, demo_slots):
    mo.Html(C.demo_picture(demo_rate.value, demo_slots.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Bij 4 verzoeken per seconde met 32 plekken houdt continuous batching het bij: de engine schrijft 566 tokens per seconde, zo snel als de verzoeken erom vragen, en een verzoek wacht gemiddeld 0,03 seconden op het eerste token. Static batching raakt achter: 322 tokens per seconde, de verzoeken stapelen zich op, en een verzoek wacht gemiddeld 37,5 seconden op het eerste token; 6% krijgt het binnen 3 seconden. Zelfs bij 1 verzoek per seconde, waar static batching de tokens bijhoudt, wacht een verzoek gemiddeld 4,9 seconden, omdat een batch met één lang antwoord nieuwe verzoeken buiten houdt: 40% krijgt het eerste token binnen 3 seconden. Met 32 plekken raakt continuous batching achter tussen 8 en 10 verzoeken per seconde; 64 plekken houden 12 bij, met 1.242 tokens per seconde.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_engine():
    mo.md(r"""
    ### Oefening 4. Welke engine past

    Een klein kantoor wil een language model voor drie mensen, op één gewone computer zonder GPU, en er mag niets het gebouw uit.
    """)
    return


@app.cell(hide_code=True)
def choice_engine_cell():
    choice_engine = L.choice(
        "engine",
        question="Welke serving engine past het best?",
        options={
            "vllm": "Voor veel gebruikers op GPU-servers: vLLM",
            "sglang": "Voor veel gebruikers met prompts die met dezelfde lange tekst beginnen: SGLang",
            "tensorrt": "Voor de meeste snelheid uit GPU's van NVIDIA: TensorRT-LLM",
            "right": "Voor een gewone computer en een paar gebruikers: llama.cpp",
        },
        correct="right",
        why={
            "right": "De engine llama.cpp draait op een gewone computer, met of zonder GPU, en met de weights in minder bytes past een model in het geheugen. Drie mensen zijn weinig genoeg voor de plekken van deze engine. De andere drie engines zijn gemaakt voor GPU-servers met veel gebruikers.",
            "vllm": "vLLM is gemaakt voor veel gebruikers op GPU's. Heeft het kantoor een GPU, of veel gebruikers?",
            "sglang": "Ook SGLang is gemaakt voor veel gebruikers op GPU's. Wat heeft de computer van het kantoor, en wat mist de computer?",
            "tensorrt": "TensorRT-LLM draait alleen op GPU's van NVIDIA. Welke engine draait op een computer zonder GPU?",
        },
    )
    choice_engine
    return (choice_engine,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [TTFT, TPOT, throughput en goodput](/course/open/sys-ttft-tpot?lang=nl) mat het wachten dat een gebruiker voelt en telde wat een server gedaan krijgt; continuous batching verhoogt de throughput en houdt de TTFT laag, dus stijgt de goodput mee. De batching zelf komt uit *Snel of goedkoop: de latency en de kosten van een antwoord*: één stap leest de weights één keer en geeft elk verzoek in de batch een token. De volgende les is *Aan de edge: apparaten, sensoren en de cloud*: wanneer een model draait op een klein apparaat dicht bij de data, in plaats van op een server in de cloud.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_engine, result_continuous, result_static, result_throughput):
    L.wrap_up(result_static, result_continuous, result_throughput, choice_engine)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
