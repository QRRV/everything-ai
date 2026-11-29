# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-tribes. Route: course/route/lessen/mens.yaml. Checks, the log of mornings, the three answers and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-tribes", "nl")
    C = L.checks   # the lesson's log of mornings, the course's three answers and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl), en een over [Een neuron](/course/open/nn-neuron?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_counting():
    quick_counting = L.choice(
        "quick-counting",
        question="In de les over de statistische wending koos een programma tussen *then* en *than* door te tellen. Wat telde het programma?",
        options={
            "rules": "De regels van de Engelse grammatica uit een leerboek",
            "right": "Hoe vaak elk woord voor *then* en voor *than* stond in voorbeeldzinnen",
            "letters": "De letters aan het eind van het woord voor het gat, zoals er",
            "dictionary": "Hoe vaak elk woord voorkomt in een Engels woordenboek, van het meest gebruikte woord tot het minst gebruikte",
        },
        correct="right",
        why={
            "right": "De teller leerde van voorbeeldzinnen, niet van regels. In deze les is dat een van drie stromingen in AI: de stroming die telt.",
            "rules": "De teller kwam juist in de plaats van regels die met de hand geschreven waren. Waar leerde de teller dan van? Zie [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl).",
            "letters": "Naar de uitgang er keek de handgeschreven regel, nog voordat er een teller was. Waar keek de teller naar? Zie [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl).",
            "dictionary": "Een woordenboek noemt elk woord één keer, dus zegt het niets over het gat. Uit welke zinnen leerde de teller? Zie [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl).",
        },
    )
    quick_counting
    return (quick_counting,)


@app.cell(hide_code=True)
def quick_check_neuron():
    quick_neuron = L.choice(
        "quick-neuron",
        question="Een neuron heeft de weights `w = np.array([2, -1])` en de bias term `b = -0.5`, en geeft 1 als `np.dot(w, x) + b` boven 0 uitkomt, en anders 0. Wat geeft het neuron voor `x = [1, 1]`?",
        options={
            "zero": "`0`, want een van de weights is negatief",
            "two": "`2`, de gewogen som",
            "right": "`1`, want 2 − 1 − 0,5 is 0,5, en dat is boven 0",
            "error": "Een fout, want `x` is een lijst en `w` een array uit NumPy, en `np.dot` kan niet met allebei tegelijk werken",
        },
        correct="right",
        why={
            "right": "De gewogen som is 2 · 1 + (−1) · 1 = 1, en met de bias term erbij 0,5: boven 0, dus 1. In deze les zoek je zelf een bias term.",
            "zero": "Een negatieve weight laat alleen de eigen input tegen de uitkomst tellen. Reken `np.dot(w, x) + b` uit: komt het boven 0? Zie [Een neuron](/course/open/nn-neuron?lang=nl).",
            "two": "Het neuron geeft 1 of 0, niet de som zelf. Wat is `np.dot(w, x) + b`, en komt dat boven 0? Zie [Een neuron](/course/open/nn-neuron?lang=nl).",
            "error": "`np.dot` werkt met een lijst net zo goed als met een array. Wat is `np.dot(w, x) + b` voor `x = [1, 1]`? Zie [Een neuron](/course/open/nn-neuron?lang=nl).",
        },
    )
    quick_neuron
    return (quick_neuron,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Tientallen jaren lang discussieerden onderzoekers in AI over hoe je intelligentie bouwt. Schrijf je de kennis op als regels? Tel je de kennis uit data? Of laat je een netwerk van eenvoudige eenheden de kennis leren? Elk antwoord was een gok, en de gokken bepaalden welke ideeën geld en aandacht kregen, en welke ideeën jarenlang vergeten werden. In deze les ontmoet je de drie stromingen achter deze gokken en een tweede twist, tussen de neats en de scruffies; en je beantwoordt één vraag op drie manieren, in Python.

    **Een voorbeeld uit het dagelijks leven.** Een spellingcontrole kan op drie manieren werken: met regels die iemand opschreef, zoals "stam plus t" bij werkwoorden; met tellingen van welke spelling het vaakst voorkomt in heel veel tekst; of met een neural network dat op tekst getraind is. De drie kunnen hetzelfde advies geven, terwijl de kennis erachter van drie verschillende plekken komt.
    """)
    return


@app.cell(hide_code=True)
def predict_mix():
    guess_mix = L.guess(
        "mix",
        question="In 2016 beschreef een publicatie in het tijdschrift Nature AlphaGo, een programma dat de Europees kampioen go met 5-0 versloeg. Waaruit was AlphaGo opgebouwd?",
        options={
            "networks": "Alleen uit neural networks, getraind op partijen",
            "search": "Alleen uit een zoektocht door mogelijke zetten",
            "right": "Uit neural networks en een zoektocht door zetten",
            "rules": "Uit duizenden regels die go-experts met de hand opschreven",
        },
        reveal="**Uit neural networks en een zoektocht door zetten.** Twee soorten neural network beoordeelden posities en stelden zetten voor, en een zoektocht probeerde zetten vooruit, met heel veel snelle nagebootste partijen: Monte Carlo-simulatie, een methode uit de statistiek. Een mengsel van stromingen in één programma. In deze les ontmoet je de stromingen achter zulke onderdelen.",
    )
    guess_mix
    return (guess_mix,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie gokken.** Sinds de jaren vijftig zetten onderzoekers in AI in op verschillende manieren om intelligentie te bouwen. In "The Master Algorithm" (2015) telt Pedro Domingos zelfs vijf stromingen. Deze les houdt het bij de drie stromingen die de course al tegenkwam:

        - **Symbolische AI** zet in op symbolen en regels die mensen kunnen lezen: feiten, logica en als-danregels. In 1976 verwoordden Allen Newell en Herbert Simon de inzet zo, in vertaling: "Een fysiek symboolsysteem heeft de noodzakelijke en voldoende middelen voor algemeen intelligent handelen." De programma's uit *De gouden jaren: LISP, microwerelden en SHRDLU* en *Expertsystemen en de bloeitijd van de jaren tachtig* horen bij deze stroming; in 1985 noemde de filosoof John Haugeland deze stroming *good old-fashioned AI*: goede ouderwetse AI.
        - **Statistische AI** zet in op kansen die uit data geteld zijn, zoals in [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl).
        - **Connectionisme** zet in op netwerken van eenvoudige eenheden, zoals [Een neuron](/course/open/nn-neuron?lang=nl), waarvan de weights uit voorbeelden geleerd worden. *Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later* vertelde de geschiedenis van deze stroming.

        **Eén vraag, drie antwoorden.** Gaat het vanmiddag regenen? De course verzon een logboek van 44 ochtenden: was de lucht bewolkt of helder, daalde de luchtdruk of bleef de luchtdruk gelijk, en bracht de middag regen? Elke stroming antwoordt op een eigen manier. Symbolen: iemand schrijft de regel op "regen als de ochtend bewolkt is en de luchtdruk daalt". Statistiek: tel bij elke soort ochtend hoeveel middagen regen brachten, en zeg regen als dat meer dan de helft is. Netwerken: een neuron met een weight voor bewolking en een weight voor dalende luchtdruk; een neuron dat op de 44 ochtenden getraind is, geeft dalende luchtdruk ongeveer twee keer zo veel weight als bewolking.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Bij drie soorten ochtend zijn de drie antwoorden het eens. Op heldere ochtenden met dalende luchtdruk zegt de regel droog, terwijl 7 van de 10 middagen na zulke ochtenden regen brachten. De tellingen en de weights komen uit de data; de regel komt uit wat één persoon dacht. Kennis die met de hand geschreven is, kun je lezen en nakijken, en toch mist deze kennis wat niemand opschreef; kennis die uit data geleerd is, vindt het wel, alleen waar data is.

        **Neats en scruffies.** Een tweede twist liep dwars door de stromingen heen. Halverwege de jaren zeventig gaf Roger Schank, naar eigen zeggen een scruffy, twee kampen een naam. De neats wilden één formele methode, zoals logica, optimalisatie of neural networks, en wiskunde om te bewijzen dat een programma klopt; John McCarthy, Herbert Simon en Allen Newell waren neats. De scruffies gebruikten wat werkte: veel methoden door elkaar, stap voor stap getest; veel van het werk aan het MIT onder Marvin Minsky in de jaren zeventig was scruffy. In 1983 betoogde Nils Nilsson dat het vakgebied allebei nodig had. In 2003 schreven Stuart Russell en Peter Norvig in een leerboek over *the victory of the neats*, de overwinning van de neats; in 2021 waren Russell en Norvig van gedachten veranderd.

        **Nu: een mengsel.** Systemen van nu mengen de stromingen. AlphaGo, in 2016 beschreven in Nature, combineerde neural networks die posities beoordelen en zetten voorstellen met een zoektocht door mogelijke zetten: een idee uit de symbolische AI, dat Newell en Simon in de titel van de publicatie uit 1976 zetten, "Computer Science as Empirical Inquiry: Symbols and Search". En de zoektocht gebruikte heel veel snelle nagebootste partijen, een methode uit de statistiek.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **symbolische AI** | sim-BOO-lie-se aa-IE | AI die werkt met symbolen en regels die mensen kunnen lezen, zoals logica, feiten en als-danregels, in plaats van getallen die uit data geleerd zijn | `C.rule(1, 1)` |
        | **neats and scruffies** | NIETS end SKRUF-fies | twee oude kampen in AI: neats willen één elegante methode met een wiskundige onderbouwing; scruffies bouwen wat werkt, met veel methoden door elkaar | — |
        """),
        L.watch_out("Stroming is een manier van spreken: veel onderzoekers werkten in meer dan één stroming, en de grenzen waren nooit scherp. Neat of scruffy is een andere tweedeling dan de drie stromingen: een neat kan met logica werken, en een neat kan met neural networks werken."),
        L.watch_out("De 44 ochtenden zijn verzonnen door de course, om de drie manieren naast elkaar te laten zien. Een echte weersverwachting gebruikt veel meer metingen en veel meer data."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Eén vraag op drie manieren beantwoorden:

    1. Symbolen: schrijf de regel op als een `if` met `and`.
    2. Statistiek: deel bij elke soort geval het aantal gevallen met een ja door het aantal gevallen van deze soort: een kans.
    3. Netwerken: vermenigvuldig elke input met de bijbehorende weight, tel de bias term erbij op, en zeg ja als de uitkomst boven 0 ligt.
    4. Vergelijk de drie antwoorden bij elke soort geval.
    5. Vraag waar elk antwoord vandaan komt: van een persoon, van tellingen of van weights.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.RAIN` is een dictionary met een key voor elke soort ochtend, zoals `(0, 1)`: niet bewolkt, en de luchtdruk daalt. De waarde is het aantal ochtenden van deze soort met een middag met regen. `C.DRY` heeft de ochtenden met een droge middag, en `C.rule(cloudy, falling)` is de regel die iemand opschreef: 1 voor regen, 0 voor droog. De cel laat elke soort ochtend zien, met de twee getallen en het antwoord van de regel. Voer de cel uit.
    """)
    return


@app.cell
def example_log():
    for _key in C.RAIN:
        print(_key, C.RAIN[_key], C.DRY[_key], C.rule(_key[0], _key[1]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Op bewolkte ochtenden met dalende luchtdruk (9 tegen 1) zegt de regel regen, zoals de meeste middagen ook deden. Op heldere ochtenden met dalende luchtdruk (7 tegen 3) zegt de regel droog, hoewel de meeste middagen regen brachten. In Oefening 1 tel je zoals de statistische stroming; in Oefening 2 stel je een neuron in zoals het connectionisme.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_chance():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tellen, zoals de statistische stroming

        `chance(rain, dry, key)` krijgt twee dictionaries, `rain` en `dry`, met het aantal middagen met regen en het aantal droge middagen bij elke soort ochtend, en één soort ochtend, `key`. `days` is het aantal ochtenden van deze soort. Vervang de `...` door de kans op regen: het deel van deze ochtenden met een middag met regen.

        De check roept `chance({(0, 1): 7, (1, 1): 9}, {(0, 1): 3, (1, 1): 1}, (0, 1))` aan, en dat moet `0.7` geven. Daarna andere soorten ochtend en andere logboeken. De afbeelding laat je functie los op de vier soorten ochtend in het logboek.
        """),
        L.task("Bereken de kans op regen bij één soort ochtend."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance():
    box_chance = L.code_box("chance", lines=4)
    box_chance
    return (box_chance,)


@app.cell(hide_code=True)
def check_chance(box_chance):
    result_chance = L.check("chance", box_chance.value)
    result_chance
    return (result_chance,)


@app.cell(hide_code=True)
def hints_chance():
    L.hints(
        "chance",
        [
            "`days` is het aantal ochtenden van de soort `key`, en `rain[key]` het aantal van deze ochtenden met een middag met regen. De kans op regen is het deel van de `days` met regen.",
            "Delen doe je met `/`: 7 middagen met regen op 10 ochtenden geven `7 / 10`, en dat is `0.7`.",
            "`    return ___`",
        ],
        why="`rain[key] / days` deelt de middagen met regen door alle ochtenden van deze soort. In het logboek geeft dat 0,7 bij heldere ochtenden met dalende luchtdruk en 0,9 bij bewolkte, en ongeveer 0,08 en 0,33 bij de ochtenden met stabiele luchtdruk.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_network():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een neuron, zoals het connectionisme

        `network(x)` krijgt een ochtend `x` als lijst `[cloudy, falling]`, zoals `[0, 1]`: helder, met dalende luchtdruk. Het neuron heeft de weights `w = np.array([1, 2])`, gemaakt met NumPy, dat `import numpy as np` laadt als `np`. Het neuron telt de bias term `b` op bij de gewogen som `np.dot(w, x)`. Ligt de uitkomst `z` boven 0, dan zegt het neuron regen: 1. Vervang de `...` door een bias term waarmee het neuron precies regen zegt bij de soorten ochtend waar de meeste middagen in het logboek regen brachten: de ochtenden met dalende luchtdruk.

        De check roept `network([0, 1])` aan, dat `1` moet geven, en `network([1, 0])`, dat `0` moet geven. Daarna de andere twee soorten ochtend. Training zou een bias term in de data vinden; hier zoek je zelf een bias term. De afbeelding zet je neuron op de vier soorten ochtend.
        """),
        L.task("Zoek een bias term waarmee het neuron klopt met het logboek."),
    ])
    return


@app.cell(hide_code=True)
def exercise_network():
    box_network = L.code_box("network", lines=11)
    box_network
    return (box_network,)


@app.cell(hide_code=True)
def check_network(box_network):
    result_network = L.check("network", box_network.value)
    result_network
    return (result_network,)


@app.cell(hide_code=True)
def hints_network():
    L.hints(
        "network",
        [
            "`b` is de bias term. De gewogen som `np.dot(w, x)` is 0, 1, 2 of 3 bij de vier soorten ochtend; met `b` erbij moet de uitkomst alleen boven 0 komen bij de ochtenden met dalende luchtdruk, waar de gewogen som 2 of 3 is.",
            "Probeer een getal en reken het uit: met `b = -0.5` geeft een bewolkte ochtend met stabiele luchtdruk `1 - 0.5`, en dat is 0,5, boven 0. Het neuron zegt daar regen, en dat hoort niet. Moet `b` groter of kleiner?",
            "`    b = ___`",
        ],
        why="`b = -1.5` legt de grens tussen een gewogen som van 1 en een van 2: een bewolkte ochtend met stabiele luchtdruk geeft `1 - 1.5`, en dat is −0,5, onder 0, en een heldere ochtend met dalende luchtdruk geeft `2 - 1.5`, en dat is 0,5, boven 0. Ook elke andere bias term boven −2 en tot en met −1 werkt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_neat():
    mo.md(r"""
    ### Oefening 3. Neat of scruffy?

    Terug naar de tweede twist, met twee teams van nu.
    """)
    return


@app.cell(hide_code=True)
def choice_neat_cell():
    choice_neat = L.choice(
        "neat",
        question="Twee teams bouwen een programma dat routes plant voor bestelbusjes. Team A gebruikt één methode uit de wiskunde en bewijst dat de methode altijd de kortste route vindt. Team B combineert vuistregels van chauffeurs met tellingen van verkeersopstoppingen uit het verleden, en houdt wat in tests het best werkt. Welk team werkt zoals de neats?",
        options={
            "right": "Team A, terwijl team B werkt zoals de scruffies",
            "swapped": "Team B, terwijl team A werkt zoals de scruffies",
            "both": "Allebei, want beide teams testen het eigen programma",
            "tribes": "Geen van beide: neats en scruffies zijn twee van de drie stromingen, dus hoort een routeplanner bij symbolen, statistiek of netwerken",
        },
        correct="right",
        why={
            "right": "Team A werkt zoals de neats: één formele methode, met een bewijs dat de methode klopt. Team B werkt zoals de scruffies: veel methoden door elkaar, getest tot het werkt. Team B mengt ook twee stromingen: regels die met de hand geschreven zijn, en tellingen.",
            "swapped": "Team B mengt methoden en houdt wat in tests werkt. Welk team heeft één methode met een bewijs, zoals de neats wilden?",
            "both": "Testen hoort bij elk werk, en toch bewijst slechts één team dat de eigen methode klopt. Welk team wil één methode met een bewijs?",
            "tribes": "Neat of scruffy is een andere tweedeling dan de drie stromingen: een neat kan met logica of met netwerken werken. Welk team wil één methode met een bewijs?",
        },
    )
    choice_neat
    return (choice_neat,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De statistische wending: van regels naar tellen](/course/open/hist-statistical-turn?lang=nl) namen tellingen de plaats van regels in; in [Een neuron](/course/open/nn-neuron?lang=nl) bouwde je de eenheid waar het connectionisme uit bestaat. Hier zag je beide als twee van drie stromingen, naast de symbolische AI van regels, en beantwoordde je één vraag met een regel, een kans en een neuron. In *Wat telt als een AI-systeem? Definities in normen en wetten* bekijk je hoe normen en wetten de grens trekken rond wat als AI telt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_neat, result_chance, result_network):
    L.wrap_up(result_chance, result_network, choice_neat)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
