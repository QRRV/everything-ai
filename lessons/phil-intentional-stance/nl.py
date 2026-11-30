# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-intentional-stance. Route: course/route/lessen/mens.yaml. Checks, de vijf systemen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-intentional-stance", "nl")
    C = L.checks   # de vijf systemen, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_easy():
    quick_easy = L.choice(
        "quick-easy",
        question="Welke van deze vragen is volgens Chalmers een makkelijk probleem van het bewustzijn?",
        options={
            "why": "Verklaren waarom rood zien als iets aanvoelt",
            "right": "Verklaren hoe hersenen melden wat er gezien wordt",
            "bat": "Weten hoe sonar voor een vleermuis is",
            "zombie": "Laten zien dat een wezen met jouw fysieke bouw en helemaal geen beleving zou kunnen bestaan",
        },
        correct="right",
        why={
            "right": "Goed: melden wat je ziet is een functie, en het mechanisme erachter vinden is een makkelijk probleem. In deze les zie je een andere manier om te verklaren wat een systeem doet: met wat het systeem gelooft en wil.",
            "why": "Dat is het moeilijke probleem zelf: waarom een functie met beleving samengaat. Welke optie gaat over een functie? Zie [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl).",
            "bat": "Dat is de vraag van Nagel, over het subjectieve karakter van beleving. Welke optie gaat over een functie? Zie [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl).",
            "zombie": "Dat is de eerste stap van het zombie-argument, en over elke stap ervan wordt gediscussieerd. Welke optie gaat over een functie van de hersenen? Zie [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl).",
        },
    )
    quick_easy
    return (quick_easy,)


@app.cell(hide_code=True)
def quick_check_mary():
    quick_mary = L.choice(
        "quick-mary",
        question="Mary kent elk fysiek feit over kleuren zien, en ziet dan voor het eerst rood. Wat krijgt Mary er volgens Lewis en Nemirow bij?",
        options={
            "fact": "Een nieuw feit, dus is niet elk feit fysiek",
            "nothing": "Helemaal niets",
            "right": "Vaardigheden, zoals rood voorstellen en herkennen",
            "eyes": "Werkend kleurenzicht, want de ogen van Mary gaan pas kleuren zien als Mary de kamer uit loopt",
        },
        correct="right",
        why={
            "right": "Goed: volgens Lewis en Nemirow krijgt Mary knowhow erbij, geen nieuw feit. In deze les gaat de vraag van beleving naar gedachten: waardoor gaat een gedachte over iets?",
            "fact": "Dat was het antwoord van Jackson zelf, en Lewis en Nemirow gingen daartegen in. Wat krijgt Mary er volgens Lewis en Nemirow bij? Zie [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl).",
            "nothing": "Volgens Lewis en Nemirow krijgt Mary er wel iets bij, alleen geen nieuw feit. Wat dan? Zie [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl).",
            "eyes": "Het gedachte-experiment gaat ervan uit dat de ogen van Mary gewoon werken; de vraag gaat over kennis. Wat krijgt Mary er volgens Lewis en Nemirow bij? Zie [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl).",
        },
    )
    quick_mary
    return (quick_mary,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Antwoordt een chatbot, dan zeg je misschien dat de chatbot je vraag "begreep" en je "wil" helpen. Zo praten mensen ook over thermostaten, schaakprogramma's en huisdieren. Is dat een vergissing, een manier van spreken, of een goede beschrijving? In deze les leer je intentionaliteit kennen, de manier waarop gedachten over dingen gaan, en de intentional stance van Daniel Dennett: een systeem voorspellen door het te behandelen alsof het overtuigingen en verlangens heeft. Daarachter ligt een oude vraag: hoe weet je of iemand, een machine of een ander mens, überhaupt een geest heeft? Je schrijft twee functies: een functie die voorspelt met de intentional stance, en een functie die telt hoe vaak de voorspelling klopt.

    **Een voorbeeld uit het dagelijks leven.** Je zegt dat je navigatie-app "denkt" dat je nog op de snelweg rijdt, of dat de app "wil" dat je linksaf gaat. Niemand gelooft dat er een klein mensje in de telefoon zit. Toch werkt deze manier van praten: je weet erdoor wat de app hierna gaat doen.
    """)
    return


@app.cell(hide_code=True)
def predict_chess():
    guess_chess = L.guess(
        "chess",
        question="Een schaakprogramma gaat zo een zet doen. Je wilt voorspellen welke zet, snel en goed. Wat werkt het best?",
        options={
            "physical": "De elektrische stroompjes door de chip volgen, één voor één",
            "design": "De code regel voor regel lezen en met de hand uitzoeken wat het programma doet",
            "right": "Aannemen dat het programma wil winnen en het bord kent, en de beste zet zoeken",
            "wait": "Niets werkt: de zetten van een schaakprogramma zijn te ingewikkeld om te voorspellen, dus kun je alleen afwachten wat het programma doet",
        },
        reveal="**Aannemen dat het programma wil winnen.** In 1971 noemde Daniel Dennett dit de intentional stance. De stroompjes volgen is de physical stance, en de code lezen de design stance. Beide manieren werken in principe, en voor een schaakprogramma zijn beide veel te veel werk. Behandel je het programma als een speler die wil winnen en het bord kent, dan voorspel je de zet in een oogwenk, en meestal goed.",
    )
    guess_chess
    return (guess_chess,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Intentionaliteit.** Pierre Jacob omschrijft intentionaliteit in de Stanford Encyclopedia of Philosophy als het vermogen van een geest om ergens over te gaan, iets voor te stellen of ergens voor te staan. Een gedachte over Parijs gaat over Parijs. Een overtuiging dat het gaat regenen gaat over regen, en een wens om koffie gaat over koffie. Het woord heeft niets te maken met iets van plan zijn: het betekent het over iets gaan. In 1874 schreef Franz Brentano over de intentionele inexistentie van een object: je kunt aan een eenhoorn denken, en je gedachte gaat dan ergens over, ook al bestaan eenhoorns niet. Volgens Jacob zag Brentano intentionaliteit als het merkteken van het mentale: alleen de geest heeft intentionaliteit, en alles in de geest heeft intentionaliteit.

        **Geleend over iets gaan.** Woorden, kaarten en foto's gaan ook over dingen. Het woord Parijs op een bladzijde gaat alleen over Parijs omdat mensen het woord zo lezen en gebruiken: zonder lezers is het inkt. John Haugeland en John Searle noemen het over iets gaan van een geest oorspronkelijk, en dat van woorden en kaarten afgeleid: geleend van de mensen die met woorden en kaarten werken. Lijkt het antwoord van een chatbot op een woord op een bladzijde, met geleend over iets gaan, of op een gedachte? Filosofen zijn het daar niet over eens, en Dennett betwijfelde of de grens tussen de twee soorten wel scherp is.

        **Drie stances.** Daniel Dennett beschreef in "Intentional Systems" uit 1971 drie manieren om te voorspellen wat een systeem gaat doen. Vanuit de physical stance baseer je een voorspelling op hoe het ding fysiek in elkaar zit: je gebruikt natuurkunde, zoals de stroompjes in een chip. Vanuit de design stance voorspel je alleen uit wat je weet of aanneemt over het functionele ontwerp van het systeem: je weet dat een wekker afgaat op de tijd die je instelt, zonder de natuurkunde ervan te kennen. Dennett noemde de derde, met de aanname dat het systeem rationeel is, de intentional stance: je behandelt het systeem als rationeel, geeft het de overtuigingen en verlangens die het hoort te hebben, en voorspelt dat het systeem kiest voor de handeling die oplevert wat het wil, gegeven wat het gelooft. Een intentioneel systeem is voor Dennett een systeem waarvan je het gedrag, in elk geval soms, kunt verklaren en voorspellen door het overtuigingen en verlangens toe te schrijven.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wanneer het loont.** Wanneer neem je de intentional stance aan? Volgens Dennett als je reden hebt om aan te nemen dat het ontwerp optimaal is, en je betwijfelt of voorspellen vanuit de design stance of de physical stance praktisch haalbaar is. Het voorbeeld van Dennett is een schaakcomputer. Uit de stroompjes, of zelfs uit het programma, zijn de zetten nauwelijks te voorspellen; wel werkt het om aan te nemen dat de computer wil winnen en de regels kent. De stance werkt niet meer als een systeem kapotgaat. Een thermostaat met een losse draad houdt de verwarming uit, hoe koud de kamer ook wordt. Geen overtuiging of verlangen verklaart dat, en je hebt de physical stance nodig om de draad te vinden.

        **Echt?** Hebben deze systemen echt overtuigingen? Dennett vond de twijfel misplaatst of de schaakcomputer echt overtuigingen en verlangens heeft, want de definitie van Dennett zegt niet dat intentionele systemen echt overtuigingen en verlangens hebben. Ook schreef Dennett dat de keuze voor deze strategie pragmatisch is, en op zichzelf niet goed of fout. Voor Dennett is de stance gereedschap, beoordeeld op hoe goed het voorspelt. Veel mensen willen toch weten of er iemand thuis is: of er achter de voorspellingen echt iemand iets gelooft. Deze vraag leidt naar een oud probleem.

        **Het probleem van andere geesten.** In de Stanford Encyclopedia of Philosophy stelt Anita Avramides het probleem als vraag: hoe weet ik, of hoe kan ik rechtvaardigen dat ik geloof, dat er andere wezens bestaan met gedachten, gevoelens en andere mentale eigenschappen? Je eigen geest ken je van binnenuit. Van alle anderen zie je alleen lichamen en gedrag. In de negentiende eeuw antwoordde John Stuart Mill met een argument uit analogie: andere mensen hebben gevoelens, want andere mensen hebben een lichaam zoals het jouwe, uit je eigen geval weet je dat zo'n lichaam de voorwaarde is voor gevoelens, en andere mensen doen wat jij doet. Eén bezwaar: bij andere geesten is de conclusie logisch niet te controleren. En de analogie rust op één enkel geval, het jouwe.

        **En AI?** Zeg je dat een chatbot je vraag "begreep" of je "wil" helpen, dan neem je de intentional stance aan. Dat voorspelt vaak goed, want het systeem is getraind om behulpzame antwoorden te geven. De stance laat open of er achter de antwoorden overtuigingen zitten. De analogie helpt minder dan bij mensen: een chatbot praat een beetje zoals jij, en heeft geen lichaam zoals het jouwe. Van buitenaf zie je altijd alleen gedrag, van een chatbot en van een mens. En net als bij het moeilijke probleem zegt een voorspelling die werkt niets over beleving: ook een zombie zou een intentioneel systeem zijn.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **intentionaliteit** | in-ten-sjo-na-li-TEIT | het "over iets gaan" van de geest; een gedachte, overtuiging of wens gaat altijd over iets, zoals regen of een vriend; het heeft niets te maken met iets van plan zijn | `"beliefs"` |
        | **physical stance** | FIE-zie-kul STENS | een systeem voorspellen uit waar het van gemaakt is en de wetten van de natuurkunde | — |
        | **design stance** | die-ZAIN STENS | een systeem voorspellen uit waarvoor het gebouwd is, zoals een wekker die afgaat op de ingestelde tijd | — |
        | **intentional stance** | in-TEN-sjuh-nul STENS | de strategie van Daniel Dennett om het gedrag van een systeem te voorspellen door het te behandelen als een rationeel wezen met overtuigingen en verlangens, waar het ook van gemaakt is | `predict` |
        | **probleem van andere geesten** | pro-BLEEM van AN-de-re GEES-ten | de vraag hoe je kunt weten dat andere wezens gedachten en gevoelens hebben, terwijl je alleen een lichaam en gedrag ziet | — |
        """),
        L.watch_out("De course schrijft de overtuigingen en het verlangen van elk systeem met de hand in de data. Je `predict` zoekt niet uit wat een systeem gelooft: je `predict` werkt met wat jij het systeem toeschrijft. Dat is precies wat de intentional stance doet."),
        L.watch_out("De intentional stance aannemen tegenover een chatbot is iets anders dan zeggen dat de chatbot je begrijpt of iets voelt. Werkt een voorspelling, dan laat dat zien dat de stance bruikbaar is, niet wat er vanbinnen gebeurt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo voorspel je een systeem met de intentional stance:

    1. Vraag waarvoor het systeem is, of wat het wil: het verlangen.
    2. Vraag wat het systeem over de situatie kan weten: de overtuigingen over welke handeling waartoe leidt.
    3. Voorspel de handeling die volgens deze overtuigingen oplevert wat het systeem wil.
    4. Vergelijk de voorspelling met wat het systeem doet.
    5. Faalt de voorspelling, ga dan een niveau omlaag: naar de design stance, hoe het systeem gebouwd is, of naar de physical stance, waar het van gemaakt is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.CHESS` is een van de vijf systemen van de course: een dictionary met een `"desire"`, wat het systeem wil, en `"beliefs"`, een lijst dictionaries. Elke overtuiging heeft een `"action"` en een `"leads_to"`: waar de handeling volgens het systeem toe leidt. De eerste regel print het verlangen, en de `for` print elke overtuiging, `belief`. Voer de cel uit.
    """)
    return


@app.cell
def example_chess():
    print("wants", C.CHESS["desire"])
    for belief in C.CHESS["beliefs"]:
        print(belief["action"], "->", belief["leads_to"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het schaakprogramma wil `win`, en gelooft dat `take queen` daartoe leidt. Dus voorspelt de intentional stance `take queen`, zonder een blik op de chip of de code. In Oefening 1 schrijf je `predict`, dat dit voor elk systeem doet; in Oefening 2 `hits`, dat telt hoe vaak de voorspellingen uitkomen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Voorspellen met de intentional stance

        `predict(beliefs, desire)` geeft de handeling die volgens de overtuigingen van het systeem, `beliefs`, leidt tot het verlangen, `desire`. De `for` gaat langs elke `belief`, en `return belief["action"]` geeft de handeling van een overtuiging die past. Past geen enkele overtuiging, dan zegt `return "nothing"` dat de stance niets voorspelt. Vervang de `...` door de voorwaarde: deze `belief` leidt tot het `desire`.

        De check roept `predict(THERMOSTAT["beliefs"], "warmer")` aan, wat `"heat on"` moet geven, en `predict(CHESS["beliefs"], "win")`, wat `"take queen"` moet geven. `THERMOSTAT` en `CHESS` zijn `C.THERMOSTAT` en `C.CHESS`. Daarna de overtuigingen van andere systemen met andere verlangens, en een verlangen waar geen enkele overtuiging toe leidt. De afbeelding laat vier systemen zien met het verlangen, de overtuigingen en wat je `predict` geeft.
        """),
        L.task("Geef de handeling van de eerste overtuiging die tot het verlangen leidt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predict():
    box_predict = L.code_box("predict", lines=6)
    box_predict
    return (box_predict,)


@app.cell(hide_code=True)
def check_predict(box_predict):
    result_predict = L.check("predict", box_predict.value)
    result_predict
    return (result_predict,)


@app.cell(hide_code=True)
def hints_predict():
    L.hints(
        "predict",
        [
            "`belief[\"leads_to\"]` is waar deze `belief` zegt dat de handeling toe leidt, en `desire` is wat het systeem wil. Welke operator geeft na `if` de waarde `True` als twee waarden gelijk zijn?",
            "Reken het eerste geval met de hand na: de thermostaat wil `\"warmer\"`. Welke van de twee overtuigingen leidt daartoe, en welke handeling hoort bij deze overtuiging?",
            "`        if ___:`",
        ],
        why="`belief[\"leads_to\"] == desire` is `True` voor een overtuiging waarvan de handeling leidt tot wat het systeem wil, en `return` geeft deze handeling meteen terug. Niets erin kijkt naar waar het systeem van gemaakt is: dezelfde regels voorspellen een thermostaat, een schaakprogramma en een chatbot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_hits():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe vaak de stance klopt

        `hits(predicted, did)` telt hoe vaak een voorspelling uitkwam. `predicted` en `did` zijn dictionaries met dezelfde keys, de namen van systemen: `predicted` bevat wat de intentional stance voor elk systeem voorspelt, en `did` wat elk systeem deed. `count` begint bij `0`. De `for` gaat langs elke `name` in `did`, en `count = count + 1` telt er een treffer bij. `return count` geeft het aantal. Vervang de `...` door de voorwaarde voor een treffer: voor deze `name` zijn de voorspelling en de handeling gelijk.

        De check roept `hits(PREDICTED, DID)` aan, wat `4` moet geven, en `hits(DID, DID)`, wat `5` moet geven: elke handeling voorspelt zichzelf. `PREDICTED` is `C.PREDICTED`, gemaakt met de eigen `predict` van de course voor de vijf systemen, en `DID` is `C.DID`. Het vijfde systeem is een kapotte thermostaat met een losse draad. Daarna andere dictionaries. De afbeelding laat de vijf systemen zien met wat je `hits` voor elk systeem apart geeft, en voor alle vijf samen.
        """),
        L.task("Tel er één treffer bij voor elke naam waar de voorspelling uitkwam."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hits():
    box_hits = L.code_box("hits", lines=7)
    box_hits
    return (box_hits,)


@app.cell(hide_code=True)
def check_hits(box_hits):
    result_hits = L.check("hits", box_hits.value)
    result_hits
    return (result_hits,)


@app.cell(hide_code=True)
def hints_hits():
    L.hints(
        "hits",
        [
            "`predicted[name]` is de voorspelling voor deze `name`, en `did[name]` wat dat systeem deed. Welke operator geeft na `if` de waarde `True` als twee waarden gelijk zijn?",
            "Reken het eerste geval met de hand na: in `C.PREDICTED` en `C.DID` heeft de kapotte thermostaat `\"heat on\"` tegenover `\"heat off\"`. Hoeveel van de vijf komen overeen?",
            "`        if ___:`",
        ],
        why="`predicted[name] == did[name]` is `True` voor elk systeem dat deed wat de stance voorspelde. Vier van de vijf deden dat; de kapotte thermostaat niet, want een losse draad is geen overtuiging of verlangen. Dennett beoordeelde de stance op hoe goed de stance voorspelt, en dat telt `hits`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_minds():
    mo.md(r"""
    ### Oefening 3. Is er iemand thuis?

    Wat zeggen goede voorspellingen over een geest? Gebruik het probleem van andere geesten.
    """)
    return


@app.cell(hide_code=True)
def choice_minds_cell():
    choice_minds = L.choice(
        "minds",
        question="De intentional stance voorspelt je buur en een chatbot allebei goed. Wat laat dat zien over de vraag of de buur en de chatbot echt overtuigingen hebben?",
        options={
            "proof": "Allebei hebben echt overtuigingen, want de stance voorspelt allebei",
            "right": "Dat blijft open: van buitenaf zie je alleen gedrag, en dat is het probleem van andere geesten",
            "people": "Alleen de buur heeft overtuigingen, want de stance werkt voor mensen en faalt voor programma's",
            "ask": "Vraag allebei naar overtuigingen, en geloof wie met de meeste details en het meeste zelfvertrouwen ja zegt",
        },
        correct="right",
        why={
            "right": "Goed: de definitie van Dennett zegt niet dat intentionele systemen echt overtuigingen hebben, en van buitenaf zie je gedrag, van een buur net als van een chatbot. De analogie van Mill geeft je bij de buur meer reden, een lichaam zoals het jouwe, en nog steeds geen controle.",
            "proof": "De definitie van Dennett van een intentioneel systeem zegt niet dat het systeem echt overtuigingen heeft. Wat laat een goede voorspelling zien, en wat niet?",
            "people": "De stance werkte ook voor het schaakprogramma en de chatbot; je `hits` telde het. Wat kan een goede voorspelling niet laten zien?",
            "ask": "Een antwoord is ook gedrag, en een chatbot kan met details en zelfvertrouwen ja zeggen. Kan een antwoord beslissen wat er vanbinnen gebeurt?",
        },
    )
    choice_minds
    return (choice_minds,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Bewustzijn en het moeilijke probleem](/course/open/phil-hard-problem?lang=nl) kwam een zombie op elke fysieke key overeen met een persoon, en voelde de zombie niets. Deze les keek naar een andere kant van de geest: gedachten over iets. Je `predict` behandelde vier heel verschillende systemen alsof elk systeem overtuigingen en een verlangen had, en je `hits` telde hoe vaak dat uitkwam. De stance laat open of de systemen echt overtuigingen hebben, net als bij elke geest behalve je eigen geest. In *Denken als rekenen: physical symbol systems* leer je het idee kennen dat denken een soort rekenen met symbolen is.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_minds, result_hits, result_predict):
    L.wrap_up(result_predict, result_hits, choice_minds)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
