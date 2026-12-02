# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-transparency. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-transparency", "nl")
    C = L.checks   # must_tell, notices en label, de systemen en de stukken content, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grader():
    quick_grader = L.choice(
        "quick-grader",
        question="Een universiteit gebruikt een AI-systeem dat tentamens nakijkt en het cijfer geeft; het systeem profileert niemand. Heeft het systeem volgens artikel 6 een hoog risico?",
        options={
            "no": "Nee: het profileert niemand, dus heeft het de uitweg",
            "right": "Ja: onderwijs staat in bijlage III, en nakijken stuurt de beslissing",
            "annex": "Alleen als het deel is van een product uit bijlage I",
            "member": "Nee, want elke universiteit beslist zelf welke eigen systemen een hoog risico hebben, en bijlage III geeft alleen voorbeelden om te volgen",
        },
        correct="right",
        why={
            "right": "Goed: punt 3 van bijlage III noemt systemen die leerresultaten beoordelen, en nakijken is geen van de vier kleine taken van artikel 6, lid 3. Hebben systemen zonder hoog risico eigenlijk wel plichten onder de AI Act?",
            "no": "Voor een uitweg is een van de vier kleine taken nodig, naast geen profilering, en nakijken stuurt de beslissing. Doet het systeem alleen een kleine taak? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "annex": "Bijlage I is een van de twee routes, en de andere route loopt via de toepassingen van bijlage III. Welk gebied van bijlage III gaat over scholen en universiteiten? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "member": "Bijlage III hoort bij de AI Act zelf, en is voor elke universiteit hetzelfde. Welk gebied van bijlage III gaat over scholen en universiteiten? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
        },
    )
    quick_grader
    return (quick_grader,)


@app.cell(hide_code=True)
def quick_check_polisher():
    quick_polisher = L.choice(
        "quick-polisher",
        question="Een systeem verbetert alleen de formulering van rapporten die docenten al af hebben, en profileert niemand. Wat zegt artikel 6 over het systeem?",
        options={
            "high": "Hoog risico: het wordt in het onderwijs gebruikt",
            "right": "Het heeft geen hoog risico, en de aanbieder legt vast waarom",
            "free": "Het heeft geen hoog risico, en niemand hoeft iets vast te leggen",
            "ban": "Het is verboden, want een systeem dat het werk van docenten verandert neemt een menselijke beslissing over, en artikel 5 verbiedt dat op scholen",
        },
        correct="right",
        why={
            "right": "Goed: het resultaat verbeteren van werk dat een mens al afrondde is punt b van artikel 6, lid 3, en volgens artikel 6, lid 4, legt de aanbieder de beoordeling vast. Gelden sommige plichten voor systemen die met mensen praten, wat het risico ook is?",
            "high": "Artikel 6, lid 3, geeft een systeem uit bijlage III dat alleen afgerond werk van een mens verbetert een uitweg. Welke van de vier kleine taken is dit? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "free": "Artikel 6, lid 4, vraagt een aanbieder met de uitweg om de beoordeling vast te leggen voordat het systeem op de markt komt. Wie legt de beoordeling vast? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "ban": "Artikel 5 verbiedt een paar toepassingen, en de formulering van een rapport verbeteren hoort daar niet bij. Welk lid van artikel 6 geeft een uitweg? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
        },
    )
    quick_polisher
    return (quick_polisher,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De meeste plichten van de AI Act gelden voor systemen met een hoog risico, zoals je zag in [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl). Artikel 50 is anders: het artikel geldt voor systemen met en zonder hoog risico, en vraagt één ding, namelijk dat mensen weten wanneer er AI aan het werk is. Een chatvenster dat antwoordt als een mens, een stem aan de telefoon, een video van een echt persoon met woorden die deze persoon nooit zei: elk van deze dingen kan mensen misleiden als mensen niet weten waar het vandaan komt. In deze les lees je artikel 50, en schrijf je functies die zeggen wanneer een systeem mensen moet informeren, welke plichten uit artikel 50 een systeem heeft, en welk label een stuk content krijgt.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een krant. Een advertentie die eruitziet als een artikel krijgt het woord "advertentie" erboven, zodat lezers weten wie er aan het woord is. Artikel 50 vraagt hetzelfde voor AI: een melding, een label of een markering, zodat mensen weten wat er aan de hand is.
    """)
    return


@app.cell(hide_code=True)
def predict_mayor():
    guess_mayor = L.guess(
        "mayor",
        question="Een marketingbureau maakt voor klanten twee dingen met een generator van beelden en video: een poster met een draak boven een kasteel, voor een game, en een realistische video van een echte burgemeester met woorden die de burgemeester nooit zei, voor een campagne. Welke van de twee moet het bureau volgens artikel 50, lid 4, als AI bekendmaken? Antwoord voordat je verder leest.",
        options={
            "both": "Allebei: een AI-systeem maakte beide dingen",
            "right": "Alleen de video van de burgemeester",
            "dragon": "Alleen de poster met de draak",
            "none": "Geen van beide, want de aanbieder van de generator markeert elke output al op een manier die voor machines leesbaar is, en zo'n markering telt als een melding aan mensen",
        },
        reveal="**Alleen de video van de burgemeester.** De video toont een echt persoon en zou ten onrechte voor echt doorgaan: een deepfake, en het bureau, de gebruiksverantwoordelijke van de generator, moet de video bekendmaken als gemaakt door AI, volgens artikel 50, lid 4. De draak lijkt op niets echts. Beide dingen dragen wel de markering van de aanbieder uit artikel 50, lid 2, voor machines: een markering voor machines en een melding voor mensen zijn twee verschillende plichten. In Oefening 3 schrijf je de functie die het label kiest.",
    )
    guess_mayor
    return (guess_mayor,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vier plichten.** Artikel 50 geeft vier plichten, twee voor de aanbieder van een systeem en twee voor de gebruiksverantwoordelijke. Volgens lid 1 zorgen aanbieders dat AI-systemen die bedoeld zijn om rechtstreeks met mensen te praten zo ontworpen zijn dat deze mensen horen dat het om een AI-systeem gaat, tenzij dat duidelijk is voor iemand die redelijk geïnformeerd, oplettend en omzichtig is. Zo'n melding is nodig bij een chatbot op de website van een winkel, als de chatbot antwoordt zoals een mens; bij een pratende draak in een fantasygame niet. Volgens lid 2 zorgt de aanbieder van een systeem dat synthetisch geluid, beeld, video of tekst maakt dat de output machineleesbaar gemarkeerd is en als kunstmatig gegenereerd of gemanipuleerd te herkennen is, bijvoorbeeld met een watermerk of met gegevens in het bestand. De markering is voor machines, zoals een programma dat nagaat waar een afbeelding vandaan komt. Een systeem dat alleen helpt bij standaardcorrecties of de invoer niet wezenlijk verandert heeft geen markering nodig, zoals een spellingcontrole. Volgens lid 3 informeert de gebruiksverantwoordelijke van een systeem voor emotieherkenning of biometrische categorisering de mensen die aan het systeem worden blootgesteld over de werking van het systeem. In de course is een systeem een dictionary met de keys `"name"`, `"talks"`, `"obvious"`, `"makes"`, `"edits"` en `"senses"`. In Oefening 1 volgt `must_tell(system)` lid 1, en in Oefening 2 geeft `notices(system)` de plichten uit lid 1 tot en met 3.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Deepfakes en nieuwsteksten.** Lid 4 gaat over content die een gebruiksverantwoordelijke publiceert. Een deepfake is een afbeelding, geluidsopname of video die lijkt op echte mensen, voorwerpen, plekken of gebeurtenissen en ten onrechte voor echt zou doorgaan, zoals overweging 134 van de wet het beschrijft; de gebruiksverantwoordelijke maakt bekend dat de content kunstmatig is gegenereerd of gemanipuleerd. De plicht is lichter bij een deepfake in een duidelijk artistiek, creatief, satirisch of fictief werk, of iets vergelijkbaars, zoals een satireprogramma of een rampenfilm: dan maakt de gebruiksverantwoordelijke alleen bekend dat zulke content er is, op een gepaste manier die de weergave of het genot van het werk niet hindert. Een tekst die met AI is gemaakt en gepubliceerd om het publiek te informeren over zaken van algemeen belang krijgt ook een melding, tenzij een mens de tekst nakeek en iemand de redactionele verantwoordelijkheid voor de publicatie draagt. Voor de lol thuis een deepfake maken geeft geen van deze plichten: volgens artikel 3, punt 4, maakt persoonlijk, niet-beroepsmatig gebruik iemand geen gebruiksverantwoordelijke. In de course is een stuk content een dictionary met de keys `"name"`, `"kind"`, `"real"`, `"art"`, `"public"` en `"reviewed"`, en in Oefening 3 geeft `label(item)` de waarde `"label"`, `"light"` of `"none"`.
        """),
        mo.md(r"""
        **Wanneer en hoe.** Volgens lid 5 komt de informatie duidelijk en herkenbaar, uiterlijk bij de eerste interactie of blootstelling, en volgt de informatie de regels voor toegankelijkheid, voor mensen met een handicap. Artikel 50 geldt vanaf 2 augustus 2026; door de Digital Omnibus kregen aanbieders van systemen die content maken en al voor 2 augustus 2026 op de markt waren tot 2 december 2026 voor de markering van lid 2. Een systeem kan tegelijk een hoog risico en deze plichten hebben: volgens lid 6 komt artikel 50 bovenop de regels voor systemen met een hoog risico, en bij een systeem voor emotieherkenning, dat in bijlage III staat, informeert de gebruiksverantwoordelijke ook de bekeken mensen. In juli 2026 publiceerde de Commissie richtsnoeren bij artikel 50, en lid 7 vraagt de Commissie om gedragscodes aan te moedigen voor het opsporen, markeren en labelen van content die met AI is gemaakt.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **transparantieverplichting** | trans-paa-RAN-sie-fer-PLICH-ting | een plicht uit artikel 50 van de AI Act om mensen te laten weten dat er AI aan het werk is: wie met een AI-systeem praat, moet dat te horen krijgen, synthetische content moet machineleesbaar gemarkeerd zijn en deepfakes moeten als deepfake bekendgemaakt worden | `notices(system)` |
        | **deepfake** | DIEP-feek | een afbeelding, video of geluidsopname die met AI is gemaakt of bewerkt, zodat een echt persoon, een echte plek of een echte gebeurtenis te zien of te horen is zoals het nooit was, en toch echt lijkt | `label(item)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI, en de teksten zoals de teksten er op 2 december 2026 bij stonden. De keys van een systeem en van een stuk content zijn een vereenvoudiging: soms is een jurist nodig voor de vraag of iets duidelijk AI is, echt lijkt of het publiek informeert, en de course laat de uitzonderingen voor de opsporing van strafbare feiten weg."),
        L.watch_out("Een markering voor machines zegt mensen zelf niets. Met de markering van lid 2 kan software nagaan waar content vandaan komt; de melding van lid 4 is voor de mensen die de content zien. Ook een deepfake uit een generator met een markering heeft de melding van de gebruiksverantwoordelijke nodig."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je de plichten uit artikel 50 voor een systeem of een stuk content:

    1. Praat het systeem met mensen, en is het niet duidelijk AI? Dan zorgt de aanbieder dat mensen horen dat het AI is.
    2. Maakt het tekst, beelden, geluid of video, en meer dan kleine correcties? Dan markeert de aanbieder de output voor machines.
    3. Herkent het emoties, of sorteert het mensen in groepen op basis van het lichaam? Dan informeert de gebruiksverantwoordelijke de bekeken mensen.
    4. Publiceert een gebruiksverantwoordelijke een afbeelding, geluid of video die echt lijkt? Dan maakt de gebruiksverantwoordelijke dat bekend, op een lichte manier bij een kunstwerk. Een tekst die het publiek informeert krijgt ook een melding, tenzij een redacteur de tekst nakeek en de verantwoordelijkheid draagt.
    5. Geef elke melding uiterlijk bij het eerste contact, duidelijk en toegankelijk.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SYSTEMS` bevat tien systemen en `C.ITEMS` elf stukken content, verzonnen door de course. Een systeem is een dictionary: `"name"` bevat de naam; `"talks"` zegt of het systeem met mensen praat, en `"obvious"` of het voor mensen duidelijk AI is; `"makes"` bevat de soort content die het systeem maakt, `"text"`, `"image"`, `"audio"` of `"video"`, of een lege string voor geen content; `"edits"` zegt of het systeem alleen helpt bij kleine correcties; en `"senses"` of het emoties of lichamen leest. Een stuk content is ook een dictionary: `"kind"` bevat de soort; `"real"` zegt of het stuk echt lijkt; `"art"` of het deel is van een kunstwerk; `"public"` of het een tekst voor het publiek is, over zaken van algemeen belang; en `"reviewed"` of een redacteur het stuk nakeek en de verantwoordelijkheid draagt. Voer de cel uit.
    """)
    return


@app.cell
def example_items():
    _item = C.ITEMS[8]
    print(_item)
    print(_item["kind"] in ["image", "audio", "video"], _item["kind"] != "text")
    print(_item["real"] and not _item["public"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het hoofdstuk uit een roman is een tekst. `in` vraagt of een waarde in een lijst staat: `"text"` staat niet in `["image", "audio", "video"]`, dus is het eerste antwoord `False`. `!=` vraagt of twee waarden verschillen: de soort is `"text"`, dus geeft `!=` ook `False`. `and` geeft alleen `True` als beide kanten `True` zijn, en `not` maakt van `False` een `True`: het hoofdstuk lijkt echt en is niet gepubliceerd om het publiek te informeren, dus is het laatste antwoord `True`. Echt lijken maakt nog geen deepfake: het eerste deel van artikel 50, lid 4, gaat over beelden, geluid en video. In Oefening 1 schrijf je `must_tell`, in Oefening 2 `notices`, en in Oefening 3 `label`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_must_tell():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Mensen laten weten dat het AI is

        `must_tell(system)` geeft `True` als artikel 50, lid 1, vraagt dat mensen horen dat het om een AI-systeem gaat, en anders `False`. `system` is een dictionary zoals in `C.SYSTEMS`: `system["talks"]` zegt of het systeem met mensen praat, en `system["obvious"]` of het voor mensen duidelijk AI is. Vervang de `...` door een expressie die `True` is als het systeem met mensen praat en niet duidelijk AI is.

        De check roept `must_tell(C.SYSTEMS[1])` aan, en dat moet `True` geven. Daarna `must_tell(C.SYSTEMS[7])`, dat `False` moet geven, en `must_tell(C.SYSTEMS[0])`, dat `True` moet geven. Daarna meer gevallen, met de tien systemen van `C.SYSTEMS` en vier soorten systemen erbij.
        """),
        L.task("Laat `must_tell` de waarde `True` geven voor een systeem dat met mensen praat en niet duidelijk AI is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_must_tell():
    box_must_tell = L.code_box("must_tell", lines=3)
    box_must_tell
    return (box_must_tell,)


@app.cell(hide_code=True)
def check_must_tell(box_must_tell):
    result_must_tell = L.check("must_tell", box_must_tell.value)
    result_must_tell
    return (result_must_tell,)


@app.cell(hide_code=True)
def hints_must_tell():
    L.hints(
        "must_tell",
        [
            "`system[\"talks\"]` is `True` voor een systeem dat met mensen praat, en `system[\"obvious\"]` is `True` als het systeem voor mensen duidelijk AI is. Artikel 50, lid 1, vraagt de melding bij een systeem dat met mensen praat, tenzij het duidelijk AI is: welk woord verbindt de twee delen, en welk woord maakt van `True` een `False`?",
            "Controleer met de hand met `must_tell(C.SYSTEMS[2])`, de beeldgenerator: mensen praten met de generator via een prompt, en in een app voor AI-beelden is de generator duidelijk AI. De check verwacht dus `False`.",
            "`    return system[___] and not system[___]`",
        ],
        why="`system[\"talks\"] and not system[\"obvious\"]` vraagt beide delen van artikel 50, lid 1: met mensen praten, en niet duidelijk AI zijn. De check laat eerst gevallen zien waarin geen systeem praat terwijl het duidelijk AI is, zodat het weglaten van `not system[\"obvious\"]` alleen pas bij de andere gevallen fout gaat, zoals bij de beeldgenerator.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_notices():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De plichten van een systeem

        `notices(system)` geeft de lijst met de plichten uit artikel 50, lid 1 tot en met 3, voor het systeem `system`, in de volgorde van het artikel: `"tell"`, `"mark"` en `"inform"`. De functie begint met een lege lijst, `found`, en `found.append("tell")` zet een plicht achteraan. De eerste `if` vraagt het aan de eigen `must_tell` van de course, zodat een foutje in Oefening 1 niet doorwerkt, en de laatste `if` vraagt naar `system["senses"]`, voor een systeem voor emotieherkenning of biometrische categorisering. De middelste `if` is lid 2: het systeem maakt content, dus is `system["makes"]` niet de lege string `""`, en het doet meer dan kleine correcties, dus is `system["edits"]` gelijk aan `False`. Vervang de `...` door deze voorwaarde.

        De check roept `notices(C.SYSTEMS[0])` aan, en dat moet `["tell", "mark"]` geven. Daarna `notices(C.SYSTEMS[5])`, dat `["inform"]` moet geven, en `notices(C.SYSTEMS[2])`, dat `["mark"]` moet geven. Daarna meer gevallen, met alle tien systemen erbij.
        """),
        L.task("Voeg `\"mark\"` toe als het systeem content maakt en meer doet dan kleine correcties."),
    ])
    return


@app.cell(hide_code=True)
def exercise_notices():
    box_notices = L.code_box("notices", lines=10)
    box_notices
    return (box_notices,)


@app.cell(hide_code=True)
def check_notices(box_notices):
    result_notices = L.check("notices", box_notices.value)
    result_notices
    return (result_notices,)


@app.cell(hide_code=True)
def hints_notices():
    L.hints(
        "notices",
        [
            "`system[\"makes\"]` bevat de soort content die het systeem maakt, of een lege string voor geen content, en `!=` vraagt of twee waarden verschillen. `system[\"edits\"]` is `True` voor een systeem dat alleen helpt bij kleine correcties, en artikel 50, lid 2, laat zulke systemen buiten: welk woord maakt van `True` een `False`, en welk woord verbindt de twee delen?",
            "Controleer met de hand met `notices(C.SYSTEMS[3])`, de spellingcontrole: het systeem praat met niemand en leest geen emoties, en het maakt tekst, in de vorm van kleine verbeteringen in een brief. De check verwacht dus `[]`.",
            "`    if system[___] != ___ and not system[___]:`",
        ],
        why="`system[\"makes\"] != \"\" and not system[\"edits\"]` vraagt beide delen van artikel 50, lid 2: het systeem maakt content, en doet meer dan standaardcorrecties. De check laat eerst gevallen zien waarin geen systeem alleen helpt bij kleine correcties, zodat het weglaten van `not system[\"edits\"]` alleen pas bij de andere gevallen fout gaat, zoals bij de spellingcontrole.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_label():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een label voor content

        `label(item)` zegt wat een gebruiksverantwoordelijke met het stuk content `item` doet volgens artikel 50, lid 4: `"label"` voor een melding, `"light"` voor een melding op een lichte manier die een kunstwerk niet hindert, en `"none"` voor niets. `item` is een dictionary zoals in `C.ITEMS`. De eerste `if` is de deepfake: `item["kind"]` staat in de lijst `media`, voor een beeld, geluid of video, en het stuk lijkt echt, zodat `item["real"]` gelijk is aan `True`; daarbinnen kiest `item["art"]` tussen een licht label en een volledig label. De tweede `if` is een tekst die het publiek informeert, zonder dat een redacteur de tekst nakeek. Vervang de `...` door de voorwaarde voor een deepfake.

        De check roept `label(C.ITEMS[0])` aan, en dat moet `"label"` geven. Daarna `label(C.ITEMS[2])`, dat `"light"` moet geven, en `label(C.ITEMS[3])`, dat `"label"` moet geven. Daarna meer gevallen, met alle elf stukken content erbij.
        """),
        L.task("Geef de voorwaarde voor een deepfake: een beeld, geluid of video die echt lijkt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_label():
    box_label = L.code_box("label", lines=10)
    box_label
    return (box_label,)


@app.cell(hide_code=True)
def check_label(box_label):
    result_label = L.check("label", box_label.value)
    result_label
    return (result_label,)


@app.cell(hide_code=True)
def hints_label():
    L.hints(
        "label",
        [
            "`item[\"kind\"]` bevat de soort van het stuk, en `in` vraagt of de soort in de lijst `media` staat. `item[\"real\"]` is `True` voor een stuk dat lijkt op echte mensen, plekken of gebeurtenissen: welk woord verbindt de twee delen?",
            "Controleer met de hand met `label(C.ITEMS[1])`, de drakenposter: dit stuk is een beeld, maar lijkt op niets echts, en is geen tekst. De check verwacht dus `\"none\"`.",
            "`    if item[___] in ___ and item[___]:`",
        ],
        why="`item[\"kind\"] in media and item[\"real\"]` vraagt beide delen van een deepfake: het stuk is een beeld, geluid of video, en het lijkt echt. De check laat eerst gevallen zien waarin elk beeld, elk geluid en elke video echt lijkt en geen enkele tekst, zodat het weglaten van een van de twee delen alleen pas bij de andere gevallen fout gaat, zoals bij de drakenposter en het hoofdstuk uit een roman.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een stem aan de telefoon

    Gebruik de afbeeldingen van je `must_tell`, `notices` en `label`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een gemeente laat bellers van de telefoonlijn voor parkeervergunningen praten met een spraakassistent, met een stem die klinkt als een mens. Aan het eind van elk gesprek speelt de lijn de zin \"U sprak met een computer\" af. Voldoet dat aan artikel 50?",
        options={
            "right": "Nee: bellers moeten het uiterlijk aan het begin van het gesprek horen",
            "end": "Ja: elke beller hoort het uiteindelijk",
            "obvious": "Ja, want een telefoonlijn van een gemeente is duidelijk een computer",
            "deepfake": "Nee, want een stem die klinkt als een mens is een deepfake, en de gemeente moet een geschreven label op de website zetten voordat iemand de lijn kan bellen",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 50, lid 5, komt de informatie uiterlijk bij de eerste interactie, dus aan het begin van het gesprek, en volgens artikel 50, lid 1, bouwt de aanbieder van de assistent dat in. Welke andere plicht uit artikel 50 heeft de assistent, omdat de assistent spraak maakt?",
            "end": "Aan het eind van het gesprek heeft de beller al met het systeem gepraat zonder het te weten. Wanneer moet de informatie volgens artikel 50, lid 5, komen?",
            "obvious": "Een stem die klinkt als een mens is voor een redelijk geïnformeerde beller niet duidelijk AI. Wat geeft je `must_tell` voor de telefoonassistent?",
            "deepfake": "Een deepfake is gepubliceerde content die echt lijkt; hier praat de stem met bellers, en dat is het geval van artikel 50, lid 1. Wanneer moet de informatie volgens artikel 50, lid 5, komen?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl) zag je welke systemen de zwaarste plichten krijgen; hier zag je plichten voor systemen met en zonder hoog risico. Met je `must_tell` moet één van de vier soorten systemen mensen informeren: een systeem dat met mensen praat en niet duidelijk AI is. Met je `notices` hebben de tien systemen samen negen plichten, en vijf daarvan zijn een markering voor machines. Met je `label` krijgen vijf stukken content een label, twee een licht label bij een kunstwerk, en de drakenposter geen, hoewel de aanbieder de poster wel markeert. In *Gezichten en lichamen in de AI Act: biometrie* zie je welke toepassingen van biometrie de wet verbiedt en welke de wet toestaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_label, result_must_tell, result_notices):
    L.wrap_up(result_must_tell, result_notices, result_label, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
