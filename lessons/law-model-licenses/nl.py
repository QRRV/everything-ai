# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-model-licenses. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-model-licenses", "nl")
    C = L.checks   # allowed, open_source en open_washing, de vijf licenties, de vijf toepassingen en de zeven releases, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) en [Dictionaries](/course/open/py-dicts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_zarya():
    quick_zarya = L.choice(
        "quick-zarya",
        question="In 2023 keek het Amerikaanse Copyright Office opnieuw naar de registratie van *Zarya of the Dawn*, een strip met een tekst van de kunstenaar Kashtanova en beelden gemaakt met Midjourney. Wat bleef er geregistreerd?",
        options={
            "images": "De beelden, omdat de prompts gedetailleerd waren",
            "nothing": "Niets: de strip is met AI gemaakt",
            "right": "De tekst, en de selectie en ordening van tekst en beelden",
            "all": "De hele strip, tekst en beelden samen, omdat Kashtanova na afloop een mond en lippen aanpaste in Photoshop",
        },
        correct="right",
        why={
            "right": "Goed: de tekst en de selectie, coördinatie en ordening zijn menselijk auteurschap, en de beelden niet. Ook een model of een dataset kan beschermd zijn: wie beslist dan wat anderen ermee mogen doen?",
            "images": "Volgens het Office werken prompts meer als suggesties dan als opdrachten, hoe gedetailleerd ook. Wat bleef er dan over? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
            "nothing": "AI als hulpmiddel gebruiken staat een registratie niet in de weg; het gaat om wat een mens bijdroeg. Wat droeg Kashtanova bij? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
            "all": "Het Office vond de aanpassingen aan de mond en de lippen te klein om mee te tellen. Wat bleef er geregistreerd? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
        },
    )
    quick_zarya
    return (quick_zarya,)


@app.cell(hide_code=True)
def quick_check_in():
    quick_in = L.choice(
        "quick-in",
        question="Wat laat dit programma zien?\n\n```python\nterms = {\"commercial\": True, \"banned\": [\"medical advice\"]}\nprint(\"banned\" in terms, \"chat\" in terms[\"banned\"])\n```",
        options={
            "true": "`True True`",
            "right": "`True False`",
            "error": "Een foutmelding: `in` werkt niet op een dictionary, alleen op een lijst of een string",
            "values": "`False False`: `in` kijkt naar de waarden van een dictionary",
        },
        correct="right",
        why={
            "right": "Goed: `in` vraagt bij een dictionary of een key bestaat, en `\"banned\"` is een key; `in` vraagt bij een lijst of een waarde erin staat, en `\"chat\"` staat er niet in. In deze les is elke licentie zo'n dictionary: hoe vraag je of een licentie een doel verbiedt?",
            "true": "`terms[\"banned\"]` is de lijst `[\"medical advice\"]`. Staat `\"chat\"` in de lijst? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
            "error": "`in` werkt ook op een dictionary, en kijkt dan naar de keys. Is `\"banned\"` een key van `terms`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
            "values": "`in` kijkt bij een dictionary naar de keys, niet naar de waarden. Is `\"banned\"` een key van `terms`? Zie [Dictionaries](/course/open/py-dicts?lang=nl).",
        },
    )
    quick_in
    return (quick_in,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) zag je van wie is wat een AI maakt. Ook een model en de trainingsdata hebben eigenaren, en de eigenaren bepalen onder welke voorwaarden anderen het model of de data mogen gebruiken. Veel modellen kun je gratis downloaden, en de makers noemen de modellen open. De licentie zegt wat je ermee mag doen: sommige licenties staan bijna alles toe, sommige beperken heel grote bedrijven, en sommige verbieden toepassingen zoals medisch advies. In deze les controleer je of een licentie een toepassing toestaat, of een release voldoet aan de Open Source AI Definition, en welke releases zich open source noemen zonder aan de definitie te voldoen.

    **Een voorbeeld uit het dagelijks leven.** Met een huurauto mag je rijden, maar het contract kan verbieden om met de auto naar het buitenland te gaan of er een taxi van te maken. Een modellicentie werkt net zo: je krijgt de weights, met regels over wat je ermee mag doen.
    """)
    return


@app.cell(hide_code=True)
def predict_llama():
    guess_llama = L.guess(
        "llama",
        question="In juli 2024 bracht Meta Llama 3.1 uit. Iedereen mag de weights downloaden, gebruiken, aanpassen en er producten mee bouwen, ook om geld te verdienen. Alleen een bedrijf boven een bepaalde grootte moet eerst Meta vragen. Boven hoeveel maandelijks actieve gebruikers? Antwoord voordat je verder leest.",
        options={
            "one": "1 miljoen gebruikers",
            "hundred": "100 miljoen gebruikers",
            "right": "700 miljoen gebruikers",
            "none": "Geen grens: iedereen mag Llama 3.1 gebruiken, hoe groot het bedrijf ook is",
        },
        reveal="**700 miljoen gebruikers.** De Llama 3.1 Community License, met 23 juli 2024 als releasedatum, zegt dat een licentienemer met meer dan 700 miljoen maandelijks actieve gebruikers in de maand voor de releasedatum een licentie bij Meta moet aanvragen, en Meta mag de licentie geven of weigeren. Alle anderen mogen de weights gebruiken, aanpassen en delen. Wel moet een gedeeld model Built with Llama tonen en met Llama in de naam beginnen, en geldt het gebruiksbeleid van Meta, de Acceptable Use Policy, als deel van de licentie.",
    )
    guess_llama
    return (guess_llama,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat een licentie zegt.** Een licentie legt vast onder welke voorwaarden anderen een model of een dataset mogen gebruiken: wat je mag doen, en wat je in ruil moet doen. De maker kiest de licentie. Permissieve licenties, zoals MIT en Apache-2.0, staan bijna alles toe, ook om geld te verdienen, zolang je de licentietekst en de copyrightvermelding bewaart. OpenAI bracht op 5 augustus 2025 gpt-oss-120b en gpt-oss-20b uit als open-weight-modellen onder Apache-2.0, en Qwen3-0.6B-Base van Alibaba Cloud, het model dat deze course op je computer draait, valt ook onder Apache-2.0. Open weights betekent alleen dat iedereen de weights kan downloaden; het zegt niets over de voorwaarden, de code of de data. Ook data heeft eigen licenties: `data/README.md` noemt er een bij elk bestand van deze course. De course biedt verhalen uit TinyStories aan onder CDLA-Sharing-1.0, een licentie speciaal voor data: wie het bestand verder deelt, deelt het onder dezelfde voorwaarden. De eigen kleine GPT-modellen van de course vallen onder CC BY 4.0, en zijn getraind op Cosmopedia, onder Apache-2.0. De afbeelding toont vier soorten voorwaarden, stand op 2 december 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Llama: open weights met voorwaarden.** Llama 3.1 van Meta, uitgebracht op 23 juli 2024, komt met de Llama 3.1 Community License. Iedereen mag de weights gebruiken, aanpassen en delen, ook om geld te verdienen. Alleen een licentienemer met meer dan 700 miljoen maandelijks actieve gebruikers moet eerst een licentie bij Meta aanvragen. Een gedeeld afgeleid model toont Built with Llama, en de naam begint met Llama. De licentie omvat het gebruiksbeleid van Meta, de Acceptable Use Policy, en dat beleid verbiedt onder andere het ontwikkelen van wapens en militaire toepassingen. Meta gaf mensen en bedrijven in de EU bij Llama 3.2, op 25 september 2024, geen rechten om de multimodale modellen te gebruiken, behalve als gebruiker van een product met zo'n model.
        """),
        mo.md(r"""
        **RAIL: een lijst met verboden toepassingen.** RAIL staat voor Responsible AI License. De BigScience Open RAIL-M License van 18 augustus 2022 geeft een kosteloze licentie om het model te kopiëren, aan te passen en te delen, ook om geld te verdienen, en voegt in Attachment A een lijst toe van 13 toepassingen die niet mogen. Daaronder: medisch advies en het interpreteren van medische uitslagen, volledig automatische beslissingen die de rechten van een persoon schaden, en deepfakes van mensen zonder toestemming van de mensen zelf. Bij het delen van het model of een afgeleid model gaan dezelfde beperkingen mee, als afdwingbaar deel van de nieuwe voorwaarden. Volgens het RAIL-initiatief mag je het model hergebruiken en delen, zolang de beperkingen van het gebruik altijd blijven gelden, ook voor afgeleide modellen. De M staat voor Model.
        """),
        mo.md(r"""
        **De Open Source AI Definition.** Voor open source software bestaat al tientallen jaren een definitie. Op 28 oktober 2024 maakte het Open Source Initiative (OSI) op All Things Open 2024 in Raleigh de Open Source AI Definition 1.0 bekend. Een open source AI geeft vier vrijheden: gebruiken, bestuderen, aanpassen en delen, te beginnen met het systeem gebruiken voor elk doel, zonder om toestemming te vragen. Om een systeem aan te passen heb je drie delen nodig, elk onder voorwaarden die de OSI goedkeurt: data-informatie, genoeg over de trainingsdata om een vakkundig persoon een vrijwel gelijkwaardig systeem te laten bouwen; de volledige code om het systeem te trainen en te draaien; en de parameters, zoals de weights. De data zelf hoeft niet gedeeld te worden: voor data die niet gedeeld kan worden, is een beschrijving genoeg. De course leest de definitie zo: een licentie met verboden toepassingen of een grens voor grote bedrijven geeft niet de vrijheid om het systeem voor elk doel te gebruiken, en een model onder Llama 3.1 of OpenRAIL-M is geen open source AI, hoe open de weights ook zijn.
        """),
        mo.md(r"""
        **Open-washing.** In 2024 vergeleken Andreas Liesenfeld en Mark Dingemanse van de Radboud Universiteit in Nijmegen 45 modellen voor tekst en voor tekst-naar-beeld op openheid, in *Rethinking Open Source Generative AI: Open-Washing and the EU AI Act*, gepresenteerd op FAccT 2024 in Rio de Janeiro. De onderzoekers spreken van open-washing als een maker een model open noemt zonder te delen wat openheid vraagt: punten scoren met openheid, en ondertussen echte controle ontlopen. De AI-verordening maakt het woord belangrijk. Sinds 2 augustus 2025 vraagt artikel 53 van elke aanbieder van een AI-model voor algemene doeleinden onder andere technische documentatie en informatie voor de aanbieders die op het model voortbouwen, maar lid 2 schrapt deze twee plichten voor een model met een vrije open source licentie waarvan de parameters, de weights inbegrepen, openbaar zijn. De uitzondering geldt niet voor AI-modellen voor algemene doeleinden met systeemrisico's. De onderzoekers waarschuwden dat een wet zonder duidelijke definitie een prikkel geeft voor open-washing.
        """),
        mo.md(r"""
        **Licenties in Python.** `C.LICENSES` is een dictionary van de naam van een licentie naar de voorwaarden, zoals de course het vereenvoudigt: `"commercial"` zegt of een toepassing geld mag opleveren, en `"banned"` noemt de doelen die de licentie verbiedt, zoals `"medical advice"` (medisch advies). `C.LIMITS` is een dictionary van een licentie naar de grens voor maandelijks actieve gebruikers: `{"Llama-3.1": 700_000_000}`. `C.USES` bevat vijf toepassingen, bedacht door de course, elk een dictionary met `"purpose"` (het doel), `"commercial"` en `"users"` (het aantal gebruikers). `C.FREE` noemt de licenties met de vier vrijheden, `["MIT", "Apache-2.0"]`, en `C.PARTS` de delen die de definitie vraagt, `["weights", "code", "data info"]`. `C.RELEASES` bevat zeven releases, bedacht door de course, elk een dictionary met `"name"`, `"license"`, `"shares"`, de lijst met gedeelde delen, en `"says"`, hoe de maker de release noemt: `"open source"` of `"open weights"`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **modellicentie** | mo-DEL-lie-sen-sie | de voorwaarden waaronder de maker van een model anderen het model laat gebruiken, aanpassen en delen, zoals Apache-2.0 of de Llama 3.1 Community License | `C.LICENSES` |
        | **RAIL-licentie** | RAYL-lie-sen-sie | een Responsible AI License: vrij gebruiken en delen, met een lijst verboden toepassingen die meegaat naar elk afgeleid model | `"OpenRAIL-M"` |
        | **Open Source AI Definition** | OH-pun SORS AY-eye def-ih-NISH-un | de definitie van de OSI uit 2024: de vrijheden om een AI-systeem te gebruiken, te bestuderen, aan te passen en te delen, met de weights, de code en genoeg informatie over de data | `open_source(release)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen met de stand van 2 december 2026: licenties veranderen per versie, en Llama 3.2, Llama 3.3 en Llama 4 hebben elk eigen voorwaarden. Lees de licentie van de precieze versie die je gebruikt."),
        L.watch_out("De voorwaarden van de course zijn eenvoudiger dan de licenties. Een echte licentie heeft meer voorwaarden, zoals vermeldingen bewaren en wijzigingen noemen. De vrijstelling van de AI-verordening hangt van meer af dan de licentie. Wetten gelden bovenop elke licentie: een licentie die een toepassing toestaat, maakt de toepassing nog niet rechtmatig."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit wat je met een model mag doen, zoals de course het vereenvoudigt:

    1. Zoek de licentie van het model en van de data: op de model card, in een LICENSE-bestand, of in de README van een dataset.
    2. Kijk of je toepassing geld oplevert, en of de licentie dat toestaat.
    3. Kijk of er een grens voor grootte is, zoals de 700 miljoen maandelijks actieve gebruikers van Llama 3.1.
    4. Kijk naar de lijst met verboden toepassingen, in de licentie of in een gebruiksbeleid dat de licentie omvat.
    5. Kijk naar de definitie voordat je een model open source noemt: een licentie met de vier vrijheden, de weights, de code, en genoeg informatie over de data.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel laat de voorwaarden van OpenRAIL-M zien, de grens van Llama 3.1 naast de gebruikers van het reusachtige platform, de gezondheidsapp, en pico, de eerste release van de course. Voer de cel uit.
    """)
    return


@app.cell
def example_licenses():
    print(C.LICENSES["OpenRAIL-M"])
    print(C.LIMITS["Llama-3.1"], C.USES[2]["users"])
    print(C.USES[1])
    print(C.RELEASES[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    OpenRAIL-M `{'commercial': True, 'banned': ['medical advice', 'automated decisions']}` staat gebruik voor geld toe en verbiedt twee doelen. De grens van Llama 3.1 is `700000000`, en het reusachtige platform heeft `900000000` gebruikers: onder Llama 3.1 moet het platform dus eerst Meta vragen. De gezondheidsapp `{'purpose': 'medical advice', 'commercial': True, 'users': 40000}` levert geld op en heeft weinig gebruikers, maar het doel staat op de lijst van OpenRAIL-M. Pico `{'name': 'pico', 'license': 'Apache-2.0', 'shares': ['weights', 'code', 'data info'], 'says': 'open source'}` heeft een vrije licentie en deelt alle drie de delen. In Oefening 1 zegt `allowed` of een licentie een toepassing toestaat; in Oefening 2 zegt `open_source` of een release aan de definitie voldoet; in Oefening 3 geeft `open_washing` de releases die open source zeggen zonder aan de definitie te voldoen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_allowed():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Mag je dit model voor deze toepassing gebruiken?

        `allowed(name, use)` zegt of de licentie met de naam `name` de toepassing `use` toestaat, zoals de course het vereenvoudigt. In het vak geldt: `LICENSES` is gegeven en `LIMITS` is gegeven; beide zijn gelijk aan `C.LICENSES` en `C.LIMITS`. De functie zoekt de voorwaarden van de licentie op in `terms`. De functie geeft `False` als de toepassing geld oplevert en de licentie dat niet toestaat, en ook als de licentie een grens heeft en de toepassing meer gebruikers heeft. Vervang de `...` door een voorwaarde die `True` is als de lijst met verboden doelen van `terms` het doel van `use` niet bevat.

        De check roept `allowed("OpenRAIL-M", C.USES[1])` aan, en dat moet `False` geven. Daarna `allowed("OpenRAIL-M", C.USES[0])`, en dat moet `True` geven. Daarna `allowed("MIT", C.USES[0])`, en dat moet `True` geven. Daarna meer gevallen, onder andere met het reusachtige platform onder Llama 3.1, een wapenmaker en CC BY-NC.
        """),
        L.task("Laat `allowed` `False` geven als de licentie het doel van `use` verbiedt, en anders `True`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_allowed():
    box_allowed = L.code_box("allowed", lines=8)
    box_allowed
    return (box_allowed,)


@app.cell(hide_code=True)
def check_allowed(box_allowed):
    result_allowed = L.check("allowed", box_allowed.value)
    result_allowed
    return (result_allowed,)


@app.cell(hide_code=True)
def hints_allowed():
    L.hints(
        "allowed",
        [
            "`use` bewaart het doel onder de key `\"purpose\"`, en `terms` bewaart de lijst met verboden doelen onder de key `\"banned\"`. Met welke twee woorden vraag je of een waarde niet in een lijst staat?",
            "Controleer met de hand met `allowed(\"OpenRAIL-M\", C.USES[1])`: de gezondheidsapp levert geld op, OpenRAIL-M staat dat toe en heeft geen grens, en `\"medical advice\"` staat op de lijst met verboden doelen. De check verwacht dus `False`.",
            "`    return use[___] ___ in terms[___]`",
        ],
        why="`use[\"purpose\"] not in terms[\"banned\"]` is `True` als de licentie het doel van de toepassing niet verbiedt. De check laat eerst gevallen zien waarin medisch advies de enige verboden toepassing is, zodat een functie die overal medisch advies verbiedt pas bij de andere gevallen fout gaat, zoals bij `allowed(\"OpenRAIL-M\", C.USES[4])`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_open_source():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Is deze release open source AI?

        `open_source(release)` zegt of de release `release` voldoet aan de Open Source AI Definition, zoals de course het vereenvoudigt: een licentie in `FREE`, en elk deel van `PARTS` in wat de release deelt. In het vak geldt: `FREE` is gegeven en `PARTS` is gegeven; beide zijn gelijk aan `C.FREE` en `C.PARTS`. De functie geeft `False` terug als de licentie van `release` niet in `FREE` staat. Daarna loopt de functie elk `part` van `PARTS` door, en geeft `True` terug als er geen deel ontbreekt. Vervang de `...` door een voorwaarde die `True` is als `part` ontbreekt in de lijst met delen die `release` deelt.

        De check roept `open_source(C.RELEASES[0])` aan, en dat moet `True` geven. Daarna `open_source(C.RELEASES[1])`, en dat moet `False` geven. Daarna meer gevallen, onder andere met kite, nova, echo, en een release met de delen in een andere volgorde.
        """),
        L.task("Laat `open_source` `False` geven zodra de release een deel van `PARTS` niet deelt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open_source():
    box_open_source = L.code_box("open_source", lines=8)
    box_open_source
    return (box_open_source,)


@app.cell(hide_code=True)
def check_open_source(box_open_source):
    result_open_source = L.check("open_source", box_open_source.value)
    result_open_source
    return (result_open_source,)


@app.cell(hide_code=True)
def hints_open_source():
    L.hints(
        "open_source",
        [
            "`release` bewaart de lijst met gedeelde delen onder de key `\"shares\"`, en de `for` geeft je elk `part`. Met welke twee woorden vraag je of `part` in de lijst ontbreekt?",
            "Controleer met de hand met `C.RELEASES[1]`, bolt: de licentie, `\"Llama-3.1\"`, staat niet in `FREE`, en de functie stopt al voor de `for`. De check verwacht dus `False`.",
            "`        if part ___ in release[___]:`",
        ],
        why="`part not in release[\"shares\"]` is `True` zodra er een deel ontbreekt, en de functie stopt dan met `False`. De check laat eerst gevallen zien waarin de release pico of bolt is, zodat een functie die alleen naar de weights vraagt pas bij de andere gevallen fout gaat, zoals bij `open_source(C.RELEASES[3])`, kite.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_open_washing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wie zegt open source zonder aan de definitie te voldoen?

        `open_washing(releases)` geeft de namen van de releases van de lijst `releases` waarvan de maker `"open source"` zegt terwijl de release niet aan de definitie voldoet, in de volgorde van `releases`. In het vak geldt: `open_source` is gegeven, de oplossing van de course voor Oefening 2, en `FREE` is gegeven. De functie begint met een lege lijst `found` en loopt elke `release` van `releases` door; met `found.append` voegt de functie de naam toe aan `found`. Vervang de `...` door een voorwaarde die `True` is als de maker van `release` `"open source"` zegt en `open_source` voor de release `False` geeft.

        De check roept `open_washing(C.RELEASES[:4])` aan, en dat moet `["bolt", "mira"]` geven. Daarna `open_washing(C.RELEASES[3:5])`, en dat moet `["lumen"]` geven. Daarna meer gevallen, onder andere met alle zeven releases, alleen nova, een lege lijst, en een release zonder delen.
        """),
        L.task("Laat `open_washing` op volgorde de namen geven van de releases die `\"open source\"` zeggen en niet aan de definitie voldoen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open_washing():
    box_open_washing = L.code_box("open_washing", lines=7)
    box_open_washing
    return (box_open_washing,)


@app.cell(hide_code=True)
def check_open_washing(box_open_washing):
    result_open_washing = L.check("open_washing", box_open_washing.value)
    result_open_washing
    return (result_open_washing,)


@app.cell(hide_code=True)
def hints_open_washing():
    L.hints(
        "open_washing",
        [
            "`release` bewaart wat de maker zegt onder de key `\"says\"`, en `open_source` geeft `True` of `False` voor een release. Met welk woord verbind je twee voorwaarden die allebei moeten gelden, en welk woord maakt van `True` `False`?",
            "Controleer met de hand met `C.RELEASES[3:5]`: kite zegt `\"open weights\"`, en lumen zegt `\"open source\"` met een licentie die niet in `FREE` staat. De check verwacht dus `[\"lumen\"]`.",
            "`        if release[___] == \"open source\" and ___ open_source(___):`",
        ],
        why="`release[\"says\"] == \"open source\" and not open_source(release)` houdt elke release met de claim open source over als de release niet aan de definitie voldoet. De check laat eerst gevallen zien waarin elke release met open-washing een niet-vrije licentie heeft, zodat een functie die alleen naar de licentie vraagt pas bij de andere gevallen fout gaat, zoals bij `open_washing(C.RELEASES)`, met nova en echo.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een model voor een ziekenhuis

    Een ziekenhuis wil de vragen van patiënten beantwoorden met een model.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een ziekenhuis wil op de eigen servers een model draaien dat de medische vragen van patiënten beantwoordt. Het model is gedeeld onder OpenRAIL-M, met de weights en de code, en de maker noemt het model open source. Wat zeg je tegen het ziekenhuis?",
        options={
            "right": "OpenRAIL-M verbiedt medisch advies, en het model is geen open source AI",
            "weights": "Ga je gang: open weights mag je voor alles gebruiken",
            "money": "Het mag, zolang het ziekenhuis geen geld vraagt voor de antwoorden",
            "exempt": "Het mag, want de AI-verordening stelt open source modellen vrij van de plichten, wat de licentie ook zegt over medische toepassingen",
        },
        correct="right",
        why={
            "right": "Goed: Attachment A van OpenRAIL-M noemt medisch advies bij de toepassingen die niet mogen, en zonder data-informatie voldoet de release niet aan de Open Source AI Definition. Welke soort licentie zou de toepassing van het ziekenhuis toestaan?",
            "weights": "Open weights betekent dat iedereen de weights kan downloaden, niet dat elke toepassing mag. Wat verbiedt de licentie van dit model?",
            "money": "OpenRAIL-M staat gebruik voor geld toe; de beperkingen gaan over het doel. Welke doelen noemt de licentie?",
            "exempt": "Artikel 53, lid 2, van de AI-verordening schrapt twee plichten van een aanbieder; wat een licentie toestaat, verandert er niet door. Wat zegt OpenRAIL-M over medisch advies?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) bepaalde het auteursrecht van wie is wat een AI maakt; hier bepaalt een licentie wat anderen met een model en de data mogen doen. Met [Dictionaries](/course/open/py-dicts?lang=nl) werd elke licentie een dictionary met de voorwaarden. Met je `allowed` staan MIT en Apache-2.0 alle vijf de toepassingen toe. Llama 3.1 stuurt het reusachtige platform eerst naar Meta, OpenRAIL-M verbiedt medisch advies en automatische beslissingen, en CC BY-NC staat alleen het schoolproject toe. Met je `open_source` voldoet alleen pico aan de definitie. Met je `open_washing` zeggen vijf van de zeven releases open source zonder aan de definitie te voldoen. Daarbij hebben nova en echo een vrije licentie: een vrije licentie alleen maakt een release nog geen open source AI. In *De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening* zie je welke andere EU-regels gelden voor AI-producten en de data erachter.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_allowed, result_open_source, result_open_washing):
    L.wrap_up(result_allowed, result_open_source, result_open_washing, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
