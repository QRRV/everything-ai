# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-interaction-styles. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-interaction-styles", "nl")
    C = L.checks   # asking_price en found, de verzonnen spullen en huishoudens, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gulf():
    quick_gulf = L.choice(
        "quick-gulf",
        question="Iemand wil een timer van een spraakassistent, en weet niet welke woorden de assistent begrijpt. Welke gulf is hier breed?",
        options={
            "evaluation": "De gulf of evaluation: zien wat het systeem deed",
            "right": "De gulf of execution: hoe je het systeem iets laat doen",
            "neither": "Geen van beide",
            "natural": "Geen van beide, want praten met een systeem is net zo makkelijk als praten met een mens, dus hoeft niemand iets te leren",
        },
        correct="right",
        why={
            "right": "Goed: iemand kent het doel, een timer, maar niet de woorden waarmee het systeem een timer zet. In deze les zie je dat praten met een systeem makkelijk voelt, en toch verbergt wat het systeem kan. Hoe kan de assistent laten zien welke mogelijkheden er zijn?",
            "evaluation": "De gulf of evaluation gaat over zien wat het systeem deed, na een handeling. Hier weet iemand niet hoe te beginnen: welke gulf is dat? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "neither": "Iemand wil iets, en vindt de weg niet om erom te vragen. Welke gulf ligt tussen wat iemand wil doen en de mogelijkheden die een systeem biedt? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "natural": "Een mens begrijpt veel woorden, en het systeem begrijpt er slechts een deel van. Welke gulf ligt tussen wat iemand wil doen en de mogelijkheden die een systeem biedt? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
        },
    )
    quick_gulf
    return (quick_gulf,)


@app.cell(hide_code=True)
def quick_check_image():
    quick_image = L.choice(
        "quick-image",
        question="Een ontwerper heeft een conceptueel model van een foto-app in het hoofd. Hoe leert een gebruiker dat model kennen?",
        options={
            "right": "Via het systeembeeld: de app, het scherm en de uitleg erbij",
            "tell": "De ontwerper vertelt het elke gebruiker persoonlijk",
            "manual": "Via de handleiding, want elke gebruiker leest eerst de handleiding",
            "copy": "De gebruiker krijgt een precieze kopie van het model van de ontwerper, want na de installatie zijn de twee modellen altijd gelijk",
        },
        correct="right",
        why={
            "right": "Goed: de ontwerper en de gebruiker ontmoeten elkaar nooit, en de gebruiker bouwt een mentaal model uit wat het systeem laat zien. Bij een van de stijlen in deze les toont het scherm precies de dingen waaraan je werkt. Wat laat een spraakassistent zien?",
            "tell": "De ontwerper kan niet met elke gebruiker praten, en de hele communicatie rust op het systeem. Via welke weg leert de gebruiker het model kennen? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "manual": "Niet iedereen leest de uitleg. Via welke weg ziet de gebruiker het model van de ontwerper? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "copy": "Een mentaal model is vaak onvolledig of op sommige punten fout, en verschilt van het model van de ontwerper. Via welke weg bereikt het model van de ontwerper de gebruiker? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
        },
    )
    quick_image
    return (quick_image,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Je kunt een foto lichter maken door een schuifje te verslepen, en dan zie je de foto meteen veranderen. Je kunt ook tegen een spraakassistent zeggen: "maak de foto lichter". Of je laat het werk over aan een assistent die al je foto's bewerkt terwijl jij iets anders doet. Dit zijn drie manieren om een systeem te vertellen wat je wilt: aanwijzen wat je ziet, praten, en uitbesteden. Elke stijl maakt sommige dingen makkelijk en andere moeilijk. AI maakt praten en uitbesteden mogelijk voor veel meer taken, en daardoor telt de keuze tussen de stijlen zwaarder. In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) was de gulf of execution de afstand tussen wat iemand wil doen en de mogelijkheden die een systeem biedt. Elke stijl van interactie overbrugt de gulf op een eigen manier.

    **Een voorbeeld uit het dagelijks leven.** In een auto kun je zelf aan de knop van de radio draaien, met je stem om het nieuws vragen, of de auto zelf muziek laten kiezen. Met de knop zie je meteen wat er gebeurt, en kun je de knop terugdraaien. Met je stem moet je raden welke woorden de radio kent. Laat je de auto kiezen, dan kies je zelf niet meer elk nummer.
    """)
    return


@app.cell(hide_code=True)
def predict_editors():
    guess_editors = L.guess(
        "editors",
        question="Rond 1980 bewerkten mensen tekst op een computer op twee manieren. Met een regeleditor typte je een commando met het nummer van een regel en de wijziging. Met een schermeditor stond de tekst op het scherm, en zette je de cursor op de plek om daar te typen. Hoe lang duurde hetzelfde werk met een schermeditor, volgens wat Ben Shneiderman in 1983 schreef? Antwoord voordat je verder leest.",
        options={
            "same": "Ongeveer even lang",
            "right": "Ongeveer half zo lang",
            "twice": "Ongeveer twee keer zo lang, want de cursor over het scherm bewegen kost tijd",
            "tenth": "Een tiende van de tijd",
        },
        reveal="**Ongeveer half zo lang.** Shneiderman (1983) schreef dat de totale tijd met schermeditors slechts de helft was van de tijd met regeleditors. In een schermeditor zie je de tekst waaraan je werkt, en elke wijziging is meteen zichtbaar.",
    )
    guess_editors
    return (guess_editors,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Aanwijzen.** In 1983 beschreef Ben Shneiderman wat succesvolle systemen rond 1980 gemeen hadden, zoals schermeditors, het rekenblad VisiCalc en de Xerox Star. Volgens Shneiderman draaide het om een paar centrale ideeën: het object waar het om gaat blijft zichtbaar, en handelingen zijn snel, klein en terug te draaien. In plaats van ingewikkelde commando's met een vaste schrijfwijze manipuleer je het object zelf. Op de Xerox Star sleepte je het pictogram van een document naar het pictogram van een printer om het document af te drukken. Shneiderman noemde wat zulke systemen bieden: snelle handelingen in kleine stappen, terug te draaien, met een effect op het object dat je meteen ziet. En wat dat mensen geeft: gebruikers krijgen vertrouwen en beheersing, omdat gebruikers zelf een handeling beginnen, zich de baas voelen, en kunnen voorspellen wat het systeem doet. De gulf of execution blijft smal, want je werkt op wat je ziet, en de gulf of evaluation ook, want je ziet de uitkomst meteen. **Directe manipulatie** is een stijl van interactie waarin je dingen op het scherm aanwijst, versleept of aantikt, in kleine stappen: je ziet elke uitkomst meteen, en je kunt elke stap ongedaan maken.
        """),
        mo.md(r"""
        **Uitbesteden.** Pattie Maes pleitte voor software-agents: een software-agent handelt namens iemand. Volgens Maes kent een software-agent de gewoontes, voorkeuren en interesses van de gebruiker. Agents kunnen zelfstandig doorwerken terwijl de gebruiker iets anders doet. En als de hoeveelheid werk of informatie te groot wordt, komt er volgens Maes een punt waarop iemand moet uitbesteden. Een voorbeeld was Kasbah, een stel agents dat namens gebruikers koopt en verkoopt, getest met 200 mensen. Je vertelt je agent dat je een tweedehands cd wilt verkopen, eerst voor 12 dollar, en voor minimaal 9 dollar, binnen twee maanden, en de agent onderhandelt voor je terwijl jij iets anders doet. Een **interface-agent** is een programma dat namens iemand werkt aan een taak die iemand uit handen geeft, zoals iets verkopen of letten op nieuws, vaak terwijl iemand iets anders doet, binnen doelen en grenzen die iemand zelf kiest.
        """),
        mo.md(r"""
        **Het debat.** In 1997 debatteerden Shneiderman en Maes over de twee stijlen, op twee conferenties over gebruikersinterfaces, IUI 97 en CHI 97. De inleiding van het debat vatte het zo samen: volgens Maes moet directe manipulatie plaatsmaken voor een vorm van uitbesteden, namelijk software-agents. Shneiderman wilde omgevingen waarin gebruikers het scherm begrijpen en zich de baas voelen. Over agents maakte Shneiderman zich zorgen: agents verkleinen de controle van gebruikers en ondermijnen de verantwoordelijkheid van gebruikers, en mensen willen het gevoel hebben het werk zelf te hebben gedaan, en niet een magische agent. Maes antwoordde dat de twee stijlen elkaar aanvullen, want een agent vervangt geen interface: de echte uitdaging is een goede interface tussen gebruiker en agent. Shneiderman wilde Maes een half punt geven: er zijn nu twee niveaus. Eén zin uit het debat noemt het doel van beide: gebruikers moeten taken aan agents kunnen overdragen, maar mogen nooit het gevoel krijgen dat de controle kwijt is.
        """),
        mo.md(r"""
        **Praten.** Chat, stem en gebaren beloven dat je een systeem kunt gebruiken zoals je met mensen praat of beweegt. Don Norman (2010) twijfelde aan het woord natuurlijk: de meeste gebaren zijn volgens Norman niet natuurlijk en ook niet makkelijk te leren of te onthouden. Zelfs hoofdschudden kan iets anders betekenen als culturen zich mengen. Een gebaar of een stem verbergt wat een menu laat zien. Bij een grafische interface is zichtbaarheid de belangrijkste ontwerpregel, en bij een systeem met alleen gebaren is het moeilijk om te ontdekken wat er allemaal kan. Gebaren zijn vluchtig: een gebaar laat geen spoor achter van de weg die de hand aflegde. Norman vroeg om feedback, duidelijke hints over wat er mogelijk is, en gidsen, en besloot: natuurlijke interfaces zijn niet natuurlijk, maar wel nuttig. Ewa Luger en Abigail Sellen (2016) interviewden 14 mensen die assistenten gebruikten waarmee je praat, zoals de assistenten die Apple, Microsoft, Amazon, Google en Facebook in de eigen software bouwden. De verwachtingen van de gebruikers sloten slecht aan bij hoe de systemen werkten, vooral over hoe intelligent de machine is, wat het systeem kan en welke doelen het systeem heeft. **Natuurlijke interactie** is een stijl van interactie waarin je een systeem gebruikt door te praten, gewone zinnen te typen of te bewegen, zoals je met mensen doet; het voelt makkelijk om te beginnen, maar het verbergt wat het systeem kan, en daardoor moeten mensen raden wat werkt.

        De afbeelding toont de drie stijlen naast elkaar, met verzonnen voorbeelden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Elke stijl heeft een keerzijde. Aanwijzen vraagt iets om aan te wijzen, en een schuifje helpt niet bij "elke foto van afgelopen zomer". Praten is makkelijk om mee te beginnen, terwijl de mogelijkheden verborgen blijven. Uitbesteden spaart tijd, maar iemand moet de agent vertrouwen, en zich toch de baas voelen.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **directe manipulatie** | die-REK-tuh mie-nie-puu-LAA-tsie | een stijl van interactie waarin je dingen op het scherm aanwijst, versleept of aantikt, in kleine stappen: je ziet elke uitkomst meteen, en je kunt elke stap ongedaan maken | — |
        | **interface-agent** | IN-tur-fees-EE-djunt | een programma dat namens iemand werkt aan een taak die iemand uit handen geeft, zoals iets verkopen of letten op nieuws, vaak terwijl iemand iets anders doet, binnen doelen en grenzen die iemand zelf kiest | `asking_price(start, step, floor, week)` |
        | **natuurlijke interactie** | na-TUUR-luk-uh in-ter-AK-sie | een stijl van interactie waarin je een systeem gebruikt door te praten, gewone zinnen te typen of te bewegen, zoals je met mensen doet; het voelt makkelijk om te beginnen, maar het verbergt wat het systeem kan, en daardoor moeten mensen raden wat werkt | `found(tries, commands)` |
        """),
        L.watch_out("De verkoopagent met de prijzen, de spraakassistent met 12 commando's, de huishoudens en de foto-app in deze les zijn verzonnen door de course. Het debat zegt niet hoe Kasbah een prijs verlaagde: de agent die stap voor stap omlaag gaat, is van de course zelf. Kasbah, het debat en de getallen uit de onderzoeken, zoals de 14 interviews, zijn echt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kies je een stijl van interactie voor een AI-functie:

    1. Kan iemand het ding waaraan iemand werkt zien en aanwijzen, zoals één foto of een lijst? Laat iemand er dan direct op werken: kleine stappen, een uitkomst die meteen zichtbaar is, en ongedaan maken.
    2. Gebruik praten voor vragen die moeilijk aan te wijzen zijn, zoals "elke foto van afgelopen zomer", en laat zien wat het systeem kan: voorbeelden, hints, en wat het systeem begreep.
    3. Besteed taken uit als de taken lang duren, terugkomen of bewaking vragen, zoals een cd verkopen in twee maanden, en laat iemand het doel en de grenzen kiezen, zoals een laagste prijs.
    4. Laat zien wat een agent deed en gaat doen, en laat iemand de agent stoppen of het werk overnemen.
    5. Combineer de stijlen: een agent heeft nog steeds een interface nodig waarin iemand ziet en verandert wat de agent doet.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een verzonnen agent verkoopt een cd in 8 weken, op de heel taaie manier die Maes voor Kasbah beschreef: de agent vraagt eerst 12, en gaat pas aan het eind naar de laagste prijs, 9. De loop geeft de prijs in elke week, van week 0 tot en met week 8. Voer de cel uit.
    """)
    return


@app.cell
def example_tough():
    start = 12
    floor = 9
    weeks = 8
    prices = []
    for week in range(weeks + 1):
        if week < weeks - 1:
            prices.append(start)
        else:
            prices.append(floor)
    print(prices)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De taaie agent vraagt 12 in week 0 tot en met 6, en 9 in de laatste twee weken. De gebruiker zei het één keer, en de agent deed de rest. In Oefening 1 schrijf je een rustigere agent die elke week één stap omlaag gaat, maar nooit onder de laagste prijs. In Oefening 2 tel je hoeveel commando's van een spraakassistent een huishouden vond door te praten: hoe zit het met een commando dat een huishouden twee keer zegt?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_asking_price():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een rustige verkoopagent

        Een verzonnen verkoopagent verlaagt de prijs stap voor stap. `asking_price(start, step, floor, week)` geeft de prijs die de agent vraagt in `week`: de agent begint bij `start`, gaat elke week één `step` omlaag, en vraagt nooit minder dan `floor`, de laagste prijs die de gebruiker koos. `price` bevat de prijs. Vervang de `...`.

        De check roept `asking_price(12, 0.5, 9, 2)` aan, en dat moet `11.0` geven. Daarna `asking_price(12, 0.5, 9, 4)`, dat `10.0` moet geven, en `asking_price(20, 2, 13, 3)`, dat `14` moet geven. Daarna meer gevallen, met de drie verzonnen spullen uit de afbeelding erbij.
        """),
        L.task("Geef de prijs in de week, nooit onder de bodem."),
    ])
    return


@app.cell(hide_code=True)
def exercise_asking_price():
    box_asking_price = L.code_box("asking_price", lines=4)
    box_asking_price
    return (box_asking_price,)


@app.cell(hide_code=True)
def check_asking_price(box_asking_price):
    result_asking_price = L.check("asking_price", box_asking_price.value)
    result_asking_price
    return (result_asking_price,)


@app.cell(hide_code=True)
def hints_asking_price():
    L.hints(
        "asking_price",
        [
            "`start` is de prijs in week 0, `step` hoeveel lager de prijs elke week wordt, en `week` het aantal weken tot nu toe. `floor` is de laagste prijs. `max(a, b)` geeft het grootste van twee getallen, zodat `price` nooit onder `floor` komt.",
            "Controleer met de hand met `asking_price(12, 0.5, 9, 8)`: 8 stappen van 0,5 brengen 12 omlaag naar 8, onder de bodem van 9. De check verwacht dus `9`.",
            "`    price = ___`",
        ],
        why="`max(floor, start - step * week)` haalt voor elke week één `step` van `start` af, en geeft het grootste van deze uitkomst en `floor`, zodat de prijs stopt bij de bodem. `min` geeft juist het kleinste van de twee: de bodem, of minder, al vanaf week 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_found():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat een huishouden vond

        Een verzonnen spraakassistent kent 12 commando's, en niets op de assistent laat zien welke. `found(tries, commands)` geeft het deel van de `commands` dat een huishouden vond door te proberen. `tries` bevat wat het huishouden zei, op volgorde, en `commands` de lijst met commando's van de assistent. De `for`-loop gaat langs elk ding dat het huishouden zei, `said`, en `used` verzamelt met `used.append(said)` elk commando dat het huishouden vond. De `return`-regel deelt `len(used)` door `len(commands)`. Vervang de `...` door de test.

        De check roept `found(["timer", "play jazz", "weather"], ["timer", "weather", "alarm", "news"])` aan, en dat moet `0.5` geven. Daarna `found(["news", "radio", "alarm", "lights", "timer"], ["timer", "weather", "alarm", "news"])`, dat `0.75` moet geven, en `found(["what can you do", "help"], ["timer", "weather", "alarm", "news"])`, dat `0.0` moet geven. Daarna meer gevallen, met de drie verzonnen huishoudens erbij.
        """),
        L.task("Tel elk commando dat het huishouden zei één keer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_found():
    box_found = L.code_box("found", lines=7)
    box_found
    return (box_found,)


@app.cell(hide_code=True)
def check_found(box_found):
    result_found = L.check("found", box_found.value)
    result_found
    return (result_found,)


@app.cell(hide_code=True)
def hints_found():
    L.hints(
        "found",
        [
            "`said` is één poging, `commands` de lijst met commando's, en `used` de gevonden commando's tot nu toe. Een test kan twee delen verbinden met `and`, en `in` en `not in` vragen of een waarde in een lijst staat.",
            "Controleer met de hand met `found([\"timer\", \"timer\", \"weather\"], [\"timer\", \"weather\", \"alarm\", \"news\"])`: het huishouden vond `\"timer\"` en `\"weather\"`, 2 van de 4 commando's, hoe vaak het huishouden `\"timer\"` ook zei. De check verwacht dus `0.5`.",
            "`        if ___:`",
        ],
        why="`said in commands and said not in used` is waar voor een commando dat het huishouden nog niet had gevonden. Alleen `said in commands` telt `\"timer\"` elke keer dat het huishouden het commando zegt, en geeft 0,75 voor `\"timer\"`, `\"timer\"`, `\"weather\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een foto bijsnijden

    Gebruik wat je las over de drie stijlen, en wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_crop():
    choice_which = L.choice(
        "which",
        question="Een verzonnen foto-app krijgt AI erbij. Een gebruiker wil één foto bijsnijden, precies tot de rand van een tafel. Welk ontwerp past het best?",
        options={
            "voice": "Een spraakcommando: \"snij bij tot de tafel\"",
            "right": "De foto met handvatten om te verslepen, de nieuwe rand meteen zichtbaar, en ongedaan maken",
            "agent": "Een agent die elke foto zelf bijsnijdt, op de achtergrond",
            "pixels": "Vier vakjes waarin de gebruiker de pixels van elke rand typt, want getallen zijn de meest exacte manier om te zeggen waar een rand komt",
        },
        correct="right",
        why={
            "right": "Goed: dit is directe manipulatie. De gebruiker werkt op de foto zelf: elke kleine stap is meteen te zien en ongedaan te maken. Waar helpen praten of een agent meer, zoals bij elke foto van afgelopen zomer?",
            "voice": "Woorden zijn makkelijk om mee te beginnen. Toch is de rand die de app bij \"de tafel\" kiest misschien niet de rand die de gebruiker wil, en een exacte rand is lastig bij te stellen met je stem. Hoe kan de gebruiker op de foto zelf werken?",
            "agent": "Een agent helpt bij lange of herhaalde taken, en dit is één foto met één exacte rand. Welke stijl laat de gebruiker elke stap zien?",
            "pixels": "Getallen zijn exact, alleen ziet de gebruiker de foto niet veranderen tijdens het typen, en moet de gebruiker de pixels raden. Welke stijl laat de uitkomst meteen zien?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) was de gulf of execution de afstand tussen wat iemand wil doen en de mogelijkheden die een systeem biedt. Hier zag je drie manieren om de afstand te overbruggen. Met directe manipulatie werk je op wat je ziet, en zie je de uitkomst meteen. Met een interface-agent kies je een doel en grenzen, zoals een bodem van 9 euro voor de cd, en je `asking_price` handelde voor je, week na week. Met natuurlijke interactie praat je, en blijven de mogelijkheden verborgen: volgens je `found` vond huishouden c 2 van de 12 commando's in 8 pogingen. In *Chat, copilot, agent: patronen voor generatieve AI* zie je hoe deze stijlen terugkomen in tools met generatieve AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_asking_price, result_found):
    L.wrap_up(result_asking_price, result_found, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
