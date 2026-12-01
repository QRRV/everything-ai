# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-deskilling. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-deskilling", "nl")
    C = L.checks   # drop en skill, de verzonnen endoscopisten en het verzonnen model van een vaardigheid, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_omission():
    quick_omission = L.choice(
        "quick-omission",
        question="Een inspecteur laat een defect onderdeel door omdat het geautomatiseerde hulpmiddel er geen melding van gaf. Welke fout is dat?",
        options={
            "commission": "Een commissiefout: een onterechte melding volgen",
            "right": "Een omissiefout: missen wat het hulpmiddel niet meldde",
            "alert": "Een onterechte melding",
            "neither": "Geen van beide, want het hulpmiddel maakte de fout, en een fout van het hulpmiddel is geen fout van de persoon",
        },
        correct="right",
        why={
            "right": "Goed: een omissiefout is een probleem missen omdat een geautomatiseerd hulpmiddel er geen melding van gaf. Dat gebeurt terwijl het hulpmiddel er is. In deze les kijk je naar een latere prijs: als een hulpmiddel een taak lang heeft gedaan, kunnen mensen de taak zelf slechter gaan doen.",
            "commission": "Een commissiefout is doen wat een geautomatiseerd hulpmiddel zegt, terwijl andere informatie laat zien dat het niet klopt. Hier zei het hulpmiddel niets. Welke fout is missen wat het hulpmiddel niet meldde? Zie [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl).",
            "alert": "Een onterechte melding is een melding zonder probleem, en hier was er helemaal geen melding. Wat miste de inspecteur, en waarom? Zie [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl).",
            "neither": "Het hulpmiddel miste het defecte onderdeel, en toch liet de inspecteur het onderdeel door: leunen op de stilte van het hulpmiddel is een fout van de persoon. Hoe heet deze fout? Zie [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl).",
        },
    )
    quick_omission
    return (quick_omission,)


@app.cell(hide_code=True)
def quick_check_load():
    quick_load = L.choice(
        "quick-load",
        question="Wanneer kwam automation bias het meest voor, volgens Raja Parasuraman en Dietrich Manzey (2010)?",
        options={
            "calm": "In een rustige dienst",
            "novice": "Alleen bij beginners in de taak",
            "right": "Als de werkdruk hoog is",
            "accountable": "Als mensen weten dat elke beslissing achteraf verantwoord moet worden",
        },
        correct="right",
        why={
            "right": "Goed: volgens Parasuraman en Manzey verschijnen de effecten vooral bij een hoge werkdruk. Een systeem dat werk van mensen overneemt verandert nog iets anders, zoals deze les laat zien: hoe vaak mensen het werk nog zelf doen.",
            "calm": "In een rustige dienst hebben mensen tijd om het hulpmiddel zelf te controleren. Wanneer verschenen de effecten het meest? Zie [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl).",
            "novice": "Volgens Parasuraman en Manzey komt automation bias voor bij zowel beginners als experts: ervaring beschermt niet. Wanneer kwam automation bias het meest voor? Zie [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl).",
            "accountable": "Verantwoording afleggen liet studenten juist minder fouten van beide soorten maken. Wanneer verschenen de effecten het meest? Zie [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl).",
        },
    )
    quick_load
    return (quick_load,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In vier endoscopiecentra in Polen gingen artsen een AI-systeem gebruiken dat poliepen aanwijst tijdens een coloscopie, een onderzoek van de dikke darm met een camera. Budzyń en collega's (2025) bekeken de coloscopieën zonder AI van 19 ervaren endoscopisten, met elk meer dan 2000 coloscopieën achter de rug, in de 3 maanden voor de komst van de AI en in de 3 maanden erna. Voor de komst van de AI vonden de endoscopisten minstens één adenoom, een gezwel dat kanker kan worden, in 28,4% van deze coloscopieën: 226 van de 795. Erna in 22,4%: 145 van de 648. Volgens de onderzoekers kan voortdurend werken met AI het percentage gevonden adenomen bij een gewone coloscopie zonder AI omlaag brengen. Dit percentage heet de adenoma detection rate (ADR): het deel van de coloscopieën met minstens één gevonden adenoom. Het onderzoek is observationeel, en andere veranderingen kunnen meespelen; de onderzoekers noemen het zelf een onderzoek om hypotheses op te leveren, niet om harde conclusies te trekken. Het advies van de onderzoekers aan artsen: AI kan meer vondsten opleveren, maar langdurig leunen op AI kan het eigen werk ongemerkt slechter maken. In [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl) maakten mensen fouten terwijl het hulpmiddel er was; hier komt de prijs pas als het hulpmiddel er niet is.

    **Een voorbeeld uit het dagelijks leven.** Je laat een navigatie-app elke rit leiden. Op een dag is de batterij van je telefoon leeg, in een deel van de stad waar je al vaak hebt gereden, en je merkt dat je de weg niet weet. Louisa Dahmani en Véronique Bohbot (2020) testten 50 automobilisten: meer gps-ervaring in het hele leven ging samen met een slechter ruimtelijk geheugen bij zelf de weg zoeken. Het onderzoek laat een verband zien, geen oorzaak.
    """)
    return


@app.cell(hide_code=True)
def predict_exam():
    guess_exam = L.guess(
        "exam",
        question="Hamsa Bastani en collega's (2025) lieten bijna duizend leerlingen van de middelbare school wiskunde oefenen, een deel met GPT-4 als hulp en een deel zonder. Met de gewone versie van de AI gingen de cijfers voor de oefenopgaven 48% omhoog. Daarna kwam een toets zonder AI. Hoe deden de leerlingen met oefening met deze AI het op de toets, vergeleken met leerlingen zonder AI? Antwoord voordat je verder leest.",
        options={
            "better": "Ongeveer 48% beter, net als bij het oefenen",
            "same": "Ongeveer even goed",
            "right": "Ongeveer 17% slechter",
            "solutions": "Beter, want oefenen met een AI die de opgaven oplost laat de leerlingen veel uitgewerkte oplossingen zien",
        },
        reveal="**Ongeveer 17% slechter.** Na het wegnemen van de AI scoorden de leerlingen slechter dan leerlingen zonder ooit toegang tot AI, schrijven Bastani en collega's: 17% lagere cijfers met GPT Base. Zonder vangrails gebruikten de leerlingen de AI als kruk, schrijven de onderzoekers. Een tweede versie met de naam GPT Tutor kreeg instructies om het leren te beschermen: deze versie moest de leerlingen met hints op weg helpen in plaats van de antwoorden te geven. Daarmee gingen de cijfers voor de oefenopgaven nog meer omhoog, met 127%, en op de toets deden de leerlingen met GPT Tutor het ongeveer even goed als de leerlingen zonder AI: de vangrails van GPT Tutor vingen de negatieve effecten op het leren grotendeels op.",
    )
    guess_exam
    return (guess_exam,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Gebruik het of je raakt het kwijt.** Lisanne Bainbridge (1983) schreef over de ironieën van automatisering: lichamelijke vaardigheden zakken weg zonder gebruik, vooral de fijne afstemming van kracht en timing. Een ervaren operator kan na lange tijd toezicht op een geautomatiseerd proces een onervaren operator geworden zijn. Met kennis gaat het net zo: kennis uit het langetermijngeheugen komt pas vlot terug bij vaak gebruik. En de persoon is het hardst nodig op de zeldzame dag dat het systeem faalt, zodat een beter systeem minder oefening overlaat: de laatste ironie is volgens Bainbridge misschien dat juist de meest geslaagde systemen, met zelden een ingreep van een mens, de grootste investering in de training van mensen vragen. Dat is **deskilling**: een vaardigheid kwijtraken doordat een AI-systeem het werk nu doet, zodat mensen het zelf niet meer goed kunnen of niet meer merken wanneer het systeem fout zit.

        **In de cockpit.** Stephen Casner en collega's (2014) lieten 16 piloten van luchtvaartmaatschappijen vliegen in een simulator van een Boeing 747-400. Met de hand vliegen ging nog goed: volgens de onderzoekers waren het scannen van de instrumenten en het besturen met de hand grotendeels intact, ook bij piloten met naar eigen zeggen weinig oefening. Het denkwerk van het vliegen hield minder goed stand. De onderzoekers zagen vaker en grotere problemen bij bijhouden waar het vliegtuig was zonder kaartscherm, beslissen welke navigatiestappen volgden, en een falend instrument herkennen. Bij een snelheidsmeter met foute waarden volgden 15 van de 16 piloten de meter tot de overtrekwaarschuwing afging. Piloten met meer afdwalende gedachten terwijl de automatisering vloog hadden meer van deze problemen. Het onderzoek testte elke piloot één keer, en laat een verband met oefening en aandacht zien, geen achteruitgang door de jaren heen. Een jaar eerder had de Federal Aviation Administration (FAA) de luchtvaartmaatschappijen al gewaarschuwd: voortdurend vliegen met de automatische piloot kan het vermogen van een piloot aantasten om het vliegtuig snel uit een ongewenste situatie te halen.

        **Ontwerpen voor behoud van de vaardigheid.** De FAA vroeg de luchtvaartmaatschappijen om te zorgen voor geschikte momenten waarop piloten met de hand vliegen, bijvoorbeeld bij een lage werkdruk. Voor coloscopie stelde een groep artsen en onderzoekers uit Rotterdam en Delft in een brief over het onderzoek voor om bewust oefening zonder AI in te plannen, en de resultaten met en zonder AI als aparte maten te volgen. Een systeem kan ook lesgeven in plaats van het werk te doen, zoals GPT Tutor met de hints. Krzysztof Gajos en Lena Mamykina (2022) zagen hetzelfde bij beslissingen over voeding. Met een aanbeveling van een AI plus uitleg namen mensen betere beslissingen dan zonder hulp, maar mensen leerden er niets van. Kregen mensen alleen de uitleg, zonder aanbeveling, en moesten mensen zelf beslissen, dan namen mensen betere beslissingen én leerden mensen erbij.

        De afbeelding volgt een verzonnen vaardigheid door de drie fasen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De vaardigheid klimt terwijl de persoon de taak met de hand doet, en zakt daarna naar een bodem terwijl het systeem de taak doet: het deel dat blijft. Op de dag dat het systeem faalt staat de vaardigheid dicht bij de bodem, juist wanneer de vaardigheid nodig is.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **deskilling** | dee-SKIL-ing | een vaardigheid kwijtraken doordat een AI-systeem het werk nu doet, zodat mensen het zelf niet meer goed kunnen of niet meer merken wanneer het systeem fout zit | `drop(before, after)` |
        """),
        L.watch_out("De vier endoscopisten, de coloscopieën en het model van de vaardigheid in de afbeeldingen zijn verzonnen door de course. Een echte vaardigheid volgt geen eenvoudige formule, en een daling van een percentage na de komst van een systeem kan ook andere oorzaken hebben, zoals andere patiënten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om uit te zoeken of mensen een vaardigheid kwijtraken aan een systeem, en om de vaardigheid te behouden:

    1. Meet hoe goed mensen de taak zonder het systeem doen, voor de komst van het systeem.
    2. Meet het opnieuw zonder het systeem, een tijd na de komst van het systeem, bij gevallen zoals de eerste.
    3. Vergelijk percentages, geen aantallen: het aantal gevallen kan per periode verschillen.
    4. Houd de resultaten met en zonder het systeem apart bij, zodat een daling zonder het systeem zich niet verstopt achter de hulp van het systeem.
    5. Plan regelmatig werk zonder het systeem, of laat het systeem hints geven in plaats van antwoorden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het onderzoek van Budzyń en collega's geeft aantallen: voor de komst van de AI hadden 226 van de 795 coloscopieën zonder AI een gevonden adenoom, en erna 145 van de 648. Delen maakt van elk aantal een percentage, als deel van 1, en `round(x, 3)` rondt een getal `x` af op 3 decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_rates():
    before = 226 / 795
    after = 145 / 648
    print(round(before, 3), round(after, 3))
    print(round(before - after, 2))
    print(round(1 - after / before, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het percentage daalde van 0,284 naar 0,224: met 0,06, of 6 procentpunt, en dat is ongeveer een vijfde van het eerste percentage (0,21). Het aantal coloscopieën met een vondst daalde met 81, van 226 naar 145, maar dat aantal zegt minder: na de komst van de AI waren er ook 147 coloscopieën zonder AI minder, omdat veel coloscopieën nu met AI gingen. Met AI was het percentage erna 25,3%: nog steeds onder de 28,4% van voor de AI, zonder AI. Vergelijk percentages, geen aantallen. In Oefening 1 reken je de daling van het percentage uit met een lijst per coloscopie. In Oefening 2 volg je een verzonnen vaardigheid die wegzakt terwijl een systeem het werk doet, en met oefening terugklimt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_drop():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoeveel daalde het percentage?

        `drop(before, after)` geeft hoeveel het percentage vondsten daalde: het deel van de coloscopieën met een vondst voor de komst van de AI, min dat deel erna. `before` heeft een 1 voor elke coloscopie van voor de komst van de AI waarbij de endoscopist een adenoom vond, en een 0 voor elke coloscopie zonder vondst; `after` heeft hetzelfde voor de coloscopieën zonder AI na de komst van de AI. De twee lijsten kunnen verschillend lang zijn. Na `import numpy as np` maakt `np.array` er de arrays `b` en `a` van. `.mean()` geeft het gemiddelde van een array: `np.array([1, 0, 0, 0]).mean()` geeft `0.25`, het deel enen. Vervang de `...`.

        De check roept `drop([1, 0, 1, 0], [1, 0, 0, 0])` aan, wat `0.25` moet geven. Daarna `drop([1, 1, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0])`, wat `0.125` moet geven, en `drop([0, 1, 0, 0], [1, 1, 0, 0])`, wat `-0.25` moet geven. Daarna perioden met minder coloscopieën na de komst van de AI dan eerst.
        """),
        L.task("Geef hoeveel het deel van de coloscopieën met een vondst daalde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_drop():
    box_drop = L.code_box("drop", lines=8)
    box_drop
    return (box_drop,)


@app.cell(hide_code=True)
def check_drop(box_drop):
    result_drop = L.check("drop", box_drop.value)
    result_drop
    return (result_drop,)


@app.cell(hide_code=True)
def hints_drop():
    L.hints(
        "drop",
        [
            "Elke vondst telt als 1 en elke coloscopie zonder vondst als 0, en zo is `b.mean()` het deel van de coloscopieën met een vondst voor de komst van de AI, en `a.mean()` het deel erna. Een daling is positief als het deel erna kleiner is. Welke van de twee komt eerst in de `return`?",
            "Controleer met de hand met `drop([1, 1, 0, 0], [1, 0])`: eerst hadden 2 van de 4 coloscopieën een vondst, een percentage van 0,5; erna 1 van de 2, ook 0,5. Het percentage daalde niet, ook al was er één vondst minder. De check verwacht hier `0.0`.",
            "`    return ___`",
        ],
        why="`b.mean() - a.mean()` trekt het tweede percentage af van het eerste. De aantallen van elkaar aftrekken, `b.sum() - a.sum()`, zegt hoeveel vondsten minder er waren, en dat verandert ook met het aantal coloscopieën. Dat verschil delen door `len(b)` geeft alleen het goede antwoord als beide perioden evenveel coloscopieën hebben.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_skill():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een vaardigheid die wegzakt

        `skill(practice, start, floor, forget, learn)` volgt een verzonnen vaardigheid maand voor maand, op een schaal van 0 tot 1. `practice` heeft een 1 voor elke maand waarin de persoon de taak met de hand doet, en een 0 voor elke maand waarin het systeem de taak doet. `start` is de vaardigheid aan het begin. In een maand met de hand klimt de vaardigheid `s` een deel `learn` van de afstand omhoog naar 1. In een maand met het systeem moet de vaardigheid een deel `forget` van de afstand omlaag zakken naar `floor`: het deel van de vaardigheid dat blijft. De `for`-loop gaat met `p` door de maanden, de `if` kiest het soort maand, en `levels.append(s)` voegt de vaardigheid na elke maand toe aan de lijst `levels`. Vervang de `...`.

        De check roept `skill([0, 0, 1], 1.0, 0.0, 0.5, 0.5)` aan, wat `[0.5, 0.25, 0.625]` moet geven. Daarna `skill([0, 1, 0, 1], 1.0, 0.0, 0.25, 0.5)`, wat `[0.75, 0.875, 0.65625, 0.828125]` moet geven, en `skill([1, 0, 0], 0.5, 0.0, 0.5, 0.5)`, wat `[0.75, 0.375, 0.1875]` moet geven. Daarna vaardigheden met een bodem boven 0.
        """),
        L.task("Laat de vaardigheid in een maand met het systeem naar de bodem zakken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skill():
    box_skill = L.code_box("skill", lines=11)
    box_skill
    return (box_skill,)


@app.cell(hide_code=True)
def check_skill(box_skill):
    result_skill = L.check("skill", box_skill.value)
    result_skill
    return (result_skill,)


@app.cell(hide_code=True)
def hints_skill():
    L.hints(
        "skill",
        [
            "De afstand van `s` omlaag naar `floor` is `s - floor`. Na een maand met het systeem is een deel `forget` van deze afstand weg, en blijft een deel `1 - forget` over. Bovenop wat komt deze rest in de nieuwe `s`?",
            "Controleer met de hand met `skill([0], 1.0, 0.5, 0.5, 0.5)`: de vaardigheid begint op 1,0 en de bodem ligt op 0,5, en zo zit de vaardigheid 0,5 boven de bodem. Met `forget` op 0,5 is na één maand de helft van deze afstand weg, en blijft er 0,25 boven de bodem over. De check verwacht hier `[0.75]`.",
            "`            s = ___`",
        ],
        why="`floor + (s - floor) * (1 - forget)` houdt het niet vergeten deel van de afstand boven `floor` over, en zet dat deel bovenop `floor`. `s * (1 - forget)` laat de vaardigheid helemaal naar 0 zakken, en dat klopt alleen als `floor` 0 is, zoals in de eerste gevallen van de check. `s + forget * (floor - s)` is dezelfde stap, geschreven als een stap naar `floor`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een plan voor het ziekenhuis

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien, en de vraag aan het begin.
    """)
    return


@app.cell(hide_code=True)
def choice_which_plan():
    choice_which = L.choice(
        "which",
        question="Een ziekenhuis gebruikt nu bij elke coloscopie een AI-systeem. Welk plan doet het meest om de eigen vaardigheid van de artsen te behouden, en om te merken wanneer de vaardigheid wegzakt?",
        options={
            "together": "Volg alleen het totale percentage vondsten, met en zonder AI samen",
            "right": "Plan regelmatig coloscopieën zonder AI, en volg het percentage met en zonder AI apart",
            "stop": "Stop met de AI",
            "experienced": "Niets, want artsen met elk meer dan 2000 coloscopieën hebben een vaardigheid die niet meer kan wegzakken",
        },
        correct="right",
        why={
            "right": "Goed: de brief over het onderzoek stelde voor om bewust oefening zonder AI in te plannen, en de resultaten met en zonder AI als aparte maten te volgen, en de FAA vroeg de luchtvaartmaatschappijen om momenten waarop piloten met de hand vliegen. In de afbeelding van Oefening 2: wat deed één maand op de vier met de hand met de vaardigheid?",
            "together": "Met en zonder AI samen kan de hulp van de AI een daling zonder AI verbergen: na de komst van de AI was het percentage met AI 25,3%, en zonder AI 22,4%. Welk van de twee getallen laat de eigen vaardigheid van de artsen zien?",
            "stop": "De AI helpt adenomen te vinden, en stoppen geeft deze hulp op. Een ander ontwerp hield bij GPT Tutor en in het onderzoek van Gajos en Mamykina zowel de betere resultaten als het leren vast. Is er een plan dat de AI en de vaardigheid allebei houdt?",
            "experienced": "De 19 endoscopisten in het onderzoek hadden elk meer dan 2000 coloscopieën gedaan, en toch daalde het percentage zonder AI. In de afbeelding van Oefening 2: waar gaat de vaardigheid heen zonder oefening, zelfs vanaf een hoog begin?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De machine volgen als de machine fout zit](/course/open/hai-automation-bias?lang=nl) maakten mensen commissiefouten en omissiefouten tijdens het werk met een hulpmiddel: het signaal van het hulpmiddel nam de plaats in van zelf kijken. Deskilling is een latere prijs: mensen doen de taak na maanden met het systeem slechter zonder het systeem, en merken ook minder vaak wanneer het systeem fout zit. In *Gaan mensen het gebruiken? Technology acceptance* kijk je naar wat er nog eerder komt: of mensen een systeem überhaupt gaan gebruiken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_drop, result_skill):
    L.wrap_up(result_drop, result_skill, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
