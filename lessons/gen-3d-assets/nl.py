# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-3d-assets. Route: course/route/lessen/generatief.yaml. Checks, de mesh, de tekening en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-3d-assets", "nl")
    C = L.checks   # de mesh van TripoSR, de functies van de course, de tekening en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) en [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_negative():
    quick_negative = L.choice(
        "quick-negative",
        question="Je wilt een beeld van een vuurtoren zonder boten. Waar hoort het woord *boats*?",
        options={
            "right": "In de negative prompt",
            "prompt": "In de prompt, als *no boats*",
            "seed": "Nergens: een andere seed haalt de boten weg",
            "late": "Aan het eind van een lange prompt, na token 75, waar de text encoder het woord niet meer leest",
        },
        correct="right",
        why={
            "right": "Bij elke stap rekent het model ook uit wat de negative prompt zou maken, en stuurt het beeld daarvan weg. Het beeld aan het begin van deze les had ook een negative prompt, om een tafel, een vloer en een schaduw weg te houden.",
            "prompt": "*no boats* in de prompt voegt het woord *boats* toe. Wat kreeg het beeld toen? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
            "seed": "Een seed verandert het willekeurige begin, niet de richting van het beeld. Welk deel van de invoer stuurt weg van wat er genoemd wordt? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
            "late": "Woorden na token 75 vallen weg: het model ziet zo'n woord nooit, en kan er ook niet van wegsturen. Waar hoort een woord waar het beeld van weg moet? Zie [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl).",
        },
    )
    quick_negative
    return (quick_negative,)


@app.cell(hide_code=True)
def quick_check_shapes():
    quick_shapes = L.choice(
        "quick-shapes",
        question="`points` is een array met shape (752, 3), en `m` een array met shape (3, 3). Wat geeft `points @ m`?",
        options={
            "right": "Een array met shape (752, 3)",
            "small": "Een array met shape (3, 3)",
            "big": "Een array met shape (752, 752)",
            "error": "Een fout, want 752 en 3 zijn niet hetzelfde getal, en de shapes passen niet",
        },
        correct="right",
        why={
            "right": "(752, 3) @ (3, 3) geeft (752, 3): de binnenste getallen zijn allebei 3, en de buitenste blijven. Elke rij van de uitkomst is één rij van `points` keer `m`, en één `@` doet alle 752 rijen tegelijk. In deze les draait dat alle punten van een object.",
            "small": "De uitkomst heeft evenveel rijen als de eerste array. Hoeveel rijen heeft `points`? Zie [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl).",
            "big": "Volgens de shape-regel geeft (n, k) @ (k, m) een (n, m). Hoeveel kolommen heeft `m`? Zie [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl).",
            "error": "Alleen de binnenste getallen moeten gelijk zijn: de 3 kolommen van `points` en de 3 rijen van `m`. Welke twee getallen vergelijkt de shape-regel? Zie [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl).",
        },
    )
    quick_shapes
    return (quick_shapes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een computerspel, een webwinkel met een stoel van elke kant, een 3D-printer voor een stuk speelgoed: elk van deze dingen vraagt om een object om rond te draaien, geen plat beeld. Zo'n object met de hand maken kost uren werk. Een **image-to-3D**-model maakt er een uit één beeld in een paar seconden, en **text-to-3D**-tools maken er een uit slechts een prompt. De meeste geven een mesh: punten in de ruimte, met driehoeken ertussen.

    In deze les laad je een mesh van TripoSR, een open image-to-3D-model, gemaakt uit één beeld: een beeld van de course, gemaakt met Stable Diffusion. Je draait de mesh met een matrix, tekent de mesh van elke kant, en vindt het deel dat het model nooit zag.

    **Een voorbeeld uit het dagelijks leven.** Kijk van voren naar een mok. De achterkant zie je niet, maar je zou verbaasd zijn zonder achterkant, of met een tweede oor daar. Je vult de achterkant in met alle mokken uit je herinnering. Een image-to-3D-model doet hetzelfde, met de 3D-objecten waarvan het model leerde.
    """)
    return


@app.cell(hide_code=True)
def predict_share():
    guess_share = L.guess(
        "share",
        question="TripoSR maakte een mesh van 1.500 driehoeken uit één beeld, van voren genomen. Hoeveel van deze driehoeken zijn volgens jou van de camera van dat beeld af gekeerd?",
        options={
            "right": "Ongeveer de helft: 728",
            "none": "Geen: het beeld toont elke driehoek",
            "few": "Ongeveer een tiende: 150",
            "most": "Bijna allemaal: 1.400, want een camera ziet weinig meer dan de omtrek van een object",
        },
        reveal="**Ongeveer de helft: 728,** 48,5% van de driehoeken. Deze driehoeken zijn van de camera af gekeerd, en het beeld toont er geen enkele van: het model verzon de vorm. Het model gokte zelfs nog meer, want een deel van de driehoeken naar de camera zit verstopt achter andere delen van het object. Verderop vind je de afgekeerde driehoeken zelf.",
    )
    guess_share
    return (guess_share,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Een mesh is punten en driehoeken.** Een **mesh** bewaart een object in 3D als twee arrays. `points` heeft een rij voor elk punt: de x (naar rechts), de y (omhoog) en de z (naar je toe, uit het scherm). `faces` heeft een rij voor elke driehoek: de rijnummers van de drie hoekpunten in `points`. De mesh van deze les heeft 752 punten en 1.500 driehoeken; aangrenzende driehoeken delen hoekpunten, en er zijn ongeveer half zo veel punten als driehoeken.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("nl"))
    return


@app.cell(hide_code=True)
def text_idea_turn():
    mo.md(r"""
    **Draaien is een matrixvermenigvuldiging.** Bij een draai om de verticale as houdt elk punt de eigen y, en gaan de x en de z rond in een cirkel. Voor een draai over een hoek met cosinus c en sinus s:

    - nieuwe x = c · x + s · z
    - nieuwe y = y
    - nieuwe z = c · z − s · x

    Met de punten als rijen van `points` doet één matrix dit voor alle punten tegelijk: `points @ matrix`. Elk getal van de uitkomst is het inproduct van een rij (één punt) met een kolom van de matrix, en elke kolom bevat de getallen van één formule. Zo'n matrix heet een **rotatiematrix**. Met een positieve hoek gaat de kant naar je toe naar rechts: bij 90 graden is c gelijk aan 0 en s gelijk aan 1, en het punt aan de voorkant, `[0, 0, 1]`, komt op `[1, 0, 0]`.

    **Welke driehoeken naar je toe gekeerd zijn.** De **normaal** van een driehoek is een pijl recht omhoog vanuit de driehoek. Met hoekpunten a, b en c geeft het **kruisproduct** van twee zijden de normaal: `np.cross(b - a, c - a)`. Programma's voor meshes zetten de hoekpunten van elke driehoek tegen de klok in, van buitenaf gezien, en de normaal wijst dan naar buiten. Een driehoek is naar je toe gekeerd als de normaal naar je toe wijst: als de z van de normaal boven 0 ligt.

    **Van ver naar dichtbij.** Een tekening heeft geen diepte: het laatst getekende bedekt wat er al stond. Je tekent van ver naar dichtbij, zoals een schilder eerst de lucht schildert en de boom op de voorgrond als laatste. De diepte van een driehoek is de gemiddelde z van de drie hoekpunten, en `np.argsort` geeft de rijnummers waarmee een array van klein naar groot gesorteerd wordt: de volgorde om de driehoeken in te tekenen.

    **Wat het model gokte.** Het beeld toont het object van voren, vanuit een camera op de z-as. Een van de camera afgekeerde driehoek kan niet in het beeld staan: TripoSR moest zo'n driehoek gokken, uit de 3D-objecten waarvan het model leerde.

    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **mesh** | een object in 3D als punten en de driehoeken ertussen | 752 punten, 1.500 driehoeken |
    | **rotatiematrix** | een matrix om punten mee te draaien; hier om de verticale as | `points @ rotation(90)` |
    | **normaal** | een pijl recht omhoog vanuit een driehoek; hier wijst de pijl naar buiten | de normaal van de voorkant van de piramide wijst naar je toe |
    | **kruisproduct** | van twee pijlen: een derde pijl, loodrecht op allebei | `np.cross([1, 0, 0], [0, 1, 0])` geeft `[0, 0, 1]` |
    | **image-to-3D** | een model voor een 3D-object uit één beeld | TripoSR |
    | **text-to-3D** | een model of een tool voor een 3D-object uit een prompt | DreamFusion |
    | `np.radians(angle)` | een hoek in graden als radialen, nodig voor `np.cos` en `np.sin` | `np.radians(180)` is π, ongeveer 3,14 |
    | `np.argsort(depth)` | de rijnummers waarmee `depth` van klein naar groot gesorteerd wordt | `np.argsort([5, 1, 3])` geeft `[1, 2, 0]` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo draai en teken je een mesh:

    1. Maak de rotatiematrix: c en s van de hoek in radialen, met de getallen van elke formule in een kolom.
    2. Draai: `points @` de matrix geeft elk punt de nieuwe plek.
    3. Zoek de driehoeken naar je toe: de z van de normaal ligt boven 0.
    4. Sorteer de driehoeken op de gemiddelde z van de hoekpunten, van ver naar dichtbij.
    5. Teken de driehoeken naar je toe, in deze volgorde.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept voor een halve draai, op een piramide van 4 punten en 4 driehoeken. Bij 180 graden is c gelijk aan −1 en s gelijk aan 0, en de matrix heeft geen sinus nodig. Daarna de hoekpunten van elke driehoek, voor stap 4. Voer de cel uit.
    """)
    return


@app.cell
def example_pyramid():
    import numpy as np

    pyramid = np.array([[0.0, 1.0, 0.0], [-1.0, -1.0, 1.0],
                        [1.0, -1.0, 1.0], [0.0, -1.0, -1.0]])
    pyramid_faces = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 1], [1, 3, 2]])
    half_turn = np.array([[-1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, -1.0]])
    behind = pyramid @ half_turn     # alle 4 punten tegelijk gedraaid
    print(behind[1])
    corners = behind[pyramid_faces]  # voor elke driehoek de drie hoekpunten
    print(corners.shape)
    print(corners[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Punt 1 stond linksvoor, `[-1, -1, 1]`; na de halve draai staat het punt rechtsachter, `[1, -1, -1]`: x en z kregen het andere teken, en y bleef. Indexeren van `behind` met de hele array `pyramid_faces` geeft een array met shape (4, 3, 3): voor elk van de 4 driehoeken de 3 hoekpunten, elk met een x, een y en een z. `corners[0]` bevat de hoekpunten van driehoek 0, en `corners[:, :, 2]` bevat de z van elk hoekpunt van elke driehoek, een array met shape (4, 3).
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rotation():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Bouw de rotatiematrix

        `rotation(angle)` maakt de matrix voor een draai over `angle` graden om de verticale as. `np.cos` en `np.sin` rekenen in radialen, niet in graden: een hele slag is 2π radialen, en `np.radians` maakt radialen van graden. Vervang de eerste `...`: `a` is de hoek in radialen. De regel daarna geeft `c` en `s`, de cosinus en de sinus van `a`. Vul daarna de bovenste en de onderste rij van de matrix in `np.array` in; de middelste rij staat er al, want y verandert nooit. Kolom 0 bevat de getallen van de nieuwe x, c · x + s · z, en kolom 2 de getallen van de nieuwe z, c · z − s · x. Rij 0 bevat waarmee x vermenigvuldigd wordt, rij 2 waarmee z vermenigvuldigd wordt.

        De check roept `rotation(90)` aan: daarmee hoort het punt aan de voorkant, `[0, 0, 1]`, op `[1, 0, 0]` te komen, rechts. Daarna nog vier hoeken: 0, 30, −45 en 180.
        """),
        L.task("Maak radialen van de hoek, en vul de bovenste en onderste rij in, met in elke kolom één formule."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rotation():
    box_rotation = L.code_box("rotation", lines=6)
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
            "Stap 1 van het recept. `np.radians(180)` is π, ongeveer 3,14. Welke naam bevat de hoek in graden?",
            "Rij 0 bevat waarmee x vermenigvuldigd wordt in elke formule: in de nieuwe x is dat c, in de nieuwe y 0. Waarmee wordt x vermenigvuldigd in de nieuwe z? Rij 2 werkt net zo voor z.",
            "`    a = np.radians(___)`, `    return np.array([[c, 0.0, ___],` en `                     [___, 0.0, c]])`",
        ],
        why="`np.radians(angle)` maakt radialen van de graden, en de rijen `[c, 0.0, -s]` en `[s, 0.0, c]` zetten elke formule in de eigen kolom: bij 90 graden komt de voorkant `[0, 0, 1]` op `[1, 0, 0]`, rechts.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_turn():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Draai alle punten tegelijk

        `turn(points, angle)` geeft elk punt van `points` gedraaid over `angle` graden. Elke rij van `points` is één punt, en één matrixvermenigvuldiging draait alle punten, met de matrix `rotation(angle)` rechts van `@`. Vervang de `...` door dit product. Hier is `rotation` de versie van de course van je oefening 1.

        De check roept `turn(pyramid, 90)` aan, met de piramide uit het uitgewerkte voorbeeld: na een kwartslag hoort het punt linksvoor, `[-1, -1, 1]`, rechtsvoor te komen, op `[1, -1, 1]`. Daarna nog vier: alle 752 `points` van het object over 30 graden, de piramide over 0 en over −90, en het object over 180.
        """),
        L.task("Draai alle punten met één matrixvermenigvuldiging."),
    ])
    return


@app.cell(hide_code=True)
def exercise_turn():
    box_turn = L.code_box("turn", lines=2)
    box_turn
    return (box_turn,)


@app.cell(hide_code=True)
def check_turn(box_turn):
    result_turn = L.check("turn", box_turn.value)
    result_turn
    return (result_turn,)


@app.cell(hide_code=True)
def hints_turn():
    L.hints(
        "turn",
        [
            "Stap 2 van het recept. In het uitgewerkte voorbeeld draaide `pyramid @ half_turn` alle 4 punten tegelijk.",
            "De punten zijn de rijen, en `points` komt eerst: (4, 3) @ (3, 3) geeft (4, 3), met in elke rij één gedraaid punt.",
            "`    return points @ ___`",
        ],
        why="`points @ rotation(angle)` draait elke rij van `points` in één matrixvermenigvuldiging: voor het object geeft (752, 3) @ (3, 3) een (752, 3).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_facing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Zoek de driehoeken naar je toe

        `facing(points, faces)` geeft voor elke driehoek `True` als de driehoek naar de camera gekeerd is, en `False` als de driehoek ervan af gekeerd is. De eerste regels pakken de hoekpunten: `faces[:, 0]` bevat het rijnummer van het eerste hoekpunt van elke driehoek, en `points[faces[:, 0]]` geeft deze hoekpunten, één rij per driehoek, in `a`; `b` en `c` bevatten het tweede en het derde hoekpunt. Vervang de eerste `...`: `normal` is `np.cross` van de zijden `b - a` en `c - a`, een normaal voor elke driehoek tegelijk. Vervang de tweede `...` door wat de functie teruggeeft: of de z van elke normaal, de kolom `normal[:, 2]`, boven 0 ligt.

        De check roept `facing(pyramid, pyramid_faces)` aan: `[True, False, False, False]` hoort terug te komen. Alleen de voorkant van de piramide is naar je toe gekeerd; twee driehoeken zijn van je af gekeerd, en de onderkant zie je van de zijkant. Daarna nog drie: het object, de piramide omgedraaid (`back`), en het object na een kwartslag (`side`).
        """),
        L.task("Maak de normaal van elke driehoek met het kruisproduct, en geef terug of de z boven 0 ligt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_facing():
    box_facing = L.code_box("facing", lines=6)
    box_facing
    return (box_facing,)


@app.cell(hide_code=True)
def check_facing(box_facing):
    result_facing = L.check("facing", box_facing.value)
    result_facing
    return (result_facing,)


@app.cell(hide_code=True)
def hints_facing():
    L.hints(
        "facing",
        [
            "Stap 3 van het recept. `np.cross` krijgt twee arrays met een rij voor elke driehoek, en geeft het kruisproduct van elk paar rijen.",
            "Beide zijden beginnen bij hoekpunt `a`: `b - a` en `c - a`, in deze volgorde. De z van elke normaal is de kolom `normal[:, 2]`, en `> 0` vergelijkt alle z's tegelijk.",
            "`    normal = np.cross(b - a, ___)` en `    return normal[:, ___] > 0`",
        ],
        why="`np.cross(b - a, c - a)` geeft een normaal voor elke driehoek, naar buiten gericht, en `normal[:, 2] > 0` is `True` waar de normaal naar je toe wijst: bij 772 van de 1.500 driehoeken van het object.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_draw_order():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. Sorteer van ver naar dichtbij

        `draw_order(points, faces)` geeft de rijnummers van de driehoeken in de volgorde om te tekenen: de verre eerst. `corners = points[faces]` geeft de hoekpunten van elke driehoek tegelijk, zoals in het uitgewerkte voorbeeld. Vervang de eerste `...`: `depth` is de gemiddelde z van de drie hoekpunten van elke driehoek, `corners[:, :, 2]` met `.mean` over as 1. Vervang de tweede `...` door de volgorde: `np.argsort` van `depth`, van klein naar groot, en zo van ver naar dichtbij.

        De check roept `draw_order(turned, pyramid_faces)` aan, waarbij `turned` de piramide is na een draai over 30 graden: `[1, 2, 3, 0]` hoort terug te komen, want driehoek 1 ligt het verst weg en driehoek 0 het dichtst bij. Daarna nog twee: het object zoals het staat, en het object na een kwartslag (`side`).
        """),
        L.task("Neem de gemiddelde z van de hoekpunten van elke driehoek, en geef de rijnummers terug van ver naar dichtbij."),
    ])
    return


@app.cell(hide_code=True)
def exercise_draw_order():
    box_draw_order = L.code_box("draw_order", lines=4)
    box_draw_order
    return (box_draw_order,)


@app.cell(hide_code=True)
def check_draw_order(box_draw_order):
    result_draw_order = L.check("draw_order", box_draw_order.value)
    result_draw_order
    return (result_draw_order,)


@app.cell(hide_code=True)
def hints_draw_order():
    L.hints(
        "draw_order",
        [
            "Stap 4 van het recept. In het uitgewerkte voorbeeld bevatte `corners[0]` de drie hoekpunten van driehoek 0, en `corners[:, :, 2]` de z van elk hoekpunt, één rij per driehoek.",
            "`.mean(axis=1)` neemt het gemiddelde van elke rij: één diepte per driehoek. `np.argsort` geeft daarna de rijnummers van de kleinste diepte, de verste, tot de grootste.",
            "`    depth = corners[:, :, 2].mean(axis=___)` en `    return np.argsort(___)`",
        ],
        why="`corners[:, :, 2].mean(axis=1)` geeft de diepte van elke driehoek, en `np.argsort(depth)` de volgorde van ver naar dichtbij: `[1, 2, 3, 0]` voor de gedraaide piramide.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Draai het object zelf

    De slider draait het object rond. Grijze driehoeken stonden in het beeld; blauwe waren van de camera af gekeerd, en TripoSR verzon de vorm. Draai naar 180 graden en je ziet een achterkant zonder tekenaar of foto. De tekening gebruikt je eigen `turn`, `facing` en `draw_order` zodra deze functies door de check komen.
    """)
    return


@app.cell(hide_code=True)
def explore_angle():
    explore_turn = mo.ui.slider(C.RANGE[0], C.RANGE[1], step=C.RANGE[2], value=45, show_value=True, label="Draaien over (graden)")
    explore_turn
    return (explore_turn,)


@app.cell(hide_code=True)
def explore_picture(box_draw_order, box_facing, box_turn, explore_turn):
    mo.Html(C.explore_html(explore_turn.value, L.lang, C.learner_fn("turn", box_turn.value),
                           C.learner_fn("facing", box_facing.value), C.learner_fn("draw_order", box_draw_order.value)))
    return


@app.cell(hide_code=True)
def text_back():
    mo.md(r"""
    ### Oefening 5. Waar de achterkant vandaan komt
    """)
    return


@app.cell(hide_code=True)
def choice_back_cell():
    choice_back = L.choice(
        "back",
        question="Omgedraaid heeft de vuurtoren een achterkant, in het blauw, en het beeld liet deze achterkant nooit zien. Waar haalde TripoSR de achterkant vandaan?",
        options={
            "right": "Uit wat het model leerde van veel 3D-objecten",
            "mirror": "Het model spiegelde de voorkant naar achteren",
            "web": "Het model zocht foto's van de achterkant op internet",
            "pixels": "Uit het beeld zelf: Stable Diffusion verstopte de achterkant in pixels, te zwak om te zien",
        },
        correct="right",
        why={
            "right": "TripoSR leerde van veel 3D-objecten hoe de achterkant van een object er meestal uitziet bij een bepaalde voorkant. De gok is een waarschijnlijke achterkant, geen echte: deze speelgoedvuurtoren heeft nooit bestaan, en heeft helemaal geen echte achterkant.",
            "mirror": "Een spiegel zou de strepen en de lantaarn van de voorkant naar de achterkant kopiëren, bij elk object. Waar kan een model anders een achterkant vandaan halen, na duizenden objecten van elke kant?",
            "web": "TripoSR draait op een computer met slechts het beeld en de weights, zonder verbinding. Wat zit er in deze weights?",
            "pixels": "Een beeld bevat slechts wat de camera ziet: elke pixel is een kleur aan de voorkant. Wat brengt TripoSR mee naast het beeld?",
        },
    )
    choice_back
    return (choice_back,)


@app.cell(hide_code=True)
def text_big_models():
    mo.md(r"""
    ### Wat de grote 3D-modellen doen

    TripoSR, van Stability AI en Tripo AI, verscheen in 2024 (Tochilkin en anderen). Het is een model van ongeveer 420 miljoen parameters, gebouwd op transformers, en het maakt een 3D-object uit één beeld in één keer: zonder stappen van ruis weghalen, en zonder optimalisatie per object. TripoSR doet er minder dan een halve seconde over op een A100, een sterke GPU voor datacenters; op de processor van de computer waarop de mesh van deze les gemaakt is, kostte het 10 seconden. Het model leerde van 3D-objecten uit Objaverse, een grote verzameling 3D-modellen van het web, en daar komt de gok van de achterkant vandaan. De code en de weights zijn open, onder de MIT-licentie.

    Text-to-3D kan zelfs zonder 3D-trainingsdata. DreamFusion (Poole en anderen, 2022) begint bij een willekeurig 3D-object, bewaard in een klein neural network, en verbetert het object met gradient descent. Steeds opnieuw tekent DreamFusion het object van een willekeurige kant, en een text-to-image-model in 2D, een diffusion model, zegt hoe dat beeld moet veranderen om beter bij de prompt te passen. Volgens de makers is er geen 3D-trainingsdata nodig, en geen aanpassing aan het diffusion model. Elk object kost veel stappen, veel meer dan de ene keer van TripoSR.

    ### Oefening 6. Text-to-3D zonder 3D-data
    """)
    return


@app.cell(hide_code=True)
def choice_tools_cell():
    choice_tools = L.choice(
        "tools",
        question="DreamFusion maakt een 3D-object uit een prompt, zonder 3D-trainingsdata. Wat vertelt DreamFusion hoe het object eruit hoort te zien?",
        options={
            "right": "Een text-to-image-model in 2D, een diffusion model",
            "library": "Een bibliotheek van 3D-objecten om van te kopiëren",
            "picture": "Eén beeld bij de prompt, omgezet in een mesh zoals bij TripoSR",
            "words": "De woorden van de prompt, elk opgezocht in een vaste lijst van DreamFusion, met één vorm per woord",
        },
        correct="right",
        why={
            "right": "DreamFusion tekent het object van een willekeurige kant, het diffusion model zegt hoe dat beeld moet veranderen om bij de prompt te passen, en gradient descent verschuift het object in deze richting, stap voor stap. Het diffusion model zag slechts platte beelden, en toch vormen de oordelen van elke kant samen een 3D-object.",
            "library": "DreamFusion heeft helemaal geen 3D-trainingsdata nodig. Welk model gebruikte DreamFusion, getraind op platte beelden?",
            "picture": "Dat is image-to-3D, vanaf één kant. Wat beoordeelt het object van DreamFusion vanaf veel kanten?",
            "words": "Een prompt bevat geen vormen, en DreamFusion heeft geen lijst met vormen. Welk model uit de tekst weet hoe een beeld bij een prompt eruit hoort te zien?",
        },
    )
    choice_tools
    return (choice_tools,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Het beeld aan het begin van deze les kwam uit een prompt en een negative prompt, zoals in [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl). Het object draaien is één matrixvermenigvuldiging voor alle punten, met de shape-regel uit [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl): (752, 3) @ (3, 3) geeft (752, 3). De normaal van een driehoek komt uit een kruisproduct, en de diepte is een gemiddelde, gesorteerd met `np.argsort`. Ongeveer de helft van het object was van de camera af gekeerd: het model gokte ongeveer de helft van wat het maakte, en meer waar delen achter andere delen verstopt zitten.

    Dit is de laatste les van de basis van Generatieve AI. Je maakte beelden met een prompt en stuurde de beelden bij met een negative prompt en een schets, trainde een GAN en een klein diffusion model, liet CLIP beelden beoordelen, speelde in een world model, en draaide een object rond dat voor de helft gegokt was. Voorbij de basis bouwt dit domein een autoencoder, een VAE, een GAN en een diffusion model op Fashion-MNIST, en daarna een diffusion model dat een klasse volgt met classifier-free guidance, en flow matching.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_back, choice_tools, result_draw_order, result_facing, result_rotation, result_turn):
    L.wrap_up(result_rotation, result_turn, result_facing, result_draw_order, choice_back, choice_tools)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
