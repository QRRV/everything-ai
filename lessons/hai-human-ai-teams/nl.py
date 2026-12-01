# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-human-ai-teams. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-human-ai-teams", "nl")
    C = L.checks   # team_answer and kind, the made-up mails, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl) en [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tone():
    quick_tone = L.choice(
        "quick-tone",
        question="Een AI-assistent beantwoordt je vraag over een datum op een rustige, zekere toon. Wat zegt deze toon over de vraag of het antwoord klopt?",
        options={
            "checked": "Dat de assistent de datum bij een bron naging",
            "right": "Weinig: een fout antwoord klinkt vaak net zo zeker",
            "memory": "Dat de datum in het geheugen zit",
            "likely": "Dat het antwoord klopt, want een language model schrijft alleen op een zekere toon als de feiten achter de woorden waar zijn",
        },
        correct="right",
        why={
            "right": "Goed: het model schrijft telkens een waarschijnlijk volgend woord, en waarschijnlijk is niet hetzelfde als waar. In deze les geeft een AI een getal mee over hoe zeker de AI is, en dat getal helpt pas als het iets betekent.",
            "checked": "Een chatassistent controleert niet uit zichzelf elk antwoord bij een bron, en de toon zegt daar niets over. Hoe klinkt een fout antwoord? Zie [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl).",
            "memory": "Het model houdt geen lijst met feiten bij om op te zoeken: het schrijft telkens een waarschijnlijk volgend woord. Hoe klinkt een fout antwoord? Zie [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl).",
            "likely": "Het model kiest waarschijnlijke woorden, een waarschijnlijk woord kan fout zijn, en de toon blijft gelijk. Hoe klinkt een fout antwoord? Zie [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl).",
        },
    )
    quick_tone
    return (quick_tone,)


@app.cell(hide_code=True)
def quick_check_threshold():
    quick_threshold = L.choice(
        "quick-threshold",
        question="Een spamfilter noemt een mail spam zodra de kans op spam 0,5 haalt. Je verhoogt dat naar 0,8. Wat gebeurt er meestal?",
        options={
            "right": "Recall daalt, precision stijgt",
            "both": "Allebei stijgen",
            "none": "Niets: dezelfde mails blijven spam",
            "more": "Recall stijgt, want een strenger filter kijkt beter naar elke mail en vindt zo meer van de spam",
        },
        correct="right",
        why={
            "right": "Goed: met een hogere grens noemt het filter minder mails spam, zodat het filter meer spam mist, en wat het filter wel spam noemt, is vaker echt spam. In deze les gebruikt een team ook een grens: op hoe zeker de AI is.",
            "both": "Een hogere grens ruilt het ene in voor het andere: het filter noemt minder mails spam. Welke van de twee daalt? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
            "none": "Mails met een kans tussen 0,5 en 0,8 heten niet langer spam. Wat doet dat met recall? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
            "more": "Een strenger filter noemt minder mails spam, niet meer, en vindt zo minder van de spam. Wat gebeurt er met precision? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
        },
    )
    quick_threshold
    return (quick_threshold,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een AI met 14 van de 20 gevallen goed, en een mens met 13 goed: samen zouden de twee beter moeten presteren dan elk alleen. Niet vanzelf. Een team van mens en AI kan slechter presteren dan de betere van de twee, en in veel experimenten gebeurde dat ook. In deze les simuleer je een team op 20 verzonnen mails: het team neemt het antwoord van de AI over als de AI zeker genoeg is, en anders het antwoord van de mens. Daarna zoek je de grenzen waarbij het team elk van beide alleen verslaat.

    **Een voorbeeld uit het dagelijks leven.** Een navigatie-app en een bestuurder met kennis van de stad: de app weet waar het druk is, en de bestuurder weet dat een weg vanochtend dicht ging. Samen verslaan de twee elk alleen pas als de bestuurder weet wanneer de app gelijk heeft, en wanneer niet.
    """)
    return


@app.cell(hide_code=True)
def predict_freestyle():
    guess_freestyle = L.guess(
        "freestyle",
        question="In 2005 hield een schaaksite een toernooi waarin iedereen mocht meedoen, met zoveel computers als gewenst: grootmeesters en schaaksupercomputers deden ook mee. Wie won? Antwoord voordat je verder leest.",
        options={
            "master": "Een grootmeester met een snelle computer",
            "machine": "De sterkste schaakcomputer alleen",
            "right": "Twee amateurs met drie gewone computers",
            "people": "Een team van grootmeesters zonder computers, want mensen keken nog verder vooruit dan elke machine",
        },
        reveal="**Twee amateurs met drie computers.** Steven Cramton en Zackary Stephen, met schaakratings van 1685 en 1398, ver onder een grootmeester, wonnen met drie computers tegelijk. In hetzelfde toernooi kon de supercomputer Hydra niet op tegen een sterke speler met een tamelijk zwakke laptop. Garry Kasparov, de oud-wereldkampioen, trok er een les uit: een zwakke mens met een machine en een beter proces was sterker dan een sterke computer alleen, en opvallender nog, sterker dan een sterke mens met een machine en een slechter proces. De manier van samenwerken kan meer uitmaken dan de kracht van de leden.",
    )
    guess_freestyle
    return (guess_freestyle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Symbiose.** In 1960 leende J. C. R. Licklider een woord uit de biologie. Een vijgenboom wordt bestoven door één soort insect, en dat insect kan niet eten zonder de boom. Zo'n nauw samenleven van twee heel verschillende organismen heet symbiose. Licklider hoopte op hetzelfde tussen mensen en computers: binnen niet al te veel jaren zouden menselijke hersenen en rekenmachines heel nauw gekoppeld zijn, elk met een eigen taak. Mensen zouden de doelen stellen, de hypothesen bedenken en de resultaten beoordelen, en computers zouden het routinewerk doen dat de weg vrijmaakt voor inzichten en beslissingen.

        **Versterken.** Twee jaar later schreef Douglas Engelbart over het versterken van het menselijk verstand: iemand beter in staat stellen om een ingewikkeld probleem aan te pakken, te begrijpen en op te lossen, sneller, beter, of überhaupt waar dat eerst onmogelijk leek. Het gaat Engelbart niet om losse slimme trucjes voor bepaalde situaties. Het hele systeem wordt beter: een mens met taal, gereedschap, methoden en training.

        **Een team aan het schaakbord.** In juni 1998 speelde Kasparov in León, Spanje, een tweekamp tegen Veselin Topalov, met voor elke speler een schaakprogramma erbij. De tweekamp eindigde in 3–3. Daarna kwam het toernooi van 2005, en schaken met een programma naast de speler heet vaak centaurschaak.

        **Een Nederlands programma.** In augustus 2019 kregen zes Nederlandse universiteiten ongeveer 19 miljoen euro van NWO voor een programma van tien jaar over hybride intelligentie, van 2020 tot 2029, met Frank van Harmelen als hoofdaanvrager: de VU en de UvA in Amsterdam, de TU Delft, en de universiteiten van Groningen, Leiden en Utrecht. Het Leidse nieuwsbericht over de beurs spreekt van een "symbiose tussen artificiële en menselijke intelligentie die onze menselijke intelligentie versterkt". De onderzoekers omschrijven het als een combinatie van menselijke en machine-intelligentie om het menselijk verstand te versterken in plaats van te vervangen. Daarin klinken de woorden van Engelbart door. Zo is **hybride intelligentie** het idee dat mensen en AI-systemen het best werken als team waarin elk toevoegt wat de ander mist, in plaats van dat AI mensen vervangt.

        **Waarom een team vaak tegenvalt.** Een team verslaat de leden niet vanzelf. In 2021 vroegen Bansal en anderen of uitleg kan helpen om tot complementaire prestaties te komen: een team dat vaker gelijk heeft dan de mens of de AI alleen. Onderzoekers noemen dit **complementariteit** van mens en AI: als een mens en een AI-systeem samen beter presteren dan elk van beide alleen, omdat de twee in verschillende dingen goed zijn of verschillende fouten maken. In 2024 bundelden Vaccaro, Almaatouq en Malone 106 experimenten uit 2020 tot 2023, en vonden dat teams van mens en AI het gemiddeld significant slechter deden dan de beste van mens of AI alleen. Wel versloegen de teams mensen alleen. Het team deed het vooral slechter bij taken met een keuze tussen een paar opties, zoals spam of niet. Het team won als mensen alleen beter waren dan de AI alleen, en deed het slechter als de AI alleen beter was. De verklaring van de auteurs: mensen met kennis van de taak kunnen ook beter inschatten wanneer het eigen oordeel te vertrouwen is. De auteurs spreken van synergie als een team beter presteert dan allebei de leden alleen, en van augmentatie als het team beter presteert dan de mens alleen.

        De afbeelding zet deze stappen op een lijn:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Boven de lijn: Licklider in 1960, de tweekamp in León in 1998 en het Nederlandse programma van 2019. Eronder: Engelbart in 1962, het toernooi van 2005 en het overzicht van 2024.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **complementariteit** | kom-plee-men-taa-rie-TEIT | als een mens en een AI-systeem samen beter presteren dan elk van beide alleen, omdat de twee in verschillende dingen goed zijn of verschillende fouten maken | `kind(team, ai, person)` |
        | **hybride intelligentie** | hie-BRIE-de in-tel-lie-GENS | het idee dat mensen en AI-systemen het best werken als team waarin elk toevoegt wat de ander mist, in plaats van dat AI mensen vervangt | `team_answer(ai, confidence, person, threshold)` |
        """),
        L.watch_out("De course verzon de 20 mails uit de oefeningen, de antwoorden van de AI en de mens, en hoe zeker de AI is. Dit verzonnen team heeft wat echte teams vaak missen: de AI en de mens hebben verschillende mails fout, en de zekerheid van de AI zegt wanneer de AI te vertrouwen is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo simuleer je een team van mens en AI op een reeks gevallen:

    1. Neem per geval het antwoord van de AI als de zekerheid minstens de grens haalt, en anders het antwoord van de mens.
    2. Tel de goede antwoorden van het team, van de AI alleen en van de mens alleen.
    3. Heeft het team meer goed dan allebei: synergie. Heeft het team alleen meer goed dan de mens: augmentatie.
    4. Probeer andere grenzen, en zoek het gebied waarin het team allebei verslaat.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De zekerheid van een AI bij vijf mails, in procenten: hoe zeker de AI van het antwoord is. De loop print voor elke zekerheid het getal zelf, of het getal minstens 80 is, en of het getal boven 80 ligt. Voer de cel uit.
    """)
    return


@app.cell
def example_confidences():
    confidences = [95, 60, 80, 55, 85]

    for confidence in confidences:
        print(confidence, confidence >= 80, confidence > 80)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De twee tests verschillen alleen bij 80: `>=` telt 80 zelf mee, en `>` niet. Met een grens van 80 neemt het team het antwoord van de AI bij 95, 80 en 85, en het antwoord van de mens bij 60 en 55. In oefening 1 schrijf je deze test voor elke grens. In oefening 2 schrijf je stap 3 van het recept.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_team():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welk antwoord telt?

        `team_answer(ai, confidence, person, threshold)` geeft het antwoord van het team op één mail. `ai` en `person` zijn de antwoorden van de AI en de mens: `"spam"` of `"ok"`. `confidence` is hoe zeker de AI is, in procenten, en `threshold` is de laagste zekerheid waarbij het team het antwoord van de AI overneemt. De `if` moet `True` zijn als de AI zeker genoeg is; dan geeft de functie `ai`, en anders `person`. Vervang de `...`.

        De check roept `team_answer("spam", 90, "ok", 80)` aan, wat `"spam"` moet geven. Daarna `team_answer("spam", 60, "ok", 80)`, wat `"ok"` moet geven, en `team_answer("ok", 75, "spam", 70)`, wat `"ok"` moet geven. Daarna gevallen precies op de grens.
        """),
        L.task("Neem het antwoord van de AI over als de AI zeker genoeg is, en anders het antwoord van de mens."),
    ])
    return


@app.cell(hide_code=True)
def exercise_team():
    box_team = L.code_box("team", lines=5)
    box_team
    return (box_team,)


@app.cell(hide_code=True)
def check_team(box_team):
    result_team = L.check("team", box_team.value)
    result_team
    return (result_team,)


@app.cell(hide_code=True)
def hints_team():
    L.hints(
        "team",
        [
            "`confidence` is hoe zeker de AI is, en `threshold` is de grens van het team. `>=` vraagt of de linkerwaarde minstens zo groot is als de rechter, en `>` of de linkerwaarde groter is.",
            "Reken met de hand na met `team_answer(\"spam\", 80, \"ok\", 80)`: de AI is precies zo zeker als de grens. Het recept zegt minstens, dus verwacht de check `\"spam\"`.",
            "`    if ___:`",
        ],
        why="`confidence >= threshold` is `True` vanaf de grens, de grens zelf meegeteld. Dan volgt het team de AI, en daaronder de mens.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_kind():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Synergie of augmentatie

        `kind(team, ai, person)` zegt wat een team bereikt. `team`, `ai` en `person` zijn hoeveel van de 20 mails het team, de AI alleen en de mens alleen goed hebben. De eerste `if` moet `True` zijn als het team meer goed heeft dan de AI, en meer dan de mens: dan geeft de functie `"synergy"`. Anders geeft de functie `"augmentation"` als het team alleen de mens verslaat, en `"neither"` als het team zelfs dat niet doet. Vervang de `...`.

        De check roept `kind(17, 14, 13)` aan, wat `"synergy"` moet geven. Daarna `kind(15, 16, 13)`, wat `"augmentation"` moet geven, en `kind(15, 13, 16)`, wat `"neither"` moet geven. Daarna gelijke standen.
        """),
        L.task("Noem het alleen synergie als het team allebei verslaat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_kind():
    box_kind = L.code_box("kind", lines=7)
    box_kind
    return (box_kind,)


@app.cell(hide_code=True)
def check_kind(box_kind):
    result_kind = L.check("kind", box_kind.value)
    result_kind
    return (result_kind,)


@app.cell(hide_code=True)
def hints_kind():
    L.hints(
        "kind",
        [
            "`team`, `ai` en `person` zijn getallen, zodat `>` de getallen vergelijkt. `and` verbindt twee tests: het geheel is alleen `True` als beide `True` zijn.",
            "Reken met de hand na met `kind(14, 14, 13)`: het team heeft evenveel goed als de AI, niet meer. Zo moet de eerste test `False` zijn, en verwacht de check `\"augmentation\"`.",
            "`    if ___:`",
        ],
        why="`team > ai and team > person` is alleen `True` als het team allebei verslaat, zodat gelijkspel met één van de twee geen synergie is. Zo bedoelen Vaccaro, Almaatouq en Malone synergie.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een zekerheid zonder betekenis

    Gebruik wat je weet over complementariteit.
    """)
    return


@app.cell(hide_code=True)
def choice_which_signal():
    choice_which = L.choice(
        "which",
        question="In oefening 1 nam het team het antwoord van de AI over vanaf een zekerheid van 80. Stel dat de zekerheid van de AI niets betekende: de AI zei even vaak 95 procent bij fouten als bij goede antwoorden. Wat zou er met het team gebeuren?",
        options={
            "same": "Niets: de AI heeft nog steeds 14 van de 20 goed",
            "better": "Het team doet het beter, want het volgt de AI vaker",
            "right": "Het team raakt de voorsprong kwijt: de keuze tussen de twee wordt een gok",
            "always": "Het team verslaat nog steeds allebei, want een team van twee leden met verschillende fouten verslaat elk lid alleen, waarop de keuze ook berust",
        },
        correct="right",
        why={
            "right": "Goed: een team wint alleen als het weet wie het wanneer moet vertrouwen. Bansal en anderen (2021) vonden dat uitleg van de AI daar niet bij hielp: mensen namen de aanbeveling van de AI vaker over, goed of fout. Wat zou je over een AI willen weten voordat je de antwoorden overneemt?",
            "same": "De AI alleen blijft op 14, maar het team neemt het antwoord over waar de AI zegt zeker te zijn, en dat zegt nu niets over goed of fout. Welke mails zou het team aan de AI overlaten?",
            "better": "De AI vaker volgen helpt alleen als de zekerheid naar de goede antwoorden wijst. Wat raakt het team kwijt zonder deze zekerheid?",
            "always": "Verschillende fouten zijn slechts de helft: het team moet ook per mail weten wie te volgen. Wat vertelt de zekerheid het team hier?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-tools gebruiken met open ogen](/course/open/start-using-ai-tools?lang=nl) klonk een assistent net zo zeker als het antwoord fout was; hier had een team een zekerheid met betekenis nodig. In [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl) ruilde een grens op de kans op spam recall in voor precision; hier besliste een grens op de zekerheid van de AI van wie het team het antwoord neemt. In *Samen sturen: co-creatie en shared control* werken een mens en een systeem tegelijk aan hetzelfde, en kijk je wie wie mag overrulen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_kind, result_team):
    L.wrap_up(result_team, result_kind, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
