# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-algorithm-register. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-algorithm-register", "nl")
    C = L.checks   # share, top en missing, het register, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl) en [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_high_risk():
    quick_high_risk = L.choice(
        "quick-high-risk",
        question="Een gemeente gebruikt een AI-systeem dat beoordeelt of mensen die een bijstandsuitkering aanvragen er recht op hebben. Heeft het systeem volgens de AI Act een hoog risico?",
        options={
            "toys": "Nee: alleen producten zoals speelgoed",
            "right": "Ja: uitkeringen zijn een gebied van bijlage III",
            "government": "Nee: de AI Act laat overheden buiten schot",
            "harm": "Pas als het systeem een keer verkeerd over iemand besliste, want de AI Act bepaalt het risico aan wat een systeem deed",
        },
        correct="right",
        why={
            "right": "Goed: essentiële openbare diensten en uitkeringen zijn een van de acht gebieden van bijlage III, en beoordelen wie een uitkering mag krijgen is zo'n toepassing. In welke categorie van het Nederlandse register hoort zo'n systeem?",
            "toys": "Producten zoals speelgoed zijn de route van bijlage I; bijlage III voegt toepassingen in acht gebieden toe, en openbare uitkeringen zijn een van deze gebieden. Welke route geldt hier? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "government": "Bijlage III noemt zelf overheidsinstanties, zoals bij openbare uitkeringen en diensten. Is beoordelen wie een uitkering mag krijgen een van de gebieden? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
            "harm": "Het risico gaat over het gebruik waarvoor een systeem bedoeld is, nog voordat er schade is, zodat de eisen de schade kunnen voorkomen. Welk gebied van bijlage III is dit gebruik? Zie [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl).",
        },
    )
    quick_high_risk
    return (quick_high_risk,)


@app.cell(hide_code=True)
def quick_check_size():
    quick_size = L.choice(
        "quick-size",
        question="Een tabel `df` heeft een kolom `\"kind\"`. Wat geeft `df.groupby(\"kind\").size()`?",
        options={
            "kinds": "Het aantal verschillende soorten",
            "right": "Voor elke soort het aantal rijen met deze soort",
            "rows": "Het aantal rijen van de tabel",
            "letters": "Voor elke rij hoeveel letters de soort heeft, want size meet de tekst in een vakje",
        },
        correct="right",
        why={
            "right": "Goed: `.size()` na `groupby` telt de rijen van elke groep, dezelfde getallen als `value_counts`, op naam gesorteerd. Hoe maak je van zo'n telling een deel van alle rijen?",
            "kinds": "Dat is één getal voor de hele tabel; `.size()` na `groupby` geeft één getal per groep. Welk getal? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "rows": "Dat geeft `len(df)`, één getal voor de hele tabel; `.size()` na `groupby` geeft één getal per groep. Welk getal? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "letters": "`.size()` telt rijen, geen letters; na `groupby` telt `.size()` de rijen van elke groep. Welk getal krijgt elke groep? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
        },
    )
    quick_size
    return (quick_size,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Nederlandse gemeenten, ministeries en uitvoeringsorganisaties gebruiken algoritmes om te beslissen wie een uitkering krijgt, welke belastingaangifte nog eens bekeken wordt, of welke vergunning gecontroleerd wordt. In [Meer algoritmes die over mensen oordeelden](/course/open/rai-case-dutch-algorithms?lang=nl) zag je dat de mensen om wie het ging vaak niet konden zien wat er meetelde, en dat overheidsorganisaties de eigen algoritmes kunnen beschrijven in het Algoritmeregister. Zo'n lijst is slechts zo nuttig als wat erin staat. De data is open, en iedereen kan de data downloaden en tellen. In deze les lees je de eigen download van het register van 2 december 2026, en schrijf je functies voor het deel van elke groep, de organisaties van één soort met de meeste beschrijvingen, en hoe vaak een veld leeg blijft.

    **Een voorbeeld uit het dagelijks leven.** Een menukaart met de allergenen van elk gerecht helpt, zolang de keuken de kaart invult. Een gerecht zonder opmerking kan toch noten bevatten: een lege plek zegt alleen dat niemand er iets schreef.
    """)
    return


@app.cell(hide_code=True)
def predict_high_risk():
    guess_high_risk = L.guess(
        "high-risk",
        question="Op 2 december 2026 stonden er 1.683 beschrijvingen van algoritmes in het Algoritmeregister. Hoeveel daarvan registreerden de organisaties als hoog-risico AI-systeem? Antwoord voordat je verder leest.",
        options={
            "right": "45",
            "hundreds": "Ongeveer 400",
            "half": "Ongeveer 900",
            "most": "Ongeveer 1.500: de meeste algoritmes van een overheid beslissen over mensen",
        },
        reveal="**45**, of 2,7%. De organisaties registreerden 733 beschrijvingen als impactvol algoritme en 905 als overig algoritme. Elke organisatie kiest de categorie zelf, volgens de eigen lezing van de AI Act, en de regels van de AI Act voor de systemen uit bijlage III gelden vanaf 2 december 2027. In Oefening 1 reken je deze delen uit, en in Oefening 3 hoe vaak een hoog-risico AI-systeem een veld leeg laat.",
    )
    guess_high_risk
    return (guess_high_risk,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het Algoritmeregister.** In december 2022 lanceerde staatssecretaris Van Huffelen de eerste versie van het Algoritmeregister, op algoritmes.overheid.nl; sindsdien kan elke Nederlandse overheidsorganisatie de eigen algoritmes erin publiceren. Het ministerie van Binnenlandse Zaken en Koninkrijksrelaties (BZK) leidt het register. De Handreiking Algoritmeregister van mei 2025 gaat uit van publiceren, tenzij: bij twijfel publiceer je. Wat organisaties aanleveren is open data onder CC0, en iedereen mag de data downloaden en hergebruiken.

        **Wat erin komt.** De handreiking deelt algoritmes in vier categorieën in, zoals de afbeelding laat zien. A: hoog-risico AI-systemen volgens de definitie van de AI Act, en deze systemen horen hoe dan ook in het register; de motie-Dekker-Abdulaziz, aangenomen op 13 juni 2023, vraagt de rijksoverheid om alle nieuwe hoog-risico AI-systemen te registreren. B: impactvolle algoritmes, gebruikt in een proces met directe gevolgen voor mensen of organisaties, met een significant effect op de uitkomst, zoals een risicoscan of de keuze wie gecontroleerd wordt. C: algoritmes met een andere reden om te publiceren, zoals het publieke debat, of vragen die vaak komen. D: uitzonderingen, zoals opsporing, handhaving, defensie en inlichtingen; zulke algoritmes kunnen gedeeltelijk of helemaal niet gepubliceerd worden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De velden.** De Publicatiestandaard van juni 2024 legt de velden van een beschrijving vast: de naam, de organisatie, de status en de publicatiecategorie, en velden zoals het doel, de wettelijke basis, de impacttoetsen, zoals een DPIA, de menselijke tussenkomst, het risicobeheer, de gegevens en de leverancier. Het register publiceert een beschrijving pas als een paar basisvelden ingevuld zijn, zoals de naam, de organisatie, de status en de categorie. Geen enkel veld is al wettelijk verplicht: volgens de handreiking bestaat er (nog) geen wettelijke verplichting, en uiteindelijk wordt ook het registreren zelf wettelijk verplicht. De website laat bij sommige lege velden zien dat deze velden niet ingevuld zijn, en verbergt andere: een lege wettelijke basis zie je helemaal niet. De download bevat elk veld, ingevuld of niet.
        """),
        mo.md(r"""
        **De download als tabel.** `C.REGISTER` bevat het uittreksel van de course uit de download van 2 december 2026: één rij per beschrijving, 1.683 rijen van 359 organisaties, met de kolommen `"id"`, `"name"`, `"organization"`, `"org_id"`, `"kind"`, `"category"`, `"status"` en `"published"`, en zes velden. `"kind"` is de lezing van de course van de code van elke organisatie in het register: `"municipality"` voor een gemeente, `"province"` voor een provincie, `"water board"` voor een waterschap, `"joint body"` voor een samenwerkingsverband van overheden, zoals een omgevingsdienst, `"ministry"` voor een ministerie, `"independent body"` voor een zelfstandig bestuursorgaan (zbo) zoals UWV, en `"other"`, zoals de Belastingdienst en de politie. `"category"` is `"high-risk AI"`, `"impactful"` of `"other"`, en `"status"` is `"in use"`, `"in development"` of `"out of use"`. De zes velden, `"lawful_basis"`, `"impact_assessment"`, `"risks"`, `"human_oversight"`, `"data_sources"` en `"provider"`, bevatten `1` als de organisatie er iets in schreef en `0` als het veld leeg is. Het gemiddelde van zo'n kolom is het deel enen, de ingevulde velden, en 1 min het gemiddelde is het deel lege velden.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **impactvol algoritme** | im-PAKT-vol al-go-RIT-me | een algoritme in een proces met directe gevolgen voor mensen of organisaties, met een significant effect op de uitkomst, zoals een risicoscan of de keuze wie gecontroleerd wordt; de Nederlandse handreiking rekent de hoog-risico AI-systemen er ook toe, en vraagt om al deze algoritmes in het register op te nemen | `"impactful"` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de handreiking van mei 2025, de Publicatiestandaard van juni 2024 en de download van 2 december 2026, zoals de course deze bronnen las. Het register verandert elke dag, en ook de regels over wat erin moet kunnen veranderen."),
        L.watch_out("Een ingevuld veld is geen goed veld, en een leeg veld bewijst niet dat er niets gedaan is. De course telt elke tekst als ingevuld, ook \"n.v.t.\"; een toets kan gedaan zijn zonder dat iemand de toets opschreef, of niet nodig geweest zijn. Elke organisatie kiest de eigen categorie. En de download kan niet laten zien wat helemaal niet in het register staat."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een beschrijving in het register te lezen, zoals de course het vereenvoudigt:

    1. Welke organisatie schreef de beschrijving, en wat voor overheidsorganisatie is dat?
    2. Welke categorie koos de organisatie: hoog-risico AI, impactvol of overig?
    3. Is het algoritme in gebruik, in ontwikkeling of buiten gebruik?
    4. Welke velden zijn ingevuld: de wettelijke basis, de impacttoetsen, de risico's, de menselijke tussenkomst, de gegevens, de leverancier?
    5. Wat betekent een leeg veld hier: niet gedaan, niet opgeschreven, of niet nodig?
    6. Welke algoritmes van deze organisatie staan helemaal niet in het register?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.REGISTER` bevat de 1.683 beschrijvingen, met onder andere de kolommen `"organization"`, `"category"`, `"status"` en `"risks"`. De cel laat eerst vier kolommen van de eerste drie rijen zien. Daarna volgen het aantal rijen, het aantal beschrijvingen per categorie, en het gemiddelde van `"risks"`. Voer de cel uit.
    """)
    return


@app.cell
def example_register():
    print(C.REGISTER[["organization", "category", "status", "risks"]].head(3))
    print(len(C.REGISTER))
    print(C.REGISTER["category"].value_counts())
    print(C.REGISTER["risks"].mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste drie rijen zijn beschrijvingen van de ABG-organisatie, een samenwerkingsverband, en alle drie zeggen iets over de risico's. `len(C.REGISTER)` telt `1683` rijen. `value_counts` geeft `905` beschrijvingen in de categorie overig, `733` impactvol en `45` hoog-risico AI, de vaakste eerst. `C.REGISTER["risks"].mean()` geeft ongeveer `0.92`: in 92 van elke 100 beschrijvingen bevat het veld over risico's enige tekst, en in ongeveer 8 is het veld leeg. In Oefening 1 geeft `share` het deel van elke groep in procenten; in Oefening 2 geeft `top` de organisaties van één soort met de meeste beschrijvingen; in Oefening 3 geeft `missing` per groep hoe vaak een veld leeg is.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welk deel heeft elke groep?

        `share(register, by)` geeft per groep van de kolom `by` het deel van de beschrijvingen in procenten: het aantal rijen van de groep, gedeeld door het aantal rijen van `register`, keer 100. `register` is een tabel zoals `C.REGISTER`, en `by` is de naam van een kolom, zoals `"category"`. Vervang de `...` door een expressie die een Series met een percentage per groep geeft.

        De check roept `share(C.REGISTER, "category")` aan, en dat moet `{"high-risk AI": 2.67, "impactful": 43.55, "other": 53.77}` geven, zoals de check een Series schrijft, afgerond. Daarna `share(C.REGISTER, "status")`, dat `{"in development": 4.99, "in use": 90.79, "out of use": 4.22}` moet geven. Daarna volgen meer gevallen, onder andere met de kolom `"kind"` en de eerste 300 rijen van `C.REGISTER`.
        """),
        L.task("Laat `share` per groep van `by` het percentage van de rijen van `register` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=3)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "`groupby` verdeelt de rijen van `register` in groepen volgens de kolom in `by`, en `.size()` telt de rijen van elke groep. `len` geeft het aantal rijen van een hele tabel. Waarmee vermenigvuldig je een deel om een percentage te krijgen?",
            "Controleer met de hand met `C.REGISTER`: de tabel heeft 1.683 rijen, en 45 daarvan zijn hoog-risico AI-systemen, en het deel van deze systemen is `100 * 45 / 1683`, ongeveer `2.67`. De check verwacht dus `{\"high-risk AI\": 2.67, \"impactful\": 43.55, \"other\": 53.77}`.",
            "`    return 100 * register.groupby(___).___() / ___(register)`",
        ],
        why="`100 * register.groupby(by).size() / len(register)` telt de rijen per groep, deelt door alle rijen, en vermenigvuldigt met 100. De check laat eerst gevallen zien met het hele register, van 1.683 rijen, zodat delen door 1683 pas bij de andere gevallen fout gaat, zoals bij de eerste 300 rijen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_top():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke organisaties beschrijven het meest?

        `top(register, kind, n)` geeft de `n` organisaties van de soort `kind` met de meeste beschrijvingen, met het aantal beschrijvingen van elke organisatie: houd eerst de rijen van `register` over met `kind` als `"kind"`, tel dan hoe vaak elke waarde van `"organization"` voorkomt, de vaakste eerst, en houd de eerste `n` over. `.head(n)` houdt de eerste `n` waarden van een Series over. Vervang de `...` door een expressie die alle drie de stappen doet.

        De check roept `top(C.REGISTER, "municipality", 5)` aan, en dat moet `{"Gemeente Amsterdam": 72, "Gemeente Den Haag": 55, "Gemeente Utrecht": 45, "Gemeente Rotterdam": 30, "Gemeente Almere": 18}` geven. Daarna volgen meer gevallen, onder andere met de provincies, de ministeries en de zbo's.
        """),
        L.task("Laat `top` de `n` organisaties van de soort `kind` met de meeste beschrijvingen geven, met de aantallen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_top():
    box_top = L.code_box("top", lines=3)
    box_top
    return (box_top,)


@app.cell(hide_code=True)
def check_top(box_top):
    result_top = L.check("top", box_top.value)
    result_top
    return (result_top,)


@app.cell(hide_code=True)
def hints_top():
    L.hints(
        "top",
        [
            "Een vergelijking zoals `register[\"kind\"] == kind` geeft voor elke rij `True` of `False`, en `register[...]` met deze vergelijking houdt de rijen over waar het `True` is. Kies uit deze rijen de kolom `\"organization\"`: `value_counts` telt elke waarde, de vaakste eerst, en `.head(n)` houdt de eerste `n` over.",
            "Controleer met de hand met `C.REGISTER`: in de rijen van de gemeenten komt Amsterdam 72 keer voor, Den Haag 55 keer, Utrecht 45 keer, Rotterdam 30 keer en Almere 18 keer, en daarna komt Oss, met 17. De check verwacht dus `{\"Gemeente Amsterdam\": 72, \"Gemeente Den Haag\": 55, \"Gemeente Utrecht\": 45, \"Gemeente Rotterdam\": 30, \"Gemeente Almere\": 18}`.",
            "`    return register[register[___] == ___][___].___().head(___)`",
        ],
        why="`register[register[\"kind\"] == kind][\"organization\"].value_counts().head(n)` houdt de rijen van de soort over, telt elke organisatie, en houdt de eerste `n` over. De check laat eerst een geval zien met `n` gelijk aan 5, zodat een vaste `.head(5)` pas bij de andere gevallen fout gaat, zoals bij de drie provincies.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe vaak is een veld leeg?

        `missing(register, by, field)` geeft per groep van de kolom `by` het deel van de beschrijvingen waarin het veld `field` leeg is, in procenten. `register` is een tabel zoals `C.REGISTER`, `by` is de naam van een kolom zoals `"category"`, en `field` is de naam van een van de zes velden, zoals `"risks"`. Een veld bevat `1` als het ingevuld is en `0` als het leeg is. Vervang de `...` door een expressie die een Series met een percentage per groep geeft.

        De check roept `missing(C.REGISTER, "category", "risks")` aan, en dat moet `{"high-risk AI": 15.56, "impactful": 6.41, "other": 8.62}` geven. Daarna `missing(C.REGISTER, "category", "impact_assessment")`, dat `{"high-risk AI": 53.33, "impactful": 48.57, "other": 64.31}` moet geven. Daarna volgen meer gevallen, onder andere met de kolommen `"kind"` en `"status"`.
        """),
        L.task("Laat `missing` per groep van `by` het percentage van de rijen van `register` met een 0 in `field` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=3)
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
            "`groupby` verdeelt de rijen van `register` in groepen volgens de kolom in `by`; kies de kolom in `field`, en `.mean()` van een kolom met nullen en enen geeft het deel enen, de ingevulde velden. Waarvan haal je dit deel af om het lege deel te krijgen, en waarmee vermenigvuldig je om een percentage te krijgen?",
            "Controleer met de hand met `C.REGISTER`: van de 45 hoog-risico AI-systemen zeggen er 7 niets over de risico's, en `100 * 7 / 45` is ongeveer `15.56`. De check verwacht dus `{\"high-risk AI\": 15.56, \"impactful\": 6.41, \"other\": 8.62}`.",
            "`    return 100 * (1 - register.groupby(___)[___].___())`",
        ],
        why="`100 * (1 - register.groupby(by)[field].mean())` neemt per groep het deel ingevulde velden, haalt dit deel van 1 af, en vermenigvuldigt met 100. De check laat eerst gevallen zien met de publicatiecategorieën als groepen, zodat een vaste `\"category\"` pas bij de andere gevallen fout gaat, zoals bij de soorten organisaties.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een leeg veld

    In de download noemen 24 van de 45 hoog-risico AI-systemen helemaal geen impacttoets, ook niet in de lijst met toetsen.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Wat zegt een leeg veld in het register je, volgens de handreiking en de Publicatiestandaard?",
        options={
            "broke": "Dat de organisatie de wet overtrad",
            "right": "Alleen dat er niets in staat: geen enkel veld is al wettelijk verplicht",
            "none": "Dat er nooit een toets gedaan is",
            "deleted": "Dat BZK de tekst bij de controle van de beschrijving schrapte, want elke nieuwe beschrijving wordt met de hand gecontroleerd voordat het register de beschrijving publiceert",
        },
        correct="right",
        why={
            "right": "Goed: volgens de handreiking is nog geen enkel veld verplicht, omdat er (nog) geen wettelijke verplichting bestaat, en de Publicatiestandaard heeft een veld om uit te leggen waarom een toets niet gedaan is, omdat een toets soms niet nodig is. Wat zou je de organisatie vragen?",
            "broke": "Geen enkele wet verplicht deze velden al, zegt de handreiking. Wat laat een leeg veld dan zien?",
            "none": "Een toets kan gedaan zijn zonder dat iemand de toets opschreef, of niet nodig geweest zijn: de Publicatiestandaard heeft een veld om uit te leggen waarom een toets niet gedaan is. Wat laat een leeg veld zeker zien?",
            "deleted": "Het register controleert nieuwe beschrijvingen met de hand, maar BZK en ICTU veranderen nooit een beschrijving zonder uitdrukkelijke toestemming, en de organisatie blijft verantwoordelijk. Wie liet het veld leeg?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wanneer heeft een systeem een hoog risico?](/course/open/law-ai-act-high-risk?lang=nl) zag je welke AI-systemen volgens de AI Act een hoog risico hebben; in [Meer algoritmes die over mensen oordeelden](/course/open/rai-case-dutch-algorithms?lang=nl) zag je waarom mensen moeten kunnen zien welke algoritmes over mensen oordelen; en in [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) telde je per groep. Hier zijn volgens je `share` 2,7% van de 1.683 beschrijvingen hoog-risico AI-systemen, en komen bijna twee op de drie van gemeenten. Volgens je `top` heeft Amsterdam de meeste beschrijvingen, 72. Volgens je `missing` ontbreekt een impacttoets bij 53,3% van de hoog-risico AI-systemen, en een wettelijke basis bij 26,7%. Het register laat zien wat organisaties kozen op te schrijven, niet alles wat de organisaties gebruiken. In *Nederlands AI-beleid en het publieke debat* zie je hoe de Nederlandse overheid AI stuurt, en wie het debat erover vormgeeft.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_missing, result_share, result_top):
    L.wrap_up(result_share, result_top, result_missing, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
