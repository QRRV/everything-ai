# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-consumer-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-consumer-law", "nl")
    C = L.checks   # personalized, unfair en backed, de zes winkels, de zeven praktijken, de vijf claims met de tests, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Dark patterns, nudges en manipulatie](/course/open/rai-dark-patterns?lang=nl) en [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pattern():
    quick_pattern = L.choice(
        "quick-pattern",
        question="Welk van deze ontwerpen is een dark pattern, en geen nudge?",
        options={
            "fruit": "Een kantine met het fruit op ooghoogte en de taart verder weg, waar iedereen de taart nog makkelijk kan pakken",
            "label": "Een label met het energieverbruik van een koelkast",
            "right": "Een reisverzekering, al aangevinkt bij het afrekenen, zodat je betaalt als je niet oplet",
            "reminder": "Een herinnering een dag voordat een rekening betaald moet zijn",
        },
        correct="right",
        why={
            "right": "Goed: een vinkje dat al aanstaat werkt tegen de persoon, door een keuze te verbergen. Welke wet van de EU verbiedt praktijken die tegen consumenten werken?",
            "fruit": "Fruit op ooghoogte stuurt openlijk, en de taart blijft makkelijk te pakken: een nudge. Welk ontwerp werkt tegen de persoon? Zie [Dark patterns, nudges en manipulatie](/course/open/rai-dark-patterns?lang=nl).",
            "label": "Een energielabel geeft informatie en laat de keuze vrij. Welk ontwerp verbergt een keuze? Zie [Dark patterns, nudges en manipulatie](/course/open/rai-dark-patterns?lang=nl).",
            "reminder": "Een herinnering helpt bij een al gemaakte keuze. Welk ontwerp werkt tegen de persoon? Zie [Dark patterns, nudges en manipulatie](/course/open/rai-dark-patterns?lang=nl).",
        },
    )
    quick_pattern
    return (quick_pattern,)


@app.cell(hide_code=True)
def quick_check_average():
    quick_average = L.choice(
        "quick-average",
        question="Wat laat dit programma zien?\n\n```python\nmonths = [44, 47, 45]\ntotal = 0\nfor users in months:\n    total = total + users\nprint(total / len(months) >= 45)\n```",
        options={
            "first": "`False`, omdat de eerste maand onder 45 ligt",
            "right": "`True`, omdat het gemiddelde, ongeveer 45,3, minstens 45 is",
            "total": "136, het totaal van de maanden",
            "error": "Een foutmelding, omdat `len` alleen de letters van een tekst telt en niet de items van een lijst",
        },
        correct="right",
        why={
            "right": "Goed: 136 / 3 is ongeveer 45,3, en dat is minstens 45. In deze les geeft de test van een AI-product goede en foute antwoorden: hoe maak je van het aantal goede antwoorden een percentage?",
            "first": "Het programma vergelijkt het gemiddelde van de drie maanden, en niet elke maand apart. Wat is 136 / 3? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
            "total": "`print` laat zien wat de vergelijking geeft, `True` of `False`, en niet het totaal. Is 136 / 3 minstens 45? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
            "error": "`len` telt ook de items van een lijst: hier 3. Wat is 136 / 3? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
        },
    )
    quick_average
    return (quick_average,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Dark patterns, nudges en manipulatie](/course/open/rai-dark-patterns?lang=nl) stuurde een ontwerp een keuze, soms tegen de persoon in; in [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl) gaven nieuwe EU-wetten plichten aan platforms en makers. Oudere regels beschermen iedereen die bij een bedrijf koopt: het consumentenrecht. Ook een winkel met AI valt onder deze regels, of de AI nu de prijzen bepaalt, een verkoop stuurt of zelf het product is. Op 25 september 2024 trad de Amerikaanse Federal Trade Commission op tegen vijf bedrijven, om claims over AI. In deze les controleer je of een winkel verschillende mensen verschillende prijzen geeft, of een praktijk volgens het EU-recht oneerlijk is, en of een test een claim over een AI-product onderbouwt.

    **Een voorbeeld uit het dagelijks leven.** Bij een marktkraam met goedkopere appels aan het eind van de dag betaalt elke koper hetzelfde: de prijs volgt het uur. Een kraam kan ook meer vragen zodra de verkoper een dure jas ziet: dan volgt de prijs de koper. Een webwinkel met een model kan het tweede doen zonder dat iemand het merkt.
    """)
    return


@app.cell(hide_code=True)
def predict_workado():
    guess_workado = L.guess(
        "workado",
        question="Workado verkocht een AI Content Detector en zei dat de detector in 98 procent van de gevallen klopte. De eigen ontwikkelaars hadden de detector ook getest. Welk deel van de door AI geschreven teksten buiten academisch schrijfwerk herkende de detector in de gegevens van de ontwikkelaars? Antwoord voordat je verder leest.",
        options={
            "claim": "98 procent, zoals Workado zei",
            "near": "Ongeveer 90 procent, iets minder dan beloofd",
            "most": "Ongeveer 75 procent: de meeste teksten, maar geen 98",
            "right": "Ongeveer 53 procent, weinig meer dan de helft",
        },
        reveal="**Ongeveer 53 procent, weinig meer dan de helft.** Volgens de gegevens van de eigen ontwikkelaars herkende de detector bij tekst buiten academisch schrijfwerk slechts 53,2 procent van de door AI geschreven teksten, terwijl de detector alleen op academische teksten was getraind. Chris Mufarrige van de FTC vond de detector niet beter dan een munt opgooien. In augustus 2025 maakte de FTC een bevel bekend: Workado mag zonder deugdelijk en betrouwbaar bewijs geen claims doen over wat de detector kan, en moet de klanten inlichten.",
    )
    guess_workado
    return (guess_workado,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Oude regels voor nieuwe middelen.** Het consumentenrecht beschermt mensen die bij een bedrijf kopen. Het consumentenrecht vraagt niet of een winkel AI gebruikt: het vraagt wat de winkel met de koper doet. Bij AI tellen drie vragen: is een praktijk oneerlijk, is een prijs gepersonaliseerd, en klopt een claim over AI? De afbeelding laat de regels van deze les zien, stand op 2 december 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Oneerlijke handelspraktijken.** De Europese richtlijn oneerlijke handelspraktijken van 11 mei 2005 begint met een verbod: oneerlijke handelspraktijken zijn verboden. Een praktijk is oneerlijk als de praktijk in strijd is met de vereisten van professionele toewijding, kortom onzorgvuldig is, en het economische gedrag van de gemiddelde consument wezenlijk verstoort of kan verstoren: beide voorwaarden moeten kloppen. Een praktijk gericht op kinderen of een andere duidelijk herkenbare kwetsbare groep consumenten wordt beoordeeld vanuit het gemiddelde lid van deze groep. Ook misleidende praktijken zijn oneerlijk: een praktijk is misleidend bij onjuiste informatie, en ook als de praktijk essentiële informatie voor de gemiddelde consument weglaat. Daarnaast bevat bijlage I een lijst met handelspraktijken die onder alle omstandigheden oneerlijk zijn. Daar staan onder andere in: valselijk beweren dat een product slechts zeer korte tijd beschikbaar is, wettelijke rechten van consumenten voorstellen als iets bijzonders van het aanbod van de handelaar, en valselijk beweren dat een product ziekten, stoornissen of misvormingen kan genezen. Zo is een valse afteltimer oneerlijk zonder verdere toets: de praktijk staat op de lijst.
        """),
        mo.md(r"""
        **Gepersonaliseerde prijzen.** Een gepersonaliseerde prijs is een prijs voor één persoon, op basis van gegevens over deze persoon, zoals de bezochte pagina's. Het advocatenkantoor Garrigues schreef in 2020 dat zo'n prijs niet te verwarren is met een dynamische prijs: een dynamische prijs beweegt mee met de vraag of het uur van de dag, voor iedereen tegelijk. Sinds 28 mei 2022 vraagt de Europese richtlijn consumentenrechten, na de wijziging door Richtlijn (EU) 2019/2161, iets van elke handelaar: consumenten horen te weten dat de aangeboden prijs is gepersonaliseerd op basis van geautomatiseerde besluitvorming. De regel verbiedt zulke prijzen niet: de regel vraagt om openheid. New York koos dezelfde weg: sinds 10 november 2025 moet een verkoper volgens de Algorithmic Pricing Disclosure Act naast zo'n prijs in hoofdletters melden dat een algoritme de prijs met je persoonsgegevens heeft bepaald, op straffe van 1.000 dollar per overtreding.
        """),
        mo.md(r"""
        **Valse claims over AI.** Ook voor een claim over AI geldt: de claim moet kloppen, en het bedrijf moet bewijs hebben. Op 25 september 2024 maakte de Amerikaanse Federal Trade Commission (FTC) Operation AI Comply bekend, vijf zaken tegen bedrijven met AI als middel om te misleiden, en de voorzitter, Lina M. Khan, zei dat AI geen uitzondering krijgt op de bestaande wetten. DoNotPay noemde de dienst de eerste robotadvocaat ter wereld, de FTC vond dat de dienst dat niet waarmaakte, en DoNotPay stemde in met een betaling van 193.000 dollar. Rytr verkocht een hulpmiddel dat recensies schreef voor de gebruikers, en volgens de FTC waren veel van deze recensies vals. AI washing heet het als een bedrijf een product meer of betere AI toedicht dan het product heeft. Op 18 maart 2024 beboette de Securities and Exchange Commission (SEC) twee beleggingsadviseurs, Delphia en Global Predictions, samen met 400.000 dollar om valse claims over het gebruik van AI; voorzitter Gary Gensler zei dat zulke AI washing beleggers schaadt.
        """),
        mo.md(r"""
        **Wat er in de EU aankomt.** De Digital Fairness Check van de Commissie van 3 oktober 2024 vond het Europese consumentenrecht nog steeds relevant en nodig, maar in de digitale omgeving slechts deels doeltreffend, en schatte de schade voor consumenten op 7,9 miljard euro per jaar. Op 11 november 2026 stelde de Commissie een Digital Fairness Act voor: een verordening in plaats van de richtlijn van 2005, met een algemeen verbod op dark patterns als oneerlijke handelspraktijk, en een verbod op gepersonaliseerde prijzen voor minderjarigen of op basis van kwetsbaarheden van consumenten, als zulke prijzen tot slechtere uitkomsten leiden. Volgens het voorstel vult de wet de AI Act aan met regels voor AI-hulpmiddelen in handen van consumenten. Op 2 december 2026 is de wet een voorstel: het Europees Parlement en de Raad moeten het nog eens worden.
        """),
        mo.md(r"""
        **Consumentenrecht in Python.** `C.SHOPS` bevat zes winkels, bedacht door de course, elk een lijst met bezoeken voor hetzelfde product: een dictionary met `"hour"`, `"profile"`, gelijk aan `"student"`, `"parent"` of `"retiree"`, en `"price"`, in euro. `C.BLACKLIST` is `["false limited time", "false cure", "rights as a feature"]`: drie punten van bijlage I, in de eigen woorden van de course. `C.PRACTICES` bevat zeven praktijken van winkels met AI, bedacht door de course, elk met `"name"`, `"kind"`, `"diligent"`, `True` als de praktijk aan de vereisten van professionele toewijding voldoet, en `"distorts"`, `True` als de praktijk de keuzes van de gemiddelde consument verstoort, zoals de course het beoordeelt. `C.CLAIMS` bevat vijf claims over AI-producten, bedacht door de course, elk met `"name"` en `"accuracy"`, het aandeel goede antwoorden dat de maker belooft, in procenten. `C.TESTS` bevat de uitkomsten van een test van elk product: voor elk antwoord `True` als het antwoord goed was, en `False` als het antwoord fout was.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **oneerlijke handelspraktijk** | oo-NEER-luh-ke HAN-dels-prak-teik | een praktijk van een bedrijf tegenover consumenten, verboden door het EU-recht: een praktijk op de lijst van bijlage I, een misleidende of agressieve praktijk, of een onzorgvuldige praktijk met een wezenlijke verstoring van de keuzes van de gemiddelde consument | `unfair(practice)` |
        | **gepersonaliseerde prijs** | ge-per-soo-naa-lie-ZEER-de PREIS | een prijs voor één persoon op basis van gegevens over deze persoon; in de EU moet de handelaar dat melden, en een prijs per uur van de dag, gelijk voor iedereen, is niet gepersonaliseerd | `personalized(visits)` |
        | **AI washing** | aa-IE WOS-sjing | misleidende claims doen over hoeveel AI een product gebruikt of wat de AI van het product kan, om klanten of beleggers te trekken | `backed(claim, results)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden: de Digital Fairness Act is een voorstel, en toezichthouders en rechters beoordelen elke praktijk en elke claim naar de eigen feiten. Zoek de actuele tekst op voordat je erop vertrouwt."),
        L.watch_out("De checks van de course zijn eenvoudiger dan de wet. Bijlage I heeft meer punten dan `C.BLACKLIST`, of een praktijk zorgvuldig is of keuzes verstoort vraagt een volledige beoordeling, en een claim vraagt deugdelijk en betrouwbaar bewijs, meer dan één test."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo toets je een winkel met AI aan het consumentenrecht, zoals de course het vereenvoudigt:

    1. Zoek de praktijk op in de lijst van bijlage I: staat de praktijk erin, dan is de praktijk oneerlijk, wat er verder ook klopt.
    2. Kijk anders of de praktijk misleidt, en of de praktijk onzorgvuldig is en de keuzes van de gemiddelde consument verstoort, of van het gemiddelde lid van een kwetsbare groep waar de praktijk op mikt.
    3. Vergelijk de prijzen voor verschillende mensen op hetzelfde moment: een prijs met verschillen tussen mensen is gepersonaliseerd, en de winkel moet dat melden.
    4. Toets elke claim over de AI aan tests op het soort gebruik waar de claim over gaat.
    5. Let op de datum: de Digital Fairness Act kan de regels veranderen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel laat zien: de bezoeken van atlas, de eerste winkel; de soorten van bijlage I naast pressure, de eerste praktijk; en de eerste claim met het aantal antwoorden in de test en de eerste drie uitkomsten. Voer de cel uit.
    """)
    return


@app.cell
def example_shop():
    print(C.SHOPS["atlas"])
    print(C.BLACKLIST, C.PRACTICES[0])
    print(C.CLAIMS[0], len(C.TESTS["detector"]), C.TESTS["detector"][:3])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Bij atlas betaalt de student om 9 uur 40 euro, `{'hour': 9, 'profile': 'student', 'price': 40}`, en de ouder ook; om 20 uur betalen beide 46 euro. De prijs beweegt mee met het uur, gelijk voor iedereen: geen gepersonaliseerde prijs. Pressure, `{'name': 'pressure', 'kind': 'pressure', 'diligent': False, 'distorts': True}`, staat niet in `['false limited time', 'false cure', 'rights as a feature']`, maar is onzorgvuldig en verstoort: oneerlijk volgens artikel 5, lid 2. De detector belooft 98 procent, en de test heeft 100 antwoorden. In Oefening 1 zegt `personalized` of een winkel verschillende profielen op hetzelfde uur verschillende prijzen geeft; in Oefening 2 zegt `unfair` of een praktijk oneerlijk is; in Oefening 3 zegt `backed` of een test een claim onderbouwt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_personalized():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Personaliseert de winkel de prijzen?

        `personalized(visits)` zegt of een winkel verschillende profielen op hetzelfde uur verschillende prijzen geeft, zoals de course het vereenvoudigt; `visits` is een lijst met bezoeken zoals in `C.SHOPS`. De functie loopt eerst langs elke `visit` van `visits` en verzamelt met `append` de prijzen van elk uur in de dictionary `prices`: `prices[hour]` is de lijst met prijzen van de profielen op het uur `hour`. Daarna loopt de functie langs elk `hour` van `prices`. Vervang de `...` door een voorwaarde die `True` is als de lijst `prices[hour]` meer dan één verschillende prijs bevat.

        De check roept `personalized(C.SHOPS["atlas"])` aan, en dat moet `False` geven. Daarna `personalized(C.SHOPS["bolt"])`, en dat moet `True` geven. Daarna `personalized(C.SHOPS["cove"])`, en dat moet `False` geven. Daarna volgen meer gevallen, onder andere met dawn, ember, fern, een lege lijst, en de bezoeken van een winkel in een andere volgorde.
        """),
        L.task("Laat `personalized` alleen `True` geven als twee profielen op hetzelfde uur verschillende prijzen zien."),
    ])
    return


@app.cell(hide_code=True)
def exercise_personalized():
    box_personalized = L.code_box("personalized", lines=12)
    box_personalized
    return (box_personalized,)


@app.cell(hide_code=True)
def check_personalized(box_personalized):
    result_personalized = L.check("personalized", box_personalized.value)
    result_personalized
    return (result_personalized,)


@app.cell(hide_code=True)
def hints_personalized():
    L.hints(
        "personalized",
        [
            "`prices[hour]` bevat de prijzen van het uur `hour`, één per bezoek. `set` houdt elke waarde van een lijst één keer over, en `len` telt wat er overblijft. Hoeveel verschillende prijzen heeft een uur nodig?",
            "Controleer met de hand met `personalized(C.SHOPS[\"cove\"])`: om 14 uur betalen de student, de ouder en de gepensioneerde elk 42 euro, één prijs bij drie bezoeken. De check verwacht dus `False`.",
            "`        if len(___(prices[___])) > ___:`",
        ],
        why="`len(set(prices[hour])) > 1` is `True` zodra een uur twee verschillende prijzen bevat. In de gevallen die de check als eerste laat zien verschillen de eerste en de laatste prijs van een uur zodra het uur verschillende prijzen heeft, dus valt een vergelijking van alleen deze twee prijzen pas op in de andere gevallen, zoals `personalized(C.SHOPS[\"fern\"])`, waar de gepensioneerde in het midden 48 euro betaalt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_unfair():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Is de praktijk oneerlijk?

        `unfair(practice)` zegt of de praktijk `practice` oneerlijk is volgens de richtlijn oneerlijke handelspraktijken, zoals de course het vereenvoudigt. In het vak is `BLACKLIST` gegeven, met dezelfde waarde als `C.BLACKLIST`. De functie geeft `True` als de soort van `practice` in `BLACKLIST` staat. Vervang de `...` door een voorwaarde die `True` is als `practice` onzorgvuldig is en de keuzes van de gemiddelde consument verstoort.

        De check roept `unfair(C.PRACTICES[0])` aan, en dat moet `True` geven. Daarna `unfair(C.PRACTICES[1])`, en dat moet `False` geven. Daarna `unfair(C.PRACTICES[2])`, en dat moet `True` geven. Daarna volgen meer gevallen, onder andere met upsell, cure, reminder en countdown.
        """),
        L.task("Laat `unfair` `True` geven bij een praktijk uit bijlage I, en verder alleen bij een onzorgvuldige praktijk met verstoring."),
    ])
    return


@app.cell(hide_code=True)
def exercise_unfair():
    box_unfair = L.code_box("unfair", lines=5)
    box_unfair
    return (box_unfair,)


@app.cell(hide_code=True)
def check_unfair(box_unfair):
    result_unfair = L.check("unfair", box_unfair.value)
    result_unfair
    return (result_unfair,)


@app.cell(hide_code=True)
def hints_unfair():
    L.hints(
        "unfair",
        [
            "`practice` bewaart onder `\"diligent\"` of de praktijk aan de vereisten van professionele toewijding voldoet, en onder `\"distorts\"` of de praktijk keuzes verstoort, allebei `True` of `False`. Welk woord maakt van `True` een `False`, en welk woord verbindt twee voorwaarden die allebei moeten kloppen?",
            "Controleer met de hand met `unfair(C.PRACTICES[1])`: default staat niet in bijlage I en verstoort keuzes, maar is zorgvuldig. De check verwacht dus `False`.",
            "`    return ___ practice[___] and practice[___]`",
        ],
        why="`not practice[\"diligent\"] and practice[\"distorts\"]` is alleen `True` als beide voorwaarden van artikel 5, lid 2, kloppen. In de gevallen die de check als eerste laat zien verstoort elke onzorgvuldige praktijk ook, dus valt het weglaten van de verstoring pas op in de andere gevallen, zoals `unfair(C.PRACTICES[3])`, upsell.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_backed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Onderbouwt de test de claim?

        `backed(claim, results)` zegt of de testuitkomsten `results` de claim `claim` onderbouwen, zoals de course het vereenvoudigt: het aandeel goede antwoorden, in procenten, is minstens de beloofde accuracy van de claim. De functie loopt langs elke `result` van `results`, en telt de goede antwoorden in `right`. Vervang de `...` door een voorwaarde die `True` is als het aandeel goede antwoorden in `results`, in procenten, minstens de accuracy van `claim` is.

        De check roept `backed(C.CLAIMS[0], C.TESTS["detector"])` aan, en dat moet `False` geven. Daarna `backed(C.CLAIMS[1], C.TESTS["translator"])`, en dat moet `True` geven. Daarna `backed(C.CLAIMS[2], C.TESTS["tagger"])`, en dat moet `True` geven. Daarna volgen meer gevallen, onder andere met tests van 50, 200, 2 en 10 antwoorden.
        """),
        L.task("Laat `backed` `True` geven als het aandeel goede antwoorden, in procenten, de beloofde accuracy haalt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_backed():
    box_backed = L.code_box("backed", lines=7)
    box_backed
    return (box_backed,)


@app.cell(hide_code=True)
def check_backed(box_backed):
    result_backed = L.check("backed", box_backed.value)
    result_backed
    return (result_backed,)


@app.cell(hide_code=True)
def hints_backed():
    L.hints(
        "backed",
        [
            "`right` telt de goede antwoorden, `len(results)` geeft het aantal antwoorden, en `claim[\"accuracy\"]` bevat het beloofde aandeel, in procenten. Hoe maak je van een aantal een percentage, en welk teken vraagt of een getal minstens een ander getal is?",
            "Controleer met de hand met `backed(C.CLAIMS[2], C.TESTS[\"tagger\"])`: 95 van de 100 antwoorden zijn goed, 95 procent, en de tagger belooft 95. De check verwacht dus `True`.",
            "`    return ___ * right / ___(results) >= claim[___]`",
        ],
        why="`100 * right / len(results) >= claim[\"accuracy\"]` vergelijkt het aandeel goede antwoorden, in procenten, met de claim. In de gevallen die de check als eerste laat zien heeft elke test 100 antwoorden, en daar is het aantal goede antwoorden gelijk aan het percentage. Een vergelijking van het aantal met de claim valt dus pas op in de andere gevallen, zoals `backed(C.CLAIMS[3], C.TESTS[\"reader\"])`, met 40 goede antwoorden van 50.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een prijs naar de koper

    Een klant ontdekt dat een webwinkel een vriend minder vroeg voor dezelfde jas.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een webwinkel laat een model elke prijs bepalen op basis van de door een klant bezochte pagina's. Op hetzelfde moment ziet een klant in Nederland 46 euro voor een jas, en een vriend 40 euro, en de winkel zegt niets over hoe de winkel de prijzen bepaalt. Wat zegt het Europese consumentenrecht, stand op 2 december 2026?",
        options={
            "right": "De winkel moet de klanten vertellen dat de prijs is gepersonaliseerd door geautomatiseerde besluitvorming",
            "free": "Niets: een winkel mag elke prijs vragen, en mag over de manier zwijgen",
            "ban": "De prijs is verboden, omdat de Digital Fairness Act elke gepersonaliseerde prijs verbiedt",
            "ai": "Alleen de AI Act geldt, omdat een model de prijs bepaalt, en de AI Act zet elk prijsmodel op de lijst van systemen met een hoog risico, dus doet het consumentenrecht niet mee",
        },
        correct="right",
        why={
            "right": "Goed: sinds 28 mei 2022 vraagt de richtlijn consumentenrechten om deze melding, en New York vraagt er ook om. Welk voorstel van 11 november 2026 zou verder gaan, voor minderjarigen en kwetsbare consumenten?",
            "free": "Een winkel mag de prijzen zelf bepalen, maar moet sinds 28 mei 2022 melden wanneer een prijs is gepersonaliseerd door geautomatiseerde besluitvorming. Welke richtlijn vraagt om deze melding?",
            "ban": "De Digital Fairness Act is een voorstel van 11 november 2026, en het voorstel richt zich op gepersonaliseerde prijzen voor minderjarigen of op basis van kwetsbaarheden, niet op elke gepersonaliseerde prijs. Wat vraagt de wet nu?",
            "ai": "Het consumentenrecht geldt, met welk hulpmiddel de prijs ook tot stand komt, en de AI Act maakt niet van elk prijsmodel een systeem met een hoog risico. Wat vraagt de richtlijn consumentenrechten?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Dark patterns, nudges en manipulatie](/course/open/rai-dark-patterns?lang=nl) stuurde een ontwerp een keuze tegen de persoon in; hier verbiedt het consumentenrecht zulke praktijken, met een lijst van praktijken die onder alle omstandigheden oneerlijk zijn. In [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl) gaven nieuwe wetten plichten aan platforms en makers; het consumentenrecht geeft oudere plichten aan elk bedrijf dat aan consumenten verkoopt. Met je `personalized` personaliseren bolt, ember en fern de prijzen, en verschuift atlas de prijs alleen met het uur. Met je `unfair` zijn pressure, rights, cure en countdown oneerlijk, drie daarvan door bijlage I. Met je `backed` haalt de detector de beloofde 98 procent niet, met 53 procent in de test, en kloppen de vier andere claims. In *Automatisch over mensen beslissen* weeg je af wanneer een besluit over mensen geautomatiseerd mag worden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_backed, result_personalized, result_unfair):
    L.wrap_up(result_personalized, result_unfair, result_backed, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
