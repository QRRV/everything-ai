# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-copyright-lawsuits. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-copyright-lawsuits", "nl")
    C = L.checks   # open_claims, decided en share_won, de claims, de bedachte claims, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl) en [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_soft():
    quick_soft = L.choice(
        "quick-soft",
        question="Auteursrecht staat in nationale wetten, en rechters handhaven deze wetten. Een groep AI-bedrijven ondertekent ook een vrijwillige gedragscode over de rechten van makers. Welke van de twee is soft law?",
        options={
            "copyright": "De wetten over auteursrecht",
            "right": "De vrijwillige gedragscode van de bedrijven",
            "both": "Allebei, want geen van beide is voor AI geschreven",
            "neither": "Geen van beide: soft law zijn alleen de richtlijnen van een toezichthouder voor één sector, en een bedrijf kan geen soft law maken",
        },
        correct="right",
        why={
            "right": "Goed: een vrijwillige gedragscode stuurt gedrag zonder de bedrijven te binden, terwijl wetten over auteursrecht hard law zijn, en een rechter handhaaft hard law. Welke rechters hebben al over AI en auteursrecht geoordeeld?",
            "copyright": "Wetten over auteursrecht binden iedereen, en een rechter kan deze wetten met sancties handhaven: dat maakt deze wetten hard law. Welke van de twee bindt niemand? Zie [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl).",
            "both": "Het gaat erom of een regel bindt, niet of de regel voor AI geschreven is: wetten over auteursrecht binden, en een vrijwillige gedragscode niet. Welke is dan soft law? Zie [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl).",
            "neither": "Soft law stuurt gedrag zonder te binden, ook als een sector de regels zelf schrijft, zoals bij zelfregulering. Welke van de twee bindt niemand? Zie [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl).",
        },
    )
    quick_soft
    return (quick_soft,)


@app.cell(hide_code=True)
def quick_check_count():
    quick_count = L.choice(
        "quick-count",
        question="In een tabel `df` heeft de kolom `df[\"won\"]` 7 rijen, en 2 daarvan zijn `NaN`. Wat geeft `df[\"won\"].count()`?",
        options={
            "seven": "7: `count` telt rijen",
            "right": "5: `count` slaat ontbrekende waarden over",
            "two": "2: `count` telt de ontbrekende waarden",
            "error": "Een foutmelding, want een kolom met ontbrekende waarden kun je pas tellen als je de waarden invult",
        },
        correct="right",
        why={
            "right": "Goed: `.count()` telt alleen de aanwezige waarden, en `.size()` telt elke rij. Hoe zou een claim zonder uitspraak eruitzien in een tabel met rechtszaken?",
            "seven": "Dat geeft `.size()` of `len`: elke rij, ontbrekend of niet. Wat laat `.count()` weg? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "two": "`.isna().sum()` telt de ontbrekende waarden; `.count()` telt de andere. Hoeveel waarden ontbreken niet? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "error": "pandas telt een kolom met ontbrekende waarden zonder problemen: de ontbrekende waarden laat pandas gewoon weg. Hoeveel blijven er over? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
        },
    )
    quick_count
    return (quick_count,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Generatieve modellen worden getraind op teksten, afbeeldingen en liedjes van mensen, en sommige modellen kunnen delen daarvan teruggeven. Sinds 2023 slepen auteurs, fotografen, nieuwsorganisaties en collectieve beheersorganisaties AI-bedrijven daarover voor de rechter. In [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl) schreef je op waar een dataset vandaan komt en onder welke licentie; deze rechtszaken gaan over kopieën zonder toestemming. Op 2 december 2026 hadden rechters in Duitsland, het Verenigd Koninkrijk en de Verenigde Staten over delen van vijf van deze zaken geoordeeld, en de rechters waren het niet allemaal eens. In deze les zet je de claims van deze zaken in een tabel, en schrijf je functies om de open claims te vinden, de uitspraken per groep te tellen en te berekenen welk deel van de uitspraken de rechthebbenden wonnen.

    **Een voorbeeld uit het dagelijks leven.** Een liedje op het gehoor leren is één ding; opnames ervan verkopen is iets anders; en het liedje woord voor woord zingen op een podium is weer iets anders. Rechters vragen bij AI hetzelfde: waar zit de kopie, en waarvoor dient de kopie?
    """)
    return


@app.cell(hide_code=True)
def predict_gema():
    guess_gema = L.guess(
        "gema",
        question="GEMA beheert in Duitsland de rechten van liedjesschrijvers, en klaagde OpenAI aan om negen Duitse songteksten: ChatGPT kon de teksten bijna woord voor woord geven. Vond de rechtbank in München een kopie van de teksten in het model zelf? Antwoord voordat je verder leest.",
        options={
            "numbers": "Nee: een model bevat alleen getallen, geen teksten",
            "right": "Ja: het model had de teksten onthouden en bevat kopieën",
            "output": "Alleen de antwoorden bevatten kopieën, het model niet",
            "europe": "De rechtbank besliste niet, en stelde vragen aan het Hof van Justitie van de Europese Unie, want alleen dat hof kan zeggen wat een kopie in een model is",
        },
        reveal="**Ja.** Op 11 november 2025 oordeelde het Landgericht München I dat de songteksten reproduceerbaar in het model zaten, zoals Taylor Wessing het samenvat, en dat de uitzondering voor tekst- en datamining een kopie in een model niet dekt. Het High Court in Londen was een week eerder, op 4 november 2025, voor Stable Diffusion en de foto's van Getty Images tot een andere conclusie gekomen: de parameters van het model zijn zelf geen inbreukmakende kopie, en slaan ook geen inbreukmakende kopie op. In Oefening 2 en Oefening 3 tel je zulke uitspraken per land.",
    )
    guess_gema
    return (guess_gema,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Auteursrecht.** Auteursrecht is het exclusieve recht van de maker van een oorspronkelijk werk, zoals een tekst, een afbeelding, een lied of een stuk code, om te bepalen wie het werk mag kopiëren, verspreiden of bewerken. Een beschermd werk zonder toestemming kopiëren is inbreuk op het auteursrecht, tenzij een uitzondering de kopie toestaat: in de EU bijvoorbeeld een uitzondering voor tekst- en datamining, en in de VS fair use. Auteursrecht is nationaal: de rechters van elk land beoordelen de kopieën uit dat land. Getty Images liet in Londen de claim over de training vallen, omdat het vermeende kopiëren van de foto's in de VS plaatsvond en de Britse rechter niet bevoegd was, zoals Bryan Cave Leighton Paisner meldt.

        **Drie plekken voor een kopie.** Een AI-zaak over auteursrecht kan over drie plekken gaan. Training: de kopieën om een dataset te bouwen of een model te trainen. Het model: of het getrainde model zelf een kopie bevat, zoals wanneer een model een tekst zo goed onthouden heeft dat het model de tekst bijna precies kan teruggeven. Output: of wat het model geeft een werk reproduceert. Het plaatje zet de vijf rechtszaken van deze les op deze drie plekken.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Training.** In Kneschke tegen LAION klaagde een stockfotograaf LAION aan, een non-profit uit Hamburg met open datasets van afbeeldingen en de beschrijvingen erbij, om één foto: LAION had de foto in 2021 gedownload. Op 10 december 2025 wees het Oberlandesgericht Hamburg het hoger beroep af: de uitzondering voor wetenschappelijk onderzoek dekte de download, en de uitzondering voor tekst- en datamining ook, want een voorbehoud in gewone taal was niet machineleesbaar genoeg, zoals Bird & Bird het samenvat. In Thomson Reuters tegen Ross bouwde ROSS een zoekprogramma voor rechterlijke uitspraken, en trainde het programma op memo's met de headnotes van Westlaw, de juridische zoekdienst van Thomson Reuters; headnotes zijn korte samenvattingen van rechtspunten, en het vonnis gaat over 2.243 headnotes. In februari 2025 wees rechter Stephanos Bibas fair use af, en op 29 september 2026 bevestigde het Amerikaanse hof van beroep voor het Derde Circuit dat oordeel, en noemde de zaak niet meer dan een gewone zaak over auteursrecht. Het hof benadrukte dat de AI van ROSS geen generatieve AI was, zodat de vraag voor generatieve modellen open blijft.
        """),
        mo.md(r"""
        **Het model en de output.** In GEMA tegen OpenAI oordeelde het Landgericht München I op 11 november 2025 dat negen songteksten reproduceerbaar in het model zaten, dat de uitzondering voor tekst- en datamining deze kopie niet dekt, en dat antwoorden met de teksten ook inbreuk maakten, met OpenAI als verantwoordelijke en niet de gebruikers. Volgens IRIS Merlin moest OpenAI ophouden met het reproduceren van de negen songteksten, in het model en in de output. In Getty Images tegen Stability AI oordeelde rechter Joanna Smith van het High Court in Londen op 4 november 2025 dat Stable Diffusion geen inbreukmakende kopie was: de parameters van het model zijn zelf geen inbreukmakende kopie, en slaan ook geen inbreukmakende kopie op. Getty won een klein deel van de claim over merkenrecht, om watermerken in sommige gegenereerde afbeeldingen, en ging in hoger beroep over het auteursrecht; het Britse hof van beroep behandelde de zaak in november 2026. De New York Times klaagde Microsoft en OpenAI op 27 december 2023 aan, over de training en over de output. Op 4 april 2025 liet rechter Sidney H. Stein de claims over directe inbreuk doorgaan, en tot 2 december 2026 vond de course geen uitspraak over fair use.
        """),
        mo.md(r"""
        **De claims als tabel.** `C.CLAIMS` bevat een rij per claim van deze vijf zaken, zoals de course de zaken leest, met de kolommen `"case"`, `"country"`, `"year"`, `"work"`, `"stage"` en `"won"`. `"stage"` is `"training"`, `"model"` of `"output"`. `"won"` is `1.0` als de rechthebbenden bij de laatste uitspraak wonnen, `0.0` als de rechthebbenden verloren, en `NaN`, een ontbrekende waarde, als nog geen rechter over de claim geoordeeld heeft. Ingetrokken claims en claims buiten het auteursrecht laat de tabel weg. Een ontbrekende waarde is geen verloren zaak: `.isna()` vindt de ontbrekende waarden, `.count()` telt alleen de aanwezige waarden en `.size()` elke rij, en `.mean()` slaat de ontbrekende waarden over, zodat het gemiddelde van `"won"` het deel van de uitspraken is dat de rechthebbenden wonnen. `C.MORE_CLAIMS` bevat acht claims tussen bedachte partijen, bedacht door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **auteursrecht** | ou-TEURS-recht | het exclusieve recht van de maker van een oorspronkelijk werk, zoals een tekst, afbeelding, lied of stuk code, om te bepalen wie het mag kopiëren, verspreiden of bewerken; AI roept vragen op over trainen op zulke werken en over de output | `C.CLAIMS` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden, en de meeste van deze uitspraken kunnen in hoger beroep nog veranderen: het hoger beroep van Getty wacht op een uitspraak, en het hof in Hamburg liet cassatie bij het Bundesgerichtshof toe. Voor de Duitse zaken en voor Kneschke tegen LAION las de course samenvattingen van advocatenkantoren en van het Europees Audiovisueel Waarnemingscentrum, niet de vonnissen zelf."),
        L.watch_out("Een aandeel gewonnen uitspraken is geen score voor wie gelijk heeft. Elke rechter oordeelde over de eigen werken, het eigen recht en het eigen bewijs: in München waren de songteksten onthouden en kwamen de teksten bijna woord voor woord terug, terwijl de rechter in Londen vond dat de parameters van Stable Diffusion geen kopie van de foto's opslaan. Vijf zaken zijn veel te weinig om te zeggen waar het recht heen gaat."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een AI-zaak over auteursrecht te lezen, zoals de course het vereenvoudigt:

    1. Uit welk land komt de rechter, en waar zijn de kopieën gemaakt?
    2. Over welke plek gaat de claim: de training, het model of de output?
    3. Wat voor werk is het, en is het werk oorspronkelijk genoeg om beschermd te zijn?
    4. Staat een uitzondering de kopie toe, zoals onderzoek of tekst- en datamining in de EU, of fair use in de VS?
    5. Heeft een rechter al over de claim geoordeeld, of is de claim nog open?
    6. Kan de uitspraak in hoger beroep nog veranderen?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.CLAIMS` bevat de zeven claims van de vijf zaken, met de kolommen `"case"`, `"country"`, `"year"`, `"work"`, `"stage"` en `"won"`. De cel laat drie van de kolommen zien, en daarna het aantal rijen, het aantal uitspraken, de gewonnen claims en het gemiddelde, en het aantal claims per land. Voer de cel uit.
    """)
    return


@app.cell
def example_copyright():
    print(C.CLAIMS[["case", "stage", "won"]])
    print(len(C.CLAIMS), C.CLAIMS["won"].count(), C.CLAIMS["won"].sum(), C.CLAIMS["won"].mean())
    print(C.CLAIMS.groupby("country").size())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De tabel toont `NaN` bij de twee claims van de New York Times. `len(C.CLAIMS)` telt alle `7` rijen, `C.CLAIMS["won"].count()` alleen de `5` aanwezige waarden, en `.sum()` telt de `3.0` gewonnen claims op. Ook `.mean()` slaat de ontbrekende waarden over: `3` gewonnen claims van `5` uitspraken geven `0.6`. `C.CLAIMS.groupby("country").size()` telt de rijen per land: Duitsland `3`, het VK `1` en de VS `3`, met de open claims erbij. In Oefening 1 geeft `open_claims` de open claims; in Oefening 2 telt `decided` per groep de claims met een uitspraak; in Oefening 3 geeft `share_won` per groep het deel van de uitspraken dat de rechthebbenden wonnen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_open():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke claims zijn nog open?

        `open_claims(claims)` geeft de rijen van de tabel `claims` waarover nog geen rechter geoordeeld heeft: de rijen met een ontbrekende waarde in `"won"`. `claims` is een tabel zoals `C.CLAIMS`. Vervang de `...` door een expressie die precies deze rijen houdt.

        De check roept `open_claims(C.CLAIMS)` aan, en dat moet de twee rijen van de New York Times geven; de check schrijft een tabel als een lijst van zaak en plek, `["New York Times v. OpenAI: training", "New York Times v. OpenAI: output"]`. Daarna meer gevallen, met de acht bedachte claims uit `C.MORE_CLAIMS` en tabellen zonder open claim erbij.
        """),
        L.task("Laat `open_claims` de rijen van `claims` geven met een ontbrekende waarde in `\"won\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_open():
    box_open_claims = L.code_box("open_claims", lines=3)
    box_open_claims
    return (box_open_claims,)


@app.cell(hide_code=True)
def check_open(box_open_claims):
    result_open_claims = L.check("open_claims", box_open_claims.value)
    result_open_claims
    return (result_open_claims,)


@app.cell(hide_code=True)
def hints_open():
    L.hints(
        "open_claims",
        [
            "Een open claim heeft een ontbrekende waarde in `\"won\"`. Welke methode van een kolom geeft `True` waar een waarde ontbreekt, en hoe houd je de rijen van `claims` waar een kolom van `True` en `False` op `True` staat?",
            "Controleer met de hand met `C.CLAIMS[\"won\"]`: de laatste twee waarden, van de twee claims van de New York Times, zijn `NaN`. De check verwacht dus `[\"New York Times v. OpenAI: training\", \"New York Times v. OpenAI: output\"]`.",
            "`    return claims[claims[___].___()]`",
        ],
        why="`claims[claims[\"won\"].isna()]` houdt de rijen met een ontbrekende waarde in `\"won\"`. De check laat eerst een geval zien waarin de open claims de enige claims uit 2023 zijn, zodat de rijen uit 2023 kiezen alleen pas bij de andere gevallen fout gaat, zoals bij de bedachte claims uit `C.MORE_CLAIMS`, met open claims uit 2026.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decided():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel claims hebben een uitspraak?

        `decided(claims, by)` geeft per groep van de kolom `by` hoeveel claims een uitspraak hebben: hoeveel aanwezige waarden `"won"` heeft. `claims` is een tabel zoals `C.CLAIMS`, en `by` is de naam van een kolom, zoals `"country"`. Vervang de `...` door een expressie die een Series met een getal per groep geeft.

        De check roept `decided(C.CLAIMS, "country")` aan, en dat moet `{"Germany": 3, "UK": 1, "US": 1}` geven, zoals de check een Series schrijft. Daarna `decided(C.CLAIMS, "stage")`, dat `{"model": 2, "output": 1, "training": 2}` moet geven. Daarna meer gevallen, met de kolom `"work"` en de bedachte claims uit `C.MORE_CLAIMS` erbij.
        """),
        L.task("Laat `decided` per groep van `by` geven hoeveel claims een waarde in `\"won\"` hebben."),
    ])
    return


@app.cell(hide_code=True)
def exercise_decided():
    box_decided = L.code_box("decided", lines=3)
    box_decided
    return (box_decided,)


@app.cell(hide_code=True)
def check_decided(box_decided):
    result_decided = L.check("decided", box_decided.value)
    result_decided
    return (result_decided,)


@app.cell(hide_code=True)
def hints_decided():
    L.hints(
        "decided",
        [
            "`groupby` verdeelt de rijen van `claims` in groepen volgens de kolom in `by`, en een kolomnaam tussen vierkante haken kiest deze kolom in elke groep. Welke methode telt de aanwezige waarden, en welke telt elke rij?",
            "Controleer met de hand met `C.CLAIMS` per land: Duitsland heeft drie claims met een waarde in `\"won\"`, het VK één, en de VS één, want de twee claims van de New York Times zijn nog open. De check verwacht dus `{\"Germany\": 3, \"UK\": 1, \"US\": 1}`.",
            "`    return claims.groupby(___)[___].___()`",
        ],
        why="`claims.groupby(by)[\"won\"].count()` telt per groep de aanwezige waarden van `\"won\"`, en een groep met alleen open claims geeft `0`. De check laat eerst gevallen zien waarin elke groep een claim met een uitspraak heeft, zodat eerst de claims met een uitspraak houden en dan rijen tellen alleen pas bij de andere gevallen fout gaat, zoals bij de nieuwsartikelen, met twee open claims.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welk deel wonnen de rechthebbenden?

        `share_won(claims, by)` geeft per groep van de kolom `by` het deel van de claims met een uitspraak dat de rechthebbenden wonnen: het gemiddelde van `"won"`, zonder de ontbrekende waarden. Een groep met alleen open claims krijgt `nan`. Vervang de `...` door een expressie die een Series met een aandeel per groep geeft.

        De check roept `share_won(C.CLAIMS, "country")` aan, en dat moet `{"Germany": 0.67, "UK": 0.0, "US": 1.0}` geven, met het aandeel van Duitsland afgerond. Daarna `share_won(C.CLAIMS, "stage")`, dat `{"model": 0.5, "output": 1.0, "training": 0.5}` moet geven. Daarna meer gevallen, met de kolom `"work"` en de bedachte claims uit `C.MORE_CLAIMS` erbij.
        """),
        L.task("Laat `share_won` per groep van `by` het gemiddelde van `\"won\"` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share_won = L.code_box("share_won", lines=3)
    box_share_won
    return (box_share_won,)


@app.cell(hide_code=True)
def check_share(box_share_won):
    result_share_won = L.check("share_won", box_share_won.value)
    result_share_won
    return (result_share_won,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share_won",
        [
            "`groupby` verdeelt de rijen van `claims` in groepen volgens de kolom in `by`. Welke methode geeft het gemiddelde van een kolom, en wat doet de methode met de ontbrekende waarden?",
            "Controleer met de hand met `C.CLAIMS` per land: Duitsland heeft drie uitspraken, waarvan twee gewonnen, dat geeft `2 / 3`; het VK één uitspraak, verloren; en de VS één uitspraak, gewonnen, want de twee open claims tellen niet mee. De check verwacht dus `{\"Germany\": 0.67, \"UK\": 0.0, \"US\": 1.0}`.",
            "`    return claims.groupby(___)[___].___()`",
        ],
        why="`claims.groupby(by)[\"won\"].mean()` neemt per groep het gemiddelde van `\"won\"`; de ontbrekende waarden tellen niet mee, en een groep zonder uitspraak krijgt `nan`. De check laat eerst gevallen zien waarin elke groep een claim met een uitspraak heeft, zodat eerst de claims met een uitspraak houden alleen pas bij de andere gevallen fout gaat, zoals bij de nieuwsartikelen, met twee open claims.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een claim over training in Londen

    Getty Images klaagde Stability AI in Londen eerst ook aan over de training van Stable Diffusion.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Getty Images liet in Londen de claim vallen over het trainen van Stable Diffusion op de foto's van Getty. Waarom, volgens het verslag dat de course las?",
        options={
            "right": "De training vond plaats in de VS, buiten het bereik van de Britse rechter",
            "allowed": "Het Britse recht staat elke training op foto's toe",
            "settled": "Stability AI betaalde Getty om de claim te laten vallen",
            "original": "Stockfoto's zijn in het VK niet oorspronkelijk genoeg om door auteursrecht beschermd te zijn, en er viel niets te claimen",
        },
        correct="right",
        why={
            "right": "Goed: volgens Bryan Cave Leighton Paisner vond het vermeende kopiëren plaats in de VS, en was de Britse rechter niet bevoegd; auteursrecht is nationaal. Waar zou een claim over de training zelf heen moeten?",
            "allowed": "De rechter in Londen oordeelde helemaal niet over training: Getty liet deze claim eerst vallen. Waar vond de training plaats?",
            "settled": "De zaak eindigde in november 2025 in een vonnis, en ging door naar het Britse hof van beroep. Wat zei het verslag over de plek van het kopiëren?",
            "original": "De rechter besliste niet of de foto's oorspronkelijk waren: de claim over training viel om een andere reden weg. Waar vond de training plaats?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl) zag je dat wetten over auteursrecht hard law zijn, en rechters handhaven deze wetten; in [Waar komt deze data vandaan?](/course/open/data-provenance?lang=nl) schreef je op waar een dataset vandaan komt; en in [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) zag je dat een gemiddelde per groep verbergt op hoeveel waarden het gemiddelde rust. Hier kwamen de rechters in München en Londen tot verschillende conclusies over kopieën in een model, en wees het hof van beroep voor het Derde Circuit fair use af voor het trainen van een zoekprogramma. Met je `open_claims` wachten de twee claims van de New York Times nog op een uitspraak. Met je `decided` heeft Duitsland drie claims met een uitspraak, het VK één en de VS één. Met je `share_won` wonnen de rechthebbenden twee van de drie uitspraken in Duitsland, geen van één in het VK en één van één in de VS: een aandeel uit één uitspraak zegt weinig. In *Fair use in de VS, en output die kopieert* zie je hoe Amerikaanse rechters fair use afwegen, en wanneer output die kopieert op zichzelf inbreuk maakt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_decided, result_open_claims, result_share_won):
    L.wrap_up(result_open_claims, result_decided, result_share_won, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
