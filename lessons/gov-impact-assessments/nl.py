# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-impact-assessments. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-impact-assessments", "nl")
    C = L.checks   # dpia, to_discuss en fria, de plannen, het kleine IAMA en de gebruiksverantwoordelijken van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) en [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_respond():
    quick_respond = L.choice(
        "quick-respond",
        question="`respond(score, appetite, limit)` gaf `\"stop\"` bij een score op de grens of erboven, `\"treat\"` bij een score boven de risicobereidheid, en anders `\"accept\"`. Wat geeft `respond(12, 8, 20)`?",
        options={
            "stop": "`\"stop\"`",
            "right": "`\"treat\"`",
            "accept": "`\"accept\"`",
            "between": "Een fout, want 12 ligt tussen de risicobereidheid en de grens, en de functie heeft geen antwoord voor een score daartussen",
        },
        correct="right",
        why={
            "right": "Goed: 12 ligt onder de grens van 20 en boven de risicobereidheid van 8, en het risico krijgt maatregelen om het omlaag te brengen. Een risicoregister kijkt naar de risico's van een hele organisatie; wat vraagt een organisatie zich af voordat de organisatie één systeem met gevolgen voor mensen gaat gebruiken?",
            "stop": "`\"stop\"` komt bij een score van 20 of meer. Ligt 12 op de grens? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
            "accept": "`\"accept\"` komt bij een score van 8 of minder. Valt 12 binnen de risicobereidheid? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
            "between": "De functie heeft een antwoord voor elke score: eerst de grens, dan de risicobereidheid, en de rest accepteert de functie. Waar komt 12 uit? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
        },
    )
    quick_respond
    return (quick_respond,)


@app.cell(hide_code=True)
def quick_check_credit():
    quick_credit = L.choice(
        "quick-credit",
        question="De kredietscorer uit *Wanneer heeft een systeem een hoog risico?* geeft een score aan mensen met een aanvraag voor een lening, en profileert deze mensen. Heeft de kredietscorer een hoog risico?",
        options={
            "annex_i": "Ja, via bijlage I: het is een product met een beoordeling door een derde",
            "right": "Ja, via bijlage III: het valt in het gebied van de essentiële diensten en profileert mensen, en heeft zo geen uitweg",
            "way_out": "Nee: een score geven is een beperkte procedurele taak, en zo heeft de kredietscorer een uitweg",
            "public": "Nee: alleen een systeem in gebruik bij de overheid zelf kan een hoog risico hebben, en een bank is een privaat bedrijf met eigen klanten",
        },
        correct="right",
        why={
            "right": "Goed: de kredietwaardigheid van mensen beoordelen valt in het gebied van de essentiële diensten van bijlage III, en een systeem dat mensen profileert heeft nooit de uitweg. Een bank met zo'n systeem moet meer doen dan de regels voor gebruiksverantwoordelijken volgen; welke beoordeling maakt de bank voor het eerste gebruik?",
            "annex_i": "De kredietscorer is geen product zoals een lift of een medisch hulpmiddel. Via welke lijst heeft de kredietscorer een hoog risico? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "way_out": "De kredietscorer beïnvloedt het besluit over een lening en profileert mensen, en profilering sluit de uitweg af. Heeft de kredietscorer een hoog risico? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "public": "Artikel 6 kijkt naar wat een systeem doet, en niet naar de gebruiker. Heeft de kredietscorer een hoog risico? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
        },
    )
    quick_credit
    return (quick_credit,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) hield een register de risico's van een organisatie bij, elk met een reactie. Zo'n register kijkt vanuit de organisatie. Een systeem voor de score van een uitkeringsaanvraag of de rangorde van sollicitanten kan schade doen aan de mensen over wie het systeem beslist, en deze mensen zitten niet aan tafel bij de keuze van het systeem. Een effectbeoordeling haalt de kant van deze mensen binnen voordat het systeem in gebruik gaat: wie het systeem raakt, wat er voor deze mensen mis kan gaan, en wat de schade beperkt. De AVG, de AI Act en de Nederlandse overheid hebben elk een eigen vorm, en in [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl) zag je de systemen waarvoor de AI Act het meest vraagt. Je vindt welke plannen van een verzonnen gemeente een DPIA nodig hebben, welke vragen van een klein IAMA nog open staan, en welke gebruiksverantwoordelijken de gevolgen voor de grondrechten moeten beoordelen.

    **Een voorbeeld uit het dagelijks leven.** Voordat er een nieuwe weg komt, onderzoekt een gemeente wat de weg doet met geluid, lucht en natuur, en omwonenden kunnen reageren. De weg kan er nog steeds komen, met een geluidsscherm of langs een andere route, of helemaal niet. Het onderzoek komt eerst, zolang het plan nog kan veranderen.
    """)
    return


@app.cell(hide_code=True)
def predict_criteria():
    guess_criteria = L.guess(
        "criteria",
        question="De Europese privacytoezichthouders noemen negen criteria voor een verwerking met waarschijnlijk een hoog risico, zoals mensen een score geven, mensen stelselmatig volgen en gegevens op grote schaal verwerken. Hoeveel van de negen wijzen in de meeste gevallen op een DPIA? Antwoord voordat je verder leest.",
        options={
            "one": "Eén: elk van de negen is genoeg",
            "right": "Twee",
            "five": "Vijf: meer dan de helft",
            "all": "Alle negen: een DPIA is alleen nodig als een plan aan elk criterium voldoet, en zo hebben weinig plannen een DPIA nodig",
        },
        reveal="**Twee.** De Britse privacytoezichthouder ICO legt de Europese criteria zo uit: in de meeste gevallen wijst een combinatie van twee criteria op de noodzaak van een DPIA, al is dat geen harde regel. Soms is één criterium genoeg, en bij twijfel raadt de ICO altijd een DPIA aan. Een AI-systeem voldoet vaak aan meerdere criteria tegelijk: het systeem geeft mensen een score, beslist automatisch, werkt op grote schaal en is nieuwe technologie. In Oefening 1 vind je de plannen van een verzonnen gemeente met twee criteria of meer.",
    )
    guess_criteria
    return (guess_criteria,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Effectbeoordeling.** Een effectbeoordeling is een gestructureerde blik vooraf op wat een systeem met mensen kan doen: welke mensen en groepen het systeem raakt, welke risico's op schade het systeem voor deze mensen meebrengt, en welke maatregelen deze schade beperken. De beoordeling wordt vastgelegd en besproken met de betrokkenen, en eindigt in een besluit: doorgaan, het plan aanpassen of stoppen. Deze les behandelt drie vormen uit Europa en Nederland.

        **DPIA.** Artikel 35 van de AVG vraagt om een gegevensbeschermingseffectbeoordeling, kort DPIA. Heeft een verwerking van persoonsgegevens waarschijnlijk een hoog risico voor de rechten en vrijheden van mensen, dan beoordeelt de verwerkingsverantwoordelijke de gevolgen voordat de verwerking begint. Drie gevallen vragen altijd om een DPIA: stelselmatige en uitgebreide profilering met grote gevolgen, het verwerken van gevoelige of strafrechtelijke gegevens op grote schaal, en stelselmatige monitoring van een openbare ruimte op grote schaal. Voor de rest geven de Europese privacytoezichthouders negen criteria: een score geven, geautomatiseerde besluiten met rechtsgevolgen of vergelijkbare gevolgen, stelselmatige monitoring, gevoelige gegevens, een grote schaal, datasets koppelen of combineren, kwetsbare mensen, nieuwe technologie, en mensen een recht of dienst onthouden. Een DPIA beschrijft de verwerking en weegt de noodzaak ervan; daarna volgen de risico's voor de mensen achter de gegevens en de maatregelen.

        **FRIA.** Artikel 27 van de AI Act vraagt om een beoordeling van de gevolgen voor de grondrechten, kort FRIA, naar het Engelse *fundamental rights impact assessment*. Voor het eerste gebruik van een AI-systeem met een hoog risico uit bijlage III beoordelen drie groepen gebruiksverantwoordelijken de gevolgen voor de grondrechten: publiekrechtelijke organisaties, private partijen die openbare diensten verlenen, en gebruiksverantwoordelijken van systemen voor de kredietwaardigheid van mensen of voor het risico en de prijs van levens- en ziektekostenverzekeringen. Punt 2 van bijlage III, kritieke infrastructuur, valt erbuiten. De beoordeling beschrijft hoe en hoe vaak het systeem in gebruik zal zijn, welke categorieën mensen en groepen in de specifieke situatie waarschijnlijk gevolgen ondervinden, de specifieke risico's op schade, het menselijk toezicht, en wat de gebruiksverantwoordelijke doet als de risico's zich voordoen, met klachtenregelingen. De gebruiksverantwoordelijke meldt de resultaten aan de markttoezichthouder. Voldoet een DPIA onder artikel 35 van de AVG al aan een plicht van de FRIA, dan mag de gebruiksverantwoordelijke naar de DPIA verwijzen, volgens lid 4 zoals Verordening (EU) 2026/1744 het lid in juli 2026 wijzigde. Volgens artificialintelligenceact.eu geldt het artikel voor de systemen van bijlage III vanaf 2 december 2027. Op 16 november 2026 begon de Europese Commissie een consultatie over een ontwerp voor een vragenlijst, opgebouwd volgens artikel 27, lid 1.

        **IAMA.** Voor overheidsorganisaties is er in Nederland het IAMA, voluit *Impact Assessment Mensenrechten en Algoritmes*. Onderzoekers van de Universiteit Utrecht maakten het IAMA in 2021 in opdracht van het ministerie van Binnenlandse Zaken en Koninkrijksrelaties, als hulp bij het besluit of en hoe een organisatie een algoritme ontwikkelt en inzet. Het IAMA vraagt waarom een organisatie een algoritme wil, welke data erin gaan en wat het algoritme ermee doet, wat eruit komt, en wat dat allemaal betekent voor de mensenrechten. De antwoorden komen uit een gesprek, en volgens een van de makers moet echt iedereen aan tafel: IT, databeheerders, juristen, alle betrokkenen. In 2024 bundelde een rapport de lessen van 15 IAMA-trajecten bij Nederlandse overheidsorganisaties. Op 16 februari 2026 verscheen een nieuwe versie: korter, met een apart document met uitleg; in Oefening 4 zoek je uit waarmee de nieuwe versie in lijn is gebracht.

        **Elders.** Canada vraagt federale ministeries het Algorithmic Impact Assessment tool in te vullen, een verplicht hulpmiddel voor risicobeoordeling bij de richtlijn over geautomatiseerde besluitvorming van de Treasury Board: 65 vragen over risico en 41 over maatregelen geven één van vier impactniveaus, van weinig of geen impact tot een zeer hoge impact, en hoe hoger het niveau, hoe meer de richtlijn vraagt, zoals meer menselijke betrokkenheid bij besluiten. In november 2024 nam de Raad van Europa HUDERIA aan, een methode voor publieke en private partijen, speciaal gemaakt om mensenrechten, democratie en de rechtsstaat te beschermen en te bevorderen; de methode eindigt in een plan om de risico's te verkleinen, en vraagt om een nieuwe beoordeling als het systeem en de context veranderen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De drie beoordelingen naast elkaar. De DPIA komt uit de AVG en kijkt naar persoonsgegevens; de verwerkingsverantwoordelijke, de organisatie met de keuze waarom en hoe de gegevens worden verwerkt, doet de DPIA voordat de verwerking begint. De FRIA komt uit de AI Act en kijkt naar grondrechten; publiekrechtelijke organisaties, openbare diensten en gebruiksverantwoordelijken van systemen voor krediet en verzekeringen doen de FRIA voor het eerste gebruik. Het IAMA komt van de Nederlandse overheid en kijkt naar mensenrechten en algoritmes; overheidsorganisaties gebruiken het IAMA voordat de organisatie een systeem bouwt of inzet. Alle drie kijken vooruit en leggen het denkwerk vast; elke beoordeling eindigt in een besluit en komt terug als het systeem of het gebruik verandert.

        **De data in code.** `C.CRITERIA` is de lijst van de negen criteria voor een DPIA, als korte Engelse teksten zoals `"scoring"` en `"large scale"`. `C.PROJECTS` is een dict met zes plannen van een verzonnen gemeente: voor elk plan de lijst van criteria waaraan het plan voldoet, zoals `"parking cameras": ["monitoring", "large scale"]`. `C.IAMA` is een klein IAMA, verzonnen door de course: een dict van acht vragen, elk met het antwoord tot nu toe, `"yes"`, `"no"`, of `""` voor een vraag zonder antwoord; elke vraag is zo gesteld dat `"yes"` het plan laat doorgaan, zoals `"legal basis": "yes"`. `C.PARTS` deelt de vragen in vier delen in: waarom, wat, hoe en rechten, in de code `"why"`, `"what"`, `"how"` en `"rights"`. `C.DEPLOYERS` is een lijst van zes gebruiksverantwoordelijken van een AI-systeem met een hoog risico uit bijlage III, geen voor kritieke infrastructuur, elk een dict met de naam, de soort en het gebruik, zoals `{"name": "bank", "kind": "private", "use": "credit score"}`; de soort is `"public body"` voor een publiekrechtelijke organisatie, `"public service"` voor een privaat bedrijf met een openbare dienst, of `"private"`. `C.SCORING` is de lijst van het gebruik voor krediet en verzekeringen: `["credit score", "life insurance price", "health insurance price"]`. Alles is verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **effectbeoordeling** | ef-FECT-buh-oor-duh-ling | een gestructureerde blik, voordat een systeem in gebruik gaat, op de mensen onder invloed van het systeem, de risico's op schade voor deze mensen en de maatregelen tegen deze schade | `C.PROJECTS` |
        | **DPIA** | dee-pee-ie-AA | gegevensbeschermingseffectbeoordeling: de beoordeling uit artikel 35 van de AVG, voordat een verwerking van persoonsgegevens met waarschijnlijk een hoog risico begint | `C.CRITERIA` |
        | **FRIA** | FRIE-jaa | beoordeling van de gevolgen voor de grondrechten: de beoordeling uit artikel 27 van de AI Act voor sommige gebruiksverantwoordelijken van een AI-systeem met een hoog risico, voor het eerste gebruik | `C.SCORING` |
        | **IAMA** | ie-AA-maa | *Impact Assessment Mensenrechten en Algoritmes*: de Nederlandse methode waarmee overheidsorganisaties een algoritme en de mensenrechten bespreken voordat de organisatie het algoritme gebruikt | `C.IAMA` |
        | `len(x)` | | het aantal items in de lijst `x` | `len(["a", "b"])` geeft `2` |
        | `a != b` | | `True` als `a` en `b` verschillen | `"no" != "yes"` geeft `True` |
        | `a in b` | | `True` als de lijst `b` het item `a` bevat | `"bank" in ["bank", "shop"]` geeft `True` |
        """),
        L.watch_out("Deze les is geen juridisch advies. Artikel 35 van de AVG, artikel 27 van de AI Act en het IAMA staan hier samengevat zoals de course de bronnen las op 3 december 2026; de regels van artikel 27 gelden vanaf 2 december 2027, en de vragenlijst van de Commissie is nog een ontwerp. De criteria, de vragen en de soorten gebruiksverantwoordelijken in de oefeningen zijn vereenvoudigd."),
        L.watch_out("Een beoordeling is geen goedkeuringsstempel. Een DPIA, FRIA of IAMA met overal het antwoord ja maakt een systeem niet veilig of rechtmatig; de beoordeling laat zien waar de organisatie aan dacht. Verandert het systeem of het gebruik, dan vraagt artikel 27 de gebruiksverantwoordelijke de beoordeling bij te werken, en HUDERIA vraagt op vaste momenten om een nieuwe beoordeling."),
        L.watch_out("Het kleine IAMA van de oefeningen is verzonnen door de course. Het echte IAMA vraagt om onderbouwde antwoorden in een gesprek met de betrokkenen, en niet om één woord per vraag."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om de gevolgen van een AI-systeem te beoordelen voordat het systeem in gebruik gaat:

    1. Beschrijf het systeem en het besluit waarbij het systeem helpt: waarvoor het systeem is, hoe vaak het systeem draait, en wie het systeem gebruikt.
    2. Zoek welke beoordelingen gelden: een DPIA voor persoonsgegevens met waarschijnlijk een hoog risico, een FRIA voor een AI-systeem met een hoog risico uit bijlage III bij een publiekrechtelijke organisatie, bij een openbare dienst, of voor krediet en verzekeringen, en het IAMA voor een Nederlandse overheidsorganisatie.
    3. Noem de mensen en groepen onder invloed van het systeem, en de risico's op schade voor elk van deze mensen en groepen.
    4. Leg de maatregelen vast: menselijk toezicht, wat er gebeurt als een risico zich voordoet, en hoe mensen kunnen klagen.
    5. Besluit samen met alle betrokkenen, leg het besluit vast, en beoordeel opnieuw als het systeem of het gebruik verandert.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat elk plan zien met het aantal criteria en de criteria, het antwoord op één vraag van het kleine IAMA en of een andere vraag leeg is, en de tweede gebruiksverantwoordelijke met de vraag of het gebruik in `C.SCORING` staat. Voer de cel uit.
    """)
    return


@app.cell
def example_plans():
    for name, criteria in C.PROJECTS.items():
        print(name, len(criteria), criteria)
    print(C.IAMA["data good"], C.IAMA["bias tested"] == "")
    print(C.DEPLOYERS[1], C.DEPLOYERS[1]["use"] in C.SCORING)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.PROJECTS.items()` geeft elk plan met de lijst van criteria, en `len(criteria)` telt de criteria. De plannen `parking cameras`, `benefit check` en `school transport` halen elk twee criteria; `chatbot` en `staff rota` halen er één, en `road sensors` geen, want deze sensoren tellen alleen verkeer. `C.IAMA["data good"]` is `no`: het team vond de data niet goed genoeg. `C.IAMA["bias tested"] == ""` geeft `True`: niemand heeft deze vraag nog beantwoord. `C.DEPLOYERS[1]` is de `bank`, een privaat bedrijf met een systeem voor kredietscores, en `"credit score" in C.SCORING` geeft `True`. In Oefening 1 vindt `dpia` de plannen waarvoor een DPIA nodig is; in Oefening 2 vindt `to_discuss` de vragen zonder het antwoord ja; in Oefening 3 vindt `fria` de gebruiksverantwoordelijken met de plicht tot een FRIA.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_dpia():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een DPIA of niet

        `dpia(projects)` geeft de namen van de plannen in `projects` met twee criteria of meer. `projects` is een dict zoals `C.PROJECTS`. `found` begint als lege lijst, en de `for` gaat door `projects.items()`, met de naam van elk plan in `name` en de lijst van criteria in `criteria`; als de voorwaarde na `if` klopt, voegt `found.append(name)` de naam toe. Vervang de `...` door een voorwaarde: `len(criteria)` is 2 of meer.

        De check roept `dpia(C.PROJECTS)` aan, en dat moet `["parking cameras", "benefit check", "school transport"]` geven. Daarna `dpia({"library app": ["new technology", "large scale"], "waste route": []})`, dat `["library app"]` moet geven. Daarna volgen meer gevallen, onder andere met een plan met drie criteria, een lege dict en een plan met vier criteria.
        """),
        L.task("Laat de voorwaarde kloppen voor een plan met twee criteria of meer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dpia():
    box_dpia = L.code_box("dpia", lines=7)
    box_dpia
    return (box_dpia,)


@app.cell(hide_code=True)
def check_dpia(box_dpia):
    result_dpia = L.check("dpia", box_dpia.value)
    result_dpia
    return (result_dpia,)


@app.cell(hide_code=True)
def hints_dpia():
    L.hints(
        "dpia",
        [
            "`len(criteria)` is het aantal criteria van dit plan. Welke vergelijking vraagt of een getal 2 of meer is?",
            "Controleer met de hand met `dpia(C.PROJECTS)`: `parking cameras`, `benefit check` en `school transport` halen elk twee criteria; `chatbot` en `staff rota` halen er één, en `road sensors` geen. De check verwacht zo `[\"parking cameras\", \"benefit check\", \"school transport\"]`.",
            "`        if len(criteria) ___ 2:`",
        ],
        why="`len(criteria) >= 2` houdt een plan met twee criteria of meer over. De check laat eerst gevallen zien zonder plan met meer dan twee criteria, en zo gaat een functie met `len(criteria) == 2` pas mis in de andere gevallen, zoals `dpia({\"fraud score\": [\"scoring\", \"automated decision\", \"matching\"], \"bin sensors\": [\"new technology\"]})`, waar `fraud score` drie criteria haalt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_to_discuss():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat nog besproken moet worden

        Het team achter het kleine IAMA wil weten welke vragen nog besproken moeten worden: elke vraag met een ander antwoord dan `"yes"`, zoals een `"no"`, een leeg antwoord of een ander woord, bijvoorbeeld `"partly"`. `to_discuss(iama)` geeft deze vragen. `iama` is een dict zoals `C.IAMA`. `found` begint als lege lijst, en de `for` gaat door `iama.items()`, met elke vraag in `question` en het antwoord in `answer`; als de voorwaarde klopt, voegt `found.append(question)` de vraag toe. Vervang de `...` door een voorwaarde: `answer` is niet `"yes"`.

        De check roept `to_discuss(C.IAMA)` aan, en dat moet `["data good", "bias tested", "explainable", "proportionate"]` geven. Daarna `to_discuss({"goal clear": "yes", "legal basis": ""})`, dat `["legal basis"]` moet geven. Daarna volgen meer gevallen, onder andere met het antwoord `"partly"`, een lege dict en alleen antwoorden `"no"`.
        """),
        L.task("Laat de voorwaarde kloppen voor elke vraag met een ander antwoord dan `\"yes\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_discuss():
    box_to_discuss = L.code_box("to_discuss", lines=7)
    box_to_discuss
    return (box_to_discuss,)


@app.cell(hide_code=True)
def check_to_discuss(box_to_discuss):
    result_to_discuss = L.check("to_discuss", box_to_discuss.value)
    result_to_discuss
    return (result_to_discuss,)


@app.cell(hide_code=True)
def hints_to_discuss():
    L.hints(
        "to_discuss",
        [
            "`answer == \"yes\"` vraagt of het antwoord ja is. Welk teken vraagt het omgekeerde, of twee waarden verschillen?",
            "Controleer met de hand met `to_discuss(C.IAMA)`: `data good` en `proportionate` hebben het antwoord `\"no\"`, `bias tested` en `explainable` zijn leeg, en de andere vier zijn `\"yes\"`. De check verwacht zo `[\"data good\", \"bias tested\", \"explainable\", \"proportionate\"]`.",
            "`        if answer ___ \"yes\":`",
        ],
        why="`answer != \"yes\"` houdt elke vraag met een ander antwoord dan ja over. De check laat eerst gevallen zien met alleen de antwoorden `\"yes\"`, `\"no\"` of leeg, en zo gaat een functie met alleen `\"no\"` en `\"\"` pas mis in de andere gevallen, zoals `to_discuss({\"goal clear\": \"partly\", \"necessary\": \"yes\"})`, waar het doel slechts deels duidelijk is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fria():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wie een FRIA moet doen

        `fria(deployers, scoring)` geeft de namen van de gebruiksverantwoordelijken in `deployers` met de plicht tot een FRIA: elke gebruiksverantwoordelijke met een andere soort dan `"private"`, zoals een publiekrechtelijke organisatie of een privaat bedrijf met een openbare dienst, bijvoorbeeld een busbedrijf met de bussen van een gemeente, en elke gebruiksverantwoordelijke met een gebruik in `scoring`. `deployers` is een lijst zoals `C.DEPLOYERS`, en `scoring` een lijst zoals `C.SCORING`. `found` begint als lege lijst, en de `for` gaat door `deployers`, met elke dict in `deployer`; als de voorwaarde klopt, voegt `found.append(deployer["name"])` de naam toe. Vervang de `...` door een voorwaarde: `deployer["kind"]` is niet `"private"`, of `deployer["use"]` staat in `scoring`.

        De check roept `fria(C.DEPLOYERS, C.SCORING)` aan, en dat moet `["town hall", "bank", "insurer", "college"]` geven. Daarna `fria([{"name": "museum", "kind": "public body", "use": "hiring"}, {"name": "gym", "kind": "private", "use": "hiring"}], C.SCORING)`, dat `["museum"]` moet geven. Daarna volgen meer gevallen, onder andere met een busbedrijf met een openbare dienst, een lege lijst en een kortere lijst voor `scoring`.
        """),
        L.task("Laat de voorwaarde kloppen voor een gebruiksverantwoordelijke met een andere soort dan `\"private\"`, of met een gebruik in `scoring`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fria():
    box_fria = L.code_box("fria", lines=7)
    box_fria
    return (box_fria,)


@app.cell(hide_code=True)
def check_fria(box_fria):
    result_fria = L.check("fria", box_fria.value)
    result_fria
    return (result_fria,)


@app.cell(hide_code=True)
def hints_fria():
    L.hints(
        "fria",
        [
            "`deployer[\"kind\"] != \"private\"` vraagt of de gebruiksverantwoordelijke publiek is of een openbare dienst verleent, en `deployer[\"use\"] in scoring` of de gebruiksverantwoordelijke mensen een score geeft voor krediet of een verzekering. Welk woord verbindt de twee, zodat één van de twee genoeg is?",
            "Controleer met de hand met `fria(C.DEPLOYERS, C.SCORING)`: `town hall` en `college` zijn publiekrechtelijke organisaties, en `bank` en `insurer` hebben een gebruik in `C.SCORING`. `shop chain` en `temp agency` zijn privaat en gebruiken het systeem voor werving. De check verwacht zo `[\"town hall\", \"bank\", \"insurer\", \"college\"]`.",
            "`        if deployer[\"kind\"] != \"private\" ___ deployer[\"use\"] in scoring:`",
        ],
        why="`deployer[\"kind\"] != \"private\" or deployer[\"use\"] in scoring` houdt een gebruiksverantwoordelijke over met een publieke soort of een openbare dienst, en een gebruiksverantwoordelijke met een score voor krediet of een verzekering. De check laat eerst gevallen zien waarin elke niet-private gebruiksverantwoordelijke een publiekrechtelijke organisatie is, en zo gaat een functie met `deployer[\"kind\"] == \"public body\"` pas mis in de andere gevallen, zoals het busbedrijf van `fria([{\"name\": \"bus company\", \"kind\": \"public service\", \"use\": \"hiring\"}, {\"name\": \"lender\", \"kind\": \"private\", \"use\": \"credit score\"}], C.SCORING)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Op 16 februari 2026 publiceerde de Nederlandse overheid een nieuwe versie van het IAMA. Volgens de overheid is de nieuwe versie gebaseerd op feedback van gebruikers en op ervaringen in de praktijk. De versie is korter, met een apart document met uitleg erbij.
    """)
    return


@app.cell(hide_code=True)
def choice_update_cell():
    choice_update = L.choice(
        "update",
        question="Waarmee bracht de overheid het nieuwe IAMA in lijn?",
        options={
            "dpia": "Artikel 35 van de AVG: het IAMA vervangt nu de DPIA",
            "right": "Artikel 27 van de AI Act, over de FRIA",
            "canada": "Het Algorithmic Impact Assessment tool van Canada, met de vier impactniveaus overgenomen",
            "register": "Het Algoritmeregister: elk IAMA moet daar nu staan, met alle antwoorden, voordat een overheidsorganisatie een algoritme mag gebruiken",
        },
        correct="right",
        why={
            "right": "Goed: het nieuwe IAMA is in lijn gebracht met artikel 27 van de AI Act, en de vragen vanuit de AI Act zijn herkenbaar gemarkeerd. Een overheidsorganisatie kan het IAMA en de FRIA zo in één gesprek doen. Welke van je drie functies vindt wie een FRIA moet doen?",
            "dpia": "Een DPIA blijft een eigen plicht onder artikel 35 van de AVG. Waarmee is het nieuwe IAMA in lijn gebracht?",
            "canada": "Het nieuwe IAMA is gebaseerd op feedback van Nederlandse gebruikers en op de praktijk. Waarmee is het IAMA in lijn gebracht?",
            "register": "De nieuwe versie zegt niets over het Algoritmeregister. Waarmee is het nieuwe IAMA in lijn gebracht?",
        },
    )
    choice_update
    return (choice_update,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) hield een register de risico's van een organisatie bij; hier keek een effectbeoordeling naar één systeem voordat het systeem in gebruik ging, vanaf de kant van de mensen onder invloed van het systeem. Volgens je `dpia` hebben drie van de zes plannen van de verzonnen gemeente volgens de vuistregel een DPIA nodig: `parking cameras`, `benefit check` en `school transport`. Volgens je `to_discuss` staan vier van de acht vragen van het kleine IAMA nog open voor bespreking: twee met het antwoord nee en twee nog zonder antwoord. Volgens je `fria` moeten vier van de zes gebruiksverantwoordelijken de gevolgen voor de grondrechten beoordelen: `town hall` en `college` als publiekrechtelijke organisaties, en `bank` en `insurer` voor krediet en verzekeringen. In [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl) vond je welke systemen een hoog risico hebben; artikel 27 zegt welke gebruiksverantwoordelijken van deze systemen voor het eerste gebruik naar de grondrechten kijken. Hierna volgt op de route van dit domein *Voor wie werkt het? Model cards en system cards*: van de gevolgen afwegen voordat een systeem in gebruik gaat, naar een card waarop anderen lezen voor wie een model werkt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_update, result_dpia, result_fria, result_to_discuss):
    L.wrap_up(result_dpia, result_to_discuss, result_fria, choice_update)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
