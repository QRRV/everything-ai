# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les prob-project-network. Route: course/route/lessen/onzekerheid.yaml. Checks, het netwerk van de course en de afbeeldingen: checks.py; het bestand dat de course in je project zet: project/prob/tools.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("prob-project-network", "nl")
    C = L.checks   # het treinnetwerk, de functies van de course, de afbeeldingen en het verslag


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl) en [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rows():
    quick_rows = L.choice(
        "quick-rows",
        question="Een node van een Bayesian network heeft drie ouders met ja of nee. Hoeveel rijen heeft de tabel van deze node?",
        options={
            "right": "8",
            "three": "3",
            "six": "6",
            "four": "4, één per ouder en één voor als geen van de ouders ja is",
        },
        correct="right",
        why={
            "right": "Goed: 2 × 2 × 2 = 8, één rij voor elke combinatie van de waarden van de drie ouders. In je project krijgt elke rij van een tabel een eigen key.",
            "three": "Een rij hoort bij een combinatie van de waarden van alle ouders tegelijk, en niet bij één ouder. Hoeveel combinaties hebben drie ouders met ja of nee? Zie [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl).",
            "six": "Twee waarden voor elk van drie ouders geeft 2 + 2 + 2 = 6, terwijl elke rij alle drie tegelijk vastlegt. Tellen de keuzes op, of vermenigvuldigen de keuzes? Zie [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl).",
            "four": "Twee ouders kunnen ja zijn terwijl de derde nee is, en ook dat is een eigen rij. Hoeveel combinaties hebben drie ouders met ja of nee? Zie [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl).",
        },
    )
    quick_rows
    return (quick_rows,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="Een check bewaart je functie als `work/projects/prob/ask.py`. Met welke regel haal je deze module binnen in een latere les?",
        options={
            "right": "`from prob import ask`",
            "suffix": "`import ask.py`",
            "work": "`from work.projects import ask`",
            "flip": "`from ask import prob`, met eerst de module en daarna de map",
        },
        correct="right",
        why={
            "right": "Goed: Python kijkt in `work/projects/`, vindt daar de package `prob` met de module `ask` erin, en `ask.ask(...)` roept dan je functie aan. Je project groeit in deze les op dezelfde manier.",
            "suffix": "Een importregel noemt een module zonder `.py`, en de module staat in een package. In welke package staat `ask.py`? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
            "work": "Python kijkt uit zichzelf al in `work/projects/`, en de import begint bij de package daarbinnen. In welke package staat `ask.py`? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
            "flip": "Na `from` komt de package, na `import` de module erin. Welke van de twee is de map? Zie [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Waarom

        In [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl) gaf de course je een netwerk met de tabellen erbij, en je functies kenden de vijf namen van dat netwerk. Een eigen netwerk vraagt meer: een manier om elk netwerk op te schrijven, een check om een fout getal te vinden voordat het elk antwoord bederft, en een `ask` voor elk netwerk. In dit project bouw je alle drie, in je eigen projectmap, `work/projects/prob/`: een `adds_up` om de rijen van een tabel te controleren, een netwerk voor een vraag naar keuze, en een `ask` om elke vraag over elk netwerk te beantwoorden. Het voorbeeld van de course vraagt waarom de ochtendtrein te laat is. In de tweede stap, *Project: verband of oorzaak?*, bouwt je project een eigen wereld van oorzaken en gevolgen en zoek je uit welke vergelijking het effect laat zien dat je erin stopte.

        **Een voorbeeld uit het dagelijks leven.** Een trein is te laat, en de mensen op het perron raden waarom. De een hoorde vannacht de storm; een ander zag vorige week werk langs het spoor. Iedereen redeneert met een klein netwerk van oorzaken, en elke gok verandert zodra iemand een omgevallen boom op het spoor ziet.
        """),
        draw.project_steps(["Je Bayesian network", "Verband of oorzaak?"], 0,
                           here_label="← vandaag", title="Waar je project staat: prob"),
    ])
    return


@app.cell(hide_code=True)
def predict_total():
    guess_total = L.guess(
        "total",
        question="Een rij van een tabel bevat 0,7, 0,29 en 0,01, samen 1. Wat print Python voor `print(sum([0.7, 0.29, 0.01]))`?",
        options={
            "right": "`0.9999999999999999`",
            "one": "`1.0`",
            "int": "`1`",
            "over": "`1.0000000000000002`, want Python rondt elk getal een klein beetje naar boven af",
        },
        reveal="**`0.9999999999999999`.** Python bewaart elk getal in binaire vorm, en 0,7, 0,29 en 0,01 hebben geen exacte binaire vorm, net zoals 1/3 geen exacte decimale vorm heeft. Python bewaart elk van de drie als het dichtstbijzijnde getal dat past, en de kleine verschillen tellen op. Een check met `total == 1` zou deze goede rij fout rekenen, en in deze les telt een rij op als het totaal binnen 0,000000001 van 1 ligt.",
    )
    guess_total
    return (guess_total,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een netwerk als data.** In je project is een heel netwerk één dictionary met twee keys. `"parents"` koppelt elke node aan de lijst van de ouders, en `"tables"` koppelt elke node aan de tabel. Een tabel is een dictionary van elke rij naar de kansen in deze rij: de key van een rij is een tuple met de waarden van de ouders, in de volgorde van de lijst, en de waarde is een dictionary met de kans op `True` en de kans op `False`. In het voorbeeld van de course kan een storm in de nacht een boom op het spoor blazen, en de boom heeft één ouder, de storm, en twee rijen: `(True,)`, een tuple met één waarde, geeft `{True: 0.3, False: 0.7}`, en `(False,)` geeft `{True: 0.01, False: 0.99}`. Een node zonder ouders heeft één rij, de lege tuple `()`.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Kloppende rijen.** Elke rij is een kansverdeling over de waarden van de node, en de getallen liggen tussen 0 en 1 en tellen op tot 1. Een tikfout zoals 0,4 voor 0,04 sluipt er makkelijk in, en dan klopt geen enkel antwoord van het netwerk meer. Python bewaart getallen in binaire vorm: `sum` van 0,7, 0,29 en 0,01 geeft 0,9999999999999999, en een check met `== 1` zou een goede rij fout rekenen. Een check staat een heel kleine afstand toe: `abs(total - 1) > 1e-9` klopt als het totaal meer dan 0,000000001 van 1 af ligt, erboven of eronder.

        **Elke vraag over elk netwerk.** De `ask` van het regennetwerk kende de vijf namen van dat netwerk. Je nieuwe `ask` krijgt het netwerk als argumenten, en werkt voor de trein, de regen of elk eigen netwerk. `situations(list(parents))` geeft elke situatie van de nodes, en `fits` houdt alleen de situaties over passend bij wat je ziet. Voor elke node kiest `row(situation, parents[node])` de rij van de tabel, en de waarde van de node in de situatie kiest het getal. De kans op een situatie is het product van deze getallen, één per node, en het antwoord is de som van de situaties waarin de gevraagde node ja is, gedeeld door de som van alle passende situaties.

        **Geen kringen.** De pijlen van een Bayesian network komen nooit terug bij het begin: geen node is een ouder van zichzelf, of een ouder van een eigen ouder, enzovoort. Met een kring hoeft het product van de tabellen niet meer op te tellen tot 1. De check van je netwerk zoekt naar kringen, naar ontbrekende rijen en naar rijen met een verkeerd totaal.
        """),
        L.watch_out("De kansen van het treinnetwerk zijn verzonnen door de course, gekozen zodat de getallen leesbaar blijven."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Betekenis | Voorbeeld |
    |---|---|---|
    | `network` | in je project: een dictionary met `"parents"` en `"tables"` | `network["parents"]["late"]` is `["tree", "works"]` |
    | `(True,)` | een tuple met één waarde: de komma maakt er een tuple van | de rij van de boom na een storm |
    | `()` | de lege tuple: de enige rij van een node zonder ouders | `TABLES["storm"][()]` is `{True: 0.1, False: 0.9}` |
    | `abs(x)` | de afstand van x tot 0, zonder teken | `abs(0.9 - 1)` is ongeveer 0,1 |
    | `1e-9` | 1 keer 10 tot de macht −9 | 0,000000001 |
    | `situations(names)` | uit de hulpfuncties van je project: elke situatie van nodes met ja of nee, als lijst van dictionaries | `situations(["a", "b"])` geeft er 4 |
    | `row(situation, parents)` | uit de hulpfuncties van je project: de waarden van de ouders in een situatie, als tuple | `(True,)` voor de boom na een storm |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo bouw je een eigen Bayesian network:

    1. Kies een vraag en de belangrijkste variabelen voor deze vraag, elk ja of nee, hoogstens 12.
    2. Teken een pijl van elke directe oorzaak naar het gevolg, zonder kringen.
    3. Geef elke node een tabel: een rij voor elke combinatie van de waarden van de ouders, met de kans op `True` en de kans op `False`.
    4. Controleer of de getallen van elke rij tussen 0 en 1 liggen en optellen tot 1, op een heel kleine afstand na.
    5. Tel voor een vraag de kansen op van de situaties passend bij wat je ziet. Tel apart de kansen op van de situaties waarin de node ook ja is. Deel de tweede som door de eerste.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het treinnetwerk van de course, zoals je project het bewaart: elke node met de ouders en het aantal rijen van de tabel, stap 2 en 3 van het recept. Dan één rij van de tabel van `late`. Voer de cel uit.
    """)
    return


@app.cell
def example_train():
    # het netwerk van de course: ouders en tabellen
    parents = C.PARENTS
    tables = C.TABLES
    for node in parents:
        print(node, parents[node], len(tables[node]))
    print(tables["late"][(False, True)])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De storm en het werk hebben geen ouders, en de tabellen van deze twee hebben elk één rij; de boom heeft er twee, het drukke perron twee, en de late trein vier, voor de twee ouders: 1 + 2 + 1 + 4 + 2 = 10 rijen. De laatste regel is één rij van de tabel van `late`: geen boom, wel werk aan het spoor. Dan is de trein te laat met kans 0,6, en op tijd met 0,4. In oefening 1 controleer je of rijen zoals deze optellen; in oefening 2 schrijf je een eigen netwerk; in oefening 3 stel je er vragen aan.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_adds_up():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Kloppende rijen

        `adds_up(table)` krijgt één tabel en geeft `True` als elke rij optelt tot 1. De `for`-loop gaat langs de rijen, één `combination` van de waarden van de ouders tegelijk, en `numbers` bevat de kansen van deze rij. De startcode geeft al `False` voor een getal onder 0 of boven 1, met `min` en `max`, en `total` telt de rij op met `sum`. Vervang de `...`, stap 4 van het recept: de voorwaarde voor een rij met een verkeerd totaal: een `total` verder dan `1e-9` van 1. Je `adds_up` komt in je project zodra het klopt, als `work/projects/prob/tables.py`.

        De check roept `adds_up(TABLES["late"])` en `adds_up(WEATHER)` aan, het weer van morgen met 0,7, 0,29 en 0,01: allebei moeten `True` geven. Dan nog vijf tabellen: drie met elk een eigen fout, een lege tabel en de tabel van de storm.
        """),
        L.task("Geef de voorwaarde voor een rij met een totaal verder dan 1e-9 van 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_adds_up():
    box_adds_up = L.code_box("adds_up", lines=9)
    box_adds_up
    return (box_adds_up,)


@app.cell(hide_code=True)
def check_adds_up(box_adds_up):
    result_adds_up = L.check("adds_up", box_adds_up.value)
    result_adds_up
    return (result_adds_up,)


@app.cell(hide_code=True)
def hints_adds_up():
    L.hints(
        "adds_up",
        [
            "`abs(x)` is de afstand van x tot 0, zonder teken, en `abs(total - 1)` is de afstand van `total` tot 1: ongeveer 0,1 voor een totaal van 0,9, en ook voor 1,1.",
            "Controleer met de hand met `adds_up(WEATHER)`: `sum` geeft 0,9999999999999999, ongeveer 0,0000000000000001 van 1 af, veel dichterbij dan `1e-9`. De check verwacht hier `True`.",
            "`        if abs(___) > ___:`",
        ],
        why="`abs(total - 1) > 1e-9` klopt voor een rij met een totaal meer dan 0,000000001 van 1 af, erboven of eronder. `total != 1` zou de rij van het weer fout rekenen, en `total - 1 > 1e-9` mist een rij met een totaal onder 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_network():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Je eigen netwerk

        `network` is een dictionary met twee keys: `"parents"`, van elke node naar de lijst van de ouders, en `"tables"`, van elke node naar de tabel. De startcode bevat het treinnetwerk van de course, zonder de kansen op nee in de tabel van `"late"`. Vervang elke `...` door 1 min de kans op ja in dezelfde rij. Maak het netwerk daarna je eigen, als je wilt: verander de getallen, geef de nodes andere namen, of bouw een netwerk voor een vraag naar keuze, zoals waarom de accu van je telefoon zo snel leeg is, met hoogstens 12 nodes. Elke node heeft een tabel nodig, met een rij voor elke combinatie van de waarden van de ouders in de volgorde van de lijst, en elke rij een getal voor `True` en een getal voor `False`. Houd `network` op de laatste regel.

        De check kijkt of de course je netwerk kan gebruiken: elke ouder is een node, geen pijlen gaan in een kring rond, elke tabel heeft alle rijen, en elke rij telt op tot 1. Je bepaalt zelf wat je netwerk zegt. Je netwerk komt in je project zodra het klopt, als `work/projects/prob/network.py`.
        """),
        L.task("Vul de kansen op nee in de tabel van late in, en maak het netwerk je eigen als je wilt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_network():
    box_network = L.code_box("network", lines=14)
    box_network
    return (box_network,)


@app.cell(hide_code=True)
def check_network(box_network):
    result_network = L.check("network", box_network.value)
    result_network
    return (result_network,)


@app.cell(hide_code=True)
def hints_network():
    L.hints(
        "network",
        [
            "In elke rij maken de kans op `True` en de kans op `False` samen 1: met 0,99 voor ja is nee 0,01.",
            "Controleer met de hand met de rij `(False, False)` van `\"late\"`: zonder boom en zonder werk is de trein te laat met 0,05, en op tijd met 1 − 0,05. De check verwacht in deze rij 0,95 voor nee.",
            "`        \"late\": {(True, True): {True: 0.99, False: ___}, (True, False): {True: 0.9, False: ___},`",
        ],
        why="Elke `...` is 1 min de kans op ja in de eigen rij: 0,01, 0,1, 0,4 en 0,95. De check kijkt alleen of de course het netwerk kan gebruiken, en een eigen netwerk met andere namen en getallen is ook goed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ask():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Elk netwerk een vraag stellen

        `ask(parents, tables, name, evidence)` geeft de kans dat de node `name` ja is, gegeven `evidence`, een dictionary van wat je ziet, voor elk netwerk met deze `parents` en `tables`. De eerste regel haalt drie hulpfuncties binnen, door de course in je project gezet, in `work/projects/prob/tools.py`: `situations` geeft elke situatie van een lijst nodes, hier `list(parents)`, `fits` zegt of een `situation` past bij wat je ziet, en `row` geeft de waarden van de ouders in een situatie, als tuple. Voor elke passende situatie begint `p` bij 1 en gaat de binnenste loop langs elke `node`. Vervang de `...` door het getal uit de tabel van `node` voor deze situatie: `tables[node]`, dan de rij van de ouders, `row(situation, parents[node])`, dan de waarde van `node` in deze situatie. Na de binnenste loop telt `bottom` de `p` van elke passende situatie op, en `top` de `p` van de situaties waarin `name` ook `True` is. Je `ask` komt in je project zodra het klopt, als `work/projects/prob/ask.py`.

        De check roept `ask(PARENTS, TABLES, "storm", {"late": True})` aan, het treinnetwerk met een late trein: ongeveer 0,2539 moet terugkomen. Dan nog zes vragen, met een vraag over het regennetwerk en een vraag over één munt.
        """),
        L.task("Vermenigvuldig p met het getal uit de tabel van node voor deze situatie."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ask():
    box_ask = L.code_box("ask", lines=15)
    box_ask
    return (box_ask,)


@app.cell(hide_code=True)
def check_ask(box_ask):
    result_ask = L.check("ask", box_ask.value)
    result_ask
    return (result_ask,)


@app.cell(hide_code=True)
def hints_ask():
    L.hints(
        "ask",
        [
            "Een tabel is een dictionary van dictionaries: `tables[\"tree\"][(True,)]` is de rij na een storm, `{True: 0.3, False: 0.7}`, en `tables[\"tree\"][(True,)][False]` is 0,7, geen boom op het spoor ondanks de storm.",
            "Controleer met de hand met de situatie waarin elke node van de trein `False` is: elke node neemt het getal voor `False` uit de eigen rij, 0,9 × 0,99 × 0,9 × 0,95 × 0,9. Voor deze situatie hoort `p` ongeveer 0,686 te zijn.",
            "`                p = p * tables[node][row(situation, ___)][___]`",
        ],
        why="`tables[node][row(situation, parents[node])][situation[node]]` kiest de tabel van `node`, de rij voor de waarden van de ouders in deze situatie, en het getal voor de eigen waarde. Het product over alle nodes is de kans op de situatie, en `top / bottom` geeft ongeveer 0,2539 voor een storm gegeven een late trein.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### Wat je project nu kan

    Je project bevat nu je `adds_up`, je netwerk en je `ask`. Hieronder beantwoordt je `ask` vragen over je netwerk, allebei gelezen uit je project; een deel dat je nog niet hebt gemaakt komt van de course, met de trein. Eerst wat je gelooft voordat je iets ziet, dan wat je gelooft als je één node ziet: kies de node en wat je ziet. Passen de antwoorden bij wat je van je netwerk verwacht? Klopt een antwoord niet? Verander dan een getal in oefening 2 en check opnieuw, en de afbeelding volgt.
    """)
    return


@app.cell(hide_code=True)
def report_seen(result_network):
    _r = result_network   # zodat de lijst met nodes je netwerk volgt
    _names = C.report_nodes()
    report_node = mo.ui.dropdown(options=_names, value=C.report_start(_names), label="Wat je ziet")
    report_value = mo.ui.dropdown(options=C.SEEN["nl"], value="ja", label="Gezien als")
    mo.hstack([report_node, report_value], justify="start")
    return report_node, report_value


@app.cell(hide_code=True)
def report_picture(report_node, report_value, result_ask):
    _r = result_ask   # zodat deze cel na elke check van ask opnieuw draait
    mo.Html(C.report(L.lang, report_node.value, report_value.value))
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    Voordat je iets ziet is de trein van de course te laat op 13,6 % van de ochtenden. Een late trein brengt de storm van 10 % naar 25,4 %, de boom van 3,9 % naar 26,0 % en het werk van 10 % naar 45,1 %: een late trein wijst het meest naar het werk, net zo gewoon als een storm en met een directere weg naar een late trein. Hoor je ook nog van werk aan het spoor, dan zakt de storm terug naar 11,7 %: het werk verklaart de late trein. Een boom op het spoor maakt de trein te laat met 90,9 %, en de kans op een storm erachter stijgt naar 76,9 %.

    ### Oefening 4. Een groter netwerk
    """)
    return


@app.cell(hide_code=True)
def choice_grow_cell():
    choice_grow = L.choice(
        "grow",
        question="Je `ask` gaat langs elke situatie van een netwerk. Hoeveel situaties zijn dat voor een netwerk van 20 nodes met ja of nee?",
        options={
            "forty": "40",
            "square": "400",
            "right": "1.048.576",
            "each": "40, twee waarden voor elk van de 20 nodes, de ene node na de andere",
        },
        correct="right",
        why={
            "right": "Goed: 2 ** 20 = 1.048.576 situaties, elk een product van 20 getallen. Elke extra node verdubbelt het werk, en de course stopt bij 12 nodes, 4.096 situaties. Latere lessen laten manieren zien om een vraag te beantwoorden zonder langs elke situatie te gaan.",
            "forty": "Elke node kan ja of nee zijn, en een situatie legt alle 20 tegelijk vast. Op hoeveel manieren kun je ja of nee kiezen voor 20 nodes?",
            "square": "20 × 20 telt paren van nodes, en een situatie legt alle 20 tegelijk vast. Op hoeveel manieren kun je ja of nee kiezen voor 20 nodes?",
            "each": "Een situatie geeft elke node tegelijk een waarde, en de keuzes vermenigvuldigen. Wat is 2 × 2 × … × 2, met 20 keer een 2?",
        },
    )
    choice_grow
    return (choice_grow,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl) had het regennetwerk eigen namen, en je functies kenden deze namen; hier is een netwerk data, een dictionary met ouders en tabellen, en beantwoordt je `ask` elke vraag over elk netwerk. [Je eigen module: projectcode in een bestand bewaren](/course/open/py-own-modules?lang=nl) liet zien hoe een check je code in je project bewaart: je `adds_up`, je netwerk en je `ask` staan nu in `work/projects/prob/`. In de tweede stap, *Project: verband of oorzaak?*, bouwt je project een wereld van oorzaken en gevolgen en zoek je uit wanneer een verband een oorzaak is. Daarna volgt *Een getal leren met Bayes: prior, likelihood en posterior*: de regel van Bayes om een getal uit data te leren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_grow, result_adds_up, result_ask, result_network):
    L.wrap_up(result_adds_up, result_network, result_ask, choice_grow)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
