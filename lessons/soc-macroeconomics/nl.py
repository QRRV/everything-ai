# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-macroeconomics. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-macroeconomics", "nl")
    C = L.checks   # tfp_gain, labor_effects en expected_change, de verzonnen technologieën en plannen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl) en [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_productivity():
    quick_productivity = L.choice(
        "quick-productivity",
        question="Met een AI-assistent losten klantenservicemedewerkers bij één bedrijf 14 procent meer vragen per uur op. Wat zegt dat getal over de economie als geheel?",
        options={
            "right": "Weinig op zichzelf: je moet ook weten welk deel van al het werk zoveel hulp van AI krijgt",
            "grows": "Dat de economie 14 procent groeit",
            "useless": "Helemaal niets, want experimenten zeggen niets",
            "every": "Dat elke baan binnen een jaar of twee 14 procent sneller gaat, want de medewerkers van één bedrijf staan voor alle werkenden in het land en het hulpmiddel werkt in elke taak hetzelfde",
        },
        correct="right",
        why={
            "right": "Goed: de 14 procent geldt voor één taak, bij één bedrijf, met één hulpmiddel. Voor de economie als geheel telt een winst alleen in het deel van al het werk binnen bereik. Hoe groot schat je dat deel?",
            "grows": "De 14 procent geldt voor één taak bij één bedrijf, niet voor al het werk in de economie. Wat moet je nog meer weten? Zie [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl).",
            "useless": "Een experiment met een controlegroep zegt veel, over de werkenden, de taak en het hulpmiddel in het experiment. Hoe ver reikt dat? Zie [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl).",
            "every": "Het experiment mat klantenservicemedewerkers bij één bedrijf met één hulpmiddel; andere banen en taken kunnen sterk verschillen. Waarvoor geldt één studie? Zie [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl).",
        },
    )
    quick_productivity
    return (quick_productivity,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="Een plan geeft een verandering van -2 met een kans van 0,6, en een verandering van 10 met een kans van 0,4. Wat is de verwachtingswaarde?",
        options={
            "best": "10, de beste uitkomst",
            "mean": "4, het gemiddelde van de twee uitkomsten",
            "right": "2,8: -2 keer 0,6, plus 10 keer 0,4",
            "sum": "8, want je telt de twee uitkomsten op, -2 plus 10, en de kansen zeggen alleen hoe vaak elke uitkomst voorkomt, en dat verandert niets aan de verwachtingswaarde",
        },
        correct="right",
        why={
            "right": "Goed: elke uitkomst keer de kans, opgeteld: -1,2 plus 4 is 2,8. Het gewone gemiddelde van 4 behandelt beide uitkomsten als even waarschijnlijk. Waar kan een bedrijf dit gebruiken, bij een keuze tussen twee plannen?",
            "best": "De verwachtingswaarde weegt elke uitkomst, niet alleen de beste. Wat voegt elke uitkomst toe? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "mean": "Het gewone gemiddelde behandelt beide uitkomsten als even waarschijnlijk, terwijl -2 vaker voorkomt. Hoe weeg je elke uitkomst? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "sum": "De kansen doen ertoe: elke uitkomst telt zo zwaar als de kans zegt. Waarmee vermenigvuldig je elke uitkomst? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl) maakte AI sommige werkenden sneller in sommige taken. Maar hoeveel voegt AI toe aan de economie als geheel, en wie krijgt de winst? In deze les volg je de eenvoudige som van de econoom Daron Acemoglu, met een klein getal als uitkomst; je ziet waarom automatisering werkenden kan vervangen zonder veel meer op te leveren; en je leert de Turingval van Erik Brynjolfsson kennen. Met de verwachtingswaarde van [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) vergelijk je wat werkenden van twee plannen kunnen verwachten.

    **Een voorbeeld uit het dagelijks leven.** Een supermarkt vervangt de helft van de kassamedewerkers door zelfscankassa's. Klanten scannen de eigen boodschappen, iets trager dan een kassamedewerker, en de winkel bespaart wat loon, maar verkoopt nauwelijks meer. Met een hulpmiddel om klanten ook te helpen bij het zoeken naar producten houdt de winkel de kassamedewerkers, en verkoopt de winkel misschien meer.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_tfp = L.guess(
        "tfp",
        question="In 2024 schatte de econoom Daron Acemoglu hoeveel AI de totale factorproductiviteit in de VS laat groeien in tien jaar: de groei van de productie bovenop de groei door meer werkenden of meer machines. Wat vond Acemoglu? Antwoord voordat je verder leest.",
        options={
            "zero": "Niets: AI verhoogt de productiviteit niet",
            "right": "Hooguit ongeveer 0,7 procent in tien jaar",
            "ten": "Ongeveer 10 procent in tien jaar",
            "double": "Ongeveer 100 procent, een verdubbeling in tien jaar, want AI kan binnenkort bijna alle taken van mensen doen, en veel sneller dan mensen",
        },
        reveal="**Hooguit ongeveer 0,7 procent.** Volgens Acemoglu groeit de totale factorproductiviteit in tien jaar met niet meer dan 0,66 procent: minder dan 0,1 procent per jaar. In Oefening 1 volgt `tfp_gain` dezelfde som.",
    )
    guess_tfp
    return (guess_tfp,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Totale factorproductiviteit.** De **totale factorproductiviteit** (TFP) meet hoeveel een economie maakt bovenop wat meer werkenden en meer machines verklaren: betere manieren van werken, betere technologie. Bij een groei van de TFP met 1 procent maken dezelfde mensen en machines 1 procent meer.

        **Een eenvoudige som.** In *The Simple Macroeconomics of AI* uit 2024 rekent Daron Acemoglu van MIT de winst van AI uit met een versie van de stelling van Hulten: de winst voor de economie is het deel van alle taken dat AI overneemt, keer de besparing op de kosten van deze taken. Voor het deel combineert Acemoglu twee studies: zo is 20 procent van de taken van werkenden in de VS blootgesteld aan AI. Niet elke blootgestelde taak loont: AI kan 23 procent van deze taken met winst uitvoeren. 23 procent van 20 procent is 4,6 procent van alle taken; deze vermenigvuldiging is van de course zelf. Voor de besparing neemt Acemoglu een gemiddelde besparing op alle kosten van 14,4 procent in deze taken; op alleen arbeid is de besparing groter, 27 procent. 4,6 procent keer 14,4 procent geeft 0,66 procent, in tien jaar. Met meer investeringen erbij groeit het bbp in tien jaar met ongeveer 1 procent, in de schatting van Acemoglu. De studie verscheen in 2025 in *Economic Policy*.

        **En de lonen?** Volgens Acemoglu leidt de winst in productiviteit waarschijnlijk niet tot flinke loonstijgingen. Meer van de winst gaat naar de eigenaren van machines en software, het kapitaal: de kloof tussen inkomen uit kapitaal en inkomen uit arbeid wordt groter.

        **Twee effecten van automatisering.** In *Automation and New Tasks* uit 2019 splitsen Daron Acemoglu en Pascual Restrepo het effect van automatisering op werk in tweeën: het effect op de vraag naar arbeid is het productiviteitseffect plus het verdringingseffect. Het **verdringingseffect** is negatief: machines nemen taken van werkenden over. Het **productiviteitseffect** is positief: goedkopere productie laat de vraag groeien, ook naar arbeid in andere taken. Zo wordt de taart groter, alleen krijgt arbeid een kleiner stuk. Bij nieuwe taken is het effect op de vraag naar arbeid het productiviteitseffect plus het **effect van nieuwe taken**, in het Engels het *reinstatement effect*: nieuw werk met weer een plek voor mensen. Dit effect is het spiegelbeeld van het verdringingseffect.

        **So-so automation.** Het gevaar voor banen en lonen komt volgens Acemoglu en Restrepo van technologieën met kleine winst in productiviteit: deze technologieën vervangen werkenden, maar maken weinig meer. Zulke *so-so automation*, automatisering van matige kwaliteit, brengt het verdringingseffect met nauwelijks een productiviteitseffect. Een voorbeeld volgens Acemoglu en Restrepo: geautomatiseerde klantenservice in de plaats van menselijke medewerkers, meestal van lage kwaliteit en zo waarschijnlijk zonder grote winst in productiviteit.

        **De Turingval.** In 2022 schreef Erik Brynjolfsson van Stanford in *Daedalus* over AI gebouwd om te doen wat mensen doen, op de manier van mensen. De naam komt van de Turingtest: kan een machine doorgaan voor een mens? AI gericht op het vervangen van mensen leidt tot een situatie met de naam **Turingval**: hoe beter machines menselijk werk vervangen, hoe minder economische en politieke onderhandelingsmacht werkenden hebben. In de val zit een evenwicht zonder uitweg voor mensen zonder macht. Augmentatie werkt andersom: technologie ter versterking van mensen laat meer van de winst bij werkenden. Augmentatie kan nieuw werk maken: met de uitvinding van het vliegtuig ontstond een nieuw beroep, piloot. Toch zijn er volgens Brynjolfsson nu te veel prikkels voor automatisering en te weinig voor augmentatie: zo moedigt het belastingstelsel van de VS investeringen in kapitaal meer aan dan investeringen in arbeid.

        **Niet het laatste woord.** Zo'n eenvoudige som laat zien welke getallen het antwoord bepalen, en met andere aandelen en besparingen geeft de som andere getallen, zoals Oefening 1 laat zien. Acemoglu voegt toe dat nieuwe taken met AI de productiviteit sterker kunnen verhogen, maar ook dat sommige nieuwe taken van AI manipulatief zijn en de samenleving zelfs kunnen schaden.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `tfp_gain` volgt de som van Acemoglu. `labor_effects` telt de drie effecten op de vraag naar arbeid op voor verzonnen technologieën. En `expected_change` weegt elke mogelijke uitkomst van een verzonnen plan met de kans, zoals in [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Drie balken: alle taken, de 20 procent blootgesteld aan AI, en de 4,6 procent met winst voor AI. Keer een kostenbesparing van 14,4 procent geeft dat 0,66 procent meer TFP in tien jaar. Daaronder de twee risico's van deze les: *so-so automation*, met vervangen werkenden en weinig extra productiviteit, en de Turingval, met AI als kopie van mensen en minder macht voor werkenden.

        **De data in code.** `C.EXPOSED` is `0.2`, het deel van de taken blootgesteld aan AI; `C.PROFITABLE` is `0.23`; `C.SAVING` is `0.144`, de besparing op alle kosten; en `C.LABOR_SAVING` is `0.27`. `C.SCENARIOS` bevat de vier gevallen van de afbeelding bij Oefening 1, elk als `(exposed, profitable, saving)`. `C.TECHS` is een dict met vijf verzonnen technologieën, van `"kiosk"` tot `"design_app"`, elk met drie effecten op de vraag naar arbeid in procent: `(productivity, displacement, reinstatement)`. `C.AUTOMATION` bevat de eerste drie, zonder nieuwe taken. `C.PLANS` is een dict met drie verzonnen plannen van een bedrijf, `"automate"`, `"augment"` en `"new_product"`, elk een lijst met mogelijke uitkomsten `(probability, change)`, met de verandering in procent van de totale lonen van de werkenden.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **totale factorproductiviteit (TFP)** | TOO-ta-le FAK-tor-pro-duk-tie-vie-TEIT | hoeveel een economie maakt bovenop wat meer werkenden en meer machines verklaren | `tfp_gain` |
        | **verdringingseffect** | ver-DRING-ings-e-fekt | de daling van de vraag naar arbeid als machines taken van werkenden overnemen | `displacement` |
        | **productiviteitseffect** | pro-duk-tie-vie-TEITS-e-fekt | de groei van de vraag, ook naar arbeid, als productie goedkoper wordt | `productivity` |
        | **effect van nieuwe taken** | e-FEKT van NIEU-we TAA-ken | de groei van de vraag naar arbeid door nieuwe taken met werk voor mensen; in het Engels *reinstatement effect* | `reinstatement` |
        | **so-so automation** | SOO-soo oo-tuh-MEE-sjun | automatisering met vervangen werkenden en weinig extra productiviteit, zoals veel geautomatiseerde klantenservice | `labor_effects` |
        | **Turingval** | TJOE-ring-val | de naam van Brynjolfsson voor AI gericht op het vervangen van mensen in plaats van helpen, met minder onderhandelingsmacht voor werkenden | |
        """),
        L.watch_out("De technologieën, de effecten en de plannen van het bedrijf zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen."),
        L.watch_out("De 0,66 procent is een schatting uit 2024 voor de VS, en rust op de invoer: het deel blootgestelde taken, het deel met winst, en de besparing. Kijk naar de datum en de invoer, voordat je het getal gebruikt."),
        L.watch_out("Een kleine winst voor de economie als geheel is geen kleine verandering voor elke werkende: in sommige taken en banen kan AI veel veranderen."),
        L.watch_out("Groei van de TFP is niet hetzelfde als groei van de lonen: Acemoglu verwacht dat meer van de winst naar kapitaal gaat dan naar werkenden."),
        L.watch_out("*So-so automation* en de Turingval benoemen risico's, geen natuurwetten: welke technologie er komt, en hoe, is een keuze van bedrijven en van beleid."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om te wegen wat een technologie doet voor werk:

        1. Zoek het deel van alle taken met een verandering door de technologie, niet alleen de winst in één taak.
        2. Vermenigvuldig dat deel met de besparing in deze taken, voor de winst voor de hele economie.
        3. Vraag wat de technologie doet met de vraag naar arbeid: het productiviteitseffect, het verdringingseffect en het effect van nieuwe taken.
        4. Controleer op *so-so automation*: vervangt de technologie werkenden en voegt de technologie weinig toe?
        5. Vergelijk plannen op wat werkenden kunnen verwachten, met elke uitkomst gewogen naar de kans.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat de drie getallen van Acemoglu zien in `C.EXPOSED`, `C.PROFITABLE` en `C.SAVING`, en het tweede geval van `C.SCENARIOS`. Daarna splitst één regel de tuple van de verzonnen kiosk in `C.TECHS` in drie namen, en gaat een `for`-regel door de uitkomsten van het plan `"new_product"` in `C.PLANS`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.EXPOSED, C.PROFITABLE, C.SAVING)
    print(C.SCENARIOS[1])

    productivity, displacement, reinstatement = C.TECHS["kiosk"]
    print(productivity, displacement, reinstatement)

    for probability, change in C.PLANS["new_product"]:
        print(probability, change)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.EXPOSED`, `C.PROFITABLE` en `C.SAVING` zijn `0.2`, `0.23` en `0.144`: aandelen, geen percentages, en zo is 23 procent `0.23`. Het tweede geval van `C.SCENARIOS` heeft de besparing op arbeid `0.27` in plaats van `0.144`. De kiosk heeft een productiviteitseffect van `0.5`, een verdringingseffect van `-3.0` en geen nieuwe taken, `0.0`: het verdringingseffect is al negatief. De `for`-regel geeft elke uitkomst van het nieuwe product als een kans en een verandering: `-2.0` procent met een kans van `0.6`, en `10.0` met `0.4`. In Oefening 1 rekent `tfp_gain` de som van Acemoglu uit; in Oefening 2 telt `labor_effects` de drie effecten op; in Oefening 3 weegt `expected_change` elke verandering met de kans.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_tfp_gain():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een klein getal voor de economie

        `tfp_gain(exposed, profitable, saving)` geeft de groei van de TFP in procent, afgerond op 2 decimalen. `exposed` is het deel van alle taken blootgesteld aan AI, zoals `0.2`; `profitable` is het deel van de blootgestelde taken met winst voor AI, zoals `0.23`; en `saving` is de besparing van AI op de kosten van deze taken, als aandeel, zoals `0.144`. `share` hoort het aandeel van alle taken te bevatten dat AI overneemt; de `return`-regel vermenigvuldigt dit aandeel met `saving` en met 100, en rondt af. Vervang de `...` door het aandeel van alle taken dat AI overneemt.

        De check roept eerst `tfp_gain(0.2, 0.23, 0.144)` aan, en dat moet `0.66` geven. Daarna `tfp_gain(0.2, 0.23, 0.27)`, en dat moet `1.24` geven. Daarna volgen meer gevallen, onder andere met andere aandelen taken met winst.
        """),
        L.task("Maak van `share` het aandeel van alle taken dat AI overneemt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tfp_gain():
    box_tfp_gain = L.code_box("tfp_gain", lines=4)
    box_tfp_gain
    return (box_tfp_gain,)


@app.cell(hide_code=True)
def check_tfp_gain(box_tfp_gain):
    result_tfp_gain = L.check("tfp_gain", box_tfp_gain.value)
    result_tfp_gain
    return (result_tfp_gain,)


@app.cell(hide_code=True)
def hints_tfp_gain():
    L.hints(
        "tfp_gain",
        [
            "`exposed` is een aandeel van alle taken, `profitable` is een aandeel van deze blootgestelde taken, en `share` hoort het aandeel van alle taken te bevatten. De helft van de helft is een kwart: welk teken geeft een aandeel van een aandeel?",
            "Controleer met de hand: 23 procent van 20 procent is 0,2 keer 0,23, en dat is 0,046: 4,6 procent van alle taken. Keer de besparing 0,144 en keer 100 geeft dat 0,66. Een verborgen geval heeft de helft van de blootgestelde taken met winst: dan moet `tfp_gain(0.2, 0.5, 0.144)` `1.44` geven.",
            "`    share = exposed ___ ___`",
        ],
        why="`exposed * profitable` is het aandeel van alle taken dat AI overneemt, een aandeel van een aandeel. De check laat eerst gevallen zien met 23 procent met winst, dus geeft `exposed * 0.23` daar hetzelfde; toch moet `tfp_gain(0.2, 0.5, 0.144)` `1.44` geven, en geen `0.66`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_labor_effects():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Meer werk, of minder?

        `labor_effects(techs)` geeft voor elke technologie het effect op de vraag naar arbeid in procent. `techs` is een dict zoals `C.TECHS`, met een naam en drie effecten voor elke technologie. De `for`-regel gaat door `techs.items()`: `name` is de naam van een technologie, en `productivity`, `displacement` en `reinstatement` zijn het productiviteitseffect, het verdringingseffect en het effect van nieuwe taken. Het verdringingseffect is negatief, zoals `-3.0`. `effects[name]` bewaart het totaal van elke technologie in de dict `effects`. Vervang de `...` door het effect van de technologie op de vraag naar arbeid: de drie effecten bij elkaar opgeteld.

        De check roept eerst `labor_effects(C.AUTOMATION)` aan, en dat moet `{"kiosk": -2.5, "callbot": -2.0, "robot": 1.5}` geven. Daarna `labor_effects({"spreadsheet": (5.0, -1.5, 0.0)})`, en dat moet `{"spreadsheet": 3.5}` geven. Daarna volgen meer gevallen, onder andere met technologieën met nieuwe taken.
        """),
        L.task("Maak van `effects[name]` de drie effecten van de technologie bij elkaar opgeteld."),
    ])
    return


@app.cell(hide_code=True)
def exercise_labor_effects():
    box_labor_effects = L.code_box("labor_effects", lines=6)
    box_labor_effects
    return (box_labor_effects,)


@app.cell(hide_code=True)
def check_labor_effects(box_labor_effects):
    result_labor_effects = L.check("labor_effects", box_labor_effects.value)
    result_labor_effects
    return (result_labor_effects,)


@app.cell(hide_code=True)
def hints_labor_effects():
    L.hints(
        "labor_effects",
        [
            "`productivity`, `displacement` en `reinstatement` zijn de drie effecten van één technologie, en `effects[name]` hoort het totaal te bevatten. `displacement` is al negatief. Welk teken telt getallen op, ook negatieve getallen?",
            "Controleer met de hand voor de kiosk: 0,5 plus -3,0 plus 0,0 is -2,5, en zo verlaagt de kiosk de vraag naar arbeid: *so-so automation*. Een verborgen geval heeft de assistent van `C.TECHS`, met nieuwe taken: 1,5 plus -2,0 plus 1,0 geeft `0.5`.",
            "`        effects[name] = productivity + ___ + ___`",
        ],
        why="`productivity + displacement + reinstatement` telt alle drie de effecten op; `displacement` is negatief, en zo verlaagt optellen het totaal. De check laat eerst technologieën zonder nieuwe taken zien, dus geeft `productivity + displacement` daar hetzelfde; toch moet `labor_effects(C.TECHS)` voor de assistent `0.5` geven, en geen `-0.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_expected_change():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wat kunnen de werkenden verwachten?

        `expected_change(outcomes)` geeft de verwachte verandering in procent, afgerond op 2 decimalen. `outcomes` is een lijst zoals `C.PLANS["new_product"]`, met een tuple `(probability, change)` voor elke mogelijke uitkomst, en de kansen tellen op tot 1. `total` begint op `0`, en de `for`-regel gaat door `outcomes`: `probability` is de kans op één uitkomst, en `change` de verandering in de totale lonen van de werkenden, in procent. `total += x` telt `x` op bij `total`, en zo voegt elke uitkomst het eigen deel van de verwachtingswaarde toe; de `return`-regel rondt het totaal af. Vervang de `...` door wat elke uitkomst bijdraagt aan de verwachtingswaarde: de verandering, gewogen met de kans.

        De check roept eerst `expected_change(C.PLANS["automate"])` aan, en dat moet `-3.0` geven. Daarna `expected_change(C.PLANS["augment"])`, en dat moet `3.0` geven. Daarna volgen meer gevallen, onder andere met uitkomsten met verschillende kansen.
        """),
        L.task("Laat elke uitkomst de verandering, gewogen met de kans, optellen bij `total`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_change():
    box_expected_change = L.code_box("expected_change", lines=6)
    box_expected_change
    return (box_expected_change,)


@app.cell(hide_code=True)
def check_expected_change(box_expected_change):
    result_expected_change = L.check("expected_change", box_expected_change.value)
    result_expected_change
    return (result_expected_change,)


@app.cell(hide_code=True)
def hints_expected_change():
    L.hints(
        "expected_change",
        [
            "`probability` is de kans op één uitkomst, `change` is de verandering, en `total` telt op wat elke uitkomst bijdraagt aan de verwachtingswaarde. In [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) telde je elke waarde keer de kans op. Welk teken weegt `change` met `probability`?",
            "Controleer met de hand voor het nieuwe product: -2 keer 0,6 is -1,2, en 10 keer 0,4 is 4, samen 2,8. Het gewone gemiddelde van -2 en 10 is 4: te hoog, want de daling is waarschijnlijker dan de winst. Een verborgen geval is `C.PLANS[\"new_product\"]`, en dat moet `2.8` geven.",
            "`        total += probability ___ change`",
        ],
        why="`probability * change` weegt elke verandering met de kans, en de `for`-regel telt deze bijdragen op. De check laat eerst plannen zien met dezelfde kans voor elke uitkomst, dus geeft `change / len(outcomes)` daar hetzelfde; toch moet `expected_change(C.PLANS[\"new_product\"])` `2.8` geven, en geen `4.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een verzonnen Nederlandse verzekeraar wil het telefoonteam vervangen door een chatbot. Klanten vinden de chatbot slechter dan de mensen, en de chatbot bespaart weinig. De andere mogelijkheid: het team een AI-assistent geven voor concepten van antwoorden, zodat de medewerkers tijd krijgen voor nieuwe taken, zoals advies over een polis.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat past het best bij de les?",
        options={
            "cost": "De chatbot: elke automatisering verhoogt de productiviteit, en zo wint uiteindelijk iedereen",
            "right": "Beide afwegen: de chatbot lijkt op so-so automation, en de assistent kan mensen houden en nieuwe taken toevoegen",
            "neither": "Geen van beide: AI doet niets voor de productiviteit",
            "boom": "De chatbot, want economen lieten zien dat AI de economie met 14 procent laat groeien, en zo komen de banen van het telefoonteam vanzelf elders terug, bij andere bedrijven en in nieuwe sectoren, binnen een jaar",
        },
        correct="right",
        why={
            "right": "Goed: een chatbot als vervanging van mensen met weinig besparing is *so-so automation*, en de assistent kan nieuwe taken toevoegen, zoals bij augmentatie. Wat zou je de mensen in het telefoonteam vragen?",
            "cost": "Niet elke automatisering verhoogt de productiviteit veel: *so-so automation* vervangt werkenden en voegt weinig toe, zoals veel geautomatiseerde klantenservice. Welke mogelijkheid voegt meer toe?",
            "neither": "AI kan de productiviteit verhogen, zoals het experiment met klantenservicemedewerkers liet zien; de vraag is hoeveel, en voor wie. Welke mogelijkheid voegt meer toe voor de werkenden?",
            "boom": "De 14 procent gold voor klantenservicemedewerkers in één taak bij één bedrijf, en Acemoglu verwacht veel minder voor de economie als geheel. Welke mogelijkheid houdt meer van de winst bij de werkenden?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl) mat je de winst van AI in één taak; hier volgde je wat zulke winst toevoegt aan de economie als geheel, en woog je uitkomsten met de kansen, zoals in [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl). Volgens je `tfp_gain` geven de getallen van Acemoglu 0,66 procent meer TFP in tien jaar, en 2,88 zelfs als AI elke blootgestelde taak overnam. Volgens je `labor_effects` verlagen de kiosk en de callbot de vraag naar arbeid: *so-so automation*. Volgens je `expected_change` kunnen de werkenden 3 procent minder verwachten van automatiseren en 3 procent meer van augmentatie. Hierna volgt op de route van dit domein *Vaardigheden voor werken met AI*: wat mensen kunnen leren om goed met AI te werken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_expected_change, result_labor_effects, result_tfp_gain):
    L.wrap_up(result_tfp_gain, result_labor_effects, result_expected_change, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
