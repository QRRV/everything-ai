# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-first-neurons. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-first-neurons", "nl")
    C = L.checks   # fires and train, the made-up cells, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Neuronen, synapsen en hersengebieden](/course/open/neuro-neurons?lang=nl) en [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_weak():
    quick_weak = L.choice(
        "quick-weak",
        question="In het neuron van de course lekt de spanning elke milliseconde een beetje weg. Wat gebeurt er als de input te zwak blijft?",
        options={
            "later": "De spanning telt op tot het neuron vuurt, alleen later",
            "right": "De spanning stopt met stijgen onder de grens, dus vuurt het neuron nooit",
            "small": "Het neuron vuurt kleinere spikes, zo hoog als de input",
            "rest": "Het neuron vuurt één keer, en heeft dan een rust van een paar seconden nodig voordat er weer input binnen kan komen",
        },
        correct="right",
        why={
            "right": "Goed: het lek haalt evenveel weg als er binnenkomt, dus blijft de spanning onder de grens hangen. In deze les maak je kennis met een neuron zonder lek: het telt alleen welke inputs aanstaan.",
            "later": "Dat geldt voor een neuron zonder lek. Met een lek stopt de spanning met stijgen waar er evenveel wegsijpelt als er binnenkomt. Waar stopt de spanning bij een zwakke input? Zie [Neuronen, synapsen en hersengebieden](/course/open/neuro-neurons?lang=nl).",
            "small": "Een spike is alles of niets: altijd even hoog. Wat gebeurt er met een spanning die de grens nooit bereikt? Zie [Neuronen, synapsen en hersengebieden](/course/open/neuro-neurons?lang=nl).",
            "rest": "De rust na een spike duurt een milliseconde of twee, geen seconden, en een zwakke input geeft helemaal geen spike. Waarom niet? Zie [Neuronen, synapsen en hersengebieden](/course/open/neuro-neurons?lang=nl).",
        },
    )
    quick_weak
    return (quick_weak,)


@app.cell(hide_code=True)
def quick_check_store():
    quick_store = L.choice(
        "quick-store",
        question="Een Hopfield network slaat het patroon `[1, -1, 1]` op. Welke weight krijgt de verbinding tussen het eerste en het tweede neuron?",
        options={
            "right": "−1, want de twee neuronen verschillen in het patroon",
            "one": "1, want elke verbinding die een patroon opslaat krijgt de weight 1",
            "zero": "0, want een neuron is niet met zichzelf verbonden",
            "sum": "1, de drie waarden van het patroon opgeteld, 1 − 1 + 1, want het netwerk telt alles bij elkaar op",
        },
        correct="right",
        why={
            "right": "Goed: 1 keer −1 geeft −1, de weight van twee neuronen die verschillen. In deze les zie je het idee achter zo'n regel, van Donald Hebb.",
            "one": "Alleen neuronen die het eens zijn krijgen 1, en hier is het eerste neuron 1 en het tweede −1. Welke weight krijgen twee neuronen die verschillen? Zie [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl).",
            "zero": "De weight 0 hoort bij een neuron en zichzelf, en hier gaat het om twee verschillende neuronen. Welke weight krijgen deze twee? Zie [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl).",
            "sum": "De weight van één verbinding komt van de twee neuronen aan de uiteinden, niet van het hele patroon. Wat geven 1 en −1? Zie [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl).",
        },
    )
    quick_store
    return (quick_store,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een echt neuron lekt, telt op en vuurt spikes in de tijd. Warren McCulloch en Walter Pitts lieten in 1943 bijna alles daarvan weg, om te kunnen redeneren over wat netwerken van neuronen kunnen: het neuron van McCulloch en Pitts staat aan of uit, en vuurt als genoeg inputs aanstaan. Zo werd een brein een netwerk van logica. Leren konden deze netwerken niet. Zes jaar later stelde Donald Hebb voor hoe leren zou kunnen werken: een synaps wordt sterker als de cellen aan beide kanten samen vuren. Je bouwt in deze les het neuron van McCulloch en Pitts in Python, je laat het EN, OF en NIET uitrekenen, en je laat een weight groeien met de regel van Hebb.

    **Een voorbeeld uit het dagelijks leven.** Een paadje over een grasveld. Niemand plant het: elke keer dat iemand dezelfde lijn loopt, wordt het gras daar wat verder platgedrukt, het paadje wordt makkelijker te volgen, en dus wordt het nog vaker gebruikt. Hebb dacht dat synapsen op een vergelijkbare manier werken: hoe vaker een verbinding gebruikt wordt, hoe sterker de verbinding wordt. Wat zou zo'n paadje tegenhouden om steeds breder te worden?
    """)
    return


@app.cell(hide_code=True)
def predict_logic():
    guess_logic = L.guess(
        "logic",
        question="McCulloch en Pitts hadden alleen eenheden die aan of uit staan, elk met een vaste grens. Kan een netwerk van zulke eenheden een formule als \"a en niet b, of c\" uitrekenen? Antwoord voordat je verder leest.",
        options={
            "no": "Nee: voor logica is een echte computer met een geheugen nodig",
            "right": "Ja: EN, OF en NIET kosten elk één eenheid, en eenheden kun je aan elkaar koppelen",
            "learn": "Pas nadat het netwerk de formule uit veel voorbeelden heeft geleerd",
            "two": "Alleen formules met twee inputs, want één eenheid vergelijkt twee getallen, en deze formule heeft drie inputs",
        },
        reveal="**Ja.** Volgens de paper van McCulloch en Pitts kun je neurale gebeurtenissen en de verbanden ertussen behandelen met propositielogica, en kun je voor elke logische formule die aan bepaalde voorwaarden voldoet een net vinden dat zich gedraagt zoals de formule beschrijft. Een eenheid met de grens 2 en twee inputs is een EN, met de grens 1 een OF, en een remmende input geeft een NIET. Koppel de eenheden, en \"a en niet b, of c\" kost twee eenheden: één voor a en niet b, en één voor de OF met c.",
    )
    guess_logic
    return (guess_logic,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee auteurs.** Warren McCulloch (1898–1969) was volgens een cursushoofdstuk over het neuron van de twee een arts en neurofysioloog, opgeleid aan Yale; Walter Pitts (1923–1969) een logicus en autodidact, nog een tiener. Volgens de Engelstalige Wikipedia was Pitts op 15-jarige leeftijd van huis weggelopen, in Detroit. In 1943 publiceerden de twee *A logical calculus of the ideas immanent in nervous activity* in het Bulletin of Mathematical Biophysics.

        **Een logisch neuron.** De paper begint met vijf aannames over neuronen. De eerste: de activiteit van een neuron is een alles-of-nietsproces. De tweede: binnen de periode van latente optelling, een venster van minder dan een kwart milliseconde, moet een vast aantal synapsen geprikkeld worden. En de vierde: de activiteit van elke remmende synaps verhindert op dat moment volledig dat het neuron geprikkeld wordt. Een **McCulloch-Pitts-neuron** is een model van een neuron uit 1943 met inputs die aan of uit staan: het vuurt als genoeg prikkelende inputs aanstaan en geen enkele remmende input, en netwerken van zulke eenheden kunnen logische formules uitrekenen. Elke input die aanstaat telt voor 1, en één enkele remmende input die aanstaat houdt het neuron tegen, hoeveel andere inputs er ook aanstaan. In Oefening 1 schrijf je dit neuron.

        **Logica uit neuronen.** Met de grens 2 en twee inputs vuurt het neuron alleen als beide aanstaan: EN. Met de grens 1 is één input genoeg: OF. Met de grens 0 vuurt het neuron vanzelf, behalve als de remmende input aanstaat: NIET. De paper gaat verder: een net met een band kan niets uitrekenen wat een Turingmachine niet kan, en elk getal van een Turingmachine kan zo'n net ook uitrekenen. Leren doen de netten niet: de structuur van het net verandert niet met de tijd.

        **De regel van Hebb.** In 1949 publiceerde de Canadese psycholoog Donald Hebb *The Organization of Behavior*, met een voorstel over leren. Vrij vertaald: ligt een axon van cel A dicht genoeg bij cel B om cel B te prikkelen, en doet het herhaaldelijk of aanhoudend mee aan het vuren van cel B: dan vindt er in een van beide cellen of in allebei een groeiproces of een verandering in de stofwisseling plaats, zodat A beter wordt in het laten vuren van B. Dat heet **hebbiaans leren**: de leerregel dat een verbinding tussen twee neuronen sterker wordt als beide neuronen tegelijk actief zijn; de regel heeft geen leraar nodig, alleen de activiteit aan beide kanten van de verbinding. De korte versie "cells that fire together wire together" is niet van Hebb: de zin verscheen in 1992, in een stuk van Carla Shatz in Scientific American, en Löwel en Singer schreven datzelfde jaar in Science, in het Engels, dat neuronen zich verbinden door samen te vuren. Als formule is de groei van een weight een rate keer de activiteit van de zendende cel keer de activiteit van de ontvangende cel; dia's van een cursus aan het MIT schrijven "Δw = α x v". Het product wordt 0 zodra een van beide cellen stil is, en dan verandert er niets. In Oefening 2 schrijf je deze regel.

        **Bewijs, en een probleem.** Tientallen jaren lang was de regel van Hebb een voorstel. In 1973 lieten Bliss en Lømo zien dat de verbindingen van cellen in de hippocampus van een konijn sterker werden als de cellen herhaald geprikkeld werden; dit effect heet langetermijnpotentiëring. En de gewone regel heeft een probleem: de weights groeien alleen maar. De Engelstalige Wikipedia zegt het zo: met een positieve learning rate gaan de synaptische weights bij de regel van Hebb naar oneindig. In 1982 paste Erkki Oja de regel aan, met een vermenigvuldigende normalisatie, zodat de weights binnen de perken blijven; met de regel van Oja leert één neuron de richting waarin de inputs het meest variëren. In Oefening 3 zeg je wat er zonder zo'n aanpassing gebeurt.

        **En AI?** Het neuron uit *Een neuron* is een McCulloch-Pitts-neuron met twee veranderingen: weights, zodat sommige inputs zwaarder meetellen dan andere, en een bias term in plaats van de vaste grens. Met weights die veranderen hoeft niemand meer elke verbinding van een netwerk met de hand in te stellen. De meeste neural networks leren tegenwoordig van voorbeelden met het goede antwoord, niet met de regel van Hebb, zoals latere lessen laten zien.

        De afbeelding laat de drie ideeën naast elkaar zien:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Links: een logisch neuron, met twee inputs, a en b, en een remmende input, stop, met een kort streepje aan het eind; het neuron vuurt als minstens 2 inputs aanstaan en stop uit staat. Midden: de tabel van alle vier paren van a en b: met de grens 2 is het neuron een EN, met de grens 1 een OF. Rechts: cel A en cel B vuren op dezelfde momenten, en de verbinding van A naar B groeit van dun naar dik.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **McCulloch-Pitts-neuron** | me-KUL-lok-PITS-nui-ron | een model van een neuron uit 1943 met inputs die aan of uit staan: het vuurt als genoeg prikkelende inputs aanstaan en geen enkele remmende input, en netwerken van zulke eenheden kunnen logische formules uitrekenen | `fires(excite, inhibit, threshold)` |
        | **hebbiaans leren** | heb-bie-JAANS LEE-ren | de leerregel dat een verbinding tussen twee neuronen sterker wordt als beide neuronen tegelijk actief zijn; de regel heeft geen leraar nodig, alleen de activiteit aan beide kanten van de verbinding | `train(pairs, weight, rate)` |
        """),
        L.watch_out("Het neuron van McCulloch en Pitts is een model van logica, niet van een echte cel: het lek, de timing van spikes en synapsen van verschillende sterkte laat het model weg."),
        L.watch_out("De cellen in Oefening 2 zijn verzonnen, en met de gewone regel van Hebb groeit een weight alleen maar: niets in de regel maakt een weight kleiner."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een neuron van McCulloch en Pitts, op één moment:

    1. Staat er een remmende input aan, dan blijft het neuron stil: 0.
    2. Anders: tel de prikkelende inputs die aanstaan.
    3. Haalt dit aantal de grens, dan vuurt het neuron: 1. Zo niet, dan 0.

    En de regel van Hebb, op één moment: de weight groeit met de rate keer de activiteit van de zendende cel keer de activiteit van de ontvangende cel.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 3 voor twee prikkelende inputs, a en b, en de grens 2: alle vier paren. Voer de cel uit.
    """)
    return


@app.cell
def example_gate():
    for a in [0, 1]:
        for b in [0, 1]:
            print(a, b, a + b >= 2)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Alleen het paar 1 en 1 haalt de grens, dus is het neuron een EN. Met `a + b >= 1` zouden drie paren de grens halen: een OF. In Oefening 1 schrijf je de test voor elke lijst inputs en elke grens, na de stop van stap 1; in Oefening 2 laat je een weight leren.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fires():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een logisch neuron

        `fires(excite, inhibit, threshold)` krijgt twee lijsten inputs, elke input 0 of 1: `excite`, de prikkelende inputs, en `inhibit`, de remmende; en `threshold`, hoeveel prikkelende inputs moeten aanstaan. De eerste test `if 1 in inhibit` geeft 0 terug zodra er één remmende input aanstaat. Daarna hoort het neuron 1 terug te geven als minstens `threshold` van de inputs in `excite` aanstaan, en anders 0. Vervang de `...` door deze test.

        De check roept `fires([1, 1], [], 2)` aan, wat `1` moet geven: beide inputs staan aan, dus is dit een EN. Daarna `fires([1, 0], [], 2)`, wat `0` moet geven, en `fires([1, 0], [0], 1)`, wat `1` moet geven, want de remmende input staat uit. Daarna andere inputs en grenzen.
        """),
        L.task("Schrijf de test voor vuren."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fires():
    box_fires = L.code_box("fires", lines=7)
    box_fires
    return (box_fires,)


@app.cell(hide_code=True)
def check_fires(box_fires):
    result_fires = L.check("fires", box_fires.value)
    result_fires
    return (result_fires,)


@app.cell(hide_code=True)
def hints_fires():
    L.hints(
        "fires",
        [
            "`excite` is een lijst met nullen en enen, en `threshold` een geheel getal. `sum` telt de getallen in een lijst op, en telt zo de inputs die aanstaan; `>=` vraagt of een getal minstens zo groot is als een ander, de grens zelf meegeteld.",
            "Reken na met `fires([1, 0], [], 2)`: er staat één input aan, en de grens vraagt om twee, dus blijft het neuron stil en verwacht de check `0`.",
            "`    if ___:`",
        ],
        why="`sum(excite) >= threshold` is waar zodra er genoeg prikkelende inputs aanstaan, en de stop daarboven heeft al 0 teruggegeven als er een remmende input aanstaat. Met de grens 2 en twee inputs is dat een EN; met de grens 1 een OF.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_train():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Samen vuren, samen verbinden

        `train(pairs, weight, rate)` laat de weight van één synaps leren. `pairs` is een lijst momenten, elk een paar: `pre` is de activiteit van de zendende cel, en `post` de activiteit van de ontvangende cel, 0 voor stil en 1 voor vuren. `weight` is de weight bij het begin, en `rate` bepaalt hoeveel de weight op één moment kan groeien. De loop `for pre, post in pairs` gaat door de momenten, en de regel `weight = weight + ...` hoort de groei van één moment erbij op te tellen, volgens de regel van Hebb: `rate` keer de activiteit aan beide kanten. Vervang de `...`.

        De check roept `train([(1, 1), (1, 1), (1, 1)], 0, 0.5)` aan, wat `1.5` moet geven: drie momenten samen vuren. Daarna `train([(1, 0), (0, 1), (0, 1), (1, 1)], 0, 0.5)`, wat `0.5` moet geven, en `train([(0, 0), (1, 1)], 2, 0.5)`, wat `2.5` moet geven. Daarna andere momenten en waarden van `rate`, ook met cellen die op de helft vuren.
        """),
        L.task("Schrijf de groei van één moment."),
    ])
    return


@app.cell(hide_code=True)
def exercise_train():
    box_train = L.code_box("train", lines=5)
    box_train
    return (box_train,)


@app.cell(hide_code=True)
def check_train(box_train):
    result_train = L.check("train", box_train.value)
    result_train
    return (result_train,)


@app.cell(hide_code=True)
def hints_train():
    L.hints(
        "train",
        [
            "`pre` en `post` zijn de activiteit van de zendende en de ontvangende cel, en `rate` hoe snel de weight leert. `*` vermenigvuldigt, en een product is 0 zodra een van de getallen 0 is: de groei is `rate` keer beide activiteiten, bovenop `weight`.",
            "Reken na met `train([(1, 0), (0, 1), (0, 1), (1, 1)], 0, 0.5)`: alleen op het laatste moment vuren beide cellen, dus groeit de weight één keer, met 0,5, en verwacht de check `0.5`.",
            "`        weight = weight + ___`",
        ],
        why="`rate * pre * post` is 0, behalve als beide cellen actief zijn, en groeit mee met hoe sterk beide cellen vuren: de regel van Hebb als formule. Niets erin zegt of een output goed was, dus heeft de regel geen leraar nodig.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Duizend keer samen

    Gebruik wat je weet over de regel van Hebb.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Twee cellen vuren duizend keer samen, en de synaps ertussen leert met de gewone regel van Hebb, met een rate van 0,25. Wat gebeurt er met de weight?",
        options={
            "limit": "De weight groeit tot de grens van de ontvangende cel, en blijft vanaf dan op deze waarde, hoe vaak de twee cellen ook samen vuren",
            "back": "De weight groeit en krimpt om en om, dus blijft de weight rond 0,25",
            "right": "De weight groeit elke keer met 0,25, tot 250, en zou blijven groeien: de gewone regel heeft geen bovengrens",
            "teacher": "De weight groeit alleen op de momenten waarop een leraar de output goed rekent",
        },
        correct="right",
        why={
            "right": "Goed: duizend keer 0,25 is 250, en niets in de gewone regel houdt de groei tegen. De regel van Oja uit 1982 houdt de weights binnen de perken. Wat zou een echte synaps nodig hebben om binnen bereik te blijven?",
            "limit": "De gewone regel heeft geen grens: elk moment van samen vuren telt de rate keer 1 keer 1 erbij op. Waar eindigt de weight na duizend zulke momenten?",
            "back": "De regel telt alleen op en haalt er nooit iets af: het product is positief elke keer als beide cellen vuren. Waar eindigt de weight?",
            "teacher": "De regel van Hebb kijkt alleen naar de activiteit van de twee cellen, niet naar of een output goed was. Wat telt de regel erbij op als beide cellen vuren?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Neuronen, synapsen en hersengebieden](/course/open/neuro-neurons?lang=nl) lekte een neuron en vuurde het spikes in de tijd; McCulloch en Pitts hielden alleen aan en uit over, en vonden daarin logica. In [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl) sloeg je een patroon op met `pattern[i] * pattern[j]`: een weight die hoog is waar twee neuronen het eens zijn, een regel van dezelfde soort als de regel van Hebb. In *Wat AI van het brein leende* zie je welke andere ideeën AI van het brein overnam, en hoe het lenen nu ook de andere kant op gaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_fires, result_train):
    L.wrap_up(result_fires, result_train, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
