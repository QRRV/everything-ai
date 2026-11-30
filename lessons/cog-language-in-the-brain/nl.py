# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-language-in-the-brain. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-language-in-the-brain", "nl")
    C = L.checks   # the made-up patients, single and double, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_surprisal():
    quick_surprisal = L.choice(
        "quick-surprisal",
        question="Een bigram-model geeft een woord na het vorige woord de kans 0,05. Wat is de surprisal van het woord, in nats?",
        options={
            "p": "0,05, de kans zelf",
            "right": "Ongeveer 3,0, min de natuurlijke log van 0,05",
            "twenty": "20, één gedeeld door de kans",
            "neg": "Ongeveer −3,0, de natuurlijke log van 0,05 zelf, zonder het minteken vooraan",
        },
        correct="right",
        why={
            "right": "Goed: min de natuurlijke log van 0,05 is ongeveer 3,0 nats, de surprisal van fell na barn. In deze les zie je dat language models met goede voorspellingen van woorden ook goed passen bij de taalgebieden van het brein.",
            "p": "Surprisal is niet de kans zelf: surprisal is min de log van de kans, dus krijgt een zeldzamer woord een grotere surprisal. Wat is min de log van 0,05? Zie [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl).",
            "twenty": "Eén gedeeld door de kans groeit als een woord zeldzamer wordt, maar surprisal neemt de log van de kans. Wat is min de log van 0,05? Zie [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl).",
            "neg": "De log van een kans onder 1 is negatief, dus zet surprisal er een minteken voor. Wat is de surprisal dan? Zie [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl).",
        },
    )
    quick_surprisal
    return (quick_surprisal,)


@app.cell(hide_code=True)
def quick_check_garden():
    quick_garden = L.choice(
        "quick-garden",
        question="Waarom haperen de meeste lezers bij fell in \"The horse raced past the barn fell.\"?",
        options={
            "rare": "Omdat fell een zeldzaam Engels woord is",
            "right": "Omdat lezers raced als hoofdwerkwoord lezen, zodat fell geen plek meer heeft",
            "memory": "Omdat de zin te lang is om te onthouden",
            "wrong": "Omdat de zin geen correct Engels is, en lezers de fout pas bij het laatste woord opmerken",
        },
        correct="right",
        why={
            "right": "Goed: lezers nemen raced als wat het paard deed, en dan heeft fell geen plek; lezers beginnen opnieuw en lezen het langs de schuur gereden paard. In deze les zie je welke delen van het brein dit werk doen, en wat er gebeurt als een van de delen beschadigd raakt.",
            "rare": "Fell is een gewoon woord; lezers verrast de plek waar het woord komt. Wat verwachtten lezers na *the horse raced past the barn*? Zie [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl).",
            "memory": "De zin telt zeven woorden; het probleem zit in de lezing van raced. Welke lezing kozen lezers? Zie [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl).",
            "wrong": "De zin is correct: het langs de schuur gereden paard viel. Waarom verrast fell lezers dan? Zie [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl).",
        },
    )
    quick_garden
    return (quick_garden,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Taal voelt als één geheel: je spreekt, begrijpt en leest met dezelfde woorden. Schade aan het brein vertelt een ander verhaal. Sommige patiënten raken de spraak kwijt en begrijpen nog wel; andere patiënten spreken vloeiend en begrijpen weinig. Uit zulke patiënten maakten Paul Broca en Carl Wernicke een vroege kaart van taal in het brein, en hersenscans hebben de kaart sindsdien opnieuw getekend. Language models maken de vraag nieuw: voorspelt een model woorden zoals de taalgebieden van het brein, is het dan een model van taal, of ook van denken? In deze les leer je afasie kennen, de dubbele dissociatie, een sterk soort bewijs uit patiënten, en het taalnetwerk. Met Python onderzoek je de verzonnen scores van vijf patiënten op enkele en dubbele dissociaties.

    **Een voorbeeld uit het dagelijks leven.** Met een taal uit je schooltijd begrijp je vaak meer dan je zelf kunt zeggen: de vraag aan de balie is duidelijk, en je antwoord komt niet. Begrijpen en spreken zijn niet één en dezelfde vaardigheid.
    """)
    return


@app.cell(hide_code=True)
def predict_leborgne():
    guess_leborgne = L.guess(
        "leborgne",
        question="Leborgne, een patiënt van Paul Broca, kon bijna geen woorden voortbrengen: op een vraag kon Leborgne alleen de lettergreep \"tan\" zeggen, telkens weer. Kon Leborgne begrijpen wat anderen zeiden? Antwoord voordat je verder leest.",
        options={
            "none": "Nee: wie niet kan spreken, kan ook niet begrijpen",
            "words": "Alleen losse woorden, nooit een hele zin",
            "right": "Grotendeels wel: het begrijpen bleef, het spreken was weg",
            "same": "Nee: spreken en begrijpen gebruiken hetzelfde deel van het brein, dus neemt schade allebei weg",
        },
        reveal="**Grotendeels wel.** Volgens de Engelstalige Wikipedia konden de patiënten van Broca niet meer spreken, maar wel taal begrijpen. De beschrijving van deze afasie zegt vandaag hetzelfde: het begrip blijft meestal intact.",
    )
    guess_leborgne
    return (guess_leborgne,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Afasie.** Schade aan het brein kan een deel van taal wegnemen en de rest intact laten. Een **afasie** is zo'n stoornis in taal: in het spreken, in het begrijpen, of in allebei. Twee soorten patiënten gaven een vroege kaart van taal in het brein.

        **De patiënten van Broca.** Volgens de Engelstalige Wikipedia is taalverwerking aan het gebied van Broca gekoppeld sinds Pierre Paul Broca stoornissen bij twee patiënten beschreef. Leborgne, de eerste patiënt, kon bijna geen woorden of zinnen meer voortbrengen; na de dood van Leborgne vond men een laesie op het oppervlak van de linker frontaalkwab. Lelong, de tweede patiënt, had een laesie in de zijkant van de frontaalkwab. Vandaag heet deze afasie expressieve afasie, of afasie van Broca: het spreken kost veel moeite, de zinnen bevatten vooral de belangrijke inhoudswoorden en missen de functiewoorden, en het begrip blijft meestal intact. De oorzaak is schade aan de frontale gebieden van het brein, zoals het gebied van Broca.

        **De patiënten van Wernicke.** In 1874 publiceerde Carl Wernicke "Der Aphasische Symptomencomplex", over een andere afasie: vloeiende maar verwarde spraak, een gestoord begrip van gesproken taal, en gestoord stil lezen. Vandaag heet deze afasie receptieve afasie, of afasie van Wernicke. Patiënten met deze afasie spreken vaak vloeiend, terwijl de inhoud betekenis kan missen of foute en verzonnen woorden kan bevatten, en het begrip van taal kan ernstig gestoord zijn. De oorzaak is meestal een laesie in de posterieure superieure temporale gyrus: achteraan in het bovenste deel van de temporaalkwab, waar het gebied van Wernicke ligt. Volgens Wernicke bepaalde de plek van de schade welke afasie een patiënt kreeg.

        **Enkele en dubbele dissociatie.** Verstoort bij een patiënt een laesie in hersenstructuur A functie X en functie Y niet, dan toont de patiënt een enkele dissociatie. Op zichzelf geeft een enkele dissociatie volgens de Engelstalige Wikipedia beperkte en mogelijk misleidende informatie: misschien is X gewoon de moeilijkere taak, als eerste getroffen door elke schade. Een **dubbele dissociatie** voegt een patiënt met het omgekeerde patroon toe: Y aangetast, X intact. "X is moeilijker" verklaart dan niet beide patiënten. Hans-Lukas Teuber voerde de term in 1955 in. De patiënten van Broca en Wernicke samen zijn het klassieke voorbeeld: de patiënten van Broca konden niet meer spreken maar begrepen taal nog, en de patiënten van Wernicke begrepen geen taal meer maar konden nog wel verwarde spraak voortbrengen. Met verzonnen scores van twee patiënten ziet een dubbele dissociatie eruit als twee kruisende lijnen:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Patiënt A lijkt op de patiënten van Broca, patiënt B op de patiënten van Wernicke. De scores op 100 zijn verzonnen voor deze les, en een score onder 70 telt als aangetast.

        **Meer dan twee gebieden.** Volgens de Engelstalige Wikipedia is de neurofysiologie van taal nu bekend als ingewikkelder dan Broca of Wernicke beschreven. In 2007 bekeken Dronkers en collega's de bewaarde hersenen van Leborgne en Lelong opnieuw, met MRI: ook andere gebieden dan het gebied van Broca droegen mogelijk bij aan de verminderde spraak van de patiënten. En een laesie in het gebied van Broca alleen geeft geen afasie van Broca, terwijl patiënten met een afasie van Broca niet per se een laesie in het gebied van Broca hebben.

        **Het taalnetwerk.** Met fMRI, uit *Een geest meten: reactietijden en hersenscans*, zie je taal aan het werk in het brein van iedereen, niet alleen van patiënten. Evelina Fedorenko, Michael Behr en Nancy Kanwisher (2011) vonden de taalgebieden van elke deelnemer, 48 in totaal, en testten daarna taken zonder taal in dezelfde gebieden: rekenen, werkgeheugen, cognitieve controle en muziek. De taalgebieden reageerden weinig of niet op deze taken; vooral de belangrijkste gebieden voor taal deden niet mee bij hoofdrekenen. Patiënten wijzen dezelfde kant op: in de neuropsychologie zijn opvallende dissociaties bekend tussen stoornissen in taal en in vaardigheden zonder taal. In een overzicht uit 2024 beschrijven Fedorenko, Ivanova en Regev een kern van gebieden voor taal in de linker frontaal- en temporaalkwab. Dit **taalnetwerk** reageert op taal of je de taal nu leest of hoort, spreekt of schrijft, en taal heeft het netwerk nodig: volgens het overzicht is het netwerk onafhankelijk van de vorm van invoer en uitvoer, oorzakelijk belangrijk voor taal en selectief voor taal. Kennis en redeneren steunen op andere systemen, soms actief bij taalgebruik, maar niet selectief voor taal. De verzonnen patiënten van de oefeningen volgen dat patroon: bij C zijn spreken en begrijpen aangetast en rekenen intact, en bij D is rekenen aangetast en begrijpen intact.

        **In AI.** Doet het taalnetwerk één taak, welke taak is dat dan? Schrimpf en collega's (2021) vergeleken 43 language models met metingen van het brein terwijl mensen zinnen verwerkten, en met leestijden. De uitkomst: modellen met betere voorspellingen van het volgende woord voorspellen ook de metingen van het brein beter, en dat verband geldt voor het voorspellen van het volgende woord, niet voor andere taaltaken. GPT2-xl, het best passende model, kwam bij twee datasets zo dicht bij 100% als de ruis in de metingen toelaat. Zo zijn language models bruikbare modellen van het taalnetwerk. In het brein liggen kennis en redeneren buiten dat netwerk, dus hoeft een goed model van het taalnetwerk in de lezing van deze les geen model van denken te zijn.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **afasie** | aa-faa-ZIE | een stoornis in taal na schade aan het brein: in het spreken, in het begrijpen, of in allebei | — |
        | **dubbele dissociatie** | DUB-be-le dis-soo-sie-AA-sie | bewijs dat twee vermogens op verschillende delen van het brein steunen: schade aan het ene deel tast vermogen X aan en Y niet, en schade aan een ander deel tast Y aan en X niet | `double(PATIENTS, "speak", "understand")` |
        | **taalnetwerk** | TAAL-net-werk | een groep gebieden in de linker frontaal- en temporaalkwab, actief bij gelezen en gehoorde taal, bij spreken en bij schrijven, en veel minder bij taken zonder taal, zoals rekenen | — |
        """),
        L.watch_out("Een dubbele dissociatie laat zien dat twee vermogens niet op precies dezelfde delen van het brein steunen. De dissociatie laat niet zien waar elk vermogen zit, en ook niet dat een deel van het brein niets anders doet: de MRI van de eigen patiënten van Broca liet meer schade zien dan in het gebied van Broca alleen."),
        L.watch_out("Past een model goed bij metingen van het brein, dan is het model nog niet gebouwd als een brein. De goede fit zegt dat de activiteit van het model de activiteit van het brein voorspelt, zin voor zin; de fit zegt niet dat het brein op dezelfde manier rekent."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te testen of twee vermogens, x en y, dubbel gedissocieerd zijn in een groep patiënten:

    1. Noem een vermogen bij elke patiënt aangetast als de score onder de grens ligt.
    2. Een patiënt met x aangetast en y niet toont een enkele dissociatie, in één richting.
    3. Zoek een patiënt met het omgekeerde patroon: y aangetast en x niet.
    4. Heeft de groep allebei, dan zijn x en y dubbel gedissocieerd. Heeft de groep slechts één richting, dan is x misschien gewoon de moeilijkere taak.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 en 2 voor de patiënten A en B uit de afbeelding, met de verzonnen scores uitgeschreven. `<` geeft `True` als het getal links kleiner is. Voer de cel uit.
    """)
    return


@app.cell
def example_patients():
    CUTOFF = 70
    a = {"speak": 22, "understand": 88, "math": 90}
    b = {"speak": 84, "understand": 30, "math": 86}
    print(a["speak"] < CUTOFF, a["understand"] < CUTOFF)
    print(b["speak"] < CUTOFF, b["understand"] < CUTOFF)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Bij A is het spreken aangetast en het begrijpen niet: `True False`. B toont het omgekeerde: `False True`. Elke patiënt apart is een enkele dissociatie; samen vormen A en B een dubbele dissociatie van spreken en begrijpen. In Oefening 1 schrijf je de test voor één patiënt als functie; in Oefening 2 zoek je beide richtingen in een groep patiënten.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_single():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén patiënt, één richting

        `single(scores, x, y)` krijgt de scores van één patiënt, een dict zoals `{"speak": 22, "understand": 88, "math": 90}`, en de namen van twee vermogens, `x` en `y`. De functie geeft `True` terug als de patiënt een enkele dissociatie toont: `x` aangetast en `y` niet. `hurt_x` is `True` als de score voor `x` onder `CUTOFF` ligt, en `CUTOFF` is 70; `hurt_y` doet hetzelfde voor `y`. `PATIENTS` bevat de verzonnen scores van de vijf patiënten A tot en met E. Vervang de `...` door wat `single` teruggeeft.

        De check roept `single(PATIENTS["A"], "speak", "understand")` aan, wat `True` moet geven: patiënt A uit de afbeelding. Daarna de patiënten C en E met dezelfde twee vermogens, wat allebei `False` moet geven, en andere patiënten en paren, waaronder scores precies op de grens.
        """),
        L.task("Schrijf wanneer één patiënt x aangetast heeft en y niet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_single():
    box_single = L.code_box("single", lines=5)
    box_single
    return (box_single,)


@app.cell(hide_code=True)
def check_single(box_single):
    result_single = L.check("single", box_single.value)
    result_single
    return (result_single,)


@app.cell(hide_code=True)
def hints_single():
    L.hints(
        "single",
        [
            "`hurt_x` is `True` als vermogen `x` aangetast is, en `hurt_y` is `True` als vermogen `y` aangetast is. Een enkele dissociatie vraagt dat `hurt_x` `True` is en `hurt_y` `False`; `and` verbindt twee voorwaarden waaraan allebei voldaan moet zijn, en `not` maakt van `True` `False`.",
            "Controleer met de hand met patiënt A: spreken 22 ligt onder 70, dus is `hurt_x` `True`; begrijpen 88 ligt er niet onder, dus is `hurt_y` `False`, en het antwoord hoort `True` te zijn. Bij patiënt C zijn beide `True`: wat hoort het antwoord dan te zijn?",
            "`    return ___`",
        ],
        why="`hurt_x and not hurt_y` is alleen `True` als `x` aangetast is en `y` niet: één patiënt, één richting.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_double():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Beide richtingen

        `double(patients, x, y)` krijgt een dict van patiënten, zoals `PATIENTS`, en twee vermogens, en geeft `True` terug als de groep een dubbele dissociatie toont: minstens één patiënt met `x` aangetast en `y` niet, en minstens één patiënt met `y` aangetast en `x` niet. `single` is gegeven: de versie van de course van je functie uit Oefening 1. De loop `for scores in patients.values()` gaat langs de scores van elke patiënt. `one_way` begint als `False` en wordt `True` bij een patiënt met het eerste patroon; `other_way` begint ook als `False` en hoort `True` te worden bij een patiënt met het omgekeerde patroon. Vervang de `...` door de voorwaarde voor het omgekeerde patroon.

        De check roept `double(PATIENTS, "speak", "understand")` aan, wat `True` moet geven, `double({"A": PATIENTS["A"], "E": PATIENTS["E"]}, "speak", "understand")`, wat `False` moet geven, en `double(PATIENTS, "understand", "math")`, wat `True` moet geven. Daarna andere groepen en paren, waaronder een groep zonder patiënten. De afbeelding laat je functie los op elk paar vermogens.
        """),
        L.task("Schrijf de voorwaarde voor een patiënt met y aangetast en x niet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_double():
    box_double = L.code_box("double", lines=10)
    box_double
    return (box_double,)


@app.cell(hide_code=True)
def check_double(box_double):
    result_double = L.check("double", box_double.value)
    result_double
    return (result_double,)


@app.cell(hide_code=True)
def hints_double():
    L.hints(
        "double",
        [
            "`single` met `scores`, `x` en `y` is `True` voor een patiënt met `x` aangetast en `y` niet. Voor het omgekeerde patroon hoort `y` aangetast te zijn en `x` niet: de twee vermogens ruilen van plaats.",
            "Controleer met de hand met `PATIENTS`, spreken en begrijpen: bij A is het spreken aangetast en het begrijpen niet, dus wordt `one_way` `True`; bij B is het begrijpen aangetast en het spreken niet. Welke aanroep van `single` geeft `True` voor B?",
            "`        if ___:`",
        ],
        why="`single(scores, y, x)` stelt de vraag van Oefening 1 met de vermogens omgewisseld: is `y` aangetast en `x` niet?",
    )
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.md(r"""
    ### Oefening 3. Welke modellen passen bij het brein?

    Gebruik wat Schrimpf en collega's vonden.
    """)
    return


@app.cell(hide_code=True)
def choice_predict_cell():
    choice_predict = L.choice(
        "predict",
        question="Schrimpf en collega's (2021) vergeleken 43 language models met metingen van het brein terwijl mensen zinnen verwerkten. Welke modellen pasten het best bij de metingen van het brein?",
        options={
            "tasks": "De modellen met de beste resultaten op andere taaltaken",
            "right": "De modellen met betere voorspellingen van het volgende woord",
            "same": "Allemaal ongeveer even goed, waar elk model ook goed in is",
            "none": "Geen enkel model: metingen van het brein zijn te ruisig voor elk model, dus vond de studie geen verband",
        },
        correct="right",
        why={
            "right": "Goed: volgens Schrimpf en collega's voorspellen modellen met betere voorspellingen van het volgende woord ook de metingen van het brein beter. Dat is de taak achter surprisal: het volgende woord raden. Betekent een goede fit dat het brein werkt zoals het model?",
            "tasks": "Schrimpf en collega's vonden het verband met het voorspellen van het volgende woord, en juist niet met andere taaltaken. Welke taak deelden de best passende modellen?",
            "same": "De modellen verschilden veel: hoe beter een model één bepaalde taak deed, hoe beter het model bij het brein paste. Welke taak was dat?",
            "none": "GPT2-xl, het beste model, kwam bij twee datasets zo dicht bij 100% als de ruis toelaat. Welke modellen pasten het best?",
        },
    )
    choice_predict
    return (choice_predict,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Lezen is voorspellen: surprisal en garden-path sentences](/course/open/cog-reading-predictions?lang=nl) mat een language model hoe onverwacht elk woord is; hier passen modellen met betere voorspellingen van het volgende woord ook beter bij het taalnetwerk. In *Aangeboren of geleerd? Universele grammatica, de stimulus en Sapir–Whorf* vraag je waar taal vandaan komt: uit de genen, of uit wat een kind hoort, en of je taal bepaalt hoe je denkt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_predict, result_double, result_single):
    L.wrap_up(result_single, result_double, choice_predict)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
