# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-vla. Route: course/route/lessen/robotica.yaml. Checks, de opgenomen beweging, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-vla", "nl")
    C = L.checks   # de opgenomen beweging, de bins, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl) en [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tokens():
    quick_tokens = L.choice(
        "quick-tokens",
        question="Een tokenizer maakt van een zin tokens. Wat krijgt het language model daarvan?",
        options={
            "right": "Token IDs: hele getallen uit een vaste vocabulary",
            "letters": "Elke letter als een eigen getal, en 40 letters geven 40 getallen",
            "vector": "Eén vector met decimalen voor de hele zin, gemaakt door de tokenizer zelf",
        },
        correct="right",
        why={
            "right": "Een tokenizer knipt tekst in stukken uit de vocabulary en geeft het nummer van elk stuk: het token ID. Het model zoekt daarna bij elk ID een embedding op. In deze les worden de actions van een robot ook zulke IDs.",
            "letters": "Een echte tokenizer werkt met stukken van woorden uit een vocabulary: geeft de tokenizer één getal per letter? Zie [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl).",
            "vector": "De vectoren komen later, uit de embeddings van het model: wat geeft de tokenizer zelf? Zie [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl).",
        },
    )
    quick_tokens
    return (quick_tokens,)


@app.cell(hide_code=True)
def quick_check_attention():
    quick_attention = L.choice(
        "quick-attention",
        question="Wat is na attention de nieuwe vector van een woord?",
        options={
            "right": "Een gewogen gemiddelde van de vectoren van alle woorden",
            "best": "De vector van het ene woord met de beste match, zonder de andere woorden",
            "sum": "De som van de vectoren van alle woorden, elk woord even zwaar",
        },
        correct="right",
        why={
            "right": "De inproducten van het woord met alle woorden gaan door een softmax, en deze weights geven een gewogen gemiddelde van de vectoren. In een transformer voor robots kan een woord uit de opdracht op dezelfde manier naar de stukjes van een camerabeeld kijken.",
            "best": "De softmax geeft elk woord een weight tussen 0 en 1: telt er dan alleen één woord mee? Zie [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl).",
            "sum": "De weights komen uit hoe goed de woorden bij elkaar passen: zijn alle weights gelijk? Zie [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl).",
        },
    )
    quick_attention
    return (quick_attention,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een robot met learning from demonstration bewaart één beweging voor één taak: voor een nieuwe taak doet iemand het opnieuw voor. Een mens kan meer met één opdracht: *leg de appel in de schaal* werkt voor elke appel en elke schaal, op elke tafel. Sinds 2023 krijgen robots een model met de werking van een language model: het model ziet camerabeelden, leest een opdracht in woorden en schrijft de volgende action, geleerd van demonstraties van veel robots en veel taken tegelijk. Elk getal van een action wordt dan een token, zodat het model actions als tekst kan schrijven. In deze les maak je van de getallen van een action tokens en weer getallen, en meet je wat dat kost.

    **Een voorbeeld uit het dagelijks leven.** Een recept zegt *een snufje zout* of *een lepel suiker*: een paar woorden voor een hoeveelheid, nooit precies. De kok maakt van de woorden weer een hoeveelheid, dicht genoeg bij voor het gerecht. Een vision-language-action model doet hetzelfde met elk getal van een beweging, met 256 woorden voor elk getal.
    """)
    return


@app.cell(hide_code=True)
def predict_bins():
    guess_bins = L.guess(
        "how-far",
        question="Een robot schrijft dx, hoe ver de grijper in één stap vooruit gaat, van −2 tot 2 cm, als één van 256 tokens. Hoe ver kan het getal ernaast zitten, als de robot een token weer omzet in een getal?",
        options={
            "right": "Minder dan 0,01 cm",
            "bin": "Ongeveer 0,016 cm, de breedte van één bin",
            "cm": "Ongeveer 1 cm, want 256 getallen zijn weinig voor een vloeiende beweging",
        },
        reveal="**Minder dan 0,01 cm.** 256 bins over 4 cm zijn elk 4/256 = 0,016 cm breed, en terug uit het token wordt een getal het midden van de bin: hooguit een halve bin ernaast, 0,0078 cm. Voor de meeste getallen van een beweging zijn de tokens niet wat een robot beperkt.",
    )
    guess_bins
    return (guess_bins,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Zien, lezen, doen.** Een **vision-language-action model** (VLA) krijgt camerabeelden en een opdracht in woorden, zoals *leg de appel in de schaal*. Het model geeft de volgende actions van een robot. Binnenin zit een transformer, net als in een language model. Het beeld wordt in kleine vierkantjes geknipt, en elk vierkantje wordt een embedding; de woorden worden tokens, en attention laat elke plek naar elke andere plek kijken. Zo vindt het woord *appel* de appel in het beeld. Nieuw is wat eruit komt: actions. De naam komt van RT-2, van Google DeepMind in 2023. RT-2 begon bij modellen met training op beelden en tekst van het web, en trainde verder op demonstraties van robots. Een **robot foundation model** is een model getraind op de data van veel robots en veel taken, aan te passen aan nieuwe robots en taken.

        **Actions als tokens.** Een transformer voor tekst kiest steeds één token uit een vaste vocabulary. RT-2 liet actions er net zo uitzien: **action tokenization**. Elk getal van een action krijgt een bereik, zoals dx, hoe ver de grijper in één stap vooruit gaat, van −2 tot 2 cm. Het bereik wordt verdeeld in 256 gelijke bins, en het nummer van de bin met de waarde erin is het token, van 0 tot en met 255. Terug uit een token neemt de robot het midden van de bin.
        """),
        mo.Html(C.bins_html(L.lang)),
        mo.md(r"""
        Een action van RT-2 bestaat uit 8 zulke getallen: één voor doorgaan of stoppen, drie voor de verplaatsing van de grijper, drie voor de draaiing en één voor hoe ver de grijper open staat. De zeven getallen voor de beweging van de robot hebben elk 256 bins. Op de pagina van het project staat een action als `1 128 91 241 5 101 127 217`. Het model schrijft een action zoals het tekst schrijft, token na token. PaLI-X, één van de twee modellen onder RT-2, heeft al een eigen token voor elk heel getal tot 1000; bij PaLM-E, het andere model, werden de 256 minst gebruikte tokens de action tokens.

        **Wat het kost.** Een getal terug uit een token is het midden van de bin en zit hooguit een halve bin ernaast. Bij 256 bins over 4 cm is dat 0,0078 cm, klein naast wat een grijper doet. Tijd kost meer: het model schrijft 8 tokens voor elke action, één voor één, en de 55 miljard parameters van de grootste RT-2 haalden 1 tot 3 actions per seconde, op computers in de cloud. Nieuwere modellen geven veel actions tegelijk. π0, van Physical Intelligence in 2024, schrijft geen action tokens: een kleiner deel van het netwerk, de action expert, geeft 50 actions in één keer, tot 50 per seconde. FAST, uit 2025, pakt een reeks actions in veel minder tokens in.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **vision-language-action model** (VLA) | een transformer met camerabeelden en een opdracht in woorden als invoer, en de volgende actions van een robot als uitvoer | — |
        | **action tokenization** | elk getal van een action schrijven als een token, zodat een transformer actions schrijft zoals tekst | `to_token(value, low, high, bins)` |
        | **bereik** | de laagste en de hoogste waarde van een getal van een action | `low`, `high` |
        | **bin** | één van de gelijke stukken van het bereik; het nummer is het token | `bins` |
        | **robot foundation model** | een model getraind op de data van veel robots en veel taken, aan te passen aan nieuwe | — |
        """),
        L.watch_out("Een token kent alleen de bin. Een waarde buiten het bereik valt in de eerste of de laatste bin: bij een bereik van −2 tot 2 cm komt dx = 5 cm terug als 1,99 cm. En een VLA kent de bewegingen uit de demonstraties: volgens de makers van RT-2 leerde de robot geen nieuwe bewegingen van het web. De vaardigheden komen uit de data van de robots."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om de actions van een robot als tokens te schrijven:

    1. Kies voor elk getal van een action een bereik, van `low` tot `high`, met alle echte actions erin.
    2. Verdeel elk bereik in hetzelfde aantal gelijke bins, zoals 256.
    3. Om een action te schrijven: klem elk getal binnen het bereik, en neem het nummer van de bin als token.
    4. Om te bewegen: maak van elk token weer het midden van de bin.
    5. Meet de grootste fout over een opgenomen beweging: binnen het bereik hooguit een halve bin.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 5 van het recept, en wat tijd kost. Met dx van −2 tot 2 cm is het bereik 4 cm breed. De cel rekent de breedte van één bin uit, en de helft: de grootste fout binnen het bereik. Daarna, voor een action van 8 tokens, hoeveel tokens per seconde een model schrijft bij 3, 10 en 50 actions per seconde. Voer de cel uit.
    """)
    return


@app.cell
def example_width():
    _bins = 256
    _width = 4.0 / _bins          # dx loopt van -2 tot 2 cm: 4 cm in 256 bins
    print(_width, _width / 2)
    for _hz in [3, 10, 50]:       # actions per seconde
        print(_hz, 8 * _hz)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Eén bin is 0,015625 cm breed, en terug uit het token zit een getal hooguit de helft ernaast: 0,0078125 cm. Een model schrijft bij 3 actions per seconde, het tempo van RT-1, 24 tokens per seconde. Het tempo van π0 kan 50 per seconde zijn: goed voor 400 tokens, elk een volle rit door de transformer.

    Hieronder zet de schuif het aantal bins, van 2 tot 1024. De gestreepte lijn is dx op 25 stappen van een grijper op weg naar een kopje: eerst sneller, dan langzamer, en op het eind bijna stil. De stippen zijn wat de robot terugkrijgt uit de tokens.
    """)
    return


@app.cell(hide_code=True)
def explore_bins_cell():
    explore_bins = L.explore("bins", "Aantal bins", lambda _v: C.bins_frame(_v, L.lang),
                             start=C.START_BINS, values=list(C.STOPS), role="",
                             task="Zoek het kleinste aantal bins met geen enkele stap van de beweging meer dan 0,05 cm ernaast.")
    explore_bins
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 32 bins zit de slechtste stap 0,06 cm ernaast; bij 64 bins 0,03 cm. Elke verdubbeling van de bins halveert de breedte, en daarmee de grootste fout. Bij 256 bins zoals in RT-2 zit geen enkele stap meer dan 0,007 cm ernaast. Meer bins kosten geen extra tokens: elk getal blijft één token. Wel kost het een vocabulary met plek voor alle bins, en elke bin moet vaak genoeg in de demonstraties voorkomen om geleerd te worden.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_to_token():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van getal naar token

        `to_token(value, low, high, bins)` krijgt één getal van een action, `value`, het bereik van `low` tot `high`, en het aantal bins `bins`. De functie moet `token` geven: het nummer van de bin met `value` erin, van 0 tot en met `bins - 1`. De eerste regel klemt `value` binnen het bereik: `max` tilt de waarde tot minstens `low`, en `min` drukt de waarde tot hooguit `high`. `int` laat de decimalen vallen. Vervang de twee keer `...`: hoeveel bins `value` boven `low` ligt, en het laatste token, zodat een `value` gelijk aan `high` in de laatste bin valt en niet één voorbij. De check roept `to_token(1.5, -2.0, 2.0, 256)` aan, voor dx = 1,5 cm, en probeert acht andere getallen en bereiken. De afbeelding tekent je tokens voor de 25 stappen van de beweging, `DX`.
        """),
        L.task("Vul de twee keer `...` in, zodat `to_token` het nummer geeft van de bin met `value` erin."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_token():
    box_to_token = L.code_box("to_token", lines=6)
    box_to_token
    return (box_to_token,)


@app.cell(hide_code=True)
def check_to_token(box_to_token):
    result_to_token = L.check("to_token", box_to_token.value)
    result_to_token
    return (result_to_token,)


@app.cell(hide_code=True)
def hints_to_token():
    L.hints(
        "to_token",
        [
            "Stap 3 van het recept. Welk deel van het bereik ligt onder `value`? En hoeveel bins is dat deel?",
            "Het deel is `(value - low) / (high - low)`, een getal van 0 tot 1; keer `bins` telt het bins. De tokens lopen van 0 tot en met `bins - 1`.",
            "`token = int((value - low) / (high - low) * ___)`",
        ],
        why="`(value - low) / (high - low) * bins` telt hoeveel bins `value` boven `low` ligt, en `min(token, bins - 1)` houdt `high` zelf in de laatste bin. 1,5 cm ligt 3,5 cm boven −2: 224 bins van 1/64 cm.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_from_token():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Van token naar getal

        `from_token(token, low, high, bins)` krijgt een `token` en hetzelfde bereik en aantal bins. De functie moet het getal geven voor de robot: het midden van de bin. Vervang de twee keer `...`: `width`, hoe breed één bin is, en hoeveel bins boven `low` het midden van bin `token` ligt. De check roept `from_token(224, -2.0, 2.0, 256)` aan, het token van 1,5 cm, en probeert zes andere tokens. De afbeelding tekent voor elke stap van `DX` hoe ver je getal terug van de opname ligt.
        """),
        L.task("Vul de twee keer `...` in, zodat `from_token` het midden van bin `token` geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_from_token():
    box_from_token = L.code_box("from_token", lines=5)
    box_from_token
    return (box_from_token,)


@app.cell(hide_code=True)
def check_from_token(box_from_token):
    result_from_token = L.check("from_token", box_from_token.value)
    result_from_token
    return (result_from_token,)


@app.cell(hide_code=True)
def hints_from_token():
    L.hints(
        "from_token",
        [
            "Stap 4 van het recept. Het bereik is `high - low` breed en heeft `bins` bins: hoe breed is één bin? En bin `token` begint `token` bins boven `low`: waar ligt het midden?",
            "`width = (high - low) / bins`. Het midden ligt een halve bin verder dan de linkerrand: `token + 0.5` bins boven `low`.",
            "`return low + (token + ___) * width`",
        ],
        why="`(high - low) / bins` en `(token + 0.5)` geven het midden van de bin, en elk getal komt dan hooguit een halve bin ernaast terug. Token 224 komt terug als 1,5078125 cm.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_largest_error():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De grootste fout

        `largest_error(path, low, high, bins)` krijgt `path`, de waarden van één getal over een beweging, en een bereik en een aantal bins. De functie moet de grootste fout van de tokens over het hele `path` geven. `to_token` en `from_token` zijn de functies van de course, net als in oefening 1 en 2. Voor elke `value` is `token` het token, en `worst` houdt met `max` de grootste fout tot nu toe bij. Vervang de twee keer `...`: `back`, het getal terug uit `token` voor de robot, en de fout van deze stap, even groot met `back` boven als onder `value`. De check roept `largest_error(DX, -2.0, 2.0, 256)` aan, de beweging in 256 bins, en probeert zes andere bewegingen. De afbeelding tekent je grootste fout bij 2 tot 1024 bins.
        """),
        L.task("Vul de twee keer `...` in, zodat `largest_error` de grootste fout van de tokens over `path` geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_largest_error():
    box_largest_error = L.code_box("largest_error", lines=9)
    box_largest_error
    return (box_largest_error,)


@app.cell(hide_code=True)
def check_largest_error(box_largest_error):
    result_largest_error = L.check("largest_error", box_largest_error.value)
    result_largest_error
    return (result_largest_error,)


@app.cell(hide_code=True)
def hints_largest_error():
    L.hints(
        "largest_error",
        [
            "Stap 5 van het recept. Welke functie uit oefening 2 maakt van `token` weer een getal? En hoe maak je een fout positief, te veel of te weinig?",
            "`back = from_token(token, low, high, bins)`. De fout is de afstand tussen `back` en `value`: `abs` maakt de fout positief.",
            "`worst = max(worst, abs(___ - value))`",
        ],
        why="`from_token(token, low, high, bins)` en `abs(back - value)` meten elke stap zoals de robot de stap merkt. Over `DX` in 256 bins is de grootste fout 0,0069 cm, onder een halve bin.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_range():
    mo.md(r"""
    ### Oefening 4. Eén schok
    """)
    return


@app.cell(hide_code=True)
def choice_range_cell():
    choice_range = L.choice(
        "range",
        question="Eén demonstratie heeft een schok: een hand schoot uit, en dx is 9 cm in één stap. Je zet `low` en `high` op de kleinste en de grootste dx van alle demonstraties: −2 en 9 cm. Wat gebeurt er met alle andere stappen, tussen −2 en 2 cm?",
        options={
            "right": "De fout groeit: elke bin is nu 11/256 cm breed",
            "same": "Niets: de stappen vallen nog in de eigen bin en komen terug als eerst",
            "jolt": "Alleen de schok krijgt een grotere fout, want de schok ligt ver van alle andere",
        },
        correct="right",
        why={
            "right": "Met een bereik van −2 tot 9 cm is een bin 11/256 = 0,043 cm breed, en de grootste fout van `DX` groeit van 0,0069 naar 0,019 cm. Bijna twee derde van de bins, boven 2 cm, dient alleen de schok. OpenVLA nam in 2024 als bereik het 0,01-kwantiel tot het 0,99-kwantiel van elk getal in de data: een uitschieter valt dan in de eerste of de laatste bin, en de andere waarden houden de smalle bins.",
            "same": "`width` in `from_token` is `(high - low) / bins`: wat gebeurt daarmee als `high` van 2 naar 9 gaat?",
            "jolt": "De schok ligt op `high` zelf: in welke bin valt de schok, en hoe breed zijn alle bins nu?",
        },
    )
    choice_range
    return (choice_range,)


@app.cell(hide_code=True)
def text_history():
    mo.vstack([
        mo.md(r"""
        ### Waar dit idee vandaan komt

        In december 2022 publiceerde Google RT-1: een transformer van 35 miljoen parameters, met elke action als tokens van 256 bins, drie keer per seconde. RT-1 leerde van ongeveer 130.000 episodes op 13 robots, verzameld in 17 maanden, met meer dan 700 taken. In juli 2023 trainde Google DeepMind RT-2 vanuit modellen voor beelden en tekst, PaLI-X en PaLM-E, tot 55 miljard parameters, en noemde zulke modellen vision-language-action models. Bij voorwerpen, achtergronden en ruimtes nieuw voor de robots slaagde RT-2 in 62% van de pogingen, en RT-1 in 32%. In oktober 2023 kwam de robotdata van labs van 21 instellingen samen in Open X-Embodiment: meer dan een miljoen trajectories van 22 soorten robots. Octo (mei 2024) en OpenVLA (juni 2024) waren open modellen met training op deze data. OpenVLA, met 7 miljard parameters, deed het 16,5 procentpunt beter dan RT-2-X van 55 miljard, over 29 taken. In oktober 2024 gaf π0 50 actions tegelijk, na training op meer dan 10.000 uur robotdata. In maart 2025 kwamen Gemini Robotics van Google DeepMind, op basis van de Gemini-modellen, en GR00T N1 van NVIDIA: een open model van 2,2 miljard parameters voor humanoïde robots, met een langzaam deel om te zien en te lezen, en een snel deel om te bewegen, met 120 actions per seconde. En in juni 2025 bracht Hugging Face SmolVLA uit, met 450 miljoen parameters en training op ongeveer 480 datasets van de community, klein genoeg voor een gewone computer.
        """),
        mo.Html(C.models_html(L.lang)),
    ])
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Voordoen en nadoen: learning from demonstration](/course/open/rob-learning-from-demonstration?lang=nl) leerde één robot één beweging uit drie opnames; hier leert één transformer van demonstraties van veel robots. Met attention kijken de woorden van een opdracht naar het camerabeeld, net als in [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl), en het model schrijft de actions als tokens, net als de token IDs uit [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl). Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Een LLM als planner van een robot*, beweegt een language model de robot niet zelf: het model deelt een taak op in stappen voor andere delen van de robot.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_range, result_from_token, result_largest_error, result_to_token):
    L.wrap_up(result_to_token, result_from_token, result_largest_error, choice_range)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
