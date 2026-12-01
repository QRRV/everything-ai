# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-wisdom-of-crowds. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-wisdom-of-crowds", "nl")
    C = L.checks   # crowd_error and beaten, the made-up crowds, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl) en [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_team():
    quick_team = L.choice(
        "quick-team",
        question="Wanneer kon een team van mens en AI allebei de leden alleen verslaan?",
        options={
            "right": "Als de twee verschillende fouten maken, en het team weet wie het wanneer moet vertrouwen",
            "more": "Als de AI meer goed heeft dan de mens",
            "always": "Als het team altijd de AI volgt",
            "together": "Altijd, want twee leden weten samen meer dan één, welke fouten elk van beide ook maakt, en een team telt de kennis van allebei mee",
        },
        correct="right",
        why={
            "right": "Goed: dat is complementariteit, en daar zijn verschillende fouten voor nodig. In deze les kiest een menigte niet één van de leden: de menigte neemt het gemiddelde van veel schattingen, en de verschillende fouten heffen elkaar op.",
            "more": "De AI had er 14 van de 20 goed en de mens 13. Met een beter lid alleen verslaat een team nog niet allebei de leden. Waarin moesten de twee verschillen? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "always": "Een team dat altijd de AI volgt, haalt precies wat de AI haalt. Wanneer volgde het team de mens? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "together": "In een overzicht van 106 experimenten deden teams van mens en AI het gemiddeld slechter dan de betere van de twee alleen. Wat heeft een team nodig om allebei te verslaan? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
        },
    )
    quick_team
    return (quick_team,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="20 beoordelaars schatten hoeveel knikkers er in een pot zitten, en één van de twintig typt 8000 in plaats van 800. Wat gebeurt er met het gemiddelde en de mediaan van de 20 schattingen?",
        options={
            "same": "Allebei stijgen evenveel",
            "right": "Het gemiddelde springt omhoog, en de mediaan verschuift nauwelijks",
            "median": "De mediaan springt omhoog, en het gemiddelde verschuift nauwelijks",
            "neither": "Geen van beide verschuift veel, want één schatting op twintig telt maar voor een twintigste mee, in het gemiddelde net als in de mediaan",
        },
        correct="right",
        why={
            "right": "Goed: de tikfout maakt het totaal 7.200 groter, dus gaat het gemiddelde van de 20 met 360 omhoog, terwijl de mediaan nog steeds naar de twee middelste schattingen kijkt. In deze les kom je allebei tegen: Francis Galton nam de middelste schatting van een menigte, en de oefeningen nemen het gemiddelde.",
            "same": "De mediaan kijkt alleen naar de middelste waarden na het sorteren, en een tikfout bovenaan verandert het midden niet. Aan welke van de twee trekt één uitschieter? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "median": "Het is andersom: het gemiddelde telt alle waarden op, dus trekt één uitschieter eraan, terwijl het midden van de gesorteerde waarden nauwelijks verandert. Welke van de twee verschuift? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "neither": "Een twintigste van 7.200 extra is nog altijd 360 extra in het gemiddelde, terwijl de mediaan alleen naar het midden kijkt. Welke van de twee verschuift? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Vraag één persoon hoeveel knikkers er in een pot zitten, en de schatting kan er ver naast zitten. Vraag 40 mensen, en neem het gemiddelde van alle schattingen: vaak ligt dat dichter bij de waarheid dan de meeste losse schattingen. AI gebruikt dezelfde truc: veel systemen nemen het gemiddelde van de uitkomsten van meerdere modellen, en veel voorspellingen middelen over veel voorspellers. Maar het werkt alleen onder één voorwaarde, en het is makkelijk om de voorwaarde te missen. In deze les reken je uit hoe ver het gemiddelde van een menigte van de waarheid af ligt, en ontdek je waarom een menigte met een gedeelde fout ernaast blijft zitten, hoe groot de menigte ook wordt.

    **Een voorbeeld uit het dagelijks leven.** Vijf mensen klokken dezelfde hardloper met een stopwatch. Sommigen drukken net te vroeg, anderen net te laat, en het gemiddelde van de vijf tijden ligt dichter bij de echte tijd dan de meeste losse stopwatches. Maar lopen alle vijf de stopwatches 2 seconden achter, dan helpt geen gemiddelde.
    """)
    return


@app.cell(hide_code=True)
def predict_ox():
    guess_ox = L.guess(
        "ox",
        question="In 1907 schreef Francis Galton over een wedstrijd op een veeshow in Plymouth, in Engeland. Voor zes pence kon een bezoeker op een kaart schrijven hoe zwaar een os zou zijn na het slachten en schoonmaken. Galton nam de 787 leesbare kaarten, en daarvan de middelste schatting: de helft van de schattingen lag eronder, de helft erboven. Hoe ver lag de middelste schatting van de echte uitkomst af? Antwoord voordat je verder leest.",
        options={
            "five": "Er ongeveer 5% naast",
            "fifteen": "Er ongeveer 15% naast",
            "right": "Er minder dan 1% naast",
            "far": "Er meer dan 25% naast, want de meeste bezoekers waren geen slagers, en de schattingen liepen van veel te licht tot veel te zwaar",
        },
        reveal="**Minder dan 1%.** Volgens Galton gaf de middelste schatting de stem van het volk, de vox populi, en Galton noemde 1207 pond, tegen een echte uitkomst van 1198 pond. In 2014 dook Kenneth Wallis in de eigen papieren van Galton en vond twee kleine vergissingen: de os woog 1197 pond, en de middelste schatting was 1208. Zo zat de middelste schatting er 11 pond naast: nog altijd minder dan 1%. Galton rekende in een latere brief het gemiddelde van alle schattingen uit: 1197 pond. Volgens Wallis had het gemiddelde zelfs helemaal geen fout.",
    )
    guess_ox
    return (guess_ox,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Fouten heffen elkaar op.** Elke schatting is de waarheid plus een fout. De een zit erboven, de ander eronder, en in het gemiddelde heffen de fouten elkaar op: hoe meer beoordelaars, hoe meer de fouten wegvallen. Dat heet de **wijsheid van de menigte**: het effect dat het gemiddelde van veel onafhankelijke schattingen vaak dichter bij de waarheid ligt dan de meeste losse schattingen, omdat de fouten elkaar opheffen. In 2004 schreef James Surowiecki er een boek over, met de Engelse term als titel, en noemde vier dingen voor een wijze menigte: verschillende meningen, beoordelaars met een eigen oordeel, los van elkaar, beoordelaars met eigen kennis, en een manier om de antwoorden samen te voegen, zoals het gemiddelde.

        **Alleen onafhankelijke fouten heffen elkaar op.** Een deel van een fout kan gedeeld zijn: alle beoordelaars kregen dezelfde verkeerde tip, of alle stopwatches lopen 2 seconden achter. Dat deel zit in elke schatting, en zo ook in het gemiddelde, hoeveel beoordelaars je ook toevoegt. Beoordelaars kunnen zonder het te merken een fout gaan delen, gewoon door naar elkaar te luisteren. In 2011 lieten Jan Lorenz en collega's 144 mensen vragen beantwoorden met een getal, en lieten sommigen zien wat de anderen hadden geantwoord. Volgens de onderzoekers kan zelfs een beetje sociale invloed de wijsheid van de menigte ondermijnen, bij eenvoudige schattingen. De antwoorden kwamen dichter bij elkaar te liggen, terwijl de menigte nauwelijks dichter bij de waarheid kwam. En toch groeide het zelfvertrouwen van de deelnemers, juist doordat de schattingen naar elkaar toe kwamen.

        **Veel modellen.** AI gebruikt hetzelfde idee: een ensemble neemt het gemiddelde van de uitkomsten van meerdere modellen. In 1995 lieten Anders Krogh en Jesper Vedelsby zien dat de fout van zo'n gemiddelde gelijk is aan de gemiddelde fout van de modellen min hoeveel de modellen het oneens zijn, en trokken de conclusie: de neural networks moeten het juist oneens zijn. Modellen op dezelfde data, of op dezelfde manier gebouwd, maken vaak dezelfde fouten. In 2025 vergeleken Elliot Kim en collega's meer dan 350 language models: op één leaderboard gaven twee modellen in 60% van de gevallen hetzelfde antwoord als allebei de modellen fout zaten. In 2024 namen Philipp Schoenegger en collega's het gemiddelde van de voorspellingen van 12 language models over 31 vragen: dat gemiddelde deed het ongeveer even goed als een menigte van 925 menselijke voorspellers.

        **Mensen en AI in één menigte.** Een menigte van mensen en AI-systemen wint het meest als de fouten van de twee verschillen. Mark Steyvers en collega's (2022) zagen dat mensen en classifiers verschillende soorten fouten maken, en schreven dat goed advies van een AI niet alleen juist moet zijn, maar ook zo onafhankelijk mogelijk van het oordeel van de mens. In het onderzoek van Schoenegger en collega's werden twee van de modellen beter na het zien van de mediaan van de menselijke voorspellingen, maar het gewone gemiddelde van de voorspellingen van mensen en machines deed het nog beter.

        **Samen slimmer.** Goed schatten als menigte is één vorm van **collectieve intelligentie**: wat een groep samen weet of kan, meer dan elk lid alleen, zoals de gemiddelde schatting van een menigte, een encyclopedie van duizenden schrijvers, of een team van mensen en AI-systemen. Thomas Malone van MIT omschrijft collectieve intelligentie als groepen van individuen, samen bezig op een manier met de schijn van intelligentie. In 2010 gaven Anita Williams Woolley en collega's 699 mensen opdrachten in groepen, en vonden een factor voor hoe goed een groep het deed, zonder sterk verband met de gemiddelde of de hoogste intelligentie van de leden. Niet iedereen gelooft in deze factor: Marcus Credé en Garett Howardson (2017) vonden er te weinig steun voor in hetzelfde soort data.

        De afbeelding toont de twee menigtes van deze les: 40 verzonnen beoordelaars schatten hoeveel knikkers er in een pot zitten waar er 800 in passen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Elk op zich heffen de fouten van de beoordelaars elkaar op, en ligt het gemiddelde 4 van de waarheid af. Schatten alle beoordelaars 90 te hoog, dan ligt het gemiddelde 86 van de waarheid af: de eigen fouten heffen elkaar nog steeds op, de gedeelde fout niet.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **collectieve intelligentie** | kol-lek-TIE-vuh in-tel-lie-GEN-sie | wat een groep samen weet of kan, meer dan elk lid alleen, zoals de gemiddelde schatting van een menigte, een encyclopedie van duizenden schrijvers, of een team van mensen en AI-systemen | — |
        | **wijsheid van de menigte** | WEIS-heit van de MEE-nig-tuh | het effect dat het gemiddelde van veel onafhankelijke schattingen vaak dichter bij de waarheid ligt dan de meeste losse schattingen, omdat de fouten elkaar opheffen | `crowd_error(guesses, truth)` |
        """),
        L.watch_out("De course verzon de knikkers, de pot en de beoordelaars in de afbeeldingen. Een menigte is niet altijd wijs: het gemiddelde helpt alleen als de beoordelaars iets van de vraag weten en de fouten onafhankelijk zijn."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te ontdekken wat een menigte weet:

    1. Laat elke beoordelaar schatten zonder de schattingen van de anderen te zien.
    2. Neem het gemiddelde van alle schattingen: dat is de schatting van de menigte.
    3. Vergelijk: hoe ver ligt de schatting van de menigte van de waarheid af, en hoeveel losse beoordelaars zitten verder weg?
    4. Vraag je af welk deel van de fouten de beoordelaars kunnen delen, zoals dezelfde bron, dezelfde training data of dezelfde tip: dat deel blijft in het gemiddelde, hoeveel beoordelaars je ook toevoegt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Elk van 1.000 verzonnen beoordelaars krijgt een eigen fout: een heel getal van −200 tot 200, getrokken door een random number generator, zoals in [Willekeurige getallen en seeds](/course/open/np-random?lang=nl). De cel neemt het gemiddelde van de fouten van de eerste 5 beoordelaars, van de eerste 50 en van alle 1.000, en als laatste van alle 1.000 met een gedeelde fout van 90 erbovenop. Voer de cel uit.
    """)
    return


@app.cell
def example_errors():
    import numpy as np

    rng = np.random.default_rng(787)
    own = rng.integers(-200, 201, size=1000)

    print(own[:5].mean())
    print(own[:50].mean())
    print(own.mean())
    print((90 + own).mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het gemiddelde van de eigen fouten krimpt naar 0: −62,8 bij 5 beoordelaars, −21,9 bij 50, en −0,016 bij 1.000. De gedeelde fout krimpt niet: daarmee is het gemiddelde 89,984, bijna precies 90. In Oefening 1 reken je uit hoe ver de schatting van een menigte van de waarheid af ligt. In Oefening 2 tel je hoeveel losse beoordelaars de menigte verslaat.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_crowd():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe ver zit de menigte ernaast?

        `crowd_error(guesses, truth)` geeft hoe ver de schatting van de menigte van de waarheid af ligt. `guesses` is een lijst met de schatting van elke beoordelaar, en `truth` is het goede antwoord. De regel `import numpy as np` geeft NumPy als `np`, en `np.array` maakt van `guesses` een array `x`, met `.mean()`, zoals in [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl). `abs` geeft de grootte van een getal zonder het teken: `abs(-12)` is `12`. Vervang de `...`.

        De check roept `crowd_error([900, 700, 860, 780], 800)` aan, wat `10.0` moet geven. Daarna `crowd_error([950, 820, 870, 890, 970], 800)`, wat `100.0` moet geven, en `crowd_error([12, 3, 7, 10], 6)`, wat `2.0` moet geven. Daarna menigtes met een gemiddelde onder de waarheid, en menigtes van één beoordelaar.
        """),
        L.task("Geef hoe ver het gemiddelde van de schattingen van de waarheid af ligt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_crowd():
    box_crowd = L.code_box("crowd", lines=7)
    box_crowd
    return (box_crowd,)


@app.cell(hide_code=True)
def check_crowd(box_crowd):
    result_crowd = L.check("crowd", box_crowd.value)
    result_crowd
    return (result_crowd,)


@app.cell(hide_code=True)
def hints_crowd():
    L.hints(
        "crowd",
        [
            "`x.mean()` is de schatting van de menigte. De afstand tot `truth` is het verschil van de twee, en `abs` laat het teken weg: 10 onder de waarheid is even ver als 10 erboven.",
            "Reken met de hand na met `crowd_error([5, 9, 13], 10)`: het gemiddelde van de drie schattingen is 9, en dat ligt 1 onder de waarheid. Zo verwacht de check `1.0`.",
            "`    return ___`",
        ],
        why="`abs(x.mean() - truth)` neemt eerst het gemiddelde van alle schattingen, en dan de afstand tot de waarheid. Andersom, `abs(x - truth).mean()`, geeft hoe ver één beoordelaar er gemiddeld naast zit: daar kunnen de fouten elkaar niet opheffen, want elke fout is het teken al kwijt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_beaten():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel beoordelaars verslaat de menigte?

        `beaten(guesses, truth)` geeft het deel van de beoordelaars dat verder van de waarheid af zit dan de menigte. Na `import numpy as np` is `x` de array van `guesses`, en `crowd` is de schatting van de menigte: het gemiddelde. `farther` moet een array zijn met `True` voor elke beoordelaar met een schatting verder van `truth` dan `crowd`, en `False` voor de rest. `abs` werkt op een hele array tegelijk: `abs(np.array([-3, 2]))` geeft `array([3, 2])`. En `farther.mean()` geeft het deel `True`, want `True` telt als 1 en `False` als 0. Vervang de `...`.

        De check roept `beaten([900, 700, 860, 780], 800)` aan, wat `1.0` moet geven. Daarna `beaten([950, 820, 870, 890, 970], 800)`, wat `0.4` moet geven, en `beaten([12, 3, 7, 10], 6)`, wat `0.75` moet geven. Daarna menigtes met een beoordelaar op precies dezelfde afstand tot de waarheid als de menigte.
        """),
        L.task("Markeer elke beoordelaar verder van de waarheid dan de menigte."),
    ])
    return


@app.cell(hide_code=True)
def exercise_beaten():
    box_beaten = L.code_box("beaten", lines=9)
    box_beaten
    return (box_beaten,)


@app.cell(hide_code=True)
def check_beaten(box_beaten):
    result_beaten = L.check("beaten", box_beaten.value)
    result_beaten
    return (result_beaten,)


@app.cell(hide_code=True)
def hints_beaten():
    L.hints(
        "beaten",
        [
            "De afstand van elke beoordelaar tot `truth` is `abs` van het verschil met `x`, voor de hele array tegelijk. De afstand van de menigte bouw je op dezelfde manier met `crowd`. `farther` moet `True` zijn waar de afstand van de beoordelaar de grootste van de twee is.",
            "Reken met de hand na met `beaten([5, 7, 9], 6)`: de menigte schat 7, en dat is 1 van de waarheid af. De beoordelaars zitten 1, 1 en 3 van de waarheid af, en alleen de laatste zit verder weg dan de menigte. Zo verwacht de check een derde: `0.3333333333333333`.",
            "`    farther = ___`",
        ],
        why="`abs(x - truth) > abs(crowd - truth)` is `True` voor elke beoordelaar met een grotere afstand tot de waarheid dan de menigte. Een beoordelaar op precies dezelfde afstand als de menigte is niet verslagen, dus is de vergelijking `>` en niet `>=`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Welke beoordelaar erbij?

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_judge():
    choice_which = L.choice(
        "which",
        question="Drie language models, getraind op dezelfde data, beoordelen opstellen, en je neemt het gemiddelde van de cijfers. De fouten van de drie modellen zijn grotendeels hetzelfde. Met welke vierde beoordelaar wordt het gemiddelde het best?",
        options={
            "model": "Een vierde model, getraind op dezelfde data",
            "twice": "Het beste van de drie modellen, dubbel geteld",
            "right": "Een docent met een eigen cijfer, zonder de cijfers van de modellen te zien",
            "after": "Een docent die eerst de cijfers van de modellen leest en daarna bijstelt, want met kennis van de modellen kan een docent precies de fouten van de modellen herstellen",
        },
        correct="right",
        why={
            "right": "Goed: de fouten van de docent komen ergens anders vandaan, dus heffen de fouten van docent en modellen elkaar in het gemiddelde deels op. Een vierde model op dezelfde data brengt vooral de gedeelde fout van de drie mee, net als de beoordelaars met dezelfde tip. Zou een tweede docent met een eigen cijfer ook helpen?",
            "model": "Een model op dezelfde data maakt vooral dezelfde fouten als de drie: in Oefening 1 bleef een gedeelde fout in het gemiddelde zitten, hoeveel beoordelaars er ook bij kwamen. Welke beoordelaar brengt een eigen fout mee?",
            "twice": "Eén model dubbel tellen voegt geen nieuwe beoordelaar toe: de fout van dat model telt alleen twee keer zo zwaar. Welke beoordelaar heeft een fout los van de anderen?",
            "after": "Een docent met eerst een blik op de cijfers van de modellen schuift ernaartoe op, en deelt dan de fout van de modellen, net als de mensen in het onderzoek van Lorenz en collega's, na het zien van de antwoorden van de anderen. Welke docent houdt een eigen fout?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl) nam een team het antwoord van de AI of van de mens; hier neemt een menigte het gemiddelde van veel schattingen, en heffen de fouten elkaar op voor zover de fouten onafhankelijk zijn. Het gemiddelde en de mediaan komen uit [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl), en de verzonnen fouten van het uitgewerkte voorbeeld uit [Willekeurige getallen en seeds](/course/open/np-random?lang=nl). In *Vertrouwen en reliance: wanneer je op een systeem kunt leunen* kijk je wanneer mensen een systeem moeten volgen, en wanneer niet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_beaten, result_crowd):
    L.wrap_up(result_crowd, result_beaten, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
