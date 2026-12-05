# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-public-participation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-public-participation", "nl")
    C = L.checks   # share, common en preferred, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_trust():
    quick_trust = L.choice(
        "quick-trust",
        question="In een enquête in 47 landen zei 66% van de mensen AI bewust en regelmatig te gebruiken, en zei 46% bereid te zijn om AI-systemen te vertrouwen. Wat zeggen de twee getallen samen?",
        options={
            "same": "Elke gebruiker van AI vertrouwt AI",
            "right": "Veel mensen gebruiken AI zonder bereid te zijn om AI te vertrouwen",
            "few": "Weinig mensen gebruiken AI",
            "large": "Het vertrouwen is hoger dan het gebruik, want mensen die AI vertrouwen wachten vaak met gebruiken tot een tool zich in het dagelijks leven heeft bewezen",
        },
        correct="right",
        why={
            "right": "Goed: gebruik en vertrouwen lopen uiteen, en een enquête moet naar allebei vragen. Zouden mensen die een tool niet vertrouwen willen meepraten over hoe de tool wordt gebruikt?",
            "same": "Dan zou het vertrouwen minstens zo hoog zijn als het gebruik, 66% of meer. Welk van de twee getallen is hoger? Zie [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl).",
            "few": "Twee derde van de mensen gebruikt AI regelmatig: dat is de meerderheid. Wat meet het kleinere getal? Zie [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl).",
            "large": "46% is minder dan 66%: het vertrouwen is lager dan het gebruik. Wat betekent het als mensen een tool meer gebruiken dan vertrouwen? Zie [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl).",
        },
    )
    quick_trust
    return (quick_trust,)


@app.cell(hide_code=True)
def quick_check_label():
    quick_label = L.choice(
        "quick-label",
        question="`label(expected, measured, margin)` geeft `\"over\"` als de verwachting meer dan `margin` boven de test ligt, `\"under\"` als de verwachting meer dan `margin` onder de test ligt, en anders `\"fair\"`. Wat geeft `label(84, 80, 10)`?",
        options={
            "over": "`\"over\"`: 84 ligt boven 80",
            "right": "`\"fair\"`: 84 ligt binnen 10 van 80",
            "under": "`\"under\"`",
            "error": "Een foutmelding, want `label` werkt alleen als de verwachting en de test precies de marge uit elkaar liggen, en 84 en 80 liggen 4 uit elkaar",
        },
        correct="right",
        why={
            "right": "Goed: 84 ligt 4 boven 80, minder dan de marge van 10. Wat zou `label(95, 80, 10)` geven?",
            "over": "84 ligt boven 80, maar niet meer dan 10 erboven. Hoe ver boven de test begint `\"over\"`? Zie [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl).",
            "under": "Voor `\"under\"` moet de verwachting meer dan 10 onder de test liggen, onder 70. Waar ligt 84? Zie [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl).",
            "error": "`label` vergelijkt met `<` en `>`, en werkt voor elke twee getallen. Welk van de drie antwoorden past bij 84 tegenover 80? Zie [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl).",
        },
    )
    quick_label
    return (quick_label,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl) zag je dat mensen AI meer gebruiken dan vertrouwen, en dat het doel vertrouwen is dat past bij wat een tool doet. Deze les vraagt hoe burgers zelf kunnen meebeslissen over AI: in een burgerberaad dat door loting is gekozen, in een online gesprek met Polis, en met een AI-bemiddelaar die opschrijft waar een groep het over eens is, de Habermas-machine. Je rekent het zelf uit: het aandeel eens bij een stelling, de stellingen waar elke opiniegroep achter staat, en hoe vaak mensen de stelling van de machine hoger beoordeelden dan de stelling van een menselijke bemiddelaar.

    **Een voorbeeld uit het dagelijks leven.** Vijf vrienden kiezen een plek om te eten. Drie willen naar een steakhouse, en twee eten geen vlees. Een stemming geeft het steakhouse; zoeken naar een plek waar alle vijf iets vinden geeft bijvoorbeeld een restaurant met pizza en salades. Welke van de twee zou jij een besluit van de groep noemen?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_statements = L.guess(
        "polis",
        question="In een online gesprek met Polis over regels voor een chatbot schreven ongeveer 1.000 Amerikanen stellingen en stemden op de stellingen van de anderen. Hoeveel stellingen schreven de deelnemers? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer 50, één voor elke 20 mensen",
            "hundred": "Ongeveer 300",
            "right": "Meer dan duizend",
            "none": "Geen, want Polis geeft elke deelnemer een vaste lijst stellingen van de organisatoren, en de deelnemers stemmen alleen op deze lijst",
        },
        reveal="**1.127.** Volgens Anthropic en het Collective Intelligence Project schreven de deelnemers 1.127 stellingen en brachten 38.252 stemmen uit, gemiddeld 34 per persoon. Na moderatie bleven er 275 stellingen over, veel meer dan de 58 principes van het bedrijf zelf. Hieronder zie je hoe Polis de stellingen vindt waar mensen uit verschillende groepen het over eens zijn, en wat een burgerberaad en de Habermas-machine doen.",
    )
    guess_statements
    return (guess_statements,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie praat er mee.** Besluiten over AI raken iedereen, en toch voelen weinig mensen zich gehoord. Volgens nieuws van de Universiteit van Edinburgh van juni 2026 vindt 60 procent van de volwassenen in het Verenigd Koninkrijk geen echte inbreng te hebben in besluiten van de overheid over AI. Deze les bekijkt drie manieren om mensen een stem te geven: een burgerberaad, een online gesprek met Polis, en een AI-bemiddelaar die een groep helpt om gedeelde grond te vinden.

        **Een burgerberaad.** Een **burgerberaad** is een groep inwoners die zich verdiept in een beleidsvraag, samen beraadslaagt en aanbevelingen doet. De leden komen uit een willekeurige steekproef, zo opgezet dat de groep de samenstelling van de bevolking weerspiegelt: een loting, geen lijst vrijwilligers. In november 2025 organiseerde het EPFL AI Center, met de Universiteit van Genève en Demoscan, een burgerberaad over AI in Franstalig Zwitserland, met 40 willekeurig gekozen burgers uit Romandië als afspiegeling van de bevolking. De leden kwamen in twee weekenden vier dagen bijeen en begonnen bij een enquête onder 734 inwoners van Franstalig Zwitserland. De leden namen per stemming 20 voorstellen aan over de bescherming van privacy, transparantie en echte menselijke controle. Twee voorbeelden: een nieuw federaal bureau voor AI en nieuwe technologie, met een politieke strategie, en het recht van een maker om gebruik en aanpassing van het eigen werk door AI te weigeren. In Edinburgh raadde een bijeenkomst van één dag met 99 deelnemers uit overheid, zorg, financiële wereld, wetenschap en samenleving een vast burgerberaad over AI en samenleving aan: volgens het rapport hoort dat een permanent mechanisme te worden, met genoeg middelen.

        **Polis.** **Polis** is software voor online gesprekken, open source onder de licentie AGPL3, gemaakt door de non-profitorganisatie The Computational Democracy Project. Deelnemers schrijven korte stellingen van minder dan 140 tekens, en de anderen stemmen op elke stelling met eens, oneens of overslaan. Uit de stemmen deelt een algoritme op de achtergrond de deelnemers in groepen die vaak hetzelfde stemmen: de opiniegroepen. Daarna zoekt Polis naar gedeelde grond: stellingen waar elke groep achter staat, en niet alleen de grootste groep. Polis is gebruikt met groepen van 40 tot 40.000 mensen. In Taiwan gebruikte het proces vTaiwan Polis in augustus 2015 bij de vraag hoe de ritdienst Uber geregeld moest worden. Vandaag draait in vTaiwan de langstlopende inzet van Polis op nationale schaal, met medewerkers van de instanties die het beleid kunnen veranderen. In 2023 lieten Anthropic en het Collective Intelligence Project ongeveer 1.000 Amerikanen met Polis regels schrijven voor een chatbot. Polis vond twee opiniegroepen, en de regels van het publiek en de eigen regels van het bedrijf overlapten voor ongeveer 50% in begrippen en waarden.

        **De Habermas-machine.** Onderzoekers van Google DeepMind publiceerden op 18 oktober 2024 een AI-bemiddelaar in Science. De onderzoekers beginnen bij een probleem: samen beraadslagen gaat traag en slecht op grote schaal, en niet elke stem krijgt evenveel aandacht. Elk lid van een kleine groep schrijft een mening op, en de AI-bemiddelaar schrijft en verbetert steeds opnieuw stellingen die de gedeelde grond van de groep verwoorden: de machine schrijft een stelling, de leden geven kritiek, en de machine herziet de stelling. In experimenten met 5.734 deelnemers kozen mensen vaker voor de stellingen van de AI dan voor de stellingen van menselijke bemiddelaars, en vonden de stellingen van de AI informatiever, duidelijker en minder bevooroordeeld. Het systeem heet de **Habermas-machine**, naar de politiek theoreticus Jürgen Habermas. Een later stuk van de onderzoekers noemt sterke en zwakke kanten: de machine deed het werk in seconden, waar menselijke bemiddelaars een aantal minuten nodig hadden, en na het gesprek waren de groepen minder verdeeld dan aan het begin. Toch gaf de machine na de kritiek de standpunten van een minderheid soms te veel gewicht, en één grote steekproef was niet opgezet als afspiegeling van de bevolking van het Verenigd Koninkrijk. De uitkomsten hielden wel stand in een virtueel burgerberaad met een steekproef die de bevolking van het Verenigd Koninkrijk weerspiegelde.

        **Wat het betekent.** Elke manier roept eigen vragen op. Wie doet mee: mensen gekozen door loting, wie toevallig een website vindt, of een panel van een onderzoeksplatform? Wie stelt de vraag, en wie beslist wat er met het antwoord gebeurt? Een meerderheid laat zien wat de meeste mensen willen; gedeelde grond laat zien waar mensen uit verschillende groepen mee kunnen leven, en een stelling met alleen steun van de grootste groep kan verbergen dat een andere groep de stelling afwijst. Een AI kan de gezamenlijke stelling opschrijven en zo tijd besparen, maar kan ook een echte onenigheid wegpoetsen, of een standpunt te veel of te weinig gewicht geven. Steeds horen de mensen te kunnen zien, aanpassen en stemmen over wat er in naam van de groep wordt gezegd.

        **Van data naar code.** `share(votes)` geeft het aandeel `"agree"` onder de stemmen op een stelling, zonder de stemmen `"pass"`. `common(shares, bar)` geeft de stellingen waar elke opiniegroep het minstens zo veel mee eens is als `bar`. `preferred(pairs)` geeft het aandeel mensen dat de stelling van de machine hoger beoordeelde dan de stelling van een menselijke bemiddelaar.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan het burgerberaad in Romandië: 40 burgers door loting, 4 dagen in 2 weekenden, en 20 voorstellen aangenomen per stemming. In het midden de stappen van Polis, met de getallen van de publieke regels voor een chatbot. Onderaan de stappen van de Habermas-machine, met het aantal mensen in de experimenten.

        **De gegevens in code.** `C.STATEMENT_VOTES` bevat vier verzonnen stellingen, `"S1"` tot `"S4"`, elk met een lijst van acht stemmen: `"agree"`, `"disagree"` of `"pass"`. `C.SHARES` bevat zes verzonnen stellingen, `"S1"` tot `"S6"`, elk met een dict van het aandeel eens in drie verzonnen opiniegroepen, `"A"`, `"B"` en `"C"`, en `C.BAR` bevat de lat, `0.7`. `C.RATINGS` bevat drie verzonnen groepen van zes mensen, `"1"` tot `"3"`, elk als een lijst van paren: de beoordeling van de stelling van de machine en de beoordeling van de stelling van een menselijke bemiddelaar, van 1 tot 7. `C.share`, `C.common` en `C.preferred` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **burgerberaad** | BUR-ger-buh-raat | een door loting gekozen groep inwoners die zich verdiept in een beleidsvraag, samen beraadslaagt en aanbevelingen doet | `C.ASSEMBLY` |
        | **Polis** | POO-lis | software, open source, waarin mensen korte stellingen schrijven en stemmen met eens, oneens of overslaan; Polis vindt opiniegroepen en de gedeelde grond tussen de groepen | `C.share`, `C.common` |
        | **Habermas-machine** | HAA-ber-mas-ma-SJIE-nuh | een AI-bemiddelaar van Google DeepMind; de machine schrijft voor een kleine groep een stelling met gedeelde grond, en herziet de stelling na de kritiek van de groep | `C.preferred` |
        """),
        L.watch_out("Een burgerberaad wordt door loting gekozen als afspiegeling van de bevolking; een open website bereikt de mensen die er zelf op afkomen."),
        L.watch_out("Een meerderheid is geen gedeelde grond: een stelling met steun van de meeste mensen kan nog steeds verbergen dat een groep de stelling afwijst."),
        L.watch_out("Overslaan is geen ja en geen nee: tel overslaan als stem tegen, en een stelling lijkt zwakker dan de stelling is."),
        L.watch_out("In de experimenten gaf de Habermas-machine soms te veel gewicht aan standpunten van een minderheid: mensen blijven een stelling met gedeelde grond controleren."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je een manier waarop burgers samen over AI beslissen, of zet je er zelf een op:

        1. Vraag wie er meedoet: mensen gekozen door loting als afspiegeling van de bevolking, of wie er komt.
        2. Vraag wie de vraag stelt, en wat er met het antwoord gebeurt.
        3. Tel de stemmen op elke stelling zonder overslaan, en kijk naar elke opiniegroep, niet alleen naar het totaal.
        4. Zoek gedeelde grond: stellingen waar elke groep achter staat, minstens tot een lat.
        5. Schrijft een AI een stelling? Laat de mensen de stelling dan controleren, aanpassen en erover stemmen, en houd de standpunten van minderheden zichtbaar.
        6. Zeg in het openbaar wat de AI deed, en wat de mensen besloten.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe groot is het aandeel eens bij stelling S1? Welke van de zes stellingen zijn gedeelde grond bij een lat van 0,7? En welk deel van groep 1 beoordeelde de stelling van de machine hoger? De cel laat `C.share(C.STATEMENT_VOTES["S1"])`, `C.common(C.SHARES, 0.7)` en `C.preferred(C.RATINGS["1"])` zien. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.share(C.STATEMENT_VOTES["S1"]))
    print(C.common(C.SHARES, 0.7))
    print(C.preferred(C.RATINGS["1"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.8`: S1 heeft vier stemmen eens, één stem oneens en drie keer overslaan, en zo 4 van de 5. `['S1', 'S3']`: alleen S1 en S3 halen 0,7 in alle drie de groepen. `0.67`: in groep 1 beoordeelden 4 van de 6 mensen de stelling van de machine hoger. In Oefening 1 schrijf je `share`; in Oefening 2 `common`; en in Oefening 3 `preferred`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eens, oneens of overslaan

        `share(votes)` geeft het aandeel `"agree"` onder de stemmen op een stelling, zonder overslaan: in Polis zegt overslaan ja noch nee. `votes` is een lijst met stemmen, elk `"agree"`, `"disagree"` of `"pass"`. Vervang de `...` door een list comprehension met de stemmen van `votes` zonder `"pass"`, zodat `counted` deze stemmen bevat. Daarna telt `agree` de stemmen `"agree"` in `counted` met `.count("agree")`, en deelt de laatste regel `agree` door de lengte van `counted`, `len(counted)`, en rondt af op twee decimalen met `round`.

        De check roept `share(["agree", "pass", "agree", "disagree", "agree"])` aan, met als uitkomst `0.75`. Dan `share(["disagree", "pass", "pass", "agree"])`, met als uitkomst `0.5`. Dan meer lijsten, waaronder één enkele stem, zoals `share(["agree"])`.
        """),
        L.task("Maak van `counted` de stemmen van `votes` zonder `\"pass\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=5)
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
            "`counted` hoort de stemmen van `votes` te houden zonder `\"pass\"`. Een list comprehension houdt een deel van een lijst over: `[v for v in votes if ...]`, met een test van `v` na de `if`. Welke test klopt voor elke stem behalve overslaan?",
            "Controleer met de hand: `[\"agree\", \"pass\", \"agree\", \"disagree\", \"agree\"]` zonder de stem `\"pass\"` bevat vier stemmen, waarvan drie `\"agree\"`, en zo komt er `0.75` uit. Een verborgen geval is `share([\"agree\"])`: één stem, eens, en zo komt er `1.0` uit.",
            "`    counted = [v for v in votes if v != ___]`",
        ],
        why="`[v for v in votes if v != \"pass\"]` houdt elke stem behalve overslaan: alleen de stemmen voor en tegen tellen mee in het aandeel.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_common():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Gedeelde grond

        `common(shares, bar)` geeft de stellingen waar elke opiniegroep het minstens zo veel mee eens is als `bar`. `shares` is een dict met een dict per stelling: het aandeel eens in elke opiniegroep, zoals `{"A": 0.9, "B": 0.8, "C": 0.85}`. De loop gaat via `.items()` langs elke `statement` met de bijbehorende `by_group`, en voegt de stelling met `.append` toe aan `found` als de test klopt. Vervang de `...` door de test dat elke groep het minstens zo veel eens is als `bar`: dan haalt ook de groep met het kleinste aandeel de lat.

        De check roept `common(C.SHARES, 0.7)` aan, met als uitkomst `["S1", "S3"]`. Dan `common(C.SHARES, 0.5)`, met als uitkomst `["S1", "S3", "S5"]`. Dan meer gevallen, waaronder een aandeel precies op de lat, zoals `common(C.SHARES, 0.72)`.
        """),
        L.task("Laat de test kloppen als elke groep het minstens zo veel eens is als `bar`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_common():
    box_common = L.code_box("common", lines=7)
    box_common
    return (box_common,)


@app.cell(hide_code=True)
def check_common(box_common):
    result_common = L.check("common", box_common.value)
    result_common
    return (result_common,)


@app.cell(hide_code=True)
def hints_common():
    L.hints(
        "common",
        [
            "Het kleinste aandeel beslist: haalt de groep met het kleinste aandeel `bar`, dan haalt elke groep `bar`. `min` geeft het kleinste getal van een lijst, en `by_group.values()` geeft de aandelen van de groepen. Hoe vergelijk je dat kleinste aandeel met `bar`, zodat een aandeel precies op de lat meetelt?",
            "Controleer met de hand: S2 heeft de aandelen 0,95, 0,3 en 0,95; het kleinste aandeel is 0,3 en ligt onder 0,7, en zo is S2 geen gedeelde grond, ook al zijn twee groepen het sterk eens. Een verborgen geval is `common(C.SHARES, 0.72)`: het kleinste aandeel van S3 is precies 0,72, en minstens zo veel betekent dat S3 meetelt.",
            "`        if min(by_group.values()) >= ___:`",
        ],
        why="`min(by_group.values()) >= bar` klopt als de groep met het kleinste aandeel de lat nog haalt: dan haalt elke groep de lat, en is de stelling gedeelde grond.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_preferred():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Machine of bemiddelaar?

        `preferred(pairs)` geeft het aandeel mensen dat de stelling van de machine hoger beoordeelde dan de stelling van een menselijke bemiddelaar. `pairs` is een lijst met een paar per persoon: de beoordeling van de stelling van de machine en de beoordeling van de stelling van de bemiddelaar, elk van 1 tot 7, zoals `(6, 4)`. De loop haalt elk paar uit elkaar in `machine` en `mediator`, en telt 1 op bij `wins` als de test klopt. Vervang de `...` door de test dat de persoon de stelling van de machine hoger beoordeelde; gelijkspel is geen winst. De laatste regel deelt `wins` door het aantal mensen, `len(pairs)`, en rondt af op twee decimalen met `round`.

        De check roept `preferred([(6, 4), (3, 5), (7, 6), (4, 5), (5, 2)])` aan, met als uitkomst `0.6`. Dan `preferred([(2, 6), (5, 6), (6, 3)])`, met als uitkomst `0.33`. Dan meer lijsten, waaronder gelijke beoordelingen, zoals `preferred([(5, 5), (6, 4)])`.
        """),
        L.task("Laat de test kloppen als `machine` hoger is dan `mediator`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_preferred():
    box_preferred = L.code_box("preferred", lines=7)
    box_preferred
    return (box_preferred,)


@app.cell(hide_code=True)
def check_preferred(box_preferred):
    result_preferred = L.check("preferred", box_preferred.value)
    result_preferred
    return (result_preferred,)


@app.cell(hide_code=True)
def hints_preferred():
    L.hints(
        "preferred",
        [
            "Vergelijk de twee beoordelingen van één persoon: `machine` bevat de beoordeling van de stelling van de machine, en `mediator` de beoordeling van de stelling van de bemiddelaar. Welke vergelijking klopt alleen als het eerste getal groter is, en niet als de twee gelijk zijn?",
            "Controleer met de hand: in `[(2, 6), (5, 6), (6, 3)]` beoordeelde alleen de laatste persoon de stelling van de machine hoger, en zo komt er 1 van de 3 uit, `0.33`. Een verborgen geval is `preferred([(4, 4)])`: gelijkspel, en zo komt er `0.0` uit.",
            "`        if machine > ___:`",
        ],
        why="`machine > mediator` klopt alleen als de persoon de stelling van de machine hoger beoordeelde; gelijkspel telt voor geen van beide.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Oefening 4. Een AI aan tafel

    Een stad richt een burgerberaad op over camera's in de openbare ruimte, met leden gekozen door loting. Om tijd te besparen wil de stad een AI de gezamenlijke stelling van het burgerberaad laten opschrijven.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="Wat moet de stad doen?",
        options={
            "write": "De AI de definitieve aanbevelingen laten schrijven, want de AI is sneller dan de leden",
            "right": "De leden de tekst laten controleren, aanpassen en erover laten stemmen, in het openbaar zeggen wat de AI deed, en standpunten van minderheden zichtbaar houden",
            "simulate": "De loting vervangen door een AI-simulatie van wat de burgers denken",
            "liked": "Alleen de stelling publiceren met de meeste steun van de leden, want de populairste stelling laat het best zien wat het burgerberaad wil, en houdt het rapport voor de gemeenteraad kort",
        },
        correct="right",
        why={
            "right": "Goed: de AI bespaart tijd op de eerste versie, en de mensen houden het besluit. Wie hoort te kunnen zien welke delen van de stelling van de AI komen?",
            "write": "De leden zijn door loting gekozen om te beslissen; schrijft een AI de definitieve tekst, dan neemt de AI het besluit van de leden over. Aan wie legt de stad verantwoording af over de aanbevelingen?",
            "simulate": "Een loting geeft echte inwoners een stem; een simulatie raadt wat inwoners zouden zeggen, en niemand kan de simulatie vragen waarom. Wat zouden inwoners vinden van een besluit op basis van een simulatie?",
            "liked": "De populairste stelling kan verbergen dat een groep de stelling afwijst: gedeelde grond vraagt waar elke groep achter kan staan. Wat gebeurt er met de standpunten van een minderheid?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Vertrouwen, hype en publiek begrip](/course/open/soc-trust-and-hype?lang=nl) zag je dat mensen AI meer gebruiken dan vertrouwen, en dat vertrouwen hoort te passen bij wat een tool doet. Hier zag je drie manieren om mensen zelf over AI te laten beslissen: een burgerberaad gekozen door loting, een online gesprek met Polis dat zoekt naar gedeelde grond, en de Habermas-machine, een AI-bemiddelaar die opschrijft waar een groep het over eens is. Jouw `share` gaf 0,8 voor S1 en 0,17 voor S4, zonder overslaan. Jouw `common` vond twee van de zes stellingen waar elke groep bij 0,7 achter staat, terwijl het gemiddelde van de groepen er vier zou tellen. En jouw `preferred` liet zien dat de machine won bij 4 van de 6 mensen in groep 1, en bij minder mensen in de andere twee groepen. Dit is de laatste les van de basis van mens en maatschappij: van de geschiedenis van AI, via hoe mensen denken, het brein en hoe mens en AI samenwerken, naar recht, governance en AI in de samenleving. Voorbij de basis gaat elk van deze onderwerpen dieper.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_common, result_preferred, result_share):
    L.wrap_up(result_share, result_common, result_preferred, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
