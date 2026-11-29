# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-energy-per-answer. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-energy-per-answer", "nl")
    C = L.checks   # de GPU's, de gepubliceerde getallen, de gewone apparaten, de demo, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_kwh():
    quick_kwh = L.choice(
        "quick-kwh",
        question="Tien H100-GPU's van elk 700 W draaien 3 uur. Hoeveel kilowattuur gebruiken de GPU's?",
        options={
            "one": "2,1 kWh: 3 uur keer 0,7 kW van één GPU",
            "right": "21 kWh: 30 GPU-uren keer 0,7 kW",
            "hours": "7 kWh: 10 GPU's keer 0,7 kW",
            "thousand": "21.000 kWh: 30 GPU-uren keer 700 watt, voor alle tien GPU's",
        },
        correct="right",
        why={
            "right": "10 × 3 = 30 GPU-uren, en 30 × 0,7 kW = 21 kWh. Deze les gaat van de energie van veel GPU-uren naar de energie van één antwoord.",
            "one": "2,1 kWh gebruikt één GPU in 3 uur. Hoeveel GPU's draaien er? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
            "hours": "7 kWh gebruiken tien GPU's in één uur. Hoeveel uur draaien de GPU's? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
            "thousand": "30 GPU-uren keer 700 watt geeft 21.000 wattuur. Hoeveel wattuur is één kWh? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
        },
    )
    quick_kwh
    return (quick_kwh,)


@app.cell(hide_code=True)
def quick_check_pue():
    quick_pue = L.choice(
        "quick-pue",
        question="De computers van een datacenter gebruiken 1.000 kWh op een dag, en de PUE is 1,2. Hoeveel energie haalt het datacenter op deze dag uit het net?",
        options={
            "less": "833 kWh: 1.000 gedeeld door 1,2",
            "extra": "200 kWh: alleen de koeling en de omzetting",
            "right": "1.200 kWh: 1.000 keer 1,2, met koeling en omzetting",
            "same": "1.000 kWh: de PUE zegt hoe goed het gebouw is, niet hoeveel meer energie het gebouw haalt",
        },
        correct="right",
        why={
            "right": "De PUE deelt de energie uit het net door de energie van de computers: 1.000 × 1,2 = 1.200 kWh. Deze les zet de PUE bovenop de energie van één antwoord.",
            "less": "Het net levert de energie van de computers en daarbovenop de koeling. Is de energie uit het net meer of minder dan 1.000 kWh? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
            "extra": "200 kWh is het deel bovenop de computers. Hoeveel haalt het datacenter in totaal? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
            "same": "De PUE is de energie uit het net gedeeld door de energie van de computers. Wat maakt een PUE van 1,2 van 1.000 kWh? Zie [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl).",
        },
    )
    quick_pue
    return (quick_pue,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Op elke vraag aan een chat model rekenen GPU's in een datacenter een antwoord uit, en dat kost energie. Hoeveel? De getallen in omloop lopen van ongeveer 3 wattuur (een schatting uit 2023) tot 0,24 wattuur (gemeten door Google in 2025): meer dan tien keer verschil. Deze les laat zien waar zulke getallen vandaan komen. Je schat de energie van een antwoord zelf, uit de FLOPs, en je leert zien wat elk gepubliceerd getal meetelt en weglaat.

    **Een voorbeeld uit het dagelijks leven.** Hoeveel brandstof kost een rit? Dat hangt af van de auto, van de afstand, en van de vraag of je de rit naar het tankstation meetelt. Twee mensen met verschillende getallen voor dezelfde rit kunnen allebei gelijk hebben, want de twee telden verschillende dingen. Getallen voor de energie van een antwoord verschillen om dezelfde redenen.
    """)
    return


@app.cell(hide_code=True)
def predict_lamp():
    guess_lamp = L.guess(
        "lamp",
        question="Google mat in mei 2025 de energie van het mediane tekstantwoord van de Gemini-app, voor het hele datacenter. Hoe lang kan een ledlamp van 10 W daarop branden, denk je?",
        options={
            "second": "Ongeveer een seconde",
            "right": "Ongeveer anderhalve minuut",
            "hour": "Ongeveer een uur",
            "day": "Ongeveer een dag, want één antwoord houdt duizenden GPU's een tijd bezig",
        },
        reveal="**Ongeveer anderhalve minuut**: de 0,24 Wh is 864 joule, en een lamp van 10 W gebruikt 10 joule per seconde: genoeg voor 86 seconden (Cooper Elsworth en anderen, Google, augustus 2025). Google schreef het als minder energie dan negen seconden tv kijken. Eén antwoord kost weinig; miljarden antwoorden per dag tellen op.",
    )
    guess_lamp
    return (guess_lamp,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wattuur en joule.** Een **wattuur** (Wh) is de energie van 1 watt gedurende één uur; een kilowattuur is 1.000 wattuur. Kleine hoeveelheden energie staan vaak in **joule** (J): één joule is de energie van 1 watt gedurende één seconde, dus is 1 Wh gelijk aan 3.600 J. Een ledlamp van 10 W gebruikt elke seconde 10 joule.

        **Energie per antwoord.** De **energie per antwoord** is hoeveel energie een chat model gebruikt om één vraag te beantwoorden, meestal in Wh. In 2023 schatte Alex de Vries ongeveer 3 Wh voor ChatGPT. In 2025 schatte Epoch AI ongeveer 0,3 Wh voor GPT-4o. OpenAI gaf 0,34 Wh als gemiddelde van ChatGPT, en Google mat 0,24 Wh voor het mediane tekstantwoord van de Gemini-app. In 2026 gaf Microsoft 0,16 tot 0,60 Wh voor een gewone vraag aan enkele van de grootste modellen. De getallen verschillen met het model, de lengte van vraag en antwoord, de hardware, en wat er meetelt.

        **Van tokens naar FLOPs.** Een model doet voor elk geschreven token ongeveer 2 FLOPs per gebruikte parameter: één vermenigvuldiging en één optelling, zoals in een forward pass. Een antwoord van 500 tokens van een model met 100 miljard gebruikte parameters per token kost 2 × 100 miljard × 500 = 100 biljoen FLOPs. Grote modellen gebruiken voor elk token vaak slechts een deel van de parameters; Epoch AI gokte 100 miljard voor GPT-4o, want OpenAI publiceert het getal niet. Ook de tokens van de vraag kosten FLOPs, maar bij een korte vraag is dat weinig.

        **Energie per FLOP.** De **energie per FLOP** is de energie van een chip voor één FLOP: het aantal watt gedeeld door de gehaalde FLOP/s. Een H100 doet tot ongeveer 989 biljoen 16-bit FLOP/s bij 700 W, dus gebruikt de chip op volle snelheid 700 / 989 biljoen = 0,71 picojoule per FLOP. Een **picojoule** (pJ) is een biljoenste joule. Bij het beantwoorden van vragen haalt een GPU veel minder FLOP/s dan het maximum, want de GPU wacht op het geheugen en op nieuwe vragen; Epoch AI nam een tiende aan. Dan gebruikt de H100 ongeveer 7,1 pJ per FLOP.

        **Het gebouw erbovenop.** De rest van elke server, de koeling en de omzetting van stroom komen bovenop de GPU's. De PUE uit [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl) telt dat deel mee: de datacenters van Google hadden in 2025 een PUE van 1,09.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **wattuur** (Wh) | "wat-uur" | de energie van 1 watt gedurende één uur: 3.600 joule | `wh` |
        | **joule** (J) | "zjoel" | de energie van 1 watt gedurende één seconde | `joules` |
        | **energie per antwoord** | "ee-ner-zjie per ant-woort" | hoeveel energie een chat model gebruikt om één vraag te beantwoorden, meestal in Wh | `answer_wh` |
        | **energie per FLOP** | "ee-ner-zjie per flop" | de energie van een chip voor één FLOP: het aantal watt gedeeld door de gehaalde FLOP/s | `per_flop` |
        | **picojoule** (pJ) | "pie-koo-zjoel" | een biljoenste joule | |
        """),
        L.watch_out("Vraag wat een getal meetelt. De 0,24 Wh van Google telt de bezige chips, de CPU's en het geheugen van de servers, de machines in reserve voor drukke momenten, en het gebouw; de bezige chips alleen gebruikten 0,10 Wh, 2,4 keer minder. Beide getallen kloppen."),
        L.watch_out("Een lange vraag kost energie, ook bij een kort antwoord: elk token van de invoer kost FLOPs. Epoch AI schatte ongeveer 2,5 Wh voor een vraag met 10.000 tokens invoer, en bijna 40 Wh met 100.000."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo schat je de energie van één antwoord:

    1. Tel de FLOPs: 2 × de gebruikte parameters per token × de geschreven tokens.
    2. Zoek de energie per FLOP: het aantal watt van de GPU gedeeld door de gehaalde FLOP/s, bij het antwoorden ongeveer een tiende van het maximum.
    3. Vermenigvuldig de FLOPs met de energie per FLOP en met de PUE voor het aantal joule uit het net, en deel door 3.600 voor wattuur.
    4. Vergelijk met gepubliceerde getallen en met bekende dingen, en zeg wat je meetelde.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Epoch AI schatte in februari 2025 de energie van een gewoon antwoord van GPT-4o op een iets andere manier. Epoch AI telde de seconden van één H100 voor de FLOPs, bij een tiende van de 989 biljoen FLOP/s, en gaf elke GPU 1.500 W voor de GPU zelf, de rest van de server en het datacenter, met gemiddeld 70% daarvan in gebruik. Voer de cel uit.
    """)
    return


@app.cell
def example_epoch():
    active = 100e9                        # gebruikte parameters per token
    tokens = 500                          # tokens van het antwoord
    flops = 2 * active * tokens
    seconds = flops / (989e12 * 0.10)     # één H100 bij een tiende van de FLOP/s
    joules = seconds * 1500 * 0.70        # 1.500 W met server en datacenter, 70% in gebruik
    print("biljoen FLOPs:", flops / 1e12)
    print("seconden van één H100:", round(seconds, 2))
    print("joule:", round(joules), "  wattuur:", round(joules / 3600, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Eén antwoord houdt een H100 ongeveer een seconde bezig en kost ongeveer 1.062 joule: 0,29 Wh, dicht bij de 0,34 van OpenAI en de 0,24 van Google. In de oefeningen zet je dezelfde stappen één voor één, met de energie per FLOP en de PUE als aparte getallen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flop():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De energie per FLOP

        `joules_per_flop(watts, flop_s, used)` moet het aantal joule per FLOP teruggeven van een GPU met een vermogen van `watts` watt en maximaal `flop_s` FLOP/s, waarvan de GPU het deel `used` haalt: `0.1` voor een tiende. Vervang de `...` zodat `per_flop` het aantal watt krijgt, gedeeld door de echt gehaalde FLOP/s. De check roept `joules_per_flop(700, 989.4e12, 0.1)` aan: een H100 met 700 W en 989,4 biljoen FLOP/s (zoals de datasheet geeft), met een tiende daarvan gehaald. Dat moet ongeveer `7.07e-12` geven: 7,07 picojoule.
        """),
        L.task("Laat `joules_per_flop` de energie per FLOP van een GPU teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flop():
    box_flop = L.code_box("flop", lines=4)
    box_flop
    return (box_flop,)


@app.cell(hide_code=True)
def check_flop(box_flop):
    result_flop = L.check("flop", box_flop.value)
    result_flop
    return (result_flop,)


@app.cell(hide_code=True)
def hints_flop():
    L.hints(
        "flop",
        [
            "Deel `watts` door de echt gehaalde FLOP/s (het maximum keer het gehaalde deel), en geef de uitkomst aan `per_flop`.",
            "Een GPU van 2 W met de helft van 4 FLOP/s doet 2 FLOP/s: 2 joule per seconde voor 2 FLOPs, dus 1 joule per FLOP.",
            "`    per_flop = watts / ___`",
        ],
        why="`per_flop = watts / (flop_s * used)` deelt het vermogen door de echt gehaalde FLOP/s. Zonder haakjes deelt Python door `flop_s` en vermenigvuldigt Python daarna met `used`. Een H100 gebruikt 7,07 pJ per FLOP bij een tiende van de FLOP/s, en 0,71 op volle snelheid.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_answer():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het aantal wattuur van een antwoord

        `answer_wh(params, tokens, per_flop, pue)` moet de energie van één antwoord uit het net teruggeven, in Wh: een model met `params` gebruikte parameters per token schrijft `tokens` tokens, op GPU's met `per_flop` joule per FLOP, in een datacenter met PUE `pue`. De eerste regel geeft `flops` het aantal FLOPs van het antwoord. Vervang de `...` zodat `wh` de energie uit het net in wattuur krijgt. De check roept `answer_wh(100e9, 500, 7.1e-12, 1.09)` aan: een gewoon antwoord op H100-GPU's met een tiende van de FLOP/s, in een datacenter zoals de datacenters van Google. Dat moet ongeveer `0.215` geven.
        """),
        L.task("Laat `answer_wh` het aantal wattuur van één antwoord uit het net teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_answer():
    box_answer = L.code_box("answer", lines=5)
    box_answer
    return (box_answer,)


@app.cell(hide_code=True)
def check_answer(box_answer):
    result_answer = L.check("answer", box_answer.value)
    result_answer
    return (result_answer,)


@app.cell(hide_code=True)
def hints_answer():
    L.hints(
        "answer",
        [
            "Vermenigvuldig `flops` met `per_flop` voor het aantal joule in de GPU's, en met de PUE voor het aantal joule uit het net. Geef `wh` daarna het aantal wattuur: één wattuur is 3.600 joule.",
            "100 biljoen FLOPs van elk 7,1 pJ zijn 710 joule in de GPU's. Keer 1,09 wordt dat 774 joule uit het net, en 774 joule is 0,215 Wh.",
            "`    wh = flops * per_flop * ___`",
        ],
        why="`wh = flops * per_flop * pue / 3600` gaat van FLOPs naar joule in de GPU's, naar joule uit het net, naar wattuur. Het gewone antwoord kost 0,215 Wh; 400 miljard parameters en 5.000 tokens kosten 8,6 Wh, 40 keer zoveel.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_seconds():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Zo lang als een lamp brandt

        Is 0,24 Wh veel? Vergelijk het met bekende dingen. De dict `EVERYDAY` van de check geeft het aantal watt van vijf gewone apparaten: `{"lamp": 10, "pc": 40, "tv": 100, "microwave": 1000, "kettle": 2000}`. `seconds_of(wh, things)` moet een dict teruggeven met voor elke `name` in `things` het aantal seconden dat het apparaat op `wh` wattuur kan draaien; `result` begint leeg. Vervang de `...` zodat `result[name]` dat aantal seconden krijgt: het aantal joule in `wh` wattuur, gedeeld door het aantal joule per seconde van het apparaat. De check roept `seconds_of(0.24, EVERYDAY)` aan: de `"lamp"` moet `86.4` seconden krijgen.
        """),
        L.task("Laat `seconds_of` teruggeven hoe lang elk apparaat op de energie draait."),
    ])
    return


@app.cell(hide_code=True)
def exercise_seconds():
    box_seconds = L.code_box("seconds", lines=6)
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
            "Zet voor elke `name` een getal in `result` onder `name`: het aantal joule van `wh` wattuur, gedeeld door `things[name]`, het aantal watt van het apparaat.",
            "0,24 Wh is 0,24 × 3.600 = 864 joule. Een tv van 100 W gebruikt 100 joule per seconde: 864 / 100 = 8,64 seconden.",
            "`        result[name] = ___ / things[name]`",
        ],
        why="`result[name] = 3600 * wh / things[name]` maakt van wattuur joule en deelt door het aantal joule per seconde van elk apparaat. Op de 0,24 Wh van Google brandt een ledlamp 86,4 seconden en draait een tv 8,64 seconden (zoals Google schreef); een waterkoker draait 0,43 seconden.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Eén antwoord, steeds langer

    Dezelfde berekening als `answer_wh`, met 100 miljard parameters op H100-GPU's met een tiende van de FLOP/s en een PUE van 1,09. Kies hoeveel tokens het antwoord heeft, van 100 tot 20.000. De verticale lijn is de schatting; de stippen zijn de gepubliceerde getallen en de balk is het bereik van Microsoft, alles op een logaritmische schaal.
    """)
    return


@app.cell(hide_code=True)
def demo_tokens():
    L.explore("tokens", "tokens", lambda _v: C.frame(_v, L.lang), start=500, values=C.DEMO_VALUES, role="",
              task="Ga van 100 naar 20.000 tokens: vanaf hoeveel tokens komt de schatting boven de 3 Wh van 2023?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Bij 10.000 tokens komt de schatting boven de 3 Wh van 2023: 4,30 Wh. De oude schatting was dus niet zomaar fout. De schatting ging uit van een ouder model van 175 miljard parameters, van oudere A100-GPU's, en van lange vragen met lange antwoorden. Sindsdien zijn chips en software zuiniger geworden, en Google meldde een daling van de energie van het mediane tekstantwoord met een factor 33 van mei 2024 tot mei 2025. Het aantal vragen groeit ook: Microsoft schatte ongeveer 700 MWh voor 1 miljard vragen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.md(r"""
    ### Oefening 4. Twee getallen komen overeen

    Je schatting van een gewoon antwoord geeft 0,21 Wh, en Google mat 0,24 Wh voor het mediane tekstantwoord van de Gemini-app. Google publiceerde de grootte van het model en het aantal tokens niet.
    """)
    return


@app.cell(hide_code=True)
def choice_agree_cell():
    choice_agree = L.choice(
        "agree",
        question="Wat laat deze overeenkomst zien?",
        options={
            "proven": "Dat je schatting klopt, want de schatting zit binnen 15% van een meting",
            "right": "Weinig: de parameters, de tokens en het deel van de FLOP/s zijn gokjes, en andere gokjes verschuiven de uitkomst tien keer",
            "size": "Dat Gemini 100 miljard parameters gebruikt",
            "high": "Dat Google veel te veel meetelt, want de machines in reserve en de CPU's van de servers horen helemaal niet bij de energie van één antwoord",
        },
        correct="right",
        why={
            "right": "Zonder de grootte van het model en het aantal tokens kan het getal van Google je gokjes niet bevestigen. Je schatting laat de orde van grootte zien (een fractie van een wattuur) en welke getallen het meest uitmaken: de parameters en de tokens.",
            "proven": "Je 0,21 Wh rust op drie gokjes: 100 miljard parameters, 500 tokens en een tiende van de FLOP/s. Wat gebeurt er met 400 miljard parameters en 5.000 tokens?",
            "size": "Google publiceerde de grootte van Gemini niet. Kunnen andere aantallen parameters en tokens dezelfde 0,24 Wh geven?",
            "high": "Google telt de machines in reserve voor drukke momenten mee, want het antwoorden heeft deze machines nodig. Welke getallen in je schatting zijn gokjes?",
        },
    )
    choice_agree
    return (choice_agree,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Stroom en koeling: het datacenter](/course/open/sys-data-centers?lang=nl) maakte van de GPU-uren van een hele run kilowatturen; deze les doet hetzelfde voor één antwoord, uit de FLOPs en de energie per FLOP, met dezelfde PUE erbovenop. Eén antwoord kost een fractie van een wattuur, en de gepubliceerde getallen verschillen meer dan tien keer met het model, de lengte en wat er meetelt. De volgende les is *De energie van je eigen run meten*: in plaats van schatten meet je de energie van je eigen training.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_agree, result_answer, result_flop, result_seconds):
    L.wrap_up(result_flop, result_answer, result_seconds, choice_agree)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
