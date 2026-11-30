# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-human-and-machine-attention. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-human-and-machine-attention", "nl")
    C = L.checks   # the made-up displays and values, looks and blend, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wat je mist: de grenzen van aandacht](/course/open/cog-attention-limits?lang=nl) en [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_blink():
    quick_blink = L.choice(
        "quick-blink",
        question="Met het model van de attentional blink wordt een tweede doel gemist als het 200 tot en met 500 ms na het eerste komt. Welk tweede doel wordt gemist?",
        options={
            "early": "Eén doel 100 ms na het eerste",
            "right": "Een doel dat 300 ms na het eerste komt",
            "late": "Eén doel 700 ms na het eerste",
            "none": "Geen van alle, want een doel in een snelle stroom zie je altijd zodra je ogen op de stroom gericht zijn",
        },
        correct="right",
        why={
            "right": "Goed: 300 is minstens 200 en hoogstens 500. In deze les zie je hoe aandacht bij mensen een beeld doorzoekt, en hoe dat verschilt van attention in een transformer.",
            "early": "100 ms is vlak na het eerste doel, voordat het venster begint. Waar begint het venster? Zie [Wat je mist: de grenzen van aandacht](/course/open/cog-attention-limits?lang=nl).",
            "late": "700 ms is na het einde van het venster, en dan wordt het doel weer gezien. Waar eindigt het venster? Zie [Wat je mist: de grenzen van aandacht](/course/open/cog-attention-limits?lang=nl).",
            "none": "Kijken is niet hetzelfde als zien: in het venster wordt een tweede doel vaak gemist, ook met de ogen op de stroom. Welk doel valt in het venster? Zie [Wat je mist: de grenzen van aandacht](/course/open/cog-attention-limits?lang=nl).",
        },
    )
    quick_blink
    return (quick_blink,)


@app.cell(hide_code=True)
def quick_check_weights():
    quick_weights = L.choice(
        "quick-weights",
        question="Hoe krijgt bij attention, zoals in een transformer, elk woord een nieuwe vector?",
        options={
            "own": "Het woord houdt de eigen embedding, en leest de rest",
            "right": "Een gewogen gemiddelde van alle embeddings, met de softmax van de inproducten als weights",
            "sum": "Alle embeddings bij elkaar opgeteld, zonder weights",
            "best": "Het neemt de embedding van het ene woord dat het best past, en laat elk ander woord buiten de berekening",
        },
        correct="right",
        why={
            "right": "Goed: elk woord krijgt een weight, en de nieuwe vector mengt alle embeddings. In deze les vergelijk je dat met aandacht bij mensen.",
            "own": "Attention mengt: de nieuwe vector komt uit de embeddings van alle woorden, de eigen embedding meegeteld. Hoe worden de embeddings gemengd? Zie [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl).",
            "sum": "Zonder weights telt elk woord even zwaar mee, hoe goed het woord ook past. Wat voegt de softmax van de inproducten toe? Zie [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl).",
            "best": "Dat zou een spotlight op één woord zijn; attention geeft elk woord een weight, groter waar het woord beter past. Wat doet de softmax met alle inproducten? Zie [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl).",
        },
    )
    quick_weights
    return (quick_weights,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Het Engelse woord attention leidt twee levens. In de psychologie is attention, in het Nederlands aandacht, iets wat mensen geven: aandacht kiest wat verwerkt wordt, en heeft grenzen. In een transformer is attention een berekening, de berekening uit [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl). In deze les zie je hoe mensen een beeld doorzoeken, met een theorie uit 1980, en vergelijk je dat met wat een transformer doet. Met Python schrijf je een zoektocht van item naar item, en het gewogen gemiddelde dat een transformer over alle inputs tegelijk berekent.

    **Een voorbeeld uit het dagelijks leven.** Eén verlicht raam in een donker gebouw springt er meteen uit. Zoek je één verlicht raam met open gordijnen tussen verlichte ramen met dichte gordijnen en donkere ramen met open gordijnen, dan moet je raam voor raam kijken.
    """)
    return


@app.cell(hide_code=True)
def predict_popout():
    guess_popout = L.guess(
        "popout",
        question="Een beeld toont één grote X tussen kleine X'en. Duurt het vinden van de grote X langer met 30 items dan met 6? Antwoord voordat je verder leest.",
        options={
            "right": "Nauwelijks: de grote X springt eruit",
            "five": "Ongeveer vijf keer zo lang",
            "twice": "Ongeveer twee keer zo lang",
            "always": "Veel langer, want mensen bekijken de items altijd één voor één, wat er ook in het beeld staat",
        },
        reveal="**Nauwelijks.** Volgens een open studieboek over waarneming blijft de reactietijd bij zo'n zoektocht op één eigenschap gelijk, hoeveel afleiders er ook zijn. Zoek je een doel met twee eigenschappen, zoals een grote X tussen grote O's en kleine X'en, dan groeit de reactietijd met elke extra afleider, want dan is gerichte aandacht nodig om de eigenschappen te binden.",
    )
    guess_popout
    return (guess_popout,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee fasen.** Volgens de Engelstalige Wikipedia is feature integration theory een theorie van aandacht, in 1980 ontwikkeld door Anne Treisman en Garry Gelade. Een open studieboek over waarneming vat het samen: volgens Treisman gebeurt visuele verwerking in twee aparte fasen. In de eerste fase verzamelen verschillende delen van het brein automatisch informatie over eenvoudige eigenschappen, zoals kleur, grootte en vorm, en dat gebeurt vanzelf en parallel, over het hele blikveld. In de tweede fase bindt aandacht de eigenschappen: een proefpersoon voegt de losse eigenschappen van een voorwerp samen en neemt zo het hele voorwerp waar.

        **Een beeld doorzoeken.** Bij **visueel zoeken** zoeken mensen een doel tussen andere items, de afleiders. Volgens de Engelstalige Wikipedia gaat zoeken op één eigenschap snel, en zonder aandacht vooraf, voor een doel dat door één eigenschap verschilt: een grote X tussen kleine X'en springt eruit, hoeveel X'en er ook zijn. Zoeken op een combinatie van twee of meer eigenschappen gaat item voor item. Een grote X tussen grote O's en kleine X'en heeft dezelfde grootte als de O's en dezelfde vorm als de kleine X'en, dus maakt alleen de combinatie het doel anders, en het studieboek spreekt van trager zoeken, item voor item. De Engelstalige Wikipedia zegt het duidelijk: zoeken op een combinatie is veel trager dan zoeken op één eigenschap, en kost bewuste aandacht en moeite. In Oefening 1 schrijf je een model van deze zoektocht.

        **Attention in een transformer.** Het paper *Attention Is All You Need*, dat de transformer beschrijft, omschrijft een attention-functie als iets wat een query en een verzameling paren van keys en values afbeeldt op een output, waarbij query, keys, values en output allemaal vectoren zijn. Volgens het paper berekent attention de output door elke value met een weight te vermenigvuldigen en alles op te tellen; de weight van elke value komt uit een vergelijking van de query met de bijbehorende key. In [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl) was deze vergelijking het inproduct, en maakte de softmax de weights. Elke input krijgt een weight, alle inputs tellen tegelijk mee, en er wordt niets om de beurt bekeken. In Oefening 2 schrijf je dit gewogen gemiddelde in gewoon Python.

        **Dezelfde naam, iets anders.** Aandacht bij mensen kiest: aandacht bindt de eigenschappen op één plek, gaat dan verder, en soms wordt gemist wat aandacht niet kiest, zoals in [Wat je mist: de grenzen van aandacht](/course/open/cog-attention-limits?lang=nl). Attention in een transformer mengt: attention gaat nooit van item naar item, en een input met een kleine weight telt nog steeds mee, alleen een beetje. Krijgt één input weight 1 en elke andere input weight 0, dan is het gewogen gemiddelde precies deze input: dichter bij een spotlight komt een transformer niet.

        De afbeelding toont beide kanten:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Eén eigenschap: een grote X tussen kleine X'en. Twee eigenschappen: een grote X tussen grote O's en kleine X'en. Transformer: vier inputs, elk met een lijn verbonden met één output; hoe dikker de lijn, hoe groter de weight van deze input.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **feature integration theory** | FIE-tsjer in-te-GREE-sjun THIE-e-rie | een theorie van aandacht waarin eenvoudige eigenschappen zoals kleur, grootte en vorm allemaal tegelijk opgepikt worden, en gerichte aandacht, één plek tegelijk, nodig is om de eigenschappen tot één voorwerp te combineren | |
        | **visueel zoeken** | vie-zuu-WEEL ZOE-ken | een doel zoeken tussen andere items, de afleiders; de benodigde tijd blijft gelijk of groeit met elk extra item | `looks(items, size, shape)` |
        """),
        L.watch_out("`looks` telt blikken, geen milliseconden: het is een model van een zoektocht van item naar item, en zegt niets over hoe lang één blik duurt."),
        L.watch_out("Een weight dicht bij 0 is iets anders dan iets missen: de input telt nog steeds mee in het gewogen gemiddelde, alleen heel weinig."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoekt het model naar een doel met twee eigenschappen:

    1. Bekijk het volgende item, en tel één blik.
    2. Vergelijk beide eigenschappen: de grootte en de vorm.
    3. Passen beide bij het doel, stop dan: de teller is het aantal blikken.
    4. Zo niet, ga verder met stap 1; na het laatste item is het doel er niet, en heeft de zoektocht elk item bekeken.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 3 voor de eerste drie items van een beeld, met een grote X als doel. Een item is twee letters: `item[0]` is de grootte, `"b"` groot (van big) of `"s"` klein (van small), en `item[1]` de vorm. Voer de cel uit.
    """)
    return


@app.cell
def example_search():
    items = ["sX", "bO", "bX", "sO"]
    print(items[0][0] == "b", items[0][1] == "X")
    print(items[1][0] == "b", items[1][1] == "X")
    print(items[2][0] == "b", items[2][1] == "X")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het eerste item heeft de goede vorm maar niet de goede grootte, en het tweede de goede grootte maar niet de goede vorm: elk heeft één eigenschap van het doel, en geen van beide is het doel. Alleen het derde heeft allebei, `True True`: de zoektocht stopt bij blik `3`. In Oefening 1 schrijf je dit als loop over alle items; in Oefening 2 bereken je wat een transformer in plaats daarvan doet, met alle items tegelijk.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_looks():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén item tegelijk

        `looks(items, size, shape)` krijgt een beeld, `items`, een lijst items van twee letters, en de grootte van het doel, `size`, `"b"` of `"s"`, en de vorm, `shape`, zoals `"X"`. `n` telt de blikken: de loop `for item in items` gaat van item naar item, `n = n + 1` telt één blik, en `return n` stopt de zoektocht. Vervang de `...` door de test voor het doel: de grootte van `item` is `size`, en de vorm is `shape`.

        De check roept `looks(["sX", "bO", "bX", "sO"], "b", "X")` aan, en dat moet `3` geven. Daarna `looks(["bX", "sX", "bO"], "b", "X")`, dat `1` moet geven, en `looks(["bO", "sX", "bO", "sX"], "b", "X")`, dat `4` moet geven, want het doel is er niet en de zoektocht bekijkt elk item. Daarna andere beelden en doelen.
        """),
        L.task("Schrijf de test voor een item met zowel de grootte als de vorm van het doel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_looks():
    box_looks = L.code_box("looks", lines=8)
    box_looks
    return (box_looks,)


@app.cell(hide_code=True)
def check_looks(box_looks):
    result_looks = L.check("looks", box_looks.value)
    result_looks
    return (result_looks,)


@app.cell(hide_code=True)
def hints_looks():
    L.hints(
        "looks",
        [
            "`item[0]` is de grootte van `item`, en `item[1]` de vorm. De test heeft twee delen: `item[0]` is gelijk aan `size`, en `item[1]` is gelijk aan `shape`. Schrijf elk deel als vergelijking met `==`, en verbind de twee met `and`.",
            "Reken na met `looks([\"sX\", \"bO\", \"bX\", \"sO\"], \"b\", \"X\")`: `\"sX\"` heeft de vorm maar niet de grootte, `\"bO\"` de grootte maar niet de vorm, en `\"bX\"` allebei, bij blik 3. De check verwacht `3`.",
            "`        if ___:`",
        ],
        why="`item[0] == size and item[1] == shape` is alleen waar voor een item met beide eigenschappen van het doel; één eigenschap alleen maakt het doel in dit beeld niet anders, dus moet de zoektocht het ene item na het andere bekijken.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_blend():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Alles tegelijk

        `blend(values, weights)` krijgt een lijst `values`, één waarde per input, en een lijst `weights`, één weight per waarde, samen precies 1. `total` begint bij 0, en de loop `for k in range(len(values))` gaat langs elke plek `k`. Vervang de `...` door wat plek `k` bij het totaal optelt: de waarde, meegeteld met de weight van deze plek.

        De check roept `blend([2, 4], [0.5, 0.5])` aan, en dat moet `3.0` geven, een gewoon gemiddelde. Daarna `blend([1, 5, 9], [0.0, 1.0, 0.0])`, dat `5.0` moet geven, met weight 1 op één waarde, en `blend([0, 6, 3], [0.25, 0.25, 0.5])`, dat `3.0` moet geven. Daarna andere waarden en weights.
        """),
        L.task("Schrijf wat plek `k` bij het totaal optelt: de waarde, meegeteld met de weight."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blend():
    box_blend = L.code_box("blend", lines=6)
    box_blend
    return (box_blend,)


@app.cell(hide_code=True)
def check_blend(box_blend):
    result_blend = L.check("blend", box_blend.value)
    result_blend
    return (result_blend,)


@app.cell(hide_code=True)
def hints_blend():
    L.hints(
        "blend",
        [
            "`values[k]` is de waarde op plek `k`, en `weights[k]` de weight van deze plek; `total` telt op wat elke plek bijdraagt. Een gewogen gemiddelde telt elke waarde zo zwaar mee als de weight zegt: vermenigvuldig de twee met `*`.",
            "Reken na met `blend([2, 4], [0.5, 0.5])`: plek 0 levert 0,5 keer 2 op, ofwel 1,0, en plek 1 levert 0,5 keer 4 op, ofwel 2,0. De check verwacht `3.0`.",
            "`        total = total + ___`",
        ],
        why="`weights[k] * values[k]` telt elke waarde zo zwaar mee als de weight: alle waarden doen tegelijk mee, en de uitkomst ligt tussen de waarden in, of precies op één waarde als alle weight daar ligt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Hetzelfde woord

    Gebruik wat je weet over aandacht bij mensen en attention in een transformer.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Een transformer leest een zin van 50 woorden. Wat klopt er over attention in deze transformer, zoals in deze les?",
        options={
            "serial": "Attention bekijkt de woorden één voor één en stopt bij het gezochte woord",
            "right": "Elk woord krijgt een weight, en alle woorden tellen tegelijk mee",
            "blink": "Attention mist een woord vlak na een belangrijk woord",
            "bind": "Attention heeft gerichte aandacht nodig om eigenschappen te binden, zoals in de tweede fase van feature integration theory, dus kost elk extra woord één blik meer",
        },
        correct="right",
        why={
            "right": "Goed: een gewogen gemiddelde over alle inputs tegelijk, zonder zoektocht van item naar item. Welke van de twee soorten aandacht heeft bij elk extra item één blik meer nodig?",
            "serial": "Dat is de zoektocht van Oefening 1, de manier waarop mensen een doel met twee eigenschappen vinden. Wat berekent een transformer in plaats daarvan?",
            "blink": "Dat is de attentional blink, een grens van aandacht bij mensen. Slaat een gewogen gemiddelde een input over?",
            "bind": "Eigenschappen binden op de ene plek na de andere is de tweede fase bij mensen, volgens feature integration theory. Wat berekent een transformer in plaats daarvan, in één keer?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat je mist: de grenzen van aandacht](/course/open/cog-attention-limits?lang=nl) zag je wat aandacht bij mensen kan missen; hier zag je hoe aandacht zoekt: op één eigenschap in één keer, op een combinatie item voor item. In [Attention: elk woord kijkt naar de andere](/course/open/attn-idea?lang=nl) was attention een gewogen gemiddelde, en hier berekende jouw `blend` zo'n gemiddelde in gewoon Python, over alle inputs tegelijk. Hetzelfde woord staat voor twee verschillende dingen. In *Theory of mind: wat anderen geloven en willen* ga je van wat mensen zien naar wat mensen begrijpen van wat er in anderen omgaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_blend, result_looks):
    L.wrap_up(result_looks, result_blend, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
