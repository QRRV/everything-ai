# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-project-user-test. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-project-user-test", "nl")
    C = L.checks   # success_rate en task_time, TownBot en de verzonnen test, de afbeeldingen en het verslag


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mqm():
    quick_mqm = L.choice(
        "quick-mqm",
        question="Een vertaling heeft één ernstige fout en twee kleine fouten. Welke penalty krijgt de vertaling met de weights van MQM, 5 voor een ernstige fout en 1 voor een kleine?",
        options={
            "count": "3, één per fout",
            "right": "7, de som van de weights",
            "all": "15, 5 voor elk van de drie fouten",
            "worst": "5, want een vertaling telt alleen de ergste fout, een ernstige",
        },
        correct="right",
        why={
            "right": "Goed: 5 + 1 + 1 = 7. In deze les tel je weer, maar nu wat mensen met een toepassing voor elkaar krijgen: welk getal zou je vertellen dat een taak werkt?",
            "count": "3 is het aantal fouten, en MQM weegt elke fout naar de ernst. Wat geven 5, 1 en 1 samen? Zie [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl).",
            "all": "15 weegt elke fout als ernstig, en twee fouten zijn klein. Wat geven 5, 1 en 1 samen? Zie [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl).",
            "worst": "MQM telt de weights van alle fouten op, niet alleen van de ergste. Wat geven 5, 1 en 1 samen? Zie [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl).",
        },
    )
    quick_mqm
    return (quick_mqm,)


@app.cell(hide_code=True)
def quick_check_trust():
    quick_trust = L.choice(
        "quick-trust",
        question="Een team laat mensen de antwoorden van de eigen chatbot beoordelen. Wat maakt de uitkomst betrouwbaarder?",
        options={
            "one": "Laat één expert elk antwoord alleen beoordelen, zodat twee oordelen over hetzelfde antwoord nooit kunnen verschillen",
            "mean": "Rapporteer alleen de gemiddelde score",
            "right": "Laat twee mensen dezelfde antwoorden beoordelen, en rapporteer de overeenstemming boven toeval",
            "tell": "Vertel de beoordelaars welke versie welk antwoord maakte",
        },
        correct="right",
        why={
            "right": "Goed: met Cohen's kappa zie je hoe ver de beoordelaars het eens zijn boven toeval. Hier doen mensen iets met een toepassing, in plaats van de output te beoordelen: wat zou je bij elke poging opschrijven?",
            "one": "Met één beoordelaar zie je niet of een ander net zo zou oordelen. Hoe kom je daarachter? Zie [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl).",
            "mean": "Een gemiddelde zegt niets over hoe ver de beoordelaars het eens zijn. Wat hoort er nog meer in het verslag? Zie [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl).",
            "tell": "Weet een beoordelaar welk systeem welk antwoord maakte, dan kan de beoordelaar een van de twee voortrekken. Wat maakt de uitkomst betrouwbaarder? Zie [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl).",
        },
    )
    quick_trust
    return (quick_trust,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl) beoordeelden mensen wat een systeem maakt. In deze les proberen mensen een toepassing uit, en tel jij wat er gebeurt. De makers van een toepassing weten waar alles zit, en zien daardoor niet waar een nieuwe gebruiker over struikelt. Alleen een test met mensen laat dat zien: welke taken mensen afronden, hoe lang elke taak duurt, en hoe het achteraf voelde. Dit is de eerste stap van je project: je beschrijft een AI-toepassing naar keuze, en test de toepassing met mensen.

    **Een voorbeeld uit het dagelijks leven.** Je legt een vriend uit hoe je bij je huis komt. Voor jou is elke afslag duidelijk, want je loopt de route elke dag. Je vriend raakt toch bij de tweede hoek de weg kwijt.
    """)
    return


@app.cell(hide_code=True)
def predict_completion():
    guess_completion = L.guess(
        "completion",
        question="Sauro verzamelde 1189 taken uit 115 usabilitytests, met in totaal 3472 gebruikers. Welk deel van de pogingen bij een taak slaagde gemiddeld? Antwoord voordat je verder leest.",
        options={
            "half": "Ongeveer de helft",
            "right": "Ongeveer vier van de vijf",
            "most": "Ongeveer 19 van de 20",
            "all": "Bijna allemaal: 99 van de 100 of meer",
        },
        reveal="**Ongeveer vier van de vijf.** Volgens Sauro (2011) laat een analyse van bijna 1200 taken uit usabilitytests een gemiddeld slagingspercentage van 78% zien. De tests kwamen van meer dan twaalf organisaties. Gemiddeld mislukt ongeveer één poging op de vijf, en een taak waarbij elke tester slaagt, doet het beter dan gewoonlijk.",
    )
    guess_completion
    return (guess_completion,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie dingen om te meten.** **Usability** is volgens de norm ISO 9241-11 uit 1998 de mate waarin bepaalde gebruikers met een product bepaalde doelen bereiken, effectief, efficiënt en tevreden, in een bepaalde omgeving van gebruik. In een test met mensen kun je alle drie meten: effectiviteit als of een tester een taak afrondt, efficiëntie als hoe lang de taak duurt, en tevredenheid als hoe het achteraf voelde, met de System Usability Scale uit *Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests*.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Succes.** Nielsen (2001) noemt het **slagingspercentage** het percentage gebruikers dat een taak in een studie kon afronden. Soms geeft Nielsen een deel van de punten voor een half geslaagde taak, met niveaus van volledig succes tot mislukking, en dan raadt Nielsen aan om de niveaus woorden te geven in plaats van nummers. Deze les houdt twee niveaus aan: een tester rondt een taak af, of niet. Bij de vraag hierboven was het gemiddelde over 1189 taken 78%.
        """),
        mo.md(r"""
        **Tijd.** De **taaktijd** is de mediane tijd van de geslaagde pogingen bij een taak. Sauro en Lewis (2010) bekeken 61 taken uit 7 studies: taaktijden in usabilitytests zijn scheef naar rechts. De oorzaak volgens de twee: een paar gebruikers doen ongewoon lang over een taak. Eén trage tester trekt het gemiddelde omhoog, en daardoor zegt een mediaan meer. Bij minder dan 25 gebruikers vonden de twee een ander gemiddelde nog beter, het meetkundig gemiddelde; bij meer gebruikers voldoet de mediaan goed. De course neemt alleen de geslaagde pogingen: een tester die na 30 seconden opgeeft, zou een taak snel laten lijken, en de mislukking telt al mee in het slagingspercentage.
        """),
        mo.md(r"""
        **Je toepassing.** Schrijf voor een test op wat je test: de naam, waar de toepassing voor is, wie de toepassing gebruikt, welke data de toepassing krijgt, en op welke beslissingen over mensen de toepassing invloed heeft, als er zulke beslissingen zijn. Daarna de taken: dingen waarvoor een echte gebruiker de toepassing zou gebruiken, elk met een duidelijk eind, zoals "het formulier voor een parkeervergunning vinden". Het project komt terug bij dezelfde toepassing in de module over recht: daar haalt de volgende stap de toepassing door de AI Act en de AVG, met de gebruikers, de data en de beslissingen uit deze beschrijving.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **usability** | joe-zə-BIL-ə-tie | hoe goed bepaalde gebruikers bepaalde doelen bereiken met een product: effectief, efficiënt en tevreden | — |
        | **slagingspercentage** | | het deel van de pogingen bij een taak dat slaagde, van 0 tot 1 | `success_rate(attempts, task)` |
        | **taaktijd** | | de mediane tijd in seconden van de geslaagde pogingen bij een taak | `task_time(attempts, task)` |
        | `application` | | in je project: de dictionary met de beschrijving van je AI-toepassing en de taken | `application["tasks"]` |
        """),
        L.watch_out("TownBot, de vijf testers, de pogingen en de antwoorden zijn verzonnen door de course; de studies en de getallen daaruit zijn echt. Test je zelf met mensen: vraag het eerst, zeg dat je de toepassing test en niet de mensen zelf, laat iedereen stoppen wanneer iemand wil, en schrijf geen namen op, alleen tester 1, tester 2."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo test je een toepassing met mensen:

    1. Beschrijf de toepassing, en schrijf minstens drie taken op, elk met een duidelijk eind.
    2. Zoek testers die passen bij de gebruikers, minstens een paar, en laat elke tester elke taak proberen zonder je hulp. Schrijf bij elke poging op of de poging slaagde, en hoeveel seconden de poging duurde.
    3. Laat elke tester na de taken de tien stellingen van de System Usability Scale beantwoorden.
    4. Reken per taak het slagingspercentage uit en de mediane tijd van de geslaagde pogingen; daarna de SUS-score van elke tester. Kijk eerst naar de taak met het kleinste slagingspercentage.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    TownBot is een verzonnen chatbot op de website van een gemeente, en vijf testers probeerden de drie taken. De course bewaart de pogingen in `C.ATTEMPTS`. Elke poging is een tuple van drie waarden: het nummer van de taak, of de poging slaagde (`True` of `False`), en het aantal seconden. `for number, done, seconds in attempts:` haalt elke tuple uit elkaar in de drie namen. De cel kiest de pogingen bij taak 2, het formulier voor een parkeervergunning vinden. Voer de cel uit.
    """)
    return


@app.cell
def example_attempts():
    attempts = C.ATTEMPTS
    for number, done, seconds in attempts:
        if number == 2:
            print(done, seconds)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Vijf testers probeerden taak 2, en drie slaagden: een slagingspercentage van 3 / 5 = 0,6. De drie testers met het formulier deden er 95, 160 en 110 seconden over; gesorteerd 95, 110 en 160, en de mediaan is 110. De twee andere testers gaven op na 30 en 45 seconden. Tel je de twee mee, dan zakt de mediaan naar 95, alsof de taak sneller ging. In Oefening 1 beschrijf je je eigen toepassing; in Oefening 2 en 3 reken je deze getallen uit voor elke taak.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_application():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Je toepassing

        `application` is een dictionary met de beschrijving van de AI-toepassing voor je test. Kies een toepassing waar je zelf mee kunt werken, zoals een chatbot, het zoeken in de foto-app van je telefoon, of een vertaalapp. De dictionary heeft zes keys: `name`, `purpose` (waar de toepassing voor is), `users` (wie de toepassing gebruikt), `data` (welke data de toepassing krijgt), `decisions` (op welke beslissingen over mensen de toepassing invloed heeft, of geen) en `tasks`, een lijst van minstens drie taken voor een tester. Vervang elke `...` door je eigen tekst tussen aanhalingstekens, en de `...` in de lijst van `tasks` door je taken.

        De check kijkt of elk van de eerste vijf keys een tekst heeft, en of `tasks` minstens drie taken heeft, elk een tekst. De inhoud van de teksten kies je zelf. Klopt het, dan komt je beschrijving in je project.
        """),
        L.task("Beschrijf je eigen AI-toepassing, met minstens drie taken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_application():
    box_application = L.code_box("application", lines=10)
    box_application
    return (box_application,)


@app.cell(hide_code=True)
def check_application(box_application):
    result_application = L.check("application", box_application.value)
    result_application
    return (result_application,)


@app.cell(hide_code=True)
def hints_application():
    L.hints(
        "application",
        [
            "Een dictionary koppelt elke key aan een waarde, zoals `\"name\": \"TownBot\"`, met een komma na elk paar. Elke `...` wordt een tekst tussen aanhalingstekens; onder `tasks` komt een lijst van teksten tussen vierkante haken.",
            "Controleer met de hand met `len(application[\"tasks\"])`: zo tel je je taken, en een test heeft er drie of meer nodig. De check verwacht dus een getal van 3 of meer, en een tekst voor elk van de andere vijf keys.",
            "`    \"tasks\": [\"___\", \"___\", \"___\"],`",
        ],
        why="De oplossing beschrijft TownBot, de chatbot uit het uitgewerkte voorbeeld. De check kijkt alleen of elk veld een tekst heeft, en zo is elke eigen toepassing ook goed, met minstens drie taken: met minder taken beslist één mislukte taak de hele test.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_success():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Lukte het?

        `success_rate(attempts, task)` geeft het slagingspercentage van één taak: het deel van de pogingen bij `task` dat slaagde, van 0 tot 1. `attempts` is een lijst van tuples, zoals in het uitgewerkte voorbeeld. De loop haalt elke tuple uit elkaar in `number`, `done` en `seconds`; bij elke poging bij `task` groeit `tried` met één, en `succeeded` ook als `done` `True` is. Probeerde niemand de taak, dan geeft de functie `None`. Vervang de `...` door het deel.

        De check roept `success_rate([(1, True, 40), (1, False, 12), (1, True, 60), (1, True, 50)], 1)` aan, en dat moet `0.75` geven. Daarna `success_rate([(2, True, 30), (2, True, 45)], 2)`, dat `1.0` moet geven, en `success_rate([(3, False, 200)], 3)`, dat `0.0` moet geven. Daarna meer gevallen, met pogingen bij verschillende taken door elkaar, en de test van TownBot erbij.
        """),
        L.task("Geef het deel van de pogingen bij deze taak dat slaagde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_success():
    box_success = L.code_box("success", lines=12)
    box_success
    return (box_success,)


@app.cell(hide_code=True)
def check_success(box_success):
    result_success = L.check("success", box_success.value)
    result_success
    return (result_success,)


@app.cell(hide_code=True)
def hints_success():
    L.hints(
        "success",
        [
            "Na de loop staat in `tried` hoeveel pogingen bij deze taak hoorden, en in `succeeded` hoeveel daarvan lukten. Het deel is het ene getal gedeeld door het andere.",
            "Controleer met de hand met `success_rate([(1, True, 20), (2, False, 15), (2, True, 80), (1, False, 9)], 2)`: twee pogingen hoorden bij taak 2, en één daarvan slaagde. De check verwacht dus `0.5`.",
            "`    return ___ / ___`",
        ],
        why="`succeeded / tried` deelt de geslaagde pogingen door alle pogingen bij deze taak. Met `len(attempts)` onder de deelstreep tellen de pogingen bij de andere taken ook mee. De check laat eerst gevallen zien waarin elke poging bij dezelfde taak hoort, zodat `len(attempts)` pas bij de andere gevallen fout gaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_timing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe lang duurde het?

        `task_time(attempts, task)` geeft de taaktijd: de mediane tijd van de geslaagde pogingen bij `task`. De loop haalt elke poging uit elkaar in `number`, `done` en `seconds`, en `times.append(seconds)` bewaart de tijd van een poging in `times`. Is `len(times)` 0, dan slaagde niemand, en geeft de functie `None`. De laatste regels zoeken de mediaan, zoals in *Data beschrijven: gemiddelde, mediaan en spreiding*: `times.sort()` sorteert de tijden, en `middle` is de plek in het midden, want `//` deelt en laat de rest weg. `len(times) % 2 == 1` klopt bij een oneven aantal tijden, want `%` geeft de rest van de deling; bij een even aantal is de mediaan het gemiddelde van de twee middelste. Vervang de `...` door een voorwaarde: de poging hoort bij deze taak, en de poging slaagde.

        De check roept `task_time([(1, True, 40), (1, False, 12), (1, True, 60), (1, True, 50)], 1)` aan, en dat moet `50` geven. Daarna `task_time([(2, True, 30), (2, True, 45)], 2)`, dat `37.5` moet geven, en `task_time([(3, False, 200)], 3)`, dat `None` moet geven. Daarna meer gevallen, met pogingen bij verschillende taken door elkaar, en de test van TownBot erbij.
        """),
        L.task("Bewaar de tijd van een poging alleen als de poging bij deze taak hoort en slaagde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_timing():
    box_timing = L.code_box("timing", lines=13)
    box_timing
    return (box_timing,)


@app.cell(hide_code=True)
def check_timing(box_timing):
    result_timing = L.check("timing", box_timing.value)
    result_timing
    return (result_timing,)


@app.cell(hide_code=True)
def hints_timing():
    L.hints(
        "timing",
        [
            "`number` is de taak van een poging, en `done` zegt of de poging slaagde. Bewaar de tijd alleen als allebei klopt: `number` is gelijk aan `task`, en `done` is `True`. Twee voorwaarden verbind je met `and`.",
            "Controleer met de hand met `task_time([(1, True, 20), (2, True, 70), (2, True, 80), (1, True, 9)], 1)`: de twee pogingen bij taak 1 duurden 20 en 9 seconden, en de mediaan van twee tijden is het gemiddelde ervan. De check verwacht dus `14.5`.",
            "`        if ___ == task and ___:`",
        ],
        why="`number == task and done` bewaart een poging alleen als de poging bij deze taak hoort en slaagde. Met alleen `done` tellen de pogingen bij de andere taken ook mee. De check laat eerst gevallen zien waarin elke poging bij dezelfde taak hoort, zodat alleen `done` pas bij de andere gevallen fout gaat.",
    )
    return


@app.cell(hide_code=True)
def text_own_test():
    mo.vstack([
        mo.md(r"""
        ### Wat je project nu kan

        Test je toepassing nu echt. Zoek een paar mensen die passen bij de gebruikers; is er niemand in de buurt, test de toepassing dan zelf, en weet dat je geen nieuwe gebruiker bent. Geef elke tester de taken een voor een, zonder te helpen, en meet elke poging met een stopwatch. Schrijf op of de poging slaagde; een tester die opgeeft of langer dan vijf minuten bezig is, slaagde niet. Laat elke tester na de taken de tien stellingen van de System Usability Scale beantwoorden, van 1, helemaal oneens, tot 5, helemaal eens. De stellingen zijn vertaald door de course:
        """),
        mo.Html(C.statements(L.lang)),
        mo.md(r"""
        Vervang daarna de pogingen en de antwoorden van TownBot in de cel hieronder door de pogingen en antwoorden van je eigen test: in `my_attempts` een tuple voor elke poging, en in `my_sus` een lijst van tien antwoorden voor elke tester. Voer de cel uit. Het verslag eronder gebruikt je `success_rate` en `task_time`, en de taken van je `application`.
        """),
    ])
    return


@app.cell
def my_test():
    my_attempts = [
        (1, True, 35), (2, True, 95), (3, True, 70),
        (1, True, 52), (2, False, 30), (3, True, 64),
        (1, True, 41), (2, True, 160), (3, False, 200),
        (1, True, 38), (2, True, 110), (3, True, 58),
        (1, True, 120), (2, False, 45), (3, True, 81),
    ]
    my_sus = [
        [4, 2, 4, 2, 4, 2, 4, 2, 4, 2],
        [3, 3, 3, 2, 4, 3, 3, 3, 3, 2],
        [5, 1, 4, 2, 5, 1, 4, 1, 5, 2],
        [4, 2, 4, 1, 4, 2, 4, 2, 3, 2],
        [2, 4, 3, 3, 3, 4, 2, 4, 3, 3],
    ]
    return my_attempts, my_sus


@app.cell(hide_code=True)
def demo_report(my_attempts, my_sus, result_application, result_success, result_timing):
    _r = (result_application, result_success, result_timing)   # so that this cell runs after every check
    mo.Html(C.report(my_attempts, my_sus, L.lang))
    return


@app.cell(hide_code=True)
def text_exercise_claim():
    mo.md(r"""
    ### Oefening 4. Eén zin in het verslag

    Gebruik het verslag van de test van TownBot: alle 5 testers rondden taak 1 af, in een mediaan van 41 seconden; 3 van de 5 rondden taak 2 af, in 110 seconden; 4 van de 5 rondden taak 3 af, in 67 seconden; en de gemiddelde SUS-score is 67.
    """)
    return


@app.cell(hide_code=True)
def choice_claim_cell():
    choice_claim = L.choice(
        "claim",
        question="Welke zin hoort in het verslag van TownBot?",
        options={
            "people": "40% van de mensen in de gemeente vindt het parkeerformulier niet met TownBot",
            "percent": "TownBot is voor 67% bruikbaar, want de gemiddelde SUS-score is 67",
            "right": "Twee van de vijf testers vonden het parkeerformulier niet: verbeter eerst taak 2, en test dan opnieuw",
            "fast": "Taak 2 gaat voor de meeste mensen snel: de helft van alle pogingen, de mislukte meegeteld, was binnen 95 seconden klaar",
        },
        correct="right",
        why={
            "right": "Goed: vijf testers laten zien waar mensen vastlopen, en een test na de verbetering laat zien of de verbetering hielp. Naar welke taak zou je na taak 2 kijken?",
            "people": "Vijf testers zeggen weinig over alle mensen in een gemeente: met andere testers kan het deel heel anders uitvallen. Wat kunnen vijf testers je wel laten zien?",
            "percent": "Een SUS-score is geen percentage, ook al loopt de score van 0 tot 100. Wat laat het verslag per taak zien?",
            "fast": "De twee mislukte pogingen waren kort omdat de testers opgaven, niet omdat de taak snel ging. Bij welke pogingen hoort de tijd van een taak?",
        },
    )
    choice_claim
    return (choice_claim,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Output beoordelen met mensen](/course/open/hai-human-evaluation?lang=nl) beoordeelden mensen wat een systeem maakt; hier probeerden mensen een toepassing uit, en telde jij wat er gebeurde. Met je `success_rate` rondde elke tester taak 1 van TownBot af, drie van de vijf taak 2, en vier van de vijf taak 3: 12 van de 15 pogingen, 80%, dicht bij het gemiddelde van 78% bij Sauro. Met je `task_time` duurt taak 2 een mediaan van 110 seconden; tel je de twee mislukte pogingen mee, dan lijkt de taak sneller: 95 seconden. De gemiddelde SUS-score van 67 ligt net onder het gemiddelde van 68, terwijl de mediaan 75 is: één tester met 37,5 trekt het gemiddelde omlaag, zoals een trage tester een gemiddelde tijd omhoog trekt. Je beschrijving staat nu in je project; de module over recht haalt dezelfde toepassing door de AI Act en de AVG. In *Ethische theorieën toegepast op AI* bekijk je één beslissing van een AI-systeem vanuit verschillende ethische theorieën.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_claim, result_application, result_success, result_timing):
    L.wrap_up(result_application, result_success, result_timing, choice_claim)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
