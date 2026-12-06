# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les causal-ladder. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("causal-ladder", "nl")
    C = L.checks   # het dorp, de regel ervan, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Twee kolommen samen: een verband is geen oorzaak](/course/open/data-two-columns?lang=nl) en [Een getal leren met Bayes: prior, likelihood en posterior](/course/open/prob-grid-posterior?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fires():
    quick_fires = L.choice(
        "quick-fires",
        question="In een stad doen de branden met meer brandweerwagens meer schade. Wat is de waarschijnlijkste reden?",
        options={
            "right": "Grotere branden brengen meer wagens en doen meer schade",
            "trucks": "De wagens veroorzaken de schade",
            "after": "De schade roept achteraf meer wagens op",
            "water": "De wagens, omdat brandweerlieden deuren openbreken en water spuiten, en meer brandweerlieden doen daar meer van",
        },
        correct="right",
        why={
            "right": "De grootte van de brand is een confounder: de grootte stuurt allebei de kolommen. Minder wagens sturen maakt een brand niet kleiner. Deze les meet hoeveel van zo'n verband een oorzaak is.",
            "trucks": "Zou een grote brand met minder wagens minder schade doen? Wat stuurt zowel het aantal wagens als de schade? Zie [Twee kolommen samen: een verband is geen oorzaak](/course/open/data-two-columns?lang=nl).",
            "after": "De wagens rijden uit als de brand begint, voordat iemand de schade kent. Wat bepaalt hoeveel wagens er gaan? Zie [Twee kolommen samen: een verband is geen oorzaak](/course/open/data-two-columns?lang=nl).",
            "water": "Een deel van de schade kan van het werk zelf komen, maar wat maakt allebei de kolommen tegelijk groot? Zie [Twee kolommen samen: een verband is geen oorzaak](/course/open/data-two-columns?lang=nl).",
        },
    )
    quick_fires
    return (quick_fires,)


@app.cell(hide_code=True)
def quick_check_pills():
    quick_pills = L.choice(
        "quick-pills",
        question="Een nieuwe pil hielp 9 van 10 patiënten, een oude 85 van 100. Welke is met een vlakke prior op een rooster duidelijk beter?",
        options={
            "right": "Geen van beide: het interval van 9 van 10 is breed en bevat dat van de andere",
            "new": "De nieuwe: 90 % is meer dan 85 %",
            "old": "De oude, met meer geholpen patiënten",
            "peak": "De nieuwe, omdat de posterior van de nieuwe het hoogst is bij 0,9 en de posterior van de oude bij 0,85, en de nieuwe wint dan",
        },
        correct="right",
        why={
            "right": "Na 9 van 10 loopt het credible interval van 90 % van ongeveer 0,64 tot 0,97: breed genoeg om het hele interval van 85 van 100 te bevatten. Deze les stelt een andere vraag: laat een vergelijking met veel patiënten zien wat de pil zelf doet?",
            "new": "Hoe zeker is 90 % met 10 patiënten? Wat zegt het credible interval? Zie [Een getal leren met Bayes: prior, likelihood en posterior](/course/open/prob-grid-posterior?lang=nl).",
            "old": "Meer patiënten maken het interval van de oude pil smal, maar maakt dat de oude pil beter? Zie [Een getal leren met Bayes: prior, likelihood en posterior](/course/open/prob-grid-posterior?lang=nl).",
            "peak": "De top is alleen het geloofwaardigste aandeel. Hoe breed is het interval eromheen na 10 patiënten? Zie [Een getal leren met Bayes: prior, likelihood en posterior](/course/open/prob-grid-posterior?lang=nl).",
        },
    )
    quick_pills
    return (quick_pills,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een model leert uit data wat samengaat: klanten met dit product in het mandje kopen vaak ook dat, scans met deze vlek horen vaak bij een bepaalde ziekte. Een beslissing vraagt iets anders: wat gebeurt er als we iets veranderen? Geef iedereen een pil, sluit een weg af, verhoog een prijs. Data kan een sterk verband laten zien terwijl de verandering weinig doet, of andersom. Deze les beklimt een ladder van drie soorten vragen, en laat zien welke vragen je met alleen kijken naar data kunt beantwoorden.

    **Een voorbeeld uit het dagelijks leven.** De haan kraait elke ochtend vlak voordat de zon opkomt. Zien zegt dat de twee samengaan. Sluit de haan een ochtend op, en de zon komt toch op: iets veranderen laat zien dat het kraaien de zonsopkomst niet veroorzaakt.
    """)
    return


@app.cell(hide_code=True)
def predict_everyone():
    guess_everyone = L.guess(
        "everyone",
        question="In het dorp van deze les scoren de mensen met een vitaminepil 7,6 punten hoger op een fitheidstest dan de mensen zonder. Als iedereen in het dorp de pil nam, hoeveel zou de gemiddelde score dan stijgen?",
        options={
            "right": "Met minder dan 7,6",
            "same": "Met 7,6",
            "double": "Met ongeveer 15",
            "more": "Met meer dan 7,6, omdat de mensen zonder de pil het meest te winnen hebben",
        },
        reveal="**Met 3,2.** In dit dorp nemen sporters de pil vaker, en sporters scoren toch al hoger. Een deel van de 7,6 komt van sport, niet van de pil. Deze les haalt de twee uit elkaar.",
    )
    guess_everyone
    return (guess_everyone,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie treden.** De informaticus Judea Pearl deelt vragen over oorzaken in op de drie treden van een ladder, de **ladder van causaliteit**. De eerste trede is zien: wat hoort bij wat? De tweede is doen: wat gebeurt er als ik iets verander? De derde is verbeelden: wat was er gebeurd als het anders was gelopen? Elke trede vraagt meer dan de trede eronder, en met alleen kijken naar data kom je tot de eerste.

        **Het dorp.** Deze les gebruikt een dorp van 2.000 verzonnen mensen, en je kent de regel van het dorp, want de course heeft het dorp gemaakt. 40 % van de mensen sport, en sporters scoren hoe dan ook 10 punten hoger op een fitheidstest. Een vitaminepil voegt 4 punten toe voor iemand zonder sport en 2 voor iemand met sport, want sporters zijn al fit. Sporters nemen de pil vaker: 70 % van de sporters, tegen 20 % van de rest. Iedereen krijgt ook wat geluk, de `noise`. In code is de fitheid van een persoon `world(pill, sporty, noise)`: `60 + (4 - 2 * sporty) * pill + 10 * sporty + noise`.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Zien.** Vergelijk de mensen met de pil met de rest: 69,8 tegen 62,2, een verschil van 7,6. De meeste mensen met de pil sporten echter, en sporters scoren toch al hoger. De vergelijking mengt de pil met sport: sport is een confounder.

        **Doen.** Een **interventie** zet de pil van buitenaf vast, voor iedereen, los van wat ieder gekozen zou hebben. Pearl schrijft dat als do(pil = 1). In het dorp kan het twee keer: geef iedereen de pil, daarna niemand, en vergelijk de gemiddelden: 3,20. Dat is het effect van de pil zelf, gemiddeld over dit dorp.

        **Een munt.** In de echte wereld kan niemand hetzelfde dorp twee keer laten lopen. Een **randomized controlled trial** laat het toeval beslissen wie de pil krijgt: een munt voor elke persoon. Sport heeft dan geen invloed op wie de pil neemt, en de twee groepen verschillen alleen in de pil, op toeval na. Zien in het dorp van de munt geeft ook 3,20.

        **Verbeelden.** Sam nam de pil, sport niet en scoort 71,6. Wat had Sam gescoord zonder de pil? Een **counterfactual** is een vraag over één persoon en een niet gemaakte keuze. Geen experiment geeft het antwoord, want Sam leefde maar op één manier. De regel van het dorp kan het wel: zonder de pil had Sam 4 punten minder gehad, 67,6.
        """),
        L.watch_out("Een muntexperiment geeft het gemiddelde effect over een groep: hier 3,20. Voor één persoon kan het effect anders zijn: 4 punten zonder sport, 2 met sport. De derde trede vraagt een model van hoe de uitkomst ontstaat, niet alleen meer data."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **ladder van causaliteit** | de drie treden van vragen over oorzaken volgens Pearl: zien, doen en verbeelden | de meeste machine learning blijft op de eerste trede |
    | **interventie** | een oorzaak van buitenaf vastzetten, los van wat ieder gekozen zou hebben; geschreven als do(pil = 1) | iedereen de pil geven |
    | **counterfactual** | een vraag over wat er was gebeurd met een andere keuze dan de echte | Sam zonder de pil |
    | `fitness[took == 1]` | de waarden van `fitness` waar `took == 1` `True` is: één `True` of `False` per persoon kiest | de fitheid van iedereen met de pil |
    | `world(1, sporty, noise)` | de 1 geldt voor elke persoon in de arrays `sporty` en `noise` | de fitheid van iedereen met de pil |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo beklim je de ladder als je de wereld kunt simuleren:

    1. Zien: vergelijk de gemiddelde uitkomst van de mensen met en zonder de oorzaak.
    2. Doen: geef iedereen de oorzaak, daarna niemand, en vergelijk de gemiddelden. Zonder simulatie laat je een munt beslissen wie de oorzaak krijgt.
    3. Verbeelden: neem één persoon, verander de oorzaak in de regel van de wereld, en houd de rest van de persoon gelijk.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 voor zes mensen uit een kleiner dorp, en dezelfde vergelijking voor sport. Voer de cel uit.
    """)
    return


@app.cell
def example_six():
    import numpy as np

    took = np.array([1, 1, 1, 0, 0, 0])
    sporty = np.array([1, 1, 0, 1, 0, 0])
    fitness = np.array([72.0, 70.0, 62.0, 71.0, 60.0, 58.0])
    print(fitness[took == 1].mean(), fitness[took == 0].mean())
    print(fitness[sporty == 1].mean(), fitness[sporty == 0].mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De drie mensen met de pil scoren gemiddeld 68,0, de drie zonder 63,0: 5 punten verschil. Twee van de drie met de pil sporten echter, tegen één van de drie zonder, en de sporters scoren 71,0 tegen 60,0. Een deel van de 5 punten is sport, en uit deze zes getallen alleen kan niemand zeggen hoeveel.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_seeing():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Zien

        `seeing(took, fitness)` krijgt twee arrays van dezelfde lengte: `took`, 1 voor iedereen met de pil en 0 voor de rest, en `fitness`, de score van elke persoon. Vervang de twee keer `...`: `with_pill`, de fitheid van iedereen met de pil, en `without`, de fitheid van iedereen zonder de pil. De laatste regel vergelijkt de gemiddelden: `return with_pill.mean() - without.mean()`.

        `TOOK` en `FITNESS` bevatten de 2.000 mensen van het dorp. De check roept `seeing(TOOK, FITNESS)` aan, en er moet ongeveer 7,63 uit komen. Daarna nog vijf, waaronder het dorp van de munt en de zes mensen uit het uitgewerkte voorbeeld.
        """),
        L.task("Vergelijk de gemiddelde fitheid van de mensen met en zonder de pil."),
    ])
    return


@app.cell(hide_code=True)
def exercise_seeing():
    box_seeing = L.code_box("seeing", lines=4)
    box_seeing
    return (box_seeing,)


@app.cell(hide_code=True)
def check_seeing(box_seeing):
    result_seeing = L.check("seeing", box_seeing.value)
    result_seeing
    return (result_seeing,)


@app.cell(hide_code=True)
def hints_seeing():
    L.hints(
        "seeing",
        [
            "In het uitgewerkte voorbeeld koos `fitness[took == 1]` de fitheid van de drie mensen met de pil.",
            "`took == 0` is `True` voor iedereen zonder de pil. Ook deze vergelijking past tussen de vierkante haken van `fitness`.",
            "`    with_pill = fitness[took == 1]` en `    without = fitness[___]`",
        ],
        why="`fitness[took == 1]` houdt de fitheid van iedereen met de pil over, en `fitness[took == 0]` de fitheid van iedereen zonder: in het dorp liggen de gemiddelden 7,63 uit elkaar.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_doing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Doen

        `doing(sporty, noise)` krijgt de sport en het geluk van elke persoon, en speelt het dorp twee keer met de regel `world`: één keer met de pil voor iedereen, één keer voor niemand. `world(1, sporty, noise)` geeft de fitheid van elke persoon met de pil, in één array. Vervang de twee keer `...`: `everyone`, de gemiddelde fitheid als iedereen de pil neemt, en `no_one`, de gemiddelde fitheid als niemand de pil neemt. De laatste regel geeft het effect van de pil: `return everyone - no_one`.

        `SPORTY` en `NOISE` bevatten de sport en het geluk van de 2.000 mensen van het dorp. De check roept `doing(SPORTY, NOISE)` aan, en `3.203` moet eruit komen. Daarna nog vier, waaronder een dorp zonder sporters.
        """),
        L.task("Speel het dorp met de pil voor iedereen en voor niemand, en vergelijk de gemiddelden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_doing():
    box_doing = L.code_box("doing", lines=4)
    box_doing
    return (box_doing,)


@app.cell(hide_code=True)
def check_doing(box_doing):
    result_doing = L.check("doing", box_doing.value)
    result_doing
    return (result_doing,)


@app.cell(hide_code=True)
def hints_doing():
    L.hints(
        "doing",
        [
            "In de nieuwe woorden gaf `world(1, sporty, noise)` de fitheid van iedereen met de pil: één getal per persoon.",
            "Een array heeft een methode voor het gemiddelde: `.mean()`. Voor niemand is de eerste waarde van `world` 0.",
            "`    everyone = world(1, sporty, noise).mean()` en `    no_one = world(___, sporty, noise).mean()`",
        ],
        why="`world(1, sporty, noise).mean()` is de gemiddelde fitheid van het dorp als iedereen de pil neemt, en `world(0, sporty, noise).mean()` als niemand de pil neemt: 3,20 verschil, minder dan de helft van de 7,63 van zien.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Als sport beslist wie de pil neemt

    Schuif aan de slider: de kans dat een sporter de pil neemt. De rest houdt een kans van 0,2. Bekijk wat zien geeft, en wat de munt en doen geven. Komen je `seeing` en `doing` door de check, dan gebruikt de afbeelding je eigen functies.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_p = mo.ui.slider(steps=C.P_STEPS, value=0.7, show_value=True, label="Kans dat een sporter de pil neemt")
    explore_p
    return (explore_p,)


@app.cell(hide_code=True)
def explore_picture(box_doing, box_seeing, explore_p):
    mo.Html(C.explore_html(explore_p.value, L.lang, C.learner_fn("seeing", box_seeing.value),
                           C.learner_fn("doing", box_doing.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Bij 0,2 nemen sporters de pil even vaak als de rest, en zien komt dicht bij doen: 3,48 tegen 3,20, de rest is toeval. Hoe meer sport beslist wie de pil neemt, hoe verder zien afdrijft: 9,21 bij 0,9. De munt en doen blijven op 3,20, want bij allebei heeft sport geen invloed op wie de pil neemt.

    ### Oefening 3. Waarom de munt werkt
    """)
    return


@app.cell(hide_code=True)
def choice_coin_cell():
    choice_coin = L.choice(
        "coin",
        question="In het dorp van de munt beslist een munt voor elke persoon of de persoon de pil neemt. Waarom geeft zien daar het effect van de pil zelf, 3,20?",
        options={
            "right": "De munt beslist wie de pil neemt, niet sport",
            "fewer": "Er doen minder sporters mee",
            "better": "De munt laat de pil beter werken",
            "luck": "Het werkt alleen door geluk: met een andere munt verschillen de twee groepen weer ongeveer 7,6",
        },
        correct="right",
        why={
            "right": "De munt let niet op sport, en ongeveer 40 % van allebei de groepen sport: de groepen verschillen alleen in de pil, op toeval na. Daardoor werkt een randomized controlled trial.",
            "fewer": "Het dorp van de munt heeft dezelfde 2.000 mensen, met dezelfde sport. Alleen wie de pil neemt verandert: wat beslist dat nu?",
            "better": "De regel van het dorp blijft hetzelfde: 4 punten zonder sport, 2 met sport. Alleen wie de pil neemt veranderde: wat beslist dat?",
            "luck": "Een andere munt geeft een iets ander getal, maar dicht bij 3,20, niet bij 7,6. Kijkt een munt naar sport?",
        },
    )
    choice_coin
    return (choice_coin,)


@app.cell(hide_code=True)
def text_exercise_instead():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. Verbeelden

        `instead(fitness, took, sporty)` krijgt één persoon: de fitheid van de persoon, 1 of 0 voor de pil, en 1 of 0 voor sport. De functie geeft de fitheid met de andere keuze. Wat de pil toevoegt voor deze persoon staat in de eerste regel, `effect = 4 - 2 * sporty`: 4 zonder sport en 2 met sport. Vervang de twee keer `...`: voor iemand met de pil de fitheid zonder de pil, en voor iemand zonder de pil de fitheid met de pil.

        De check roept `instead(71.6, 1, 0)` aan: Sam, en `67.6` moet eruit komen. Daarna nog vijf, waaronder iemand van elke combinatie van pil en sport.
        """),
        L.task("Geef één persoon de andere keuze, en houd de rest van de persoon gelijk."),
    ])
    return


@app.cell(hide_code=True)
def exercise_instead():
    box_instead = L.code_box("instead", lines=5)
    box_instead
    return (box_instead,)


@app.cell(hide_code=True)
def check_instead(box_instead):
    result_instead = L.check("instead", box_instead.value)
    result_instead
    return (result_instead,)


@app.cell(hide_code=True)
def hints_instead():
    L.hints(
        "instead",
        [
            "Sam nam de pil en sport niet: zonder de pil had Sam `effect` punten minder gehad, 4.",
            "Iemand zonder de pil had met de pil `effect` punten meer gehad. Sport en geluk blijven gelijk.",
            "`        return fitness - effect` en `    return fitness ___ effect`",
        ],
        why="`fitness - effect` haalt de pil weg bij iemand met de pil, en `fitness + effect` geeft de pil aan iemand zonder, terwijl sport en geluk gelijk blijven: Sam gaat van 71,6 naar 67,6.",
    )
    return


@app.cell(hide_code=True)
def text_rung():
    mo.md(r"""
    Je `instead` beantwoordde een vraag over één persoon. De ladder deelt zulke vragen in naar wat zulke vragen nodig hebben.

    ### Oefening 5. Welke trede?
    """)
    return


@app.cell(hide_code=True)
def choice_rung_cell():
    choice_rung = L.choice(
        "rung",
        question="Welke vraag staat op de derde trede, verbeelden?",
        options={
            "right": "Zou Sam nu lager scoren als Sam de pil niet had genomen?",
            "seeing": "Scoren mensen met de pil hoger dan mensen zonder?",
            "doing": "Hoeveel zou het dorp winnen als iedereen de pil nam?",
            "within": "Scoren sporters met de pil hoger dan sporters zonder de pil, als je alleen naar sporters kijkt?",
        },
        correct="right",
        why={
            "right": "Een vraag over één persoon en een niet gemaakte keuze: een counterfactual. Een model van het dorp geeft het antwoord, en geen experiment kan het.",
            "seeing": "Deze vraag vergelijkt twee bestaande groepen. Welke trede kijkt alleen?",
            "doing": "Deze vraag zet de pil bij iedereen: een interventie. Welke trede is dat?",
            "within": "Deze vraag vergelijkt bestaande groepen, binnen sport. Er wordt nog steeds alleen gekeken: welke trede vraagt naar een niet gemaakte keuze?",
        },
    )
    choice_rung
    return (choice_rung,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    De informaticus Judea Pearl werkte een wiskunde van oorzaken uit, met do(X) voor een interventie, en kreeg de Turing Award van 2011 voor werk aan redeneren met kansen en oorzaken. Pearl legt de ladder van causaliteit uit voor een breed publiek in *The Book of Why* (2018), geschreven met de wetenschapsjournalist Dana Mackenzie. Veel ouder is het idee om het toeval te laten beslissen wie een behandeling krijgt: in 1948 publiceerde de Britse Medical Research Council een proef met streptomycine tegen tuberculose waarin willekeurige getallen bepaalden welke patiënten het middel kregen, een vroege randomized controlled trial in de geneeskunde en nog steeds een veelgenoemd voorbeeld.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Twee kolommen samen: een verband is geen oorzaak](/course/open/data-two-columns?lang=nl) vond een confounder door per groep te kijken; hier liet een dorp met een bekende regel zien hoeveel van een verband de oorzaak zelf is, en een munt kwam op hetzelfde antwoord zonder de regel te kennen. [Een getal leren met Bayes: prior, likelihood en posterior](/course/open/prob-grid-posterior?lang=nl) leerde een aandeel uit data; met alleen kijken naar data blijf je op de eerste trede, hoeveel data het ook is. De volgende les, *Confounder, mediator of collider: een causaal diagram lezen*, tekent wat wat veroorzaakt, en laat zien wanneer vergelijken binnen groepen helpt en wanneer het schaadt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_coin, choice_rung, result_doing, result_instead, result_seeing):
    L.wrap_up(result_seeing, result_doing, choice_coin, result_instead, choice_rung)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
