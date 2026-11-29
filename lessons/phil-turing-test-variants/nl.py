# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-turing-test-variants. Route: course/route/lessen/mens.yaml. Checks, de aantallen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-turing-test-variants", "nl")
    C = L.checks   # de getallen van de les en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl), en een over [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_room():
    quick_room = L.choice(
        "quick-room",
        question="Het argument van de Chinese kamer van Searle richtte zich tegen één bewering. Welke bewering?",
        options={
            "weak": "Zwakke AI: computers zijn nuttig gereedschap om te bestuderen hoe de geest werkt",
            "right": "Sterke AI: een computer met het juiste programma begrijpt echt iets",
            "turing": "Dat geen machine ooit een Turingtest haalt",
            "tables": "Dat een regelboek nooit goede antwoorden in het Chinees geeft",
        },
        correct="right",
        why={
            "right": "Searle richtte het argument tegen sterke AI, de bewering dat een computer met het juiste programma echt een geest heeft en echt begrijpt. In deze les kom je critici tegen met een ander gat in de test van Turing, deze keer over intelligentie.",
            "weak": "Met zwakke AI had Searle geen moeite: de opvatting dat computers nuttig gereedschap zijn om de geest te bestuderen. Welke bewering zegt dat een programma echt begrijpt? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "turing": "Searle gaf toe dat de kamer een Turingtest in het Chinees zou kunnen halen, met perfecte antwoorden. Wat zei Searle over begrijpen? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "tables": "In het gedachte-experiment geeft het regelboek perfecte antwoorden; de vraag is wat iemand in de kamer begrijpt. Tegen welke bewering richtte Searle het argument? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
        },
    )
    quick_room
    return (quick_room,)


@app.cell(hide_code=True)
def quick_check_exp_log():
    quick_exp_log = L.choice(
        "quick-exp-log",
        question="Welke exponent van 10 geeft 1.000 × 1.000 × 1.000?",
        options={
            "three": "3, de exponent van één factor",
            "times": "27, want 3 × 3 × 3 = 27",
            "right": "9, want de logaritmen tellen op: 3 + 3 + 3",
            "product": "1.000.000.000, het product zelf uitgeschreven",
        },
        correct="right",
        why={
            "right": "1.000 is 10³, en machten van 10 vermenigvuldigen telt de exponenten op: 3 + 3 + 3 = 9, dus is het product 10⁹. In deze les vermenigvuldigt elke beurt van een gesprek het aantal gesprekken met 1.000, en dat telt 3 op bij de exponent.",
            "three": "Elke factor is 10³, alleen zijn er drie factoren, en vermenigvuldigen telt de exponenten op. Hoeveel is 3 + 3 + 3? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "times": "Machten vermenigvuldigen telt de exponenten op, en vermenigvuldigt de exponenten niet. Wat geven de exponenten 3, 3 en 3 samen? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "product": "Dat is het product zelf, en de vraag gaat over de exponent van 10 waarmee je het product krijgt. Hoeveel nullen heeft het product? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
        },
    )
    quick_exp_log
    return (quick_exp_log,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een Turingtest kijkt alleen naar antwoorden. Zouden goede antwoorden genoeg zijn, dan telt een machine met elk antwoord al vooraf uitgeschreven als intelligent. Critici van de test namen dit idee serieus, en anderen bedachten nieuwe tests: een met een robot, een over iets nieuws maken, een jaarlijkse prijs, en de puzzel waar je doorheen klikt voordat je inlogt. In deze les reken je uit hoe groot zo'n machine zou moeten zijn.

    **Een voorbeeld uit het dagelijks leven.** Leert een leerling de antwoorden van het proefwerk van vorig jaar uit het hoofd, dan haalt de leerling misschien een hoog cijfer als dezelfde vragen terugkomen. Het cijfer kan gelijk zijn aan het cijfer van een leerling die de stof begrijpt; alleen de weg naar de antwoorden is anders. Het gedachte-experiment van Ned Block maakt hier een argument over de Turingtest van.
    """)
    return


@app.cell(hide_code=True)
def predict_blockhead():
    guess_blockhead = L.guess(
        "blockhead",
        question="Ned Block bedacht een machine met een opgeslagen zinnig antwoord voor elk gesprek dat in een uur te typen is, allemaal vooraf geschreven door een team van programmeurs. In een Turingtest van een uur zou de machine net zo goed antwoorden als een mens. Vond Block de machine intelligent?",
        options={
            "thinks": "Ja: de test halen betekent intelligent zijn",
            "right": "Nee: alle intelligentie erin komt van de programmeurs",
            "notice": "Ja, want een beoordelaar ziet nooit verschil met een mens",
            "short": "Nee, want één uur is te kort om intelligentie goed te testen",
        },
        reveal="**Nee: alle intelligentie erin komt van de programmeurs.** Volgens Block heeft de machine ondanks alle goede antwoorden het verstand van een broodrooster. Block concludeerde dat zinnige antwoorden kunnen geven niet genoeg is voor intelligentie: of gedrag intelligent is, hangt mede af van hoe het gedrag tot stand komt. Kijkt een test alleen naar de antwoorden, dan ziet de test dat niet.",
    )
    guess_blockhead
    return (guess_blockhead,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Blockhead.** In 1981 publiceerde Ned Block een stuk over psychologisme en behaviorisme in het tijdschrift "The Philosophical Review". Block laat je denken aan alle reeksen zinnen waarmee een beoordelaar en een machine in een Turingtest van een uur kunnen chatten. Daarvan houd je alleen de zinnige reeksen over: de gesprekken waarin elk antwoord ergens op slaat. Het aantal van deze gesprekken is heel groot en toch eindig, dus kan een heel groot en slim team er in principe een lijst van maken, als het team er maar lang genoeg aan werkt. De machine bewaart de gesprekken als een boom: bij elke beurt zoekt de machine het gesprek tot dan toe op en typt een antwoord dat erbij is opgeslagen. Block noemde deze machine een zoeker in een boom. Zo'n machine zou de test halen. Toch heeft de machine volgens Block het verstand van een broodrooster: alle intelligentie in de machine komt van de programmeurs. Block concludeerde dat of gedrag intelligent is, mede afhangt van hoe het gedrag tot stand komt. Block gaf de machine zelf geen naam; anderen noemden de machine later Blockhead.

        **Hoe groot?** Stel dat een beoordelaar bij elke beurt uit slechts 1.000 berichten kan kiezen, veel minder dan een taal toelaat. Na één beurt zijn er 1.000 gesprekken, na twee beurten 1.000 × 1.000: elke beurt vermenigvuldigt het aantal met 1.000. Met logaritmen is dit makkelijker te volgen: elke beurt telt 3 op bij de exponent van 10, dus zijn er na n beurten 10 tot de macht 3 × n gesprekken, een getal van 3 × n + 1 cijfers. Een schijf van 10 terabyte bevat 10¹³ bytes. Zelfs met één byte per gesprek passen vijf beurten niet meer op de schijf, en acht beurten passen niet meer op een miljard van deze schijven, samen 10²² bytes. Een gesprek van een uur heeft veel meer beurten dan acht.

        **Andere tests.** Anderen hielden het idee van Turing vast en veranderden het spel: wie beoordeelt, wat er beoordeeld wordt, of wat er telt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Test | Wie en wanneer | Wat de test vraagt |
        |---|---|---|
        | Totale Turingtest | Stevan Harnad | een robot moet niet alleen chatten, maar ook zien, bewegen en handelen in de wereld zoals een mens, zodat een beoordelaar het verschil niet ziet |
        | Lovelacetest | Selmer Bringsjord, Paul Bello en David Ferrucci, 2001 | een machine slaagt als de machine iets nieuws maakt, als het resultaat geen toevallige fout van de hardware is, en als de makers niet kunnen verklaren hoe de machine het nieuwe maakte; vernoemd naar Ada Lovelace |
        | CAPTCHA | Luis von Ahn, Manuel Blum, Nicholas Hopper en John Langford, 2003 | een computer stelt een kleine puzzel, zoals vervormde letters lezen; mensen kunnen de puzzel oplossen, de programma's van toen niet: de test omgedraaid, met een computer als beoordelaar |

        De Lovelacetest is streng: volgens Mark Riedl (2014) is de oorspronkelijke test niet te halen, en Riedl stelde een mildere versie voor. CAPTCHA's werden een wedloop: in 2018 loste een programma van Ye en collega's alle 11 soorten CAPTCHA's met tekst op, afkomstig van populaire websites.

        **De Loebnerprijs.** In 1990 begon Hugh Loebner samen met het Cambridge Center for Behavioral Studies een prijs voor een programma dat een Turingtest haalt. De eerste wedstrijd was op 8 november 1991 in het Computer Museum in Boston: tien beoordelaars, zes programma's, en elk programma hield zich aan één onderwerp. Joseph Weintraub schreef het winnende programma, over grillige gesprekken, en vijf beoordelaars hielden het programma voor een mens. Stuart Shieber liet zien welke trucs werkten, zoals eerdere zinnen woord voor woord herhalen en met een vast antwoord op trefwoorden reageren, en betoogde dat de wedstrijd geen duidelijk doel had. De wedstrijd werd gehouden tot 2019; de eenmalige prijzen van 25.000 en 100.000 dollar zijn nooit uitgereikt.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **Blockhead** | blok-hed | het gedachte-experiment van Ned Block uit 1981: een machine met een opgeslagen zinnig antwoord voor elk gesprek van hoogstens een uur: de machine zou een Turingtest halen zonder zelf enige intelligentie | `C.replies(C.MESSAGES, 5)` |
        | **CAPTCHA** | kep-tsja | een kleine puzzel op een website, zoals vervormde letters lezen of afbeeldingen aanwijzen, om mensen van bots te onderscheiden; een soort omgekeerde Turingtest, afgenomen door een computer | |
        | **Loebnerprijs** | loob-ner-prijs | een wedstrijd van 1991 tot 2019, opgezet door Hugh Loebner, waarin programma's een beperkte Turingtest deden en beoordelaars vaak door trucs voor de gek werden gehouden | |
        """),
        L.watch_out("Blockhead is een gedachte-experiment: niemand heeft de machine gebouwd, en niemand zou het kunnen. Block wil niet zeggen dat zo'n machine te maken is, wel dat een geslaagde test op zichzelf niet laat zien hoe de antwoorden tot stand komen."),
        L.watch_out("De 1.000 berichten per beurt en de schijven zijn getallen van de course zelf, en ruim gekozen: een echte taal laat veel meer berichten toe, dus groeit de echte boom nog veel sneller."),
        L.watch_out("Een CAPTCHA was bedoeld als test waar de programma's van toen niet doorheen kwamen. Programma's lossen inmiddels veel CAPTCHA's op, dus letten websites ook op hoe je beweegt en klikt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Tel wat een Blockhead moet opslaan:

    1. Kies uit hoeveel berichten een beoordelaar bij elke beurt kan kiezen.
    2. Vermenigvuldig na elke beurt het aantal gesprekken met dit aantal.
    3. Tel de gesprekken van alle beurten op: elk gesprek heeft een opgeslagen antwoord nodig.
    4. Vergelijk het aantal met de bytes die je kunt opslaan, of neem de logaritme: de exponent groeit bij elke beurt evenveel.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.MESSAGES` is 1.000, het aantal berichten waaruit een beoordelaar in deze course bij elke beurt kan kiezen. Voor 1 tot 5 beurten print de cel het aantal beurten, het aantal gesprekken, `C.MESSAGES ** _turns`, en hoeveel cijfers dit getal heeft. Voer de cel uit.
    """)
    return


@app.cell
def example_counts():
    for _turns in range(1, 6):
        _count = C.MESSAGES ** _turns
        print(_turns, _count, len(str(_count)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke beurt komen er drie nullen bij: 4 cijfers, dan 7, 10, 13 en 16. Na vijf beurten zijn er 10¹⁵ gesprekken, meer dan de 10¹³ bytes op een schijf van 10 terabyte, zelfs met één byte per gesprek. En Blockhead heeft na elke beurt een opgeslagen antwoord nodig, niet alleen na de laatste. In Oefening 1 tel je al deze antwoorden; in Oefening 2 zoek je de beurt waarna de gesprekken niet meer passen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_replies():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Alle antwoorden

        `replies(choices, turns)` telt de antwoorden die een Blockhead moet opslaan voor een test van `turns` beurten, als de beoordelaar bij elke beurt uit `choices` berichten kan kiezen. `paths` is het aantal manieren waarop het gesprek tot nu toe kan zijn gegaan, en begint bij 1; `total` telt de antwoorden, en begint bij 0. De `for`-loop gaat met `turn` door `range(turns)`, één keer per beurt: `paths` wordt vermenigvuldigd met `choices`, en elk van deze paden heeft een eigen antwoord nodig. Vervang de `...` zodat `total` groeit met de antwoorden van deze beurt.

        De check roept `replies(3, 2)` aan, wat `12` moet geven, en `replies(2, 3)`, wat `14` moet geven. Daarna andere getallen, zoals `replies(1000, 5)`. De afbeelding toont de boom bij 3 berichten per beurt, met jouw tellingen ernaast.
        """),
        L.task("Tel de antwoorden van elke beurt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_replies():
    box_replies = L.code_box("replies", lines=8)
    box_replies
    return (box_replies,)


@app.cell(hide_code=True)
def check_replies(box_replies):
    result_replies = L.check("replies", box_replies.value)
    result_replies
    return (result_replies,)


@app.cell(hide_code=True)
def hints_replies():
    L.hints(
        "replies",
        [
            "`total` bevat de antwoorden tot nu toe, en `paths` is het aantal gesprekken na deze beurt; elk gesprek heeft een antwoord nodig. Tel de twee op met `+`.",
            "Reken `replies(3, 2)` uit: na de eerste beurt zijn er 3 paden, en na de tweede 9. Hoeveel antwoorden zijn dat samen?",
            "`        total = ___`",
        ],
        why="`total + paths` telt de antwoorden van elke beurt op: bij 1.000 berichten en 5 beurten zijn dat 1.001.001.001.001.000 antwoorden, een getal van 16 cijfers. Bijna allemaal horen deze antwoorden bij de laatste beurt, dus bepaalt de laatste beurt vrijwel alleen hoe groot de tabel is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_turns_to_pass():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wanneer past het niet meer?

        `turns_to_pass(choices, limit)` zoekt de eerste beurt waarna het aantal gesprekken groter is dan `limit`, bijvoorbeeld het aantal bytes op een schijf. `total` is het aantal gesprekken, en begint bij 1, het lege gesprek; `turns` telt de beurten, en begint bij 0. Elke ronde van de `while`-loop is één beurt: `total` wordt vermenigvuldigd met `choices`, en `turns` gaat 1 omhoog. Vervang de `...` door de voorwaarde van de loop, zodat de loop stopt bij de eerste beurt waarop `total` groter is dan `limit`.

        De check roept `turns_to_pass(10, 1000)` aan, wat `4` moet geven, en `turns_to_pass(1000, 10 ** 13)`, wat `5` moet geven: één schijf van 10 terabyte. Daarna andere grenzen, zoals `10 ** 22`, een miljard van deze schijven. De afbeelding toont het aantal gesprekken op een logschaal, met jouw antwoorden als ringen.
        """),
        L.task("Ga door zolang de gesprekken nog passen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_turns_to_pass():
    box_turns_to_pass = L.code_box("turns_to_pass", lines=8)
    box_turns_to_pass
    return (box_turns_to_pass,)


@app.cell(hide_code=True)
def check_turns_to_pass(box_turns_to_pass):
    result_turns_to_pass = L.check("turns_to_pass", box_turns_to_pass.value)
    result_turns_to_pass
    return (result_turns_to_pass,)


@app.cell(hide_code=True)
def hints_turns_to_pass():
    L.hints(
        "turns_to_pass",
        [
            "`total` is het aantal gesprekken tot nu toe, en `limit` is hoeveel er passen. De loop moet doorgaan zolang `total` hoogstens `limit` is: vergelijk de twee met `<=` na `while`.",
            "Reken `turns_to_pass(10, 1000)` uit: `total` wordt 1, 10, 100, 1.000, 10.000. Na welke beurt is het aantal voor het eerst groter dan 1.000?",
            "`    while ___:`",
        ],
        why="`total <= limit` houdt de loop gaande zolang de gesprekken nog passen: na 5 beurten past het niet meer op één schijf, en na 8 beurten niet meer op een miljard schijven. De logaritme geeft hetzelfde antwoord zonder loop: 13 / 3 is ongeveer 4,3 en 22 / 3 ongeveer 7,3, dus zijn beurt 5 en beurt 8 de eerste erboven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_captcha():
    mo.md(r"""
    ### Oefening 3. Een omgedraaide test

    Blockhead laat zien dat goede antwoorden alleen geen intelligentie bewijzen. De tests van daarna veranderen elk iets aan het spel: wie beoordeelt, wat er beoordeeld wordt, of wat er telt.
    """)
    return


@app.cell(hide_code=True)
def choice_captcha_cell():
    choice_captcha = L.choice(
        "captcha",
        question="Een website vraagt je om elk vakje met een verkeerslicht aan te klikken, en pas daarna mag je inloggen. Wat is dat, in de woorden van deze les?",
        options={
            "total": "Een Totale Turingtest, want je moet de afbeeldingen zien",
            "lovelace": "Een Lovelacetest, want de website kan je antwoord niet verklaren",
            "right": "Een CAPTCHA: een Turingtest met een computer als beoordelaar",
            "blockhead": "Een Blockhead: de website zoekt je antwoord op in een tabel",
        },
        correct="right",
        why={
            "right": "Een CAPTCHA is een kleine puzzel voor mensen, en de programma's van toen konden de puzzel niet oplossen. Een computer stelt en beoordeelt de puzzel: de Turingtest omgedraaid. Programma's lossen inmiddels veel CAPTCHA's op, dus letten websites ook op hoe je beweegt en klikt.",
            "total": "Bij een Totale Turingtest moet een robot zien en handelen zoals een mens, en een mens beoordeelt de robot. Wie beoordeelt hier, en wie wordt beoordeeld?",
            "lovelace": "De Lovelacetest vraagt of de makers van een machine iets nieuws van deze machine kunnen verklaren. Wie beoordeelt hier, en wie wordt beoordeeld?",
            "blockhead": "Blockhead is de machine die opgeslagen antwoorden opzoekt, en hier word jij getest. Wie stelt de puzzel, en wie moet de puzzel oplossen?",
        },
    )
    choice_captcha
    return (choice_captcha,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl) bouwde je een kamer die antwoordt door dingen op te zoeken; Blockhead is zo'n kamer voor elk gesprek, en Block trok over intelligentie een conclusie zoals Searle over begrijpen. Met wat je leerde in [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl) zag je waarom zo'n tabel nooit te bouwen is: elke beurt telt 3 op bij de exponent. In *Language models in de Turingtest* bekijk je hoe de language models van nu het doen in recente Turingtests.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_captcha, result_replies, result_turns_to_pass):
    L.wrap_up(result_replies, result_turns_to_pass, choice_captcha)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
