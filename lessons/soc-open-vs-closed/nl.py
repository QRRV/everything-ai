# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-open-vs-closed. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-open-vs-closed", "nl")
    C = L.checks   # score, open_count en openwashed, de zeven verzonnen modellen met de claims, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) en [Licenties voor modellen en data: open weights, RAIL en open source AI](/course/open/law-model-licenses?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hhi():
    quick_hhi = L.choice(
        "quick-hhi",
        question="Een markt heeft twee bedrijven, één met 60% en één met 40%. Wat is de Herfindahl-index van deze markt?",
        options={
            "sum": "100, de twee aandelen opgeteld",
            "right": "5.200, want 3.600 plus 1.600 punten",
            "product": "2.400, de twee aandelen vermenigvuldigd",
            "most": "10.000, want twee bedrijven zijn bijna een monopolie, en dan is de index op het hoogst",
        },
        correct="right",
        why={
            "right": "Goed: 60 × 60 is 3.600 en 40 × 40 is 1.600, samen 5.200: sterk geconcentreerd. Zou het veel veranderen als één van de twee bedrijven het eigen model weggeeft?",
            "sum": "De aandelen van een hele markt zijn samen altijd 100. Wat doet de index eerst met elk aandeel? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
            "product": "De index vermenigvuldigt de aandelen niet met elkaar. Wat doet de index met elk aandeel? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
            "most": "10.000 is de index van één bedrijf met de hele markt. Hoeveel punten geven een bedrijf van 60% en een bedrijf van 40%? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
        },
    )
    quick_hhi
    return (quick_hhi,)


@app.cell(hide_code=True)
def quick_check_osaid():
    quick_osaid = L.choice(
        "quick-osaid",
        question="Een release deelt de weights onder Apache-2.0, maar geen code en geen informatie over de data. Voldoet de release aan de Open Source AI Definition?",
        options={
            "free": "Ja, want Apache-2.0 is een vrije licentie",
            "right": "Nee: de definitie vraagt ook de code en de data-informatie",
            "weights": "Ja, want iedereen kan de weights downloaden",
            "money": "Nee, want Apache-2.0 staat gebruik voor geld toe, en volgens de definitie mag een model alleen zonder winst gebruikt worden",
        },
        correct="right",
        why={
            "right": "Goed: open weights alleen voldoen niet aan de definitie, want de definitie vraagt de weights, de volledige code en de data-informatie. Hoeveel modellen met de naam open delen alle drie?",
            "free": "Een vrije licentie is één van de voorwaarden, niet alle voorwaarden. Wat vraagt de definitie nog meer? Zie [Licenties voor modellen en data: open weights, RAIL en open source AI](/course/open/law-model-licenses?lang=nl).",
            "weights": "Open weights betekent dat iedereen de weights kan downloaden, en zegt niets over de code of de data. Wat vraagt de definitie nog meer? Zie [Licenties voor modellen en data: open weights, RAIL en open source AI](/course/open/law-model-licenses?lang=nl).",
            "money": "De definitie staat gebruik voor elk doel toe, ook voor geld. Wat ontbreekt er aan de release? Zie [Licenties voor modellen en data: open weights, RAIL en open source AI](/course/open/law-model-licenses?lang=nl).",
        },
    )
    quick_osaid
    return (quick_osaid,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) hadden een paar bedrijven de compute, de data en de mensen voor de grootste modellen. In [Licenties voor modellen en data: open weights, RAIL en open source AI](/course/open/law-model-licenses?lang=nl) legde een licentie vast wat anderen met een model mogen doen, en vroeg de Open Source AI Definition om de weights, de code en informatie over de data. Spreidt het open uitbrengen van een model de macht van deze paar bedrijven? Sommige makers houden een model gesloten, achter een app of een API; andere makers zetten de weights online voor iedereen. In deze les zie je wat open modellen mogelijk maken, hoe vaak een model met de naam open maar in één deel open is, en hoe onderzoekers openheid deel voor deel scoren.

    **Een voorbeeld uit het dagelijks leven.** Eén bakker verkoopt je een brood, een tweede bakker geeft het recept weg, en een derde bakker geeft het recept, zegt waar het meel vandaan komt en laat zien hoe de oven staat. Alleen met wat de derde bakker geeft, bak je zelf hetzelfde brood.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_open = L.guess(
        "open",
        question="In 2024 bekeken onderzoekers van de Radboud Universiteit 45 modellen voor tekst en voor afbeeldingen uit tekst, allemaal open volgens de makers. Welke makers deelden het meest van wat openheid vraagt? Antwoord voordat je verder leest.",
        options={
            "big": "De grootste bedrijven, zoals Meta, Microsoft en Mistral",
            "right": "Kleinere spelers, zoals AllenAI met OLMo en BigScience met BloomZ",
            "same": "Alle makers ongeveer evenveel",
            "none": "Geen enkele maker: geen model deelde meer dan de weights, want met de data of de code zou een concurrent een model binnen een paar weken kunnen namaken",
        },
        reveal="**Kleinere spelers.** Volgens de universiteit van de onderzoekers gaan kleinere spelers zoals AllenAI (met OLMo) en BigScience en HuggingFace (met BloomZ) vaak een stap verder. Grote bedrijven zoals Meta, Microsoft en Mistral gebruiken volgens dezelfde pagina het woord open source voor modellen met veel minder open delen.",
    )
    guess_open
    return (guess_open,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Open en gesloten.** Een gesloten model draait alleen op de computers van de maker: je bereikt het model via een app of een API, en de maker bepaalt wie het model mag gebruiken, waarvoor en tegen welke prijs, en kan het model veranderen of uitzetten. Een open model kun je downloaden: de weights draaien op je eigen computer, en daar kun je het model bestuderen en aanpassen. David Gray Widder, Meredith Whittaker en Sarah Myers West noemen drie mogelijkheden van open AI: transparantie, hergebruik en uitbreiding. Je kunt naar binnen kijken, het model opnieuw gebruiken, en erop voortbouwen.

        **Openheid heeft delen.** Open is geen schakelaar met twee standen. Andreas Liesenfeld en Mark Dingemanse van de Radboud Universiteit zien openheid niet als alles of niets: openheid bestaat uit delen. Een model heeft weights, code, training data, papers en documentatie, en een licentie, en een maker kan een paar delen openen en de rest gesloten houden. In 2023 vergeleken de twee onderzoekers modellen met de ambitie om ChatGPT te evenaren. Weinig makers deelden de instruction tuning, en zorgvuldige wetenschappelijke documentatie was zeldzaam.

        **Openwashing.** In 2024 bekeken de onderzoekers 45 modellen voor tekst en voor afbeeldingen uit tekst, allemaal open volgens de makers. Volgens de onderzoekers halen sommige makers lof binnen voor openheid, terwijl de makers echte controle ontlopen: het woord open levert goodwill op, terwijl wat anderen nodig hebben om het model te controleren gesloten blijft. Dit heet **openwashing**. Een gids van de index van de onderzoekers noemt openwashing in strijd met de principes van echte openheid. De AI-verordening geeft makers een reden: de wet geeft uitzonderingen voor open source modellen, zonder duidelijke definitie van het woord. Een model met het etiket open krijgt zo minder zware plichten.

        **Llama en BloomZ.** Een gids van de index vergelijkt twee modellen met allebei open weights. De broncode van BloomZ is vrijgegeven onder Apache 2.0, en volgens de gids is de claim open source bij BloomZ terecht. Llama deelt geen broncode en heeft een eigen licentie; volgens de gids is Llama op zijn best open weights, en verder bijna overal gesloten.

        **Openheidsindexen.** Een **openheidsindex** geeft modellen een score, deel voor deel, in plaats van de maker op het woord te geloven. De European Open Source AI Index, onderdeel van de Radboud Universiteit, onderscheidt 14 dimensies van openheid, van training data tot wetenschappelijke en technische documentatie, in drie gebieden: beschikbaarheid, documentatie en toegang. Volgens de makers van de index heeft openheid gradaties en bestaat openheid uit delen. De course bouwt een kleine eigen index: zes delen, en per deel 1 punt als het deel open is, een half punt als het deel gedeeltelijk open is, en 0 als het deel gesloten is.

        **Open en macht.** Spreidt een open model de macht van een paar bedrijven? Gedeeltelijk. Open weights laten een ziekenhuis een model op de eigen computers draaien, onderzoekers het model bestuderen en een klein bedrijf het model aanpassen: maximaal open AI maakt enige controle mogelijk, en experimenten bovenop bestaande modellen. Maar volgens Widder, Whittaker en West verandert openheid alleen niets aan de concentratie van macht in AI. In een eerdere versie van de paper schrijven de drie dat de middelen om AI vanaf nul te bouwen, en om grote systemen op grote schaal in te zetten, gesloten blijven. En de drie waarschuwen dat praten over open AI de concentratie van macht vaak eerder vergroot dan verkleint.

        **Wat het betekent.** Open weights geven iedereen met een download een deel van de macht: de macht om een model te draaien, te bestuderen en aan te passen. Een nieuw model vanaf nul trainen vraagt nog steeds de compute, de data en de mensen van een paar bedrijven. Een woord als open op een model zegt weinig; een index met een blik op elk deel zegt meer.

        **Van onderzoek naar code.** De course maakt hier drie functies van. `score` geeft de openheidsscore van één model: de punten van de delen. `open_count` telt de modellen met één bepaald deel volledig open. En `openwashed` geeft de modellen met open als claim van de maker en een score onder een grens.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Elke kolom is een verzonnen model, het meest open model eerst, en elke rij een deel: een gevuld vierkant is open, een half gevuld vierkant gedeeltelijk, en een leeg vierkant gesloten. Quartz maakt elk deel open en scoort 6. Vijf van de zeven modellen maken de weights open, en alleen quartz de data. Flint en opal, in het gestippelde kader, heten open source en open, en scoren 2 en 1,5: onder de helft. Mica scoort 3,5 en noemt zich open weights, en dat klopt; jade, met 1, heet gesloten.

        **De gegevens in code.** `C.MODELS` is een dict met de zeven verzonnen modellen: de naam van elk model als key, en als waarde een dict met een niveau voor elk deel, zoals `C.MODELS["flint"]`, gelijk aan `{"weights": "open", "code": "closed", "data": "closed", "paper": "closed", "model card": "partial", "license": "partial"}`. `C.PARTS` bevat de zes delen, `C.POINTS` is `{"open": 1, "partial": 0.5, "closed": 0}`, en `C.CLAIMS` zegt hoe de maker elk model noemt, zoals `"open source"` of `"closed"`. `C.OPEN_WORDS` is `["open", "open source"]`, de claims van openheid, en `C.BAR` is `3`, de helft van de 6 punten van een volledig open model.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **openwashing** | OO-pən-wo-sjing | een model open noemen voor goodwill of juridisch voordeel, terwijl belangrijke delen, zoals de data of de code, gesloten blijven | `openwashed(models, claims, bar)` |
        | **openheidsindex** | OO-pən-heids-IN-deks | een score voor hoe open een model is, deel voor deel: de weights, de code, de data, de documentatie en de licentie | `score(model)` |
        """),
        L.watch_out("De zeven modellen, de niveaus en de schaal van 1, 0,5 en 0 punten zijn verzonnen door de course. De European Open Source AI Index beoordeelt echte modellen op 14 dimensies, en de scores veranderen als de modellen veranderen."),
        L.watch_out("Een hoge score maakt een model niet veilig of goed, en een geringe score maakt een model niet slecht. De score zegt hoeveel anderen kunnen zien, gebruiken en uitbouwen."),
        L.watch_out("Een deel kan op veel manieren gedeeltelijk open zijn: een paper zonder alle details, code zonder de trainingscode, of een licentie met beperkingen. De course vangt dat allemaal in één niveau: gedeeltelijk."),
        L.watch_out("Met open weights kun je een model draaien en aanpassen, maar niet opnieuw bouwen: zonder de data en de trainingscode kan niemand de training herhalen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je hoe open een model is, en wat dat met macht doet:

        1. Zet de delen op een rij: weights, code, data, papers en model card, en de licentie.
        2. Kijk per deel wat de maker echt deelt, en geef het deel een niveau: open, gedeeltelijk of gesloten.
        3. Tel de punten van de niveaus op, en vergelijk de score met de hoogst mogelijke score.
        4. Vergelijk de score met het woord van de maker: open, open source of open weights.
        5. Vraag wat de open delen anderen laten doen: het model draaien, bestuderen, aanpassen of opnieuw bouwen.
        6. Vraag wat gesloten blijft: de compute en de data om een model vanaf nul te trainen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe komt flint op 2? De cel toont het niveau van elk deel van flint en de punten van elk niveau. Daarna telt de cel de punten van flint met de hand op, en toont hoe de maker flint noemt. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.MODELS["flint"])
    print(C.POINTS)
    print(1 + 0 + 0 + 0 + 0.5 + 0.5)
    print(C.CLAIMS["flint"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        De weights van flint zijn open en tellen voor `1`, de model card en de licentie zijn gedeeltelijk open en tellen elk voor `0.5`, en de andere drie delen tellen voor `0`: samen `2.0`, onder de grens van 3. Toch noemt de maker flint `open source`. In oefening 1 telt `score` de punten van elk model op; in oefening 2 telt `open_count` de modellen met één deel open; in oefening 3 vindt `openwashed` de modellen zoals flint.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_score():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een openheidsscore

        `score(model)` geeft de openheidsscore van één model. `model` is een dict met elk deel als key en het niveau als waarde, zoals `C.MODELS["flint"]`. In het vak is `POINTS` gegeven: gelijk aan `C.POINTS`. In de startcode begint `total` bij `0`, en de `for`-regel gaat door de paren van `model.items()`: `part` is de naam van een deel, en `level` het niveau. Elk deel telt de punten van het eigen niveau op bij `total`. Vervang de `...` door wat één deel bijdraagt.

        De check roept `score(C.MODELS["quartz"])` aan, en dat moet `6` geven. Daarna `score(C.MODELS["flint"])`, dat `2.0` moet geven. Daarna volgen meer gevallen, onder andere met een model zonder delen en een model met één gedeeltelijk open deel.
        """),
        L.task("Laat `score` de punten van het niveau van elk deel optellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_score():
    box_score = L.code_box("score", lines=6)
    box_score
    return (box_score,)


@app.cell(hide_code=True)
def check_score(box_score):
    result_score = L.check("score", box_score.value)
    result_score
    return (result_score,)


@app.cell(hide_code=True)
def hints_score():
    L.hints(
        "score",
        [
            "In de `for`-regel bevat `level` het niveau van één deel, een woord zoals `\"partial\"`. `POINTS` is een dict met de niveaus als keys en de punten als waarden, en vierkante haken zoeken een waarde op via de key: `POINTS[\"open\"]` is `1`. Wat telt één deel op bij `total`?",
            "Reken het na: flint heeft één open deel, twee gedeeltelijk open delen en drie gesloten delen, en 1 + 0,5 + 0,5 is 2. Een verborgen geval is `score({\"weights\": \"partial\"})`, een model met één deel: dat moet `0.5` geven.",
            "`        total = total + POINTS[___]`",
        ],
        why="`POINTS[level]` zoekt de punten van het niveau van één deel op, en zo telt elk deel 1, 0,5 of 0 op bij `total`, en de som is de score. `POINTS[model[part]]` geeft hetzelfde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_open_count():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke delen zijn open?

        `open_count(models, part)` telt hoeveel modellen van de dict `models` het deel `part` volledig open hebben. `models` is zoals `C.MODELS`: de naam van elk model als key, en de dict met delen en niveaus als waarde. In de startcode begint `count` bij `0`, en de `for`-regel gaat door de paren van `models.items()`: `name` is de naam van een model, en `model` de dict met de delen. De `if` telt 1 op bij `count` voor elk model dat meetelt. Vervang de `...` door een voorwaarde, waar als `part` in `model` het niveau `"open"` heeft.

        De check roept `open_count(C.MODELS, "weights")` aan, en dat moet `5` geven. Daarna `open_count(C.MODELS, "data")`, dat `1` moet geven. Daarna volgen meer gevallen, onder andere met een lege dict zonder modellen en een model met gedeeltelijk open weights.
        """),
        L.task("Laat `open_count` de modellen tellen met `\"open\"` als niveau van het deel `part`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open_count():
    box_open_count = L.code_box("open_count", lines=7)
    box_open_count
    return (box_open_count,)


@app.cell(hide_code=True)
def check_open_count(box_open_count):
    result_open_count = L.check("open_count", box_open_count.value)
    result_open_count
    return (result_open_count,)


@app.cell(hide_code=True)
def hints_open_count():
    L.hints(
        "open_count",
        [
            "`model` bevat de delen van één model, en zo is `model[part]` het niveau van het deel waar de check naar vraagt, zoals `\"partial\"`. In Python vraagt `==` of twee waarden gelijk zijn. Welk niveau moet het deel hebben om mee te tellen?",
            "Reken het na: in `C.MODELS` heeft alleen quartz `\"open\"` voor de data; basalt heeft `\"partial\"`, en dat telt niet mee. Een verborgen geval is `open_count(C.MODELS, \"license\")`: quartz, basalt en mica maken de licentie open, en dat moet `3` geven.",
            "`        if model[part] ___ \"open\":`",
        ],
        why="`model[part] == \"open\"` is alleen waar als het deel volledig open is, en zo telt een gedeeltelijk open deel niet mee, en eindigt `count` met het aantal modellen met het deel open.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_openwashed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Openwashing

        `openwashed(models, claims, bar)` geeft de namen van de modellen met open als claim van de maker en een score onder de grens `bar`, in de volgorde van `models`. `claims` is zoals `C.CLAIMS`: hoe de maker elk model noemt. In het vak is `score` gegeven, de oplossing van de course bij oefening 1, en `OPEN_WORDS` is gegeven: gelijk aan `C.OPEN_WORDS`. De functie begint met een lege lijst `found`. Daarna gaat de functie door elke `name` en elk `model` van `models.items()`, en zet een naam in `found` met `found.append`. De `if` vraagt al of `claims[name]` in `OPEN_WORDS` staat. Vervang de `...` door een voorwaarde, waar als de score van `model` onder `bar` ligt.

        De check roept `openwashed(C.MODELS, C.CLAIMS, 3)` aan, en dat moet `["flint", "opal"]` geven. Daarna `openwashed(C.MODELS, C.CLAIMS, 4)`, dat `["slate", "flint", "opal"]` moet geven. Daarna volgen meer gevallen, onder andere met een model met een score van precies de grens.
        """),
        L.task("Laat `openwashed` de modellen overhouden met open als claim en een score onder `bar`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_openwashed():
    box_openwashed = L.code_box("openwashed", lines=7)
    box_openwashed
    return (box_openwashed,)


@app.cell(hide_code=True)
def check_openwashed(box_openwashed):
    result_openwashed = L.check("openwashed", box_openwashed.value)
    result_openwashed
    return (result_openwashed,)


@app.cell(hide_code=True)
def hints_openwashed():
    L.hints(
        "openwashed",
        [
            "De `if` vraagt al of `claims[name]` in `OPEN_WORDS` staat. `score` geeft de score van een model uit de dict met de delen, en zo is `score(model)` de score van het model in de kringloop. In Python vraagt `<` of het ene getal kleiner is dan het andere. Hoe vergelijk je deze score met `bar`?",
            "Reken het na: slate heet `\"open\"` en scoort 3,5, onder 4 maar niet onder 3, en staat zo in de tweede lijst en niet in de eerste. Een verborgen geval geeft quartz alleen, met een grens van 6: quartz scoort precies 6, en dat is niet onder de grens, en zo moet het antwoord `[]` zijn.",
            "`        if claims[name] in OPEN_WORDS and score(model) ___ bar:`",
        ],
        why="`score(model) < bar` is waar als het model onder de grens scoort, en zo houdt de functie de modellen over met open als claim en een te geringe score. De check toont eerst gevallen zonder model met een score van precies de grens, en daar geeft `<=` hetzelfde; alleen moet quartz alleen met een grens van 6 `[]` geven, niet `[\"quartz\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een bedrijf zet de weights van een nieuw model online en noemt het model open source. De licentie verbiedt gebruik door bedrijven met veel gebruikers, en het bedrijf zegt niets over de training data of de code.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke omschrijving past het best bij de les?",
        options={
            "osaid": "Open source, want iedereen kan de weights downloaden",
            "right": "Openwashing: open weights met een beperkende licentie, open source genoemd",
            "closed": "Een gesloten model, want niemand kan het gebruiken",
            "fine": "Een fully open model, want de weights zijn het deel dat telt, en de licentie en de data zijn alleen belangrijk voor juristen en onderzoekers",
        },
        correct="right",
        why={
            "right": "Goed: de weights zijn open, alleen beperkt de licentie het gebruik, en de data en de code blijven gesloten, terwijl het woord open source alles belooft. Welke score zou een openheidsindex dit model geven?",
            "osaid": "De weights downloaden is één deel van openheid; de Open Source AI Definition vraagt ook de code, de data-informatie en een licentie zonder zulke beperkingen. Wat houdt het bedrijf gesloten?",
            "closed": "Iedereen kan de weights downloaden en draaien, en zo is het model niet gesloten. Hoe noemt het bedrijf het model, en wat deelt het bedrijf?",
            "fine": "Een fully open model deelt ook de data en de code, met een licentie zonder zulke beperkingen. Wat houdt het bedrijf gesloten?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) hadden een paar bedrijven de compute, de data en de mensen; hier spreiden open weights een deel van deze macht, de macht om een model te draaien, te bestuderen en aan te passen, terwijl de compute en de data om een model te trainen bij weinig bedrijven blijven. In [Licenties voor modellen en data: open weights, RAIL en open source AI](/course/open/law-model-licenses?lang=nl) voldeed een release wel of niet aan de Open Source AI Definition; hier geeft een index een score voor openheid, deel voor deel. Volgens jouw `score` scoort quartz 6 en flint 2; volgens jouw `open_count` maken vijf van de zeven modellen de weights open en één model de data; en volgens jouw `openwashed` heten flint en opal open terwijl beide onder de helft scoren. Hierna volgt op de route van dit domein *Een investeringsgolf of een bubbel?*: de miljarden van bedrijven in AI, en of de vraag ooit zo groot wordt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_open_count, result_openwashed, result_score):
    L.wrap_up(result_score, result_open_count, result_openwashed, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
