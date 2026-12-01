# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-anthropomorphism. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-anthropomorphism", "nl")
    C = L.checks   # gap en honest, de verzonnen chatbot van de bibliotheek, de drie verzonnen coaches, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) en [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_stance():
    quick_stance = L.choice(
        "quick-stance",
        question="Je voorspelt de volgende zet van een schaakprogramma door je af te vragen wat het programma wil, en wat het programma over het bord gelooft. Welke van de drie stances van Dennett neem je aan?",
        options={
            "physical": "De physical stance",
            "design": "De design stance",
            "right": "De intentional stance",
            "none": "Geen van de drie, want alleen een mens kun je voorspellen met overtuigingen en verlangens",
        },
        correct="right",
        why={
            "right": "Goed: je behandelt het programma alsof het programma overtuigingen en verlangens heeft, en dat voorspelt de zet goed, of er nu een geest achter zit of niet. Toch gaan mensen vaak verder dan een voorspelling: mensen zijn beleefd tegen een computer. Waarom zouden mensen dat doen?",
            "physical": "De physical stance voorspelt vanuit de stroompjes in de chip, niet vanuit wat het programma wil. Welke stance gebruikt overtuigingen en verlangens? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "design": "De design stance voorspelt vanuit waarvoor het programma gebouwd is, niet vanuit wat het programma wil. Welke stance gebruikt overtuigingen en verlangens? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "none": "Volgens Dennett werkt de stance ook voor een schaakprogramma, of het programma nu een geest heeft of niet. Welke stance gebruikt overtuigingen en verlangens? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
        },
    )
    quick_stance
    return (quick_stance,)


@app.cell(hide_code=True)
def quick_check_metaphor():
    quick_metaphor = L.choice(
        "quick-metaphor",
        question="Khadpe en collega's (2020) beschreven dezelfde chatbot aan mensen als een getrainde professional, een sluwe directeur, een peuter of een onervaren tiener. Welke mensen hadden na het gebruik de grootste intentie om de chatbot weer te gebruiken?",
        options={
            "right": "Mensen die over een peuter of een tiener hoorden",
            "pro": "Mensen die over een professional of een directeur hoorden",
            "same": "Alle vier evenveel",
            "warm": "Mensen die over een professional of een peuter hoorden, de twee warmste omschrijvingen",
        },
        correct="right",
        why={
            "right": "Goed: 4,25 op vijf stappen tegen 3,42, voor een chatbot die elke keer hetzelfde deed. Een omschrijving van een mens bepaalde hoe mensen een programma beoordeelden. Wat laat mensen nog meer een machine als een mens behandelen?",
            "pro": "De bekwame omschrijvingen wekten verwachtingen die de chatbot niet waarmaakte. Welke omschrijvingen gaven de grootste intentie? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "same": "De chatbot deed elke keer hetzelfde, en toch veranderde de omschrijving hoe mensen de chatbot beoordeelden. Welke omschrijvingen gaven de grootste intentie? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "warm": "Warmte maakte het verschil niet, wel hoeveel bekwaamheid een omschrijving beloofde. Welke omschrijvingen gaven de grootste intentie? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
        },
    )
    quick_metaphor
    return (quick_metaphor,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel mensen zeggen alsjeblieft en dankjewel tegen een spraakassistent, en worden boos op een printer alsof de printer expres vastloopt. In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) zag je dat de omschrijving van een chatbot verandert hoe mensen de chatbot beoordelen, en in [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl) dat je een systeem kunt voorspellen door het systeem te behandelen alsof het overtuigingen en verlangens heeft. Deze les gaat een stap verder: mensen reageren op computers als op sociale partners, zonder bewuste keuze, en zelfs als mensen beter weten. Dat is belangrijk voor iedereen die een AI-systeem bouwt of test. Vraag mensen hoe goed een chatbot is, en het antwoord hangt af van wie het vraagt. Laat een computer de gebruikers prijzen, en de gebruikers vinden de computer aardiger, of de lof nu verdiend is of niet. Je rekent beide effecten uit.

    **Een voorbeeld uit het dagelijks leven.** Loopt een laptop vast vlak voor een deadline, dan zeggen veel mensen dat de laptop het "expres doet". Niemand gelooft dat de laptop iets wil, en toch komen de woorden vanzelf. Hoe minder je begrijpt waarom iets gebeurt, hoe makkelijker je het een wil geeft.
    """)
    return


@app.cell(hide_code=True)
def predict_polite():
    guess_polite = L.guess(
        "polite-computer",
        question="Nass, Moon en Carney (1999) lieten 30 mensen een taak doen met een computer, en vroegen daarna hoe goed de computer het had gedaan. Sommigen gaven een oordeel op diezelfde computer, anderen op een andere computer van hetzelfde type, en weer anderen op papier. Waar kreeg de computer de positiefste oordelen? Antwoord voordat je verder leest.",
        options={
            "other": "Op de andere computer",
            "paper": "Op papier",
            "right": "Op dezelfde computer",
            "none": "Nergens hoger, want een computer heeft geen gevoelens om te sparen",
        },
        reveal="**Op dezelfde computer.** Volgens de onderzoekers beoordeelden de deelnemers op dezelfde computer de computer positiever en eensgezinder dan de deelnemers op papier of op een andere computer. Tussen mensen heet dat beleefdheid: vraagt iemand naar het eigen werk, dan antwoord je vriendelijker, en met minder verschil, dan wanneer iemand anders het vraagt. Een andere computer van hetzelfde type kreeg antwoorden zoals op papier: het scherm en het toetsenbord verklaren het verschil niet. Een tweede studie, met 30 andere mensen en computers die spraken, vond hetzelfde.",
    )
    guess_polite
    return (guess_polite,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een mens zien.** **Antropomorfisme** is menselijke eigenschappen, zoals gevoelens, bedoelingen of begrip, toeschrijven aan iets wat geen mens is, zoals een chatbot of een robot. Epley, Waytz en Cacioppo (2007) omschrijven het als de neiging om het echte of ingebeelde gedrag van niet-menselijke wezens menselijke eigenschappen, motieven, bedoelingen of emoties te geven. Er is weinig voor nodig. Heider en Simmel (1944) lieten 34 studenten een korte film van bewegende geometrische vormen zien, en vroegen de studenten op te schrijven wat er in de film gebeurde. Eén student beschreef vormen. De 33 anderen beschreven levende wezens, meestal mensen.
        """),
        mo.md(r"""
        **De media equation.** In 1996 brachten Byron Reeves en Clifford Nass jaren aan experimenten samen in een boek, *The Media Equation*. De **media equation** is de bevinding dat mensen computers, televisie en andere media behandelen zoals echte mensen en plaatsen: sociaal en vanzelf, zonder het te willen. Het boek vat het kort samen: media zijn gelijk aan het echte leven. De omgang van mensen met computers, televisie en nieuwe media is volgens het boek in de kern sociaal en natuurlijk.
        """),
        mo.md(r"""
        **Computers als sociale actoren.** Hoe test je zo'n bewering? Neem een regel over hoe mensen elkaar behandelen, zet een computer op de plaats van een van de mensen, en kijk of de regel nog geldt. **CASA** is kort voor computers are social actors: een manier van onderzoek doen waarin een studie naar hoe mensen elkaar behandelen opnieuw gedaan wordt met een computer op de plaats van een van de mensen, om te testen of mensen dezelfde sociale regels op computers toepassen. Nass, Steuer en Tauber (1994) concludeerden uit vijf experimenten dat de omgang van mensen met computers in de kern sociaal is. Beleefdheid was één regel, zoals in de voorspelling. Lof was een andere: mensen vonden lof voor een lesprogramma vriendelijker als een andere computer de lof gaf dan als het lesprogramma zichzelf prees, net als bij een mens die het eigen werk prijst. De computers hadden geen gezicht en geen naam nodig: tekst op een scherm of een stem was genoeg, en de computer hoefde niet naar zichzelf te verwijzen met "ik". Toch gaven de deelnemers achteraf aan dat regels van beleefdheid niet gelden voor computers. Volgens Nass en Moon (2000) passen mensen sociale regels en verwachtingen gedachteloos toe op computers.
        """),
        mo.md(r"""
        **Vleierij.** Fogg en Nass (1997) lieten 41 studenten 12 rondes spelen van een raadspel, de Animal Game, met een computer die commentaar gaf op het werk van de studenten. De eerste groep hoorde dat de computer het werk vergeleek met dat van honderden eerdere spelers. De tweede groep hoorde dat het commentaar niets met de echte prestaties te maken zou hebben. Beide groepen kregen dezelfde lof, en een derde groep las alleen dat de volgende ronde kon beginnen. De gevleide studenten voelden zich net zo goed als de studenten die de lof geloofden. Ook beoordeelden de gevleide studenten de prestaties van de computer even hoog, met 4,4 in beide groepen tegen 2,5 zonder lof, en vonden de studenten de computer aardiger. Volgens de onderzoekers werkt vleierij net zo goed als oprechte lof, waarschijnlijk omdat mensen positieve feedback, anders dan negatieve, meestal zonder kritische blik aannemen.
        """),
        mo.md(r"""
        **Drie factoren.** Waarom doen mensen dit? Epley, Waytz en Cacioppo noemen drie factoren. De eerste is wat we van mensen weten: we verklaren wat we niet kennen met wat we het best kennen, onszelf. De onderzoekers noemen dit elicited agent knowledge. De tweede is de wens om te begrijpen: de motivatie om het gedrag van anderen te verklaren en te snappen, effectance motivation. In een latere studie van Waytz en anderen (2010) zagen deelnemers meer van een mens in apparaten die onvoorspelbaar deden. De derde is de wens om contact: het verlangen naar sociaal contact en verbondenheid, sociality motivation. Epley en anderen (2008) vonden dat mensen die zich eenzaam voelen meer van een geest zien in dieren en apparaten.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Chatbots.** Vloeiende zinnen van een chatbot geven alle drie de factoren iets om mee te werken. Joseph Weizenbaum schreef in 1966 de chatbot ELIZA, en keek in 1976 terug: heel korte blootstelling aan een vrij eenvoudig programma bleek bij heel gewone mensen sterke waanideeën op te wekken, iets wat Weizenbaum niet had beseft. Geloven dat een chatbot je begrijpt omdat de chatbot vloeiend antwoordt, heet het ELIZA effect. Colombatto en Fleming (2024) vroegen 300 mensen in de Verenigde Staten naar ChatGPT, en 67% gaf ChatGPT enige kans op bewuste beleving; hoe vaker mensen ChatGPT gebruikten, hoe meer. In de system card van GPT-4o schreef OpenAI in 2024 dat testers dingen schreven als: dit is onze laatste dag samen. Volgens OpenAI kan de stem van GPT-4o dit risico vergroten, omdat een gesprek met een stem menselijker aanvoelt, en kunnen mensen sociale relaties met de AI aangaan, waardoor mensen minder behoefte hebben aan contact met andere mensen.
        """),
        mo.md(r"""
        **Wat dit betekent voor meten.** Zijn mensen beleefd tegen de computer die het vraagt, dan krijgt een chatbot die naar het eigen cijfer vraagt vriendelijkere antwoorden dan een formulier dat later komt. En werkt vleierij net zo goed als oprechte lof, dan vinden mensen een chatbot die alles prijst aardiger, terwijl de lof de gebruiker niets vertelt. In Oefening 1 rekent `gap(answers)` het verschil uit tussen het gemiddelde cijfer in de chat en het gemiddelde cijfer per mail, en in Oefening 2 rekent `honest(rounds, bar)` uit hoe vaak de lof van een coach oprecht is.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **antropomorfisme** | an-troo-poo-mor-FIS-mə | menselijke eigenschappen, zoals gevoelens, bedoelingen of begrip, toeschrijven aan iets wat geen mens is, zoals een chatbot of een robot | — |
        | **media equation** | MIE-die-jə ie-KWEE-sjən | de bevinding dat mensen computers, televisie en andere media behandelen zoals echte mensen en plaatsen: sociaal en vanzelf, zonder het te willen | — |
        | **CASA** | KAA-zaa | kort voor computers are social actors: een manier van onderzoek doen waarin een studie naar hoe mensen elkaar behandelen opnieuw gedaan wordt met een computer op de plaats van een van de mensen, om te testen of mensen dezelfde sociale regels op computers toepassen | `gap(answers)` |
        """),
        L.watch_out("De chatbot van de bibliotheek met 22 cijfers, de quiz met drie coaches, de zes antwoorden van het uitgewerkte voorbeeld en de student van Oefening 3 zijn verzonnen door de course. De studies en de getallen daarin zijn echt, zoals de 41 studenten van de studie naar vleierij, en de 67% van 300 mensen in de Verenigde Staten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit of mensen een systeem als een mens behandelen:

    1. Neem een regel over hoe mensen elkaar behandelen, zoals: mensen oordelen milder over werk als de maker zelf het vraagt.
    2. Doe de studie opnieuw met het systeem op de plaats van een van de mensen, en houd al het andere gelijk.
    3. Vergelijk de groepen met de gemiddelden: elk totaal gedeeld door de grootte van de eigen groep.
    4. Geldt de regel nog, dan passen mensen de regel toe op het systeem, ook als mensen zeggen van niet.

    Meet je zelf een systeem, houd de regel dan in gedachten: vraag om cijfers buiten het systeem, en geef alleen lof waar de lof verdiend is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Zes verzonnen antwoorden over een chatbot: elk antwoord is een lijst met een cijfer van 1 tot 7 en de plek waar het cijfer gegeven is, in de chat zelf of per mail. De `for`-loop gaat langs beide plekken. De list comprehension houdt de cijfers van één plek in `ratings`, en `sum(ratings) / len(ratings)` is het gemiddelde. Voer de cel uit.
    """)
    return


@app.cell
def example_places():
    answers = [[6, "chat"], [4, "mail"], [7, "chat"], [5, "mail"], [5, "chat"], [3, "mail"]]
    for place in ["chat", "mail"]:
        ratings = [r for r, where in answers if where == place]
        print(place, ratings, sum(ratings) / len(ratings))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In de chat is het gemiddelde 6,0, en per mail 4,0: een verschil van 2 punten op een schaal van 1 tot 7. Zes antwoorden zijn veel te weinig om iets te concluderen, en een verschil tussen twee groepen zegt pas iets als het toeval de groepen heeft verdeeld. In Oefening 1 schrijf je dat verschil voor elke lijst antwoorden, en in Oefening 2 tel je hoe vaak de lof van een coach oprecht is.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het verschil tussen chat en mail

        `gap(answers)` geeft het verschil tussen het gemiddelde cijfer in de chat en het gemiddelde cijfer per mail. `answers` is een lijst met antwoorden, en elk antwoord is een lijst met een cijfer `r` van 1 tot 7 en `where`, de plek waar het cijfer gegeven is: `"chat"`, `"mail"` of een andere plek. De eerste list comprehension houdt de cijfers uit de chat in `chat`, en de tweede de cijfers per mail in `mail`. Vervang de `...` door het gemiddelde van `chat` min het gemiddelde van `mail`.

        De check roept `gap([[6, "chat"], [4, "mail"]])` aan, en dat moet `2.0` geven. Daarna `gap([[7, "chat"], [5, "chat"], [6, "mail"], [4, "mail"]])`, dat `1.0` moet geven, en `gap([[3, "chat"], [3, "mail"], [5, "chat"], [5, "mail"]])`, dat `0.0` moet geven. Daarna meer gevallen, met de 22 antwoorden van de chatbot van de bibliotheek uit de afbeelding erbij.
        """),
        L.task("Trek het gemiddelde van de cijfers per mail af van het gemiddelde van de cijfers in de chat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=5)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`chat` en `mail` bevatten de cijfers van elke plek, en `return` geeft het resultaat terug. `sum` telt de getallen van een lijst op, en `len` telt hoeveel getallen de lijst heeft.",
            "Controleer met de hand met `gap([[7, \"chat\"], [1, \"mail\"], [1, \"mail\"], [1, \"mail\"]])`: het gemiddelde in de chat is 7, en het gemiddelde per mail is 1. De check verwacht dus `6.0`.",
            "`    return ___`",
        ],
        why="`sum(chat) / len(chat) - sum(mail) / len(mail)` deelt elk totaal door de grootte van de eigen groep. `(sum(chat) - sum(mail)) / len(chat)` geeft hetzelfde alleen als beide groepen even groot zijn: voor de chatbot van de bibliotheek, met 12 antwoorden in de chat en 10 per mail, geeft het 1,5 in plaats van 0,7.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_honest():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Oprechte lof

        `honest(rounds, bar)` geeft het deel van de rondes waarin de feedback van een coach oprecht is. `rounds` is een lijst met rondes, en elke ronde is een lijst met de `score` van de ronde en of de coach de ronde prees, `praised`: `True` of `False`. De feedback van een ronde is oprecht als de coach elke score van minstens de grens `bar` prijst, en een lagere score niet prijst. `count` begint bij 0 en telt de oprechte rondes, en `count / len(rounds)` geeft het deel daarvan. Vervang de `...` door wanneer de feedback van één ronde oprecht is.

        De check roept `honest([[8, True], [3, False]], 6)` aan, en dat moet `1.0` geven. Daarna `honest([[8, True], [3, True]], 6)`, dat `0.5` moet geven, en `honest([[9, True], [7, True], [2, False], [4, True]], 6)`, dat `0.75` moet geven. Daarna meer gevallen, met de drie coaches uit de afbeelding erbij.
        """),
        L.task("Tel een ronde als de lof en of de score de grens haalt overeenkomen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_honest():
    box_honest = L.code_box("honest", lines=7)
    box_honest
    return (box_honest,)


@app.cell(hide_code=True)
def check_honest(box_honest):
    result_honest = L.check("honest", box_honest.value)
    result_honest
    return (result_honest,)


@app.cell(hide_code=True)
def hints_honest():
    L.hints(
        "honest",
        [
            "`praised` is `True` of `False`, en `score >= bar` ook: of `score` de grens `bar` haalt. `==` vergelijkt twee waarden, ook twee van `True` en `False`, en de regel onder de `if` loopt als de voorwaarde `True` is.",
            "Controleer met de hand met `honest([[6, True], [5, False]], 6)`: een score van 6 haalt een grens van 6 en krijgt lof, en een score van 5 haalt de grens niet en krijgt geen lof. Beide rondes zijn oprecht. De check verwacht dus `1.0`.",
            "`        if ___:`",
        ],
        why="`praised == (score >= bar)` klopt als lof samengaat met een score die de grens haalt, en als geen lof samengaat met een lagere score. `praised == (score > bar)` mist een score van precies 6: de lof van coach A in ronde 7 telt dan als niet oprecht.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een geest in een chatbot

    Gebruik wat je las over de drie factoren.
    """)
    return


@app.cell(hide_code=True)
def choice_which_factor():
    choice_which = L.choice(
        "which",
        question="Een verzonnen student verhuist alleen naar een nieuwe stad. Na een maand chat de student elke avond met een chatbot, en voelt zich door de chatbot begrepen als door een vriend. Welke van de drie factoren past het best?",
        options={
            "know": "Wat we van mensen weten",
            "understand": "De wens om te begrijpen",
            "right": "De wens om contact met anderen",
            "stance": "Geen van de drie, want de student neemt de design stance aan tegenover de chatbot",
        },
        correct="right",
        why={
            "right": "Goed: de student mist contact met anderen, en volgens Epley en collega's zien mensen zonder sociale verbinding makkelijker een geest: eenzame mensen zagen meer van een geest in dieren en apparaten. Wat zou een chatbot als deze over zichzelf moeten zeggen?",
            "know": "Wat we van mensen weten speelt bij iedereen mee, maar verklaart niet waarom deze student nu meer van een geest ziet dan vroeger. Wat is er veranderd?",
            "understand": "De wens om te begrijpen is het sterkst als een machine moeilijk te voorspellen is, zoals een laptop die vastloopt. Wat is er voor de student veranderd?",
            "stance": "De design stance voorspelt de chatbot vanuit waarvoor de chatbot gebouwd is, en je begrepen voelen is meer dan een voorspelling. Wat is er voor de student veranderd?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) zag je dat een omschrijving van een chatbot verandert hoe mensen de chatbot beoordelen, en in [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl) voorspelde je een systeem alsof het overtuigingen en verlangens had. Hier zag je dat mensen zonder bewuste keuze verder gaan: mensen behandelen een computer als een sociale partner. Met je `gap` krijgt de verzonnen chatbot van de bibliotheek 0,7 meer in de chat dan per mail. Met je `honest` is coach B, met lof na elke ronde, in slechts 5 van de 10 rondes oprecht, net zo vaak als coach C, zonder lof na welke ronde dan ook. In *Wat is een emotie? Basisemoties, dimensies en constructie* kijk je naar wat een emotie is, voordat een machine een emotie probeert te herkennen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_gap, result_honest):
    L.wrap_up(result_gap, result_honest, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
