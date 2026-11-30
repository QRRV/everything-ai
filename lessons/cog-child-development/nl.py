# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-child-development. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-child-development", "nl")
    C = L.checks   # the made-up looking times, the course's ways, count_longer and by_luck, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_exemplar():
    quick_exemplar = L.choice(
        "quick-exemplar",
        question="Hoe bepaalt het exemplaarmodel de soort van een nieuw item?",
        options={
            "rule": "Met een lijst regels",
            "right": "Met de gelijkenis met elk bewaard voorbeeld van elke soort",
            "proto": "Met de afstand tot één typisch voorbeeld per soort",
            "first": "Met het eerste voorbeeld van elke soort dat in je opkomt, omdat het geheugen per soort één voorbeeld bewaart",
        },
        correct="right",
        why={
            "right": "Goed: het exemplaarmodel telt de gelijkenissen met alle bewaarde voorbeelden op. In deze les zie je wat baby's al lijken te weten, nog voordat baby's veel voorbeelden gezien hebben.",
            "rule": "Het exemplaarmodel bewaart geen regels: het bewaart voorbeelden. Met welke voorbeelden wordt een nieuw item vergeleken? Zie [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl).",
            "proto": "Eén typisch voorbeeld per soort is het prototypemodel. Waarmee vergelijkt het exemplaarmodel een nieuw item? Zie [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl).",
            "first": "Het exemplaarmodel neemt aan dat elk voorbeeld in het geheugen blijft. Welke voorbeelden tellen dan mee? Zie [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl).",
        },
    )
    quick_exemplar
    return (quick_exemplar,)


@app.cell(hide_code=True)
def quick_check_basic():
    quick_basic = L.choice(
        "quick-basic",
        question="Meubel, stoel en keukenstoel zijn drie niveaus van één hiërarchie. Welk niveau is het basisniveau?",
        options={
            "low": "Keukenstoel",
            "right": "Stoel, het niveau ertussen",
            "general": "Meubel, het algemeenste niveau",
            "none": "Geen: alle drie de niveaus zijn voor mensen even makkelijk te benoemen en voor te stellen",
        },
        correct="right",
        why={
            "right": "Goed: stoel is het algemeenste niveau waarop de leden nog veel eigenschappen delen. In deze les zie je dat kinderen al wat kennis lijken mee te brengen, nog voordat kinderen zulke woorden leren.",
            "low": "Keukenstoel heeft nauwelijks meer gedeelde eigenschappen dan stoel. Welk niveau is het algemeenste met nog veel gedeelde eigenschappen? Zie [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl).",
            "general": "De leden van meubel delen weinig eigenschappen: 3, in de studie van Rosch en collega's. Op welk niveau springt het aantal omhoog? Zie [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl).",
            "none": "Mensen benoemden één niveau makkelijker dan de andere, en zagen dat niveau makkelijker voor zich. Welk niveau? Zie [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl).",
        },
    )
    quick_basic
    return (quick_basic,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een baby van vijf maanden kan je niet vertellen wat de baby weet, en toch hebben psychologen manieren gevonden om het te vragen. Twee oude vragen gaan over mensen, en ook over machines: wat weet een baby al voordat de baby veel geleerd heeft, en hoe leert een kind daarna? Moet een lerend systeem leeg beginnen, of met wat ingebouwde kennis? Leer je beter alleen, of met hulp? In deze les leer je drie antwoorden uit de psychologie kennen: core knowledge, de stadia van Piaget en de hulp van Vygotski. Met Python tel je hoeveel baby's van een groep langer naar een onmogelijke gebeurtenis keken, en reken je uit hoe vaak toeval alleen er zoveel zou geven.

    **Een voorbeeld uit het dagelijks leven.** Volwassenen staren als een munt bij een goocheltruc verdwijnt. Baby's staren ook, naar onmogelijke gebeurtenissen.
    """)
    return


@app.cell(hide_code=True)
def predict_drawbridge():
    guess_drawbridge = L.guess(
        "drawbridge",
        question="In 1985 lieten Renée Baillargeon, Elizabeth Spelke en Stanley Wasserman baby's van ongeveer vijf maanden een scherm zien dat omhoog draaide als een ophaalbrug, met een verborgen doos erachter. Bij de ene gebeurtenis stopte het scherm bij de doos; bij de andere draaide het scherm door, dwars door de plek van de doos, alsof de doos er niet meer was. Naar welke gebeurtenis keken de baby's langer? Antwoord voordat je erover nadenkt.",
        options={
            "possible": "De gebeurtenis waarbij het scherm bij de doos stopte",
            "same": "Naar beide even lang",
            "right": "De gebeurtenis waarbij het scherm door de doos heen ging",
            "forgot": "Geen van beide: met vijf maanden vergeet een baby een doos zodra de doos verborgen is, dus zien de twee gebeurtenissen er hetzelfde uit",
        },
        reveal="**De gebeurtenis waarbij het scherm door de doos heen ging.** Volgens de publicatie keken de baby's duidelijk langer naar de onmogelijke dan naar de mogelijke gebeurtenis. De baby's verwachtten blijkbaar dat de doos het scherm zou tegenhouden.",
    )
    guess_drawbridge
    return (guess_drawbridge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Kijken als antwoord.** Baby's kunnen geen vragen beantwoorden, maar baby's kijken wel, en meestal langer naar iets verrassends. Dat geeft een methode, **verwachtingsschending**: toon een mogelijke en een onmogelijke gebeurtenis; kijken baby's langer naar de onmogelijke, dan verwachtten de baby's blijkbaar iets anders. In de studie van de gok (Renée Baillargeon, Elizabeth Spelke en Stanley Wasserman, 1985) draaide het scherm eerst steeds opnieuw 180 graden zonder doos erachter, tot elke baby er minder naar keek: volgens de publicatie een daling van de kijktijd met 50% of meer in 3 opeenvolgende rondes, vergeleken met de kijktijd van de baby in de eerste 3 rondes. Daarna stond er een doos achter het scherm:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Bij de mogelijke gebeurtenis stopte het scherm toen het scherm de verborgen doos bereikte; bij de onmogelijke gebeurtenis ging het scherm door, alsof de doos er niet meer stond. De 21 baby's waren tussen 4 maanden en 24 dagen en 5 maanden en 26 dagen oud, en volgens de publicatie keken de baby's duidelijk langer naar de onmogelijke dan naar de mogelijke gebeurtenis. De volle draai van 180 graden was de beweging waaraan de baby's gewend waren geraakt, en toch kreeg de volle draai de langere blik zodra de doos achter het scherm stond. Een controlegroep van 22 baby's zag dezelfde twee bewegingen zonder doos, en liet geen duidelijk verschil tussen de twee zien. De auteurs concludeerden dat baby's van 5 maanden al begrijpen dat een object blijft bestaan als het object verborgen is.

        **Core knowledge.** Voor Elizabeth Spelke en Katherine Kinzler (2007) wijzen zulke resultaten op **core knowledge**: volgens de auteurs rust het menselijk denken deels op vier systemen voor objecten, handelingen, aantallen en ruimte. De vier gaan over levenloze objecten en hoe objecten mechanisch op elkaar inwerken, over agents en de doelgerichte handelingen van agents, over verzamelingen en de getalsrelaties tussen verzamelingen (ordenen, optellen en aftrekken), en over plaatsen in de ruimte en de meetkundige relaties tussen plaatsen; de auteurs voegen er een vijfde systeem aan toe, voor sociale partners. Objecten volgen drie principes: cohesie (een object beweegt als één verbonden, begrensd geheel), continuïteit (een object beweegt langs een verbonden, vrije baan) en contact (objecten beïnvloeden elkaar niet op afstand). Een scherm breekt de principes als het scherm door een doos heen draait. Over aantallen schreef Karen Wynn (1992) dat baby's van 5 maanden de uitkomst van eenvoudige rekensommen met kleine aantallen voorwerpen kunnen uitrekenen.

        **De stadia van Piaget.** Jean Piaget zag kinderen zich in vier stadia ontwikkelen; de Engelstalige Wikipedia noemt het sensomotorische stadium, het preoperationele stadium, het concreet-operationele stadium en het formeel-operationele stadium. Het eerste loopt van de geboorte tot de taal. Het preoperationele stadium begint rond de leeftijd van twee jaar en duurt tot de leeftijd van zeven; het concreet-operationele stadium valt tussen 7 en 11 jaar; en het formeel-operationele stadium begint rond 11 jaar en is rond 14 à 15 jaar voltooid. In het concrete stadium begrijpt een kind conservatie: volgens de Engelstalige Wikipedia het besef dat een ander uiterlijk de basiseigenschappen van een stof niet verandert. Water uit een breed glas blijft in een hoog, smal glas evenveel, hoewel het water hoger staat. Volgens Piaget begrijpen baby's pas met acht tot twaalf maanden dat een helemaal verborgen object nog bestaat: maanden later dan de vijf maanden van de studie met de ophaalbrug.

        **Een veelzeggende fout.** In de A-niet-B-taak van Piaget verstopt een onderzoeker een aantrekkelijk speeltje onder doos A, binnen het bereik van de baby. De baby vindt het speeltje daar een paar keer. Dan verplaatst de onderzoeker het speeltje naar doos B, ook binnen makkelijk bereik. Volgens de Engelstalige Wikipedia zoeken baby's van 10 maanden of jonger meestal weer bij A, hoewel de baby's het speeltje naar B zagen gaan, en zoeken kinderen van 12 maanden of ouder meestal niet meer bij A. Piaget noemde dit verschijnsel de A-niet-B-fout. Er bestaan andere verklaringen: Linda Smith en Esther Thelen vonden dat de lengte van de wachttijd een van de cruciale onderdelen van de taak was, en een onderdeel waarop leeftijd invloed heeft.

        **De hulp van Vygotski.** Lev Vygotski keek naar wat een kind met hulp kan. De **zone van naaste ontwikkeling** is de afstand tussen wat een kind alleen kan en wat het kind kan met hulp van een volwassene of een vaardiger leeftijdgenoot; dat is de eigen omschrijving van de les van het idee uit de geschriften van Vygotski, in het Engels verschenen als *Mind in Society* (1978). Kan het kind een taak al alleen, dan is hulp niet nodig; is een taak ook met hulp te moeilijk, dan blijft de taak buiten bereik. De zone ligt ertussen.

        **Wanneer is een verschil groot genoeg?** Baby's verschillen, en één baby kan zonder enige reden langer naar de ene of naar de andere gebeurtenis kijken. Hoeveel baby's van een groep moeten langer naar de onmogelijke gebeurtenis kijken voordat toeval een slechte verklaring is? Neem toeval als een muntworp per baby: zonder voorkeur kijkt elke baby met een kans van een half langer naar de ene of naar de andere gebeurtenis. Dan is elk patroon van `n` baby's even waarschijnlijk, zoals LSL bij 3 baby's, met L voor een langere blik naar de onmogelijke gebeurtenis en S voor een kortere. Er zijn `2 ** n` patronen: 8 bij 3 baby's, 65.536 bij 16. `ways(n, j)` telt de patronen waarin precies `j` baby's langer kijken: bij 3 baby's 1, 3, 3 en 1, voor `j` van 0 tot 3. De kans dat minstens `k` van de `n` baby's bij toeval langer kijken is het aantal patronen met `k` of meer, gedeeld door `2 ** n`. De twee groepen van 16 baby's in deze les zijn verzonnen: met de doos keken 13 baby's langer naar de onmogelijke gebeurtenis, wat toeval geeft in 697 van de 65.536 patronen, ongeveer 1%; zonder de doos keken 9 baby's langer naar de volle draai, wat toeval in ongeveer 40% van de gevallen geeft.

        **In AI.** Alan Turing (1950) stelde voor om bij een kind te beginnen, in plaats van bij de volwassen geest: waarom zou je niet liever een programma maken dat de geest van een kind nabootst? Geef je dat programma daarna een passende opvoeding, dan krijg je volgens Turing het volwassen brein. Piloto en collega's (2022) gaven de methode van deze les aan een model, in *Intuitive physics learning in a deep-learning model inspired by developmental psychology*: een model met de bijnaam PLATO. In plaats van een kijktijd maten de onderzoekers verrassing als voorspelfout: voor elk beeld van een video berekenden de onderzoekers de voorspelfout van het model. PLATO leerde van in totaal 300.000 video's en liet het effect zien voor continuïteit, traagheid in een richting, het blijven bestaan van objecten, vastheid en onveranderlijkheid; bij modellen zonder objecten was het effect volgens de auteurs sterk verzwakt of afwezig. En Yoshua Bengio en collega's openden *Curriculum Learning* (2009) met de gedachte dat mensen en dieren veel beter leren als de voorbeelden niet in willekeurige volgorde komen, maar in een betekenisvolle volgorde, met geleidelijk meer en geleidelijk moeilijkere begrippen. Trainingsvoorbeelden van makkelijk naar moeilijk lijken op lesgeven in de zone van naaste ontwikkeling; de vergelijking is van de les zelf.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **verwachtingsschending** | fer-WACH-tings-sgen-ding | een methode om te achterhalen wat baby's verwachten: toon een mogelijke en een onmogelijke gebeurtenis; kijken baby's langer naar de onmogelijke, dan verwachtten de baby's blijkbaar iets anders | `count_longer(possible, impossible)` |
        | **core knowledge** | kor NOL-letsj | een klein stel basissystemen voor objecten, aantallen, plaatsen en andere agents die baby's al heel vroeg lijken te hebben, en waarop later leren voortbouwt | — |
        | **zone van naaste ontwikkeling** | ZOO-ne fan NAAS-te ont-WIK-ke-ling | de afstand tussen wat een kind alleen kan en wat het kind kan met hulp van een volwassene of een vaardiger leeftijdgenoot: de zone waarin hulp verschil maakt, naar Lev Vygotski | — |
        """),
        L.watch_out("Een langere blik laat zien dat een gebeurtenis voor de baby anders is, niet wat de baby erover denkt. De controlegroep neemt één twijfel weg: zonder de doos kreeg de volle draai geen duidelijk langere blik, dus verklaart de beweging alleen de langere blik met de doos niet."),
        L.watch_out("Een kans van ongeveer 1% bij toeval maakt het resultaat niet 99% zeker. De kans zegt hoe zeldzaam 13 van de 16 zou zijn als baby's helemaal geen voorkeur hadden; een volgende stap is de vraag of de baby's de doos begrepen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo beoordeel je een resultaat met kijktijden:

    1. Vergelijk voor elke baby de kijktijden bij de mogelijke en de onmogelijke gebeurtenis.
    2. Tel de baby's met een langere blik naar de onmogelijke gebeurtenis: `k` van de `n`.
    3. Neem toeval als een muntworp per baby: alle `2 ** n` patronen van `n` baby's zijn even waarschijnlijk.
    4. Tel de patronen met `k` of meer baby's met een langere blik op: `ways(n, j)` voor elke `j` van `k` tot `n`.
    5. Deel door `2 ** n`: de kans op zo'n resultaat bij toeval. Hoe kleiner de kans, hoe slechter toeval het resultaat verklaart.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Het recept voor 3 baby's, met de hand: de tijden bij de mogelijke gebeurtenis in `before`, bij de onmogelijke gebeurtenis in `after`, en de 8 patronen uitgeschreven met L en S. `>` is waar als het linkergetal groter is. Voer de cel uit.
    """)
    return


@app.cell
def example_patterns():
    before = [12, 9, 15]
    after = [18, 14, 13]
    k = 0
    for i in range(3):
        if after[i] > before[i]:
            k = k + 1
    print(k)
    patterns = ["SSS", "SSL", "SLS", "SLL", "LSS", "LSL", "LLS", "LLL"]
    as_many = 0
    for p in patterns:
        hits = 0
        for c in p:
            if c == "L":
                hits = hits + 1
        if hits >= k:
            as_many = as_many + 1
    print(as_many, len(patterns), as_many / len(patterns))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `2` van de 3 baby's keken langer naar de onmogelijke gebeurtenis. `4` van de `8` patronen hebben 2 of meer L's, SLL, LSL, LLS en LLL, dus geeft toeval de helft van de keren zo'n resultaat: `0.5`. Met 3 baby's is geen enkel resultaat zeldzaam: zelfs LLL komt één keer op 8 voor. In Oefening 1 tel je de baby's in een functie; in Oefening 2 reken je de kans uit voor 16 baby's, met 65.536 patronen: te veel om uit te schrijven.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie keek langer?

        `count_longer(possible, impossible)` krijgt twee lijsten met kijktijden in seconden: `possible[i]` en `impossible[i]` zijn de tijden van baby `i`. De loop `for i in range(len(possible))` gaat langs de baby's, en `count` telt de baby's met een langere blik naar de onmogelijke gebeurtenis; een baby met even lange blikken naar beide telt niet mee. Vervang de `...` door de voorwaarde.

        De check roept `count_longer([12, 9, 15], [18, 14, 13])` aan, wat `2` moet geven, `count_longer([20, 11, 16, 9], [26, 10, 21, 17])`, wat `3` moet geven, en `count_longer([8, 14], [7, 12])`, wat `0` moet geven. Daarna andere groepen, waaronder de twee verzonnen groepen van 16 baby's, een lege groep en baby's met even lange blikken naar beide gebeurtenissen. De afbeelding laat je functie los op elke baby van de twee groepen, en op elke groep als geheel.
        """),
        L.task("Schrijf de voorwaarde waaronder een baby meetelt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=7)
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
            "Baby `i` telt mee als de tijd in `impossible[i]` groter is dan de tijd in `possible[i]`. `>` is waar als het linkergetal groter is.",
            "Reken na met het eerste geval: 18 tegen 12 en 14 tegen 9 zijn langere blikken naar de onmogelijke gebeurtenis, en 13 tegen 15 niet, dus tellen 2 baby's mee. Moet een baby met 10 en 10 meetellen?",
            "`        if ___:`",
        ],
        why="`impossible[i] > possible[i]` is alleen waar als baby `i` langer naar de onmogelijke gebeurtenis keek: gelijke tijden tellen niet mee, en een langere blik naar de mogelijke gebeurtenis ook niet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_luck():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Kan het toeval zijn?

        `by_luck(k, n)` geeft de kans dat bij toeval minstens `k` van `n` baby's langer naar de onmogelijke gebeurtenis kijken. `ways(n, j)` is gegeven: het aantal patronen van `n` baby's waarin precies `j` baby's langer kijken. De loop `for j in range(k, n + 1)` gaat langs elke `j` van `k` tot `n`, en `total` telt de patronen op. Vervang de `...` door de kans.

        De check roept `by_luck(13, 16)` aan, wat `0.0106353759765625` moet geven, `by_luck(9, 16)`, wat `0.4018096923828125` moet geven, en `by_luck(0, 16)`, wat `1.0` moet geven. Daarna andere waarden van `k` en `n`, waaronder de 3 baby's van het uitgewerkte voorbeeld en een `k` groter dan `n`. De afbeelding laat je functie los voor elke `k` van 0 tot 16, met 16 baby's.
        """),
        L.task("Schrijf de kans bij toeval."),
    ])
    return


@app.cell(hide_code=True)
def exercise_luck():
    box_luck = L.code_box("luck", lines=6)
    box_luck
    return (box_luck,)


@app.cell(hide_code=True)
def check_luck(box_luck):
    result_luck = L.check("luck", box_luck.value)
    result_luck
    return (result_luck,)


@app.cell(hide_code=True)
def hints_luck():
    L.hints(
        "luck",
        [
            "Een kans is een deel van alle patronen: de patronen met `k` of meer, het getal in `total` na de loop, gedeeld door het aantal van alle patronen van `n` baby's. Elke baby verdubbelt dat aantal, en `**` verheft een getal tot een macht.",
            "Reken na met 3 baby's en `k` = 2: `total` is 3 + 1 = 4, 3 baby's hebben 8 patronen, en 4 van de 8 is 0,5. Hoeveel patronen hebben 16 baby's?",
            "`    return ___`",
        ],
        why="`total / 2 ** n` is het deel van alle `2 ** n` patronen waarin `k` of meer baby's langer kijken: de kans op zo'n resultaat als geen enkele baby een voorkeur had.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_zone():
    mo.md(r"""
    ### Oefening 3. Hulp op de goede plek

    Gebruik het idee van Vygotski.
    """)
    return


@app.cell(hide_code=True)
def choice_zone_cell():
    choice_zone = L.choice(
        "zone",
        question="Een kind maakt zonder hulp een puzzel van 12 stukjes, met hulp van een ouder een puzzel van 24 stukjes, en een puzzel van 100 stukjes lukt ook met hulp niet. Welke puzzel ligt in de zone van naaste ontwikkeling?",
        options={
            "alone": "De puzzel van 12 stukjes, zonder hulp gemaakt",
            "right": "De puzzel van 24 stukjes, met hulp van de ouder",
            "hard": "De puzzel van 100 stukjes, omdat de moeilijkste taak het meest leert",
            "all": "Alle drie, omdat de zone elke taak van een kind omvat, of het kind de taak nu alleen maakt, met hulp of helemaal niet",
        },
        correct="right",
        why={
            "right": "Goed: de zone ligt tussen wat het kind alleen kan en wat het kind met hulp kan. Welke puzzel komt in de zone zodra het kind 24 stukjes alleen kan?",
            "alone": "Deze puzzel maakt het kind zonder hulp. Waar maakt hulp verschil?",
            "hard": "Ook met hulp lukt deze puzzel het kind niet. Welke taak lukt met hulp, en nog niet alleen?",
            "all": "De zone is een deel van alle taken: wat een kind nog niet alleen kan, maar wel met hulp. Welke puzzel is dat?",
        },
    )
    choice_zone
    return (choice_zone,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Begrippen indelen: prototypes en exemplaren](/course/open/cog-concepts-categories?lang=nl) deelden mensen nieuwe dingen in met geleerde voorbeelden; baby's van vijf maanden lijken al iets van objecten te verwachten voordat de baby's veel voorbeelden gezien hebben, en kinderen leren meer met de juiste hulp. In *Lezen is voorspellen: surprisal en garden-path sentences* zie je hoe lezers het volgende woord voorspellen, en hoe een moeilijk te voorspellen woord langer duurt om te lezen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_zone, result_count, result_luck):
    L.wrap_up(result_count, result_luck, choice_zone)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
