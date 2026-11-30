# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-4e-cognition. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-4e-cognition", "nl")
    C = L.checks   # the made-up day of Inga and Otto, the made-up walkers, recall and cost, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Theory of mind: wat anderen geloven en willen](/course/open/cog-theory-of-mind?lang=nl) en [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pen():
    quick_pen = L.choice(
        "quick-pen",
        question="Sam legt een pen in een la en gaat de kamer uit. Kim legt de pen in een tas terwijl Sam weg is. Waar zoekt Sam eerst naar de pen?",
        options={
            "bag": "In de tas",
            "right": "In de la, waar Sam de pen het laatst zag",
            "any": "Overal, want Sam gelooft niets over de pen",
            "truth": "In de tas, want daar ligt de pen nu en een overtuiging volgt de werkelijkheid",
        },
        correct="right",
        why={
            "right": "Goed: Sam zag de verplaatsing niet, dus bleef de overtuiging van Sam achter. In deze les zie je een overtuiging buiten het hoofd, in een notitieboekje.",
            "bag": "De pen ligt in de tas, maar Sam zag de pen daar niet heen gaan. Wat gelooft Sam nog steeds? Zie [Theory of mind: wat anderen geloven en willen](/course/open/cog-theory-of-mind?lang=nl).",
            "any": "Sam zag de pen in de la gaan, dus gelooft Sam wel iets over de pen. Waar zag Sam de pen het laatst? Zie [Theory of mind: wat anderen geloven en willen](/course/open/cog-theory-of-mind?lang=nl).",
            "truth": "Een overtuiging volgt wat iemand zag, niet de werkelijkheid: daar draait de false-belief task juist om. Wat zag Sam? Zie [Theory of mind: wat anderen geloven en willen](/course/open/cog-theory-of-mind?lang=nl).",
        },
    )
    quick_pen
    return (quick_pen,)


@app.cell(hide_code=True)
def quick_check_note():
    quick_note = L.choice(
        "quick-note",
        question="Een briefje op je koelkast zegt wanneer de tandarts je verwacht, zodat je het niet hoeft te onthouden. Welke opvatting legt de nadruk op zulke hulp van de wereld rond wie denkt?",
        options={
            "symbolic": "Symbolische AI",
            "body": "Embodied cognition, want je eigen hand schreef het briefje en het lichaam hoort bij het denken",
            "right": "Situated cognition",
            "expert": "Het stadium van de expert",
        },
        correct="right",
        why={
            "right": "Goed: situated cognition voegt de wereld rond wie denkt toe, zoals een briefje dat een deel van het onthouden doet. In deze les gaan Clark en Chalmers een stap verder.",
            "symbolic": "Symbolische AI zet de feiten in het systeem, als symbolen en regels; het briefje zit buiten je. Welke opvatting legt de nadruk op de wereld rond wie denkt? Zie [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).",
            "body": "Embodied cognition legt de nadruk op het lichaam, zoals wanneer gebaren ons helpen taal te verwerken; hier komt de hulp van het briefje op de koelkast. Welke opvatting legt de nadruk op de wereld rond wie denkt? Zie [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).",
            "expert": "Het stadium van de expert gaat over vaardigheid zonder regels, niet over briefjes. Welke opvatting legt de nadruk op de wereld rond wie denkt? Zie [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).",
        },
    )
    quick_note
    return (quick_note,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Waar gebeurt je denken? Het gewone antwoord is: in je hoofd. Maar je telt op je vingers, houdt een boodschappenlijst bij en vindt je weg met een kaart, en een lopende robot kan veel minder energie gebruiken als de benen vanzelf zwaaien. In deze les zie je 4E-cognitie, de opvatting dat denken embodied, embedded, enacted en extended is; de extended mind van Clark en Chalmers, met het notitieboekje van Otto; en morphological computation, met een loopmachine zonder motor die een helling af loopt. Met Python schrijf je hoe Otto antwoordt uit een notitieboekje, en bereken je de cost of transport: deze maat laat zien hoeveel een lichaam kan besparen.

    **Een voorbeeld uit het dagelijks leven.** Vraag iemand naar de datum van een verjaardag. Het antwoord kan uit het geheugen komen, of een moment later uit de agenda op een telefoon. Hoe dan ook krijg je de datum: maakt het uit waar de datum bewaard was?
    """)
    return


@app.cell(hide_code=True)
def predict_walker():
    guess_walker = L.guess(
        "walker",
        question="Boven aan een flauwe helling staat een loopmachine met twee benen, zonder motor, zonder sensoren en zonder computer. Je geeft de machine een klein duwtje. Wat gebeurt er? Antwoord voordat je verder leest.",
        options={
            "right": "De machine loopt de helling af, stap voor stap",
            "falls": "De machine valt meteen om",
            "slides": "De machine glijdt naar beneden zonder een stap te zetten",
            "stands": "De machine blijft staan, want zonder computer beslist niets wanneer een been moet zwaaien",
        },
        reveal="**De machine loopt de helling af.** Volgens de Engelstalige Wikipedia liet McGeer zien dat een mensachtig frame zonder spieren of motoren vanzelf een helling af kan lopen. Zulke loopmachines gebruikten alleen de zwaartekracht en het natuurlijke zwaaien van de ledematen om naar beneden te lopen. Geen computer beslist wanneer een been zwaait: de vorm van de benen en de zwaartekracht doen dat.",
    )
    guess_walker
    return (guess_walker,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **4E-cognitie.** Volgens de MIT Open Encyclopedia of Cognitive Science is 4E-cognitie het idee dat cognitie embodied, embedded, enacted en extended is. Samen zetten deze opvattingen vraagtekens bij het traditionele beeld van de geest als iets wat alleen in het brein gebeurt (Engelstalige Wikipedia). Een voor een, met dezelfde Wikipedia-pagina:

        - **Embodied**: de geest is onlosmakelijk verbonden met een groter fysiek en biologisch lichaam. Je kwam embodied cognition tegen in [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).
        - **Embedded**: denken werkt binnen de grenzen van de omgeving en de natuurwetten, dicht bij de situated cognition uit dezelfde les.
        - **Enacted**: Wikipedia noemt het enactive: zonder dynamische processen, handelingen waarop iets terugkomt, zou de geest niets uitrichten.
        - **Extended**: de geest wordt aangevuld en zelfs versterkt door de wereld buiten het hoofd.

        Volgens de encyclopedie komt het label van academische bijeenkomsten in 2006 en 2007.

        **De extended mind.** In 1998 vroegen de filosofen Andy Clark en David Chalmers in het tijdschrift *Analysis* waar de geest ophoudt en de rest van de wereld begint. Het gedachte-experiment van de twee heeft twee personen. Inga haalt een feit uit het geheugen; Otto zoekt hetzelfde feit op in een notitieboekje. De claim: het notitieboekje speelt voor Otto dezelfde rol als het geheugen voor Inga, en de informatie in het notitieboekje werkt net als een gewone overtuiging waar je op dit moment niet aan denkt. De toets, kort gezegd: doet een deel van de wereld een taak waarvan we zonder aarzelen zouden zeggen dat de taak bij het denken hoort als de taak in het hoofd gebeurde, dan hoort dat deel van de wereld bij het denkproces. De samenvatting van Clark en Chalmers: cognitieve processen zitten niet (allemaal) in het hoofd. In Oefening 1 schrijf je hoe Otto antwoordt.

        **Deel of hulp?** De encyclopedie houdt twee claims uit elkaar: denken is embedded als het van de wereld afhangt als oorzaak, en extended als de wereld er een deel van is. Makkelijk te aanvaarden is dat het notitieboekje van Otto helpt; het debat gaat over de vraag of het notitieboekje een deel van het geheugen van Otto is. In Oefening 3 plaats je Clark en Chalmers in dit debat.

        **Morphological computation.** Loopmachines op de zwaai van de eigen benen gaan terug op Tad McGeer, eind jaren tachtig. Volgens de Engelstalige Wikipedia liet McGeer zien dat een mensachtig frame zonder spieren of motoren een helling af kan lopen. Op zo'n loopmachine zitten, in de woorden van de onderzoekers Matej Hoffmann en Rolf Pfeifer, geen motoren, geen sensoren en geen microprocessor. Hoffmann en Pfeifer spreken van morphological computation als vorm en materiaal een deel van het werk overnemen dat normaal aan het brein wordt toegeschreven: de vorm van de benen en de zwaartekracht doen wat anders een besturing zou uitrekenen. Wikipedia zegt het zo: morphological computation is het vermogen van het mechanische systeem om besturingstaken uit te voeren.

        **De cost of transport.** Hoeveel bespaart het lichaam? De specific cost of transport is de benodigde energie om een last een afstand te dragen, per newton zwaartekracht en per meter (Tucker, 1975, op de Engelstalige Wikipedia): de energie gedeeld door de zwaartekracht en door de afstand, een getal zonder eenheid. Passieve loopmachines zoals de Cornell Efficient Biped hebben dezelfde cost of transport als mensen: 0,20. De biped ASIMO van Honda benut de passieve dynamiek van de eigen ledematen niet en heeft een cost of transport van 3,23. Voor dezelfde massa en afstand gebruikt ASIMO ongeveer 16 keer zoveel energie. In Oefening 2 bereken je de cost of transport.

        **En AI?** Traditionele robots gebruiken volgens Wikipedia energie om met motoren elke beweging aan te sturen; een lichaam dat een deel van het werk doet, heeft minder besturing nodig, en volgens Hoffmann en Pfeifer zijn zulke eigenschappen te benutten voor stabiliteit en een zuinig energieverbruik. De extended mind roept een vraag op dichter bij huis: als je iets opzoekt op je telefoon, of een chatassistent met aantekeningen over je eerdere vragen gebruikt, hoort dat dan bij je geest? Voor Clark en Chalmers telt de rol van de informatie, niet de plek waar de informatie bewaard wordt.

        De afbeelding toont het notitieboekje, de loopmachine en de kosten:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Links: het geheugen van Inga en het notitieboekje van Otto geven hetzelfde antwoord. Midden: een loopmachine zonder motor op een helling, met één been op de grond en één been dat naar voren zwaait. Rechts: de gepubliceerde cost of transport van mensen, de Cornell Efficient Biped en ASIMO.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **4E-cognitie** | VIER-EE-kog-NIE-tsie | de opvatting dat denken embodied, embedded, enacted en extended is: het hangt af van het lichaam, van de omgeving en van handelen in de wereld, en kan zelfs dingen buiten het hoofd omvatten | — |
        | **extended mind** | ik-STEN-did MAJND | de claim van Clark en Chalmers (1998) dat dingen buiten het hoofd, zoals een notitieboekje, deel van de geest kunnen zijn als deze dingen dezelfde rol spelen als het geheugen of ander denken in het hoofd | `recall(topic, head, notebook)` |
        | **morphological computation** | mor-fe-LO-dzji-kel kom-pjoe-TEE-sjun | rekenwerk door de vorm en het materiaal van een lichaam in plaats van door een brein of een besturing, zoals een loopmachine zonder motor op een helling, met alleen de zwaartekracht en de zwaai van de benen | `cost(energy, mass, distance)` |
        """),
        L.watch_out("`recall` modelleert alleen het opzoeken: een echt notitieboekje kan kwijtraken, verouderd zijn of moeilijk te lezen zijn. Het debat hierboven gaat over de vraag of het notitieboekje als geheugen telt; code beslist dat niet."),
        L.watch_out("De lopers in de afbeelding van `cost` zijn verzonnen: de energieën zijn zo gekozen dat de gepubliceerde waarden uitkomen, en deze waarden komen uit metingen aan echte loopmachines."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo beantwoordt Otto, of Inga, een vraag over een onderwerp:

    1. Kijk eerst in het hoofd: staat het onderwerp daar, dan is dat het antwoord.
    2. Lees anders het notitieboekje van boven naar beneden, regel voor regel.
    3. Stop bij de eerste regel over het onderwerp: het feit op deze regel is het antwoord.
    4. Gaat geen regel over het onderwerp, dan is het antwoord `"?"`: de persoon weet het niet.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 3 voor een kort notitieboekje. Elke regel is een lijst van twee strings, het onderwerp en het feit, dus is `line[0]` het onderwerp en `line[1]` het feit. Voer de cel uit.
    """)
    return


@app.cell
def example_notebook():
    notebook = [["dentist", "9:30"], ["bakery", "7:00"]]
    for line in notebook:
        print(line[0], line[1], line[0] == "bakery")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste regel gaat over de tandarts, `False`; de tweede over de bakker, `True`. Op een vraag over de bakker antwoordt het notitieboekje dus `7:00`. In Oefening 1 schrijf je dit voor elk onderwerp, na een blik in het hoofd; in Oefening 2 bereken je de cost of transport.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het notitieboekje van Otto

        `recall(topic, head, notebook)` krijgt een onderwerp, `topic`, een dictionary met wat iemand uit het hoofd weet, `head`, en een notitieboekje, `notebook`: een lijst regels, waarbij elke regel `line` een lijst van twee strings is, het onderwerp en het feit. De eerste test staat er al: `topic in head`, met `return head[topic]`. De loop `for line in notebook` leest het notitieboekje van boven naar beneden, `return line[1]` geeft het feit op een regel, en `return "?"` zegt dat de persoon het niet weet. Vervang de `...` door de test voor een regel over `topic`.

        De check roept `recall("dentist", {}, [["dentist", "9:30"], ["train", "8:15"]])` aan, Otto met een leeg hoofd, en dat moet `"9:30"` geven. Daarna `recall("train", {"train": "8:15"}, [])`, Inga, wat `"8:15"` moet geven, en `recall("bakery", {"train": "8:15"}, [["dentist", "9:30"]])`, wat `"?"` moet geven, want het hoofd en het notitieboekje hebben het allebei niet. Daarna andere onderwerpen en andere notitieboekjes.
        """),
        L.task("Schrijf de test voor een regel over `topic`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_recall():
    box_recall = L.code_box("recall", lines=8)
    box_recall
    return (box_recall,)


@app.cell(hide_code=True)
def check_recall(box_recall):
    result_recall = L.check("recall", box_recall.value)
    result_recall
    return (result_recall,)


@app.cell(hide_code=True)
def hints_recall():
    L.hints(
        "recall",
        [
            "`line` is de regel waar de loop is, een lijst van twee strings: `line[0]` is het onderwerp van de regel, en `topic` is het onderwerp waar de aanroep naar vraagt. `==` vraagt of twee waarden gelijk zijn: de test is of het onderwerp van de regel gelijk is aan `topic`.",
            "Reken na met `recall(\"dentist\", {}, [[\"dentist\", \"9:30\"], [\"train\", \"8:15\"]])`: het hoofd is leeg, dus leest de loop het notitieboekje; de eerste regel gaat over de tandarts, dus geeft de functie het feit op deze regel. De check verwacht `\"9:30\"`.",
            "`        if ___:`",
        ],
        why="`line[0] == topic` is alleen waar voor een regel over `topic`: de loop stopt bij de eerste regel over `topic` en geeft het feit, net zoals het geheugen van Inga het feit uit het hoofd geeft.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De kosten van lopen

        `cost(energy, mass, distance)` krijgt de energie van een loper, `energy`, in joule, de massa, `mass`, in kilogram, en de afgelegde afstand, `distance`, in meter. `weight = mass * 9.81` is de zwaartekracht op de loper, in newton, en `round(..., 2)` rondt de uitkomst af op twee decimalen. Vervang de `...` door de cost of transport: de energie per newton zwaartekracht en per meter.

        De check roept `cost(1962, 10, 100)` aan, en dat moet `0.2` geven, zoals bij de Cornell Efficient Biped. Daarna `cost(31689, 10, 100)`, wat `3.23` moet geven, zoals bij ASIMO, en `cost(98100, 100, 100)`, wat `1.0` moet geven. Daarna andere lopers. Al deze lopers zijn verzonnen.
        """),
        L.task("Schrijf de cost of transport: de energie per newton zwaartekracht en per meter."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("cost", lines=4)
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
            "`energy` is de energie voor de hele tocht, `weight` de zwaartekracht in newton, en `distance` de lengte van de tocht in meter. Per newton en per meter deel je `energy` door het product van `weight` en `distance`; met haakjes vermenigvuldigt Python eerst, en `round` rondt daarna af op twee decimalen.",
            "Reken na met `cost(1962, 10, 100)`: `weight` is 10 × 9,81 = 98,1 newton, en 98,1 × 100 = 9810, dus is de energie per newton en per meter 1962 / 9810. De check verwacht `0.2`.",
            "`    return round(___, 2)`",
        ],
        why="`energy / (weight * distance)` geeft de energie per newton zwaartekracht en per meter: met deze maat scoort een loper met vanzelf zwaaiende benen 0,2, en een robot met motoren voor elke beweging veel meer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Deel of hulp?

    Gebruik wat je weet over de vier E's.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Clark en Chalmers zeggen dat het notitieboekje van Otto niet alleen een hulp is voor het geheugen van Otto, maar er een deel van is. Welke van de vier E's is deze claim?",
        options={
            "embodied": "Embodied: de hand van Otto houdt het notitieboekje vast",
            "right": "Extended: het notitieboekje is een deel van het onthouden van Otto",
            "embedded": "Embedded: het onthouden van Otto hangt af van het notitieboekje, als hulp van buiten",
            "enacted": "Enacted: Otto slaat het notitieboekje open",
        },
        correct="right",
        why={
            "right": "Goed: in de woorden van Clark en Chalmers speelt het notitieboekje voor Otto dezelfde rol als het geheugen voor Inga. Wat zou iemand zeggen met de opvatting dat het notitieboekje alleen helpt?",
            "embodied": "Embodied gaat over het lichaam: denken dat afhangt van handen, benen of gebaren. De claim hier gaat over het notitieboekje: is het een hulp, of een deel?",
            "embedded": "Embedded zegt dat denken van de wereld afhangt als oorzaak, zoals een notitieboekje dat helpt. Clark en Chalmers claimen meer: dat het notitieboekje een deel van het proces is. Welke E is dat?",
            "enacted": "Enacted gaat over denken dat deels bestaat uit handelen. De claim hier is dat het notitieboekje een deel van het geheugen van Otto is: welke E is dat?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Theory of mind: wat anderen geloven en willen](/course/open/cog-theory-of-mind?lang=nl) hield je bij wat elke persoon gelooft; hier kan een overtuiging in een notitieboekje bewaard worden, en het notitieboekje van Otto antwoordt net zoals het geheugen van Inga. In [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl) kwam je embodied en situated cognition tegen; 4E-cognitie voegt enacted en extended toe, en de passieve loopmachine laat een lichaam zien dat een deel van het rekenwerk doet. In *Architecturen van de geest: verenigde theorieën en een samenleving van agents* kijk je hoe de delen van een geest in elkaar kunnen zitten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_cost, result_recall):
    L.wrap_up(result_recall, result_cost, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
