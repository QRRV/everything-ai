# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-grid-planning. Route: course/route/lessen/robotica.yaml. Checks, de kamer, de lidarpunten, de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-grid-planning", "nl")
    C = L.checks   # de kamer, de lidarpunten, en occupancy, inflate en astar van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl) en [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_f():
    quick_f = L.choice(
        "quick-f",
        question="A\\* haalt het pad met de kleinste f = g + h uit de frontier. Een pad zette tot nu toe 6 stappen, en h schat er nog 4 tot het doel. Wat is de f van dit pad?",
        options={
            "right": "10",
            "g": "6, de stappen van het pad tot nu toe",
            "h": "4, de stappen nog te gaan",
        },
        correct="right",
        why={
            "right": "f = g + h = 6 + 4 = 10: de stappen tot nu toe plus de schatting van de stappen nog te gaan.",
            "g": "Dat is alleen g, de stappen tot nu toe: wat telt A\\* daarbij op? Zie [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl).",
            "h": "Dat is alleen h, de schatting van de stappen nog te gaan: wat telt A\\* daarbij op? Zie [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl).",
        },
    )
    quick_f
    return (quick_f,)


@app.cell(hide_code=True)
def quick_check_ray():
    quick_ray = L.choice(
        "quick-ray",
        question="Een lidarstraal onder 90°, recht naar links van de robot, meet 2 m. Waar ligt dat punt in het assenstelsel van de robot, met x recht vooruit en y naar links?",
        options={
            "right": "(0, 2)",
            "x": "(2, 0), want x is de gemeten afstand van de straal",
            "angle": "(2, 90)",
        },
        correct="right",
        why={
            "right": "x = 2 · cos 90° = 0 en y = 2 · sin 90° = 2: het punt ligt 2 m links van de robot.",
            "x": "x wijst recht vooruit, en deze straal gaat naar links: wat zijn 2 · cos 90° en 2 · sin 90°? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
            "angle": "Een punt in het assenstelsel van de robot is een x en een y in meters, geen afstand en hoek: wat zijn 2 · cos 90° en 2 · sin 90°? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
        },
    )
    quick_ray
    return (quick_ray,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een robot in een huis of een magazijn kan niet zomaar recht op het doel af rijden: muren, deuren en meubels staan in de weg. De robot heeft een kaart nodig, en een manier om op de kaart een route te zoeken. In [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) maakte een lidar punten van afstanden; in [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl) vond A\* de kortste weg door een doolhof. Deze les zet de twee bij elkaar: de punten worden een kaart van cellen, en A\* zoekt op de kaart. Er komt één ding bij: een robot heeft een breedte, en een pad dat langs een deurpost schampt, werkt niet voor een robot van 60 cm breed. Robotstofzuigers, magazijnrobots en bezorgrobots plannen op zulke kaarten.

    **Een voorbeeld uit het dagelijks leven.** Wil je een bank een kamer in krijgen, dan kijk je op de plattegrond: waar de muren en de kasten staan, en door welke deuren de bank past. Een deur van 70 cm is breed genoeg voor jou, en te smal voor een bank van 90 cm: de route voor jou werkt niet voor de bank.
    """)
    return


@app.cell(hide_code=True)
def predict_corner():
    guess_corner = L.guess(
        "corner",
        question="A\\* zoekt op een kaart van de kamer het kortste pad van de start naar het doel, en ziet de robot als een punt. Hoe ver blijft dat pad van de post van de smalle deur?",
        options={
            "right": "Het schampt langs: door de cel vlak naast de post",
            "radius": "Zo'n 30 cm, de straal van de robot, want A\\* weet hoe breed de robot is",
            "half": "Zo'n halve meter, want A\\* blijft weg bij muren",
        },
        reveal="**Het schampt langs: door de cel vlak naast de post.** A\\* kent alleen vrije en bezette cellen, en het kortste pad loopt zo dicht langs elke hoek als de cellen toelaten: door de smalle deur gaat het pad één cel naast de post langs, op 10 cm. Een ronde robot met een straal van 0,3 m zou de post 20 cm overlappen.",
    )
    guess_corner
    return (guess_corner,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        De kamer van deze les is 6 m breed en 4 m diep. Op x = 3,05 m loopt een muur dwars door de kamer, met een smalle deur van 70 cm en een brede deur van 1,1 m, en in de rechterhelft staat een kast. De robot reed één keer door de kamer en zette elke lidarscan om in punten in het assenstelsel van de kamer, met x langs de breedte en y langs de diepte: 809 punten in `POINTS`, op elke muur en op de kast.

        Een **occupancy grid** deelt de vloer op in vierkante cellen, hier van 10 bij 10 cm: 40 rijen en 60 kolommen. Een cel met een lidarpunt erin is bezet, 1; elke andere cel is vrij, 0. Een punt (x, y) ligt in rij `int(y / 0.1)` en kolom `int(x / 0.1)`: het punt (3,05; 0,75), aan het eind van de onderste post van de smalle deur, komt in rij 7, kolom 30. Echte occupancy grids bewaren de kans dat een cel bezet is, opgebouwd uit veel scans; hier is een cel gewoon bezet of vrij.

        Dan A\*, zoals in [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl): de cellen zijn de states, en de robot gaat van een cel naar een van de acht buren. Een rechte stap kost 1 cel, 10 cm; een schuine stap kost √2 ≈ 1,41 cel, volgens Pythagoras: 1² + 1² = 2. De schatting h is de afstand in een rechte lijn tot het doel, en is nooit meer dan de echte weg.

        A\* ziet de robot als een punt, en het kortste pad schampt langs elke hoek. Een echte robot heeft een straal, hier 0,3 m: een ronde robot van 60 cm breed. **Obstacle inflation** (obstakels vergroten) maakt elke bezette cel groter met de straal van de robot: elke cel binnen 3 cellen van een bezette cel gaat ook dicht. Overal waar het midden van de robot op het vergrote raster kan komen, blijft de hele robot vrij van de muren, en daar mag A\* de robot als een punt zien.

        Hieronder de smalle deur van dichtbij, A\* voor een punt, en A\* op het raster vergroot met 0,3 m.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        Voor een punt vindt A\* 4,32 m door de smalle deur, en het pad gaat in de cel naast de post langs: de paarse robot daar overlapt de post. Vergroot met 3 cellen zijn 1040 van de 2400 cellen dicht voor het midden van de robot, en blijft er in de smalle deur één rij vrij. Het pad is 4,66 m in plaats van 4,32 m, en houdt de robot overal vrij van de muren.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **occupancy grid** | een kaart van de vloer in vierkante cellen, elk bezet (1) of vrij (0); echte occupancy grids bewaren de kans dat een cel bezet is | `grid[row, col]` |
        | cel | een vierkant van de vloer, hier 10 bij 10 cm; de rij volgt uit y, de kolom uit x | `int(y / CELL)`, `int(x / CELL)` |
        | **obstacle inflation** | elke bezette cel groter maken met de straal van de robot, zodat de robot een punt mag zijn | `inflate(grid, radius)` |
        | schuine stap | één rij en één kolom tegelijk; kost √2 ≈ 1,41 cel | `np.linalg.norm([1, 1])` |
        | kopie van een raster | een nieuw raster met dezelfde waarden, om te veranderen zonder het oude raster te veranderen | `grid.copy()` |
        """),
        L.watch_out("De straal gaat in hele cellen, naar boven afgerond, nooit naar beneden: een robot van 0,25 m heeft 3 cellen van 10 cm nodig, en met 2 schuurt de robot langs de muren. Een grof raster maakt de muren ook dikker dan in het echt: een cel telt als bezet, ook als een punt op de rand van de cel ligt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo plan je een pad voor een ronde robot vanuit de punten van de lidar:

    1. Maak een raster van nullen, één cel voor elke 10 bij 10 cm vloer.
    2. Zet voor elk lidarpunt de cel op 1: de rij uit y, de kolom uit x.
    3. Maak elke bezette cel groter met de straal van de robot, in hele cellen, naar boven afgerond: sluit elke cel binnen de straal.
    4. Laat A\* over de vrije cellen zoeken van de start naar het doel, met acht stappen: een rechte stap kost 1, een schuine √2.
    5. Vindt A\* geen pad, dan bestaat er geen weg voor een robot van deze breedte: kies een ander doel, of een kleinere robot.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel doet drie kleine stukjes van het recept: de cel van het punt (3,05; 0,75) voor stap 2, de kosten van een schuine stap voor stap 4, en voor stap 3 of twee cellen binnen een straal van 3 cellen liggen. Voer de cel uit.
    """)
    return


@app.cell
def example_cells():
    import numpy as np

    _x, _y = 3.05, 0.75
    print(int(_y / 0.1), int(_x / 0.1))

    print(round(np.linalg.norm([1, 1]), 4))

    print(2 * 2 + 2 * 2 <= 3 * 3, 3 * 3 + 1 * 1 <= 3 * 3)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het punt (3,05; 0,75) komt in rij 7, kolom 30: 0,75 / 0,1 = 7,5 en 3,05 / 0,1 = 30,5, en `int` hakt de decimalen eraf. Een schuine stap kost 1,4142 cel, 14 cm. Bij een straal van 3 cellen ligt de cel 2 rijen en 2 kolommen verderop binnen bereik, want 2 · 2 + 2 · 2 = 8 is hooguit 9, en de cel 3 rijen en 1 kolom verderop niet, want 10 is meer dan 9: de robot is rond, en de hoeken van het vierkant rond de robot blijven vrij.

    Hieronder de kamer met elk obstakel vergroot met de straal van de robot, van 0 tot 0,6 m, en het pad dat A\* vindt. Sleep de schuif.
    """)
    return


@app.cell(hide_code=True)
def explore_radius_cell():
    explore_radius = L.explore("radius", "Straal van de robot (m)", lambda _v: C.radius_frame(_v, L.lang), start=0.3,
                               values=list(C.RADII_M), role="",
                               task="Zoek de breedste robot met nog een weg van de start naar het doel.")
    explore_radius
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Een robot zonder breedte rijdt 4,32 m. Tot een straal van 0,3 m past de robot door de smalle deur, en wordt het pad met elke 10 cm langer: 4,41, 4,49 en 4,66 m. Bij 0,4 m is de robot 80 cm breed: de smalle deur van 70 cm gaat dicht, en de robot neemt de brede deur, over 6,51 m. Bij 0,5 m past de robot nog door de brede deur van 1,1 m, over 6,83 m. Bij 0,6 m gaan beide deuren dicht, en vindt A\* geen pad: de breedste robot met een weg naar het doel heeft een straal van 0,5 m.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_grid():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van punten naar cellen

        `occupancy(points)` krijgt de lidarpunten, een array met één rij (x, y) per punt in meters, en moet het occupancy `grid` teruggeven: `ROWS` = 40 rijen en `COLS` = 60 kolommen met nullen van het type `int`, gemaakt met `np.zeros`, met een 1 in elke cel met een punt erin. De loop `for x, y in points` neemt de punten een voor een. Vervang de twee keer `...`: de rij `row` en de kolom `col` van de cel van het punt, met `CELL` = 0,1, de grootte van een cel in meters. De check roept `occupancy(POINTS)` aan en probeert vier eigen sets punten. Het plaatje tekent je raster met de punten erop.
        """),
        L.task("Vul de twee keer `...` in, zodat `occupancy` de punten omzet in een occupancy grid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_grid():
    box_grid = L.code_box("grid", lines=12)
    box_grid
    return (box_grid,)


@app.cell(hide_code=True)
def check_grid(box_grid):
    result_grid = L.check("grid", box_grid.value)
    result_grid
    return (result_grid,)


@app.cell(hide_code=True)
def hints_grid():
    L.hints(
        "grid",
        [
            "Stap 2 van het recept. In het uitgewerkte voorbeeld kreeg het punt (3,05; 0,75) rij 7 en kolom 30: welke coördinaat gaf de rij, en waardoor deelde het voorbeeld?",
            "De rij komt uit `y` en de kolom uit `x`, elk gedeeld door `CELL`. `int` hakt de decimalen eraf: `int(7.5)` is 7.",
            "`row = int(y / CELL)` en `col = ___`",
        ],
        why="`row = int(y / CELL)` en `col = int(x / CELL)`: het punt (3,05; 0,75) krijgt rij 7 en kolom 30, en de 809 punten van de kamer vullen 242 van de 2400 cellen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_inflate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Obstakels vergroten

        `inflate(grid, radius)` krijgt een occupancy `grid` en de straal `radius` van de robot in cellen, en moet `grown` teruggeven: het raster met elke cel binnen `radius` van een bezette cel op 1. `rows, cols = grid.shape` geeft de grootte van het raster. De loops gaan over elke `row` in `range(rows)` en elke `col` in `range(cols)`, en rond elke bezette cel over elke verschuiving `dr` en `dc` van `-radius` tot `radius`; `r` en `c` zijn de cel op de verschuiving, en het eind van de voorwaarde houdt de cel binnen het raster. Vervang de twee keer `...`: `grown` begint als kopie van het raster, en een cel gaat dicht als de cel binnen `radius` van de bezette cel ligt, volgens Pythagoras. De check roept `inflate(GRID, 3)` aan, met `GRID` het occupancy grid van de kamer, en probeert zes andere rasters en stralen. Het plaatje tekent je vergrote raster.
        """),
        L.task("Vul de twee keer `...` in, zodat `inflate` elke bezette cel groter maakt met de straal van de robot."),
    ])
    return


@app.cell(hide_code=True)
def exercise_inflate():
    box_inflate = L.code_box("inflate", lines=14)
    box_inflate
    return (box_inflate,)


@app.cell(hide_code=True)
def check_inflate(box_inflate):
    result_inflate = L.check("inflate", box_inflate.value)
    result_inflate
    return (result_inflate,)


@app.cell(hide_code=True)
def hints_inflate():
    L.hints(
        "inflate",
        [
            "In het uitgewerkte voorbeeld lag de cel 2 rijen en 2 kolommen verderop binnen een straal van 3, en de cel 3 rijen en 1 kolom verderop niet. Wat vergeleek het voorbeeld?",
            "`grown` moet een eigen raster zijn, anders groeit elke gesloten cel opnieuw: `grid.copy()`. Een cel `dr` rijen en `dc` kolommen verderop ligt binnen `radius` als `dr * dr + dc * dc` hooguit `radius * radius` is.",
            "`grown = grid.copy()` en `if ___ and 0 <= r < rows and 0 <= c < cols:`",
        ],
        why="`grown = grid.copy()` en `dr * dr + dc * dc <= radius * radius`: vergroot met 3 cellen zijn 1040 van de 2400 cellen dicht. Zonder kopie groeien de gesloten cellen opnieuw, en groeien de muren door de hele kamer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_astar():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. A\* met schuine stappen

        `astar(grid, start, goal)` is de A\* van [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl) op een raster: `start` en `goal` zijn cellen (rij, kolom), en de functie moet het kortste pad `path` teruggeven als lijst cellen, of `None` als er geen pad bestaat. Elk item van de `frontier` is (`f`, `g`, `path`), en `heapq` haalt het item met de kleinste `f` eruit; `done` is de `set` met de al uitgebreide cellen, en de loop gaat door zolang `len(frontier)` meer dan 0 is. `h(cell, goal)` is de afstand in een rechte lijn van een cel `cell` tot het doel, met `np.linalg.norm`. Voor elke stap `dr`, `dc` in `MOVES` is `nxt` de buur, en de voorwaarde houdt de buur binnen de `rows` en `cols` van het raster en op een vrije cel. Vervang de drie keer `...`: de vier schuine stappen in `MOVES`, de kosten `step` van de stap, en `g_next`, de lengte van het nieuwe pad. De check roept `astar(GROWN, (10, 10), (7, 52))` aan, met `GROWN` het raster van de kamer vergroot met 3 cellen, en probeert zeven andere rasters en cellen, met een raster waarin beide deuren dicht zijn. Het plaatje tekent je pad.
        """),
        L.task("Vul de drie keer `...` in, zodat `astar` het kortste pad vindt met acht stappen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_astar():
    box_astar = L.code_box("astar", lines=30)
    box_astar
    return (box_astar,)


@app.cell(hide_code=True)
def check_astar(box_astar):
    result_astar = L.check("astar", box_astar.value)
    result_astar
    return (result_astar,)


@app.cell(hide_code=True)
def hints_astar():
    L.hints(
        "astar",
        [
            "Een schuine stap gaat één rij en één kolom tegelijk. Welke vier (dr, dc) zijn dat, en hoe lang is zo'n stap volgens Pythagoras?",
            "De vier schuine stappen zijn (-1, -1), (-1, 1), (1, -1) en (1, 1). `np.linalg.norm([dr, dc])` geeft 1 voor een rechte stap en 1,41 voor een schuine. Het nieuwe pad is zo lang als het oude, `g`, plus de stap.",
            "`step = np.linalg.norm([dr, dc])` en `g_next = ___`",
        ],
        why="`MOVES` krijgt `(-1, -1), (-1, 1), (1, -1), (1, 1)`, `step = np.linalg.norm([dr, dc])` en `g_next = g + step`: op het vergrote raster is het pad 4,66 m. Kost elke stap 1, dan lijkt een zigzag van schuine stappen voor A\\* even kort als een rechte lijn, en wordt het pad 4,90 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_no_path():
    mo.md(r"""
    ### Oefening 4. Geen pad
    """)
    return


@app.cell(hide_code=True)
def choice_no_path_cell():
    choice_no_path = L.choice(
        "no-path",
        question="Vergroot met 6 cellen, voor een robot met een straal van 0,6 m, zijn beide deuren dicht, en geeft A\\* `None`. Wat zegt dat?",
        options={
            "right": "Een robot van deze breedte kan het doel niet halen",
            "time": "A\\* gaf te vroeg op: met meer tijd zou A\\* een pad vinden",
            "diagonal": "De robot past door de brede deur als de robot er schuin doorheen rijdt, want zo is de deur langer",
        },
        correct="right",
        why={
            "right": "Het vergrote raster bevat elke plek waar het midden van de robot mag komen. Verbinden geen vrije cellen de start met het doel, dan bestaat er geen weg voor de hele robot: met 1,2 m breedte is de robot breder dan beide deuren.",
            "time": "A\\* stopt pas als de frontier leeg is: welke vrije cellen heeft A\\* niet geprobeerd?",
            "diagonal": "Een ronde robot is in elke richting even breed: hoe breed is de robot, op welke manier de robot ook door de deur rijdt?",
        },
    )
    choice_no_path
    return (choice_no_path,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1979 beschreven Tomás Lozano-Pérez en Michael Wesley, van het Thomas J. Watson Research Center van IBM, hoe je paden plant waarbij een bewegend voorwerp vrij blijft van obstakels. Lozano-Pérez en Wesley maakten elk obstakel groter met de vorm van het bewegende voorwerp, zodat het voorwerp zelf een punt mocht zijn. In 1985 bouwden Hans Moravec en Alberto Elfes van Carnegie Mellon University kaarten van cellen uit sonar: de robot Neptune droeg een ring van 24 sonarsensoren, elk met een bundel van zo'n 30 graden, en de kaart had cellen van 6 inch, 15 cm. Elke cel had een getal van −1, waarschijnlijk leeg, tot 1, waarschijnlijk bezet, met 0 voor onbekend. A\* zelf kwam in 1968 voort uit het werk aan Shakey van het Stanford Research Institute, een robot met een eigen planning van de weg tussen kamers.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) gaf een lidar punten, en in [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl) zocht A\* door een doolhof. Hier werden de punten een occupancy grid, groeiden de obstakels met de straal van de robot, en vond A\* met schuine stappen het kortste pad waar de robot doorheen past: door de smalle deur tot 0,3 m, door de brede deur tot 0,5 m, en daarboven geen. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Van de kaart naar de wielen: een navigation stack*, werken een planner als deze en een regelaar voor de wielen samen, terwijl de robot rijdt en de kaart verandert.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_no_path, result_astar, result_grid, result_inflate):
    L.wrap_up(result_grid, result_inflate, result_astar, choice_no_path)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
