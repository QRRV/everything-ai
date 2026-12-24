# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-behavior-trees. Route: course/route/lessen/robotica.yaml. Checks, de kamer, de robotstofzuiger en de batterij, de state machine, de boom, de ritten, de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-behavior-trees", "nl")
    C = L.checks   # de kamer en de robotstofzuiger, step, de blokken, sequence, fallback en de boom van de course, en de ritten


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Reflexen op elkaar gestapeld: behavior-based robots](/course/open/rob-subsumption?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_highest():
    quick_highest = L.choice(
        "quick-highest",
        question="Een robot heeft drie niveaus van gedrag. Op dit moment stelt niveau 0 (rondrijden) voor om rechtdoor te rijden, niveau 1 (de muur volgen) om langs een muur te rijden, en niveau 2 (ontwijken) om op de plek naar links te draaien. Wat doet de robot?",
        options={
            "right": "De robot draait op de plek naar links",
            "middle": "De robot rijdt langs de muur, want dat niveau zit in het midden",
            "sum": "De robot telt de drie voorstellen op en rijdt een bocht naar links",
        },
        correct="right",
        why={
            "right": "Het hoogste niveau met een voorstel wint: ontwijken, niveau 2, gaat boven de twee niveaus eronder.",
            "middle": "Welk niveau wint in een stapel niveaus: het middelste, of het hoogste met een voorstel? Zie [Reflexen op elkaar gestapeld: behavior-based robots](/course/open/rob-subsumption?lang=nl).",
            "sum": "Telt een hoger niveau het eigen voorstel op bij de voorstellen eronder, of vervangt een hoger niveau de voorstellen eronder? Zie [Reflexen op elkaar gestapeld: behavior-based robots](/course/open/rob-subsumption?lang=nl).",
        },
    )
    quick_highest
    return (quick_highest,)


@app.cell(hide_code=True)
def quick_check_none():
    quick_none = L.choice(
        "quick-none",
        question="In een robot met gedragingen in niveaus heeft één niveau niets te zeggen over wat de sensoren nu meten. Wat moet dat niveau geven?",
        options={
            "right": "`None`",
            "stand": "`(0.0, 0.0)`: een voorstel om stil te staan",
            "last": "Het voorstel van een tiende seconde geleden, zodat de robot hetzelfde blijft doen",
        },
        correct="right",
        why={
            "right": "`None` laat de niveaus eronder rijden. Stilstaan is ook een voorstel, en zou boven de niveaus eronder gaan.",
            "stand": "Stilstaan is ook een voorstel: wat gebeurt er dan met de niveaus eronder? Zie [Reflexen op elkaar gestapeld: behavior-based robots](/course/open/rob-subsumption?lang=nl).",
            "last": "Onthoudt een reactief niveau wat het eerder voorstelde, of reageert het op wat de sensoren nu meten? Zie [Reflexen op elkaar gestapeld: behavior-based robots](/course/open/rob-subsumption?lang=nl).",
        },
    )
    quick_none
    return (quick_none,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een robot doet meer dan reageren. Een robotstofzuiger maakt een kamer schoon en gaat terug naar het laadstation als de batterij bijna leeg is. Daar laadt de robot, en daarna gaat de robot verder waar de robot gebleven was: hele taken van minuten, de ene na de andere. De reflexen uit [Reflexen op elkaar gestapeld: behavior-based robots](/course/open/rob-subsumption?lang=nl) reageren op wat de sensoren nu meten; voor taken moet een robot weten waar de robot mee bezig is, en wanneer de robot overstapt. Een **finite-state machine** legt dat vast in states en de overgangen ertussen. Een **behavior tree** bouwt hetzelfde uit kleine blokken, en is makkelijker uit te breiden: Nav2, de navigatiesoftware van ROS 2, draait op behavior trees.

    **Een voorbeeld uit het dagelijks leven.** Een wasmachine draait het programma in states: vullen, wassen, spoelen, centrifugeren. Een volle trommel brengt de machine van vullen naar wassen, en een timer van wassen naar spoelen. Een pauzeknop moet in elke state werken.
    """)
    return


@app.cell(hide_code=True)
def predict_arrive():
    guess_arrive = L.guess(
        "arrive",
        question="De robotstofzuiger van deze les rijdt met 0,25 m/s en gebruikt 1% van de batterij voor elke seconde rijden. Zakt de batterij onder 20%, dan stopt de robot met schoonmaken en rijdt de robot rechtstreeks terug naar het laadstation, op dat moment 3,2 m verderop. Met hoeveel batterij komt de robot aan?",
        options={
            "right": "7%",
            "twenty": "20%, want de weg terug kost niets",
            "empty": "0%: de batterij raakt onderweg leeg, nog voordat de robot bij het laadstation is",
        },
        reveal="**7%.** Op 80,1 s staat de batterij op 19,9%, en is de robot op (3,40; 1,80), 3,21 m van het laadstation. Met 0,25 m/s duurt de weg terug 12,9 s en kost 12,9%: de robot komt op 93,0 s aan met 7,0%. Het verste punt van het pad ligt 3,70 m van het laadstation, 14,8% van de batterij: 20% laat ruimte voor de weg terug, waar de robot ook is.",
    )
    guess_arrive
    return (guess_arrive,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        De robot van deze les is een robotstofzuiger, rond en 30 cm breed, in een kamer van 4 bij 3 m. Het laadstation staat tegen de linkermuur, op (0,2; 1,5): daar, en alleen daar, laadt de robot, 5% per seconde. De robot maakt de kamer rij voor rij schoon: negen rijen van 3,4 m, 0,3 m uit elkaar, samen 33,0 m, met 0,25 m/s. Elke seconde rijden kost 1% van de batterij; stilstaan kost niets. Tien keer per seconde kijkt de besturing naar een dict `robot`, zoals `{"battery": 19.9, "at_dock": False, "paused": False}`, en kiest één taak: schoonmaken, naar het laadstation, of laden.

        Een **finite-state machine** kiest de taak met states. Hier is de state de taak: `"clean"`, `"dock"` of `"charge"`. Een overgang brengt de machine van de ene state naar de volgende: van schoonmaken naar het laadstation als de batterij onder `LOW` = 20% zakt, van het laadstation naar laden zodra de robot er is, en terug naar schoonmaken als de batterij `FULL` = 100% haalt. In code geeft een functie `step(state, robot)` de volgende state, en zonder overgang blijft de state hetzelfde.
        """),
        mo.Html(C.machine_html(L.lang)),
        mo.md(r"""
        Een **behavior tree** bouwt hetzelfde uit kleine blokken, en kiest de taak bij elke tick opnieuw: tien keer per seconde roept de robot het bovenste blok aan, de wortel. Elk blok geeft `"success"`, `"failure"` of `"running"` terug. Onderaan zitten de bladeren: voorwaarden, voor een test, en taken, om iets te doen. Daarboven:

        - een **sequence** (getekend als →) geeft de kinderen één voor één een tick, zolang de kinderen slagen; de sequence stopt bij het eerste kind dat niet slaagt, en geeft terug wat dat kind gaf;
        - een **fallback** (getekend als ?) geeft de kinderen één voor één een tick, tot er een niet faalt; het antwoord van dat kind is het antwoord van de fallback.

        De boom van de robotstofzuiger is een fallback: probeer op te laden, en als dat faalt, maak schoon. Opladen is een sequence: moet de robot laden, dan naar het laadstation, dan laden.
        """),
        mo.Html(C.tree_html(L.lang)),
        mo.md(r"""
        De blokken zijn korte functies. Een voorwaarde geeft `"success"` of `"failure"`; een taak zet `robot["task"]` en geeft `"running"` zolang de taak bezig is, of `"success"` als de taak klaar is:

        ```python
        LOW = 20     # batterij in procent: hieronder terug naar het laadstation
        FULL = 100   # batterij in procent: hier stopt het laden


        def needs_charge(robot):
            if robot["battery"] < LOW or (robot["at_dock"] and robot["battery"] < FULL):
                return "success"
            return "failure"


        def go_to_dock(robot):
            if robot["at_dock"]:
                return "success"
            robot["task"] = "dock"
            return "running"


        def charge(robot):
            if robot["battery"] >= FULL:
                return "success"
            robot["task"] = "charge"
            return "running"


        def clean(robot):
            robot["task"] = "clean"
            return "running"


        def fallback(children, robot):
            for child in children:
                result = child(robot)
                if result != "failure":
                    return result
            return "failure"


        def recharge(robot):
            return sequence([needs_charge, go_to_dock, charge], robot)


        def tree(robot):
            return fallback([recharge, clean], robot)
        ```

        De boom bewaart niets van de ene tick naar de volgende: elke tick begint opnieuw bij de wortel. Zo slaagt `needs_charge` bij het laadstation zolang de batterij niet vol is; met alleen de test van 20% zou de robot weer wegrijden zodra de batterij boven 20% kwam. De taak `clean` rijdt de robot langs de rijen, en onthoudt waar de robot gebleven was: na het laden rijdt de robot eerst terug naar dat punt.
        """),
        mo.Html(C.run_html(L.lang)),
        mo.md(r"""
        De state machine en de boom geven dezelfde rit, tick voor tick. De robot maakt schoon tot 80,1 s; dan zakt de batterij onder 20%, op (3,40; 1,80). De robot rijdt naar het laadstation en komt op 93,0 s aan met 7,0%. Daar laadt de robot tot 111,6 s; daarna rijdt de robot terug naar het punt waar de robot gebleven was, en maakt verder schoon. Op 150 s staat de batterij op 61,6%.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **finite-state machine** | een vaste set states, met in elke state één ding om te doen, en overgangen van de ene state naar de volgende | `step(state, robot)` |
        | state | waar de machine nu is: hier de taak van de robot | `"clean"` |
        | overgang | een test voor de stap van de ene state naar een andere | `if state == "clean" and robot["battery"] < LOW:` |
        | **behavior tree** | een boom van kleine blokken, tien keer per seconde vanaf de wortel aangeroepen, met bij elke tick een nieuwe keuze van de taak | `tree(robot)` |
        | tick | één aanroep van de boom vanaf de wortel, en van de blokken onderweg | `tree(robot)` |
        | `"success"`, `"failure"`, `"running"` | wat een blok teruggeeft: klaar, mislukt, nog bezig | `return "running"` |
        | sequence (→) | een blok dat de kinderen één voor één een tick geeft, zolang de kinderen slagen | `sequence(children, robot)` |
        | fallback (?) | een blok dat de kinderen één voor één een tick geeft, tot er een niet faalt | `fallback(children, robot)` |
        | voorwaarde | een blad met een test: slaagt of faalt | `needs_charge(robot)` |
        | taak | een blad dat iets doet: `"running"` zolang het bezig is, `"success"` als het klaar is | `charge(robot)` |
        | een functie als waarde | een functie in een lijst, later aangeroepen met `(...)` | `child(robot)` |
        """),
        L.watch_out("Het woord fallback betekent twee dingen in deze course. In de lessen over apps bouwen is een fallback een reserveoplossing waarop een app overstapt als een stap mislukt, zoals een ander model. In een behavior tree is een fallback een blok dat de kinderen één voor één probeert, tot er een niet faalt. Allebei proberen de volgende mogelijkheid als er een mislukt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kies je met een behavior tree een taak, tien keer per seconde:

    1. Geef de wortel een tick: roep de wortel aan met de dict `robot`.
    2. Een fallback geeft de kinderen van links naar rechts een tick, en stopt bij het eerste kind dat niet `"failure"` geeft: de fallback geeft terug wat dat kind gaf. Falen alle kinderen, dan geeft de fallback `"failure"`.
    3. Een sequence geeft de kinderen van links naar rechts een tick, en stopt bij het eerste kind dat niet `"success"` geeft: de sequence geeft terug wat dat kind gaf. Slagen alle kinderen, dan geeft de sequence `"success"`.
    4. Een voorwaarde test de robot en geeft `"success"` of `"failure"`. Een taak zet `robot["task"]` en geeft `"running"`, of `"success"` als de taak klaar is.
    5. De robot voert 0,1 s lang de gekozen taak uit.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel doet drie kleine stukjes: de batterij na 80,1 s rijden, de test van een overgang, en een loop over een lijst met functies, net als in stap 3 van het recept. Voer de cel uit.
    """)
    return


@app.cell
def example_blocks():
    _battery = 100.0 - 1.0 * 80.1   # rijden met 1% per seconde
    print(round(_battery, 1))

    _state = "clean"
    if _state == "clean" and _battery < 20:
        _state = "dock"
    print(_state)

    _blocks = [min, max, len]   # drie functies in een lijst
    for _block in _blocks:
        print(_block([3, 1, 2]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Na 80,1 s rijden is er nog 19,9% over: onder 20%, en de state gaat van `"clean"` naar `"dock"`. Een functie is een waarde, net als een getal: `[min, max, len]` is een lijst met drie functies, en `_block([3, 1, 2])` roept elke functie om de beurt aan, met 1, 3 en 3 als uitvoer. Een sequence doet hetzelfde met de kinderen: `child(robot)` roept de kinderen één voor één aan.

    Hieronder de rit van 150 s met de boom van de course: de kamer van boven, met de vloer tot nu toe schoongemaakt en het spoor in de kleur van de taak, en daaronder de boom op dat moment, met wat elk blok teruggeeft. Gestreepte blokken komen niet aan de beurt; het blok voor de taak van de robot is gevuld in de kleur van de taak. Sleep de schuif.
    """)
    return


@app.cell(hide_code=True)
def explore_time_cell():
    explore_time = L.explore("time", "Tijd (s)", lambda _v: C.time_frame(_v, L.lang), start=0.0,
                             values=list(C.TIMES), role="",
                             task="Zoek de tick waarop de robot stopt met schoonmaken, en de tick waarop de robot stopt met laden: welk blok geeft dan een ander antwoord?")
    explore_time
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij de start staat de robot bij het laadstation met een volle batterij: `needs_charge` faalt, en de fallback gaat verder met `clean`. Tot 80,1 s gaat elke tick zo. Op 80,1 s staat de batterij op 19,9%: `needs_charge` slaagt, `go_to_dock` geeft `"running"`, en `clean` komt niet meer aan de beurt. Vanaf 93,0 s staat de robot bij het laadstation: `go_to_dock` slaagt meteen, en `charge` laadt. Op 111,6 s is de batterij vol, faalt `needs_charge` weer, en brengt `clean` de robot terug naar het punt waar de robot gebleven was; daar is de robot op 124,5 s. Geen blok onthoudt wat het een tick eerder deed: de boom kiest de taak steeds opnieuw uit de dict `robot`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De state machine

        `step(state, robot)` krijgt de `state` van de robot, `"clean"`, `"dock"` of `"charge"`, en de dict `robot`, met `robot["battery"]` in procent en `robot["at_dock"]`, `True` bij het laadstation. De functie geeft de volgende state. De eerste overgang staat er al: van `"clean"` naar `"dock"` als de batterij onder `LOW` zakt. Vervang de drie keer `...`: de test waarmee `"dock"` eindigt, de state daarna, en de state waaruit de robot vertrekt zodra de batterij `FULL` haalt. Zonder overgang houdt de laatste regel de state. De check roept `step("dock", {"battery": 7.0, "at_dock": True})` aan en probeert acht andere states en metingen. Het plaatje laat je `step` de robot 150 s lang besturen.
        """),
        L.task("Vul de drie keer `...` in, zodat `step` de robot van het laadstation naar laden brengt, en van laden terug naar schoonmaken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=14)
    box_step
    return (box_step,)


@app.cell(hide_code=True)
def check_step(box_step):
    result_step = L.check("step", box_step.value)
    result_step
    return (result_step,)


@app.cell(hide_code=True)
def hints_step():
    L.hints(
        "step",
        [
            "Kijk naar de state machine in de figuur: welke pijl gaat uit `\"dock\"`, en wat staat erbij?",
            "Vanuit `\"dock\"` gaat de robot naar `\"charge\"` zodra `robot[\"at_dock\"]` `True` is. Bij een volle batterij vertrekt de robot ook uit `\"charge\"`.",
            "`if state == \"dock\" and robot[\"at_dock\"]:`, `return \"charge\"` en `if state == ___ and robot[\"battery\"] >= FULL:`",
        ],
        why="`robot[\"at_dock\"]`, `\"charge\"` en `\"charge\"`: bij het laadstation gaat de machine van `\"dock\"` naar `\"charge\"`, en zodra de batterij vol is, van `\"charge\"` terug naar `\"clean\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sequence():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Sequence

        `sequence(children, robot)` geeft de `children`, een lijst met blokken, één voor één een tick met `robot`. Bij het eerste `child` met een `result` anders dan `"success"` stopt de functie, en geeft dat `result` terug; slagen alle kinderen, dan geeft de laatste regel `"success"`. Het is `fallback` omgekeerd: vergelijk de test in `fallback`, in de code van het idee. Vervang de twee keer `...`. De check roept `sequence([needs_charge, go_to_dock, charge], {"battery": 15.0, "at_dock": False})` aan en probeert acht andere lijsten en robots. Het plaatje laat de boom van de course de robot 150 s lang besturen, met jouw `sequence` in `recharge`.
        """),
        L.task("Vul de twee keer `...` in, zodat `sequence` stopt bij het eerste kind dat niet slaagt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sequence():
    box_sequence = L.code_box("sequence", lines=8)
    box_sequence
    return (box_sequence,)


@app.cell(hide_code=True)
def check_sequence(box_sequence):
    result_sequence = L.check("sequence", box_sequence.value)
    result_sequence
    return (result_sequence,)


@app.cell(hide_code=True)
def hints_sequence():
    L.hints(
        "sequence",
        [
            "Vergelijk met `fallback` in de code van het idee: bij welk `result` stopt een fallback, en bij welk `result` moet een sequence stoppen?",
            "Een sequence stopt bij het eerste kind dat niet slaagt: `result != \"success\"`. De sequence geeft dan terug wat dat kind gaf.",
            "`if result != \"success\":` en `return ___`",
        ],
        why="`if result != \"success\":` en `return result`: met 15,0% geeft `go_to_dock` `\"running\"`, en de sequence geeft dat door; de fallback erboven stopt dan ook.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tree():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een pauzeknop

        De robotstofzuiger krijgt een pauzeknop: zolang de knop is ingedrukt, staat de robot stil waar de robot is, wat de robot ook aan het doen was, en na het loslaten gaat de robot verder. Twee nieuwe blokken staan klaar. De voorwaarde `paused` slaagt zolang de knop is ingedrukt, en de taak `stand_still` zet `robot["task"]` op `"still"`:

        ```python
        def paused(robot):
            if robot["paused"]:
                return "success"
            return "failure"


        def stand_still(robot):
            robot["task"] = "still"
            return "running"
        ```

        Vervang de twee keer `...` in `pause`, zodat de robot stilstaat zolang de knop is ingedrukt, en zet `pause` in de lijst van `tree`, op een plek waar `pause` de robot op elk moment kan stoppen. Het vak kan `sequence`, `fallback`, `recharge` en `clean` van de course gebruiken. De check roept `tree({"battery": 15.0, "at_dock": False, "paused": True})` aan, op weg naar het laadstation, en probeert zes andere robots: het gaat om de taak van de robot. Het plaatje laat je `tree` de robot 150 s lang besturen, met de knop ingedrukt van 30 tot 40 s en van 95 tot 100 s.
        """),
        L.task("Vul de twee keer `...` in en zet `pause` in `tree`, zodat de pauzeknop de robot op elk moment stopt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tree():
    box_tree = L.code_box("tree", lines=8)
    box_tree
    return (box_tree,)


@app.cell(hide_code=True)
def check_tree(box_tree):
    result_tree = L.check("tree", box_tree.value)
    result_tree
    return (result_tree,)


@app.cell(hide_code=True)
def hints_tree():
    L.hints(
        "tree",
        [
            "Stap 2 van het recept: een fallback geeft de kinderen van links naar rechts een tick. Welk blok moet eerst, zodat de knop werkt wat de robot ook doet?",
            "`pause` is een sequence van de voorwaarde `paused` en de taak `stand_still`, in deze volgorde. In `tree` komt `pause` vooraan, eerder dan `recharge` en `clean`.",
            "`sequence([paused, stand_still], robot)` en `fallback([___, recharge, clean], robot)`",
        ],
        why="`sequence([paused, stand_still], robot)` en `fallback([pause, recharge, clean], robot)`: zolang de knop is ingedrukt, geeft `pause` `\"running\"` en stopt de fallback daar; anders faalt `paused`, faalt `pause` ook, en gaat de boom verder zoals eerst.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_remember():
    mo.md(r"""
    ### Oefening 4. Pauze in de state machine
    """)
    return


@app.cell(hide_code=True)
def choice_remember_cell():
    choice_remember = L.choice(
        "remember",
        question="De pauzeknop moet ook werken in de state machine van oefening 1: in elke state stopt een druk op de knop de robot, en daarna gaat de robot verder met wat de robot aan het doen was. Wat heeft `step` nodig om dat te doen?",
        options={
            "right": "Een pauze-state, en een manier om te weten naar welke state terug",
            "one": "Eén overgang meer: van `\"clean\"` naar een pauze-state en terug",
            "nothing": "Niets nieuws: `return state` houdt de robot al in de state zolang de knop is ingedrukt",
        },
        correct="right",
        why={
            "right": "Elk van de drie states heeft een overgang naar een pauze-state nodig, en de pauze-state moet weten waar de robot terug moet: drie pauze-states, één per state, of een notitie van de state van daarnet. In de boom deed één blok vooraan het allemaal, op elk moment.",
            "one": "Kan de knop ook ingedrukt worden op weg naar het laadstation, of tijdens het laden?",
            "nothing": "Wat doet de robot in de state `\"clean\"` terwijl `step` de robot daar houdt?",
        },
    )
    choice_remember
    return (choice_remember,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Machines met een eindig aantal states komen uit het ontwerp van schakelingen: George Mealy beschreef zulke machines in 1955 in het Bell System Technical Journal, en Edward Moore in 1956 in het boek Automata Studies. De Roomba Discovery van iRobot uit 2004 reed na het schoonmaken of bij een bijna lege batterij vanzelf terug naar een laadstation, de Home Base, om te laden. Behavior trees werden bekend in computerspellen: in 2005 beschreef Damian Isla op een conferentie van makers van computerspellen hoe de AI van Halo 2 de vele gedragingen met een boom in de hand hield. In 2012 liet Petter Ögren van het onderzoeksinstituut FOI in Stockholm zien hoe behavior trees uit computerspellen de besturing van onbemande vliegtuigen modulair maken, en samen met Michele Colledanchise schreef Ögren in 2018 een boek over behavior trees in robotica en AI. Nav2, de navigatiesoftware van ROS 2, voert de navigatie uit als behavior tree, gebouwd met de bibliotheek BehaviorTree.CPP: als navigeren mislukt, gaat een fallback over op herstelstappen, zoals de kaarten wissen, op de plek draaien, wachten en achteruitrijden.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Reflexen op elkaar gestapeld: behavior-based robots](/course/open/rob-subsumption?lang=nl) zette elk niveau van reflexen een meting rechtstreeks om in een paar snelheden. Hier wisselde een robot tussen hele taken: een finite-state machine met drie states en drie overgangen, en een behavior tree van kleine blokken met dezelfde rit, waar een pauzeknop bij kwam met één blok vooraan. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Auto's, omniwielen en mecanum: andere manieren om te rollen*, bepalen de wielen zelf welke bewegingen een robot kan maken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_remember, result_sequence, result_step, result_tree):
    L.wrap_up(result_step, result_sequence, result_tree, choice_remember)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
