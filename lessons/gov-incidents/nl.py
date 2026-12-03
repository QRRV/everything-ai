# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-incidents. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-incidents", "nl")
    C = L.checks   # count, deadline en by_source, het register, de soorten ernstig incident, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Cards, registers en indexen: transparantie als governance](/course/open/gov-transparency-artifacts?lang=nl) en [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_index():
    quick_index = L.choice(
        "quick-index",
        question="In de Foundation Model Transparency Index van december 2025 scoorde IBM 95 van de 100. Wat zegt deze score?",
        options={
            "safe": "De modellen van IBM zijn het veiligst van de 13 bedrijven",
            "right": "IBM maakt 95 van de 100 onderdelen openbaar waar de index naar vraagt",
            "correct": "95% van de antwoorden van de modellen van IBM klopt",
            "incidents": "De modellen van IBM veroorzaakten 5 incidenten, één voor elk verloren punt, en zo telt de score de schade na de lancering",
        },
        correct="right",
        why={
            "right": "Goed: de index telt wat een ontwikkelaar openbaar maakt, rond de lancering van een model. De index zegt niets over wat er misgaat zodra mensen het model gebruiken. Wie houdt dat bij?",
            "safe": "Een score telt wat een ontwikkelaar openbaar maakt. Zegt de score iets over de veiligheid van de modellen? Zie [Cards, registers en indexen: transparantie als governance](/course/open/gov-transparency-artifacts?lang=nl).",
            "correct": "De index test de antwoorden van een model niet. Wat controleert de index dan? Zie [Cards, registers en indexen: transparantie als governance](/course/open/gov-transparency-artifacts?lang=nl).",
            "incidents": "De index controleert wat een ontwikkelaar openbaar maakt over 100 indicatoren. Telt de index incidenten? Zie [Cards, registers en indexen: transparantie als governance](/course/open/gov-transparency-artifacts?lang=nl).",
        },
    )
    quick_index
    return (quick_index,)


@app.cell(hide_code=True)
def quick_check_size():
    quick_size = L.choice(
        "quick-size",
        question="Voor de soort Adelie gaf `df.groupby(\"species\")[\"body_mass_g\"].count()` het getal 151, en `df.groupby(\"species\").size()` het getal 152. Waar komt het verschil vandaan?",
        options={
            "right": "Eén Adelie heeft geen lichaamsgewicht: `.count()` slaat een ontbrekende waarde over, en `.size()` telt elke rij",
            "twice": "`.size()` telt één pinguïn twee keer",
            "rounded": "`.count()` rondt het getal naar beneden af",
            "species": "`.size()` telt ook een pinguïn van een andere soort mee, want een groep heeft altijd één rij meer dan de eigen soort",
        },
        correct="right",
        why={
            "right": "Goed: `.size()` geeft het aantal rijen in elke groep, met of zonder ontbrekende waarden. In deze les is elke rij van een tabel één melding: wat telt `.size()` dan?",
            "twice": "`.size()` telt elke rij één keer. Wat verschilt er tussen de twee? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "rounded": "De twee geven allebei hele aantallen pinguïns. Wat laat `.count()` weg? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "species": "Een groep bevat alleen de rijen met de eigen waarde. Wat laat `.count()` weg? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
        },
    )
    quick_size
    return (quick_size,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Cards, registers en indexen: transparantie als governance](/course/open/gov-transparency-artifacts?lang=nl) vertelden documenten de buitenwereld wat een systeem hoort te doen, rond de lancering. Eenmaal in gebruik gaat er bij een systeem van alles mis waar vooraf niemand aan dacht. In maart 2018 reed een zelfrijdende testauto van Uber in Tempe, Arizona, een voetganger aan, met dodelijke afloop. De onderzoekers van de NTSB vonden dat het systeem de voetganger 5,6 seconden voor de botsing al had waargenomen. De waarschijnlijke oorzaak lag volgens de onderzoekers bij de veiligheidsbestuurder, met de blik niet op de weg, en als bijdragende oorzaken noemden de onderzoekers de zwakke beoordeling van veiligheidsrisico's bij Uber en de zwakke veiligheidscultuur. De luchtvaart houdt al lang ongelukken en bijna-ongelukken bij, zodat dezelfde fout niet opnieuw gebeurt. Deze les gaat over hetzelfde voor AI: databases met incidenten, de plicht uit de AI Act om een systeem na de lancering in de gaten te houden en ernstige incidenten te melden, en wat een telling van meldingen wel en niet laat zien. Met [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) tel je de meldingen in een verzonnen register per jaar, reken je de termijn voor een melding uit, en splits je de tellingen naar wie er meldde.

    **Een voorbeeld uit het dagelijks leven.** In een ziekenhuis melden medewerkers niet alleen de fouten met schade, ook de bijna-fouten: het verkeerde medicijn, net op tijd opgemerkt. Elke melding is klein, alleen laten de meldingen samen zien waar dezelfde fout steeds bijna gebeurt, en zo kan het ziekenhuis de stap veranderen waar de fout uit voortkomt.
    """)
    return


@app.cell(hide_code=True)
def predict_incidents():
    guess_incidents = L.guess(
        "incidents",
        question="De AI Incident Database verzamelt meldingen van schade waarbij AI-systemen betrokken waren. Over 2024 bevatte de database 233 incidenten, toen een record. Hoeveel gaf de AI Index van 2026 voor 2025? Antwoord voordat je verder leest.",
        options={
            "fewer": "Ongeveer 150",
            "same": "Ongeveer 230",
            "right": "362",
            "all": "Meer dan 10.000, want elk fout antwoord van een chatbot telt als incident",
        },
        reveal="**362.** Volgens de AI Index van 2026 bleef het aantal gedocumenteerde incidenten stijgen: de AI Incident Database telde er 362 in 2025, na 233 in 2024. Gaat AI vaker mis, of kijken er meer mensen mee? Een redacteur van de database ziet een rol voor de aandacht. In Oefening 1 tel je de meldingen van een verzonnen register per jaar.",
    )
    guess_incidents
    return (guess_incidents,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **AI-incident.** Een AI-incident is een gebeurtenis waarbij een AI-systeem betrokken is bij schade, of bijna schade. De AI Incident Database, in november 2020 gestart door Sean McGregor, omschrijft een incident als een vermoedelijke gebeurtenis met schade of bijna schade aan mensen, eigendom of het milieu, waarbij een AI-systeem betrokken is. De database volgt het voorbeeld van vergelijkbare databases in de luchtvaart en de computerbeveiliging. Iedereen kan een melding insturen, zoals een nieuwsartikel; redacteuren controleren elke inzending en voegen de meldingen over één gebeurtenis samen tot één incident. Op 3 december 2026 had het nieuwste incident nummer 1858; incident 4 is de botsing in Tempe. Het idee erachter, volgens McGregor: herhaling van fouten met AI voorkom je alleen als eerdere fouten bekend zijn.

        **Incidenten en hazards.** Sinds november 2023 heeft de OESO een eigen monitor: een systeem leest zelf het nieuws van betrouwbare internationale media, en language models delen elk bericht in als incident, als hazard of als geen van beide, gemiddeld 30 incidenten en hazards per dag. Bij een incident leidt een AI-systeem direct of indirect tot schade: aan de gezondheid, aan kritieke infrastructuur, aan mensenrechten of andere wettelijke plichten, of aan eigendom, gemeenschappen of het milieu. Een hazard is een gebeurtenis met een redelijke kans op een AI-incident: het bijna-ongeluk uit de luchtvaart.

        **Post-market monitoring.** De AI Act wacht niet op het nieuws. Artikel 72 vraagt elke aanbieder van een AI-systeem met een hoog risico om een systeem voor post-market monitoring op te zetten, in de Nederlandse tekst van de AI Act monitoring na het in de handel brengen, in verhouding tot het systeem en de risico's. Dit systeem verzamelt en analyseert actief en systematisch data over hoe het AI-systeem werkt in gebruik. Het plan voor deze monitoring hoort bij de technische documentatie van het systeem.

        **Ernstige incidenten melden.** Artikel 73 vraagt de aanbieder om elk ernstig incident te melden bij de markttoezichtautoriteit van de lidstaat waar het incident gebeurde. Een ernstig incident leidt direct of indirect tot het overlijden van een persoon of ernstige schade aan iemands gezondheid, een ernstige en onomkeerbare verstoring van kritieke infrastructuur, een inbreuk op EU-regels ter bescherming van grondrechten, of ernstige schade aan eigendom of het milieu. De aanbieder meldt zodra het verband tussen het systeem en het incident vaststaat, of een redelijke kans daarop, en uiterlijk 15 dagen na de ontdekking van het incident. Twee soorten hebben haast: na een ernstige verstoring van kritieke infrastructuur, en na een wijdverbreide inbreuk, een inbreuk met schade voor mensen in meerdere lidstaten tegelijk, is de termijn twee dagen. Na een overlijden is de termijn 10 dagen. Een eerste melding mag onvolledig zijn, met later een volledige melding. Een aanbieder van een AI-model voor algemene doeleinden met een systeemrisico meldt ernstige incidenten zonder onnodige vertraging bij het AI-bureau. In september 2025 legde de Commissie een concept van richtsnoeren en een formulier voor deze meldingen voor, voor commentaar. Na een wijziging van de AI Act in juli 2026 gelden de regels over welke systemen een hoog risico hebben voor de meeste systemen vanaf 2 december 2027, en vanaf 2 augustus 2028 voor systemen in producten zoals machines en medische hulpmiddelen.

        **Incidenten tellen.** Een telling per jaar laat een trend zien, en ook wie er meldt. De AI Index telt de incidenten in de AI Incident Database: 233 in 2024, een record en 56,4% meer dan in 2023, en 362 in 2025. De makers waarschuwen dat de dekking scheef ligt, naar Engelstalige media en opvallende incidenten. Daniel Atherton, redacteur van de database, zei in januari 2026 tegen TIME dat de groei voor een deel een gevolg is van meer aandacht van de media voor de technologie. Een stijging kan zo meer schade betekenen, meer aandacht, of allebei, en een telling per bron laat zien waar de stijging vandaan komt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De kring waarin incidenten tot lessen leiden. Een systeem is in gebruik; er gaat iets mis, of bijna mis; iemand meldt het, bij toezicht of in een database; de melding wordt onderzocht, om te vinden wat er misging en waarom; en dat leidt tot een verandering, zoals herstel, een nieuwe regel of een waarschuwing, en deze verandering gaat terug naar het systeem in gebruik. Onder de kring: het tellen van meldingen toont een trend, en ook wie er meldt.

        **De data in code.** `C.REPORTS` is een verzonnen register met 80 meldingen: een pandas-tabel met een rij voor elke melding en drie kolommen. `"year"` loopt van 2019 tot en met 2025; `"sector"` is de sector van het incident, zoals `"health"`; `"source"` is de bron van de melding: `"news"`, `"company"` of `"user"`. `C.YEARS` is de lijst met de jaren en `C.SOURCES` de lijst met de drie bronnen. `C.KINDS` is de lijst met de zes soorten ernstig incident in deze les, naar artikel 73: `["death", "harm to health", "critical infrastructure", "fundamental rights", "widespread infringement", "property or environment"]`, en `C.URGENT` de twee soorten met haast: `["critical infrastructure", "widespread infringement"]`. Het register en de aantallen zijn verzonnen door de course; de vorm volgt de AI Incident Database, met veel meldingen uit het nieuws.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-incident** | aa-ie-in-sie-DENT | een gebeurtenis waarbij een AI-systeem betrokken is bij schade, of bijna schade, aan mensen, eigendom of het milieu | `C.REPORTS` |
        | **post-market monitoring** | POOST-mar-kit MON-nie-tuh-ring | in de gaten houden hoe een systeem werkt in gebruik, waar de AI Act elke aanbieder van een AI-systeem met een hoog risico om vraagt | `C.YEARS` |
        | **ernstig incident** | ERN-stug in-sie-DENT | onder de AI Act een incident met als gevolg een overlijden, ernstige schade aan de gezondheid, een ernstige verstoring van kritieke infrastructuur, een inbreuk op grondrechten, of ernstige schade aan eigendom of het milieu | `C.KINDS` |
        | **hazard** | HE-zurd | voor de OESO een gebeurtenis met een redelijke kans op een AI-incident | |
        | `df.groupby(c).size()` | | het aantal rijen in elke groep van de kolom `c`, met of zonder ontbrekende waarden | `C.REPORTS.groupby("source").size()` |
        | `df[df[c] == v]` | | de rijen van `df` met `v` in de kolom `c` | `C.REPORTS[C.REPORTS["source"] == "user"]` |
        | `x in a_list` | | `True` als `x` een van de items van `a_list` is | `"death" in C.URGENT` geeft `False` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De plichten uit de AI Act staan hier samengevat zoals de course de geconsolideerde tekst van 27 juli 2026 las, op 3 december 2026. Het register in de oefeningen is verzonnen door de course, en vereenvoudigd: de echte termijnen lopen vanaf de dag waarop de aanbieder, of de gebruiksverantwoordelijke, het incident ontdekt."),
        L.watch_out("Een telling van meldingen is geen telling van incidenten. Een database bevat wat iemand opmerkte en meldde, vooral in Engelstalig nieuws, en zo kan een stijgende trend wijzen op meer schade, meer aandacht, of allebei. En de aantallen veranderen nog als er late meldingen binnenkomen, ook voor eerdere jaren."),
        L.watch_out("Meld ook de bijna-ongelukken. Een bijna-ongeluk kost niets en leert dezelfde les, en de AI Incident Database vraagt om bij twijfel over een incident de melding toch in te sturen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te leren van incidenten met een AI-systeem:

    1. Schrijf voor de lancering op wat je in de gaten houdt zodra het systeem in gebruik is: welke data, welke tekenen van schade, en wie ernaar kijkt.
    2. Verzamel meldingen uit elke bron: je eigen monitoring, de gebruikers, het nieuws en de betrokken mensen; ook de bijna-ongelukken.
    3. Bepaal bij iets ernstigs de soort en de termijn, en meld op tijd, zo nodig eerst met een onvolledige melding.
    4. Zoek de oorzaak in het systeem en de organisatie, niet alleen bij de persoon van dienst, en verander het systeem, de regel of de waarschuwing.
    5. Tel de meldingen per jaar en per bron, en vraag je elke keer af wat de telling laat zien: meer schade, of meer meldingen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in het register van de les? De cel telt de meldingen en laat de eerste drie zien. Daarna telt de cel de meldingen per bron, houdt de meldingen van de gebruikers over, en vraagt voor twee soorten of er haast bij is. Voer de cel uit.
    """)
    return


@app.cell
def example_reports():
    print(len(C.REPORTS))
    print(C.REPORTS.head(3))
    print(C.REPORTS.groupby("source").size())
    users = C.REPORTS[C.REPORTS["source"] == "user"]
    print(len(users), users["year"].min())
    print("death" in C.URGENT, "widespread infringement" in C.URGENT)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Het register bevat 80 meldingen. De eerste drie komen uit 2019: één uit het nieuws, over transport, en twee van bedrijven, over gezondheid en financiën. `C.REPORTS.groupby("source").size()` geeft 21 meldingen van bedrijven, 40 uit het nieuws en 19 van gebruikers, in de volgorde van de namen. `C.REPORTS["source"] == "user"` geeft `True` of `False` voor elke rij, en `C.REPORTS[...]` met dit tussen de vierkante haken houdt de 19 rijen van de gebruikers over; de vroegste is uit 2020, en zo meldde in 2019 geen enkele gebruiker iets. `"death" in C.URGENT` geeft `False`, en `"widespread infringement" in C.URGENT` geeft `True`. In Oefening 1 telt `count` de meldingen per groep van elke kolom; in Oefening 2 geeft `deadline` het hoogste aantal dagen voor een aanbieder om een ernstig incident van één soort te melden; in Oefening 3 telt `by_source` de meldingen van één bron per jaar.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Meldingen per jaar

        `count(reports, column)` geeft het aantal meldingen in elke groep van een kolom: een pandas Series met een getal voor elke waarde van de kolom. `reports` is een tabel zoals `C.REPORTS`, en `column` de naam van een van de kolommen, zoals `"year"`. Vervang de `...` door het aantal rijen van `reports` in elke groep van `column`.

        De check roept `count(C.REPORTS, "year")` aan, en dat moet per jaar `{2019: 3, 2020: 4, 2021: 6, 2022: 8, 2023: 12, 2024: 20, 2025: 27}` geven. Daarna `count(C.REPORTS.head(10), "year")`, dat `{2019: 3, 2020: 4, 2021: 3}` moet geven. Daarna volgen meer gevallen, onder andere met een telling per bron, een telling per sector en de laatste rijen van het register.
        """),
        L.task("Laat de functie de rijen van elke groep van de kolom tellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=3)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "`reports.groupby(column)` verdeelt de rijen in groepen, één voor elke waarde in de kolom. De instapcheck liet `.size()` en `.count()` zien: welke van de twee telt elke rij van elke groep?",
            "Controleer met de hand met `count(C.REPORTS, \"year\")`: in 2019 stuurde het nieuws 1 melding, de bedrijven 2 en de gebruikers geen enkele, en zo heeft 2019 3 rijen. De check verwacht zo 3 voor 2019.",
            "`    return reports.groupby(column).___()`",
        ],
        why="`reports.groupby(column).size()` geeft het aantal rijen in elke groep van de kolom, met of zonder ontbrekende waarden. De check laat eerst gevallen zien met een telling per jaar, en zo gaat een functie met altijd `\"year\"` als groep pas mis in de andere gevallen, zoals `count(C.REPORTS, \"source\")`, dat `{\"company\": 21, \"news\": 40, \"user\": 19}` moet geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_deadline():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De termijn voor een melding

        `deadline(kind, urgent)` geeft het hoogste aantal dagen voor een aanbieder om een ernstig incident van één soort te melden: 10 bij een overlijden, 2 bij een soort in de lijst `urgent`, en 15 bij elke andere soort. `kind` is een van de soorten, zoals `"harm to health"`, en `urgent` een lijst zoals `C.URGENT`. De functie geeft eerst 10 bij een overlijden; als de voorwaarde na de tweede `if` klopt, geeft de functie 2, en anders 15. Vervang de `...` door een voorwaarde: `kind` staat in `urgent`.

        De check roept `deadline("critical infrastructure", C.URGENT)` aan, en dat moet `2` geven. Daarna `deadline("harm to health", C.URGENT)`, dat `15` moet geven. Daarna volgen meer gevallen, onder andere met een wijdverbreide inbreuk, een overlijden en een lijst met andere soorten met haast.
        """),
        L.task("Laat de voorwaarde kloppen voor een soort in de lijst met soorten met haast."),
    ])
    return


@app.cell(hide_code=True)
def exercise_deadline():
    box_deadline = L.code_box("deadline", lines=7)
    box_deadline
    return (box_deadline,)


@app.cell(hide_code=True)
def check_deadline(box_deadline):
    result_deadline = L.check("deadline", box_deadline.value)
    result_deadline
    return (result_deadline,)


@app.cell(hide_code=True)
def hints_deadline():
    L.hints(
        "deadline",
        [
            "`urgent` is een lijst, en `kind` één soort. Welk woord vraagt of een waarde een van de items van een lijst is?",
            "Controleer met de hand met `deadline(\"critical infrastructure\", C.URGENT)`: de soort is geen overlijden, en staat in de lijst `C.URGENT`, en zo hoort de functie te stoppen bij `return 2`.",
            "`    if kind ___ urgent:`",
        ],
        why="`kind in urgent` klopt voor een soort in de lijst met soorten met haast, wat er ook in de lijst staat. De check laat eerst gevallen zien met kritieke infrastructuur als soort met haast, en zo gaat een functie met `kind == \"critical infrastructure\"` pas mis in de andere gevallen, zoals `deadline(\"widespread infringement\", C.URGENT)`, dat `2` moet geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_by_source():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Meldingen per bron

        `by_source(reports, source)` geeft het aantal meldingen van één bron in elk jaar. `reports` is een tabel zoals `C.REPORTS`, en `source` een van de bronnen, zoals `"user"`. `chosen` houdt de rijen van `reports` over waarvoor de voorwaarde tussen de vierkante haken klopt, en `chosen.groupby("year").size()` telt deze rijen per jaar. Vervang de `...` door een voorwaarde: de kolom `"source"` van `reports` is `source`.

        De check roept `by_source(C.REPORTS, "news")` aan, en dat moet per jaar `{2019: 1, 2020: 1, 2021: 2, 2022: 3, 2023: 6, 2024: 11, 2025: 16}` geven. Daarna `by_source(C.REPORTS.head(10), "news")`, dat `{2019: 1, 2020: 1, 2021: 2}` moet geven. Daarna volgen meer gevallen, onder andere met de bedrijven, de gebruikers en de laatste rijen van het register.
        """),
        L.task("Laat de voorwaarde kloppen voor de rijen met de gevraagde bron."),
    ])
    return


@app.cell(hide_code=True)
def exercise_by_source():
    box_by_source = L.code_box("by_source", lines=4)
    box_by_source
    return (box_by_source,)


@app.cell(hide_code=True)
def check_by_source(box_by_source):
    result_by_source = L.check("by_source", box_by_source.value)
    result_by_source
    return (result_by_source,)


@app.cell(hide_code=True)
def hints_by_source():
    L.hints(
        "by_source",
        [
            "`reports[\"source\"]` is de kolom met de bron van elke melding, en `reports[...]` met een kolom van `True` en `False` tussen de vierkante haken houdt de rijen met `True` over, voor in `chosen`. Welk teken vraagt of elke waarde van de kolom gelijk is aan `source`?",
            "Controleer met de hand met `by_source(C.REPORTS, \"news\")`: het nieuws stuurde 1 melding in 2019 en 16 in 2025. De check verwacht zo 1 voor 2019 en 16 voor 2025.",
            "`    chosen = reports[reports[\"source\"] ___ source]`",
        ],
        why="`reports[reports[\"source\"] == source]` houdt de meldingen van één bron over, en `groupby(\"year\").size()` telt deze meldingen per jaar. De check laat eerst gevallen zien met het nieuws, en zo gaat een functie met altijd `\"news\"` pas mis in de andere gevallen, zoals `by_source(C.REPORTS, \"user\")`, dat `{2020: 1, 2021: 1, 2022: 2, 2023: 3, 2024: 5, 2025: 7}` moet geven: in 2019 meldde geen enkele gebruiker iets, en zo staat 2019 niet als groep in de uitkomst.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_attention():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    In januari 2026 schreef TIME over de stijging van het aantal gemelde AI-incidenten: volgens de telling van de AI Index registreerde de AI Incident Database 233 incidenten over 2024 en 362 over 2025. TIME vroeg Daniel Atherton, redacteur van de database, wat de stijging betekent.
    """)
    return


@app.cell(hide_code=True)
def choice_attention_cell():
    choice_attention = L.choice(
        "attention",
        question="Waar wijst de stijging volgens de redacteur voor een deel op?",
        options={
            "only": "Alleen op meer schade: elk incident ter wereld komt in de database terecht",
            "right": "Op meer aandacht van de media voor AI",
            "law": "Op de AI Act, met een plicht voor elk bedrijf om elk incident bij de database te melden",
            "nothing": "Op niets echts: de database telt elk incident één keer per artikel erover, en zo is het echte aantal sinds 2020 gelijk gebleven",
        },
        correct="right",
        why={
            "right": "Goed: volgens Atherton is de stijging voor een deel een gevolg van meer aandacht van de media voor de technologie, en journalisten bereiken alleen een deel van de echte incidenten. Meer schade en meer aandacht kunnen allebei kloppen. Welke van je drie functies laat zien wie er meldt?",
            "only": "De database bevat wat iemand meldde, en de AI Index waarschuwt dat de dekking leunt op Engelstalig nieuws. Komt elk incident in de database terecht?",
            "law": "De AI Act vraagt aanbieders van AI-systemen met een hoog risico om ernstige incidenten te melden bij een toezichthouder, niet bij deze database. Waar wees de redacteur op?",
            "nothing": "De redacteuren voegen de meldingen over één gebeurtenis samen tot één incident, en zo telt één gebeurtenis één keer. Waar wees de redacteur op?",
        },
    )
    choice_attention
    return (choice_attention,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Cards, registers en indexen: transparantie als governance](/course/open/gov-transparency-artifacts?lang=nl) zeiden documenten wat een systeem hoort te doen, rond de lancering; hier zeggen meldingen wat er daarna misging, en de kring uit de afbeelding maakt van deze meldingen veranderingen. In [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) telde `.size()` pinguïns per groep; hier telt `.size()` meldingen. Volgens je `count` groeide het verzonnen register van 3 meldingen in 2019 naar 27 in 2025, 35% meer dan de 20 van 2024. Volgens je `deadline` heeft een aanbieder 2 dagen bij kritieke infrastructuur en bij een wijdverbreide inbreuk, 10 bij een overlijden, en 15 bij de andere drie soorten. Volgens je `by_source` stuurde het nieuws 16 van de 27 meldingen van 2025, tegen 1 van de 3 in 2019, terwijl de bedrijven tussen 2 en 4 per jaar bleven: een groot deel van de groei komt van wie er kijkt. Hierna volgt op de route van dit domein *Verantwoord vrijgeven: van gefaseerde release tot open weights*: hoeveel van een systeem je vrijgeeft, en aan wie, voordat het uitkomt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_attention, result_by_source, result_count, result_deadline):
    L.wrap_up(result_count, result_deadline, result_by_source, choice_attention)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
