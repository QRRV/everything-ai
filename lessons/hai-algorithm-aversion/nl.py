# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-algorithm-aversion. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-algorithm-aversion", "nl")
    C = L.checks   # extra en woa, de verzonnen rondes en schattingen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_appropriate():
    quick_appropriate = L.choice(
        "quick-appropriate",
        question="Een navigatie-app heeft op 14 van de 20 ritten gelijk. Welke persoon leunt op een passende manier op de app?",
        options={
            "always": "Iemand die de app op alle 20 ritten volgt",
            "random": "Iemand die de app op 14 willekeurige ritten volgt",
            "right": "Iemand die de app volgt op de ritten waarop de app gelijk heeft, en niet op de andere",
            "never": "Iemand die de app nooit volgt, want een app met 6 foute ritten op de 20 verdient op geen enkele rit vertrouwen",
        },
        correct="right",
        why={
            "right": "Goed: appropriate reliance beslis je per geval: het goede advies volgen en het foute advies overslaan. In deze les kijk je naar twee dingen die mensen daarvan afhouden: een algoritme een fout zien maken, en het label \"algoritme\" op een advies.",
            "always": "Op alle 20 ritten volgt deze persoon op 6 ritten ook het foute advies. Welke persoon slaat deze ritten over? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "random": "Op 14 ritten volgen past bij hoe vaak de app gelijk heeft: gemiddeld is dit vertrouwen calibrated. Zijn het ook de goede 14 ritten? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "never": "Wie nooit volgt slaat ook de 14 ritten over waarop de app gelijk heeft. Welke persoon houdt deze ritten en slaat alleen de foute over? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
        },
    )
    quick_appropriate
    return (quick_appropriate,)


@app.cell(hide_code=True)
def quick_check_disuse():
    quick_disuse = L.choice(
        "quick-disuse",
        question="Verpleegkundigen met veel valse alarmen achter de rug gaan de alarmen van een monitor negeren, ook de echte. Hoe noemden Raja Parasuraman en Victor Riley (1997) dit?",
        options={
            "right": "Onbruik: automatisering negeren, hier na valse alarmen",
            "misuse": "Misbruik: te veel op automatisering leunen",
            "appropriate": "Appropriate reliance",
            "calibrated": "Calibrated trust, want de verpleegkundigen vertrouwen een alarm dat vaak fout zit minder, en meer verdient zo'n alarm niet",
        },
        correct="right",
        why={
            "right": "Goed: volgens Parasuraman en Riley komt onbruik, automatisering negeren of te weinig gebruiken, vaak door valse alarmen. Algorithm aversion uit deze les is ook een stap weg van een systeem: na één zichtbare fout, ook als het systeem nog steeds beter is dan de mensen zelf.",
            "misuse": "Misbruik is het omgekeerde: te veel op automatisering leunen. Wat doen de verpleegkundigen met de alarmen? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "appropriate": "Appropriate reliance zou betekenen: reageren op de echte alarmen en niet op de valse. Doen de verpleegkundigen dat? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "calibrated": "Minder vertrouwen in een alarm dat vaak fout zit kan calibrated zijn, maar ook de echte alarmen negeren gaat te ver. Hoe heet automatisering negeren? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
        },
    )
    quick_disuse
    return (quick_disuse,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Nikhil Agarwal en collega's lieten 227 radiologen röntgenfoto's van de borstkas beoordelen, een deel daarvan met de voorspelling van een AI-systeem naast het beeld. De AI voorspelde beter dan 78% van de radiologen. Toch werden de radiologen met deze hulp gemiddeld niet beter: volgens de onderzoekers verbetert de hulp van de AI de gemiddelde kwaliteit van de diagnoses niet. Eén oorzaak volgens de onderzoekers: de radiologen telden de voorspellingen van de AI te weinig mee, en de onderzoekers geven dat een eigen naam: het verwaarlozen van automatisering. Het onderzoek is een werkversie (working paper), herzien in 2026, en nog niet in een tijdschrift verschenen. In *De machine volgen als de machine fout zit* volgden mensen een machine te veel; hier volgen radiologen een machine te weinig, terwijl de machine beter is dan de meeste radiologen.

    **Een voorbeeld uit het dagelijks leven.** Een navigatie-app stuurt je één keer over een langzamere omweg. Vanaf dat moment rijd je je eigen route, ook op de dagen dat de app je tijd had bespaard. De ene zichtbare fout telt zwaarder dan de vele ritten waarop de app gelijk had.
    """)
    return


@app.cell(hide_code=True)
def predict_adjust():
    guess_adjust = L.guess(
        "adjust",
        question="Berkeley Dietvorst, Joseph Simmons en Cade Massey (2018) lieten mensen het percentiel van middelbare scholieren op een wiskundetoets voorspellen: een percentiel van 80 betekent dat 80% van de scholieren lager scoorde. Een model hielp, en zat er gemiddeld 17,5 percentiel naast. Konden mensen alleen kiezen tussen de voorspellingen van het model zonder wijziging en de eigen voorspellingen, dan koos 32% het model. Hoeveel mensen kozen het model wanneer elke voorspelling van het model tot 10 percentiel aan te passen was? Antwoord voordat je verder leest.",
        options={
            "same": "Ongeveer een derde, net als eerst",
            "half": "Ongeveer de helft",
            "right": "Ongeveer driekwart",
            "fewer": "Minder dan een derde, want de voorspellingen kunnen aanpassen herinnert mensen eraan dat het model fouten maakt",
        },
        reveal="**Ongeveer driekwart: 76%.** Volgens Dietvorst en collega's koos in de groep zonder aanpassen slechts 32% de voorspellingen van het model, tegen 76% van de mensen met aanpassen. In een tweede onderzoek werkte zelfs een grens van 2 percentiel: 68% koos het model, tegen 47%. De mensen met aanpassen maakten een deel van de voorspellingen van het model slechter, en volgens de onderzoekers gebeurde dat vaak. Toch waren de fouten van deze groep in totaal kleiner, omdat veel meer mensen in de groep het model gebruikten.",
    )
    guess_adjust
    return (guess_adjust,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een fout zien.** Volgens Berkeley Dietvorst, Joseph Simmons en Cade Massey (2015) voorspellen algoritmen op basis van bewijs de toekomst beter dan menselijke voorspellers, en toch kiezen mensen bij de keuze tussen een menselijke voorspeller en een statistisch algoritme vaak voor de mens. In vijf onderzoeken lieten de onderzoekers mensen voorspellen hoe goed kandidaten voor een opleiding bedrijfskunde zouden presteren, of hoe Amerikaanse staten scoorden op het aantal vliegtuigpassagiers. Eerst zagen de deelnemers de voorspellingen van een model, van een mens, van allebei of van geen van beide, met de goede antwoorden. Daarna kozen de deelnemers of de bonus afhing van de voorspellingen van het model of van de mens. Wie het algoritme aan het werk had gezien had er minder vertrouwen in, en koos het algoritme minder vaak boven een slechtere menselijke voorspeller. Dat gold zelfs voor wie het model beter zag voorspellen, en de meeste mensen met beide voorspellers in beeld zagen precies dat: 610 van de 741 in de vijf onderzoeken samen. Bij de taak met de kandidaten was de fout van de mensen 15 tot 29% groter dan bij het model. De verklaring van de auteurs: na dezelfde fout raken mensen het vertrouwen in een algoritmische voorspeller sneller kwijt dan in een menselijke voorspeller. Dat is **algorithm aversion**: de neiging om een algoritme niet meer te vertrouwen na het zien van een fout van het algoritme, ook als het algoritme nog steeds beter voorspelt dan een mens.

        **Andersom.** Jennifer Logg, Julia Minson en Don Moore (2019) vonden het omgekeerde: leken volgen een advies meer wanneer het advies van een algoritme lijkt te komen. In het eerste experiment schatten mensen hoeveel een persoon op een foto woog. Daarna kregen de deelnemers een advies en mochten de deelnemers een nieuwe schatting geven. Iedereen kreeg hetzelfde advies, 163 Engelse pond (ongeveer 74 kilo), terwijl de persoon echt 164 pond woog. Alleen het label verschilde: de helft las dat het advies van andere mensen kwam, de andere helft dat het advies van een algoritme kwam. In werkelijkheid was het advies de gemiddelde schatting van 415 eerdere deelnemers. De onderzoekers maten de weight of advice: het deel van de afstand van de eerste schatting naar het advies dat iemand opschoof, 0 voor wie bij de eerste schatting blijft en 1 voor wie het advies overneemt. Met het label algoritme schoven mensen gemiddeld 0,45 van de afstand op; met het label andere mensen 0,30. Onderzoekers met een eigen voorspelling vooraf verwachtten het omgekeerde. Bij de keuze welke schatting de bonus bepaalde koos 66% de schatting van het algoritme boven de eigen schatting, en 88% boven de schatting van een andere deelnemer. Experts deden het anders: professionals uit de nationale veiligheid namen van geen enkele bron veel advies aan, en volgens de onderzoekers telden de experts elk advies sterk minder mee. Dat is **algorithm appreciation**: de neiging om een advies meer te volgen als het advies van een algoritme lijkt te komen dan als hetzelfde advies van mensen komt.

        **Welke van de twee.** De twee uitkomsten passen bij elkaar: in de experimenten van Logg hadden mensen het algoritme geen fout zien maken; in de experimenten van Dietvorst wel. Ook de taak doet ertoe. Noah Castelo, Maarten Bos en Donald Lehmann (2019) vonden dat consumenten algoritmen meer vertrouwen bij objectieve taken met meetbare feiten, en minder bij taken waarvoor een mens nodig lijkt, zoals kiezen wie je aanneemt. En volgens Eric Bogert en collega's (2021) leunen mensen meer op een algoritme dan op de schattingen van andere mensen naarmate een taak moeilijker wordt. Afhaken bij een formule kost meestal iets. William Grove en Paul Meehl (1996) vatten 136 onderzoeken samen waarin een formule het opnam tegen het oordeel van experts zoals artsen en psychologen: in 64 deed de formule het beter, in 64 waren de twee ongeveer even goed, en in 8 deed de expert het beter. De vraag aan het begin liet al zien: een beetje zeggenschap kan mensen terugbrengen bij een beter algoritme.

        De afbeelding zet de twee effecten naast elkaar.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De bovenste lijn laat alleen de richting van het effect zien. De onderste lijn toont de getallen van het experiment met de foto: hetzelfde advies liet mensen verder opschuiven met het label algoritme.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **algorithm aversion** | AL-guh-rith-um uh-VUR-zhun | de neiging om een algoritme niet meer te vertrouwen na het zien van een fout van het algoritme, ook als het algoritme nog steeds beter voorspelt dan een mens | `extra(model, human, truth)` |
        | **algorithm appreciation** | AL-guh-rith-um uh-pree-shee-AY-shun | de neiging om een advies meer te volgen als het advies van een algoritme lijkt te komen dan als hetzelfde advies van mensen komt | `woa(first, advice, final)` |
        """),
        L.watch_out("De rondes, de voorspellingen, de pot met snoepjes en de schatters in de afbeeldingen zijn verzonnen door de course. De weight of advice van één persoon kan onder 0 komen, bij wie wegschuift van het advies, of boven 1, bij wie voorbij het advies schuift."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kom je erachter of mensen een algoritme te weinig of te veel gebruiken:

    1. Verzamel gevallen waarvan je achteraf het goede antwoord hoort, met de voorspellingen van het algoritme en van mensen.
    2. Vergelijk de gemiddelde fouten: hoeveel groter is de fout van de een dan de fout van de ander, als deel?
    3. Kijk naar de volgorde van de gevallen: één grote misser aan het begin kan de betere voorspeller een tijd slechter laten lijken.
    4. Noteer voor het gebruik van advies per persoon de eerste schatting, het advies en de laatste schatting, en reken uit welk deel van de afstand de persoon opschoof.
    5. Vergelijk dat deel tussen situaties, zoals twee labels, of met en zonder aanpassen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Bij de 10 verzonnen rondes van de afbeeldingen voorspellen een model en een mens het percentiel van 10 verzonnen kandidaten op een toets. `truth` bevat de goede antwoorden. `abs` maakt van elk verschil een afstand zonder teken; zo is `abs(model - truth)` de fout van elke voorspelling van het model. `.max()` geeft het grootste getal van een array. Voer de cel uit.
    """)
    return


@app.cell
def example_rounds():
    import numpy as np

    truth = np.array([62, 35, 80, 47, 71, 55, 28, 90, 66, 40])
    model = np.array([70, 80, 68, 57, 56, 64, 42, 79, 50, 50])
    human = np.array([42, 50, 62, 69, 55, 74, 49, 73, 80, 58])

    print(abs(model - truth))
    print(abs(human - truth))
    print(abs(model - truth).max(), abs(human - truth).max())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De fouten van het model zijn samen 150, de fouten van de mens samen 180: over alle 10 rondes is het model beter. Toch is de misser van het model in ronde 2, 45 percentiel, groter dan elke misser van de mens, met hoogstens 22. Wie na ronde 2 stopt met kijken denkt dat de mens beter is. In Oefening 1 reken je uit hoeveel groter de fout van de mens is dan bij het model, als deel, en de afbeelding laat zien hoe dat per ronde verandert. In Oefening 2 reken je uit hoe ver mensen opschoven naar hetzelfde advies.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_extra():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoeveel beter is het model?

        `extra(model, human, truth)` geeft hoeveel groter de fout van de mens is dan bij het model, als deel: `0.2` betekent 20% groter, en een getal onder 0 betekent dat de fout van de mens kleiner is. `model` heeft de voorspellingen van het model, `human` de voorspellingen van de mens, en `truth` de goede antwoorden. Na `import numpy as np` maakt `np.array` van de drie lijsten de arrays `m`, `h` en `t`, en `abs` geeft `model_error` en `human_error`: de fout van elke voorspelling. `.mean()` geeft het gemiddelde van een array: `np.array([2, 4]).mean()` geeft `3.0`. Vervang de `...`.

        De check roept `extra([14, 48], [15, 45], [10, 60])` aan, wat `0.25` moet geven. Daarna `extra([74, 16, 49], [76, 26, 39], [70, 20, 45])`, wat `0.5` moet geven, en `extra([12, 46, 96, 22], [5, 60, 75, 50], [10, 50, 90, 30])`, wat `1.5` moet geven. Daarna gevallen waarin de fout van de mens kleiner is dan bij het model.
        """),
        L.task("Geef hoeveel groter de fout van de mens is dan bij het model, als deel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_extra():
    box_extra = L.code_box("extra", lines=11)
    box_extra
    return (box_extra,)


@app.cell(hide_code=True)
def check_extra(box_extra):
    result_extra = L.check("extra", box_extra.value)
    result_extra
    return (result_extra,)


@app.cell(hide_code=True)
def hints_extra():
    L.hints(
        "extra",
        [
            "`human_error.mean()` is de gemiddelde fout van de mens, en `model_error.mean()` de gemiddelde fout van het model. De eerste gedeeld door de tweede zegt hoeveel keer zo groot de fout van de mens is, en 1,2 keer zo groot is 20% groter.",
            "Controleer met de hand met `extra([12, 8], [15, 5], [10, 10])`: het model zit er in beide rondes 2 naast, en de mens 5. De fout van de mens is 2,5 keer zo groot, en dat is 150% groter. Dan verwacht de check `1.5`.",
            "`    return ___`",
        ],
        why="`human_error.mean() / model_error.mean() - 1` deelt de twee gemiddelde fouten en haalt er 1 af, zodat gelijke fouten 0 geven. Eerst per ronde delen, `(human_error / model_error).mean() - 1`, geeft een ander antwoord als de verhouding tussen de twee fouten per ronde verschilt, en gaat mis in een ronde waarin het model precies goed zit: een deling door 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_woa():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe ver mensen opschuiven naar het advies

        `woa(first, advice, final)` geeft de gemiddelde weight of advice van een groep: per persoon het deel van de afstand van de eerste schatting naar het advies dat de persoon opschoof, gemiddeld over de groep. `first` heeft de eerste schatting van elke persoon, `advice` het advies dat elke persoon kreeg, en `final` de schatting na het advies. Na `import numpy as np` maakt `np.array` de arrays `s`, `a` en `f`. `moved` moet het deel van elke persoon bevatten: 0 voor wie bij de eerste schatting blijft, 1 voor wie het advies overneemt. De laatste regel neemt er met `.mean()` het gemiddelde van. Vervang de `...`.

        De check roept `woa([300, 600], [480, 480], [390, 480])` aan, wat `0.75` moet geven. Daarna `woa([40, 80, 20, 60], [50, 50, 50, 50], [45, 50, 20, 55])`, wat `0.5` moet geven, en `woa([10, 30], [20, 10], [20, 25])`, wat `0.625` moet geven. Daarna mensen met een stap weg van het advies, of voorbij het advies.
        """),
        L.task("Geef het deel van de afstand naar het advies dat elke persoon opschoof."),
    ])
    return


@app.cell(hide_code=True)
def exercise_woa():
    box_woa = L.code_box("woa", lines=10)
    box_woa
    return (box_woa,)


@app.cell(hide_code=True)
def check_woa(box_woa):
    result_woa = L.check("woa", box_woa.value)
    result_woa
    return (result_woa,)


@app.cell(hide_code=True)
def hints_woa():
    L.hints(
        "woa",
        [
            "Per persoon is `f - s` hoe ver de persoon opschoof, en `a - s` hoe ver het advies van de eerste schatting lag. NumPy werkt op alle personen tegelijk. Welke van de twee komt boven de deelstreep in `moved`?",
            "Controleer met de hand met `woa([100], [200], [125])`: het advies ligt 100 van de eerste schatting af, en de persoon schoof 25 op naar het advies. Dan verwacht de check `0.25`.",
            "`    moved = ___`",
        ],
        why="`(f - s) / (a - s)` deelt hoe ver elke persoon opschoof door hoe ver het advies lag. Beide verschillen houden het teken: wie wegschuift van het advies krijgt een deel onder 0, en dat trekt het gemiddelde van de groep omlaag. Met `abs` zou deze persoon meetellen alsof de persoon naar het advies opschoof.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Mensen terugbrengen bij het model

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien, en de vraag aan het begin.
    """)
    return


@app.cell(hide_code=True)
def choice_which_step():
    choice_which = L.choice(
        "which",
        question="Een ziekenhuis wil dat de artsen een model gebruiken dat voorspelt welke patiënten extra zorg nodig hebben. Het model voorspelt beter dan de artsen, maar na een paar fouten stoppen de artsen ermee. Welke stap steunt het onderzoek uit deze les?",
        options={
            "practice": "Laat de artsen het model eerst aan het werk zien bij oude gevallen, met de fouten erbij",
            "right": "Laat de artsen elke voorspelling van het model een beetje aanpassen",
            "experts": "Laat de keuze aan de meest ervaren artsen",
            "hide": "Verberg dat de voorspellingen van een model komen, want mensen negeren een advies altijd zodra mensen weten dat een algoritme het advies gaf",
        },
        correct="right",
        why={
            "right": "Goed: in het onderzoek van Dietvorst en collega's (2018) gebruikte 76% het model als het model tot 10 percentiel aan te passen was, tegen 32% zonder aanpassen, en zelfs 2 percentiel hielp. De mensen met aanpassen maakten een deel van de voorspellingen slechter, en gebruikten het model toch veel vaker. In de afbeelding van Oefening 1: waarom zouden de artsen na alleen de eerste rondes aan het model twijfelen?",
            "practice": "Het model een fout zien maken was juist waardoor mensen in de onderzoeken van Dietvorst en collega's (2015) afhaakten. Wat lieten de eerste twee rondes in de afbeelding van Oefening 1 zien over de betere voorspeller?",
            "experts": "In het onderzoek van Logg en collega's telden de experts elk advies minder mee, ook het advies van het algoritme. Zouden de meest ervaren artsen het model dan vaker volgen, of minder vaak?",
            "hide": "In het onderzoek van Logg en collega's schoven mensen met het label algoritme verder op naar hetzelfde advies, en in de afbeelding van Oefening 2 liet het label algoritme de verzonnen schatters ook verder opschuiven. Schrikt het label altijd af?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl) zat de persoon zonder één gevolgd advies onder de lijn van calibrated trust, en Parasuraman en Riley noemden automatisering negeren onbruik; algorithm aversion is één manier om daar te komen, na één zichtbare fout. In *De machine volgen als de machine fout zit* volgden mensen een machine tot in de fouten van de machine. Algorithm appreciation kan daar ook toe leiden, maar gaat over advies en het label van het advies, nog voordat iemand het algoritme een fout zag maken. In *Een vaardigheid kwijtraken aan de machine* kijk je naar wat er gebeurt met de eigen vaardigheid van mensen als een systeem een taak overneemt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_extra, result_woa):
    L.wrap_up(result_extra, result_woa, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
