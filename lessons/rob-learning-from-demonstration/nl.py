# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-learning-from-demonstration. Route: course/route/lessen/robotica.yaml. Checks, de opnames, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-learning-from-demonstration", "nl")
    C = L.checks   # de drie opnames, de bewaarde beweging, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Gereedschap en goedkope robots om mee te oefenen](/course/open/rob-tools-and-platforms?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_leader():
    quick_leader = L.choice(
        "quick-leader",
        question="Iemand doet de SO-101 een taak voor met de leader-follower-arm. Wat beweegt de hand, en wat doet de andere arm?",
        options={
            "right": "De hand beweegt de leader, en de follower doet de hoeken na",
            "follower": "De hand beweegt de follower, en de leader schrijft op wat de follower deed",
            "both": "De hand beweegt allebei de armen tegelijk, in elke hand één, zodat de armen gelijk blijven",
        },
        correct="right",
        why={
            "right": "Het koppel van de motoren van de leader staat uit: de hand beweegt de leader vrij, en de motoren melden alleen de hoeken. Vele keren per seconde krijgt de follower deze hoeken als doel en draait erheen.",
            "follower": "Bij welke arm staat het koppel uit, zodat een hand de arm vrij kan bewegen? Zie [Gereedschap en goedkope robots om mee te oefenen](/course/open/rob-tools-and-platforms?lang=nl).",
            "both": "De follower heeft eigen motoren om mee te duwen: is daar nog een hand bij nodig? Zie [Gereedschap en goedkope robots om mee te oefenen](/course/open/rob-tools-and-platforms?lang=nl).",
        },
    )
    quick_leader
    return (quick_leader,)


@app.cell(hide_code=True)
def quick_check_action():
    quick_action = L.choice(
        "quick-action",
        question="Een frame van een opname bevat `observation.state` en `action`. Welke van de twee zegt wat de mens vroeg?",
        options={
            "right": "`action`, de hoeken van de leader",
            "state": "`observation.state`, de hoeken van de follower",
            "time": "Geen van beide: de `timestamp` van het frame zegt wat de mens vroeg",
        },
        correct="right",
        why={
            "right": "De hand beweegt de leader, en de hoeken van de leader zeggen wat de mens wil: de action. De hoeken van de follower zijn wat de robot doet en waarneemt: de state. Deze les leert van zulke opnames.",
            "state": "De follower draait per frame niet verder dan een grens en kan achter raken: welke hoeken zeggen wat de mens wil? Zie [Gereedschap en goedkope robots om mee te oefenen](/course/open/rob-tools-and-platforms?lang=nl).",
            "time": "De `timestamp` zegt wanneer een frame bewaard werd: welke waarde in het frame komt van de hand? Zie [Gereedschap en goedkope robots om mee te oefenen](/course/open/rob-tools-and-platforms?lang=nl).",
        },
    )
    quick_action
    return (quick_action,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een engineer programmeert een beweging door elke hoek van elk gewricht op te schrijven, en doet dat opnieuw bij elke nieuwe taak. Voordoen gaat sneller: een mens beweegt de arm één keer, en de robot bewaart de beweging. Alleen beweegt een mens nooit twee keer precies hetzelfde: de ene keer sneller, de andere keer langzamer, en elke keer met eigen kleine afwijkingen. Je neemt in deze les drie opnames van één beweging. Je zet de opnames op één klok en neemt het gemiddelde: de beweging om te bewaren. Daarna rek je deze beweging uit naar een nieuw doel.

    **Een voorbeeld uit het dagelijks leven.** Een dansleraar doet een pas een paar keer voor, een keer snel, een keer langzaam. Je doet geen van de keren precies na: je houdt wat de keren gemeen hebben, in je eigen tempo, en op een grotere vloer maak je dezelfde pas iets langer.
    """)
    return


@app.cell(hide_code=True)
def predict_clock():
    guess_clock = L.guess(
        "clock",
        question="Iemand bewoog een robotarm drie keer van 20° naar ongeveer 80°: in 1,5 s, in 2,0 s en in 2,4 s, opgenomen met 10 hoeken per seconde. Je neemt frame voor frame het gemiddelde van de drie opnames, zolang alle drie een hoek hebben: 16 frames. Waar eindigt dat gemiddelde?",
        options={
            "right": "Rond 72°, nog onder het doel",
            "goal": "Rond 80°, want alle drie de opnames eindigen rond 80°",
            "past": "Boven 80°, want de snelle opname is als eerste klaar en trekt het gemiddelde omhoog",
        },
        reveal="**Rond 72°.** Bij frame 15 is de snelle opname al aangekomen, op 79°, terwijl de rustige pas op 74° staat en de langzame op 64,2°: deze twee zijn nog onderweg. Frame voor frame mengt het gemiddelde verschillende momenten van de beweging. Het idee hieronder zet de opnames eerst op één klok.",
    )
    guess_clock
    return (guess_clock,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Voordoen in plaats van programmeren.** Bij **learning from demonstration** leert een robot een taak doordat een mens de taak voordoet, in plaats van uit code waarin elke beweging staat. De oudere naam is programming by demonstration; tegenwoordig hoor je ook imitation learning. Een mens kan een beweging op twee manieren voordoen. Bij **kinesthetic teaching** pakt de mens de robot bij de arm en beweegt de arm, terwijl de robot de eigen gewrichten opneemt; robotarmen om naast mensen te werken hebben daar een aparte stand voor, en bij Universal Robots heet deze stand Freedrive. Bij teleoperation bestuurt de mens de robot op afstand, zoals met de leader-follower-arm van de SO-101.

        | | Kinesthetic teaching | Teleoperation |
        |---|---|---|
        | **Hoe** | de robot zelf met de hand bewegen | sturen met een tweede arm, een joystick of een VR-bril |
        | **Goed** | direct: geen tweede apparaat, en de hand voelt wat de robot raakt | op afstand, ook als de robot te zwaar of te gevaarlijk is om vast te pakken |
        | **Lastig** | de mens staat naast de robot en beweegt het gewicht van de robot | de mens voelt minder van wat de robot raakt |

        **Veel opnames, één beweging.** Hieronder drie opnames van dezelfde beweging van één gewricht, van 20° naar ongeveer 80°, met 10 hoeken per seconde. De opnames duren 1,5 s, 2,0 s en 2,4 s, en bevatten 16, 21 en 25 hoeken. Frame voor frame passen de opnames niet bij elkaar: de snelle is op 0,5 s (frame 5 van elk) bijna halverwege, en de langzame is nauwelijks begonnen.
        """),
        mo.Html(C.takes_html(L.lang)),
        mo.md(r"""
        **Eén klok.** Zet eerst elke opname op dezelfde klok: laat de opname lopen van 0, het begin, tot 1, het eind, en neem uit elke opname hetzelfde aantal punten `n`, gelijk verdeeld van het eerste frame tot het laatste. Punt `k` van `n` valt in elke opname op hetzelfde deel van de weg. Neem een opname van 16 hoeken, frames 0 tot en met 15, en `n` = 21 punten: punt 10 valt dan op frame 7,5, tussen frame 7 en frame 8. Een punt tussen twee frames krijgt de hoek op de rechte lijn van het ene frame naar het andere, hier halverwege 44,6° en 52,2°: 48,4°. Waarden tussen bekende waarden zo invullen heet interpolatie.
        """),
        mo.Html(C.lined_html(L.lang)),
        mo.md(r"""
        Op één klok kloppen de drie opnames wel: op een kwart van de weg staan alle drie rond 26°. Punt voor punt geeft het gemiddelde de beweging om te bewaren: van 20° naar 80° in 21 punten, 2 s bij 10 per seconde. De kleine afwijkingen van drie handen vallen grotendeels tegen elkaar weg. Deze les rekt elke opname gelijkmatig uit. Aarzelt iemand halverwege, dan is alleen dat deel langzaam. Voor zulke opnames is er *dynamic time warping*, een methode uit 1978 om gesproken woorden te herkennen: deze methode legt opnames deel voor deel naast elkaar.

        **Een movement primitive.** Een **movement primitive** is een beweging als bouwsteen, met een begin, een doel en een vorm: een robot kan de beweging opnieuw uitvoeren naar een ander doel, of in een andere tijd. De eenvoudigste manier om een nieuw doel te halen is uitrekken: elke hoek houdt de eigen plaats tussen het begin en het eind. Een hoek halverwege naar 80° gaat halverwege naar het nieuwe doel. In getallen: schaal = (doel − begin) / (eind − begin), en elke hoek y wordt begin + (y − begin) · schaal. Naar 110° vanaf 20° is de schaal (110 − 20) / (80 − 20) = 1,5. Dynamic movement primitives doen hetzelfde met een veer naar het doel en een geleerde duw voor de vorm: een nieuw doel schaalt de duw, zodat de beweging uitrekt, en een tijdconstante maakt de beweging sneller of langzamer.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **learning from demonstration** | een robot leert een taak doordat een mens de taak voordoet, in plaats van uit code waarin elke beweging staat | `average(demos, n)` |
        | **kinesthetic teaching** | een beweging voordoen door de robot zelf met de hand te bewegen, terwijl de robot de eigen gewrichten opneemt | — |
        | **frame** | één moment van een opname, hier 10 per seconde | `demo[i]` |
        | **één klok** | elke opname als `n` punten, gelijk verdeeld van het eerste frame tot het laatste | `align(demo, n)` |
        | **movement primitive** | een beweging als bouwsteen met een begin, een doel en een vorm; een robot kan de beweging naar een nieuw doel uitvoeren | `reach(path, goal)` |
        | **schaal** | hoeveel keer zo ver van het begin de nieuwe beweging gaat als de oude | `(goal - start) / (path[-1] - start)` |
        """),
        L.watch_out("Neem alleen het gemiddelde van opnames van dezelfde beweging, op dezelfde manier gedaan. Gaat de ene mens links om een kopje heen en de andere rechts, dan gaat het gemiddelde dwars door het kopje. En een robot doet bij het nadoen ook de fouten van de mens na: de robot leert wat er voorgedaan is, en niet meer."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo leer je een robot een beweging door de beweging voor te doen:

    1. Doe de beweging een paar keer voor, met de hand of met teleoperation, en neem de hoeken van de gewrichten op in een vast tempo.
    2. Zet elke opname op één klok: `n` punten, gelijk verdeeld van het eerste frame tot het laatste, met de hoek op de rechte lijn tussen twee frames.
    3. Neem op elk punt het gemiddelde: dat is de beweging om te bewaren.
    4. Rek de beweging bij een nieuw doel uit vanaf het begin: schaal = (doel − begin) / (eind − begin).
    5. Controleer de snelheid: een uitgerekte beweging in dezelfde tijd gaat sneller. Geef de beweging meer tijd als een motor het niet bijhoudt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept, voor één punt: een kwart van de weg. De snelle opname heeft 16 hoeken, frames 0 tot en met 15, en een kwart van de weg valt op frame 0,25 · 15 = 3,75: driekwart van de weg van frame 3 naar frame 4. De cel rekent voor elke opname het aantal hoeken uit, het aantal seconden en het frame waar een kwart van de weg valt; daarna de hoek van de snelle opname op dat frame, uit de frames 3 en 4, 24,0° en 27,5°. Voer de cel uit.
    """)
    return


@app.cell
def example_quarter():
    _lengths = [16, 21, 25]   # hoeveel hoeken elke opname bevat
    for _n in _lengths:
        print(_n, (_n - 1) / 10, 0.25 * (_n - 1))
    _a, _b = 24.0, 27.5       # de snelle opname bij frame 3 en bij frame 4
    print(round(_a + 0.75 * (_b - _a), 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Een kwart van de weg valt op frame 3,75 van de snelle opname, op frame 5,0 van de rustige en op frame 6,0 van de langzame. Daar staan de drie op 26,6°, 26,5° en 25,7°: dicht bij elkaar. Op hetzelfde moment staan de drie op 32,1°, 26,5° en 23,5°: na 0,5 s, frame 5 van elk.

    Hieronder stelt de schuif een nieuw doel in voor de geleerde beweging, van 30° tot 150°, in dezelfde 2 s. De motor van deze arm draait hooguit 90° per seconde.
    """)
    return


@app.cell(hide_code=True)
def explore_goal_cell():
    explore_goal = L.explore("goal", "Nieuw doel (°)", lambda _v: C.goal_frame(_v, L.lang),
                             start=C.GOAL, values=list(C.GOALS), role="",
                             task="Zoek het grootste doel dat de arm in 2 s haalt zonder sneller te gaan dan 90° per seconde.")
    explore_goal
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Tot 110° blijft de uitgerekte beweging onder 90° per seconde: op het snelst 83,9. Bij 120° is 93,2 nodig. Uitrekken houdt de tijd en de vorm gelijk, en een doel twee keer zo ver van het begin vraagt een twee keer zo snelle beweging. Een movement primitive kan ook in de tijd uitrekken: geef dezelfde beweging 3 s in plaats van 2, en elke snelheid zakt naar twee derde.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_align():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén klok

        `align(demo, n)` krijgt een opname `demo`, een lijst hoeken in graden, één per frame, en een aantal punten `n`. De functie hoort `n` hoeken terug te geven, gelijk verdeeld van het eerste frame van de opname tot het laatste. Voor elke `k` in `range(n)` valt punt `k` op frame `t`, hetzelfde deel van de weg: punt 0 op frame 0, punt `n - 1` op het laatste frame, `len(demo) - 1`. `int(t)` laat de decimalen vallen, en `i = min(int(t), len(demo) - 2)` is het frame vlak voor `t`; `min` houdt `i` onder het laatste frame, zodat `demo[i + 1]` altijd bestaat. Vervang de twee keer `...`: `t`, en het stuk van `demo[i]` naar de volgende hoek; het punt legt daarvan het deel `t - i` af. `points` verzamelt de hoeken. De check roept `align(QUICK, 21)` aan, de snelle opname van 16 hoeken naar 21 punten, en probeert zes andere opnames. De afbeelding tekent je punten over de opname.
        """),
        L.task("Vul de twee keer `...` in, zodat `align` een opname op een klok van `n` punten zet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_align():
    box_align = L.code_box("align", lines=10)
    box_align
    return (box_align,)


@app.cell(hide_code=True)
def check_align(box_align):
    result_align = L.check("align", box_align.value)
    result_align
    return (result_align,)


@app.cell(hide_code=True)
def hints_align():
    L.hints(
        "align",
        [
            "Stap 2 van het recept. Punt `k` ligt `k / (n - 1)` van de weg: bij welk frame is dat, in een opname met `len(demo) - 1` als laatste frame?",
            "`t` is dat deel van de weg keer het laatste frame. Tussen frame `i` en frame `i + 1` gaat de hoek van `demo[i]` naar `demo[i + 1]`: het stuk is de volgende hoek min deze.",
            "`t = k * (len(demo) - 1) / ___`",
        ],
        why="`t = k * (len(demo) - 1) / (n - 1)` en `(demo[i + 1] - demo[i])` zetten punt `k` in elke opname op hetzelfde deel van de weg, op de rechte lijn tussen twee frames. Punt 10 van 21 valt op frame 7,5 van de snelle opname: 48,4°.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_average():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het gemiddelde

        `average(demos, n)` krijgt een lijst opnames `demos` en een aantal punten `n`. De functie hoort de beweging om te bewaren terug te geven: het gemiddelde van de opnames, punt voor punt. De eerste loop zet elke `demo` op één klok met `align`, de eigen functie van de course, zoals in oefening 1, en verzamelt de opnames in `lined`. Daarna telt `total` voor elk punt `k` in `range(n)` van elke opname `points` op de klok één hoek op. Vervang de twee keer `...`: de hoek van `points` bij punt `k`, en het gemiddelde voor `mean`. De check roept `average(DEMOS, 21)` aan, de drie opnames `QUICK`, `STEADY` en `SLOW` naar 21 punten, en probeert vijf andere groepen opnames. De afbeelding tekent je gemiddelde over de drie opnames.
        """),
        L.task("Vul de twee keer `...` in, zodat `average` op elk punt het gemiddelde van de opnames op de klok geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_average():
    box_average = L.code_box("average", lines=13)
    box_average
    return (box_average,)


@app.cell(hide_code=True)
def check_average(box_average):
    result_average = L.check("average", box_average.value)
    result_average
    return (result_average,)


@app.cell(hide_code=True)
def hints_average():
    L.hints(
        "average",
        [
            "Stap 3 van het recept. `points` is één opname op de klok: welke hoek daarvan hoort bij punt `k`? En wat maakt van een totaal een gemiddelde?",
            "Tel `points[k]` op bij het totaal. Deel het totaal door het aantal opnames: `len(lined)`, niet `n`, want `n` telt punten.",
            "`mean.append(total / ___)`",
        ],
        why="`points[k]` en `total / len(lined)` geven op elk punt het gemiddelde van de opnames op de klok. Voor de drie opnames loopt het gemiddelde van 20° naar 80° in 21 punten, en halverwege is het 49,9°.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reach():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een nieuw doel

        `reach(path, goal)` krijgt een beweging `path`, een lijst hoeken van `path[0]` tot `path[-1]`, en een nieuw doel `goal`. De functie hoort dezelfde beweging terug te geven, uitgerekt vanaf het begin, zodat de beweging bij `goal` eindigt. `start` is de eerste hoek. Vervang de twee keer `...`: `scale`, hoeveel keer zo ver van `start` de nieuwe beweging gaat als de oude, en de nieuwe hoek van elke `y`, met dezelfde plaats tussen `start` en het eind. `moved` verzamelt de nieuwe hoeken. De check roept `reach(MEAN, 110)` aan, de geleerde beweging naar 110°, en probeert zes andere bewegingen. De afbeelding tekent je beweging.
        """),
        L.task("Vul de twee keer `...` in, zodat `reach` een beweging vanaf het begin naar `goal` uitrekt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reach():
    box_reach = L.code_box("reach", lines=9)
    box_reach
    return (box_reach,)


@app.cell(hide_code=True)
def check_reach(box_reach):
    result_reach = L.check("reach", box_reach.value)
    result_reach
    return (result_reach,)


@app.cell(hide_code=True)
def hints_reach():
    L.hints(
        "reach",
        [
            "Stap 4 van het recept. Hoe ver ligt het doel van het begin, en hoe ver het eind van `path`? De schaal is het ene gedeeld door het andere.",
            "`scale = (goal - start) / (path[-1] - start)`. Vermenigvuldig daarna de afstand van elke hoek tot het begin, `y - start`, met de schaal, en tel het begin er weer bij op.",
            "`moved.append(start + (y - start) * ___)`",
        ],
        why="`(goal - start) / (path[-1] - start)` en `start + (y - start) * scale` houden het begin op de plek en rekken elke hoek vanaf het begin uit. Naar 110° is de schaal 1,5, en gaat de beweging op het snelst 83,9° per seconde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wave():
    mo.md(r"""
    ### Oefening 4. Een zwaai
    """)
    return


@app.cell(hide_code=True)
def choice_wave_cell():
    choice_wave = L.choice(
        "wave",
        question="Iemand doet een zwaai voor: de arm gaat van 20° omhoog naar 80° en weer terug naar 20°. Wat gebeurt er bij `reach(wave, 30)`, om de zwaai op 30° te laten eindigen?",
        options={
            "right": "Python stopt: `scale` deelt door 0",
            "tilt": "De zwaai blijft gelijk, een beetje gekanteld zodat de zwaai op 30° eindigt",
            "flat": "De zwaai wordt een rechte lijn van 20° naar 30°, want het doel ligt dicht bij het begin",
        },
        correct="right",
        why={
            "right": "Voor de zwaai is `path[-1] - start` gelijk aan 20 − 20 = 0, en `scale` deelt door dit getal: een ZeroDivisionError. Dynamic movement primitives hebben dezelfde zwakke plek bij een beweging met hetzelfde begin als eind. Een uitweg: meet de grootte van een beweging op een andere manier, zoals de afstand van het begin tot het hoogste punt.",
            "tilt": "Kantelen telt bij elk punt iets extra op: telt `reach` op, of vermenigvuldigt `reach` met `scale`? En wat is `path[-1] - start` bij de zwaai?",
            "flat": "Een doel dicht bij het begin maakt een beweging wel kleiner: maar wat is de afstand van `start` tot `path[-1]` bij deze zwaai, en waardoor deelt `scale`?",
        },
    )
    choice_wave
    return (choice_wave,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Een robot iets voordoen is ouder dan lerende robots. In 1967 liet de Noorse kruiwagenfabriek Trallfa een robot de kruiwagens van de fabriek verven, en in 1969 verkocht Trallfa de eerste robot, om badkuipen te emailleren in Zweden. Een schilder leidde de arm met de hand door het werk, en de robot nam de beweging op magneetband op en speelde de beweging weer af. In 1997 deden Christopher Atkeson en Stefan Schaal in Kyoto een SARCOS-arm voor hoe je een slinger omhoog zwaait. Het ene voorbeeld nadoen mislukte: de slinger kwam niet halverwege omhoog. De robot leerde wel waar het voorbeeld op uit was, en uit de eigen pogingen een model van de taak: na een paar pogingen lukte het. In 2002 lieten Auke Ijspeert, Jun Nakanishi en Stefan Schaal een humanoïde robot tennisslagen nadoen, met bewegingen uit dynamische systemen, al snel dynamic movement primitives genoemd. In 2013 bewaarden Alexandros Paraschos en anderen ook de spreiding rond het gemiddelde, geleerd uit meerdere demonstraties: probabilistic movement primitives. En in 2023 leerden Tony Zhao, Chelsea Finn en anderen de twee armen van ALOHA fijne taken voor twee handen: 80 tot 90% succes na ongeveer 10 minuten aan demonstraties, 50 per taak.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Gereedschap en goedkope robots om mee te oefenen](/course/open/rob-tools-and-platforms?lang=nl) nam je frame voor frame de hoeken van een leader-arm op; hier maak je van meerdere zulke opnames één beweging naar nieuwe doelen. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Zien, lezen, doen: vision-language-action models*, leert een groot model van vele duizenden demonstraties tegelijk, met camerabeelden en een opdracht in woorden, en schrijft het model de actions als tokens.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_wave, result_align, result_average, result_reach):
    L.wrap_up(result_align, result_average, result_reach, choice_wave)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
