# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-symbol-grounding. Route: course/route/lessen/mens.yaml. Checks, het woordenboek en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-symbol-grounding", "nl")
    C = L.checks   # het woordenboek van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl), en een over [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_chinese_room():
    quick_chinese_room = L.choice(
        "quick-chinese-room",
        question="In de Chinese kamer van Searle geeft iemand die geen Chinees leest Chinese antwoorden terug door een regelboek te volgen. Wat concludeerde Searle?",
        options={
            "learns": "De persoon leert na genoeg vragen Chinees",
            "right": "Regels voor symbolen volgen is niet genoeg om de symbolen te begrijpen",
            "fails": "De kamer faalt, want je hoort aan de antwoorden dat er geen spreker zit",
            "faster": "Alleen een computer, sneller dan de persoon, zou de Chinese symbolen uit het regelboek echt begrijpen",
        },
        correct="right",
        why={
            "right": "Searle concludeerde dat de persoon alleen regels volgt voor de vorm van symbolen, net als een computer met een programma, en vorm alleen geeft geen betekenis. In deze les komt de Chinese kamer terug als een van twee voorbeelden van het symbol grounding problem.",
            "learns": "In het verhaal van Searle leert de persoon nooit wat de symbolen betekenen, hoeveel vragen er ook binnenkomen. Wat concludeerde Searle daaruit? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "fails": "In het verhaal zijn de antwoorden niet te onderscheiden van de antwoorden van iemand die Chinees spreekt. Wat concludeerde Searle toch? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "faster": "Het punt van Searle gaat over regels voor symbolen, niet over snelheid: een computer volgt dezelfde regels. Wat concludeerde Searle? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
        },
    )
    quick_chinese_room
    return (quick_chinese_room,)


@app.cell(hide_code=True)
def quick_check_graphs():
    quick_graphs = L.choice(
        "quick-graphs",
        question="Een gerichte graaf, bewaard als adjacency list: `graph = {\"zebra\": [\"horse\", \"stripes\"], \"horse\": [\"animal\"]}`. Wat is `graph[\"zebra\"]`?",
        options={
            "count": "`2`, de graad van de node zebra",
            "path": "Een pad van zebra terug naar zebra",
            "right": "`[\"horse\", \"stripes\"]`: de nodes waar de edges van zebra naar wijzen",
            "into": "Elke node met een edge die naar zebra wijst, en dat is hier geen enkele node",
        },
        correct="right",
        why={
            "right": "Een adjacency list geeft bij elke node de lijst van de buren; in een gerichte graaf zijn dat de nodes waar de edges van de node naar wijzen. In deze les is een woordenboek zo'n graaf, met een edge van elk woord naar de woorden van de omschrijving.",
            "count": "De graad is het aantal edges, hier 2, en `len(graph[\"zebra\"])` geeft de graad. Wat geeft `graph[\"zebra\"]` zelf? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "path": "Een pad is een rij nodes die door edges verbonden zijn, en je vindt een pad door te zoeken. Wat geeft één keer opzoeken in de adjacency list? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "into": "Een adjacency list bewaart de edges die uit een node vertrekken, niet de edges die aankomen. Naar welke nodes wijzen de edges van zebra? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
        },
    )
    quick_graphs
    return (quick_graphs,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een language model leert woorden uit tekst, en elk stuk tekst legt woorden uit met nog meer woorden. Betekenen de woorden iets voor het model zelf, of alleen voor de mensen die de woorden lezen? In 1990 noemde Stevan Harnad deze vraag het symbol grounding problem. In deze les ontleed je een woordenboek als graaf. Je ziet waarom omschrijvingen alleen rondjes draaien, en hoe een paar woorden die vastzitten aan de wereld de rondjes doorbreken.

    **Een voorbeeld uit het dagelijks leven.** Zoek een woord op in een woordenboek van een taal die je niet kunt lezen. De omschrijving geeft je meer woorden die je niet kunt lezen. Zoek je ook deze woorden op, dan krijg je er nog meer bij. Hoe lang je ook doorgaat, je komt nooit verder dan woorden.
    """)
    return


@app.cell(hide_code=True)
def predict_trip():
    guess_trip = L.guess(
        "trip",
        question="Het woordenboek van de course heeft 15 woorden, en elk woord uit een omschrijving staat zelf ook als trefwoord in het woordenboek. Begin bij zebra, zoek het eerste woord van de omschrijving op, en ga zo steeds verder met het eerste woord. Waar eindigt de tocht?",
        options={
            "stop": "Bij een woord zonder omschrijving, waar de tocht kan stoppen",
            "all": "Terug bij zebra, na alle 15 woorden",
            "right": "Nergens: living en alive omschrijven elkaar, dus gaat de tocht rond",
            "thing": "Bij het meest basale woord van het woordenboek, dat zichzelf omschrijft",
        },
        reveal="**Nergens: living en alive omschrijven elkaar, dus gaat de tocht rond.** zebra, horse, animal, living, alive, living, alive, enzovoort. Elk woord heeft een omschrijving, dus kan de tocht nooit stoppen. Met 15 woorden moet de tocht wel terugkomen bij een woord dat al langskwam, en vanaf daar gaat de tocht eindeloos rond.",
    )
    guess_trip
    return (guess_trip,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het symbol grounding problem.** In "The Symbol Grounding Problem", een paper uit 1990 in het tijdschrift "Physica D", stelde Stevan Harnad deze vraag: hoe kan de betekenis van betekenisloze symbolen, bewerkt op grond van alleen een willekeurige vorm, ergens anders in vastzitten dan in andere betekenisloze symbolen? Harnad gaf twee voorbeelden. Het eerste is de Chinese kamer van Searle. Het tweede is een woordenboek: stel dat je Chinees moet leren als tweede taal, en je enige bron is een woordenboek Chinees-Chinees. Volgens Harnad wordt de tocht door het woordenboek een draaimolen: je gaat eindeloos van het ene betekenisloze symbool naar het andere, zonder ooit stil te staan bij wat iets betekent. Chinees leren als eerste taal uit zo'n woordenboek noemde Harnad zelfs onmogelijk, met de toevoeging "denk ik".

        **Het antwoord van Harnad.** Symbolen moeten volgens Harnad van onderaf vastzitten aan representaties die geen symbolen zijn: representaties die komen uit wat de zintuigen opvangen van dingen en gebeurtenissen, niet uit nog meer symbolen. Harnad stelde een hybride systeem voor, deels met symbolen en deels zonder. Zitten een paar symbolen eenmaal vast, dan doen omschrijvingen de rest. In het voorbeeld van Harnad is "zebra" = "horse" & "stripes", en omdat horse en stripes vastzitten, erft zebra de grounding van horse en stripes.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een woordenboek als graaf.** Schrijf een woordenboek als gerichte graaf, zoals in [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl): een edge loopt van elk woord naar de woorden van de omschrijving. Staat elk woord uit een omschrijving zelf ook in het woordenboek, dan kan een tocht langs de edges nooit stoppen. In een woordenboek met een beperkt aantal woorden komt de tocht dan terug bij een woord dat al langskwam: een rondje. Geziene woorden doorbreken de rondjes. Een woord kun je uit de omschrijving leren zodra elk woord van de omschrijving bekend is, en in het woordenboek van de course zijn 5 geziene woorden, één in elk rondje, genoeg voor alle 15. Het woordenboek is Engels, net als het voorbeeld van Harnad.

        **Language models.** Een language model dat alleen van tekst leerde koppelt tokens aan andere tokens. Emily Bender en Alexander Koller betoogden in 2020 dat een systeem dat alleen op vorm getraind is vooraf geen enkele manier heeft om betekenis te leren. Wil een mens of een machine een taal leren, dan moet het symbol grounding problem van Harnad volgens Bender en Koller opgelost worden. Modellen die naast tekst ook van beelden leren, en robots die in de wereld handelen, zijn voorgestelde antwoorden. Lossen zulke systemen het probleem op? Daarover is het debat nog gaande.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **symbol grounding problem** | SIM-bul GRAUN-ding PROB-lum | de vraag hoe symbolen in een systeem, zoals woorden of tokens, betekenis krijgen als het systeem symbolen alleen aan andere symbolen koppelt en nooit aan de dingen in de wereld waar de symbolen voor staan | `C.follow(C.DICTIONARY, "zebra")` |
        """),
        L.watch_out("Harnad vraagt naar betekenis voor het systeem zelf. Vinden mensen de uitvoer betekenisvol, dan telt dat niet mee: de betekenis parasiteert dan, in de woorden van Harnad, op de betekenissen in ons hoofd."),
        L.watch_out("Grounding gaat in deze les over betekenis. Visual grounding in computer vision, het deel van een beeld vinden dat een zin noemt, is een technische taak met een verwante naam."),
        L.watch_out("Het woordenboek van de course is voor deze les bedacht: 15 woorden, elk omschreven met een of twee andere. Een echt woordenboek heeft vele duizenden woorden en langere omschrijvingen. Krijgt in een woordenboek elk gebruikt woord een eigen trefwoord, dan lopen de tochten op dezelfde manier rond."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zoek uit waar de betekenis van de woorden van een woordenboek vandaan kan komen:

    1. Schrijf het woordenboek als gerichte graaf: een edge van elk woord naar de woorden van de omschrijving.
    2. Volg de edges vanaf een woord, steeds de eerste, tot je terugkomt bij een woord dat al langskwam: een rondje.
    3. Markeer een paar woorden als gezien: vast aan iets buiten het woordenboek.
    4. Ga steeds opnieuw door het woordenboek en leer elk woord waarvan alle woorden van de omschrijving bekend zijn, tot er niets meer verandert.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.DICTIONARY` is het woordenboek van de course als adjacency list: elk woord met de lijst van de woorden uit de omschrijving. `C.GROUNDED` bevat vijf woorden die gezien zijn, één in elk rondje. Voer de cel uit.
    """)
    return


@app.cell
def example_dictionary():
    print(C.DICTIONARY["zebra"])
    print(C.DICTIONARY["horse"])
    print(len(C.DICTIONARY), C.GROUNDED)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    zebra wijst naar horse en stripes, en horse naar animal en big. Elk woord in deze lijsten staat zelf ook tussen de 15. In oefening 1 volg je het eerste woord van elke omschrijving; in oefening 2 leer je woorden vanuit de geziene woorden.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_follow():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Rondjes draaien

        `follow(dictionary, word)` maakt de tocht door een woordenboek vanaf `word`. `path` begint als lege lijst. Zolang `word not in path` klopt, voegt de loop `word` toe met `path.append(word)` en gaat de loop door naar het volgende woord. Aan het eind is `path + [word]` de tocht, met als laatste item het woord waar de tocht terugkomt. Vervang de `...` door het eerste woord van de omschrijving van `word`.

        De check roept `follow({"big": ["large"], "large": ["great", "big"], "great": ["big", "large"]}, "big")` aan, wat `["big", "large", "great", "big"]` moet geven, en `follow({"zebra": ["horse", "stripes"], "horse": ["animal"], "stripes": ["lines"], "animal": ["horse"], "lines": ["stripes"]}, "zebra")`, wat `["zebra", "horse", "animal", "horse"]` moet geven. Daarna andere woordenboeken. De afbeelding toont je tochten vanaf zebra, stripes en night in het woordenboek van de course.
        """),
        L.task("Neem het eerste woord van de omschrijving van `word`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_follow():
    box_follow = L.code_box("follow", lines=7)
    box_follow
    return (box_follow,)


@app.cell(hide_code=True)
def check_follow(box_follow):
    result_follow = L.check("follow", box_follow.value)
    result_follow
    return (result_follow,)


@app.cell(hide_code=True)
def hints_follow():
    L.hints(
        "follow",
        [
            "`word` is het woord waar je bent, en `dictionary[word]` is de lijst van de woorden uit de omschrijving. Welk item van een lijst geeft index `0`?",
            "Werk het eerste geval met de hand uit: de omschrijving van big is `[\"large\"]`, en de omschrijving van large is `[\"great\", \"big\"]`. Welk woord komt in de tocht na large?",
            "`        word = ___`",
        ],
        why="`dictionary[word][0]` is het eerste woord van de omschrijving. Vanaf zebra gaat de tocht van de course langs zebra, horse, animal, living en alive, en terug naar living. Elk woord heeft een eigen trefwoord, dus stopt de tocht nooit, en met 15 woorden moet de tocht terugkomen bij een woord dat al langskwam.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_learnable():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Woorden vast aan wat je ziet

        `learnable(dictionary, grounded)` geeft elk woord dat je kunt kennen als je de woorden in `grounded` gezien hebt in plaats van opgezocht. `known` begint als `set(grounded)`. De buitenste loop `for _ in range(len(dictionary))` gaat zo vaak door het woordenboek als er woorden in staan: genoeg voor elke keten van omschrijvingen. Voor elk `word` telt `count` hoeveel woorden `part` uit de omschrijving `dictionary[word]` in `known` staan, en `known.add(word)` voegt een woord toe. Aan het eind geeft `sorted(known)` de woorden in alfabetische volgorde. Vervang de `...` door de voorwaarde om `word` te leren: elk woord van de omschrijving is bekend.

        De check roept `learnable({"zebra": ["horse", "stripes"], "horse": ["animal", "big"]}, ["animal", "big", "stripes"])` aan, wat `["animal", "big", "horse", "stripes", "zebra"]` moet geven, en `learnable({"zebra": ["horse", "stripes"], "horse": ["animal", "big"], "big": ["large"]}, ["stripes", "animal"])`, wat `["animal", "stripes"]` moet geven: horse heeft big nodig, big heeft large nodig, en large heeft niemand gezien. Daarna andere woordenboeken. De afbeelding toont wat je functie leert in het woordenboek van de course, vanuit drie groepen geziene woorden.
        """),
        L.task("Leer `word` als elk woord van de omschrijving bekend is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learnable():
    box_learnable = L.code_box("learnable", lines=12)
    box_learnable
    return (box_learnable,)


@app.cell(hide_code=True)
def check_learnable(box_learnable):
    result_learnable = L.check("learnable", box_learnable.value)
    result_learnable
    return (result_learnable,)


@app.cell(hide_code=True)
def hints_learnable():
    L.hints(
        "learnable",
        [
            "`count` is het aantal woorden van `dictionary[word]` dat in `known` staat, en `len` geeft de lengte van een lijst. Wat schrijf je na `if`, zodat de voorwaarde klopt als elk woord van de omschrijving van `word` bekend is?",
            "Werk zebra uit in het eerste geval: de omschrijving heeft 2 woorden. Hoe groot moet `count` zijn voordat je zebra mag toevoegen?",
            "`            if ___:`",
        ],
        why="`count == len(dictionary[word])` klopt als er geen woord van de omschrijving ontbreekt. In het woordenboek van de course zijn 5 geziene woorden genoeg voor alle 15: alive, object, large, marks en night. Met 4 woorden lukt het nooit, want elk van de 5 rondjes heeft een eigen gezien woord nodig.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_text_only():
    mo.md(r"""
    ### Oefening 3. Alleen tekst

    Je functies laten twee dingen zien: omschrijvingen alleen draaien rond, en een paar geziene woorden maken de rest vast. Een language model dat alleen van tekst leerde heeft helemaal geen geziene woorden.
    """)
    return


@app.cell(hide_code=True)
def choice_text_only_cell():
    choice_text_only = L.choice(
        "text-only",
        question="Een language model leert alleen van tekst: welke tokens op welke volgen. Wat vraagt het symbol grounding problem over zo'n model?",
        options={
            "right": "Hoe de tokens iets kunnen betekenen, als het model tokens alleen aan andere tokens koppelt",
            "speed": "Of het model snel genoeg antwoordt om een chat van vijf minuten te doorstaan",
            "numbers": "Of de tokens als getallen of als letters zijn opgeslagen",
            "size": "Niets, want Harnad liet zien dat een grote genoeg tekst vanzelf elk symbool in de tekst vastmaakt",
        },
        correct="right",
        why={
            "right": "Harnad vraagt hoe symbolen betekenis krijgen als symbolen alleen naar andere symbolen verwijzen. Een model dat alleen van tekst leerde zit precies in deze positie; volgens Bender en Koller heeft zo'n systeem vooraf geen enkele manier om betekenis te leren, en modellen die ook van beelden leren, of robots die handelen, zijn voorgestelde antwoorden.",
            "speed": "Dat is een vraag voor de Turingtest, over gedrag. Harnad vraagt iets anders: waar halen de symbolen de betekenis vandaan?",
            "numbers": "Letters en getallen zijn allebei symbolen met een willekeurige vorm. Maakt een andere manier van opslaan een token vast aan iets in de wereld?",
            "size": "Het woordenboek van Harnad is helemaal tekst, en juist dat woordenboek is de draaimolen. Voegt meer tekst iets toe wat geen symbool is?",
        },
    )
    choice_text_only
    return (choice_text_only,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl) betoogde Searle dat regels voor symbolen geen betekenis geven; Harnad gebruikte de kamer als een van twee voorbeelden van het symbol grounding problem. In [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl) bewaarde je grafen als adjacency list; hier was een woordenboek zo'n graaf, en de rondjes waren de draaimolen. In *Het frame problem* bekijk je een ander oud probleem voor AI met symbolen: hoe een systeem weet wat een handeling niet verandert.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_text_only, result_follow, result_learnable):
    L.wrap_up(result_follow, result_learnable, choice_text_only)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
