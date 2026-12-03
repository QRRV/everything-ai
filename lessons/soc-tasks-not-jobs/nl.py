# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-tasks-not-jobs. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-tasks-not-jobs", "nl")
    C = L.checks   # hours_of, hours_after en polarized, de verzonnen beroepen en landen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl), [Dictionaries](/course/open/py-dicts?lang=nl) en [Functies](/course/open/py-functions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_claim():
    quick_claim = L.choice(
        "quick-claim",
        question="Een AI-assistent zegt heel stellig dat AI in 2030 40% van alle banen vervangt, en noemt een studie. Wat doe je voordat je dit getal gebruikt?",
        options={
            "trust": "Het getal gebruiken, want zo'n stellige assistent heeft gelijk",
            "right": "De studie opzoeken bij een betrouwbare bron en nagaan wat erin staat",
            "again": "Het nog eens vragen, en het getal gebruiken als hetzelfde antwoord terugkomt",
            "never": "Nooit iets gebruiken van een assistent over banen, de economie of welk onderwerp ook, want een assistent zit er altijd naast",
        },
        correct="right",
        why={
            "right": "Goed: een getal voor gebruik is een feit om na te gaan bij een betrouwbare bron, want een assistent klinkt bij een fout antwoord even stellig. En wat telt de studie: banen, of taken?",
            "trust": "Een assistent klinkt bij een fout antwoord even stellig. Wat doe je met een getal voor gebruik? Zie [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl).",
            "again": "Twee keer hetzelfde antwoord kan twee keer dezelfde fout zijn. Waar ga je een getal voor gebruik na? Zie [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl).",
            "never": "Een assistent is goed in uitleggen en een eerste versie schrijven; wat je nagaat, zijn de feiten voor je gebruik. Welke feiten zijn dat hier? Zie [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl).",
        },
    )
    quick_claim
    return (quick_claim,)


@app.cell(hide_code=True)
def quick_check_code():
    quick_code = L.choice(
        "quick-code",
        question="Een functie `triple(task)` heeft één regel, `return task[\"hours\"] * 3`, en `task` is `{\"task\": \"send invoices\", \"hours\": 2}`. Wat geeft `triple(task)`?",
        options={
            "two": "`2`, de uren",
            "none": "Niets, want de functie heeft geen `print` om de waarde terug te geven",
            "right": "`6`, de waarde onder de key `\"hours\"` keer 3",
            "error": "Een fout, want `task` heeft twee keys, en Python kan niet weten welke van de twee waarden van de dict keer 3 moet",
        },
        correct="right",
        why={
            "right": "Goed: `task[\"hours\"]` zoekt de waarde onder de key `\"hours\"` op, hier 2, en `return` geeft 2 keer 3 terug. In deze les is elke taak van een beroep zo'n dict. Wat zou `task[\"task\"]` geven?",
            "two": "`task[\"hours\"]` is 2, en de regel vermenigvuldigt dit getal met 3 voordat `return` het teruggeeft. Wat geeft `return` terug? Zie [Functies](/course/open/py-functions?lang=nl).",
            "none": "`return` geeft de waarde terug, ook zonder `print`; `print` laat een waarde alleen zien. Wat geeft `return` hier terug? Zie [Functies](/course/open/py-functions?lang=nl).",
            "error": "`task[\"hours\"]` kiest één waarde via de key, wat de andere keys ook zijn. Welke waarde staat onder `\"hours\"`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
        },
    )
    quick_code
    return (quick_code,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Krantenkoppen zeggen vaak dat AI een deel van alle banen gaat overnemen. Toch is een beroep niet één ding: een vertaler vertaalt, controleert termen, stuurt facturen en praat met klanten, en AI doet al deze taken niet even goed. In [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl) leerde je een bewering na te gaan voordat je de bewering gebruikt; hier ga je beweringen over werk na, taak voor taak. Met [Dictionaries](/course/open/py-dicts?lang=nl) en [Functies](/course/open/py-functions?lang=nl) beschrijf je een beroep als een lijst met taken, tel je de uren op naar wat AI met elke taak doet, reken je uit hoeveel uur een beroep nog vraagt, en toets je een verandering in banen op het patroon met de naam baanpolarisatie.

    **Een voorbeeld uit het dagelijks leven.** Een restaurantkeuken met een vaatwasmachine heeft nog steeds iemand bij de gootsteen. De machine nam het afwassen van de borden over, en toch vult iemand de machine, schrobt de pannen en houdt de keuken draaiende. Het beroep veranderde; het verdween niet.
    """)
    return


@app.cell(hide_code=True)
def predict_week():
    guess_week = L.guess(
        "week",
        question="Een verzonnen vertaler werkt 40 uur per week: 6 uur aan taken voor overname door AI, 24 uur aan taken met hulp van AI, en 10 uur aan taken voor mensen. Als AI de eerste groep overneemt en de tweede twee keer zo snel maakt, hoeveel uur werk blijft er over? Antwoord voordat je verder leest.",
        options={
            "ten": "10, alleen de taken voor mensen",
            "right": "22",
            "most": "34, want alleen de 6 overgenomen uren vallen weg",
            "zero": "0, want AI kan dan het hele werk van een vertaler doen, van de eerste versie tot het laatste gesprek met een klant",
        },
        reveal="**22.** De 6 uur voor AI vallen weg, de 24 uur met hulp van AI worden 12, en de 10 uur van mensen blijven: 12 plus 10. In Oefening 1 telt `hours_of` de uren van één label op; in Oefening 2 rekent `hours_after` uit hoeveel uur een beroep nog vraagt.",
    )
    guess_week
    return (guess_week,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De taakbenadering.** Een beroep is een bundel taken, en een technologie gaat met elke taak anders om. De economen David Autor, Frank Levy en Richard Murnane keken naar taken in plaats van banen, met gegevens van 1960 tot en met 1998, gepubliceerd in 2003. Volgens het onderzoek vervangen computers een beperkte, goed afgebakende groep menselijke activiteiten: routinematige, steeds herhaalde taken met hoofd en handen, zoals formulieren sorteren volgens vaste regels. En computers vullen werk aan met niet-routinematig probleemoplossen en contact met mensen, zoals een nieuw probleem oplossen of met klanten omgaan.

        **Automatisering en augmentatie.** Bij automatisering neemt een machine een taak over. Bij augmentatie houden mensen de taak en helpt een technologie om de taak sneller of beter te doen. David Autor legde het in 2024 zo uit: bij automatisering neemt een machine de invoer van een taak en doet het werk in plaats van de werknemer, en augmentatie is een technologie met meer soorten werk binnen bereik van mensen. In 2015 schreef Autor dat automatisering werk ook aanvult en de productie zo verhoogt dat de vraag naar arbeid stijgt: één taak gaat naar de machine, en het werk rondom de taak kan groeien.

        **Verdringing en nieuwe taken.** Daron Acemoglu en Pascual Restrepo beschrijven in 2019 beide kanten. Automatisering verschuift de taken in de productie weg van mensen, door een verdringingseffect: mensen raken taken kwijt aan machines. Nieuwe taken verschuiven het werk terug naar mensen, door een hersteleffect, en volgens de twee economen wegen nieuwe taken met een voordeel voor mensen op tegen de gevolgen van automatisering. Voor de laatste drie decennia vonden de twee een versnelling van het verdringingseffect, vooral in de industrie. Nieuwe taken zijn geen kleinigheid: in een studie uit 2024 vonden Autor, Caroline Chin, Anna Salomons en Bryan Seegmiller dat het meeste werk van nu bestaat uit soorten werk van na 1940, volgens MIT News ongeveer 60 procent van de banen in de Verenigde Staten. Ook vonden de vier dat uitvindingen ter ondersteuning van een beroep de vraag naar het beroep verhogen, en uitvindingen voor automatisering de vraag verlagen.

        **Baanpolarisatie.** Veel routinetaken zaten in middelmatig betaalde banen, zoals administratief medewerkers en machinebedieners. Met de overname van routinetaken door computers daalde het aandeel van middelmatig betaalde banen, en groeide het aandeel van slecht betaalde banen, zoals schoonmaak en zorg, en van goed betaalde banen, zoals managers en specialisten. Dit patroon heet baanpolarisatie. Maarten Goos, Alan Manning en Anna Salomons lieten in 2014 zien hoe wijdverbreid baanpolarisatie was in 16 West-Europese landen, van 1993 tot en met 2010. In een eerdere versie, met gegevens tot en met 2006, groeide het aandeel van slecht betaalde banen ten opzichte van het midden in alle 16 landen, en het aandeel van goed betaalde banen in alle landen behalve Portugal. Autor betoogde in 2015 dat deze polarisatie misschien niet ver in de toekomst doorgaat.

        **Generatieve AI.** Op 21 augustus 2023 vond de Internationale Arbeidsorganisatie (ILO) dat generatieve AI banen eerder aanvult dan vernietigt, door sommige taken te automatiseren in plaats van een hele functie over te nemen. Administratief werk bleek de groep met de grootste blootstelling aan de technologie. Voor automatisering vond de ILO 5,5 procent van alle banen in landen met hoge inkomens mogelijk blootgesteld, tegen ongeveer 0,4 procent in landen met lage inkomens.

        **Van taken naar code.** De course beschrijft een beroep als een lijst met taken, elk een dict met een naam, de uren per week voor de taak, en een label: `"automate"` als AI de taak kan overnemen, `"augment"` als AI kan helpen bij de taak, en `"human"` als AI de taak aan mensen laat. Je telt de uren van een label op, en rekent uit hoeveel uur een beroep nog vraagt als AI een deel van de taken overneemt en andere taken een aantal keer sneller maakt: de versnelling. Voor polarisatie is een verandering in banen een dict met de verandering in het aandeel van slecht, middelmatig en goed betaalde banen, in procentpunten. De beroepen, taken, uren, labels en landen zijn verzonnen door de course: deze gegevens tonen de ideeën van de bronnen, geen metingen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De week van de verzonnen vertaler van de course, met een balk voor elke taak: de lengte is het aantal uur van de taak nu, en het gevulde deel het aantal uur werk met AI twee keer zo snel bij hulp. AI neemt facturen sturen en bestanden opmaken over, dus is van deze balken niets gevuld; AI helpt bij eerste versies vertalen en termen en stijl nakijken, dus is de helft van deze balken gevuld; en met klanten praten en nieuwe klanten zoeken blijft mensenwerk. Van de 40 uur blijft 22 uur werk over.

        **De data in code.** `C.KINDS` is de lijst met de drie labels: `["automate", "augment", "human"]`. `C.JOBS` bevat vijf verzonnen beroepen, elk een lijst met taken, zoals `C.JOBS["translator"]`; elke taak is een dict, zoals `C.JOBS["translator"][0]`, en dat is `{"task": "translate first drafts", "hours": 16, "ai": "augment"}`. `C.SPEEDUP` is `2`, de versnelling in de afbeeldingen. `C.GROUPS` is `["low", "middle", "high"]`, en `C.CHANGES` bevat zes verzonnen landen, `"A"` tot en met `"F"`, elk een dict met de verandering in het aandeel van elke groep, zoals `C.CHANGES["A"]`, en dat is `{"low": 3.0, "middle": -7.5, "high": 4.5}`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **taakbenadering** | TAAK-be-naa-de-ring | een beroep zien als een bundel taken, elk met een eigen kans op overname door een technologie, hulp of niets van beide | `C.JOBS["translator"]` |
        | **automatisering** | ou-too-maa-tie-SEE-ring | een machine neemt een taak over van mensen | `"automate"` |
        | **augmentatie** | ou-ghmen-TAA-tsie | mensen houden een taak, en een technologie helpt om de taak sneller of beter te doen | `"augment"` |
        | **verdringingseffect** | ver-DRING-ings-ef-fekt | mensen raken taken kwijt aan machines, en het werk voor mensen krimpt | |
        | **hersteleffect** | her-STEL-ef-fekt | nieuwe taken voor mensen, en het werk voor mensen groeit weer | |
        | **baanpolarisatie** | BAAN-poo-laa-rie-zaa-tsie | het aandeel van middelmatig betaalde banen daalt, terwijl het aandeel van slecht en goed betaalde banen groeit | `C.CHANGES["A"]` |
        | **procentpunt** | pro-SENT-punt | het verschil tussen twee percentages: van 20% naar 23% is 3 procentpunten | `3.0` |
        | `a / b` | | `a` gedeeld door `b`, altijd een getal met een decimale punt | `16 / 2` geeft `8.0` |
        """),
        L.watch_out("De vijf beroepen, de taken en uren, de labels en de zes landen zijn verzonnen door de course. Hier is het een schatting of AI een taak kan overnemen of erbij kan helpen, geen meting; een latere les laat zien hoe onderzoekers dit schatten."),
        L.watch_out("Een overgenomen taak is geen verdwenen baan. Met de overname van een deel van de taken door AI kan een beroep krimpen, veranderen, of groeien met nieuwe taken; of banen verdwijnen, hangt af van hoeveel werk mensen willen, en van de nieuwe taken."),
        L.watch_out("Een patroon uit het verleden is geen wet. Baanpolarisatie beschrijft wat computers de laatste decennia met routinewerk deden; Autor schreef in 2015 dat het patroon misschien niet ver in de toekomst doorgaat, en de ILO wijst administratief werk aan als het meest blootgesteld aan generatieve AI."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om te zien wat AI met een beroep doet, taak voor taak:

        1. Splits het beroep in taken, met de uren per week voor elke taak.
        2. Geef elke taak een label: AI neemt de taak over, AI helpt erbij, of AI laat de taak aan mensen.
        3. Tel de uren op per label, om te zien hoeveel van de week elk label beslaat.
        4. Reken uit hoeveel uur het beroep nog vraagt: overgenomen taken vallen weg, taken met hulp van AI gaan sneller, en de rest blijft.
        5. Vraag waar de vrijgekomen uren heen gaan, naar nieuwe taken, meer werk of minder banen, en kijk naar de verandering over beroepen heen, zoals baanpolarisatie.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat de eerste taak van de vertaler zien, het aantal taken en de drie labels, en de uren en het label van de eerste taak van de boekhouder. Daarna deelt de cel 16 door 2, en laat de veranderingen van land A zien. Voer de cel uit.
    """)
    return


@app.cell
def example_tasks():
    print(C.JOBS["translator"][0])
    print(len(C.JOBS["translator"]), C.KINDS)
    print(C.JOBS["bookkeeper"][0]["hours"], C.JOBS["bookkeeper"][0]["ai"])
    print(16 / 2)
    print(C.CHANGES["A"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        De eerste taak van de vertaler is eerste versies vertalen: `16` uur per week, met het label `augment`. De vertaler heeft `6` taken, en elke taak heeft één van de labels `automate`, `augment` en `human`. De eerste taak van de boekhouder duurt `10` uur, met het label `automate`: bonnetjes invoeren. `16 / 2` geeft `8.0`: een taak van 16 uur met twee keer zo veel tempo duurt 8 uur, en `/` geeft altijd een getal met een decimale punt. In land A groeide het aandeel van slecht betaalde banen met `3.0` punten en het aandeel van goed betaalde banen met `4.5`, terwijl het aandeel van het midden met `-7.5` veranderde. In Oefening 1 telt `hours_of` de uren van de taken met één label op; in Oefening 2 rekent `hours_after` uit hoeveel uur een beroep nog vraagt; in Oefening 3 toetst `polarized` een verandering op baanpolarisatie.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_hours_of():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoeveel uur heeft één label?

        `hours_of(tasks, kind)` geeft de uren per week van de taken met het label `kind`. `tasks` is een lijst met taken zoals `C.JOBS["translator"]`, en `kind` een label zoals `"automate"`. `total` begint bij 0, en de loop gaat de taken langs, één `task` per keer; telkens als de voorwaarde klopt, telt `total = total + task["hours"]` de uren van de taak erbij op. Vervang de `...` door een voorwaarde: het label van `task` is `kind`.

        De check roept eerst `hours_of(C.JOBS["translator"], "automate")` aan, en dat moet `6` geven. Daarna `hours_of(C.JOBS["bookkeeper"], "automate")`, en dat moet `18` geven. Daarna volgen meer gevallen, onder andere met andere labels en met een lege lijst.
        """),
        L.task("Laat de voorwaarde kloppen voor de taken met het label kind."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hours_of():
    box_hours_of = L.code_box("hours_of", lines=7)
    box_hours_of
    return (box_hours_of,)


@app.cell(hide_code=True)
def check_hours_of(box_hours_of):
    result_hours_of = L.check("hours_of", box_hours_of.value)
    result_hours_of
    return (result_hours_of,)


@app.cell(hide_code=True)
def hints_hours_of():
    L.hints(
        "hours_of",
        [
            "`task[\"ai\"]` is het label van één `task`, en `kind` het label om te tellen. Welk teken controleert of twee waarden gelijk zijn?",
            "Controleer met de hand met `hours_of(C.JOBS[\"translator\"], \"augment\")`: eerste versies vertalen duurt 16 uur en termen en stijl nakijken 8, allebei met het label augment. Samen is dat 24 uur.",
            "`        if task[\"ai\"] ___ kind:`",
        ],
        why="`task[\"ai\"] == kind` klopt voor de taken met het label `kind`, welk label dat ook is. De check telt eerst de automate-taken, dus geeft een voorwaarde met `\"automate\"` erin daar hetzelfde; toch moet `hours_of(C.JOBS[\"translator\"], \"augment\")` de waarde `24` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hours_after():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel uur vraagt een beroep nog?

        `hours_after(tasks, speedup)` geeft hoeveel uur per week een beroep nog vraagt als AI de taken met het label `automate` overneemt, en de taken met het label `augment` een aantal keer sneller maakt. `tasks` is een lijst met taken zoals `C.JOBS["translator"]`, en `speedup` hoeveel keer sneller, zoals `2`. `total` begint bij 0, en de loop gaat de taken langs, één `task` per keer: een `human`-taak telt voor alle uren, en een `automate`-taak voor geen enkel uur. Vervang de `...` door wat een `augment`-taak telt: de uren, gedeeld door `speedup`.

        De check roept eerst `hours_after(C.JOBS["translator"], 2)` aan, en dat moet `22.0` geven. Daarna `hours_after(C.JOBS["bookkeeper"], 2)`, en dat moet `11.0` geven. Daarna volgen meer gevallen, onder andere met andere versnellingen en met een lege lijst.
        """),
        L.task("Tel elke augment-taak voor de uren gedeeld door speedup."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hours_after():
    box_hours_after = L.code_box("hours_after", lines=9)
    box_hours_after
    return (box_hours_after,)


@app.cell(hide_code=True)
def check_hours_after(box_hours_after):
    result_hours_after = L.check("hours_after", box_hours_after.value)
    result_hours_after
    return (result_hours_after,)


@app.cell(hide_code=True)
def hints_hours_after():
    L.hints(
        "hours_after",
        [
            "`task[\"hours\"]` is het aantal uur van één `task` nu, `speedup` hoeveel keer sneller de taak gaat met AI, en `total` de som tot nu toe. Welk teken maakt een getal een aantal keer kleiner?",
            "Controleer met de hand met `hours_after(C.JOBS[\"teacher\"], 4)`: lesgeven en ouders spreken blijven, 20 plus 4 uur; lessen voorbereiden en toetsen nakijken, 8 plus 6 uur, gaan vier keer zo snel en kosten samen 3,5 uur; de aanwezigheid bijhouden valt weg. Samen is dat 27,5 uur.",
            "`            total = total + task[\"hours\"] ___ speedup`",
        ],
        why="`task[\"hours\"] / speedup` maakt elke augment-taak zoveel keer korter als AI de taak sneller maakt. De check maakt de taken eerst twee keer zo snel, dus geeft delen door 2 daar hetzelfde; toch moet `hours_after(C.JOBS[\"teacher\"], 4)` de waarde `27.5` geven, niet `31.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_polarized():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Is dit baanpolarisatie?

        `polarized(change)` geeft `True` als een verandering in banen het patroon van baanpolarisatie heeft: het aandeel van middelmatig betaalde banen daalde, en het aandeel van zowel slecht als goed betaalde banen groeide. `change` is een dict met de verandering in het aandeel van elke groep, in procentpunten, zoals `C.CHANGES["A"]`. De eerste `if` geeft `False` als het midden niet daalde. Daarna gaat de loop de twee andere groepen langs, één `group` per keer, en geeft `False` zodra de voorwaarde klopt; na de loop volgt `True`. Vervang de `...` door een voorwaarde: het aandeel van `group` groeide niet.

        De check roept eerst `polarized(C.CHANGES["A"])` aan, en dat moet `True` geven. Daarna `polarized(C.CHANGES["B"])`, en dat moet `False` geven. Daarna volgen meer gevallen, onder andere met een aandeel zonder verandering.
        """),
        L.task("Laat de voorwaarde kloppen voor een groep zonder groei van het aandeel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_polarized():
    box_polarized = L.code_box("polarized", lines=8)
    box_polarized
    return (box_polarized,)


@app.cell(hide_code=True)
def check_polarized(box_polarized):
    result_polarized = L.check("polarized", box_polarized.value)
    result_polarized
    return (result_polarized,)


@app.cell(hide_code=True)
def hints_polarized():
    L.hints(
        "polarized",
        [
            "`change[group]` is de verandering in het aandeel van één `group`, in punten: boven 0 betekent groei. Welk teken zegt dat een getal 0 of kleiner is?",
            "Controleer met de hand met `polarized(C.CHANGES[\"E\"])`: het midden daalde 2 punten en het aandeel van slecht betaalde banen groeide 2, en het aandeel van goed betaalde banen bleef op 0. Een aandeel zonder verandering groeide niet, dus verwacht de check `False`.",
            "`        if change[group] ___ 0:`",
        ],
        why="`change[group] <= 0` stopt bij een groep met een daling of zonder verandering. De check laat eerst landen zien zonder aandeel op 0, dus geeft `change[group] < 0` daar hetzelfde; toch veranderde in land E het aandeel van goed betaalde banen niet, en `polarized(C.CHANGES[\"E\"])` moet `False` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een verzonnen krantenkop meldt dat AI 30% van de taken van supportmedewerkers kan doen, en dat 30% van deze medewerkers hierdoor de baan kwijtraakt.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat zegt de taakbenadering over deze kop?",
        options={
            "headline": "De kop klopt: 30% van de taken betekent 30% van de medewerkers",
            "nothing": "Voor de medewerkers verandert niets, want AI helpt mensen alleen",
            "right": "De kop telt taken, geen banen: sommige taken gaan, andere veranderen, en banen hangen af van vraag en nieuwe taken",
            "all": "Binnenkort raken alle supportmedewerkers de baan kwijt, want AI wordt steeds beter in elke taak, ook in de moeilijke en menselijke",
        },
        correct="right",
        why={
            "right": "Goed: een aandeel taken is geen aandeel banen. AI kan eenvoudige vragen overnemen en helpen bij moeilijke gevallen, terwijl mensen boze bellers kalmeren; of banen verdwijnen, hangt af van de vraag naar support, en van nieuwe taken. Welke van je functies laat zien wat er van de week overblijft?",
            "headline": "30% van de taken is geen 30% van de medewerkers: elke medewerker doet veel taken, en vrijgekomen uren kunnen naar andere taken gaan. Wat telt de taakbenadering?",
            "nothing": "Bij de verzonnen supportmedewerker neemt AI 18 van de 32 uur over: automatisering neemt wel degelijk taken weg. Wat kan er nog meer gebeuren?",
            "all": "Sommige taken blijven bij mensen, zoals boze bellers kalmeren, en er komen nieuwe taken; automatisering in het verleden maakte geen einde aan werk. Wat telt de taakbenadering?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl) ging je na wat een assistent zegt; hier ging je beweringen over banen na, taak voor taak, met [Dictionaries](/course/open/py-dicts?lang=nl) en [Functies](/course/open/py-functions?lang=nl). Volgens je `hours_of` zou AI 46 van de 184 uur van de vijf verzonnen beroepen kunnen overnemen en bij 72 kunnen helpen, en 66 uur blijft mensenwerk. Volgens je `hours_after` vragen de vijf beroepen met AI twee keer zo snel bij hulp nog 102 van de 184 uur: de vertaler 22 van 40, en de boekhouder 11 van 36. Volgens je `polarized` tonen alleen landen A en C van de zes baanpolarisatie. Hierna volgt op de route van dit domein *Net als stoom en elektriciteit? AI als general-purpose technology*: waarom een nieuwe technologie decennia nodig kan hebben om in de cijfers te verschijnen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_hours_after, result_hours_of, result_polarized):
    L.wrap_up(result_hours_of, result_hours_after, result_polarized, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
