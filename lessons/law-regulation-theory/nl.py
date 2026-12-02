# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-regulation-theory. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-regulation-theory", "nl")
    C = L.checks   # respond, escalate en choose, de treden van de piramide, de bedrijven, de winsten, de regels en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Code is law: vier manieren om gedrag te sturen](/course/open/law-code-is-law?lang=nl) en [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fine():
    quick_fine = L.choice(
        "quick-fine",
        question="Een verzonnen wet zet een boete van 200 euro op een nepnieuwsfoto, en 2 op de 100 makers worden gepakt. Waarvoor telt de boete in wat een nepfoto een maker kost?",
        options={
            "whole": "200 euro",
            "two": "2 euro",
            "right": "4 euro: de boete maal de kans",
            "nothing": "Helemaal niets, want een maker wordt zo zelden gepakt dat de wet geen rol speelt, en alleen code kan een nepfoto tegenhouden",
        },
        correct="right",
        why={
            "right": "Goed: een boete telt alleen voor zover mensen gepakt worden, dus 200 × 0,02 = 4 euro. Een toezichthouder pakt zelden iedereen, en een boete is een van de treden; welke treden komen eerder?",
            "whole": "De hele boete telt alleen voor een maker die zeker gepakt wordt. Hoeveel verwacht een maker te betalen bij 2 op de 100? Zie [Code is law: vier manieren om gedrag te sturen](/course/open/law-code-is-law?lang=nl).",
            "two": "2 is de kans in honderdsten, niet wat de boete waard is. Wat krijg je als je de boete met de kans vermenigvuldigt? Zie [Code is law: vier manieren om gedrag te sturen](/course/open/law-code-is-law?lang=nl).",
            "nothing": "Ook een zelden gehandhaafde boete telt ergens voor: de boete maal de kans om gepakt te worden. Hoeveel is dat hier? Zie [Code is law: vier manieren om gedrag te sturen](/course/open/law-code-is-law?lang=nl).",
        },
    )
    quick_fine
    return (quick_fine,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="Wat laat deze code zien?\n\n```python\nlevel = 0\nwhile level < 3:\n    level = level + 1\nprint(level)\n```",
        options={
            "two": "2",
            "right": "3, want de loop stopt zodra `level < 3` de waarde `False` geeft",
            "four": "4, één ronde te veel",
            "forever": "Helemaal niets, want de loop gaat eeuwig door: `level` blijft groeien, en een `while`-loop kijkt nooit opnieuw naar de voorwaarde",
        },
        correct="right",
        why={
            "right": "Goed: na drie rondes is `level` gelijk aan 3, de voorwaarde `level < 3` geeft `False`, en de loop stopt. In Oefening 2 klimt een `while`-loop op een piramide tot een trede werkt; wat moet de voorwaarde zeggen?",
            "two": "Na twee rondes is `level` gelijk aan 2, en `2 < 3` is nog `True`, dus gaat de loop nog één keer door. Waar stopt de loop? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "four": "Bij `level` 3 geeft de voorwaarde `3 < 3` de waarde `False`, zodat een vierde ronde nooit begint. Wat laat `print` dan zien? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "forever": "`while` kijkt voor elke ronde naar de voorwaarde, en `level` groeit elke keer met 1, zodat de voorwaarde `False` wordt. Wanneer? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een wet werkt alleen voor zover iemand de wet handhaaft, en de AI Act laat veel van dat werk over aan toezichthouders in elk EU-land. Zo'n toezichthouder ziet bedrijven die een regel per ongeluk overtreden en bedrijven die een regel bewust overtreden, en kan niet elke misstap voor de rechter brengen. De toezichthouder heeft ook de kennis van de bedrijven onder toezicht nodig, en kan de wereld door de ogen van deze bedrijven gaan zien. In deze les schrijf je de regel die een toezichthouder op en neer laat gaan over een piramide van sancties, reken je uit bij welke trede een bedrijf dat alleen naar geld kijkt toegeeft, en zie je welke regels een toezichthouder kiest als de bedrijven iets zwaarder tellen.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een scheidsrechter bij een voetbalwedstrijd. Na een kleine overtreding praat de scheidsrechter meestal eerst met de speler; na nog een overtreding volgt een gele kaart, en pas daarna een rode. Geeft een scheidsrechter rood bij de eerste kleine overtreding, dan vertrouwen de spelers de scheidsrechter niet meer; trekt een scheidsrechter nooit een kaart, dan luistert niemand meer. En wil een scheidsrechter graag aardig gevonden worden door één team, dan gaat de scheidsrechter de wedstrijd door de ogen van dat team zien.
    """)
    return


@app.cell(hide_code=True)
def predict_garante():
    guess_garante = L.guess(
        "garante",
        question="Op 31 maart 2023 legde de Italiaanse privacytoezichthouder, de Garante, OpenAI een onmiddellijke tijdelijke beperking op van het verwerken van gegevens van gebruikers in Italië, en dreigde met een boete tot 20 miljoen euro. ChatGPT was niet meer beschikbaar in Italië. Wat gebeurde er daarna? Antwoord voordat je verder leest.",
        options={
            "right": "OpenAI paste de dienst aan, en ChatGPT kwam binnen een maand terug",
            "fine": "OpenAI betaalde direct de boete van 20 miljoen euro",
            "gone": "ChatGPT bleef geblokkeerd in Italië",
            "eu": "De EU zette de Garante binnen een paar dagen opzij, want één land mag niet optreden tegen een dienst die mensen in de hele EU gebruiken",
        },
        reveal="**OpenAI paste de dienst aan, en ChatGPT kwam terug.** Op 12 april 2023 noemde de Garante de maatregelen die OpenAI moest nemen, met 30 april als uiterste datum, en beloofde het bevel op te heffen zodra OpenAI de maatregelen had genomen. Op 28 april meldde de Garante dat OpenAI ChatGPT weer beschikbaar had gemaakt voor gebruikers in Italië. Het onderzoek ging door, en op 20 december 2024 legde de Garante OpenAI een boete van 15 miljoen euro op, een boete waarbij volgens de Garante ook meetelde dat het bedrijf had meegewerkt. In een uitspraak gepubliceerd op 18 maart 2026 gaf de rechtbank van Rome OpenAI gelijk in het beroep tegen dat besluit, en verviel de boete. De Garante begon hoog, met een stop, en ging omlaag toen OpenAI meewerkte. In Oefening 1 schrijf je de regel die een toezichthouder op en neer laat gaan over zulke treden.",
    )
    guess_garante
    return (guess_garante,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een piramide van sancties.** In 1992 publiceerden Ian Ayres en John Braithwaite het boek *Responsive Regulation*. Braithwaite vatte het later samen: het opvallendste deel van responsieve regulering is de reguleringspiramide, een poging om de puzzel op te lossen van wanneer je straft en wanneer je overtuigt. **Responsieve regulering** is een manier van handhaven waarbij een toezichthouder begint met overtuigen, alleen een trede hoger gaat op een piramide van zwaardere sancties zolang een bedrijf de regels blijft overtreden, en weer omlaag gaat zodra het bedrijf meewerkt. In de voorbeeldpiramide van het boek lopen zes treden van onder naar boven: overtuigen, een waarschuwingsbrief, een bestuurlijke boete, een strafrechtelijke sanctie, het schorsen van de vergunning en het intrekken ervan. Volgens Braithwaite begin je altijd onderaan de piramide, en ga je pas met tegenzin een trede met straf hoger als het gesprek mislukt. En op de terugweg is de piramide streng maar vergevingsgezind in wat de piramide aan naleving vraagt. In de course bevat `C.LEVELS` de zes treden, en in Oefening 1 geeft `respond(responses, top)` de trede waarop een toezichthouder elke maand staat.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Waarom onderaan beginnen.** Overtuigen is goedkoop, en behandelt een bedrijf met respect: volgens Braithwaite krijgt de goedkopere en respectvollere aanpak zo eerst een kans. De meeste zaken eindigen daar. Een studie uit 2005 vond dat ambtenaren in de meeste programma's de meeste gevonden overtredingen onderaan de piramide afhandelen, en volgens Braithwaite stuurt de piramide een rationeel bedrijf naar de onderkant, alleen al doordat de piramide zichtbaar is. Weet een bedrijf dat er zwaardere treden boven wachten, dan geeft het bedrijf vroeg toe, zolang een trede meer kost dan het overtreden oplevert. De top moet dus zwaar zijn. Colin Scott schrijft dat een toezichthouder die kan opschalen naar strengere sancties beter in staat is om zacht te spreken. In de course bevat `C.SANCTIONS` wat elke trede een bedrijf kost, verzonnen, en in Oefening 2 geeft `escalate(gain, sanctions)` de trede waarop een bedrijf toegeeft, of `None` als geen trede het bedrijf laat toegeven.
        """),
        mo.md(r"""
        **Ingepalmde toezichthouders.** De nabijheid waardoor een toezichthouder kan overtuigen heeft ook een prijs. Ayres en Braithwaite schreven in 1991 dat juist de dingen die samenwerking tussen toezichthouder en bedrijf bevorderen vaak ook inpalming en corruptie bevorderen. Twintig jaar eerder had de econoom George Stigler het scherp gezegd: in de regel wordt regulering volgens Stigler verworven door de bedrijfstak, en vooral in het belang van de bedrijfstak ontworpen en uitgevoerd. Je spreekt van **regulatory capture** als een toezichthouder de belangen gaat dienen van de bedrijven waarop de toezichthouder toezicht moet houden, bijvoorbeeld omdat de toezichthouder afhangt van de kennis van deze bedrijven of omdat mensen heen en weer wisselen tussen beide. Daar is geen steekpenning voor nodig: volgens Ayres en Braithwaite ontstaat inpalming doordat de lobby de toezichthouders om andere dingen laat geven. AI brengt de zorg terug. Bij een hoorzitting in de Amerikaanse Senaat op 16 mei 2023 stelde Sam Altman van OpenAI een nieuw agentschap voor dat vergunningen zou geven voor AI-werk boven een bepaalde schaal, en Gary Marcus, ook getuige bij de hoorzitting, waarschuwde dat regulatory capture het andere duidelijke gevaar is. In de course bevatten `C.FIRMS` en `C.PUBLIC` wat vier verzonnen regels waard zijn voor de bedrijven en voor het publiek, en in Oefening 3 geeft `choose(firms, public, weight)` de regel die een toezichthouder kiest als een euro voor de bedrijven `weight` keer telt.
        """),
        mo.md(r"""
        **Regulatory markets.** Gillian Hadfield en Jack Clark stellen een derde weg voor, eerst in een preprint van december 2019 en in 2026 in een juridisch tijdschrift: overheden verplichten de bedrijven onder toezicht om toezicht te kopen bij een private toezichthouder met een vergunning van de overheid. **Regulatory markets** zijn een voorstel van Gillian Hadfield en Jack Clark waarin de overheid vastlegt welke uitkomsten regulering moet bereiken en private toezichthouders een vergunning geeft, en elk bedrijf onder toezicht de regulering moet kopen bij een van deze toezichthouders. De overheid geeft de private toezichthouders een vergunning en controleert of de toezichthouders de vereiste uitkomsten halen, en de bedrijven houden een keuze: elk bedrijf moet een toezichthouder kiezen, maar kan ook overstappen naar een andere. De auteurs noemen het gevaar zelf: private toezichthouders willen toezicht verkopen aan AI-bedrijven, en kunnen met deze bedrijven samenspannen om de doelen van de overheid te omzeilen. Het antwoord van Hadfield en Clark is een piramide één niveau hoger: een private toezichthouder riskeert een geschorste, ingeperkte of ingetrokken vergunning als de toezichthouder niet slaagt voor de tests van de overheid. Oefening 4 vraagt welke kant zo'n markt een private toezichthouder op trekt.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **responsieve regulering** | ree-SPON-sie-vuh ree-guu-LEE-ring | een manier van handhaven waarbij een toezichthouder begint met overtuigen, alleen een trede hoger gaat op een piramide van zwaardere sancties zolang een bedrijf de regels blijft overtreden, en weer omlaag gaat zodra het bedrijf meewerkt | `respond(responses, top)` |
        | **regulatory capture** | REG-juu-luh-tuh-rie KEP-tsjur | als een toezichthouder de belangen gaat dienen van de bedrijven waarop de toezichthouder toezicht moet houden, bijvoorbeeld omdat de toezichthouder afhangt van de kennis van deze bedrijven of omdat mensen heen en weer wisselen tussen beide | `weight` |
        | **regulatory markets** | REG-juu-luh-tuh-rie MAR-kits | een voorstel van Gillian Hadfield en Jack Clark waarin de overheid vastlegt welke uitkomsten regulering moet bereiken en private toezichthouders een vergunning geeft, en elk bedrijf onder toezicht de regulering moet kopen bij een van deze toezichthouders | |
        """),
        L.watch_out("Bij regulatory markets gaat het om een markt voor de dienst van het toezicht, waarop private toezichthouders concurreren om bedrijven. Bij Lessig was de markt een van de vier krachten: een kracht die stuurt via de prijs. Het woord is hetzelfde, de rol niet."),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 2 december 2026 bij stonden, met de AI Act zoals de AI Act op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. De course verzon de toezichthouder, de bedrijven, de maanden, de kosten van de treden, de winsten, de regels en wat de regels waard zijn; een echt bedrijf weegt meer dan geld, en volgens Braithwaite heeft elk terrein een eigen piramide nodig."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo bekijk je hoe een regel gehandhaafd wordt, en voor wie:

    1. Zet op een rij welke treden een toezichthouder kan nemen, van overtuigen onderaan tot de zwaarste sanctie bovenaan.
    2. Begin onderaan, ga alleen een trede omhoog zolang een bedrijf weigert, en een trede omlaag zodra het bedrijf meewerkt.
    3. Controleer of de top zwaar genoeg is: wint een bedrijf meer dan elke trede kost, dan geeft het bedrijf niet toe aan een dreiging.
    4. Vraag naar wie de toezichthouder luistert, en wie de toezichthouder controleert: het publiek, andere groepen, of een overheid die de toezichthouder een vergunning geeft.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.LEVELS` bevat de zes treden van de piramide van de course, van onder naar boven, `C.SANCTIONS` wat elke trede een bedrijf per jaar kost, en `C.GAINS` wat het overtreden van de regel per jaar oplevert voor vijf verzonnen bedrijven, A tot en met E, allebei in duizenden euro. De namen van de treden zijn Engels, net als in de code: `persuasion` (overtuigen), `warning letter` (waarschuwingsbrief), `civil penalty` (bestuurlijke boete), `criminal penalty` (strafrechtelijke sanctie), `license suspension` (schorsing van de vergunning) en `license revocation` (intrekking van de vergunning). Voer de cel uit.
    """)
    return


@app.cell
def example_pyramid():
    print(C.LEVELS)
    print(C.SANCTIONS)
    print(C.GAINS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Bedrijf C wint 30 duizend euro per jaar door de regel te overtreden. Overtuigen kost het bedrijf 0 en de waarschuwingsbrief 5, allebei minder dan 30, dus gaat de toezichthouder omhoog; de bestuurlijke boete kost 50, meer dan 30, dus geeft bedrijf C toe bij trede 2, de bestuurlijke boete. Bedrijf B wint 5, en de waarschuwingsbrief kost precies 5: het overtreden levert bedrijf B dan niets op, dus geeft bedrijf B daar toe. Bedrijf E wint 20000, meer dan zelfs de 10000 van de bovenste trede, dus laat geen enkele trede bedrijf E toegeven. In Oefening 1 laat je een toezichthouder op en neer gaan over de treden, in Oefening 2 zoek je de trede waarop elk bedrijf toegeeft, en in Oefening 3 zie je welke regel een toezichthouder kiest als de bedrijven zwaarder tellen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Op en neer over de piramide

        `respond(responses, top)` geeft de trede waarop de toezichthouder elke maand staat, als een lijst met getallen: 0 is overtuigen, de onderkant, en `top` is de hoogste trede, zoals `C.TOP`. `responses` is de lijst met wat het bedrijf elke maand doet, `"cooperate"` (meewerken) of `"refuse"` (weigeren), zoals `C.RESPONSES`. `level` is de trede waarop de toezichthouder nu staat; de loop gaat met `for response in responses:` door de maanden, en `levels.append(level)` schrijft de trede van elke maand op in de lijst `levels`. De `elif`-regel brengt de toezichthouder al een trede omlaag als het bedrijf meewerkt, zolang de toezichthouder boven de onderkant staat. Vervang de `...` door de voorwaarde voor één trede omhoog: het bedrijf weigert, en de toezichthouder staat nog onder de top.

        De check roept `respond(["refuse", "refuse", "cooperate"], 5)` aan, en dat moet `[0, 1, 2]` geven. Daarna `respond(["cooperate", "refuse"], 5)`, dat `[0, 0]` moet geven, en `respond(["refuse", "cooperate", "cooperate"], 5)`, dat `[0, 1, 0]` moet geven. Daarna meer gevallen, met bedrijven die de top bereiken erbij.
        """),
        L.task("Breng de toezichthouder een trede omhoog als het bedrijf weigert en de top nog niet bereikt is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=11)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`response` is wat het bedrijf deze maand doet, `\"cooperate\"` of `\"refuse\"`; `level` is de trede waarop de toezichthouder staat, en `top` de hoogste trede. Welke twee voorwaarden moeten allebei gelden, verbonden met `and`, voordat de toezichthouder een trede omhoog gaat?",
            "Controleer met de hand met `respond([\"refuse\", \"refuse\", \"refuse\"], 1)`: de toezichthouder begint bij 0 en gaat na de eerste weigering naar 1; 1 is de top, dus blijft de toezichthouder daar. De check verwacht dus `[0, 1, 1]`.",
            "`        if ___ == \"refuse\" and ___ < ___:`",
        ],
        why="`response == \"refuse\" and level < top` brengt de toezichthouder alleen een trede omhoog zolang er nog een trede boven de toezichthouder is. De check laat eerst gevallen zien waarin geen bedrijf de top bereikt, zodat `response == \"refuse\"` alleen pas bij de andere gevallen fout gaat, zoals bij bedrijf Y, dat elke maand weigert.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_escalate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Waar een bedrijf toegeeft

        `escalate(gain, sanctions)` geeft de trede waarop een bedrijf dat alleen naar geld kijkt toegeeft, of `None` als geen trede het bedrijf laat toegeven. `gain` is wat het overtreden van de regel het bedrijf per jaar oplevert, en `sanctions` is de lijst met wat elke trede het bedrijf kost, allebei in duizenden euro, zoals `C.SANCTIONS`; `sanctions[level]` is wat trede `level` kost. Het bedrijf geeft toe bij de eerste trede die het bedrijf minstens zoveel kost als het overtreden oplevert. De `while`-loop brengt de toezichthouder een trede omhoog, met `level = level + 1`, zolang de voorwaarde `True` is: zolang er nog een trede over is, en deze trede het bedrijf minder kost dan het overtreden oplevert. Komt `level` uit op `len(sanctions)`, één voorbij de top, dan geeft de functie `None`. Python leest een voorwaarde met `and` van links naar rechts en stopt bij het eerste deel dat `False` is, dus zet `level < len(sanctions)` vooraan: dan zoekt Python `sanctions[level]` alleen op zolang er nog een trede is. Vervang de `...` door deze voorwaarde.

        De check roept `escalate(5, [0, 2, 10])` aan, en dat moet `2` geven. Daarna `escalate(1, [0, 2, 10])`, dat `1` moet geven, en `escalate(50, [0, 10, 20])`, dat `None` moet geven. Daarna meer gevallen, met de vijf bedrijven van de course en treden die precies kosten wat een bedrijf wint erbij.
        """),
        L.task("Ga een trede omhoog zolang er een trede over is en deze trede het bedrijf minder kost dan het overtreden oplevert."),
    ])
    return


@app.cell(hide_code=True)
def exercise_escalate():
    box_escalate = L.code_box("escalate", lines=8)
    box_escalate
    return (box_escalate,)


@app.cell(hide_code=True)
def check_escalate(box_escalate):
    result_escalate = L.check("escalate", box_escalate.value)
    result_escalate
    return (result_escalate,)


@app.cell(hide_code=True)
def hints_escalate():
    L.hints(
        "escalate",
        [
            "`level` is de trede waarop de toezichthouder staat, `sanctions[level]` wat deze trede het bedrijf kost, `gain` wat het overtreden het bedrijf oplevert, en `len(sanctions)` het aantal treden. Welke twee voorwaarden moeten allebei gelden, verbonden met `and`, om een trede hoger te gaan?",
            "Controleer met de hand met `escalate(10, [0, 10, 100])`: overtuigen kost het bedrijf 0, minder dan de winst van 10, dus gaat de toezichthouder omhoog; de waarschuwingsbrief kost 10, evenveel als de winst, dus geeft het bedrijf daar toe. De check verwacht dus `1`.",
            "`    while ___ < len(___) and ___[___] < ___:`",
        ],
        why="`level < len(sanctions) and sanctions[level] < gain` gaat alleen door zolang er nog een trede over is en deze trede het bedrijf minder kost dan het overtreden oplevert. De check laat eerst gevallen zien waarin geen trede precies kost wat het bedrijf wint, zodat `<=` in plaats van `<` alleen pas bij de andere gevallen fout gaat, zoals bij bedrijf B: voor bedrijf B kost de waarschuwingsbrief precies wat het overtreden oplevert.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_choose():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een toezichthouder die om andere dingen geeft

        `choose(firms, public, weight)` geeft de regel die een toezichthouder kiest. `firms` is een dictionary met regels als keys en wat elke regel waard is voor de bedrijven als waarden, zoals `C.FIRMS`, en `public` bevat wat elke regel waard is voor het publiek, zoals `C.PUBLIC`, in miljoenen euro per jaar. `weight` is hoeveel een euro voor de bedrijven telt voor de toezichthouder: bij 1 tellen de bedrijven en het publiek even zwaar; boven 1 tellen de bedrijven zwaarder. De loop gaat met `for name in firms:` door de regels, `score` is wat de regel `name` de toezichthouder waard is, en `best` en `best_score` houden de regel met de hoogste score tot nu toe bij. Vervang de `...` door de score: de `weight` maal wat de regel waard is voor de bedrijven, plus wat de regel waard is voor het publiek.

        De check roept `choose({"strict": 1, "light": 5}, {"strict": 8, "light": 2}, 1)` aan, en dat moet `"strict"` geven. Daarna `choose({"strict": 2, "audits": 3, "none": 9}, {"strict": 4, "audits": 6, "none": 1}, 1)`, dat `"none"` moet geven, en `choose({"audits": 5}, {"audits": 5}, 1)`, dat `"audits"` moet geven. Daarna meer gevallen, met de vier regels van de course en andere waarden van `weight` erbij.
        """),
        L.task("Maak de score de `weight` maal de waarde voor de bedrijven, plus de waarde voor het publiek."),
    ])
    return


@app.cell(hide_code=True)
def exercise_choose():
    box_choose = L.code_box("choose", lines=10)
    box_choose
    return (box_choose,)


@app.cell(hide_code=True)
def check_choose(box_choose):
    result_choose = L.check("choose", box_choose.value)
    result_choose
    return (result_choose,)


@app.cell(hide_code=True)
def hints_choose():
    L.hints(
        "choose",
        [
            "`score` is wat de regel `name` de toezichthouder waard is, `weight` hoe zwaar de bedrijven tellen, `firms[name]` wat de regel waard is voor de bedrijven, en `public[name]` wat de regel waard is voor het publiek. Hoe maak je van deze drie één score?",
            "Controleer met de hand met `choose({\"strict\": 1, \"light\": 4}, {\"strict\": 6, \"light\": 2}, 2)`: bij een `weight` van 2 scoort de strenge regel 2 × 1 + 6 = 8, en de lichte regel 2 × 4 + 2 = 10. De check verwacht dus `\"light\"`.",
            "`        score = ___ * ___[___] + ___[___]`",
        ],
        why="`weight * firms[name] + public[name]` telt elke euro voor de bedrijven `weight` keer en elke euro voor het publiek één keer. De check laat eerst gevallen zien waarin `weight` gelijk is aan 1, zodat het weglaten van `weight` alleen pas bij de andere gevallen fout gaat, zoals bij de vier regels van de course bij een `weight` van 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_markets():
    mo.md(r"""
    ### Oefening 4. Wie controleert de toezichthouders

    Gebruik de afbeeldingen van je `respond`, `escalate` en `choose`.
    """)
    return


@app.cell(hide_code=True)
def choice_markets_cell():
    choice_markets = L.choice(
        "markets",
        question="Op een regulatory market verdient een private toezichthouder geld aan de AI-bedrijven onder toezicht, en elk bedrijf mag overstappen naar een andere toezichthouder. Welke kant kan dat de toezichthouder op trekken, en wat houdt de toezichthouder tegen?",
        options={
            "strict": "Naar strengere controles, want bedrijven willen graag een strenge toezichthouder",
            "honest": "Nergens heen: de markt houdt elke toezichthouder vanzelf in toom",
            "right": "Naar mildere controles, tegengehouden door een overheid die de vergunning kan afpakken",
            "price": "Alleen naar hogere prijzen, want de overheid legt de uitkomsten vast, zodat de controles zelf nooit zwakker kunnen worden, wat de toezichthouder ook doet",
        },
        correct="right",
        why={
            "right": "Goed: bedrijven kunnen een toezichthouder verlaten, en dat trekt de toezichthouder naar de bedrijven toe, het gevaar dat Hadfield en Clark zelf noemen; de overheid trekt de andere kant op, door de toezichthouders te testen en de vergunning te schorsen of in te trekken als het misgaat. Het is een piramide één niveau hoger, met hetzelfde gevaar van regulatory capture. Wie moet controleren of de overheid blijft testen?",
            "strict": "Betaalt een bedrijf de eigen controles, dan heeft het bedrijf weinig aan een strenge toezichthouder, en het bedrijf kan overstappen naar een mildere. Welke kant trekt dat op?",
            "honest": "Hadfield en Clark vertrouwen niet op de markt alleen: de overheid geeft de toezichthouders een vergunning en controleert de toezichthouders. Waarom zou dat nodig zijn?",
            "price": "De overheid legt de uitkomsten vast, maar iemand moet controleren of een toezichthouder de uitkomsten echt haalt, en een toezichthouder betaald door de bedrijven kijkt misschien weg. Wat houdt de toezichthouder tegen?",
        },
    )
    choice_markets
    return (choice_markets,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Code is law: vier manieren om gedrag te sturen](/course/open/law-code-is-law?lang=nl) was de wet een van vier krachten; hier zag je hoe een toezichthouder de wet handhaaft, en hoe een toezichthouder kan opschuiven naar de bedrijven onder toezicht. In [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl) ging een `while`-loop door tot de voorwaarde `False` was; in je `escalate` klimt de loop op de piramide tot een trede werkt. Met je `respond` brengt bedrijf X de toezichthouder tot de schorsing van de vergunning en weer terug tot de waarschuwingsbrief, en bereikt bedrijf Y de top en blijft daar. Met je `escalate` geeft bedrijf C toe bij de bestuurlijke boete en bedrijf E bij geen enkele trede. Met je `choose` kiest een toezichthouder die beide kanten even zwaar laat tellen `audits`, en bij een `weight` van 2 `none`. In *De AI Act: van voorstel tot tijdlijn* volg je hoe de EU-wet over AI groeide van een strategie en een voorstel tot een wet die in stappen gaat gelden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_markets, result_choose, result_escalate, result_respond):
    L.wrap_up(result_respond, result_escalate, result_choose, choice_markets)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
