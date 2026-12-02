# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-united-states. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-united-states", "nl")
    C = L.checks   # active, applies en large_frontier, de executive orders, de staatswetten en de bedachte ontwikkelaars van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_filing():
    quick_filing = L.choice(
        "quick-filing",
        question="Een chatapp kan mensen mobiliseren, en wordt alleen aangeboden aan gebruikers buiten China. Heeft deze app volgens de vereenvoudigde regel van de course een algoritmeregistratie in China nodig?",
        options={
            "yes": "Ja, want de app kan mensen mobiliseren",
            "right": "Nee, want de app wordt niet aan het publiek in China aangeboden",
            "opinion": "Alleen als de app ook de publieke opinie kan sturen",
            "all": "Ja: elke chatapp met gebruikers waar ook ter wereld moet bij de Cyberspace Administration of China geregistreerd worden",
        },
        correct="right",
        why={
            "right": "Goed: de regels gelden voor diensten voor het publiek in China, en diensten in het buitenland vallen erbuiten. Wie maakt in de VS de regels voor AI?",
            "yes": "De app kan mensen mobiliseren, alleen is een registratie pas nodig bij een dienst voor het publiek in China. Wordt deze app daar aangeboden? Zie [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl).",
            "opinion": "Eén van de twee vermogens is genoeg, op voorwaarde dat de dienst aan het publiek in China wordt aangeboden. Wordt deze app daar aangeboden? Zie [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl).",
            "all": "De regels gelden voor diensten voor het publiek in China, niet voor elke chatapp ter wereld. Wordt deze app daar aangeboden? Zie [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl).",
        },
    )
    quick_filing
    return (quick_filing,)


@app.cell(hide_code=True)
def quick_check_agree():
    quick_agree = L.choice(
        "quick-agree",
        question="Over welke eigenschap in de tabel van de course met drie regio's zijn de EU en de VS het eens?",
        options={
            "broad": "Allebei hebben één brede wet voor AI",
            "right": "Wetten die er al waren gelden voor AI",
            "executive": "Allebei maken de meeste regels via de uitvoerende macht",
            "register": "Allebei houden een register van AI-systemen bij, de EU voor systemen met een hoog risico en de VS voor elk systeem",
        },
        correct="right",
        why={
            "right": "Goed: bij deze eigenschap zijn de twee het eens, en bij geen enkele andere. Waar komen de Amerikaanse regels voor AI vandaan, als er geen brede wet is?",
            "broad": "De EU heeft er één, de AI Act, terwijl de VS geen brede federale wet voor AI heeft. Welke eigenschap delen de twee? Zie [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl).",
            "executive": "In de VS komen de nationale regels vooral van de uitvoerende macht, maar in de EU nam een parlement de AI Act aan. Welke eigenschap delen de twee? Zie [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl).",
            "register": "De EU heeft een database voor systemen met een hoog risico, terwijl de VS geen federaal register bijhoudt. Welke eigenschap delen de twee? Zie [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl).",
        },
    )
    quick_agree
    return (quick_agree,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel van de grootste AI-bedrijven zitten in de VS, en de modellen van deze bedrijven worden over de hele wereld gebruikt. In [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl) zag je dat de VS geen brede federale wet voor AI heeft: wetten die er al waren gelden, de president bepaalt beleid via executive orders, en de staten maken eigen wetten. Deze les kijkt beter naar allebei: hoe het federale beleid veranderde met elke president, en welke staatswetten een bedrijf moet volgen. In deze les schrijf je een functie die bepaalt of een executive order op een dag gold, een functie die de geldende staatswetten voor een bedrijf geeft, en een functie die bepaalt of een ontwikkelaar onder de strengste plichten van SB 53 van Californië valt.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een sportclub. Het bestuur stelt per brief regels voor de hele club, en een nieuw bestuur kan de brieven van het oude bestuur intrekken. Ondertussen voegt elk team eigen regels toe: het ene team vraagt de spelers om tien minuten in te lopen, een ander team verbiedt telefoons in de kleedkamer. Een speler in twee teams volgt de regels van beide teams, en de brieven van het huidige bestuur.
    """)
    return


@app.cell(hide_code=True)
def predict_order():
    guess_order = L.guess(
        "order",
        question="Executive Order 14110, getekend op 30 oktober 2023, vroeg de ontwikkelaars van de grootste AI-modellen om de veiligheidstests aan de overheid te melden. Hoe lang bleef deze order van kracht? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer 15 maanden",
            "term": "Vier jaar, tot het einde van de termijn van de president",
            "ten": "Ongeveer tien jaar",
            "still": "De order geldt vandaag nog, want alleen het Congres kan een executive order beëindigen",
        },
        reveal="**Ongeveer 15 maanden**: op 20 januari 2025, de eerste dag van de termijn van de volgende president, trok Executive Order 14148 deze order in, samen met veel andere orders. Drie dagen later zette Executive Order 14179 een nieuw beleid neer. Een executive order bindt de federale overheid alleen zolang geen president de order intrekt. In oefening 1 zoek je uit welke orders op een dag golden.",
    )
    guess_order
    return (guess_order,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wetten die al golden.** De VS heeft geen brede federale wet voor AI. Wetten die er al waren gelden ook voor AI: een kredietverstrekker die met AI beslist moet nog steeds de Equal Credit Opportunity Act en de Fair Credit Reporting Act volgen, en een verhuurder de Fair Housing Act. Het Congres nam wel een smalle federale wet aan over inhoud die AI maakt: de TAKE IT DOWN Act van 19 mei 2025 maakt het een federaal misdrijf om bewust intieme beelden van iemand zonder toestemming te publiceren, echt of digitaal vervalst, en sinds 19 mei 2026 moeten platforms zo'n beeld binnen 48 uur na een geldig verzoek weghalen; de Federal Trade Commission (FTC) handhaaft deze plicht. De afbeelding toont de drie bronnen van regels.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Executive orders.** Het meeste federale beleid voor AI komt van de president, via executive orders, in het Nederlands decreten: schriftelijke bevelen aan de federale overheid. Een executive order bindt de federale diensten, maar is geen wet van het Congres, en een volgende president kan de order met een nieuwe order intrekken. Executive Order 14110 van 30 oktober 2023, over veilige en betrouwbare AI, vroeg bedrijven met de grootste modellen om de trainingsplannen en de uitkomsten van de veiligheidstests aan de overheid te melden, op grond van de Defense Production Act; totdat de overheid eigen voorwaarden stelde, gold deze plicht voor modellen die met meer dan `10**26` operaties getraind waren. Op 20 januari 2025 trok Executive Order 14148 deze order in, samen met veel andere orders, en Executive Order 14179 van 23 januari 2025 zette het beleid neer om de wereldwijde dominantie van Amerika in AI te behouden en te versterken. Executive Order 14141 van 14 januari 2025, over AI-datacenters op federale grond, hield het zes maanden vol: Executive Order 14318 trok deze order op 23 juli 2025 in.
        """),
        mo.md(r"""
        **Een nieuwe koers.** Op 23 juli 2025 publiceerde het Witte Huis America's AI Action Plan, met meer dan 90 federale beleidsmaatregelen in drie pijlers: innovatie versnellen, infrastructuur voor AI bouwen, zoals datacenters, en leiden in internationale diplomatie en veiligheid. Dezelfde dag volgden drie orders: Executive Order 14318 over vergunningen voor datacenters, Executive Order 14319 over de AI-modellen die federale diensten kopen, en Executive Order 14320 over de export van AI. Volgens Executive Order 14319 moeten deze modellen twee principes volgen: waarheid zoeken en ideologische neutraliteit. Ook een plan is geen wet: een plan geeft de federale diensten opdrachten. Het plan vraagt het begrotingsbureau van het Witte Huis om bij het verdelen van federaal geld te kijken naar de AI-regels van een staat.
        """),
        mo.md(r"""
        **De staten.** Ondertussen maken de staten eigen wetten, en nog geen federale wet gaat boven deze wetten. In juli 2025 stemde de Senaat met 99 tegen 1 om een stop van tien jaar op staatswetten over AI uit een wetsvoorstel te halen. Executive Order 14365 van 11 december 2025 vroeg om een nationaal beleidskader voor AI dat zo min mogelijk last oplegt: een taskforce van de Attorney General, de minister van Justitie, om staatswetten over AI bij de rechter aan te vechten, een lijst van staatswetten die de overheid te zwaar vindt, geld voor breedband dat de staten op deze lijst niet krijgen, en een voorstel voor een federale wet die boven staatswetten gaat, maar niet boven de wetten die kinderen beschermen. De order zelf zet geen enkele staatswet opzij, en het Congres heeft het kader dat het Witte Huis op 20 maart 2026 stuurde niet aangenomen.
        """),
        mo.md(r"""
        **Vijf staatswetten.** SB 53 van Californië, getekend op 29 september 2025, geldt vanaf 1 januari 2026 voor frontier-ontwikkelaars: bedrijven die een frontier-model trainden, met meer dan `10**26` operaties, fine-tuning meegeteld. Elk van deze bedrijven publiceert een transparantierapport voordat het een frontier-model uitbrengt, en meldt een ernstig veiligheidsincident binnen 15 dagen bij het bureau voor noodsituaties van Californië, of binnen 24 uur als iemand zou kunnen sterven of ernstig gewond kan raken; klokkenluiders worden beschermd. Een grote frontier-ontwikkelaar heeft een omzet van meer dan 500 miljoen dollar per jaar, en moet daarnaast een raamwerk voor de veiligheid van frontier-modellen publiceren. De Attorney General van Californië kan tot 1 miljoen dollar per overtreding eisen. De RAISE Act van New York, getekend op 19 december 2025 en gewijzigd op 27 maart 2026, geldt vanaf 1 januari 2027 met dezelfde drempels, een melding binnen 72 uur bij een nieuw bureau van de financiële toezichthouder van New York, en boetes tot 1 miljoen dollar, of 3 miljoen bij een latere overtreding. TRAIGA van Texas geldt vanaf 1 januari 2026: de wet verbiedt AI met als doel mensen aan te zetten tot zelfbeschadiging, tot geweld tegen anderen of tot misdaad, AI met als doel onwettig te discrimineren, en sommige deepfakes, met boetes tot 200.000 dollar bij een overtreding die niet te herstellen is. HB 3773 van Illinois, over AI in beslissingen over werving en werk, geldt vanaf 1 januari 2026. De Colorado AI Act van 2024 trad nooit in werking: SB 26-189, getekend op 14 mei 2026, vervangt deze wet vanaf 1 januari 2027. Een bedrijf moet dan vooraf laten weten dat het geautomatiseerde besluitvormingstechnologie gebruikt bij een beslissing over een baan, een woning, een lening of zorg, en binnen 30 dagen na een beslissing tegen iemand een duidelijke uitleg geven van de rol van de technologie, een kans om onjuiste gegevens te verbeteren, en een menselijke herbeoordeling waar dat commercieel redelijk is.
        """),
        mo.md(r"""
        **De data.** `C.ORDERS` bevat zeven executive orders over AI, op nummer, elk een dict met `"president"`, de president die de order tekende, `"about"`, waar de order over gaat, `"signed"`, de dag van de ondertekening, en `"revoked"`, de dag van de intrekking, of `None` bij een order die op 2 december 2026 nog geldt. `C.LAWS` is een lijst met vijf staatswetten, elk een dict met `"name"`, de naam, `"state"`, de staat, `"about"`, waar de wet over gaat, en `"effective"`, de dag vanaf wanneer de wet geldt. Een dag is een stuk tekst, jaar-maand-dag, zoals `"2025-01-20"`: het jaar komt eerst, en maanden en dagen hebben altijd twee cijfers, dus is een eerdere dag ook de kleinere tekst, en vergelijken `<` en `<=` dagen. `C.DEVELOPERS` bevat zes ontwikkelaars die de course bedacht heeft, elk een dict met `"operations"`, de operaties van de grootste trainingsrun, en `"revenue"`, de omzet per jaar, in miljoenen dollars. `10**26` is tien tot de macht 26: in Python is `**` een macht.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **executive order** | ig-ZEK-joe-tiv OR-der | een bevel van de Amerikaanse president aan de federale overheid: de order bindt de federale diensten, is geen wet van het Congres, en een volgende president kan de order intrekken | `active(order, day)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de course deze bronnen op 2 december 2026 las, en het Amerikaanse recht over AI verandert snel: orders komen en gaan, en staten nemen elk jaar nieuwe wetten aan. `C.ORDERS` bevat alleen orders over AI, en `C.LAWS` slechts vijf van de vele staatswetten over AI."),
        L.watch_out("De ontwikkelaars in `C.DEVELOPERS` zijn bedacht, en `large_frontier` vereenvoudigt SB 53: de wet telt de omzet van een ontwikkelaar samen met de omzet van verbonden bedrijven, en feiten buiten een tabel bepalen of een echt bedrijf onder de wet valt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te vinden welke Amerikaanse regels voor AI voor een bedrijf gelden:

    1. Welke federale wetten die er al waren dekken wat het bedrijf doet, zoals kredieten, woningen of werving?
    2. Welke executive orders gelden op de dag waarop je kijkt, en wie binden deze orders?
    3. In welke staten is het bedrijf actief, en vanaf welke dag geldt elke staatswet over AI daar?
    4. Valt het bedrijf onder de drempels van een wet, zoals de operaties van de modellen of de omzet?
    5. Wie handhaaft elke regel, en hoeveel kan een overtreding kosten?
    6. Kijk later opnieuw: een president kan een order intrekken, en een staat kan een wet aannemen, uitstellen of vervangen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel neemt order 14110 uit `C.ORDERS` en laat de dagen van de ondertekening en de intrekking zien. Daarna vergelijkt de cel twee paren dagen als tekst, en vraagt de cel of order 14179 een dag van intrekking heeft. Dan laat de cel met een for-loop de naam en de eerste dag van elke wet in `C.LAWS` zien, rekent de cel `10**3` en `10^3` uit, en vraagt de cel of de startup in `C.DEVELOPERS` meer dan 500 miljoen dollar per jaar verdient. Voer de cel uit.
    """)
    return


@app.cell
def example_orders():
    order = C.ORDERS[14110]
    print(order["signed"], order["revoked"])
    print("2024-06-01" < "2025-01-20", "2025-06-01" < "2025-01-20")
    print(C.ORDERS[14179]["revoked"] is None)
    for law in C.LAWS:
        print(law["name"], law["effective"])
    print(10**3, 10^3)
    print(C.DEVELOPERS["startup"]["revenue"] > 500)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Order 14110 werd getekend op 30 oktober 2023 en ingetrokken op 20 januari 2025. `"2024-06-01" < "2025-01-20"` geeft `True`: juni 2024 kwam voor de intrekking, en `"2025-06-01" < "2025-01-20"` geeft `False`. `C.ORDERS[14179]["revoked"] is None` geeft `True`: `is None` vraagt of een waarde `None` is, en deze order werd nooit ingetrokken. Drie van de vijf wetten gelden vanaf 1 januari 2026, twee vanaf 1 januari 2027. `10**3` geeft `1000`, maar `10^3` geeft `9`: in Python is `^` helemaal geen macht. De startup verdient 300 miljoen dollar per jaar, dus geeft de `>` `False`. In oefening 1 bepaalt `active` of een order op een dag geldt; in oefening 2 geeft `applies` de staatswetten die voor een bedrijf gelden; in oefening 3 bepaalt `large_frontier` of een ontwikkelaar een grote frontier-ontwikkelaar is.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_active():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Geldt de order?

        `active(order, day)` geeft `True` als een executive order op een dag van kracht is. `order` is een dict zoals in `C.ORDERS`, en `day` is een dag als stuk tekst, zoals `"2024-06-01"`. Een order geldt vanaf de dag waarop de order getekend werd, tot de dag waarop de order ingetrokken werd; op de dag van de intrekking zelf geldt de order al niet meer. De startcode regelt het geval van een order zonder intrekking: als `order["revoked"]` gelijk is aan `None`, geeft de functie terug of `order["signed"]` op of voor `day` valt. Vervang de `...` door een voorwaarde die `True` is als `day` op of na de dag van de ondertekening van `order` valt, en voor de dag van de intrekking.

        De check roept `active(C.ORDERS[14110], "2024-06-01")` aan, en dat moet `True` geven. Daarna `active(C.ORDERS[14365], "2025-06-01")`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere met order 14110 na de intrekking en order 14141.
        """),
        L.task("Laat `active` `True` geven vanaf de dag waarop `order` getekend werd, tot de dag van de intrekking."),
    ])
    return


@app.cell(hide_code=True)
def exercise_active():
    box_active = L.code_box("active", lines=5)
    box_active
    return (box_active,)


@app.cell(hide_code=True)
def check_active(box_active):
    result_active = L.check("active", box_active.value)
    result_active
    return (result_active,)


@app.cell(hide_code=True)
def hints_active():
    L.hints(
        "active",
        [
            "`order[\"signed\"]` is de dag waarop de order getekend werd, `order[\"revoked\"]` de dag van de intrekking, en `day` de dag waarnaar je kijkt. Alle drie zijn stukken tekst, jaar-maand-dag, dus vergelijken `<=` en `<` deze stukken als dagen. Twee dingen moeten gelden: de order werd op of voor `day` getekend, en `day` komt voor de intrekking. Welk woord verbindt twee voorwaarden die allebei moeten gelden?",
            "Controleer met de hand met `active(C.ORDERS[14110], \"2025-06-01\")`: de order werd getekend op `\"2023-10-30\"`, voor deze dag, en ingetrokken op `\"2025-01-20\"`, ook voor deze dag. De check verwacht dus `False`.",
            "`    return order[___] <= day and day < order[___]`",
        ],
        why="`order[\"signed\"] <= day and day < order[\"revoked\"]` is `True` vanaf de dag van de ondertekening tot de dag voor de intrekking. De check laat eerst gevallen zien waarin de order op de dag nog niet ingetrokken is, zodat een voorwaarde met alleen de dag van de ondertekening pas bij de andere gevallen fout gaat, zoals bij order 14110 in juni 2025, maanden na de intrekking.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_applies():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke staatswetten gelden?

        `applies(laws, states, day)` geeft een lijst met de namen van de staatswetten die op een dag voor een bedrijf gelden. `laws` is een lijst zoals `C.LAWS`, `states` een lijst met de staten waar het bedrijf actief is, zoals `["California", "New York"]`, en `day` een dag als stuk tekst. De startcode loopt met een for-loop elke wet `law` van `laws` af, en zet `law["name"]` met `append` in de lijst `names` als de voorwaarde geldt; na de for-loop geeft de functie `names` terug. Vervang de `...` door een voorwaarde die `True` is als de staat van `law` in `states` zit en `law` op `day` of eerder geldt.

        De check roept `applies(C.LAWS, ["California", "New York"], "2027-06-01")` aan, en dat moet `["California SB 53", "New York RAISE Act"]` geven. Daarna `applies(C.LAWS, ["Texas"], "2026-12-02")`, dat `["Texas TRAIGA"]` moet geven. Daarna volgen meer gevallen, onder andere met een bedrijf in Colorado en Texas en dagen aan het eind van 2025.
        """),
        L.task("Laat de voorwaarde van `applies` gelden bij een wet uit een van de `states` als de wet op `day` of eerder geldt."),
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
            "`law[\"state\"]` is de staat van de wet, en `law[\"effective\"]` de dag vanaf wanneer de wet geldt, als stuk tekst. `in` vraagt of een waarde in een lijst zit, zoals een staat in `states`, en `<=` vergelijkt twee dagen, zoals een dag met `day`. Twee dingen moeten gelden: de wet hoort bij een van de staten van het bedrijf, en de wet geldt op `day` of eerder. Welk woord verbindt de twee?",
            "Controleer met de hand met `applies(C.LAWS, [\"Texas\"], \"2026-12-02\")`: van de vijf wetten hoort alleen Texas TRAIGA bij Texas, en deze wet geldt vanaf `\"2026-01-01\"`, voor deze dag. De check verwacht dus `[\"Texas TRAIGA\"]`.",
            "`        if law[___] in ___ and law[___] <= ___:`",
        ],
        why="`law[\"state\"] in states and law[\"effective\"] <= day` houdt een wet van een van de staten van het bedrijf over als de wet op de dag al geldt. De check laat eerst gevallen zien waarin elke wet van de staten van het bedrijf op de dag al geldt, zodat een voorwaarde zonder de dag pas bij de andere gevallen fout gaat, zoals bij een bedrijf in Colorado en Texas op 2 december 2026: de wet van Colorado geldt pas vanaf 1 januari 2027.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_large_frontier():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een grote frontier-ontwikkelaar?

        `large_frontier(developer)` geeft `True` als een ontwikkelaar een grote frontier-ontwikkelaar is onder SB 53 van Californië, volgens een regel die de course vereenvoudigt: de ontwikkelaar trainde een model met meer dan `10**26` operaties, en de omzet ligt boven 500 miljoen dollar per jaar. `developer` is een dict zoals in `C.DEVELOPERS`, met de keys `"operations"` en `"revenue"`, de omzet in miljoenen dollars. De startcode rekent `rich` uit: of `developer["revenue"]` boven 500 ligt. Vervang de `...` door een voorwaarde die `True` is als `developer` een model trainde met meer dan tien tot de macht 26 operaties, en `rich` geldt.

        De check roept `large_frontier(C.DEVELOPERS["big lab"])` aan, en dat moet `True` geven. Daarna `large_frontier(C.DEVELOPERS["small lab"])`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere met de appmaker en een ontwikkelaar met een omzet van precies 500 miljoen dollar.
        """),
        L.task("Laat `large_frontier` `True` geven bij een ontwikkelaar met meer dan `10**26` operaties als `rich` geldt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_large_frontier():
    box_large_frontier = L.code_box("large_frontier", lines=4)
    box_large_frontier
    return (box_large_frontier,)


@app.cell(hide_code=True)
def check_large_frontier(box_large_frontier):
    result_large_frontier = L.check("large_frontier", box_large_frontier.value)
    result_large_frontier
    return (result_large_frontier,)


@app.cell(hide_code=True)
def hints_large_frontier():
    L.hints(
        "large_frontier",
        [
            "`developer[\"operations\"]` is het aantal operaties van de grootste trainingsrun van de ontwikkelaar, en `rich` is `True` als de omzet boven 500 miljoen dollar ligt. In Python is tien tot de macht 26 gelijk aan `10**26`: `**` is een macht. Twee dingen moeten gelden: meer dan `10**26` operaties, en `rich`. Welke vergelijking betekent meer dan, en welk woord verbindt de twee?",
            "Controleer met de hand met `large_frontier(C.DEVELOPERS[\"small lab\"])`: de grootste run gebruikte `10**24` operaties, minder dan `10**26`, en de omzet is 40 miljoen dollar per jaar. De check verwacht dus `False`.",
            "`    return developer[___] > ___ and ___`",
        ],
        why="`developer[\"operations\"] > 10**26 and rich` vraagt om een frontier-model en om een omzet boven 500 miljoen dollar. De check laat eerst gevallen zien waarin de ontwikkelaar allebei heeft of geen van beide, zodat `rich` op zich pas bij de andere gevallen fout gaat, zoals bij de appmaker: een omzet van 90.000 miljoen dollar per jaar, maar geen frontier-model.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Waarom verdween de plicht?

    Executive Order 14110 vroeg de ontwikkelaars van de grootste modellen om de veiligheidstests aan de overheid te melden. Op 20 januari 2025 was de plicht verdwenen, zonder stemming in het Congres en zonder uitspraak van een rechter.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Waarom kon de plicht zo snel verdwijnen?",
        options={
            "court": "Een rechter vernietigde de order",
            "right": "De plicht kwam uit een executive order, en een volgende president kan een order met een nieuwe order intrekken",
            "states": "De staten stemden om de plicht te beëindigen",
            "expired": "Elke executive order eindigt vanzelf na één jaar, tenzij het Congres stemt om de order met nog een jaar te verlengen",
        },
        correct="right",
        why={
            "right": "Goed: een executive order bindt de federale overheid alleen zolang geen president de order intrekt, en Executive Order 14148 trok deze order in op de eerste dag van de volgende termijn. Wat zou er nodig zijn om zo'n plicht langer te laten duren?",
            "court": "Geen rechter vernietigde de order: de volgende president trok de order in, met een eigen order. Waar kwam de plicht vandaan?",
            "states": "De staten kunnen een federale order niet beëindigen; de staten maken eigen wetten. Waar kwam de plicht vandaan?",
            "expired": "Een executive order heeft geen eigen einddatum: de order geldt tot een president de order intrekt. Waar kwam de plicht vandaan?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Drie manieren om AI te reguleren: de EU, de VS en China](/course/open/law-three-models?lang=nl) zag je de VS naast de EU en China; hier keek je beter naar de VS: wetten die er al waren, executive orders die met elke president veranderen, en wetten van de staten. Je `active` vond dat order 14110 op vijf van de veertien dagen van de afbeelding gold, en dat op 2 december 2026 vijf orders gelden, allemaal getekend in 2025. Volgens je `applies` hoefde een bedrijf in alle vijf staten op 31 december 2025 geen enkele van deze wetten te volgen, een dag later drie, en vanaf 1 januari 2027 vijf. Je `large_frontier` vond twee grote frontier-ontwikkelaars onder de zes. In *Het VK, Canada, Japan, Korea en Singapore* zie je hoe vijf andere landen AI reguleren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_active, result_applies, result_large_frontier):
    L.wrap_up(result_active, result_applies, result_large_frontier, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
