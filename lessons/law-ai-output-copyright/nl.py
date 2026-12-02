# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-output-copyright. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-output-copyright", "nl")
    C = L.checks   # authored, protected en to_disclaim, de vier werken, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_opt_out():
    quick_opt_out = L.choice(
        "quick-opt-out",
        question="Een bedrijf met rechtmatige toegang wil een Nederlandse nieuwssite gebruiken om een model te trainen en te verkopen. De robots.txt van de site sluit de crawler van het bedrijf bij naam uit. Mag het bedrijf volgens de uitzonderingen van de EU voor tekst- en datamining aan datamining doen op de site?",
        options={
            "anyone": "Ja: rechtmatige toegang is voor iedereen genoeg",
            "reversed": "Ja: een opt-out bindt alleen onderzoeksorganisaties",
            "right": "Nee: artikel 4 laat de rechthebbende een opt-out geven, en de opt-out bindt bedrijven",
            "lock": "Nee, want robots.txt is een technisch slot waar geen enkele crawler langs kan, dus komt de vraag naar het recht niet eens op",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 4 mag iedereen met rechtmatige toegang aan datamining doen, tenzij de rechthebbende een machineleesbare opt-out gaf, en een robots.txt met de naam van de crawler is zo'n opt-out. Van wie is wat een getraind model maakt?",
            "anyone": "Rechtmatige toegang is een voorwaarde van beide uitzonderingen, en artikel 4 voegt er nog een toe. Welke? Zie [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl).",
            "reversed": "Het is andersom: volgens artikel 3 mogen onderzoeksorganisaties aan datamining doen, wat de opt-out ook zegt, en artikel 4 geldt voor alle anderen. Wat doet een opt-out onder artikel 4? Zie [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl).",
            "lock": "Een robots.txt vraagt iets, maar sluit niets af: een crawler die het bestand negeert, kan de pagina's nog steeds ophalen. Wat zegt het recht over de opt-out? Zie [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl).",
        },
    )
    quick_opt_out
    return (quick_opt_out,)


@app.cell(hide_code=True)
def quick_check_parser():
    quick_parser = L.choice(
        "quick-parser",
        question="Wat laat dit programma zien?\n\n```python\nimport urllib.robotparser\n\nparser = urllib.robotparser.RobotFileParser()\nparser.parse([\"User-agent: GPTBot\", \"Disallow: /\"])\nprint(parser.can_fetch(\"ClaudeBot\", \"/news/today\"))\n```",
        options={
            "false": "`False`",
            "right": "`True`: geen enkele groep noemt ClaudeBot, en het bestand heeft geen groep `*`",
            "gptbot": "`False`: `Disallow: /` sluit de site voor elke crawler",
            "error": "Een foutmelding: de robots.txt heeft geen groep `*`, en de parser heeft er een nodig voor een crawler zonder eigen groep",
        },
        correct="right",
        why={
            "right": "Goed: de enige groep noemt GPTBot, dus valt ClaudeBot onder geen enkele groep, en dan staat de parser de pagina toe. Een opt-out noemt crawlers één voor één. In deze les: van wie is wat een model maakt?",
            "false": "`Disallow: /` staat in de groep van GPTBot. Welke groep volgt ClaudeBot? Zie [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl).",
            "gptbot": "Een groep telt alleen voor de crawlers die de groep noemt, hier GPTBot. Welke groep volgt ClaudeBot? Zie [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl).",
            "error": "Zonder groep `*` mag een crawler zonder eigen groep elke pagina ophalen, en de parser zegt dat ook. Wat laat het programma zien? Zie [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl).",
        },
    )
    quick_parser
    return (quick_parser,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl) keek je naar wat er een model in mag. Deze les kijkt naar wat eruit komt. De eigenaar van het auteursrecht op een tekst of een beeld beslist wie het werk mag kopiëren, verkopen of veranderen; zonder eigenaar mag iedereen dat. Sinds 2023 zeggen rechters en het Amerikaanse Copyright Office dat wat een AI zelf maakt geen auteur heeft, terwijl wat een mens toevoegt beschermd kan zijn. In deze les deel je werken op in stappen, beslis je welke stappen menselijk auteurschap zijn, en zoek je uit welke delen van een werk beschermd kunnen zijn, en welke delen een claim op auteursrecht moet uitsluiten.

    **Een voorbeeld uit het dagelijks leven.** Je wordt geen schilder door een schilder een portret te beschrijven, hoe gedetailleerd ook: de schilder maakt de keuzes op het doek. Maar wie tien schetsen van de schilder uitkiest en tot een boek ordent, maakt eigen keuzes.
    """)
    return


@app.cell(hide_code=True)
def predict_allen():
    guess_allen = L.guess(
        "allen",
        question="In 2022 won het beeld *Théâtre D'opéra Spatial* van Jason Allen, gemaakt met de beeldgenerator Midjourney, een prijs op de Colorado State Fair. Volgens Allen kostte het beeld 624 prompts. Wat deed het Amerikaanse Copyright Office toen Allen het beeld wilde registreren? Antwoord voordat je verder leest.",
        options={
            "all": "Het registreerde het hele beeld",
            "right": "Het weigerde, maar wilde registreren wat Allen toevoegde als de output van Midjourney eruit bleef",
            "midjourney": "Het registreerde het beeld met Midjourney als medeauteur",
            "prize": "Het weigerde, omdat een beeld dat al een prijs op een beurs heeft gewonnen niet meer bij het Office geregistreerd kan worden",
        },
        reveal="**Het weigerde, maar wilde registreren wat Allen toevoegde.** Het Office weigerde op 13 december 2022, en wees een heroverweging af op 6 juni 2023 en op 5 september 2023: wat Midjourney genereerde, is geen menselijk auteurschap, hoeveel prompts er ook in gingen. Het Office wilde het werk registreren als Allen de output van Midjourney uitsloot, en dan blijft alleen over wat Allen eraan toevoegde. Allen stapte op 26 september 2024 naar een federale rechtbank in Colorado; op 5 november 2026 was er nog geen uitspraak gemeld.",
    )
    guess_allen
    return (guess_allen,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Menselijk auteurschap.** Het auteursrecht beschermt werken, zoals teksten, beelden en muziek, voor de makers. In de VS besliste een hof van beroep, het D.C. Circuit, op 18 maart 2025 in Thaler tegen Perlmutter dat de Copyright Act van 1976 eist dat elk beschermd werk in de eerste plaats door een mens gemaakt is. Stephen Thaler had in 2018 gevraagd om een beeld te registreren, *A Recent Entrance to Paradise*, met de machine van Thaler, de Creativity Machine, als auteur. Het Copyright Office weigerde in 2022, een rechtbank gaf het Office in 2023 gelijk, en op 2 maart 2026 nam het Hooggerechtshof de zaak niet in behandeling. Het hof las de wet als geheel: de bescherming duurt het leven van de auteur en 70 jaar na de dood van de auteur, en dat klopt alleen bij een auteur die leeft en sterft. De uitspraak is smal, want de eis verbiedt geen auteursrecht op werk dat met of door kunstmatige intelligentie gemaakt is. Het hof besliste niet of Thaler, als bouwer van de machine, zelf de auteur had kunnen zijn: Thaler bracht dat argument te laat in. De afbeelding toont de uitspraak, het rapport van het Copyright Office, drie registraties, en drie plaatsen buiten de VS.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Prompts en keuzes.** Op 29 januari 2025 publiceerde het Copyright Office deel 2 van het rapport over auteursrecht en kunstmatige intelligentie, over wat beschermd kan worden, na meer dan 10.000 reacties te hebben gelezen. De conclusie: wat een AI genereert, kan alleen beschermd zijn als een mens genoeg expressieve elementen heeft bepaald. Alleen prompts geven is niet genoeg. Bescherming blijft wel bestaan voor werk van een mens dat nog in de output te zien is, voor een creatieve ordening van outputs, en voor creatieve veranderingen aan een output. AI als hulpmiddel gebruiken staat bescherming niet in de weg. Het Office zag geen reden voor een nieuwe wet die beschermt wat een AI zelf maakt.
        """),
        mo.md(r"""
        **Drie registraties.** De kunstenaar Kashtanova schreef de tekst van *Zarya of the Dawn*, een strip van achttien pagina's, en maakte de beelden met Midjourney. In een brief van 21 februari 2023 hield het Office de registratie aan voor de tekst en voor de selectie, coördinatie en ordening van tekst en beelden, en liet de beelden weg: prompts werken volgens het Office meer als suggesties dan als opdrachten. Kleine aanpassingen in Photoshop, aan een mond en lippen, waren te klein om mee te tellen. *Théâtre D'opéra Spatial*, het beeld uit de vraag hierboven, werd als geheel geweigerd. Kent Keirsey, CEO van het bedrijf Invoke, maakte *A Single Piece of American Cheese* met inpainting: Keirsey markeerde gebieden van een beeld en liet de AI de gebieden opnieuw tekenen. Na een weigering in september 2024 registreerde het Office het werk op 30 januari 2025, voor de selectie, coördinatie en ordening van het materiaal dat de AI genereerde, zonder de losse delen van de AI.
        """),
        mo.md(r"""
        **Andere landen.** Auteursrecht is nationaal, en rechters elders beslissen op een eigen manier. In Li tegen Liu besliste de internetrechtbank van Peking in China op 27 november 2023 dat iemand die meer dan 150 prompts koos, de volgorde bepaalde en parameters instelde in Stable Diffusion, de auteur van het beeld was, niet de AI of het bedrijf achter de AI; de rechtbank benadrukte dat het gebruik van AI bekendgemaakt moet worden. Een rechtbank in Praag, de gemeentelijke rechtbank, oordeelde volgens Bird & Bird in 2024 dat alleen een natuurlijk persoon die een werk maakte, een auteur kan zijn, en zag de prompt als niet meer dan een thema of een idee. Het VK beschermt door een computer gemaakte werken zonder menselijke auteur, met artikel 9(3) van de Britse auteurswet van 1988; in een rapport van 18 maart 2026 stelde de regering voor om deze bescherming te schrappen, onder voorbehoud van verder bewijs.
        """),
        mo.md(r"""
        **Stappen in Python.** `C.COMIC`, `C.PAINTING`, `C.CHEESE` en `C.PARADISE` zijn vier werken, bedacht door de course naar het voorbeeld van *Zarya of the Dawn*, *Théâtre D'opéra Spatial*, *A Single Piece of American Cheese* en *A Recent Entrance to Paradise*, met vereenvoudigde stappen. Elk werk is een lijst met stappen, en elke stap een dictionary met drie keys: `"part"` noemt het deel van het werk, zoals `"text"` of `"images"`, `"by"` is `"human"` of `"ai"`, en `"act"` is wat er gebeurde: `"write"`, `"prompt"`, `"generate"`, `"select"`, `"arrange"` of `"edit"`. In de vereenvoudiging van de course is een stap menselijk auteurschap als een mens de stap zette en de stap geen prompt is. Een deel kan beschermd zijn als minstens één stap van het deel auteurschap is. Een aanvraag sluit de delen zonder zo'n stap uit; in het Engels heet dat *to disclaim*.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **menselijk auteurschap** | MEN-suh-luk oo-TEUR-schap | de eis dat een werk van een mens komt: het auteursrecht beschermt wat een mens bijdroeg, niet wat een AI zelf maakte | `authored(step)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden. Het rapport van het Copyright Office is een richtlijn, geen wet, in de zaak van Allen is er nog geen uitspraak, en andere landen beslissen op een eigen manier."),
        L.watch_out("De regel van de course is eenvoudiger dan het recht. Een echte beslissing weegt hoeveel controle een mens over het resultaat had, en kleine veranderingen tellen niet, zoals bij de mond en lippen in *Zarya of the Dawn*. Verandert een mens wat een AI maakte, dan is alleen de verandering beschermd, niet het materiaal van de AI."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit welke delen van een werk dat met AI gemaakt is in de VS beschermd kunnen zijn, in de vereenvoudiging van de course:

    1. Deel het werk op in delen, zoals tekst, beelden en opmaak.
    2. Zet per deel de stappen op een rij: wie zette elke stap, een mens of een AI, en wat gebeurde er?
    3. Een stap is menselijk auteurschap als een mens iets schreef, uitkoos, ordende of aanpaste; alleen een prompt is niet genoeg.
    4. Een deel met minstens één zo'n stap kan beschermd zijn, en de claim gaat alleen over wat de mens toevoegde.
    5. Sluit de andere delen uit in een aanvraag, en zeg dat een AI de delen maakte.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.COMIC` is de strip naar het voorbeeld van *Zarya of the Dawn*. De cel laat het aantal stappen en de eerste stap zien, het deel van elke stap, de handelingen van de stappen van een mens, en het aantal stappen van `C.PAINTING` met de handeling van de laatste stap. Voer de cel uit.
    """)
    return


@app.cell
def example_steps():
    print(len(C.COMIC), C.COMIC[0])
    print([step["part"] for step in C.COMIC])
    print([step["act"] for step in C.COMIC if step["by"] == "human"])
    print(len(C.PAINTING), C.PAINTING[-1]["act"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.COMIC` heeft `4` stappen, en de eerste, `{'part': 'text', 'by': 'human', 'act': 'write'}`, is een mens die de tekst schrijft. Het deel `'images'` komt twee keer voor: een mens gaf een prompt, en de AI genereerde de beelden. Een mens deed `'write'`, `'prompt'` en `'arrange'`; volgens het Copyright Office tellen schrijven en ordenen mee, en de prompt niet. `C.PAINTING` heeft `6` stappen en eindigt met `edit`, een aanpassing met de hand. In Oefening 1 zegt `authored` of een stap menselijk auteurschap is; in Oefening 2 geeft `protected` welke delen van een werk beschermd kunnen zijn; in Oefening 3 geeft `to_disclaim` de delen die een claim moet uitsluiten.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_authored():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Is deze stap auteurschap?

        `authored(step)` zegt of de stap `step` menselijk auteurschap is, in de vereenvoudiging van de course: `True` als een mens de stap zette en de stap meer is dan een prompt, en anders `False`. Vervang de `...` door deze voorwaarde, met `step["by"]` en `step["act"]`.

        De check roept `authored({"part": "text", "by": "human", "act": "write"})` aan, en dat moet `True` geven. Daarna `authored({"part": "images", "by": "human", "act": "prompt"})`, en dat moet `False` geven. Daarna `authored({"part": "images", "by": "ai", "act": "generate"})`, en dat moet `False` geven. Daarna meer gevallen, onder andere met ordenen, aanpassen en kiezen door een mens, en een AI die ordent of schrijft.
        """),
        L.task("Laat `authored` alleen `True` geven als een mens de stap zette en de stap geen prompt is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_authored():
    box_authored = L.code_box("authored", lines=3)
    box_authored
    return (box_authored,)


@app.cell(hide_code=True)
def check_authored(box_authored):
    result_authored = L.check("authored", box_authored.value)
    result_authored
    return (result_authored,)


@app.cell(hide_code=True)
def hints_authored():
    L.hints(
        "authored",
        [
            "`step[\"by\"]` bevat wie de stap zette, en `step[\"act\"]` wat er gebeurde. Vergelijk het eerste met `==` en het tweede met `!=`, en verbind beide vergelijkingen met `and`: met welke twee waarden vergelijk je?",
            "Controleer met de hand met `authored({\"part\": \"images\", \"by\": \"human\", \"act\": \"prompt\"})`: een mens zette de stap, alleen is de stap een prompt. De check verwacht dus `False`.",
            "`    return step[\"by\"] == ___ and step[\"act\"] ___ ___`",
        ],
        why="`step[\"by\"] == \"human\" and step[\"act\"] != \"prompt\"` is alleen `True` voor een stap van een mens die meer doet dan een prompt geven. De check laat eerst gevallen zien waarin een mens schrijft, een mens een prompt geeft en een AI genereert, zodat alleen schrijven laten tellen pas bij de andere gevallen fout gaat, zoals bij `authored({\"part\": \"layout\", \"by\": \"human\", \"act\": \"arrange\"})`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_protected():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke delen kunnen beschermd zijn?

        `protected(steps)` geeft de beschermbare delen van een werk: het deel van elke stap met auteurschap, elk deel één keer, in de volgorde van de stappen. `authored` is gegeven: het is de oplossing van de course voor Oefening 1. De functie begint met een lege lijst `parts` en loopt elke `step` van `steps` door; als de voorwaarde van de `if` klopt, voert de functie `parts.append(step["part"])` uit. Vervang de `...` door deze voorwaarde: de stap is auteurschap, en het deel van de stap staat nog niet in `parts`.

        De check roept `protected(C.COMIC)` aan, en dat moet `["text", "layout"]` geven. Daarna `protected(C.PARADISE)`, en dat moet `[]` geven. Daarna meer gevallen, onder andere met `C.PAINTING`, `C.CHEESE`, een gedicht dat een mens schreef en aanpaste, en een lege lijst.
        """),
        L.task("Laat `protected` de delen van de stappen met auteurschap geven, elk deel één keer, op volgorde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_protected():
    box_protected = L.code_box("protected", lines=7)
    box_protected
    return (box_protected,)


@app.cell(hide_code=True)
def check_protected(box_protected):
    result_protected = L.check("protected", box_protected.value)
    result_protected
    return (result_protected,)


@app.cell(hide_code=True)
def hints_protected():
    L.hints(
        "protected",
        [
            "Voor een stap moeten twee dingen gelden: `authored(step)` is `True`, en het deel van de stap staat nog niet in de lijst `parts`. Welk woord verbindt twee voorwaarden, en hoe vraag je of `step[\"part\"]` nog ontbreekt in `parts`?",
            "Controleer met de hand met `C.COMIC`: een mens schreef de tekst en ordende de opmaak, en de beelden kwamen van een prompt en de AI. De check verwacht dus `[\"text\", \"layout\"]`.",
            "`        if ___(step) and step[\"part\"] ___ ___:`",
        ],
        why="`authored(step) and step[\"part\"] not in parts` voegt het deel van elke stap met auteurschap toe, de eerste keer dat het deel voorkomt. De check laat eerst gevallen zien waarin geen deel twee stappen met auteurschap heeft, zodat `step[\"part\"] not in parts` weglaten pas bij de andere gevallen fout gaat, zoals bij `protected(C.PAINTING)`, met twee aanpassingen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_to_disclaim():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke delen moeten eruit?

        `to_disclaim(steps)` geeft de delen die een aanvraag voor auteursrecht moet uitsluiten, in de volgorde van de stappen. `protected` is gegeven, de oplossing van de course voor Oefening 2, en `authored` is gegeven. De functie verzamelt eerst de delen van het werk, elk deel één keer, in de lijst `made`: de functie loopt elke `step` van `steps` door en voert `made.append(step["part"])` uit als het deel nog niet in `made` staat. Vervang de `...` door een list comprehension die elk deel van `made` overhoudt dat niet in `protected(steps)` staat.

        De check roept `to_disclaim(C.COMIC)` aan, en dat moet `["images"]` geven. Daarna `to_disclaim(C.PARADISE)`, en dat moet `["image"]` geven. Daarna meer gevallen, onder andere met `C.PAINTING`, `C.CHEESE`, een beeld dat de AI twee keer maakte, en een lege lijst.
        """),
        L.task("Laat `to_disclaim` elk deel van `made` geven dat niet in `protected(steps)` staat, op volgorde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_disclaim():
    box_to_disclaim = L.code_box("to_disclaim", lines=7)
    box_to_disclaim
    return (box_to_disclaim,)


@app.cell(hide_code=True)
def check_to_disclaim(box_to_disclaim):
    result_to_disclaim = L.check("to_disclaim", box_to_disclaim.value)
    result_to_disclaim
    return (result_to_disclaim,)


@app.cell(hide_code=True)
def hints_to_disclaim():
    L.hints(
        "to_disclaim",
        [
            "Een comprehension kan elk `part` van `made` doorlopen en het deel met een `if` houden. `protected(steps)` geeft de beschermde delen van het werk: hoe kies je de delen die niet in deze lijst staan?",
            "Controleer met de hand met `C.COMIC`: de delen zijn `\"text\"`, `\"images\"` en `\"layout\"`, en `protected(C.COMIC)` geeft `[\"text\", \"layout\"]`. De check verwacht dus `[\"images\"]`.",
            "`    return [part for part in ___ if part ___ protected(___)]`",
        ],
        why="`[part for part in made if part not in protected(steps)]` houdt elk deel van het werk zonder stap met auteurschap over, één keer en op volgorde. De check laat eerst gevallen zien waarin de AI elk deel één keer maakte, zodat een lijst met de delen van de stappen van de AI pas bij de andere gevallen fout gaat, zoals bij `to_disclaim(C.PAINTING)`, met twee beelden die de AI genereerde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een prentenboek met beelden van AI

    Een schrijver maakt een prentenboek met een beeldgenerator.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een schrijver in de VS schrijft het verhaal van een prentenboek, genereert de twintig plaatjes met een beeldgenerator op basis van prompts, en zet de tekst en de plaatjes op de pagina's. Wat kan de schrijver volgens het Amerikaanse Copyright Office registreren?",
        options={
            "right": "Het verhaal, en de selectie en ordening van tekst en plaatjes, maar niet de plaatjes zelf",
            "all": "Het hele boek, met de plaatjes erbij",
            "nothing": "Niets: een boek met plaatjes van AI heeft geen auteur",
            "prompts": "Ook de plaatjes, omdat de prompts lang en gedetailleerd waren, en de schrijver de stijl van elk plaatje heel zorgvuldig koos",
        },
        correct="right",
        why={
            "right": "Goed: net als bij *Zarya of the Dawn* zijn de tekst en de selectie, coördinatie en ordening menselijk auteurschap, en de plaatjes niet, hoe gedetailleerd de prompts ook waren. Welke delen zou de schrijver uitsluiten?",
            "all": "De plaatjes kwamen van prompts en een AI. Kan een prompt de schrijver de auteur van een plaatje maken?",
            "nothing": "AI als hulpmiddel gebruiken staat bescherming van wat een mens toevoegt niet in de weg. Wat voegde de schrijver toe?",
            "prompts": "Volgens het Office zijn prompts alleen niet genoeg, hoe lang ook: prompts werken meer als suggesties dan als opdrachten. Wat maakte de schrijver zonder de AI?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Tekst- en datamining: de uitzonderingen in de EU en de opt-out](/course/open/law-tdm-exceptions?lang=nl) keek je naar wat er in de EU een model in mag; hier keek je naar wie de eigenaar is van wat eruit komt, vooral volgens het Amerikaanse recht. Met je `authored` zijn zes stappen van de vier werken menselijk auteurschap, en geen enkele prompt. Met je `protected` kunnen de tekst en de opmaak van `C.COMIC`, de aanpassingen aan `C.PAINTING` en de ordening van `C.CHEESE` beschermd zijn, en niets van `C.PARADISE`, het werk dat een AI zelf maakte, zoals in Thaler tegen Perlmutter. Met je `to_disclaim` moeten de beelden uit prompts buiten een claim blijven. China, Tsjechië en het VK beslissen op een eigen manier, en in maart 2026 stelde de Britse regering voor om de bescherming van door een computer gemaakte werken te schrappen. In *Je stem en je gezicht: rechten tegen klonen en deepfakes* zie je wat een stem of een gezicht beschermt, en dat doet het auteursrecht niet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_authored, result_protected, result_to_disclaim):
    L.wrap_up(result_authored, result_protected, result_to_disclaim, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
