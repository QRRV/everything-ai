# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-creative-tool. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-creative-tool", "nl")
    C = L.checks   # tilt, walk en respond, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Wie draagt de kosten? Lokale gevolgen, rapportage en AI voor duurzaamheid](/course/open/soc-who-bears-the-cost?lang=nl), en een vraag over [Kan een machine creatief zijn? Soorten creativiteit en hoe je creativiteit beoordeelt](/course/open/hai-machine-creativity?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_net():
    quick_net = L.choice(
        "quick-net",
        question="AI zou elders 1.400 miljoen ton CO2 per jaar kunnen besparen. Een terugslag eet driekwart van deze besparing op, en de AI zelf stoot 350 miljoen ton uit. Wat is het netto-effect?",
        options={
            "gross": "1.050: 1.400 min 350",
            "right": "0: een kwart van 1.400 blijft over, 350, min 350",
            "quarter": "350",
            "both": "-1.050: de terugslag en de eigen CO2 van de AI gaan allebei van de besparing af, en zo kost AI veel meer dan het bespaart",
        },
        correct="right",
        why={
            "right": "Goed: een terugslag van driekwart laat een kwart van de besparing over, 350 miljoen ton, en de eigen 350 van de AI neemt alles weg. Levert dezelfde AI met een kleinere terugslag netto winst op?",
            "gross": "Zo vergeet je de terugslag: de terugslag eet eerst driekwart van de besparing op. Wat blijft er dan over van 1.400, voordat je er 350 af haalt? Zie [Wie draagt de kosten? Lokale gevolgen, rapportage en AI voor duurzaamheid](/course/open/soc-who-bears-the-cost?lang=nl).",
            "quarter": "350 is wat de terugslag overlaat van de besparing, alleen stoot de AI zelf ook 350 uit. Wat blijft er over als je dat eraf haalt? Zie [Wie draagt de kosten? Lokale gevolgen, rapportage en AI voor duurzaamheid](/course/open/soc-who-bears-the-cost?lang=nl).",
            "both": "De terugslag eet een deel van de besparing op, driekwart, en niet de hele besparing en nog meer. Hoeveel van 1.400 blijft er over, en wat geeft 350 eraf halen? Zie [Wie draagt de kosten? Lokale gevolgen, rapportage en AI voor duurzaamheid](/course/open/soc-who-bears-the-cost?lang=nl).",
        },
    )
    quick_net
    return (quick_net,)


@app.cell(hide_code=True)
def quick_check_kind():
    quick_kind = L.choice(
        "quick-kind",
        question="Een verzonnen programma voegt twee bekende ideeën samen, een schaakbord en een tuin, tot een tuin in vakken. Welke soort creativiteit van Margaret Boden is dat?",
        options={
            "exploratory": "Exploratief",
            "right": "Combinatorisch: bekende ideeën op een nieuwe manier samen",
            "transformational": "Transformationeel: de regels van wat een tuin kan zijn veranderen, en zo worden heel nieuwe soorten tuinen mogelijk",
            "none": "Geen: een programma kopieert alleen",
        },
        correct="right",
        why={
            "right": "Goed: twee bekende ideeën komen op een onbekende manier samen. Wat zou het programma moeten doen om in plaats daarvan de regels van tuinen te verkennen?",
            "exploratory": "Exploratieve creativiteit vindt een nieuwe plek binnen de regels van één stijl, en hier komen twee ideeën van verschillende plekken samen. Welke soort voegt bekende ideeën samen? Zie [Kan een machine creatief zijn? Soorten creativiteit en hoe je creativiteit beoordeelt](/course/open/hai-machine-creativity?lang=nl).",
            "transformational": "Transformationele creativiteit verandert de regels van een stijl, en hier worden twee bekende ideeën alleen samengevoegd. Welke soort is dat? Zie [Kan een machine creatief zijn? Soorten creativiteit en hoe je creativiteit beoordeelt](/course/open/hai-machine-creativity?lang=nl).",
            "none": "Boden vraagt of een idee nieuw, verrassend en waardevol is, niet wie of wat het maakte, en het samenvoegen van twee bekende ideeën is een van de soorten van Boden. Welke? Zie [Kan een machine creatief zijn? Soorten creativiteit en hoe je creativiteit beoordeelt](/course/open/hai-machine-creativity?lang=nl).",
        },
    )
    quick_kind
    return (quick_kind,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wie draagt de kosten? Lokale gevolgen, rapportage en AI voor duurzaamheid](/course/open/soc-who-bears-the-cost?lang=nl) woog je wie betaalt voor de stroom, het water en de CO2 van AI. In [Kan een machine creatief zijn? Soorten creativiteit en hoe je creativiteit beoordeelt](/course/open/hai-machine-creativity?lang=nl) leerde je de drie soorten creativiteit van Margaret Boden kennen, en gaf je een melodie een novelty score. Deze les vraagt wat kunstenaars met AI doen: als penseel, als partner om mee te spelen, en als onderwerp van een werk. Kunst maken met regels, toeval en machines is tientallen jaren ouder dan de AI van nu, en nieuwe media werden al eerder kunstvormen met een eigen plek, zoals fotografie en film. Daarna maak je in code een generatief werk met een regel en toeval, een wandeling van het ene kleine werk naar het andere, en muziek volgens de lucht, en zeg je welke keuzes de maker maakte en welke het toeval.

    **Een voorbeeld uit het dagelijks leven.** In een tuin hangt een windgong. De maker koos de buizen, de lengtes en zo de tonen. De wind kiest wanneer een buis klinkt, en welke. Geen twee middagen klinken hetzelfde, en toch is elke toon gekozen door de maker. Van wie is de muziek: van de maker, of van de wind?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_sale = L.guess(
        "sale",
        question="In 2025 hield het veilinghuis Christie's een veiling van 34 kunstwerken gemaakt met AI, terwijl een open brief met duizenden handtekeningen vroeg om de veiling te schrappen. Hoeveel van de 34 vonden een koper? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer 5: na het protest durfden weinig verzamelaars te bieden",
            "half": "Ongeveer 17, de helft",
            "right": "28, meer dan vier op de vijf",
            "all": "Alle 34",
        },
        reveal="**28 van de 34.** Volgens The Art Newspaper vonden 28 van de 34 kavels van de veiling *Augmented Intelligence* een koper, samen goed voor 728.784 Amerikaanse dollar met kosten. Het duurste kavel (van Refik Anadol) bracht 277.200 Amerikaanse dollar op: 38% van het totaal. Een open brief met bijna 6.500 handtekeningen had Christie's gevraagd om de veiling te schrappen. Hieronder lees je wat kunstenaars met AI maken, en waarom de volgende les vraagt van wie de kunst is.",
    )
    guess_sale
    return (guess_sale,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie rollen.** Wat volgt is de stand van december 2026. Kunstenaars gebruiken AI in drie rollen, vaak gemengd in één werk. Als penseel schetst en varieert een model op verzoek van de kunstenaar, en vult het model aan; de kunstenaar kiest uit, gooit weg en maakt het werk af. Als partner speelt een model live mee: rond 2021 maakte de componist Holly Herndon Holly+, een model van de stem van Herndon waarmee iedereen kan zingen. Herndon werkte met Voctro Labs aan een stemmodel dat live werkt, zodat mensen met de stem van Herndon kunnen zingen. En als onderwerp is AI waar een werk over gaat: de gegevens waarvan een model leerde, wat het model ziet, en hoe het faalt.

        **Generatieve kunst.** Kunst maken met een systeem is ouder dan de AI van nu. **Generatieve kunst** is kunst gemaakt met een systeem, zoals regels, een programma, een machine of een model, waaraan de maker een deel van de controle overlaat, vaak met toeval erin. Volgens Philip Galanter (2003) gaat het om elke kunstpraktijk waarin de kunstenaar een systeem gebruikt, in gang gezet met enige zelfstandigheid. De kern van generatieve kunst is dit systeem, waaraan de kunstenaar een deel van de controle afstaat, of alle controle. Generatieve kunst is een manier van werken, geen stijl. In februari 1965 toonde Georg Nees in Stuttgart computergrafiek, getekend door een plotter (een machine om met een pen over papier te tekenen), de Zuse Graphomat Z64. Vanaf het eind van de jaren zestig bouwde de kunstenaar Harold Cohen AARON, software om tekenmachines en schildermachines aan te sturen, en Cohen werkte aan AARON tot het overlijden van Cohen in 2016; in 2024 liet het Whitney Museum in New York AARON live tekenen. In 1996 bracht Brian Eno *Generative Music 1* uit, muziek gemaakt met software, en in 2001 vergeleek Eno zulke muziek met tuinieren: je plant een zaadje, en het groeit elke keer anders.

        **Nieuwe kunstvormen.** Nieuwe media werden al eerder kunstvormen met een eigen plek: het Museum of Modern Art in New York (het MoMA) begon in 1935 een filmarchief, en in 1940 een afdeling fotografie. Met AI ontstaan werken met een reactie op de wereld eromheen. In 2019 maakte de componist Julianna Barwick muziek voor de lobby van het hotel Sister City in New York, en de muziek volgt de lucht: een camera kijkt naar de lucht, beeldherkenning benoemt wat de camera ziet, zoals wolken of zon, en de muziek verandert mee. Barwick componeerde vijf delen binnen één klanklandschap, met geluiden voor wat er voorbijkomt: zo waren er voor elk vliegtuig dat overvliegt bijvoorbeeld 60 verschillende muzikale mogelijkheden per dag. Zo herhaalt de muziek zich niet. Refik Anadol liet voor *Unsupervised* (2021 tot 2023, te zien in het MoMA) een model beelden maken uit de kunst van het museum: Anadol trainde een machine learning-model op de openbare gegevens van de collectie van het MoMA. Het werk neemt ook veranderingen op in het licht, de beweging, het geluid en het weer van de lobby, en het MoMA nam het werk op in de collectie. De markt volgde. In 2025 hield Christie's *Augmented Intelligence*, een online veiling van kunst gemaakt met computers en AI, van de jaren zestig tot nu. Volgens The Art Newspaper vonden 28 van de 34 kavels een koper, samen goed voor 728.784 Amerikaanse dollar met kosten. Volgens ArtDaily was 37% van de geregistreerde bieders nieuw bij Christie's, en hoorde 48% van de bieders bij de millennials en generatie Z. Een open brief met bijna 6.500 handtekeningen had gevraagd om de veiling te schrappen, omdat veel van de modellen hadden geleerd van het werk van kunstenaars, zonder toestemming of betaling. De volgende les vraagt van wie zo'n werk is.

        **Wat het betekent.** In elk generatief werk zijn sommige keuzes van de maker en andere niet. De maker kiest de delen, de regel en de plek van het toeval; het toeval, de wereld buiten het werk of een model van anderen beslist de rest. Drie kleine sommen laten dit zien. Een rooster van vierkanten, met een regel om de kanteling rij na rij te laten groeien en een seed om het deel van elk vierkant te kiezen. Een wandeling van het ene kleine werk naar het andere, langs werken die geen van beide zijn, zoals de beelden van een model van het ene beeld naar het volgende glijden. En muziek volgens de gebeurtenissen aan de hemel, met voor elke gebeurtenis het volgende geluid van een componist.

        **Van onderzoek naar code.** `tilt(rows, cols, step, seed)` geeft de hoek van elk vierkant van een rooster van `rows` bij `cols`: rij `r` mag tot `r` keer `step` graden draaien, en de seed kiest het deel van elk vierkant. `walk(a, b, steps)` geeft de beelden van een wandeling van het werk `a` naar het werk `b`, van helemaal `a` tot helemaal `b`. `respond(events, options)` geeft voor elke gebeurtenis het volgende geluid uit `options` voor deze soort gebeurtenis, en begint opnieuw als alle geluiden gebruikt zijn.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan het generatieve werk van de course: 6 rijen van 12 vierkanten, waarbij elke rij 4 graden meer mag draaien dan de rij erboven, en de seed 1965 kiest hoeveel daarvan elk vierkant krijgt. Daaronder een tijdlijn: film en fotografie, in 1935 en 1940 afdelingen van het MoMA, en momenten van kunst met programma's en AI, van Georg Nees in 1965 tot de veiling bij Christie's in 2025.

        **De gegevens in code.** `C.ROWS` is `8`, `C.COLS` is `12`, `C.STEP` is `4` en `C.SEED` is `1965`: het rooster van het werk van de course. `C.PLUS` en `C.RING` zijn twee kleine werken van 3 bij 3 vierkanten, elk een lijst van negen waarden van 0 (leeg) tot 8 (donkerst), zoals `[0, 8, 0, 8, 8, 8, 0, 8, 0]` voor de plus. `C.SKY` is een verzonnen dag met tien gebeurtenissen, zoals `"sun"` en `"plane"`, en `C.SOUNDS` bevat de geluiden voor elke soort, zoals `["sun 1", "sun 2"]` voor de zon. `C.LOTS` is `34`, `C.SOLD` is `28`, `C.TOTAL` is `728784` en `C.TOP_LOT` is `277200`, in Amerikaanse dollar: de veiling bij Christie's. `C.tilt`, `C.walk` en `C.respond` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **generatieve kunst** | gee-nee-raa-TIE-ve KUNST | kunst gemaakt met een systeem, zoals regels, een programma, een machine of een model, waaraan de maker een deel van de controle overlaat, vaak met toeval erin, zoals de plottertekeningen van Georg Nees, AARON van Harold Cohen, en werken gemaakt met AI | `C.tilt(C.ROWS, C.COLS, C.STEP, C.SEED)` |
        """),
        L.watch_out("De getallen zijn van één moment: deze les geeft de stand van december 2026, en de markt voor kunst gemaakt met AI is jong, en zo kunnen prijzen en verkopen snel veranderen."),
        L.watch_out("Een seed maakt toeval herhaalbaar: dezelfde seed geeft hetzelfde werk, en zo kun je een generatief werk precies opnieuw maken."),
        L.watch_out("Generatieve kunst is ouder dan de AI van nu: regels, toeval en plotters maakten al tientallen jaren kunst voordat modellen leerden van gegevens."),
        L.watch_out("Een prijs zegt wat kopers betaalden, niet wat een werk als kunst waard is, en een veiling zegt niets over de herkomst van de gegevens van een model."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo maak je een generatief werk, en zeg je van wie de keuzes zijn:

        1. Kies wat vast blijft: de delen, zoals een rooster van vierkanten, twee kleine werken of een set geluiden.
        2. Schrijf de regel om van de delen een werk te maken, zoals een kanteling met een groei rij na rij.
        3. Kies waar het toeval meedoet, en met welke seed, zodat je het werk opnieuw kunt maken.
        4. Laat het werk eventueel reageren op iets buiten het werk, zoals de lucht, het licht of de bezoekers.
        5. Zeg voor elk deel wie het koos: de maker, het toeval, de wereld buiten het werk, of een model van anderen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe ziet een klein generatief werk eruit, wat ligt halverwege tussen de plus en de ring, en wat speelt de lucht? De cel toont voor een werk van 4 rijen van 3 vierkanten, met een stap van 10 graden en de seed 1965, de grootste kanteling in elke rij; `.tolist()` schrijft een array als een lijst. Daarna het middelste beeld van een wandeling van vijf beelden van de plus naar de ring. Daarna de geluiden voor de verzonnen dag aan de hemel. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(abs(C.tilt(4, 3, 10, C.SEED)).max(axis=1).round(1).tolist())
    print(C.walk(C.PLUS, C.RING, 5)[2].tolist())
    print(C.respond(C.SKY, C.SOUNDS))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `[0.0, 4.4, 14.5, 17.8]`: de bovenste rij staat recht, en de grootste kanteling groeit rij na rij, tot 17,8 van de 30 graden van de laatste rij; de seed bepaalt hoeveel daarvan elk vierkant krijgt. `[4.0, 8.0, 4.0, 8.0, 4.0, 8.0, 4.0, 8.0, 4.0]`: halverwege mengen de plus en de ring tot een geblokt werk, geen plus en geen ring. `['sun 1', 'plane 1', 'clouds 1', 'plane 2', 'plane 3', 'sun 2', 'plane 1', 'clouds 2', 'sun 1', 'plane 2']`: de zevende gebeurtenis (het vierde vliegtuig van de dag) speelt weer plane 1, want de componist schreef drie geluiden voor een vliegtuig. In oefening 1 schrijf je `tilt`, in oefening 2 `walk`, en in oefening 3 `respond`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_tilt():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een regel en toeval

        `tilt(rows, cols, step, seed)` maakt een generatief werk: een rooster van `rows` bij `cols` vierkanten, met voor elk vierkant de hoek in graden waarover het vierkant draait. `import numpy as np` laadt NumPy als `np`. `rng = np.random.default_rng(seed)` maakt een random number generator met de `seed`, en zo geeft dezelfde seed altijd hetzelfde werk. `chance = rng.uniform(-1, 1, (rows, cols))` kiest voor elk vierkant door toeval een getal tussen -1 en 1. `angles = np.zeros((rows, cols))` begint met een rooster van nullen, `for r in range(rows):` gaat door de rijen, met `r` het nummer van de rij vanaf 0, en `return angles` geeft het rooster terug. De regel: rij `r` mag tot `r` keer `step` graden draaien, en zo blijft de bovenste rij recht en groeit de rommel rij na rij. De toevalsgetallen van de rij (`chance[r]`) zeggen hoeveel daarvan elk vierkant krijgt, en in welke richting. Vervang de `...` door de hoeken van rij `r`.

        De check roept `tilt(3, 2, 5, 1965)` aan, en dat moet `[[0, 0], [3.334, 2.1835], [4.1754, -0.474]]` geven. Daarna `tilt(2, 3, 5, 7)`, dat `[[0, 0, 0], [-2.7479, -1.9983, 3.7355]]` moet geven. Daarna volgen meer gevallen, onder andere met één rij, een stap van 0 en een stap van 2,5, zoals `tilt(4, 4, 0, 9)`.
        """),
        L.task("Laat `tilt` elk vierkant draaien met het eigen deel van de kanteling van de rij."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tilt():
    box_tilt = L.code_box("tilt", lines=11)
    box_tilt
    return (box_tilt,)


@app.cell(hide_code=True)
def check_tilt(box_tilt):
    result_tilt = L.check("tilt", box_tilt.value)
    result_tilt
    return (result_tilt,)


@app.cell(hide_code=True)
def hints_tilt():
    L.hints(
        "tilt",
        [
            "`angles[r]` is rij `r` van het rooster, en `chance[r]` bevat voor elk vierkant van deze rij een getal tussen -1 en 1. De rij mag tot `r` keer `step` graden draaien. Waarmee vermenigvuldig je de toevalsgetallen van de rij?",
            "Reken het na: bij `tilt(3, 2, 5, 1965)` mag rij 0 niet draaien, en zo blijft rij 0 `[0, 0]`; rij 2 mag 2 keer 5 is 10 graden draaien, en de toevalsgetallen (ongeveer 0,42 en -0,05) geven ongeveer 4,18 en -0,47. Een verborgen geval is `tilt(4, 4, 0, 9)`: met een stap van 0 mag geen enkele rij draaien, en dat moet een rooster van nullen geven.",
            "`        angles[r] = chance[r] * r * ___`",
        ],
        why="`chance[r] * r * step` geeft elk vierkant van rij `r` het eigen deel van de `r` keer `step` graden van de rij: zo blijft de bovenste rij recht en groeit de rommel rij na rij.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_walk():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een wandeling tussen twee werken

        `walk(a, b, steps)` geeft de beelden van een wandeling van het werk `a` naar het werk `b`, elk een lijst van waarden zoals `C.PLUS`. Met `import numpy as np` bovenaan maakt `a = np.array(a, dtype=float)` van `a` een array van kommagetallen, en `b = np.array(b, dtype=float)` doet hetzelfde met `b`, zodat je beide kunt vermenigvuldigen. `frames = []` begint een lege lijst, `for i in range(steps):` maakt één beeld per stap, en `t = i / (steps - 1)` loopt van 0 in het eerste beeld tot 1 in het laatste. `frames.append(...)` voegt een beeld toe, en `return np.array(frames)` geeft alle beelden terug als één array. Bij `t` bevat een beeld het deel `1 - t` van `a` en het deel `t` van `b`: helemaal `a` aan het begin, de helft van elk in het midden, helemaal `b` aan het eind. Vervang de `...` door dat beeld.

        De check roept `walk([0, 8], [8, 0], 5)` aan, en dat moet `[[0, 8], [2, 6], [4, 4], [6, 2], [8, 0]]` geven. Daarna `walk([0, 0, 9], [9, 3, 0], 4)`, dat `[[0, 0, 9], [3, 1, 6], [6, 2, 3], [9, 3, 0]]` moet geven. Daarna volgen meer gevallen, onder andere met waarden die niet heel zijn en twee gelijke werken, zoals `walk([0], [1], 5)`.
        """),
        L.task("Laat `walk` de twee werken in de goede delen mengen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_walk():
    box_walk = L.code_box("walk", lines=12)
    box_walk
    return (box_walk,)


@app.cell(hide_code=True)
def check_walk(box_walk):
    result_walk = L.check("walk", box_walk.value)
    result_walk
    return (result_walk,)


@app.cell(hide_code=True)
def hints_walk():
    L.hints(
        "walk",
        [
            "`frames.append` voegt één beeld toe. `a` en `b` zijn arrays: een getal keer een array vermenigvuldigt elke waarde, en twee arrays tel je waarde voor waarde op. Hoeveel van `a` is er bij `t` nog over, en hoeveel van `b` is er al?",
            "Reken het na: bij `walk([0, 8], [8, 0], 5)` heeft het middelste beeld een `t` van een half: de helft van `[0, 8]` plus de helft van `[8, 0]`, en dat is `[4, 4]`. Een verborgen geval is `walk([0], [1], 5)`: de beelden zijn 0, een kwart, een half, driekwart en 1, en dat moet `[[0], [0.25], [0.5], [0.75], [1]]` geven.",
            "`        frames.append((1 - t) * a + t * ___)`",
        ],
        why="`(1 - t) * a + t * b` houdt het deel `1 - t` van het eerste werk en telt het deel `t` van het tweede erbij op: zo begint de wandeling bij `a`, eindigt de wandeling bij `b`, en mengt de wandeling de twee daartussen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Muziek volgens de lucht

        `respond(events, options)` speelt muziek volgens de lucht, zoals de muziek van Julianna Barwick. `events` is een lijst van wat een camera zag, zoals `C.SKY`, en `options` is een dict met de geluiden van een componist voor elke soort gebeurtenis, zoals `C.SOUNDS`, waarin `C.SOUNDS["plane"]` gelijk is aan `["plane 1", "plane 2", "plane 3"]`. `used = {}` telt hoe vaak elke gebeurtenis al eerder kwam, en `score = []` verzamelt de geluiden. `for event in events:` gaat door de gebeurtenissen; `n = used.get(event, 0)` is hoe vaak deze gebeurtenis `event` al eerder kwam, 0 de eerste keer, en `choices = options[event]` bevat de geluiden van de gebeurtenis. `score.append(...)` voegt een geluid toe, `used[event] = n + 1` telt de gebeurtenis, en `return score` geeft de geluiden terug. Elke gebeurtenis speelt het volgende eigen geluid, en begint opnieuw als alle geluiden gebruikt zijn. `%` geeft de rest van een deling: `4 % 3` is `1`. Vervang de `...` door het geluid.

        De check roept `respond(["sun", "plane", "plane", "clouds"], C.SOUNDS)` aan, en dat moet `["sun 1", "plane 1", "plane 2", "clouds 1"]` geven. Daarna `respond(["plane", "sun", "plane", "sun"], C.SOUNDS)`, dat `["plane 1", "sun 1", "plane 2", "sun 2"]` moet geven. Daarna volgen meer gevallen, onder andere met geen gebeurtenissen, een gebeurtenis met één geluid en vier vliegtuigen achter elkaar, zoals `respond(["plane", "plane", "plane", "plane"], C.SOUNDS)`.
        """),
        L.task("Laat `respond` het volgende geluid van elke gebeurtenis spelen, en opnieuw beginnen als alle geluiden gebruikt zijn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=10)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`score.append` voegt één geluid toe. `choices` is de lijst met geluiden van deze gebeurtenis, `n` hoe vaak de gebeurtenis al eerder kwam, en `len` geeft de lengte van een lijst. Welke plek in `choices` speelt de gebeurtenis nu, en hoe brengt `%` deze plek terug naar 0 als alle geluiden gebruikt zijn?",
            "Reken het na: een vliegtuig heeft drie geluiden, en zo speelt het eerste vliegtuig `\"plane 1\"`, het tweede `\"plane 2\"`, het derde `\"plane 3\"`, en begint het vierde opnieuw. Een verborgen geval is `respond([\"plane\", \"plane\", \"plane\", \"plane\"], C.SOUNDS)`: dat moet `[\"plane 1\", \"plane 2\", \"plane 3\", \"plane 1\"]` geven.",
            "`        score.append(choices[___ % len(choices)])`",
        ],
        why="`choices[n % len(choices)]` neemt het geluid op de plek waar de gebeurtenis is, en `%` brengt deze plek terug naar 0 als alle geluiden van de gebeurtenis gebruikt zijn: zo begint de muziek opnieuw in plaats van te stoppen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Van wie zijn de keuzes?

    Een kunstenaar toont een werk zoals je `tilt` in een galerie: een rooster van 8 bij 12 vierkanten, waarbij elke rij 4 graden meer mag draaien, en elke dag een nieuwe seed. Twee bezoekers komen op twee verschillende dagen.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat van het werk koos de kunstenaar zelf?",
        options={
            "all": "Elke hoek van elk vierkant",
            "right": "Het rooster, de regel en de stap; de seed kiest het deel van elk vierkant",
            "none": "Niets: het toeval maakte het werk",
            "seed": "Alleen de seed, want het programma, het rooster en de regel komen met NumPy mee en werken voor iedereen hetzelfde",
        },
        correct="right",
        why={
            "right": "Goed: de twee bezoekers zien twee verschillende werken, met hetzelfde rooster, dezelfde regel en dezelfde stap, en met een ander deel voor elk vierkant. Welk van de twee werken is het echte werk, of zijn het allebei echte werken?",
            "all": "De kunstenaar schreef de regel, alleen kiest elke dag een nieuwe seed hoeveel van de kanteling elk vierkant krijgt. Koos de kunstenaar elke hoek, of de manier om de hoeken te maken?",
            "none": "Het toeval kiest alleen het deel van de kanteling voor elk vierkant; het rooster, de regel van een groeiende kanteling per rij en de stap koos de kunstenaar. Ziet het werk er met een andere regel hetzelfde uit?",
            "seed": "NumPy geeft de toevalsgetallen, alleen komen het rooster van 8 bij 12, de regel van een groeiende kanteling per rij en de stap van 4 graden van de kunstenaar. Welke van deze drie zou je veranderen om een ander werk te maken?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie draagt de kosten? Lokale gevolgen, rapportage en AI voor duurzaamheid](/course/open/soc-who-bears-the-cost?lang=nl) woog je wat AI kost, en wie betaalt. In [Kan een machine creatief zijn? Soorten creativiteit en hoe je creativiteit beoordeelt](/course/open/hai-machine-creativity?lang=nl) vroeg je of een machine creatief kan zijn. Hier zag je wat kunstenaars met AI maken, en dat kunst met regels, toeval en machines teruggaat tot de jaren zestig. Je `tilt` maakte een generatief werk met een regel en een stap van de maker, en een seed voor de rest: in het rooster van 8 bij 12 is de grootste kanteling 24,3 van de 28 graden van de laatste rij. Je `walk` kwam langs werken die geen plus en geen ring zijn, zoals een geblokt middelste beeld. En je `respond` maakte muziek volgens de lucht, met de geluiden van de componist en de volgorde van de lucht, zoals in de muziek van Julianna Barwick. De markt merkte het op: bij Christie's werden in 2025 28 van de 34 kavels verkocht. Hierna volgt op de route van dit domein *Van wie is de kunst? Auteurschap, toestemming en het inkomen van makers*: wie de auteur is van een werk gemaakt met AI, en wat kunstenaars vragen als modellen van het werk van kunstenaars leren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_respond, result_tilt, result_walk):
    L.wrap_up(result_tilt, result_walk, result_respond, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
