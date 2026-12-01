# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-ce-marking. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-ce-marking", "nl")
    C = L.checks   # presumed, who_checks en next_step, de eisen, normen, gebieden, stappen en systemen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_when():
    quick_when = L.choice(
        "quick-when",
        question="Eén wet zegt dat een systeem een controle moet doorstaan voordat het systeem verkocht mag worden. Een andere wet zegt dat een bedrijf moet betalen voor de schade die het systeem van het bedrijf veroorzaakt. Welke van de twee werkt ex ante?",
        options={
            "after": "De plicht om de schade te betalen",
            "right": "De controle voordat het systeem verkocht mag worden",
            "both": "Allebei, want elk van de twee schrikt af",
            "neither": "Geen van de twee, want alleen een verbod op een hele soort gebruik telt als regel vooraf",
        },
        correct="right",
        why={
            "right": "Goed: de controle werkt voordat er schade is, de plicht om te betalen pas daarna. Wie hoort zo'n controle uit te voeren?",
            "after": "De plicht om te betalen werkt nadat de schade er is, dus achteraf. Welke van de twee werkt vooraf? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
            "both": "Allebei kunnen afschrikken, en toch werkt slechts één van de twee voordat er schade is. Welke? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
            "neither": "Een verbod is één soort regel vooraf, en een controle voordat een product op de markt komt is een andere. Welke van de twee uit de vraag werkt vooraf? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
        },
    )
    quick_when
    return (quick_when,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="Een toepassing van AI heeft twee schades: één met kans 0,1 en ernst 20, en één met kans 0,01 en ernst 50. Wat is de verwachte schade?",
        options={
            "right": "2,5: 0,1 × 20 plus 0,01 × 50",
            "seventy": "70: 20 plus 50",
            "chances": "0,11: 0,1 plus 0,01",
            "matrix": "Niet uit te rekenen zonder een risicomatrix die de toepassing in een vak zet",
        },
        correct="right",
        why={
            "right": "Goed: 0,1 × 20 = 2 en 0,01 × 50 = 0,5, samen 2,5. Zou zo'n toepassing controles nodig hebben voordat de toepassing op de markt komt?",
            "seventy": "70 telt de ernst van de twee schades op en laat weg hoe waarschijnlijk elke schade is. Wat is elke ernst keer de kans, opgeteld? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
            "chances": "0,11 telt de kansen op en laat weg hoe ernstig elke schade is. Wat is elke ernst keer de kans, opgeteld? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
            "matrix": "Een risicomatrix sorteert risico's alleen in grove vakken, en de verwachte schade is een som die je kunt uitrekenen. Wat is elke ernst keer de kans? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Voordat een AI-systeem met een hoog risico in de EU verkocht mag worden, moet iemand controleren of het systeem aan de eisen van de AI Act voldoet, en moet het systeem twee letters dragen: CE. Het hangt van drie dingen af hoeveel de regels voor systemen met een hoog risico mensen in de praktijk beschermen: wie de controle doet, waarop de controle rust, en wat de twee letters beloven. De AI Act volgt hier de route van de Europese productwetgeving, dezelfde route als bij speelgoed en medische hulpmiddelen: bijlage I van de wet noemt de Europese wetten over allebei. Met kennis van de route kun je lezen wat een CE-markering op een AI-systeem zegt, en wat niet.

    **Een voorbeeld uit het dagelijks leven.** Stel dat een regel zegt dat een plank 30 kilo moet kunnen dragen. De regel zegt wat, niet hoe. Een norm kan dan zeggen hoe: welk hout, hoe dik, hoeveel schroeven. Een timmerman die de norm volgt, hoeft de 30 kilo niet vanaf nul te bewijzen; een timmerman die de plank anders bouwt, moet laten zien dat de plank houdt. Europese productwetgeving werkt zo, en de AI Act ook, bij systemen met een hoog risico.
    """)
    return


@app.cell(hide_code=True)
def predict_bodies():
    guess_bodies = L.guess(
        "bodies",
        question="De AI Act noemt acht gebieden met toepassingen met een hoog risico, zoals onderwijs, werving en politiewerk. In hoeveel van de acht moet een organisatie van buiten een systeem controleren voordat het systeem op de markt komt, in elk geval soms? Antwoord voordat je verder leest.",
        options={
            "all": "Alle acht",
            "half": "Ongeveer de helft",
            "right": "Slechts één van de acht",
            "none": "Geen enkele, want de AI Act laat alle controles over aan de rechter, nadat er schade is",
        },
        reveal="**Slechts één: biometrie.** Bij toepassingen in biometrie controleert een organisatie van buiten het systeem, tenzij de aanbieder geharmoniseerde normen volledig volgde. Bij de zeven andere gebieden volgen aanbieders volgens artikel 43 de procedure van interne controle, zonder aangemelde instantie. De aanbieder controleert dan het eigen systeem. In Oefening 2 schrijf je deze regel.",
    )
    guess_bodies
    return (guess_bodies,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Eén vaste opzet voor producten.** Europese wetten voor producten volgen één vaste opzet. Volgens de Europese Commissie is het nieuwe wetgevingskader in 2008 aangenomen om de interne markt voor goederen te verbeteren, en maakt het kader ook duidelijk hoe de CE-markering gebruikt wordt, met een gereedschapskist van maatregelen voor productwetgeving. Besluit 768/2008, een van de besluiten van het kader, is in feite een model voor toekomstige productwetgeving. Het **New Legislative Framework** is de vaste aanpak van de EU voor wetten over productveiligheid; de wet stelt essentiële eisen, geharmoniseerde normen vullen de details in, producten worden gecontroleerd in een conformiteitsbeoordeling en krijgen daarna een CE-markering. De officiële Nederlandse naam is nieuw wetgevingskader; in de praktijk is de Engelse naam gangbaar. De wet zegt wat een product moet bereiken, niet hoe. Bij AI-systemen met een hoog risico staan de essentiële eisen in de artikelen 9 tot en met 15 van de AI Act. In de korte namen van de course: risico's (een systeem om de risico's te beheren), data, documentatie (de technische documentatie), logs (het bijhouden van gegevens), informatie (voor wie het systeem op het werk gebruikt), toezicht (door mensen) en robuustheid (met juistheid en cyberbeveiliging).
        """),
        mo.md(r"""
        **Normen voor het hoe.** Een **geharmoniseerde norm** is een Europese norm die op verzoek van de Europese Commissie is geschreven; van een product dat de norm volgt, wordt aangenomen dat het aan de bijbehorende wettelijke eisen voldoet. Bij de AI Act schrijven de Europese normalisatie-instellingen CEN en CENELEC deze normen, in een gezamenlijke commissie voor AI, JTC 21. Volgens de Commissie ontstaat zo'n norm na een verzoek van de Europese Commissie, en moet de verwijzing naar de norm gepubliceerd worden in het Publicatieblad van de Europese Unie. Artikel 40, lid 1, van de AI Act zegt dat van een systeem met een hoog risico dat aan zulke normen voldoet, met een verwijzing in het Publicatieblad, wordt aangenomen dat het systeem aan de eisen van afdeling 2 voldoet, voor zover de normen de eisen dekken. Het vermoeden geldt dus per eis, en alleen via een norm met een vermelding in het Publicatieblad. Een norm volgen blijft een keuze: volgens de Commissie blijft het gebruik van de normen vrijwillig. Bouwt een aanbieder een systeem op een andere manier, dan moet de aanbieder zelf laten zien dat het systeem aan de eis voldoet. In Oefening 1 zegt `presumed(requirement, standards)` of er bij een eis een vermoeden van conformiteit geldt, via de normen die een aanbieder volgde.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wie controleert.** Een **conformiteitsbeoordeling** is de controle, voordat een AI-systeem met een hoog risico op de markt komt, of het aan alle eisen van de AI Act voldoet; bij de meeste systemen doet de aanbieder dat zelf, bij sommige een aangemelde instantie. Artikel 3, punt 20, noemt het de procedure waarmee wordt aangetoond of aan de eisen van hoofdstuk III, afdeling 2, voor een AI-systeem met een hoog risico is voldaan. Een **aangemelde instantie** is een onafhankelijke organisatie die als derde partij conformiteitsbeoordelingen uitvoert; een lidstaat heeft de organisatie erkend en bij de Europese Commissie aangemeld. Zo'n instantie test, certificeert en inspecteert (artikel 3, punt 21). Artikel 43 zegt wie controleert. Bij toepassingen in biometrie mag een aanbieder die geharmoniseerde normen volledig volgde kiezen tussen interne controle, door de aanbieder zelf, en een controle met een aangemelde instantie; volgde de aanbieder de normen slechts voor een deel, of waren er geen, dan is de aangemelde instantie verplicht. Aanbieders volgen interne controle, zonder aangemelde instantie, bij de zeven andere gebieden op de lijst van de AI Act, zoals onderwijs, werving en krediet. Bij interne controle gaat de aanbieder na of het systeem voor kwaliteitsbeheer aan de eisen van artikel 17 voldoet, en onderzoekt de aanbieder de technische documentatie (bijlage VI). Gaat het om AI in een product met een eigen Europese wet, zoals speelgoed of een medisch hulpmiddel, dan volgt de aanbieder de controle uit de wet van dat product (artikel 43, lid 3). Verandert een systeem na de beoordeling op een manier die de aanbieder niet vooraf plande, dan is een nieuwe beoordeling nodig (artikel 43, lid 4). In Oefening 2 geeft `who_checks(area, standards_in_full)` wie de controle moet doen in een gebied.
        """),
        mo.md(r"""
        **Eerst een verklaring, dan de letters.** Voordat het systeem op de markt komt, vraagt artikel 16 de aanbieder om het systeem de juiste conformiteitsbeoordeling te laten ondergaan, een EU-conformiteitsverklaring op te stellen en de CE-markering aan te brengen. Met het opstellen van de verklaring neemt de aanbieder de verantwoordelijkheid voor het voldoen aan de eisen, en de aanbieder bewaart de verklaring 10 jaar voor de nationale autoriteiten (artikel 47). Een **CE-markering** is het CE-logo op een product, waarmee de maker verklaart dat het aan de Europese eisen voldoet; AI-systemen met een hoog risico moeten de markering hebben voordat de systemen in de EU verkocht of gebruikt mogen worden. Artikel 3, punt 24, omschrijft de markering als een markering waarmee een aanbieder aangeeft dat een AI-systeem aan de eisen voldoet. De markering moet zichtbaar, leesbaar en onuitwisbaar zijn, en waar nodig volgt na de markering het identificatienummer van de aangemelde instantie (artikel 48). De twee letters vormen dus een bewering van de aanbieder, met een nummer erachter alleen als er een aangemelde instantie meedeed. De stappen hebben een volgorde: de documentatie, de beoordeling die de documentatie onderzoekt, de verklaring die de verantwoordelijkheid voor de uitkomst neemt, en pas dan de markering. In Oefening 3 geeft `next_step(steps, done)` de stap die een aanbieder als volgende moet zetten.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **New Legislative Framework** | njoe LED-zjies-lee-tiv FREEM-wurk | de vaste aanpak van de EU voor wetten over productveiligheid; de wet stelt essentiële eisen, geharmoniseerde normen vullen de details in, producten worden gecontroleerd in een conformiteitsbeoordeling en krijgen daarna een CE-markering | `C.STEPS` |
        | **geharmoniseerde norm** | ghuh-har-moo-nie-ZEER-duh NORM | een Europese norm die op verzoek van de Europese Commissie is geschreven; van een product dat de norm volgt, wordt aangenomen dat het aan de bijbehorende wettelijke eisen voldoet | `presumed(requirement, standards)` |
        | **conformiteitsbeoordeling** | konfor-mie-TEITS-buh-oor-duh-ling | de controle, voordat een AI-systeem met een hoog risico op de markt komt, of het aan alle eisen van de AI Act voldoet; bij de meeste systemen doet de aanbieder dat zelf, bij sommige een aangemelde instantie | `who_checks(area, standards_in_full)` |
        | **aangemelde instantie** | AAN-ghuh-mel-duh in-STAN-sie | een onafhankelijke organisatie die als derde partij conformiteitsbeoordelingen uitvoert; een lidstaat heeft de organisatie erkend en bij de Europese Commissie aangemeld | `"notified body"` |
        | **CE-markering** | see-EE-mar-KEE-ring | het CE-logo op een product, waarmee de maker verklaart dat het aan de Europese eisen voldoet; AI-systemen met een hoog risico moeten de markering hebben voordat de systemen in de EU verkocht of gebruikt mogen worden | `"CE marking"` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 1 december 2026 bij stonden, met de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. Na de wijzigingen gelden de regels voor systemen met een hoog risico vanaf 2 december 2027 voor de gebieden op de lijst van de AI Act, en vanaf 2 augustus 2028 voor AI in producten zoals speelgoed en medische hulpmiddelen. Zulke wetten veranderen: kijk naar de tekst die geldt op de dag dat je de tekst nodig hebt. De korte namen van de eisen en de gebieden, de drie normen, de stappen en de vier systemen zijn verzonnen door de course, en de stappen laten andere stappen weg, zoals de registratie van een systeem in een Europese database."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te vinden wat een systeem met een hoog risico nodig heeft voordat het systeem op de Europese markt mag:

    1. Zoek de essentiële eisen op: bij een AI-systeem met een hoog risico de artikelen 9 tot en met 15 van de AI Act.
    2. Zoek bij elke eis een geharmoniseerde norm met een verwijzing in het Publicatieblad. Volg de norm, dan geldt bij de eis een vermoeden van conformiteit; toon elke andere eis op een andere manier aan.
    3. Zoek uit wie de conformiteitsbeoordeling moet doen: de aanbieder zelf, een aangemelde instantie, of de controle uit de eigen Europese wet van het product.
    4. Stel de EU-conformiteitsverklaring op, en breng pas dan de CE-markering aan, met het nummer van de aangemelde instantie als er een meedeed.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.STANDARDS` is een lijst van drie verzonnen normen die een aanbieder volgde. Elke norm is een lijst `[name, cited, covers]`: de naam, of de verwijzing in het Publicatieblad staat, en de eisen die de norm dekt. `C.REQUIREMENTS` bevat de korte namen van de course voor de zeven eisen, in het Engels. Voer de cel uit.
    """)
    return


@app.cell
def example_standards():
    for name, cited, covers in C.STANDARDS:
        print(name, cited, covers)
    print(C.REQUIREMENTS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Norm A staat in het Publicatieblad en dekt risico's (`"risks"`), zodat van een systeem dat de norm volgt wordt aangenomen dat het systeem aan de eis over risico's voldoet; B doet hetzelfde bij data en logs. Norm C dekt toezicht (`"oversight"`) en robuustheid (`"robustness"`), alleen staat de verwijzing niet in het Publicatieblad, zodat het volgen van C geen vermoeden geeft. Toezicht en robuustheid moet de aanbieder op een andere manier aantonen, net als documentatie en informatie, waar geen enkele norm over gaat. Zo geldt het vermoeden bij 3 van de 7 eisen. In Oefening 1 schrijf je deze regel, in Oefening 2 zoek je uit wie controleert, en in Oefening 3 vind je de volgende stap op weg naar de CE-markering.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_presumed():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Vermoeden van conformiteit

        `presumed(requirement, standards)` zegt of er bij een eis een vermoeden van conformiteit geldt. `requirement` is een korte naam zoals `"logs"`, en `standards` is een lijst zoals `C.STANDARDS`, met één `[name, cited, covers]` voor elke norm die de aanbieder volgde: `name` is de naam van de norm, `cited` is `True` als de verwijzing in het Publicatieblad staat, en `covers` is de lijst van eisen die de norm dekt. `for name, cited, covers in standards:` loopt de normen langs. `return True` stopt de functie zodra één norm het vermoeden geeft; geeft geen enkele norm het vermoeden, dan eindigt de functie met `return False`. Een norm geeft het vermoeden als de verwijzing in het Publicatieblad staat en de norm de eis dekt; `requirement in covers` is `True` als de eis in de lijst `covers` staat. Vervang de `...` door de voorwaarde.

        De check roept `presumed("logs", [["B", True, ["data", "logs"]]])` aan, en dat moet `True` geven. Daarna `presumed("oversight", [["A", True, ["risks"]]])`, dat `False` moet geven, en `presumed("data", [["A", True, ["risks"]], ["B", True, ["data", "logs"]]])`, dat `True` moet geven. Daarna meer gevallen, met de zeven eisen uit de afbeelding en normen zonder vermelding in het Publicatieblad erbij.
        """),
        L.task("Zeg alleen ja bij een vermelde norm die de eis dekt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_presumed():
    box_presumed = L.code_box("presumed", lines=6)
    box_presumed
    return (box_presumed,)


@app.cell(hide_code=True)
def check_presumed(box_presumed):
    result_presumed = L.check("presumed", box_presumed.value)
    result_presumed
    return (result_presumed,)


@app.cell(hide_code=True)
def hints_presumed():
    L.hints(
        "presumed",
        [
            "`cited` is `True` of `False`, en `requirement in covers` zegt of de norm de eis dekt. Welk woord verbindt twee voorwaarden die allebei moeten gelden?",
            "Controleer met de hand met `presumed(\"oversight\", [[\"C\", False, [\"oversight\", \"robustness\"]]])`: norm C dekt toezicht, alleen staat de verwijzing niet in het Publicatieblad. De check verwacht dus `False`.",
            "`        if ___ and ___ in ___:`",
        ],
        why="`cited and requirement in covers` geldt alleen als allebei gelden, zodat een gedekte eis met een norm zonder vermelding geen vermoeden geeft. De check laat eerst gevallen zien waarin elke norm vermeld is, zodat een functie zonder `cited` pas bij de andere gevallen fout gaat, zoals bij norm C.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_who():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie controleert

        `who_checks(area, standards_in_full)` geeft wie de conformiteitsbeoordeling van een systeem met een hoog risico moet doen. `area` is een van de korte namen van de course voor de acht gebieden, zoals `"biometrics"` (biometrie) of `"education"` (onderwijs), en `standards_in_full` is `True` als de aanbieder geharmoniseerde normen volledig volgde. De functie geeft `"notified body"` (aangemelde instantie) als de voorwaarde geldt, en anders `"provider"` (aanbieder): dan mag de aanbieder het systeem zelf controleren. De course laat de gemeenschappelijke specificaties van de Commissie weg; hier tellen de specificaties net zo als normen. `not` maakt van `True` een `False`, en van `False` een `True`. Vervang de `...` door een voorwaarde: het gebied is biometrie, en de normen zijn niet volledig gevolgd.

        De check roept `who_checks("employment", False)` aan, en dat moet `"provider"` geven. Daarna `who_checks("biometrics", False)`, dat `"notified body"` moet geven, en `who_checks("education", True)`, dat `"provider"` moet geven. Daarna meer gevallen, met alle acht gebieden met en zonder volledig gevolgde normen, en biometrie met volledig gevolgde normen erbij.
        """),
        L.task("Vraag alleen om een aangemelde instantie bij biometrie zonder volledig gevolgde normen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_who():
    box_who = L.code_box("who_checks", lines=5)
    box_who
    return (box_who,)


@app.cell(hide_code=True)
def check_who(box_who):
    result_who = L.check("who_checks", box_who.value)
    result_who
    return (result_who,)


@app.cell(hide_code=True)
def hints_who():
    L.hints(
        "who_checks",
        [
            "`area` is een string, en `standards_in_full` is `True` of `False`. Vergelijk `area` met de string `\"biometrics\"` via `==`, en draai `standards_in_full` om met `not`. Welk woord verbindt de twee?",
            "Controleer met de hand met `who_checks(\"biometrics\", True)`: de aanbieder volgde geharmoniseerde normen volledig, zodat er geen aangemelde instantie nodig is. De check verwacht dus `\"provider\"`.",
            "`    if area == ___ and not ___:`",
        ],
        why="`area == \"biometrics\" and not standards_in_full` vraagt alleen om een aangemelde instantie als allebei gelden. De check laat eerst gevallen zien waarin biometrie alleen zonder volledig gevolgde normen voorkomt, zodat `area == \"biometrics\"` alleen pas bij de andere gevallen fout gaat, zoals bij biometrie met volledig gevolgde normen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_next():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De volgende stap

        `next_step(steps, done)` geeft de stap die een aanbieder als volgende moet zetten. `steps` is een lijst zoals `C.STEPS`, met de stappen op volgorde: `["documentation", "assessment", "declaration", "CE marking"]`, dus documentatie, beoordeling, verklaring en CE-markering. `done` is de lijst van stappen die de aanbieder zette, in de volgorde van zetten. Een stap telt alleen op de eigen plek: de stap op plek `k` van `done` moet de stap op plek `k` van `steps` zijn. `for k in range(len(steps)):` loopt de plekken langs, waarbij `range(len(steps))` telt: 0, 1, 2, enzovoort, tot de laatste plek. `k >= len(done)` geldt als plek `k` van `done` nog leeg is; de voorwaarde staat vooraan, voor `or`, zodat Python alleen naar het element op plek `k` van `done` kijkt als de plek bestaat. De functie geeft `steps[k]`, de eerste stap die ontbreekt of niet op de eigen plek staat, en `"market"` (markt) als elke stap op de eigen plek staat. `!=` betekent "is niet gelijk aan". Vervang de `...` door een voorwaarde: de stap op plek `k` van `done` is niet de stap op plek `k` van `steps`.

        De check roept `next_step(["documentation", "assessment", "declaration", "CE marking"], [])` aan, en dat moet `"documentation"` geven. Daarna `next_step(["documentation", "assessment", "declaration", "CE marking"], ["documentation", "assessment"])`, dat `"declaration"` moet geven, en `next_step(["documentation", "assessment", "declaration", "CE marking"], ["documentation", "assessment", "declaration", "CE marking"])`, dat `"market"` moet geven. Daarna meer gevallen, met de vier systemen uit de afbeelding en stappen in de verkeerde volgorde erbij.
        """),
        L.task("Geef de eerste stap die niet op de eigen plek staat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_next():
    box_next = L.code_box("next_step", lines=6)
    box_next
    return (box_next,)


@app.cell(hide_code=True)
def check_next(box_next):
    result_next = L.check("next_step", box_next.value)
    result_next
    return (result_next,)


@app.cell(hide_code=True)
def hints_next():
    L.hints(
        "next_step",
        [
            "`done[k]` is de stap die op plek `k` gezet is, en `steps[k]` de stap die daar hoort; `k >= len(done)` regelt al een lege plek. Welke vergelijking geldt als de twee stappen verschillen?",
            "Controleer met de hand met `next_step([\"documentation\", \"assessment\", \"declaration\", \"CE marking\"], [\"documentation\", \"assessment\", \"CE marking\", \"declaration\"])`: op plek 0 en 1 staan de goede stappen, maar op plek 2 staat de CE-markering in plaats van de verklaring. De check verwacht dus `\"declaration\"`.",
            "`        if k >= len(done) or ___[k] != ___[k]:`",
        ],
        why="`done[k] != steps[k]` vindt de eerste plek waar de gezette stap verschilt van de stap die daar hoort, zodat een stap die te vroeg kwam niet telt. De check laat eerst gevallen zien waarin de gezette stappen de eerste stappen zijn, op volgorde, zodat `steps[k] not in done` pas bij de andere gevallen fout gaat, zoals bij de leningcontrole: daar kwam de CE-markering eerder dan de verklaring.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_meaning():
    mo.md(r"""
    ### Oefening 4. Wat de twee letters zeggen

    Gebruik wat de artikelen 3, 43 en 48 zeggen.
    """)
    return


@app.cell(hide_code=True)
def choice_meaning_cell():
    choice_meaning = L.choice(
        "meaning",
        question="Een verzonnen tool die cv's sorteert voor werving wordt verkocht met de CE-markering, zonder nummer erachter. Wat vertellen de twee letters je?",
        options={
            "lab": "Een onafhankelijk lab testte de tool",
            "right": "De aanbieder beweert dat de tool aan de eisen voldoet",
            "eu": "De tool is in de EU gemaakt",
            "approved": "De Europese Commissie keurde de tool goed nadat eigen medewerkers de tool hadden getest",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 3, punt 24, is de CE-markering een markering waarmee een aanbieder aangeeft dat een AI-systeem aan de eisen voldoet, en zonder nummer erachter deed er geen aangemelde instantie mee, zoals bij elke tool voor werving. Wie is verantwoordelijk als de bewering niet klopt?",
            "lab": "Zonder nummer na de letters deed er geen aangemelde instantie mee: bij werving controleert de aanbieder het eigen systeem. Van wie is de bewering van de twee letters?",
            "eu": "De CE-markering zegt niets over waar een product gemaakt is: de markering geeft aan dat het product aan de eisen voldoet (artikel 3, punt 24). Wie doet de bewering?",
            "approved": "De Commissie test niet elk systeem: bij werving doet de aanbieder de controle zelf, met interne controle. Van wie is de bewering van de twee letters?",
        },
    )
    choice_meaning
    return (choice_meaning,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl) zag je dat regels kunnen werken voordat er schade is; hier zag je hoe de regels van de AI Act werken voordat een systeem op de markt komt: via normen, een conformiteitsbeoordeling, een verklaring en een markering. Met je `presumed` geldt het vermoeden bij 3 van de 7 eisen via de verzonnen normen, terwijl norm C, zonder vermelding, geen vermoeden geeft. Met je `who_checks` is een aangemelde instantie nodig in 1 van de 16 gevallen: biometrie zonder volledig gevolgde normen. Met je `next_step` mag alleen de uitkeringscontrole op de markt, en moet de leningcontrole de verklaring nog opstellen. In *Te vroeg of te laat: het Collingridge-dilemma en sandboxes* zie je waarom de timing van zulke regels lastig is.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_meaning, result_next, result_presumed, result_who):
    L.wrap_up(result_presumed, result_who, result_next, choice_meaning)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
