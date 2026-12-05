# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les prob-grid-posterior. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-grid-posterior", "nl")
    C = L.checks   # het rooster, de priors, de punaise van de course, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl) en [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_shrinks():
    quick_shrinks = L.choice(
        "quick-shrinks",
        question="Je hebt een punaise 20 keer gegooid. Welke onzekerheid wordt kleiner als je nog 200 keer gooit?",
        options={
            "right": "Hoe vaak de punt omhoog wijst",
            "next": "Hoe de volgende worp landt",
            "both": "Allebei",
            "neither": "Geen van beide, want een punaise blijft even onzeker, hoe vaak je ook gooit",
        },
        correct="right",
        why={
            "right": "Dat is epistemische onzekerheid: wat je niet weet over de punaise wordt kleiner met data, terwijl de volgende worp toeval blijft. Deze les tekent deze krimpende twijfel als een hele spreiding van mogelijke aandelen.",
            "next": "Kun je zeggen hoe de volgende worp landt, ook als je het aandeel precies kent? Zie [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl).",
            "both": "Eén van de twee blijft, hoeveel je ook weet. Welke? Zie [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl).",
            "neither": "Je schatting van het aandeel wordt met elke worp beter. Wat haalt data weg? Zie [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl).",
        },
    )
    quick_shrinks
    return (quick_shrinks,)


@app.cell(hide_code=True)
def quick_check_product():
    quick_product = L.choice(
        "quick-product",
        question="Een model geeft de drie volgende tekens van een tekst de kansen 0,5, 0,2 en 0,1. Wat is de likelihood van de tekst?",
        options={
            "right": "0,01",
            "sum": "0,8",
            "mean": "0,27",
            "best": "0,5, de kans van het waarschijnlijkste teken, want een tekst is zo goed als de beste gok",
        },
        correct="right",
        why={
            "right": "0,5 × 0,2 × 0,1 = 0,01: de kansen vermenigvuldigd. In deze les is de likelihood van de worpen van een punaise net zo'n product.",
            "sum": "0,8 is de som van de drie kansen. Wat doe je met de kansen van de tekens uit de echte tekst? Zie [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).",
            "mean": "0,27 is het gemiddelde. Hoe voeg je de drie kansen samen tot één kans voor de hele tekst? Zie [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).",
            "best": "De likelihood kijkt naar elk teken dat kwam, en niet alleen naar het beste. Hoe voeg je de drie samen? Zie [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).",
        },
    )
    quick_product
    return (quick_product,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een model getest op een handvol voorbeelden, een medicijn uitgeprobeerd bij twintig patiënten, een knop waarop 6 van de 10 bezoekers klikten: elk geeft één getal, en dat getal alleen verbergt hoe ver het ernaast kan zitten. De regel van Bayes kan zo'n getal uit data leren en de twijfel bewaren. Je krijgt een hele spreiding van mogelijke waarden, met bij elke waarde hoeveel geloof erbij hoort: wat je nu gelooft, en hoe zeker je kunt zijn.

    **Een voorbeeld uit het dagelijks leven.** Een nieuw restaurant heeft twee recensies, allebei vijf sterren; een ouder restaurant heeft 400 recensies met gemiddeld 4,7 sterren. Het nieuwe scoort hoger, toch vertrouwen de meeste mensen het oude meer: twee recensies laten veel ruimte open, 400 recensies bijna geen.
    """)
    return


@app.cell(hide_code=True)
def predict_three():
    guess_three = L.guess(
        "three",
        question="Een nieuwe punaise landt bij elk van de eerste 3 worpen met de punt omhoog. Welke aandelen worpen met de punt omhoog zijn nog geloofwaardig?",
        options={
            "right": "Alles van ongeveer 0,5 tot 1",
            "one": "Alleen 1: de punt wijst altijd omhoog",
            "middle": "Alleen aandelen rond 0,75",
            "none": "Helemaal geen: drie worpen zijn veel te weinig om iets over een punaise te zeggen",
        },
        reveal="**Alles van ongeveer 0,5 tot 1.** 3 van 3 als aandeel in de data zegt 1: de punaise zou nooit op de zijkant landen. Begin je met een vlakke prior, dan geeft de posterior na drie worpen met de punt omhoog de aandelen van 0,48 tot 0,99 samen een kans van 0,9, en de aandelen boven 0,5 een kans van 0,94. In deze les reken je zo'n spreiding zelf uit.",
    )
    guess_three
    return (guess_three,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een getal dat je niet kent.** In *Twee soorten niet weten: toeval en onwetendheid* had de punaise een aandeel van 0,6, gekozen door de course. Het aandeel van een echte punaise ken je niet: elke waarde van 0 tot 1 kan. De regel van Bayes kan zo'n getal leren, en niet alleen een ja of een nee.

        **Een rooster van aandelen.** Zet de mogelijke aandelen op een rooster: 0, 0,01, 0,02 enzovoort tot 1, 101 waarden in totaal. Rekenen met zo'n rooster heet **grid approximation**: 101 waarden staan voor alle waarden ertussen, en elke som erover is een som van 101 getallen.

        **De prior.** Geef elk aandeel op het rooster een geloof voordat je gooit: de prior, 101 getallen samen goed voor 1. Een vlakke prior geeft elk aandeel 1/101. Een prior kan ook ergens naartoe hellen, zoals naar 0,5 als punaises uit je ervaring ongeveer de helft van de tijd met de punt omhoog landden.

        **De likelihood.** Hoe waarschijnlijk zijn jouw worpen, voor elk aandeel p? Net als in *Hoe goed is een language model?* vermenigvuldig je de kansen: p voor elke worp met de punt omhoog, en 1 − p voor elke worp op de zijkant. Bij 6 van 10 met de punt omhoog is dat p⁶(1 − p)⁴: ongeveer 0,0012 voor p = 0,6, en ongeveer 0,0000007 voor p = 0,1.

        **De posterior.** De regel van Bayes werkt op alle aandelen tegelijk: vermenigvuldig prior en likelihood, en deel door de som, zodat de posterior optelt tot 1. Deze som is P(B) uit de regel van Bayes: de kans op de worpen, opgeteld over alle aandelen. Na 6 van 10 worpen met de punt omhoog is de posterior het hoogst bij 0,6, en toch zijn 0,4 en 0,8 nog best geloofwaardig.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Het credible interval.** Tel de posterior op van links af. De twee uiteinden van het **credible interval** van 90 % liggen waar het totaal 0,05 haalt en waar het 0,95 haalt: gegeven de prior en de worpen ligt het aandeel met kans 0,9 ertussen. Na 6 van 10 worpen met de punt omhoog loopt het van 0,35 tot 0,80, na 60 van 100 van 0,52 tot 0,68. Meer worpen geven een smallere spreiding.

        **Eén getal of een hele spreiding.** De schatting van de klassieke, frequentistische statistiek is het aandeel in de data, 6 van 10 = 0,6: één getal, zonder iets over hoe zeker het is. De posterior is een hele spreiding. Met veel worpen zijn de twee het eens; met weinig worpen laat de spreiding zien wat het ene getal verbergt.
        """),
        L.watch_out("De likelihood p⁹⁰⁰(1 − p)⁶⁰⁰ van 1.500 worpen met 900 keer de punt omhoog is voor elk aandeel kleiner dan het kleinste getal dat een `float` kan bewaren. Python bewaart overal 0, en 0 gedeeld door 0 geeft `nan`. Doe dan zoals in *Hoe goed is een language model?*: tel logs op in plaats van te vermenigvuldigen, trek de grootste log van elke log af, en neem pas daarna `np.exp`."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **grid approximation** | alle waarden tussen 0 en 1 vervangen door een rooster van waarden, en daarmee rekenen | 101 aandelen: 0, 0,01, …, 1 |
    | **credible interval** | een stuk van de waarden met het onbekende getal erin, met een gegeven kans volgens de posterior | van 0,35 tot 0,80 met kans 0,9, na 6 van 10 |
    | `np.linspace(0, 1, 101)` | 101 getallen op gelijke afstand van 0 tot 1, met beide uiteinden erbij | het rooster `GRID` |
    | `GRID ** ups` | elke waarde van de array tot de macht `ups`, allemaal tegelijk | `np.array([0.5, 0.6]) ** 2` geeft `[0.25, 0.36]` |
    | `np.cumsum(a)` | de lopende sommen van een array: elke waarde plus alle eerdere waarden | `np.cumsum([0.2, 0.3, 0.5])` geeft `[0.2, 0.5, 1.0]` |
    | `np.argmax(mask)` | bij een boolean mask: de plaats van de eerste `True` | `np.argmax(np.array([False, True, True]))` geeft `1` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo leert de regel van Bayes een aandeel uit worpen:

    1. Zet elk mogelijk aandeel op een rooster: van 0 tot 1 in stappen van 0,01.
    2. Kies een prior: een geloof voor elk aandeel, samen goed voor 1.
    3. Bereken voor elk aandeel p de likelihood van de worpen: p tot de macht van het aantal worpen met de punt omhoog, keer 1 − p tot de macht van het aantal worpen op de zijkant.
    4. Vermenigvuldig prior en likelihood, en deel door de som: de posterior.
    5. Tel de posterior op van links af. Het credible interval van 90 % loopt van het aandeel waar het totaal 0,05 haalt tot het aandeel waar het totaal 0,95 haalt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 tot en met 4 met de hand, op een rooster van slechts vijf aandelen: 0, 0,25, 0,5, 0,75 en 1. De prior is vlak, 0,2 voor elk aandeel, en de punaise landt met de punt omhoog, met de punt omhoog, en dan op de zijkant. Voer de cel uit.
    """)
    return


@app.cell
def example_five():
    shares = [0, 0.25, 0.5, 0.75, 1]
    prior = [0.2, 0.2, 0.2, 0.2, 0.2]   # elk aandeel even geloofwaardig
    unscaled = []
    for i in range(len(shares)):
        p = shares[i]
        likelihood = p * p * (1 - p)    # punt omhoog, punt omhoog, op de zijkant
        unscaled.append(prior[i] * likelihood)
    total = sum(unscaled)
    for i in range(len(shares)):
        print(shares[i], round(unscaled[i], 6), round(unscaled[i] / total, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke regel toont een aandeel, de prior keer de likelihood van dat aandeel, en de posterior. De middelste kolom telt op tot 0,0625, en delen door deze som maakt dat de posterior optelt tot 1. Eén worp op de zijkant sluit het aandeel 1 uit, en één worp met de punt omhoog sluit 0 uit. Het aandeel 0,75 krijgt het meeste geloof, 0,45, net boven 0,5 met 0,4: twee van de drie worpen met de punt omhoog hellen een beetje naar de hoge aandelen, en niet veel.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_posterior():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De posterior

        `posterior(prior, ups, drops)` krijgt een prior, een array met 101 keer een geloof, één voor elk aandeel in `GRID`, en je worpen: `ups` met de punt omhoog van in totaal `drops`. De functie geeft de posterior. Vervang de drie keer `...`, stap 3 en 4 van het recept: `likelihood`, voor alle aandelen in `GRID` tegelijk, `GRID ** ups` keer `(1 - GRID) ** (drops - ups)`; `unscaled`, de prior keer de likelihood; en `unscaled` gedeeld door de som.

        De check roept `posterior(FLAT, 6, 10)` aan, met de vlakke prior `FLAT`: er moet een array van 101 getallen terugkomen met som 1 en de hoogste waarde bij 0,6. Daarna nog vijf: 3 van 3, helemaal geen worpen, 6 van 10 met de prior `HUNCH`, met een helling naar het midden, 60 van 100, en 0 van 5.
        """),
        L.task("Vermenigvuldig de prior met de likelihood van de worpen voor elk aandeel, en deel door de som."),
    ])
    return


@app.cell(hide_code=True)
def exercise_posterior():
    box_posterior = L.code_box("posterior", lines=4)
    box_posterior
    return (box_posterior,)


@app.cell(hide_code=True)
def check_posterior(box_posterior):
    result_posterior = L.check("posterior", box_posterior.value)
    result_posterior
    return (result_posterior,)


@app.cell(hide_code=True)
def hints_posterior():
    L.hints(
        "posterior",
        [
            "In het uitgewerkte voorbeeld was `likelihood` gelijk aan `p * p * (1 - p)`, voor één aandeel tegelijk. Met de array `GRID` doet één regel het voor alle 101 aandelen.",
            "`GRID ** ups` verheft elk aandeel tot de macht `ups`, en `unscaled.sum()` telt alle waarden van een array op.",
            "`    likelihood = GRID ** ups * (1 - GRID) ** (___ - ups)` en `    return unscaled / ___.sum()`",
        ],
        why="`likelihood = GRID ** ups * (1 - GRID) ** (drops - ups)` geeft voor elk aandeel de kans op de worpen, `unscaled = prior * likelihood` weegt deze kans met de prior, en `unscaled / unscaled.sum()` laat het geheel optellen tot 1: de regel van Bayes op alle 101 aandelen tegelijk.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_interval():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het credible interval

        `interval(post, mass)` krijgt een posterior `post` en een kans `mass`, zoals 0,9, en geeft de twee uiteinden van het credible interval met deze kans, als aandelen: stap 5 van het recept. `total = np.cumsum(post)` is de posterior opgeteld van links af, en `tail` wat aan elke kant buiten blijft, 0,05 bij 0,9. Vervang de twee keer `...`: `low`, het aandeel in `GRID` op de plaats waar `total` voor het eerst `tail` haalt, en `high`, het aandeel waar `total` voor het eerst `1 - tail` haalt.

        De check roept `interval(posterior(FLAT, 6, 10), 0.9)` aan: `(0.35, 0.8)` moet terugkomen. Daarna nog vijf: 60 van 100, `FLAT` zelf, de kansen 0,5 en 0,99, en 3 van 3.
        """),
        L.task("Zoek waar het lopende totaal voor het eerst elke staart haalt, en zoek het aandeel op deze plaats op."),
    ])
    return


@app.cell(hide_code=True)
def exercise_interval():
    box_interval = L.code_box("interval", lines=6)
    box_interval
    return (box_interval,)


@app.cell(hide_code=True)
def check_interval(box_interval):
    result_interval = L.check("interval", box_interval.value)
    result_interval
    return (result_interval,)


@app.cell(hide_code=True)
def hints_interval():
    L.hints(
        "interval",
        [
            "`total >= tail` is een boolean mask: `False` zolang het lopende totaal onder `tail` ligt, en `True` vanaf de plaats waar het totaal `tail` haalt.",
            "`np.argmax(total >= tail)` geeft de plaats van de eerste `True`, en `GRID[...]` maakt van een plaats het aandeel.",
            "`    low = GRID[np.argmax(total >= ___)]` en `    high = GRID[np.argmax(total >= 1 - ___)]`",
        ],
        why="`low = GRID[np.argmax(total >= tail)]` is het eerste aandeel waar het lopende totaal 0,05 haalt, en `high = GRID[np.argmax(total >= 1 - tail)]` het eerste waar het totaal 0,95 haalt. Daartussen ligt 90 % van de posterior: van 0,35 tot 0,80 na 6 van 10.",
    )
    return


@app.cell(hide_code=True)
def text_narrow():
    mo.md(r"""
    Je twee functies zeggen hoe zeker je kunt zijn. Na 6 van 10 worpen met de punt omhoog loopt het interval van 90 % van 0,35 tot 0,80, 0,45 breed; na 60 van 100 van 0,52 tot 0,68, 0,16 breed. Tien keer zoveel worpen maken het ongeveer drie keer zo smal: ongeveer de wortel uit 10, net zoals de spreiding van een schatting in *Twee soorten niet weten: toeval en onwetendheid* kromp met de wortel uit het aantal worpen.

    ### Oefening 3. Half zo breed
    """)
    return


@app.cell(hide_code=True)
def choice_narrow_cell():
    choice_narrow = L.choice(
        "narrow",
        question="Na 60 van 100 worpen met de punt omhoog is het interval van 90 % 0,16 breed. Hoeveel worpen maken het ongeveer half zo breed, met hetzelfde aandeel met de punt omhoog?",
        options={
            "right": "Ongeveer 400",
            "double": "Ongeveer 200",
            "thousand": "Ongeveer 1.000",
            "hundredfold": "Ongeveer 10.000, want elke halvering van de breedte kost honderd keer zoveel worpen",
        },
        correct="right",
        why={
            "right": "De breedte krimpt met de wortel uit het aantal worpen: vier keer zoveel worpen, de helft van de breedte. Na 240 van 400 loopt het interval van 0,56 tot 0,64, 0,08 breed.",
            "double": "Twee keer zoveel worpen maken het interval smaller met de wortel uit 2, ongeveer 1,4. Hoeveel keer zoveel worpen halveren het?",
            "thousand": "Tien keer zoveel worpen maken het ongeveer drie keer zo smal, meer dan de helft. Welke factor geeft met een wortel precies de helft?",
            "hundredfold": "Honderd keer zoveel worpen maken het tien keer zo smal, de wortel uit 100. Bij hoeveel keer zoveel worpen is de wortel 2?",
        },
    )
    choice_narrow
    return (choice_narrow,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Steeds meer worpen

    De punaise van de course landt met een aandeel van 0,6 met de punt omhoog, en alleen de course kent dat aandeel. Kies hoeveel worpen je ziet en met welke prior je begint, en kijk naar de posterior. Komen je eigen `posterior` en `interval` door de check, dan gebruikt de afbeelding je eigen functies.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_drops = mo.ui.slider(steps=list(C.DROP_STEPS), value=10, show_value=True, label="Worpen")
    explore_prior = mo.ui.dropdown(options=C.PRIOR_NAMES["nl"], value="vlak", label="Prior")
    mo.hstack([explore_drops, explore_prior], justify="start")
    return explore_drops, explore_prior


@app.cell(hide_code=True)
def explore_picture(box_interval, box_posterior, explore_drops, explore_prior):
    mo.Html(C.explore_html(explore_drops.value, explore_prior.value, L.lang,
                           C.learner_fn("posterior", box_posterior.value), C.learner_fn("interval", box_interval.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Zonder worpen is de posterior gelijk aan de prior. De eerste drie worpen landen allemaal met de punt omhoog, en de posterior helt naar 1; na 10 worpen, 6 ervan met de punt omhoog, is de posterior het hoogst bij 0,6 en nog breed. Vanaf 100 worpen sluit het interval zich rond 0,6, en na 1.000 worpen loopt het van 0,58 tot 0,63. Met weinig worpen trekt de prior met een helling naar het midden de posterior naar 0,5; met veel worpen geven beide priors bijna dezelfde posterior, want de data weegt zwaarder dan de prior.

    ### Waar deze vraag vandaan komt

    Dit is de vraag waar Thomas Bayes aan werkte. Richard Price, een vriend van Bayes, gaf het essay van Bayes in 1763 uit, twee jaar na de dood van Bayes. Het essay vraagt: als je weet hoe vaak iets gebeurde in een aantal pogingen, hoe waarschijnlijk is het dan dat de kans erop tussen twee gegeven waarden ligt? In 1774 werkte Pierre-Simon Laplace dezelfde vraag los daarvan uit, en een paar jaar later gebruikte Laplace het antwoord op de geboorteregisters van Parijs, om te laten zien dat er iets meer jongens dan meisjes geboren worden.

    ### Oefening 4. Welke classifier is beter?

    Hoe vaak een classifier goed zit op testvoorbeelden is ook een aandeel, en je leert het op dezelfde manier: elk goed antwoord is een worp met de punt omhoog, en elk fout antwoord een worp op de zijkant.
    """)
    return


@app.cell(hide_code=True)
def choice_classifier_cell():
    choice_classifier = L.choice(
        "classifier",
        question="Classifier A heeft 9 van 10 testvoorbeelden goed, en classifier B 85 van 100. Welke is beter?",
        options={
            "right": "Dat kun je nog niet zeggen",
            "a": "A, want 90 % is meer dan 85 %",
            "b": "B, want B heeft vaker gelijk",
            "same": "Allebei even goed, want 9 van 10 en 85 van 100 zijn bijna hetzelfde aandeel goede antwoorden",
        },
        correct="right",
        why={
            "right": "Met een vlakke prior loopt het interval van 90 % van A van 0,64 tot 0,97, met het hele interval van B erin, van 0,78 tot 0,90. A is met een kans van ongeveer 0,51 echt beter: kop of munt. Tien testvoorbeelden zijn te weinig om twee classifiers te vergelijken.",
            "a": "90 % is het aandeel in de tien voorbeelden van A. Hoe breed is het credible interval van A na slechts 10 testvoorbeelden?",
            "b": "B heeft er 85 goed en A er 9, alleen van een ander aantal voorbeelden. Wat zeggen de twee credible intervals?",
            "same": "De aandelen verschillen 5 procentpunt, en de breedte van de twee posteriors verschilt veel. Wat zegt elke posterior over hoe zeker je kunt zijn?",
        },
    )
    choice_classifier
    return (choice_classifier,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Twee soorten niet weten: toeval en onwetendheid](/course/open/prob-kinds-of-uncertainty?lang=nl) liet zien dat wat je niet weet over een punaise kleiner wordt met data; hier werd deze twijfel een hele posterior over het aandeel, met een credible interval dat smaller wordt naarmate de worpen binnenkomen. [Hoe goed is een language model?](/course/open/lm-nll?lang=nl) vermenigvuldigde de kansen van een tekst tot de likelihood; hier gaf hetzelfde product, keer een prior, de regel van Bayes op een rooster van 101 aandelen. De volgende les zet geloof aan het werk: in *Paraplu mee? Verwachte utiliteit* bepalen wat je gelooft en wat je wilt samen wat je doet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_classifier, choice_narrow, result_interval, result_posterior):
    L.wrap_up(result_posterior, result_interval, choice_narrow, choice_classifier)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
