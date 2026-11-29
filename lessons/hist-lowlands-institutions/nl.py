# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-lowlands-institutions. Route: course/route/lessen/mens.yaml. Checks, het naming game en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-lowlands-institutions", "nl")
    C = L.checks   # het naming game, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Ideeën uit de Lage Landen: kortste paden, mieren en probabilistische logica](/course/open/hist-lowlands-ideas?lang=nl) en [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ants():
    quick_ants = L.choice(
        "quick-ants",
        question="Bij ant colony optimization verdampt het feromoon op elke weg elke ronde een beetje. Waar is dat goed voor?",
        options={
            "food": "Zo vinden de mieren meer voedsel",
            "right": "Zo telt feromoon dat vroeg en deels door toeval is gelegd niet meer mee",
            "speed": "Zo draait de simulatie sneller",
            "long": "Zo krijgt de lange route meer feromoon dan de korte, want de mieren zijn daar langer onderweg en laten meer achter",
        },
        correct="right",
        why={
            "right": "Zonder verdampen blijft wat de eerste mieren door toeval legden altijd meetellen. In deze les vergeten de agents ook woorden, en wint een woord dat blijft werken.",
            "food": "De hoeveelheid voedsel blijft gelijk. Wat gebeurt er met het feromoon dat mieren vroeg en door toeval legden? Zie [Ideeën uit de Lage Landen: kortste paden, mieren en probabilistische logica](/course/open/hist-lowlands-ideas?lang=nl).",
            "speed": "Verdampen is een extra stap in elke ronde, dus scheelt het geen tijd. Wat doet het met oud feromoon? Zie [Ideeën uit de Lage Landen: kortste paden, mieren en probabilistische logica](/course/open/hist-lowlands-ideas?lang=nl).",
            "long": "Een mier op een lange route loopt minder vaak heen en weer, dus krijgt de lange route minder feromoon, niet meer. Wat doet verdampen met feromoon van het begin? Zie [Ideeën uit de Lage Landen: kortste paden, mieren en probabilistische logica](/course/open/hist-lowlands-ideas?lang=nl).",
        },
    )
    quick_ants
    return (quick_ants,)


@app.cell(hide_code=True)
def quick_check_set():
    quick_set = L.choice(
        "quick-set",
        question='Wat geeft `len(set(["a", "b", "a"]))`?',
        options={
            "three": "3, één voor elke waarde in de lijst",
            "one": "1",
            "right": "2, want een set houdt elke waarde één keer",
            "error": "Een fout, want `len` werkt alleen op lijsten en strings, en nooit op een set gemaakt met `set`",
        },
        correct="right",
        why={
            "right": '`set(["a", "b", "a"])` houdt `"a"` en `"b"`, en `len` telt de 2 waarden. In deze les telt een set de verschillende woorden van 20 agents.',
            "three": 'De lijst heeft 3 waarden, maar `set` houdt elke waarde één keer. Hoeveel waarden blijven er over? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).',
            "one": 'De set houdt `"a"` één keer, en `"b"` ook. Hoeveel verschillende waarden zijn er? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).',
            "error": "`len` telt ook de waarden van een set. Wat blijft er over als `set` de herhalingen weghaalt? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).",
        },
    )
    quick_set
    return (quick_set,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Ideeën hebben mensen, plekken en geld nodig om te groeien. Studeer je vandaag AI in Nederland of België, dan kom je een methode voor het bouwen van kennissystemen uit Amsterdam tegen, onderzoek uit Brussel naar hoe robots aan woorden komen, en een vakgebied met een eigen congres, eigen opleidingen en eigen plannen. In deze les leer je dat vakgebied kennen, en laat je 20 agents het eens worden over een woord zonder dat iemand het woord kiest.

    **Een voorbeeld uit het dagelijks leven.** In een vriendengroep geeft iemand een docent een bijnaam. Niemand stemt erover, en een paar anderen gebruiken een eigen bijnaam. Werkt een bijnaam in een gesprek, dan gebruikt de groep de bijnaam iets vaker, en na een paar weken gebruikt de hele groep dezelfde.
    """)
    return


@app.cell(hide_code=True)
def predict_words():
    guess_words = L.guess(
        "words",
        question="20 agents beginnen zonder woord voor een voorwerp. In elk spel ontmoeten twee agents elkaar: de een zegt een woord, en verzint er een als er nog geen is. Kende de ander het woord al, dan houden beide alleen dat woord; zo niet, dan leert de ander het woord. Hoeveel verschillende woorden gebruiken de 20 agents na 400 spellen?",
        options={
            "twenty": "Ongeveer 20, één per agent",
            "ten": "Ongeveer 10",
            "right": "Eén",
            "many": "Meer dan 40, want de agents blijven nieuwe woorden verzinnen en vergeten alleen af en toe een woord",
        },
        reveal="**Eén.** In de run van de les gebruiken de 20 agents na spel 27 samen 10 verschillende woorden, en kennen veel agents twee of drie woorden tegelijk. Vanaf spel 304 zeggen alle 20 \"polu\", en niemand heeft dit woord gekozen. In deze les ontdek je waarom elk succes de woorden minder maakt.",
    )
    guess_words
    return (guess_words,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Kennissystemen als methode: Amsterdam, vanaf 1985.** In *Expertsystemen en de bloeitijd van de jaren tachtig* zag je dat expertsystemen vaak met vallen en opstaan werden gebouwd: een expert interviewen, regels schrijven, testen, en nog meer regels schrijven. Van 1985 tot 1990 maakte het Europese ESPRIT-project KADS, met de Universiteit van Amsterdam als een van de partners, een methode van dit werk: beschrijf de kennis eerst in modellen, van de expertise, de samenwerking, de eisen en het ontwerp, en schrijf pas daarna het programma. Bob Wielinga, vanaf 1986 hoogleraar aan de Universiteit van Amsterdam, leidde KADS en het vervolgproject KADS-II. Aan KADS-II werkte ook het AI Lab van de Vrije Universiteit Brussel mee, en het project leverde **CommonKADS** op, met onder meer modellen van de organisatie, de taak, de agents, de kennis en de communicatie. In 2000 schreven zeven auteurs, onder wie Wielinga, het boek over de methode: "Knowledge Engineering and Management: The CommonKADS Methodology".

        **Woorden die niemand koos: Brussel, vanaf 1983.** In 1983 richtte Luc Steels het AI Lab van de Vrije Universiteit Brussel op. Het lab bouwde eerst kennissystemen voor de industrie en ging steeds meer fundamenteel onderzoek doen; vanaf ongeveer 1986 onderzocht het lab ook AI naar het voorbeeld van levende systemen. In 1995 stelde Steels het **naming game** voor: agents ontmoeten elkaar per twee, de een zegt een woord voor een voorwerp, en de groep komt uit op een gedeeld woord, zonder dat iemand dit woord bepaalt. In het Talking Heads-experiment van 1999 tot 2001 speelden robotachtige agents op plekken in Antwerpen, Brussel, Parijs, Tokio, Londen, Cambridge en andere steden taalspellen over echte scènes, en maakten zo een nieuwe gedeelde woordenschat; de agents konden via internet van plek naar plek reizen, en mensen konden meedoen, ter plekke of online. Het experiment was het werk van het VUB AI Lab en het Sony Computer Science Laboratory in Parijs, dat Steels in 1996 had opgericht.

        In 2006 bestudeerden Baronchelli en collega's, met Steels als een van de auteurs, een minimaal naming game: elke agent begint zonder woorden, en na een succes houden de spreker en de hoorder allebei alleen het woord dat werkte. Het aantal verschillende woorden groeit eerst, want agents zonder woorden verzinnen nieuwe, en daalt daarna, want elk succes haalt woorden weg. Hier staan de woorden van de 20 agents van de les na spel 27 en na spel 400:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een eigen vakgebied.** Ideeën groeien waar mensen elkaar ontmoeten, lesgeven en geld krijgen voor het werk:

        | Jaar | Wat er gebeurde |
        |---|---|
        | 1983 | Luc Steels richt het AI Lab van de Vrije Universiteit Brussel op |
        | 1985 | KADS begint, een ESPRIT-project met de Universiteit van Amsterdam als een van de partners |
        | 1988 | het vroegste congres in de lijst van BNAIC, het Benelux-congres over AI, komt bijeen in Amsterdam; het congres is er elk jaar |
        | 1992 | de Universiteit van Amsterdam begint een opleiding AI, een van de eerste in Nederland |
        | 1998 | de Nederlandse en de Belgische vereniging voor AI gaan samen: de NVKI wordt de BNVKI, de Benelux Association for Artificial Intelligence; Luxemburg doet mee vanaf 2008 |
        | 2018 | ICAI, het Innovation Center for Artificial Intelligence, begint op 26 april in Amsterdam, met labs waarin een universiteit en een bedrijf samenwerken |
        | 2019 | de Vlaamse regering start het Vlaamse AI-plan, met 32 miljoen euro per jaar |
        | 2019 | de Nederlandse AI Coalitie begint op 8 oktober met meer dan 65 partners, op dezelfde dag als het Strategisch Actieplan voor AI van de Nederlandse regering |

        **Wie hoort bij het vakgebied?** Net als bij de ideeën uit [Ideeën uit de Lage Landen: kortste paden, mieren en probabilistische logica](/course/open/hist-lowlands-ideas?lang=nl) is het trekken van een grens om een vakgebied een keuze. KADS had partners in vier landen, de Talking Heads draaiden ook in Parijs en Tokio, en een lijst van congressen laat zien wie bijeenkomsten organiseerde, niet wie het werk deed. Een opleiding, een congres en een plan bepalen wie wie ontmoet, en zo ook welke ideeën straks groeien.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **CommonKADS** | KOM-mon-kats | een methode voor het bouwen van kennissystemen, van de Universiteit van Amsterdam met Europese partners: beschrijf een systeem in samenhangende modellen, zoals van de organisatie, de taak en de expertise, nog voordat iemand het programma schrijft | |
        | **naming game** | NEE-ming geem | een spel waarin agents per twee een voorwerp een naam geven; na een succes houden beide alleen het woord dat werkte, zodat de hele groep uitkomt op één gedeeld woord zonder dat iemand dit woord kiest | `C.play()` |
        """),
        L.watch_out("In dit spel weet de hoorder altijd voor welk voorwerp het woord is. Bij echte scènes moet de hoorder ook uitzoeken waar de spreker naar wijst, zoals in het Talking Heads-experiment, en ook daarop kan een spel mislukken."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Eén spel van het minimale naming game van de les:

    1. Kies willekeurig twee verschillende agents: een spreker en een hoorder.
    2. Heeft de spreker nog geen woorden, dan verzint de spreker een nieuw woord, van twee verzonnen lettergrepen.
    3. De spreker zegt een van de eigen woorden, willekeurig gekozen.
    4. Kende de hoorder het woord al, dan is het spel een succes: de spreker en de hoorder houden allebei alleen dat woord.
    5. Anders mislukt het spel: de hoorder zet het woord bij de eigen woorden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.play()` speelt de 400 spellen van de les met een vaste seed en geeft een dictionary terug. Onder `"counts"` staat het aantal verschillende woorden na elk spel, en onder `"agreed"` het eerste spel waarna alle agents hetzelfde ene woord hebben. Met `keep=(27,)` bewaart `C.play()` ook de woorden van elke agent na spel 27, onder `"snapshots"`. De cel laat de aantallen van de eerste 30 spellen zien, de woorden van de eerste vijf agents na spel 27, en het eind. Voer de cel uit.
    """)
    return


@app.cell
def example_games():
    _run = C.play(keep=(27,))
    print(_run["counts"][:30])
    print(_run["snapshots"][27][:5])
    print(_run["agreed"], _run["lists"][0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In de eerste spellen heeft bijna elke spreker nog geen woorden en verzint de spreker er een, dus loopt het aantal op: 10 verschillende woorden na spel 27, als veel agents er twee of drie kennen. Daarna haalt elk succes woorden weg, want beide agents houden alleen het woord dat werkte. Wint een woord een paar spellen, dan kennen meer agents het woord, dus wint het nog vaker, en de andere woorden sterven uit. Vanaf spel 304 zeggen alle 20 agents "polu". In Oefening 1 schrijf je wat een hoorder houdt; in Oefening 2 tel je de verschillende woorden.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_heard():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat de hoorder houdt

        `heard(words, word)` krijgt de lijst `words` van een hoorder en het woord `word` dat de spreker zei. Kende de hoorder `word` al, dan is het spel een succes: vervang de `...` door wat de hoorder dan houdt, een lijst met alleen `word`. Na een mislukking zet de laatste regel `word` achter `words`.

        De check roept `heard(["mosa", "polu"], "polu")` aan, en dat moet `["polu"]` geven. Daarna andere lijsten, waaronder een lege. De afbeelding speelt de 400 spellen van de les met jouw functie.
        """),
        L.task("Schrijf wat de hoorder na een succes houdt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_heard():
    box_heard = L.code_box("heard", lines=5)
    box_heard
    return (box_heard,)


@app.cell(hide_code=True)
def check_heard(box_heard):
    result_heard = L.check("heard", box_heard.value)
    result_heard
    return (result_heard,)


@app.cell(hide_code=True)
def hints_heard():
    L.hints(
        "heard",
        [
            "De hoorder kende het woord, dus zijn de twee agents het net eens geworden. Na een succes vergeet de hoorder alle andere woorden, en de functie geeft een lijst terug.",
            "Een lijst met één waarde is de waarde tussen vierkante haken: `[\"polu\"]` is een lijst met alleen `\"polu\"` erin.",
            "`        return ___`",
        ],
        why="`return [word]` laat de hoorder alleen het woord houden dat werkte. In de code van de course doet de spreker hetzelfde, dus kennen na een succes beide alleen dat woord, en maakt elk succes de woorden van de groep minder.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_different():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Tel de verschillende woorden

        `different(lists)` krijgt een lijst met de woorden van elke agent. De twee `for`-regels gaan langs de `words` van elke agent, en `seen.append(word)` zet elk woord `word` in de lijst `seen`, dus staat een woord dat twee agents kennen twee keer in `seen`. Vervang de `...` door het aantal verschillende woorden in `seen`.

        De check roept `different([["mosa", "polu"], ["mosa", "polu", "fesa"], ["polu"], []])` aan, en dat moet `3` geven: `"mosa"`, `"polu"` en `"fesa"`. Daarna andere lijsten. De afbeelding laat jouw telling zien na elk van de 400 spellen van de les.
        """),
        L.task("Tel de verschillende woorden van alle agents."),
    ])
    return


@app.cell(hide_code=True)
def exercise_different():
    box_different = L.code_box("different", lines=7)
    box_different
    return (box_different,)


@app.cell(hide_code=True)
def check_different(box_different):
    result_different = L.check("different", box_different.value)
    result_different
    return (result_different,)


@app.cell(hide_code=True)
def hints_different():
    L.hints(
        "different",
        [
            "`seen` bevat elk woord van elke agent, met herhalingen. Een set houdt elke waarde één keer, en `len` telt waarden.",
            "Maak eerst een set van de lijst, en tel daarna de waarden: `set([\"a\", \"b\", \"a\"])` houdt `\"a\"` en `\"b\"`, twee waarden.",
            "`    return ___`",
        ],
        why="`return len(set(seen))` maakt een set van alle woorden, waarin elk woord één keer staat, en telt de waarden. Na spel 27 van de run van de les bevat `seen` 33 woorden, en 10 van deze woorden zijn verschillend.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_commonkads():
    mo.md(r"""
    ### Oefening 3. Wat CommonKADS opleverde

    Terug naar Amsterdam, en de kennissystemen van de jaren tachtig en negentig.
    """)
    return


@app.cell(hide_code=True)
def choice_commonkads_cell():
    choice_commonkads = L.choice(
        "commonkads",
        question="Wat leverden KADS en CommonKADS op voor de mensen die kennissystemen bouwden?",
        options={
            "system": "Een kant-en-klaar expertsysteem voor ziekenhuizen",
            "right": "Een methode: eerst modellen van de taak, de organisatie en de expertise, dan het programma",
            "net": "Een neural network dat zelf regels leert",
            "law": "Een Europese wet die bedrijven voorschreef welke kennissystemen bedrijven mochten bouwen en verkopen, met boetes voor de rest",
        },
        correct="right",
        why={
            "right": "CommonKADS beschrijft een kennissysteem in modellen voordat iemand het programma schrijft, zodat de expertise op papier staat en mensen deze kunnen bespreken en controleren. KADS begon met modellen van de expertise, de samenwerking, de eisen en het ontwerp.",
            "system": "KADS bouwde niet één systeem voor één vakgebied: het project beschreef hoe je zulke systemen bouwt. Waarom heb je meer aan een methode dan aan één kant-en-klaar systeem?",
            "net": "KADS en CommonKADS gaan over opgeschreven kennis van mensen, niet over een netwerk dat leert van voorbeelden. Wat beschreven de modellen?",
            "law": "KADS was een onderzoeksproject, geen wet, en niemand kreeg een boete voor een systeem dat op een andere manier gebouwd was. Wat schreef het project op voor bouwers?",
        },
    )
    choice_commonkads
    return (choice_commonkads,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Ideeën uit de Lage Landen: kortste paden, mieren en probabilistische logica](/course/open/hist-lowlands-ideas?lang=nl) ontmoette je drie ideeën, verteld vanuit een plaats; hier ontmoette je de methoden, labs en instituten rond zulke ideeën. Zoals het feromoon van de mieren verdampte, vergeten de agents van het naming game woorden, en wint wat blijft werken. De set uit [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl) telde de verschillende woorden van 20 agents. De volgende les heet *Gemaakte wezens in verhalen: van golems tot robots op het scherm*, en gaat veel verder terug: naar verhalen over gemaakte wezens, eeuwen voordat er computers waren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_commonkads, result_different, result_heard):
    L.wrap_up(result_heard, result_different, choice_commonkads)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
