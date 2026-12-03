# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-data-practices. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-data-practices", "nl")
    C = L.checks   # overdue, misuses en affected, de datasets, het gebruik en de modellen van de stad, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) en [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_shadow():
    quick_shadow = L.choice(
        "quick-shadow",
        question="Wat is schaduw-AI?",
        options={
            "banned": "AI-tools met een verbod van de organisatie",
            "right": "AI-tools in gebruik bij teams, zonder medeweten of goedkeuring van de organisatie",
            "abroad": "AI-modellen op servers in het buitenland",
            "all": "Elke AI-tool in een organisatie, goedgekeurd of niet, zolang de tool in de cloud draait en gegevens van klanten, personeel of leveranciers verwerkt",
        },
        correct="right",
        why={
            "right": "Goed: zoals CVSorter bij HR, een tool in gebruik en niet in de inventaris. Elke tool in gebruik krijgt ook data binnen: weet de organisatie welke data, en hoe lang de organisatie deze data bewaart?",
            "banned": "Van een verboden tool weet de organisatie juist af. Welke tools mist een inventaris? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "abroad": "De plek van een model is een andere vraag. Welke tools mist een inventaris? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "all": "Dan horen de goedgekeurde tools er ook bij. Welke tools mist een inventaris? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_shadow
    return (quick_shadow,)


@app.cell(hide_code=True)
def quick_check_missing():
    quick_missing = L.choice(
        "quick-missing",
        question="Wat gaf `missing_fields({\"source\": \"a survey\", \"license\": \"\"})`, met `FIELDS = [\"source\", \"collected\", \"license\", \"consent\", \"limits\"]`?",
        options={
            "empty": "`[\"license\"]`: het enige veld met een lege waarde",
            "right": "`[\"collected\", \"license\", \"consent\", \"limits\"]`",
            "absent": "`[\"collected\", \"consent\", \"limits\"]`: de velden zonder plek in de datasheet, want een lege licentie staat er nog steeds in",
            "none": "`[]`",
        },
        correct="right",
        why={
            "right": "Goed: drie velden ontbreken helemaal, en de licentie is leeg. Een datasheet beschrijft één dataset; hoe houdt een organisatie alle datasets tegelijk bij?",
            "empty": "De lege licentie telt mee, en de ontbrekende velden ook. Welke velden van `FIELDS` mist de datasheet? Zie [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl).",
            "absent": "Een leeg veld telt ook als ontbrekend. Welke velden van `FIELDS` mist de datasheet? Zie [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl).",
            "none": "Alleen de bron is ingevuld. Welke velden van `FIELDS` mist de datasheet? Zie [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl).",
        },
    )
    quick_missing
    return (quick_missing,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Data stapelt zich op. Een team neemt gesprekken op voor een betere dienstverlening, een tweede team vindt de opnames handig voor de training van een model, en jaren later weet niemand meer waar een dataset vandaan komt, met welk doel de data verzameld is, of welke modellen van de data geleerd hebben. Dan vraagt een inwoner om verwijdering van de eigen gegevens, of vraagt een toezichthouder hoe een model getraind is, en niemand heeft een antwoord. In [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl) beschreef een datasheet één dataset; in [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) stonden de AI-tools van een organisatie in een inventaris. In deze les houd je een inventaris van de datasets zelf bij, vind je de te lang bewaarde data, controleer je elk gebruik tegen de doelen van de data, en volg je verwijderde data tot in de modellen met deze data als trainingsdata.

    **Een voorbeeld uit het dagelijks leven.** Een koelkast met op elk bakje een etiket, met de inhoud en de dag van inpakken, maakt weggooien na de houdbaarheidsdatum makkelijk. Zonder etiketten blijft alles staan tot het stinkt, en weet niemand welke maaltijden met de oude melk gekookt zijn.
    """)
    return


@app.cell(hide_code=True)
def predict_alexa():
    guess_alexa = L.guess(
        "alexa",
        question="In 2023 klaagden de Amerikaanse Federal Trade Commission (FTC) en het Amerikaanse ministerie van Justitie Amazon aan om de spraakopnames van kinderen op de spraakassistent Alexa. Hoe lang bewaarde Amazon deze opnames standaard? Antwoord voordat je verder leest.",
        options={
            "right": "Voor altijd",
            "month": "30 dagen",
            "months": "18 maanden",
            "year": "Eén jaar, met daarna automatische verwijdering, behalve bij een verzoek van een ouder om de opnames te houden",
        },
        reveal="**Voor altijd.** Volgens de FTC liet Amazon Alexa de opnames van kinderen voor altijd bewaren, en gaven deze opnames Amazon een waardevolle dataset voor de training van het algoritme van Alexa. Op een verzoek van ouders om verwijdering wiste Amazon bestanden in sommige databases, en hield Amazon de bestanden in andere databases. In juli 2023 stemde Amazon in met een boete van 25 miljoen Amerikaanse dollar, en volgens de schikking moet Amazon kinderprofielen zonder gebruik in 18 maanden verwijderen, en klanten informeren over het eigen beleid voor bewaren en verwijderen. Volgens Samuel Levine van de FTC staat COPPA bedrijven op geen enkele grond toe om de gegevens van kinderen voor altijd te bewaren, en zeker niet voor de training van algoritmes. In Oefening 1 vind je de te lang bewaarde datasets van een verzonnen stad.",
    )
    guess_alexa
    return (guess_alexa,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een data-inventaris.** Een data-inventaris is een lijst van de datasets van een organisatie, met voor elke dataset de herkomst, de voorwaarden bij het verzamelen, de aanwezigheid van persoonsgegevens, de teams met toegang, de doelen en de bewaartermijn. Het is de datasheet uit [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl) voor alle datasets tegelijk, met het gebruik erbij. De AVG (de Europese wet over persoonsgegevens) vraagt om iets vergelijkbaars: volgens artikel 30 houdt een organisatie een register van verwerkingsactiviteiten bij, met onder andere de doelen, de soorten persoonsgegevens, de ontvangers en, waar mogelijk, de beoogde termijnen voor het wissen van de verschillende soorten gegevens. Organisaties met minder dan 250 werknemers hoeven geen register bij te houden, behalve bij een verwerking met een waarschijnlijk risico, een verwerking op regelmatige basis, of een verwerking van gevoelige gegevens.

        **Drie principes.** Artikel 5 van de AVG geeft principes voor alle persoonsgegevens. Doelbinding: gegevens zijn verzameld voor welbepaalde, uitdrukkelijk omschreven en gerechtvaardigde doeleinden, en worden niet verder verwerkt op een manier in strijd met deze doeleinden. Minimale gegevensverwerking: gegevens zijn toereikend, ter zake dienend en beperkt tot het noodzakelijke. Opslagbeperking: gegevens blijven niet langer bewaard dan nodig. Overweging 39 voegt eraan toe dat de verwerkingsverantwoordelijke termijnen moet vaststellen voor het wissen of voor een periodieke toetsing. Zo'n termijn is een bewaartermijn: hoe lang een organisatie een dataset bewaart, tot verwijdering of tot een controle of de dataset nog nodig is. Artikel 5, lid 2, vraagt van de organisatie om de naleving te kunnen aantonen, en zonder inventaris lukt dat niet.

        **Data voor AI.** Voor AI-systemen met een hoog risico voegt artikel 10 van de AI Act eraan toe dat datasets voor training, validatie en tests onder praktijken voor databeheer vallen. Deze praktijken gaan onder andere over het verzamelen van de data, de herkomst en, bij persoonsgegevens, het oorspronkelijke doel van het verzamelen. Na de Digital Omnibus gelden deze regels voor de systemen met een hoog risico uit bijlage III vanaf 2 december 2027. Een model leert van data, en de kennis uit deze data blijft na verwijdering van de data zelf in het model zitten: zo kan een dataset met een verplicht einde modellen meenemen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De afbeelding is de verzonnen data-inventaris van CityVoice, de spraakassistent voor de balie van een stad, op dag 900 sinds de start van het project. Elke balk loopt van de dag van verzamelen tot het eind van de bewaartermijn. Drie datasets zijn te lang bewaard: de calls, 800 dagen oud met een bewaartermijn van 365 dagen, de chat logs en de test voices. De street names komen uit het open adresregister van de stad en bevatten geen persoonsgegevens, dus mag de stad deze dataset tien jaar houden. Een bewaartermijn hoort bij een dataset, niet bij een organisatie: chat logs voor kwaliteitscontroles hebben minder tijd nodig dan klachten met een kans op een rechtszaak.

        **De inventaris in code.** `C.DATASETS` is een dict met een dict voor elke dataset, op naam. Elk van deze dicts heeft de keys `"source"` (de herkomst van de data), `"personal"` (`True` bij persoonsgegevens), `"collected"` (de dag van verzamelen), `"keep"` (de bewaartermijn, in dagen), `"teams"` (een set met de teams met toegang) en `"purposes"` (een set met de doelen). `C.TODAY` is `900`. `C.USES` is een lijst met tuples, elk met een team, de naam van een dataset en een doel, zoals `("voice team", "calls", "training")`. `C.MODELS` is een dict met voor elk model de set met datasets uit de training van het model. Alles is verzonnen door de course, en dagnummers staan in plaats van datums.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **data-inventaris** | DAA-taa-in-ven-taa-ris | een lijst van de datasets van een organisatie, met voor elke dataset de herkomst, de voorwaarden, de persoonsgegevens, de teams met toegang, de doelen en de bewaartermijn | `C.DATASETS` |
        | **bewaartermijn** | be-WAAR-ter-mein | hoe lang een organisatie een dataset bewaart, tot verwijdering of tot een controle of de dataset nog nodig is | `C.DATASETS["calls"]["keep"]` |
        | `x not in s` | | `True` als `x` niet in `s` zit, het omgekeerde van `x in s` | `"training" not in {"quality"}` geeft `True` |
        | `a or b` | | `True` als minstens één van `a` en `b` `True` is | `False or True` geeft `True` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De AVG en de AI Act staan hier samengevat zoals de course de teksten op 3 december 2026 las; de datums in de AI Act kunnen nog verschuiven."),
        L.watch_out("De uitzondering in artikel 30 voor organisaties met minder dan 250 werknemers is smal: de uitzondering geldt niet bij een verwerking met een waarschijnlijk risico, een verwerking op regelmatige basis, of een verwerking van gevoelige gegevens. De principes van artikel 5 gelden voor elke organisatie."),
        L.watch_out("Verwijdering van een dataset wist niet wat een model van de dataset geleerd heeft. Leg vast welke modellen op welke data getraind zijn, dan weet je wat je opnieuw moet trainen, of moet verwijderen, als data weg moet."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo houd je de data van een organisatie op orde:

    1. Zet elke dataset op een lijst: de herkomst, de voorwaarden, en of de dataset persoonsgegevens bevat.
    2. Schrijf per dataset de doelen op en de teams met toegang, en verzamel niet meer dan nodig voor deze doelen.
    3. Geef elke dataset een bewaartermijn, en verwijder of controleer de dataset aan het eind van de termijn.
    4. Controleer elk gebruik tegen de teams en de doelen van de dataset.
    5. Leg vast welke modellen op welke datasets getraind zijn, zodat een verwijdering ook de modellen bereikt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in `C.DATASETS`, en hoe oud is elke dataset? De cel laat zien wat de inventaris over de calls zegt, de leeftijd en de bewaartermijn van elke dataset op dag 900, het vierde gebruik in `C.USES` uit elkaar gehaald in drie namen, en of het doel bij de doelen van de dataset hoort. Voer de cel uit.
    """)
    return


@app.cell
def example_inventory():
    calls = C.DATASETS["calls"]
    print(calls["source"], calls["personal"], calls["collected"], calls["keep"])
    print(sorted(calls["purposes"]))
    for name, entry in C.DATASETS.items():
        print(name, C.TODAY - entry["collected"], entry["keep"])
    team, name, purpose = C.USES[3]
    print(team, "|", name, "|", purpose)
    print(purpose in C.DATASETS[name]["purposes"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De calls komen uit opgenomen gesprekken met de balie en bevatten persoonsgegevens (`True`). De stad verzamelde deze dataset op dag 100, en mag de dataset 365 dagen houden, voor `['quality', 'training']`. Op dag 900 zijn de calls 800 dagen oud, de chat logs 200 en de test voices 100: elk van de drie is ouder dan de bewaartermijn, en de transcripts (500 van 730 dagen), de complaints (400 van 1825) en de street names (900 van 3650) zitten binnen de termijn. `team, name, purpose = C.USES[3]` haalt het vierde gebruik uit elkaar in drie namen: de service desk gebruikt de chat logs voor training. De laatste regel geeft `False`: de chat logs zijn verzameld voor kwaliteit, niet voor training. In Oefening 1 vindt `overdue` de te lang bewaarde datasets; in Oefening 2 vindt `misuses` de gebruiken buiten de regels van een dataset; in Oefening 3 vindt `affected` de modellen met verwijderde data als trainingsdata.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_overdue():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Te lang bewaard

        `overdue(datasets, today)` geeft de namen van de datasets in `datasets` met op dag `today` een leeftijd boven de bewaartermijn. `datasets` is een dict zoals `C.DATASETS`, en `today` het nummer van een dag. `found` begint als een lege lijst, en de `for` loopt door `datasets.items()`, met de naam van elke dataset in `name` en de dict van de dataset in `entry`; bij een kloppende voorwaarde na `if` voegt `found.append(name)` de naam toe. De leeftijd van een dataset is `today` min de dag van verzamelen. Vervang de `...` door een voorwaarde: de leeftijd van de dataset, `today` min `entry["collected"]`, is meer dan `entry["keep"]`.

        De check roept `overdue(C.DATASETS, 900)` aan, en dat moet `["calls", "chat logs", "test voices"]` geven. Daarna `overdue({"forms": {"collected": 0, "keep": 30}, "photos": {"collected": 50, "keep": 365}}, 100)`, dat `["forms"]` moet geven. Daarna volgen meer gevallen, onder andere met dag 1200, een dataset precies zo oud als de bewaartermijn en een lege dict.
        """),
        L.task("Laat de voorwaarde kloppen als de leeftijd van de dataset meer is dan de bewaartermijn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overdue():
    box_overdue = L.code_box("overdue", lines=7)
    box_overdue
    return (box_overdue,)


@app.cell(hide_code=True)
def check_overdue(box_overdue):
    result_overdue = L.check("overdue", box_overdue.value)
    result_overdue
    return (result_overdue,)


@app.cell(hide_code=True)
def hints_overdue():
    L.hints(
        "overdue",
        [
            "`today - entry[\"collected\"]` is de leeftijd van een dataset in dagen, en `entry[\"keep\"]` de bewaartermijn. Welke vergelijking vraagt of de leeftijd meer is dan de bewaartermijn?",
            "Controleer met de hand met `overdue(C.DATASETS, 900)`: de calls zijn verzameld op dag 100, dus zijn de calls 800 dagen oud op dag 900, meer dan de 365 dagen. De transcripts zijn 500 dagen oud, binnen 730, en de chat logs 200, meer dan 90. De complaints (400 van 1825) en de street names (900 van 3650) zitten binnen de termijn, en de test voices zijn 100 dagen oud, meer dan 30. De check verwacht dus `[\"calls\", \"chat logs\", \"test voices\"]`.",
            "`        if today - entry[\"collected\"] ___ entry[\"keep\"]:`",
        ],
        why="`today - entry[\"collected\"] > entry[\"keep\"]` houdt de datasets over met een leeftijd boven de bewaartermijn. De check laat eerst gevallen zien waarin geen dataset precies zo oud is als de bewaartermijn, zodat een functie met `>=` pas bij de andere gevallen fout gaat, zoals bij `overdue({\"forms\": {\"collected\": 10, \"keep\": 90}}, 100)`, met de forms op de laatste dag van de 90 dagen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_misuses():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Gebruikt voor iets anders

        `misuses(uses, datasets)` geeft de gebruiken in `uses` buiten de regels van een dataset: door een team buiten de teams van de dataset, of voor een doel buiten de doelen van de dataset. `uses` is een lijst zoals `C.USES`, en `datasets` een dict zoals `C.DATASETS`. De `for` loopt door `uses`, en haalt elke tuple uit elkaar in `team`, `name` en `purpose`; `entry = datasets[name]` is de dict van de dataset, en bij een kloppende voorwaarde voegt `found.append((team, name, purpose))` het gebruik toe aan `found`. Vervang de `...` door een voorwaarde: `team` staat niet in `entry["teams"]`, of `purpose` staat niet in `entry["purposes"]`.

        De check roept `misuses(C.USES, C.DATASETS)` aan, en dat moet `[("service desk", "chat logs", "training"), ("voice team", "test voices", "training")]` geven. Daarna `misuses([("ads", "photos", "marketing"), ("ads", "photos", "research")], {"photos": {"teams": {"ads"}, "purposes": {"marketing"}}})`, dat `[("ads", "photos", "research")]` moet geven. Daarna volgen meer gevallen, onder andere met teams zonder toegang tot een dataset, een lege lijst en gebruiken in strijd met allebei de regels.
        """),
        L.task("Laat de voorwaarde kloppen als het team of het doel ontbreekt bij de dataset."),
    ])
    return


@app.cell(hide_code=True)
def exercise_misuses():
    box_misuses = L.code_box("misuses", lines=8)
    box_misuses
    return (box_misuses,)


@app.cell(hide_code=True)
def check_misuses(box_misuses):
    result_misuses = L.check("misuses", box_misuses.value)
    result_misuses
    return (result_misuses,)


@app.cell(hide_code=True)
def hints_misuses():
    L.hints(
        "misuses",
        [
            "`team not in entry[\"teams\"]` vraagt of het team ontbreekt bij de teams van de dataset, en `purpose not in entry[\"purposes\"]` of het doel ontbreekt bij de doelen. Welk woord verbindt de twee, zodat één overtreding genoeg is?",
            "Controleer met de hand met `misuses(C.USES, C.DATASETS)`: elk team in `C.USES` heeft toegang tot de eigen dataset. De service desk gebruikt de chat logs voor training, met kwaliteit als enige doel van de chat logs, en het voice team gebruikt de test voices voor training, met tests als enige doel. De andere zeven gebruiken mogen. De check verwacht dus `[(\"service desk\", \"chat logs\", \"training\"), (\"voice team\", \"test voices\", \"training\")]`.",
            "`        if team not in entry[\"teams\"] ___ purpose not in entry[\"purposes\"]:`",
        ],
        why="`team not in entry[\"teams\"] or purpose not in entry[\"purposes\"]` klopt zodra één van de twee regels gebroken is. De check laat eerst gevallen zien waarin elk team toegang heeft tot de eigen dataset, zodat een functie met alleen een controle van de doelen pas bij de andere gevallen fout gaat, zoals bij `misuses([(\"marketing\", \"calls\", \"quality\"), (\"voice team\", \"chat logs\", \"quality\")], C.DATASETS)`, met twee teams zonder toegang tot de gebruikte data.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_affected():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wat met de data meegaat

        Na verwijdering van een dataset dragen de modellen met deze dataset als trainingsdata nog steeds de kennis uit de dataset mee. `affected(models, removed)` geeft de namen van de modellen in `models` met minstens één dataset uit `removed` als trainingsdata. `models` is een dict zoals `C.MODELS`, en `removed` een set met namen van datasets. `found` begint als een lege `set()`, en de `for` loopt door `models.items()`, met de naam van elk model in `model` en de set met datasets van het model in `data`; bij een kloppende voorwaarde voegt `found.add(model)` het model toe. `data & removed` is de set met de datasets in allebei de sets. Vervang de `...` door een voorwaarde: `data` en `removed` hebben minstens één dataset gemeen.

        De check roept `affected(C.MODELS, {"calls"})` aan, en dat moet `{"CityVoice 1", "CityVoice 2"}` geven. Daarna `affected(C.MODELS, {"test voices"})`, dat `{"voice check"}` moet geven. Daarna volgen meer gevallen, onder andere met twee weggehaalde datasets, een lege set en de street names.
        """),
        L.task("Laat de voorwaarde kloppen als het model getraind is op minstens één weggehaalde dataset."),
    ])
    return


@app.cell(hide_code=True)
def exercise_affected():
    box_affected = L.code_box("affected", lines=7)
    box_affected
    return (box_affected,)


@app.cell(hide_code=True)
def check_affected(box_affected):
    result_affected = L.check("affected", box_affected.value)
    result_affected
    return (result_affected,)


@app.cell(hide_code=True)
def hints_affected():
    L.hints(
        "affected",
        [
            "`data & removed` is de set met de weggehaalde datasets uit de training van het model, en `len` geeft het aantal. Welke vergelijking van dit aantal zegt dat het model op minstens één van deze datasets getraind is?",
            "Controleer met de hand met `affected(C.MODELS, {\"calls\"})`: CityVoice 1 en CityVoice 2 zijn getraind op de calls, de router op de chat logs en de street names, de summarizer op de complaints en de transcripts, en de voice check op de test voices. De check verwacht dus `{\"CityVoice 1\", \"CityVoice 2\"}`.",
            "`        if len(data & removed) ___:`",
        ],
        why="`len(data & removed) > 0` klopt voor elk model met minstens één dataset uit `removed`. De check laat eerst gevallen zien waarin één dataset weg is, zodat een functie met `== 1` pas bij de andere gevallen fout gaat, zoals bij `affected(C.MODELS, {\"calls\", \"transcripts\"})`, met CityVoice 2 getraind op allebei.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_everalbum():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    In mei 2021 trof de FTC een schikking met Everalbum, de maker van een foto-app. Everalbum had gezichtsherkenning aangezet voor de meeste gebruikers, zonder te vragen, en had de foto's en video's van gebruikers met een gedeactiveerd account bewaard, tegen de eigen beloftes in.
    """)
    return


@app.cell(hide_code=True)
def choice_everalbum_cell():
    choice_everalbum = L.choice(
        "everalbum",
        question="Wat moest Everalbum volgens de schikking verwijderen, naast deze foto's en video's?",
        options={
            "fine": "Niets anders: Everalbum betaalde een boete",
            "right": "De modellen en algoritmes, ontwikkeld met de foto's en video's van de gebruikers",
            "app": "De hele app, uit elke appwinkel",
            "all": "Elke foto en video van elke gebruiker, ook van de gebruikers met een actief account, samen met elke back-up sinds de start van de app",
        },
        correct="right",
        why={
            "right": "Goed: volgens de schikking moet Everalbum de modellen en algoritmes verwijderen, ontwikkeld met de foto's en video's van de gebruikers. Met alleen de foto's weg zou de kennis van de modellen uit deze foto's blijven. Geen juridisch advies. Welke modellen zou je `affected` geven, met de foto's als dataset van de stad?",
            "fine": "De schikking ging verder dan geld. Was de data bewaard tegen een belofte in, hoe zit het dan met de dingen gebouwd met deze data?",
            "app": "De app mocht blijven. Wat had Everalbum gebouwd met de foto's zonder recht op bewaren?",
            "all": "De schikking ging over de foto's van de gebruikers met een gedeactiveerd account, en over de dingen gebouwd met deze foto's. Wat had Everalbum gebouwd met deze foto's?",
        },
    )
    choice_everalbum
    return (choice_everalbum,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) liet een inventaris van AI-tools zien wat een organisatie gebruikt; hier liet een inventaris van datasets zien wat een organisatie bewaart, waarvoor, en tot wanneer. In [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl) beschreef een datasheet één dataset; de inventaris voegt toe wie de dataset mag gebruiken, en hoe lang. Volgens je `overdue` zijn op dag 900 drie datasets in de verzonnen inventaris van CityVoice te lang bewaard: de calls, de chat logs en de test voices. Volgens je `misuses` breken twee gebruiken de doelbinding: de service desk traint op chat logs, en het voice team traint op test voices. Volgens je `affected` raakt het verwijderen van de drie te lang bewaarde datasets vier van de vijf modellen, en deze modellen moeten opnieuw getraind of verwijderd worden. De zaken van de FTC tegen Amazon en Everalbum laten dezelfde keten in de praktijk zien. Hierna volgt op de route van dit domein *Veiligheidscultuur: organisaties waar zelden iets misgaat*: regels en inventarissen werken het best waar mensen problemen zonder angst melden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_everalbum, result_affected, result_misuses, result_overdue):
    L.wrap_up(result_overdue, result_misuses, result_affected, choice_everalbum)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
