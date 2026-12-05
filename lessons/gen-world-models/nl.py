# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-world-models. Route: course/route/lessen/generatief.yaml. Checks, de kamer, het opgenomen spel, het speelblok en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-world-models", "nl")
    C = L.checks   # de kamer, het opgenomen spel, de functies van de course, het speelblok en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Leren van rewards](/course/open/rl-what-is-rl?lang=nl) en [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_agent():
    quick_agent = L.choice(
        "quick-agent",
        question="In reinforcement learning neemt een agent een action in een environment. Wat geeft de environment terug?",
        options={
            "right": "Een nieuwe situatie en een reward",
            "action": "De volgende action voor de agent",
            "return": "De return: de som van alle rewards nog te komen",
            "rules": "Een lijst van elke action toegestaan op dit moment, elk met een score voor hoe goed de action is",
        },
        correct="right",
        why={
            "right": "De environment antwoordt op elke action met een nieuwe situatie en een reward. Een world model leert de eerste helft van dat antwoord: hoe de wereld eruitziet na een action.",
            "action": "De agent kiest de actions zelf. Waarmee antwoordt de environment op een action? Zie [Leren van rewards](/course/open/rl-what-is-rl?lang=nl).",
            "return": "De return telt de agent zelf op uit de rewards, stap voor stap. Wat levert één stap op? Zie [Leren van rewards](/course/open/rl-what-is-rl?lang=nl).",
            "rules": "Elke action een score geven moet de agent zelf leren. Wat geeft de environment terug na één action? Zie [Leren van rewards](/course/open/rl-what-is-rl?lang=nl).",
        },
    )
    quick_agent
    return (quick_agent,)


@app.cell(hide_code=True)
def quick_check_denoise():
    quick_denoise = L.choice(
        "quick-denoise",
        question="Hoe maakt het diffusion model van de course een nieuwe spiraal van punten?",
        options={
            "right": "Het begint bij ruis en haalt de ruis er stap voor stap uit",
            "one": "Het haalt alle ruis er in één stap uit",
            "copies": "Het kiest punten uit de spiraal van de training",
            "formula": "Het tekent punten met een formule voor de spiraal, en voegt bij elk punt wat ruis toe",
        },
        correct="right",
        why={
            "right": "Vanuit pure ruis gaat het model van niveau 49 terug naar 0, en bij elk niveau maakt het model wat ruis ongedaan met de gok van het netwerk. Verderop in deze les maakt GameNGen elk beeld van een spel op dezelfde manier, vanuit ruis.",
            "one": "In 1 stap vanuit pure ruis kwam slechts 10% van de punten op de spiraal. Hoeveel stappen nam de sampler van de course? Zie [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl).",
            "copies": "Het netwerk leerde ruis te gokken, niet punten te bewaren. Waar begon elk nieuw punt? Zie [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl).",
            "formula": "Het model zag nooit een formule, slechts punten met ruis. Waar begon het model? Zie [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl).",
        },
    )
    quick_denoise
    return (quick_denoise,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In augustus 2025 liet Google DeepMind Genie 3 zien: beschrijf een wereld in een paar woorden, en je kunt erdoorheen lopen, zoals in een spel. Geen spel tekent deze wereld. Genie 3 maakt elk volgend beeld zelf, uit de beelden tot nu toe en de manier waarop je beweegt, met 24 beelden per seconde en een resolutie van 720p, en de wereld blijft een paar minuten samenhangend. Een model dat voorspelt hoe een wereld eruitziet na een action heet een **world model**. Genie 3 is te proberen voor slechts een kleine groep onderzoekers en makers, en is niet te downloaden.

    In deze les bouw je een world model van een piepklein spel, klein genoeg om door te tellen te leren. Je leert uit een opgenomen spel wat er daarna komt, je speelt in je model, en je ziet waar het geheugen van je model tekortschiet. Juist daar verschilt Genie 3 het meest.

    **Een voorbeeld uit het dagelijks leven.** 's Nachts loop je in je eigen huis in het donker van de deur naar de tafel: je weet wat je na elke stap zou zien, want je draagt een model van je huis in je hoofd. In een hotelkamer heb je de eerste nacht nog geen model. Je bouwt er een door rond te lopen met het licht aan.
    """)
    return


@app.cell(hide_code=True)
def predict_frames():
    guess_frames = L.guess(
        "frames",
        question="Het spel van deze les is een kamer met 38 plaatsen om op te staan. De speler ziet slechts de 3 bij 3 tegels om zich heen. Hoeveel verschillende beelden ziet de speler op alle 38 plaatsen samen, denk je?",
        options={
            "right": "23: minder dan de 38 plaatsen",
            "kinds": "3: vloer, muur en krat",
            "places": "38: één voor elke plaats",
            "more": "76: twee voor elke plaats, één voor elke kant waar de speler vandaan komt",
        },
        reveal="**23:** minder dan de 38 plaatsen. In het open midden van de kamer zien 10 plaatsen er precies hetzelfde uit: overal vloer. Ook een paar andere beelden komen op meer dan één plaats voor. Het beeld is alles wat de speler ziet: uit het beeld alleen kan niemand deze plaatsen uit elkaar houden. Dat wordt belangrijk voor je world model.",
    )
    guess_frames
    return (guess_frames,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Een world model voorspelt het volgende beeld.** Uit hoe de wereld eruitzag en de action voorspelt het model hoe de wereld er daarna uitziet. Genie 3 doet dat voor beelden van 720p. Hier doe je het voor een spel met beelden van 3 bij 3 tegels.

    **Het spel.** Een kamer van 5 bij 8 plaatsen, met een muur eromheen en twee kratten erin. De speler staat op één plaats en ziet slechts de 3 bij 3 tegels om zich heen: één **beeld**. In code is een beeld een tuple van drie rijen met drie getallen: 0 voor vloer, 1 voor muur, 2 voor een krat. Het midden is de eigen plaats van de speler, altijd vloer. De actions zijn `"up"`, `"down"`, `"left"` en `"right"`, en bij een stap tegen een muur of een krat blijft de speler staan.
    """)
    return


@app.cell(hide_code=True)
def room_picture():
    mo.Html(C.room_html("nl"))
    return


@app.cell(hide_code=True)
def text_idea_count():
    mo.vstack([
        mo.md(r"""
        **Leren door te tellen.** De course nam 3.000 stappen op van een speler met bij elke stap een willekeurige action uit de vier. In de lijst `play` is elke stap een tuple van drie delen: het beeld, de action en het beeld erna. Een world model kan uit zo'n **opgenomen spel** leren door te tellen, zoals je bigram-tabel telde welk teken na welk teken komt: voor elk paar van een beeld en een action, hoe vaak elk beeld erna kwam. Een tuple kan een key van een dict zijn, want een tuple verandert nooit (een lijst kan veranderen, en kan geen key zijn). Het paar `(frame, action)` is de key, en onder de key staat een dict met tellingen.
        """),
        mo.Html(C.idea_html("nl")),
        mo.md(r"""
        **Voorspellen, dan dromen.** Om te voorspellen neem je het beeld dat het vaakst na het paar kwam: greedy, zoals greedy decoding het meest waarschijnlijke teken neemt. Om in het model te spelen begin je met één echt beeld en voorspel je het volgende beeld voor elke action, elke keer vanuit het beeld van het model zelf. Dit is een **droom**: autoregressive generation, zoals in *Sampling: laat het model schrijven*, met beelden en actions in plaats van tekens. De droom heeft geen spel nodig, slechts het model. Een foute gok van het model gaat mee in elk beeld erna.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **world model** | een model dat voorspelt hoe een wereld eruitziet na een action, uit hoe de wereld er eerder uitzag | Genie 3; je `learn` en `predict` |
        | **beeld** | één plaatje van de wereld op één moment; hier de 3 bij 3 tegels om de speler | `((0, 0, 1), (0, 0, 1), (2, 0, 1))` |
        | **opgenomen spel** | de beelden en actions van een speler, stap voor stap, om van te leren | `play`, 3.000 stappen |
        | **droom** | spelen in een world model: elk volgend beeld komt uit het model, gemaakt uit het vorige beeld van het model | je `dream` |
        | `(frame, action)` | een tuple van een beeld en een action, als key van een dict | `model[(frame, "left")]` |
        | `np.array(a) != np.array(b)` | vergelijkt twee arrays plaats voor plaats: `True` bij een verschil | `.sum()` telt de `True`s |
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo bouw je een world model door te tellen, en speel je erin:

    1. Tel: tel voor elke stap van het opgenomen spel 1 op bij de telling van het beeld erna, onder de key `(frame, action)`.
    2. Voorspel: neem voor een beeld en een action het beeld met de hoogste telling. Gok voor een paar dat het spel nooit liet zien dat er niets verandert.
    3. Droom: begin met een echt beeld, en voorspel elk volgend beeld vanuit het vorige beeld, één per action.
    4. Vergelijk: tel voor elk beeld de tegels waar de droom verschilt van het echte spel.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 en 2 van het recept, op het weer van zes dagen. De key is het weer van een dag, en de dict eronder telt wat de dag erna bracht. Voer de cel uit.
    """)
    return


@app.cell
def example_weather():
    days = ["sun", "sun", "rain", "sun", "sun", "rain"]
    counts = {}
    for i in range(len(days) - 1):
        today = days[i]
        tomorrow = days[i + 1]
        if today not in counts:
            counts[today] = {}    # een nieuwe key krijgt een lege dict
        if tomorrow not in counts[today]:
            counts[today][tomorrow] = 0
        counts[today][tomorrow] += 1
    print(counts)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Zes dagen geven vijf paren van een dag en de dag erna. Na regen kwam één keer zon, en de dict onder `"rain"` bevat `{'sun': 1}`. Na zon kwam twee keer zon en twee keer regen: een gelijkspel. Een voorspelling van de vaakste volgende dag heeft een regel nodig voor een gelijkspel; in deze les blijft het eerst geziene, en na zon is de gok zon. Je `learn` telt op dezelfde manier, met het paar van een beeld en een action als key.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_learn():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tel wat er daarna komt

        `learn(play)` gaat door het opgenomen spel en telt voor elk paar van een beeld en een action hoe vaak elk beeld erna kwam. De loop `for frame, action, after in play:` haalt elke stap uit elkaar in de drie delen, `key` is het paar `(frame, action)`, en een nieuwe key krijgt een lege dict in `model`. Vervang de `...` door de telling: staat `after` nog niet in `model[key]`, geef het beeld dan de telling 0; tel daarna 1 op bij de telling met `+=`.

        De check roept `learn(small_play)` aan, waarbij `small_play` 8 stappen bevat vanaf het beeld in de afbeelding van de kamer: drie naar links, drie terug, één naar links en één terug. Er hoort een dict met 6 keys terug te komen, met de telling 2 onder het beginbeeld en `"left"`. Daarna nog drie: alle 3.000 stappen van `play`, een wandeling tegen de muur, en de lege lijst `[]`, met een lege dict als uitkomst.
        """),
        L.task("Tel 1 op bij de telling van het beeld na het paar, vanaf 0 voor een beeld dat nog niet eerder kwam."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learn():
    box_learn = L.code_box("learn", lines=9)
    box_learn
    return (box_learn,)


@app.cell(hide_code=True)
def check_learn(box_learn):
    result_learn = L.check("learn", box_learn.value)
    result_learn
    return (result_learn,)


@app.cell(hide_code=True)
def hints_learn():
    L.hints(
        "learn",
        [
            "Stap 1 van het recept, zoals het tellen van het weer in het uitgewerkte voorbeeld: daar was de key `today` en de volgende dag `tomorrow`; hier zijn het `key` en `after`.",
            "Een telling begint bij 0 de eerste keer dat een beeld na een key komt, en de `if`-regel vraagt of `after` al in `model[key]` staat. Daarna telt `+= 1` de stap mee.",
            "`        if ___ not in model[key]:`, `            model[key][after] = ___` en `        model[key][after] += 1`",
        ],
        why="`if after not in model[key]:` geeft een nieuw beeld de telling 0, en `model[key][after] += 1` telt de stap: 2 onder het beginbeeld en `\"left\"` in `small_play`, en 92 keys in alle 3.000 stappen van `play`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Voorspel het vaakste beeld

        `predict(model, frame, action)` geeft het beeld dat het vaakst na `frame` en `action` kwam. Liet het spel het paar nooit zien, dan geldt `key not in model`, en het model gokt dat er niets verandert: vervang de eerste `...` door wat de functie dan teruggeeft. Anders is `counts` de dict met tellingen onder de key; de loop gaat door de beelden, en `best` en `most` houden het beeld met de hoogste telling tot nu toe bij, beginnend bij `None` en 0. Vervang de tweede `...` door de body van de loop: is `counts[after]` hoger dan `most`, dan wordt `best` gelijk aan `after` en `most` de telling. Met `>` blijft bij een gelijkspel het eerst geziene beeld staan.

        De check geeft `model`, het model van de course uit alle 3.000 stappen, en roept `predict(model, empty, "right")` aan, waarbij `empty` overal vloer is, `((0, 0, 0), (0, 0, 0), (0, 0, 0))`: `empty` zelf hoort terug te komen. Daarna nog zes: `empty` met `"up"`, de `corner` linksboven met `"up"`, het beginbeeld `start` uit de afbeelding van de kamer met `"right"`, een beeld vol `crates` dat het spel nooit liet zien, een model `tied` met twee beelden van elk 3 keer, en het model `small` van `small_play`.
        """),
        L.task("Geef het beeld zelf terug voor een paar dat het spel nooit liet zien, en anders het beeld met de hoogste telling."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predict():
    box_predict = L.code_box("predict", lines=11)
    box_predict
    return (box_predict,)


@app.cell(hide_code=True)
def check_predict(box_predict):
    result_predict = L.check("predict", box_predict.value)
    result_predict
    return (result_predict,)


@app.cell(hide_code=True)
def hints_predict():
    L.hints(
        "predict",
        [
            "Stap 2 van het recept. Verandert er niets, dan is het volgende beeld het beeld uit de aanroep: welke naam bevat dat beeld?",
            "In de loop vraagt `if counts[after] > most:` of dit beeld vaker kwam dan het beste beeld tot nu toe. Is het antwoord ja, dan veranderen twee namen: `best` en `most`.",
            "`        return ___`, dan in de loop `        if counts[after] > ___:`, `            best = after` en `            most = counts[___]`",
        ],
        why="`return frame` laat de wereld ongewijzigd voor een paar dat het spel nooit liet zien, en de loop houdt het beeld met de hoogste telling bij in `best`: overal vloer na overal vloer en `\"right\"`, 141 van de 195 keer. Met `>` houdt een gelijkspel het eerst geziene beeld.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_dream():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Spelen in het model

        `dream(model, frame, actions)` speelt in het model: de functie begint bij het echte beeld `frame`, en voorspelt voor elke action in `actions` het volgende beeld vanuit het vorige beeld. Vervang de `...` door twee regels: `frame` wordt wat `predict(model, frame, action)` geeft, en `frames.append(frame)` voegt het beeld toe aan de lijst. De lijst `frames` bevat dan het beginbeeld en één beeld per action. Hier is `predict` de versie van de course van je oefening 2.

        De check roept `dream(model, start, ["left", "left", "left", "right", "right", "right"])` aan: er horen 7 beelden terug te komen, drie stappen naar links vanaf het beginbeeld en drie terug. Daarna nog vier: helemaal geen actions, een wandeling vanaf de `corner`, het model `small` van `small_play`, en een wandeling rond een vierkant.
        """),
        L.task("Voorspel elk volgend beeld vanuit het vorige beeld, en voeg het toe aan de lijst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dream():
    box_dream = L.code_box("dream", lines=6)
    box_dream
    return (box_dream,)


@app.cell(hide_code=True)
def check_dream(box_dream):
    result_dream = L.check("dream", box_dream.value)
    result_dream
    return (result_dream,)


@app.cell(hide_code=True)
def hints_dream():
    L.hints(
        "dream",
        [
            "Stap 3 van het recept. De droom kijkt nooit naar het echte spel: elk nieuw beeld komt uit `predict`, met het beeld dat het model een stap eerder maakte.",
            "Geef `frame` in de loop een nieuwe waarde, zodat de volgende stap begint bij het net voorspelde beeld. Voeg dat beeld daarna toe aan `frames`.",
            "`        frame = predict(model, ___, action)` en `        frames.append(___)`",
        ],
        why="`frame = predict(model, frame, action)` maakt elk beeld uit het vorige, en `frames.append(frame)` bewaart het: 7 beelden voor de wandeling, het beginbeeld en één voor elk van de zes actions.",
    )
    return


@app.cell(hide_code=True)
def text_lost():
    mo.md(r"""
    ### Oefening 4. Waar de droom verdwaalt
    """)
    return


@app.cell(hide_code=True)
def choice_lost_cell():
    choice_lost = L.choice(
        "lost",
        question="Op de terugweg van de wandeling toont de droom drie keer overal vloer, en de krat en de muur komen nooit terug. Waarom niet?",
        options={
            "right": "Overal vloer is het beeld van 10 plaatsen, en het model weet niet op welke plaats de speler staat",
            "random": "Het model gokt willekeurig, en deze keer gokte het model vloer",
            "short": "Het spel was te kort: in 3.000 stappen kwam de speler nooit bij de krat",
            "fix": "Je droom bevat een fout: elk beeld hoort voorspeld te worden vanuit het echte spel, niet vanuit het beeld van het model",
        },
        correct="right",
        why={
            "right": "Na drie stappen naar links staat de droom op overal vloer, net als het spel. Dat beeld hoort bij 10 plaatsen, en vanaf de meeste geeft een stap naar rechts weer overal vloer: 141 van de 195 keer. Het beeld zegt niet dat de speler van de krat kwam, en het model gokt de vaakste plaats, en blijft verdwaald.",
            "random": "Je `predict` neemt het beeld met de hoogste telling, zonder toeval. Geeft je functie bij hetzelfde beeld en dezelfde action elke keer dezelfde gok?",
            "short": "Het spel stond minstens 52 keer op elke plaats, ook naast de krat. Verandert meer van hetzelfde spel waar overal vloer en een stap naar rechts het vaakst heen leiden?",
            "fix": "Een droom speelt zonder het spel: met slechts het model en de actions. Welk beeld heeft het model bij de vierde stap van de wandeling in handen?",
        },
    )
    choice_lost
    return (choice_lost,)


@app.cell(hide_code=True)
def places_picture():
    mo.Html(C.places_html("nl"))
    return


@app.cell(hide_code=True)
def text_exercise_mistakes():
    mo.vstack([
        mo.md(r"""
        ### Oefening 5. Tel de fouten van de droom

        `mistakes(dreamed, real)` telt voor elk beeld hoeveel van de 9 tegels verschillen tussen de droom en het echte spel. De loop `for i in range(len(real)):` gaat door de plaatsen van de twee lijsten, en `counts.append(int(wrong))` voegt elke telling toe aan `counts`, met `int` voor een gewoon geheel getal. `np.array` maakt een array van een beeld, met shape (3, 3), en `!=` vergelijkt twee arrays plaats voor plaats: `True` bij een verschil. `.sum()` telt de `True`s. Vervang de `...`: `wrong` is het aantal tegels van beeld `i` met een verschil.

        De check roept `mistakes(dreamed, real)` aan, met de droom van de course van de wandeling en de beelden van het echte spel: `[0, 0, 0, 0, 1, 1, 4]` hoort terug te komen. Daarna nog drie: een wandeling rond een vierkant, de echte beelden tegen zichzelf, en één enkel beeld.
        """),
        L.task("Tel de tegels van beeld i met een verschil tussen de droom en het spel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_mistakes():
    box_mistakes = L.code_box("mistakes", lines=6)
    box_mistakes
    return (box_mistakes,)


@app.cell(hide_code=True)
def check_mistakes(box_mistakes):
    result_mistakes = L.check("mistakes", box_mistakes.value)
    result_mistakes
    return (result_mistakes,)


@app.cell(hide_code=True)
def hints_mistakes():
    L.hints(
        "mistakes",
        [
            "Stap 4 van het recept. Een tuple vergelijkt slechts als geheel: `dreamed[i] != real[i]` geeft één `True` of `False`. Arrays vergelijken tegel voor tegel.",
            "`np.array(dreamed[i]) != np.array(real[i])` is een array van 9 keer `True` of `False`, en `.sum()` telt elke `True` als 1.",
            "`        wrong = (np.array(dreamed[i]) != np.array(___)).sum()`",
        ],
        why="`(np.array(dreamed[i]) != np.array(real[i])).sum()` telt de tegels waar beeld `i` verschilt: 0, 0, 0, 0, 1, 1 en 4 voor de wandeling. Op de terugweg ontbreekt de krat, en aan het eind ook de muur.",
    )
    return


@app.cell(hide_code=True)
def text_play():
    mo.md(r"""
    ### Speel in je model

    Hier speel je het spel twee keer tegelijk. Elke knop zet een stap in het echte spel, te zien in de kamer, en geeft dezelfde action aan de droom, met slechts het beginbeeld en je actions als kennis. Loop langs de muur naar links en terug, of het open veld op en terug, en kijk waar de droom de weg kwijtraakt. De droom is van jou zodra je `learn` en je `dream` door de check komen.
    """)
    return


@app.cell(hide_code=True)
def play_moves():
    get_moves, set_moves = mo.state([])
    return get_moves, set_moves


@app.cell(hide_code=True)
def play_buttons(set_moves):
    play_left = mo.ui.button(label="← links", on_click=lambda _: set_moves(lambda v: C.moved(v, "left")))
    play_up = mo.ui.button(label="↑ omhoog", on_click=lambda _: set_moves(lambda v: C.moved(v, "up")))
    play_down = mo.ui.button(label="↓ omlaag", on_click=lambda _: set_moves(lambda v: C.moved(v, "down")))
    play_right = mo.ui.button(label="→ rechts", on_click=lambda _: set_moves(lambda v: C.moved(v, "right")))
    play_again = mo.ui.button(label="Opnieuw beginnen", on_click=lambda _: set_moves([]))
    mo.hstack([play_left, play_up, play_down, play_right, play_again], justify="start", wrap=True)
    return play_again, play_down, play_left, play_right, play_up


@app.cell(hide_code=True)
def play_picture(box_dream, box_learn, get_moves):
    mo.Html(C.play_html(get_moves(), L.lang, C.learner_fn("learn", box_learn.value), C.learner_fn("dream", box_dream.value)))
    return


@app.cell(hide_code=True)
def text_big_models():
    mo.md(r"""
    ### Wat de grote world models doen

    Je model raakt de weg kwijt, want het onthoudt één beeld. GameNGen (in 2024 gemaakt door Valevski en anderen) speelt het klassieke spel DOOM in een diffusion model: het model maakt elk volgend beeld vanuit ruis, zoals je diffusion model de punten van een spiraal maakte, met de vorige beelden en de actions van de speler als extra invoer. Het draait met 20 beelden per seconde op één TPU, en leerde van het opgenomen spel van een RL-agent. In korte stukjes konden mensen de beelden van het model slechts iets beter dan toeval onderscheiden van het echte spel.

    Ook Genie 3 maakt elk beeld autoregressief, uit de beelden van het model zelf, en heeft een visueel geheugen van ongeveer een minuut terug. Loop weg van een muur en kom binnen een minuut terug, en de muur is nog dezelfde muur. De grenzen volgens Google DeepMind zelf: een beperkt aantal actions, en een paar minuten spelen.

    Een world model is goed voor meer dan zelf een spel spelen. In 2018 trainden David Ha en Jürgen Schmidhuber een agent helemaal in de droom van een world model, en lieten de agent daarna handelen in de echte environment.

    ### Oefening 6. Wat geheugen zou veranderen
    """)
    return


@app.cell(hide_code=True)
def choice_memory_cell():
    choice_memory = L.choice(
        "memory",
        question="Genie 3 onthoudt wat het model liet zien tot ongeveer een minuut terug. Wat zou zo'n geheugen veranderen in je droom van de wandeling?",
        options={
            "right": "Op de terugweg zouden de krat en de muur terugkomen",
            "nothing": "Niets: overal vloer blijft overal vloer",
            "faster": "De droom zou sneller worden, want geen beeld wordt twee keer gemaakt",
            "everywhere": "De droom zou overal kloppen, ook op plaatsen buiten het opgenomen spel",
        },
        correct="right",
        why={
            "right": "Met de beelden van de heenweg nog in het geheugen weet het model dat de speler met drie stappen naar links van de krat kwam, en drie stappen naar rechts leiden terug naar de krat. Je tabel met tellingen onthoudt één beeld. Een tabel met meer beelden in het geheugen heeft tellingen nodig voor elke combinatie, en veel meer spel; daar komen netwerken als het netwerk van GameNGen in beeld.",
            "nothing": "De eerste beelden van de wandeling tonen de krat en de muur. Kan een model met deze beelden nog in het geheugen weten op welke plek met overal vloer de speler staat?",
            "faster": "Onthouden betekent meer beelden om naar te kijken bij elke stap, niet minder. Wat heeft het vierde beeld van de terugweg nodig uit de eerdere beelden?",
            "everywhere": "Geheugen brengt terug wat het model eerder liet zien. Kan geheugen een plaats terugbrengen als het model deze plaats nooit liet zien en nooit leerde?",
        },
    )
    choice_memory
    return (choice_memory,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Het spel is een environment zoals in [Leren van rewards](/course/open/rl-what-is-rl?lang=nl): actions gaan erin, en het world model leert uit een opgenomen spel welke nieuwe situatie eruit komt. Je model telt zoals de bigram-tabel van [De bigram-tabel als matrix van kansen](/course/open/lm-bigram-matrix?lang=nl) tekens telde, en de droom is de autoregressive generation van [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl), met beelden en actions in plaats van tekens. GameNGen maakt elk beeld vanuit ruis, zoals het diffusion model van [Van ruis naar een beeld, stap voor stap](/course/open/gen-denoising?lang=nl) de punten maakte. Een geheugen van één beeld verdwaalt op open vloer; Genie 3 onthoudt ongeveer een minuut. De volgende les gaat van werelden waar je doorheen loopt naar voorwerpen om rond te draaien: *Van een beeld naar een 3D-object*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_lost, choice_memory, result_dream, result_learn, result_mistakes, result_predict):
    L.wrap_up(result_learn, result_predict, result_dream, choice_lost, result_mistakes, choice_memory)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
