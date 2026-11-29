# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-connectionist-revival. Route: course/route/lessen/mens.yaml. Checks, de patronen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-connectionist-revival", "nl")
    C = L.checks   # de plus en het kruis, het eigen Hopfield network van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Drie korte vragen over [Expertsystemen en de bloeitijd van de jaren tachtig](/course/open/hist-expert-systems?lang=nl), [Backpropagation met de hand op een kleine graaf](/course/open/nn-backward-by-hand?lang=nl) en [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bottleneck():
    quick_bottleneck = L.choice(
        "quick-bottleneck",
        question="Expertsystemen zoals XCON gaven goed advies, en toch was de bloeitijd aan het eind van de jaren tachtig voorbij. Wat hield deze systemen het meest tegen?",
        options={
            "slow": "De computers van toen konden niet meer dan een paar regels doorlopen",
            "right": "De regels uit de hoofden van experts krijgen, en duizenden regels bijhouden",
            "learned": "De systemen leerden van voorbeelden, en elk vakgebied had er te weinig",
            "unused": "Geen enkel bedrijf zette ooit een expertsysteem aan het werk, dus stopte het geld al voordat er buiten een universiteit één was geprobeerd",
        },
        correct="right",
        why={
            "right": "Dat is de knowledge acquisition bottleneck: elke regel moest met de hand uit het hoofd van een mens komen. In deze les neemt AI de andere weg: netwerken die kennis uit voorbeelden halen, in de weights.",
            "slow": "XCON doorliep duizenden regels voor elke bestelling, en had in 1986 al 80.000 bestellingen afgehandeld. Waar kwam elk van deze regels vandaan? Zie [Expertsystemen en de bloeitijd van de jaren tachtig](/course/open/hist-expert-systems?lang=nl).",
            "learned": "Expertsystemen leerden niets van voorbeelden: mensen schreven elke regel. Wat kostte dat bij een vakgebied met duizenden regels? Zie [Expertsystemen en de bloeitijd van de jaren tachtig](/course/open/hist-expert-systems?lang=nl).",
            "unused": "XCON was vanaf 1980 bij DEC in gebruik en bespaarde het bedrijf miljoenen dollars per jaar. Wat maakte zulke systemen moeilijk te bouwen en bij te houden? Zie [Expertsystemen en de bloeitijd van de jaren tachtig](/course/open/hist-expert-systems?lang=nl).",
        },
    )
    quick_bottleneck
    return (quick_bottleneck,)


@app.cell(hide_code=True)
def quick_check_backward():
    quick_backward = L.choice(
        "quick-backward",
        question="In een backward pass is de helling na een node 3, en de local gradient tussen een waarde en deze node is 2. Wat is de helling van de waarde?",
        options={
            "add": "5: de helling erna plus de gradient",
            "right": "6: de helling erna keer de local gradient",
            "local": "2: alleen de local gradient telt, want de helling na de node hoort bij een waarde verderop in de graaf",
            "one": "1: de backward pass geeft elke waarde helling 1",
        },
        correct="right",
        why={
            "right": "De helling van een input is de helling erna keer de local gradient ertussen: 3 × 2 = 6. In deze les zie je hoe backpropagation in 1986 bekend werd, en waarom het nog tientallen jaren duurde voordat de methode won.",
            "add": "Langs één pijl vermenigvuldigt de backward pass; optellen hoort bij een waarde die in meer dan één node gaat. Wat is 3 keer 2? Zie [Backpropagation met de hand op een kleine graaf](/course/open/nn-backward-by-hand?lang=nl).",
            "local": "De helling na de node draagt alles tussen deze node en de loss. Wat doe je met deze helling en de local gradient? Zie [Backpropagation met de hand op een kleine graaf](/course/open/nn-backward-by-hand?lang=nl).",
            "one": "Alleen de loss begint met helling 1. Hoe krijg je de helling van een waarde één stap verder terug? Zie [Backpropagation met de hand op een kleine graaf](/course/open/nn-backward-by-hand?lang=nl).",
        },
    )
    quick_backward
    return (quick_backward,)


@app.cell(hide_code=True)
def quick_check_shape():
    quick_shape = L.choice(
        "quick-shape",
        question="Wat laat dit programma zien?\n\n```python\nimport numpy as np\n\nw = np.array([[0, 1], [1, 0], [-1, 1]])\nprint(w.shape, w.dtype)\n```",
        options={
            "swap": "`(2, 3) int64`: eerst de kolommen, dan de rijen",
            "float": "`(3, 2) float64`: een array bevat altijd floats",
            "right": "`(3, 2) int64`: drie rijen van twee hele getallen",
            "six": "`6 int64`: de shape is hoeveel getallen de array bevat, geteld over alle rijen samen",
        },
        correct="right",
        why={
            "right": "`.shape` geeft eerst de rijen, dan de kolommen: drie binnenste lijsten van twee getallen. Het zijn allemaal hele getallen, dus is de dtype `int64`. In deze les bevat een matrix de weights tussen elk paar neuronen.",
            "swap": "`.shape` telt eerst de binnenste lijsten. Hoeveel binnenste lijsten zijn er, en hoeveel getallen staan er in elke lijst? Zie [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).",
            "float": "Een array neemt het type dat de getallen delen, en één float maakt de hele array `float64`. Staat er een float tussen deze getallen? Zie [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).",
            "six": "`.shape` zegt hoeveel getallen er in elke richting zijn, niet in totaal. Hoeveel rijen en kolommen zijn er? Zie [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl).",
        },
    )
    quick_shape
    return (quick_shape,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Elk neural network in deze course, van je eerste neuron tot een language model, rust op ideeën die meer dan tien jaar uit de mode waren. Expertsystemen trokken het geld, en toch bleef een kleine groep werken aan netwerken die leren. In de jaren tachtig kwamen deze netwerken terug, en in 2024 gingen twee Nobelprijzen naar werk dat daaruit was gegroeid. In deze les bouw je het netwerk achter een van deze prijzen, en zie je hoe het onthoudt.

    **Een voorbeeld uit het dagelijks leven.** Je hoort de eerste noten van een liedje dat je kent, en de rest van de melodie komt vanzelf. Je geheugen zoekt het liedje niet op aan de hand van de titel: het werkt van een deel naar het geheel. Kan een netwerk van eenvoudige neuronen dat ook?
    """)
    return


@app.cell(hide_code=True)
def predict_plus():
    guess_plus = L.guess(
        "plus",
        question="Een netwerk van 25 neuronen heeft twee afbeeldingen opgeslagen, met één neuron per vakje van een rooster van 5 bij 5: een plus en een kruis. Je laat het netwerk beginnen bij een plus waarvan ook de vier hoeken aan staan, dus met een beetje van allebei. Waar komt het netwerk tot rust?",
        options={
            "cross": "In het kruis, want de hoeken horen bij het kruis",
            "mix": "In een mengsel van de twee, met de plus en de hoeken allebei",
            "right": "In de plus",
            "never": "Nergens: met twee opgeslagen afbeeldingen blijven de neuronen heen en weer schakelen, en komt het netwerk nooit tot rust",
        },
        reveal="**In de plus.** Het begin verschilt van de plus in 4 van de 25 vakjes, en van het kruis in 12. Elk neuron volgt de gewogen som van de andere, en de meeste andere neuronen passen bij de plus, dus gaan de hoeken uit. In oefening 2 schrijf je dit tot rust komen zelf, en de afbeelding laat zien waar je netwerk eindigt.",
    )
    guess_plus
    return (guess_plus,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Uit de mode.** Aan het eind van de jaren zestig waren neural networks uit de gratie geraakt: een netwerk met één layer, zoals het perceptron, kon sommige eenvoudige taken niet leren, en een goede manier om netwerken met meer layers te trainen was nauwelijks bekend. Het geld ging naar regels die met de hand waren geschreven, zoals je zag in [Expertsystemen en de bloeitijd van de jaren tachtig](/course/open/hist-expert-systems?lang=nl). Een kleine groep ging toch door. De opvatting van deze groep werd bekend als **connectionisme**: denken komt voort uit veel eenvoudige eenheden met gewogen verbindingen, en leren betekent de weights bijstellen, niet regels schrijven.

        **Het netwerk van Hopfield (1982).** In 1982 publiceerde de natuurkundige John Hopfield een netwerk waarin elk neuron met elk ander neuron verbonden is. Elk neuron staat aan (1) of uit (−1), en een afbeelding van 5 bij 5 wordt een lijst van 25 van deze waarden. Om een patroon op te slaan krijgt elke verbinding een weight: 1 als de twee neuronen het eens zijn in het patroon, en −1 als de twee verschillen. Om het patroon terug te halen begin je bij een beschadigd patroon, en zijn de neuronen om de beurt aan zet: elk neuron kijkt naar de gewogen som van de andere, gaat aan bij een uitkomst van 0 of meer, en uit bij een uitkomst onder 0. Ronde na ronde komt het netwerk tot rust in het opgeslagen patroon, zoals een bal naar de bodem van een dal rolt. Hopfield liet zien dat geen enkele omschakeling een getal uit de natuurkunde kan verhogen, de energie van het netwerk, dus komt het netwerk altijd tot rust. Zo'n netwerk heet een **Hopfield network**. Het geheugen werkt van een deel naar het geheel, maar het is klein: een netwerk van n neuronen bewaart maar ongeveer 0,14 n willekeurige patronen, en met meer lopen de herinneringen door elkaar.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **PDP en backpropagation (1986).** In 1986 verscheen werk van David Rumelhart, James McClelland en de PDP Research Group, een groep onderzoekers rond deze twee, onder de naam **parallel distributed processing**, kortweg PDP: de geest als veel eenvoudige eenheden die tegelijk werken, met de kennis verspreid over de verbindingen ertussen. In hetzelfde jaar lieten Rumelhart, Geoffrey Hinton en Ronald Williams in het tijdschrift Nature zien hoe backpropagation netwerken met hidden layers traint: de methode die je doorwerkte in [Backpropagation met de hand op een kleine graaf](/course/open/nn-backward-by-hand?lang=nl). De hidden neuronen gingen uit zichzelf staan voor belangrijke features van een taak, zonder dat iemand deze features koos. Anderen hadden de methode al eerder beschreven, zoals Paul Werbos in 1974, maar het werk van 1986 maakte de methode breed bekend en liet zien wat de methode kon.

        **De prijzen, tientallen jaren later.** De ideeën wonnen pas toen er genoeg data en rekenkracht was, en dat duurde tot ver na 2000. Voor 2018 kregen Yoshua Bengio, Geoffrey Hinton en Yann LeCun de Turing Award, de hoogste prijs in de informatica, voor de doorbraken waardoor deep neural networks een belangrijk onderdeel van de informatica werden. In 2024 ging de Nobelprijs voor de Natuurkunde naar John Hopfield en Geoffrey Hinton, voor fundamentele ontdekkingen en uitvindingen die machine learning met kunstmatige neural networks mogelijk maken: het netwerk van Hopfield, en het werk dat Hinton erop bouwde. In hetzelfde jaar ging de helft van de Nobelprijs voor de Scheikunde naar Demis Hassabis en John Jumper van Google DeepMind, voor het voorspellen van de vorm van eiwitten met een neural network, AlphaFold; de andere helft ging naar David Baker, voor het ontwerpen van nieuwe eiwitten met computers. De publicatie van Hopfield was toen 42 jaar oud.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **connectionisme** | kon-nek-sjo-NIS-me | de opvatting dat denken voortkomt uit lerende netwerken van eenvoudige eenheden met gewogen verbindingen, in plaats van uit regels | |
        | **Hopfield network** | HOP-field | een netwerk waarin elk neuron met elk ander neuron verbonden is; het slaat patronen op in de weights, en komt vanuit een beschadigd patroon tot rust in een opgeslagen patroon | `weights`, `settle` |
        | **parallel distributed processing** (PDP) | | de opvatting, en de naam van het werk uit 1986, dat de geest met veel eenvoudige eenheden tegelijk werkt, met de kennis verspreid over de verbindingen | |
        | `w[i, j] = x` | | zet `x` in rij `i`, kolom `j` van de array `w` | `w[0, 1] = 5` |
        """),
        L.watch_out("Een Hopfield network leert niet met gradient descent. De weights liggen in één keer vast door de patronen, en een patroon terughalen verandert welke neuronen aan staan, niet de weights."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een klein Hopfield network in NumPy:

    1. Schrijf elk patroon als een lijst van 1 (aan) en −1 (uit), één waarde per neuron: een afbeelding van 5 bij 5 wordt een lijst van 25.
    2. Sla een patroon op in een matrix van weights: de weight tussen twee verschillende neuronen is 1 als de twee het eens zijn in het patroon, en −1 als de twee verschillen. Tussen een neuron en zichzelf staat 0.
    3. Tel de matrices van de patronen op om meerdere patronen op te slaan.
    4. Haal een patroon terug door de neuronen één voor één langs te gaan: een neuron wordt 1 als de gewogen som van de andere 0 of meer is, en −1 als de gewogen som onder 0 ligt.
    5. Herhaal hele rondes, tot een ronde niets verandert: het netwerk is tot rust gekomen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een netwerk van drie neuronen heeft het patroon `[1, -1, 1]` opgeslagen. Neuron 0 en 2 zijn het eens, dus is de weight ertussen 1; neuron 1 verschilt van allebei, dus zijn de weights van neuron 1 −1. In de cel staan deze weights, met de hand getypt. Het begin is `[1, 1, 1]`, met neuron 1 fout, en neuron 1 krijgt één beurt. Voer de cel uit.
    """)
    return


@app.cell
def example_three():
    import numpy as np

    _w = np.array([[0, -1, 1], [-1, 0, -1], [1, -1, 0]])
    _state = [1, 1, 1]
    _total = np.dot(_w[1], _state)
    print(_total)
    if _total < 0:
        _state[1] = -1
    print(_state)
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De gewogen som van neuron 1 is −1 × 1 + 0 × 1 + −1 × 1 = −2, onder 0, dus gaat neuron 1 uit, en de stand is weer `[1, -1, 1]`: het opgeslagen patroon. De weight van neuron 1 naar zichzelf is 0, dus tellen alleen de andere neuronen. In oefening 1 laat je Python de weights van elk patroon uitrekenen; in oefening 2 krijgt elk neuron een beurt, ronde na ronde.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_weights():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een patroon opslaan

        `weights(pattern)` krijgt een patroon als een lijst van 1 en −1, één waarde per neuron, en geeft de weights terug waarmee het patroon wordt opgeslagen. Het vak begint met `import numpy as np`. Met `n = len(pattern)` neuronen is `w = np.zeros((n, n))` een matrix met nullen, met één rij en één kolom per neuron. De loops `for i in range(n):` en `for j in range(n):` gaan elk paar neuronen langs, en `if i != j:` slaat elk neuron met zichzelf over, dus blijft deze weight 0. Vervang de `...` door de weight tussen neuron `i` en neuron `j`: 1 als de waarden in `pattern` gelijk zijn, en −1 als de waarden verschillen.

        De check roept `weights([1, -1, 1])` aan, en dat moet de weights van het uitgewerkte voorbeeld geven: `[[0, -1, 1], [-1, 0, -1], [1, -1, 0]]`. Daarna andere patronen, van één neuron tot acht.
        """),
        L.task("Schrijf de weight tussen neuron `i` en neuron `j`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_weights():
    box_weights = L.code_box("weights", lines=11)
    box_weights
    return (box_weights,)


@app.cell(hide_code=True)
def check_weights(box_weights):
    result_weights = L.check("weights", box_weights.value)
    result_weights
    return (result_weights,)


@app.cell(hide_code=True)
def hints_weights():
    L.hints(
        "weights",
        [
            "`w[i, j]` is de weight tussen neuron `i` en neuron `j`, en `pattern[i]` en `pattern[j]` zijn de waarden van deze twee neuronen, 1 of −1. De weight moet 1 zijn als de twee waarden gelijk zijn, en −1 als de waarden verschillen.",
            "Probeer de vier paren: 1 en 1, −1 en −1, 1 en −1, −1 en 1. Welke berekening geeft 1 voor de eerste twee paren, en −1 voor de andere twee?",
            "`                w[i, j] = ___`",
        ],
        why="`w[i, j] = pattern[i] * pattern[j]` geeft 1 × 1 = 1 en −1 × −1 = 1 voor twee neuronen die het eens zijn, en 1 × −1 = −1 voor twee neuronen die verschillen. Het netwerk van Hopfield uit 1982 slaat een patroon op met dezelfde regel.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_settle():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Tot rust komen

        `settle(patterns, state)` laat het netwerk tot rust komen vanaf `state`, met elk patroon uit `patterns` opgeslagen. Net als het vak van oefening 1 begint het met `import numpy as np`. Eerst slaat de functie de patronen op: met `n = len(state)` begint `w` als `np.zeros((n, n))`, en `w = w + weights(pattern)` telt de weights van elk `pattern` erbij op, met de eigen `weights` van de course, een versie van je functie uit oefening 1. Dan de rondes: `changed` zegt of een ronde een neuron heeft omgezet, en de `while`-loop gaat door zolang dat gebeurde. In een ronde geeft `for i in range(n):` elk neuron `i` een beurt: `new` begint bij −1, en wordt 1 als de gewogen som van neuron `i` 0 of meer is. Verschilt `new` van `state[i]`, dan gaat het neuron om. Vervang de `...` door deze gewogen som: de weights van neuron `i`, keer de waarden van alle neuronen, opgeteld.

        De check roept `settle([[1, 1, 1, -1, -1, -1]], [1, -1, 1, -1, -1, -1])` aan: één opgeslagen patroon van zes neuronen, en een begin waarin neuron 1 uit staat. Dat moet `[1, 1, 1, -1, -1, -1]` geven. Daarna andere beginstanden, en twee opgeslagen patronen van acht neuronen.
        """),
        L.task("Schrijf de gewogen som van neuron `i`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_settle():
    box_settle = L.code_box("settle", lines=19)
    box_settle
    return (box_settle,)


@app.cell(hide_code=True)
def check_settle(box_settle):
    result_settle = L.check("settle", box_settle.value)
    result_settle
    return (result_settle,)


@app.cell(hide_code=True)
def hints_settle():
    L.hints(
        "settle",
        [
            "`w[i]` is rij `i` van de weights: de weight van neuron `i` naar elk neuron. `state` bevat de waarde van elk neuron. De gewogen som vermenigvuldigt elke weight met de waarde van het bijbehorende neuron, en telt alles op.",
            "Paar voor paar vermenigvuldigen en alles optellen is een inproduct, en `np.dot` rekent dat uit voor twee vectoren van dezelfde lengte.",
            "`            if ___ >= 0:`",
        ],
        why="`if np.dot(w[i], state) >= 0:` vermenigvuldigt de weights van neuron `i` met de waarden van alle neuronen. De weight van een neuron naar zichzelf is 0, dus tellen alleen de andere. Een begin met één fout neuron heeft één ronde nodig om het neuron te herstellen, en nog één ronde zonder verandering.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_prize():
    mo.md(r"""
    ### Oefening 3. Een prijs voor natuurkunde

    Hopfield en Hinton, 2024.
    """)
    return


@app.cell(hide_code=True)
def choice_prize_cell():
    choice_prize = L.choice(
        "prize",
        question="In 2024 ging de Nobelprijs voor de Natuurkunde naar John Hopfield en Geoffrey Hinton. Waar was deze prijs voor?",
        options={
            "right": "Ontdekkingen die machine learning met neural networks mogelijk maakten",
            "proteins": "Het voorspellen van de vorm van eiwitten met een neural network",
            "chatbot": "Het bouwen van de eerste chatbot met een echt gesprek",
            "brain": "Het bewijs dat het menselijk brein herinneringen precies zo opslaat als een Hopfield network, in stabiele standen van de neuronen",
        },
        correct="right",
        why={
            "right": "Het comité noemde fundamentele ontdekkingen en uitvindingen die machine learning met kunstmatige neural networks mogelijk maken: het netwerk van Hopfield, dat patronen opslaat en aanvult, en het werk dat Hinton erop bouwde. De natuurkunde kwam binnen via de energie van Hopfield, een getal uit de natuurkunde van magneten.",
            "proteins": "Dat was de Nobelprijs voor de Scheikunde van hetzelfde jaar, voor Hassabis en Jumper. Wat bouwden Hopfield en Hinton, al in de jaren tachtig?",
            "chatbot": "Hopfield en Hinton bouwden geen chatbot; de prijs ging naar werk uit de jaren tachtig. Wat maken het netwerk van deze les en het werk dat erop voortbouwde mogelijk?",
            "brain": "Een Hopfield network is een model met eenvoudige neuronen, en niemand heeft laten zien dat het brein precies zo werkt. Wat maakte het netwerk mogelijk voor computers?",
        },
    )
    choice_prize
    return (choice_prize,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Expertsystemen en de bloeitijd van de jaren tachtig](/course/open/hist-expert-systems?lang=nl) kwam kennis uit de hoofden van experts en ging de kennis in regels; in deze les bewaart een netwerk de kennis in de weights tussen de neuronen, en vult het een heel patroon aan vanuit een deel. Je bewaarde deze weights in een matrix, zoals in [Van lijsten naar arrays: shape en dtype](/course/open/np-arrays?lang=nl), en de methode die je met de hand deed in [Backpropagation met de hand op een kleine graaf](/course/open/nn-backward-by-hand?lang=nl) is de methode die in 1986 terugkwam en uitgroeide tot deep learning. In de volgende les, *De statistische wending: van regels naar tellen*, stapt AI over van regels die met de hand zijn geschreven naar kansen die uit data zijn geteld.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_prize, result_settle, result_weights):
    L.wrap_up(result_weights, result_settle, choice_prize)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
