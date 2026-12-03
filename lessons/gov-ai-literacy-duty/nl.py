# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-ai-literacy-duty. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-ai-literacy-duty", "nl")
    C = L.checks   # missing, in_scope en duty_on, de stappen, plannen en mensen, de belangrijke dagen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) en [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_shadow():
    quick_shadow = L.choice(
        "quick-shadow",
        question="`used` is `{\"ChatPal\", \"CVSorter\", \"PixelDraw\"}`, de AI-tools in gebruik, en `inventory` is `{\"ChatPal\", \"CodeMate\"}`. Wat geeft `used - inventory`?",
        options={
            "both": "`{\"ChatPal\"}`",
            "right": "`{\"CVSorter\", \"PixelDraw\"}`",
            "other": "`{\"CodeMate\"}`",
            "all": "`{\"ChatPal\", \"CVSorter\", \"CodeMate\", \"PixelDraw\"}`",
        },
        correct="right",
        why={
            "right": "Goed: `a - b` houdt over wat in `a` zit en niet in `b`, dus zijn CVSorter en PixelDraw schaduw-AI: in gebruik, maar niet in de inventaris. Wie heeft geleerd wat deze twee tools fout kunnen doen?",
            "both": "`{\"ChatPal\"}` is `used & inventory`, de tools in allebei de sets. Welke tools zijn in gebruik, maar staan niet in de inventaris? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "other": "CodeMate staat in de inventaris, maar niemand gebruikt deze tool. Welke tools houdt `used - inventory` over? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "all": "Dat is <code>used &#124; inventory</code>, de tools in minstens één van de twee sets. Welke tools houdt `-` over? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_shadow
    return (quick_shadow,)


@app.cell(hide_code=True)
def quick_check_apply():
    quick_apply = L.choice(
        "quick-apply",
        question="De AI Act trad op 1 augustus 2024 in werking. Vanaf welke dag golden de eerste twee hoofdstukken, met de algemene bepalingen en de verboden praktijken?",
        options={
            "published": "12 juli 2024",
            "late": "2 augustus 2026",
            "right": "2 februari 2025",
            "never": "2 december 2027, want de Digital Omnibus schoof elk deel van de AI Act naar één latere dag",
        },
        correct="right",
        why={
            "right": "Goed: de hoofdstukken I en II gelden vanaf 2 februari 2025. Artikel 4, over AI-geletterdheid, staat in hoofdstuk I. Wat vroeg dit artikel vanaf deze dag van aanbieders en gebruiksverantwoordelijken?",
            "published": "Op 12 juli 2024 verscheen de AI Act in het Publicatieblad; op 1 augustus 2024 trad de wet in werking, en de regels gaan later gelden, deel voor deel. Wanneer golden de eerste twee hoofdstukken? Zie [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl).",
            "late": "Vanaf 2 augustus 2026 geldt het grootste deel van de AI Act. Wachtten de eerste twee hoofdstukken zo lang? Zie [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl).",
            "never": "De Digital Omnibus schoof sommige dagen op, zoals de dagen voor systemen met een hoog risico, niet elk deel. Wanneer golden de eerste twee hoofdstukken? Zie [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl).",
        },
    )
    quick_apply
    return (quick_apply,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) stelde een organisatie rollen, een beleid en een inventaris van de AI-tools op. Mensen gebruiken deze tools: een verkoper beantwoordt klanten met een chatbot, een manager leest een samenvatting, een boekhouder van buiten laat software de facturen sorteren. In [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl) zag je dat de eerste regels van de AI Act gelden vanaf 2 februari 2025. Eén van deze regels is artikel 4, over AI-geletterdheid: wat een organisatie verschuldigd is aan wie namens de organisatie met AI werkt. In 2026 veranderde de Digital Omnibus de tekst van dit artikel. Met wat je al van Python weet, controleer je welke stappen een trainingsplan overslaat, vind je de mensen voor wie de plicht geldt, en zeg je welke tekst op een bepaalde dag geldt.

    **Een voorbeeld uit het dagelijks leven.** Een café koopt een koffiemachine met een stoompijpje waaraan je je kunt branden. De eigenaar laat iedereen achter de bar zien hoe het apparaat werkt en wat er mis kan gaan: het personeel, en de invalkracht op zaterdag. De schoonmaker raakt de machine nooit aan en hoeft geen uitleg, en niemand heeft een diploma nodig; het gaat erom dat wie de machine gebruikt genoeg weet om er veilig mee te werken.
    """)
    return


@app.cell(hide_code=True)
def predict_days():
    guess_days = L.guess(
        "days",
        question="Op 2 februari 2025 ging artikel 4 gelden met het woord \"ensure\": aanbieders en gebruiksverantwoordelijken moesten zorgen voor een toereikend niveau van AI-geletterdheid. Hoe lang bleef deze eerste tekst staan, totdat de Digital Omnibus de plicht verzachtte? Antwoord voordat je verder leest.",
        options={
            "month": "Eén maand",
            "right": "Ongeveer anderhalf jaar",
            "years": "Vijf jaar",
            "still": "De tekst geldt nog steeds, want alleen een nieuw verdrag tussen alle lidstaten kan een artikel van de AI Act veranderen",
        },
        reveal="**Ongeveer anderhalf jaar.** 540 dagen, van 2 februari 2025 tot en met 26 juli 2026. Op 27 juli 2026 trad de Digital Omnibus in werking, en sinds deze dag zegt artikel 4 dat aanbieders en gebruiksverantwoordelijken maatregelen nemen om de ontwikkeling van AI-geletterdheid bij het personeel te ondersteunen. In Oefening 3 vind je het kernwoord van het artikel voor elke dag.",
    )
    guess_days
    return (guess_days,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **AI-geletterdheid.** Artikel 3, punt 56, van de AI Act omschrijft AI-geletterdheid als de vaardigheden, kennis en het begrip waarmee aanbieders, gebruiksverantwoordelijken en betrokken personen AI-systemen met kennis van zaken kunnen inzetten, en zich bewust worden van de kansen en risico's van AI en van de mogelijke schade. Het gaat dus om meer dan weten welke knop je indrukt: je weet wat een systeem kan, waar het fout gaat, en wat dat betekent voor wie met de uitkomst te maken krijgt. Een aanbieder ontwikkelt een AI-systeem, of laat het ontwikkelen, en brengt het onder eigen naam op de markt; een gebruiksverantwoordelijke gebruikt een AI-systeem onder eigen gezag in het werk, zoals een bakkerij met een chatbot voor de e-mails.

        **De eerste plicht.** Artikel 4 geldt vanaf 2 februari 2025, als deel van hoofdstuk I. In de eerste tekst moesten aanbieders en gebruiksverantwoordelijken volgens een samenvatting van de Commissie van 4 februari 2025 zorgen voor een toereikend niveau van AI-geletterdheid bij het personeel, en bij iedereen met werk aan AI-systemen namens de organisatie. In de vragen en antwoorden noemt de Commissie wat aanbieders en gebruiksverantwoordelijken minstens moeten overwegen: (a) een algemeen begrip van AI in de organisatie, van wat AI is, hoe het werkt en wat de kansen en risico's zijn; (b) de rol van de organisatie, als aanbieder of als gebruiksverantwoordelijke van AI-systemen; (c) het risico van de AI-systemen in aanbod of gebruik; en (d) de AI-geletterdheid op deze analyse bouwen, met de verschillen in kennis van het personeel en de context van gebruik. De course noemt deze vier stappen general, role, risk en context.

        **Wie telt mee.** De plicht geldt voor iedereen in de organisatie met direct contact met een AI-systeem, niet alleen voor de experts, en voor de andere personen onder het gezag van de organisatie zonder dienstverband: volgens de Commissie bijvoorbeeld een contractant, een dienstverlener of een klant. Ook personeel met een chatbot zoals ChatGPT voor het werk telt mee: dit personeel hoort de specifieke risico's te kennen, zoals hallucinaties. Buiten de plicht valt wie nooit een AI-systeem voor de organisatie gebruikt.

        **Wat de wet niet vraagt.** De Commissie is duidelijk: een certificaat is niet nodig. Een organisatie kan intern bijhouden welke trainingen er waren, en artikel 4 verplicht niet om de AI-kennis van het personeel te meten. Het artikel noemt geen uren, geen cursus en geen toets. De regels voor toezicht en handhaving gelden vanaf 2 augustus 2026; de nationale markttoezichtautoriteiten houden toezicht, met sancties volgens nationaal recht.

        **De Omnibus.** Op 19 november 2025 stelde de Commissie de Digital Omnibus on AI voor. Naast veel andere wijzigingen verving het voorstel de verplichting voor aanbieders en gebruiksverantwoordelijken om voor AI-geletterdheid van het personeel te zorgen door een taak voor de Commissie en de lidstaten; de Commissie schatte de besparing op 222,75 miljoen euro. Het Europees Parlement stemde op 16 juni 2026 in met de Omnibus: 423 stemmen voor, 57 tegen en 174 onthoudingen. De Omnibus verscheen als Verordening (EU) 2026/1744 en trad op 27 juli 2026 in werking. Sindsdien nemen aanbieders en gebruiksverantwoordelijken maatregelen om de ontwikkeling van AI-geletterdheid bij het personeel te ondersteunen, en de plicht vraagt niet om een bepaald niveau te garanderen. Daarnaast moeten de Commissie en de lidstaten deze inspanningen steunen en makkelijker maken. Een advocatenkantoor vatte het samen: de Omnibus verzacht de plicht tot AI-geletterdheid uit artikel 4.

        **Wat blijft.** Artikel 4 blijft een plicht van aanbieders en gebruiksverantwoordelijken, en het toezicht begint nog steeds op 2 augustus 2026. Volgens de Commissie blijft voor wie een AI-systeem met een hoog risico inzet de plicht staan om het personeel te trainen voor menselijk toezicht (artikel 26); onder de Omnibus gelden de regels voor de systemen met een hoog risico uit bijlage III vanaf 2 december 2027. Als hulp verzamelt de Commissie voorbeelden: de living repository bevat meer dan 40 initiatieven voor AI-geletterdheid.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan een tijdlijn van augustus 2024 tot eind 2026, met het kernwoord van artikel 4 in drie banden: none tot 2 februari 2025, ensure vanaf deze dag, en support vanaf 27 juli 2026, toen de Omnibus in werking trad; de Omnibus werd voorgesteld op 19 november 2025. Daaronder de vier stappen van het minimum van de Commissie, met de korte namen van de course. Het toezicht begint op 2 augustus 2026, zes dagen na de zachtere tekst.

        **De data in code.** `C.STEPS` is de lijst met de vier stappen: `["general", "role", "risk", "context"]`. `C.PLANS` bevat de trainingsplannen van vier verzonnen organisaties, `"bakery"`, `"clinic"`, `"garage"` en `"school"`, elk een dict met de uren training per jaar voor elke stap, zoals `C.PLANS["bakery"]`, en dat is `{"general": 2, "role": 1, "risk": 0, "context": 1}`. `C.STAFF` bevat de vijf mensen van een verzonnen bakkerij, elk een dict met een rol, een soort en een lijst met AI-systemen, zoals `C.STAFF[0]`, en dat is `{"role": "owner", "kind": "staff", "systems": ["ChatPal", "PixelDraw"]}`. `C.SHOP` bevat de twee mensen van een tweede winkel, `C.OUTSIDE` de drie mensen van buiten met werk voor de bakkerij, en `C.PEOPLE` is `C.STAFF + C.OUTSIDE`. Een dag is één getal, net als in [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl): `20260727` is 27 juli 2026. De stappen en de dagen komen uit de bronnen; de organisaties, plannen, mensen en AI-systemen zijn verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-geletterdheid** | AA-ie GHE-let-ter-heit | de vaardigheden, kennis en het begrip om AI-systemen met zorg te gebruiken, en de kansen, risico's en mogelijke schade ervan te kennen (AI Act, artikel 3, punt 56) | |
        | **plicht tot AI-geletterdheid** | PLICHT tot AA-ie GHE-let-ter-heit | de plicht uit artikel 4 van de AI Act: aanbieders en gebruiksverantwoordelijken nemen maatregelen voor de AI-geletterdheid van het personeel en van anderen met werk aan AI-systemen namens de organisatie | `C.STEPS` |
        | **aanbieder** | AAN-bie-der | onder de AI Act: wie een AI-systeem ontwikkelt, of laat ontwikkelen, en het onder eigen naam op de markt brengt | `"role"` |
        | **gebruiksverantwoordelijke** | ghe-BRUIKS-ver-ant-woor-de-lij-ke | onder de AI Act: wie een AI-systeem onder eigen gezag in het werk gebruikt; persoonlijk gebruik telt niet mee | `"role"` |
        | `len(a_list) > 0` | | klopt als de lijst minstens één item heeft | `len(C.STAFF[0]["systems"]) > 0` geeft `True` |
        | `a_list[k]["key"]` | | de waarde bij een key in de dict op plaats `k` van een lijst | `C.STAFF[0]["role"]` geeft `"owner"` |
        | `20260727` | | een dag als één getal: eerst het jaar, dan de maand en de dag met elk twee cijfers, zodat een latere dag een groter getal is | `20250202 < 20260727` geeft `True` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De AI Act staat hier samengevat zoals de course artikel 4 na de Digital Omnibus en de vragen en antwoorden van de Commissie las, op 3 december 2026. De organisaties, de trainingsplannen met de uren, de mensen en de AI-systemen van de oefeningen zijn verzonnen door de course: de wet noemt geen uren."),
        L.watch_out("Een zachtere plicht is nog steeds een plicht. Sinds 27 juli 2026 is geen bepaald niveau van AI-geletterdheid meer verplicht; toch moeten aanbieders en gebruiksverantwoordelijken nog steeds maatregelen nemen, en vanaf 2 augustus 2026 houden nationale autoriteiten er toezicht op."),
        L.watch_out("Eén algemene cursus met een certificaat voor iedereen is niet hetzelfde als AI-geletterdheid. Wat iemand nodig heeft hangt af van de rol, de risico's van de systemen in gebruik en de context: één training kan net het systeem missen dat voor een team het meeste telt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo voldoe je in een organisatie aan de plicht tot AI-geletterdheid:

        1. Maak een lijst van de AI-systemen in aanbod of gebruik, en van wie met elk systeem werkt: het eigen personeel en de mensen van buiten.
        2. Geef iedereen binnen de plicht een algemeen begrip van AI: wat het is, hoe het werkt, wat het kan en waar het fout gaat.
        3. Voeg toe wat de rol van de organisatie vraagt: een aanbieder met een eigen systeem heeft andere kennis nodig dan een gebruiksverantwoordelijke met een systeem van een ander.
        4. Voeg de risico's van elk systeem toe, en stem de training af op wat de mensen al weten en op de context van gebruik.
        5. Houd bij wat er gedaan is, en kijk er opnieuw naar als een systeem, een rol of de wet verandert.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel telt de stappen en toont de eerste en de laatste. Daarna zoekt de cel op hoeveel uur twee plannen aan de risico's geven, gaat de cel door het personeel van de bakkerij, en vergelijkt de cel twee dagen met de dag van de Omnibus. Voer de cel uit.
    """)
    return


@app.cell
def example_steps():
    print(len(C.STEPS), C.STEPS[0], C.STEPS[-1])
    print(C.PLANS["bakery"]["risk"], C.PLANS["clinic"]["risk"])
    for person in C.STAFF:
        print(person["role"], len(person["systems"]))
    print(20250202 < 20260727, 20261201 < 20260727)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Het minimum heeft 4 stappen, van `general` tot `context`. `C.PLANS["bakery"]["risk"]` geeft `0`: de bakkerij geeft geen uren aan de risico's, en de kliniek geeft `4`. De loop `for person in C.STAFF:` neemt de mensen een voor een: de eigenaar gebruikt 2 AI-systemen, de bakker 0, de verkoper 1, de chauffeur 1 en de schoonmaker 0. Een latere dag is een groter getal, dus geeft `20250202 < 20260727` de waarde `True`: 2 februari 2025 komt voor de Omnibus, en 1 december 2026 niet. In Oefening 1 vindt `missing` de stappen zonder uren in een plan; in Oefening 2 vindt `in_scope` de mensen met een AI-systeem; in Oefening 3 geeft `duty_on` het kernwoord van artikel 4 op een bepaalde dag.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat laat een plan weg?

        `missing(plan, steps)` geeft de stappen waar een trainingsplan geen uren aan geeft, in de volgorde van `steps`. `plan` is een dict met de uren voor elke stap, zoals `C.PLANS["bakery"]`, en `steps` een lijst met stappen zoals `C.STEPS`. De loop gaat de stappen langs, één `step` per keer, en telkens als de voorwaarde klopt, voegt `gaps.append(step)` de stap toe aan `gaps`. Vervang de `...` door een voorwaarde: het plan geeft `step` 0 uur.

        De check roept eerst `missing(C.PLANS["bakery"], C.STEPS)` aan, en dat moet `["risk"]` geven. Daarna `missing(C.PLANS["garage"], C.STEPS)`, en dat moet `["role", "risk", "context"]` geven. Daarna volgen meer gevallen, onder andere met een plan met een half uur en met een kortere lijst met stappen.
        """),
        L.task("Laat de voorwaarde kloppen voor een stap zonder uren."),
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
            "`plan[step]` geeft het aantal uren dat het plan aan `step` geeft. Een stap zonder uren heeft daar het getal 0. Welk teken zegt dat twee getallen gelijk zijn?",
            "Controleer met de hand met `missing(C.PLANS[\"bakery\"], C.STEPS)`: de bakkerij geeft 2 uur aan general, 1 aan role, 0 aan risk en 1 aan context. Alleen risk heeft 0 uur, dus verwacht de check `[\"risk\"]`.",
            "`        if plan[step] ___ 0:`",
        ],
        why="`plan[step] == 0` klopt voor een stap zonder uren, welk plan het ook is. De check laat eerst plannen met hele uren zien, en daar geeft `plan[step] < 1` hetzelfde; alleen is een half uur ook training: `missing({\"general\": 0.5, \"role\": 2, \"risk\": 0, \"context\": 1}, C.STEPS)` moet `[\"risk\"]` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_in_scope():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie telt mee?

        `in_scope(people)` geeft de rollen van de mensen met minstens één AI-systeem in gebruik voor de organisatie, zowel het eigen personeel als de mensen van buiten. `people` is een lijst met dicts zoals `C.STAFF`, elk met een `"role"`, een `"kind"` en een lijst `"systems"`. De loop gaat de mensen langs, één `person` per keer, en telkens als de voorwaarde klopt, voegt `roles.append(person["role"])` de rol toe aan `roles`. Vervang de `...` door een voorwaarde: de lijst met systemen van `person` is niet leeg.

        De check roept eerst `in_scope(C.STAFF)` aan, en dat moet `["owner", "seller", "driver"]` geven. Daarna `in_scope(C.SHOP)`, en dat moet `["manager"]` geven. Daarna volgen meer gevallen, onder andere met de mensen van buiten en met een lege lijst.
        """),
        L.task("Laat de voorwaarde kloppen voor iemand met minstens één AI-systeem."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_scope():
    box_in_scope = L.code_box("in_scope", lines=7)
    box_in_scope
    return (box_in_scope,)


@app.cell(hide_code=True)
def check_in_scope(box_in_scope):
    result_in_scope = L.check("in_scope", box_in_scope.value)
    result_in_scope
    return (result_in_scope,)


@app.cell(hide_code=True)
def hints_in_scope():
    L.hints(
        "in_scope",
        [
            "`person[\"systems\"]` is de lijst met AI-systemen van één persoon, en `len(person[\"systems\"])` het aantal systemen in deze lijst. Welk teken zegt dat het ene getal groter is dan het andere?",
            "Controleer met de hand met `in_scope(C.SHOP)`: de manager gebruikt ChatPal, dus 1 systeem, en de trainee gebruikt geen enkel systeem. De check verwacht dus `[\"manager\"]`.",
            "`        if len(person[\"systems\"]) ___ 0:`",
        ],
        why="`len(person[\"systems\"]) > 0` klopt voor iedereen met een AI-systeem, personeel of niet. De check laat eerst de mensen van de bakkerij en de winkel zien, allemaal personeel, en daar geeft een voorwaarde met ook `person[\"kind\"] == \"staff\"` hetzelfde; alleen telt de plicht ook de mensen van buiten met werk voor de organisatie: `in_scope(C.PEOPLE)` moet ook de boekhouder en IT support geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_duty_on():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke tekst geldt op een dag?

        `duty_on(day)` geeft het kernwoord van artikel 4 op een bepaalde dag: `"none"` voor 2 februari 2025, `"ensure"` zolang de eerste tekst gold, en `"support"` zodra de Digital Omnibus in werking was getreden. `day` is een dag als één getal, zoals `20260727`. De eerste `if` geeft al `"none"` voor een dag voor 2 februari 2025. Vervang de `...` door een voorwaarde: `day` ligt voor 27 juli 2026, de dag waarop de Omnibus in werking trad.

        De check roept eerst `duty_on(20250601)` aan, en dat moet `"ensure"` geven. Daarna `duty_on(20261201)`, en dat moet `"support"` geven. Daarna volgen meer gevallen, onder andere met de dag van de Omnibus zelf en met de dagen eromheen.
        """),
        L.task("Laat de voorwaarde kloppen voor een dag voor de Omnibus."),
    ])
    return


@app.cell(hide_code=True)
def exercise_duty_on():
    box_duty_on = L.code_box("duty_on", lines=7)
    box_duty_on
    return (box_duty_on,)


@app.cell(hide_code=True)
def check_duty_on(box_duty_on):
    result_duty_on = L.check("duty_on", box_duty_on.value)
    result_duty_on
    return (result_duty_on,)


@app.cell(hide_code=True)
def hints_duty_on():
    L.hints(
        "duty_on",
        [
            "`day` is de gevraagde dag, als één getal, en `20260727` is 27 juli 2026, de dag waarop de Omnibus in werking trad. Welk teken zegt dat het ene getal kleiner is dan het andere?",
            "Controleer met de hand met `duty_on(20250601)`: 1 juni 2025 ligt niet voor 2 februari 2025, dus laat de eerste `if` de dag door. 20250601 is kleiner dan 20260727, dus verwacht de check `\"ensure\"`.",
            "`    if day ___ 20260727:`",
        ],
        why="`day < 20260727` klopt voor elke dag voor de Omnibus, en niet op de dag zelf. De check laat eerst dagen ver van 27 juli 2026 zien, en daar geeft `<=` hetzelfde; alleen geldt op de dag waarop de Omnibus in werking trad al de nieuwe tekst: `duty_on(20260727)` moet `\"support\"` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    In de vragen en antwoorden over artikel 4 behandelt de Commissie een vraag van veel organisaties: heeft elk personeelslid met een AI-systeem een certificaat nodig als bewijs van AI-geletterdheid, bijvoorbeeld na een cursus?
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat antwoordt de Commissie?",
        options={
            "test": "Ja, na een jaarlijkse toets voor elke persoon",
            "right": "Nee, een certificaat is niet nodig; een organisatie kan zelf bijhouden welke trainingen er waren",
            "approved": "Ja, een certificaat van een cursus met goedkeuring van de Commissie, met minstens 16 uur voor elk personeelslid",
            "gone": "Nee, want de Omnibus haalde artikel 4 uit de AI Act",
        },
        correct="right",
        why={
            "right": "Goed: volgens de Commissie is een certificaat niet nodig. Een organisatie kan intern bijhouden welke trainingen er waren, en het artikel vraagt geen uren en geen toets. Bij welke van je drie functies kan zo'n overzicht helpen?",
            "test": "Artikel 4 verplicht niet om de AI-kennis van het personeel te meten. Wat kan een organisatie in plaats daarvan bijhouden?",
            "approved": "De AI Act noemt geen cursus, geen uren en geen certificaat. Wat kan een organisatie in plaats daarvan bijhouden?",
            "gone": "De Omnibus verzachtte de tekst van artikel 4; de plicht bestaat nog. Wat zegt de Commissie over een certificaat?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) bracht een organisatie de AI-tools in kaart; hier moeten de mensen met deze tools er genoeg van weten. In [De AI Act: van voorstel tot tijdlijn](/course/open/law-ai-act-origins?lang=nl) hoorde artikel 4 bij de eerste regels om te gelden. Volgens je `missing` laten de vier verzonnen plannen samen 5 stappen weg: alleen de kliniek dekt elke stap, en de garage mist er drie. Volgens je `in_scope` tellen 5 van de 8 mensen van de bakkerij mee, met de boekhouder en IT support erbij, ook al zijn deze twee geen personeel. Volgens je `duty_on` was het kernwoord `"ensure"` gedurende 540 dagen, van 2 februari 2025 tot en met 26 juli 2026, en `"support"` vanaf 27 juli 2026, zes dagen voordat het toezicht begon. Hierna volgt op de route van dit domein *Een programma voor AI-geletterdheid opzetten*: hoe je elke rol geeft wat de rol nodig heeft.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_duty_on, result_in_scope, result_missing):
    L.wrap_up(result_missing, result_in_scope, result_duty_on, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
