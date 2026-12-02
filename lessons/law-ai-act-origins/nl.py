# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ai-act-origins. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ai-act-origins", "nl")
    C = L.checks   # applies, postponed en next_part, de dagen van de zes delen in 2024 en nu, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_down():
    quick_down = L.choice(
        "quick-down",
        question="Bij responsieve regulering staat een toezichthouder bij de waarschuwingsbrief, en het bedrijf begint mee te werken. Wat doet de toezichthouder nu?",
        options={
            "up": "De toezichthouder gaat een trede omhoog, naar een bestuurlijke boete",
            "right": "De toezichthouder gaat een trede omlaag, terug naar overtuigen",
            "stay": "De toezichthouder blijft bij de waarschuwingsbrief",
            "top": "De toezichthouder gaat meteen naar de top, want een bedrijf dat één keer een regel overtrad heeft laten zien dat overtuigen bij dit bedrijf niet werkt",
        },
        correct="right",
        why={
            "right": "Goed: de piramide is streng maar vergevingsgezind, dus gaat de toezichthouder omlaag zodra het bedrijf meewerkt. Ook een wet kan in stappen bewegen: welke delen van de AI Act gelden vanaf welke dag?",
            "up": "Een toezichthouder gaat alleen omhoog zolang een bedrijf de regel blijft overtreden. Wat doet de toezichthouder als het bedrijf meewerkt? Zie [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl).",
            "stay": "Stilstaan levert een bedrijf dat meewerkt niets op. Welke kant beweegt de piramide dan op? Zie [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl).",
            "top": "Dan is de piramide wel streng, maar niet vergevingsgezind. Waar gaat een toezichthouder heen als een bedrijf meewerkt? Zie [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl).",
        },
    )
    quick_down
    return (quick_down,)


@app.cell(hide_code=True)
def quick_check_capture():
    quick_capture = L.choice(
        "quick-capture",
        question="Wat is regulatory capture?",
        options={
            "bribe": "Een toezichthouder die steekpenningen aanneemt",
            "right": "Een toezichthouder die de bedrijven gaat dienen waarop de toezichthouder toezicht moet houden",
            "fine": "Een bedrijf dat een boete krijgt",
            "market": "Een private toezichthouder met een vergunning en controles van de overheid, waar bedrijven de eigen controles kopen en naar een andere toezichthouder mogen overstappen",
        },
        correct="right",
        why={
            "right": "Goed: capture vraagt geen steekpenningen, want een toezichthouder kan gaan geven om wat de bedrijven belangrijk vinden. Een toezichthouder kan alleen een regel handhaven als de regel al geldt; vanaf welke dag geldt elke regel van de AI Act?",
            "bribe": "Steekpenningen kunnen meespelen, maar capture kan zonder: lobbyen kan een toezichthouder om andere dingen laten geven. Wie gaat de toezichthouder dienen? Zie [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl).",
            "fine": "Een boete is een trede van de piramide, geen capture. Voor wie werkt een toezichthouder met regulatory capture? Zie [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl).",
            "market": "Dat beschrijft regulatory markets, een voorstel dat zelf moet oppassen voor capture. Wat is capture zelf? Zie [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl).",
        },
    )
    quick_capture
    return (quick_capture,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een wet over AI komt er niet op één dag. De AI Act deed jaren over de weg van een eerste strategie naar een tekst in het Publicatieblad, en ook toen gingen de regels niet allemaal tegelijk gelden: sommige een half jaar later, andere jaren later, en in 2026 verschoof een nieuwe wet een paar dagen opnieuw. Een bedrijf dat AI bouwt of gebruikt moet weten welke regels er vandaag gelden, en welke er nog komen; een toezichthouder kan een regel pas handhaven vanaf de dag dat de regel geldt. In deze les volg je hoe de wet tot stand kwam, en schrijf je functies die zeggen welke delen op een dag gelden, welke delen een latere tekst heeft uitgesteld, en welk deel er daarna komt.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een school die nieuwe regels voor telefoons krijgt. De regels worden in juni bekendgemaakt: vanaf september geen telefoons tijdens de lessen, vanaf januari ook niet in de pauzes. In de herfst stelt de school de tweede regel uit tot april, omdat de kluisjes nog niet klaar zijn. Een leerling kijkt naar de dag van elke regel, en naar de nieuwste versie van de regels, om te weten wat er op een bepaalde dag geldt.
    """)
    return


@app.cell(hide_code=True)
def predict_years():
    guess_years = L.guess(
        "years",
        question="De Europese Commissie stelde de AI Act voor op 21 april 2021. Hoe lang duurde het tot elk deel ervan gold? Antwoord voordat je verder leest.",
        options={
            "three": "Ongeveer drie jaar, tot de wet in 2024 werd gepubliceerd",
            "four": "Ongeveer vier jaar, tot 2025",
            "right": "Meer dan zeven jaar, tot 2 augustus 2028",
            "never": "De wet gaat nooit helemaal gelden, want de Digital Omnibus stelde alle regels uit zonder nieuwe datum, en geen bedrijf weet wanneer",
        },
        reveal="**Meer dan zeven jaar.** Het voorstel is gedateerd op 21 april 2021. De verordening verscheen op 12 juli 2024 in het Publicatieblad en trad op 1 augustus 2024 in werking, en pas daarna gaan de delen in stappen gelden. Na de wijzigingen van 2026 gelden de laatste regels, voor systemen met hoog risico in producten, vanaf 2 augustus 2028: 2660 dagen na het voorstel. In Oefening 1 schrijf je de functie die zegt welke delen op een dag gelden.",
    )
    guess_years
    return (guess_years,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een strategie en richtlijnen.** Op 25 april 2018 publiceerde de Europese Commissie de mededeling "Artificial Intelligence for Europe". De mededeling zette een Europees initiatief over AI op, met drie doelen: de technologische en industriële kracht van de EU versterken en het gebruik van AI in de hele economie vergroten, de samenleving voorbereiden op de sociaaleconomische veranderingen die AI brengt, en zorgen voor een passend ethisch en juridisch kader, gebaseerd op de waarden van de Unie. De mededeling kondigde ethische richtlijnen voor AI aan. Een groep deskundigen schreef de richtlijnen: de High-Level Expert Group on AI. In december 2018 verscheen een concept, met meer dan 500 reacties; op 8 april 2019 presenteerde de groep de Ethics Guidelines for Trustworthy AI. Betrouwbare AI moet volgens de richtlijnen wettig zijn, met respect voor alle geldende wetten en regels, ethisch, met respect voor ethische beginselen en waarden, en robuust. De richtlijnen noemen zeven kernvereisten waaraan AI-systemen moeten voldoen om betrouwbaar te heten, waaronder menselijke regie en toezicht, transparantie en verantwoording. Richtlijnen binden niemand. Op 19 februari 2020 volgde de Commissie met een witboek over AI, een stap naar regels die wel binden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een voorstel en een wet.** Op 21 april 2021 stelde de Commissie de Artificial Intelligence Act voor, en het voorstel noemt de eigen plek na het witboek: het voorstel wil het tweede doel uitvoeren, een ecosysteem van vertrouwen, met een juridisch kader voor betrouwbare AI. De rechtsgrondslag is volgens het voorstel in de eerste plaats artikel 114 van het Verdrag betreffende de werking van de Europese Unie (VWEU), het artikel over de interne markt, zodat in elk EU-land dezelfde regels gelden; voor sommige specifieke regels steunt het voorstel ook op artikel 16 van het VWEU, het artikel over persoonsgegevens. En het voorstel volgt een aanpak op basis van risico, en legt alleen lasten op als een AI-systeem waarschijnlijk hoge risico's met zich meebrengt. In de drie jaar daarna onderhandelden het Europees Parlement en de Raad van de EU over de tekst. Het resultaat was Verordening (EU) 2024/1689 van 13 juni 2024, gepubliceerd op 12 juli 2024 in het Publicatieblad, en artikel 113 zegt dat de verordening in werking treedt op de twintigste dag na de publicatie in het Publicatieblad van de Europese Unie. Deze dag was 1 augustus 2024.
        """),
        mo.md(r"""
        **In werking, maar nog niet van toepassing.** Met de inwerkingtreding hoort de verordening bij het EU-recht; de regels gaan later gelden, deel voor deel. Artikel 113 gaat verder: de verordening geldt vanaf 2 augustus 2026. Daarna volgen de uitzonderingen. Hoofdstuk I en II, met de algemene bepalingen en de verboden praktijken, gelden vanaf 2 februari 2025, en een reeks andere hoofdstukken, waaronder de regels voor AI-modellen voor algemene doeleinden, het bestuur en de sancties, vanaf 2 augustus 2025. In de tekst van 2024 volgden de regels voor systemen met hoog risico uit bijlage III, zoals AI voor sollicitaties of voor kredieten, de algemene dag: 2 augustus 2026. Een jaar later kwamen de regels voor systemen met hoog risico in producten onder andere EU-wetten, uit bijlage I: artikel 6, lid 1, en de bijbehorende verplichtingen gingen pas vanaf 2 augustus 2027 gelden. In de course bevat `C.PARTS_2024` deze dagen voor zes delen, gegroepeerd en benoemd door de course, en in Oefening 1 geeft `applies(parts, date)` de delen die op een dag gelden.
        """),
        mo.md(r"""
        **De Digital Omnibus.** Op 19 november 2025 publiceerde de Commissie een voorstel voor een Digital Omnibus over AI. De **Digital Omnibus** is de naam van een pakket voorstellen van de Europese Commissie (november 2025) om de Europese digitale regels te vereenvoudigen; het stelt sommige termijnen van de AI Act uit en verandert delen van de AVG, bijvoorbeeld over persoonsgegevens gebruiken om AI te trainen. Voor het deel over AI volgden de stappen binnen maanden: het plenaire Parlement keurde het akkoord goed op 16 juni 2026, de verordening is gedateerd op 8 juli 2026, en de verordening trad op 27 juli 2026 in werking, drie dagen na de publicatie. De verordening verschoof de regels voor systemen met hoog risico naar 2 december 2027 voor losstaande AI-systemen met hoog risico, en naar 2 augustus 2028 voor AI-systemen met hoog risico in producten. Ook gelden de artikelen 102 tot en met 110 nu vanaf 27 juli 2026, zes dagen eerder dan de oude dag; deze artikelen wijzigen andere EU-wetten. In de course bevat `C.PARTS` de dagen na deze wijzigingen. In Oefening 2 geeft `postponed(before, after)` de delen waarvan de dag later is komen te liggen, en in Oefening 3 geeft `next_part(parts, date)` het deel dat na een dag het eerst gaat gelden.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **Digital Omnibus** | DIDZJ-ie-tul OM-nie-bus | een pakket voorstellen van de Europese Commissie (november 2025) om de Europese digitale regels te vereenvoudigen; het stelt sommige termijnen van de AI Act uit en verandert delen van de AVG, bijvoorbeeld over persoonsgegevens gebruiken om AI te trainen | `C.PARTS` |
        """),
        L.watch_out("Omnibus is Latijn voor \"voor allen\": een omnibuswet verandert veel regels in één tekst. De naam zegt niets over wat de wet verandert; de Digital Omnibus over AI verandert de AI Act en twee andere verordeningen."),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 2 december 2026 bij stonden, met de AI Act zoals de AI Act op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. De zes delen en de namen van de delen zijn een indeling van de course, en een echt deel kan uitzonderingen met een eigen dag bevatten: de plicht om inhoud gemaakt door AI te markeren, een van de transparantieregels, werd uitgesteld tot 2 december 2026."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit welke regels van een wet op een dag gelden:

    1. Zoek de dag waarop de wet in werking trad, en het artikel dat zegt vanaf wanneer de wet geldt.
    2. Zet de delen met een eigen dag op een rij, en de algemene dag voor de rest.
    3. Vergelijk elke dag met de dag waar je naar vraagt: een deel geldt vanaf de eigen dag, deze dag meegeteld.
    4. Zoek naar latere teksten die een dag verschoven, en lees de nieuwste geconsolideerde versie.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.PARTS_2024` bevat voor elk van zes delen van de AI Act de dag vanaf wanneer het deel geldt in de tekst van 2024, en `C.PARTS` de dagen na de wijzigingen van 2026. Een dag is een heel getal: eerst het jaar, dan de maand en de dag met elk twee cijfers, zodat 2 februari 2025 `20250202` is. De namen van de delen zijn Engels, net als in de code: `prohibited practices` (verboden praktijken), `general-purpose AI` (AI voor algemene doeleinden), `changes to other laws` (wijzigingen van andere wetten), `transparency` (transparantie), `high-risk, Annex III` (hoog risico, bijlage III) en `high-risk, Annex I` (hoog risico, bijlage I). Voer de cel uit.
    """)
    return


@app.cell
def example_parts():
    print(C.PARTS_2024)
    print(C.PARTS)
    print(20250202 < 20260802)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Eerst komt het jaar, daarna de maand en de dag, en zo is een latere dag altijd een groter getal: `20250202 < 20260802` geeft `True`, en twee dagen vergelijken is twee getallen vergelijken. Op 2 februari 2025 gelden de verboden praktijken, want de dag van deze regels is niet later dan deze dag. De regels voor systemen met hoog risico uit bijlage III schoven van `20260802` in `C.PARTS_2024` naar `20271202` in `C.PARTS`, 16 maanden later. In Oefening 1 zoek je welke delen op een dag gelden, in Oefening 2 welke delen zijn uitgesteld, en in Oefening 3 welk deel er daarna komt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_applies():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke delen gelden

        `applies(parts, date)` geeft als een lijst met namen welke delen van de AI Act op de dag `date` gelden. `parts` is een dictionary met de naam van elk deel als key en de dag vanaf wanneer het deel geldt als value, zoals `C.PARTS`, en `date` is een dag in dezelfde vorm. De loop gaat door de delen met `for name in parts:`, `parts[name]` is de dag vanaf wanneer deel `name` geldt, en `found.append(name)` voegt het deel toe aan de lijst `found`. Een deel geldt vanaf de eigen dag, deze dag meegeteld. Vervang de `...` door de voorwaarde voor een deel dat op `date` geldt.

        De check roept `applies({"bans": 20250202, "high-risk": 20260802}, 20250601)` aan, en dat moet `["bans"]` geven. Daarna `applies({"bans": 20250202, "high-risk": 20260802}, 20240101)`, dat `[]` moet geven, en `applies({"codes": 20250502, "bans": 20250202, "high-risk": 20260802}, 20270101)`, dat `["codes", "bans", "high-risk"]` moet geven. Daarna meer gevallen, met de delen van de AI Act en de dagen waarop een deel begint erbij.
        """),
        L.task("Geef elk deel waarvan de dag niet later is dan `date`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_applies():
    box_applies = L.code_box("applies", lines=7)
    box_applies
    return (box_applies,)


@app.cell(hide_code=True)
def check_applies(box_applies):
    result_applies = L.check("applies", box_applies.value)
    result_applies
    return (result_applies,)


@app.cell(hide_code=True)
def hints_applies():
    L.hints(
        "applies",
        [
            "`parts[name]` is de dag vanaf wanneer het deel `name` geldt, en `date` is de dag waar je naar vraagt; allebei zijn het hele getallen, en een latere dag is een groter getal. Welke vergelijking van de twee zegt dat het deel op `date` begonnen is?",
            "Controleer met de hand met `applies({\"bans\": 20250202, \"high-risk\": 20260802}, 20250202)`: de `bans` beginnen op 20250202, de dag zelf, en gelden dus; de regels voor `high-risk` beginnen later. De check verwacht dus `[\"bans\"]`.",
            "`        if ___[___] <= ___:`",
        ],
        why="`parts[name] <= date` neemt een deel vanaf de eigen dag, deze dag meegeteld. De check laat eerst gevallen zien waarin geen deel begint op de dag waar de check naar vraagt, zodat `<` in plaats van `<=` alleen pas bij de andere gevallen fout gaat, zoals bij de verboden praktijken op 2 februari 2025.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_postponed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat de Digital Omnibus uitstelde

        `postponed(before, after)` geeft als een lijst met namen de delen waarvan een latere tekst de dag naar een latere dag verschoof. `before` bevat de dag van elk deel in de oude tekst, zoals `C.PARTS_2024`, en `after` de dag van elk deel in de nieuwe tekst, zoals `C.PARTS`, met dezelfde delen als keys. De loop gaat door de delen met `for name in before:`, `before[name]` is de oude dag van deel `name` en `after[name]` de nieuwe dag, en `moved.append(name)` voegt het deel toe aan de lijst `moved`. Een deel is alleen uitgesteld als de nieuwe dag later komt; een deel waarvan de dag gelijk blijft of eerder komt is niet uitgesteld. Vervang de `...` door de voorwaarde voor een deel dat is uitgesteld.

        De check roept `postponed({"bans": 20250202, "high-risk": 20260802}, {"bans": 20250202, "high-risk": 20271202})` aan, en dat moet `["high-risk"]` geven. Daarna `postponed({"bans": 20250202, "codes": 20250502}, {"bans": 20250202, "codes": 20250502})`, dat `[]` moet geven, en `postponed({"codes": 20250502, "high-risk": 20260802, "products": 20270802}, {"codes": 20250502, "high-risk": 20271202, "products": 20280802})`, dat `["high-risk", "products"]` moet geven. Daarna meer gevallen, met de delen van de AI Act voor en na de Digital Omnibus erbij.
        """),
        L.task("Geef elk deel waarvan de nieuwe dag later is dan de oude dag."),
    ])
    return


@app.cell(hide_code=True)
def exercise_postponed():
    box_postponed = L.code_box("postponed", lines=7)
    box_postponed
    return (box_postponed,)


@app.cell(hide_code=True)
def check_postponed(box_postponed):
    result_postponed = L.check("postponed", box_postponed.value)
    result_postponed
    return (result_postponed,)


@app.cell(hide_code=True)
def hints_postponed():
    L.hints(
        "postponed",
        [
            "`before[name]` is de dag van het deel `name` in de oude tekst, en `after[name]` de dag in de nieuwe tekst. Welke vergelijking van de twee zegt dat het deel nu later begint?",
            "Controleer met de hand met `postponed({\"rules\": 20260802}, {\"rules\": 20260727})`: de nieuwe dag, 20260727, is kleiner dan de oude, 20260802, dus begint het deel eerder, niet later. De check verwacht dus `[]`.",
            "`        if ___[___] > ___[___]:`",
        ],
        why="`after[name] > before[name]` neemt een deel alleen als de nieuwe dag later komt. De check laat eerst gevallen zien waarin geen dag naar voren schuift, zodat `!=` in plaats van `>` alleen pas bij de andere gevallen fout gaat, zoals bij de wijzigingen van andere wetten: de Digital Omnibus schoof deze wijzigingen zes dagen naar voren.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_next_part():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wat er daarna komt

        `next_part(parts, date)` geeft het deel van de AI Act dat na de dag `date` het eerst gaat gelden, of `None` als elk deel al geldt. `parts` is een dictionary met delen en de dagen van de delen, zoals `C.PARTS`. `best` is het beste deel tot nu toe, en `soonest` de dag van dat deel; `soonest` begint bij `99999999`, een dag later dan elke echte dag, zodat het eerste deel na `date` altijd beter is. De loop gaat door de delen met `for name in parts:`, en als deel `name` beter is, houden `best = name` en `soonest = parts[name]` het deel vast. Een deel is beter als de dag van het deel na `date` komt, niet op `date` zelf, en eerder dan `soonest`. Vervang de `...` door deze voorwaarde.

        De check roept `next_part({"bans": 20250202, "high-risk": 20260802}, 20250601)` aan, en dat moet `"high-risk"` geven. Daarna `next_part({"high-risk": 20260802, "bans": 20250202, "codes": 20250502}, 20240101)`, dat `"bans"` moet geven, en `next_part({"bans": 20250202, "high-risk": 20260802}, 20270101)`, dat `None` moet geven. Daarna meer gevallen, met de delen van de AI Act en de dagen waarop een deel begint erbij.
        """),
        L.task("Houd het deel waarvan de dag na `date` komt en eerder dan elk deel tot nu toe."),
    ])
    return


@app.cell(hide_code=True)
def exercise_next_part():
    box_next_part = L.code_box("next_part", lines=9)
    box_next_part
    return (box_next_part,)


@app.cell(hide_code=True)
def check_next_part(box_next_part):
    result_next_part = L.check("next_part", box_next_part.value)
    result_next_part
    return (result_next_part,)


@app.cell(hide_code=True)
def hints_next_part():
    L.hints(
        "next_part",
        [
            "`parts[name]` is de dag van het deel `name`, `date` de dag waar je naar vraagt, en `soonest` de dag van het beste deel tot nu toe. Welke twee vergelijkingen moeten allebei gelden, verbonden met `and`, voordat een deel de nieuwe `best` wordt?",
            "Controleer met de hand met `next_part({\"bans\": 20250202, \"high-risk\": 20260802}, 20250202)`: de `bans` beginnen op 20250202, de dag zelf, en komen dus niet na deze dag; de regels voor `high-risk` wel. De check verwacht dus `\"high-risk\"`.",
            "`        if ___[___] > ___ and ___[___] < ___:`",
        ],
        why="`parts[name] > date and parts[name] < soonest` houdt het deel met de vroegste dag na `date`. De check laat eerst gevallen zien waarin geen deel begint op de dag waar de check naar vraagt, zodat `>=` in plaats van `>` alleen pas bij de andere gevallen fout gaat, zoals bij 2 augustus 2025, de dag dat de regels voor AI voor algemene doeleinden ingaan.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Eén wet voor de hele EU

    Gebruik de afbeeldingen van je `applies`, `postponed` en `next_part`.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="De Commissie baseerde de AI Act in de eerste plaats op artikel 114 van het VWEU, het artikel over de interne markt. Wat zegt deze keuze over de wet?",
        options={
            "own": "Dat AI een eigen artikel in het verdrag kreeg",
            "rights": "Dat de wet vooral over persoonsgegevens gaat",
            "ethics": "Dat de ethische richtlijnen van de expertgroep woord voor woord bindend werden, voor elk bedrijf in elk EU-land, precies zoals de groep de richtlijnen schreef",
            "right": "Dat de wet in elk EU-land dezelfde regels zet voor AI op de markt",
        },
        correct="right",
        why={
            "right": "Goed: een wet voor de interne markt zet één reeks regels in de plaats van een andere reeks in elk land, zodat een AI-systeem dat aan de wet voldoet in elk EU-land aangeboden mag worden, en elk deel overal op dezelfde dag ingaat. Wie controleert in elk land of bedrijven zich aan de wet houden?",
            "own": "Het verdrag heeft geen artikel voor AI; de Commissie gebruikte een bestaand artikel, over de interne markt. Wat brengen dezelfde regels voor deze markt?",
            "rights": "Artikel 16, over persoonsgegevens, is alleen de basis voor sommige specifieke regels. Welk artikel komt in de eerste plaats, en waar gaat dat artikel over?",
            "ethics": "Richtlijnen binden niemand, en de wet is een eigen tekst, met een aanpak op basis van risico. Wat zet een wet voor de interne markt voor de hele EU?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Handhavingspiramides en ingepalmde toezichthouders](/course/open/law-regulation-theory?lang=nl) zag je hoe een toezichthouder een wet handhaaft; hier zag je hoe de EU-wet over AI tot stand kwam, en vanaf welke dag elk deel gehandhaafd kan worden. Met je `applies` gold er op 1 augustus 2024 nog geen enkel deel, op 2 augustus 2025 twee delen, en vanaf 2 augustus 2028 alle zes. Met je `postponed` stelde de Digital Omnibus de regels voor hoog risico uit bijlage III 16 maanden uit, en de regels uit bijlage I 12 maanden. Met je `next_part` kwamen na 2 augustus 2025 eerst de wijzigingen van andere wetten, op 27 juli 2026. In *Wat de AI Act omvat: definitie, reikwijdte en uitzonderingen* kijk je wat volgens de wet een AI-systeem is, en waar de wet niet geldt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_applies, result_next_part, result_postponed):
    L.wrap_up(result_applies, result_postponed, result_next_part, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
