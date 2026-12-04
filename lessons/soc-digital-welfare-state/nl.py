# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-digital-welfare-state. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-digital-welfare-state", "nl")
    C = L.checks   # decide, moved en automatic, de gegevens van de les, en de afbeeldingen




@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Predictive policing](/course/open/soc-predictive-policing?lang=nl) en [De toeslagenaffaire en SyRI](/course/open/rai-case-toeslagen-syri?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pai():
    quick_pai = L.choice(
        "quick-pai",
        question="Een voorspelling vindt 50 van de 100 misdrijven van een stad in 50 van de 200 vakjes. Wat geeft `pai(50, 100, 50, 200)`?",
        options={
            "true": "`0.5`",
            "right": "`2.0`: de helft van de misdrijven in een kwart van de stad",
            "rest": "`0.25`",
            "large": "`0.5`, want `pai` geeft het deel van de misdrijven in de vakjes van de voorspelling, 50 van de 100, en de grootte van het gemarkeerde gebied telt niet mee",
        },
        correct="right",
        why={
            "right": "Goed: een deel 0,5 van de misdrijven in een deel 0,25 van de vakjes, twee keer zoveel als de grootte van het gebied zou geven. Kwamen alle misdrijven in de registratie, of alleen de misdrijven op plekken waar de politie zocht?",
            "true": "`0.5` is alleen het deel van de misdrijven. Hoeveel van de stad beslaan de 50 vakjes? Zie [Predictive policing](/course/open/soc-predictive-policing?lang=nl).",
            "rest": "`0.25` is het deel van de stad in de vakjes. Welk deel deel je door dit deel? Zie [Predictive policing](/course/open/soc-predictive-policing?lang=nl).",
            "large": "De index deelt het deel van de misdrijven door het deel van het oppervlak, en zo telt de grootte van het gemarkeerde gebied wel mee. Wat is 0,5 gedeeld door 0,25? Zie [Predictive policing](/course/open/soc-predictive-policing?lang=nl).",
        },
    )
    quick_pai
    return (quick_pai,)


@app.cell(hide_code=True)
def quick_check_score():
    quick_score = L.choice(
        "quick-score",
        question="Op een scorekaart geeft afstand 2 punten, een inkomenswijziging 3 en geen Nederlandse nationaliteit 4, en vanaf 6 punten gaat een aanvraag naar een mens voor controle. Aanvraag A heeft alleen een inkomenswijziging; aanvraag D heeft een inkomenswijziging en een aanvrager zonder Nederlandse nationaliteit. Welke aanvraag gaat naar een controle?",
        options={
            "none": "Geen van beide: beide blijven onder 6 punten",
            "right": "Alleen D: 3 en 4 maken 7 punten, door de nationaliteit",
            "joint": "Allebei",
            "large": "Allebei, want een inkomenswijziging telt op zo'n scorekaart dubbel, één keer voor de wijziging en één keer voor de controle, en zo halen A en D allebei 6 punten",
        },
        correct="right",
        why={
            "right": "Goed: A scoort 3 en D scoort 7, terwijl beide aanvragers hetzelfde deden; alleen de nationaliteit verschilt. Hoe noemde de Autoriteit Persoonsgegevens deze indicator in 2020?",
            "none": "A scoort 3, en D scoort 3 plus 4. Welke van de twee haalt 6? Zie [De toeslagenaffaire en SyRI](/course/open/rai-case-toeslagen-syri?lang=nl).",
            "joint": "A heeft alleen de inkomenswijziging, 3 punten. Haalt A de 6? Zie [De toeslagenaffaire en SyRI](/course/open/rai-case-toeslagen-syri?lang=nl).",
            "large": "Elke kloppende indicator telt één keer mee, met de eigen punten. Wat scoren A en D? Zie [De toeslagenaffaire en SyRI](/course/open/rai-case-toeslagen-syri?lang=nl).",
        },
    )
    quick_score
    return (quick_score,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [De toeslagenaffaire en SyRI](/course/open/rai-case-toeslagen-syri?lang=nl) zag je harde regels en een risicoscore in het Nederlandse stelsel van toeslagen, en in [Predictive policing](/course/open/soc-predictive-policing?lang=nl) voorspellingen die de politie naar de plekken uit de registratie sturen. Deze les kijkt breder: wat verandert er als besluiten over uitkeringen, belastingen en vergunningen van mensen aan een loket naar systemen gaan? Wie ziet nog een ongewoon geval, wie maakt de regels, en wat gebeurt er als niemand kijkt voordat een besluit de deur uitgaat? Daarna reken je het zelf uit: een besluit volgens een regel en door een ambtenaar met ruimte voor een uitzondering, hoeveel besluiten veranderen als een ontwerper één grens verschuift, en de rekening die een systeem zelf verstuurt.

    **Een voorbeeld uit het dagelijks leven.** Aan een loket voor treinkaartjes ziet de medewerker dat je trein vertraging had, en mag je met hetzelfde kaartje mee met de volgende trein. Een kaartautomaat ziet de vertraging niet: de automaat verkoopt je een nieuw kaartje, of niets. Wie beslist over de vertraagde trein als alleen de automaat over is?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_computer = L.guess(
        "computer",
        question="Elk jaar komen er bij de Belastingdienst ongeveer 11 miljoen belastingaangiften binnen. In een hoofdstuk uit 2020 schreven Zouridis, Van Eck en Bovens over het aantal aangiften met een besluit van de computer, zonder ambtenaar. Ongeveer welk deel is dat? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer een tiende",
            "share": "Ongeveer de helft",
            "right": "Ongeveer negen op de tien",
            "none": "Geen enkele: volgens de wet beslist een ambtenaar over elke aangifte, en de computer sorteert alleen de formulieren en rekent de sommen uit",
        },
        reveal="**Ongeveer negen op de tien.** Volgens het hoofdstuk beslist de computer over ongeveer 90% van de 11 miljoen aangiften per jaar. De rest gaat naar een belastingambtenaar, gekozen door een set regels voor het risico op fraude. Hieronder zie je wat zo'n verschuiving doet met de ruimte om te beslissen, en wat er mis kan gaan als een systeem zelf beslist.",
    )
    guess_computer
    return (guess_computer,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Mensen aan het loket.** In een boek uit 1980 beschreef Michael Lipsky de **loketbureaucratie**, in het Engels *street-level bureaucracy*: de werkers in de publieke dienst met direct contact met burgers en met veel ruimte om te beslissen bij het uitvoeren van het werk, van leraren en politieagenten tot maatschappelijk werkers, en ook rechters en advocaten in het algemeen belang. Met deze beslisruimte kunnen deze werkers een ongewoon geval als ongewoon behandelen; dezelfde ruimte laat twee ambtenaren hetzelfde geval soms verschillend beslissen. Volgens Lipsky horen zulke werkers te gelden als makers van beleid, en niet alleen als uitvoerders: de dagelijkse besluiten van deze werkers vormen het beleid dat mensen tegenkomen.

        **Van het loket naar het scherm naar het systeem.** In 2002 beschreven Mark Bovens en Stavros Zouridis hoe informatietechnologie zulke organisaties verandert, met Nederlandse uitvoeringsorganisaties als voorbeelden. Een hoofdstuk uit 2020 van Zouridis, Van Eck en Bovens vat het samen: de ambtenaar aan het loket van gisteren werd een ambtenaar achter een scherm, vooral bezig met het invullen van formulieren, in een schermbureaucratie. In een systeembureaucratie zegt de computer ja of nee, en vormen de mensen die de systemen bouwen en verbeteren de kern van de organisatie, en niet langer de ambtenaren aan het loket. De ruimte om te beslissen verdwijnt niet: de ruimte verschuift naar het ontwerp van de ICT-systemen. In 2014 besliste de computer over 77% van de gevallen van de Nederlandse kinderbijslag, voor bijna 2 miljoen ontvangers. Een regel beslist elk geval op dezelfde manier, en zo spelen de vooroordelen van een individuele ambtenaar geen rol meer; alleen krijgt een ongewoon geval dezelfde regel als elk ander geval, en voor de meeste ICT-systemen is een besluit met terugwerkende kracht lastig.

        **De digitale verzorgingsstaat.** Op 11 oktober 2019 ging een rapport van Philip Alston, de speciale VN-rapporteur voor extreme armoede en mensenrechten, naar de Algemene Vergadering van de VN. Het onderwerp is de **digitale verzorgingsstaat**: volgens het rapport is de digitale verzorgingsstaat in veel landen al werkelijkheid, of in opkomst. Stelsels van sociale zekerheid en bijstand draaien steeds meer op digitale data en technologie, gebruikt om te automatiseren, te voorspellen, te identificeren, te surveilleren, op te sporen, te selecteren en te straffen. Zulke technologie haalt de beslisruimte weg bij menselijke beslissers, en burgers worden steeds zichtbaarder voor de overheid, terwijl de overheid voor de burgers niet zichtbaarder wordt. Het rapport noemt dit een volledige omkering van het oude idee dat de staat verantwoording aflegt aan het individu. Het rapport noemt een stelsel in Australië dat zonder menselijke beslisser automatisch betalingen kan stopzetten, en de zaak van SyRI in Nederland. Volgens een bericht van de rechtenfaculteit van NYU waarschuwde Alston dat landen als zombies een digitale dystopie in dreigen te strompelen.

        **Als een systeem zelf beslist.** In Michigan gebruikte de dienst voor werkloosheidsuitkeringen MiDAS, een systeem van 47 miljoen dollar, en van 1 oktober 2013 tot 7 augustus 2015 besliste MiDAS zonder mens over fraude. Klopten gegevens niet met elkaar, dan stuurde het systeem vragenlijsten naar een elektronische brievenbus op de website voor uitkeringen, met 10 dagen om te antwoorden. Kwam er binnen 10 dagen geen antwoord, dan stelde het systeem automatisch fraude vast. Veel mensen kregen de berichten nooit. De rekening was ongeveer vijf keer de oorspronkelijke uitkering, met terugbetaling en boetes van 400 procent plus rente, geïnd van lonen en belastingteruggaven. Een controle door de staat van een deel van de zaken vond het systeem in 93% van de gevallen fout. In januari 2024 keurde een rechter een schikking van 20 miljoen dollar goed voor ongeveer 3.000 mensen. In Australië legde Robodebt de plicht om te bewijzen of een schuld bestond bij de mensen met een uitkering, in plaats van bij Centrelink, de uitkeringsdienst; op 7 juli 2023 noemde een koninklijke onderzoekscommissie het systeem een grof en wreed mechanisme, niet rechtvaardig en niet wettig.

        **Wat het betekent.** Een systeem kan consequenter zijn dan een mens aan een loket, en gelijke gevallen gelijk behandelen. Maar de ruimte om te beslissen verschuift naar de mensen die de regels schrijven en de grenzen kiezen, buiten het zicht van de mensen over wie de besluiten gaan. Een ongewoon geval krijgt dezelfde regel als elk ander geval; een fout in een regel herhaalt zich voor iedereen die de regel raakt; een afwijking of zwijgen kan tellen als schuld; en de plicht om te bewijzen verschuift naar de burger. Voordat een overheid een systeem laat beslissen, helpen vier vragen: wie ziet nog een ongewoon geval; wie koos de regels en de grenzen, en wie controleert deze keuzes; kan iemand de eigen kant uitleggen voordat het systeem iets doet; en hoe snel wordt een fout besluit hersteld, voor iedereen die het besluit trof?

        **Van data naar code.** `decide(income, limit, unusual, official)` geeft of een aanvraag wordt toegekend: volgens de regel, of door een uitzondering van een ambtenaar voor een ongewoon geval. `moved(incomes, old, new)` geeft hoeveel besluiten veranderen als de ontwerper van een systeem de grens van `old` naar `new` verschuift. `automatic(owed, mismatch, answered)` geeft de rekening die een systeem zelf verstuurt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan drie soorten bureaucratie, met de plek van de ruimte om te beslissen. In het midden twee delen van de besluiten van de computer in Nederland. Onderaan de stappen van MiDAS, en het deel van de vaststellingen met een fout volgens een controle.

        **De gegevens in code.** `C.APPLICANTS` bevat vijf verzonnen aanvragers, elk als een lijst met het inkomen en of het geval ongewoon is, zoals `[1210, True]`, en `C.LIMIT` bevat de verzonnen grens, `1200`. `C.INCOMES` bevat acht verzonnen inkomens, en `C.OLD` en `C.NEW` een oude en een nieuwe grens, `1200` en `1250`. `C.CLAIMANTS` bevat vijf verzonnen ontvangers van een uitkering, elk als een lijst met wat de ontvanger terug moet betalen, of de gegevens niet kloppen, en of de ontvanger antwoordde, zoals `[1000, True, False]`. `C.decide`, `C.moved` en `C.automatic` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **loketbureaucratie** | loo-KET-buu-roo-kraa-tsie | de werkers in de publieke dienst met direct contact met burgers en met ruimte om elk geval zelf te beslissen, zoals ambtenaren aan een loket, politieagenten en maatschappelijk werkers; in het Engels *street-level bureaucracy* | `C.decide` |
        | **digitale verzorgingsstaat** | die-gie-TAA-luh vur-ZOR-ghings-staat | een verzorgingsstaat waarin uitkeringen, controles en sancties steeds meer via digitale systemen en algoritmes lopen | `C.automatic` |
        """),
        L.watch_out("Een systeem met dezelfde behandeling voor elk geval is daarmee nog niet neutraal: de keuzes kwamen van de mensen achter de regels en de grenzen, buiten het zicht."),
        L.watch_out("Het deel van de besluiten van een computer zegt niets over hoe vaak de computer gelijk heeft: MiDAS besliste zelf, en een controle vond 93 van elke 100 vaststellingen fout."),
        L.watch_out("Zwijgen is geen bewijs: wie een vragenlijst nooit opende of nooit kreeg, pleegde daarmee geen fraude."),
        L.watch_out("Beslisruimte werkt twee kanten op: een ambtenaar kan een ongewoon geval helpen, en kan ook twee gelijke gevallen verschillend behandelen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je een systeem voor besluiten over uitkeringen, belastingen of vergunningen:

        1. Zoek uit wat het systeem zelf beslist, en wat naar een mens gaat.
        2. Vraag wie de regels schreef en de grenzen koos, en wie deze keuzes controleert.
        3. Vraag wat er met een ongewoon geval gebeurt: wie het geval kan zien, en wie een uitzondering kan maken.
        4. Vraag wat het systeem doet bij een afwijking of zwijgen, en of een mens kijkt voordat er een rekening, een stopzetting of een boete komt.
        5. Vraag wie wat moet bewijzen, en hoe iemand de eigen kant kan uitleggen en bezwaar kan maken.
        6. Vraag hoe een fout besluit wordt hersteld, ook maanden later, en voor iedereen die dezelfde regel trof.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Kent een systeem zonder ambtenaar een aanvraag toe met een inkomen van 1500 boven een grens van 1200, bij een ongewoon geval? Hoeveel van de acht verzonnen inkomens krijgen een ander besluit als de grens van 1200 naar 1250 gaat? En welke rekening krijgt iemand met een schuld van 2500, als de gegevens niet kloppen en er geen antwoord kwam? De cel laat `C.decide(1500, 1200, True, False)`, `C.moved(C.INCOMES, 1200, 1250)` en `C.automatic(2500, True, False)` zien. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.decide(1500, 1200, True, False))
    print(C.moved(C.INCOMES, 1200, 1250))
    print(C.automatic(2500, True, False))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `False`: zonder ambtenaar wijst het systeem het ongewone geval af, terwijl een ambtenaar het geval had kunnen toekennen. `4`: een verschuiving van de grens met 50 verandert 4 van de 8 besluiten in één keer, allemaal door wie het getal koos. `12500`: iemand met een schuld van 2500 krijgt een rekening van vijf keer zoveel, zonder dat iemand naar het geval kijkt. In Oefening 1 schrijf je `decide`; in Oefening 2 `moved`; en in Oefening 3 `automatic`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_decide():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het loket of het systeem?

        `decide(income, limit, unusual, official)` geeft of een aanvraag wordt toegekend, `True` of `False`. `income` is het inkomen van de aanvrager en `limit` de inkomensgrens van de regel; `unusual` is `True` bij een ongewoon geval, zoals een eenmalige betaling die het inkomen boven de grens duwde; en `official` is `True` als een ambtenaar aan een loket beslist, en `False` als een systeem zelf beslist. De eerste test keurt elk inkomen tot de grens goed. De tweede test is voor de uitzondering: een ambtenaar mag een ongewoon geval boven de grens toekennen, en een systeem doet dat nooit. Vervang de `...` door deze test: `and` klopt als beide kanten kloppen.

        De check roept `decide(1210, 1200, True, True)` aan, met als uitkomst `True`. Dan `decide(1210, 1200, True, False)`, met als uitkomst `False`. Dan meer aanvragers, waaronder een ambtenaar bij een geval zonder iets ongewoons, zoals `decide(1201, 1200, False, True)`.
        """),
        L.task("Laat de tweede test kloppen als een ambtenaar beslist en het geval ongewoon is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_decide():
    box_decide = L.code_box("decide", lines=7)
    box_decide
    return (box_decide,)


@app.cell(hide_code=True)
def check_decide(box_decide):
    result_decide = L.check("decide", box_decide.value)
    result_decide
    return (result_decide,)


@app.cell(hide_code=True)
def hints_decide():
    L.hints(
        "decide",
        [
            "De uitzondering vraagt twee dingen tegelijk: `official` is waar, want een ambtenaar beslist, en `unusual` is waar, want het geval is ongewoon. Welk woord verbindt twee tests zodat beide moeten kloppen?",
            "Controleer met de hand: in `decide(1210, 1200, True, True)` ligt 1210 boven de grens, en een ambtenaar ziet een ongewoon geval, met als uitkomst `True`. Een verborgen geval is `decide(1201, 1200, False, True)`: wel een ambtenaar, en toch een geval zonder iets ongewoons, en zo `False`.",
            "`    if official and ___:`",
        ],
        why="`official and unusual` klopt alleen als een ambtenaar beslist en het geval ongewoon is: de uitzondering die een mens kan maken, en een regel in een systeem niet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_moved():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Eén getal, veel besluiten

        `moved(incomes, old, new)` geeft hoeveel besluiten veranderen als de ontwerper van een systeem de inkomensgrens van `old` naar `new` verschuift, een hogere grens. `incomes` is een lijst met de inkomens van de aanvragers. Een inkomen tot `old` werd al toegekend, en een inkomen boven `new` blijft afgewezen; het besluit verandert voor een inkomen boven `old` en hoogstens `new`. `count` begint bij 0, en de loop gaat met `income` door de lijst. Vervang de `...` door de test voor een inkomen met een ander besluit: `and` verbindt twee vergelijkingen, en `<=` klopt als het linker getal hoogstens het rechter getal is.

        De check roept `moved([1150, 1210, 1250, 1300, 1190], 1200, 1250)` aan, met als uitkomst `2`. Dan `moved([980, 1020, 1100, 1300], 1000, 1200)`, met als uitkomst `2`. Dan meer lijsten, waaronder een inkomen precies op de oude grens, zoals `moved([1000, 1000, 1001], 1000, 1100)`.
        """),
        L.task("Laat de test kloppen voor een inkomen boven `old` en hoogstens `new`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_moved():
    box_moved = L.code_box("moved", lines=7)
    box_moved
    return (box_moved,)


@app.cell(hide_code=True)
def check_moved(box_moved):
    result_moved = L.check("moved", box_moved.value)
    result_moved
    return (result_moved,)


@app.cell(hide_code=True)
def hints_moved():
    L.hints(
        "moved",
        [
            "Het besluit verandert voor een `income` boven `old`, en hoogstens `new`: twee vergelijkingen die allebei moeten kloppen. Hoe schrijf je boven met `>`, en hoogstens met `<=`?",
            "Controleer met de hand: in `moved([1150, 1210, 1250, 1300, 1190], 1200, 1250)` liggen 1210 en 1250 boven 1200 en hoogstens op 1250, met als uitkomst `2`. Een verborgen geval is `moved([1000, 1000, 1001], 1000, 1100)`: de twee inkomens van 1000 waren al toegekend, en zo verandert alleen 1001, `1`.",
            "`        if income > old and income <= ___:`",
        ],
        why="`income > old and income <= new` klopt voor een inkomen met een afwijzing onder de oude grens en een toekenning onder de nieuwe grens: één getal van een ontwerper verandert al deze besluiten in één keer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_automatic():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een rekening zonder mens

        `automatic(owed, mismatch, answered)` geeft de rekening die een systeem als MiDAS zelf verstuurt. `owed` is wat iemand terug moet betalen als de claim klopt, `mismatch` is `True` als de gegevens van de persoon en van de werkgever niet overeenkomen, en `answered` is `True` als de persoon de vragenlijst op tijd beantwoordde. Kloppen de gegevens niet en kwam er geen antwoord, dan rekent het systeem de terugbetaling plus een boete van 400 procent, `owed + owed * 4`; anders verstuurt het systeem zelf geen rekening, `0`. Vervang de `...` door deze test: `not` maakt van `True` een `False`, en van `False` een `True`.

        De check roept `automatic(1000, True, False)` aan, met als uitkomst `5000`. Dan `automatic(1000, True, True)`, met als uitkomst `0`. Dan meer ontvangers, waaronder gegevens die wel kloppen, zoals `automatic(800, False, False)`.
        """),
        L.task("Laat de test kloppen als de gegevens niet kloppen en de persoon niet antwoordde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_automatic():
    box_automatic = L.code_box("automatic", lines=5)
    box_automatic
    return (box_automatic,)


@app.cell(hide_code=True)
def check_automatic(box_automatic):
    result_automatic = L.check("automatic", box_automatic.value)
    result_automatic
    return (result_automatic,)


@app.cell(hide_code=True)
def hints_automatic():
    L.hints(
        "automatic",
        [
            "Het systeem stuurt een rekening als twee dingen tegelijk kloppen: `mismatch` is waar, en `answered` is onwaar. Hoe test je dat iets niet klopt?",
            "Controleer met de hand: in `automatic(1000, True, False)` kloppen de gegevens niet en kwam er geen antwoord, en zo is de rekening 1000 plus 4 keer 1000, `5000`. Een verborgen geval is `automatic(800, False, False)`: geen antwoord, terwijl de gegevens kloppen, en zo `0`.",
            "`    if mismatch and not ___:`",
        ],
        why="`mismatch and not answered` klopt als de gegevens niet kloppen en er geen antwoord kwam: zwijgen telt als fraude, en niemand kijkt naar het geval.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Oefening 4. Voordat het systeem beslist

    Een gemeente wil een systeem voor besluiten over aanvragen voor bijzondere bijstand, met een automatische brief met een boete als de gegevens van een aanvrager niet overeenkomen met de gegevens van een andere instantie. De verkoper zegt dat het systeem in 95 van elke 100 tests gelijk heeft.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="Wat moet de gemeente als eerste inbouwen?",
        options={
            "tests": "Meer tests, tot het systeem in 99 van elke 100 gevallen gelijk heeft",
            "right": "Een mens die naar het geval kijkt voordat er een afwijzing of een boete komt, en een manier voor de aanvrager om eerst uitleg te geven",
            "approve": "Een regel die elke aanvrager precies hetzelfde behandelt, zodat geen ambtenaar een uitzondering kan maken",
            "tool": "Een brief die de aanvrager binnen 30 dagen na het besluit over de boete vertelt, met de redenen van het systeem en een adres voor vragen, zodat de aanvrager achteraf kan betalen of bezwaar kan maken",
        },
        correct="right",
        why={
            "right": "Goed: een mens kan een ongewoon geval zien, en dankzij de uitleg vooraf beslist het systeem niet op alleen een afwijking of zwijgen. Wie controleert de regels en de grenzen van het systeem?",
            "tests": "Ook 99 van de 100 goed laat tussen duizenden aanvragers veel foute besluiten over, en een test ziet geen ongewoon geval. Wat gebeurt er met de aanvragers met een fout besluit van het systeem?",
            "approve": "Elke aanvrager hetzelfde behandelen doet het systeem al; de uitzondering voor een ongewoon geval komt van een ambtenaar. Wie ziet zo'n geval dan nog?",
            "tool": "Een brief na het besluit laat de boete staan tot de aanvrager bezwaar maakt, en legt de bewijslast bij de aanvrager. Wat had MiDAS nodig gehad voordat een rekening de deur uitging?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Predictive policing](/course/open/soc-predictive-policing?lang=nl) zag je voorspellingen die de politie naar de plekken uit de registratie sturen, en in [De toeslagenaffaire en SyRI](/course/open/rai-case-toeslagen-syri?lang=nl) harde regels en een risicoscore in het Nederlandse stelsel van toeslagen. Hier zag je wat er verandert als besluiten van het loket naar het systeem gaan: de ruimte om te beslissen verschuift naar de mensen die de regels ontwerpen. Jouw `decide` liet zien dat alleen een ambtenaar de twee ongewone gevallen toekent. Jouw `moved` liet zien dat één grens in één keer 4 van de 8 besluiten verandert. En jouw `automatic` liet een rekening van vijf keer de schuld zien, zonder dat iemand naar het geval keek. Hierna komt op de route van dit domein *Vertrouwen, hype en publiek begrip*: hoeveel mensen AI vertrouwen, en hoe hype bepaalt wat mensen van AI verwachten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_automatic, result_decide, result_moved):
    L.wrap_up(result_decide, result_moved, result_automatic, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
