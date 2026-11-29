# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-golden-years. Route: course/route/lessen/mens.yaml. Checks, de blokkenwerelden en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-golden-years", "nl")
    C = L.checks   # de blokkenwerelden, de regels en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Cybernetica: feedback voordat er AI was](/course/open/hist-cybernetics?lang=nl) en [Dictionaries](/course/open/py-dicts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_feedback():
    quick_feedback = L.choice(
        "quick-feedback",
        question="Een kachel voegt bij elke stap de helft van het gat tot het doel toe. Een oude thermostaat zet de kachel aan zodra de kamer te koud is. Welke van de twee is negatieve feedback?",
        options={
            "first": "Alleen de kachel met de helft van het gat, omdat de correctie afhangt van hoe groot het gat is",
            "second": "Alleen de oude thermostaat, omdat de thermostaat aan en uit gaat",
            "right": "Allebei: elk van de twee werkt tegen het gat tussen de kamer en het doel in",
            "neither": "Geen van beide: negatieve feedback zou de kamer kouder maken",
        },
        correct="right",
        why={
            "right": "Allebei sturen tegen het gat in: de ene met een hoeveelheid die afhangt van het gat, de andere steeds met dezelfde hoeveelheid. In deze les sturen programma's niet bij met feedback: programma's volgen regels die mensen hebben opgeschreven.",
            "first": "De oude thermostaat stuurt ook bij, steeds met dezelfde hoeveelheid. Werkt de correctie van de thermostaat tegen het gat in, of juist mee? Zie [Cybernetica: feedback voordat er AI was](/course/open/hist-cybernetics?lang=nl).",
            "second": "Ook de kachel met de helft van het gat maakt het gat bij elke stap kleiner. Welke kant gaat de correctie van de kachel op? Zie [Cybernetica: feedback voordat er AI was](/course/open/hist-cybernetics?lang=nl).",
            "neither": "Negatief zegt welke kant de correctie op werkt: tegen het gat in, niet naar de kou. Wat doen beide apparaten als de kamer te koud is? Zie [Cybernetica: feedback voordat er AI was](/course/open/hist-cybernetics?lang=nl).",
        },
    )
    quick_feedback
    return (quick_feedback,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question="Wat laat dit programma zien?\n\n```python\non = {\"A\": \"table\", \"B\": \"A\"}\non[\"B\"] = \"table\"\non[\"C\"] = \"B\"\nprint(len(on), on[\"B\"])\n```",
        options={
            "two": "`2 A`: een dictionary verandert niet meer na het maken",
            "same": "`3 A`: er komt een nieuwe key bij, en een key die al bestaat houdt de eerste waarde",
            "right": "`3 table`: `\"B\"` krijgt een nieuwe waarde, en `\"C\"` komt erbij",
            "error": "Een fout: `\"C\"` is nog geen key van `on`, dus kan er niets onder `\"C\"` worden bewaard",
        },
        correct="right",
        why={
            "right": "`on[\"B\"] = \"table\"` vervangt de waarde van een key die al bestaat, en `on[\"C\"] = \"B\"` voegt een nieuwe key toe. In deze les verplaatst één zo'n regel een blok.",
            "two": "Een regel met vierkante haken en `=` verandert de dictionary. Hoeveel keys heeft `on` na de twee regels? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
            "same": "Een key die al bestaat een nieuwe waarde geven vervangt de oude waarde. Wat is `on[\"B\"]` na de tweede regel? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
            "error": "Een nieuwe key een waarde geven voegt de key toe; alleen het lezen van een key die ontbreekt geeft een fout. Wordt `on[\"C\"]` hier gelezen of gezet? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In de jaren na 1956 waren AI-onderzoekers vol vertrouwen. De programma's leverden bewijzen in de meetkunde van de middelbare school, rekenden integralen uit en voerden een gesprek over blokken op een tafel, en veel onderzoekers verwachtten dat slimmere programma's alleen nog een kwestie van tijd waren. Die programma's volgden regels voor symbolen, en werkten het best in een kleine wereld met weinig dingen erin. Die jaren bepalen nog steeds hoe mensen over AI praten: een programma dat schittert in een demonstratie en struikelt in de echte wereld. In deze les bouw je zelf zo'n kleine wereld: blokken op een tafel, bijgehouden in een dictionary, met regels die weigeren wat niet kan.

    **Een voorbeeld uit het dagelijks leven.** Een partij schaak heeft een kleine wereld: 64 velden, 32 stukken en regels die op één bladzijde passen. Een wandeling naar de winkel heeft zo'n wereld niet: auto's, honden, plassen, een vriend die je roept, een weg die opeens dicht is. Voor welke van de twee schrijf je liever de regels?
    """)
    return


@app.cell(hide_code=True)
def predict_pyramids():
    guess_pyramids = L.guess(
        "pyramids",
        question="SHRDLU, een programma van rond 1970, verplaatste blokken en piramides in een wereld op een scherm, en praatte daarover in het Engels. Iemand vroeg: *CAN A PYRAMID SUPPORT A PYRAMID?* (kan een piramide een piramide dragen?). SHRDLU antwoordde: *I DON'T KNOW.* (dat weet ik niet). Daarna typte de persoon: *STACK UP TWO PYRAMIDS.* (zet twee piramides op elkaar). Wat deed SHRDLU?",
        options={
            "ok": "Het zette twee piramides op elkaar en zei dat het klaar was",
            "right": "Het probeerde het, faalde, en zei dat het niet kon",
            "ask": "Het vroeg welke twee piramides er bedoeld werden",
            "know": "Het zei opnieuw dat het dat niet wist, zonder het te proberen, omdat het geen regel had over piramides op piramides",
        },
        reveal="**Het probeerde het, faalde, en zei dat het niet kon:** *I CAN'T.* SHRDLU wist het antwoord op de vraag niet, maar kon het in de eigen wereld proberen en zien wat er gebeurde. Dat is de kracht van zo'n kleine wereld: een programma kan elk blok en elke regel erin kennen. In deze les bouw je zelf zo'n wereld.",
    )
    guess_pyramids
    return (guess_pyramids,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Programma's die leken te denken.** In [Cybernetica: feedback voordat er AI was](/course/open/hist-cybernetics?lang=nl) zag je dat AI na 1956 een andere weg insloeg, met regels en symbolen. De jaren van 1956 tot 1974 heten vaak de gouden jaren van AI. In 1959 bouwde Herbert Gelernter een programma dat bewijzen leverde in de meetkunde van de middelbare school; in 1961 rekende SAINT van James Slagle integralen uit. Zulke programma's werken met symbolen: tekens zoals `x`, `+` of `ON` die voor iets staan, gecombineerd met regels die mensen hebben opgeschreven. Het meeste geld kwam van DARPA, het onderzoeksbureau van het Amerikaanse ministerie van Defensie: Project MAC van het MIT, gestart in 1963, kreeg twee miljoen dollar.

        **Lisp.** Voor programma's met symbolen begon John McCarthy in 1958 op het MIT met een nieuwe programmeertaal: **Lisp**, naar *List Processor*, en toen geschreven als LISP. In Lisp is alles een lijst tussen haakjes: `(PLUS 2 3)` is een lijst van drie symbolen, en tegelijk de opdracht om 2 en 3 op te tellen. Een programma is zelf een lijst, dus kan een Lisp-programma andere programma's net zo makkelijk maken en veranderen als data. McCarthy beschreef de taal in 1960, in *Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I*. De programmeur Steve Russell zag dat één functie uit de publicatie, `eval`, Lisp-programma's kon uitvoeren, en schreef `eval` met de hand uit voor de IBM 704-computer. Tientallen jaren was Lisp de belangrijkste taal van het AI-onderzoek.

        **Microwerelden.** De echte wereld bleek veel te groot voor regels die met de hand zijn geschreven. In 1970 stelden Marvin Minsky en Seymour Papert van het MIT voor om in **microwerelden** te werken: kleine, bedachte werelden met alleen een paar soorten dingen en een paar regels, waarin een programma alles kan weten. De hoop was dat een programma dat een kleine wereld helemaal begrijpt, later kon uitgroeien tot een programma dat meer begrijpt.

        **SHRDLU.** De bekendste microwereld was de **blokkenwereld**: blokken, piramides en een doos op een tafel, om met een programma te stapelen en te verplaatsen. Van 1968 tot 1970 schreef Terry Winograd SHRDLU op het MIT, in Lisp en Micro Planner. Iemand typte Engels, en SHRDLU verplaatste de blokken in een wereld op een scherm, beantwoordde vragen en zei wat het niet kon. Het gesprek begon zo:

        > Persoon: *Pick up a big red block.* (pak een groot rood blok op)<br>
        > SHRDLU: *OK.*

        Later vroeg de persoon *Can a pyramid be supported by a block?* (kan een piramide door een blok gedragen worden?), en SHRDLU antwoordde *YES.* De vreemde naam komt van ETAOIN SHRDLU, de volgorde van de lettertoetsen op een Linotype, een zetmachine voor kranten, naar hoe vaak elke letter in het Engels voorkomt. In de afbeelding hieronder is een blokkenwereld een dictionary in Python: per blok waar het op staat.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de kleine wereld verborg.** In een microwereld kent een programma elk blok en elke regel. De wereld daarbuiten heeft zo'n rand niet: er zijn altijd meer dingen, meer uitzonderingen en meer manieren waarop een zin bedoeld kan zijn, en het aantal mogelijkheden om na te gaan groeit razendsnel als een probleem groter wordt. Programma's die in een microwereld schitterden, groeiden niet uit tot programma's voor de echte wereld. Toen de grote beloften niet uitkwamen, droogde het geld op, en tegen 1974 waren de gouden jaren voorbij: de eerste AI-winter begon, al zijn historici het er niet over eens hoe streng de winter was.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **Lisp** | | een programmeertaal uit 1958 van John McCarthy, opgebouwd rond lijsten en symbolen; tientallen jaren de belangrijkste taal van het AI-onderzoek | |
        | **microwereld** | | een kleine, bedachte wereld met alleen een paar soorten dingen en een paar regels, waarin een programma alles kan weten | |
        | **blokkenwereld** | | een microwereld van blokken op een tafel, om met een programma te stapelen en te verplaatsen | `world` |
        """),
        L.watch_out("SHRDLU leek Engels te begrijpen, en toch begreep het programma alleen zinnen over de eigen blokken. Toen de persoon een woord van buiten de wereld van SHRDLU gebruikte, antwoordde het programma: `SORRY, I DON'T KNOW THE WORD \"STEEPLE\".` (sorry, ik ken het woord *steeple* niet). Het begrip hield op waar de microwereld ophield."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een kleine wereld met regels bouwen in Python:

    1. Schrijf de wereld als dictionary: per blok waar het op staat, een ander blok of `"table"`.
    2. Lees de wereld uit de dictionary: `world["C"]` zegt waar `C` op staat.
    3. Wil je weten of er iets op een blok staat, ga dan de dictionary langs en vergelijk elke waarde met dat blok.
    4. Controleer voor een zet de regels: het blok moet vrij zijn, en het doel ook, tenzij het doel de tafel is.
    5. Pas daarna verander je de wereld: één regel met `=` verplaatst een blok.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel houdt de wereld van de afbeelding bij in de dictionary `world`. De loop gaat de blokken langs en verzamelt de blokken die op de tafel staan in `on_table`. Daarna zet één regel `C` op `B`, en de cel print de wereld opnieuw. Voer de cel uit.
    """)
    return


@app.cell
def example_blocks():
    world = {"A": "table", "B": "table", "C": "A"}
    on_table = []
    for block in world:
        if world[block] == "table":
            on_table.append(block)
    print(on_table)
    world["C"] = "B"
    print(world)
    return on_table, world


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De blokken op de tafel zijn `['A', 'B']`. Daarna verplaatst `world["C"] = "B"` blok `C` van `A` naar `B`, en de dictionary zegt `{'A': 'table', 'B': 'table', 'C': 'B'}`. Niets in de cel controleerde of de zet mocht: Python zet `C` net zo goed op een blok waar al iets op staat. In oefening 1 en 2 schrijf je de regels die de wereld van SHRDLU bewaakte.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_clear():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Staat er iets op?

        Een blok is vrij als er niets op staat: alleen een vrij blok kan worden opgepakt. `is_clear(world, block)` gaat de blokken van `world` langs met `for other in world:`, en geeft `False` terug zodra de loop een blok `other` vindt dat op `block` staat. Vindt de loop er geen, dan geeft de functie `True` terug. Vervang de `...` door de test.

        De check roept `is_clear({"A": "table", "B": "table", "C": "A"}, "A")` aan, de wereld van het uitgewerkte voorbeeld, waarin `C` op `A` staat, dus is het antwoord `False`. Met `"C"` in plaats van `"A"` moet het `True` geven. Daarna een toren van drie blokken, en andere werelden.
        """),
        L.task("Schrijf de test: staat blok `other` op `block`?"),
    ])
    return


@app.cell(hide_code=True)
def exercise_clear():
    box_clear = L.code_box("clear", lines=6)
    box_clear
    return (box_clear,)


@app.cell(hide_code=True)
def check_clear(box_clear):
    result_clear = L.check("clear", box_clear.value)
    result_clear
    return (result_clear,)


@app.cell(hide_code=True)
def hints_clear():
    L.hints(
        "clear",
        [
            "De dictionary zegt waar elk blok op staat: je zoekt het op met het blok als key, zoals `world[\"C\"]` de waarde `\"A\"` geeft. Vergelijk waar `other` op staat met `block`.",
            "In de wereld van het uitgewerkte voorbeeld staat `C` op `A`. Is de loop bij `\"C\"` en is `block` gelijk aan `\"A\"`, dan is de waarde bij de key `\"C\"` ook `\"A\"`: hetzelfde als `block`. De test vergelijkt dus een waarde met `block`, met `==`.",
            "`        if ___ == block:`",
        ],
        why="`if world[other] == block:` zoekt op waar `other` op staat, en vergelijkt dat met `block`. De functie stopt met `False` bij het eerste blok bovenop `block`; pas na de hele loop komt de functie bij `return True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_put():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Mag deze zet?

        SHRDLU weigerde wat de wereld niet toestond. `can_put(world, block, target)` zegt of `block` op `target` mag: een ander blok, of `"table"`. De eerste test staat er al: een blok kan niet op zichzelf, en een blok waar iets op staat kan niet worden opgepakt, dus geeft de functie dan `False` terug. De functie mag `is_clear` gebruiken, de eigen versie van de course van je functie uit oefening 1. Vervang de `...` door het laatste antwoord: de tafel heeft altijd plaats, en een ander blok alleen als het vrij is.

        De check roept `can_put({"A": "table", "B": "table", "C": "A"}, "C", "table")` aan: `C` op de tafel, en dat mag. Daarna `C` op `B`, wat ook mag, en `B` op `A`, wat niet mag, omdat `C` op `A` staat. Dan andere zetten, in andere werelden.
        """),
        L.task("Geef `True` terug als `target` de tafel is, of een blok waar niets op staat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_put():
    box_put = L.code_box("put", lines=5)
    box_put
    return (box_put,)


@app.cell(hide_code=True)
def check_put(box_put):
    result_put = L.check("put", box_put.value)
    result_put
    return (result_put,)


@app.cell(hide_code=True)
def hints_put():
    L.hints(
        "put",
        [
            "Het antwoord heeft twee delen, verbonden met `or`: `target == \"table\"` voor de tafel, want de tafel heeft altijd plaats, en een test voor een blok als `target`.",
            "Voor een blok als doel is de vraag dezelfde als in oefening 1: staat er iets op? `is_clear` beantwoordt dat, met de wereld en het blok waar de functie naar moet kijken.",
            "`    return target == \"table\" or ___`",
        ],
        why="`return target == \"table\" or is_clear(world, target)` is `True` voor de tafel, en voor een blok alleen als er niets op staat. In de wereld van de les wordt `B` op `A` geweigerd: `is_clear(world, \"A\")` is `False`, omdat `C` op `A` staat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_small():
    mo.md(r"""
    ### Oefening 3. Waarom het zo slim leek

    Een kleine wereld, en een grote indruk.
    """)
    return


@app.cell(hide_code=True)
def choice_small_cell():
    choice_small = L.choice(
        "small",
        question="SHRDLU beantwoordde vragen over de eigen blokken zo goed dat het programma Engels leek te begrijpen. Waarom leek SHRDLU zo slim in de blokkenwereld?",
        options={
            "camera": "Met een camera en een robotarm kon het echte blokken zien en aanraken",
            "right": "De wereld was klein en helemaal bekend, dus konden regels met de hand bijna alles dekken wat je erover kon zeggen",
            "learned": "Het had miljoenen Engelse zinnen over blokken en dozen gelezen, en daaruit geleerd hoe mensen praten over de dingen om zich heen",
            "fast": "De computers van 1970 waren snel genoeg om elke zin in het Engels te proberen",
        },
        correct="right",
        why={
            "right": "In een microwereld kan een programma elk ding en elke regel kennen, dus komen regels met de hand ver. Daarbuiten zijn er altijd meer dingen en meer manieren om iets te zeggen, en raakten de regels op.",
            "camera": "De blokken van SHRDLU bestonden alleen in de computer, op een scherm. Waardoor kon het programma alles over de eigen wereld weten?",
            "learned": "SHRDLU leerde niets van voorbeelden: Winograd schreef de regels met de hand. Waar kwam de kennis over blokken dan vandaan?",
            "fast": "Er is geen eind aan de zinnen die je in het Engels kunt maken. Kan een computer elke zin proberen?",
        },
    )
    choice_small
    return (choice_small,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Cybernetica: feedback voordat er AI was](/course/open/hist-cybernetics?lang=nl) stuurden machines zichzelf bij met feedback; in deze les volgden programma's regels voor symbolen, in een wereld die klein genoeg was om met regels te dekken. Met wat je leerde in [Dictionaries](/course/open/py-dicts?lang=nl) hield je een blokkenwereld bij, en schreef je twee van de regels: welke blokken vrij zijn, en welke zetten mogen. In de volgende les, *Expertsystemen en de bloeitijd van de jaren tachtig*, verlaten de regels de microwereld en gaan aan het werk: programma's die de kennis van een specialist opslaan als als-danregels.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_small, result_clear, result_put):
    L.wrap_up(result_clear, result_put, choice_small)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
