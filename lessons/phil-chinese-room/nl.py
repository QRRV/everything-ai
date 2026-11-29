# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-chinese-room. Route: course/route/lessen/mens.yaml. Checks, het regelboek en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-chinese-room", "nl")
    C = L.checks   # het regelboek van de les, de spreker en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl), en een over [Dictionaries](/course/open/py-dicts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_imitation():
    quick_imitation = L.choice(
        "quick-imitation",
        question="In een wedstrijd kozen de beoordelaars na vijf minuten vragen in 62 van de 100 rondes goed. Wat zegt dat over de voorspelling van Turing?",
        options={
            "think": "Het laat zien dat de machine denkt",
            "right": "De machine haalt de grens van Turing, want 0,62 ligt onder 0,7",
            "guess": "De beoordelaars gokten, want 0,62 ligt dicht bij 0,5",
            "fails": "De machine zakt, want in meer dan de helft van de rondes kozen de beoordelaars goed",
        },
        correct="right",
        why={
            "right": "Turing voorspelde dat een gemiddelde ondervrager na vijf minuten in niet meer dan 70 procent van de gevallen goed zou kiezen, en 0,62 ligt onder deze grens. De vraag van deze les is of zo'n machine dan iets begrijpt.",
            "think": "Turing zette de vraag of machines denken opzij en telde in plaats daarvan een spel: de telling zegt hoe vaak de beoordelaars werden beetgenomen. Waar ligt 0,62 naast de grens van Turing, 0,7? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
            "guess": "Gokken geeft 0,5, en 0,62 ligt erboven; dus betrapten de beoordelaars de machine vaker dan bij toeval. De voorspelling van Turing gaat over 0,7: waar ligt 0,62? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
            "fails": "Turing vroeg niet dat de machine de beoordelaars in de meeste rondes beetneemt: een gemiddelde ondervrager zou in niet meer dan 70 procent van de gevallen goed kiezen. Waar ligt 0,62? Zie [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl).",
        },
    )
    quick_imitation
    return (quick_imitation,)


@app.cell(hide_code=True)
def quick_check_dicts():
    quick_dicts = L.choice(
        "quick-dicts",
        question="`book = {\"你好\": \"hello\", \"谢谢\": \"thank you\"}`. Wat geeft `book[\"谢谢\"]`?",
        options={
            "key": "`\"谢谢\"`, de key zelf",
            "error": "Een fout, want keys kunnen geen Chinese tekens zijn",
            "right": "`\"thank you\"`, de waarde bij deze key",
            "first": "`\"hello\"`, de eerste waarde",
        },
        correct="right",
        why={
            "right": "Vierkante haken met een key geven de waarde bij deze key: `\"thank you\"`. In deze les is zo'n dictionary het regelboek van een kamer die in het Chinees antwoordt.",
            "key": "Met de key zoek je op; de haken geven wat onder de key bewaard is. Welke waarde staat bij `\"谢谢\"`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
            "error": "Elke tekst kan een key zijn, in elk schrift. Wat vindt Python bij `\"谢谢\"`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
            "first": "Opzoeken gaat niet op plaats: `book[\"谢谢\"]` vindt de key `\"谢谢\"`, waar deze ook staat. Welke waarde staat ernaast? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
        },
    )
    quick_dicts
    return (quick_dicts,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Chatbots beantwoorden vragen in veel talen, en vaak lijkt een antwoord geschreven door iemand die de vraag begreep. Begrijpen chatbots iets? In 1980 betoogde John Searle dat een computer niets kan begrijpen door alleen een programma uit te voeren, hoe goed de antwoorden ook zijn. Over het argument van de Chinese kamer wordt in de filosofie van AI nog altijd veel gediscussieerd. In deze les bouw je zelf zo'n kamer.

    **Een voorbeeld uit het dagelijks leven.** Met een taalgidsje op vakantie kun je bij een vraag van een ober de passende zin opzoeken en voorlezen, en misschien begrijpt de ober je prima. Toch spreek je de taal niet: je zocht alleen passende vormen op een bladzijde. Het gedachte-experiment van Searle maakt hier een argument over computers van.
    """)
    return


@app.cell(hide_code=True)
def predict_person():
    guess_person = L.guess(
        "person",
        question="Searle bedacht iemand die geen Chinees leest, opgesloten in een kamer met een regelboek in het Engels. Onder de deur door komen vragen in het Chinees binnen; het regelboek zegt welke tekens de persoon terug moet geven, en van buiten zijn de antwoorden niet te onderscheiden van de antwoorden van iemand die Chinees spreekt. Wat concludeerde Searle over de persoon?",
        options={
            "understands": "De persoon begrijpt Chinees, want niemand buiten kan de antwoorden onderscheiden",
            "learns": "Na genoeg vragen leert de persoon Chinees",
            "right": "De persoon begrijpt geen Chinees, hoe goed de antwoorden ook zijn",
            "unknown": "Niemand kan weten wat de persoon begrijpt",
        },
        reveal="**De persoon begrijpt geen Chinees, hoe goed de antwoorden ook zijn.** De persoon volgt regels over de vorm van de tekens; de betekenis van de tekens komt de kamer nooit binnen. Volgens Searle doet een computer met een programma hetzelfde: de computer volgt regels voor symbolen. Begrijpt de persoon geen Chinees, dan is het programma uitvoeren ook voor de computer niet genoeg om Chinees te begrijpen.",
    )
    guess_person
    return (guess_person,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De kamer.** In 1980 publiceerde John Searle een stuk over geest, brein en programma's in het tijdschrift "Behavioral and Brain Sciences", samen met reacties van 27 onderzoekers en de antwoorden van Searle daarop. In het stuk beschrijft Searle een gedachte-experiment: Searle zit opgesloten in een kamer met stapels Chinese tekst en een boek met regels in het Engels. Searle begrijpt niets van Chinees. Onder de deur door komen Chinese tekens binnen; de regels zeggen alleen welke tekens terug moeten bij welke tekens, en door de regels te volgen stuurt Searle antwoorden in het Chinees naar buiten. Stel dat de regels zo goed zijn dat niemand de antwoorden kan onderscheiden van de antwoorden van mensen die Chinees spreken. Dan denken de mensen buiten dat in de kamer een Chinese spreker zit. Toch begrijpt de persoon binnen nog steeds geen Chinees.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Sterke en zwakke AI.** Searle noemde de volgende bewering sterke AI: een computer met het juiste programma is echt een geest, en begrijpt iets in de letterlijke zin van het woord. Het argument richt zich tegen deze bewering. Met zwakke AI had Searle geen moeite: de opvatting dat computers nuttig gereedschap zijn om de geest te bestuderen, bijvoorbeeld in de psychologie en de taalkunde. Een computer met een programma doet wat de persoon in de kamer doet: de computer volgt regels voor symbolen. Begrijpt de persoon geen Chinees door de regels te volgen, dan begrijpt een computer ook niets door het programma uit te voeren.

        **Vorm en betekenis.** Later vatte Searle het punt samen in één zin: syntaxis alleen vormt geen semantiek, en is er ook niet genoeg voor. Syntaxis is de vorm en de volgorde van symbolen: waar regels naar kunnen kijken. Semantiek is wat de symbolen betekenen. In de kamer telt alleen de vorm, en de betekenis komt nooit binnen. De kamer zou slagen voor een Turingtest in het Chinees; volgens het argument van Searle is slagen voor zo'n test niet genoeg om te begrijpen.

        **Zes reacties.** Het stuk beantwoordde al zes reacties op het argument:

        | Reactie | In het kort | Antwoord van Searle |
        |---|---|---|
        | De systeemreactie | de persoon begrijpt niets, maar het systeem als geheel wel: de persoon met het regelboek en de papieren | laat de persoon het regelboek uit het hoofd leren en al het werk in het hoofd doen: dan zit niets in het systeem wat niet in de persoon zit, en nog steeds begrijpt niemand Chinees |
        | De robotreactie | stop het programma in een robot met camera's en motoren, zodat het programma de wereld ziet en erin handelt | een camera en motoren leveren alleen meer symbolen erin en eruit; binnen gaan de regels nog steeds alleen over symbolen |
        | De breinsimulatorreactie | laat het programma stap voor stap nabootsen hoe de neuronen in het brein van een Chinese spreker vuren | Searle stelde zich zo'n nabootsing voor met waterleidingen en kleppen: de leidingen begrijpen ook geen Chinees |
        | De combinatiereactie | een robot met een programma dat een brein nabootst, samen als één systeem | drie reacties zonder succes tellen samen niet op: nul keer drie is nul |
        | De andere-geestenreactie | we weten alleen uit gedrag dat andere mensen iets begrijpen, en voor computers geldt hetzelfde | de vraag is niet hoe we weten dat een ander iets begrijpt, maar wat we beweren als we dat zeggen |
        | De vele-woningenreactie | ooit kunnen er machines komen met alles wat nodig is om te begrijpen | misschien, maar dan gaat de bewering niet meer over programma's, en dat maakt het project van sterke AI triviaal |

        **Nog open.** Het argument maakte geen eind aan het debat. Pat Hayes omschreef de cognitiewetenschap ooit als het lopende onderzoeksproject om het argument van Searle te weerleggen. Volgens de Internet Encyclopedia of Philosophy heeft het debat geen beslissing opgeleverd. Critici verdedigen nog altijd de systeemreactie, en anderen staan nog altijd aan de kant van Searle.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **Chinese kamer** | sjie-NEE-zuh KAA-mur | het gedachte-experiment van John Searle uit 1980: iemand zonder kennis van Chinees beantwoordt Chinese vragen perfect met een regelboek; dus is een programma uitvoeren op zichzelf niet genoeg om iets te begrijpen | `C.room(C.RULEBOOK, C.UNKNOWN)` |
        | **sterke AI** | STEE-ruh aa-IE | de bewering dat een computer met het juiste programma echt een geest zou hebben en echt zou begrijpen, in plaats van alleen te doen alsof | |
        | **zwakke AI** | ZWAK-kuh aa-IE | de bewering dat computers denken kunnen nabootsen en nuttig gereedschap zijn om de geest te bestuderen, zonder te zeggen dat computers echt denken | |
        """),
        L.watch_out("Het regelboek van Searle staat voor elk programma, hoe ingewikkeld ook. De eenvoudigste vorm van een programma is een tabel om elke vraag in op te zoeken: de kamer van deze les. Het argument moet voor elk programma gelden, want elk programma volgt regels voor symbolen."),
        L.watch_out("In populaire teksten betekent sterke AI soms een machine met alle vaardigheden van een mens, en zwakke AI een machine voor een paar taken. In deze course zijn sterke en zwakke AI de beweringen van Searle over de geest."),
        L.watch_out("Het regelboek, de antwoorden van de spreker en de betekenissen in deze les zijn verzonnen door de course, in eenvoudig Mandarijn."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Voer het gedachte-experiment uit:

    1. Neem een programma dat vragen beantwoordt: hier een regelboek met bij elke vraag een antwoord.
    2. Zet een persoon zonder kennis van de taal in de plaats van het programma, en laat deze persoon de regels met de hand volgen.
    3. Vergelijk de antwoorden met de antwoorden van iemand die de taal spreekt: zolang de antwoorden kloppen, kan niemand buiten de twee uit elkaar houden.
    4. Vraag je af wat de persoon begrijpt.
    5. Vraag je af wat er verandert als een computer dezelfde regels volgt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.RULEBOOK` is het regelboek van de kamer, een dictionary: elke key is een vraag in het Chinees, en de waarde is het antwoord dat de kamer teruggeeft. `C.MEANING[L.lang]` zegt wat elke tekst betekent: wat de persoon in de kamer nooit ziet. Voer de cel uit.
    """)
    return


@app.cell
def example_rulebook():
    for _question in C.RULEBOOK:
        _answer = C.RULEBOOK[_question]
        print(_question, "->", _answer)
        print("   ", C.MEANING[L.lang][_question], "->", C.MEANING[L.lang][_answer])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Vier vragen, vier antwoorden. Van elk paar regels in de uitvoer heeft de persoon in de kamer alleen de bovenste: welke vormen binnenkomen, en welke vormen terug moeten. Voor jou staat in de ingesprongen regels wat de vormen betekenen. Krijgt de kamer een vraag buiten het boek, zoals `C.UNKNOWN` (Hoe heet je?), dan geeft de kamer `"请再说一遍。"` terug: Zeg het nog eens, alsjeblieft. In Oefening 1 schrijf je de kamer als functie; in Oefening 2 test je de kamer tegen iemand die Chinees spreekt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_room():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De kamer

        `room(rulebook, question)` krijgt een regelboek `rulebook`, een dictionary van vragen naar antwoorden, en een vraag `question`. Staat de vraag in het boek, dan geeft de kamer het antwoord uit het boek terug; anders geeft de kamer `"请再说一遍。"` terug. Vervang de `...` zodat de functie het antwoord teruggeeft dat het regelboek bij `question` geeft.

        De check roept `room(C.RULEBOOK, "你会说中文吗？")` aan, wat `"会。"` moet geven, en `room(C.RULEBOOK, "你叫什么名字？")`, wat `"请再说一遍。"` moet geven. Daarna elke vraag uit het boek. De afbeelding laat elke vraag zien met het antwoord van je kamer, en daaronder wat beide betekenen.
        """),
        L.task("Geef het antwoord uit het regelboek terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_room():
    box_room = L.code_box("room", lines=5)
    box_room
    return (box_room,)


@app.cell(hide_code=True)
def check_room(box_room):
    result_room = L.check("room", box_room.value)
    result_room
    return (result_room,)


@app.cell(hide_code=True)
def hints_room():
    L.hints(
        "room",
        [
            "`rulebook` is een dictionary: elke key is een vraag, en de waarde is het antwoord. `question` is de binnengekomen vraag. Vierkante haken na een dictionary geven de waarde bij een key; `return` geeft de uitkomst terug.",
            "Reken het eerste geval na: in `C.RULEBOOK` heeft de key `\"你会说中文吗？\"` de waarde `\"会。\"`. Hoe haal je deze waarde uit de dictionary, met de vraag als key?",
            "`        return ___`",
        ],
        why="`rulebook[question]` zoekt het antwoord op aan de hand van alleen de vorm van de vraag: de functie hoeft nooit te weten wat de vraag betekent. Meer doet de persoon in de kamer van Searle ook niet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_agree_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Zo goed als een spreker?

        Van buiten slaagt de kamer zolang de antwoorden kloppen met de antwoorden van iemand die Chinees spreekt. `agree_share(rulebook, speaker)` krijgt het regelboek `rulebook` en een dictionary `speaker` met bij elk van een aantal vragen het antwoord van iemand die Chinees spreekt. De functie mag de eigen `room` van de course gebruiken. `same` begint bij 0, en de `for`-loop gaat met `question` door de vragen van de spreker en telt 1 op bij `same` voor elke vraag waarbij de kamer het antwoord van de spreker geeft. Aan het eind is `same / len(speaker)` het aandeel van deze vragen. Vervang de `...` door de voorwaarde voor een vraag waarbij de twee antwoorden gelijk zijn.

        De check roept `agree_share(C.RULEBOOK, C.SHOWN_SPEAKER)` aan, met drie vragen, wat een derde moet geven, ongeveer `0.33`, en `agree_share(C.RULEBOOK, {"你好吗？": "我很好，谢谢。"})`, wat `1.0` moet geven. Daarna de spreker van de course, `C.SPEAKER`, met zes vragen. De afbeelding laat de vragen en antwoorden van de spreker zien naast de antwoorden van de kamer, met bij elke vraag een teken van je functie.
        """),
        L.task("Tel de vragen waarbij de kamer antwoordt als de spreker."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree_share():
    box_agree_share = L.code_box("agree_share", lines=7)
    box_agree_share
    return (box_agree_share,)


@app.cell(hide_code=True)
def check_agree_share(box_agree_share):
    result_agree_share = L.check("agree_share", box_agree_share.value)
    result_agree_share
    return (result_agree_share,)


@app.cell(hide_code=True)
def hints_agree_share():
    L.hints(
        "agree_share",
        [
            "`room` geeft het antwoord van de kamer terug als je het regelboek en een vraag meegeeft: hier `rulebook` en `question`. `speaker` bevat de antwoorden van de spreker, met de vragen als keys. Een vraag telt mee als de twee antwoorden gelijk zijn: vergelijk de twee met `==` na `if`.",
            "Reken één vraag na: bij `\"你叫什么名字？\"` geeft de kamer `\"请再说一遍。\"` terug, en de spreker zegt `\"我叫小明。\"`. Moet `same` bij deze vraag omhoog? En bij `\"你会说中文吗？\"`?",
            "`        if ___:`",
        ],
        why="`room(rulebook, question) == speaker[question]` telt de vragen waarbij niemand buiten de kamer van de spreker kan onderscheiden. Bij de spreker van de course is dat 3 van de 6, een aandeel van 0,5: de kamer zakt bij de twee nieuwe vragen, en bij het weer, want de kamer kan niet naar buiten kijken. Bij vragen met een vast antwoord kan de kamer perfect zijn, met vormen uit een boek.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reply():
    mo.md(r"""
    ### Oefening 3. De systeemreactie

    Je kamer antwoordt zonder te weten wat de antwoorden betekenen. Sommige critici van Searle zeiden: misschien begrijpt de persoon geen Chinees, terwijl de kamer als geheel het wel begrijpt.
    """)
    return


@app.cell(hide_code=True)
def choice_reply_cell():
    choice_reply = L.choice(
        "reply",
        question="De systeemreactie zegt: de persoon in de kamer begrijpt geen Chinees, maar het systeem als geheel wel, de persoon samen met het regelboek en de papieren. Wat antwoordde Searle?",
        options={
            "robot": "Stop de kamer in een robot met camera's, zodat de kamer de wereld ziet",
            "right": "Laat de persoon het regelboek uit het hoofd leren: nog steeds begrijpt niemand Chinees",
            "agree": "Searle gaf toe dat het systeem als geheel Chinees begrijpt, en liet het hele argument vallen",
            "test": "Test de kamer langer, tot de kamer een fout maakt",
        },
        correct="right",
        why={
            "right": "Searle liet de persoon het hele regelboek uit het hoofd leren en al het werk in het hoofd doen: dan zit niets in het systeem wat niet in de persoon zit, en nog steeds begrijpt de persoon geen Chinees. Critici antwoorden weer dat een systeem iets kan wat geen enkel onderdeel kan; het debat gaat door.",
            "robot": "Dat is een andere reactie op Searle, de robotreactie, en niet het antwoord van Searle op de systeemreactie. Wat zei Searle over een persoon met het hele regelboek in het hoofd?",
            "agree": "Searle hield vast aan het argument tegen sterke AI en beantwoordde de reactie. Wat zei Searle over een persoon met het hele regelboek in het hoofd?",
            "test": "Een langere test gaat langs het punt heen: Searle gaf toe dat de antwoorden perfect konden zijn. Wat zei Searle over een persoon met het hele regelboek in het hoofd?",
        },
    )
    choice_reply
    return (choice_reply,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Kunnen machines denken? Het imitatiespel van Turing](/course/open/phil-imitation-game?lang=nl) telde je hoe vaak beoordelaars een machine betrappen; de kamer van Searle zou voor zo'n test in het Chinees slagen, en volgens Searle is slagen niet hetzelfde als begrijpen. Met wat je leerde in [Dictionaries](/course/open/py-dicts?lang=nl) bouwde je de kamer als een tabel om in op te zoeken. In *Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest* ontmoet je een machine die precies zo'n tabel is, voor elk mogelijk gesprek, en reken je uit hoe groot deze tabel zou moeten zijn.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_reply, result_agree_share, result_room):
    L.wrap_up(result_room, result_agree_share, choice_reply)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
