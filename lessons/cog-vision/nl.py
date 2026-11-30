# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-vision. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-vision", "nl")
    C = L.checks   # the made-up patches, images and filters, respond and scan, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Zintuigen, en het combineren daarvan](/course/open/cog-senses?lang=nl), en één over [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_weights():
    quick_weights = L.choice(
        "quick-weights",
        question="Zien en voelen schatten allebei de hoogte van een richel, en de twee hebben elk een spreiding van 2 mm. Welk deel van de weging krijgt zien bij cue combination?",
        options={
            "all": "1: zien wint altijd",
            "right": "0,5: beide zintuigen zijn even betrouwbaar",
            "eighty": "0,8, zoals in het voorbeeld met een spreiding van 1 mm voor zien",
            "heights": "Dat hangt af van de twee hoogtes: de grootste hoogte krijgt de grootste weging, wat de spreidingen ook zijn",
        },
        correct="right",
        why={
            "right": "Goed: gelijke spreidingen geven gelijke betrouwbaarheden, elk 1 gedeeld door 4, dus krijgt elk zintuig de helft van de weging. In deze les volg je één zintuig, zien, van het oog tot in het brein.",
            "all": "Bij cue combination volgen de wegingen de betrouwbaarheden, niet het zintuig. Wat zijn de betrouwbaarheden van twee zintuigen met dezelfde spreiding? Zie [Zintuigen, en het combineren daarvan](/course/open/cog-senses?lang=nl).",
            "eighty": "De 0,8 kwam van een spreiding van 1 mm voor zien tegen 2 mm voor voelen. Wat verandert er als beide een spreiding van 2 mm hebben? Zie [Zintuigen, en het combineren daarvan](/course/open/cog-senses?lang=nl).",
            "heights": "De wegingen komen alleen uit de spreidingen: 1 gedeeld door het kwadraat van elke spreiding, als deel van de twee samen. Wat geven twee gelijke spreidingen? Zie [Zintuigen, en het combineren daarvan](/course/open/cog-senses?lang=nl).",
        },
    )
    quick_weights
    return (quick_weights,)


@app.cell(hide_code=True)
def quick_check_map():
    quick_map = L.choice(
        "quick-map",
        question="Een filter van 3 bij 3 schuift over een afbeelding van 6 bij 6 pixels, naar elke plek waar het filter past. Hoe groot is de feature map?",
        options={
            "six": "6 bij 6, even groot als de afbeelding",
            "right": "4 bij 4: 6 - 3 + 1 plekken in elke richting",
            "three": "3 bij 3, de grootte van het filter",
            "nine": "9 getallen, één voor elke weight van het filter, hoe groot de afbeelding ook is",
        },
        correct="right",
        why={
            "right": "Goed: het filter past op 4 plekken in elke richting, dus heeft de feature map 4 rijen van 4 getallen. In deze les is zo'n filter een model van een cel in de visuele schors.",
            "six": "Aan de rand van de afbeelding past het filter van 3 bij 3 niet meer. Op hoeveel plekken past het filter in een rij van 6 pixels? Zie [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl).",
            "three": "De feature map heeft één getal voor elke plek waar het filter past, niet één per pixel van het filter. Op hoeveel plekken past het filter in elke richting? Zie [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl).",
            "nine": "De 9 weights worden op elke plek gedeeld; de feature map krijgt één getal per plek. Hoeveel plekken zijn er? Zie [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl).",
        },
    )
    quick_map
    return (quick_map,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Je doet je ogen open en ziet een kopje op tafel, geen miljoenen lichtpuntjes. Tussen het licht dat in je oog valt en het woord "kopje" liggen een paar stappen in het brein. De eerste stappen zijn gevonden door losse cellen in de visuele schors te meten, en juist deze stappen namen convolutional networks over. In deze les maak je kennis met de visuele schors, eenvoudige cellen en de ventrale stroom. Met Python bouw je een model van een eenvoudige cel, een klein filter, en schuif je het filter over een afbeelding om te zien waar de cel reageert.

    **Een voorbeeld uit het dagelijks leven.** Lees de letter A op deze pagina. Voordat je weet dat het een A is, pikt je brein de delen op: twee schuine streken en een horizontale. Die eerste stap doen cellen die elk op een rand onder één hoek reageren.
    """)
    return


@app.cell(hide_code=True)
def predict_orientation():
    guess_orientation = L.guess(
        "orientation",
        question="Hubel en Wiesel maten losse cellen in de visuele schors van katten, terwijl een spleet licht onder verschillende hoeken scheen. Wat vonden de twee onderzoekers voor een gewone cel? Antwoord voordat je verder leest.",
        options={
            "any": "De cel reageerde op elke hoek even sterk, zolang er licht op het oog viel",
            "right": "De cel reageerde sterk bij één hoek, en veel minder bij andere hoeken",
            "color": "De cel reageerde op de kleur van de spleet, niet op de hoek",
            "whole": "De cel reageerde alleen op hele, bekende objecten, en nooit op een kale spleet licht",
        },
        reveal="**Bij één hoek.** In de paper uit 1962 schreven Hubel en Wiesel over de hoek die een cel het liefst heeft: deze oriëntatie is een eigenschap van elke cel in de schors, en kan verticaal, horizontaal of schuin zijn. Verschillende cellen hebben verschillende hoeken het liefst, en samen dekken de cellen alle hoeken.",
    )
    guess_orientation
    return (guess_orientation,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Van oog naar schors.** Licht valt op het netvlies, achter in het oog. Van daaruit gaan signalen naar de thalamus, diep in het brein, en verder naar de primaire visuele schors, V1, achter in het hoofd. Een psychologische begrippenlijst van Lancaster University beschrijft V1 als het deel van de schors dat rechtstreeks visuele input krijgt van de laterale knievormige kern van de thalamus, de LGN; de LGN krijgt zelf rechtstreeks input van het netvlies. De **visuele schors** is het deel van het brein dat verwerkt wat de ogen zien, en V1 is het eerste gebied daarvan.

        **Eenvoudige cellen.** Volgens de Engelstalige Wikipedia ontdekten Torsten Wiesel en David Hubel deze cellen eind jaren vijftig. In een paper uit 1962 beschrijven de twee onderzoekers 303 cellen uit de visuele schors van katten, en 233 van de 303 cellen deelden Hubel en Wiesel in als eenvoudig. Een **eenvoudige cel** reageert vooral op randen en strepen met een bepaalde oriëntatie. De cel kijkt naar één klein deel van wat het oog ziet, het receptive field, en dat veld heeft aparte delen om te prikkelen en te remmen: licht in het ene deel laat de cel reageren, licht in het andere deel houdt de cel tegen. Zo reageert een eenvoudige cel het sterkst op een rand onder één hoek, op één plek.

        **Een cel als filter.** In deze les is een modelcel een filter van 3 bij 3 getallen: 1 waar licht de cel laat reageren, -1 waar licht de cel tegenhoudt, en 0 waar licht geen verschil maakt. Neem een stukje van 3 bij 3 pixels, met 1 voor licht en 0 voor donker. De reactie van de cel is dan elke pixel keer het getal van het filter op dezelfde plek, bij elkaar opgeteld. Dat is het filter van [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl). Is het stukje overal licht, dan geeft de cel 0: de enen en de min-enen heffen elkaar op. Zo reageert de cel op een rand, niet op licht op zich. Veel cellen met hetzelfde filter, elk op een eigen plek, werken als één filter dat over de hele afbeelding schuift.

        **Twee stromen.** Vanuit V1 gaat de informatie twee kanten op. De **ventrale stroom** (ook wel de wat-route) loopt naar de slaapkwab, aan de zijkant van het hoofd; de dorsale stroom, de waar-route, loopt naar de wandbeenkwab, bovenin, en kreeg later de bijnaam hoe-route: hoe je omgaat met wat je ziet. Het idee gaat terug op papers van Leslie Ungerleider en Mortimer Mishkin uit 1982, op basis van onderzoek naar hersenletsel bij apen; tien jaar later, in 1992, werkten David Milner en Melvyn A. Goodale het idee verder uit. Nieuwer onderzoek geeft een ingewikkelder beeld dan een simpele scheiding in twee stromen, dus lees de twee stromen als een ruwe kaart.

        **Wat convolutional networks overnamen.** Kunihiko Fukushima stelde in 1979 de neocognitron voor, geïnspireerd op het model van Hubel en Wiesel uit 1959. Het netwerk heeft meerdere soorten cellen, waarvan S-cellen en C-cellen de belangrijkste zijn. Volgens de Engelstalige Wikipedia was de neocognitron de inspiratie voor convolutional neural networks. De eerste layer van een convolutional network schuift kleine filters over de afbeelding, zoals een vel eenvoudige cellen zou doen.

        De afbeelding toont de weg van wat je ziet:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Vanuit het oog gaan de signalen via de thalamus naar V1, waar cellen op randen reageren. Vanuit V1 gaat de dorsale stroom omhoog naar de wandbeenkwab, voor waar dingen zijn en hoe je erop reageert, en de ventrale stroom omlaag naar de slaapkwab, voor wat dingen zijn.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **visuele schors** | vie-zuu-EE-le SCHORS | het deel van het brein achter in het hoofd dat verwerkt wat de ogen zien; het eerste gebied, de primaire visuele schors of V1, krijgt de input van de ogen via de thalamus | — |
        | **eenvoudige cel** | EEN-vou-di-ge SEL | een cel in de primaire visuele schors die reageert op een rand of streep met één oriëntatie in één klein deel van wat het oog ziet, het receptive field | `respond(patch, kernel)` |
        | **ventrale stroom** | ven-TRAA-le STROOM | de route in het brein van de primaire visuele schors naar de slaapkwab die herkent wat je ziet; elke stap reageert op complexere patronen, van randen tot hele objecten en gezichten | — |
        """),
        L.watch_out("De modelcel telt negen getallen op; een echte cel is een levende cel die elektrische pulsen afgeeft. Het model neemt alleen over waarop de cel reageert: een rand onder één hoek, op één plek."),
        L.watch_out("Het sterkst reageren op één hoek betekent niet dat de cel op niets anders reageert: in het model van deze les geeft de cel voor een stijgende rand 3 bij een stijgende rand en 2 bij een verticale."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je waar een modelcel in een afbeelding reageert:

    1. Neem het stukje van 3 bij 3 pixels met de linkerbovenhoek in rij `r` en kolom `c`.
    2. Vermenigvuldig elke pixel met het getal van het filter op dezelfde plek.
    3. Tel de 9 producten op: de reactie van de cel op deze plek.
    4. Doe dit op elke plek waar het stukje past: samen vormen de reacties een kaart, groot waar de afbeelding de rand van de cel heeft.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 3 voor het stukje `[[0, 0, 1], [0, 0, 1], [0, 0, 1]]`, met licht in de kolom rechts, en de cel voor een verticale rand, met -1 in de kolom links, 1 in de kolom rechts en 0 daartussen. Alleen de twee buitenste kolommen tellen mee, dus is de reactie de kolom rechts min de kolom links. Voer de cel uit.
    """)
    return


@app.cell
def example_columns():
    patch = [[0, 0, 1], [0, 0, 1], [0, 0, 1]]
    left = patch[0][0] + patch[1][0] + patch[2][0]
    right = patch[0][2] + patch[1][2] + patch[2][2]
    print(left)
    print(right)
    print(right - left)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De kolom links heeft geen licht, `0`, en de kolom rechts heeft 3 pixels licht, `3`: de reactie is `3`, het meeste dat deze cel kan geven. Met het licht links zou de reactie `-3` zijn: de rand andersom. In Oefening 1 maak je een `for`-loop af voor elk stukje en elk filter; in Oefening 2 schuif je de cel over een hele afbeelding.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén cel, één stukje

        `respond(patch, kernel)` krijgt een stukje van 3 bij 3 pixels en het filter van een modelcel, allebei als lijsten van 3 rijen van 3 getallen, en geeft de reactie van de cel terug. De twee `for`-loops, `for r in range(3)` en `for c in range(3)`, gaan langs elke rij `r` en elke kolom `c` van het stukje, en `total` telt op wat elke plek bijdraagt. Vervang de `...` door wat de pixel in rij `r` en kolom `c` bijdraagt aan de reactie.

        De check roept `respond(PATCH_RISING, RISING)` aan, en dat moet `3` geven. `PATCH_RISING` is `[[0, 0, 0], [0, 0, 1], [0, 1, 1]]`, met licht rechtsonder, en `RISING` is `[[-1, -1, 0], [-1, 0, 1], [0, 1, 1]]`, de cel voor een rand die stijgt van linksonder naar rechtsboven. Daarna `respond(PATCH_RISING, VERTICAL)`, dat `2` moet geven, en `respond(PATCH_PLAIN, RISING)`, helemaal licht, dat `0` moet geven. Daarna andere stukjes en cellen, waaronder `HORIZONTAL` en `FALLING`.
        """),
        L.task("Schrijf wat één pixel bijdraagt aan de reactie van de cel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=7)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`patch` en `kernel` zijn lijsten van 3 rijen, en `patch[r]` is rij `r` van het stukje. Op elke plek (rij `r`, kolom `c`) groeit `total` met de pixel keer het getal van het filter op dezelfde plek.",
            "Reken na met `respond(PATCH_RISING, RISING)`: licht valt in rij 1, kolom 2, en in rij 2, kolommen 1 en 2, en het filter heeft op deze drie plekken een 1. Het product is 0 waar een pixel 0 is, wat het filter ook zegt. De check verwacht `3`.",
            "`            total = total + ___`",
        ],
        why="`patch[r][c] * kernel[r][c]` is de pixel in rij `r` en kolom `c` keer het getal van het filter op dezelfde plek. De twee `for`-loops gaan langs alle 9 plekken, en `total` telt de 9 producten op.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_scan():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een cel op elke plek

        `scan(image, kernel)` krijgt een vierkante afbeelding en een filter, en geeft de kaart van reacties terug: een lijst van rijen, met de reactie van de cel op elke plek waar een stukje van 3 bij 3 past. `size` is `len(image) - 2`, het aantal plekken in elke richting: 4 voor een afbeelding van 6 bij 6. De `for`-loops `for r in range(size)` en `for c in range(size)` gaan langs elke plek; `row` verzamelt de reacties langs één rij van de kaart, en `rows` verzamelt de rijen. In dit vak is `respond` de eigen versie van de course van je functie uit Oefening 1. Op elke plek begint `patch` leeg, en `patch.append` voegt er 3 rijen aan toe. Vervang de `...` door rij `i` van het stukje: 3 pixels van de afbeelding, uit rij `r + i` en vanaf kolom `c`.

        De check roept `scan(SLOPE, RISING)` aan. `SLOPE` is een afbeelding van 6 bij 6: donker linksboven, licht rechtsonder, met een stijgende rand ertussen. Dat moet `[[0, 1, 3, 3], [1, 3, 3, 1], [3, 3, 1, 0], [3, 1, 0, 0]]` geven: 3 langs de rand. Daarna `scan(SLOPE, VERTICAL)`, dat `[[0, 1, 2, 2], [1, 2, 2, 1], [2, 2, 1, 0], [2, 1, 0, 0]]` moet geven, en `scan(PLAIN, RISING)`, een helemaal lichte afbeelding van 4 bij 4, dat `[[0, 0], [0, 0]]` moet geven. Daarna andere afbeeldingen, waaronder `MOUNTAIN`.
        """),
        L.task("Schrijf rij i van het stukje met de linkerbovenhoek in rij r en kolom c."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scan():
    box_scan = L.code_box("scan", lines=13)
    box_scan
    return (box_scan,)


@app.cell(hide_code=True)
def check_scan(box_scan):
    result_scan = L.check("scan", box_scan.value)
    result_scan
    return (result_scan,)


@app.cell(hide_code=True)
def hints_scan():
    L.hints(
        "scan",
        [
            "`image` is een lijst van rijen, en `patch` hoort 3 rijen van 3 pixels te krijgen. Neem voor rij `i` van het stukje rij `r + i` van de afbeelding, en daaruit de pixels in de kolommen `c`, `c + 1` en `c + 2`. Een slice zoals `row[2:5]` neemt de items op plek 2, 3 en 4.",
            "Reken na met de eerste plek van `scan(SLOPE, RISING)`, in rij 0 en kolom 0: het stukje is de linkerbovenhoek van de afbeelding, rij 0 tot en met 2 en kolom 0 tot en met 2, helemaal donker, dus is de reactie 0. In rij 0 en kolom 1 heeft het stukje één pixel licht, rechtsonder, en is de reactie 1. De check verwacht `[0, 1, 3, 3]` als eerste rij van de kaart.",
            "`                patch.append(___)`",
        ],
        why="`image[r + i][c:c + 3]` neemt rij `r + i` van de afbeelding, en daaruit de 3 pixels vanaf kolom `c`. Met `i` van 0 tot en met 2 krijgt `patch` het stuk van 3 bij 3 met de linkerbovenhoek in rij `r` en kolom `c`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_streams():
    mo.md(r"""
    ### Oefening 3. Twee stromen

    Gebruik wat de twee stromen doen.
    """)
    return


@app.cell(hide_code=True)
def choice_streams_cell():
    choice_streams = L.choice(
        "streams",
        question="Stel je voor: na schade aan het brein herkent iemand objecten niet meer aan de vorm, maar kan de objecten nog wel pakken. Bij welke stroom past deze schade het best?",
        options={
            "dorsal": "De dorsale stroom, want daar gaat het om waar dingen zijn",
            "right": "De ventrale stroom, voor wat een object is",
            "v1": "V1, want daar komen de randen binnen",
            "both": "Beide stromen evenveel, want herkennen en pakken gaan na schade aan het brein altijd samen mis",
        },
        correct="right",
        why={
            "right": "Goed: herkennen wat een object is loopt via de ventrale stroom, en ermee omgaan via de dorsale stroom. Milner en Goodale bouwden voort op patiënten zoals D.F., volgens de begrippenlijst van Lancaster een patiënt met visuele vormagnosie; critici merken op dat het idee leunt op de bevindingen bij één patiënt. Welke stroom verwacht je beschadigd als pakken misgaat terwijl herkennen nog lukt?",
            "dorsal": "De dorsale stroom draagt waar dingen zijn en hoe je ermee omgaat, en hier lukt pakken nog. Welke stroom draagt wat een object is?",
            "v1": "Zonder V1 krijgen de stappen erna helemaal geen randen, en zou pakken ook misgaan. Welke stroom na V1 draagt wat een object is?",
            "both": "Hier is één vermogen weg en werkt het andere nog. Welke stroom past bij het vermogen dat weg is, als de twee stromen verschillend werk doen?",
        },
    )
    choice_streams
    return (choice_streams,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Zintuigen, en het combineren daarvan](/course/open/cog-senses?lang=nl) was elk zintuig een meting met ruis; hier volgde je één zintuig, zien, van het netvlies tot V1 en de twee stromen. De modelcel van deze les is het filter van [Convolutie: één klein filter schuift over de afbeelding](/course/open/cnn-convolution-idea?lang=nl), in gewone Python: hetzelfde schuiven, nu als model van het brein. In *Het geheel zien: gestaltprincipes* kijk je naar de volgende stap: hoe het brein randen en stippen groepeert tot vormen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_streams, result_respond, result_scan):
    L.wrap_up(result_respond, result_scan, choice_streams)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
