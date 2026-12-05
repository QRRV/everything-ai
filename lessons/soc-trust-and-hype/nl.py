# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-trust-and-hype. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-trust-and-hype", "nl")
    C = L.checks   # gap, label en doubted, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [De digitale verzorgingsstaat](/course/open/soc-digital-welfare-state?lang=nl) en [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_welfare():
    quick_welfare = L.choice(
        "quick-welfare",
        question="Een systeem zoals MiDAS stuurt uit zichzelf een rekening van `owed + owed * 4` als de gegevens niet kloppen en er geen antwoord kwam. Wat geeft `automatic(700, True, False)`?",
        options={
            "true": "`2800`: 4 keer 700",
            "right": "`3500`: 700 plus 4 keer 700",
            "rest": "`0`",
            "large": "`700`, want het systeem vraagt alleen terug wat werd uitbetaald, en laat de boete over aan een ambtenaar met aandacht voor het geval",
        },
        correct="right",
        why={
            "right": "Goed: de terugbetaling van 700 plus een boete van 400 procent, zonder dat iemand naar het geval kijkt. Wat als de vragenlijst de persoon nooit bereikte?",
            "true": "`2800` is alleen de boete. Wat telt het systeem erbij op? Zie [De digitale verzorgingsstaat](/course/open/soc-digital-welfare-state?lang=nl).",
            "rest": "`0` zou kloppen als de gegevens klopten of als er een antwoord kwam. Welke van de twee geldt hier? Zie [De digitale verzorgingsstaat](/course/open/soc-digital-welfare-state?lang=nl).",
            "large": "MiDAS stuurde uit zichzelf de terugbetaling plus de boete, zonder ambtenaar. Wat is 700 plus 4 keer 700? Zie [De digitale verzorgingsstaat](/course/open/soc-digital-welfare-state?lang=nl).",
        },
    )
    quick_welfare
    return (quick_welfare,)


@app.cell(hide_code=True)
def quick_check_groupby():
    quick_groupby = L.choice(
        "quick-groupby",
        question="`df` bevat vier dagen: twee zonnige dagen van 20 en 24 graden, en twee regenachtige dagen van 14 en 16. Wat geeft `df.groupby(\"sky\")[\"temp\"].mean()`?",
        options={
            "one": "`18.5`: het gemiddelde van de vier dagen",
            "count": "`2` voor rainy en `2` voor sunny",
            "right": "`15.0` voor rainy en `22.0` voor sunny",
            "rows": "De rijen van de twee zonnige dagen en van de twee regenachtige dagen, want `groupby` splitst de tabel en `.mean()` houdt elke rij van elk deel",
        },
        correct="right",
        why={
            "right": "Goed: `groupby(\"sky\")` splitst de dagen naar het weer, en `.mean()` geeft één gemiddelde per groep, (14 + 16) / 2 en (20 + 24) / 2. Wat zou `.mean()` per groep geven voor een kolom met `True` en `False`?",
            "one": "Zonder `groupby` geeft `df[\"temp\"].mean()` één getal voor alle dagen. Hoeveel getallen krijg je met een groep per soort weer? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "count": "De dagen van elke groep tellen doe je met `.count()`; `.mean()` neemt het gemiddelde van de temperaturen in elke groep. Wat is dat voor de regenachtige dagen? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "rows": "`.mean()` na een kolom geeft één getal per groep, geen rijen. Welk getal voor de zonnige dagen? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
        },
    )
    quick_groupby
    return (quick_groupby,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [De digitale verzorgingsstaat](/course/open/soc-digital-welfare-state?lang=nl) zag je wat er verandert als een systeem over uitkeringen beslist, en in [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) hoe je één getal uitrekent voor elke groep van een tabel. Deze les vraagt hoe het publiek naar AI kijkt: hoeveel mensen AI gebruiken, hoeveel mensen AI vertrouwen, en waarom gebruik en vertrouwen verschillen tussen landen en groepen. Daarna: wat hype en angst doen met wat mensen verwachten, en waarom het doel vertrouwen is dat past bij wat een tool echt doet. Je rekent het zelf uit: het verschil tussen gebruik en vertrouwen in elk land van een enquête, een label voor een verwachting die te hoog ligt of juist te ver onder een test, en het aandeel van de koppen die te veel beloven waaraan lezers twijfelden.

    **Een voorbeeld uit het dagelijks leven.** Een weerapp voorspelt regen om drie uur. Had de app het de meeste dagen goed, dan neem je een paraplu mee; zat de app de hele week ernaast, dan kijk je eerst naar de lucht. Je vertrouwen volgt hoe de app het deed. Wat als een reclame zei dat de app nooit fout zit?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_trust = L.guess(
        "trust",
        question="In een enquête onder 48.340 mensen in 47 landen, van november 2024 tot half januari 2025, zei twee derde (66%) AI bewust en regelmatig te gebruiken. Welk deel zei bereid te zijn om AI-systemen te vertrouwen? Antwoord voordat je verder leest.",
        options={
            "share": "Ongeveer twee derde, evenveel als het gebruik",
            "right": "Minder dan de helft",
            "few": "Ongeveer een tiende",
            "none": "Meer dan vier op de vijf, want wie AI-tools regelmatig gebruikt, gaat de tools door het gebruik vertrouwen, en veel mensen zonder gebruik vertrouwen de tools ook",
        },
        reveal="**Minder dan de helft: 46%.** Het rapport van de Universiteit van Melbourne en KPMG meldt dat slechts 46 procent bereid is om AI-systemen te vertrouwen. Het gebruik van AI ligt hoger dan het vertrouwen. Hieronder zie je hoe sterk het vertrouwen verschilt tussen landen en groepen, wat hype doet met wat mensen verwachten, en waarom het doel niet meer vertrouwen is, wel vertrouwen dat past.",
    )
    guess_trust
    return (guess_trust,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Gebruik en vertrouwen.** Onderzoekers van de Universiteit van Melbourne hielden samen met KPMG een online enquête onder 48.340 mensen in 47 landen, tussen november 2024 en half januari 2025. Twee derde (66%) zegt AI bewust en regelmatig te gebruiken, terwijl minder dan de helft, 46%, bereid is om AI-systemen te vertrouwen. Veel mensen accepteren AI zonder AI te vertrouwen: de meeste mensen zijn tegelijk optimistisch en bezorgd, en 72% accepteert het gebruik van AI. En de twee lopen uit elkaar: volgens het rapport is het gebruik van AI sinds 2022 sterk gestegen, terwijl het vertrouwen daalde en de zorgen groeiden. Vier op de vijf mensen maken zich zorgen over negatieve gevolgen van AI, 70% vindt regels voor AI nodig, en slechts twee op de vijf vinden de wetten van het eigen land voldoende.

        **Grote verschillen.** Vertrouwen en gebruik verschillen per land: in ontwikkelde economieën is 39% bereid om AI te vertrouwen, tegen 57% in opkomende economieën, en ook de acceptatie ligt lager, 65% tegen 84%. In opkomende economieën gebruikt 80% AI regelmatig of af en toe, tegen 58% in ontwikkelde economieën. Nederland meldde van alle 47 landen het laagste gebruik, 43%, terwijl India en Nigeria op 92% kwamen. Ook groepen verschillen: jongere mensen, mensen met een universitaire opleiding, met een hoger inkomen of met een training in AI melden meer vertrouwen, meer gebruik en meer AI-geletterdheid. En experts verschillen van het publiek. Pew Research Center ondervroeg in augustus 2024 5.410 volwassenen in de Verenigde Staten, en van augustus tot oktober 2024 1.013 AI-experts in hetzelfde land: 56% van de experts en 17% van het publiek verwacht in de komende 20 jaar een vrij of zeer positief effect van AI. Van de experts is 47% eerder enthousiast dan bezorgd over het groeiende gebruik van AI in het dagelijks leven, tegen 11% van het publiek. Toch delen de twee groepen twijfels: 59% van het publiek en 55% van de experts heeft weinig of geen vertrouwen in bedrijven bij het verantwoord ontwikkelen en gebruiken van AI, en 66% van alle volwassenen en 70% van de experts maakt zich grote zorgen over onjuiste informatie van AI.

        **Hype en angst.** Verwachtingen over AI komen voor een groot deel uit het nieuws. Een studie van het Reuters Institute in Oxford bekeek acht maanden berichtgeving over AI in zes grote nieuwsmedia in het Verenigd Koninkrijk. Bijna 60% van de berichten ging over nieuwe producten, aankondigingen en plannen van bedrijven met AI, en 33% van de berichten steunde op bronnen uit het bedrijfsleven: zes keer zoveel als op bronnen van de overheid, en bijna twee keer zoveel als op bronnen uit de wetenschap. Volgens de studie versterkt de berichtgeving vaak de claims van bedrijven over de waarde en de mogelijkheden van AI, claims in het eigen belang van deze bedrijven. Hype tilt verwachtingen boven wat een tool kan, en in de geschiedenis van AI volgde op zulke hype vaker een teleurstelling. Angst kan de andere kant op trekken: mensen laten dan een tool liggen, ook als de tool goed werkt. Allebei trekken verwachtingen weg van wat een test van de tool laat zien.

        **Meer weten, beter vertrouwen?** Weinig mensen leerden iets over AI: slechts twee op de vijf (39%) kregen een vorm van training in AI, en bijna de helft (48%) meldt weinig kennis van AI. In de studie van Melbourne en KPMG gaat training samen met meer gebruik, vertrouwen, acceptatie en kritische betrokkenheid, terwijl zulke verbanden niets over oorzaak zeggen. Tully, Longoni en Appel vonden in 2025, in een studie in de Journal of Marketing, een ander patroon bij het gaan gebruiken van AI-tools. De American Marketing Association vat het samen: consumenten met minder AI-geletterdheid gaan AI-tools eerder gebruiken, omdat AI voor deze consumenten magisch en ontzagwekkend lijkt, terwijl dezelfde gebruikers AI vaak minder capabel of ethisch vinden dan mensen met meer AI-geletterdheid. In juni 2026 verscheen een heranalyse van een van de studies: volgens deze heranalyse steunt het bewijs geen eenvoudige claim dat minder AI-geletterdheid in het algemeen tot meer openheid voor AI leidt. Meer weten over AI betekent niet simpelweg meer vertrouwen, of minder. **Publiek vertrouwen in AI** is hoe bereid de mensen van een land of een groep zijn om op AI-systemen te vertrouwen, zoals enquêtes het meten. Een hoog getal is op zichzelf niet goed: vertrouwen helpt als het past bij wat de systemen doen, de *calibrated trust* uit een eerdere les.

        **Wat het betekent.** Een getal uit een enquête beantwoordt één vraag, gesteld aan bepaalde mensen, op een bepaalde manier, op één moment: een online enquête bereikt mensen die online zijn, en een vraag over AI in het algemeen zegt weinig over één tool. Een kop over AI steunt vaak op wat een bedrijf over het eigen product zegt. Verwachtingen kunnen te hoog liggen, door hype, of te ver onder de werkelijkheid, door angst, en allebei kosten iets: mensen vertrouwen op een tool die faalt, of laten een tool die werkt liggen. Het doel is niet meer vertrouwen, wel vertrouwen dat past: hoog waar een tool heeft laten zien dat de tool werkt, en klein waar dat niet zo is. Vier vragen helpen: wie vroeg wat aan wie; wie doet een bewering, en wat wint deze partij als jij de bewering gelooft; wat mat een test, tegenover wat er werd beloofd; en volgt je eigen vertrouwen wat de tool deed?

        **Van data naar code.** `gap(survey)` geeft voor elk land van een tabel met antwoorden het aandeel mensen dat AI regelmatig gebruikt, min het aandeel dat AI wil vertrouwen. `label(expected, measured, margin)` geeft `"over"` bij een overschatting, als een verwachting te hoog ligt, `"under"` bij een onderschatting, als de verwachting te ver onder de test ligt, en `"fair"` als de verwachting dicht genoeg bij de test ligt. `doubted(answers)` geeft voor elke groep lezers het aandeel van de koppen die te veel beloven waaraan de lezers twijfelden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan gebruik, vertrouwen en acceptatie van AI in 47 landen. Daaronder vertrouwen en gebruik in ontwikkelde en opkomende economieën. Dan wat AI-experts en het publiek in de Verenigde Staten verwachten. Onderaan waar het nieuws over AI in het Verenigd Koninkrijk over ging, en op wie het nieuws steunde.

        **De gegevens in code.** `C.SURVEY` is een verzonnen tabel van 40 mensen in vier verzonnen landen, `"A"` tot `"D"`, met de kolommen `country`, `uses` en `trusts`: `uses` is `True` als de persoon AI regelmatig gebruikt, en `trusts` als de persoon AI wil vertrouwen. `C.TASKS` bevat zes verzonnen taken van een AI-tool, elk als een lijst van hoe vaak mensen verwachten dat de tool het goed doet en hoe vaak een test de tool goed vond, in procenten, zoals `[90, 70]`, en `C.MARGIN` de marge, `10`. `C.ANSWERS` is een verzonnen tabel van 20 antwoorden van lezers op koppen over AI, met de kolommen `group`, `overclaim` en `doubted`. `C.gap`, `C.label` en `C.doubted` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **publiek vertrouwen in AI** | puu-BLIEK vur-TROU-wuh in aa-IE | hoe bereid de mensen van een land of een groep zijn om op AI-systemen te vertrouwen, zoals enquêtes het meten | `C.gap` |
        """),
        L.watch_out("Gebruik is geen vertrouwen: in 47 landen gebruikt 66% AI regelmatig, en wil 46% AI vertrouwen."),
        L.watch_out("Een enquête beantwoordt één vraag, gesteld aan bepaalde mensen op één moment: een online enquête bereikt mensen die online zijn, en een vraag over AI in het algemeen zegt weinig over één tool."),
        L.watch_out("Steunt een kop op wat een bedrijf over het eigen product zegt? Dan is de kop een bewering, geen test: vraag wat er werd gemeten, en door wie."),
        L.watch_out("Meer vertrouwen is niet het doel: vertrouwen helpt als het past bij wat een tool doet, en schaadt als het niet past."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo lees je een getal of een bewering over vertrouwen in AI:

        1. Zoek uit wie werd gevraagd, hoe en wanneer, en wat de vraag precies was.
        2. Houd gebruik, vertrouwen en acceptatie uit elkaar: mensen kunnen een tool gebruiken zonder de tool te vertrouwen.
        3. Vergelijk groepen: landen, leeftijden, training, experts en het publiek kunnen sterk verschillen.
        4. Vraag wie een bewering over AI doet, en wat deze partij wint als jij de bewering gelooft.
        5. Vergelijk wat er wordt beloofd met wat een test mat, en noem een verwachting een overschatting, een onderschatting of redelijk.
        6. Streef naar vertrouwen dat past bij elke tool, en kijk opnieuw als de tool of het bewijs verandert.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe groot is het verschil tussen gebruik en vertrouwen in land C van de verzonnen enquête? Welk label krijgt een verwachting van 90 als een test 70 mat, met een marge van 10? En aan welk deel van de koppen die te veel beloven twijfelden de lezers met een cursus? De cel laat `C.gap(C.SURVEY)["C"]`, `C.label(90, 70, 10)` en `C.doubted(C.ANSWERS)["trained"]` zien. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.gap(C.SURVEY)["C"])
    print(C.label(90, 70, 10))
    print(C.doubted(C.ANSWERS)["trained"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.3`: in land C gebruikt de helft van de mensen AI, en vertrouwt een vijfde van de mensen AI. `over`: 90 ligt meer dan 10 boven 70, een verwachting die hype zou kunnen verklaren. `0.8`: de lezers met een cursus twijfelden aan 4 van de 5 koppen die te veel beloven. In Oefening 1 schrijf je `gap`; in Oefening 2 `label`; en in Oefening 3 `doubted`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Gebruik tegenover vertrouwen

        `gap(survey)` geeft voor elk land het aandeel mensen dat AI regelmatig gebruikt, min het aandeel dat AI wil vertrouwen. `survey` is een tabel met een rij per persoon en de kolommen `country`, `uses` en `trusts`, elk `True` of `False`. `by_country` bevat de rijen, met `groupby` gegroepeerd op `country`, en `use` het aandeel `True` in `uses` per land: `True` telt als 1 en `False` als 0, en zo geeft het gemiddelde, `.mean()`, het aandeel `True`. Vervang de `...` op dezelfde manier door het aandeel `True` in `trusts` per land, zodat `trust` dit aandeel bevat. De laatste regel trekt af, rondt met `.round(2)` af op twee decimalen, en maakt een `dict` met een getal voor elk land.

        De check roept `gap(C.SURVEY)` aan, met als uitkomst `{"A": 0.2, "B": 0.2, "C": 0.3, "D": 0.1}`. Dan meer tabellen, waaronder landen van een andere grootte, zoals `gap(C.SMALL_SURVEY)`.
        """),
        L.task("Maak van `trust` het aandeel mensen dat AI vertrouwt in elk land."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=6)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`trust` maak je zoals `use`: neem een kolom van `by_country` tussen vierkante haken, en dan `.mean()`. Welke kolom zegt of iemand AI vertrouwt?",
            "Controleer met de hand: in land A vertrouwen 7 van de 10 mensen AI, en zo hoort `trust` voor A 0,7 te zijn, met een verschil van 0,9 min 0,7, `0.2`. Een verborgen geval is `gap(C.SMALL_SURVEY)`, met een land van vier mensen: een gemiddelde werkt voor elke grootte.",
            "`    trust = by_country[___].mean()`",
        ],
        why="`by_country[\"trusts\"].mean()` geeft voor elk land het gemiddelde van `True` en `False` in `trusts`: het aandeel mensen dat AI wil vertrouwen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_label():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Overschat, onderschat of redelijk?

        `label(expected, measured, margin)` geeft een label voor wat mensen van een AI-tool verwachten. `expected` is hoe vaak mensen verwachten dat de tool het goed doet, in procenten, `measured` hoe vaak een test de tool goed vond, en `margin` hoe ver de twee uit elkaar mogen liggen en toch redelijk tellen. De eerste test geeft `"over"` als de verwachting meer dan `margin` boven de test ligt, zoals bij hype. Vervang de `...` door de test voor `"under"`: de verwachting ligt meer dan `margin` onder de test. In alle andere gevallen geeft de functie `"fair"`.

        De check roept `label(90, 70, 10)` aan, met als uitkomst `"over"`. Dan `label(55, 85, 10)`, met als uitkomst `"under"`, en `label(75, 80, 10)`, met als uitkomst `"fair"`. Dan meer gevallen, waaronder een verwachting precies op de rand van de marge, zoals `label(70, 80, 10)`.
        """),
        L.task("Laat de tweede test kloppen als de verwachting meer dan `margin` onder de test ligt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_label():
    box_label = L.code_box("label", lines=7)
    box_label
    return (box_label,)


@app.cell(hide_code=True)
def check_label(box_label):
    result_label = L.check("label", box_label.value)
    result_label
    return (result_label,)


@app.cell(hide_code=True)
def hints_label():
    L.hints(
        "label",
        [
            "De eerste test vraagt of `expected` boven `measured` plus `margin` ligt. Draai het om: wanneer ligt `expected` onder `measured` min `margin`?",
            "Controleer met de hand: in `label(55, 85, 10)` is 85 min 10 gelijk aan 75, en 55 ligt daaronder, met als uitkomst `\"under\"`. Een verborgen geval is `label(70, 80, 10)`: 70 is precies 80 min 10, en ligt er niet onder, en zo `\"fair\"`.",
            "`    if expected < measured - ___:`",
        ],
        why="`expected < measured - margin` klopt als de verwachting meer dan de marge onder de test ligt: mensen verwachten minder van de tool dan de tool doet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_doubted():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wie twijfelt aan de hype?

        `doubted(answers)` geeft voor elke groep lezers het aandeel van de koppen die te veel beloven waaraan de lezers twijfelden. `answers` is een tabel met een rij voor elk antwoord van een lezer op een kop over AI, en de kolommen `group`, `overclaim` en `doubted`: `overclaim` is `True` als de kop meer belooft dan de studie erachter laat zien, en `doubted` is `True` als de lezer aan de kop twijfelde. Vervang de `...` door de rijen van `answers` met een kop die te veel belooft: een mask tussen vierkante haken houdt rijen over, zoals in `df[df["rain"] > 0]`, en een kolom met `True` en `False` is zelf al een mask. Daarna splitst `hyped.groupby("group")` deze rijen per groep, bevat `per_group` met `.mean()` het aandeel antwoorden met twijfel in elke groep, en rondt de laatste regel af met `.round(2)` en maakt er een `dict` van.

        De check roept `doubted(C.ANSWERS)` aan, met als uitkomst `{"trained": 0.8, "untrained": 0.2}`. Dan meer tabellen, waaronder een tabel zonder kop met te veel belofte, zoals `doubted(C.ANSWERS.tail(5))`.
        """),
        L.task("Maak van `hyped` de rijen van `answers` met een kop die te veel belooft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_doubted():
    box_doubted = L.code_box("doubted", lines=5)
    box_doubted
    return (box_doubted,)


@app.cell(hide_code=True)
def check_doubted(box_doubted):
    result_doubted = L.check("doubted", box_doubted.value)
    result_doubted
    return (result_doubted,)


@app.cell(hide_code=True)
def hints_doubted():
    L.hints(
        "doubted",
        [
            "`hyped` hoort alleen de rijen van `answers` te houden waar `overclaim` `True` is. Hoe houd je rijen over met een mask, zoals in `df[df[\"rain\"] > 0]`?",
            "Controleer met de hand: de lezers met een cursus lazen 5 koppen die te veel beloven en twijfelden aan 4 daarvan, en zo komt er `0.8` uit; de lezers zonder cursus twijfelden aan 1 van de 5, en zo komt er `0.2` uit. Een verborgen geval is `doubted(C.ANSWERS.tail(5))`: vijf degelijke koppen en geen kop met te veel belofte, en zo komt er `{}` uit.",
            "`    hyped = answers[answers[___]]`",
        ],
        why="`answers[answers[\"overclaim\"]]` houdt de rijen waar `overclaim` `True` is: de koppen die te veel beloven, en alleen deze koppen tellen mee in het aandeel waaraan elke groep twijfelde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Oefening 4. Het verschil dichten

    Een ministerie leest een enquête over het eigen land: 58 van elke 100 mensen gebruiken AI-tools af en toe, en 39 willen de tools vertrouwen. Een minister wil het verschil binnen een jaar dichten.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="Waar moet het ministerie naar streven?",
        options={
            "tests": "Een campagne die mensen vertelt dat AI-tools veilig zijn, tot het vertrouwen even hoog is als het gebruik",
            "right": "Mensen helpen om beweringen en uitvoer te controleren, zodat het vertrouwen volgt wat elke tool echt doet",
            "approve": "Een regel die alleen de tools toestaat met het vertrouwen van de meeste mensen",
            "tool": "Een jaarlijkse score voor vertrouwen in AI, gepubliceerd als kop met een doel van 58 van elke 100, zodat vertrouwen en gebruik elkaar halen en elk jaar laat zien hoe ver het land is gekomen",
        },
        correct="right",
        why={
            "right": "Goed: het doel is vertrouwen dat past, meer voor een tool die werkt en minder voor een tool die faalt. Wie controleert de beweringen die mensen moeten vertrouwen?",
            "tests": "Een campagne verhoogt het vertrouwen in elke tool, ook in de tools die falen: het vertrouwen volgt dan de boodschap, niet de tool. Wat gebeurt er als mensen vertrouwen op een tool die vaak fout zit?",
            "approve": "Vertrouwen meet wat mensen voelen, niet wat een tool doet: een populaire tool kan falen, en een goede tool kan nieuw zijn. Wat zou een test van de tool zelf laten zien?",
            "tool": "Een score als doel maakt meer vertrouwen tot het doel, en zo'n doel is te halen met hype net zo goed als met betere tools. Moet het vertrouwen hoger, of moet het passen bij de tool?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De digitale verzorgingsstaat](/course/open/soc-digital-welfare-state?lang=nl) zag je systemen die zelf over uitkeringen beslissen, en in [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) hoe je één getal uitrekent voor elke groep van een tabel. Hier zag je dat mensen AI meer gebruiken dan vertrouwen, met grote verschillen tussen landen en groepen, en dat hype en angst verwachtingen allebei wegtrekken van wat een tool doet. Jouw `gap` liet in vier verzonnen landen meer gebruik dan vertrouwen zien, van 0,1 tot 0,3. Jouw `label` noemde twee verwachtingen een overschatting, één een onderschatting en drie redelijk. En jouw `doubted` liet zien dat de lezers met een cursus twijfelden aan 4 van de 5 koppen die te veel beloven, en de anderen aan 1 van de 5. Hierna komt op de route van dit domein *Samen beslissen: burgerberaden, Polis en de Habermas-machine*: hoe burgers kunnen meebeslissen over AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_doubted, result_gap, result_label):
    L.wrap_up(result_gap, result_label, result_doubted, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
