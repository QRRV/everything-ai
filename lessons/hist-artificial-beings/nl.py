# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-artificial-beings. Route: course/route/lessen/mens.yaml. Checks, de verhalen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-artificial-beings", "nl")
    C = L.checks   # de verhalen van de les, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl) en [Dictionaries](/course/open/py-dicts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_decide():
    quick_decide = L.choice(
        "quick-decide",
        question="In 1936 gaven Church en Turing elk een antwoord op het Entscheidungsproblem. Wat lieten Church en Turing zien?",
        options={
            "think": "Dat een machine kan denken",
            "right": "Dat geen procedure voor elke logische uitspraak beslist of de uitspraak geldig is",
            "boole": "Dat je logica kunt schrijven als een algebra van waar en onwaar",
            "all": "Dat een machine elke vraag over getallen beantwoordt, als de machine genoeg tijd en genoeg papier krijgt om op te schrijven",
        },
        correct="right",
        why={
            "right": "Church en Turing lieten elk zien dat zo'n procedure niet bestaat. In deze les ga je verder terug: naar verhalen over gemaakte wezens, sommige eeuwen oud.",
            "think": "Church en Turing beantwoordden in 1936 niet de vraag of een machine kan denken. Wat vroeg het Entscheidungsproblem? Zie [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl).",
            "boole": "Dat was Boole, in 1854. Wat vroeg het Entscheidungsproblem van 1928? Zie [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl).",
            "all": "Church en Turing lieten zien dat een procedure niet elke vraag kan beantwoorden. Welke vraag was het? Zie [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl).",
        },
    )
    quick_decide
    return (quick_decide,)


@app.cell(hide_code=True)
def quick_check_dict():
    quick_dict = L.choice(
        "quick-dict",
        question='Met `years = {"WALL-E": 2008, "Portal": 2007}`: wat geeft `years["Portal"]`?',
        options={
            "key": 'De key `"Portal"`',
            "first": "2008, de waarde van de eerste key",
            "right": '2007, de waarde van de key `"Portal"`',
            "error": "Een fout, want je zoekt in een dictionary op positie, net als in een lijst, en niet op de keys",
        },
        correct="right",
        why={
            "right": '`years["Portal"]` zoekt de key `"Portal"` op en geeft de waarde, 2007. In deze les geven twee dictionaries het type en het jaar van elk van 15 verhalen.',
            "key": 'Vierkante haken met een key geven de waarde bij de key, niet de key zelf. Welke waarde hoort bij `"Portal"`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).',
            "first": '2008 hoort bij de key `"WALL-E"`. Welke waarde hoort bij `"Portal"`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).',
            "error": 'Je zoekt in een dictionary op key, niet op positie. Welke waarde hoort bij `"Portal"`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).',
        },
    )
    quick_dict
    return (quick_dict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De meeste mensen kennen AI uit verhalen, veel eerder dan uit code. Verhalen over gemaakte wezens zijn veel ouder dan computers, en deze verhalen bepalen wat mensen verwachten: dat een machine zich tegen de makers keert, of de makers helpt, of gezelschap houdt. In deze les leer je de oudste van deze verhalen kennen, en sorteer je 15 verhalen op type met een dictionary.

    **Een voorbeeld uit het dagelijks leven.** Schrijft een krant over een nieuwe chatbot, dan staat er boven het stuk vaak een metalen robot met gloeiende ogen, terwijl een chatbot helemaal geen lichaam heeft. Het plaatje komt uit films, niet van de chatbot.
    """)
    return


@app.cell(hide_code=True)
def predict_type():
    guess_type = L.guess(
        "type",
        question="De lijst van de les heeft 15 verhalen met een gemaakt wezen, van 1818 tot 2021, elk met een van vier types: de rebel (keert zich tegen de makers), de helper, de metgezel en de geest die ons ontgroeit. Welk type heeft de meeste verhalen?",
        options={
            "helper": "De helper",
            "right": "De rebel",
            "companion": "De metgezel: gezelschap voor iemand",
            "even": "Alle vier hebben evenveel verhalen, want de lijst is zo gemaakt dat elk type even vaak voorkomt",
        },
        reveal="**De rebel.** 6 van de 15 verhalen, van \"Frankenstein\" (1818) tot \"Portal\" (2007), hebben een gemaakt wezen dat zich tegen de makers keert; elk ander type heeft er 3. In de lijst komen de oudste helper, metgezel en geest die ons ontgroeit allemaal uit 1956 of later. In deze les tel je de types en zoek je het oudste verhaal van elk type.",
    )
    guess_type
    return (guess_type,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Gemaakte wezens in oude verhalen.** In de Griekse mythen bewaakte een man van brons het eiland Kreta. In de joodse volksverhalen is een golem een wezen van klei of modder dat tot leven is gewekt. Het bekendste golemverhaal koppelt een golem aan Judah Loew ben Bezalel, een rabbijn in Praag aan het eind van de zestiende eeuw, maar dat verhaal werd pas in het begin van de negentiende eeuw opgeschreven, in de Duitse literatuur. In sommige verhalen staat het woord emet, Hebreeuws voor waarheid, op de golem, soms op het voorhoofd; wis de eerste letter uit, en er blijft met over: dood. In sommige versies slaat de golem uiteindelijk moordend op hol.

        **Machines die schreven en tekenden.** Tussen 1768 en 1774 bouwden Pierre en Henri-Louis Jaquet-Droz, vader en zoon, samen met Jean-Frédéric Leschot drie automaten in Zwitserland: een schrijver, een muzikant en een tekenaar. De schrijver schrijft elke tekst van hoogstens 40 letters, letter voor letter vastgelegd op een wiel: een programma, bijna twee eeuwen eerder dan de eerste computers. Alle drie werken nog, in het Musée d'Art et d'Histoire in Neuchâtel.

        **Een schepsel en een woord.** Op 1 januari 1818 verscheen in Londen de roman "Frankenstein; or, The Modern Prometheus", zonder de naam van de schrijver; de schrijver was Mary Shelley. Victor Frankenstein maakt in een wetenschappelijk experiment een levend schepsel uit lichaamsdelen en geeft het schepsel nooit een naam, en het schepsel keert zich tegen de maker. In 1920 publiceerde de Tsjechische schrijver Karel Čapek het toneelstuk "R.U.R.", Rossum's Universal Robots, dat in 1921 voor het eerst in Praag werd opgevoerd. De gemaakte arbeiders van het stuk gaven de wereld het woord robot, naar het Tsjechische robota: dwangarbeid. De robots van Čapek zijn geen metalen machines; de robots zijn op een chemische en biologische manier gemaakt, niet op een mechanische. Aan het eind komen de robots in opstand tegen de mensen.

        **Een paar types.** Films, boeken en games komen steeds terug bij een paar types gemaakte wezens, de **robotarchetypes**. Deze les gebruikt er vier, een eigen indeling: de **rebel** keert zich tegen de makers, de **helper** dient de makers, de **metgezel** houdt iemand gezelschap, en de **geest die ons ontgroeit** groeit voorbij wat de makers kunnen begrijpen of beheersen. De lijst van de les zet 15 verhalen op een tijdlijn, een rij per type:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Type | Wat het gemaakte wezen doet | In de lijst van de les |
        |---|---|---|
        | rebel | keert zich tegen de makers | "Frankenstein" (1818), "R.U.R." (1920), "2001: A Space Odyssey" (1968) met HAL 9000, "Blade Runner" (1982), "The Terminator" (1984), de game "Portal" (2007) |
        | helper | dient de makers | "Forbidden Planet" (1956) met Robby the Robot, "Star Wars" (1977) met R2-D2 en C-3PO, "WALL-E" (2008) |
        | metgezel | houdt iemand gezelschap | "The Iron Giant" (1999), "A.I. Artificial Intelligence" (2001), de roman "Klara and the Sun" (2021) |
        | geest die ons ontgroeit | groeit voorbij de makers | het verhaal "The Last Question" (1956) van Isaac Asimov, "Colossus: The Forbin Project" (1970), "Transcendence" (2014) |

        **Eén verhaal, meer types.** Een type is een manier om een verhaal te lezen, geen feit over het verhaal. Een helper die misgaat wordt een rebel, zoals sommige golems, en een andere lezer zet WALL-E misschien bij de metgezellen. Het gaat erom dat je zegt welke types je gebruikt, en waarom een verhaal hoort waar je het neerzet.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **robotarchetype** | ROO-bot-AR-che-tie-pe | een type gemaakt wezen waar verhalen steeds bij terugkomen, zoals de rebel, de helper, de metgezel of de geest die ons ontgroeit | `C.STORIES` |
        """),
        L.watch_out("De lijst heeft 15 verhalen die de course koos, niet elk verhaal met een gemaakt wezen. Een andere lijst geeft andere aantallen, dus zegt een telling eerst iets over de lijst, en pas iets over verhalen in het algemeen voor zover de lijst een goede steekproef is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Verhalen sorteren op type met een dictionary:

    1. Zoek het gemaakte wezen in het verhaal.
    2. Vraag wat het wezen met de makers doet: zich tegen de makers keren, de makers dienen, een van de makers gezelschap houden, of voorbij de makers groeien.
    3. Zet de titel als key in een dictionary, met het type als waarde.
    4. Loop met een `for`-regel langs de keys, en zoek de waarde van elke key op.
    5. Houd een tweede dictionary bij met een getal per type, en tel er 1 bij op voor elk verhaal van dat type.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.STORIES` is een dictionary met de titel van elk van de 15 verhalen van de les als key en het type als waarde, zoals `"rebel"`; `C.YEARS` heeft het jaar van elke titel. De cel loopt langs de titels en laat de metgezellen zien met het jaar, en daarna het aantal verhalen en het type van `"R.U.R."`. Voer de cel uit.
    """)
    return


@app.cell
def example_stories():
    for _title in C.STORIES:
        if C.STORIES[_title] == "companion":
            print(_title, C.YEARS[_title])
    print(len(C.STORIES), C.STORIES["R.U.R."])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De `for`-regel vindt de drie metgezellen in de volgorde van de dictionary, niet in de volgorde van de tijd: "Klara and the Sun" (2021) komt eerder dan "A.I. Artificial Intelligence" (2001). Zoek je het oudste verhaal van een type, dan vergelijk je jaren. In Oefening 1 tel je de verhalen van elk type; in Oefening 2 zoek je het oudste verhaal van elk type.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tel de types

        `count_types(stories)` krijgt een dictionary `stories` met een type bij elke titel. De `for`-regel loopt langs elke `title`, en `kind = stories[title]` zoekt het type op. De dictionary `counts` houdt een getal bij voor elk type dat al voorbijkwam. Is `kind` al een key van `counts`, vervang dan de `...` door de nieuwe telling: de telling tot nu toe, plus dit verhaal. Anders begint het `else`-deel de telling op 1.

        De check roept `count_types({"The Iron Giant": "companion", "2001: A Space Odyssey": "rebel", "Frankenstein": "rebel", "R.U.R.": "rebel", "Star Wars": "helper"})` aan, en dat moet `{"companion": 1, "rebel": 3, "helper": 1}` geven. Daarna andere dictionaries, met een lege dictionary erbij. De afbeelding laat je functie los op de 15 verhalen van de les.
        """),
        L.task("Tel de verhalen van elk type."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count_types", lines=10)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count_types", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count_types",
        [
            "`counts[kind]` is de telling van `kind` tot nu toe, en dit verhaal is er nog een van dat type.",
            "Tel je 1 op bij een waarde in een dictionary, dan zoek je de waarde op en tel je er 1 bij: met `d = {\"a\": 2}` geeft `d[\"a\"] + 1` het getal 3.",
            "`            counts[kind] = ___`",
        ],
        why="`counts[kind] = counts[kind] + 1` telt het verhaal mee bij het eigen type. Bij de 15 verhalen van de les komen de rebellen op 6, en elk ander type op 3.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_earliest():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het oudste verhaal van elk type

        `earliest(stories, years)` krijgt de dictionary `stories` en een dictionary `years` met het jaar van elke titel. De dictionary `first` houdt voor elk type de titel bij van het oudste verhaal tot nu toe. In de `for`-regel zoekt `kind = stories[title]` het type van `title` op, en het verhaal wordt `first[kind]` als het type nog niet in `first` staat, of als het verhaal ouder is dan het verhaal in `first[kind]`. Vervang de `...` door deze tweede test.

        De check roept `earliest` aan met dezelfde vijf verhalen en de jaren, en dat moet `{"companion": "The Iron Giant", "rebel": "Frankenstein", "helper": "Star Wars"}` geven. Daarna andere dictionaries. De afbeelding zet een ring om het verhaal dat je functie voor elk type van de 15 verhalen van de les geeft.
        """),
        L.task("Zoek het oudste verhaal van elk type."),
    ])
    return


@app.cell(hide_code=True)
def exercise_earliest():
    box_earliest = L.code_box("earliest", lines=8)
    box_earliest
    return (box_earliest,)


@app.cell(hide_code=True)
def check_earliest(box_earliest):
    result_earliest = L.check("earliest", box_earliest.value)
    result_earliest
    return (result_earliest,)


@app.cell(hide_code=True)
def hints_earliest():
    L.hints(
        "earliest",
        [
            "`first[kind]` is de titel van het oudste verhaal van `kind` tot nu toe, en `years` geeft het jaar van een titel. Het oudere verhaal heeft het kleinere jaar.",
            "Zoek beide jaren op en vergelijk de twee jaren met `<`: `years[\"R.U.R.\"] < years[\"2001: A Space Odyssey\"]` is `True`, want 1920 komt eerder dan 1968.",
            "`        if kind not in first or ___:`",
        ],
        why="`years[title] < years[first[kind]]` is `True` als dit verhaal ouder is dan het oudste verhaal tot nu toe, en dan neemt dit verhaal de plaats in. In de lijst van de les is \"Frankenstein\" (1818) de oudste rebel, en de oudste verhalen van de andere types komen uit 1956 en later.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_robot():
    mo.md(r"""
    ### Oefening 3. Waar het woord vandaan komt

    Terug naar Praag, en het toneelstuk van 1920.
    """)
    return


@app.cell(hide_code=True)
def choice_robot_cell():
    choice_robot = L.choice(
        "robot",
        question="Waar komt het woord robot vandaan?",
        options={
            "talos": "Van de man van brons uit de Griekse mythen",
            "right": "Van het toneelstuk \"R.U.R.\" (1920) van Čapek, naar het Tsjechische robota: dwangarbeid",
            "factory": "Van de eerste robots in fabrieken",
            "fair": "Van een bedrijf dat op een wereldtentoonstelling een lopende metalen machine liet zien en de machine noemde naar een Grieks woord voor dienaar",
        },
        correct="right",
        why={
            "right": "Het toneelstuk van Čapek uit 1920 gaf de wereld het woord robot, naar het Tsjechische robota, dwangarbeid. De robots van het stuk zijn op een chemische en biologische manier gemaakt, niet van metaal, en aan het eind komen de robots in opstand.",
            "talos": "De mythen zijn veel ouder dan het woord, en spreken van een man van brons. Welk toneelstuk van 1920 had gemaakte arbeiders?",
            "factory": "Robots in fabrieken kwamen tientallen jaren na het woord. Welk toneelstuk van 1920 gaf de gemaakte arbeiders deze naam?",
            "fair": "Het woord is niet Grieks. Wat betekent het Tsjechische woord robota?",
        },
    )
    choice_robot
    return (choice_robot,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl) ontmoette je mensen die droomden van redeneren als rekenen; hier ontmoette je verhalen over gemaakte wezens, van de golem tot robots op het scherm. De dictionaries uit [Dictionaries](/course/open/py-dicts?lang=nl) gaven elk verhaal een type en een jaar, en een tweede dictionary telde de types. De volgende les, *Verhalen en het AI-debat: Asimov, de Terminator en wat sciencefiction goed zag*, gaat over hoe zulke verhalen bepalen wat mensen denken dat AI gaat doen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_robot, result_count, result_earliest):
    L.wrap_up(result_count, result_earliest, choice_robot)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
