# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-tutors. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-tutors", "nl")
    C = L.checks   # stage_means, vs_control en median, de verzonnen school en testscores, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Leren met je eigen AI-assistent](/course/open/start-your-own-assistant?lang=nl) en [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_assistant():
    quick_assistant = L.choice(
        "quick-assistant",
        question="Je zit vast bij een oefening en vraagt je AI-assistent om hulp. Bij welk verzoek blijf jij zelf nadenken?",
        options={
            "answer": "Geef me de code voor een groene check",
            "right": "Geef me één hint, of stel me een vraag terug",
            "fix": "Verbeter mijn code",
            "explain": "Leg elke stap van de oplossing uitgebreid uit, en schrijf daarna de volledige code uit om in het vak te plakken",
        },
        correct="right",
        why={
            "right": "Goed: een hint of een vraag terug laat de laatste stap aan jou, en zo blijft het denkwerk bij jou. Wat doet een tutor voor leren als een leerling om het antwoord vraagt?",
            "answer": "Dan zet de assistent de stap waar het om draait. De check meet dan de code van de assistent, niet wat jij kunt. Waar kun je beter om vragen? Zie [Leren met je eigen AI-assistent](/course/open/start-your-own-assistant?lang=nl).",
            "fix": "Een verbetering geeft je werkende code zonder de reden erachter, en het denkwerk blijft bij de assistent. Waar kun je beter om vragen? Zie [Leren met je eigen AI-assistent](/course/open/start-your-own-assistant?lang=nl).",
            "explain": "Met de hele oplossing uitgeschreven blijft er niets over om zelf te vinden. Welk verzoek laat de laatste stap aan jou? Zie [Leren met je eigen AI-assistent](/course/open/start-your-own-assistant?lang=nl).",
        },
    )
    quick_assistant
    return (quick_assistant,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="Zeven leerlingen halen 2, 3, 3, 4, 4, 5 en 20 punten bij een quiz. Welk getal beschrijft het midden het best?",
        options={
            "mean": "Het gemiddelde, ongeveer 5,9",
            "right": "De mediaan, 4, want één uitschieter verschuift de mediaan nauwelijks",
            "max": "De hoogste score, 20",
            "sum": "De som, 41, want elke score telt erin mee en geen van de zeven leerlingen valt erbuiten, zodat niemand vergeten wordt",
        },
        correct="right",
        why={
            "right": "Goed: gesorteerd is de vierde van de zeven scores 4, en de 20 trekt de mediaan niet omhoog. Waarom zou een onderzoek naar testscores de mediaan geven?",
            "mean": "Het gemiddelde telt de 20 mee en komt boven zes van de zeven scores uit. Welk midden verschuift nauwelijks door één uitschieter? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "max": "De hoogste score is de uitschieter zelf, aan de rand van de data. Welk getal ligt in het midden? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "sum": "Een som groeit met het aantal leerlingen en zegt niets over het midden. Welk getal ligt in het midden? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Vaardigheden voor werken met AI](/course/open/soc-skills?lang=nl) werkte scholing het best vanuit het echte werk van mensen. School is ook scholing, en AI zit nu in elke broekzak: AI kan uitleggen, overhoren en feedback geven, op elk uur. Helpt dat leerlingen bij het leren, of neemt AI het leren over? In [Leren met je eigen AI-assistent](/course/open/start-your-own-assistant?lang=nl) vroeg je een assistent al om hints in plaats van antwoorden; hier zie je wat onderzoek over deze keuze zegt. In deze les zie je twee gelote proeven: in de eerste verhoogde een gewone chatbot de cijfers bij het oefenen en verlaagde de chatbot de cijfers bij de toets, en in de tweede liet een tutor volgens principes van goed lesgeven studenten meer leren dan een college. Daarna bereken je het gemiddelde van elke groep van een verzonnen school, de verandering ten opzichte van de controlegroep, en de mediaan van verzonnen testscores: de middelste waarde uit [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).

    **Een voorbeeld uit het dagelijks leven.** Een leerling plakt een huiswerkopgave in een chatbot en neemt het antwoord over. Het huiswerk is af, en goed. Een week later volgt de toets, zonder chatbot, en de leerling heeft nog nooit alleen een opgave van dit soort opgelost.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_exam = L.guess(
        "chatbot",
        question="Op middelbare scholen in Turkije oefenden leerlingen wiskunde met een gewone chatbot, en later maakten de leerlingen een toets zonder chatbot. Hoe scoorden de leerlingen bij de toets ten opzichte van leerlingen zonder chatbot? Antwoord voordat je verder leest.",
        options={
            "much": "Veel beter, want de chatbot legde elke oefenopgave uit, en zo zagen de leerlingen veel meer uitgewerkte antwoorden",
            "bit": "Iets beter",
            "same": "Ongeveer even goed",
            "right": "Slechter dan de controlegroep",
        },
        reveal="**Slechter.** Bij het oefenen stegen de cijfers van de chatbotgroep met 48 procent, alleen scoorde de groep bij de toets zonder chatbot 17 procent slechter dan de controlegroep. Leerlingen met een tutorversie met hints scoorden bij de toets ongeveer even hoog als de controlegroep.",
    )
    guess_exam
    return (guess_exam,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een tutor, geen antwoordmachine.** Een **AI-tutor** is een chatbot op basis van een LLM en helpt een leerling zoals een bijlesdocent dat doet: met vragen en hints in plaats van kant-en-klare antwoorden. Elke chatbot kan een huiswerkvraag beantwoorden; een tutor is zo gebouwd dat de leerling zelf het denkwerk doet.

        **Hulp met schade.** In een gelote proef uit 2025 gaven Hamsa Bastani en anderen bijna duizend scholieren in Turkije hulp bij het oefenen voor wiskunde. Een groep kreeg een gewone chat met AI, vergelijkbaar met ChatGPT-4. Een tweede groep kreeg een tutorversie met inbreng van docenten, gebouwd om leerlingen met hints te begeleiden in plaats van met directe antwoorden. Een controlegroep oefende met het leerboek en aantekeningen. Bij het oefenen stegen de cijfers: met 48 procent met de gewone chatbot, en met 127 procent met de tutor. Daarna volgde een toets zonder AI, en daar scoorde de groep met de gewone chatbot 17 procent slechter dan de controlegroep. Waarom? De onderzoekers zagen leerlingen leunen op de AI als op een kruk, in het Engels een *crutch*: de AI deed het denkwerk bij het oefenen, en zo bleef er minder hangen. Met de tutor bleef deze schade grotendeels uit: deze groep scoorde bij de toets ongeveer even hoog als de controlegroep. En de leerlingen merkten het niet: leerlingen met hulp van AI schatten het eigen leren te rooskleurig in.

        **Hulp met resultaat.** Gregory Kestin en anderen testten een AI-tutor in een grote natuurkundecursus voor bachelorstudenten aan Harvard, met 194 studenten; de uitkomst verscheen in 2025. Elke student kreeg twee lessen over twee onderwerpen: één college met ervaren docenten, waar de studenten samen aan opgaven werkten, en één les alleen met de AI-tutor. Vooraf en na afloop van elke les maakten de studenten een korte test, met een score van de 5. De mediaan van de score was 2,75 vooraf, 3,5 na het college en 4,5 na de AI-tutor: een winst van 0,75 punt bij het college en 1,75 met de tutor, ongeveer 2,3 keer zo veel; deze sommen komen van de course zelf. Volgens de onderzoekers leren studenten met een AI-tutor meer dan twee keer zo veel, in minder tijd. De mediaan van de tijd met de tutor was 49 minuten, en 83 procent van de studenten vond de uitleg van de AI-tutor even goed als de uitleg van de docenten, of beter.

        **Waarom deze tutor werkte.** Deze tutor was geen gewone chatbot. De docenten bouwden de tutor volgens principes van goed lesgeven, waaronder het beperken van de cognitieve belasting en het stimuleren van een *growth mindset*. De tutor leidde studenten stap voor stap door elk vraagstuk, en de docenten gaven de tutor de uitgewerkte oplossing van elk vraagstuk, voor juiste feedback. Toch waarschuwen de onderzoekers: een AI-tutor hoort de les van een docent niet te vervangen, en docenten horen AI te mijden in situaties waarin studenten op de AI leunen om het denken over te slaan. De Harvard Gazette vat het zo samen: AI-tutors horen de les niet te vervangen, en helpen alle studenten beter voorbereid naar de les te komen.

        **Wat dit betekent.** Samen: een AI met kant-en-klare antwoorden kan het ingeleverde werk van leerlingen verbeteren zonder het leren te verbeteren, en de leerlingen merken het misschien niet. Een AI als tutor kan wel helpen met hints, stappen en vragen, zolang het leren zonder AI gemeten wordt en de docent blijft.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `stage_means` geeft het gemiddelde van elke groep, bij het oefenen of bij de toets. `vs_control` geeft de verandering van elke groep ten opzichte van de controlegroep, in procenten. En `median` geeft de middelste waarde van een lijst testscores: het getal uit het onderzoek aan Harvard.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan vier balken voor wiskunde op de middelbare school, ten opzichte van de controlegroep: met de gewone chatbot stegen de cijfers met 48 procent bij het oefenen en daalden de cijfers met 17 procent bij de toets; met de tutor stegen de cijfers met 127 procent bij het oefenen en bleef de toets ongeveer gelijk. Daaronder de mediaan van een natuurkundetest, van de 5: 2,75 vooraf, 3,5 na het college en 4,5 na de AI-tutor.

        **De data in code.** `C.GROUPS` is een dict met drie verzonnen groepen van een school, `"control"`, `"chatbot"` en `"tutor"`: de controlegroep, de chatbotgroep en de tutorgroep, elk een lijst met 10 leerlingen. Elke leerling is een tuple `(practice, exam)`: de score van de 100 bij het oefenen, en de score bij de toets zonder AI. `C.MEANS` bevat het gemiddelde van elke groep, in `C.MEANS["practice"]` en `C.MEANS["exam"]`. `C.PRE`, `C.AI_POST` en `C.CLASS_POST` zijn verzonnen testscores van de 5 van 8 studenten: vooraf, na de les met de AI-tutor en na het college.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-tutor** | ee-ie-TUU-tor | een chatbot op basis van een LLM, als een bijlesdocent: met vragen en hints in plaats van antwoorden | |
        | **controlegroep** | kon-TROO-le-groep | de groep in een proef zonder nieuwe hulp, om de andere groepen mee te vergelijken | `vs_control` |
        | **kruk** | KRUK | hulp met overname van het werk dat je zelf hoort te leren; in het Engels *crutch* | |
        | **oefenscore en toetsscore** | OE-fen-skoor, TOETS-skoor | de score met de hulp erbij, en de score bij een toets zonder hulp | `stage_means` |
        | **mediaan van een even lijst** | mee-die-AAN | bij een even aantal waarden: de waarde halverwege de twee middelste waarden | `median` |
        """),
        L.watch_out("De school, de leerlingen en alle scores zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen. De gemiddelden van de verzonnen school geven de 48, 127 en 17 procent van Bastani en anderen."),
        L.watch_out("Elke proef liep op één plek: wiskunde op middelbare scholen in Turkije, en natuurkunde aan Harvard. Een uitkomst op één plek is een reden om het elders te testen, geen garantie voor elders."),
        L.watch_out("Een hogere score met AI naast je zegt hoe goed het werk ging, niet hoeveel je leerde. Meet het leren met een toets zonder AI."),
        L.watch_out("De tutor aan Harvard is door de docenten van de cursus gebouwd voor deze lessen, met de uitgewerkte oplossingen erin. Een gewone chatbot met het woord tutor in de naam is iets anders."),
        L.watch_out("De leerlingen in Turkije dachten meer geleerd te hebben dan echt zo was: je gevoel over je eigen leren is geen maat voor het leren."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om met AI te leren, of om een hulpmiddel te beoordelen met de belofte van beter leren:

        1. Bepaal wat jij, of de leerlingen, na afloop zonder AI moeten kunnen.
        2. Vraag de AI om hints, vragen en feedback, niet om het antwoord.
        3. Zet de laatste stap zelf, en leg de stap in je eigen woorden uit.
        4. Meet het leren met een toets zonder AI, tegenover een controlegroep of een moment zonder AI.
        5. Vergelijk het midden van de scores, met de mediaan bij een paar scores ver van de rest.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel gaat door de groepen in `C.GROUPS` en laat van elke groep de eerste leerling zien, met het aantal leerlingen. Daarna laat de cel de gemiddelden van de groepen in `C.MEANS` zien, bij het oefenen en bij de toets, en de testscores van vooraf in `C.PRE`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    for name, students in C.GROUPS.items():
        print(name, students[0], len(students))

    print(C.MEANS["practice"])
    print(C.MEANS["exam"])
    print(C.PRE)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Elke groep heeft `10` leerlingen. De eerste leerling van de controlegroep haalde `25` bij het oefenen en `45` bij de toets; de eerste van de tutorgroep haalde `80` en `46`. Bij het oefenen is het gemiddelde van de controlegroep `40.0`, van de chatbotgroep `59.2` en van de tutorgroep `90.8`; bij de toets `60.0`, `50.0` en `60.0`. Vooraf lopen de 8 testscores van `1.5` tot `4.0`. In Oefening 1 berekent `stage_means` deze gemiddelden; in Oefening 2 maakt `vs_control` er veranderingen ten opzichte van de controlegroep van; in Oefening 3 vindt `median` het midden van de testscores.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_stage_means():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het gemiddelde van elke groep

        `stage_means(groups, stage)` geeft het gemiddelde van elke groep, afgerond op één decimaal. `groups` is een dict zoals `C.GROUPS`, met een lijst leerlingen voor elke groep, en `stage` is `0` voor het oefenen of `1` voor de toets. `means` begint als een lege dict. De buitenste `for`-regel gaat door `groups.items()`: `name` is een groep, en `students` de lijst van de groep. Voor elke groep begint `total` bij `0`, en de binnenste `for`-regel gaat door `students`: elke `student` is een tuple, en `total += student[stage]` telt de score van dit onderdeel op. Vervang de `...` door het gemiddelde van de groep.

        De check roept eerst `stage_means(C.GROUPS, 0)` aan, en dat moet `{"control": 40.0, "chatbot": 59.2, "tutor": 90.8}` geven. Daarna `stage_means(C.GROUPS, 1)`, en dat moet `{"control": 60.0, "chatbot": 50.0, "tutor": 60.0}` geven. Daarna volgen meer gevallen, onder andere met groepen van een andere grootte.
        """),
        L.task("Maak van `means[name]` het totaal van de groep gedeeld door het aantal leerlingen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stage_means():
    box_stage_means = L.code_box("stage_means", lines=9)
    box_stage_means
    return (box_stage_means,)


@app.cell(hide_code=True)
def check_stage_means(box_stage_means):
    result_stage_means = L.check("stage_means", box_stage_means.value)
    result_stage_means
    return (result_stage_means,)


@app.cell(hide_code=True)
def hints_stage_means():
    L.hints(
        "stage_means",
        [
            "`means[name]` hoort het gemiddelde van de groep `name` te bevatten, en `round(..., 1)` rondt af op één decimaal. `total` bevat de scores van de groep bij elkaar opgeteld, `students` is de lijst leerlingen van de groep, en `len` telt de elementen van een lijst. Een gemiddelde is het totaal gedeeld door wat?",
            "Reken het na voor de controlegroep bij het oefenen: de 10 scores zijn samen `400`, en `400` gedeeld door `10` is `40.0`. Een verborgen geval heeft één groep van 2 leerlingen, `(70, 50)` en `(90, 60)`: bij het oefenen moet het gemiddelde `80.0` zijn.",
            "`        means[name] = round(___ / len(___), 1)`",
        ],
        why="`total / len(students)` deelt het totaal van elke groep door het eigen aantal leerlingen. De check laat eerst groepen van 10 leerlingen zien, en daar geeft `total / 10` hetzelfde; alleen moet een groep van 2 leerlingen met oefenscores 70 en 90 het antwoord `80.0` geven, niet `16.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_vs_control():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Ten opzichte van de controlegroep

        `vs_control(means, control)` geeft voor elke groep hoe ver het gemiddelde boven of onder het gemiddelde van de controlegroep ligt, in procenten, afgerond op een geheel getal. `means` is een dict zoals `C.MEANS["practice"]`, met het gemiddelde van elke groep, en `control` is de naam van de controlegroep, zoals `"control"`. `base` is het gemiddelde van de controlegroep, en `changes` begint als een lege dict. De `for`-regel gaat door `means.items()`: `name` is een groep, en `mean` het gemiddelde van de groep. `change` hoort de verandering als aandeel van `base` te bevatten; de volgende regel vermenigvuldigt dit aandeel met 100 en rondt af. Vervang de `...` door dit aandeel.

        De check roept eerst `vs_control(C.MEANS["practice"], "control")` aan, en dat moet `{"control": 0, "chatbot": 48, "tutor": 127}` geven. Daarna `vs_control({"control": 40.0, "app": 50.0}, "control")`, en dat moet `{"control": 0, "app": 25}` geven. Daarna volgen meer gevallen, onder andere met een andere controlegroep.
        """),
        L.task("Maak van `change` de afstand tot het gemiddelde van de controlegroep, als aandeel van `base`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_vs_control():
    box_vs_control = L.code_box("vs_control", lines=8)
    box_vs_control
    return (box_vs_control,)


@app.cell(hide_code=True)
def check_vs_control(box_vs_control):
    result_vs_control = L.check("vs_control", box_vs_control.value)
    result_vs_control
    return (result_vs_control,)


@app.cell(hide_code=True)
def hints_vs_control():
    L.hints(
        "vs_control",
        [
            "`change` hoort te bevatten hoe ver `mean` van `base` ligt, als aandeel van `base`. Wat komt eerst in het verschil, voor een positieve verandering bij een groep boven de controlegroep? En waardoor deel je?",
            "Reken het na voor de chatbotgroep bij het oefenen: `59.2` min `40.0` is `19.2`, en `19.2` gedeeld door `40.0` is `0.48`, en zo `48`. Een verborgen geval is `vs_control({\"lecture\": 3.5, \"tutor\": 4.5}, \"lecture\")`, en dat moet `29` geven voor de tutor.",
            "`        change = (mean ___ base) ___ base`",
        ],
        why="`(mean - base) / base` geeft de verandering van elke groep ten opzichte van de controlegroep van deze aanroep. De check laat eerst gevallen zien met `40.0` als gemiddelde van de controlegroep, en daar geeft `(mean - 40) / 40` hetzelfde; alleen moet de chatbotgroep bij de toets, met de controlegroep op `60.0`, het antwoord `-17` geven, niet `25`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_median():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Het midden van de testscores

        `median(values)` geeft de middelste waarde van een lijst scores. `ordered` bevat de waarden gesorteerd, door `sorted`, en `middle` is de helft van het aantal waarden, naar beneden afgerond door `//`. Bij een oneven aantal waarden is `len(ordered) % 2`, de rest na delen door 2, gelijk aan `1`: dan is `ordered[middle]` de middelste waarde, en de `if` geeft deze waarde terug. Bij een even aantal delen twee waarden het midden, en de mediaan ligt halverwege deze twee. Vervang de `...` door deze waarde.

        De check roept eerst `median(C.PRE)` aan, en dat moet `2.75` geven. Daarna `median(C.AI_POST)`, en dat moet `4.5` geven. Daarna volgen meer gevallen, onder andere met lijsten van een andere lengte.
        """),
        L.task("Laat de laatste `return` de waarde halverwege de twee middelste waarden van `ordered` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_median():
    box_median = L.code_box("median", lines=7)
    box_median
    return (box_median,)


@app.cell(hide_code=True)
def check_median(box_median):
    result_median = L.check("median", box_median.value)
    result_median
    return (result_median,)


@app.cell(hide_code=True)
def hints_median():
    L.hints(
        "median",
        [
            "Bij 8 waarden is `middle` gelijk aan `4`, en de twee middelste waarden van `ordered` staan op de plaatsen `middle - 1` en `middle`, geteld vanaf 0. Halverwege twee getallen ligt de som van de twee gedeeld door 2. Hoe schrijf je dat met `ordered` en `middle`?",
            "Reken het na voor `C.PRE`: gesorteerd is het `[1.5, 2.0, 2.5, 2.5, 3.0, 3.5, 3.5, 4.0]`, en de twee middelste waarden zijn `2.5` en `3.0`, en zo `2.75`. Een verborgen geval is `median([2.0, 4.0, 1.0, 3.0, 5.0, 6.0])`, en dat moet `3.5` geven.",
            "`    return (ordered[middle ___ 1] ___ ordered[middle]) / 2`",
        ],
        why="`(ordered[middle - 1] + ordered[middle]) / 2` ligt halverwege de twee middelste waarden van elke even lijst. De check laat eerst lijsten van 8 scores zien, en daar geeft `(ordered[3] + ordered[4]) / 2` hetzelfde; alleen moet `median([2.0, 4.0, 1.0, 3.0, 5.0, 6.0])` het antwoord `3.5` geven, niet `4.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een verzonnen school geeft elke leerling een chatbot voor het huiswerk. Binnen een maand gaan de cijfers voor het huiswerk omhoog. Het schoolbestuur wil weten of de leerlingen meer leren, en wat de volgende stap is.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welk plan past het best bij de les?",
        options={
            "grades": "Houd de gewone chatbot, want de cijfers voor het huiswerk gingen omhoog",
            "right": "Gebruik een tutor met hints, en meet het leren met een toets zonder AI",
            "ban": "Verbied alle AI op school, voorgoed",
            "everywhere": "Laat elke leerling bij de toetsen ook een chatbot gebruiken, zodat de cijfers voor de toetsen ook stijgen en bij het huiswerk passen",
        },
        correct="right",
        why={
            "right": "Goed: een tutor met hints laat het denkwerk bij de leerlingen, en een toets zonder AI laat zien wat de leerlingen leerden, niet wat de chatbot deed. Hoe zou je vergelijken met een controlegroep?",
            "grades": "In de proef in Turkije stegen de cijfers met een gewone chatbot met 48 procent bij het oefenen, en daalde het cijfer voor de toets zonder chatbot met 17 procent. Wat meten de cijfers voor het huiswerk?",
            "ban": "Een verbod geeft ook de hulp op van een goed gebouwde tutor, zoals bij de studenten natuurkunde aan Harvard. Welke soort AI kan helpen, en hoe zou je dat weten?",
            "everywhere": "Met een chatbot bij de toets meet de score ook de chatbot, en de leerlingen in Turkije dachten al meer geleerd te hebben dan echt zo was. Wat laat zien wat de leerlingen alleen kunnen?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Vaardigheden voor werken met AI](/course/open/soc-skills?lang=nl) werkte scholing vanuit het werk; hier zag je dat hulp bij het werk iets anders is dan leren. In [Leren met je eigen AI-assistent](/course/open/start-your-own-assistant?lang=nl) vroeg je om hints in plaats van antwoorden, en de twee proeven laten zien waarom dat telt. Volgens je `stage_means` steeg het gemiddelde bij het oefenen van 40 in de controlegroep naar 59,2 met de chatbot en 90,8 met de tutor, terwijl de chatbotgroep bij de toets 50 scoorde, onder de 60 van de controlegroep. Volgens je `vs_control` is dat 48 en 127 procent omhoog bij het oefenen, en 17 procent omlaag voor de chatbotgroep bij de toets. Volgens je `median` geven de verzonnen testscores 2,75 vooraf, 4,5 na de AI-tutor en 3,5 na het college: de medianen uit het onderzoek aan Harvard. In [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl) zag je waarom de mediaan nauwelijks verschuift door een paar scores ver van de rest. Hierna volgt op de route van dit domein *Toetsen, plagiaat en AI-detectors*: hoe scholen werk van AI proberen te onderscheiden van werk van leerlingen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_median, result_stage_means, result_vs_control):
    L.wrap_up(result_stage_means, result_vs_control, result_median, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
