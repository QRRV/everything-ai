# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-transparency-artifacts. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-transparency-artifacts", "nl")
    C = L.checks   # score, due en missing, de index, de labs, de modellen en het register van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Effectbeoordelingen: IAMA, FRIA en DPIA](/course/open/gov-impact-assessments?lang=nl) en [Voor wie werkt het? Model cards en system cards](/course/open/sys-model-card?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_dpia():
    quick_dpia = L.choice(
        "quick-dpia",
        question="`dpia(projects)` gaf de namen van de plannen met twee of meer criteria. Wat geeft `dpia({\"camera wall\": [\"monitoring\", \"large scale\", \"new technology\"], \"app\": [\"new technology\"]})`?",
        options={
            "app": "`[\"app\"]`",
            "right": "`[\"camera wall\"]`",
            "both": "`[\"camera wall\", \"app\"]`",
            "none": "`[]`, want een plan heeft precies twee criteria nodig, en `camera wall` voldoet aan drie en `app` aan één",
        },
        correct="right",
        why={
            "right": "Goed: `camera wall` voldoet aan drie criteria, en drie is twee of meer; `app` voldoet aan één. Een beoordeling zoals een DPIA blijft meestal binnen de organisatie. Hoe komen mensen buiten de organisatie te weten wat een systeem doet?",
            "app": "`app` voldoet aan één criterium. Hoeveel vraagt de vuistregel? Zie [Effectbeoordelingen: IAMA, FRIA en DPIA](/course/open/gov-impact-assessments?lang=nl).",
            "both": "`app` voldoet alleen aan één criterium. Komt `app` in de lijst? Zie [Effectbeoordelingen: IAMA, FRIA en DPIA](/course/open/gov-impact-assessments?lang=nl).",
            "none": "De voorwaarde was `len(criteria) >= 2`: twee of meer. Is drie genoeg? Zie [Effectbeoordelingen: IAMA, FRIA en DPIA](/course/open/gov-impact-assessments?lang=nl).",
        },
    )
    quick_dpia
    return (quick_dpia,)


@app.cell(hide_code=True)
def quick_check_card():
    quick_card = L.choice(
        "quick-card",
        question="De cijferlezer van de course leest 929 van de 1.000 testcijfers goed, allemaal geschreven door scholieren. Wat hoort de model card toe te voegen aan dat ene getal?",
        options={
            "nothing": "Niets: 929 van de 1.000 zegt hoe goed de lezer werkt",
            "right": "De score per groep schrijvers en per omstandigheid, met het aantal cijfers achter elke score",
            "code": "De code van de lezer",
            "more": "Alleen een grotere test set met cijfers van dezelfde scholieren, zodat dat ene getal preciezer wordt en geen ander getal nodig is",
        },
        correct="right",
        why={
            "right": "Goed: één score over één groep schrijvers verbergt voor wie de lezer slechter werkt, en zo meldt een card elke groep en elke omstandigheid apart, met het aantal voorbeelden erachter. Een model card is één document om een model te openen voor controle. Welke andere documenten zijn er?",
            "nothing": "929 van de 1.000 gaat over één groep schrijvers. Wat voegt een card toe? Zie [Voor wie werkt het? Model cards en system cards](/course/open/sys-model-card?lang=nl).",
            "code": "Een card beschrijft een model in woorden en getallen; de code zegt weinig over voor wie het model werkt. Wat voegt een card toe? Zie [Voor wie werkt het? Model cards en system cards](/course/open/sys-model-card?lang=nl).",
            "more": "Meer cijfers van dezelfde groep zeggen nog niets over andere schrijvers of andere omstandigheden. Wat voegt een card toe? Zie [Voor wie werkt het? Model cards en system cards](/course/open/sys-model-card?lang=nl).",
        },
    )
    quick_card
    return (quick_card,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Effectbeoordelingen: IAMA, FRIA en DPIA](/course/open/gov-impact-assessments?lang=nl) keek een organisatie vooruit naar wat een systeem met mensen kan doen. Dat werk gebeurt meestal binnen de organisatie. Toezichthouders, onderzoekers, journalisten en rechthebbenden kunnen alleen controleren wat openbaar is, net als de mensen over wie een systeem beslist. De model card uit [Voor wie werkt het? Model cards en system cards](/course/open/sys-model-card?lang=nl) is zo'n document; deze les zet de model card naast de andere documenten, van datasheets tot openbare registers, en naast twee manieren waarop de buitenwereld om meer vraagt: de samenvatting van de trainingsdata waar de AI Act om vraagt, en een index met een score voor hoeveel ontwikkelaars openbaar maken. In december 2025 vonden de onderzoekers achter deze index dat ontwikkelaars minder openbaar maakten dan een jaar eerder. Je scoort verzonnen labs op een kleine index, rekent uit wanneer de samenvattingen van verzonnen modellen uiterlijk openbaar moeten zijn, en vindt de gaten in het openbare register van een verzonnen gemeente.

    **Een voorbeeld uit het dagelijks leven.** Op een pak eten staan de ingrediënten en de plek waar het gemaakt is. Je kunt de fabriek niet bezoeken, maar je kunt het etiket lezen en twee merken vergelijken, en een inspecteur kan controleren of het etiket klopt. Een etiket met de helft van de regels leeg zegt ook iets.
    """)
    return


@app.cell(hide_code=True)
def predict_top():
    guess_top = L.guess(
        "top",
        question="In oktober 2023 presenteerden onderzoekers van Stanford de Foundation Model Transparency Index: 100 indicatoren van wat een ontwikkelaar openbaar maakt, zoals de data waarvan een model leerde en hoe mensen het model gebruiken, elk goed voor één punt. De onderzoekers scoorden 10 ontwikkelaars. Wat was de hoogste score? Antwoord voordat je verder leest.",
        options={
            "ninety": "92 van de 100",
            "seventy": "75 van de 100",
            "right": "54 van de 100",
            "full": "100 van de 100: minstens één ontwikkelaar maakte alles openbaar waar de index naar vraagt",
        },
        reveal="**54.** Meta scoorde het hoogst, met 54 van de 100, en de onderzoekers noemden dat een magere score. De slechtste score was 12, en later gaven de onderzoekers 37 als het gemiddelde van 2023. Een score telt wat een ontwikkelaar openbaar maakt, en zegt niet of het model goed of veilig is. In Oefening 1 tel je de punten van verzonnen labs, domein per domein.",
    )
    guess_top
    return (guess_top,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Transparency artifact.** Voor governance moeten anderen de informatie kunnen controleren. Een transparency artifact is een document dat een deel van een AI-systeem opent voor controle door mensen buiten het team van de makers. Elk document kijkt naar een ander deel van het systeem, en heeft een andere lezer voor ogen.

        **Cards en datasheets.** Een model card beschrijft één model: waarvoor het model is en waarvoor niet, en hoe goed het model werkt per groep en per omstandigheid; het idee komt van Margaret Mitchell en collega's (2019). Een datasheet beschrijft één dataset: waarom de dataset gemaakt is, wat erin zit, hoe de data verzameld is, en waarvoor de dataset niet bedoeld is; het idee komt van Timnit Gebru en collega's (2021). Een system card beschrijft een heel systeem met de modellen en de maatregelen eromheen, zoals OpenAI in 2023 deed voor GPT-4. Alle drie zijn vrijwillig: de ontwikkelaar beslist wat erin komt.

        **Openbare registers.** Een register zet de systemen van een organisatie op een rij, elk met velden zoals het doel, de data en het menselijk toezicht. In december 2022 lanceerde de Nederlandse overheid de eerste versie van het Algoritmeregister, waarin elke overheidsorganisatie de eigen algoritmes kan publiceren; geen enkel veld is nog verplicht. De AI Act vraagt de Europese Commissie om samen met de lidstaten een EU-databank op te zetten voor de AI-systemen met een hoog risico uit bijlage III: aanbieders registreren daar de systemen, net als gebruiksverantwoordelijken bij of namens een overheidsinstantie. De informatie moet openbaar en gebruiksvriendelijk toegankelijk zijn, op één afgeschermd deel na.

        **Training data summary.** Artikel 53 van de AI Act vraagt elke aanbieder van een AI-model voor algemene doeleinden om een samenvatting te publiceren van de content waarop het model getraind is. Op 24 juli 2025 publiceerde het AI-bureau het formulier voor deze samenvatting. Het formulier heeft drie delen: algemene informatie, een lijst met databronnen, en relevante kanten van de verwerking van de data. De bronnen zijn van vijf soorten: openbare datasets, private datasets, van online bronnen geschraapte data, gebruikersdata en synthetische data. Voor data van het web noemt de samenvatting de bovenste 10% van alle geschraapte domeinen; een klein of middelgroot bedrijf noemt de bovenste 5% of 1.000 domeinen, het kleinste aantal van de twee. Het detailniveau verschilt per soort bron, om bedrijfsgeheimen te beschermen, en zo noemt een samenvatting de belangrijkste bronnen, niet elk afzonderlijk werk. De samenvatting moet uiterlijk openbaar zijn op het moment dat een model op de Europese markt komt, en wordt elke zes maanden bijgewerkt, of eerder als nieuwe trainingsdata er veel aan veranderen. De plicht geldt sinds 2 augustus 2025; voor een model van voor deze datum moet de samenvatting uiterlijk op 2 augustus 2027 openbaar zijn. Vanaf 2 augustus 2026 kan het AI-bureau de plicht handhaven, met boetes tot 3% van de wereldwijde jaaromzet van de aanbieder of 15 miljoen euro, het hoogste bedrag van de twee. De samenvatting is bedoeld om partijen met een gerechtvaardigd belang, zoals auteursrechthebbenden, te helpen bij het uitoefenen van de rechten onder het Unierecht.

        **Transparantie-index.** Onderzoekers van Stanford, Berkeley, Princeton en MIT maken de Foundation Model Transparency Index. De index wacht niet tot ontwikkelaars een formulier invullen: de index controleert wat elke ontwikkelaar openbaar maakt, met een vaste lijst van 100 indicatoren, elk goed voor één punt. De indicatoren vallen in drie domeinen: upstream, de middelen voor een model, zoals de data, de arbeid en de rekenkracht; het model zelf, zoals wat het model kan, de risico's en wat deze risico's beperkt; en downstream, hoe het model verspreid en gebruikt wordt, zoals de gebruiksvoorwaarden en de bescherming van gebruikersdata. In 2023 scoorden 10 ontwikkelaars tussen 12 en 54. In de index van december 2025 scoorden 13 bedrijven gemiddeld slechts 40 punten, na 58 in 2024: IBM haalde 95, het hoogste in de geschiedenis van de index, terwijl xAI en Midjourney op 14 uitkwamen, en Meta zakte van 60 naar 31. Over de trainingsdata en de rekenkracht voor de training waren bedrijven het minst open, en 10 van de 13 maakten niets openbaar van de belangrijkste informatie over de gevolgen voor het milieu. Een van de onderzoekers, Rishi Bommasani, zei het in 2023 zo: zonder transparantie kunnen toezichthouders niet eens de juiste vragen stellen, en nog minder iets doen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Waar elk document naar kijkt, van links naar rechts. Upstream staan de data, de arbeid en de rekenkracht: een datasheet en de training data summary kijken daar. Een model card kijkt naar het model, en een system card en een openbaar register kijken downstream, naar het gebruik van een systeem en de mensen voor wie het systeem gevolgen heeft. Een transparantie-index scoort alle drie de domeinen met één vaste lijst, dezelfde voor elke ontwikkelaar.

        **De data in code.** `C.INDEX` is een kleine index, verzonnen door de course: een dict met twaalf indicatoren, elk met het domein, vier per domein, zoals `"compute": "upstream"`. `C.DOMAINS` is de lijst met de drie domeinen: `["upstream", "model", "downstream"]`. `C.REPORTS` is een dict met vier verzonnen labs, elk met de lijst van de openbare indicatoren van dat lab. `C.MODELS` is een dict met zes verzonnen AI-modellen voor algemene doeleinden, elk met de dag waarop het model op de Europese markt kwam, als jaar-maand-dag, zoals `"beta": "2025-06-30"`. `C.FIELDS` is de lijst met de vijf velden van het openbare register van een verzonnen gemeente: `["purpose", "data", "human oversight", "risks", "contact"]`. `C.REGISTER` is een dict met vijf beschrijvingen uit dat register, elk een dict met de velden van de beschrijving en de tekst van elk veld; een veld kan ontbreken, of er staan met een lege tekst. Alles is verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **transparency artifact** | trens-PEE-ruhn-sie AR-tie-fekt | een document dat een deel van een AI-systeem opent voor controle door mensen buiten het team, zoals een model card, een datasheet of een beschrijving in een register | `C.REGISTER` |
        | **training data summary** | TREE-ning DEE-tuh SUM-muh-rie | de openbare samenvatting van de content waarop een AI-model voor algemene doeleinden getraind is, waar de AI Act de aanbieder om vraagt | `C.MODELS` |
        | **transparantie-index** | trans-paa-RAN-sie-IN-deks | een score voor hoeveel ontwikkelaars openbaar maken, gemeten op een vaste lijst van indicatoren | `C.INDEX` |
        | **indicator** | in-die-KAA-tor | één onderdeel van een index, goed voor een punt als de ontwikkelaar het onderdeel openbaar maakt | `C.INDEX["compute"]` |
        | `a and b` | | `True` als `a` en `b` allebei kloppen | `True and False` geeft `False` |
        | `a < b` voor teksten | | twee teksten worden teken voor teken vergeleken, en zo vergelijk je datums als jaar-maand-dag net als de dagen | `"2025-06-30" < "2025-08-02"` geeft `True` |
        | `a not in d` | | `True` als de dict `d` geen key `a` heeft | `"risks" not in {"purpose": "x"}` geeft `True` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De samenvatting van de trainingsdata, het formulier en de EU-databank staan hier samengevat zoals de course de bronnen las op 3 december 2026; de pagina van de Commissie over het formulier is voor het laatst bijgewerkt op 26 maart 2026. De index, de labs, de modellen en het register in de oefeningen zijn verzonnen door de course, en vereenvoudigd."),
        L.watch_out("Een hoge score is geen goed model. De index telt wat een ontwikkelaar openbaar maakt, en richt zich bewust niet op een oordeel over maatschappelijk verantwoord ondernemen. Ook een model met een volle card kan bepaalde groepen benadelen, en een beschrijving in een register met elk veld ingevuld kan nog steeds weinig zeggen."),
        L.watch_out("Transparantie heeft eigen grenzen. Bedrijfsgeheimen, veiligheid en privacy kunnen redenen zijn om iets achter te houden: de samenvatting vraagt minder detail over sommige bronnen om bedrijfsgeheimen te beschermen, en de EU-databank schermt één deel af voor het publiek. Vraag wat een lezer nodig heeft, en niet alleen hoeveel velden vol zijn."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een AI-systeem te openen voor controle, of om een systeem van buitenaf te controleren:

    1. Vraag wie het document leest en wat deze lezer nodig heeft: een toezichthouder, een onderzoeker, een rechthebbende, of iemand over wie het systeem beslist.
    2. Kies het document voor het deel: een datasheet voor data, een model card voor een model, een system card voor een heel systeem, een beschrijving in een register voor een toepassing, en de training data summary voor een AI-model voor algemene doeleinden op de Europese markt.
    3. Vul elk veld in; schrijf op dat iets onbekend is als je het niet weet, en zet er een datum bij.
    4. Publiceer het document op een plek waar mensen kijken, en werk het bij als het systeem verandert: de training data summary elke zes maanden, of eerder.
    5. Tel van buitenaf wat openbaar is met een vaste lijst, zoals een index doet, en zoek de ontbrekende en lege velden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel telt de openbare indicatoren van elk lab en zoekt één indicator en één model op. Daarna vergelijkt de cel een datum en controleert twee velden van het register. Voer de cel uit.
    """)
    return


@app.cell
def example_labs():
    for lab, disclosed in C.REPORTS.items():
        print(lab, len(disclosed), "/", len(C.INDEX))
    print(C.INDEX["compute"], "compute" in C.REPORTS["Lab B"])
    print(C.MODELS["beta"], C.MODELS["beta"] < "2025-08-02")
    print("risks" not in C.REGISTER["parking scan"], C.REGISTER["benefit check"]["risks"] == "")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.REPORTS.items()` geeft elk lab met de lijst, en `len(disclosed)` telt de openbare indicatoren: Lab A maakt 11 van de 12 openbaar, Lab D 8, Lab B 6 en Lab C 3. `C.INDEX["compute"]` is `upstream`, en Lab B houdt de rekenkracht voor zich, en zo geeft `"compute" in C.REPORTS["Lab B"]` de waarde `False`. `C.MODELS["beta"]` is `2025-06-30`, en `"2025-06-30" < "2025-08-02"` geeft `True`: beta was voor 2 augustus 2025 op de markt. `"risks" not in C.REGISTER["parking scan"]` geeft `True`: de beschrijving van `parking scan` heeft geen veld voor de risico's. Bij `benefit check` staat dit veld er wel, alleen geeft `C.REGISTER["benefit check"]["risks"] == ""` de waarde `True`: de tekst is leeg. In Oefening 1 telt `score` de punten van een lab in één domein; in Oefening 2 geeft `due` de dag waarop de samenvatting van elk model uiterlijk openbaar moet zijn; in Oefening 3 vindt `missing` de ontbrekende en lege velden van een beschrijving.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_score():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Punten per domein

        `score(index, disclosed, domain)` geeft de punten van een lab in één domein: het aantal indicatoren in `index` van het domein `domain` met openbare informatie van het lab. `index` is een dict zoals `C.INDEX`, `disclosed` een lijst zoals `C.REPORTS["Lab B"]`, en `domain` een van de drie domeinen, zoals `"model"`. `points` begint op 0, en de `for` gaat door `index.items()`, met elke indicator in `indicator` en het domein van de indicator in `its_domain`; als de voorwaarde na `if` klopt, telt `points = points + 1` er een punt bij. Vervang de `...` door een voorwaarde: `its_domain` is `domain`, en `indicator` staat in `disclosed`.

        De check roept `score(C.INDEX, C.REPORTS["Lab B"], "model")` aan, en dat moet `4` geven. Daarna `score({"data sources": "upstream", "compute": "upstream", "risks": "model"}, ["data sources", "compute", "risks"], "upstream")`, dat `2` moet geven. Daarna volgen meer gevallen, onder andere met Lab B voor upstream, een lab zonder openbare informatie en een kleinere index.
        """),
        L.task("Laat de voorwaarde kloppen voor een openbare indicator van het domein."),
    ])
    return


@app.cell(hide_code=True)
def exercise_score():
    box_score = L.code_box("score", lines=7)
    box_score
    return (box_score,)


@app.cell(hide_code=True)
def check_score(box_score):
    result_score = L.check("score", box_score.value)
    result_score
    return (result_score,)


@app.cell(hide_code=True)
def hints_score():
    L.hints(
        "score",
        [
            "`its_domain == domain` vraagt of de indicator bij het domein hoort, en `indicator in disclosed` of het lab de indicator openbaar maakt. Welk woord verbindt de twee, zodat de twee allebei moeten kloppen?",
            "Controleer met de hand met `score(C.INDEX, C.REPORTS[\"Lab B\"], \"model\")`: de vier indicatoren van het model zijn `capabilities`, `risks`, `evaluations` en `access`, en Lab B maakt alle vier openbaar. Lab B maakt `usage policy` en `user data` ook openbaar, alleen horen deze twee bij downstream. De check verwacht zo `4`.",
            "`        if its_domain == domain ___ indicator in disclosed:`",
        ],
        why="`its_domain == domain and indicator in disclosed` geeft een punt voor een openbare indicator van het domein. De check laat eerst gevallen zien waarin het lab elke indicator van het domein openbaar maakt, en zo gaat een functie met alleen `its_domain == domain` pas mis in de andere gevallen, zoals `score(C.INDEX, C.REPORTS[\"Lab B\"], \"upstream\")`, waar Lab B niets openbaar maakt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_due():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wanneer de samenvatting openbaar moet zijn

        `due(models)` geeft voor elk model de dag waarop de samenvatting van de trainingsdata uiterlijk openbaar moet zijn: voor een model van voor 2 augustus 2025 is dat 2 augustus 2027; voor elk ander model de dag waarop het model op de markt kwam. `models` is een dict zoals `C.MODELS`. `dates` begint als lege dict, en de `for` gaat door `models.items()`, met de naam van elk model in `name` en de dag in `placed`; als de voorwaarde klopt, krijgt het model `"2027-08-02"`, en anders de eigen dag. Een dag staat als jaar-maand-dag, zoals `"2025-06-30"`. Twee teksten worden teken voor teken vergeleken, en zo geeft `"2025-06-30" < "2025-08-02"` de waarde `True`: datums in deze vorm vergelijk je net als de dagen zelf. Vervang de `...` door een voorwaarde: `placed` komt voor `"2025-08-02"`.

        De check roept `due(C.MODELS)` aan, en dat moet `{"alpha": "2027-08-02", "beta": "2027-08-02", "gamma": "2025-09-15", "delta": "2027-08-02", "epsilon": "2026-02-01", "zeta": "2026-10-05"}` geven. Daarna `due({"eta": "2025-08-01", "theta": "2026-01-10"})`, dat `{"eta": "2027-08-02", "theta": "2026-01-10"}` moet geven. Daarna volgen meer gevallen, onder andere met een model van precies 2 augustus 2025, een lege dict en een model uit 2022.
        """),
        L.task("Laat de voorwaarde kloppen voor een model van voor 2 augustus 2025."),
    ])
    return


@app.cell(hide_code=True)
def exercise_due():
    box_due = L.code_box("due", lines=9)
    box_due
    return (box_due,)


@app.cell(hide_code=True)
def check_due(box_due):
    result_due = L.check("due", box_due.value)
    result_due
    return (result_due,)


@app.cell(hide_code=True)
def hints_due():
    L.hints(
        "due",
        [
            "`placed` is de dag waarop een model op de markt kwam, als jaar-maand-dag, en zulke datums vergelijk je net als de dagen. Welk teken vraagt of de ene dag voor de andere komt?",
            "Controleer met de hand met `due(C.MODELS)`: alpha, beta en delta kwamen voor 2 augustus 2025 op de markt en krijgen `\"2027-08-02\"`; gamma, epsilon en zeta kwamen later en houden de eigen dag.",
            "`        if placed ___ \"2025-08-02\":`",
        ],
        why="`placed < \"2025-08-02\"` klopt voor een model van voor 2 augustus 2025. De check laat eerst gevallen zien zonder model van precies 2 augustus 2025, en zo gaat een functie met `<=` pas mis in de andere gevallen, zoals `due({\"iota\": \"2025-08-02\", \"kappa\": \"2024-12-01\"})`, waar iota uitkwam op de eerste dag van de plicht.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Gaten in het register

        `missing(entry, fields)` geeft de velden uit `fields` met een gat in een beschrijving uit het register: een ontbrekend veld, of een veld met een lege tekst `""`. `entry` is een dict zoals `C.REGISTER["waste route"]`, en `fields` een lijst zoals `C.FIELDS`. `gaps` begint als lege lijst, en de `for` gaat door `fields`, met elk veld in `field`; als de voorwaarde klopt, voegt `gaps.append(field)` het veld toe. Python leest `or` van links naar rechts en stopt bij de eerste test met de uitkomst `True`, en zo komt een test na `or` alleen aan de beurt als de eerste test niet klopt. Vervang de `...` door een voorwaarde: `field` staat niet in `entry`, of `entry[field]` is `""`.

        De check roept `missing(C.REGISTER["waste route"], C.FIELDS)` aan, en dat moet `["data", "human oversight", "risks"]` geven. Daarna `missing({"purpose": "count bikes", "contact": "traffic desk"}, ["purpose", "data", "contact"])`, dat `["data"]` moet geven. Daarna volgen meer gevallen, onder andere met `benefit check`, een lege beschrijving en de chatbot.
        """),
        L.task("Laat de voorwaarde kloppen voor een ontbrekend of leeg veld."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=7)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "`field not in entry` vraagt of het veld in de beschrijving ontbreekt, en `entry[field] == \"\"` of de tekst leeg is. Welk woord verbindt de twee, zodat één van de twee genoeg is, en welke test moet als eerste komen?",
            "Controleer met de hand met `missing(C.REGISTER[\"waste route\"], C.FIELDS)`: `waste route` heeft alleen een `purpose` en een `contact`, en zo ontbreken `data`, `human oversight` en `risks`. De check verwacht zo `[\"data\", \"human oversight\", \"risks\"]`.",
            "`        if field not in entry ___ entry[field] == \"\":`",
        ],
        why="`field not in entry or entry[field] == \"\"` houdt een ontbrekend of leeg veld over, en `entry[field]` komt alleen aan de beurt als het veld er is. De check laat eerst gevallen zien zonder veld met een lege tekst, en zo gaat een functie met alleen `field not in entry` pas mis in de andere gevallen, zoals `missing(C.REGISTER[\"benefit check\"], C.FIELDS)`, met een leeg menselijk toezicht en lege risico's.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decline():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    In december 2025 scoorde de Foundation Model Transparency Index 13 bedrijven op een nieuwe lijst van 100 indicatoren. IBM scoorde 95 van de 100, het hoogste in de geschiedenis van de index.
    """)
    return


@app.cell(hide_code=True)
def choice_decline_cell():
    choice_decline = L.choice(
        "decline",
        question="Wat gebeurde er sinds 2024 met de gemiddelde score van de ontwikkelaars?",
        options={
            "rose": "Gestegen, van 58 naar 75",
            "right": "Gedaald, van 58 naar 40",
            "same": "Rond 58 gebleven",
            "law": "Gestegen naar 95 voor elk bedrijf, want de AI Act laat elke ontwikkelaar nu alle 100 indicatoren openbaar maken",
        },
        correct="right",
        why={
            "right": "Goed: het gemiddelde daalde van 58 in 2024 naar 40 in 2025. Meta ging van 60 naar 31 en Mistral van 55 naar 18, terwijl IBM, Writer en AI21 Labs het hoogst scoorden. Welke van je drie functies telt wat een lab openbaar maakt?",
            "rose": "Rond 75 scoorden de bedrijven aan de top. Wat gebeurde er met het gemiddelde van alle 13?",
            "same": "De onderzoekers noemden het verslag *Transparency in AI is on the Decline*. Welke kant ging het gemiddelde op?",
            "law": "De AI Act vraagt om een samenvatting van de trainingsdata, niet om de 100 indicatoren van de index, en de 13 scores liepen ver uiteen. Wat gebeurde er met het gemiddelde?",
        },
    )
    choice_decline
    return (choice_decline,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Effectbeoordelingen: IAMA, FRIA en DPIA](/course/open/gov-impact-assessments?lang=nl) woog een organisatie de gevolgen van een systeem af, meestal binnen de eigen muren; hier openden documenten een systeem voor mensen buiten de organisatie. De model card uit [Voor wie werkt het? Model cards en system cards](/course/open/sys-model-card?lang=nl) is er een van. Volgens je `score` scoort elk verzonnen lab upstream het slechtst, en geen enkel lab maakt het energieverbruik openbaar: Lab B krijgt 4 van de 4 voor het model en 0 voor upstream, net zoals de index van 2025 bedrijven het minst open vond over de trainingsdata en de rekenkracht. Volgens je `due` hebben drie van de zes modellen, alpha, beta en delta, tot 2 augustus 2027, en moesten de samenvattingen van gamma, epsilon en zeta openbaar zijn op de dag van de lancering van elk model. Volgens je `missing` zijn 9 van de 25 velden van het register gaten, 5 ontbrekend en 4 leeg, en alleen de chatbot is compleet. Hierna volgt op de route van dit domein *Leren van incidenten*: van wat een ontwikkelaar zegt bij de lancering, naar wat er daarna misgaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_decline, result_due, result_missing, result_score):
    L.wrap_up(result_score, result_due, result_missing, choice_decline)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
