# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les prob-bayes-network. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-bayes-network", "nl")
    C = L.checks   # het netwerk, de tabellen, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Eerst twee korte vragen over [Waarom geloof moet optellen: het Dutch book](/course/open/prob-dutch-book?lang=nl) en [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_not():
    quick_not = L.choice(
        "quick-not",
        question="Je geloof dat het morgen regent is 0,2. Welk geloof in een droge dag beschermt je tegen een Dutch book?",
        options={
            "right": "0,8",
            "same": "0,2",
            "one": "1",
            "any": "Elk geloof van 0 tot 1 mag: de twee overtuigingen gaan over verschillende uitkomsten",
        },
        correct="right",
        why={
            "right": "Regen en droog dekken samen elke uitkomst, en de twee overtuigingen moeten optellen tot 1: 1 − 0,2 = 0,8. In deze les is de kans op nee altijd 1 min de kans op ja.",
            "same": "0,2 + 0,2 is 0,4. Waar moeten de overtuigingen van alle uitkomsten samen op uitkomen? Zie [Waarom geloof moet optellen: het Dutch book](/course/open/prob-dutch-book?lang=nl).",
            "one": "0,2 + 1 is 1,2, en een bookmaker kan je dan beide loten verkopen voor meer dan de loten uitbetalen. Waar moeten de twee samen op uitkomen? Zie [Waarom geloof moet optellen: het Dutch book](/course/open/prob-dutch-book?lang=nl).",
            "any": "Regen en droog dekken samen elke uitkomst. Wat gebeurt er als de overtuigingen niet optellen tot 1? Zie [Waarom geloof moet optellen: het Dutch book](/course/open/prob-dutch-book?lang=nl).",
        },
    )
    quick_not
    return (quick_not,)


@app.cell(hide_code=True)
def quick_check_into():
    quick_into = L.choice(
        "quick-into",
        question="Een gerichte graaf heeft de edges A → C, B → C en C → D. Bij welke nodes begint een edge naar C?",
        options={
            "right": "A en B",
            "d": "D",
            "all": "A, B en D",
            "none": "Geen: in een gerichte graaf horen bij een node alleen de vertrekkende edges",
        },
        correct="right",
        why={
            "right": "A → C en B → C eindigen bij C. In deze les heten de nodes met een edge naar een node de ouders van deze node.",
            "d": "C → D begint bij C en wijst van C weg. Waar eindigen de edges A → C en B → C? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "all": "Een edge wijst één kant op, van de eerste node naar de tweede. Welke kant wijst C → D op? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "none": "Een gerichte edge heeft twee uiteinden: de edge vertrekt bij één node en komt aan bij een andere. Welke edges eindigen bij C? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
        },
    )
    quick_into
    return (quick_into,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Echte vragen gaan over veel onzekere dingen tegelijk: heeft het geregend, stond de sproeier aan, is de straat nat? Een tabel met de kans van elke combinatie groeit snel: 5 ja-neevariabelen hebben 32 situaties, 30 hebben er meer dan een miljard. Een Bayesian network houdt het klein door alleen op te schrijven wat direct invloed heeft op wat, en beantwoordt toch elke vraag over elk van de variabelen. Zulke netwerken helpen artsen symptomen af te wegen, ingenieurs storingen te vinden en spamfilters woorden te wegen.

    **Een voorbeeld uit het dagelijks leven.** 's Ochtends zie je dat het gras nat is. Heeft het geregend, of stond de sproeier aan? Je kijkt naar de straat: de straat is droog. Nu lijkt regen onwaarschijnlijk, en de sproeier waarschijnlijk. Zonder iets op te schrijven redeneerde je langs de pijlen van een netwerk: regen had de straat ook nat gemaakt.
    """)
    return


@app.cell(hide_code=True)
def predict_numbers():
    guess_numbers = L.guess(
        "numbers",
        question="Vijf ja-neevariabelen hebben samen 32 situaties, zoals regen, geen sproeier, nat gras, een natte straat en druppels op het raam. Hoeveel getallen heb je nodig voor de kans van elke situatie?",
        options={
            "right": "31",
            "all": "32",
            "five": "5",
            "ten": "10, twee voor elk van de vijf variabelen: één voor ja en één voor nee",
        },
        reveal="**31.** Eén kans per situatie geeft 32 getallen, en de 32 kansen tellen samen op tot 1: de laatste volgt uit de andere 31. Met 30 variabelen heb je er meer dan een miljard nodig. Het Bayesian network van deze les heeft er 10 nodig.",
    )
    guess_numbers
    return (guess_numbers,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Nodes en pijlen.** Een **Bayesian network** tekent elke variabele als een node en elke directe invloed als een pijl, van oorzaak naar gevolg. Regen kan het gras nat maken, en de sproeier ook; regen maakt ook de straat nat en zet druppels op het raam. De ouders van een node zijn de nodes met een pijl naar deze node: het gras heeft twee ouders, regen en de sproeier; de straat en de druppels hebben er één, regen.

    **Een tabel per node.** Elke node heeft een **conditional probability table**: de kans op ja voor elke combinatie van de waarden van de ouders. Regen heeft geen ouders, en de tabel van regen is één getal, 0,2; de sproeier staat aan met 0,3. Nat gras heeft vier rijen: 0,99 met regen en sproeier, 0,9 met alleen regen, 0,8 met alleen de sproeier en 0,05 zonder een van beide, door dauw. De straat is nat met 0,9 na regen en 0,1 zonder, en de druppels zijn er met 0,8 na regen en 0,02 zonder. Samen zijn dit tien getallen; de kans op nee is 1 min de kans op ja.

    **Een hele situatie.** De **gezamenlijke verdeling** geeft de kans van elke hele situatie. In een Bayesian network is deze verdeling het product van één getal uit elke tabel. Regen (0,2), geen sproeier (0,7), nat gras met regen en zonder sproeier (0,9), een natte straat na regen (0,9) en druppels na regen (0,8) geven 0,2 × 0,7 × 0,9 × 0,9 × 0,8 = 0,09072. Dit klopt omdat elke node alleen afhangt van de ouders: weet je of het regende, dan zeggen de druppels niets meer over de straat.

    **Een vraag stellen.** Zoek je de kans op regen bij nat gras? Ga dan alle 32 situaties langs en houd de situaties met nat gras over. Deel de kans van de situaties met regen door de kans van al deze situaties samen. Je telt alle mogelijkheden op van wat je niet weet. Met nat gras stijgt regen van 20 % naar 45,7 %. Judea Pearl ontwikkelde Bayesian networks in de jaren tachtig, en het boek van Pearl uit 1988 maakte Bayesian networks een standaardgereedschap van AI.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("nl"))
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **Bayesian network** | variabelen als nodes en directe invloeden als pijlen, met een tabel per node | regen → nat gras ← sproeier |
    | ouders | de nodes met een pijl naar een node | het gras heeft regen en de sproeier |
    | **conditional probability table** | de kans op ja van een node voor elke combinatie van de waarden van de ouders | nat gras: 0,99, 0,9, 0,8 en 0,05 |
    | **gezamenlijke verdeling** | de kans van elke hele situatie, alle variabelen tegelijk | 0,09072 voor één ochtend |
    | P(A \| B) | de kans op A, gegeven dat B waar is | P(regen \| nat gras) is ongeveer 0,457 |
    | `2 ** k` | 2 tot de macht k: 2 k keer met zichzelf vermenigvuldigd | `2 ** 3` is 8 |
    | `GRASS[(rain, sprinkler)]` | een dictionary met paren als key: het getal voor één combinatie | `GRASS[(True, False)]` is 0,9 |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo beantwoordt een Bayesian network een vraag:

    1. Teken een node voor elke variabele, en een pijl van elke directe oorzaak naar het gevolg.
    2. Geef elke node een tabel: de kans op ja voor elke combinatie van de waarden van de ouders.
    3. Vermenigvuldig voor een hele situatie één getal uit elke tabel, met 1 min het getal als een node nee is.
    4. Tel voor een vraag zoals P(regen | nat gras) de kansen op van alle situaties met wat je ziet; tel daarnaast de kansen op van de situaties waarin regen ook ja is; deel de tweede som door de eerste.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 van het recept met de hand, voor deze ochtend: regen, geen sproeier, nat gras, een natte straat en druppels op het raam. Elk getal komt uit één tabel. Voer de cel uit.
    """)
    return


@app.cell
def example_joint():
    # één getal per tabel
    rain, sprinkler, grass, street, drops = 0.2, 0.7, 0.9, 0.9, 0.8
    p = 1
    for factor in [rain, sprinkler, grass, street, drops]:
        p = p * factor
        print(factor, round(p, 5))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke regel toont het getal uit één tabel en het product tot dan toe. Regen geeft 0,2; geen sproeier 1 − 0,3 = 0,7; nat gras met regen en zonder sproeier 0,9; een natte straat na regen 0,9; druppels na regen 0,8. Het product is 0,09072: de kans op deze hele ochtend. Ongeveer 9 van de 100 ochtenden zien er zo uit.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tel de getallen

        `count(parents)` krijgt een dictionary `parents` van elke node naar de lijst van de ouders, zoals `PARENTS` voor het regennetwerk, en geeft het aantal getallen voor alle tabellen samen. De `for`-loop gaat de nodes langs, één `node` tegelijk, en `total` telt de getallen op. Vervang de `...`, stap 2 van het recept: het aantal getallen in de tabel van `node`, 2 tot de macht het aantal ouders, `len(parents[node])`.

        De check roept `count(PARENTS)` aan: er moet 10 uitkomen. Daarna nog vijf: een keten van drie nodes, drie ouders van één kind, vijf nodes waarin elke node alle eerdere nodes als ouders heeft, één node alleen, en helemaal geen nodes.
        """),
        L.task("Tel voor elke node 2 tot de macht het aantal ouders op."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=5)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "Een node zonder ouders heeft een tabel van één getal; met één ouder twee rijen; met twee ouders vier rijen.",
            "`parents[node]` is de lijst met ouders van `node`, `len(...)` geeft de lengte, en `2 ** k` is 2 tot de macht k.",
            "`        total = total + 2 ** len(___)`",
        ],
        why="`2 ** len(parents[node])` is het aantal combinaties van de waarden van de ouders van `node`, één getal per combinatie: 1 + 1 + 4 + 2 + 2 = 10 voor het regennetwerk.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_joint():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Eén hele situatie

        `joint(rain, sprinkler, grass, street, drops)` krijgt vijf waarden, `True` of `False`, en geeft de kans op deze hele situatie. `chance(p_yes, value)` geeft `p_yes` als `value` gelijk is aan `True`, en `1 - p_yes` bij `False`. De eerste regel vermenigvuldigt al `chance(RAIN, rain)` en `chance(SPRINKLER, sprinkler)` tot `p`. Vervang de drie `...`, stap 3 van het recept: één getal uit elk van de tabellen `GRASS`, `STREET` en `DROPS`, gekozen met de waarden van de ouders, zoals `GRASS[(rain, sprinkler)]`, en met `chance` omgezet in de kans op de eigen waarde van de node.

        De check roept `joint(True, False, True, True, True)` aan voor deze ochtend: er moet ongeveer 0,09072 uitkomen. Daarna nog vijf situaties, waaronder een droge ochtend zonder iets.
        """),
        L.task("Vermenigvuldig p met één getal uit elk van de andere drie tabellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_joint():
    box_joint = L.code_box("joint", lines=6)
    box_joint
    return (box_joint,)


@app.cell(hide_code=True)
def check_joint(box_joint):
    result_joint = L.check("joint", box_joint.value)
    result_joint
    return (result_joint,)


@app.cell(hide_code=True)
def hints_joint():
    L.hints(
        "joint",
        [
            "In het uitgewerkte voorbeeld gaf nat gras met regen en zonder sproeier 0,9: de rij van `GRASS` voor `(True, False)`.",
            "`GRASS[(rain, sprinkler)]` is de kans op nat gras bij deze regen en sproeier, en `chance(..., grass)` maakt er de kans op de waarde van `grass` van. De straat en de druppels hebben alleen regen als ouder.",
            "`    p = p * chance(GRASS[(rain, sprinkler)], ___)`, `    p = p * chance(STREET[___], street)` en `    p = p * chance(DROPS[rain], ___)`",
        ],
        why="Elke regel vermenigvuldigt `p` met één getal uit één tabel: de waarden van de ouders kiezen de rij, en `chance` geeft de kans op de eigen waarde van de node. Voor deze ochtend is dat 0,2 × 0,7 × 0,9 × 0,9 × 0,8 = 0,09072.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ask():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Vraag het netwerk

        `ask(name, evidence)` geeft de kans dat node `name` ja is, gegeven `evidence`: een dictionary van wat je ziet, zoals `{"grass": True}`. `SITUATIONS` is een lijst van alle 32 situaties, elk een dictionary van de vijf namen naar `True` of `False`. `fits(situation, evidence)` zegt of een situatie klopt met wat je ziet, en `prob(situation)` geeft de kans op de situatie met de `joint` van de course. Vervang de twee `...`, stap 4 van het recept: `bottom` telt de kansen van alle passende situaties op, en `top` alleen de kansen van de situaties waarin `name` ook `True` is.

        De check roept `ask("rain", {"grass": True})` aan: er moet ongeveer 0,4573 uitkomen. Daarna nog vijf: regen bij nat gras en de sproeier aan, regen zonder dat je iets ziet, de straat bij druppels, de sproeier bij nat gras zonder druppels, en de druppels bij een natte straat.
        """),
        L.task("Tel de kans van elke passende situatie op bij bottom, en bij top als name True is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ask():
    box_ask = L.code_box("ask", lines=9)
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
            "P(regen | nat gras) = P(regen en nat gras) / P(nat gras): `top` verzamelt de situaties met allebei, `bottom` alle situaties met nat gras.",
            "`prob(situation)` is de kans op één situatie; de twee `if`-regels kiezen al welke situaties meetellen.",
            "`            bottom = bottom + ___(situation)` en `                top = top + prob(___)`",
        ],
        why="`bottom` verzamelt de kans van elke passende situatie, `top` alleen van de situaties waarin `name` ook `True` is, en `top / bottom` is de voorwaardelijke kans: 0,1854 / 0,4054, ongeveer 0,4573, voor regen bij nat gras.",
    )
    return


@app.cell(hide_code=True)
def text_explain():
    mo.md(r"""
    Bij nat gras maakt je `ask` beide oorzaken waarschijnlijker: regen gaat van 20 % naar 45,7 %, de sproeier van 30 % naar 62,0 %. Wat gebeurt er als je een van beide zeker weet?

    ### Oefening 4. De ene oorzaak verklaart de andere weg
    """)
    return


@app.cell(hide_code=True)
def choice_explain_cell():
    choice_explain = L.choice(
        "explain",
        question="Het gras is nat, en regen staat op 45,7 %. Dan hoor je dat de sproeier aan stond. Wat gebeurt er met de kans op regen?",
        options={
            "right": "Daalt naar ongeveer 23,6 %",
            "rises": "Stijgt naar ongeveer 81,8 %",
            "zero": "Daalt naar 0 %",
            "same": "Blijft op 45,7 %, want tussen regen en de sproeier staat geen pijl",
        },
        correct="right",
        why={
            "right": "De sproeier verklaart het natte gras, en regen is niet meer nodig als verklaring: 23,6 %, net boven de 20 % van voordat je keek. Regen en de sproeier beïnvloeden elkaar niet, maar zodra je het gezamenlijke gevolg kent, verandert nieuws over de ene je geloof in de andere.",
            "rises": "81,8 % krijg je als je hoort dat de sproeier uit stond. Maakt een tweede verklaring van het natte gras regen meer nodig, of minder?",
            "zero": "Regen en de sproeier kunnen allebei op dezelfde ochtend gebeuren. Kan de sproeier regen uitsluiten?",
            "same": "Regen en de sproeier zijn inderdaad onafhankelijk zolang je niets ziet. Wat verandert er zodra je het gezamenlijke gevolg kent, het natte gras?",
        },
    )
    choice_explain
    return (choice_explain,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Kijken en geloven

    Stel voor elke node in wat je ziet: onbekend, ja of nee. De afbeelding toont voor elke andere node de kans op ja bij wat je ziet. Komt je `ask` door de check, dan gebruikt de afbeelding je eigen functie.
    """)
    return


@app.cell(hide_code=True)
def explore_seen():
    seen_rain = mo.ui.dropdown(options=C.CHOICES["nl"], value="onbekend", label="Regen")
    seen_sprinkler = mo.ui.dropdown(options=C.CHOICES["nl"], value="onbekend", label="Sproeier")
    seen_grass = mo.ui.dropdown(options=C.CHOICES["nl"], value="ja", label="Nat gras")
    seen_street = mo.ui.dropdown(options=C.CHOICES["nl"], value="onbekend", label="Natte straat")
    seen_drops = mo.ui.dropdown(options=C.CHOICES["nl"], value="onbekend", label="Druppels")
    mo.hstack([seen_rain, seen_sprinkler, seen_grass, seen_street, seen_drops], wrap=True, justify="start")
    return seen_drops, seen_grass, seen_rain, seen_sprinkler, seen_street


@app.cell(hide_code=True)
def explore_picture(box_ask, seen_drops, seen_grass, seen_rain, seen_sprinkler, seen_street):
    _seen = {"rain": seen_rain.value, "sprinkler": seen_sprinkler.value, "grass": seen_grass.value,
             "street": seen_street.value, "drops": seen_drops.value}
    mo.Html(C.explore_html(_seen, L.lang, C.learner_fn("ask", box_ask.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Bij nat gras alleen staat regen op 45,7 % en de sproeier op 62,0 %. Zet de sproeier op ja, en regen daalt naar 23,6 %; zet de sproeier op nee, en regen klimt naar 81,8 %. Een droge straat bij het natte gras brengt regen omlaag naar 8,6 %, zoals in het voorbeeld uit het dagelijks leven. Druppels op het raam alleen duwen regen omhoog naar 90,9 %, en via regen maken de druppels een natte straat (82,7 %) en nat gras (86,8 %) ook waarschijnlijker: nieuws reist in beide richtingen langs de pijlen.

    ### Bayesian networks in de praktijk

    Bayesian networks helpen artsen symptomen en testuitslagen af te wegen, helpen ingenieurs de waarschijnlijke oorzaak van een storing te vinden en helpen spamfilters woorden te wegen. De tabellen kunnen van experts komen, uit data, of uit allebei. Met veel nodes duurt optellen over alle situaties te lang: een netwerk van 30 ja-neenodes heeft meer dan een miljard situaties, en latere lessen laten slimmere manieren zien om een vraag te beantwoorden.

    ### Oefening 5. Wat de druppels toevoegen
    """)
    return


@app.cell(hide_code=True)
def choice_screen_cell():
    choice_screen = L.choice(
        "screen",
        question="Je weet dat het geregend heeft. Dan zie je druppels op het raam. Wat gebeurt er met de kans op een natte straat?",
        options={
            "right": "Niets: de kans blijft 90 %",
            "rises": "Stijgt boven 90 %",
            "falls": "Daalt onder 90 %",
            "proof": "Stijgt naar 100 %, want druppels op het raam bewijzen dat de straat ook nat werd",
        },
        correct="right",
        why={
            "right": "De druppels en de straat hangen alleen samen via regen. Weet je of het regende, dan geeft de tabel van de straat 0,9, wat de druppels ook zeggen. Hierdoor is de gezamenlijke verdeling een product van één getal per tabel.",
            "rises": "Druppels duwen de natte straat omhoog zolang je niets over regen weet. Wat voegen de druppels toe als regen al bekend is?",
            "falls": "Niets in het netwerk laat druppels de straat drogen. Welke node verbindt de druppels en de straat?",
            "proof": "De straat heeft een eigen tabel, met regen als enige ouder. Kijkt deze tabel naar de druppels?",
        },
    )
    choice_screen
    return (choice_screen,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Kansen tellen op tot 1, zoals in [Waarom geloof moet optellen: het Dutch book](/course/open/prob-dutch-book?lang=nl), hier over alle 32 situaties van een gezamenlijke verdeling, en [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl) gaf de nodes en de pijlen. Een Bayesian network bewaart tien getallen in plaats van 31: één tabel per node. Voor een hele situatie vermenigvuldig je één getal per tabel, en een vraag beantwoord je door alle mogelijkheden op te tellen van wat je niet weet. Daarna volgt *Project: je eigen Bayesian network*: je zet dit aan het werk in je eigen projectmap, voor een vraag naar keuze.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_explain, choice_screen, result_ask, result_count, result_joint):
    L.wrap_up(result_count, result_joint, result_ask, choice_explain, choice_screen)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
