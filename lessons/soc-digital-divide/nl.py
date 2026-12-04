# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-digital-divide. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-digital-divide", "nl")
    C = L.checks   # behind, speaker_share en reach, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Minderjarigen beschermen: rechtszaken, leeftijdscontroles en wetten voor AI companions](/course/open/soc-protecting-minors?lang=nl), en een vraag over [AI als hulpmiddel: toegankelijkheid](/course/open/hai-accessibility?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_through():
    quick_through = L.choice(
        "quick-through",
        question="In `through(people, limit)` bevat `people` drie minderjarigen met de schattingen `19.0`, `21.0` en `16.5`, en één volwassene met de schatting `24.0`. Wat geeft `through(people, 20)`?",
        options={
            "all": "`0.5`: twee van de vier mensen",
            "right": "`0.33`: één van de drie minderjarigen",
            "count": "`1`",
            "eighteen": "`0.67`, want de controle laat elke minderjarige met een schatting van 18 of meer door, en twee van de drie minderjarigen lijken minstens 18",
        },
        correct="right",
        why={
            "right": "Goed: van de drie minderjarigen ligt alleen de schatting `21.0` op of boven 20, en de volwassene telt niet mee. Wat zou `refused(people, 20)` geven voor de volwassene met de schatting `24.0`?",
            "all": "`0.5` telt iedereen op of boven 20, ook de volwassene. Naar welke mensen kijkt `through`? Zie [Minderjarigen beschermen: rechtszaken, leeftijdscontroles en wetten voor AI companions](/course/open/soc-protecting-minors?lang=nl).",
            "count": "`1` is het aantal minderjarigen erdoor, geen deel. Van hoeveel minderjarigen? Zie [Minderjarigen beschermen: rechtszaken, leeftijdscontroles en wetten voor AI companions](/course/open/soc-protecting-minors?lang=nl).",
            "eighteen": "De grens is hier 20, niet 18, en de minderjarige met de schatting `19.0` ligt eronder. Hoeveel minderjarigen liggen op of boven 20? Zie [Minderjarigen beschermen: rechtszaken, leeftijdscontroles en wetten voor AI companions](/course/open/soc-protecting-minors?lang=nl).",
        },
    )
    quick_through
    return (quick_through,)


@app.cell(hide_code=True)
def quick_check_contrast():
    quick_contrast = L.choice(
        "quick-contrast",
        question="Grijze tekst met een relatieve luminantie van `0.2` staat op wit, met een relatieve luminantie van `1`. Wat geeft `contrast(1, 0.2)`, en is dat genoeg voor gewone tekst volgens WCAG?",
        options={
            "plain": "`5`: genoeg",
            "flip": "`0.24`: niet genoeg",
            "right": "`4.2`: niet genoeg voor gewone tekst, met een grens van 4,5",
            "large": "`4.2`, en dat is genoeg, want WCAG vraagt 3 op 1 van elke tekst op een pagina, hoe groot de tekst ook is, net als bij grote tekst",
        },
        correct="right",
        why={
            "right": "Goed: `(1 + 0.05) / (0.2 + 0.05)` is `4.2`, onder de 4,5 op 1 voor gewone tekst. Zou hetzelfde grijs wel genoeg zijn voor grote tekst?",
            "plain": "`5` deelt `1` door `0.2` zonder de `0.05` van WCAG bij allebei. Wat krijg je met deze `0.05` erbij? Zie [AI als hulpmiddel: toegankelijkheid](/course/open/hai-accessibility?lang=nl).",
            "flip": "`0.24` deelt de donkerste luminantie door de lichtste. Welke van de twee hoort bovenaan? Zie [AI als hulpmiddel: toegankelijkheid](/course/open/hai-accessibility?lang=nl).",
            "large": "3 op 1 is de regel voor grote tekst; gewone tekst heeft 4,5 op 1 nodig. Haalt `4.2` dat? Zie [AI als hulpmiddel: toegankelijkheid](/course/open/hai-accessibility?lang=nl).",
        },
    )
    quick_contrast
    return (quick_contrast,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI als hulpmiddel: toegankelijkheid](/course/open/hai-accessibility?lang=nl) zag je dat AI mensen met een beperking kan helpen, met ondertiteling, beschrijvingen en voorlezen, en dat AI mensen kan buitensluiten als een systeem alleen van gewone spraak leert. In [Minderjarigen beschermen: rechtszaken, leeftijdscontroles en wetten voor AI companions](/course/open/soc-protecting-minors?lang=nl) zag je een groep waar producten geen rekening mee hielden, en regels waardoor bedrijven nu aan deze groep denken. Deze les stelt dezelfde vraag over de hele wereld: wie profiteert van AI, en wie valt erbuiten? Voor een chatbot moet je online zijn, de data en het apparaat kunnen betalen, en een taal spreken waarin het model goed is. Een kwart van de wereld is niet online, en de meeste van de duizenden talen hebben bijna geen digitale tekst om van te leren. Daarna meet je het zelf: in welke talen een model achterblijft, welk deel van de sprekers in de wereld een taal met veel digitale middelen spreekt, en hoe ver technologie in de klassen van talen moet reiken om de meeste mensen te bedienen.

    **Een voorbeeld uit het dagelijks leven.** Twee leerlingen krijgen hetzelfde huiswerk. De een vraagt een chatbot om hulp in het Engels, op een laptop thuis met snel internet. De ander heeft een telefoon met een kleine prepaidbundel en stelt de vraag in het Yoruba, de taal van thuis. Wie krijgt de betere hulp, en wat is er nodig om het verschil kleiner te maken?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_online = L.guess(
        "online",
        question="In 2025 telde ITU, het agentschap van de Verenigde Naties voor digitale technologie, wie het internet gebruikt. Welk deel van de mensen in de lage-inkomenslanden van de wereld gebruikte het internet? Antwoord voordat je verder leest.",
        options={
            "half": "Ongeveer de helft",
            "right": "Ongeveer een kwart",
            "most": "Ongeveer driekwart, net als in de wereld als geheel",
            "all": "Bijna iedereen: telefoons met internet zijn nu zo goedkoop dat bijna elke volwassene in elk land er een heeft",
        },
        reveal="**Ongeveer een kwart.** In Facts and Figures 2025 telt ITU 23% van de mensen in lage-inkomenslanden als online, tegen 94% in hoge-inkomenslanden en 74% voor de wereld als geheel. Hieronder zie je dat de kloof tussen talen net zo groot is, en wat beide kloven betekenen voor AI.",
    )
    guess_online
    return (guess_online,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De digitale kloof.** De **digitale kloof** is het verschil tussen mensen met goede toegang tot digitale technologie en de vaardigheden om de technologie te gebruiken, en mensen zonder. AI bouwt op deze kloof voort: een chatbot, ondertiteling of een vertaling helpt alleen iemand met internet, met geld om het te betalen en met de kennis om het te gebruiken. In 2025 gebruikten volgens ITU, het agentschap van de Verenigde Naties voor digitale technologie, ongeveer 6 miljard mensen het internet, 74% van de wereld, en 2,2 miljard mensen niet. In hoge-inkomenslanden is bijna iedereen online, met 94%, en in lage-inkomenslanden 23%. Ook binnen landen loopt de kloof: in steden is 85% online en op het platteland 58%, en bij mannen 77% tegen 71% bij vrouwen. De prijs is één reden: in ongeveer 60% van de lage- en middeninkomenslanden is mobiel internet voor veel mensen niet te betalen. Vaardigheden zijn een andere reden: volgens ITU hebben de meeste gebruikers basisvaardigheden, en groeien gevorderde vaardigheden langzamer.

        **De taalkloof.** Ook online werkt een model in sommige talen veel beter dan in andere: dat is de **taalkloof**. Modellen leren van tekst, en de meeste digitale tekst staat in een paar talen. In 2020 deelden Pratik Joshi en anderen 2485 talen in zes klassen in, naar de hoeveelheid digitale tekst en gelabelde data per taal, van klasse 0, *The Left-Behinds*, tot klasse 5, *The Winners*. Klasse 5 bevat 7 talen, zoals Engels, Spaans, Duits, Japans en Frans, met 2,5 miljard sprekers: volgens de auteurs lopen deze talen al jaren voorop. Klasse 4, met Nederlands, Russisch en Koreaans onder de 18 talen, heeft 1,6 miljard sprekers. Klasse 0 bevat 2191 talen, 88,17% van alle talen, zoals Dahalo en Warlpiri, met samen 1 miljard sprekers en bijna geen digitale tekst. Volgens de paper komt slechts een heel klein deel van de meer dan 7000 talen van de wereld voor in de snel groeiende taaltechnologie. Ook in modellen zie je de kloof. Anthropic laat op een pagina over meertalige ondersteuning, gelezen in december 2026, zien hoe de vier huidige modellen de vragen van Global-MMLU beantwoorden, de test MMLU in 42 talen, als percentage van de score in het Engels: het Spaans haalt 98,1% tot 99,8%, en het Yoruba, uit West-Afrika, 87,0% tot 98,5%, afhankelijk van het model. De pagina waarschuwt: vergelijk met de tabel talen binnen één model, en rangschik er geen modellen mee. En de tabel bevat 15 talen, van de meer dan 7000.

        **AI als toegang.** Dezelfde technologie kan de kloven ook kleiner maken. Voor de ongeveer 1 op de 6 mensen met een ernstige beperking openen ondertiteling, beschrijvingen van afbeeldingen en voorlezen deuren, zoals in [AI als hulpmiddel: toegankelijkheid](/course/open/hai-accessibility?lang=nl). Voor kleine talen bracht Meta in 2022 NLLB-200 uit, uit het project No Language Left Behind: één model voor vertalingen tussen 200 talen, open voor iedereen. Volgens Meta werkten minder dan 25 Afrikaanse talen in veelgebruikte vertaaltools, en NLLB-200 ondersteunt er 55. Meta meldt dat NLLB-200 gemiddeld 44 procent beter scoort dan de beste eerdere systemen voor vertaling. Zulke tools helpen alleen mensen met internet, en alleen zover sprekers van elke taal de tools controleren.

        **Wat het betekent.** De twee kloven kunnen zich opstapelen: iemand op het platteland van een lage-inkomensland is minder vaak online, en spreekt misschien een taal met weinig digitale tekst. Tellen wie er bediend wordt vraagt zorg: een deel van de talen en een deel van de sprekers vertellen een ander verhaal, en een score op een test uit het Engels zegt weinig over de vragen van mensen in de eigen taal. Een bedrijf hoort te laten zien hoe goed een model een taal spreekt, en het model te testen met sprekers van de taal.

        **Van onderzoek naar code.** `behind(scores, limit)` geeft de namen van de talen in `scores` met een score onder `limit`, als percentage van de score in het Engels. `speaker_share(classes, lowest)` geeft het deel van de sprekers met een taal in een klasse vanaf `lowest`. `reach(classes, share)` geeft de hoogste klasse waarbij de klassen vanaf deze klasse samen minstens een deel `share` van de sprekers hebben: hoe ver technologie moet reiken.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan voor elke klasse van Joshi en anderen het deel van alle talen en het deel van alle sprekers: klasse 5 heeft 0,28% van de talen en een derde van de sprekers, en klasse 0 heeft 88,17% van de talen en 13% van de sprekers. Daaronder wie het internet gebruikte in 2025, volgens ITU.

        **De gegevens in code.** `C.SCORES` bevat de scores van het kleinste model in de tabel van Anthropic, als paren van een taal en een percentage van de score in het Engels, zoals `["Yoruba", 87.0]`, met het Engels zelf op `100.0`. `C.CLASSES` bevat de zes klassen van tabel 1 van Joshi en anderen, elk als een lijst van de klasse, het aantal talen en het aantal sprekers in miljoenen, zoals `[5, 7, 2500]`. De paper rondt de aantallen sprekers af, en zo zijn de delen in je berekening ook afgerond. `C.behind`, `C.speaker_share` en `C.reach` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **digitale kloof** | dee-ghee-TAA-luh KLOHF | het verschil tussen mensen met goede toegang tot digitale technologie en de vaardigheden om de technologie te gebruiken, en mensen zonder; AI kan de kloof groter of kleiner maken | |
        | **taalkloof** | TAAL-klohf | het verschil tussen de paar talen waarin AI-modellen goed werken en de duizenden talen waarin modellen slecht of helemaal niet werken, vooral door de hoeveelheid digitale tekst per taal | `C.CLASSES` |
        """),
        L.watch_out("Een deel van de talen en een deel van de sprekers vertellen een ander verhaal: klasse 0 bevat 88% van de talen en 13% van de sprekers."),
        L.watch_out("Een score op een test uit het Engels meet deze test, niet de vragen van mensen; controleer een model met sprekers van de taal."),
        L.watch_out("Online zijn is niet genoeg: mensen moeten de data kunnen betalen en de tools kunnen gebruiken."),
        L.watch_out("De aantallen sprekers in tabel 1 zijn afgerond en de klassen komen uit 2020; de tabel van Anthropic bevat 15 talen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo vind je uit wie een model buitensluit:

        1. Maak een lijst van de talen van de mensen, met het aantal sprekers per taal.
        2. Zoek per taal uit hoe goed het model werkt, op een test en met sprekers van de taal.
        3. Markeer de talen onder een grens naar keuze, zoals 95% van de score in het Engels.
        4. Tel de sprekers van de talen op of boven de grens op, en deel door alle sprekers: het deel dat bediend wordt.
        5. Zoek uit wie helemaal niet online is, en waarom: de prijs, de vaardigheden, of geen netwerk.
        6. Werk samen met sprekers van de talen achteraan, om te testen, om data te maken, of om een mens bereikbaar te houden.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Welke talen blijven onder 95% van de score in het Engels, welk deel van de sprekers spreekt een taal van klasse 4 of 5, en hoe ver moet technologie reiken voor driekwart van de sprekers? De cel toont `C.behind` van `C.SCORES` bij `95`, `C.speaker_share` van `C.CLASSES` vanaf klasse `4`, afgerond op twee decimalen, en `C.reach` van `C.CLASSES` met een deel van `0.75`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.behind(C.SCORES, 95))
    print(round(C.speaker_share(C.CLASSES, 4), 2))
    print(C.reach(C.CLASSES, 0.75))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `['Swahili', 'Yoruba']`: onder 95% van de score in het Engels blijft het kleinste model achter in het Swahili en het Yoruba. `0.55`: de talen van de klassen 4 en 5, 25 van de 2485, hebben 0,55 van de sprekers. `1`: voor minstens driekwart van de sprekers moet technologie tot klasse 1 reiken, met 222 talen, en de 2191 talen van klasse 0 blijven dan nog over. In oefening 1 schrijf je `behind`, in oefening 2 `speaker_share`, en in oefening 3 `reach`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_behind():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke talen blijven achter?

        `behind(scores, limit)` geeft de namen van de talen in `scores` met een score onder `limit`. `scores` is een lijst paren, zoals `C.SCORES`, en elk paar bevat de naam van een taal en de score van een model in deze taal, als percentage van de score in het Engels. `names = [...]` moet de naam bevatten van elke taal met een score onder de grens. In een comprehension geeft `for name, score in scores` de twee waarden van elk paar een naam. Vervang de `...` door een comprehension met deze namen.

        De check roept `behind(C.SCORES, 95)` aan, en dat moet `["Swahili", "Yoruba"]` geven. Daarna `behind(C.SCORES, 90)`, dat `["Yoruba"]` moet geven. Daarna volgen meer gevallen, onder andere met andere grenzen, een score precies op de grens en een lege lijst, zoals `behind(C.SCORES, 97)`.
        """),
        L.task("Laat `names` de naam bevatten van elke taal in `scores` met een score onder `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_behind():
    box_behind = L.code_box("behind", lines=4)
    box_behind
    return (box_behind,)


@app.cell(hide_code=True)
def check_behind(box_behind):
    result_behind = L.check("behind", box_behind.value)
    result_behind
    return (result_behind,)


@app.cell(hide_code=True)
def hints_behind():
    L.hints(
        "behind",
        [
            "`names` moet één naam bevatten per taal onder de grens. Ga `scores` langs met `for name, score in scores`, zodat `name` de taal is en `score` de score. Welke van de twee vergelijk je met `limit`, en welke van de twee hou je over?",
            "Reken het na: in `behind(C.SCORES, 90)` ligt alleen het Yoruba, met `87.0`, onder 90, en zo moet het `[\"Yoruba\"]` geven. Een verborgen geval is `behind(C.SCORES, 97)`: Arabisch en Hindi met `96.6`, Bengaals, Swahili en Yoruba liggen onder 97, en Koreaans, met precies `97.0`, niet, en zo moet het vijf namen geven.",
            "`    names = [name for name, score in scores if ___]`",
        ],
        why="`name for name, score in scores if score < limit` houdt de naam over van elke taal met een score onder de grens; een score precies op de grens ligt er niet onder.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speaker_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welk deel van de sprekers?

        `speaker_share(classes, lowest)` geeft het deel van de sprekers met een taal in een klasse vanaf `lowest`. `classes` is een lijst zoals `C.CLASSES`, en elk item bevat een klasse, het aantal talen en het aantal sprekers. `total = sum(speakers for group, languages, speakers in classes)` telt de sprekers van alle klassen op: `for group, languages, speakers in classes` geeft de drie waarden van elk item een naam, en `sum` telt op wat links van `for` staat. Dit is een generator expression: een list comprehension zonder vierkante haken, waarvan de waarden meteen naar `sum` gaan. `served = ...` moet de sprekers optellen van de klassen met een klasse van minstens `lowest`, en `served / total` geeft het deel daarvan. Vervang de `...` door een `sum` zoals bij `total`, met een test na `if`.

        De check roept `speaker_share(C.CLASSES, 5)` aan, en dat moet ongeveer `0.3333` geven. Daarna `speaker_share([[0, 300, 40], [1, 20, 60]], 1)`, een verzonnen lijst, dat `0.6` moet geven. Daarna volgen meer gevallen, onder andere met lagere klassen, klassen in een andere volgorde en een klasse boven alle klassen in de lijst, zoals `speaker_share(C.CLASSES, 4)`.
        """),
        L.task("Laat `served` de sprekers optellen van elke klasse in `classes` met een klasse van minstens `lowest`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speaker_share():
    box_speaker_share = L.code_box("speaker_share", lines=5)
    box_speaker_share
    return (box_speaker_share,)


@app.cell(hide_code=True)
def check_speaker_share(box_speaker_share):
    result_speaker_share = L.check("speaker_share", box_speaker_share.value)
    result_speaker_share
    return (result_speaker_share,)


@app.cell(hide_code=True)
def hints_speaker_share():
    L.hints(
        "speaker_share",
        [
            "`served` moet de `speakers` optellen van de klassen vanaf `lowest`. Schrijf een `sum` zoals bij `total`: ga `classes` langs met `for group, languages, speakers in classes`, hou `speakers` over, en voeg een `if` toe met een vergelijking van `group` en `lowest`. Welke vergelijking houdt de klasse `lowest` zelf erbij?",
            "Reken het na: in `speaker_share([[0, 300, 40], [1, 20, 60]], 1)` is alleen klasse 1 minstens 1, met 60 van de 100 miljoen sprekers, en zo moet het `0.6` geven. Een verborgen geval is `speaker_share(C.CLASSES, 4)`: de klassen 4 en 5 hebben 1600 en 2500 miljoen sprekers, van de 7500 miljoen, en zo moet het ongeveer `0.5467` geven.",
            "`    served = sum(speakers for group, languages, speakers in classes if ___)`",
        ],
        why="`sum(speakers for group, languages, speakers in classes if group >= lowest)` telt de sprekers op van elke klasse vanaf `lowest`; met `>=` telt de klasse `lowest` zelf ook mee.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reach():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe ver omlaag?

        `reach(classes, share)` geeft de hoogste klasse waarbij de klassen vanaf deze klasse samen minstens een deel `share` van de sprekers hebben. `groups = sorted([group for group, languages, speakers in classes], reverse=True)` houdt de klasse van elk item over, gesorteerd van de hoogste naar de laagste, en `for group in groups` gaat de klassen langs. De functie geeft de eerste klasse terug met een geslaagde test na `if`; zonder geslaagde klasse geeft de functie `None`. Het vak kent de `speaker_share` van de course, en zo geeft `speaker_share(classes, group)` het deel van de sprekers in de klassen vanaf `group`. Vervang de `...` na `if` door een test of dat deel minstens `share` is.

        De check roept `reach(C.CLASSES, 0.5)` aan, en dat moet `4` geven. Daarna `reach(C.CLASSES, 0.75)`, dat `1` moet geven. Daarna volgen meer gevallen, onder andere met een deel dat geen enkele klasse haalt, klassen in een andere volgorde en een deel dat precies gehaald wordt, zoals `reach([[0, 100, 50], [1, 10, 50]], 0.5)`.
        """),
        L.task("Laat de test na `if` zeggen of het deel van de sprekers in de klassen vanaf `group` minstens `share` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reach():
    box_reach = L.code_box("reach", lines=7)
    box_reach
    return (box_reach,)


@app.cell(hide_code=True)
def check_reach(box_reach):
    result_reach = L.check("reach", box_reach.value)
    result_reach
    return (result_reach,)


@app.cell(hide_code=True)
def hints_reach():
    L.hints(
        "reach",
        [
            "De test moet zeggen of de klassen vanaf `group` genoeg sprekers hebben. Roep `speaker_share` aan met `classes` en `group` voor dat deel. Welke vergelijking met `share` zegt dat het deel minstens `share` is?",
            "Reken het na: met `C.CLASSES` geeft `speaker_share` ongeveer `0.33` vanaf klasse 5, `0.55` vanaf klasse 4 en `0.87` vanaf klasse 1. In `reach(C.CLASSES, 0.5)` heeft klasse 5 alleen te weinig sprekers, en vanaf klasse 4 is het deel minstens `0.5`, en zo moet het `4` geven. Een verborgen geval is `reach([[0, 100, 50], [1, 10, 50]], 0.5)`: vanaf klasse 1 is het deel precies `0.5`, en dat is minstens `0.5`, en zo moet het `1` geven.",
            "`        if ___ >= share:`",
        ],
        why="`speaker_share(classes, group) >= share` klopt bij de eerste klasse, van de hoogste naar de laagste, waarbij de klassen vanaf deze klasse samen minstens een deel `share` van de sprekers hebben; met `>=` telt een deel van precies `share` ook mee.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_test():
    mo.md(r"""
    ### Oefening 4. Een chatbot in het Yoruba

    Een openbare gezondheidsdienst wil de chatbot vragen laten beantwoorden in het Yoruba, naast het Engels. In de tabel van Anthropic halen de modellen 87,0% tot 98,5% van de score in het Engels bij de vragen van Global-MMLU in het Yoruba.
    """)
    return


@app.cell(hide_code=True)
def choice_test_cell():
    choice_test = L.choice(
        "test",
        question="Wat moet de dienst doen voordat de dienst op de chatbot in het Yoruba vertrouwt?",
        options={
            "score": "Niets meer: 98,5% van de Engelse score is dichtbij genoeg",
            "english": "Alleen in het Engels antwoorden",
            "right": "De chatbot testen met sprekers van het Yoruba op de vragen van echte mensen, en een weg naar een mens openhouden",
            "big": "Niets meer, want een model met zo'n score op een test in 42 talen is gecontroleerd voor elke taal en elk onderwerp, gezondheid inbegrepen, en zo voegt een eigen test weinig toe",
        },
        correct="right",
        why={
            "right": "Goed: een test met meerkeuzevragen zegt weinig over vragen over gezondheid in het Yoruba van alledag, en mensen zien wat een score mist. Wie zou er aan zo'n test kunnen meedoen?",
            "score": "98,5% is het beste van de vier modellen, op de vragen van een test. Zegt dat hoe goed de chatbot vragen over gezondheid in het Yoruba van alledag beantwoordt?",
            "english": "Dan vallen de mensen met Yoruba en weinig Engels erbuiten. Voor wie was de chatbot bedoeld?",
            "big": "Global-MMLU stelt de vragen van één test, en de tabel bevat 15 talen. Zitten daar de vragen bij van mensen aan een gezondheidsdienst?",
        },
    )
    choice_test
    return (choice_test,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI als hulpmiddel: toegankelijkheid](/course/open/hai-accessibility?lang=nl) zag je dat AI deuren kan openen voor mensen met een beperking, en mensen kan buitensluiten als een systeem niet bij deze mensen past. In [Minderjarigen beschermen: rechtszaken, leeftijdscontroles en wetten voor AI companions](/course/open/soc-protecting-minors?lang=nl) zag je regels voor een groep waar producten geen rekening mee hielden. Hier gaat dezelfde vraag over de hele wereld: een kwart is niet online, en modellen werken in een paar talen veel beter dan in de duizenden andere. Je `behind` liet Swahili en Yoruba onder 95% van de Engelse score zien, en vijf talen onder 97%. Je `speaker_share` liet zien dat de 7 talen van klasse 5 samen 0,33 van de sprekers hebben, en de klassen 4 en 5 samen 0,55. En je `reach` liet zien: voor driekwart van de sprekers moet technologie tot klasse 1 reiken, en voor negen op de tien tot klasse 0, met 2191 talen. Hierna volgt op de route van dit domein *Ghost work: de mensen achter de data*: de mensen achter het labelen van data, het beoordelen van antwoorden en het controleren van content voor AI, vaak ver weg van de plek waar de modellen draaien.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_test, result_behind, result_reach, result_speaker_share):
    L.wrap_up(result_behind, result_speaker_share, result_reach, choice_test)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
