# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-fair-use. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-fair-use", "nl")
    C = L.checks   # runs, shared en longest_run, de brontekst, de outputs, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI voor de rechter: de rechtszaken over auteursrecht](/course/open/law-copyright-lawsuits?lang=nl) en [Tekst: strings](/course/open/py-strings?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ross():
    quick_ross = L.choice(
        "quick-ross",
        question="Op 29 september 2026 wees het Amerikaanse hof van beroep voor het Derde Circuit fair use af voor ROSS, dat 2.243 headnotes van Westlaw kopieerde om een zoekprogramma te trainen. Wat benadrukte het hof over dit programma?",
        options={
            "generative": "Het was generatieve AI, zoals een chatbot",
            "abroad": "Het was buiten de VS getraind",
            "right": "Het was geen generatieve AI, en schreef geen nieuwe tekst",
            "money": "Het was gratis voor studenten en rechtbanken, zodat het hof vond dat ROSS niets verdiende aan de gekopieerde headnotes",
        },
        correct="right",
        why={
            "right": "Goed: het hof noemde de zaak niet meer dan een gewone zaak over auteursrecht, want de AI van ROSS maakte geen nieuwe expressie. Hoe zou een rechter een model beoordelen dat wel nieuwe tekst schrijft?",
            "generative": "Het hof benadrukte het omgekeerde: de AI van ROSS was geen generatieve AI. Het programma vond passages in rechterlijke uitspraken. Wat deed het programma niet? Zie [AI voor de rechter: de rechtszaken over auteursrecht](/course/open/law-copyright-lawsuits?lang=nl).",
            "abroad": "In Getty tegen Stability AI in Londen ging het om de plek van het kopiëren, niet in deze zaak in de VS. Wat zei het hof over het soort AI? Zie [AI voor de rechter: de rechtszaken over auteursrecht](/course/open/law-copyright-lawsuits?lang=nl).",
            "money": "Het hof benadrukte iets over het soort AI, niet over geld. Wat voor AI was het programma van ROSS? Zie [AI voor de rechter: de rechtszaken over auteursrecht](/course/open/law-copyright-lawsuits?lang=nl).",
        },
    )
    quick_ross
    return (quick_ross,)


@app.cell(hide_code=True)
def quick_check_len():
    quick_len = L.choice(
        "quick-len",
        question="Wat geeft `len(\"fair use\")`?",
        options={
            "seven": "7: een spatie telt niet mee",
            "two": "2: één per woord",
            "error": "Een foutmelding, want een string met een spatie moet je eerst in woorden knippen voordat `len` kan tellen",
            "right": "8: de spatie telt ook mee",
        },
        correct="right",
        why={
            "right": "Goed: `len` telt elk teken van een string, ook de spatie. In deze les knipt `.split()` een tekst eerst in woorden: wat telt `len` dan?",
            "seven": "`len` telt elk teken, en een spatie is ook een teken: f, a, i, r, de spatie, u, s en e. Hoeveel is dat? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
            "two": "`len` telt bij een string tekens, geen woorden. Hoeveel tekens heeft `\"fair use\"`? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
            "error": "`len` werkt op elke string, ook met spaties. Hoeveel tekens telt `len`? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
        },
    )
    quick_len
    return (quick_len,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI voor de rechter: de rechtszaken over auteursrecht](/course/open/law-copyright-lawsuits?lang=nl) zag je dat een AI-zaak over auteursrecht kan gaan over de kopieën om te trainen, de kopieën in het model en de kopieën in de output. In de VS draaien de meeste van deze zaken om één vraag: is het gebruik fair use? In juni 2025 beantwoordden twee rechters in Californië deze vraag voor AI-modellen die op boeken getraind waren, met twee dagen ertussen. Beide oordelen gingen over training, en niet over een output die een tekst woord voor woord teruggeeft. In deze les schrijf je functies om een tekst in reeksen woorden te knippen, de gedeelde reeksen van een output en een bron te tellen, en de langste gekopieerde reeks te vinden.

    **Een voorbeeld uit het dagelijks leven.** Een boekbespreking met twee aangehaalde zinnen is één ding; een website met het hele boek gratis erop is iets anders. Beide kopiëren, en toch voegt de bespreking iets eigens toe, en neemt de bespreking de plaats van het boek niet in.
    """)
    return


@app.cell(hide_code=True)
def predict_bartz():
    guess_bartz = L.guess(
        "bartz",
        question="In juni 2025 oordeelde rechter William Alsup over Anthropic, dat het model Claude op miljoenen boeken trainde, deels gekocht en deels gedownload uit illegale bibliotheken. Was dat fair use? Antwoord voordat je verder leest.",
        options={
            "never": "Nee: hele boeken kopiëren is nooit fair use",
            "right": "Training wel; illegale kopieën bewaren niet",
            "all": "Ja, alles, ook de illegale kopieën",
            "court": "De rechter besliste niet, want alleen het Hooggerechtshof kan over fair use bij AI oordelen, en geen enkele zaak was daar al",
        },
        reveal="**Training wel, illegale kopieën niet.** Op 23 juni 2025 vond rechter Alsup het trainen van Claude op boeken buitengewoon transformatief. Ook het scannen van zelf gekochte papieren boeken was fair use. Maar Anthropic had ook meer dan zeven miljoen kopieën van boeken uit illegale bibliotheken gedownload, en het aanleggen van een blijvende, algemene bibliotheek was op zichzelf geen fair use, en maakte deze piraterij niet goed. Anthropic schikte daarna met de auteurs: op 20 juli 2026 keurde rechter Araceli Martínez-Olguín 1,5 miljard dollar goed voor ongeveer 482.000 werken, ongeveer 3.000 dollar per werk. Twee dagen na het oordeel van rechter Alsup koos rechter Vince Chhabria de kant van Meta, om een andere reden.",
    )
    guess_bartz
    return (guess_bartz,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Fair use.** Fair use is een Amerikaanse rechtsleer die gebruik van auteursrechtelijk beschermd werk zonder toestemming in sommige gevallen toestaat, beoordeeld op vier factoren, zoals het doel van het gebruik en het effect op de markt voor het origineel. Sectie 107 van de Amerikaanse auteurswet noemt doelen zoals kritiek, commentaar, nieuwsverslaggeving, onderwijs, wetenschap en onderzoek, en een rechter weegt vier factoren af: het doel en de aard van het gebruik, ook of het gebruik commercieel is; de aard van het beschermde werk; hoeveel er gebruikt is, tegenover het hele werk; en het effect van het gebruik op de markt voor het origineel. Een gebruik is transformatief als het gebruik iets nieuws toevoegt, met een ander doel, en niet de plaats van het origineel inneemt; dat weegt mee bij de eerste factor. Het plaatje laat de vier factoren zien, en hoe twee rechters de factoren in juni 2025 afwogen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Twee rechters, twee dagen na elkaar.** In Bartz tegen Anthropic klaagden drie auteurs Anthropic aan om de boeken waarop Claude getraind was. Op 23 juni 2025 vond rechter William Alsup de training buitengewoon transformatief, en het scannen van zelf gekochte papieren boeken was ook fair use. Op illegale kopieën voor een centrale bibliotheek had Anthropic volgens het oordeel geen recht: deze bibliotheek bevatte meer dan zeven miljoen kopieën van boeken uit Books3, LibGen en PiLiMi. Anthropic schikte dit deel voor 1,5 miljard dollar, goedgekeurd op 20 juli 2026, en moet de bestanden uit LibGen en PiLiMi vernietigen. In Kadrey tegen Meta klaagden auteurs Meta aan om boeken uit schaduwbibliotheken, gedownload door Meta om Llama te trainen. Op 25 juni 2025 vond rechter Vince Chhabria het gebruik ook zeer transformatief, en zonder bewijs van marktverwatering wogen de factoren volgens het oordeel per saldo in het voordeel van fair use, en kreeg Meta gelijk zonder proces, zoals het Amerikaanse Copyright Office het samenvat. De rechter zag het effect op de markt als de belangrijkste factor, en schreef dat rechter Alsup deze factor wegwuifde. Een claim over het delen van de boeken via BitTorrent loopt nog.
        """),
        mo.md(r"""
        **Output die kopieert.** Geen van beide oordelen ging over output. In Bartz beweerden de auteurs niet dat Claude inbreukmakende kopieën van de boeken aan gebruikers gaf of zou geven, en in Kadrey gaf Llama op vragen van gebruikers geen betekenisvol deel van de boeken terug. Een model kan een onthouden tekst teruggeven, en zo'n output is op zichzelf een kopie: in München maakten antwoorden met songteksten inbreuk. De schikking in Bartz liet dat open: claims over de output van AI vallen niet onder de schikking, en claims over later gedrag ook niet. Hoeveel kopieert een output? Een eenvoudige maat is de langste reeks woorden op een rij, gedeeld door de output en een bron. Korte reeksen, zoals `along the`, zijn gewone taal; een lange reeks op een rij ontstaat zelden toevallig.
        """),
        mo.md(r"""
        **Reeksen woorden.** `text.split()` knipt een tekst bij elke spatie in een lijst woorden: `"light the lamp".split()` geeft `["light", "the", "lamp"]`. Een reeks van `n` woorden is een slice van deze lijst, de `n` woorden vanaf een plaats `i`. Een tekst van 8 woorden heeft 8 − 3 + 1 = 6 reeksen van 3 woorden, en de laatste reeks begint op plaats 5. `run in some_runs` vraagt of een lijst met reeksen een reeks bevat, zoals `in` bij een dictionary vraagt of een key erin staat. `C.SOURCE` is een korte tekst, bedacht door de course, en `C.OUTPUTS` bevat vijf outputs, bedacht door de course alsof een model de outputs bij deze tekst gaf: geen model schreef de outputs. De teksten hebben geen hoofdletters en geen leestekens, zodat `.split()` precies de woorden geeft.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **fair use** | fèr joes | een Amerikaanse rechtsleer die gebruik van auteursrechtelijk beschermd werk zonder toestemming in sommige gevallen toestaat, beoordeeld op vier factoren, zoals het doel van het gebruik en het effect op de markt voor het origineel | `longest_run(output, source)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden. Beide oordelen kwamen elk van één rechter, en andere rechters kunnen de vier factoren anders afwegen. Voor Kadrey tegen Meta las de course de samenvattingen van het Amerikaanse Copyright Office en van advocatenkantoren, niet het oordeel zelf."),
        L.watch_out("Een lange gedeelde reeks is bewijs van kopiëren, geen oordeel. Een rechter vraagt nog steeds welk werk gekopieerd is, of het werk beschermd is, en of fair use de kopie toestaat. De outputs van deze les zijn bedacht en kort; echte tests van onthouden tekst gebruiken veel langere teksten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een Amerikaanse zaak over fair use en AI te lezen, zoals de course het vereenvoudigt:

    1. Wat is er gekopieerd, en waar kwamen de kopieën vandaan: gekocht of illegaal gedownload?
    2. Het doel: voegt het gebruik iets nieuws toe, met een ander doel, of neemt het gebruik de plaats van het origineel in? Is het gebruik commercieel?
    3. Het werk: is het werk creatief, zoals een roman, of gaat het vooral om feiten?
    4. De hoeveelheid: hoeveel van het werk is gebruikt, tegenover het hele werk?
    5. De markt: neemt het gebruik verkopen of licenties van het origineel af?
    6. De output: reproduceert wat het model geeft het werk? Meet de langste gekopieerde reeks.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SOURCE` is de tekst van de course, en `C.OUTPUTS` bevat de vijf outputs. De cel knipt de tekst in woorden, en laat de eerste zes woorden zien, het aantal woorden en het aantal outputs, de eerste twee reeksen van 3 woorden, en de tweede output. Voer de cel uit.
    """)
    return


@app.cell
def example_fair_use():
    _words = C.SOURCE.split()
    print(_words[:6])
    print(len(_words), len(C.OUTPUTS))
    print(_words[0:3], _words[1:4])
    print(C.OUTPUTS[1])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.SOURCE.split()` geeft een lijst van `36` woorden, te beginnen met `['the', 'old', 'lighthouse', 'keeper', 'climbed', 'the']`. `_words[0:3]` is de reeks van 3 woorden vanaf plaats 0, en `_words[1:4]` de volgende reeks, één woord verder. Een tekst van 36 woorden heeft 36 − 3 + 1 = 34 reeksen van 3 woorden. De tweede output begint met `the ships passed safely along the`: zes woorden op een rij, ook te vinden in `C.SOURCE`. In Oefening 1 geeft `runs` elke reeks van `n` woorden; in Oefening 2 telt `shared` de reeksen van een output met een plek in de bron; in Oefening 3 geeft `longest_run` de lengte van de langste gekopieerde reeks.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_runs():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Elke reeks van n woorden

        `runs(text, n)` geeft elke reeks van `n` woorden op een rij uit de tekst `text`, op volgorde: voor elke plaats `i` waar een reeks van `n` woorden past, de lijst met de `n` woorden vanaf plaats `i`. De eerste regel, `words = text.split()`, knipt `text` al in woorden. Vervang de `...` door een list comprehension met de reeksen.

        De check roept `runs("every night the ships", 2)` aan, en dat moet `[["every", "night"], ["night", "the"], ["the", "ships"]]` geven. Daarna `runs("light the lamp", 2)`, dat `[["light", "the"], ["the", "lamp"]]` moet geven. Daarna meer gevallen, met reeksen van 1, 3, 4 en 5 woorden, en een reeks die langer is dan de tekst, erbij.
        """),
        L.task("Laat `runs` voor elke plaats waar `n` woorden passen de `n` woorden vanaf deze plaats geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_runs():
    box_runs = L.code_box("runs", lines=4)
    box_runs
    return (box_runs,)


@app.cell(hide_code=True)
def check_runs(box_runs):
    result_runs = L.check("runs", box_runs.value)
    result_runs
    return (result_runs,)


@app.cell(hide_code=True)
def hints_runs():
    L.hints(
        "runs",
        [
            "Een reeks is een slice van `words`: de reeks begint op plaats `i` en bevat `n` woorden. Welke plaatsen `i` hoort `range` te geven, zodat de laatste reeks nog `n` woorden heeft? `len(words)` is het aantal woorden.",
            "Controleer met de hand met `\"every night the ships\".split()`: 4 woorden geven 4 − 2 + 1 = 3 reeksen van 2 woorden, vanaf de plaatsen 0, 1 en 2. De check verwacht dus `[[\"every\", \"night\"], [\"night\", \"the\"], [\"the\", \"ships\"]]`.",
            "`    return [words[i:i + ___] for i in range(len(___) - ___ + 1)]`",
        ],
        why="`[words[i:i + n] for i in range(len(words) - n + 1)]` geeft een reeks voor elke plaats `i` van 0 tot en met `len(words) - n`, de laatste plaats waar nog `n` woorden passen. De check laat eerst gevallen zien waarin elke reeks 2 woorden heeft, zodat een `range` tot `len(words) - 1` alleen pas bij de andere gevallen fout gaat, zoals bij `runs(\"light the lamp\", 3)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shared():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel reeksen kopieerde de output?

        `shared(output, source, n)` telt hoeveel reeksen van `n` woorden uit de tekst `output` ook in de tekst `source` staan. Elke plaats in `output` telt mee, ook als de output een reeks twee keer kopieert. `runs` is gegeven: de oplossing van de course voor Oefening 1. Vervang de `...` door het aantal reeksen van `output` met een plek in de reeksen van `source`.

        De check roept `shared(C.OUTPUTS[0], C.SOURCE, 3)` aan, en dat moet `11` geven. Daarna `shared(C.OUTPUTS[1], C.SOURCE, 2)`, dat `5` moet geven. Daarna meer gevallen, met reeksen van 1 en 5 woorden, en een output die een reeks herhaalt, erbij.
        """),
        L.task("Laat `shared` de reeksen van `n` woorden van `output` tellen met een plek in de reeksen van `source`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shared():
    box_shared = L.code_box("shared", lines=3)
    box_shared
    return (box_shared,)


@app.cell(hide_code=True)
def check_shared(box_shared):
    result_shared = L.check("shared", box_shared.value)
    result_shared
    return (result_shared,)


@app.cell(hide_code=True)
def hints_shared():
    L.hints(
        "shared",
        [
            "Door welke reeksen loop je: de reeksen van `output` of de reeksen van `source`? Een comprehension kan elke `run` uit `runs(output, n)` houden als de `run` `in` de lijst met reeksen van `source` staat, en `len` telt wat de comprehension houdt.",
            "Controleer met de hand met `C.OUTPUTS[0]`: de eerste 13 woorden, tot en met `light the lamp`, staan in `C.SOURCE`, en zo ook de eerste 11 reeksen van 3 woorden; de laatste drie reeksen niet. De check verwacht dus `11`.",
            "`    return len([run for run in runs(___, n) if run ___ runs(___, n)])`",
        ],
        why="`len([run for run in runs(output, n) if run in runs(source, n)])` telt elke plaats in `output` waar een reeks begint met een plek in `source`. De check laat eerst gevallen zien waarin geen reeks twee keer voorkomt, zodat door de reeksen van `source` lopen alleen pas bij de andere gevallen fout gaat, zoals bij `C.OUTPUTS[4]`, met twee keer `the ships passed`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_longest():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De langste gekopieerde reeks

        `longest_run(output, source)` geeft de lengte van de langste reeks woorden op een rij, gedeeld door de teksten `output` en `source`, en `0` als de teksten geen enkel woord delen. De functie begint met `n = 0`, en de `while` telt 1 op bij `n` zolang de twee teksten een reeks van `n + 1` woorden delen. Een gedeelde reeks van 5 woorden bevat gedeelde reeksen van 4 woorden, dus werkt optellen met één woord tegelijk. `shared` is gegeven: de oplossing van de course voor Oefening 2, en ook `runs` is gegeven. Vervang de `...` door deze voorwaarde.

        De check roept `longest_run(C.OUTPUTS[0], C.SOURCE)` aan, en dat moet `13` geven. Daarna `longest_run(C.OUTPUTS[1], C.SOURCE)`, dat `6` moet geven. Daarna meer gevallen, met een output die pas bij het derde woord begint te kopiëren, een output die niets kopieert, en de twee teksten andersom, erbij.
        """),
        L.task("Laat de `while` van `longest_run` doorgaan zolang `output` en `source` een reeks van `n + 1` woorden delen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_longest():
    box_longest_run = L.code_box("longest_run", lines=6)
    box_longest_run
    return (box_longest_run,)


@app.cell(hide_code=True)
def check_longest(box_longest_run):
    result_longest_run = L.check("longest_run", box_longest_run.value)
    result_longest_run
    return (result_longest_run,)


@app.cell(hide_code=True)
def hints_longest():
    L.hints(
        "longest_run",
        [
            "De `while` gaat door zolang de voorwaarde `True` is. `shared(output, source, k)` telt de gedeelde reeksen van `k` woorden: naar welke `k` hoort de voorwaarde te vragen als er al `n` woorden op een rij gedeeld zijn, en groter dan wat hoort het aantal te zijn?",
            "Controleer met de hand met `C.OUTPUTS[1]`: `shared(C.OUTPUTS[1], C.SOURCE, 6)` geeft `1`, voor `the ships passed safely along the`, en `shared(C.OUTPUTS[1], C.SOURCE, 7)` geeft `0`. De check verwacht dus `6`.",
            "`    while shared(___, ___, ___) > 0:`",
        ],
        why="`shared(output, source, n + 1) > 0` is `True` zolang de twee teksten een reeks van `n + 1` woorden delen, en zo stopt de `while` bij de lengte van de langste gedeelde reeks. De check laat eerst gevallen zien waarin beide outputs met de gekopieerde woorden beginnen, zodat naar het begin van de output kijken alleen pas bij de andere gevallen fout gaat, zoals bij `C.OUTPUTS[2]`: deze output begint met `a quiet`, en kopieert daarna 10 woorden.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Waarom Meta won

    Twee dagen na rechter Alsup oordeelde rechter Chhabria over de boeken waarop Meta Llama trainde.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="In Kadrey tegen Meta vond rechter Chhabria op 25 juni 2025 dat het trainen van Llama op boeken fair use was. Waarom, volgens de samenvatting van het Amerikaanse Copyright Office?",
        options={
            "bought": "Meta had elk boek voor de training gekocht",
            "always": "AI-modellen trainen op boeken is in de VS altijd fair use",
            "right": "De auteurs brachten geen bewijs dat Llama de markt voor de boeken schaadde",
            "research": "Llama gaf lange passages uit de boeken terug, alleen aan onderzoekers, en dat telt als onderzoek volgens de doelen in de wet",
        },
        correct="right",
        why={
            "right": "Goed: zonder bewijs van marktverwatering wogen de factoren per saldo in het voordeel van fair use, en Llama gaf geen betekenisvol deel van de boeken terug. Wat zou een output met lange passages uit de boeken veranderen?",
            "bought": "Meta downloadde de boeken uit schaduwbibliotheken, en won toch over de training. Wat ontbrak in de zaak van de auteurs?",
            "always": "De rechter besliste over deze ene zaak op het bewijs, en noemde schade aan de markt door een stroom vergelijkbare werken mogelijk relevant, zelfs zeer relevant. Wat ontbrak hier?",
            "research": "De samenvatting zegt het omgekeerde: Llama gaf op vragen van gebruikers geen betekenisvol deel van de werken van de auteurs terug. Wat ontbrak nog meer in de zaak van de auteurs?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI voor de rechter: de rechtszaken over auteursrecht](/course/open/law-copyright-lawsuits?lang=nl) zag je dat het hof van beroep voor het Derde Circuit fair use afwees voor een zoekprogramma zonder generatieve AI, en dat de New York Times nog wacht op een oordeel over de claims over output. In [Tekst: strings](/course/open/py-strings?lang=nl) telde `len` de tekens van een string; hier knipte `.split()` een tekst in woorden, en gaven slices van deze lijst de reeksen. In juni 2025 vonden twee rechters het trainen op boeken fair use: rechter Alsup behalve voor het bewaren van illegale kopieën, en rechter Chhabria omdat de auteurs geen bewijs van schade aan de markt brachten. Geen van beide oordelen ging over output die kopieert. Met je `runs` geven 8 woorden 6 reeksen van 3 woorden. Met je `shared` deelt de eerste output 11 van de 14 reeksen van 3 woorden met de bron. Met je `longest_run` kopieert deze output 13 woorden op een rij, en de vierde output niets: een maat voor kopiëren, geen oordeel. In *Tekst- en datamining: de uitzonderingen in de EU en de opt-out* zie je hoe de EU met training omgaat, met uitzonderingen en een manier voor rechthebbenden om zich af te melden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_longest_run, result_runs, result_shared):
    L.wrap_up(result_runs, result_shared, result_longest_run, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
