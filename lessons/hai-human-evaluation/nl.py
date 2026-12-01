# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-human-evaluation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-human-evaluation", "nl")
    C = L.checks   # penalty en prefer, de verzonnen vertalingen en beoordelaars, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl) en [Goed labelen: richtlijnen en overeenstemming](/course/open/data-annotation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sus():
    quick_sus = L.choice(
        "quick-sus",
        question="Na een usabilitytest beantwoordt elke tester de tien stellingen van de System Usability Scale, van 1 tot 5. Wat geven de tien antwoorden van één tester?",
        options={
            "right": "Eén score van 0 tot 100, en geen percentage",
            "ten": "Tien losse scores, één per stelling",
            "share": "Het deel van de problemen dat deze tester vond",
            "mean": "Het gemiddelde van de tien antwoorden, van 1 tot 5, met elke stelling op dezelfde manier geteld",
        },
        correct="right",
        why={
            "right": "Goed: een oneven stelling telt het antwoord min 1, een even stelling 5 min het antwoord, en de som keer 2,5 geeft een score van 0 tot 100. Maar de 4 van de ene tester is soms de 3 van een andere: wat doet dat met een score?",
            "ten": "De SUS telt de tien antwoorden op tot één score. Welk bereik heeft de score? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
            "share": "Het deel van de problemen komt uit het kijken naar gebruikers, ongeveer 31% bij één gebruiker, en de SUS is een vragenlijst. Wat geeft de vragenlijst? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
            "mean": "De helft van de stellingen is negatief, en de antwoorden daarop worden eerst omgedraaid; de som keer 2,5 geeft de score. Welk bereik heeft de score? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
        },
    )
    quick_sus
    return (quick_sus,)


@app.cell(hide_code=True)
def quick_check_kappa():
    quick_kappa = L.choice(
        "quick-kappa",
        question="Twee annotatoren geven bij 80% van de berichten hetzelfde label, en door toeval zou dat bij 60% gebeuren. Wat is Cohen's kappa?",
        options={
            "eighty": "0,8, hoe vaak de twee het eens zijn",
            "right": "0,5, de helft van de ruimte boven toeval",
            "twenty": "0,2, de overeenstemming min toeval",
            "ratio": "Ongeveer 1,33, de overeenstemming gedeeld door toeval, want de twee zijn het vaker eens dan toeval",
        },
        correct="right",
        why={
            "right": "Goed: (0,8 - 0,6) / (1 - 0,6) = 0,5. Zouden twee mensen die dezelfde antwoorden beoordelen het vaker eens zijn over scores, of over keuzes tussen twee antwoorden?",
            "eighty": "80% is hoe vaak de twee het eens zijn, en kappa haalt het toeval eruit. Welk deel van de ruimte boven 60% gebruiken de twee? Zie [Goed labelen: richtlijnen en overeenstemming](/course/open/data-annotation?lang=nl).",
            "twenty": "0,2 is de overeenstemming boven toeval, en kappa deelt dat getal door de ruimte boven toeval, 1 - 0,6. Wat geeft dat? Zie [Goed labelen: richtlijnen en overeenstemming](/course/open/data-annotation?lang=nl).",
            "ratio": "Kappa deelt niet door het toeval: kappa deelt de overeenstemming boven toeval door de ruimte boven toeval. Wat geeft (0,8 - 0,6) / (1 - 0,6)? Zie [Goed labelen: richtlijnen en overeenstemming](/course/open/data-annotation?lang=nl).",
        },
    )
    quick_kappa
    return (quick_kappa,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl) probeerden mensen een ontwerp uit. Vaak gaat de vraag over wat een systeem maakt: klopt deze vertaling, helpt dit antwoord van een chatbot? Een programma kan woorden tellen, maar of een tekst goed is, beoordelen mensen. En mensen oordelen verschillend. Deze les laat drie manieren zien om mensen te vragen, en hoe je ziet hoeveel je op de antwoorden kunt bouwen, met de overeenstemming boven toeval uit [Goed labelen: richtlijnen en overeenstemming](/course/open/data-annotation?lang=nl).

    **Een voorbeeld uit het dagelijks leven.** Twee vrienden geven pizzeria's sterren. De een geeft bijna elke zaak 5 sterren, de ander nooit meer dan 3. De sterren komen bijna nooit overeen. Maar vraag welke van twee zaken beter is, en de twee zijn het over bijna elk paar eens.
    """)
    return


@app.cell(hide_code=True)
def predict_ranking():
    guess_ranking = L.guess(
        "ranking",
        question="In 2007 lieten Callison-Burch en collega's beoordelaars vertalingen van machines op twee manieren beoordelen: met een score van 1 tot 5 voor vloeiendheid en een voor adequaatheid, hoeveel van de betekenis een vertaling bewaart, of met een rangschikking van vijf vertalingen van dezelfde zin, van beste tot slechtste. Bij welke manier waren twee beoordelaars het vaker eens boven toeval? Antwoord voordat je verder leest.",
        options={
            "scores": "Bij de scores van 1 tot 5",
            "same": "Bij beide manieren ongeveer even vaak",
            "right": "Bij de rangschikkingen",
            "neither": "Bij geen van beide: twee beoordelaars waren het bij beide manieren niet vaker eens dan toeval",
        },
        reveal="**Bij de rangschikkingen.** Kappa, de overeenstemming boven toeval, was 0,250 voor vloeiendheid en 0,226 voor adequaatheid, tegen 0,373 voor het rangschikken van hele zinnen. Het toeval telde als 1 op 5 bij een schaal van vijf stappen, en als 1 op 3 bij een paar vertalingen: beter, even goed of slechter. De auteurs schreven dat de kappa's voor vloeiendheid en adequaatheid reden gaven om te twijfelen aan deze maten. Rangschikken ging ook sneller: 20 seconden per zin, tegen 26 seconden voor de twee scores. Volgens de auteurs moest rangschikken in volgende evaluaties de plaats van de scores innemen.",
    )
    guess_ranking
    return (guess_ranking,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie manieren om te vragen.** **Human evaluation** is de output van een model laten beoordelen door mensen, met een score of een vergelijking, bijvoorbeeld op vloeiendheid, juistheid, of welk van twee antwoorden beter is. De meest gebruikte manier is een score. Volgens Callison-Burch en collega's (2007) was de gangbaarste methode om vertalingen van machines met de hand te beoordelen: waarden geven op twee schalen van vijf punten, voor vloeiendheid en adequaatheid. Vloeiendheid loopt van 5, vlekkeloos Engels, tot 1, onbegrijpelijk, en adequaatheid van 5, alles van de betekenis, tot 1, niets. Van der Lee en collega's (2019) gingen 89 papers over gegenereerde tekst na, van twee conferenties uit 2018: de Likert-schaal van vijf punten kwam het vaakst voor, met beoordelingen van voorkeur als goede tweede. Het probleem met een score: er zijn geen duidelijke richtlijnen voor welke waarde een vertaling krijgt. Daardoor bedenken veel beoordelaars eigen vuistregels, of lezen de schaal relatief in plaats van absoluut. De 4 van de ene beoordelaar is de 3 van een andere.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Fouten markeren.** **MQM** is een schema, Multidimensional Quality Metrics, waarin getrainde vertalers elke fout in een vertaling markeren met de soort en de ernst; de score volgt uit de gewogen fouten. Freitag en collega's (2021) lieten professionele vertalers, allemaal met de doeltaal als moedertaal, elke fout markeren in vertalingen van Engels naar Duits en van Chinees naar Engels; drie vertalers uit een groep van zes beoordeelden elk stuk tekst. Een ernstige fout (major) telt 5, een kleine fout (minor) 1, een kleine fout in de interpunctie 0,1, en een stuk dat onvertaald bleef 25, en zo loopt de score van een stuk tekst van 0, perfect, tot 25, het slechtst: lager is beter. De uitkomst verschilde van de WMT, een jaarlijkse vergelijking van vertaalsystemen: de systemen kwamen in een heel andere volgorde dan bij de crowd workers van de WMT, met een duidelijke voorkeur voor vertalingen van mensen boven de vertalingen van machines. Met MQM kwamen de vertalingen van mensen boven alle machines uit.
        """),
        mo.md(r"""
        **Kiezen tussen twee.** Een **paarsgewijze vergelijking** is twee outputs voor dezelfde input naast elkaar beoordelen en de betere kiezen, of gelijkspel; mensen zijn het vaker eens over welke van twee beter is dan over hoe goed één output is. Callison-Burch en collega's vroegen beoordelaars om elke vertaling van een hele zin te rangschikken van beste tot slechtste, tegenover de andere vertalingen, met gelijke plaatsen toegestaan. Een rangschikking van vijf vertalingen bevat een keuze voor elk paar, en gaf een veel hogere overeenstemming tussen beoordelaars. Het achteraf omzetten van de oude scores in keuzes hielp weinig: de overeenstemming steeg nauwelijks. Novikova, Dušek en Rieser (2018) lieten crowd workers outputs ten opzichte van elkaar beoordelen, op een schaal zonder vaste stappen, en dat maakte de beoordelingen volgens de auteurs duidelijk betrouwbaarder en consistenter dan met traditionele methoden. Het advies van Van der Lee en collega's: Likert-schalen van zeven punten met meerdere vragen, of een (continue) rangschikking.
        """),
        mo.md(r"""
        **Hoeveel je erop kunt bouwen.** Laat, zoals bij labels in [Goed labelen: richtlijnen en overeenstemming](/course/open/data-annotation?lang=nl), twee mensen dezelfde outputs beoordelen, en bereken Cohen's kappa. Van der Lee en collega's vonden een mediaan van 4 annotatoren, maar slechts 12,5% van de papers met een human evaluation rapporteerde de overeenstemming tussen annotatoren. In Oefening 1 telt `penalty(errors, weights)` de weights van de fouten in één vertaling op, zoals MQM doet, en in Oefening 2 zet `prefer(a, b)` de scores van één beoordelaar om in een keuze per vraag.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **human evaluation** | HJOE-mən ie-vel-joe-EE-sjən | de output van een model laten beoordelen door mensen, met een score of een vergelijking, bijvoorbeeld op vloeiendheid, juistheid, of welk van twee antwoorden beter is | — |
        | **MQM** | em-kuu-EM | een schema, Multidimensional Quality Metrics, waarin getrainde vertalers elke fout in een vertaling markeren met de soort en de ernst; de score volgt uit de gewogen fouten | `penalty(errors, weights)` |
        | **paarsgewijze vergelijking** | PAARS-ghə-wei-zə vər-GHEI-lə-king | twee outputs voor dezelfde input naast elkaar beoordelen en de betere kiezen, of gelijkspel; mensen zijn het vaker eens over welke van twee beter is dan over hoe goed één output is | `prefer(a, b)` |
        """),
        L.watch_out("De acht vertalingen en de fouten daarin, de twee beoordelaars en de scores, het uitgewerkte voorbeeld en het team van Oefening 3 zijn verzonnen door de course. De studies en de getallen daaruit zijn echt, zoals de kappa van 0,373 voor rangschikken en de weights 5 en 1 van MQM."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om outputs met mensen te beoordelen:

    1. Kies wat je vraagt: een score, gemarkeerde fouten, of een keuze tussen twee outputs voor dezelfde input.
    2. Schrijf richtlijnen met voorbeelden, en laat minstens twee mensen dezelfde outputs beoordelen, zonder te vertellen welk systeem wat maakte.
    3. Maak van de antwoorden één getal per systeem: een gemiddelde score, een som van gewogen fouten, of hoe vaak het systeem wint.
    4. Bereken hoe goed de mensen het eens zijn boven toeval, rapporteer de overeenstemming samen met wie er beoordeelde, en lees de outputs waarover de mensen het oneens zijn.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een vertaling met drie gemarkeerde fouten: één ernstige fout in de juistheid (accuracy), waar de betekenis veranderde, en twee kleine fouten in de vloeiendheid (fluency), zoals een onhandige woordvolgorde. Elke fout is een tuple van twee strings, de soort en de ernst, en `for kind, severity in errors:` haalt elke tuple uit elkaar in de twee namen. `len(errors)` telt de fouten. Voer de cel uit.
    """)
    return


@app.cell
def example_errors():
    errors = [("accuracy", "major"), ("fluency", "minor"), ("fluency", "minor")]
    for kind, severity in errors:
        print(kind, severity)
    print(len(errors))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In elke ronde van de loop krijgen `kind` en `severity` de twee strings van één fout. De cel telt 3 fouten, maar MQM weegt de fouten: 5 + 1 + 1 = 7. In Oefening 1 telt je `penalty` de weights op. In Oefening 2 zet je scores om in keuzes.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_penalty():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Weeg de fouten

        `penalty(errors, weights)` geeft de MQM-penalty van één vertaling: de som van de weights van de fouten. `errors` is een lijst van tuples van een soort en een ernst, zoals in het uitgewerkte voorbeeld, en `weights` is een dict met een weight voor elke ernst, zoals `{"minor": 1, "major": 5}`. De loop gaat met `for kind, severity in errors:` door de fouten, en telt op bij `total`. Vervang de `...` door de weight van deze fout.

        De check roept `penalty([("accuracy", "major"), ("fluency", "minor")], {"minor": 1, "major": 5})` aan, en dat moet `6` geven. Daarna `penalty([], {"minor": 1, "major": 5})`, dat `0` moet geven, en `penalty([("fluency", "minor"), ("style", "minor"), ("terminology", "minor")], {"minor": 1, "major": 5})`, dat `3` moet geven. Daarna meer gevallen, met de acht vertalingen uit de afbeelding en andere weights erbij.
        """),
        L.task("Tel de weight van elke fout op, volgens de ernst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_penalty():
    box_penalty = L.code_box("penalty", lines=6)
    box_penalty
    return (box_penalty,)


@app.cell(hide_code=True)
def check_penalty(box_penalty):
    result_penalty = L.check("penalty", box_penalty.value)
    result_penalty
    return (result_penalty,)


@app.cell(hide_code=True)
def hints_penalty():
    L.hints(
        "penalty",
        [
            "`weights` is een dict: `weights[\"minor\"]` geeft de weight van een kleine fout. In elke ronde bevat `severity` de ernst van deze fout, en `total` groeit met de weight van de fout.",
            "Controleer met de hand met `penalty([(\"accuracy\", \"major\"), (\"accuracy\", \"major\")], {\"minor\": 1, \"major\": 5})`: twee ernstige fouten wegen elk 5. De check verwacht dus `10`.",
            "`        total = total + ___`",
        ],
        why="`weights[severity]` zoekt de weight bij de ernst van deze fout op, en zo werkt dezelfde functie met elke weights, zoals 10 voor een ernstige fout. De check laat eerst gevallen zien met altijd de weights 1 en 5, zodat een functie met deze getallen in de eigen code pas bij de andere gevallen fout gaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_prefer():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke van twee?

        `prefer(a, b)` zet de scores van één beoordelaar om in keuzes: per vraag `"A"` als chatbot A hoger scoorde, `"B"` als B hoger scoorde, en `"tie"`, gelijkspel, als beide scores gelijk zijn. `a` en `b` zijn lijsten van scores, en `a[i]` en `b[i]` horen bij vraag `i`. De loop gaat door `range(len(a))`. Elke `choice` begint bij `"tie"` en wordt `"A"` als `a[i] > b[i]`, en `choices.append(choice)` voegt de keuze toe aan `choices`. Vervang de `...` door een voorwaarde: B scoort bij vraag `i` hoger dan A.

        De check roept `prefer([5, 2], [3, 4])` aan, en dat moet `["A", "B"]` geven. Daarna `prefer([1, 4, 3], [2, 2, 5])`, dat `["B", "A", "B"]` moet geven, en `prefer([3], [1])`, dat `["A"]` moet geven. Daarna meer gevallen, met de twee beoordelaars uit de afbeelding en gelijke scores erbij.
        """),
        L.task("Kies alleen B als B hoger scoort dan A."),
    ])
    return


@app.cell(hide_code=True)
def exercise_prefer():
    box_prefer = L.code_box("prefer", lines=11)
    box_prefer
    return (box_prefer,)


@app.cell(hide_code=True)
def check_prefer(box_prefer):
    result_prefer = L.check("prefer", box_prefer.value)
    result_prefer
    return (result_prefer,)


@app.cell(hide_code=True)
def hints_prefer():
    L.hints(
        "prefer",
        [
            "`a[i]` is de score van A bij vraag `i`, en `b[i]` de score van B. De eerste `if` zet de keuze op `\"A\"` met `>`. Welke vergelijking zet de keuze op `\"B\"`? Bij twee gelijke scores blijft de keuze `\"tie\"`.",
            "Controleer met de hand met `prefer([2, 4], [4, 4])`: bij de eerste vraag scoort B hoger, en bij de tweede scoren beide 4. De check verwacht dus `[\"B\", \"tie\"]`.",
            "`        if ___:`",
        ],
        why="`a[i] < b[i]` is alleen `True` als B hoger scoort. Met `<=` worden twee gelijke scores een winst voor B. De check laat eerst gevallen zien zonder twee gelijke scores, en `<=` gaat pas bij de andere gevallen fout.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_method():
    mo.md(r"""
    ### Oefening 3. Hoe vraag je het?

    Gebruik de drie manieren om mensen te vragen.
    """)
    return


@app.cell(hide_code=True)
def choice_method_cell():
    choice_method = L.choice(
        "method",
        question="Een verzonnen team gaat twee versies van de eigen chatbot vergelijken. Dertig vrijwilligers zonder enige training beoordelen de antwoorden van beide versies op dezelfde 200 vragen. Welke manier van vragen past het best?",
        options={
            "score": "Laat de vrijwilligers elk antwoord een score van 1 tot 5 geven",
            "mqm": "Laat de vrijwilligers elke fout markeren met soort en ernst",
            "right": "Toon beide antwoorden naast elkaar en laat de betere kiezen, of gelijkspel",
            "guess": "Laat de vrijwilligers bij elk antwoord raden of een mens of een chatbot het schreef",
        },
        correct="right",
        why={
            "right": "Goed: een keuze tussen twee vraagt geen schaal die elke vrijwilliger anders leest, en mensen zijn het vaker eens over welke van twee beter is dan over hoe goed één antwoord is. Zou je nog steeds berekenen hoe goed de vrijwilligers het eens zijn?",
            "score": "Zonder training leest elke vrijwilliger de schaal anders: de een geeft bijna alles een 5, de ander nooit meer dan 3. Welke manier vraagt helemaal geen schaal?",
            "mqm": "Fouten markeren met soort en ernst vraagt om getrainde mensen, zoals de professionele vertalers van Freitag en collega's. Welke manier lukt goed bij vrijwilligers zonder training?",
            "guess": "Raden naar de schrijver van een antwoord, een mens of een chatbot, zegt niets over welke versie beter antwoordt. Welke manier vergelijkt de twee versies direct?",
        },
    )
    choice_method
    return (choice_method,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl) probeerden mensen een ontwerp uit; hier beoordeelden mensen wat een systeem maakt. Met je `penalty` maakt systeem B minder fouten dan A, 3 tegen 7, en scoort B toch slechter, 11 tegen 7, omdat twee fouten van B de betekenis veranderen. Met je `prefer` kiezen de twee beoordelaars bij 9 van de 10 vragen hetzelfde, terwijl slechts 1 van de 20 scores gelijk is. Zoals in [Goed labelen: richtlijnen en overeenstemming](/course/open/data-annotation?lang=nl) haalt kappa het toeval eruit: 0,83 voor de keuzes, en -0,25 voor de scores. Echte beoordelaars zijn minder netjes dan deze twee: in de studie uit 2007 steeg kappa voor vloeiendheid door het omzetten van scores in keuzes slechts van 0,250 naar 0,281, en met een rangschikking vanaf het begin naar 0,373. In *Project: je AI-toepassing, beschreven en getest met mensen* test je een eigen toepassing met mensen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_method, result_penalty, result_prefer):
    L.wrap_up(result_penalty, result_prefer, choice_method)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
