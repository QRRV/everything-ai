# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-concepts-categories. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-concepts-categories", "nl")
    C = L.checks   # the 5-4 structure, the course's similarity and chance_a, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Vergeten en onthouden: Ebbinghaus, spreiden en overhoren](/course/open/cog-forgetting-curve?lang=nl) en [Vraag het de buren: k-nearest neighbors](/course/open/ml-knn?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_spacing():
    quick_spacing = L.choice(
        "quick-spacing",
        question="Je hebt vier uur om 40 woorden te leren voor een toets over een maand. Wat raadt het spreidingseffect aan?",
        options={
            "cram": "Eén sessie van vier uur, de dag voor de toets",
            "right": "Vier sessies van een uur, gespreid over de weken",
            "today": "Vandaag vier uur",
            "total": "Lees de woorden steeds opnieuw op één lange avond, omdat alleen de totale tijd telt",
        },
        correct="right",
        why={
            "right": "Goed: je onthoudt de woorden langer als je de uren over meerdere sessies spreidt dan als je even lang in één sessie leert. In deze les bewaart het geheugen voorbeelden, en zie je hoe mensen met voorbeelden nieuwe dingen indelen.",
            "cram": "Eén lange sessie vlak voor de toets is leren in één keer. Wat houdt langer stand: dezelfde tijd in één keer, of gespreid? Zie [Vergeten en onthouden: Ebbinghaus, spreiden en overhoren](/course/open/cog-forgetting-curve?lang=nl).",
            "today": "Vier uur achter elkaar, een maand voor de toets, laten de hele maand over om te vergeten. Wat levert spreiden op? Zie [Vergeten en onthouden: Ebbinghaus, spreiden en overhoren](/course/open/cog-forgetting-curve?lang=nl).",
            "total": "Bij dezelfde totale tijd maakt de verdeling verschil. Welke verdeling houdt langer stand? Zie [Vergeten en onthouden: Ebbinghaus, spreiden en overhoren](/course/open/cog-forgetting-curve?lang=nl).",
        },
    )
    quick_spacing
    return (quick_spacing,)


@app.cell(hide_code=True)
def quick_check_knn():
    quick_knn = L.choice(
        "quick-knn",
        question="Hoe classificeert k-nearest neighbors met k = 3 een nieuw voorbeeld?",
        options={
            "rule": "Met een geleerde regel per klasse",
            "mean": "Met de klasse waarvan het gemiddelde het dichtst bij ligt",
            "right": "Met een stemming van de 3 dichtstbijzijnde voorbeelden uit de training set",
            "all": "Het vergelijkt het voorbeeld met alle voorbeelden uit de training set en kiest de klasse met de meeste voorbeelden, dichtbij of ver weg",
        },
        correct="right",
        why={
            "right": "Goed: k-NN bewaart elk voorbeeld uit de training set en laat de dichtstbijzijnde stemmen. In deze les werkt een model van hoe mensen dingen indelen op dezelfde manier.",
            "rule": "k-NN leert geen regels: het bewaart de voorbeelden uit de training set. Welke voorbeelden beslissen? Zie [Vraag het de buren: k-nearest neighbors](/course/open/ml-knn?lang=nl).",
            "mean": "Een gemiddelde per klasse is een andere methode, en komt in deze les terug. Welke voorbeelden mogen stemmen bij k-NN? Zie [Vraag het de buren: k-nearest neighbors](/course/open/ml-knn?lang=nl).",
            "all": "Alleen de k dichtstbijzijnde voorbeelden stemmen; de verre voorbeelden tellen niet mee. Welke voorbeelden zijn dat bij k = 3? Zie [Vraag het de buren: k-nearest neighbors](/course/open/ml-knn?lang=nl).",
        },
    )
    quick_knn
    return (quick_knn,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Je hebt deze stoel nog nooit gezien, en toch weet je meteen dat het een stoel is. Mensen delen de hele dag dingen in soorten in, en een classifier doet hetzelfde. Hoe doen mensen dat? Niet met een lijst regels, blijkt: sommige leden van een soort zijn betere voorbeelden dan andere, en één niveau, zoals stoel, gaat makkelijker dan meubel. De psychologie heeft twee antwoorden op de vraag hoe iets nieuws een soort krijgt: vergelijk het met één typisch voorbeeld, het prototype, of met elk voorbeeld dat je onthoudt. Beide antwoorden komen terug in AI. In deze les leer je prototypes, het basisniveau en exemplaren kennen, en met Python reken je beide modellen door op een experiment uit 1978.

    **Een voorbeeld uit het dagelijks leven.** Een pinguïn is een vogel, en toch lijkt een mus een beter voorbeeld van een vogel.
    """)
    return


@app.cell(hide_code=True)
def predict_furniture():
    guess_furniture = L.guess(
        "furniture",
        question="In 1975 vroeg Eleanor Rosch aan 200 Amerikaanse studenten om op een schaal van 1 tot 7 te beoordelen hoe goed elk item op een lijst een voorbeeld van een meubel was. Stoel en bank kwamen bovenaan. Welke van deze kwam als laatste, op plaats 60? Antwoord voordat je erover nadenkt.",
        options={
            "seat": "Een tweezitsbank, een kleine bank voor twee",
            "lamp": "Een lamp",
            "right": "Een telefoon",
            "same": "Allemaal ongeveer gelijk, omdat alle items in een huis staan",
        },
        reveal="**Een telefoon.** Volgens de Engelstalige Wikipedia-pagina liep de lijst van stoel en bank op plaats 1, via een tweezitsbank (plaats 10) en een lamp (plaats 31), tot een telefoon op plaats 60. Sommige leden van een soort zijn betere voorbeelden dan andere.",
    )
    guess_furniture
    return (guess_furniture,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Regels of gelijkenis.** In de klassieke opvatting is een soort een lijst regels: iets hoort erbij als het aan alle regels voldoet. Ludwig Wittgenstein twijfelde daaraan bij spellen: zeg niet dat alle spellen iets gemeenschappelijks moeten hebben, omdat het woord anders niet zou passen. Wittgenstein zag in plaats daarvan een ingewikkeld netwerk van overlappende en kruisende gelijkenissen. De Engelstalige Wikipedia-pagina noemt dat familiegelijkenis: dingen horen bij elkaar door een reeks overlappende eigenschappen, niet door één eigenschap van alle leden van de soort.

        **Betere en slechtere voorbeelden.** Eleanor Rosch ontdekte dat de leden van een soort niet gelijk zijn, zoals in de gok hierboven: bij meubels kwamen stoel en bank bovenaan en een telefoon onderaan. Met Carolyn Mervis (1975) liet Rosch mensen de eigenschappen opschrijven van items uit zes soorten, zoals meubels, fruit en wapens. Elke eigenschap kreeg een score van 1 tot 20: het aantal items van de soort waarbij mensen de eigenschap noemden. De familiegelijkenis van een item was de som van de scores van alle eigenschappen van dat item. De volgorde op familiegelijkenis paste goed bij de volgorde op beoordeling: de rangcorrelatie, waarbij 1 dezelfde volgorde betekent, lag tussen 0,84 voor groenten en 0,94 voor wapens. Goede voorbeelden delen veel eigenschappen met de andere leden. In de **prototypetheorie** slaan mensen een soort op als één typisch voorbeeld met gemiddelde eigenschappen, en beoordelen mensen iets nieuws op hoeveel het op dat voorbeeld lijkt.

        **Het basisniveau.** Rosch en collega's (1976) keken naar niveaus, zoals meubel, stoel en keukenstoel. Volgens de auteurs gebeurt de meest basale indeling op één niveau. 200 studenten schreven eigenschappen op. Voor meubel deelden alle leden 3 eigenschappen, voor het niveau van stoel, tafel en lamp gemiddeld 9,0, en voor het niveau daaronder, zoals keukenstoel, 10,3. Van meubel naar stoel verdrievoudigt het aantal; van stoel naar keukenstoel groeit het aantal nauwelijks. Stoel ligt op het **basisniveau**: volgens de auteurs het algemeenste niveau waarop alle of bijna alle leden eigenschappen gemeen hebben. En een stoel is makkelijk te tekenen of voor te stellen, een meubel veel moeilijker. In één experiment moesten mensen een afbeelding herkennen na het horen van een naam: na de basisnaam ging het in 90% van de gevallen goed, na de specifiekere naam in 88%, zonder naam in 81% en na de algemene naam in 69%. Eén uitkomst verraste de auteurs: voor deze studenten waren boom, vogel en vis het basisniveau, en niet esdoorn, mus en zalm. Volgens Rosch en Mervis delen jonge kinderen dingen eerst op het basisniveau in.

        **Exemplaren.** Douglas Medin en Marguerite Schaffer (1978) stelden een model zonder samenvatting voor: mensen bewaren elk voorbeeld dat voorbijkwam, en vergelijken iets nieuws met alle voorbeelden. De gelijkenis van twee items is een product van één getal per eigenschap: 1 als een eigenschap gelijk is, en een getal tussen 0 en 1 als de eigenschap verschilt. Volgens de auteurs werken de eigenschappen vermenigvuldigend samen. Deze les gebruikt één getal `s` voor elke eigenschap: twee items met 2 verschillen hebben dan een gelijkenis van `s` × `s`, of `s ** 2`. Medin en Schaffer gaven elke eigenschap een eigen getal. Dan de keuze: het bewijs voor een soort is de som van de gelijkenissen met de bewaarde voorbeelden van de soort, gedeeld door de som van de gelijkenissen met alle bewaarde voorbeelden. Dat is de **exemplaartheorie**: ongeveer zoals k-nearest neighbors met elk voorbeeld als buur, waarbij een dichtbij voorbeeld zwaarder telt dan een ver voorbeeld.

        **Een test tussen de twee.** In het tweede experiment leerden mensen figuren indelen met vier eigenschappen: kleur, vorm, grootte en aantal. Schrijf elke figuur als vier cijfers: een 1 is de gewone waarde van A, een 0 de gewone waarde van B. Er waren vijf voorbeelden van A en vier van B; latere publicaties noemen dit het 5-4-schema. Het prototype van A is 1111 en het prototype van B is 0000, en geen van beide hoorde bij de voorbeelden:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Vergelijk 1110 (A1) en 1010 (A2). 1110 ligt dichter bij het prototype; volgens Medin en Schaffer ligt stimulus 4 minstens zo dicht bij het prototype als stimulus 7. Stimulus 4 is 1110 en stimulus 7 is 1010, in de eigen lezing van de les van de figuur. Volgens de auteurs voorspellen alle modellen met losse aanwijzingen (*independent cue models*) dat 1110 makkelijker te leren is dan 1010. Het exemplaarmodel voorspelde het omgekeerde: 1010 zou makkelijker zijn. De uitkomst paste bij het exemplaarmodel en niet bij de modellen met losse aanwijzingen: mensen vonden 1110 moeilijker dan 1010. In de toets daarna noemden mensen 1110 in 78% van de gevallen een A, en 1010 in 88%. Volgens de Engelstalige Wikipedia-pagina werkte het exemplaarmodel beter dan een groep theorieën waartoe de prototypetheorie hoorde. Het debat is niet voorbij: Smith en Minda vonden dat deelnemers meer prototypes dan exemplaren gebruikten.

        **In AI.** k-nearest neighbors bewaart elk voorbeeld uit de training set, net als het exemplaarmodel. In *Nu leren of later: de nearest centroid* bewaart de nearest centroid één gemiddelde per klasse: een prototype. In *Prototypical Networks for Few-shot Learning* (2017) doen Jake Snell, Kevin Swersky en Richard Zemel dat in een door een netwerk geleerde ruimte: elke klasse krijgt een prototype, en een nieuw voorbeeld krijgt de klasse van het dichtstbijzijnde prototype. Elk prototype is het gemiddelde van de embeddings van de voorbeelden van de klasse. De publicatie verwijst niet naar Rosch; de naam en het idee lijken op elkaar.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **prototypetheorie** | proo-too-TIE-pe-tee-oo-rie | de theorie dat mensen een begrip opslaan als één typisch voorbeeld met gemiddelde eigenschappen, zoals een merel voor "vogel", en een nieuw ding beoordelen op hoeveel het erop lijkt | `chance_a(item, ["1111"], ["0000"], s)` |
        | **basisniveau** | BAA-sis-nie-voo | het niveau in een rij van steeds algemenere soorten, zoals stoel tussen meubel en keukenstoel, waarop mensen dingen het makkelijkst benoemen, voor zich zien en leren: het algemeenste niveau waarop de leden nog veel eigenschappen delen | — |
        | **exemplaartheorie** | eks-em-PLAAR-tee-oo-rie | de theorie dat mensen een begrip opslaan als veel onthouden voorbeelden en een nieuw ding beoordelen op hoeveel het op alle onthouden voorbeelden lijkt, ongeveer zoals k-nearest neighbors | `chance_a(item, group_a, group_b, s)` |
        """),
        L.watch_out("Een prototype hoeft geen voorbeeld te zijn dat iemand gezien heeft. 1111 hoorde niet bij de negen geleerde voorbeelden, en toch geeft het exemplaarmodel met `s` = 0,5 het een kans op A van 0,766, hoger dan vier van de vijf voorbeelden van A. Een typisch item kan alleen uit voorbeelden al goed uitkomen."),
        L.watch_out("Een prototype betekent drie dingen. In de psychologie een typisch voorbeeld van een soort; in machine learning vaak het gemiddelde van een klasse; en in software en ontwerp een vroege versie van een product."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo reken je de kans op A uit met het exemplaarmodel:

    1. Schrijf elk item als een rij eigenschappen, hier vier cijfers 0 of 1.
    2. Tel voor het item en één bewaard voorbeeld de eigenschappen waarin het item en het voorbeeld verschillen.
    3. De gelijkenis is `s` tot de macht van dat aantal: 1 voor gelijke items, en bij elk verschil `s` keer zo klein.
    4. Tel de gelijkenissen met alle voorbeelden van A op, en met alle voorbeelden van B.
    5. Deel de som voor A door de som voor beide. Neem voor het prototypemodel één voorbeeld per soort: het prototype.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 tot en met 5 van het recept voor het item 1110, met één voorbeeld per soort, de prototypes 1111 en 0000, en `s` = 0,5: het prototypemodel. `!=` is waar als twee cijfers verschillen, en `**` verheft een getal tot een macht. Voer de cel uit.
    """)
    return


@app.cell
def example_prototype():
    item = "1110"
    proto_a = "1111"
    proto_b = "0000"
    s = 0.5
    apart_a = 0
    apart_b = 0
    for i in range(4):
        if item[i] != proto_a[i]:
            apart_a = apart_a + 1
        if item[i] != proto_b[i]:
            apart_b = apart_b + 1
    print(apart_a, apart_b)
    sim_a = s ** apart_a
    sim_b = s ** apart_b
    print(sim_a, sim_b, sim_a / (sim_a + sim_b))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    1110 verschilt van 1111 in `1` eigenschap en van 0000 in `3`: gelijkenissen van `0.5` en `0.125`, en een kans op A van `0.8`. Bij 1010 zijn beide aantallen 2 en beide gelijkenissen 0,25, en de kans is 0,5: het prototypemodel is zeker over 1110 en onzeker over 1010. In Oefening 1 schrijf je de gelijkenis als functie; in Oefening 2 tel je de gelijkenis op over alle negen voorbeelden.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_similarity():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Gelijkenis

        `similarity(a, b, s)` krijgt twee items `a` en `b`, teksten van nullen en enen van dezelfde lengte, en het getal `s`, en geeft de gelijkenis van de twee items terug. De loop `for i in range(len(a))` gaat langs de plaatsen, en `differ` telt de plaatsen waar de cijfers verschillen. Vervang de `...` door de gelijkenis.

        De check roept `similarity("1110", "1111", 0.5)` aan, wat `0.5` moet geven, `similarity("1010", "0000", 0.5)`, wat `0.25` moet geven, en `similarity("1110", "1110", 0.3)`, wat `1.0` moet geven. Daarna andere items en andere waarden van `s`, waaronder items van een andere lengte. De afbeelding laat je functie los op 1110 en op 1010 tegen elk van de negen voorbeelden, met `s` = 0,5.
        """),
        L.task("Schrijf de gelijkenis."),
    ])
    return


@app.cell(hide_code=True)
def exercise_similarity():
    box_similarity = L.code_box("similarity", lines=7)
    box_similarity
    return (box_similarity,)


@app.cell(hide_code=True)
def check_similarity(box_similarity):
    result_similarity = L.check("similarity", box_similarity.value)
    result_similarity
    return (result_similarity,)


@app.cell(hide_code=True)
def hints_similarity():
    L.hints(
        "similarity",
        [
            "Elk verschil vermenigvuldigt de gelijkenis met `s`: bij `differ` verschillen is dat `s`, `differ` keer met zichzelf vermenigvuldigd. `**` verheft een getal tot een macht.",
            "Reken na met `similarity(\"1010\", \"0000\", 0.5)`: de items verschillen op 2 plaatsen, en 0,5 × 0,5 is 0,25. Bij gelijke items is `differ` 0: wat is elk getal tot de macht 0?",
            "`    return ___`",
        ],
        why="`s ** differ` is 1 voor gelijke items en wordt bij elk verschil `s` keer zo klein: de vermenigvuldigende gelijkenis van Medin en Schaffer, met één `s` voor alle eigenschappen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chance():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De kans op A

        `chance_a(item, group_a, group_b, s)` geeft de kans dat het model `item` een A noemt: `group_a` en `group_b` zijn lijsten met de bewaarde voorbeelden van A en van B. `total_a` en `total_b` tellen de gelijkenissen van `item` met elk `example` van een groep op. `similarity` is gegeven: de versie van de course van Oefening 1. Vervang de `...` door de kans op A.

        De check roept `chance_a("1110", ["1111"], ["0000"], 0.5)` aan, wat `0.8` moet geven, `chance_a("1010", ["1111"], ["0000"], 0.5)`, wat `0.5` moet geven, en `chance_a("1010", ["1010", "1110"], ["1100", "0110"], 0.5)`, wat `0.75` moet geven. De eerste twee zijn het prototypemodel van het uitgewerkte voorbeeld. Daarna de negen voorbeelden van Medin en Schaffer, en andere groepen, waaronder groepen van verschillende grootte. De afbeelding laat je functie los met beide modellen, op de negen voorbeelden en op 1111.
        """),
        L.task("Schrijf de kans op A."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance():
    box_chance = L.code_box("chance", lines=9)
    box_chance
    return (box_chance,)


@app.cell(hide_code=True)
def check_chance(box_chance):
    result_chance = L.check("chance", box_chance.value)
    result_chance
    return (result_chance,)


@app.cell(hide_code=True)
def hints_chance():
    L.hints(
        "chance",
        [
            "Volgens Medin en Schaffer: de som van de gelijkenissen met de voorbeelden van A, gedeeld door de som van de gelijkenissen met alle voorbeelden. Schrijf dat met `total_a` en `total_b`, met haakjes om de som onder de streep.",
            "Reken na met het eerste geval: de som voor A is 0,5 en de som voor B is 0,125, en 0,5 van 0,625 is 0,8. Welke som komt boven de streep, en welke eronder?",
            "`    return ___`",
        ],
        why="`total_a / (total_a + total_b)` is het deel van alle gelijkenis dat naar A gaat: 0,5 als het item even veel op beide groepen lijkt, dicht bij 1 als het alleen op A lijkt. Het prototypemodel is dezelfde formule met één voorbeeld per groep: de prototypes.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_close():
    mo.md(r"""
    ### Oefening 3. Dicht bij het prototype, en toch moeilijk

    Gebruik je afbeelding van Oefening 1.
    """)
    return


@app.cell(hide_code=True)
def choice_close_cell():
    choice_close = L.choice(
        "close",
        question="Het exemplaarmodel geeft 1010 een hogere kans op A dan 1110, hoewel 1110 dichter bij het prototype 1111 ligt. Waarom komt 1110 lager uit?",
        options={
            "ones": "1010 heeft meer eigenschappen met de waarde 1 dan 1110",
            "right": "1110 verschilt in één eigenschap van twee voorbeelden van B, 1100 en 0110",
            "seen": "1110 hoort niet bij de vijf voorbeelden van A",
            "only_a": "Het exemplaarmodel vergelijkt een item alleen met de voorbeelden van A, en de voorbeelden van A liggen dichter bij 1010, omdat B niet meetelt",
        },
        correct="right",
        why={
            "right": "Goed: 1100 en 0110 geven 1110 elk een gelijkenis van 0,5, dus komt de som voor B van 1110 op 1,1875 tegen 0,875 voor 1010, terwijl beide sommen voor A 2,25 zijn. Welke items vonden mensen moeilijker om te leren?",
            "ones": "1010 heeft twee eigenschappen met de waarde 1, en 1110 heeft er drie. Waardoor is de som voor B van 1110 groter?",
            "seen": "1110 is A1, het eerste voorbeeld van A. Waardoor is de som voor B van 1110 groter dan de som voor B van 1010?",
            "only_a": "Beide sommen tellen mee: de kans is de som voor A als deel van de som voor beide groepen, en de sommen voor A zijn gelijk, 2,25. Waar komt het verschil vandaan?",
        },
    )
    choice_close
    return (choice_close,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Vergeten en onthouden: Ebbinghaus, spreiden en overhoren](/course/open/cog-forgetting-curve?lang=nl) hield het geheugen het geleerde vast en raakte het geleerde weer kwijt; het exemplaarmodel neemt aan dat elk voorbeeld in het geheugen blijft, en het prototypemodel bewaart alleen een samenvatting. Bij [Vraag het de buren: k-nearest neighbors](/course/open/ml-knn?lang=nl) stemden de dichtstbijzijnde voorbeelden; hier telt elk voorbeeld mee, de nabije zwaarder dan de verre. In *Leren als een kind: core knowledge, Piaget en Vygotski* zie je wat baby's al lijken te weten, en hoe kinderen leren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_close, result_chance, result_similarity):
    L.wrap_up(result_similarity, result_chance, choice_close)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
