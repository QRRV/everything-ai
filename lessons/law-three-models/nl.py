# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-three-models. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-three-models", "nl")
    C = L.checks   # agree, must_file en months, de tabel van de course met drie regio's, de diensten van de course, de regels en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_office():
    quick_office = L.choice(
        "quick-office",
        question="Wie houdt volgens de AI Act toezicht op de aanbieders van AI-modellen voor algemene doeleinden?",
        options={
            "national": "De markttoezichthouder van elk land",
            "right": "De Europese Commissie, via het AI-bureau",
            "court": "Het Hof van Justitie",
            "dpa": "De privacytoezichthouder van het land waar de aanbieder gevestigd is, omdat modellen op persoonsgegevens getraind worden",
        },
        correct="right",
        why={
            "right": "Goed: de Commissie houdt zelf toezicht op deze aanbieders, via het AI-bureau, voor de hele EU. Regelen de VS en China de regels voor AI op dezelfde manier?",
            "national": "De markttoezichthouders van de landen controleren de AI-systemen op de eigen markt, maar niet de aanbieders van AI-modellen voor algemene doeleinden. Wie houdt toezicht op deze aanbieders? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "court": "Het Hof van Justitie zegt hoe het EU-recht gelezen moet worden, maar houdt op niemand toezicht. Wie houdt toezicht op de aanbieders van AI-modellen voor algemene doeleinden? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "dpa": "Een privacytoezichthouder houdt toezicht op de AVG, niet op de plichten die de AI Act aan AI-modellen voor algemene doeleinden stelt. Wie houdt toezicht op deze aanbieders? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
        },
    )
    quick_office
    return (quick_office,)


@app.cell(hide_code=True)
def quick_check_fine():
    quick_fine = L.choice(
        "quick-fine",
        question="Een bedrijf met een totale wereldwijde jaaromzet van 1 miljard euro breekt een verbod uit artikel 5. Hoe hoog kan de boete maximaal zijn?",
        options={
            "fixed": "35 miljoen euro",
            "right": "70 miljoen euro",
            "one": "7 miljoen euro",
            "free": "Er is geen maximum, want elk land bepaalt zelf de sancties bij de verboden",
        },
        correct="right",
        why={
            "right": "Goed: 7% van 1 miljard is 70 miljoen euro, meer dan 35 miljoen, en het hoogste van de twee geldt. Reguleert elke regio AI met zo'n wet?",
            "fixed": "35 miljoen euro is het vaste bedrag, maar bij een groot bedrijf geldt het hoogste van de twee. Hoeveel is 7% van 1 miljard? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "one": "7 miljoen euro is 7% van 100 miljoen, niet van 1 miljard. Hoeveel is 7% van 1 miljard, en welk van de twee bedragen geldt? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "free": "Elk land bepaalt zelf de sancties, maar onder de maxima van artikel 99. Welk maximum geldt bij het breken van een verbod? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
        },
    )
    quick_fine
    return (quick_fine,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een AI-systeem uit één land wordt vaak in veel andere landen gebruikt. De EU, de VS en China, drie van de grootste markten voor AI, reguleren AI elk op een eigen manier. In [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) zag je hoe de EU de AI Act handhaaft, één brede wet voor alle AI. Deze les zet de EU naast de VS en China: wie de regels maakt, hoe breed de regels zijn, en wat de regels vragen. In deze les schrijf je een functie die de eigenschappen vindt waarover twee regio's het eens zijn, een functie die bepaalt of een dienst in China een algoritmeregistratie nodig heeft, en een functie die de maanden telt van de uitgifte van een regel tot het moment waarop de regel geldt.

    **Een voorbeeld uit het dagelijks leven.** Denk aan de regels voor nieuwe soorten voertuigen. Het ene land schrijft één regelboek voor elk voertuig, van fiets tot vrachtwagen, met strengere regels voor de gevaarlijkere voertuigen. Een ander land schrijft geen regelboek voor nieuwe voertuigen: de oude verkeersregels gelden, de regering geeft bevelen, en elke staat voegt eigen regels toe. Een derde land schrijft een kort nieuw regelboek zodra er een nieuw voertuig opduikt, zoals de elektrische scooter. Alle drie willen veilige wegen; het verschil zit in de weg ernaartoe.
    """)
    return


@app.cell(hide_code=True)
def predict_filings():
    guess_filings = L.guess(
        "filings",
        question="China vraagt de aanbieders van sommige diensten met generatieve AI om deze diensten te registreren bij de internettoezichthouder. Hoeveel diensten met generatieve AI stonden er op 31 oktober 2026 ongeveer op deze lijst? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer 1.250",
            "few": "Ongeveer 12",
            "hundred": "Ongeveer 125",
            "none": "Nog geen enkele, want China reguleert AI pas vanaf 2027",
        },
        reveal="**Ongeveer 1.250**: op 31 oktober 2026 hadden 1.245 diensten met generatieve AI de registratie afgerond, volgens een telling van de Chinese internettoezichthouder, de Cyberspace Administration of China (CAC), van 20 november 2026. In september en oktober kwamen er alleen al 133 bij, en 955 apps en functies op basis van een geregistreerde dienst waren geregistreerd. China heeft sinds augustus 2023 regels voor diensten met generatieve AI. In oefening 2 bepaal je welke diensten zich moeten registreren.",
    )
    guess_filings
    return (guess_filings,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De EU: één brede wet.** De EU reguleert AI met één brede wet, de AI Act, Verordening (EU) 2024/1689, gepubliceerd op 12 juli 2024. De wet dekt AI-systemen in elke sector, naar risico ingedeeld: sommige toepassingen zijn verboden, systemen met een hoog risico moeten aan eisen voldoen en in een EU-database geregistreerd worden, sommige systemen moeten laten weten dat iemand met AI te maken heeft of dat inhoud gegenereerd is, en aanbieders van AI-modellen voor algemene doeleinden hebben eigen plichten. De wet steunt op grondrechten en op de manier waarop de EU producten veilig maakt, en het Europees Parlement en de Raad namen de wet aan. De regels gaan in stappen gelden: de verboden vanaf 2 februari 2025, de regels voor AI-modellen voor algemene doeleinden vanaf 2 augustus 2025, de meeste andere regels vanaf 2 augustus 2026, en, sinds de Digital Omnibus over AI, de regels voor hoog risico uit bijlage III vanaf 2 december 2027 en de regels uit bijlage I vanaf 2 augustus 2028. Wetten die de EU al had blijven gelden, zoals de AVG. De afbeelding zet de drie manieren naast elkaar.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De VS: bestaande wetten, decreten en de staten.** De VS heeft geen brede federale wet voor AI. Wetten die er al waren gelden ook voor AI: een kredietverstrekker die met AI beslist moet nog steeds de Equal Credit Opportunity Act volgen, en een verhuurder de Fair Housing Act. Het federale beleid voor AI komt vooral van de president, via decreten, in de VS executive orders genoemd: bevelen aan de federale diensten, en een volgende president kan zo'n decreet intrekken. Executive Order 14110 van 30 oktober 2023 over veilige en betrouwbare AI werd in januari 2025 ingetrokken, en Executive Order 14179 van 23 januari 2025 zette het beleid neer om de wereldwijde dominantie van Amerika in AI te behouden en te versterken. Ondertussen maken de staten eigen wetten: SB 53 van Californië over de ontwikkelaars van de grootste modellen geldt vanaf 1 januari 2026. De Colorado AI Act van 2024 trad nooit in werking: Colorado verving de wet op 14 mei 2026 door een nieuwe wet, en de nieuwe wet geldt vanaf 1 januari 2027. In juli 2025 stemde de Senaat met 99 tegen 1 om een stop van tien jaar op de wetten van staten over AI uit een wetsvoorstel te halen. Een decreet van 11 december 2025 richtte een taskforce op om wetten van staten over AI bij de rechter aan te vechten, maar nog geen federale wet gaat boven deze wetten.
        """),
        mo.md(r"""
        **China: een regel per technologie.** China reguleert AI met een reeks gerichte en bindende regels, elk voor één technologie, gemaakt door de internettoezichthouder, de Cyberspace Administration of China (CAC), samen met andere ministeries. De regels voor aanbevelingsalgoritmes gelden vanaf 1 maart 2022: gebruikers kunnen aanbevelingen uitzetten, en een dienst mag gebruikers zonder goede reden geen verschillende prijzen vragen. Deep synthesis is de Chinese naam voor technologie die beelden, tekst, geluid en video maakt of bewerkt; de regels voor deep synthesis gelden vanaf 10 januari 2023: gegenereerde inhoud krijgt een watermerk, en een duidelijk label waar de inhoud kan misleiden. De tijdelijke maatregelen voor diensten met generatieve AI gelden vanaf 15 augustus 2023, voor diensten voor het publiek in China; onderzoek en gebruik binnen een bedrijf vallen erbuiten. Regels voor labels op alle inhoud die AI maakt volgden op 1 september 2025, en regels voor AI die zich als een mens gedraagt, zoals een AI companion, op 15 juli 2026, zonder virtuele partners of familieleden voor minderjarigen. De regels vragen ook dat de inhoud de lijn van de staat volgt: de regels voor deep synthesis vragen dat inhoud de juiste politieke richting aanhoudt. In 2026 zette China een brede wet voor AI op de wetgevingsagenda, maar er is nog geen ontwerp gepubliceerd.
        """),
        mo.md(r"""
        **Algoritmeregistratie.** Meerdere Chinese regels vragen om een algoritmeregistratie: een aanbieder met een dienst die de publieke opinie kan sturen of mensen kan mobiliseren registreert het algoritme bij de CAC, met basisgegevens en een eigen beoordeling van de veiligheid. Bij generatieve AI komt er een veiligheidsbeoordeling bij. De openbare lijst toont het bedrijf, een korte beschrijving en een registratienummer; de eigen beoordeling blijft geheim. De EU heeft ook een register, de EU-database voor systemen met een hoog risico; de VS heeft op federaal niveau geen register.
        """),
        mo.md(r"""
        **Waar de drie het eens zijn.** Onder de verschillen delen de drie een gemeenschappelijke basis: in alle drie blijven wetten van voor AI gelden voor AI, zoals wetten tegen discriminatie. Het verschil zit in wie de regels maakt. In de EU nam een parlement de AI Act aan; in de VS en China komen de nationale regels vooral van de uitvoerende macht: een president, of ministeries. Regels van de uitvoerende macht kunnen snel komen en gaan; een wet van een parlement kost meer tijd om te maken, en om te veranderen.
        """),
        mo.md(r"""
        **De data.** `C.MODELS` bevat voor `"EU"`, `"US"` en `"China"` een dict met zes eigenschappen, met voor elke eigenschap `True` of `False`: `"existing laws apply"` (bestaande wetten gelden), `"one broad AI law"` (één brede wet voor AI), `"rules for generative AI"` (regels voor generatieve AI), `"labels on AI content"` (labels op inhoud van AI), `"register of AI systems"` (een register van AI-systemen) en `"rules from the executive"` (regels van de uitvoerende macht). De tabel beschrijft de regels van de unie of het land als geheel op 2 december 2026, niet de regels van Amerikaanse staten of Chinese provincies, vereenvoudigd door de course. `C.SERVICES` bevat zeven diensten met generatieve AI, door de course bedacht, elk een dict met de keys `"public"`, voor het publiek in China, `"opinion"`, kan de publieke opinie sturen, en `"mobilizing"`, kan mensen mobiliseren. `C.RULES` bevat twaalf regels van de drie regio's, elk een dict met de `"region"`, de datum van `"issued"`, getekend of gepubliceerd, en de datum vanaf wanneer de regel geldt, `"applies"`; een datum is een dict met een `"year"` en een `"month"`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **algoritmeregistratie** | al-go-rit-me-re-gis-TRA-tsie | in China: een algoritme registreren bij de Cyberspace Administration of China (CAC), met basisgegevens en een eigen beoordeling van de veiligheid, voor een dienst die de publieke opinie kan sturen of mensen kan mobiliseren | `must_file(service)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de course deze bronnen op 2 december 2026 las, de Chinese regels in Engelse vertalingen en samenvattingen. De tabel in `C.MODELS` is een vereenvoudiging van de course: echte regels hebben uitzonderingen, de regels van Amerikaanse staten en Chinese provincies blijven buiten beschouwing, en sommige regels van de EU in de tabel, zoals het register voor systemen met een hoog risico, gelden pas vanaf 2 december 2027."),
        L.watch_out("De diensten in `C.SERVICES` zijn bedacht, en `must_file` vereenvoudigt de regel: of een echte dienst zich moet registreren beslist de CAC, en andere plichten, zoals de veiligheidsbeoordeling en de labels, komen er nog bij."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te vergelijken hoe twee regio's AI reguleren:

    1. Is er één brede wet, een regel per technologie, of vooral wetten die er al waren?
    2. Wie maakt de regels: een parlement, of de uitvoerende macht, zoals een president of een ministerie?
    3. Wat vragen de regels: een register, labels, controles voor de lancering, regels voor de inhoud?
    4. Voor wie gelden de regels: voor elk systeem, alleen voor diensten voor het publiek, of alleen voor systemen met een bepaald risico?
    5. Wanneer gaat elke regel gelden, meteen of in stappen?
    6. Zet de antwoorden naast elkaar: waar zijn de twee regio's het eens, en waar niet?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel neemt de EU uit `C.MODELS`, vergelijkt één eigenschap van de EU en de VS, en test of de EU en China dezelfde waarde hebben voor een andere eigenschap. Daarna laat de cel de drie keys van de videofeed in `C.SERVICES` zien, rekent de cel twee voorwaarden uit met als enige verschil de haakjes, en laat de cel de twee datums van de verboden van de AI Act in `C.RULES` zien. Voer de cel uit.
    """)
    return


@app.cell
def example_models():
    eu = C.MODELS["EU"]
    print(eu["one broad AI law"], C.MODELS["US"]["one broad AI law"])
    print(eu["existing laws apply"] == C.MODELS["China"]["existing laws apply"])
    feed = C.SERVICES["video feed"]
    print(feed["public"], feed["opinion"], feed["mobilizing"])
    print(False and True or True, False and (True or True))
    bans = C.RULES["AI Act bans"]
    print(bans["issued"], bans["applies"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `eu["one broad AI law"]` geeft `True`, en dezelfde eigenschap van de VS `False`: bij deze eigenschap verschillen de twee. De `==` geeft `True`: de EU en China zijn het eens dat de wetten die er al waren gelden. De videofeed wordt aan het publiek aangeboden en kan de publieke opinie sturen, maar kan geen mensen mobiliseren. `False and True or True` geeft `True`: Python verbindt eerst met `and`, dus rekent Python eerst `False and True` uit, en daarna `or True`. Met haakjes om de `or` rekent Python eerst `True or True` uit, en is de uitkomst `False`. De verboden van de AI Act zijn in juli 2024 gepubliceerd en gelden vanaf februari 2025. In oefening 1 geeft `agree` de eigenschappen waarover twee regio's het eens zijn; in oefening 2 bepaalt `must_file` of een dienst een algoritmeregistratie nodig heeft; in oefening 3 telt `months` de maanden van de uitgifte van een regel tot het moment waarop de regel geldt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Waar zijn twee regio's het eens?

        `agree(models, a, b)` geeft een lijst met de eigenschappen waarbij twee regio's dezelfde waarde hebben. `models` is een dict zoals `C.MODELS`, met voor elke regio een dict met eigenschappen, en `a` en `b` zijn twee regio's, zoals `"EU"` en `"US"`. De startcode loopt met een for-loop elke eigenschap `feature` van `models[a]` af, en zet de eigenschap met `append` in de lijst `same` als de voorwaarde geldt; na de for-loop geeft de functie `same` terug. Vervang de `...` door een voorwaarde die `True` is als de regio's `a` en `b` dezelfde waarde hebben voor `feature`.

        De check roept `agree(C.MODELS, "EU", "China")` aan, en dat moet `["existing laws apply", "rules for generative AI", "labels on AI content", "register of AI systems"]` geven. Daarna `agree(C.MODELS, "EU", "US")`, dat `["existing laws apply"]` moet geven. Daarna volgen meer gevallen, onder andere met de VS en China en twee bedachte regio's.
        """),
        L.task("Laat de voorwaarde van `agree` gelden als de regio's `a` en `b` dezelfde waarde hebben voor `feature`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree():
    box_agree = L.code_box("agree", lines=7)
    box_agree
    return (box_agree,)


@app.cell(hide_code=True)
def check_agree(box_agree):
    result_agree = L.check("agree", box_agree.value)
    result_agree
    return (result_agree,)


@app.cell(hide_code=True)
def hints_agree():
    L.hints(
        "agree",
        [
            "`models[a]` geeft de dict met eigenschappen van regio `a`, en `models[a][feature]` of regio `a` de eigenschap `feature` heeft: `True` of `False`. Twee regio's zijn het eens over een eigenschap als allebei de eigenschap hebben, en als geen van beide de eigenschap heeft. Welke vergelijking is `True` als regio `a` en regio `b` dezelfde waarde geven?",
            "Controleer met de hand met `agree(C.MODELS, \"EU\", \"US\")`: allebei hebben `True` bij `\"existing laws apply\"`, en bij elk van de andere vijf eigenschappen heeft de een `True` en de ander `False`. De check verwacht dus `[\"existing laws apply\"]`.",
            "`        if models[___][___] == models[___][___]:`",
        ],
        why="`models[a][feature] == models[b][feature]` is `True` als de twee regio's dezelfde waarde hebben voor de eigenschap, `True` of `False`. De check laat eerst gevallen zien waarin geen enkele eigenschap bij beide regio's `False` is, zodat een voorwaarde met `and` pas bij de andere gevallen fout gaat, zoals bij de VS en China: `and` vraagt of allebei de eigenschap hebben, en de VS en China zijn het eens dat geen van beide één brede wet voor AI heeft.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_must_file():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Moet de dienst geregistreerd worden?

        `must_file(service)` geeft `True` als een dienst met generatieve AI in China een algoritmeregistratie nodig heeft, volgens een regel die de course vereenvoudigt uit de tijdelijke maatregelen van 2023: de dienst wordt aan het publiek in China aangeboden, en kan de publieke opinie sturen of mensen mobiliseren, of allebei. `service` is een dict zoals in `C.SERVICES`, met de keys `"public"`, `"opinion"` en `"mobilizing"`, elk `True` of `False`. Vervang de `...` door een voorwaarde die `True` is als `service` openbaar is en de publieke opinie kan sturen of mensen kan mobiliseren.

        De check roept `must_file(C.SERVICES["chat assistant"])` aan, en dat moet `True` geven. Daarna `must_file(C.SERVICES["news app abroad"])`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere met de videofeed en een chatapp in het buitenland.
        """),
        L.task("Laat `must_file` `True` geven bij een openbare dienst die de publieke opinie kan sturen of mensen kan mobiliseren."),
    ])
    return


@app.cell(hide_code=True)
def exercise_must_file():
    box_must_file = L.code_box("must_file", lines=3)
    box_must_file
    return (box_must_file,)


@app.cell(hide_code=True)
def check_must_file(box_must_file):
    result_must_file = L.check("must_file", box_must_file.value)
    result_must_file
    return (result_must_file,)


@app.cell(hide_code=True)
def hints_must_file():
    L.hints(
        "must_file",
        [
            "`service[\"public\"]` is `True` als de dienst aan het publiek in China wordt aangeboden, `service[\"opinion\"]` als de dienst de publieke opinie kan sturen, en `service[\"mobilizing\"]` als de dienst mensen kan mobiliseren. Het eerste moet gelden, en minstens een van de andere twee. Python verbindt `and` eerder dan `or`: hoe laat je Python eerst de `or` uitrekenen?",
            "Controleer met de hand met `must_file(C.SERVICES[\"news app abroad\"])`: deze dienst kan de publieke opinie sturen, maar wordt niet aan het publiek in China aangeboden, dus vallen de regels niet op deze dienst. De check verwacht dus `False`.",
            "`    return service[___] and (service[___] or service[___])`",
        ],
        why="`service[\"public\"] and (service[\"opinion\"] or service[\"mobilizing\"])` vraagt om een openbare dienst, en daarna om een van de twee vermogens. De check laat eerst gevallen zien waarin de dienst openbaar is met beide vermogens, of in het buitenland zonder het vermogen om te mobiliseren, zodat dezelfde voorwaarde zonder haakjes pas bij de andere gevallen fout gaat, zoals bij de chatapp in het buitenland: Python rekent eerst `service[\"public\"] and service[\"opinion\"]` uit, en daarna maakt `or service[\"mobilizing\"]` de uitkomst `True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_months():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe lang tot een regel geldt?

        `months(start, end)` geeft het aantal maanden van een datum tot een latere datum, zoals van de uitgifte van een regel tot het moment waarop de regel geldt. `start` en `end` zijn datums zoals in `C.RULES`, elk een dict met een `"year"` en een `"month"`, van 1 tot en met 12. De startcode rekent `years` uit, het verschil van de twee jaren. Vervang de `...` door het aantal maanden van `start` tot `end`, met `years`.

        De check roept `months({"year": 2023, "month": 7}, {"year": 2023, "month": 8})` aan, en dat moet `1` geven. Daarna `months({"year": 2025, "month": 3}, {"year": 2025, "month": 9})`, dat `6` moet geven. Daarna volgen meer gevallen, onder andere met de verboden van de AI Act en datums die jaren uit elkaar liggen.
        """),
        L.task("Laat `months` het aantal maanden van `start` tot `end` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_months():
    box_months = L.code_box("months", lines=4)
    box_months
    return (box_months,)


@app.cell(hide_code=True)
def check_months(box_months):
    result_months = L.check("months", box_months.value)
    result_months
    return (result_months,)


@app.cell(hide_code=True)
def hints_months():
    L.hints(
        "months",
        [
            "`years` is het aantal jaren tussen de twee datums, en een jaar heeft 12 maanden. `end[\"month\"]` en `start[\"month\"]` zijn de maanden binnen het jaar, van 1 tot en met 12, en het verschil kan onder nul liggen. Hoeveel maanden komen er van `years`, en hoeveel van de twee maanden?",
            "Controleer met de hand met `months({\"year\": 2025, \"month\": 3}, {\"year\": 2025, \"month\": 9})`: beide datums vallen in 2025, dus is `years` gelijk aan `0`, en van maart tot september is 6 maanden. De check verwacht dus `6`.",
            "`    return 12 * ___ + end[___] - start[___]`",
        ],
        why="`12 * years + end[\"month\"] - start[\"month\"]` telt 12 maanden voor elk jaar, en telt het verschil van de maanden erbij op, en dit verschil kan onder nul liggen. De check laat eerst gevallen zien waarin beide datums in hetzelfde jaar vallen, zodat `end[\"month\"] - start[\"month\"]` op zich pas bij de andere gevallen fout gaat, zoals bij de verboden van de AI Act: van juli 2024 tot februari 2025 is 7 maanden, 12 + 2 - 7, en niet 2 - 7.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Eén wet, of een regel per technologie?

    De EU en China hebben allebei bindende regels voor generatieve AI, en vragen allebei om labels op inhoud van AI. Toch bouwen de twee de regels op een andere manier op.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Wat is het belangrijkste verschil in de opbouw?",
        options={
            "cover": "De Chinese regels gelden alleen voor Chinese bedrijven",
            "right": "De EU heeft één brede wet die alle AI naar risico indeelt; China maakt een gerichte regel per technologie",
            "labels": "Alleen de regels van de EU vragen om labels op inhoud van AI",
            "speed": "De regels van de EU gelden meteen bij de publicatie, terwijl de Chinese regels vier jaar wachten voordat de regels gelden, zodat bedrijven zich kunnen aanpassen",
        },
        correct="right",
        why={
            "right": "Goed: de AI Act dekt AI-systemen in elke sector in één wet, naar risico ingedeeld, terwijl China een regel toevoegt zodra een technologie nieuwe vragen oproept: aanbevelingen, deep synthesis, generatieve AI, AI die zich als een mens gedraagt. Wat maakt een gerichte regel makkelijker, en wat moeilijker?",
            "cover": "De Chinese regels voor generatieve AI gelden voor diensten voor het publiek in China, waar de aanbieder ook vandaan komt. Hoe zijn de regels van de twee opgebouwd?",
            "labels": "Allebei vragen om labels: China vanaf 1 september 2025, de EU vanaf 2 augustus 2026. Hoe zijn de regels van de twee opgebouwd?",
            "speed": "Het is andersom: de Chinese regels gingen binnen enkele maanden gelden, en de AI Act gaat in stappen over vier jaar gelden. Hoe zijn de regels van de twee opgebouwd?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) zag je hoe de EU de AI Act handhaaft, één brede wet; hier zag je twee andere manieren om AI te reguleren: de VS, met bestaande wetten, decreten van de president en wetten van de staten, en China, met een gerichte regel per technologie. Je `agree` vond dat de EU en China het over vier van de zes eigenschappen van de tabel eens zijn, de VS en China over drie, en de EU en de VS over slechts één. Je `must_file` registreerde drie van de zeven diensten. Volgens je `months` gold elke Chinese regel binnen een half jaar na de uitgifte, waar de laatste stap van de AI Act pas 49 maanden na de publicatie komt. In *AI-recht in de Verenigde Staten* kijk je beter naar hoe het Amerikaanse beleid verandert met elke president, en naar de wetten van de staten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_agree, result_months, result_must_file):
    L.wrap_up(result_agree, result_must_file, result_months, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
