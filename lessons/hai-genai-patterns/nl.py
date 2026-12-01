# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-genai-patterns. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-genai-patterns", "nl")
    C = L.checks   # ask_first en own_share, de verzonnen plannen en teksten, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Aanwijzen, praten of uitbesteden: stijlen van interactie](/course/open/hai-interaction-styles?lang=nl) en [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hidden():
    quick_hidden = L.choice(
        "quick-hidden",
        question="Een spraakassistent kent 12 commando's, en een huishouden vindt er 3 van in een week praten. Wat verklaart dat het best?",
        options={
            "right": "Niets op de assistent laat zien welke commando's er zijn",
            "lazy": "Het huishouden probeerde het nauwelijks",
            "few": "De assistent kent te weinig commando's",
            "natural": "Praten is natuurlijk, dus vond het huishouden elk commando dat het nodig had, en de andere 9 zijn nutteloos",
        },
        correct="right",
        why={
            "right": "Goed: bij natuurlijke interactie blijven de mogelijkheden verborgen, en moeten mensen raden wat werkt. Een chatvenster met een language model heeft hetzelfde probleem. Hoe zou een chatvenster kunnen laten zien wat het model kan?",
            "lazy": "Huishouden c probeerde het 8 keer, en vond 2 commando's. Wat ontbrak het huishouden? Zie [Aanwijzen, praten of uitbesteden: stijlen van interactie](/course/open/hai-interaction-styles?lang=nl).",
            "few": "Met 12 commando's viel er meer te vinden dan de huishoudens vonden. Wat hield de andere commando's uit het zicht? Zie [Aanwijzen, praten of uitbesteden: stijlen van interactie](/course/open/hai-interaction-styles?lang=nl).",
            "natural": "Praten voelt makkelijk, alleen kan een huishouden geen commando gebruiken dat het nooit vindt. Wat verbergt praten? Zie [Aanwijzen, praten of uitbesteden: stijlen van interactie](/course/open/hai-interaction-styles?lang=nl).",
        },
    )
    quick_hidden
    return (quick_hidden,)


@app.cell(hide_code=True)
def quick_check_loop():
    quick_loop = L.choice(
        "quick-loop",
        question="Wat maakt van een language model een agent?",
        options={
            "answer": "Het beantwoordt één vraag",
            "right": "Het werkt in een loop naar een doel: het kiest een tool, ziet de uitkomst en kiest opnieuw",
            "big": "Het heeft heel veel parameters",
            "free": "Het werkt zonder enige grens, want een stappenlimiet zou het stoppen voordat het doel bereikt is en het nutteloos maken",
        },
        correct="right",
        why={
            "right": "Goed: een agent handelt, stap voor stap, en doet meer dan antwoorden. In deze les stopt zo'n agent bij sommige stappen om eerst de gebruiker te vragen. Bij welke stappen zou jij gevraagd willen worden?",
            "answer": "Een model dat één vraag beantwoordt is een chatbot, aan één kant van het autonomiespectrum. Wat doet een agent naast antwoorden? Zie [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl).",
            "big": "Grootte maakt geen agent: een klein model kan ook een agent zijn. Wat voegt de agent loop toe? Zie [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl).",
            "free": "Een stappenlimiet stopt een agent die maar doorgaat, zoals een agent die steeds dezelfde tool call herhaalt. Wat doet een agent in de loop? Zie [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl).",
        },
    )
    quick_loop
    return (quick_loop,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Language models schrijven vloeiende tekst en code, en duiken op in veel vormen: in een eigen chatvenster, in de tools die mensen al gebruiken, als agents die namens iemand handelen, en zelfs als schermen die het model zelf tekent. Elke vorm geeft de mens een andere rol: vragen, overnemen of negeren, goedkeuren, of kijken. In [Aanwijzen, praten of uitbesteden: stijlen van interactie](/course/open/hai-interaction-styles?lang=nl) zag je drie stijlen van interactie. Generatieve AI mengt de drie stijlen tot nieuwe patronen, en elk patroon bepaalt wie de pen vasthoudt: de mens of het model.

    **Een voorbeeld uit het dagelijks leven.** Op het toetsenbord van een telefoon verschijnt vaak het volgende woord boven de toetsen terwijl je typt. Je kunt erop tikken, of verder typen. Elke tik bespaart een beetje tijd, en elk aangetikt woord is een woord dat je niet zelf koos.
    """)
    return


@app.cell(hide_code=True)
def predict_copilot():
    guess_copilot = L.guess(
        "copilot",
        question="In een studie werden 95 professionele programmeurs ingehuurd om zo snel mogelijk een HTTP-server in JavaScript te schrijven. 45 van de programmeurs kregen GitHub Copilot, dat code voorstelt in de editor terwijl je typt, en 50 werkten zonder. Hoeveel tijd had de groep met Copilot gemiddeld nodig, vergeleken met de groep zonder? Antwoord voordat je verder leest.",
        options={
            "same": "Ongeveer even lang",
            "ninety": "Ongeveer 90% van de tijd",
            "right": "Minder dan de helft van de tijd",
            "longer": "Langer, want elk voorstel lezen en controleren kost tijd",
        },
        reveal="**Minder dan de helft van de tijd.** In de studie van Peng en anderen (2023) had de groep met Copilot gemiddeld 71,17 minuten nodig, en de groep zonder 160,89 minuten: 55,8% sneller, schrijven de auteurs. De programmeurs schatten zelf een winst van 35%, minder dan de studie mat. En de studie keek niet naar de kwaliteit van de code.",
    )
    guess_copilot
    return (guess_copilot,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Chat.** In een chatvenster typ je een vraag in gewone zinnen, en het model antwoordt eronder. Dit is natuurlijke interactie, zoals in [Aanwijzen, praten of uitbesteden: stijlen van interactie](/course/open/hai-interaction-styles?lang=nl): makkelijk om te beginnen, terwijl verborgen blijft wat het model kan. De chat staat in een eigen venster, los van je werk: je kopieert het antwoord naar je brief, je code of je spreadsheet, en controleert het daar.
        """),
        mo.md(r"""
        **Copilot.** Een copilot werkt in de tool die je al gebruikt. In een code-editor toont de copilot de code die het model verwacht, in een lichtere kleur achter de cursor: één toets neemt het voorstel over, en verder typen negeert het. Je blijft in je eigen werk, en het model stelt kleine stukken voor, en jij beoordeelt elk stuk apart. In de studie van de gok gaven Peng en anderen (2023) 45 van 95 ingehuurde programmeurs GitHub Copilot, en de groep met Copilot was klaar in gemiddeld 71,17 minuten, tegen 160,89 minuten zonder. Programmeurs met minder ervaring, oudere programmeurs en programmeurs die per dag meer uren programmeren hadden er het meeste aan, schrijven de auteurs. De taak was één server in één programmeertaal, en de studie keek niet naar de kwaliteit van de code. Het **copilotpatroon** is een manier van werken met AI waarbij een assistent werkt in de tool die iemand al gebruikt, zoals een code-editor, en het volgende stuk werk voorstelt, dat iemand met één toets overneemt of negeert door verder te typen.
        """),
        mo.md(r"""
        **Samen schrijven.** In CoAuthor lieten Lee, Liang en Yang (2022) mensen verhalen en betogen schrijven met een language model: 63 schrijvers en vier exemplaren van GPT-3, in 1445 schrijfsessies. Met de Tab-toets vroeg een schrijver om voorstellen, en kreeg een lijst van vijf. De schrijvers konden voorstellen overnemen of wegklikken, en overgenomen voorstellen of eerdere tekst aanpassen, in elke volgorde. De mens houdt de pen vast: het model stelt voor, en de mens beslist wat blijft. Toch doen de voorstellen meer dan typwerk besparen. Jakesch en anderen (2023) lieten 1506 deelnemers een bericht schrijven over de vraag of sociale media goed zijn voor de samenleving: sommigen met een model dat sociale media steunde, sommigen met een model dat er kritisch over was, en sommigen zonder model. Met het steunende model betoogden deelnemers 2,04 keer zo vaak dat sociale media goed zijn als zonder model. En in een vragenlijst achteraf was de mening van de deelnemers verschoven: 45% van de deelnemers met het steunende model vond sociale media goed voor de samenleving, tegen 35% van de deelnemers zonder model. De auteurs noemen dit verborgen overtuiging door language models, latent persuasion. **Samen schrijven** is het schrijven van een tekst samen met een language model, waarbij het model woorden of zinnen voorstelt, en de mens elk voorstel overneemt, aanpast of afwijst en het laatste woord houdt over wat de tekst zegt.
        """),
        mo.md(r"""
        **Agents die eerst vragen.** Een agent werkt in een loop naar een doel, zoals in [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl): de agent kiest een tool, ziet de uitkomst, en kiest de volgende stap. Een white paper van OpenAI over het besturen van zulke agents merkt op dat sommige beslissingen te belangrijk kunnen zijn om aan agents over te laten, zoals op eigen houtje een grote financiële transactie starten zonder weg terug. Gebruikers zulke stappen eerst laten goedkeuren noemt de paper een gangbare manier om ernstige fouten van agents te beperken. Zo'n stop heet een approval step. Toch heeft vragen een prijs: wie veel beslissingen moet goedkeuren, moet elke goedkeuring snel geven, en kan er dan minder goed over nadenken. De paper laat open hoe je voorkomt dat goedkeuren een automatisme wordt, een stempel dat je zet zonder te lezen. Een agent vraagt het best bij de stappen die ertoe doen, zoals betalen of versturen, en niet bij elke stap.
        """),
        mo.md(r"""
        **Gegenereerde interfaces.** Een model kan ook zelf het scherm tekenen. Leviathan en anderen (2025), bij Google Research, beschrijven generative UI als een mogelijkheid waarbij een AI-model niet alleen inhoud maakt, ook een hele gebruikerservaring. Een vraag over een reis kan dan een pagina krijgen met een kaart, een tabel en knoppen, gemaakt voor één vraag. In tests hadden menselijke beoordelaars een sterke voorkeur voor zulke pagina's boven gewone antwoorden van een LLM, alleen scoorden sites die menselijke experts ontwierpen nog hoger. De auteurs voegen eraan toe dat de snelheid niet meetelde in de vergelijking, en dat het maken soms een minuut of langer duurt, met af en toe fouten in de uitkomst.

        De afbeelding toont de vijf patronen naast elkaar, met verzonnen voorbeelden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De patronen verschillen in wie de pen vasthoudt. In een chat kopieer je wat je kiest. Met een copilot en bij samen schrijven stelt het model voor, en beslis jij stuk voor stuk. Een agent handelt zelf, en de mens beslist alleen bij de approval steps. Een gegenereerde interface bepaalt zelfs wat je ziet.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **copilotpatroon** | KOO-pai-lut-paa-troon | een manier van werken met AI waarbij een assistent werkt in de tool die iemand al gebruikt, zoals een code-editor, en het volgende stuk werk voorstelt, dat iemand met één toets overneemt of negeert door verder te typen | `if key == "tab":` |
        | **samen schrijven** | SAA-mun SCHREI-vun | het schrijven van een tekst samen met een language model, waarbij het model woorden of zinnen voorstelt, en de mens elk voorstel overneemt, aanpast of afwijst en het laatste woord houdt over wat de tekst zegt | `own_share(pieces)` |
        """),
        L.watch_out("De agent met de plannen, stappen en prijzen, de samen geschreven teksten, de toetsen van het uitgewerkte voorbeeld en de school van Oefening 3 zijn verzonnen door de course. De studies en de getallen van de studies zijn echt, zoals de 95 ingehuurde programmeurs, de 1506 mensen die een bericht schreven, en de 1445 schrijfsessies van CoAuthor."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kies je een patroon voor een onderdeel van een product met generatieve AI:

    1. Draait het om het eigen werk van iemand, zoals code of een brief? Zet het model dan in de eigen tool, als copilot: voorstellen die één toets overneemt en verder typen negeert.
    2. Gebruik een chat voor vragen die los staan van één stuk werk, en maak het makkelijk om het antwoord in het werk te krijgen.
    3. Laat een agent zelf handelen bij stappen die weinig kosten en terug te draaien zijn. Voeg een approval step toe bij stappen die geld kosten, iets versturen of niet terug te draaien zijn, en vraag zo weinig dat elke vraag echte aandacht krijgt.
    4. Laat bij samen schrijven de mens de pen houden: toon voorstellen één voor één, en houd bij welke woorden van het model kwamen.
    5. Let op de voorkeur van het model: de voorstellen kunnen verschuiven wat mensen schrijven, en wat mensen denken.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een verzonnen programmeur werkt met een copilot en krijgt in een uur 8 voorstellen. De lijst `keys` bevat wat de programmeur bij elk voorstel indrukte: `"tab"` neemt het voorstel over, `"type"` typt verder en negeert het, en `"esc"` klikt het weg. De loop telt hoeveel voorstellen de programmeur overnam. Voer de cel uit.
    """)
    return


@app.cell
def example_keys():
    keys = ["tab", "type", "tab", "tab", "esc", "type", "tab", "type"]
    accepted = 0
    for key in keys:
        if key == "tab":
            accepted = accepted + 1
    print(accepted)
    print(accepted / len(keys))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De programmeur nam 4 van de 8 voorstellen over, de helft: elk een kleine keuze, in een seconde gemaakt. In Oefening 1 schrijf je wanneer een verzonnen agent stopt om de gebruiker te vragen, voordat de agent handelt. In Oefening 2 tel je hoeveel van een samen geschreven tekst de schrijver zelf typte: hoe zit het met een voorstel dat de schrijver aanpaste?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_ask_first():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een agent die eerst vraagt

        Een verzonnen agent voert een plan uit, stap voor stap. Elke stap in `steps` is een tuple `(name, euros, undo)`: de naam, wat de stap kost in euro, en `True` als de stap terug te draaien is. `for name, euros, undo in steps:` geeft elke waarde van een stap een eigen naam, zoals `x, y = point` dat doet. `ask_first(steps, limit)` geeft de namen van de stappen waarbij de agent stopt en eerst de gebruiker vraagt: elke stap die meer kost dan `limit`, en elke stap die niet terug te draaien is. `asks` verzamelt de namen, met `asks.append(name)`. Vervang de `...` door de test.

        De check roept `ask_first([("search", 0, True), ("book", 120, False), ("note", 0, True)], 50)` aan, en dat moet `["book"]` geven. Daarna `ask_first([("hold", 0, True), ("hotel", 90, True), ("pay", 200, False)], 50)`, dat `["hotel", "pay"]` moet geven, en `ask_first([("look", 0, True), ("list", 5, True)], 50)`, dat `[]` moet geven. Daarna meer gevallen, met de drie verzonnen plannen van de afbeelding erbij.
        """),
        L.task("Vraag bij elke stap die meer kost dan de grens of niet terug te draaien is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_ask_first():
    box_ask_first = L.code_box("ask_first", lines=7)
    box_ask_first
    return (box_ask_first,)


@app.cell(hide_code=True)
def check_ask_first(box_ask_first):
    result_ask_first = L.check("ask_first", box_ask_first.value)
    result_ask_first
    return (result_ask_first,)


@app.cell(hide_code=True)
def hints_ask_first():
    L.hints(
        "ask_first",
        [
            "`euros` is wat één stap kost, `limit` het meeste dat de agent mag uitgeven zonder te vragen, en `undo` is `True` als de stap terug te draaien is. `a or b` is waar als minstens één van de twee waar is, en `not undo` is waar als `undo` onwaar is.",
            "Controleer met de hand met `ask_first([(\"deposit\", 50, True), (\"send\", 0, False)], 50)`: de aanbetaling kost precies 50, niet meer dan de grens, en is terug te draaien, en de agent gaat door. Versturen is gratis, alleen niet terug te draaien, en de agent vraagt. De check verwacht dus `[\"send\"]`.",
            "`        if ___:`",
        ],
        why="`euros > limit or not undo` is waar voor een stap die meer kost dan de grens, en voor een stap die niet terug te draaien is, ook een gratis stap. Met alleen `euros > limit` verstuurt de agent iets of betaalt een klein bedrag zonder te vragen, en dat is niet terug te draaien.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_own_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat de schrijver typte

        Bij samen schrijven groeit een tekst stuk voor stuk. Elk stuk in `pieces` is een tuple `(source, words)`. `source` is `"typed"` voor woorden die de schrijver typte, `"accepted"` voor een voorstel van het model dat de schrijver overnam zoals het was, en `"edited"` voor een voorstel dat de schrijver overnam en daarna aanpaste; `words` is het aantal woorden van het stuk. `own_share(pieces)` geeft het deel van alle woorden dat de schrijver typte. `total` telt alle woorden, met `total = total + words`, en `own` de getypte woorden, met `own = own + words`. De `return`-regel deelt `own` door `total`. Vervang de `...` door de test.

        De check roept `own_share([("typed", 30), ("accepted", 10)])` aan, en dat moet `0.75` geven. Daarna `own_share([("accepted", 12), ("typed", 20), ("accepted", 8)])`, dat `0.5` moet geven, en `own_share([("accepted", 25)])`, dat `0.0` moet geven. Daarna meer gevallen, met de drie verzonnen teksten van de afbeelding erbij.
        """),
        L.task("Tel de woorden van de stukken die de schrijver typte."),
    ])
    return


@app.cell(hide_code=True)
def exercise_own_share():
    box_own_share = L.code_box("own_share", lines=9)
    box_own_share
    return (box_own_share,)


@app.cell(hide_code=True)
def check_own_share(box_own_share):
    result_own_share = L.check("own_share", box_own_share.value)
    result_own_share
    return (result_own_share,)


@app.cell(hide_code=True)
def hints_own_share():
    L.hints(
        "own_share",
        [
            "`source` zegt waar een stuk vandaan komt, `words` hoeveel woorden het stuk heeft, en `own` houdt bij hoeveel woorden de schrijver tot nu toe typte. `==` vraagt of twee waarden gelijk zijn, en werkt ook op tekst.",
            "Controleer met de hand met `own_share([(\"edited\", 40), (\"typed\", 10), (\"accepted\", 50)])`: de schrijver typte 10 van de 100 woorden, en de 40 aangepaste woorden begonnen als woorden van het model. De check verwacht dus `0.1`.",
            "`        if ___:`",
        ],
        why="`source == \"typed\"` is alleen waar voor de stukken die de schrijver typte. `source != \"accepted\"` telt ook de aangepaste voorstellen mee, en geeft 0,5 in plaats van 0,1 voor het geval van de tweede hint.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een school en een model

    Gebruik wat je las over samen schrijven, en wat de afbeelding van Oefening 2 liet zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_school():
    choice_which = L.choice(
        "which",
        question="Op een verzonnen school schrijven leerlingen een betoog over een omstreden vraag, met voorstellen van een language model in de editor. Waar moet de school het scherpst op letten?",
        options={
            "speed": "Dat de voorstellen snel komen",
            "right": "Dat de voorkeur van het model kan verschuiven wat leerlingen schrijven en denken",
            "length": "Dat de betogen langer worden",
            "none": "Niets, want leerlingen die elk voorstel zelf overnemen of wegklikken houden altijd een eigen mening",
        },
        correct="right",
        why={
            "right": "Goed: in de studie van Jakesch en anderen maakte een model met een voorkeur de kans groter dat mensen de kant van het model kozen, en verschoof de mening van mensen in een vragenlijst achteraf, ook al kon iedereen elk voorstel wegklikken. Wat zou de school kunnen doen, zoals elke leerling het eigen getypte deel laten zien?",
            "speed": "Snelheid doet er weinig toe bij een betoog over een omstreden vraag. Wat vond de studie met 1506 schrijvers over de voorkeur van een model?",
            "length": "Lengte zegt weinig over de mening in een betoog. Wat vond de studie met 1506 schrijvers over de voorkeur van een model?",
            "none": "In de studie van Jakesch en anderen kon iedereen elk voorstel overnemen of wegklikken, en toch schoven berichten en meningen op naar de kant van het model. Wat betekent dat voor de leerlingen?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Aanwijzen, praten of uitbesteden: stijlen van interactie](/course/open/hai-interaction-styles?lang=nl) zag je directe manipulatie, interface-agents en natuurlijke interactie. Generatieve AI mengt de drie stijlen. Een chat is natuurlijke interactie, een copilot zet voorstellen in het werk waar je naar wijst, en een agent uit [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl) handelt voor je, met approval steps waar het ertoe doet: met je `ask_first` vroeg de agent 7 keer in 16 stappen bij een grens van 50 euro, en 10 keer bij een grens van 0. Bij samen schrijven houdt de mens de pen vast, en je `own_share` liet zien hoeveel van elke tekst de schrijver zelf typte: 25% van het essay. In *Een gesprek ontwerpen: beurten, herstel en fallback* ontwerp je hoe een systeem dat praat de beurten verdeelt, en wat het doet als het iets verkeerd begrijpt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_ask_first, result_own_share):
    L.wrap_up(result_ask_first, result_own_share, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
