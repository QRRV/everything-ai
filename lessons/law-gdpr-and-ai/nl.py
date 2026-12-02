# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-gdpr-and-ai. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-gdpr-and-ai", "nl")
    C = L.checks   # anonymous, three_steps en standing, de modellen, de plannen, de boetes, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) en [De AVG voor AI](/course/open/rai-gdpr?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fine():
    quick_fine = L.choice(
        "quick-fine",
        question="Een start-up met een omzet van 2 miljoen euro brengt een systeem op de markt dat artikel 5 van de AI Act verbiedt. Wat is de hoogste boete die de start-up riskeert?",
        options={
            "fixed": "35 miljoen euro, zoals voor elk bedrijf",
            "right": "140.000 euro: 7% van de omzet, het laagste van de twee",
            "none": "Niets: de AI Act zondert start-ups uit",
            "warning": "Alleen de eerste keer een waarschuwing, want de AI Act geeft een start-up een jaar om een verboden systeem van de markt te halen",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 99, lid 6, krijgt een start-up als mkb-bedrijf het laagste van 35 miljoen euro en 7% van de omzet, en 7% van 2 miljoen is 140.000. Welke wet kan dezelfde start-up beboeten als de start-up persoonsgegevens misbruikt?",
            "fixed": "35 miljoen euro is het maximum voor een groot bedrijf met een kleine omzet; bij een mkb-bedrijf neemt artikel 99, lid 6, het laagste van de twee. Wat is 7% van 2 miljoen? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "none": "De AI Act geldt ook voor start-ups; artikel 99, lid 6, verlaagt alleen het maximum. Wat is het laagste van 35 miljoen euro en 7% van 2 miljoen? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "warning": "De AI Act geeft een verboden systeem geen jaar uitstel; een start-up krijgt een lager maximum, geen vrijbrief. Wat zegt artikel 99, lid 6? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
        },
    )
    quick_fine
    return (quick_fine,)


@app.cell(hide_code=True)
def quick_check_public():
    quick_public = L.choice(
        "quick-public",
        question="Een bedrijf traint een chatbot op berichten van mensen op een openbaar forum, onder de echte naam van de schrijvers. Wat vraagt de AVG van het bedrijf?",
        options={
            "right": "Een grondslag: openbaar zijn is geen grondslag",
            "free": "Niets: openbare berichten zijn vrij te gebruiken",
            "consent": "Toestemming van elke schrijver",
            "old": "Niets bij berichten van meer dan een jaar oud, want de AVG beschermt niet wat iemand lang geleden publiceerde",
        },
        correct="right",
        why={
            "right": "Goed: berichten onder een naam zijn persoonsgegevens, en het verwerken ervan vraagt een van de zes grondslagen; dat de berichten openbaar waren, telt mee in de afweging van een gerechtvaardigd belang, niet als grondslag. Hoe werkt deze afweging?",
            "free": "Openbaar is geen grondslag: berichten onder een naam zijn persoonsgegevens, openbaar of niet. Wat vraagt artikel 6, lid 1? Zie [De AVG voor AI](/course/open/rai-gdpr?lang=nl).",
            "consent": "Toestemming is een van de zes grondslagen, en volgens de EDPB is er geen rangorde tussen de grondslagen. Welke andere grondslag kan passen? Zie [De AVG voor AI](/course/open/rai-gdpr?lang=nl).",
            "old": "Zo'n grens kent de AVG niet: persoonsgegevens blijven persoonsgegevens, hoe oud ook. Wat vraagt artikel 6, lid 1? Zie [De AVG voor AI](/course/open/rai-gdpr?lang=nl).",
        },
    )
    quick_public
    return (quick_public,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [De AVG voor AI](/course/open/rai-gdpr?lang=nl) leerde je persoonsgegevens, de zes grondslagen en Advies 28/2024 van de EDPB kennen. In [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) zag je wie de AI Act controleert. De AVG geldt al sinds 25 mei 2018. Toezichthouders passen de wet al jaren toe op AI, en moesten vragen beantwoorden waar de wet zelf geen duidelijk antwoord op geeft. Bevat een getraind model persoonsgegevens? Op welke grondslag mag een bedrijf een model trainen op berichten van internet? En wat kun je doen als een chatbot iets over jou verkeerd zegt? In deze les schrijf je functies voor de anonimiteitstoets van de EDPB, voor de toets van een gerechtvaardigd belang, en voor het totaal aan boetes dat overeind blijft.

    **Een voorbeeld uit het dagelijks leven.** Een vervaagde foto van een straat laat misschien nog zien wie er liep, of juist niet: het hangt af van hoeveel er te herkennen overblijft. Bij een model dat getraind is op teksten over mensen speelt dezelfde vraag. Het gaat niet om de vraag of de teksten erin gingen, maar om hoe makkelijk de mensen er weer uitkomen.
    """)
    return


@app.cell(hide_code=True)
def predict_hamburg():
    guess_hamburg = L.guess(
        "hamburg",
        question="Een language model is getraind op teksten van internet, met namen en adressen van mensen erin. Bevat het getrainde model zelf persoonsgegevens, volgens de AVG? Antwoord voordat je verder leest.",
        options={
            "always": "Ja, altijd: wat erin ging, zit er ook in",
            "never": "Nee, nooit: een model slaat alleen getallen op",
            "right": "Toezichthouders verschillen van mening; voor de EDPB hangt het van het model af",
            "act": "Alleen als de AI Act het model een hoog risico geeft, want de AVG laat alle AI-modellen over aan de AI Act",
        },
        reveal="**Toezichthouders verschillen van mening.** In juli 2024 schreef de toezichthouder van Hamburg dat een language model geen persoonsgegevens opslaat, zodat het bewaren van een model geen verwerking van persoonsgegevens is. In december 2024 schreef de EDPB dat een model met persoonsgegevens in de training alleen anoniem is als de kans om de gegevens eruit te halen, door extractie of door vragen, verwaarloosbaar is, en dat de toezichthouders dat per geval beoordelen. In Oefening 1 schrijf je de toets van de EDPB.",
    )
    guess_hamburg
    return (guess_hamburg,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Bevat een model persoonsgegevens?** Een model trainen op teksten met persoonsgegevens erin is verwerken, zoals je las in [De AVG voor AI](/course/open/rai-gdpr?lang=nl). Toezichthouders verschillen van mening over de vraag of het getrainde model zelf persoonsgegevens bevat. In juli 2024 publiceerde de toezichthouder van Hamburg een discussienota met als kern: het enkel opslaan van een large language model is geen verwerking in de zin van artikel 4, punt 2, van de AVG. De reden volgens de nota: in een large language model zijn geen persoonsgegevens opgeslagen, want een model bevat tokens en getallen, geen teksten over mensen. Volgens deze visie gelden rechten zoals inzage en wissen voor de invoer en de uitvoer van een AI-systeem, maar niet voor het model zelf, en moet de training nog steeds aan de AVG voldoen. De nota noemt zichzelf een begin: de nota wil het debat verder op gang brengen.

        Op 17 december 2024 koos de EDPB in Advies 28/2024 een andere lijn. Een AI-model is volgens het advies alleen anoniem als twee kansen allebei verwaarloosbaar zijn: de kans dat persoonsgegevens rechtstreeks uit het model te halen zijn, ook via kansberekening, en de kans dat iemand, bewust of onbewust, zulke persoonsgegevens via vragen aan het model krijgt. Daarbij telt alles wat de verwerkingsverantwoordelijke of een ander redelijkerwijs zou kunnen inzetten. Ook een model met persoonsgegevens in de training kan anoniem zijn: extractie en vragen mogen de gegevens dan niet terugbrengen, en de toezichthouders beoordelen dat per geval. Is een model niet anoniem, dan bevat het model persoonsgegevens en geldt de AVG voor het model. In de course is een model een dictionary met de keys `"name"`, `"personal"`, `"extractable"` en `"leaks"`, en `C.MODELS` bevat er acht, bedacht door de course. In Oefening 1 volgt `anonymous(model)` de EDPB.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een grondslag voor training.** Trainen op persoonsgegevens vraagt een van de zes grondslagen. Toestemming van iedereen met een naam op internet is moeilijk te krijgen, en AI-bedrijven beroepen zich vaak op een gerechtvaardigd belang. De EDPB beschrijft de toets in drie stappen: eerst het gerechtvaardigde belang van de verwerkingsverantwoordelijke of een derde vaststellen, dan nagaan of de verwerking nodig is voor dat belang, en ten slotte beoordelen of de belangen of de grondrechten en vrijheden van de mensen in de data niet zwaarder wegen. De EDPB noemt twee voorbeelden van een belang dat gerechtvaardigd kan zijn: het ontwikkelen van een conversational agent om gebruikers te helpen, en het beter opsporen van dreigingen in een informatiesysteem. De derde stap is de afweging: daarin kijkt de EDPB onder meer naar wat mensen redelijkerwijs kunnen verwachten, naar de vraag of de persoonsgegevens openbaar waren, en naar maatregelen om de gevolgen voor de mensen te beperken, zoals een opt-out vanaf het begin. In de course is een plan een dictionary met de keys `"name"`, `"interest"`, `"necessary"`, `"expected"` en `"measures"`, en `C.PLANS` bevat er acht. De course vereenvoudigt de afweging: de afweging strandt alleen als mensen het gebruik niet kunnen verwachten en er geen maatregelen zijn. In Oefening 2 voert `three_steps(plan)` de toets uit.
        """),
        mo.md(r"""
        **Toezichthouders traden op.** Elk EU-land heeft een toezichthouder voor gegevensbescherming om de AVG te handhaven, en de toezichthouders werken samen in de EDPB. Bij de zwaarste overtredingen gaat een boete tot 20 miljoen euro of 4% van de totale wereldwijde jaaromzet, afhankelijk van wat hoger is. Een paar besluiten over AI, volgens de berichten van de EDPB: in februari 2022 legde de Italiaanse toezichthouder, de Garante, Clearview AI een boete op van 20 miljoen euro, en verbood het bedrijf om beelden van mensen in Italië te verzamelen; Clearview AI verzamelt foto's van gezichten van internet voor gezichtsherkenning. In mei 2024 legde de Nederlandse toezichthouder, de Autoriteit Persoonsgegevens, Clearview AI een boete op van 30,5 miljoen euro, met vier lasten onder dwangsom. In april 2025 legde de Garante Luka Inc., het bedrijf achter de chatbot Replika, een boete op van 5 miljoen euro, onder meer voor verwerking zonder grondslag en zonder leeftijdscontrole. In [De AVG voor AI](/course/open/rai-gdpr?lang=nl) kwam je de boete van de Garante voor OpenAI tegen, 15 miljoen euro, van december 2024: in 2026 wees de rechtbank van Rome het beroep ertegen toe. Een boete is een besluit van een toezichthouder, en een rechter kan de boete vernietigen. In de course bevat `C.FINES` deze vier boetes, in miljoenen euro, en in Oefening 3 telt `standing(fines, company)` de boetes van een bedrijf op, voor zover geen rechter de boetes vernietigde.
        """),
        mo.md(r"""
        **Foute antwoorden.** De AVG vraagt dat persoonsgegevens juist zijn, in artikel 5, lid 1, punt d, en geeft mensen het recht om onjuiste persoonsgegevens over zichzelf te laten rectificeren, in artikel 16. Op 29 april 2024 diende de privacyorganisatie noyb een klacht in tegen OpenAI bij de Oostenrijkse toezichthouder, namens een publiek figuur van wie ChatGPT de geboortedatum verkeerd gaf. Volgens noyb gaf ChatGPT herhaaldelijk onjuiste informatie, in plaats van te zeggen dat de nodige gegevens ontbraken. OpenAI weigerde de datum te corrigeren, omdat dat niet mogelijk zou zijn, en schreef dat feitelijke juistheid in large language models nog een onderwerp van onderzoek is. In Oefening 4 kies je de kant van de persoon in de data.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **gerechtvaardigd belang** | ge-RECHT-vaar-digd be-LANG | een grondslag uit de AVG; verwerken mag als het nodig is voor een echt belang van de organisatie en de rechten van de betrokkenen daar niet zwaarder wegen. AI-bedrijven beroepen zich er vaak op bij het trainen op data van internet | `plan["interest"]` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 2 december 2026 bij stonden. Een advies van de EDPB is geen rechterlijke uitspraak, en de nota uit Hamburg is een discussienota: rechters hebben het laatste woord, en de standpunten kunnen nog veranderen. De toets in drie stappen is in de course vereenvoudigd: de EDPB weegt in de afweging meer factoren mee, per geval."),
        L.watch_out("Een boete in het nieuws is niet altijd het eind: een bedrijf kan in beroep gaan, en een rechter kan de boete vernietigen. De rechtbank van Rome wees het beroep tegen de boete voor OpenAI toe, in een vonnis dat de course niet las: of het vonnis definitief is, weet de course niet. De course las geen rechterlijke uitspraak over de andere drie boetes, en dat betekent niet dat er geen bestaat."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een model en een plan te beoordelen volgens de AVG, zoals de course het vereenvoudigt:

    1. Is het model getraind op persoonsgegevens? Zo niet, dan bevat het model geen persoonsgegevens.
    2. Zijn er persoonsgegevens uit het model te halen, of geven de antwoorden persoonsgegevens? Klopt een van de twee, dan is het model volgens de EDPB niet anoniem, en geldt de AVG voor het model.
    3. Is er een gerechtvaardigd belang, en is de verwerking nodig voor dat belang? Zo niet, dan strandt het plan bij stap 1 of stap 2.
    4. Kunnen mensen het gebruik verwachten, of worden er maatregelen genomen, zoals een opt-out? Geen van beide, dan strandt het plan bij de afweging.
    5. Kijk eerst of een rechter een boete vernietigde, voordat je de boete meetelt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.MODELS` bevat acht language models, bedacht door de course: `"name"` bevat de naam, `"personal"` is `True` als er persoonsgegevens in de training zaten, `"extractable"` als er persoonsgegevens uit het model te halen zijn, en `"leaks"` als de antwoorden persoonsgegevens geven. `C.FINES` bevat de vier boetes: `"authority"`, `"company"`, `"year"`, `"amount"` in miljoenen euro, en `"overturned"`, dat `True` is als een rechter de boete vernietigde. Voer de cel uit.
    """)
    return


@app.cell
def example_gdpr():
    _model = C.MODELS[3]
    print(_model)
    print(_model["extractable"], not _model["extractable"])
    print(True and False, not True and not False)
    _total = 0
    for _fine in C.FINES:
        _total = _total + _fine["amount"]
    print(_total)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.MODELS[3]` is de briefschrijver: getraind op persoonsgegevens, en er zijn persoonsgegevens uit het model te halen, terwijl de antwoorden geen persoonsgegevens geven. `not` maakt van `True` een `False` en andersom: de tweede regel print `True False`. `and` geeft alleen `True` als beide kanten `True` zijn, en Python past eerst `not` toe en pas daarna `and`: `not True and not False` is `False and True`, en dat is `False`. De loop telt de bedragen van alle vier de boetes op: `70.5`, of 70,5 miljoen euro, de vernietigde boete van OpenAI inbegrepen. De briefschrijver is volgens de EDPB niet anoniem, want er zijn persoonsgegevens uit het model te halen. In Oefening 1 schrijf je `anonymous`, in Oefening 2 `three_steps`, en in Oefening 3 `standing`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_anonymous():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Anoniem of niet?

        `anonymous(model)` geeft `True` als het model `model` volgens de twee voorwaarden van de EDPB anoniem is, en anders `False`. `model` is een dictionary zoals in `C.MODELS`: `model["personal"]` is `True` als er persoonsgegevens in de training zaten, `model["extractable"]` als er persoonsgegevens uit het model te halen zijn, en `model["leaks"]` als de antwoorden persoonsgegevens geven. De eerste `if` geeft al `True` voor een model dat zonder persoonsgegevens getraind is. Vervang de `...` door een expressie die alleen `True` geeft als er geen persoonsgegevens uit het model komen en ook niet uit de antwoorden.

        De check roept `anonymous(C.MODELS[1])` aan, en dat moet `False` geven. Daarna `anonymous(C.MODELS[2])`, dat `True` moet geven, en `anonymous(C.MODELS[0])`, dat `True` moet geven. Daarna meer gevallen, met alle acht modellen uit `C.MODELS` erbij.
        """),
        L.task("Laat `anonymous` alleen `True` geven als er geen persoonsgegevens uit het model komen en ook niet uit de antwoorden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_anonymous():
    box_anonymous = L.code_box("anonymous", lines=5)
    box_anonymous
    return (box_anonymous,)


@app.cell(hide_code=True)
def check_anonymous(box_anonymous):
    result_anonymous = L.check("anonymous", box_anonymous.value)
    result_anonymous
    return (result_anonymous,)


@app.cell(hide_code=True)
def hints_anonymous():
    L.hints(
        "anonymous",
        [
            "`model[\"extractable\"]` en `model[\"leaks\"]` zijn `True` of `False`, en `not` maakt van het een het ander. Beide voorwaarden van de EDPB moeten kloppen: welk woord verbindt twee delen als beide delen waar moeten zijn?",
            "Controleer met de hand met `anonymous(C.MODELS[4])`, de helpdeskbot: er zijn geen persoonsgegevens uit het model te halen, terwijl de antwoorden wel persoonsgegevens geven. De tweede voorwaarde klopt niet. De check verwacht dus `False`.",
            "`    return not model[___] ___ not model[___]`",
        ],
        why="`not model[\"extractable\"] and not model[\"leaks\"]` vraagt beide voorwaarden van de EDPB: niets te halen, en niets in de antwoorden. De check laat eerst gevallen zien waarin persoonsgegevens op beide manieren of op geen enkele manier uit een model komen, zodat één voorwaarde vragen alleen pas bij de andere gevallen fout gaat, zoals bij de helpdeskbot.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_three_steps():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Drie stappen

        `three_steps(plan)` geeft waar het plan `plan` strandt bij de toets van een gerechtvaardigd belang: `"interest"` bij stap 1, `"necessity"` bij stap 2, `"balance"` bij stap 3, of `"passes"` als het plan alle drie haalt. `plan` is een dictionary zoals in `C.PLANS`: `plan["interest"]` is `True` als er een gerechtvaardigd belang is, `plan["necessary"]` als de verwerking nodig is voor dat belang, `plan["expected"]` als mensen het gebruik redelijkerwijs kunnen verwachten, en `plan["measures"]` als er maatregelen genomen worden om de gevolgen te beperken, zoals een opt-out. De eerste twee `if`-regels behandelen stap 1 en 2 al. Vervang de `...` door de regel van de course voor de afweging: de afweging strandt als mensen het gebruik niet kunnen verwachten en er geen maatregelen zijn.

        De check roept `three_steps(C.PLANS[0])` aan, en dat moet `"passes"` geven. Daarna `three_steps(C.PLANS[5])`, dat `"balance"` moet geven, en `three_steps(C.PLANS[3])`, dat `"interest"` moet geven. Daarna meer gevallen, met alle acht plannen uit `C.PLANS` erbij.
        """),
        L.task("Geef de voorwaarde waaronder de afweging strandt: mensen kunnen het gebruik niet verwachten, en er zijn geen maatregelen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_three_steps():
    box_three_steps = L.code_box("three_steps", lines=9)
    box_three_steps
    return (box_three_steps,)


@app.cell(hide_code=True)
def check_three_steps(box_three_steps):
    result_three_steps = L.check("three_steps", box_three_steps.value)
    result_three_steps
    return (result_three_steps,)


@app.cell(hide_code=True)
def hints_three_steps():
    L.hints(
        "three_steps",
        [
            "`plan[\"expected\"]` en `plan[\"measures\"]` zijn `True` of `False`, en `not` maakt van het een het ander. De afweging strandt alleen als beide ontbreken: welk woord verbindt de twee delen?",
            "Controleer met de hand met `three_steps(C.PLANS[4])`, de chatbot op openbare berichten: er is een belang, de verwerking is nodig, en mensen verwachten het gebruik niet, terwijl er wel maatregelen zijn. De afweging houdt stand. De check verwacht dus `\"passes\"`.",
            "`    if not plan[___] ___ not plan[___]:`",
        ],
        why="`not plan[\"expected\"] and not plan[\"measures\"]` laat de afweging alleen stranden als beide ontbreken, zoals de vereenvoudiging van de course het wil. De check laat eerst gevallen zien waarin geen plan maatregelen heeft zonder dat mensen het gebruik verwachten, zodat het weglaten van de maatregelen alleen pas bij de andere gevallen fout gaat, zoals bij de chatbot op openbare berichten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_standing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wat er overeind blijft

        `standing(fines, company)` geeft het totaal van de boetes van het bedrijf `company`, in miljoenen euro; een boete telt niet mee als een rechter de boete vernietigde. `fines` is een lijst zoals `C.FINES`, met een dictionary voor elke boete: `fine["company"]` bevat het bedrijf, `fine["amount"]` het bedrag, en `fine["overturned"]` is `True` als een rechter de boete vernietigde. `total` begint bij `0`. Vervang de `...` door de voorwaarde voor een boete die meetelt: de boete is van `company`, en geen rechter vernietigde de boete.

        De check roept `standing(C.FINES, "Clearview AI")` aan, en dat moet `50.5` geven. Daarna `standing(C.FINES, "Luka")`, dat `5` moet geven, en `standing(C.FINES, "Tiny Models")`, dat `0` moet geven. Daarna meer gevallen, met OpenAI en de drie bedachte boetes uit `C.MORE_FINES` erbij.
        """),
        L.task("Geef de voorwaarde voor een boete die meetelt: de boete is van `company`, en geen rechter vernietigde de boete."),
    ])
    return


@app.cell(hide_code=True)
def exercise_standing():
    box_standing = L.code_box("standing", lines=7)
    box_standing
    return (box_standing,)


@app.cell(hide_code=True)
def check_standing(box_standing):
    result_standing = L.check("standing", box_standing.value)
    result_standing
    return (result_standing,)


@app.cell(hide_code=True)
def hints_standing():
    L.hints(
        "standing",
        [
            "`fine[\"company\"]` bevat het bedrijf van een boete, en `==` vraagt of dat bedrijf gelijk is aan `company`. `fine[\"overturned\"]` is `True` of `False`, en `not` maakt van het een het ander: welk woord verbindt de twee delen?",
            "Controleer met de hand met `standing(C.FINES, \"OpenAI\")`: de Garante gaf OpenAI in 2024 een boete van 15 miljoen euro, en een rechter vernietigde de boete. Er blijft niets over. De check verwacht dus `0`.",
            "`        if fine[___] == ___ and not fine[___]:`",
        ],
        why="`fine[\"company\"] == company and not fine[\"overturned\"]` telt een boete alleen mee als de boete bij het bedrijf hoort en nog overeind staat. De check laat eerst gevallen zien waarin geen rechter een boete vernietigde, zodat het weglaten van `not fine[\"overturned\"]` alleen pas bij de andere gevallen fout gaat, zoals bij OpenAI.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een foute geboortedatum

    De rechten uit de AVG gelden ook voor wat een chatbot zegt, zolang het over een identificeerbaar persoon gaat.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een chatbot geeft elke keer dat iemand ernaar vraagt een verkeerde geboortedatum voor jou, en het bedrijf zegt het model niet te kunnen corrigeren. Welk recht uit de AVG laat je om een correctie vragen?",
        options={
            "explain": "Het recht op uitleg uit artikel 86 van de AI Act",
            "right": "Het recht op rectificatie, in artikel 16 van de AVG",
            "nothing": "Geen: een model bevat geen persoonsgegevens",
            "erase": "Alleen het recht op wissen, want de AVG laat iemand foute gegevens verwijderen maar nooit corrigeren",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 16 kan iemand onjuiste persoonsgegevens over zichzelf laten rectificeren, en artikel 5, lid 1, punt d, vraagt dat persoonsgegevens juist zijn. Op deze gronden diende noyb in april 2024 de klacht tegen OpenAI in. Bij welke toezichthouder zou je in je eigen land een klacht indienen?",
            "explain": "Artikel 86 van de AI Act gaat over besluiten met een systeem met een hoog risico, en geeft uitleg, geen correctie. Welk recht uit de AVG gaat over onjuiste gegevens?",
            "nothing": "Volgens de EDPB is een model met persoonsgegevens in de training niet anoniem als de antwoorden persoonsgegevens geven, en een geboortedatum in een antwoord is een persoonsgegeven. Welk recht uit de AVG gaat over onjuiste gegevens?",
            "erase": "Naast het recht op wissen kent de AVG een apart recht om onjuiste gegevens te laten corrigeren. In welk artikel staat dat recht?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De AVG voor AI](/course/open/rai-gdpr?lang=nl) leerde je de zes grondslagen kennen, en in [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) wie de AI Act controleert; hier zag je hoe de AVG geldt voor AI-modellen, en hoe toezichthouders de wet gebruikten. Met je `anonymous` zijn vier van de acht modellen uit `C.MODELS` anoniem: het model voor weerberichten, de gefilterde vertaler, de codehulp en het receptenmodel. Met je `three_steps` slagen vier van de acht plannen; één plan strandt bij het belang, één bij de noodzaak en twee bij de afweging. Met je `standing` staat van de boetes van Clearview AI 50,5 miljoen euro overeind, van OpenAI niets, en van Luka 5 miljoen: 55,5 miljoen van de 70,5 miljoen euro in `C.FINES`. In *Wie betaalt als de chatbot het mis heeft? Aansprakelijkheid in de praktijk* zie je wie betaalt als een AI-systeem schade veroorzaakt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_anonymous, result_standing, result_three_steps):
    L.wrap_up(result_anonymous, result_three_steps, result_standing, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
