# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-in-the-loop. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-in-the-loop", "nl")
    C = L.checks   # judged en position, de verzonnen agents en situaties, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [De ironieën van automatisering](/course/open/hai-ironies-of-automation?lang=nl) en [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_takeover():
    quick_takeover = L.choice(
        "quick-takeover",
        question="Een bestuurder leest een uur lang een boek terwijl de auto zelf over de snelweg rijdt. Dan stuurt de auto een overnameverzoek. Wat heeft de bestuurder het meest nodig?",
        options={
            "aware": "Niets extra, want een bestuurder die de hele tijd in de auto zat weet al wat er gebeurt",
            "right": "Tijd om te zien wat er gebeurt, en in welke modus de auto staat",
            "louder": "Een hardere waarschuwing, en dan is één seconde genoeg",
            "less": "Minder tijd dan een bestuurder die op de weg lette",
        },
        correct="right",
        why={
            "right": "Goed: na een uur lezen is de bestuurder out of the loop, en heeft de bestuurder tijd nodig om te zien wat er gebeurt voordat de bestuurder kan handelen; de bestuurders van Eriksson en Stanton deden er 1,9 tot 25,7 seconden over. In deze les kies je waar een mens rond een systeem staat, en kijk je hoeveel tijd elke plaats vraagt. Wat als een beslissing helemaal geen tijd laat?",
            "aware": "In de auto zitten is iets anders dan meedoen aan het rijden. Wat weet een bestuurder die leest over de weg? Zie [De ironieën van automatisering](/course/open/hai-ironies-of-automation?lang=nl).",
            "louder": "Een waarschuwing trekt de aandacht van de bestuurder, maar wat moet de bestuurder nog uitzoeken voordat de bestuurder kan handelen? Zie [De ironieën van automatisering](/course/open/hai-ironies-of-automation?lang=nl).",
            "less": "Bestuurders die lazen deden er langer over, met een grotere spreiding, dan bestuurders die op de weg letten. Hoe zou dat komen? Zie [De ironieën van automatisering](/course/open/hai-ironies-of-automation?lang=nl).",
        },
    )
    quick_takeover
    return (quick_takeover,)


@app.cell(hide_code=True)
def quick_check_count():
    quick_count = L.choice(
        "quick-count",
        question="Een bank laat een mens elke beslissing van een model over leningen controleren. Hoe kom je erachter of dit toezicht werkt?",
        options={
            "agree": "Tel hoe vaak de mens het eens is met het model, want vaak eens zijn betekent dat het model goed is",
            "right": "Tel hoeveel fouten van het model de mens vangt",
            "ask": "Vraag de mens of het werk goed gaat",
            "rule": "Kijk of de bank er een regel voor heeft",
        },
        correct="right",
        why={
            "right": "Goed: een mens kan het met elke beslissing eens zijn, ook met de fouten. Toezicht werkt alleen met tijd, informatie en de macht om nee te zeggen. In deze les tel je de tijd: wat gebeurt er als één mens veel systemen tegelijk moet controleren?",
            "agree": "Instemmen met alles betekent ook instemmen met de fouten van het model. Wat laat zien dat de mens de fouten vangt? Zie [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).",
            "ask": "Een mens kan het gevoel hebben dat het werk goed gaat en toch de fouten van het model missen. Wat kun je tellen? Zie [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).",
            "rule": "Een regel zegt dat een mens moet controleren, niet of de controles werken. Wat kun je tellen? Zie [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).",
        },
    )
    quick_count
    return (quick_count,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een AI-agent kan zelf e-mails sturen, facturen betalen en een database wijzigen. Wie controleert wat de agent doet? Vaak is het antwoord een mens in de loop. Een mens kan echter op verschillende plaatsen rond een systeem staan, en elke plaats vraagt iets anders van de mens. In [De ironieën van automatisering](/course/open/hai-ironies-of-automation?lang=nl) zag je dat een mens die alleen meekijkt het overzicht kwijtraakt, en tijd nodig heeft om het over te nemen. In [Een mens in de loop](/course/open/rai-human-oversight?lang=nl) zag je dat toezicht tijd, informatie en de macht om nee te zeggen nodig heeft. Hier kies je waar een mens bij elke beslissing staat, en tel je of de mens de tijd heeft om het werk te doen.

    **Een voorbeeld uit het dagelijks leven.** Een rij-instructeur kan op drie plaatsen staan. In de eerste lessen vraagt de leerling bij elke afslag toestemming, en zegt de instructeur ja of nee. Later rijdt de leerling, en kijkt de instructeur mee met een voet boven een tweede rempedaal. Na het examen rijdt de leerling alleen. Het tweede rempedaal helpt alleen als de instructeur het gevaar op tijd ziet om het pedaal in te trappen.
    """)
    return


@app.cell(hide_code=True)
def predict_override():
    guess_override = L.guess(
        "override",
        question="In een rapport uit 2012 citeert Human Rights Watch P. W. Singer (2010) over de C-RAM, een systeem dat zelf aanvliegende raketten en granaten neerschiet terwijl een mens meekijkt en kan ingrijpen. Hoeveel tijd heeft deze mens om een beslissing van het systeem terug te draaien? Antwoord voordat je verder leest.",
        options={
            "minute": "Ongeveer een minuut",
            "ten": "Ongeveer tien seconden",
            "right": "Ongeveer een halve seconde",
            "waits": "Zo lang als de mens nodig heeft, want het systeem wacht",
        },
        reveal="**Ongeveer een halve seconde.** Volgens Singer heeft de operator eigenlijk alleen een vetorecht, en moet de keuze om een beslissing van de robot terug te draaien binnen een halve seconde vallen, terwijl weinig mensen het oordeel van de machine durven aan te vechten, omdat dit oordeel beter lijkt. Een mens die meekijkt is er wel, maar heeft nauwelijks tijd om te oordelen, en nauwelijks reden om nee te zeggen.",
    )
    guess_override
    return (guess_override,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie plaatsen.** In een rapport uit 2012 deelde Human Rights Watch wapens die zelf doelen kiezen in naar de plaats van de mens. Een wapen met een mens in de loop handelt alleen op bevel van een mens. Een wapen met een mens erbij handelt onder toezicht van een operator die de handelingen van het wapen kan terugdraaien. Een wapen met een mens buiten de loop handelt zonder enige inbreng of tussenkomst van een mens. Dezelfde drie plaatsen passen bij elk AI-systeem dat beslissingen neemt. In de loop keurt een mens elke beslissing goed voordat de beslissing gevolgen heeft, zoals in [Een mens in de loop](/course/open/rai-human-oversight?lang=nl). Bij de middelste plaats handelt het systeem zelf en kijkt een mens mee: dat is **human-on-the-loop**, een opzet waarin een AI-systeem zelf handelt terwijl een mens meekijkt en kan ingrijpen of het kan stoppen. Buiten de loop handelt het systeem alleen.
        """),
        mo.md(r"""
        **Twee betekenissen van buiten de loop.** In [De ironieën van automatisering](/course/open/hai-ironies-of-automation?lang=nl) was een mens out of the loop als de mens het overzicht kwijt was over een taak die een systeem doet. Hier is buiten de loop een plaats in het ontwerp: niemand kijkt naar een beslissing voordat de beslissing gevolgen heeft. De twee komen samen: ook een mens die urenlang meekijkt en zelden hoeft in te grijpen raakt langzaam het overzicht kwijt.
        """),
        mo.md(r"""
        **Meekijken in naam.** Een mens die meekijkt moet een beslissing opmerken en stoppen voordat de beslissing gevolgen heeft. Over systemen die aanvliegende raketten afweren schrijft Human Rights Watch dat een mens daar hooguit binnen een paar seconden het plan van de computer kan goedkeuren of terugdraaien. In de conclusie voegt het rapport toe dat een mens misschien niet genoeg tijd heeft om de beslissing van een computer om te vuren terug te draaien, en dat één operator misschien geen goed toezicht kan houden op een zwerm van tientallen onbemande vliegtuigen. Wapens met een mens on the loop rekent het rapport tot de volledig autonome wapens als het toezicht zo beperkt is dat de wapens in feite zonder mens werken. Twee getallen beslissen het: de tijd voor elke beslissing, en het aantal beslissingen voor elke mens.
        """),
        mo.md(r"""
        **In de loop is niet genoeg.** Filippo Santoni de Sio en Jeroen van den Hoven (2018) schrijven dat alleen de aanwezigheid van een mens, of in de loop staan, geen voldoende voorwaarde is om de controle te hebben. Zoals je zag in [Een mens in de loop](/course/open/rai-human-oversight?lang=nl) heeft een mens tijd, informatie over het geval en de macht om nee te zeggen nodig, en controleer je dit door te tellen hoeveel fouten van het systeem de mens vangt. Een mens die met een paar seconden per beslissing de beslissingen van 40 agents moet goedkeuren staat alleen op papier in de loop.
        """),
        mo.md(r"""
        **Bewust kiezen.** Menselijk toezicht als ontwerpeis betekent dat je voor elk soort beslissing bewust een plaats kiest, en de mens dan geeft wat deze plaats vraagt. Een richtlijn van het Amerikaanse ministerie van Defensie (2023) zegt dat autonome en semi-autonome wapensystemen zo ontworpen worden dat commandanten en operators een passende mate van menselijk oordeel over het gebruik van geweld kunnen uitoefenen. De richtlijn noemt een uitzondering voor systemen onder toezicht van een operator, voor de verdediging ter plaatse tegen aanvallen waarbij elke seconde telt of waarbij heel veel tegelijk aankomt: daar is een mens on the loop een keuze, omdat een beslissing niet kan wachten tot een mens de beslissing beoordeelt. Wapens die zelf doelen kiezen, en de controle die mensen erover moeten houden, komen terug in een latere les.

        De afbeelding laat de drie plaatsen zien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In de loop gebeurt er niets voordat de mens goedkeurt. Bij de middelste plaats handelt het systeem, en kan de mens het alleen stoppen. Buiten de loop kijkt niemand mee.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **human-on-the-loop** | HJOE-mun-on-de-LOEP | een opzet waarin een AI-systeem zelf handelt terwijl een mens meekijkt en kan ingrijpen of het kan stoppen | `"on"` |
        """),
        L.watch_out("De agents, de 8 situaties en de seconden in de oefeningen zijn verzonnen door de course. De regel in `position` kijkt alleen naar tijd; een echte keuze weegt ook wat een fout kost, en of de fout terug te draaien is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te kiezen waar een mens staat:

    1. Maak een lijst van de beslissingen die het systeem neemt, met bij elke beslissing de tijd tot de beslissing gevolgen heeft.
    2. Schat hoe lang een mens nodig heeft om elke beslissing te beoordelen, en hoe lang om de beslissing op te merken en te stoppen.
    3. Kies in de loop als er tijd is om te beoordelen, on the loop als er alleen tijd is om te stoppen, en buiten de loop alleen bewust, met andere waarborgen, zoals grenzen die vooraf vastliggen.
    4. Tel de beslissingen per mens per uur: is er nog genoeg tijd voor elke beslissing?
    5. Geef de mens tijd, informatie en de macht om nee te zeggen, en tel hoeveel fouten van het systeem de mens vangt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een mens houdt 12 verzonnen agents in de gaten. Elke agent neemt 30 beslissingen per uur, en de mens heeft 20 seconden nodig om er één te beoordelen. `needed` is het aantal seconden beoordelen dat de beslissingen in een uur nodig hebben, en `3600 / needed` vergelijkt de 3600 seconden van een uur daarmee. Voer de cel uit.
    """)
    return


@app.cell
def example_judged():
    systems = 12
    needed = systems * 30 * 20
    print(needed)
    print(3600 / needed)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De beslissingen hebben 7200 seconden beoordelen per uur nodig, twee keer het uur: de mens kan de helft beoordelen, 0,5. In Oefening 1 maak je hier een functie van voor elk aantal systemen: wat moet de functie geven als de mens meer tijd heeft dan de beslissingen nodig hebben? In Oefening 2 kies je de plaats van een mens bij één beslissing.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_judged():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoeveel één mens kan beoordelen

        `judged(systems, events, seconds)` geeft het deel van de beslissingen dat één mens in een uur kan beoordelen. `systems` is het aantal systemen dat de mens in de gaten houdt, `events` het aantal beslissingen dat elk systeem per uur neemt, en `seconds` het aantal seconden dat de mens nodig heeft om één beslissing te beoordelen. `needed` bevat het aantal seconden beoordelen dat alle beslissingen in een uur nodig hebben. Het deel is hooguit 1: met meer tijd dan nodig beoordeelt de mens elke beslissing één keer. `min(a, b)` geeft de kleinste van `a` en `b`. Vervang de `...`.

        De check roept `judged(4, 30, 60)` aan, en dat moet `0.5` geven: de beslissingen hebben 7200 seconden nodig, twee keer het uur. Daarna `judged(2, 45, 50)`, dat `0.8` moet geven, en `judged(6, 50, 30)`, dat `0.4` moet geven. Daarna meer gevallen.
        """),
        L.task("Geef het deel van de beslissingen dat één mens kan beoordelen, hooguit 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_judged():
    box_judged = L.code_box("judged", lines=4)
    box_judged
    return (box_judged,)


@app.cell(hide_code=True)
def check_judged(box_judged):
    result_judged = L.check("judged", box_judged.value)
    result_judged
    return (result_judged,)


@app.cell(hide_code=True)
def hints_judged():
    L.hints(
        "judged",
        [
            "`needed` bevat de seconden die alle beslissingen nodig hebben, en een uur heeft 3600 seconden. Welke deling geeft het deel van de beslissingen dat in het uur past, en hoe houdt `min` dit deel op hooguit 1?",
            "Controleer met de hand met `judged(8, 30, 20)`: de beslissingen hebben 8 × 30 × 20 = 4800 seconden nodig, en 3600 daarvan passen in het uur. De check verwacht dus `0.75`.",
            "`    return ___`",
        ],
        why="`3600 / needed` geeft het deel van de beslissingen dat in het uur past, en `min(1, 3600 / needed)` houdt dit deel op 1 voor een mens met tijd over. `min(3600 / needed, 1)` geeft hetzelfde. Zonder `min` geeft `judged(1, 30, 20)` de waarde `6.0`: de mens heeft zes keer de tijd die nodig is, en beoordeelt toch elke beslissing één keer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_position():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. In, on of out

        `position(deadline, judge, stop)` geeft waar een mens bij één beslissing kan staan. `deadline` is het aantal seconden tot de beslissing gevolgen heeft, `judge` het aantal seconden dat een mens nodig heeft om de beslissing te beoordelen, en `stop` het aantal seconden om de beslissing op te merken en te stoppen. Met tijd om te beoordelen kan de mens in de loop staan, en de eerste `if` geeft `"in"`. Anders, met tijd om te stoppen, kan de mens on the loop staan: `"on"`. Een mens die precies `deadline` seconden nodig heeft is nog op tijd. Anders geeft `position` de tekst `"out"`. Vervang de `...`.

        De check roept `position(60, 120, 10)` aan, en dat moet `"on"` geven: een minuut is te kort om de wijziging te beoordelen, en lang genoeg om de wijziging te stoppen. Daarna `position(600, 120, 10)`, dat `"in"` moet geven, en `position(0.5, 3, 1.5)`, dat `"out"` moet geven, zoals bij een noodstop. Daarna de 8 situaties van de afbeelding, en meer gevallen.
        """),
        L.task("Geef de test of de tijd tot de beslissing genoeg is om de beslissing te stoppen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_position():
    box_position = L.code_box("position", lines=7)
    box_position
    return (box_position,)


@app.cell(hide_code=True)
def check_position(box_position):
    result_position = L.check("position", box_position.value)
    result_position
    return (result_position,)


@app.cell(hide_code=True)
def hints_position():
    L.hints(
        "position",
        [
            "`stop` bevat de seconden die een mens nodig heeft om de beslissing te stoppen, en `deadline` de seconden tot de beslissing gevolgen heeft. Welke vergelijking van de twee is `True` als de mens op tijd is, ook een mens die precies `deadline` seconden nodig heeft?",
            "Controleer met de hand met `position(5, 30, 5)`: 30 seconden om te beoordelen is te lang bij 5 seconden tot de gevolgen, en 5 seconden om te stoppen is net op tijd. De check verwacht dus `\"on\"`.",
            "`    if ___:`",
        ],
        why="`stop <= deadline` is `True` als de mens de beslissing kan stoppen voordat de beslissing gevolgen heeft, de tijd tot de gevolgen zelf meegeteld. `deadline >= stop` geeft hetzelfde. Met `<` telt een mens die precies `deadline` seconden nodig heeft als te laat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een plan voor een agent die facturen betaalt

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="Een bedrijf laat een AI-agent ongeveer 2000 facturen per uur betalen, van 20 cent tot vijftigduizend euro per factuur. Welk plan voor menselijk toezicht past het best?",
        options={
            "every": "Een mens keurt elke betaling goed voordat de betaling de deur uitgaat, zodat er nooit een betaling zonder controle van een mens uitgaat",
            "alone": "De agent betaalt zelf, want de agent maakt minder fouten dan mensen",
            "right": "In de loop voor grote betalingen, met tijd om te beoordelen, en on the loop voor kleine, met een logboek en een stopknop",
            "fast": "On the loop voor alle betalingen, met 2 seconden voor een mens om elke betaling te stoppen",
        },
        correct="right",
        why={
            "right": "Goed: een grote betaling kan wachten op een mens met tijd om de betaling te beoordelen, en een kleine gaat door terwijl een mens de betaling nog kan stoppen. Door te tellen hoeveel fouten van de agent de mens vangt, zie je of het werkt. Hoe groot is een grote betaling, voor jou?",
            "every": "In de afbeelding van Oefening 1 daalde het deel dat één mens kon beoordelen snel naarmate het aantal beslissingen groeide. Hoeveel seconden heeft één mens bij 2000 betalingen per uur voor elke betaling?",
            "alone": "Buiten de loop kijkt niemand naar een betaling voordat de betaling de deur uitgaat. Welke betalingen zou jij niet zonder blik laten uitgaan, en is er tijd om deze betalingen te bekijken?",
            "fast": "In de afbeelding van Oefening 2 heeft een mens die meekijkt tijd nodig om een beslissing op te merken en te stoppen. Zijn 2 seconden genoeg om één verkeerde betaling op te merken tussen 2000 per uur?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De ironieën van automatisering](/course/open/hai-ironies-of-automation?lang=nl) zag je dat een mens die alleen meekijkt het overzicht kwijtraakt, en tijd nodig heeft om het over te nemen. In [Een mens in de loop](/course/open/rai-human-oversight?lang=nl) zag je dat toezicht tijd, informatie en de macht om nee te zeggen nodig heeft. Hier zag je drie plaatsen voor een mens: in de loop, waar de mens elke beslissing goedkeurt; on the loop, waar de mens meekijkt en kan stoppen; en buiten de loop, waar het systeem alleen handelt. In Oefening 1 kon één mens elke beslissing van 6 agents beoordelen, en bij 40 nog 0,15; in Oefening 2 bepaalde de tijd tot een beslissing gevolgen heeft de plaats. Menselijk toezicht als ontwerpeis betekent dat je de plaats bewust kiest, en de mens geeft wat deze plaats vraagt. In *Wie neemt het initiatief? Mixed-initiative interaction* kunnen de mens en het systeem allebei een handeling beginnen, en kan het systeem kiezen om te handelen, te vragen of te wachten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_judged, result_position):
    L.wrap_up(result_judged, result_position, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
