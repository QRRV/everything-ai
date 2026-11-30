# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les cog-memory-systems. Route: course/route/lessen/mens.yaml. Checks, de functies van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-memory-systems", "nl")
    C = L.checks   # chunk en span van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl) en [Tekst: strings](/course/open/py-strings?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rotation():
    quick_rotation = L.choice(
        "quick-rotation",
        question="Hoe veranderde in het experiment van Shepard en Metzler de reactietijd met de hoek tussen de twee voorwerpen?",
        options={
            "flat": "De tijd bleef bij elke hoek ongeveer gelijk",
            "right": "De tijd groeide in een rechte lijn met de hoek",
            "zero": "De tijd was het langst bij 0 graden",
            "ninety": "De tijd was het langst bij 90 graden en daalde weer naar 180, omdat een halve draai op een spiegelbeeld lijkt",
        },
        correct="right",
        why={
            "right": "Goed: de reactietijd groeide opvallend lineair met het verschil in hoek, van ongeveer 1 seconde bij 0 graden tot 4 tot 6 seconden bij 180. In deze les meten experimenten het geheugen in plaats van draaien.",
            "flat": "Dan zou draaien in je hoofd geen tijd kosten. Wat gebeurde er bij grotere hoeken? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "zero": "Bij 0 graden liggen de twee voorwerpen al gelijk. Welke hoek duurde het langst? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "ninety": "De tijd bleef groeien tot 180 graden. In welke vorm groeide de tijd? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
        },
    )
    quick_rotation
    return (quick_rotation,)


@app.cell(hide_code=True)
def quick_check_string():
    quick_string = L.choice(
        "quick-string",
        question="`number = \"0612345678\"`. Wat is `number[2]`?",
        options={
            "second": "`\"6\"`",
            "right": "`\"1\"`, het derde teken",
            "index": "`\"2\"`",
            "error": "Een fout, omdat je alleen een lijst kunt indexeren en `number` een string is",
        },
        correct="right",
        why={
            "right": "Goed: tellen begint bij 0, dus is plaats 2 het derde teken. In deze les knip je zo'n nummer in stukken.",
            "second": "`\"6\"` staat op plaats 1, het tweede teken. Waar begint het tellen? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
            "index": "De index zegt welke plaats, niet welk teken daar staat. Welk teken staat op plaats 2? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
            "error": "Ook een string kun je indexeren: `word[0]` is het eerste teken. Welk teken staat op plaats 2? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
        },
    )
    quick_string
    return (quick_string,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Agents rond een LLM, language agents, worden vaak beschreven met woorden uit de psychologie van het geheugen: werkgeheugen, episodisch geheugen, semantisch geheugen. Je moet weten wat de woorden bij mensen betekenen om zulke beschrijvingen goed te lezen. De grenzen van het geheugen tellen ook in het dagelijks leven: een telefoonnummer onthoud je makkelijker als 06 12 34 56 78 dan als tien losse cijfers. In deze les leer je de geheugensystemen kennen, van een opslag van een halve seconde tot een opslag voor een leven lang, de grens van ongeveer zeven items of ongeveer vier chunks, en priming. Met Python knip je strings in chunks en meet je een spanne op verzonnen testresultaten.

    **Een voorbeeld uit het dagelijks leven.** Je leest een inlogcode in een e-mail, kijkt weg om de code te typen, en halverwege moet je weer kijken.
    """)
    return


@app.cell(hide_code=True)
def predict_four():
    guess_four = L.guess(
        "four",
        question="In 1956 schreef de psycholoog George Miller dat mensen ongeveer zeven items kunnen vasthouden. In 2001 bekeek Nelson Cowan het bewijs opnieuw. Op hoeveel chunks schatte Cowan de grens? Antwoord voordat je erover nadenkt.",
        options={
            "two": "Ongeveer 2",
            "right": "Ongeveer 4",
            "seven": "Ongeveer 7, zoals Miller schreef",
            "twenty": "Ongeveer 20, omdat je door te groeperen veel meer items kunt vasthouden",
        },
        reveal="**Ongeveer 4.** Volgens Cowan was het getal van Miller eerder een ruwe schatting en een retorisch middel dan een echte grens aan de capaciteit. Cowans eigen conclusie: er is één centrale grens van gemiddeld ongeveer vier chunks, naast andere bronnen zonder zo'n grens. Een chunk kan meer items bevatten. In de eigen lezing van de les kunnen een spanne van zeven cijfers en een grens van vier chunks dan allebei kloppen.",
    )
    guess_four
    return (guess_four,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een moment.** In 1960 liet de psycholoog George Sperling mensen 50 milliseconden lang een raster van letters zien, vaak 3 bij 3 of 4 bij 4. Vroeg Sperling naar elke letter, dan noemden mensen er 4 tot 6. Daarna vroeg Sperling naar één rij, aangewezen door een signaal vlak nadat het raster verdwenen was. Sperling kon uit de genoemde letters van de rij afleiden hoeveel letters op dat moment nog beschikbaar waren: 8 bij een raster van 3 bij 3, en 10 bij een raster van 4 bij 4. Hoe later het signaal kwam, hoe minder letters er over waren, tot de 4 tot 6 van één blik na ongeveer een halve seconde. Zo'n korte opslag heet het sensorisch geheugen.

        **Zolang je het gebruikt.** Het **werkgeheugen** houdt vast waar je op dat moment mee werkt. In 1974 stelden Baddeley en Hitch een model van het werkgeheugen voor met drie delen: een centrale uitvoerder voor het sturen van de aandacht, de *central executive*, een deel voor klanken en woorden, de *phonological loop*, en een deel voor beelden en plaatsen, het *visuospatial sketchpad*. In 2000 voegde Alan Baddeley er een vierde deel aan toe, de *episodic buffer*.

        **Een leven lang.** Het langetermijngeheugen bewaart dingen van minuten tot een leven lang, in verschillende soorten. Endel Tulving onderscheidde er in 1972 twee. In 2002 schreef Tulving dat het onderscheid draaide om verschillende soorten en bronnen van informatie om te onthouden: zelf meegemaakte gebeurtenissen tegenover algemene feiten. Het **episodisch geheugen** bewaart gebeurtenissen met wanneer en waar: volgens Tulving een systeem van brein en geest, anders dan alle andere geheugensystemen, waarmee mensen eerdere ervaringen terughalen. Het **semantisch geheugen** bewaart feiten en betekenissen, zoals de hoofdstad van een land. Het procedureel geheugen bewaart vaardigheden, zoals fietsen of typen. Tulving en Daniel Schacter (1990) beschreven nog een vorm, **priming**: een onbewuste vorm van menselijk geheugen voor het herkennen van woorden en voorwerpen, pas sinds kort erkend als een vorm los van de andere vormen van geheugen. Met priming herken je een woord dat je net zag iets sneller, zonder dat je het merkt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Zeven, of vier.** Volgens de Engelstalige Wikipedia-pagina over de publicatie van Miller uit 1956 zag Miller dat de geheugenspanne van jonge volwassenen ongeveer zeven items is. De geheugenspanne is de lengte van de langste lijst items (cijfers, letters of woorden) waarbij iemand de lijst in de helft van de pogingen direct na het aanbieden in de goede volgorde kan herhalen. Het soort item maakte weinig uit, terwijl binaire cijfers elk 1 bit hebben, decimale cijfers 3,32 bits en woorden ongeveer 10 bits. Miller concludeerde volgens de pagina dat de geheugenspanne niet in bits begrensd is, wel in chunks. Een chunk is volgens de pagina de grootste betekenisvolle eenheid in het aangeboden materiaal waarin iemand een geheel herkent. Cowan (2001) keek opnieuw: anderen hebben sindsdien een preciezere grens voorgesteld, van slechts drie tot vijf chunks.

        **Hercoderen.** Achttien binaire cijfers, 101000100111001110, zijn veel meer dan zeven. In stukken van drie wordt de rij 101 000 100 111 001 110, en elk stuk van drie binaire cijfers is één octaal cijfer, van 0 tot 7: 504716. Iemand met de acht stukken in het hoofd houdt zes chunks vast in plaats van achttien cijfers. Het voorbeeld is van de les zelf.

        **Geheugenwoorden in AI.** In *Cognitive Architectures for Language Agents* (2024) putten Theodore Sumers, Shunyu Yao, Karthik Narasimhan en Thomas Griffiths uit de rijke geschiedenis van de cognitiewetenschap en de symbolische AI. De agents krijgen een werkgeheugen voor de korte termijn en meer soorten langetermijngeheugen: episodisch, semantisch en procedureel.

        | Geheugen | Bij mensen | Bij de agents van Sumers en collega's |
        |---|---|---|
        | werkgeheugen | een paar chunks, zolang je ermee werkt | actieve, direct beschikbare informatie als symbolische variabelen voor de huidige beslisronde |
        | episodisch | zelf meegemaakte gebeurtenissen | ervaring uit eerdere beslisrondes |
        | semantisch | feiten en betekenissen | kennis van de agent over de wereld en over zichzelf |
        | procedureel | vaardigheden | impliciete kennis in de zwaartes van het LLM, en expliciete kennis in de code van de agent |

        In de eigen lezing van de les lenen de agents de woorden voor rollen, niet voor de werking van een brein: het episodisch geheugen van een agent is een logboek waarin code zoekt, en niets in dat logboek vervaagt of wordt geprimed.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **werkgeheugen** | WERK-ge-heu-gen | de kleine opslag waarin iemand een paar stukjes informatie kort vasthoudt om ermee te werken, zoals een telefoonnummer terwijl je het intoetst; er past slechts een handvol dingen tegelijk in | `span(results)` |
        | **episodisch geheugen** | ee-pie-ZOO-dies ge-HEU-gen | het geheugen voor bepaalde gebeurtenissen die je zelf hebt meegemaakt, met wanneer en waar de gebeurtenissen plaatsvonden, zoals je laatste verjaardag | — |
        | **semantisch geheugen** | se-MAN-ties ge-HEU-gen | het geheugen voor feiten en betekenissen die niet meer vastzitten aan het moment van leren, zoals dat Parijs de hoofdstad van Frankrijk is | — |
        | **priming** | PRAI-ming | een onbewuste vorm van geheugen: na een woord of voorwerp herkent of noemt iemand hetzelfde of een verwant woord of voorwerp sneller of makkelijker, vaak zonder de eerdere ontmoeting te merken | — |
        """),
        L.watch_out("Een chunk is hier een eenheid met betekenis voor iemand, zoals 06 of een woord. In *Documenten in stukken knippen* is een chunk een stuk van een document waarin een programma zoekt. Het woord is hetzelfde; het idee verschilt."),
        L.watch_out("Het context window van een model wordt soms met het werkgeheugen vergeleken, en in de informatica betekent werkgeheugen het RAM van een computer. In *Wat een agent onthoudt* betekent langetermijngeheugen de notities van een agent buiten het model. Zeg welke betekenis je bedoelt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een spanne te meten, en te zien wat chunks doen:

    1. Maak lijsten van groeiende lengte, zoals 3 tot 9 cijfers.
    2. Tel per lengte het deel van de lijsten dat iemand goed en in de juiste volgorde herhaalt.
    3. De spanne is de langste lengte waarbij minstens de helft van de lijsten goed terugkomt.
    4. Groepeer de items in bekende stukken, zoals paren cijfers of octale cijfers.
    5. Tel de chunks, en vergelijk het aantal met ongeveer 7 items en ongeveer 4 chunks.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 4 en 5 van het recept voor een telefoonnummer en voor 18 binaire cijfers. Vierkante haken met een dubbele punt nemen een slice van een string: `number[0:2]` zijn de tekens op plaats 0 en 1. De dictionary `code` geeft het octale cijfer van elk stuk van drie binaire cijfers, en de loop plakt de cijfers achter `digits`. Voer de cel uit.
    """)
    return


@app.cell
def example_chunks():
    number = "0612345678"
    print(len(number))
    print(number[0:2], number[2:4], number[4:6], number[6:8], number[8:10])
    bits = "101000100111001110"
    print(len(bits))
    print(bits[0:3], bits[3:6], bits[6:9], bits[9:12], bits[12:15], bits[15:18])
    code = {"000": "0", "001": "1", "010": "2", "011": "3", "100": "4", "101": "5", "110": "6", "111": "7"}
    digits = ""
    for piece in [bits[0:3], bits[3:6], bits[6:9], bits[9:12], bits[12:15], bits[15:18]]:
        digits = digits + code[piece]
    print(digits, len(digits))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het telefoonnummer heeft `10` cijfers, en als `06 12 34 56 78` is het 5 chunks. De `18` binaire cijfers zijn veel meer dan zeven. De stukken van drie zijn `101 000 100 111 001 110`, 6 stukken, en met `code` worden de stukken `504716`: `6` cijfers, en zoveel passen in een spanne van ongeveer zeven. In Oefening 1 schrijf je een functie die elke string in stukken van een gegeven grootte knipt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_chunk():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Knippen in chunks

        `chunk(text, size)` knipt de string `text` in stukken van `size` tekens en geeft de stukken terug als de lijst `pieces`; het laatste stuk kan korter zijn. `start` is de plaats waar het volgende stuk begint. De `while`-loop loopt zolang `start` kleiner is dan `len(text)`: in elke ronde voegt `append` een stuk toe aan `pieces` en schuift `start` `size` plaatsen op. Vervang de `...` door het stuk dat op `start` begint.

        De check roept `chunk("0612345678", 2)` aan, wat `["06", "12", "34", "56", "78"]` moet geven, `chunk("101000100111001110", 3)`, wat `["101", "000", "100", "111", "001", "110"]` moet geven, en `chunk("ABCDEFGH", 3)`, wat `["ABC", "DEF", "GH"]` moet geven. Daarna andere strings, sommige leeg of korter dan `size`. De afbeelding laat je functie los op de 18 binaire cijfers met groottes 1, 2, 3 en 6, en op het telefoonnummer in paren.
        """),
        L.task("Schrijf het stuk dat op start begint."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chunk():
    box_chunk = L.code_box("chunk", lines=8)
    box_chunk
    return (box_chunk,)


@app.cell(hide_code=True)
def check_chunk(box_chunk):
    result_chunk = L.check("chunk", box_chunk.value)
    result_chunk
    return (result_chunk,)


@app.cell(hide_code=True)
def hints_chunk():
    L.hints(
        "chunk",
        [
            "Een slice van een string neemt de tekens van de ene plaats tot de andere, zonder de andere plaats zelf: `text[2:4]` zijn de tekens op plaats 2 en 3. Schrijf de slice van het stuk met `text`, `start` en `size`; `pieces.append` voegt het stuk toe aan de lijst.",
            "Reken na met `chunk(\"ABCDEFGH\", 3)`: het eerste stuk begint bij 0 en is `\"ABC\"`, plaats 0 tot en met 2; dan is `start` 3, en het stuk `\"DEF\"`; dan 6, en het stuk `\"GH\"`, omdat een slice bij het einde van de string stopt. Op welke plaats eindigt een stuk dat op `start` begint?",
            "`        pieces.append(___)`",
        ],
        why="`text[start:start + size]` neemt `size` tekens, van plaats `start` tot `start + size`. Bij het einde van de string stopt een slice gewoon, dus kan het laatste stuk korter zijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_span():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een spanne meten

        `span(results)` krijgt de resultaten van één verzonnen test van de cijferspanne als dictionary `results`: per lengte van de lijst het deel van de lijsten van deze lengte dat de persoon goed en in de juiste volgorde herhaalde, van `0.0` tot `1.0`. De functie geeft de spanne terug, volgens de eigen regel van de les: de langste lengte waarbij minstens de helft van de lijsten goed terugkwam, of 0 als geen enkele lengte dat haalt. De `for`-loop gaat langs elke `length` in `results`, van kort naar lang, en `longest` onthoudt de laatste lengte met genoeg goede lijsten. Vervang de `...` door de test van het deel.

        De check roept `span({4: 1.0, 5: 1.0, 6: 0.75, 7: 0.5, 8: 0.25})` aan, persoon A, wat `7` moet geven, `span({3: 1.0, 4: 0.75, 5: 0.25, 6: 0.0})`, persoon B, wat `4` moet geven, en `span({4: 1.0, 5: 0.5, 6: 0.5, 7: 0.25})`, persoon C, wat `6` moet geven. Daarna andere resultaten. De afbeelding toont de delen van de drie verzonnen personen, met de spanne uit je functie.
        """),
        L.task("Schrijf de test van het deel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_span():
    box_span = L.code_box("span", lines=7)
    box_span
    return (box_span,)


@app.cell(hide_code=True)
def check_span(box_span):
    result_span = L.check("span", box_span.value)
    result_span
    return (result_span,)


@app.cell(hide_code=True)
def hints_span():
    L.hints(
        "span",
        [
            "Een lengte telt mee voor de spanne als minstens de helft van de lijsten goed terugkwam. Het deel van een `length` is `results[length]`; vergelijk het deel met 0,5.",
            "Reken na met persoon C: bij 4 is het deel 1,0; bij 5 en bij 6 precies 0,5, dus tellen beide mee; bij 7 is het 0,25. De laatste lengte met genoeg goede lijsten is 6. Welke vergelijking telt een deel van precies 0,5 mee?",
            "`        if ___:`",
        ],
        why="`results[length] >= 0.5` is waar als minstens de helft van de lijsten van deze lengte goed terugkwam, een deel van precies 0,5 meegerekend. Elke lengte met genoeg goede lijsten vervangt `longest`, dus blijft aan het einde de langste over.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_agent():
    mo.md(r"""
    ### Oefening 3. Geheugen in een agent

    Gebruik de geheugensystemen voor een agent.
    """)
    return


@app.cell(hide_code=True)
def choice_agent_cell():
    choice_agent = L.choice(
        "agent",
        question="Een agent houdt een logboek bij van eerdere gesprekken met een gebruiker, en zoekt daarin op wat er vorige week gebeurde. Welk geheugen is dat logboek, in de woorden van Sumers en collega's?",
        options={
            "working": "Werkgeheugen",
            "right": "Episodisch geheugen",
            "semantic": "Semantisch geheugen",
            "procedural": "Procedureel geheugen, omdat het doorzoeken van het logboek een vaardigheid van de agent is",
        },
        correct="right",
        why={
            "right": "Goed: volgens Sumers en collega's bewaart het episodisch geheugen ervaring uit eerdere beslisrondes. Een logboek van wat er wanneer gebeurde past daarbij. Is zo'n logboek een geheugen in de betekenis van het episodisch geheugen van een mens?",
            "working": "Het werkgeheugen houdt vast wat de agent in de huidige beslisronde gebruikt. Waar gaat ervaring uit eerdere rondes heen?",
            "semantic": "Het semantisch geheugen bewaart kennis over de wereld en over de agent zelf, niet wat er wanneer gebeurde. Welk geheugen bewaart ervaring uit eerdere beslisrondes?",
            "procedural": "Het doorzoeken van het logboek is procedureel, het logboek zelf niet. Welk geheugen bewaart ervaring uit eerdere beslisrondes?",
        },
    )
    choice_agent
    return (choice_agent,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl) lieten reactietijden zien wat er in een geest gebeurt; hier meet een spanne hoeveel een geest tegelijk vasthoudt. Met [Tekst: strings](/course/open/py-strings?lang=nl) telde en pakte je de tekens van een string, en hier knip je strings in chunks. *Documenten in stukken knippen* knipt tekst voor een programma, en *Wat een agent onthoudt* bouwt het geheugen van een agent. In *Vergeten en onthouden: Ebbinghaus, spreiden en overhoren* zie je hoe snel het langetermijngeheugen vervaagt, en wat helpt om het vast te houden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_agent, result_chunk, result_span):
    L.wrap_up(result_chunk, result_span, choice_agent)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
