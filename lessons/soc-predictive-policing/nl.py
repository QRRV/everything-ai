# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-predictive-policing. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-predictive-policing", "nl")
    C = L.checks   # pai, recorded en patrol, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_false():
    quick_false = L.choice(
        "quick-false",
        question="Bij een wedstrijd scant een camera 200.000 gezichten, en 100 daarvan horen bij mensen op de zoeklijst. Wat geeft `false_matches(200000, 100, 0.001)`, met een kans van 1 op 1000 op een valse match?",
        options={
            "true": "`200`",
            "right": "`199.9`: één op de duizend andere gezichten",
            "rest": "`100`",
            "large": "`200`, want `false_matches` neemt één op de duizend van alle 200.000 gezichten van de camera, met de gezichten van de mensen op de zoeklijst erbij",
        },
        correct="right",
        why={
            "right": "Goed: de 199.900 gezichten van mensen buiten de zoeklijst geven één valse match op de duizend, ongeveer 200 foute meldingen, twee keer zoveel als de gezichten waar de camera naar zoekt. Wie controleert elke melding voordat de politie iets doet?",
            "true": "`200` is één op de duizend van alle gezichten. Kan het gezicht van iemand op de zoeklijst een valse match geven? Zie [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl).",
            "rest": "`100` is het aantal gezichten op de zoeklijst. Hoeveel van de andere gezichten matcht het systeem per vergissing? Zie [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl).",
            "large": "Alleen de gezichten van mensen buiten de zoeklijst kunnen een valse match geven. Hoeveel van zulke gezichten scant de camera? Zie [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl).",
        },
    )
    quick_false
    return (quick_false,)


@app.cell(hide_code=True)
def quick_check_creep():
    quick_creep = L.choice(
        "quick-creep",
        question="Gegevens om contacten op te sporen worden vier keer gebruikt: drie keer om contacten op te sporen, en één keer in een moordzaak. Wat geeft `creep(\"tracing\", [\"tracing\", \"tracing\", \"murder\", \"tracing\"])`?",
        options={
            "true": "`0.75`",
            "right": "`0.25`: één van de vier keer gebruik valt buiten het doel",
            "none": "`1`",
            "large": "`0.75`, want `creep` geeft het deel van het gebruik voor het opsporen van contacten, drie van de vier keer, het doel van de verzamelde gegevens",
        },
        correct="right",
        why={
            "right": "Goed: één van de vier keer gebruik gaat niet over het opsporen van contacten, een kwart. Wat deed Singapore in februari 2021 om zulk gebruik te beperken?",
            "true": "`0.75` is het deel van het gebruik voor het opsporen van contacten, het doel. Welk gebruik telt `creep`? Zie [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl).",
            "none": "`1` zou betekenen dat geen enkel gebruik contacten opspoort. Hoeveel van de vier keer gebruik wijken af van het doel? Zie [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl).",
            "large": "`creep` telt het gebruik dat afwijkt van het doel, en niet het gebruik voor het doel. Hoeveel van de vier keer wijken af? Zie [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl).",
        },
    )
    quick_creep
    return (quick_creep,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl) zag je dat camera's met een scan van een hele menigte veel foute meldingen geven, en dat systemen afdrijven van het doel van het begin. Deze les gaat over software zonder camera: software om te voorspellen waar misdaad zal plaatsvinden, of wie een misdrijf zal plegen, zodat de politie daar kan surveilleren. Zo'n voorspelling klinkt neutraal: de software volgt alleen de data. Alleen: welke data, verzameld door wie, en hoe toets je of een voorspelling iets waard was? Daarna reken je het zelf uit: de index die vergelijkt wat een voorspelling vindt met de grootte van het gemarkeerde gebied, hoeveel misdrijven in de registratie komen met en zonder surveillance, en hoe een kleine voorsprong in de registratie groeit als de politie de registratie volgt.

    **Een voorbeeld uit het dagelijks leven.** Een supermarkt zet de enige beveiliger elke dag in het gangpad met de meeste geregistreerde diefstallen van gisteren. De beveiliger betrapt daar dieven, en zo houdt dat gangpad de meeste geregistreerde diefstallen, en blijft de beveiliger daar staan. In de andere gangpaden gaan de diefstallen ongezien door. Heeft het gangpad met de meeste geregistreerde diefstallen ook de meeste diefstallen?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_plainfield = L.guess(
        "plainfield",
        question="In 2018 maakte de software van Geolitica, toen nog PredPol, 23.631 voorspellingen voor de politie van Plainfield, een stad in New Jersey: elke voorspelling een klein vak op de kaart met een grote kans op een misdrijf tijdens een dienst. Journalisten van The Markup vergeleken de voorspellingen met de misdrijven die bij de politie gemeld waren. Welk deel van de voorspellingen klopte ongeveer met een misdrijf van de voorspelde soort? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer de helft",
            "tenth": "Ongeveer één op de tien",
            "right": "Minder dan één op de honderd",
            "none": "Ongeveer een derde, want de vakken kwamen op de plekken met de meeste eerdere meldingen, en zo zou bijna elke dienst een misdrijf zien in minstens één van de vakken",
        },
        reveal="**Minder dan één op de honderd.** Volgens The Markup klopten minder dan 100 voorspellingen met een misdrijf van de voorspelde soort dat later ook bij de politie gemeld werd. Elk vak besloeg alleen een klein deel van de stad, en zo laat een klein aandeel nog niet zien dat de voorspellingen nutteloos waren. Hieronder zie je een index die rekening houdt met de grootte van het gebied, en waarom de registratie zelf een deel van het probleem is.",
    )
    guess_plainfield
    return (guess_plainfield,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Misdaad voorspellen.** **Predictive policing** is het gebruik van data en algoritmes om te voorspellen waar misdaad zal plaatsvinden, of wie een misdrijf zal plegen, zodat de politie mensen gericht kan inzetten. Sommige systemen voorspellen plekken en tijden; andere systemen voorspellen personen. PredPol ontstond in 2010; volgens The Markup verwerkt de software gegevens uit politierapporten over misdrijven, en elke voorspelling was een vak van ongeveer 500 bij 500 voet, zo'n 150 meter, voor één van de vier diensten van een dag. In 2011 begon de politie van Los Angeles als een van de eerste klanten met het programma, en in 2021 nam het bedrijf de naam Geolitica aan. In Nederland gebruikte de politie vanaf oktober 2015 het Criminaliteits Anticipatie Systeem (CAS): het CAS verdeelde het gebied van een politieteam in vakken van 125 bij 125 meter, om de hoeveelheid misdaad in een buurt te voorspellen, uit registraties van de politie op basis van aangiften en meldingen van burgers.

        **Een voorspelling toetsen.** Hoe weet je of een voorspelling iets waard was? The Markup, een nieuwssite, toetste 23.631 voorspellingen van Geolitica voor de politie van Plainfield, van 25 februari tot 18 december 2018. Een voorspelling telde als succes bij een gemeld misdrijf van de voorspelde soort, in het vak en tijdens de dienst van de voorspelling. Minder dan 100 voorspellingen klopten met een misdrijf van de voorspelde soort dat later ook bij de politie gemeld werd: een succespercentage van minder dan een half procent. Voor overvallen en zware mishandelingen was het 0,6 procent, en voor inbraken 0,1 procent. Een kapitein van de politie van Plainfield, David Guarino, dacht dat de politie de software weinig of helemaal niet gebruikte. Toch zegt een klein succespercentage alleen weinig: een vak beslaat een klein deel van de stad, en een voorspelling voor de hele stad zou altijd slagen.

        **De prediction accuracy index.** In een artikel uit 2008 testten Chainey, Tompson en Uhlig kaarten met hotspots van misdaad op gegevens van Camden en Islington, in Londen, en introduceerden de **prediction accuracy index** (PAI): het deel van de misdrijven in de gebieden van een voorspelling, gedeeld door het deel van het onderzoeksgebied dat deze gebieden beslaan. Volgens de auteurs geeft 100% van de misdrijven in 100% van het gebied een PAI van 1, en 25% van de misdrijven in 50% van het gebied een PAI van 0,5; 80% van de misdrijven in 40% van het gebied geeft 2. Een index boven 1 betekent dat de voorspelling meer misdaad vindt dan de grootte van het gebied gemiddeld zou geven; onder 1 doet de voorspelling het slechter dan willekeurige vakjes.

        **Wat de registratie laat zien.** Een voorspelling leert van geregistreerde misdaad, en wordt getoetst aan geregistreerde misdaad. Veel misdrijven komen alleen in de registratie na een aangifte, of als de politie het misdrijf ziet; van drugsgebruik doet bijvoorbeeld bijna niemand aangifte. Lum en Isaac vergeleken de drugsmisdrijven in de registratie van de politie van Oakland, in Californië, uit 2010 met schattingen van drugsgebruik uit de National Survey on Drug Use and Health van 2011. Volgens Science News laat de kaart op basis van dat gezondheidsonderzoek drugsgebruik over de hele stad verspreid zien. Een algoritme voor voorspellingen op basis van de registratie had de politie ongeveer twee keer zo vaak naar zwarte als naar witte inwoners gestuurd, terwijl de schattingen van drugsgebruik voor beide groepen ongeveer gelijk waren.

        **Een kringloop op hol.** Stuurt een voorspelling de politie steeds naar dezelfde plekken, dan registreert de politie daar meer misdaad, en de volgende voorspelling leert van deze registratie. Ensign en anderen beschreven het in 2018: ontdekte misdrijven, zoals aantallen arrestaties, gaan terug in het model, en het proces begint opnieuw. Zo'n feedback loop kan op hol slaan, en dan stuurt het systeem de politie steeds terug naar dezelfde buurten, wat de echte hoeveelheid misdaad ook is.

        **Systemen die stopten.** In maart 2019 vond een interne audit bij de politie van Los Angeles te weinig gegevens om te zeggen of PredPol misdaad verminderde. In april 2020 liet de politie het contract van negen jaar met PredPol aflopen, met de kosten tijdens de coronapandemie als reden. Santa Cruz, in Californië, was in 2017 al gestopt, en op 23 juni 2020 verbood de gemeenteraad predictive policing unaniem; volgens de korpschef, Andy Mills, bracht predictive policing agenten na verloop van tijd in conflict met de buurten, waar samenwerking nodig was. Geolitica stopte eind 2023. De Nederlandse politie stopte op 1 december 2025 met het CAS: de meerwaarde voor het werk op straat was onduidelijk, en duidelijke doelen en meetbare criteria voor succes ontbraken. In een rapport van 18 mei 2022 had de Algemene Rekenkamer al gevonden dat het CAS niet aan basiseisen voldeed; onder meer een controle op mogelijke vooroordelen ontbrak.

        **Wat de AI Act zegt.** Sinds 2 februari 2025 verbiedt punt d van artikel 5, lid 1, van de AI Act AI-systemen voor risicobeoordelingen van personen, om het risico te voorspellen dat iemand een misdrijf pleegt, als zo'n beoordeling alleen berust op profilering, of op persoonlijkheidstrekken en eigenschappen van een persoon. Het verbod geldt niet voor systemen ter ondersteuning van een beoordeling door een mens van de betrokkenheid van iemand bij een misdrijf, als deze beoordeling al berust op objectieve en controleerbare feiten. Volgens de richtsnoeren van de Europese Commissie valt het voorspellen van misdaad op plekken, zonder profilering van personen, buiten het verbod; zoals het Future of Privacy Forum schrijft, verbiedt de AI Act het voorspellen van misdaad niet helemaal. PredPol en het CAS maakten voorspellingen van plekken, en deze voorspellingen vallen niet onder dit verbod.

        **Wat het betekent.** Als een politiekorps software wil om misdaad te voorspellen, helpen vijf vragen: voorspelt de software plekken of personen, en uit welke data; welke misdrijven komen in de registratie, en welke blijven erbuiten; hoe is de software getoetst, met een index die rekening houdt met de grootte van het gebied, en met misdrijven buiten de vondsten van de surveillance zelf; wat doet de politie met een voorspelling, en verandert dat de volgende registratie; en waren er duidelijke doelen, gemeten voor en na de invoering?

        **Van data naar code.** `pai(hits, crimes, area, total)` geeft de prediction accuracy index van een voorspelling: `hits` van de `crimes` vielen in de gemarkeerde vakjes, en deze vakjes zijn `area` van alle `total` vakjes. `recorded(crimes, patrolled, reported, seen)` geeft hoeveel van de misdrijven in een wijk in de registratie komen. `patrol(a, b, days, found)` geeft de geregistreerde misdaad van twee wijken, als de politie elke dag surveilleert in de wijk met de meeste geregistreerde misdaad.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de voorspellingen voor Plainfield als één balk: minder dan 100 van de 23.631 klopten met een misdrijf. In het midden de prediction accuracy index van drie voorbeelden van Chainey, Tompson en Uhlig. Onderaan drie systemen voor voorspellingen, van begin tot eind.

        **De gegevens in code.** `C.FORECASTS` bevat vijf verzonnen voorspellingen, elk als een lijst van `hits`, `crimes`, `area` en `total`, zoals `[25, 100, 100, 200]`: het eerste voorbeeld van Chainey en anderen, in vakjes. `C.DISTRICTS` bevat vijf verzonnen wijken, elk als een lijst met de misdrijven, wel of geen surveillance, en de twee delen, zoals `[40, True, 0.5, 0.3]`. `C.START` bevat de geregistreerde misdrijven van twee verzonnen wijken A en B aan het begin, `(10, 12)`, en `C.PLAINFIELD` het aantal voorspellingen voor Plainfield en de grens voor het aantal voorspellingen met een misdrijf, `(23631, 100)`. `C.pai`, `C.recorded` en `C.patrol` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **predictive policing** | pruh-DIK-tiv puh-LIE-sing | het gebruik van data en algoritmes om te voorspellen waar misdaad zal plaatsvinden, of wie een misdrijf zal plegen, zodat de politie mensen gericht kan inzetten | `C.PLAINFIELD` |
        | **prediction accuracy index** | pruh-DIK-sjun EK-juu-ruh-sie IN-deks | het deel van de misdrijven in de gebieden van een voorspelling, gedeeld door het deel van het oppervlak van deze gebieden; 1 betekent evenveel misdaad als oppervlak | `C.pai` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les geeft de regels in het kort, zoals de regels op 4 december 2026 waren, en laat veel weg van wat juristen afwegen."),
        L.watch_out("Een voorspelling getoetst aan geregistreerde misdaad wordt getoetst aan een registratie met een bijdrage van de voorspelling zelf: waar de politie kijkt, vindt de politie meer."),
        L.watch_out("Een klein succespercentage zegt op zich weinig: een voorspelling voor een piepklein gebied mist de meeste misdrijven, en een voorspelling voor de hele stad vindt alle misdrijven. De index vergelijkt beide delen."),
        L.watch_out("De AI Act verbiedt voorspellingen over personen op basis van alleen een profiel; een voorspelling van plekken valt buiten dat verbod, en is daarmee nog niet juist of rechtvaardig."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je software om misdaad te voorspellen:

        1. Zoek uit wat de software voorspelt: plekken en tijden, of personen, en wat de politie met elke voorspelling doet.
        2. Vraag van welke data de software leert, en welke misdrijven in de registratie komen: met een aangifte, of gevonden door surveillance.
        3. Vraag hoe de software getoetst is: met een index die rekening houdt met de grootte van het gemarkeerde gebied, zoals de PAI.
        4. Vraag of de toetsen misdrijven gebruikten buiten de vondsten van de surveillance zelf.
        5. Vraag of de voorspellingen de politie steeds naar dezelfde plekken terugsturen, en wat deze kringloop doorbreekt.
        6. Vraag welke doelen er waren, gemeten voor en na de invoering, en wie beslist over stoppen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat is de index van een voorspelling met 30 van de 120 misdrijven in 10 van de 400 vakjes van een stad? Hoeveel misdrijven komen in de registratie van een wijk met 40 misdrijven en surveillance, met een aangifte voor een deel 0,5 en een extra deel 0,3 dat de politie ontdekt? En waar staan de geregistreerde misdrijven van de twee verzonnen wijken na 30 dagen, met 1 misdrijf per dag? De cel laat `C.pai(30, 120, 10, 400)`, `C.recorded(40, True, 0.5, 0.3)` en `C.patrol(10, 12, 30, 1)` zien. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.pai(30, 120, 10, 400))
    print(C.recorded(40, True, 0.5, 0.3))
    print(C.patrol(10, 12, 30, 1))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `10.0`: de voorspelling vindt een kwart van de misdrijven in een veertigste van de stad, tien keer zoveel als de grootte van het gebied zou geven. `32.0`: met surveillance komen 32 van de 40 misdrijven in de registratie; zonder surveillance zouden het er 20 zijn. `[10, 42]`: na 30 dagen heeft wijk B 42 geregistreerde misdrijven en A nog steeds 10, bij evenveel echte misdaad in beide wijken. In Oefening 1 schrijf je `pai`; in Oefening 2 `recorded`; en in Oefening 3 `patrol`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_pai():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe goed is een voorspelling?

        `pai(hits, crimes, area, total)` geeft de prediction accuracy index van een voorspelling. `hits` is het aantal misdrijven in de vakjes van de voorspelling, `crimes` het aantal misdrijven in de hele stad, `area` het aantal gemarkeerde vakjes en `total` het aantal vakjes van de stad. `found` is het deel van de misdrijven in de gemarkeerde vakjes, en `covered` het deel van de stad in deze vakjes. Vervang de `...` door de index: `/` deelt het ene getal door het andere.

        De check roept `pai(25, 100, 100, 200)` aan, met als uitkomst `0.5`. Dan `pai(80, 100, 80, 200)`, met als uitkomst `2`. Dan meer voorspellingen, waaronder een voorspelling zonder één gevonden misdrijf, zoals `pai(0, 50, 5, 100)`.
        """),
        L.task("Laat de functie het deel van de misdrijven delen door het deel van het oppervlak."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pai():
    box_pai = L.code_box("pai", lines=5)
    box_pai
    return (box_pai,)


@app.cell(hide_code=True)
def check_pai(box_pai):
    result_pai = L.check("pai", box_pai.value)
    result_pai
    return (result_pai,)


@app.cell(hide_code=True)
def hints_pai():
    L.hints(
        "pai",
        [
            "De index vergelijkt twee delen: `found`, het deel van de misdrijven in de gemarkeerde vakjes, en `covered`, het deel van de stad in deze vakjes. Welk van de twee komt boven de deelstreep, zodat veel misdrijven in een klein gebied een hoog getal geven?",
            "Controleer met de hand: in `pai(25, 100, 100, 200)` vindt de voorspelling 25 van de 100 misdrijven, een deel 0,25, in 100 van de 200 vakjes, een deel 0,5; 0,25 gedeeld door 0,5 geeft `0.5`. Een verborgen geval is `pai(7, 21, 25, 100)`: een derde van de misdrijven in een kwart van de vakjes, ongeveer `1.3333`.",
            "`    return found / ___`",
        ],
        why="`found / covered` deelt het deel van de misdrijven door het deel van het oppervlak: 1 als beide delen gelijk zijn, en boven 1 als de voorspelling meer misdaad vindt dan het gebied zou geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recorded():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat komt er in de registratie?

        `recorded(crimes, patrolled, reported, seen)` geeft hoeveel van de misdrijven in een wijk in de registratie van de politie komen. `crimes` is het aantal misdrijven in de wijk, `patrolled` is `True` bij surveillance door de politie in de wijk, `reported` is het deel van de misdrijven met een aangifte, en `seen` het extra deel van alle misdrijven dat de politie op surveillance ontdekt, zonder aangifte. `share` begint als `reported`; binnen `if patrolled:` moet `share` het deel met surveillance worden. Vervang de `...` door dat deel: `+` telt twee getallen op.

        De check roept `recorded(100, False, 0.5, 0.3)` aan, met als uitkomst `50`. Dan `recorded(100, True, 0.5, 0.3)`, met als uitkomst `80`. Dan meer wijken, waaronder drugsmisdrijven zonder aangifte, zoals `recorded(40, True, 0.0, 0.6)`.
        """),
        L.task("Laat `share` bij surveillance het deel met een aangifte en het deel van de surveillance samen bevatten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_recorded():
    box_recorded = L.code_box("recorded", lines=6)
    box_recorded
    return (box_recorded,)


@app.cell(hide_code=True)
def check_recorded(box_recorded):
    result_recorded = L.check("recorded", box_recorded.value)
    result_recorded
    return (result_recorded,)


@app.cell(hide_code=True)
def hints_recorded():
    L.hints(
        "recorded",
        [
            "Bij surveillance hoort `share` de misdrijven met een aangifte te bevatten, een deel `reported`, en bovenop deze misdrijven de vondsten van de surveillance, een deel `seen`. Hoe tel je twee delen samen?",
            "Controleer met de hand: in `recorded(100, True, 0.5, 0.3)` komt voor de helft van de 100 misdrijven een aangifte, en de surveillance vindt er nog 30, met als uitkomst `80`. Een verborgen geval is `recorded(40, True, 0.0, 0.6)`: niemand doet aangifte, en de surveillance vindt 60 procent van 40 misdrijven, `24`.",
            "`        share = reported + ___`",
        ],
        why="`reported + seen` is het deel met surveillance: de misdrijven met een aangifte, en de vondsten van de surveillance erbovenop.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_patrol():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Waar gaat de surveillance heen?

        `patrol(a, b, days, found)` volgt twee wijken met evenveel echte misdaad. `a` en `b` zijn de aantallen geregistreerde misdrijven in wijk A en wijk B aan het begin. Elke dag surveilleert de politie in de wijk met de meeste geregistreerde misdaad, en registreert daar `found` misdrijven extra; in de andere wijk blijven deze misdrijven buiten de registratie. De loop draait één keer voor elk van de `days` dagen: `for day in range(days):`. Bij evenveel geregistreerde misdaad in beide wijken gaat de politie naar A. Vervang de `...` door de test voor een wijk A met minstens zoveel geregistreerde misdaad als B: `>=` klopt als het linker getal minstens zo groot is als het rechter getal.

        De check roept `patrol(12, 10, 5, 2)` aan, met als uitkomst `[22, 10]`. Dan `patrol(10, 12, 5, 2)`, met als uitkomst `[10, 22]`. Dan meer wijken, waaronder een gelijke stand, zoals `patrol(10, 10, 4, 1)`.
        """),
        L.task("Laat de test na `if` kloppen als `a` minstens zo groot is als `b`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_patrol():
    box_patrol = L.code_box("patrol", lines=8)
    box_patrol
    return (box_patrol,)


@app.cell(hide_code=True)
def check_patrol(box_patrol):
    result_patrol = L.check("patrol", box_patrol.value)
    result_patrol
    return (result_patrol,)


@app.cell(hide_code=True)
def hints_patrol():
    L.hints(
        "patrol",
        [
            "Elke dag gaat de politie naar A als `a` minstens zo groot is als `b`, ook bij een gelijke stand. Welke vergelijking klopt voor minstens zo groot?",
            "Controleer met de hand: in `patrol(12, 10, 5, 2)` loopt A voor, en zo gaat de politie elke dag naar A: 12 plus 5 keer 2 geeft `[22, 10]`. Een verborgen geval is `patrol(10, 10, 4, 1)`: bij de gelijke stand gaat de politie de eerste dag naar A, en vanaf dan loopt A voor, met als uitkomst `[14, 10]`.",
            "`        if a >= ___:`",
        ],
        why="`a >= b` stuurt de politie naar A als A minstens zoveel geregistreerde misdaad heeft; de wijk met de voorsprong in de registratie krijgt alle surveillance, en de voorsprong groeit alleen maar.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Oefening 4. Een score voor iedereen

    Een politiekorps in de EU wil software die iedereen in de bestanden een score geeft voor het risico op een misdrijf, berekend uit leeftijd, buurt, familie en vrienden, zodat agenten de mensen met de hoogste scores kunnen bezoeken. De verkoper zegt dat de scores goed scoren in tests, en dat een agent elke score bekijkt voor een bezoek.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="Wat zegt de AI Act over deze software?",
        options={
            "tests": "De software mag, zolang de scores goed scoren in tests",
            "right": "De software is verboden: de software voorspelt uit alleen een profiel of iemand een misdrijf zal plegen, en een agent die de score bekijkt verandert daar niets aan",
            "approve": "De software mag, want een agent bekijkt elke score voor een bezoek",
            "tool": "De software mag, want de AI Act gaat alleen over voorspellingen van plekken, zoals de vakken van PredPol en het CAS, en laat elke voorspelling over een persoon over aan de politie en aan de nationale wet van elk land van de EU",
        },
        correct="right",
        why={
            "right": "Goed: punt d van artikel 5, lid 1, verbiedt risicobeoordelingen van personen op basis van alleen profilering of persoonlijkheidstrekken, en de uitzondering geldt alleen voor ondersteuning van een beoordeling door een mens op basis van objectieve en controleerbare feiten over een misdrijf. Welke feiten zou de politie nodig hebben voordat zulke software kan helpen?",
            "tests": "Goede scores in tests heffen het verbod niet op: punt d verbiedt het voorspellen van misdaad uit alleen een profiel, hoe goed de scores ook zijn. Waaruit zijn deze scores berekend?",
            "approve": "De uitzondering geldt voor een beoordeling door een mens op basis van objectieve en controleerbare feiten, direct verbonden met een misdrijf. Is een blik op een score zo'n beoordeling?",
            "tool": "Het is andersom: het verbod gaat over voorspellingen van personen, en voorspellingen van plekken vallen erbuiten. Welke soort maakt deze software?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Surveillance en gezichtsherkenning](/course/open/soc-surveillance?lang=nl) zag je camera's voor het bekijken van een hele menigte. Hier zag je software om te voorspellen waar misdaad zal plaatsvinden: de voorspellingen voor Plainfield klopten zelden met een misdrijf, de registratie voor een voorspelling hangt af van de plekken waar de politie al kijkt, en verschillende politiekorpsen stopten. Jouw `pai` liet zien dat een voorspelling 0,5 kan scoren, slechter dan willekeurige vakjes, of bijna 17. Jouw `recorded` liet zien dat een wijk met 40 misdrijven en surveillance er 32 registreert, meer dan een wijk met 60 misdrijven zonder surveillance. En jouw `patrol` liet zien hoe een voorsprong van 2 geregistreerde misdrijven in 30 dagen groeide tot 32, bij dezelfde echte misdaad. Hierna komt op de route van dit domein *De digitale verzorgingsstaat*: wat er gebeurt als beslissingen over uitkeringen, belastingen en vergunningen van mensen achter een bureau naar systemen gaan.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_pai, result_patrol, result_recorded):
    L.wrap_up(result_pai, result_recorded, result_patrol, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
