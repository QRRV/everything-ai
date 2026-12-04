# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-autonomous-weapons. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-autonomous-weapons", "nl")
    C = L.checks   # loop, tier en passes, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Ghost work: de mensen achter de data](/course/open/soc-ghost-work?lang=nl) en [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_unpaid():
    quick_unpaid = L.choice(
        "quick-unpaid",
        question="Een werker verdient 3,60 dollar in twee betaalde uren, met 20 onbetaalde minuten per betaald uur. Wat geeft `with_unpaid(3.6, 2, 20)`?",
        options={
            "paid": "`1.8`",
            "right": "`1.35`: 3,60 dollar over 160 minuten werk",
            "once": "`1.5429`",
            "less": "`2.7`, want `with_unpaid` haalt de onbetaalde minuten van de betaalde tijd af, en zo tellen twee betaalde uren als 80 minuten werk",
        },
        correct="right",
        why={
            "right": "Goed: twee betaalde uren met elk 20 onbetaalde minuten maken 160 minuten, ongeveer 2,67 uur, en 3,60 dollar gedeeld door 2,67 uur is 1,35 dollar per uur. Wat zou `with_unpaid(3.6, 2, 40)` geven?",
            "paid": "`1.8` is 3,60 dollar over alleen de twee betaalde uren. Telt de onbetaalde tijd als werktijd? Zie [Ghost work: de mensen achter de data](/course/open/soc-ghost-work?lang=nl).",
            "once": "`1.5429` telt de 20 onbetaalde minuten één keer, voor beide uren samen. Horen de minuten bij elk betaald uur? Zie [Ghost work: de mensen achter de data](/course/open/soc-ghost-work?lang=nl).",
            "less": "Onbetaald werk voegt werktijd toe, en haalt geen tijd weg. Wat doet dat met het loon per uur? Zie [Ghost work: de mensen achter de data](/course/open/soc-ghost-work?lang=nl).",
        },
    )
    quick_unpaid
    return (quick_unpaid,)


@app.cell(hide_code=True)
def quick_check_position():
    quick_position = L.choice(
        "quick-position",
        question="Een beslissing moet binnen 5 seconden vallen. Een mens heeft 30 seconden nodig om de beslissing te beoordelen, en 3 seconden om de beslissing op te merken en te stoppen. Wat geeft `position(5, 30, 3)`?",
        options={
            "in": "`\"in\"`",
            "right": "`\"on\"`: te weinig tijd om te beoordelen, genoeg om te stoppen",
            "out": "`\"out\"`",
            "share": "`0.17`, want `position` geeft het deel van de 30 seconden voor het beoordelen dat in de 5 seconden tot de deadline past",
        },
        correct="right",
        why={
            "right": "Goed: 30 seconden om te beoordelen passen niet in 5, en 3 seconden om te stoppen wel. Wat zou `position(2, 30, 3)` geven?",
            "in": "In de loop vraagt de tijd om de beslissing te beoordelen. Passen 30 seconden in 5? Zie [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl).",
            "out": "Buiten de loop is het als zelfs stoppen niet op tijd lukt. Passen 3 seconden in 5? Zie [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl).",
            "share": "`position` geeft een plaats, `\"in\"`, `\"on\"` of `\"out\"`, en geen deel. Welke plaats? Zie [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl).",
        },
    )
    quick_position
    return (quick_position,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Ghost work: de mensen achter de data](/course/open/soc-ghost-work?lang=nl) zag je de mensen achter AI, onzichtbaar voor de gebruikers. In [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl) plaatste je een mens in, on of buiten de loop van een systeem, naar de tijd om een beslissing te beoordelen. Deze les stelt dezelfde vraag waar het meest op het spel staat: wapens die zelf doelwitten kunnen kiezen en aanvallen. Wie beslist als zo'n systeem geweld gebruikt, en wat is er nodig om als mens de controle te houden? Sinds 2014 bespreken staten deze wapens bij de Verenigde Naties, en tot nu toe bindt geen verdrag de staten. Daarna reken je het zelf uit: waar een mens staat bij een systeem, wat een voorstel van het Rode Kruis met het systeem doet, en wanneer een stemming van 166 tegen 3 genoeg is, en wanneer niet.

    **Een voorbeeld uit het dagelijks leven.** Een auto met parkeerhulp stuurt zelf een parkeervak in. De bestuurder kijkt mee en kan op elk moment remmen, maar keurt niet elke draai aan het stuur goed. Heeft de bestuurder de controle over de auto, of kan de bestuurder de auto alleen stoppen?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_against = L.guess(
        "against",
        question="In december 2024 stemde de Algemene Vergadering van de Verenigde Naties over een resolutie over dodelijke autonome wapensystemen: wapens met een eigen keuze van doelwitten en aanvallen, zonder beslissing van een mens per keer. Hoeveel van de 193 lidstaten stemden tegen? Antwoord voordat je verder leest.",
        options={
            "thirty": "Ongeveer 30",
            "right": "3 staten",
            "none": "Geen enkele",
            "half": "Ongeveer 90, bijna de helft: de grote militaire machten en de staten in een bondgenootschap met deze machten stemden tegen",
        },
        reveal="**3 staten.** Belarus, Noord-Korea en Rusland stemden tegen, 166 staten stemden voor en 15 onthielden zich. Toch bindt een resolutie van de Algemene Vergadering geen enkele staat, en in het forum in Genève voor een verdrag over deze wapens kan één staat een besluit blokkeren. Hieronder zie je waar het debat over gaat, en waarom de gesprekken sinds 2014 nog geen verdrag opleverden.",
    )
    guess_against
    return (guess_against,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Autonome wapens.** Een **autonoom wapensysteem** is een wapensysteem dat, eenmaal aangezet, zelf doelwitten kiest en aanvalt, zonder beslissing van een mens per keer. Het ICRC, het Internationaal Comité van het Rode Kruis, omschrijft zulke systemen als wapens met een eigen keuze van doelwitten, en met geweld tegen deze doelwitten zonder menselijke tussenkomst. De Amerikaanse richtlijn voor autonomie in wapensystemen, van het ministerie van Defensie, spreekt van een systeem dat, eenmaal geactiveerd, doelwitten kan kiezen en aanvallen zonder verdere tussenkomst van een menselijke operator. Bij de Verenigde Naties heten zulke wapens dodelijke autonome wapensystemen, en campagnevoerders spreken van killer robots. Staten zijn het niet eens over één definitie.

        **In, on en buiten de loop.** In 2012 deelde Human Rights Watch zulke wapens in naar de drie plaatsen van de loop. In de loop kunnen systemen doelwitten kiezen en geweld gebruiken, alleen op bevel van een mens. On the loop handelen systemen onder toezicht van een menselijke operator met de macht om in te grijpen. Buiten de loop handelen systemen zonder enige inbreng of tussenkomst van een mens. Het verschil dat telt: in de loop beslist een mens elke keer; onder toezicht kan een mens alleen stoppen wat het systeem al besliste.

        **Betekenisvolle menselijke controle.** Een mens in de loop is op zichzelf niet genoeg. **Betekenisvolle menselijke controle** vraagt dat mensen genoeg begrip van en invloed op een wapen of ander AI-systeem houden om de morele en juridische verantwoordelijkheid te dragen voor wat het systeem doet. Filippo Santoni de Sio en Jeroen van den Hoven betoogden in 2018 dat een mens met alleen een plek in de loop nog niet de controle heeft. De Amerikaanse richtlijn vraagt om een passende mate van menselijk oordeel over het gebruik van geweld. Het ICRC waarschuwt dat menselijke beslissingen over leven en dood plaatsmaken voor sensoren, software en machines.

        **Het voorstel van het ICRC.** In mei 2021 vroeg het ICRC de staten om nieuwe, bindende regels, met twee soorten regels. Ten eerste moeten onvoorspelbare autonome wapensystemen uitdrukkelijk verboden worden, en ook het gebruik van autonome wapensystemen tegen mensen. Ten tweede moet elk ander autonoom wapensysteem onder regels vallen: met grenzen aan de soorten doelwitten, aan hoe lang, waar en op welke schaal een systeem mag handelen, en aan de situaties van gebruik, en met mensen om het systeem in de gaten te houden en in te grijpen, voor goed menselijk toezicht en om het systeem op tijd te stoppen en uit te zetten.

        **Wat staten doen.** Staten bespreken deze wapens sinds mei 2014 in Genève, binnen het Verdrag inzake bepaalde conventionele wapens, de CCW, volgens Human Rights Watch in 2024 zonder wezenlijk resultaat. In de CCW besluiten de lidstaten bij consensus: één staat met bezwaar kan een besluit blokkeren. In december 2023 nam de Algemene Vergadering van de Verenigde Naties een resolutie over deze wapens aan, met 152 stemmen voor, 4 tegen en 11 onthoudingen. Op 2 december 2024 volgde een nieuwe resolutie, met 166 stemmen voor, 3 tegen en 15 onthoudingen; Belarus, Noord-Korea en Rusland stemden tegen. Een resolutie van de Algemene Vergadering is een aanbeveling, zonder bindende kracht voor staten. Bij gesprekken in New York in mei 2025 zei secretaris-generaal António Guterres dat het internationaal recht machines moet verbieden met de macht en de vrijheid om zonder menselijke controle mensenlevens te nemen. Samen met het ICRC vroeg Guterres om een verdrag uiterlijk in 2026. In november 2026 hield de CCW de zevende toetsingsconferentie in Genève. Een opdracht om over een bindend verdrag te onderhandelen kwam er niet; wel kreeg de groep van deskundigen de opdracht om bij consensus een instrument uit te werken, zonder vooraf de aard ervan vast te leggen. De groep vergadert in 2027 en 2028 en adviseert daarna of het instrument staten moet binden.

        **Wat het betekent.** Als een staat of een bedrijf zegt dat het wapen een mens de controle laat houden, helpen drie vragen: keurt een mens elk gebruik van geweld goed, of kijkt een mens alleen mee; kan deze mens het systeem begrijpen en op tijd stoppen; en wie staat in voor wat het systeem doet? En als staten regels maken, telt de besluitregel net zo zwaar als de telling: een stemming van 166 tegen 3 haalt het makkelijk in de Algemene Vergadering, en bij consensus zouden 3 staten tegen genoeg zijn om te blokkeren.

        **Van recht naar code.** `loop(decisions, approved, supervised)` geeft waar een mens staat bij een systeem: `"in"` als een mens elk van de `decisions` goedkeurde, `"on"` als een mens meekijkt en het systeem kan stoppen, en anders `"out"`. `tier(predictable, people)` geeft wat het voorstel van het ICRC met een systeem doet: `"prohibit"` of `"regulate"`. `passes(yes, no, rule)` geeft of een voorstel het haalt bij een `rule`: `"majority"`, `"two-thirds"` of `"consensus"`.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de drie plaatsen van een mens, naar Human Rights Watch. In het midden de twee resoluties van de Algemene Vergadering als balken over de 193 leden: de stemmen voor, tegen, de onthoudingen en, gestreept, de leden zonder stem. Onderaan de stand van de gesprekken in de CCW.

        **De gegevens in code.** `C.SYSTEMS` bevat zes verzonnen systemen, A tot en met F, elk als een lijst van de naam, de beslissingen over het gebruik van geweld, hoeveel daarvan een mens vooraf goedkeurde, en of een mens meekijkt, zoals `["C", 12, 5, True]`. `C.KINDS` bevat de vier soorten systemen in het voorstel van het ICRC, elk als een paar van `predictable` en `people`, zoals `[True, False]`. `C.VOTES` bevat stemmingen in de Verenigde Naties op naam, elk als de stemmen voor, tegen, de onthoudingen en de leden zonder stem, zoals `"ga-2024": (166, 3, 15, 9)`, en drie verzonnen stemmingen. `C.loop`, `C.tier` en `C.passes` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **autonoom wapensysteem** | au-TOO-noom WAA-pen-sies-teem | een wapensysteem dat, eenmaal aangezet, zelf doelwitten kiest en aanvalt, zonder beslissing van een mens per keer | `C.SYSTEMS` |
        | **betekenisvolle menselijke controle** | be-TEE-ke-nis-vol-le MEN-se-le-ke kon-TROO-le | genoeg begrip van en invloed op een wapen of ander AI-systeem, zodat mensen de morele en juridische verantwoordelijkheid kunnen dragen voor wat het systeem doet | `C.loop` |
        """),
        L.watch_out("Een mens in de loop heeft nog geen controle: de mens heeft ook de tijd, de informatie en de macht nodig om het systeem te stoppen."),
        L.watch_out("Een resolutie van de Algemene Vergadering is een aanbeveling, zonder bindende kracht voor staten."),
        L.watch_out("Bij consensus kan één staat blokkeren, hoeveel staten het ook eens zijn."),
        L.watch_out("Staten zijn het niet eens over wat een autonoom wapensysteem is, en zo kan hetzelfde systeem verschillende namen krijgen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je of een wapensysteem betekenisvolle menselijke controle houdt:

        1. Zoek uit wie elk gebruik van geweld beslist: een mens, of het systeem.
        2. Beslist het systeem, zoek dan uit of een mens meekijkt en het systeem op tijd kan stoppen.
        3. Vraag of de gevolgen te begrijpen, te voorspellen en uit te leggen zijn, en of het systeem op mensen gericht is.
        4. Controleer de grenzen: aan de soorten doelwitten, aan tijd, plaats en schaal, en aan de situaties van gebruik.
        5. Vraag wie instaat voor wat het systeem doet.
        6. Kijk naar de regels: het beleid van de staat, en de gesprekken en stemmingen bij de Verenigde Naties.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Waar staat een mens bij het verzonnen systeem C, wat doet het voorstel van het ICRC met een voorspelbaar systeem gericht op mensen, en haalt de stemming van december 2024 het met twee derde en bij consensus? De cel toont `C.loop` met 12 beslissingen, 5 goedgekeurd en een meekijkende mens, `C.tier` van `True` en `True`, en `C.passes` van 166 tegen 3 bij `"two-thirds"` en bij `"consensus"`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.loop(12, 5, True))
    print(C.tier(True, True))
    print(C.passes(166, 3, "two-thirds"))
    print(C.passes(166, 3, "consensus"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `on`: een mens keurde 5 van de 12 beslissingen van systeem C goed, en de andere 7 nam het systeem zelf; de mens kan alleen meekijken en stoppen. `prohibit`: een systeem gericht op mensen is uitgesloten, ook als het systeem voorspelbaar is. `True`: 166 stemmen voor zijn veel meer dan twee keer de 3 tegen. `False`: bij consensus zijn 3 staten tegen genoeg om te blokkeren. In Oefening 1 schrijf je `loop`; in Oefening 2 `tier`; en in Oefening 3 `passes`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_loop():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie beslist?

        `loop(decisions, approved, supervised)` geeft waar een mens staat bij een systeem dat geweld gebruikt. `decisions` is het aantal beslissingen over het gebruik van geweld van het systeem, `approved` hoeveel daarvan een mens vooraf goedkeurde, en `supervised` is `True` als een mens meekijkt en het systeem kan stoppen. De functie stelt twee vragen na elkaar. De test na de eerste `if` moet kloppen als een mens elke beslissing goedkeurde, en dan geeft de functie `"in"`. Anders geeft `if supervised:` de waarde `"on"`, en de laatste regel geeft `"out"`. Vervang de `...` door een test om `approved` te vergelijken met `decisions`.

        De check roept `loop(10, 10, False)` aan, en dat moet `"in"` geven. Daarna `loop(10, 0, True)`, dat `"on"` moet geven. Daarna volgen meer gevallen, onder andere met een deel van de beslissingen goedgekeurd en zonder toezicht, zoals `loop(10, 4, True)`.
        """),
        L.task("Laat de test na de eerste `if` alleen kloppen als `approved` hetzelfde getal is als `decisions`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_loop():
    box_loop = L.code_box("loop", lines=7)
    box_loop
    return (box_loop,)


@app.cell(hide_code=True)
def check_loop(box_loop):
    result_loop = L.check("loop", box_loop.value)
    result_loop
    return (result_loop,)


@app.cell(hide_code=True)
def hints_loop():
    L.hints(
        "loop",
        [
            "De eerste `if` moet kloppen als een mens elke beslissing goedkeurde, en niet als een mens slechts een deel goedkeurde. Vergelijk `approved` met `decisions`: welke vergelijking klopt alleen als de twee hetzelfde getal zijn?",
            "Reken het na: in `loop(10, 10, False)` keurde een mens alle 10 beslissingen goed, en zo moet het `\"in\"` geven. Een verborgen geval is `loop(10, 4, True)`: een mens keurde 4 van de 10 beslissingen goed, en de andere 6 nam het systeem zelf; een mens kijkt mee, en zo moet het `\"on\"` geven.",
            "`    if ___ == decisions:`",
        ],
        why="`approved == decisions` klopt alleen als een mens elke beslissing goedkeurde; een systeem met zelfs één eigen beslissing zit niet in de loop.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tier():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Verbieden of regelen

        `tier(predictable, people)` geeft wat het voorstel van het ICRC met een autonoom wapensysteem doet. `predictable` is `True` als de gevolgen van het systeem te begrijpen, te voorspellen en uit te leggen zijn, en `people` is `True` als het systeem op mensen gericht is. Een systeem is verboden als het systeem niet voorspelbaar is, of als het systeem op mensen gericht is; elk ander systeem valt onder regels. Vervang de `...` door deze test: `not` maakt van `True` de waarde `False`, en `or` klopt als één van de twee kanten klopt.

        De check roept `tier(True, False)` aan, en dat moet `"regulate"` geven. Daarna `tier(False, True)`, dat `"prohibit"` moet geven. Daarna volgen de twee andere soorten, `tier(False, False)` en `tier(True, True)`.
        """),
        L.task("Laat de test na `if` kloppen voor een systeem dat niet `predictable` is, en voor een systeem gericht op `people`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tier():
    box_tier = L.code_box("tier", lines=5)
    box_tier
    return (box_tier,)


@app.cell(hide_code=True)
def check_tier(box_tier):
    result_tier = L.check("tier", box_tier.value)
    result_tier
    return (result_tier,)


@app.cell(hide_code=True)
def hints_tier():
    L.hints(
        "tier",
        [
            "De test moet kloppen voor een systeem dat niet `predictable` is, en ook voor een systeem gericht op `people`. Schrijf het eerste met `not`, en verbind de twee met `or`: `or` klopt als één kant klopt. Is één van de twee redenen genoeg?",
            "Reken het na: `tier(False, True)` is een systeem dat niet voorspelbaar is en op mensen gericht is, en zo moet het `\"prohibit\"` geven. Een verborgen geval is `tier(False, False)`: niet voorspelbaar, en niet op mensen gericht; één reden is genoeg, en zo moet het ook `\"prohibit\"` geven.",
            "`    if ___ or people:`",
        ],
        why="`not predictable or people` klopt als het systeem niet voorspelbaar is, als het systeem op mensen gericht is, of allebei; elke reden op zichzelf sluit een systeem uit.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_passes():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Haalt het voorstel het?

        `passes(yes, no, rule)` geeft of een voorstel het haalt. `yes` is het aantal stemmen voor, `no` het aantal stemmen tegen, en `rule` de besluitregel. Onthoudingen komen niet voor: in de Algemene Vergadering telt een staat met een onthouding als niet stemmend. Bij `"consensus"` haalt een voorstel het alleen zonder enig bezwaar, en zo geeft de functie `no == 0`. Bij `"two-thirds"` heeft een voorstel minstens twee derde van de uitgebrachte stemmen nodig, en dat komt neer op minstens twee keer zo veel stemmen voor als tegen. Bij elke andere regel geldt een gewone meerderheid, en dan geeft de functie `yes > no`. Vervang de `...` door de test voor twee derde.

        De check roept `passes(166, 3, "two-thirds")` aan, en dat moet `True` geven. Daarna `passes(60, 40, "two-thirds")`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere bij alle drie de regels en met een stemming precies op twee derde, zoals `passes(100, 50, "two-thirds")`.
        """),
        L.task("Laat de regel onder `\"two-thirds\"` kloppen als `yes` minstens twee keer `no` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_passes():
    box_passes = L.code_box("passes", lines=7)
    box_passes
    return (box_passes,)


@app.cell(hide_code=True)
def check_passes(box_passes):
    result_passes = L.check("passes", box_passes.value)
    result_passes
    return (result_passes,)


@app.cell(hide_code=True)
def hints_passes():
    L.hints(
        "passes",
        [
            "Twee derde van de uitgebrachte stemmen moet voor zijn, en hoogstens een derde tegen: `yes` moet minstens twee keer `no` zijn. Welke vergelijking klopt ook als `yes` precies twee keer `no` is?",
            "Reken het na: in `passes(60, 40, \"two-thirds\")` is 60 minder dan twee keer 40, en zo moet het `False` geven. Een verborgen geval is `passes(100, 50, \"two-thirds\")`: 100 van de 150 stemmen zijn voor, precies twee derde, en dat is genoeg, en zo moet het `True` geven.",
            "`        return yes >= ___`",
        ],
        why="`yes >= 2 * no` klopt als de stemmen voor minstens twee derde van de uitgebrachte stemmen zijn; precies twee derde is genoeg.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_control():
    mo.md(r"""
    ### Oefening 4. Een knop voor elk gebruik

    Een bedrijf verkoopt een autonoom wapensysteem en zegt dat het systeem betekenisvolle menselijke controle houdt: een mens moet op een knop drukken voordat het systeem geweld gebruikt.
    """)
    return


@app.cell(hide_code=True)
def choice_control_cell():
    choice_control = L.choice(
        "control",
        question="Wat moet je vragen voordat je dat gelooft?",
        options={
            "tests": "Of het systeem goed scoorde in de tests",
            "button": "Niets: een knop voor elk gebruik van geweld zet een mens in de loop",
            "right": "Of de mens het systeem begrijpt, de tijd en de informatie heeft om elk geval te beoordelen en het systeem kan stoppen, en wie instaat voor wat het systeem doet",
            "law": "Niets, want de wet regelt dit al: een verdrag van de Verenigde Naties eist een mens in de loop, en elke staat met een wapenhandel tekende het verdrag en controleert elk systeem voordat het systeem verkocht wordt",
        },
        correct="right",
        why={
            "right": "Goed: een knop is alleen controle als de mens achter de knop het systeem kan beoordelen en stoppen, en iemand instaat voor het resultaat. Hoe kan het bedrijf dat laten zien?",
            "tests": "Goede tests zeggen hoe het systeem het deed op de plek van de tests, en niet wie beslist in een nieuwe situatie. Wie beslist daar?",
            "button": "Een mens met slechts een paar seconden voor een druk op de knop, zonder de tijd of de informatie om te beoordelen, keurt goed zonder te beslissen. Is dat controle?",
            "law": "Geen verdrag eist dat al: de CCW gaf de groep van deskundigen 2027 en 2028 om aan een instrument te werken, en of het staten zal binden, blijft open. Wat bindt een resolutie van de Algemene Vergadering?",
        },
    )
    choice_control
    return (choice_control,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Ghost work: de mensen achter de data](/course/open/soc-ghost-work?lang=nl) zag je de mensen achter AI, onzichtbaar voor de gebruikers. In [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl) plaatste je een mens in, on of buiten de loop, naar de tijd om te beoordelen. Hier gebruikte je dezelfde drie plaatsen voor wapens met geweld als taak, en zag je wat staten eraan doen. Je `loop` liet zien dat van de zes verzonnen systemen er twee in de loop zitten, twee onder toezicht en twee buiten de loop, ook al keurde een mens 3 beslissingen van systeem E goed. Je `tier` liet zien dat het voorstel van het ICRC drie van de vier soorten systemen zou verbieden en één zou regelen. En je `passes` liet zien dat de stemmingen van de Verenigde Naties een meerderheid en twee derde halen, terwijl bij consensus één staat tegen genoeg is om te blokkeren. Hierna komt op de route van dit domein *AI bij het kiezen van doelwitten en het oorlogsrecht*: de regels van het oorlogsrecht, en wat deze regels vragen van AI als hulp bij het kiezen van doelwitten.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_control, result_loop, result_passes, result_tier):
    L.wrap_up(result_loop, result_tier, result_passes, choice_control)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
