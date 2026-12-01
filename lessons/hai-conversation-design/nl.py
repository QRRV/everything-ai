# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-conversation-design. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-conversation-design", "nl")
    C = L.checks   # run en options, de verzonnen kaartjesbot met de stations en chats, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Chat, copilot, agent: patronen voor generatieve AI](/course/open/hai-genai-patterns?lang=nl) en [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_approval():
    quick_approval = L.choice(
        "quick-approval",
        question="Een verzonnen agent plant een weekend weg. Bij welke stap moet de agent stoppen en eerst de gebruiker vragen?",
        options={
            "right": "Treinkaartjes kopen zonder geld terug bij annuleren",
            "search": "Treinen zoeken",
            "compare": "Twee hotels vergelijken",
            "every": "Bij elke stap, want vaker vragen maakt een agent altijd veiliger voor de gebruiker",
        },
        correct="right",
        why={
            "right": "Goed: bij een stap die geld kost en niet terug te draaien is hoort een approval step. In deze les stopt een bot op een andere manier: de bot draagt over aan een mens. Wanneer moet een systeem ophouden het zelf te proberen?",
            "search": "Zoeken kost niets en is terug te draaien. Bij welke stappen vroeg de agent eerst? Zie [Chat, copilot, agent: patronen voor generatieve AI](/course/open/hai-genai-patterns?lang=nl).",
            "compare": "Vergelijken kost niets en verandert niets. Bij welke stappen vroeg de agent eerst? Zie [Chat, copilot, agent: patronen voor generatieve AI](/course/open/hai-genai-patterns?lang=nl).",
            "every": "Bij elke stap vragen levert een stempel op dat je zet zonder te lezen. Waar is een vraag de moeite waard? Zie [Chat, copilot, agent: patronen voor generatieve AI](/course/open/hai-genai-patterns?lang=nl).",
        },
    )
    quick_approval
    return (quick_approval,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="Wanneer stopt een `while`-loop?",
        options={
            "count": "Na een vast aantal rondes",
            "right": "Als de voorwaarde `False` is, of bij een `break`",
            "list": "Aan het eind van een lijst",
            "once": "Nooit, want Python controleert de voorwaarde alleen één keer, aan het begin van de eerste ronde",
        },
        correct="right",
        why={
            "right": "Goed: Python controleert de voorwaarde aan het begin van elke ronde, en `break` stopt de loop meteen. In deze les loopt een gesprek in zo'n loop: wat moet een gesprek met een bot laten eindigen?",
            "count": "Een `for`-loop over een `range` loopt een vast aantal rondes, en een `while`-loop loopt zolang de voorwaarde waar is. Wanneer controleert Python de voorwaarde? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "list": "Een `for`-loop over een lijst stopt aan het eind van de lijst, en een `while`-loop kijkt naar de voorwaarde. Wanneer stopt een `while`-loop? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "once": "Python controleert de voorwaarde van een `while`-loop aan het begin van elke ronde. Wat laat de loop stoppen? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Chatbots en spraakassistenten begrijpen mensen steeds weer verkeerd: een tikfout, een woord dat het systeem niet kent, een zin waar het systeem niets mee kan. Veel systemen zeggen dan elke keer hetzelfde, zoals "Sorry, dat begreep ik niet.", en de mens probeert het opnieuw, in andere woorden, tot de mens het opgeeft. Mensen in een gesprek lossen zulke problemen de hele tijd op, zo snel dat niemand het merkt. Een systeem doet dat alleen als iemand het vooraf heeft uitgeschreven: wat het systeem vraagt, wat het doet bij een misverstand, en wanneer het ophoudt. In [Chat, copilot, agent: patronen voor generatieve AI](/course/open/hai-genai-patterns?lang=nl) was een chat een van de patronen. Deze les gaat over het gesprek zelf.

    **Een voorbeeld uit het dagelijks leven.** Je belt een loket voor treinkaartjes en zegt: "Almelo." De medewerker aan het loket twijfelt en vraagt: "Almere of Almelo?" Je antwoordt met één woord, en het gesprek gaat verder. Niemand hoefde opnieuw te beginnen.
    """)
    return


@app.cell(hide_code=True)
def predict_repair():
    guess_repair = L.guess(
        "repair",
        question="In een studie vergeleken 203 mensen acht manieren waarop een chatbot zich kan herstellen nadat de chatbot een vraag niet begreep, zoals de vraag herhalen, vragen of de chatbot het goed begreep, een paar opties aanbieden om uit te kiezen, en overdragen aan een mens. Welke manier vonden mensen het best? Antwoord voordat je verder leest.",
        options={
            "repeat": "De vraag herhalen",
            "confirm": "Vragen of de chatbot het goed begreep",
            "right": "Een paar opties aanbieden",
            "person": "Overdragen aan een mens, want een mens kan elke vraag aan",
        },
        reveal="**Een paar opties aanbieden.** In de studie van Ashktorab en anderen (2019) was herstel met opties zonder twijfel het populairst: in paarsgewijze vergelijkingen won het van alle andere manieren. Overdragen aan een mens eindigde als laatste als het herstel van de chatbot zelf werkte. Mislukte het herstel, dan eindigde overdragen als tweede: dan willen mensen een mens erbij, ook als een medewerker het probleem niet meteen kan oplossen.",
    )
    guess_repair
    return (guess_repair,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Beurten.** Een gesprek gaat in beurten: de een praat, dan de ander. Stivers en anderen (2009) maten dat in 10 talen van over de hele wereld, en vonden in elke taal dat mensen vermijden om door elkaar te praten, en de stilte tussen twee beurten zo kort mogelijk houden. De talen verschillen weinig: het gemiddelde van elke taal lag binnen 250 milliseconden van het gemiddelde over alle talen. In National Geographic schreef Ed Yong over de studie: in het Japans zaten er gemiddeld 7 milliseconden tussen twee beurten, en in het Deens een halve seconde. Ook een systeem dat praat moet weten wie er aan de beurt is. Een goede beurt van een systeem vraagt één ding, en maakt duidelijk wat voor antwoord past, zoals een station.
        """),
        mo.md(r"""
        **Herstel.** Misverstanden horen bij elk gesprek. Dingemanse en anderen (2015) bekeken gesprekken in 12 talen: in elke taal vragen mensen gemiddeld ongeveer eens per 1,4 minuut wat de ander bedoelde. De kortste manier om dat te vragen is "Huh?". In gesprekken in tien talen vonden Dingemanse, Torreira en Enfield (2013) een woord als "Huh?", met hetzelfde gebruik, en de auteurs stellen dat "Huh?" universeel is, en een echt woord. Alleen is "Huh?" een open vraag: het woord zegt niet wat er misging. Alle 12 talen hebben drie soorten vragen om iets te herstellen, van open tot gericht, en mensen kiezen het liefst de meest gerichte soort die past, omdat dat voor allebei de minste moeite kost. "Almere of Almelo?" kost de ander één woord. **Gespreksherstel** is wat de sprekers in een gesprek doen als iets niet gehoord of niet begrepen is, zoals vragen wat er bedoeld werd, de vraag in andere woorden opnieuw stellen of keuzes aanbieden, zodat het gesprek verder kan. Ook een systeem kan herstellen. Een blogpost van Google Developers over spraakapps (2018) geeft een bot drie kansen: eerst de vraag korter opnieuw stellen, dan de vraag verduidelijken met meer details, en daarbij voorbeelden geven van antwoorden die werken. Elke keer zegt de bot iets nieuws, in plaats van steeds dezelfde zin te herhalen.
        """),
        mo.md(r"""
        **Fallback.** Herstel werkt niet altijd. Na de derde misser zegt de blogpost van Google Developers: beëindig het gesprek. Een chatbot van een bedrijf kan beter het gesprek overdragen aan een mens: in de studie van de gok wilden mensen dat zodra het herstel mislukt was. Braggaar en anderen (2023), van Tilburg University, lazen 100 echte gesprekken met de chatbot van een klantenservice, en lieten daarna 150 mensen drie manieren van herstel beoordelen: herhalen, opties aanbieden en overdragen. Overdragen gaf het meeste vertrouwen en de beste indruk van het merk, daarna kwamen opties, en als laatste herhalen. Een **fallbackstrategie** is wat een systeem doet als herstel steeds mislukt, zoals na twee missers overdragen aan een mens, een menu laten zien of een andere weg naar het doel wijzen, zodat niemand vast blijft zitten.
        """),
        mo.md(r"""
        **Uitschrijven.** Dit gebeurt allemaal voordat iemand met het systeem praat. **Gespreksontwerp** is vooraf uitschrijven hoe een gesprek tussen een mens en een systeem verloopt: de vragen die het systeem in elke beurt stelt, wat het systeem doet als het iets niet begrijpt, en wanneer het systeem stopt en overdraagt. De ontwerper schrijft eerst het pad waarop alles goed gaat, en daarna elk pad waarop iets misgaat: een tikfout, stilte, een woord dat het systeem niet kent, iemand die een mens wil spreken. De afbeelding laat één vraag van een verzonnen kaartjesbot zien, uitgeschreven.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Elk vak is een state van de bot: wat de bot zegt, en waar de bot op wacht. Elke pijl is een beurt van de mens, en leidt naar de volgende state. De bot telt de missers, zodat de bot nooit eindeloos blijft vragen.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **gespreksontwerp** | ge-SPREKS-ont-werp | vooraf uitschrijven hoe een gesprek tussen een mens en een systeem verloopt: de vragen die het systeem in elke beurt stelt, wat het systeem doet als het iets niet begrijpt, en wanneer het systeem stopt en overdraagt | `run(turns, known)` |
        | **gespreksherstel** | ge-SPREKS-her-stel | wat de sprekers in een gesprek doen als iets niet gehoord of niet begrepen is, zoals vragen wat er bedoeld werd, de vraag in andere woorden opnieuw stellen of keuzes aanbieden, zodat het gesprek verder kan | `options(said, known)` |
        | **fallbackstrategie** | FOL-bek-straa-tee-GIE | wat een systeem doet als herstel steeds mislukt, zoals na twee missers overdragen aan een mens, een menu laten zien of een andere weg naar het doel wijzen, zodat niemand vast blijft zitten | `state = "person"` |
        """),
        L.watch_out("De kaartjesbot met de 12 stations, de zes chats, de getypte woorden, het uitgewerkte voorbeeld en de bank van Oefening 3 zijn verzonnen door de course. De studies en de getallen daaruit zijn echt, zoals de 203 mensen die manieren van herstel vergeleken, de 12 talen en de 100 echte gesprekken met een chatbot."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om één vraag van een systeem dat praat te ontwerpen:

    1. Vraag één ding per beurt, en maak duidelijk wat voor antwoord past, zoals een station.
    2. Schrijf het pad uit waarop alles goed gaat, en daarna elke manier waarop het antwoord mis kan gaan: een tikfout, stilte, een woord dat het systeem niet kent.
    3. Herstel bij een misser: vraag opnieuw in minder woorden, of bied een keuze uit de bekende antwoorden die lijken op wat de mens zei, in plaats van dezelfde zin te herhalen.
    4. Tel de missers, en stap na een vast aantal, zoals twee of drie, over op een fallback: een mens, een menu of een andere weg naar het doel.
    5. Laat de mens op elk moment vertrekken, bijvoorbeeld door om een mens te vragen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een verzonnen bot zonder fallback vraagt om een station tot de bot er een begrijpt. De lijst `turns` bevat wat een verzonnen reiziger typte, beurt voor beurt, en `known` de stations die de bot kent. De `while`-loop gaat door zolang de bot de beurt niet kent, en telt de missers. Voer de cel uit.
    """)
    return


@app.cell
def example_misses():
    turns = ["amsterdm", "amstrdam", "amsterdan", "amsterdam"]
    known = ["amsterdam", "utrecht", "zwolle"]
    misses = 0
    i = 0
    while turns[i] not in known:
        misses = misses + 1
        i = i + 1
    print(misses)
    print(turns[i])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De bot miste 3 keer voordat de bot `amsterdam` begreep, en stelde elke keer opnieuw dezelfde vraag. Deze reiziger bleef het proberen, en veel mensen geven eerder op. Met een lijst zonder één bekende beurt zou de loop zelfs voorbij het eind van `turns` lopen, en stoppen met een fout. In Oefening 1 telt je bot de missers en draagt de bot over na de tweede misser. In Oefening 2 herstelt de bot met een keuze: welke stations lijken op wat de reiziger typte?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_run():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een bot die overdraagt

        Een verzonnen kaartjesbot vraagt: naar welk station? `run(turns, known)` speelt één gesprek. `turns` bevat wat de reiziger typt, één beurt per keer, en `known` de stations die de bot kent. `state` is `"ask"` zolang de bot nog vraagt, `"book"` zodra de bot een station begreep, en `"person"` als de bot overdraagt aan een mens. `misses` telt de beurten die de bot niet begreep, `i` telt de beurten tot nu toe, en `said` is de beurt van deze ronde. Na elke beurt noteert `replies.append(state)` de state in `replies`, en de `while`-loop gaat door zolang de state `"ask"` is en `i` kleiner is dan `len(turns)`: zolang er beurten over zijn. De bot draagt over na de tweede misser, en meteen als de reiziger `"person"` typt. Vervang de `...` door de test.

        De check roept `run(["utrecht"], ["utrecht", "zwolle"])` aan, en dat moet `["book"]` geven. Daarna `run(["utrect", "utrecht"], ["utrecht", "zwolle"])`, dat `["ask", "book"]` moet geven, en `run(["zwole", "zwol", "zwolle"], ["utrecht", "zwolle"])`, dat `["ask", "person"]` moet geven. Daarna meer gevallen, met de zes verzonnen chats van de afbeelding erbij.
        """),
        L.task("Draag over na de tweede misser, of als de reiziger om een mens vraagt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_run():
    box_run = L.code_box("run", lines=17)
    box_run
    return (box_run,)


@app.cell(hide_code=True)
def check_run(box_run):
    result_run = L.check("run", box_run.value)
    result_run
    return (result_run,)


@app.cell(hide_code=True)
def hints_run():
    L.hints(
        "run",
        [
            "`misses` telt hoeveel beurten de bot tot nu toe niet begreep, en `said` is wat de reiziger in deze beurt typte. `a or b` is waar als minstens één van de twee waar is, en `==` werkt ook op teksten.",
            "Controleer met de hand met `run([\"person\"], [\"utrecht\"])`: de bot kent `\"person\"` niet, en dat is de eerste misser. De reiziger vraagt om een mens, en de bot draagt meteen over. De check verwacht dus `[\"person\"]`.",
            "`            if ___:`",
        ],
        why="`misses == 2 or said == \"person\"` is waar bij de tweede misser, en meteen als iemand om een mens vraagt. Met alleen `misses == 2` moet iemand die om hulp vraagt eerst een tweede misser afwachten, en in een chat van één beurt draagt de bot dan nooit over.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_options():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Herstel met een keuze

        Begrijpt de bot iets niet, dan kan de bot een open vraag stellen: welk station bedoel je? De bot kan ook een keuze bieden uit de stations die lijken op wat de reiziger typte. `options(said, known)` geeft de stations in `known` die met dezelfde drie letters beginnen als `said`, het woord dat de bot niet begreep. `for word in known:` gaat de stations langs, en `close` verzamelt de stations die erop lijken, met `close.append(word)`. `word[:3]` is het stuk met de eerste drie letters van `word`: slicing werkt op teksten zoals op lijsten. Vervang de `...` door de test.

        De check roept `options("almre", ["almere", "almelo", "zwolle"])` aan, en dat moet `["almere", "almelo"]` geven. Daarna `options("zwole", ["zaandam", "zwolle"])`, dat `["zwolle"]` moet geven, en `options("maastricht", ["utrecht", "zwolle"])`, dat `[]` moet geven. Daarna meer gevallen, met de zes verzonnen woorden van de afbeelding erbij.
        """),
        L.task("Bied elk station aan dat met dezelfde drie letters begint als het getypte woord."),
    ])
    return


@app.cell(hide_code=True)
def exercise_options():
    box_options = L.code_box("options", lines=7)
    box_options
    return (box_options,)


@app.cell(hide_code=True)
def check_options(box_options):
    result_options = L.check("options", box_options.value)
    result_options
    return (result_options,)


@app.cell(hide_code=True)
def hints_options():
    L.hints(
        "options",
        [
            "`word` is één station uit `known`, en `said` is wat de reiziger typte. `word[:3]` geeft de eerste drie letters van `word`, en `==` vraagt of twee teksten gelijk zijn.",
            "Controleer met de hand met `options(\"den hag\", [\"den haag\", \"den helder\", \"delft\"])`: `\"den haag\"` en `\"den helder\"` beginnen met `\"den\"`, net als `\"den hag\"`, en `\"delft\"` begint met `\"del\"`. De check verwacht dus `[\"den haag\", \"den helder\"]`.",
            "`        if ___:`",
        ],
        why="`word[:3] == said[:3]` is waar voor elk station dat met dezelfde drie letters begint als het getypte woord. Met twee letters krijgt `\"amsterdm\"` ook Amersfoort, en wordt de keuze langer dan nodig.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. De chatbot van een bank

    Gebruik wat je las over herstel en fallback, en wat de afbeelding van Oefening 1 liet zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_bank():
    choice_which = L.choice(
        "which",
        question="De chatbot van een verzonnen bank begreep een klant twee keer niet. De klant wil een verloren pas blokkeren, en schrijft geïrriteerd: \"blokkeer gewoon!!\". Wat moet de chatbot nu doen?",
        options={
            "repeat": "De vraag opnieuw stellen",
            "right": "Overdragen aan een mens, en dat zeggen",
            "rephrase": "Om andere woorden vragen",
            "end": "De chat beëindigen, want een derde poging irriteert de klant alleen meer, en de website heeft het antwoord",
        },
        correct="right",
        why={
            "right": "Goed: na twee missers helpt meer herstel zelden, en een verloren pas kan niet wachten. In de studie van Ashktorab en anderen wilden mensen een mens erbij zodra het herstel mislukt was, en in de studie van Braggaar en anderen gaf overdragen het meeste vertrouwen. Wat moet de medewerker weten, zodat de klant niet opnieuw hoeft te beginnen?",
            "repeat": "De chatbot miste al twee keer, en dezelfde vraag nog eens werkt zelden. Wat willen mensen zodra het herstel mislukt is?",
            "rephrase": "Om andere woorden vragen legt het werk bij de klant, na twee missers en met een verloren pas. Wat kan de chatbot zelf doen?",
            "end": "Na het einde van de chat zit de klant met een verloren pas en geen weg vooruit. Waar hadden mensen in de studie van Braggaar en anderen het meeste vertrouwen in?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Chat, copilot, agent: patronen voor generatieve AI](/course/open/hai-genai-patterns?lang=nl) was een chat één patroon van de vijf. Hier ontwierp je één vraag van zo'n chat, met een `while`-loop zoals in [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl): de loop stopt als de bot boekt, overdraagt, of als de beurten op zijn. Met je `run` eindigden 2 van de zes chats met een kaartje, 3 bij een mens, en wachtte 1 chat nog op een antwoord. Met je `options` kregen 5 van de 6 getypte woorden een gericht herstel, en alleen maastricht een open vraag. In *Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests* test je een ontwerp als dit met de mensen die het gaan gebruiken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_options, result_run):
    L.wrap_up(result_run, result_options, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
