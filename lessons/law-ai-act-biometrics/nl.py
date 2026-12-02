# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-biometrics. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-biometrics", "nl")
    C = L.checks   # emotion_ban, police_ban en verdict, de biometrische toepassingen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_chatbot():
    quick_chatbot = L.choice(
        "quick-chatbot",
        question="Een bank zet een chatvenster op de website dat vragen beantwoordt in de stijl van een mens. Wat vraagt artikel 50, lid 1, van de aanbieder van dit systeem?",
        options={
            "mark": "Alleen een markering voor machines in elk antwoord",
            "right": "Dat gebruikers horen dat het om een AI-systeem gaat",
            "nothing": "Niets: een chatvenster is duidelijk AI",
            "ban": "Dat het systeem het gesprek stopt zodra een klant naar een mens vraagt, want artikel 50 verbiedt chatbots voor vragen over geld",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 50, lid 1, laat een systeem dat bedoeld is om met mensen te praten, en niet duidelijk AI is, weten dat het AI is. Welke toepassingen van een camera die gezichten leest verbiedt de AI Act helemaal?",
            "mark": "Artikel 50, lid 2, gaat over een markering in content, zodat machines de herkomst kunnen nagaan, en de markering zegt mensen niets. Wat vraagt lid 1 van een systeem dat met mensen praat? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "nothing": "Een chatvenster dat antwoordt in de stijl van een mens is niet voor elke klant duidelijk AI. Wanneer laat lid 1 een systeem buiten? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "ban": "Artikel 50 verbiedt niets: het artikel vraagt dat mensen weten wanneer er AI aan het werk is. Wat vraagt lid 1 van een systeem dat met mensen praat? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
        },
    )
    quick_chatbot
    return (quick_chatbot,)


@app.cell(hide_code=True)
def quick_check_mood():
    quick_mood = L.choice(
        "quick-mood",
        question="Een winkel hangt bij de deur een camera die uit gezichten de stemming van voorbijgangers afleidt, om de reclame aan te passen. Welke plicht uit artikel 50 heeft de winkel, als gebruiksverantwoordelijke?",
        options={
            "deepfake": "De reclame als deepfake bekendmaken",
            "right": "De mensen voor de camera informeren over het systeem",
            "none": "Geen: alleen de aanbieder heeft plichten",
            "court": "Voor elke dag toestemming vragen aan een rechter, want elke camera die gezichten leest heeft volgens artikel 50 een bevel van de rechter nodig",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 50, lid 3, informeert de gebruiksverantwoordelijke van een systeem voor emotieherkenning de mensen die het systeem bekijkt. Zou dezelfde camera mogen in een kantoor, om de hele dag het personeel te volgen?",
            "deepfake": "Een deepfake is content die echt lijkt, en deze camera leest mensen in plaats van content te maken. Welk lid gaat over emotieherkenning? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "none": "Lid 3 en lid 4 gelden voor de gebruiksverantwoordelijke, dus voor wie het systeem gebruikt. Welk lid gaat over emotieherkenning? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "court": "Artikel 50 vraagt om informatie, niet om toestemming. Welk lid gaat over emotieherkenning? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
        },
    )
    quick_mood
    return (quick_mood,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Je gezicht, je vingerafdrukken, je stem en je manier van lopen blijven je hele leven van jou. Een uitgelekt wachtwoord kun je veranderen; een gezicht niet. Een camera met gezichtsherkenning kan één persoon uit een menigte van duizenden halen zonder dat iemand het merkt, en een systeem dat stemmingen uit gezichten afleidt kan elke werknemer of leerling de hele dag volgen. In [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) zag je dat mensen het moeten horen als zo'n systeem naar mensen kijkt. Sommige toepassingen gaan verder dan een melding kan oplossen, en de AI Act verbiedt zulke toepassingen helemaal. In deze les lees je de verboden uit artikel 5 over gezichten en lichamen, en schrijf je functies die zeggen of een biometrische toepassing verboden is, een hoog risico heeft of mag met minder regels.

    **Een voorbeeld uit het dagelijks leven.** Een telefoon ontgrendelen met je gezicht en herkend worden door een camera op een station gebruiken allebei een gezicht, maar zijn heel verschillend. De telefoon controleert één persoon, de eigenaar, en de eigenaar wil gecontroleerd worden. De camera vergelijkt elke voorbijganger met een lijst, en niemand vroeg om op de lijst te staan.
    """)
    return


@app.cell(hide_code=True)
def predict_station():
    guess_station = L.guess(
        "station",
        question="De politie van een stad wil live gezichtsherkenning gebruiken op de camera's van het centraal station, voor twee zoektochten: iedereen op een lijst van bekende winkeldieven, en een kind dat vanochtend is ontvoerd. Welke van de twee kan artikel 5 toestaan? Antwoord voordat je verder leest.",
        options={
            "both": "Allebei: de politie handhaaft de wet",
            "right": "Alleen het zoeken naar het kind, met toestemming",
            "shoplifters": "Alleen het zoeken naar de winkeldieven",
            "none": "Geen van beide, want live gezichtsherkenning in een openbare ruimte is voor iedereen verboden, ook voor de politie, zonder één uitzondering in de AI Act",
        },
        reveal="**Alleen het zoeken naar het kind, met toestemming.** Artikel 5, lid 1, punt h, verbiedt live identificatie van mensen in een openbare ruimte met het oog op de rechtshandhaving, tenzij het strikt noodzakelijk is voor een van drie doelen, en het gericht zoeken naar een slachtoffer van ontvoering is het eerste doel. Ook dan geeft een rechter of een onafhankelijke instantie toestemming, en moet het land het gebruik toestaan in een eigen wet. Winkeldieven pakken is geen van de drie doelen. In Oefening 2 schrijf je de functie voor dit verbod.",
    )
    guess_station
    return (guess_station,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie soorten gebruik.** Biometrische gegevens gaan over een lichaam of de manier waarop het lichaam beweegt, zoals een gezicht, een vingerafdruk, een stem of een manier van lopen. De AI Act onderscheidt drie soorten gebruik. Biometrische identificatie op afstand zoekt uit wie iemand is, op afstand en zonder dat de persoon meewerkt, door een gezicht te vergelijken met een database, zoals een camera die op straat de mensen van een lijst herkent. Verificatie is iets anders: verificatie bevestigt alleen dat iemand is wie diegene zegt te zijn, zoals bij het ontgrendelen van een telefoon of het openen van een kantoordeur. Biometrische categorisering deelt mensen op grond van het lichaam in groepen in, bijvoorbeeld naar leeftijd. En emotieherkenning leidt uit een gezicht of een stem af hoe mensen zich voelen. In de course bevat `C.USES` vijftien toepassingen, en de afbeelding toont de drie risiconiveaus waarin de wet de toepassingen indeelt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Vier verboden.** Artikel 5 verbiedt een paar praktijken helemaal, en vier daarvan gaan over gezichten en lichamen. Punt e verbiedt AI-systemen die databases voor gezichtsherkenning aanleggen of aanvullen door ongericht gezichtsafbeeldingen te scrapen van internet of van camerabeelden. Punt f verbiedt systemen om emoties van een persoon af te leiden op de werkplek en in onderwijsinstellingen, tenzij het systeem bedoeld is om medische of veiligheidsredenen. Punt g verbiedt biometrische categorisering van individuele mensen op grond van biometrische gegevens, om ras, politieke opvattingen, lidmaatschap van een vakbond, religieuze of levensbeschouwelijke overtuigingen, seksleven of seksuele geaardheid af te leiden. En punt h verbiedt het gebruik van systemen voor biometrische identificatie op afstand in real time in openbaar toegankelijke ruimten met het oog op de rechtshandhaving, met drie uitzonderingen. Deze verboden gelden sinds 2 februari 2025. In de course is een toepassing een dictionary met de keys `"name"`, `"kind"`, `"who"`, `"realtime"`, `"public"`, `"goal"`, `"sensitive"` en `"medical"`. In Oefening 1 volgt `emotion_ban(use)` punt f, en in Oefening 2 volgt `police_ban(use)` punt h.
        """),
        mo.md(r"""
        **De uitzonderingen voor de politie.** Punt h staat live identificatie in het openbaar alleen toe als het strikt noodzakelijk is voor een van drie doelen: het gericht zoeken naar bepaalde slachtoffers van ontvoering, mensenhandel of seksuele uitbuiting, en naar vermiste personen; een concrete, aanzienlijke en dreigende bedreiging van het leven of een terroristische aanslag voorkomen; en een verdachte van een zwaar misdrijf vinden, met een maximale straf van ten minste vier jaar. Ook dan mag de politie het systeem alleen gebruiken om de identiteit van de gezochte persoon te bevestigen, en elk gebruik heeft vooraf toestemming nodig van een rechter of van een onafhankelijke bestuurlijke instantie. Bij spoed mag het gebruik eerst beginnen, als de toestemming binnen 24 uur wordt gevraagd; bij een weigering stopt het gebruik meteen en worden de gegevens gewist. En niets hiervan mag zonder een wet van het land zelf: een lidstaat kan besluiten om het gebruik helemaal of gedeeltelijk toe te staan, en mag strengere regels maken. Identificatie achteraf, op opnamen, valt niet onder het verbod van punt h.
        """),
        mo.md(r"""
        **Hoog risico en minder regels.** Een toepassing zonder verbod uit artikel 5 kan toch een hoog risico hebben. Punt 1 van bijlage III noemt drie soorten biometrische systemen, voor zover het gebruik is toegestaan volgens het recht van de Unie of van het land: biometrische identificatie op afstand, behalve verificatie; biometrische categorisering op grond van gevoelige of beschermde eigenschappen; en emotieherkenning. Live identificatie door een winkel, identificatie achteraf door de politie, klanten sorteren op leeftijd en emotieherkenning buiten werk en school vallen daar allemaal onder, en de plichten voor systemen met een hoog risico gelden voor deze systemen vanaf 2 december 2027. Verificatie, zoals het ontgrendelen van een telefoon, heeft minder regels. Artikel 50, lid 3, komt daar nog bovenop: de gebruiksverantwoordelijke van een systeem voor emotieherkenning of biometrische categorisering informeert de mensen die het systeem bekijkt. In Oefening 3 zet `verdict(use)` elke toepassing in een van de drie risiconiveaus.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **biometrische identificatie op afstand** | bie-joo-MEE-trie-se ie-den-tie-fie-KAA-tsie op AF-stant | mensen op afstand identificeren zonder dat de mensen actief meewerken, meestal door gezichten op camerabeelden te vergelijken met een database; bij realtimegebruik gebeurt dat live, bij ander gebruik achteraf, op opnamen | `"identify"` |
        | **biometrische categorisering** | bie-joo-MEE-trie-se kaa-tee-goo-rie-ZEE-ring | mensen op grond van biometrische gegevens, zoals een gezicht of een stem, in groepen indelen, bijvoorbeeld naar leeftijd; de AI Act verbiedt dat als het systeem gevoelige eigenschappen afleidt, zoals ras, geloof of seksuele geaardheid | `"categorize"` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI, en de teksten zoals de teksten er op 2 december 2026 bij stonden. De keys van een toepassing zijn een vereenvoudiging: soms is een jurist nodig voor de vraag of een ruimte openbaar is of een reden medisch. De course laat de uitzonderingen van punt g weg, zoals het labelen van datasets die rechtmatig zijn verkregen, en ook de andere verboden van artikel 5, zoals het nieuwe verbod vanaf 2 december 2026 op systemen die zonder toestemming seksuele beelden van een echt persoon maken."),
        L.watch_out("Niet verboden door de AI Act betekent niet dat het mag. Een biometrische toepassing zonder verbod uit artikel 5 moet nog steeds de regels voor gegevensbescherming van de EU volgen. Artikel 5, lid 5, laat een land ook strengere regels voor de politie maken dan de wet zelf."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je het risiconiveau van een biometrische toepassing:

    1. Verzamelt het systeem ongericht gezichten van internet of van camerabeelden voor een database? Dan is het verboden.
    2. Leest het emoties op het werk of op school, zonder medische of veiligheidsreden? Dan is het verboden.
    3. Sorteert het mensen op grond van het lichaam om ras, geloof, seksleven of geaardheid af te leiden? Dan is het verboden.
    4. Is het live identificatie door de politie in een openbare ruimte, voor geen van de drie doelen? Dan is het verboden; voor een van de doelen zijn toestemming en een wet van het land nodig.
    5. Is het een andere vorm van identificatie, categorisering of emotieherkenning? Dan heeft het een hoog risico. Verificatie heeft minder regels.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.USES` bevat vijftien biometrische toepassingen, verzonnen door de course. Een toepassing is een dictionary: `"name"` bevat de naam; `"kind"` de soort, `"identify"` voor identificatie op afstand, `"verify"` voor verificatie, `"categorize"` voor mensen sorteren, `"emotion"` voor emotieherkenning en `"scrape"` voor gezichten verzamelen; `"who"` zegt wie het systeem gebruikt, zoals `"police"`, `"employer"` of `"school"`; `"realtime"` zegt of het systeem mensen live identificeert, en `"public"` of dat in een openbare ruimte gebeurt; `"goal"` bevat het doel van een zoektocht van de politie, `"victim"`, `"threat"` of `"suspect"`, of een lege string voor geen doel; `"sensitive"` zegt of het systeem een gevoelige eigenschap afleidt, en `"medical"` of er een medische of veiligheidsreden is. Voer de cel uit.
    """)
    return


@app.cell
def example_uses():
    _use = C.USES[12]
    print(_use)
    print(_use["who"] in ["employer", "school"], _use["kind"] != "identify")
    print(_use["medical"] or _use["sensitive"], not _use["medical"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het stressalarm voor piloten wordt gebruikt door een werkgever. `in` vraagt of een waarde in een lijst staat, en `"employer"` staat in `["employer", "school"]`, dus is het eerste antwoord `True`. `!=` vraagt of twee waarden verschillen: de soort is `"emotion"` en niet `"identify"`, dus is het tweede antwoord ook `True`. `or` geeft `True` als minstens één kant `True` is: het alarm heeft een veiligheidsreden, dus is het derde antwoord `True`. `not` maakt van `True` een `False`, dus is het laatste antwoord `False`. Op het werk en zonder medische of veiligheidsreden zou het alarm verboden zijn; met zo'n reden heeft het alarm een hoog risico. In Oefening 1 schrijf je `emotion_ban`, in Oefening 2 `police_ban`, en in Oefening 3 `verdict`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_emotion_ban():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Emoties op het werk en op school

        `emotion_ban(use)` geeft `True` als artikel 5, lid 1, punt f, de toepassing `use` verbiedt, en anders `False`. `use` is een dictionary zoals in `C.USES`, en de `if` geeft al `False` voor elke toepassing die geen emotieherkenning is. `areas` bevat de twee plekken van het verbod, werk en school; `use["who"]` zegt wie het systeem gebruikt, en `use["medical"]` of er een medische of veiligheidsreden is. Vervang de `...` door een expressie die `True` is als de toepassing op een van de twee plekken is en geen medische of veiligheidsreden heeft.

        De check roept `emotion_ban(C.USES[10])` aan, en dat moet `True` geven. Daarna `emotion_ban(C.USES[13])`, dat `False` moet geven, en `emotion_ban(C.USES[11])`, dat `True` moet geven. Daarna meer gevallen, met de vijftien toepassingen van `C.USES` en de zes soorten van `C.EMOTION_KINDS` erbij.
        """),
        L.task("Laat `emotion_ban` de waarde `True` geven voor emotieherkenning op het werk of op school zonder medische of veiligheidsreden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_emotion_ban():
    box_emotion_ban = L.code_box("emotion_ban", lines=6)
    box_emotion_ban
    return (box_emotion_ban,)


@app.cell(hide_code=True)
def check_emotion_ban(box_emotion_ban):
    result_emotion_ban = L.check("emotion_ban", box_emotion_ban.value)
    result_emotion_ban
    return (result_emotion_ban,)


@app.cell(hide_code=True)
def hints_emotion_ban():
    L.hints(
        "emotion_ban",
        [
            "`use[\"who\"]` bevat wie het systeem gebruikt, en `in` vraagt of dat in de lijst `areas` staat. `use[\"medical\"]` is `True` voor een toepassing met een medische of veiligheidsreden, en artikel 5, lid 1, punt f, laat zulke toepassingen buiten: welk woord verbindt de twee delen, en welk woord maakt van `True` een `False`?",
            "Controleer met de hand met `emotion_ban(C.USES[12])`, het stressalarm voor piloten: een werkgever gebruikt het alarm, maar het alarm waarschuwt als een piloot te gestrest is om te vliegen, en dat is een veiligheidsreden. De check verwacht dus `False`.",
            "`    return use[___] in ___ and not use[___]`",
        ],
        why="`use[\"who\"] in areas and not use[\"medical\"]` vraagt beide delen van artikel 5, lid 1, punt f: op het werk of op school, en zonder medische of veiligheidsreden. De check laat eerst gevallen zien waarin geen toepassing een medische of veiligheidsreden heeft, zodat het weglaten van `not use[\"medical\"]` alleen pas bij de andere gevallen fout gaat, zoals bij het stressalarm voor piloten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_police_ban():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Live identificatie door de politie

        `police_ban(use)` geeft `True` als artikel 5, lid 1, punt h, de toepassing `use` verbiedt, en anders `False`. De `if` geeft al `False` voor elke toepassing die geen identificatie door de politie is. `use["realtime"]` is `True` voor live identificatie, `use["public"]` voor een openbare ruimte, en `use["goal"]` bevat het doel van de zoektocht: een van de drie doelen van `goals`, of `""` voor geen doel. Vervang de `...` door een expressie die `True` is als de toepassing live is, in een openbare ruimte, en voor geen van de drie doelen.

        De check roept `police_ban(C.USES[1])` aan, en dat moet `True` geven. Daarna `police_ban(C.USES[2])`, dat `False` moet geven, en `police_ban(C.USES[6])`, dat `False` moet geven. Daarna meer gevallen, met de vijftien toepassingen van `C.USES` en de zestien soorten van `C.POLICE_KINDS` erbij.
        """),
        L.task("Laat `police_ban` de waarde `True` geven voor live identificatie in een openbare ruimte voor geen van de drie doelen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_police_ban():
    box_police_ban = L.code_box("police_ban", lines=6)
    box_police_ban
    return (box_police_ban,)


@app.cell(hide_code=True)
def check_police_ban(box_police_ban):
    result_police_ban = L.check("police_ban", box_police_ban.value)
    result_police_ban
    return (result_police_ban,)


@app.cell(hide_code=True)
def hints_police_ban():
    L.hints(
        "police_ban",
        [
            "`use[\"realtime\"]` is `True` voor live identificatie, en `use[\"public\"]` voor een openbare ruimte. `use[\"goal\"]` bevat het doel van de zoektocht, en `not in` vraagt of een waarde ontbreekt in de lijst `goals`: welk woord verbindt de drie delen?",
            "Controleer met de hand met `police_ban(C.USES[5])`, het terugkijken van video: de politie zoekt achteraf naar gezichten op opnamen van een rel, dus niet live. De check verwacht dus `False`.",
            "`    return use[___] and use[___] and use[___] not in ___`",
        ],
        why="`use[\"realtime\"] and use[\"public\"] and use[\"goal\"] not in goals` vraagt alle drie de delen van artikel 5, lid 1, punt h: live, in een openbare ruimte, en voor geen van de drie doelen. De check laat eerst gevallen zien waarin elke toepassing live en in een openbare ruimte is, zodat het weglaten van `use[\"realtime\"]` of `use[\"public\"]` alleen pas bij de andere gevallen fout gaat, zoals bij het terugkijken van video.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verdict():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Drie risiconiveaus

        `verdict(use)` geeft het risiconiveau van de toepassing `use`: `"forbidden"`, `"high"` of `"allowed"`. De eerste `if` bevat drie verboden: een gezichtenscraper, zodat `use["kind"]` gelijk is aan `"scrape"`, en de verboden van `emotion_ban` en `police_ban`. In het vak zijn deze twee de eigen functies van de course, zodat een foutje in Oefening 1 of 2 niet doorwerkt. De tweede `if` is het verbod op mensen sorteren op gevoelige eigenschappen, en de derde geeft elke overgebleven soort van `annex_iii` een hoog risico. Vervang de `...` door de voorwaarde van de eerste `if`: een van de drie verboden is genoeg.

        De check roept `verdict(C.USES[1])` aan, en dat moet `"forbidden"` geven. Daarna `verdict(C.USES[2])`, dat `"high"` moet geven, en `verdict(C.USES[0])`, dat `"allowed"` moet geven. Daarna meer gevallen, met alle vijftien toepassingen, de soorten van `C.EMOTION_KINDS` en `C.POLICE_KINDS`, en nog twee toepassingen erbij.
        """),
        L.task("Geef de eerste voorwaarde: een gezichtenscraper, of een verbod van `emotion_ban` of `police_ban`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_verdict():
    box_verdict = L.code_box("verdict", lines=10)
    box_verdict
    return (box_verdict,)


@app.cell(hide_code=True)
def check_verdict(box_verdict):
    result_verdict = L.check("verdict", box_verdict.value)
    result_verdict
    return (result_verdict,)


@app.cell(hide_code=True)
def hints_verdict():
    L.hints(
        "verdict",
        [
            "`use[\"kind\"]` bevat de soort toepassing, en `\"scrape\"` is de soort van een gezichtenscraper. `emotion_ban(use)` en `police_ban(use)` zijn de functies van de course uit Oefening 1 en 2: welk woord maakt een van de drie delen genoeg?",
            "Controleer met de hand met `verdict(C.USES[10])`, de stemmingsmeter van het callcenter: emotieherkenning door een werkgever, zonder medische of veiligheidsreden. De check verwacht dus `\"forbidden\"`.",
            "`    if use[___] == ___ or emotion_ban(___) or police_ban(___):`",
        ],
        why="`use[\"kind\"] == \"scrape\" or emotion_ban(use) or police_ban(use)` vraagt drie verboden uit artikel 5 tegelijk: punt e, f en h. De check laat eerst gevallen zien waarin geen toepassing gezichten scrapet of emoties herkent, zodat het weglaten van een van deze twee verboden alleen pas bij de andere gevallen fout gaat, zoals bij de gezichtenscraper en de stemmingsmeter van het callcenter.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een camera bij de deur

    Gebruik de afbeeldingen van je `emotion_ban`, `police_ban` en `verdict`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een supermarkt wil bij de deur een camera die live de gezichten herkent van mensen met een winkelverbod wegens diefstal, en het personeel waarschuwt. In welk risiconiveau van de AI Act valt dat?",
        options={
            "right": "Hoog risico: het verbod van punt h is voor de rechtshandhaving",
            "forbidden": "Verboden: live identificatie in een openbare ruimte",
            "allowed": "Toegestaan met minder regels: het is een soort verificatie",
            "emotion": "Verboden, want een camera die de gezichten van klanten bekijkt herkent emoties, en artikel 5 verbiedt dat in elke winkel",
        },
        correct="right",
        why={
            "right": "Goed: punt h van artikel 5 gaat over de rechtshandhaving, en identificatie op afstand staat in punt 1 van bijlage III. Laten de regels voor gegevensbescherming van de EU een winkel dit eigenlijk wel doen?",
            "forbidden": "Punt h verbiedt live identificatie in het openbaar met het oog op de rechtshandhaving, en een supermarkt is geen politie. Wat geeft je `verdict` voor de winkelcamera?",
            "allowed": "Verificatie controleert één persoon die gecontroleerd wil worden, zoals bij het ontgrendelen van een telefoon; deze camera vergelijkt elk gezicht bij de deur met een lijst. Wat geeft je `verdict` voor de winkelcamera?",
            "emotion": "De camera herkent wie iemand is, niet hoe iemand zich voelt, en het emotieverbod van punt f gaat over werk en school. Wat geeft je `verdict` voor de winkelcamera?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) zag je dat de gebruiksverantwoordelijke van een systeem voor emotieherkenning of biometrische categorisering de bekeken mensen informeert; hier zag je welke van deze toepassingen de wet helemaal verbiedt. Met je `emotion_ban` zijn twee van de zes soorten emotieherkenning verboden: op het werk en op school zonder medische of veiligheidsreden. Met je `police_ban` is één van de zestien soorten identificatie door de politie verboden, live in een openbare ruimte voor geen van de drie doelen, en hebben de andere vijftien een hoog risico. Met je `verdict` zijn vijf van de vijftien toepassingen verboden, hebben er acht een hoog risico en hebben er twee minder regels. In *Wie handhaaft de AI Act: boetes, klachten en uitleg* zie je wie dit allemaal controleert, en wat er gebeurt als iemand de regels breekt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_emotion_ban, result_police_ban, result_verdict):
    L.wrap_up(result_emotion_ban, result_police_ban, result_verdict, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
