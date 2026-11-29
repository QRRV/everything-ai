# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-imitation-game. Route: course/route/lessen/mens.yaml. Checks, the contest of 36 rounds and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-imitation-game", "nl")
    C = L.checks   # the lesson's contest of 36 rounds and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl), en een over [Kans: tellen hoe vaak](/course/open/prob-basics?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_definition():
    quick_definition = L.choice(
        "quick-definition",
        question="Welk deel van de definitie van een AI-systeem in de AI Act mag, maar hoeft niet?",
        options={
            "infers": "Uit de input afleiden hoe het de output maakt",
            "machine": "Op een machine gebaseerd zijn",
            "right": "Zich na het inzetten aanpassen",
            "outputs": "Output maken met invloed op de fysieke of virtuele omgeving",
        },
        correct="right",
        why={
            "right": "De definitie zegt dat een systeem zich na het inzetten mag aanpassen; dus telt ook een spamfilter mee dat niet meer verandert. Deze les stelt een oudere vraag: niet wat als AI-systeem telt, maar of een machine kan denken.",
            "infers": "Afleiden is het belangrijkste deel: dit deel houdt een thermostaat met een regel van iemand anders buiten. Welk deel mag alleen? Zie [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl).",
            "machine": "Een radioloog leidt ook af, maar is een mens en geen AI-systeem. Welk deel mag alleen? Zie [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl).",
            "outputs": "Volgens de definitie hoort bij elk AI-systeem output die de fysieke of virtuele wereld bereikt. Welk deel mag alleen? Zie [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl).",
        },
    )
    quick_definition
    return (quick_definition,)


@app.cell(hide_code=True)
def quick_check_probability():
    quick_probability = L.choice(
        "quick-probability",
        question="In 12 rondes van een spel koos een beoordelaar 9 keer goed. Wat is, geteld uit deze rondes, de kans dat deze beoordelaar goed kiest?",
        options={
            "count": "9, het aantal rondes waarin de beoordelaar goed koos",
            "right": "0,75, want 9 gedeeld door 12",
            "flipped": "Ongeveer 1,33: 12 / 9",
            "wrong": "0,25, het aandeel rondes met een foute keuze",
        },
        correct="right",
        why={
            "right": "Tel je een kans uit pogingen, dan is de kans hoe vaak iets gebeurde op alle pogingen samen: 9 / 12 = 0,75. In deze les tel je zo'n aandeel voor de beoordelaars in het spel van Turing.",
            "count": "9 is hoe vaak het gebeurde, nog niet de kans: een kans is op alle pogingen samen. Door welk getal deel je? Zie [Kans: tellen hoe vaak](/course/open/prob-basics?lang=nl).",
            "flipped": "Een kans ligt tussen 0 en 1, en 12 / 9 is groter dan 1. Welk getal staat boven de deelstreep? Zie [Kans: tellen hoe vaak](/course/open/prob-basics?lang=nl).",
            "wrong": "0,25 is de kans op een foute keuze: 3 van de 12 rondes. Wat is de kans op een goede keuze? Zie [Kans: tellen hoe vaak](/course/open/prob-basics?lang=nl).",
        },
    )
    quick_probability
    return (quick_probability,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Chatbots beantwoorden vragen, schrijven gedichten en halen examens, en mensen discussiëren over de vraag of chatbots denken of begrijpen. Zo'n discussie kan eindeloos duren als niemand het eens is over wat denken betekent. In 1950 stelde Alan Turing iets anders voor: zet de vraag opzij, en speel een spel met een uitslag die je kunt tellen. In deze les leer je dat spel kennen en tel je de uitslag zelf.

    **Een voorbeeld uit het dagelijks leven.** Chat je met de klantenservice van een webwinkel, dan weet je in het begin niet altijd of een mens of een computer antwoordt. Na een paar vragen weet je het vaak wel. Het spel van Turing maakt hier een test van: hoe vaak kiest iemand die vragen stelt goed?
    """)
    return


@app.cell(hide_code=True)
def predict_judge():
    guess_judge = L.guess(
        "judge",
        question="In het spel van Turing chat een beoordelaar via getypte tekst met een mens en een machine, en moet zeggen welke de machine is. Stel dat niets in de antwoorden de machine verraadt. Hoe vaak kiest de beoordelaar goed?",
        options={
            "never": "Nooit, want de machine wint elke ronde",
            "right": "Ongeveer de helft van de keren, zoals bij gokken",
            "always": "Altijd, want een beoordelaar kan blijven vragen tot de machine een fout maakt",
            "seventy": "In 70 procent van de rondes, zoals Turing voorspelde",
        },
        reveal="**Ongeveer de helft van de keren, zoals bij gokken.** Verraadt niets de machine, dan kan de beoordelaar alleen gokken, en een gok tussen twee spelers is de helft van de keren goed. Hoe dichter het aandeel goede keuzes van de beoordelaar bij 0,5 komt, hoe beter de machine een mens nadoet. De voorspelling van Turing vroeg minder: niet meer dan 0,7.",
    )
    guess_judge
    return (guess_judge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De vraag.** In 1950 publiceerde Alan Turing in het tijdschrift "Mind" een stuk dat begint met het voorstel om de vraag "Kunnen machines denken?" te bekijken. Turing vond de vraag, zo gesteld, te zinloos om te beantwoorden, omdat alles afhangt van wat de woorden machine en denken betekenen. Turing verving de vraag dus door een spel.

        **Het imitatiespel.** In de eerste beschrijving van Turing spelen drie mensen het spel: een man (A), een vrouw (B) en een ondervrager (C), man of vrouw. De ondervrager zit in een aparte kamer en moet uitzoeken wie van de andere twee de man is en wie de vrouw. De antwoorden worden getypt, het liefst via een telex, zodat stem en handschrift niets verraden. Dan vraagt Turing wat er gebeurt als een machine in dit spel de plaats van A inneemt. Nu kent men het spel vooral in een eenvoudigere vorm, de Turingtest: een beoordelaar chat via getypte tekst met een mens en een machine, en moet zeggen welke de machine is.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een voorspelling die je kunt tellen.** Turing verwachtte dat computers met een opslagcapaciteit van zo'n 10⁹ over ongeveer vijftig jaar het spel zo goed zouden spelen dat een gemiddelde ondervrager na vijf minuten vragen niet meer dan 70 procent kans heeft om goed te kiezen. In getallen: na vijf minuten is het aandeel goede keuzes van de beoordelaars hoogstens 0,7. Met alleen gokken kom je op ongeveer 0,5, en met altijd de machine betrappen op 1. Turing verwachtte ook dat men aan het eind van de eeuw over denkende machines zou kunnen spreken zonder tegenspraak te verwachten.

        **Negen tegenwerpingen.** Turing behandelde negen tegenwerpingen tegen het idee dat machines kunnen denken, en beantwoordde elke tegenwerping:

        | Tegenwerping | In het kort |
        |---|---|
        | De theologische tegenwerping | denken vraagt om een onsterfelijke ziel, en een machine heeft geen ziel |
        | De kop-in-het-zandtegenwerping | de gevolgen van denkende machines zouden te vreselijk zijn |
        | De wiskundige tegenwerping | uitkomsten uit de logica laten grenzen zien aan wat een machine kan |
        | Het argument van het bewustzijn | een machine zou moeten voelen, niet alleen woorden maken |
        | Argumenten van allerlei onvermogens | "een machine kan nooit X", zoals aardig zijn of fouten maken |
        | De tegenwerping van Lady Lovelace | een machine doet alleen wat wij opdragen, en kan niets nieuws voortbrengen |
        | Het argument van de continuïteit van het zenuwstelsel | een brein werkt met doorlopende signalen, een computer in afzonderlijke stappen |
        | Het argument van het informele gedrag | geen enkele verzameling regels dekt alles wat een mens doet |
        | Het argument van buitenzintuiglijke waarneming | mensen hebben misschien telepathie, en een machine niet |

        De tegenwerping van Lady Lovelace gaat terug op de aantekeningen van Ada Lovelace bij de Analytical Engine van Charles Babbage: deze machine kan volgens Lovelace niets nieuws voortbrengen.

        **Oudere wortels.** Het idee van een test met taal is ouder. In "Discours de la méthode" (1637) schreef Descartes dat machines die op ons lijken nooit woorden of tekens zouden kunnen gebruiken zoals wij doen om onze gedachten aan anderen kenbaar te maken. Descartes verwachtte dat machines voor zo'n test zouden zakken; Turing liet de uitkomst open, om te tellen.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **Turingtest** | TJOE-ring-test | een test die Alan Turing in 1950 voorstelde: een beoordelaar chat schriftelijk met een mens en een machine, en als de beoordelaar niet betrouwbaar kan zeggen welke de machine is, slaagt de machine | `C.share_right(C.RIGHTS)` |
        | **imitatiespel** | ie-mie-TAA-tsie-spel | de naam die Turing zelf aan het spel gaf: een ondervrager stelt twee verborgen spelers schriftelijk vragen en moet de twee uit elkaar houden | `C.ROUNDS` |
        """),
        L.watch_out("Slagen voor het spel betekent dat een machine een tijdje kan chatten als een mens. Een andere vraag is of dat genoeg is voor denken of begrijpen, en niet iedereen is het met Turing eens dat een spel deze vraag kan beslissen."),
        L.watch_out("De 36 rondes van deze les zijn verzonnen door de course. Echte wedstrijden hebben veel beoordelaars, en de uitslag hangt af van de beoordelaars, de tijd en de regels van het spel."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Tel de uitslag van een imitatiespel:

    1. Houd een logboek bij: per ronde hoe lang het gesprek duurde en of de beoordelaar de machine aanwees.
    2. Tel de rondes waarin de beoordelaar goed koos, en deel door het aantal rondes: het aandeel goede keuzes.
    3. Leg het aandeel naast 0,5, wat gokken oplevert, en naast 0,7, de grens van Turing.
    4. Tel per lengte van het gesprek, want de grens van Turing gaat over vijf minuten.
    5. Zeg wat de telling niet zegt: of de machine denkt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SAMPLE` is een lijst met de eerste zes rondes van een verzonnen wedstrijd. Elke ronde is een dictionary met twee keys: `"minutes"`, hoe lang de beoordelaar chatte, en `"right"`, dat `True` is als de beoordelaar de machine aanwees en `False` als de beoordelaar werd beetgenomen. Voer de cel uit.
    """)
    return


@app.cell
def example_rounds():
    for _one in C.SAMPLE:
        print(_one)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In 4 van deze 6 rondes koos de beoordelaar goed: een aandeel van 4 / 6, ongeveer 0,67. Dat ligt onder 0,7, dus haalt de machine in deze kleine steekproef de grens van Turing. Maar slechts twee van de zes rondes duurden vijf minuten, en zes rondes zijn weinig. De hele wedstrijd staat in `C.ROUNDS` en heeft 36 rondes: in Oefening 1 tel je het aandeel voor alle rondes; in Oefening 2 tel je het aandeel per lengte van het gesprek.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_share_right():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het aandeel goede keuzes

        `share_right(rights)` krijgt een lijst `rights` met `True` voor elke ronde waarin de beoordelaar de machine aanwees, en `False` voor elke ronde waarin de beoordelaar werd beetgenomen. `right` begint bij 0, en de `for`-loop gaat met `was_right` door de lijst en telt bij elke `True` 1 op bij `right`. Vervang de `...` zodat de functie het aandeel rondes teruggeeft waarin de beoordelaar goed koos: een getal van 0 tot 1.

        De check roept `share_right([True, True, False, True])` aan, wat `0.75` moet geven, en `share_right([True, False])`, wat `0.5` moet geven. Daarna de hele wedstrijd. De afbeelding laat de 36 rondes zien, en waar je aandeel van de hele wedstrijd op de schaal van 0 tot 1 ligt.
        """),
        L.task("Geef het aandeel goede keuzes terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_right():
    box_share_right = L.code_box("share_right", lines=7)
    box_share_right
    return (box_share_right,)


@app.cell(hide_code=True)
def check_share_right(box_share_right):
    result_share_right = L.check("share_right", box_share_right.value)
    result_share_right
    return (result_share_right,)


@app.cell(hide_code=True)
def hints_share_right():
    L.hints(
        "share_right",
        [
            "`right` is het aantal rondes waarin de beoordelaar goed koos, en `len(rights)` is het aantal rondes in de lijst. Een aandeel is een telling gedeeld door een totaal, met `/`; `return` geeft de uitkomst terug.",
            "Reken het eerste geval na: `[True, True, False, True]` heeft 3 goede keuzes in 4 rondes, en 3 gedeeld door 4 is 0,75. Welke van de twee namen is de telling, en welke geeft het totaal?",
            "`    return ___`",
        ],
        why="`right / len(rights)` is het aandeel rondes waarin de beoordelaar goed koos: een kans die je uit pogingen telt. Over de hele wedstrijd is het 24 / 36, ongeveer 0,67: onder de grens van Turing, 0,7, en ruim boven de 0,5 van gokken.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_after():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Per lengte van het gesprek

        De grens van Turing gaat over vijf minuten vragen, en in de wedstrijd duurden sommige gesprekken 2 minuten en andere 10. `share_after(rounds, minutes)` krijgt het hele logboek `rounds`, een lijst dictionaries zoals in het uitgewerkte voorbeeld, en een lengte van het gesprek `minutes`. De `for`-loop gaat met `one` door de rondes; `total` telt de rondes die `minutes` minuten duurden, en `right` telt de rondes daarvan waarin de beoordelaar goed koos. Vervang de `...` door de voorwaarde voor een ronde die `minutes` minuten duurde.

        De check roept `share_after([{"minutes": 5, "right": True}, {"minutes": 2, "right": False}, {"minutes": 5, "right": False}], 5)` aan, wat `0.5` moet geven, en dezelfde rondes met `2`, wat `0.0` moet geven. Daarna de hele wedstrijd. De afbeelding laat je aandeel zien voor gesprekken van 2, 5 en 10 minuten, naast gokken en de grens van Turing.
        """),
        L.task("Tel alleen de rondes van één lengte van het gesprek."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_after():
    box_share_after = L.code_box("share_after", lines=10)
    box_share_after
    return (box_share_after,)


@app.cell(hide_code=True)
def check_share_after(box_share_after):
    result_share_after = L.check("share_after", box_share_after.value)
    result_share_after
    return (result_share_after,)


@app.cell(hide_code=True)
def hints_share_after():
    L.hints(
        "share_after",
        [
            "`one` is de ronde waar de loop is, en `one[\"minutes\"]` is hoe lang dat gesprek duurde. `minutes` is de lengte van het gesprek waarvoor de functie telt. Een ronde hoort bij de telling als de twee gelijk zijn: vergelijk de twee met `==` na `if`.",
            "Reken één ronde na: `{\"minutes\": 2, \"right\": False}`, terwijl de functie telt voor `minutes` gelijk aan 5. Hoort deze ronde bij de telling? En een ronde van 10 minuten?",
            "`        if ___:`",
        ],
        why="`one[\"minutes\"] == minutes` houdt alleen de rondes van deze lengte. Over de hele wedstrijd: na 2 minuten 0,5, net als bij gokken; na 5 minuten ongeveer 0,67, net onder de grens van Turing; na 10 minuten ongeveer 0,83, erboven. Met meer tijd betrappen de beoordelaars deze machine vaker.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_objection():
    mo.md(r"""
    ### Oefening 3. Welke tegenwerping?

    Je telling zegt hoe vaak de beoordelaars werden beetgenomen, niet of de machine denkt. Turing wist dat mensen bezwaar zouden maken, en de tegenwerpingen uit het stuk komen terug in wat mensen nu over chatbots zeggen.
    """)
    return


@app.cell(hide_code=True)
def choice_objection_cell():
    choice_objection = L.choice(
        "objection",
        question="Iemand zegt: \"Een chatbot doet alleen wat de makers en de trainingsdata erin stopten, dus kan een chatbot nooit iets nieuws bedenken.\" Bij welke van de negen tegenwerpingen van Turing ligt dit het dichtst?",
        options={
            "consciousness": "Het argument van het bewustzijn",
            "theological": "De theologische tegenwerping",
            "mathematical": "De wiskundige tegenwerping, vanuit de grenzen van de logica",
            "right": "De tegenwerping van Lady Lovelace",
        },
        correct="right",
        why={
            "right": "Ada Lovelace schreef dat de Analytical Engine niets nieuws kan voortbrengen: de machine doet wat iemand opdraagt. De opmerking over de chatbot zegt hetzelfde. Een latere les gaat over de vraag of de tegenwerping ook klopt voor machines die uit data leren.",
            "consciousness": "Het argument van het bewustzijn gaat over voelen: een machine zou moeten voelen, niet alleen woorden maken. De opmerking gaat over iets anders: iets nieuws maken. Welke tegenwerping is dat?",
            "theological": "De theologische tegenwerping zegt dat denken een ziel vraagt. De opmerking gaat over iets nieuws maken, meer dan wat erin ging. Welke tegenwerping gaat terug op aantekeningen bij de Analytical Engine?",
            "mathematical": "De wiskundige tegenwerping gebruikt uitkomsten uit de logica om te laten zien wat machines niet kunnen. De opmerking gaat over iets nieuws maken, meer dan wat erin ging. Welke tegenwerping is dat?",
        },
    )
    choice_objection
    return (choice_objection,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat telt als een AI-systeem? Definities in normen en wetten](/course/open/phil-defining-ai-systems?lang=nl) besliste een definitie wat meetelt; hier zette Turing een spel in de plaats van een definitie, en met wat je leerde in [Kans: tellen hoe vaak](/course/open/prob-basics?lang=nl) telde je de uitslag als een aandeel goede keuzes. In *De Chinese kamer: sterke en zwakke AI* ontmoet je een argument dat slagen voor zo'n test niet hetzelfde is als begrijpen: een kamer die in het Chinees antwoordt zonder een woord te begrijpen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_objection, result_share_after, result_share_right):
    L.wrap_up(result_share_right, result_share_after, choice_objection)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
