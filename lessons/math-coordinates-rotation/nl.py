# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les math-coordinates-rotation. Route: course/route/lessen/robotica.yaml. Checks, figuren en de schuif: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("math-coordinates-rotation", "nl")
    C = L.checks   # het huisje, de robotstofzuiger, de rotation van de course, de figuren en de schuif over de hoek


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Drie korte vragen over [Een matrix omklappen: de getransponeerde](/course/open/math-transpose?lang=nl), [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) en [Broadcasting](/course/open/np-broadcasting?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_transpose():
    quick_transpose = L.choice(
        "quick-transpose",
        question="`points` heeft shape `(5, 2)` en `M` heeft shape `(2, 2)`. Wat is de shape van `points @ M.T`?",
        options={
            "right": "`(5, 2)`",
            "swapped": "`(2, 5)`",
            "error": "Geen: de shapes passen niet, en Python stopt met een fout",
        },
        correct="right",
        why={
            "right": "`M.T` is weer 2 bij 2, en de binnenste maten van `(5, 2)` en `(2, 2)` zijn gelijk: het product heeft de 5 rijen van `points` en de 2 kolommen van `M.T`.",
            "swapped": "Het product houdt de rijen van de matrix links, de 5 rijen van `points`, en neemt de kolommen van `M.T`: hoeveel rijen en kolommen is dat? Zie [Een matrix omklappen: de getransponeerde](/course/open/math-transpose?lang=nl).",
            "error": "De getransponeerde van een matrix van 2 bij 2 is weer 2 bij 2, en `(5, 2)` maal `(2, 2)` past: zijn de binnenste maten gelijk? Zie [Een matrix omklappen: de getransponeerde](/course/open/math-transpose?lang=nl).",
        },
    )
    quick_transpose
    return (quick_transpose,)


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="Wat is de cosine similarity van de vectoren (1, 0) en (0, 2)? De twee staan loodrecht op elkaar.",
        options={
            "right": "0",
            "one": "1, want geen van beide heeft een negatief getal",
            "half": "0,5, halverwege tussen dezelfde richting en de tegenovergestelde",
        },
        correct="right",
        why={
            "right": "Het inproduct is 1 · 0 + 0 · 2 = 0, en de cosine similarity is dan 0: loodrechte vectoren wijzen in richtingen zonder verband.",
            "one": "Een cosine similarity van 1 betekent dezelfde richting, en (1, 0) en (0, 2) staan loodrecht op elkaar: wat is het inproduct? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "half": "Cosine similarity is het inproduct gedeeld door de twee lengtes, en het inproduct van (1, 0) en (0, 2) is 1 · 0 + 0 · 2: wat wordt de cosine similarity dan? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_broadcast():
    quick_broadcast = L.choice(
        "quick-broadcast",
        question="`points` heeft shape `(5, 2)`, en `t = np.array([3.0, 1.0])`. Wat doet `points + t`?",
        options={
            "right": "Het telt `t` op bij elke rij",
            "first": "Het telt `t` alleen op bij de eerste rij",
            "error": "Het stopt met een fout, omdat de shapes `(5, 2)` en `(2,)` verschillen",
        },
        correct="right",
        why={
            "right": "Broadcasting rekt `t`, met shape `(2,)`, uit over de 5 rijen: bij elke rij komt 3 bij het eerste getal en 1 bij het tweede.",
            "first": "Broadcasting kiest geen rij uit: de kleinere array wordt uitgerekt tot de grotere. Over hoeveel rijen wordt `t` uitgerekt? Zie [Broadcasting](/course/open/np-broadcasting?lang=nl).",
            "error": "De shapes worden van rechts vergeleken: 2 en 2 zijn gelijk, en `t` heeft geen eerste as en wordt over alle 5 rijen uitgerekt. Zijn de laatste maten gelijk? Zie [Broadcasting](/course/open/np-broadcasting?lang=nl).",
        },
    )
    quick_broadcast
    return (quick_broadcast,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een robotstofzuiger ziet een stoelpoot 40 cm voor zich. Waar staat de stoelpoot op de kaart van de kamer? Dat hangt af van waar de stofzuiger staat en welke kant de voorkant op wijst. Elke machine met wielen of propellers en een camera maakt deze som vele keren per seconde: een drone, een zelfrijdende auto, een camera op een bewegende arm. Hetzelfde doet elk computerspel dat de wereld tekent vanaf de plek waar je staat. Achter dit alles zitten drie manieren om de punten van een vorm in een vlak te veranderen: verschuiven, schalen en draaien. Met één truc, een extra coördinaat, worden alle drie een matrix, en worden stappen na elkaar een matrixproduct, en dat kun je al uitrekenen.

    **Een voorbeeld uit het dagelijks leven.** "De bakker is 100 m verderop, aan je linkerhand" helpt alleen als je weet waar je staat en welke kant je op kijkt. Op een kaart heeft dezelfde bakker één plek, voor iedereen dezelfde.
    """)
    return


@app.cell(hide_code=True)
def predict_order():
    guess_order = L.guess(
        "order",
        question="Neem het punt (1, 0). Draai het een kwartslag tegen de klok in om de oorsprong, en verschuif het dan 2 naar rechts. Of verschuif het eerst 2 naar rechts, en draai het daarna. Komen beide volgordes op hetzelfde punt uit?",
        options={
            "same": "Ja: dezelfde draaiing en dezelfde verschuiving, en dan hetzelfde punt",
            "right": "Nee",
            "small": "Alleen bij draaiingen kleiner dan een kwartslag",
        },
        reveal="**Nee.** Eerst draaien geeft (0, 1), en de verschuiving geeft dan (2, 1). Eerst verschuiven geeft (3, 0), en dat om de oorsprong draaien geeft (0, 3). Een draaiing gaat altijd om de oorsprong, en een punt ver van de oorsprong legt een langere weg af. Bij verschuiven, schalen en draaien telt de volgorde.",
    )
    guess_order
    return (guess_order,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    Een **assenstelsel** is een beginpunt, de oorsprong, met twee assen haaks op elkaar, x naar rechts en y omhoog, en een eenheid, zoals meter. Elk punt is een paar getallen, de coördinaten: hoe ver langs x en hoe ver langs y. In NumPy is een vorm een array met één punt per rij. Het huisje hieronder heeft vijf hoekpunten en daarmee shape `(5, 2)`, met één hoekpunt in de oorsprong.

    Een vorm verschuif je door bij elk punt dezelfde **translatievector** `t` op te tellen: (x, y) wordt (x + tx, y + ty). Met de punten als rijen doet `points + t` dat in één keer: broadcasting telt `t`, met shape `(2,)`, op bij elke rij. Een vorm schaal je door elke x met het ene getal te vermenigvuldigen en elke y met het andere. Dat is een matrix met de twee getallen op de diagonaal en verder nullen, zoals `S = [[1.5, 0], [0, 0.5]]`: `points @ S` maakt het huisje 1,5 keer zo breed en half zo hoog.
    """)
    return


@app.cell(hide_code=True)
def figure_moves():
    mo.Html(C.moves_html(L.lang))
    return


@app.cell(hide_code=True)
def text_turn():
    mo.vstack([
        mo.md(r"""
        Voor **draaien** heb je een hoek nodig. NumPy meet hoeken in radialen: een hele slag is 2π radialen, ongeveer 6,28, en 360 graden is 2π radialen, 180 graden is π en 90 graden is π / 2. Van graden naar radialen is maal π, gedeeld door 180. Eén **radiaal** is de hoek waarbij de boog van een cirkel even lang is als de straal, iets meer dan 57 graden.

        Loop vanaf het punt (1, 0) tegen de klok in over de cirkel met straal 1, over een hoek θ (theta). Waar je uitkomt is het punt (cos θ, sin θ): de **cosinus** van θ is hoe ver langs x, de **sinus** van θ hoe ver langs y. Samen geven **sinus en cosinus** elk punt van de cirkel. Bij 0 is het punt (1, 0); bij π / 2 is het (0, 1); bij π (−1, 0). `np.cos` en `np.sin` rekenen de cosinus en de sinus uit, voor één getal of voor elk getal in een array, met de hoek in radialen.

        Een **rotatie** draait elk punt om de oorsprong over dezelfde hoek θ, tegen de klok in, en houdt de afstand tot de oorsprong gelijk. Een rotatie is een matrix, de **rotatiematrix**:

        ```
        R = [[cos θ, -sin θ],
             [sin θ,  cos θ]]
        ```

        De kolommen zeggen waarom. De eerste kolom (cos θ, sin θ) geeft aan waar het punt (1, 0) heen gaat: het punt bij hoek θ op de cirkel. Het punt (0, 1) begint een kwartslag verder, en komt uit op (−sin θ, cos θ), de tweede kolom. Elk punt (x, y) is x keer (1, 0) plus y keer (0, 1), en komt daarmee uit op x keer de eerste kolom plus y keer de tweede: `R @ p` draait één punt `p`. Met de punten als rijen draait `points @ R.T` alle punten in één keer, met de getransponeerde uit [Een matrix omklappen: de getransponeerde](/course/open/math-transpose?lang=nl); bij de schaalmatrix `S` maakte dat niet uit, want een diagonaalmatrix is gelijk aan de eigen getransponeerde. Een rotatie houdt elke lengte gelijk, en de cosine similarity uit [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) krijgt een beeld: de cosine similarity van een vector en dezelfde vector gedraaid over θ is cos θ.
        """),
        L.watch_out("`np.cos(90)` is de cosinus van 90 radialen, ongeveer −0,45, en niet van 90 graden. Schrijf `np.cos(90 * np.pi / 180)`, of werk vanaf het begin in radialen, zoals NumPy doet."),
    ])
    return


@app.cell(hide_code=True)
def text_play():
    mo.md(r"""
    Schuif om de hoek θ te kiezen, in graden. Links: het punt bij deze hoek op de cirkel met straal 1, met de cosinus langs x en de sinus langs y. Rechts: het huisje gedraaid over θ om de oorsprong, met het hoekpunt (2, 0) in een ring. Onder de afbeeldingen: de hoek in radialen, en de rotatiematrix.
    """)
    return


@app.cell(hide_code=True)
def explore_angle_cell():
    explore_angle = L.explore("angle", "θ in graden", lambda d: C.turn_frame(d, L.lang), start=30, low=0, high=360, step=15,
                              role="", task="Schuif naar 90, 180 en 270 graden. Wat zijn cos θ en sin θ daar, en waar komt het hoekpunt (2, 0)?")
    explore_angle
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 90 graden is de matrix [[0, −1], [1, 0]]: een kwartslag. Bij 180 graden gaat elk punt naar min zichzelf; bij 360 graden, 2π radialen, staat alles weer waar het begon. De hele weg rond blijft elk hoekpunt even ver van de oorsprong: het hoekpunt (2, 0) blijft op een cirkel met straal 2.
    """)
    return


@app.cell(hide_code=True)
def text_homogeneous():
    mo.md(r"""
    **Draaien en verschuiven in één matrix.** Een draaiing is een matrixproduct, en een verschuiving is een optelling: `points @ R.T + t`. De truc van **homogene coördinaten** is één extra coördinaat met altijd de waarde 1: het punt (x, y) wordt (x, y, 1). Dan draait en verschuift één matrix van 3 bij 3 in één keer:

    ```
    T = [[cos θ, -sin θ, tx],
         [sin θ,  cos θ, ty],
         [0,      0,     1 ]]
    ```

    Het deel van 2 bij 2 linksboven draait. De laatste kolom komt de 1 van het punt tegen, en telt tx en ty op na het draaien. De onderste rij geeft de 1 terug, zodat je het resultaat opnieuw kunt draaien en verschuiven. Twee van deze matrices na elkaar zijn één product: eerst `B`, dan `A`, is `A @ B`, van rechts naar links gelezen.

    **Bewegende assenstelsels.** Een robotstofzuiger heeft een eigen assenstelsel, met de oorsprong in het midden, x recht vooruit en y naar links. De stofzuiger ziet alles in dat eigen assenstelsel. Stel dat de stofzuiger op (2, 1) in de kamer staat, met de voorkant 30 graden tegen de klok in vanaf de x-as van de kamer. Dan brengt `T` met θ = 30 graden en t = (2, 1) elk punt van het assenstelsel van de stofzuiger naar de kamer: draai over de hoek van de voorkant, en verschuif dan naar de plek van de stofzuiger.
    """)
    return


@app.cell(hide_code=True)
def figure_robot():
    mo.Html(C.robot_html(L.lang))
    return


@app.cell(hide_code=True)
def text_after_robot():
    mo.md(r"""
    Punt a ligt 2 m recht voor de stofzuiger: (2, 0) in het eigen assenstelsel. `T @ (2, 0, 1)` geeft (3,73; 2,00; 1), en a ligt in de kamer dan op (3,73; 2,00). Punt b ligt 1 m vooruit en 1 m naar links, (1, 1), en komt uit op (2,37; 2,37). In beide assenstelsels ligt a 2 m van de stofzuiger en b 1,41 m: verschuiven en draaien veranderen de coördinaten, niet de afstanden.
    """)
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | In code |
    |---|---|---|
    | **assenstelsel** | een oorsprong met twee assen haaks op elkaar en een eenheid, samen goed voor de coördinaten van elk punt | `np.array([2.0, 1.0])` |
    | **translatievector** | de vector om bij elk punt op te tellen, zodat een vorm verschuift | `points + t` |
    | **radiaal** | de eenheid van hoeken in NumPy: een hele slag is 2π radialen, 360 graden | `90 * np.pi / 180` |
    | **sinus en cosinus** | het punt bij hoek θ op de cirkel met straal 1 is (cos θ, sin θ) | `np.cos(theta)`, `np.sin(theta)` |
    | **rotatie** | elk punt om de oorsprong draaien over dezelfde hoek, tegen de klok in, zonder de afstand tot de oorsprong te veranderen | |
    | **rotatiematrix** | de matrix van 2 bij 2 [[cos θ, −sin θ], [sin θ, cos θ]], en daarmee draai je een punt over θ | `points @ R.T` |
    | **homogene coördinaten** | een punt met een extra coördinaat 1, (x, y, 1), zodat één matrix van 3 bij 3 het punt draait en verschuift | `T @ np.array([x, y, 1.0])` |
    | θ (theta) | de gebruikelijke naam van een hoek | `theta` |
    | `np.cos`, `np.sin` | de cosinus en de sinus van een hoek in radialen, van één getal of van elk getal in een array | `np.cos(np.pi)` geeft `-1.0` |
    | `np.pi` | het getal π, 3,14159... | `2 * np.pi` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Van het ene assenstelsel naar het andere, met de punten als rijen:

    1. Schrijf de punten als een array met één punt per rij: shape `(n, 2)`.
    2. Zet de hoek in radialen: een hoek in graden maal `np.pi / 180`.
    3. Bouw de rotatiematrix `R` uit `np.cos` en `np.sin` van de hoek, en draai elke rij: `points @ R.T`.
    4. Verschuif na het draaien: tel de translatievector op, `+ t`.
    5. Voor één matrix voor allebei gebruik je homogene coördinaten: de draaiing linksboven, `t` in de laatste kolom, (0, 0, 1) als onderste rij, en vermenigvuldig met (x, y, 1). Een keten van assenstelsels is een product van matrices, van rechts naar links gelezen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het huisje uit de figuur: de cel verschuift het, schaalt het, geeft het een kwartslag met een matrix af te lezen uit de kolommen, en controleert dat de draaiing elke lengte gelijk houdt. `np.linalg.norm(..., axis=1)` geeft de norm van elke rij. Daarna maakt de cel van de kwartslag en een verschuiving met (3, 1) één matrix in homogene coördinaten. Voer de cel uit.
    """)
    return


@app.cell
def example_moves():
    import numpy as np

    # 1. het huisje: één hoekpunt per rij, eerst x en dan y
    _house = np.array([[0.0, 0.0], [2.0, 0.0], [2.0, 1.5], [1.0, 2.5], [0.0, 1.5]])

    # 2. verschuiven: broadcasting telt de translatievector op bij elke rij
    _t = np.array([3.0, 1.0])
    print(_house + _t)

    # 3. schalen: x maal 1,5 en y maal 0,5, op de diagonaal
    _scale = np.array([[1.5, 0.0], [0.0, 0.5]])
    print(_house @ _scale)

    # 4. een kwartslag: (1, 0) gaat naar (0, 1), en (0, 1) naar (-1, 0)
    _quarter = np.array([[0.0, -1.0], [1.0, 0.0]])   # dat zijn de twee kolommen
    _turned = _house @ _quarter.T
    print(_turned)

    # 5. 30 graden in radialen, en het punt bij deze hoek op de cirkel
    _theta = 30 * np.pi / 180
    print(np.round([_theta, np.cos(_theta), np.sin(_theta)], 3))

    # 6. een draaiing houdt elke lengte gelijk: de norm van elke rij, voor en na
    print(np.linalg.norm(_house, axis=1))
    print(np.linalg.norm(_turned, axis=1))

    # 7. de kwartslag en de verschuiving met (3, 1) in één matrix van 3 bij 3
    _T = np.array([[0.0, -1.0, 3.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]])
    print(_T @ np.array([2.0, 0.0, 1.0]))   # het hoekpunt (2, 0), met een 1 erbij
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Verschoven staat het hoekpunt (0, 0) op (3, 1) en de top van het dak op (4; 3,5). Geschaald is het huisje 3 breed en 1,25 hoog. Gedraaid staat het hoekpunt (2, 0) op (0, 2) en staat het huisje links van de y-as, zoals in de figuur. 30 graden is 0,524 radialen, en het punt bij deze hoek op de cirkel is (0,866; 0,5). De normen voor en na de draaiing zijn gelijk: 0, 2, 2,5, 2,69 en 1,5. De laatste regel draait het hoekpunt (2, 0) naar (0, 2) en verschuift het naar (3, 3), en de 1 aan het eind staat er nog.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rotation():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Je eigen rotatiematrix

        `rotation(theta)` moet de rotatiematrix geven van een hoek `theta` in radialen. Vervang de vier keer `...`: `c` en `s` door de cosinus en de sinus van `theta`, met `np.cos` en `np.sin`, en de twee plekken in `np.array` waar een sinus komt. De eerste kolom is waar (1, 0) heen gaat, de tweede waar (0, 1) heen gaat. De check roept `rotation(np.pi / 2)` aan, een kwartslag, en probeert zes andere hoeken, waaronder 0 en meer dan een hele slag.
        """),
        L.task("Laat `rotation` voor elke `theta` [[cos θ, −sin θ], [sin θ, cos θ]] geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rotation():
    box_rotation = L.code_box("rotation", lines=9)
    box_rotation
    return (box_rotation,)


@app.cell(hide_code=True)
def check_rotation(box_rotation):
    result_rotation = L.check("rotation", box_rotation.value)
    result_rotation
    return (result_rotation,)


@app.cell(hide_code=True)
def hints_rotation():
    L.hints(
        "rotation",
        [
            "*Het idee* geeft de matrix. Welk getal heeft het minteken: rechtsboven of linksonder?",
            "Na een kwartslag staat (1, 0) op (0, 1) en (0, 1) op (−1, 0): dat zijn de twee kolommen van `rotation(np.pi / 2)`.",
            "`c = np.cos(theta)`, `s = np.sin(theta)` en `np.array([[c, ___], [s, c]])`",
        ],
        why="`np.array([[c, -s], [s, c]])` heeft (cos θ, sin θ) als eerste kolom, waar (1, 0) heen gaat, en (−sin θ, cos θ) als tweede, waar (0, 1) heen gaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_turn():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Draaien, dan verschuiven

        `turn_and_move(points, theta, t)` draait elke rij van `points` over `theta` om de oorsprong, en verschuift de rij dan met de translatievector `t`. De `rotation` van de course staat voor je klaar en geeft hetzelfde als je eigen versie. Vervang de twee keer `...`: in `turned` staan de gedraaide punten, en de functie geeft `turned` terug, verschoven met `t`. De check roept `turn_and_move(HOUSE, np.pi / 2, np.array([3.0, 1.0]))` aan, met het huisje uit het uitgewerkte voorbeeld als `HOUSE`, en probeert vijf andere gevallen, waaronder één los punt en drie punten.
        """),
        L.task("Draai alle rijen in één keer met één matrixproduct, en tel dan `t` op."),
    ])
    return


@app.cell(hide_code=True)
def exercise_turn():
    box_turn = L.code_box("turn-and-move", lines=5)
    box_turn
    return (box_turn,)


@app.cell(hide_code=True)
def check_turn(box_turn):
    result_turn = L.check("turn-and-move", box_turn.value)
    result_turn
    return (result_turn,)


@app.cell(hide_code=True)
def hints_turn():
    L.hints(
        "turn-and-move",
        [
            "Stap 3 en 4 van het recept: eerst draaien, dan verschuiven. Voor één punt `p` is een draaiing `rotation(theta) @ p`; hoe gaat dat met de punten als rijen?",
            "`points @ M.T` doet `M @ p` voor elke rij `p`, en broadcasting telt `t` op bij elke rij.",
            "`turned = points @ rotation(theta).___` en `return turned + ___`",
        ],
        why="`points @ rotation(theta).T` draait elke rij, zoals `rotation(theta) @ p` één punt draait, en `turned + t` verschuift daarna elke rij met `t`: eerst de draaiing, dan de verschuiving.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_frame():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Eén matrix voor de robotstofzuiger

        `frame_matrix(x, y, theta)` moet de matrix van 3 bij 3 geven, in homogene coördinaten, van een assenstelsel op (`x`, `y`), gedraaid over `theta`: eerst draaien, dan verschuiven. De draaiing staat er al, met `c` en `s` uit `np.cos` en `np.sin`. Vervang de vijf keer `...` in de laatste kolom en de onderste rij. De check roept `frame_matrix(2.0, 1.0, np.pi / 6)` aan, de robotstofzuiger uit deze les, en probeert vijf andere plekken en hoeken.
        """),
        L.task("Vul de laatste kolom en de onderste rij in, zodat de matrix maal (px, py, 1) het punt draait en er dan `x` en `y` bij optelt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_frame():
    box_frame = L.code_box("frame-matrix", lines=10)
    box_frame
    return (box_frame,)


@app.cell(hide_code=True)
def check_frame(box_frame):
    result_frame = L.check("frame-matrix", box_frame.value)
    result_frame
    return (result_frame,)


@app.cell(hide_code=True)
def hints_frame():
    L.hints(
        "frame-matrix",
        [
            "In het uitgewerkte voorbeeld gaf `[[0.0, -1.0, 3.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]]` een kwartslag en dan een verschuiving met (3, 1). Waar stonden de 3 en de 1?",
            "De laatste kolom komt de 1 van het punt tegen, en wat daar staat komt erbij na het draaien; de onderste rij hoort de 1 terug te geven.",
            "`[[c, -s, x], [s, c, ___], [0, 0, ___]]`",
        ],
        why="De laatste kolom (`x`, `y`, 1) telt `x` en `y` op na het draaien, en de onderste rij (0, 0, 1) houdt de extra coördinaat op 1, zodat je het punt opnieuw kunt draaien en verschuiven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chain():
    mo.md(r"""
    ### Oefening 4. Een assenstelsel op een assenstelsel
    """)
    return


@app.cell(hide_code=True)
def choice_chain_cell():
    choice_chain = L.choice(
        "chain",
        question="Het assenstelsel van de robotstofzuiger in de kamer is de matrix `A`. Op de stofzuiger zit een camera, en het assenstelsel van de camera in het assenstelsel van de stofzuiger is `B`. De camera ziet een punt `p`, in homogene coördinaten van het eigen assenstelsel. Welk product geeft dat punt in de kamer?",
        options={
            "right": "`A @ B @ p`",
            "swapped": "`B @ A @ p`",
            "sum": "`(A + B) @ p`",
        },
        correct="right",
        why={
            "right": "`B @ p` brengt het punt van het assenstelsel van de camera naar dat van de stofzuiger, en `A` brengt het van daar naar de kamer. Lees van rechts naar links: eerst de camera, dan de stofzuiger.",
            "swapped": "`A @ p` doet alsof de stofzuiger het punt in het eigen assenstelsel zag, en `B` draait en verschuift het dan nog eens, vanuit het verkeerde assenstelsel. Welke matrix moet als eerste op `p` werken?",
            "sum": "Twee matrices optellen doet geen stap na een andere stap: de onderste rij wordt (0, 0, 2), en de draaiingen tellen verkeerd op. Hoe doe je de ene stap na de andere?",
        },
    )
    choice_chain
    return (choice_chain,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In *La Géométrie* (1637) beschreef René Descartes krommen met vergelijkingen in twee getallen, zodat een vraag over een vorm een vraag over getallen werd; een assenstelsel met assen haaks op elkaar draagt nog altijd de naam van Descartes: cartesische coördinaten. In *Der barycentrische Calcul* (1827) beschreef August Ferdinand Möbius punten met coördinaten waarbij alleen de verhouding telt, het idee achter homogene coördinaten. In 1955 beschreven Jacques Denavit en Richard Hartenberg elk gewricht van een mechanisme met een matrix van 4 bij 4 van deze soort, in het *Journal of Applied Mechanics*: het product van de matrices van alle gewrichten zegt waar het eind van de keten is. Software voor robots gebruikt de notatie van Denavit en Hartenberg nog steeds, met één matrix per gewricht.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Schalen en draaien zijn matrices, en werken met het matrixproduct en de getransponeerde uit [Een matrix omklappen: de getransponeerde](/course/open/math-transpose?lang=nl): met de punten als rijen, `points @ R.T`. Verschuiven is broadcasting, zoals in [Broadcasting](/course/open/np-broadcasting?lang=nl): dezelfde vector opgeteld bij elke rij. Een draaiing houdt elke norm uit [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) gelijk, en de cosine similarity van een vector en dezelfde vector gedraaid over θ is cos θ. In het domein *Robotica en embodied AI* komen assenstelsels steeds terug: een robot zet wat de camera ziet om in coördinaten van de kamer en houdt de eigen plek bij. In de volgende les leert een model uit alleen tekst welk token er volgt: *Een language model voorspelt het volgende token*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_chain, result_frame, result_rotation, result_turn):
    L.wrap_up(result_rotation, result_turn, result_frame, choice_chain)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
