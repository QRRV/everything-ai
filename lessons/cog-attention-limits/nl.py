# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-attention-limits. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-attention-limits", "nl")
    C = L.checks   # the made-up scenes, blinked and changed, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="Met de regel voor nabijheid begint een nieuwe groep waar twee buren meer dan een grens uit elkaar liggen. Hoeveel groepen vormen stippen op 0, 1, 5, 6 en 7 met grens 2?",
        options={
            "one": "Eén groep van alle vijf de stippen",
            "right": "Twee: 0 en 1, dan 5, 6 en 7",
            "five": "Vijf, één per stip",
            "three": "Drie, want elke stip na een grote afstand begint een groep, en 5, 6 en 7 komen allemaal na zo'n afstand",
        },
        correct="right",
        why={
            "right": "Goed: 0 en 1 liggen 1 uit elkaar, 1 en 5 liggen 4 uit elkaar, meer dan 2, en 5, 6 en 7 liggen elk 1 uit elkaar. In deze les draait de vraag om: wat missen mensen, ook als het in het zicht staat?",
            "one": "Van 1 naar 5 is de afstand 4, meer dan grens 2. Wat gebeurt er daar? Zie [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl).",
            "five": "Buren met afstand 1 blijven bij grens 2 in één groep. Waar is de enige afstand van meer dan 2? Zie [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl).",
            "three": "Alleen de stip direct na een grote afstand begint een groep; 6 en 7 staan dicht bij 5 en komen in de groep van 5. Hoeveel grote afstanden zijn er? Zie [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def quick_check_closure():
    quick_closure = L.choice(
        "quick-closure",
        question="Welk gestaltprincipe zegt dat mensen een complete vorm zien, ook als de omtrek openingen heeft?",
        options={
            "proximity": "Nabijheid: wat dicht bij elkaar staat, vormt een groep",
            "right": "Geslotenheid: een omtrek met openingen zie je als geheel",
            "similarity": "Gelijkheid: wat op elkaar lijkt, vormt een groep",
            "continuity": "Voortzetting: een lijn houdt de richting vast, dus volgt het oog de lijn rond een vorm tot de lijn sluit",
        },
        correct="right",
        why={
            "right": "Goed: bij geslotenheid maakt het oog een onvolledige vorm af. In deze les zie je het omgekeerde: het oog kan missen wat er helemaal is.",
            "proximity": "Nabijheid groepeert stippen dicht bij elkaar; over openingen in een omtrek zegt nabijheid niets. Welk principe vult de openingen in? Zie [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl).",
            "similarity": "Gelijkheid groepeert wat op elkaar lijkt. Door welk principe lees je een cirkel met openingen als één cirkel? Zie [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl).",
            "continuity": "Voortzetting gaat over lijnen die de richting vasthouden, zoals twee lijnen die elkaar kruisen. Welk principe maakt een onderbroken omtrek af? Zie [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl).",
        },
    )
    quick_closure
    return (quick_closure,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Het voelt alsof je alles ziet wat voor je staat. Toch komt alleen in je bewustzijn wat je aandacht eruit pikt, en de rest kan ongezien voorbijgaan, ook als het groot is en in het zicht staat. In deze les leer je drie grenzen van aandacht kennen: iets onverwachts missen terwijl je op iets anders let, een verandering tussen twee beelden missen, en een tweede doel missen dat vlak na een eerste komt. Met Python schrijf je een model van de derde grens, en een check die elke verandering tussen twee beelden vindt, iets wat een computer zonder enige aandacht doet.

    **Een voorbeeld uit het dagelijks leven.** Je zoekt je bril op een volle tafel, kijkt er recht naar, en ziet de bril toch niet, tot iemand ernaar wijst.
    """)
    return


@app.cell(hide_code=True)
def predict_gorilla():
    guess_gorilla = L.guess(
        "gorilla",
        question="In een onderzoek uit 1999 keken mensen naar een video en telden de passes van één team. Ondertussen liep iemand in een gorillapak door het beeld, negen seconden lang. Welk deel van de kijkers zag de gorilla niet? Antwoord voordat je verder leest.",
        options={
            "few": "Bijna niemand",
            "tenth": "Ongeveer één op de tien",
            "right": "Ongeveer de helft",
            "all": "Iedereen, want tellen kost alle aandacht van een kijker",
        },
        reveal="**Ongeveer de helft.** Volgens de APA Monitor zag de helft van de kijkers de persoon in het gorillapak niet. De persoon in het pak bleef staan, keek in de camera, sloeg zich op de borst en liep het beeld uit.",
    )
    guess_gorilla
    return (guess_gorilla,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Kijken is niet zien.** In een hoofdstuk van een open studieboek beschrijft de psycholoog Daniel Simons **inattentional blindness** als het verrassend niet opmerken van een onverwacht object of voorval, terwijl de aandacht op iets anders gericht is. In 1999 lieten Simons en Christopher Chabris proefpersonen tellen hoe vaak een basketbal tussen de spelers van één team werd doorgegeven, zonder op het andere team te letten (APA Monitor), en de volle helft van de kijkers miste daarbij de gorilla. Simons zegt het zo: kijken is niet hetzelfde als zien.

        **Een verandering missen.** Bij **change blindness** missen mensen een verandering, zelfs een grote. Volgens de APA Monitor zien mensen een verandering in het blikveld vaak niet, zolang de verandering gebeurt tijdens een oogbeweging of als het zicht op een andere manier even onderbroken is. In 1997 lieten Ronald Rensink, Kevin O'Regan en James Clark een beeld en een veranderde kopie om de beurt zien, met telkens een kort leeg scherm ertussen. Volgens de samenvatting van het onderzoek wordt het herkennen van veranderingen dan heel moeilijk, ook als de veranderingen groot zijn en steeds terugkomen. De conclusie: een verandering zien kost aandacht.

        **Een knipper van de aandacht.** In een onderzoek uit 1992 van Raymond, Shapiro en Arnell zochten mensen in een snelle stroom van items naar twee doelen; de items kwamen met 6 tot ongeveer 20 per seconde. Volgens de Engelstalige Wikipedia hebben mensen moeite een tweede doel in een snelle reeks op te merken als het 200 tot 500 milliseconden na het eerste komt: de **attentional blink**. Het onderzoek uit 1992 vond dat een doel slecht opgemerkt werd tussen 180 en 450 ms na het eerste doel, en goed direct na het eerste doel of later in de stroom. De onderzoekers schreven dat het is alsof waarneming en aandacht even knipperen.

        **Waarom dit telt.** Volgens Simons kan een kleine vertraging in het opmerken van iets onverwachts het verschil maken tussen een blikschade en een dodelijke botsing, en merkt een bestuurder aan de telefoon niet hoe afgeleid de bestuurder is. De APA Monitor noemt de luchtvaart en het autorijden.

        **En een computer?** Een programma kan twee beelden plek voor plek vergelijken en vindt dan elke verandering, groot of klein, zonder enige aandacht: het programma bekijkt elke plek, één voor één. In Oefening 2 schrijf je zo'n programma.

        De afbeelding toont de drie grenzen:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Inattentional blindness: drie gevulde stippen spelen elkaar de bal toe tussen drie open stippen, en een ster steekt langs een lijn het midden over. Change blindness: een beeld met drie vormen, dan een leeg kader, dan hetzelfde beeld met het vierkant veranderd in een driehoek. Attentional blink: een stroom van items langs een tijdlijn, met een eerste doel T1 en een tweede doel T2 dat 300 ms later komt, binnen het venster van 200 tot 500 ms.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **inattentional blindness** | in-e-TEN-sju-nul BLAIND-nes | een onverwacht object of voorval niet opmerken terwijl de aandacht op iets anders gericht is | |
        | **change blindness** | TSJEENDZJ BLAIND-nes | een verandering in een beeld niet opmerken, zelfs een grote, als het zicht even onderbroken is, zoals door een leeg scherm of een oogbeweging | `changed(before, after)` |
        | **attentional blink** | e-TEN-sju-nul BLINK | een tweede doel missen dat kort na een eerste komt in een snelle stroom, ongeveer 200 tot 500 milliseconden later | `blinked(gap)` |
        """),
        L.watch_out("Inattentional blindness is geen probleem van de ogen: de kijkers keken naar het beeld en misten toch wat de aandacht er niet uit pikte."),
        L.watch_out("Het venster van 200 tot 500 ms in deze les is een model met ronde getallen. Het onderzoek uit 1992 vond 180 tot 450 ms."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo bepaal je met het model of een tweede doel gemist wordt:

    1. Zoek de tijden van het eerste en het tweede doel in de stroom.
    2. Trek af: de tussentijd is de tijd van het tweede doel min de tijd van het eerste.
    3. Is de tussentijd minstens 200 en hoogstens 500 ms, dan zegt het model dat het tweede doel gemist wordt.
    4. Anders, dichter bij het eerste doel of later, wordt het tweede doel gezien.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 en 2 voor een stroom van 10 items per seconde, dus 100 ms per item, met het eerste doel op plek 3 en het tweede op plek 6: de tussentijd in milliseconden, en de eerste helft van de test van stap 3. Voer de cel uit.
    """)
    return


@app.cell
def example_gap():
    ms_per_item = 100
    first = 3
    second = 6
    gap = (second - first) * ms_per_item
    print(gap)
    print(gap >= 200)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het tweede doel komt `300` ms na het eerste: drie plekken van 100 ms. `True` zegt dat de tussentijd minstens 200 ms is; de andere helft van de test, hoogstens 500 ms, is aan jou in Oefening 1. In Oefening 2 laat je de tijd los en vergelijk je twee beelden plek voor plek.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_blinked():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De blink

        `blinked(gap)` krijgt `gap`, de tijd in milliseconden van het eerste doel tot het tweede, en geeft `True` terug als het model zegt dat het tweede doel gemist wordt: als `gap` van 200 tot en met 500 is. Vervang de `...` door deze test. `>=` betekent minstens, `<=` betekent hoogstens, en `and` maakt van twee vergelijkingen één vergelijking die alleen waar is als allebei waar zijn.

        De check roept `blinked(100)` aan, en dat moet `False` geven, want een doel vlak na het eerste wordt gezien. Daarna `blinked(300)`, dat `True` moet geven, en `blinked(700)`, dat `False` moet geven. Daarna andere tussentijden, waaronder de randen 200 en 500.
        """),
        L.task("Schrijf de test voor een tussentijd van 200 tot en met 500 milliseconden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blinked():
    box_blinked = L.code_box("blinked", lines=3)
    box_blinked
    return (box_blinked,)


@app.cell(hide_code=True)
def check_blinked(box_blinked):
    result_blinked = L.check("blinked", box_blinked.value)
    result_blinked
    return (result_blinked,)


@app.cell(hide_code=True)
def hints_blinked():
    L.hints(
        "blinked",
        [
            "`gap` is een aantal milliseconden. De test heeft twee delen: `gap` is minstens 200, en `gap` is hoogstens 500. Schrijf elk deel als vergelijking, en verbind de twee met `and`.",
            "Reken na met `blinked(700)`: 700 is minstens 200, maar niet hoogstens 500, dus is de hele test onwaar, en zegt het model dat het doel gezien wordt. De check verwacht `False`.",
            "`    return ___`",
        ],
        why="`gap >= 200 and gap <= 500` is alleen waar als beide vergelijkingen waar zijn: de tussentijd is minstens 200 en hoogstens 500 ms, binnen het venster van de blink.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_changed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat is er veranderd?

        `changed(before, after)` krijgt twee beelden van dezelfde grootte. Een beeld is een lijst rijen, en elke rij is een string van vormen: `"o"` een cirkel, `"s"` een vierkant, `"t"` een driehoek en `"."` niets. `before[r][c]` is de vorm op rij `r` en kolom `c`. `out` begint leeg; de loops `for r in range(len(before))` en `for c in range(len(before[r]))` gaan langs elke plek, en `out.append([r, c])` zet een plek in de lijst. Vervang de `...` door de test voor een verandering: de vorm op deze plek in `before` verschilt van de vorm op dezelfde plek in `after`. `!=` betekent verschilt van.

        De check roept `changed(["os", "t."], ["os", "tt"])` aan, en dat moet `[[1, 1]]` geven. Daarna `changed(["ot"], ["ot"])`, dat `[]` moet geven, want er is niets veranderd, en `changed(["o.", ".s"], ["s.", ".o"])`, dat `[[0, 0], [1, 1]]` moet geven. Daarna andere beelden, waaronder `BEFORE` en `AFTER`.
        """),
        L.task("Schrijf de test voor een plek waar de vorm in `before` verschilt van de vorm in `after`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_changed():
    box_changed = L.code_box("changed", lines=8)
    box_changed
    return (box_changed,)


@app.cell(hide_code=True)
def check_changed(box_changed):
    result_changed = L.check("changed", box_changed.value)
    result_changed
    return (result_changed,)


@app.cell(hide_code=True)
def hints_changed():
    L.hints(
        "changed",
        [
            "In de loops is `before[r][c]` de vorm op rij `r` en kolom `c` van het eerste beeld, en `after[r][c]` de vorm op dezelfde plek in het tweede. `!=` is waar als twee waarden verschillen.",
            "Reken na met `changed([\"os\", \"t.\"], [\"os\", \"tt\"])`: rij 0 is in beide beelden gelijk; in rij 1 staat op plek 0 in beide een `\"t\"`, en op plek 1 eerst een `\".\"` en daarna een `\"t\"`. De check verwacht `[[1, 1]]`.",
            "`            if ___:`",
        ],
        why="`before[r][c] != after[r][c]` is waar waar de twee beelden op dezelfde plek verschillende vormen hebben; de loops gaan langs elke plek, dus vindt de functie elke verandering, hoe klein ook, zonder enige aandacht.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Welke grens?

    Gebruik wat je weet over de drie grenzen.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Tijdens een telefoongesprek kijkt een bestuurder recht naar een kruispunt en ziet niet dat er een fietser het kruispunt op rijdt. Welke grens van aandacht past het best?",
        options={
            "change": "Change blindness",
            "right": "Inattentional blindness",
            "blink": "De attentional blink",
            "eyes": "Geen van de drie: de ogen waren gewoon te traag voor de fietser, want ogen hebben tijd nodig om te bewegen",
        },
        correct="right",
        why={
            "right": "Goed: de aandacht was bij het gesprek, en de fietser was onverwacht. Daniel Simons schrijft dat een bestuurder aan de telefoon niet merkt hoe afgeleid de bestuurder is. Welke van de drie grenzen laat een leeg scherm tussen twee beelden zien?",
            "change": "Change blindness gaat over het missen van een verandering tussen twee beelden, zoals met een leeg scherm ertussen; hier wisselde er niets. Waar was de aandacht mee bezig?",
            "blink": "De attentional blink gaat over een tweede doel binnen ongeveer een halve seconde na een eerste, in een snelle stroom. Waar was de aandacht mee bezig bij het kruispunt?",
            "eyes": "De bestuurder keek recht naar het kruispunt, en kijken is niet hetzelfde als zien. Wat pikte de aandacht er in plaats daarvan uit?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Het geheel zien: gestaltprincipes](/course/open/cog-gestalt?lang=nl) zag je hoe mensen delen van een beeld tot gehelen groeperen; hier zag je dat mensen een heel object, een grote verandering of een tweede doel kunnen missen als de aandacht ergens anders is. Je `changed` vond elke verandering door elke plek te vergelijken. In *Aandacht bij mensen en in neural networks* vergelijk je aandacht bij mensen met de attention van een transformer, iets anders onder dezelfde naam.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_blinked, result_changed):
    L.wrap_up(result_blinked, result_changed, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
