# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-neurons. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-neurons", "nl")
    C = L.checks   # the made-up neuron, update and count_spikes, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl) en [Een neuron](/course/open/nn-neuron?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_steps():
    quick_steps = L.choice(
        "quick-steps",
        question="Een reactie duurt een paar honderd milliseconden, en een neuron heeft voor elke stap een paar milliseconden nodig. Wat concludeerde Feldman hieruit?",
        options={
            "faster": "Een brein is ongeveer honderd keer sneller dan een chip",
            "right": "Een brein heeft tijd voor ongeveer 100 stappen na elkaar, en moet dus parallel werken",
            "behavior": "De psychologie moet alleen prikkel en reactie bestuderen, want wat ertussen gebeurt gaat te snel om te meten",
            "billion": "Neuronen vuren ongeveer een miljard keer per seconde",
        },
        correct="right",
        why={
            "right": "Goed: ongeveer 100 stappen na elkaar, dus moeten miljarden neuronen tegelijk werken. In deze les zie je wat één zo'n stap van een neuron is: een spike.",
            "faster": "Een chip schakelt ongeveer een miljard keer per seconde, en een neuron vuurt hooguit ongeveer 1000 keer: de chip is veel sneller. Wat volgt hieruit voor een brein dat toch in een paar honderd milliseconden reageert? Zie [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl).",
            "behavior": "Dat is het programma van het behaviorisme, en de cognitieve revolutie liet dit programma achter zich. Wat concludeerde Feldman over het aantal stappen na elkaar? Zie [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl).",
            "billion": "Neuronen vuren hooguit ongeveer 1000 keer per seconde; een chip schakelt ongeveer een miljard keer. Wat volgt uit een stap van een paar milliseconden? Zie [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl).",
        },
    )
    quick_steps
    return (quick_steps,)


@app.cell(hide_code=True)
def quick_check_fires():
    quick_fires = L.choice(
        "quick-fires",
        question="Een neuron in een neural network heeft de weights 2 en −1, de bias term −0,5 en een stap als activation function: 1 als z boven 0 ligt, anders 0. Wat geeft het neuron voor de inputs 1 en 1?",
        options={
            "zero": "0, want z ligt onder 0",
            "half": "0,5",
            "right": "1, want z is 0,5",
            "two": "2, de inputs keer de weights opgeteld, zonder de bias term",
        },
        correct="right",
        why={
            "right": "Goed: z is 2 − 1 − 0,5 = 0,5, boven 0, dus vuurt het neuron. In deze les leer je de cel in de hersenen kennen waarnaar zo'n neuron genoemd is.",
            "zero": "z is 2 keer 1, plus −1 keer 1, plus −0,5: dat geeft 0,5, boven 0. Wat geeft de stap dan? Zie [Een neuron](/course/open/nn-neuron?lang=nl).",
            "half": "0,5 is z zelf, nog zonder de activation function, en de stap maakt van z een 1 of een 0. Welke van de twee? Zie [Een neuron](/course/open/nn-neuron?lang=nl).",
            "two": "De bias term telt ook mee: z is 2 − 1 − 0,5, en de stap maakt van z een 1 of een 0. Welke van de twee? Zie [Een neuron](/course/open/nn-neuron?lang=nl).",
        },
    )
    quick_fires
    return (quick_fires,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De neural networks van deze course zijn genoemd naar cellen in je hoofd. Een neuron in een neural network weegt de inputs en vuurt als het totaal boven een grens komt, een idee uit echte neuronen. Maar een echt neuron werkt in de tijd: het telt kleine signalen op, milliseconde na milliseconde, raakt er weer een deel van kwijt, en vuurt korte spikes, allemaal even hoog. In deze les zie je de onderdelen van een neuron, wat een spike is, hoe synapsen signalen doorgeven, en hoe zo'n 86 miljard neuronen gebieden vormen in de hersenen. Met Python schrijf je een neuron dat optelt, lekt en vuurt, en tel je hoe vaak het vuurt bij een zwakke en bij een sterke input.

    **Een voorbeeld uit het dagelijks leven.** Giet water in een emmer met een klein gat in de bodem. Giet je langzaam, dan stopt het water met stijgen op een hoogte waar er evenveel uitlekt als er binnenkomt: de emmer raakt nooit vol. Giet je sneller, dan loopt de emmer tot de rand vol. Een neuron is zo'n emmer, een emmer die in één keer leegloopt zodra de emmer vol is. Hoe vaak gebeurt dat, bij langzaam en bij snel gieten?
    """)
    return


@app.cell(hide_code=True)
def predict_leak():
    guess_leak = L.guess(
        "leak",
        question="Een neuron krijgt elke milliseconde dezelfde zwakke input, veel te zwak om in één milliseconde de grens te halen. Vuurt het neuron vroeg of laat? Antwoord voordat je verder leest.",
        options={
            "sum": "Ja: de inputs tellen op, dus vuurt het vroeg of laat",
            "once": "Ja, meteen, want elke input geeft een kleine spike",
            "right": "Niet als de input te zwak is",
            "fixed": "Ja, na een vast aantal milliseconden, voor elke input even veel, zwak of sterk",
        },
        reveal="**Niet als de input te zwak is.** Een neuron lekt. Louis Lapicque maakte in 1907 een model waarin het membraan een elektrische schakeling is van een condensator met een weerstand ernaast; door de weerstand sijpelt lading weg. Hoe hoger de spanning, hoe sneller de lading wegsijpelt, dus stopt de spanning bij een zwakke input met stijgen op een hoogte waar er evenveel wegsijpelt als er binnenkomt. Het neuron vuurt nooit bij een stroom onder de kleinste aanhoudende stroom die een actiepotentiaal kan opwekken, zoals lesmateriaal over het model deze grens noemt.",
    )
    guess_leak
    return (guess_leak,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Losse cellen.** Hersenen bestaan uit cellen, net als de rest van het lichaam. Volgens een geschiedenis van de synaps (2022) stelde Santiago Ramón y Cajal dat het zenuwstelsel niet één doorlopend geheel is, maar bestaat uit heel veel losse zenuwcellen: neuronen. In 1906 deelde Cajal de Nobelprijs voor Fysiologie of Geneeskunde met Camillo Golgi. Een **biologisch neuron** is een zenuwcel in hersenen of lichaam: de cel verzamelt signalen op de dendrieten, telt de signalen op in het cellichaam, en stuurt een spike over het axon naar andere cellen zodra de spanning een grens bereikt. Een open leerboek neurobiologie van de Universiteit van Oregon beschrijft de onderdelen zo: de dendrieten zijn het belangrijkste doel van binnenkomende signalen van andere cellen; het cellichaam beslist of een signaal wordt doorgegeven aan de volgende cel; en het axon is de belangrijkste uitgang van het neuron.

        **Een spike.** In rust staat er over het membraan van een neuron een spanning van ongeveer −70 millivolt (mV): de binnenkant van de cel is negatiever dan de buitenkant. Signalen van andere cellen duwen deze spanning omhoog of omlaag. Bereikt de spanning de grens, volgens de Engelstalige Wikipedia meestal tussen −50 en −55 mV, dan vuurt het neuron. Een **actiepotentiaal** is de korte elektrische puls die een neuron afvuurt zodra de spanning een grens bereikt: de spanning schiet omhoog tot ongeveer +30 millivolt en zakt weer terug, altijd tot dezelfde hoogte, wat de input ook is; ook spike genoemd. De spike begint bij de axonheuvel, waar het axon het cellichaam verlaat, en loopt dan over het axon. Na een spike heeft een neuron rust nodig: volgens Kenhub duren de refractaire perioden samen ongeveer 1 tot 2 milliseconden in neuronen, dus vuurt een neuron hooguit ongeveer 1000 keer per seconde.

        **Alles of niets.** Een sterkere input maakt een spike niet hoger. De alles-of-nietswet werd voor het eerst vastgesteld door Henry Pickering Bowditch in 1871, bij de hartspier, en zegt het duidelijk: wordt de prikkel sterker of langer, dan blijft de hoogte van de impuls gelijk. Wel verandert hoe vaak een neuron vuurt. De fysioloog Edgar Adrian ontdekte dat een zenuwvezel informatie doorgeeft via de frequentie van de impulsen: een zwakke input geeft weinig spikes, een sterke input veel. In Oefening 2 tel je de spikes.

        **Lek en grens.** In 1907 modelleerde Louis Lapicque een neuron als een elektrische schakeling van een condensator met een weerstand ernaast. De condensator telt de input op, door de weerstand sijpelt lading weg, en bij de grens wordt er volgens L. F. Abbott (1999) een actiepotentiaal opgewekt, ontlaadt de condensator, en wordt de membraanspanning teruggezet. Het model leidde tot het integrate-and-fire model, een neuronmodel dat volgens Abbott nog steeds veel gebruikt wordt. In deze les bouw je het model in stappen van één milliseconde: het neuron houdt een deel van de spanning over, de input komt erbij, en bij de grens vuurt het neuron en begint het opnieuw vanuit de rust. In Oefening 1 schrijf je het lek.

        **Synapsen.** Een neuron geeft het signaal door bij een **synaps**: het contactpunt waar een neuron een signaal doorgeeft aan het volgende, meestal met chemische boodschappers; de sterkte ervan kan veranderen, en zulke veranderingen gelden als de basis van leren. Volgens de Engelstalige Wikipedia introduceerde de Engelse neurofysioloog Charles Sherrington het woord in 1897, en het woord verscheen voor het eerst in de zevende druk van het *Textbook of Physiology* van Michael Foster. Bij een chemische synaps laat het uiteinde van het axon neurotransmitters los, en deze stoffen bereiken de volgende cel; bij een elektrische synaps zijn de twee cellen direct verbonden, via piepkleine kanaaltjes, gap junctions genoemd. Sommige synapsen duwen de spanning van het volgende neuron omhoog; remmende synapsen duwen de spanning omlaag, en maken een spike minder waarschijnlijk. En een sterke synaps geeft meer door dan een zwakke.

        **Miljarden, in gebieden.** Vaak lees je dat een brein 100 miljard neuronen heeft. In 2009 telden Azevedo en collega's de cellen van menselijke hersenen met een methode met de naam isotrope fractionator, en vonden gemiddeld 86,1 miljard neuronen, met een marge van 8,1 miljard, en ongeveer evenveel andere cellen, ondanks het veel geciteerde getal van 100 miljard neuronen en tien keer zoveel gliacellen. De synapsen tussen al deze neuronen zijn er misschien 100 biljoen; de schattingen lopen uiteen, tot een paar honderd biljoen. Neuronen vormen gebieden. In 1909 publiceerde Korbinian Brodmann een kaart van de hersenschors met 52 gebieden; Brodmann onderscheidde de gebieden naar hoe de cellen er onder de microscoop uitzien en liggen. Veel van deze gebieden, alleen afgebakend op de bouw van de neuronen, zijn sindsdien nauw in verband gebracht met verschillende functies van de hersenschors: gebied 4 is de primaire motorische schors, voor het aansturen van bewegingen; gebied 17 is het eerste gebied voor zien, waar de signalen van de ogen de hersenschors bereiken; en de gebieden 44 en 45 vormen het gebied van Broca, met een rol bij spraak. De grenzen zijn ruw: in een afzonderlijk brein zijn de grenzen alleen onder de microscoop te vinden, dus plaatst een hersenscan activiteit slechts bij benadering in een gebied.

        **En AI?** Het neuron uit [Een neuron](/course/open/nn-neuron?lang=nl) leent drie dingen van deze cel: inputs die meer of minder meetellen, zoals synapsen sterker of zwakker zijn; een totaal; en een grens waarboven het neuron vuurt. De tijd laat het weg: het geeft in één keer één getal, zonder spikes, zonder lek en zonder rust. En de hersenen doen dit allemaal op ongeveer 20 watt, zoals je zag in [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl).

        De afbeelding laat de drie ideeën naast elkaar zien:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Links: een neuron, met de dendrieten, het cellichaam, het axon en de synapsen aan het eind; het signaal gaat van links naar rechts. Midden: de spanning van één spike, van rust op −70 mV voorbij de grens op −55 mV omhoog tot ongeveer +30 mV, even onder de rust, en weer terug, binnen een paar milliseconden. Rechts: een zwakke en een sterke input geven spikes van dezelfde hoogte, en de sterke input geeft er meer.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **biologisch neuron** | bie-jo-LOO-gies NUI-ron | een zenuwcel in hersenen of lichaam: de cel verzamelt signalen op de dendrieten, telt de signalen op in het cellichaam, en stuurt een spike over het axon naar andere cellen zodra de spanning een grens bereikt | `count_spikes(current)` |
        | **synaps** | sie-NAPS | het contactpunt waar een neuron een signaal doorgeeft aan het volgende, meestal met chemische boodschappers; de sterkte ervan kan veranderen, en zulke veranderingen gelden als de basis van leren | `current` |
        | **actiepotentiaal** | AK-sie-po-ten-SJAAL | de korte elektrische puls die een neuron afvuurt zodra de spanning een grens bereikt: de spanning schiet omhoog tot ongeveer +30 millivolt en zakt weer terug, altijd tot dezelfde hoogte, wat de input ook is; ook spike genoemd | `spikes = spikes + 1` |
        """),
        L.watch_out("Het neuron in de oefeningen is verzonnen en veel eenvoudiger dan een echt neuron: de spanning lekt veel sneller weg, een spike kost geen tijd, en na een spike is er geen rust nodig, dus vuurt het neuron bij een sterke input elke milliseconde."),
        L.watch_out("Een neuron in een neural network is slechts losjes gebaseerd op een biologisch neuron: het geeft in één keer één getal, zonder spikes, lek of tijd."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Eén milliseconde van het neuron van de course, met de spanning in millivolt boven de rust:

    1. Lek: houd het deel 0,75 van de spanning over; de rest sijpelt weg.
    2. Tel de input van deze milliseconde erbij op.
    3. Heeft de spanning de grens van 15 millivolt boven de rust bereikt, ongeveer −55 mV, tel dan een spike en begin opnieuw vanuit de rust, 0.
    4. Ga door met de volgende milliseconde.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Alleen stap 1, voor een spanning van 12 millivolt boven de rust en helemaal geen input: vier milliseconden lekken. Voer de cel uit.
    """)
    return


@app.cell
def example_leak():
    voltage = 12
    for millisecond in range(4):
        voltage = voltage * 0.75
        print(millisecond + 1, voltage)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De spanning zakt van 12 naar 9, 6,75, ongeveer 5,06 en ongeveer 3,80 millivolt boven de rust. Elke milliseconde lekt er een kwart weg, en een kwart van een lagere spanning is minder, dus zakt de spanning steeds langzamer terug naar de rust. In Oefening 1 schrijf je dit lek voor elk deel en tel je de input erbij op; in Oefening 2 voeg je de grens toe.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén milliseconde

        `update(voltage, current, keep)` krijgt de spanning nu, `voltage`, in millivolt boven de rust; de input van deze milliseconde, `current`, ook in millivolt; en `keep`, het deel van de spanning dat na één milliseconde blijft. Het neuron van deze les houdt 0,75, de waarde van `KEEP`, en het vak kent deze naam; andere neuronen lekken sneller of langzamer. De regel `voltage = ...` hoort te geven wat er na één milliseconde lekken van de spanning over is, en `return voltage + current` telt de input erbij op. Vervang de `...`.

        De check roept `update(0, 4, 0.75)` aan, wat `4.0` moet geven: in rust lekt er niets weg, en de input komt erbij. Daarna `update(8, 4, 0.75)`, wat `10.0` moet geven, en `update(12, 0, 0.75)`, wat `9.0` moet geven, net als in het uitgewerkte voorbeeld. Daarna andere spanningen, inputs en delen.
        """),
        L.task("Schrijf de spanning die na één milliseconde lekken over is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_update():
    box_update = L.code_box("update", lines=4)
    box_update
    return (box_update,)


@app.cell(hide_code=True)
def check_update(box_update):
    result_update = L.check("update", box_update.value)
    result_update
    return (result_update,)


@app.cell(hide_code=True)
def hints_update():
    L.hints(
        "update",
        [
            "`voltage` is de spanning nu, en `keep` het deel ervan dat blijft. `*` vermenigvuldigt twee getallen, en het deel 0,75 van 8 is 8 keer 0,75: de regel hoort het deel `keep` van `voltage` te geven.",
            "Reken na met `update(8, 4, 0.75)`: driekwart van 8 millivolt is 6, en de input van 4 komt erbij, dus verwacht de check `10.0`.",
            "`    voltage = ___`",
        ],
        why="`voltage * keep` is de spanning die over is: een deel, dus raakt een hoge spanning meer millivolt kwijt dan een lage, en zakt de spanning steeds langzamer terug naar de rust. Zo werkt het lek in het model van Lapicque.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_spikes():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Tel de spikes

        `count_spikes(current)` laat het neuron van de course 100 milliseconden lopen met elke milliseconde dezelfde input, `current`, en telt de spikes. `voltage` begint in rust, op 0, en `spikes` op 0. De loop `for millisecond in range(MS)` gaat door de milliseconden, want `MS` is 100, en elke keer geeft `update(voltage, current, KEEP)` de nieuwe spanning: de eigen `update` van de course uit Oefening 1, met `KEEP`; het vak kent beide namen. Is de test waar, dan telt `spikes = spikes + 1` een spike, en begint `voltage = 0` opnieuw vanuit de rust. `THRESHOLD` is de grens, 15 millivolt boven de rust. Vervang de `...` door de test voor een spike: het neuron vuurt zodra de spanning de grens bereikt.

        De check roept `count_spikes(3)` aan, wat `0` moet geven: de spanning stopt met stijgen bij 12, onder de grens. Daarna `count_spikes(5)`, wat `20` moet geven, een spike per 5 milliseconden, en `count_spikes(20)`, wat `100` moet geven, een spike per milliseconde. Daarna andere inputs.
        """),
        L.task("Schrijf de test voor een spike."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spikes():
    box_spikes = L.code_box("spikes", lines=10)
    box_spikes
    return (box_spikes,)


@app.cell(hide_code=True)
def check_spikes(box_spikes):
    result_spikes = L.check("spikes", box_spikes.value)
    result_spikes
    return (result_spikes,)


@app.cell(hide_code=True)
def hints_spikes():
    L.hints(
        "spikes",
        [
            "`voltage` is de spanning na deze milliseconde, en `THRESHOLD` de grens. `>=` vraagt of een getal minstens zo groot is als een ander: de test is of `voltage` de waarde `THRESHOLD` heeft bereikt, een spanning van precies 15 meegeteld.",
            "Reken na met `count_spikes(5)`: de spanning gaat 5, 8,75, ongeveer 11,56, ongeveer 13,67 en ongeveer 15,25, dus geeft de vijfde milliseconde de eerste spike en een nieuw begin; dat gebeurt 20 keer in 100 milliseconden. De check verwacht `20`.",
            "`        if ___:`",
        ],
        why="`voltage >= THRESHOLD` is waar vanaf het moment dat de spanning de grens bereikt: het neuron vuurt en begint opnieuw vanuit de rust, en een sterkere input is er eerder, dus vuurt het neuron vaker.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een sterkere input

    Gebruik wat je weet over spikes.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Een neuron krijgt een steeds sterkere input, van veel synapsen tegelijk. Wat gebeurt er met de spikes die het neuron over het axon stuurt?",
        options={
            "higher": "De spikes worden hoger, net als de input",
            "right": "De spikes komen vaker, en elke spike is even hoog als eerst",
            "same": "Er verandert niets: een neuron vuurt in één vast tempo",
            "steady": "De spikes smelten samen tot één lange, gelijkmatige spanning in plaats van losse spikes",
        },
        correct="right",
        why={
            "right": "Goed: elke spike is alles of niets, dus zit de sterkte van de input in hoe vaak het neuron vuurt, tot aan de rust die het neuron na elke spike nodig heeft. Wat zou een neuron in een neural network in plaats daarvan geven?",
            "higher": "Volgens de alles-of-nietswet blijft een spike even hoog, hoe sterk de input ook is. Wat verandert er dan wel?",
            "same": "In je `count_spikes` gaf een sterkere input meer spikes, en Adrian vond hetzelfde in echte zenuwvezels. Wat verandert er dan?",
            "steady": "Na elke spike heeft een neuron een rust van een milliseconde of twee nodig, dus blijven de spikes los, zelfs bij de sterkste input. Wat verandert er dan?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl) vergeleek je een brein met een computer: ongeveer 86 miljard neuronen die hooguit ongeveer 1000 keer per seconde vuren. Hier zag je waar deze grens vandaan komt: een spike, en een rust van een milliseconde of twee erna. In [Een neuron](/course/open/nn-neuron?lang=nl) woog een neuron de inputs en vuurde het met een stap, in één keer; een biologisch neuron telt de inputs op in de tijd, lekt, en vuurt spikes. In *Het eerste logische neuron en hebbiaans leren* zie je hoe McCulloch en Pitts van zo'n cel logica maakten, en hoe Hebb dacht dat synapsen leren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_spikes, result_update):
    L.wrap_up(result_update, result_spikes, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
