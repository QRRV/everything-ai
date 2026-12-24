# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-navigation-stack. Route: course/route/lessen/robotica.yaml. Checks, de kamer met de doos, de ritten, de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-navigation-stack", "nl")
    C = L.checks   # de kamer en de doos, arc, costmap en choose van de course, en de twee ritten


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Een pad door de kamer: plannen op een raster](/course/open/rob-grid-planning?lang=nl) en [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_inflate():
    quick_inflate = L.choice(
        "quick-inflate",
        question="Obstacle inflation maakt elke bezette cel groter met de straal van de robot. Wat kan A\\* daardoor?",
        options={
            "right": "De robot zien als een punt",
            "walls": "Dichter langs de muren rijden dan eerst",
            "narrow": "Een pad vinden door een deur smaller dan de robot",
        },
        correct="right",
        why={
            "right": "Overal waar het midden van de robot op het vergrote raster kan komen, blijft de hele robot vrij van de muren: A\\* mag plannen voor het midden alleen.",
            "walls": "De vergrote cellen zijn dicht voor het midden van de robot: komt de robot dichter bij de muren, of blijft de robot verder weg? Zie [Een pad door de kamer: plannen op een raster](/course/open/rob-grid-planning?lang=nl).",
            "narrow": "In een deur smaller dan de robot raken de vergrote cellen van beide posten elkaar: wat blijft er over voor A\\* om te doorzoeken? Zie [Een pad door de kamer: plannen op een raster](/course/open/rob-grid-planning?lang=nl).",
        },
    )
    quick_inflate
    return (quick_inflate,)


@app.cell(hide_code=True)
def quick_check_turn():
    quick_turn = L.choice(
        "quick-turn",
        question="Een robot draait met ω = 1 rad/s. Hoeveel verandert de richting in één stap van Euler van 0,1 s?",
        options={
            "right": "0,1 rad",
            "rate": "1 rad, de draaisnelheid zelf",
            "square": "0,01 rad",
        },
        correct="right",
        why={
            "right": "De richting verandert in één stap met ω · Δt = 1 · 0,1 = 0,1 rad.",
            "rate": "De draaisnelheid is in radialen per seconde, en de stap duurt een tiende seconde: hoe ver draait de richting in één stap? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
            "square": "Een stap van Euler vermenigvuldigt de draaisnelheid één keer met de tijdstap: wat is 1 · 0,1? Zie [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl).",
        },
    )
    quick_turn
    return (quick_turn,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Een pad door de kamer: plannen op een raster](/course/open/rob-grid-planning?lang=nl) vond A\* een pad op een kaart, nog voordat de robot reed. Een echte robot moet dat pad volgen met de wielen, en de wereld staat niet stil: er staat een doos waar de kaart een lege vloer toont, een deur staat half open, een karretje rolt voorbij. Een robot met alleen een planner op de kaart rijdt tegen de doos. Kijkt de robot alleen naar wat recht voor de neus staat, dan raakt de robot de weg kwijt. Een **navigation stack** verdeelt het werk in delen: een planner voor de hele route op de kaart, een kaart van hoe dicht elke plek bij een obstakel ligt, en een planner voor de volgende seconde, voor de snelheden van de wielen. Magazijnrobots, ziekenhuisrobots en robotstofzuigers rijden zo.

    **Een voorbeeld uit het dagelijks leven.** Voor een wandeling door een stad plan je de route op een kaart: deze straat uit, het plein over, bij de kerk links. Onderweg stap je om een bord op de stoep heen zonder aan de kaart te denken. En blijkt een straat afgesloten, dan kijk je opnieuw op de kaart en zoek je een andere weg.
    """)
    return


@app.cell(hide_code=True)
def predict_box():
    guess_box = L.guess(
        "box",
        question="De kaart kent een doos op de route niet. De robot rijdt met alleen de local planner, om alles heen wat de lidar ziet, en plant de route nooit opnieuw. Wat doet de robot?",
        options={
            "right": "De robot stopt voor de doos",
            "around": "De robot rijdt om de doos heen en dan verder naar het doel",
            "crash": "De robot rijdt tegen de doos",
        },
        reveal="**De robot stopt voor de doos.** De local planner stuurt naar een punt op de oude route, achter de doos. Elke boog naar dat punt komt te dicht bij de doos, en een boog weg van dat punt krijgt een lagere score voor de richting: de robot remt af, en na 5,2 s staat de robot stil, op 5 cm van de doos. Het doel haalt de robot nooit.",
    )
    guess_box
    return (guess_box,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        De kamer komt uit [Een pad door de kamer: plannen op een raster](/course/open/rob-grid-planning?lang=nl): 6 bij 4 m, een muur dwars door de kamer met een smalle en een brede deur, en een kast. De robot is rond, met een straal van 0,2 m, en begint op (1,05; 1,05), met de neus langs x. Het doel ligt achter de brede deur, op (4,85; 3,25). Op de vloer staat een doos van 30 bij 30 cm, en de kaart kent de doos niet.

        Een navigation stack heeft drie delen.

        De **costmap** geeft elke cel van 10 bij 10 cm de afstand van het midden tot het dichtstbijzijnde lidarpunt, in meters. De costmap begint met de punten van de kaart, en krijgt er tijdens de rit elk punt bij dat de lidar binnen 1 m ziet. Echte costmaps maken van de afstand een kostprijs, groot bij een obstakel en klein in open ruimte; hier houdt de costmap de afstand zelf.

        De **global planner** is A\* op de costmap, met elke cel binnen 0,28 m van een punt dicht: de inflation van het raster, nu uit afstanden. De global planner plant de route van de cel van de robot naar het doel, en plant opnieuw elke seconde en elke keer dat de costmap nieuwe punten krijgt.

        De **local planner** kiest de snelheid v en de draaisnelheid ω voor de volgende tiende seconde, met de **dynamic window approach**. In een tiende seconde kan de snelheid hooguit 0,1 m/s veranderen en de draaisnelheid 0,5 rad/s, en de local planner probeert de paren binnen dat venster: 5 snelheden keer 11 draaisnelheden, 55 paren. Voor elk paar rekent de local planner de **boog** uit van de volgende seconde, met tien stappen van Euler, en leest de costmap bij elke pose van de boog. Een boog binnen 0,28 m van een punt telt als botsing. Elke veilige boog krijgt een score uit drie stukken:

        - `toward`: hoe goed de robot aan het eind van de boog naar het **lokale doel** kijkt, een punt van de route 0,6 m verderop: 1 recht ernaartoe, 0 dwars, −1 ervan af;
        - `min(clear, 0.5)`: de vrije ruimte, de kleinste afstand langs de boog, tot 0,5 m;
        - `v / 0.4`: de snelheid, als deel van de topsnelheid van 0,4 m/s.

        De robot rijdt een tiende seconde met het paar met de hoogste score, en dan kiest de local planner opnieuw.

        Hieronder de route op de kaart, de 55 bogen van de local planner op één moment, en de twee ritten, zonder en met een nieuw plan.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        De route op de kaart loopt schuin naar de brede deur, dwars door de doos: 4,71 m. Zonder nieuw plan rijdt de robot op 1,6 s op de doos af: 28 van de 55 bogen komen binnen 0,28 m van de doos, en de local planner kiest een langzamere boog, met 0,35 m/s. De robot remt steeds verder af, en stopt voor de doos. Met een nieuw plan ziet de lidar de doos na 0,6 s; de global planner vindt een nieuwe route onder de doos langs en door de smalle deur, en de robot is na 12,7 s bij het doel, over 4,65 m.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **navigation stack** | de delen software om een robot van waar de robot is naar een doel te brengen: costmap, global planner en local planner | |
        | **costmap** | een raster met voor elke cel hoe dicht de cel bij een obstakel ligt; hier de afstand in meters | `dist[r, c]` |
        | **global planner** | plant de hele route op de costmap, bijvoorbeeld met A\*, en plant opnieuw als de costmap verandert | |
        | **local planner** | kiest de snelheden van de wielen voor het volgende moment, uit wat de robot nu ziet | `choose(...)` |
        | **dynamic window approach** | een local planner: probeert de snelheden binnen bereik in één stap, rekent elke boog uit en geeft de boog een score | `window(v, w)` |
        | boog | het pad van de robot in de volgende seconde bij één paar snelheden | `arc(pose, v, w)` |
        | vrije ruimte | de kleinste afstand van een boog tot een obstakel | `clear` |
        | lokaal doel | het punt van de globale route 0,6 m verderop, waar de local planner naartoe stuurt | `carrot` |
        | de kleinste waarde van een array | net als `min` voor een lijst | `np.min(a)` |
        """),
        L.watch_out("Een local planner alleen kan vastlopen, zoals voor de doos: elke veilige boog leidt weg van het lokale doel, en stilstaan scoort het best. Echte navigation stacks hebben noodgedrag, zoals draaien op de plek of achteruitrijden, en vooral een global planner om de route opnieuw te plannen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo rijd je een ronde robot naar een doel door een kamer, ook met obstakels buiten de kaart:

    1. Maak de costmap: voor elke cel de afstand van het midden tot het dichtstbijzijnde punt van de kaart.
    2. Laat de global planner een route vinden met A\* over de cellen verder dan de veilige afstand van elk punt.
    3. Tien keer per seconde: zet de lidarpunten binnen 1 m in de costmap, en plan de route opnieuw bij nieuwe punten, of elke seconde.
    4. Neem het lokale doel op de route, 0,6 m voor de robot uit.
    5. Reken voor elk paar snelheden in het dynamic window de boog van de volgende seconde uit, en zoek de vrije ruimte op in de costmap.
    6. Geef elke boog verder dan de veilige afstand een score: richting naar het lokale doel, vrije ruimte tot 0,5 m, en snelheid.
    7. Rijd een tiende seconde met het paar met de beste score; zonder veilige boog blijft de robot staan.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel doet drie kleine stukjes van het recept: één stap van Euler van een boog vanaf de start met 0,4 m/s en 0,5 rad/s voor stap 5, de afstand van het midden van een cel tot twee punten voor stap 1, en de score van een boog voor stap 6. Voer de cel uit.
    """)
    return


@app.cell
def example_steps():
    import numpy as np

    _x, _y, _heading = 1.05, 1.05, 0.0
    _v, _w = 0.4, 0.5
    _x = _x + _v * np.cos(_heading) * 0.1
    _y = _y + _v * np.sin(_heading) * 0.1
    _heading = _heading + _w * 0.1
    print(round(_x, 3), round(_y, 3), round(_heading, 3))

    _points = np.array([[1.9, 1.8], [3.05, 0.75]])
    print(np.round(np.linalg.norm(_points - (1.55, 1.45), axis=1), 3))

    _toward, _clear, _speed = 0.9, 0.62, 0.35
    print(round(_toward + min(_clear, 0.5) + _speed / 0.4, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In één stap van 0,1 s rijdt de robot 0,04 m langs x en draait 0,05 rad: van (1,05; 1,05) naar (1,09; 1,05), met richting 0,05. Het midden van cel (14, 15) is (1,55; 1,45): het punt (1,9; 1,8) op de doos ligt 0,495 m verderop, en het punt (3,05; 0,75) op de post van de smalle deur 1,655 m. Van deze twee houdt de costmap het dichtstbijzijnde: 0,495 m. Een boog met `toward` 0,9, vrije ruimte 0,62 m en snelheid 0,35 m/s scoort 0,9 + 0,5 + 0,875 = 2,275: de vrije ruimte telt als 0,5, het maximum.

    Hieronder de rit met elke seconde een nieuw plan, van de start naar het doel: de costmap, de route gestreept, het spoor, en op elk moment de bogen van de local planner, de bogen te dicht bij een obstakel in paars. Sleep de schuif.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Tijd (s)", lambda _v: C.time_frame(_v, L.lang), start=0.0,
                             values=list(C.TIMES), role="",
                             task="Zoek het moment waarop de robot door de smalle deur rijdt, en hoeveel bogen er dan te dicht bij komen.")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij de start kent de kaart de doos niet, en loopt de route er dwars doorheen. Na 0,6 s ziet de lidar de doos, en plant de global planner een route onder de doos langs. De robot draait naar rechts en rijdt rechtdoor onder de doos langs met 0,4 m/s, met elke boog veilig. Vanaf 4,0 s komen er bogen te dicht bij de posten van de smalle deur, tot 44 van de 55 op 5,5 s. De robot remt een beetje af en rijdt langs de post boven de deur met 6,5 cm tussen de rand van de robot en de post. Daarna gaat de robot omhoog naar het doel, remt af op de laatste 0,45 m, en is na 12,7 s bij het doel, over 4,65 m.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_arc():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De boog van een paar snelheden

        `arc(pose, v, w)` krijgt de `pose` van de robot (x, y, richting), een snelheid `v` in m/s en een draaisnelheid `w` in rad/s, en moet de `poses` van de volgende seconde teruggeven: een lijst van `STEPS` = 10 tuples (`x`, `y`, `heading`), één na elke stap van Euler van `DT` = 0,1 s, gemaakt met `np.cos` en `np.sin`. De loop `for k in range(STEPS)` neemt de stappen een voor een, en `poses.append` zet elke pose in de lijst. Vervang de drie keer `...`: de nieuwe `x`, `y` en `heading` na één stap, met de richting aan het begin van de stap. De check roept `arc((1.05, 1.05, 0.0), 0.4, 0.5)` aan en probeert vier andere poses en snelheden. Het plaatje tekent je bogen vanaf de start voor 20 paren snelheden.
        """),
        L.task("Vul de drie keer `...` in, zodat `arc` de tien poses van de volgende seconde teruggeeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_arc():
    box_arc = L.code_box("arc", lines=16)
    box_arc
    return (box_arc,)


@app.cell(hide_code=True)
def check_arc(box_arc):
    result_arc = L.check("arc", box_arc.value)
    result_arc
    return (result_arc,)


@app.cell(hide_code=True)
def hints_arc():
    L.hints(
        "arc",
        [
            "Stap 5 van het recept, en het eerste stuk van het uitgewerkte voorbeeld: hoe verplaatste de regel voor `_x` de robot?",
            "In één stap groeit `x` met de snelheid keer de cosinus van de richting keer `DT`, en `y` met de snelheid keer de sinus; de richting groeit met de draaisnelheid keer `DT`.",
            "`x = x + v * np.cos(heading) * DT`, `y = y + v * np.sin(heading) * DT` en `heading = ___`",
        ],
        why="`x = x + v * np.cos(heading) * DT`, `y = y + v * np.sin(heading) * DT` en `heading = heading + w * DT`: met 0,4 m/s en 0,5 rad/s staat de robot een seconde later op (1,44; 1,14), 0,5 rad gedraaid. Zonder `DT` zou elke stap een hele seconde duren.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_costmap():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De costmap

        `costmap(points)` krijgt de lidarpunten `points`, een array met één rij (x, y) per punt in meters, en moet `dist` teruggeven: `ROWS` = 40 rijen en `COLS` = 60 kolommen, gemaakt met `np.zeros`, met in elke cel de afstand van het midden tot het dichtstbijzijnde punt. De loops gaan over elke rij `r` in `range(ROWS)` en elke kolom `c` in `range(COLS)`; een cel is `CELL` = 0,1 m breed. Vervang de twee keer `...`: het midden `center` van cel (`r`, `c`) als (x, y) in meters, en de kleinste van de afstanden van `center` tot de punten, met `np.linalg.norm` en `np.min`. `points - center` trekt `center` in één keer van elke rij af. De check roept `costmap(POINTS)` aan, met in `POINTS` de 809 punten van de kamer en de 40 punten van de doos, en probeert drie eigen sets punten. Het plaatje tekent je costmap.
        """),
        L.task("Vul de twee keer `...` in, zodat `costmap` elke cel de afstand tot het dichtstbijzijnde punt geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_costmap():
    box_costmap = L.code_box("costmap", lines=14)
    box_costmap
    return (box_costmap,)


@app.cell(hide_code=True)
def check_costmap(box_costmap):
    result_costmap = L.check("costmap", box_costmap.value)
    result_costmap
    return (result_costmap,)


@app.cell(hide_code=True)
def hints_costmap():
    L.hints(
        "costmap",
        [
            "Stap 1 van het recept, en het tweede stuk van het uitgewerkte voorbeeld: het midden van cel (14, 15) was (1,55; 1,45). Welk van de twee getallen kwam uit de kolom?",
            "Het midden van cel (r, c) ligt een halve cel vanaf de hoek linksonder: x is `(c + 0.5) * CELL` en y is `(r + 0.5) * CELL`. `np.linalg.norm(..., axis=1)` geeft de afstand tot elk punt, en `np.min` de kleinste.",
            "`center = ((c + 0.5) * CELL, (r + 0.5) * CELL)` en `dist[r, c] = ___`",
        ],
        why="`center = ((c + 0.5) * CELL, (r + 0.5) * CELL)` en `dist[r, c] = np.min(np.linalg.norm(points - center, axis=1))`: het midden van de startcel ligt 0,99 m van het dichtstbijzijnde punt, en 875 van de 2400 cellen liggen binnen 0,28 m van een punt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_choose():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De local planner

        `choose(pose, v, w, carrot, dist)` is de dynamic window approach: de functie krijgt de `pose` van de robot, de snelheid `v` en de draaisnelheid `w` van nu, het lokale doel `carrot` en de costmap `dist`, en moet het paar snelheden met de beste score teruggeven. `window(v, w)` geeft de 55 paren (`v_try`, `w_try`) binnen bereik in één stap, en `arc` geeft van elk paar de 10 `poses`, zoals in oefening 1; beide functies zijn van de course. `best` begint als `(0.0, 0.0)`, stilstaan, en `best_score` als `-1000.0`, lager dan elke score. Voor elke boog moet `clear` eindigen als de kleinste waarde van de costmap bij de poses (`x`, `y`, `heading`), met de rij uit `y` en de kolom uit `x`, elk gedeeld door `CELL`. Voor een veilige boog is `dx`, `dy` de weg van het eind naar `carrot`, en is `toward` 1 als de robot er recht naartoe kijkt, uit `np.cos`, `np.sin` en `np.linalg.norm`. Vervang de drie keer `...`: de nieuwe `clear`, de test of de boog verder dan `SAFE` = 0,28 m van elk punt blijft, en de `score`, met `CAP` = 0,5 en `V_MAX` = 0,4. De check roept `choose((2.84, 1.27, 0.08), 0.4, 0.0, (3.35, 1.55), dist)` aan, voor de smalle deur, met in `dist` de costmap van de kamer met de doos, en probeert negen andere momenten. Het plaatje rijdt de hele weg met jouw local planner.
        """),
        L.task("Vul de drie keer `...` in, zodat `choose` de veilige boog met de beste score kiest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_choose():
    box_choose = L.code_box("choose", lines=24)
    box_choose
    return (box_choose,)


@app.cell(hide_code=True)
def check_choose(box_choose):
    result_choose = L.check("choose", box_choose.value)
    result_choose
    return (result_choose,)


@app.cell(hide_code=True)
def hints_choose():
    L.hints(
        "choose",
        [
            "Stap 5 en 6 van het recept, en het derde stuk van het uitgewerkte voorbeeld. `clear` begint op `1000.0`: wat houdt de kleinste over van `clear` en de waarde van de costmap bij de pose?",
            "`min(clear, dist[int(y / CELL), int(x / CELL)])` houdt de kleinste afstand tot nu toe. Een boog is veilig als `clear > SAFE`. De score telt `toward`, de vrije ruimte afgekapt met `min(clear, CAP)`, en `v_try / V_MAX` op.",
            "`clear = min(clear, dist[int(y / CELL), int(x / CELL)])`, `if clear > SAFE:` en `score = ___`",
        ],
        why="`clear = min(clear, dist[int(y / CELL), int(x / CELL)])`, `if clear > SAFE:` en `score = toward + min(clear, CAP) + v_try / V_MAX`: voor de smalle deur komen 25 van de 55 bogen te dicht bij de posten, en rijdt de robot rechtdoor met 0,375 m/s. Zonder de snelheid in de score scoort een langzame boog even goed als een snelle.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_safe():
    mo.md(r"""
    ### Oefening 4. Waarom 0,28 m
    """)
    return


@app.cell(hide_code=True)
def choice_safe_cell():
    choice_safe = L.choice(
        "safe",
        question="De robot heeft een straal van 0,2 m, en de local planner telt een boog als botsing als de boog binnen `SAFE` = 0,28 m van een punt komt. Waarom 0,28 m, en niet 0,2 m?",
        options={
            "right": "De costmap meet vanaf het midden van elke cel",
            "wall": "Muren in de costmap zijn 8 cm dikker dan de echte muren",
            "turn": "De robot heeft de 8 cm nodig om op de plek te draaien zonder iets te raken",
        },
        correct="right",
        why={
            "right": "Een pose kan overal in de cel liggen, tot een halve diagonaal van een cel van het midden: 7 cm. De costmap geeft de afstand vanaf het midden, en de robot zelf kan 7 cm dichterbij zijn: 0,2 + 0,07 m is net onder 0,28 m.",
            "wall": "De costmap komt uit de lidarpunten zelf: vanaf waar meet de costmap elke afstand?",
            "turn": "Een ronde robot blijft bij draaien op de plek binnen de eigen schijf: wat verandert er dan aan de afstand tot een muur?",
        },
    )
    choice_safe
    return (choice_safe,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1997 beschreven Dieter Fox, Wolfram Burgard en Sebastian Thrun de dynamic window approach. De robot RHINO reed tot 95 cm per seconde. Op elk moment zocht de robot alleen tussen de snelheden en draaisnelheden binnen bereik in korte tijd, hield de snelheden waarmee de robot nog kon stoppen voor een obstakel, en gaf elk paar een score voor de richting naar het doel, de afstand tot het dichtstbijzijnde obstakel op het pad, en de snelheid. In 2010 lieten Eitan Marder-Eppstein, Eric Berger, Tully Foote, Brian Gerkey en Kurt Konolige bij Willow Garage een PR2-robot 26,2 mijl rijden, 42,2 km, door een kantoor, in ongeveer 30 uur, met gemiddeld 0,4 m/s. De navigation stack van de PR2 had de delen van deze les: een global planner met A\*, een costmap uit de sensoren, en een local planner met de dynamic window approach, met 60 paden van elk 1,7 seconde.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een pad door de kamer: plannen op een raster](/course/open/rob-grid-planning?lang=nl) plande A\* een pad op een raster vergroot met de straal van de robot, en in [Sturen met twee wielen: de kinematica van een mobiele robot](/course/open/rob-differential-drive?lang=nl) brachten stappen van Euler een pose verder. Hier werkten de twee samen in een navigation stack: een costmap van afstanden, een global planner om de route opnieuw te plannen als de costmap verandert, en een local planner met tien keer per seconde 55 bogen, om de beste te rijden. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Reflexen op elkaar gestapeld: behavior-based robots*, handelt een robot goed zonder kaart of plan.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_safe, result_arc, result_choose, result_costmap):
    L.wrap_up(result_arc, result_costmap, result_choose, choice_safe)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
