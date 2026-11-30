# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-gestalt. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-gestalt", "nl")
    C = L.checks   # the made-up rows of dots and shades, groups and alike, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl), en één over [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cell():
    quick_cell = L.choice(
        "quick-cell",
        question="Een modelcel is een filter van 3 bij 3 getallen; elk getal gaat keer de pixel op dezelfde plek van een stukje. Wanneer reageert de cel het sterkst?",
        options={
            "light": "Als het stukje helemaal licht is",
            "right": "Als het stukje een rand heeft onder de eigen hoek van de cel",
            "dark": "Als het stukje helemaal donker is",
            "same": "Altijd even sterk, want elke cel telt negen getallen op, wat het stukje ook laat zien",
        },
        correct="right",
        why={
            "right": "Goed: de reactie is het sterkst met licht waar het filter een 1 heeft en geen licht waar het filter een -1 heeft. In deze les ga je van losse randen naar hele groepen en vormen.",
            "light": "Is het stukje overal licht, dan geeft de cel 0: de enen en de min-enen van het filter heffen elkaar op. Wat heeft het stukje nodig voor een sterke reactie? Zie [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl).",
            "dark": "Een donker stukje geeft 0 voor elke pixel, dus is de reactie 0. Wat heeft het stukje nodig voor een sterke reactie? Zie [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl).",
            "same": "De reactie hangt af van de pixels: elke pixel gaat keer het getal van het filter op dezelfde plek. Bij welk stukje worden de meeste producten groot? Zie [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl).",
        },
    )
    quick_cell
    return (quick_cell,)


@app.cell(hide_code=True)
def quick_check_k():
    quick_k = L.choice(
        "quick-k",
        question="Wat moet je kiezen voordat k-means voorbeelden zonder labels in clusters kan verdelen?",
        options={
            "right": "Het getal k: het aantal clusters",
            "labels": "Een label per voorbeeld",
            "nothing": "Niets: k-means vindt het aantal clusters zelf",
            "order": "De volgorde van de voorbeelden, want k-means wil de voorbeelden eerst gesorteerd van klein naar groot",
        },
        correct="right",
        why={
            "right": "Goed: je kiest k, en k-means zet elk voorbeeld in één van k clusters. In deze les verdeelt een regel stippen in groepen met een grens, en het aantal groepen volgt uit de stippen.",
            "labels": "k-means werkt zonder labels; achteraf kun je de clusters beoordelen met labels die je achterhield. Welk getal heeft k-means nodig? Zie [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).",
            "nothing": "k-means begint met k centroids, dus heeft k-means k al nodig bij de eerste stap. Waar staat de k voor? Zie [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).",
            "order": "k-means kijkt naar afstanden tussen voorbeelden en centroids, dus maakt de volgorde van de voorbeelden niet uit. Welk getal heeft k-means wel nodig? Zie [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).",
        },
    )
    quick_k
    return (quick_k,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Kijk naar deze pagina: je ziet woorden, regels en alinea's, geen losse letters op een witte achtergrond. Je brein maakt van de delen gehelen voordat je erover nadenkt. Een computer krijgt alleen een lijst pixels of posities, en vormt groepen alleen met een regel: een regel die de computer meekrijgt, of een regel die de computer zelf leert. In deze les leer je de gestaltprincipes kennen: de regels van de psychologie voor hoe mensen groeperen wat er te zien is. Met Python schrijf je er twee als regel voor een computer: groeperen op afstand en groeperen op tint.

    **Een voorbeeld uit het dagelijks leven.** In een restaurant zie je vier stoelen rond een tafel als één tafel voor vier, niet als vijf losse dingen. De stoelen staan dicht bij de tafel en lijken op elkaar, en meer hebben je ogen niet nodig om er een groep van te maken.
    """)
    return


@app.cell(hide_code=True)
def predict_closure():
    guess_closure = L.guess(
        "closure",
        question="Een cirkel is getekend met vier kleine openingen in de lijn. Wat zien de meeste mensen? Antwoord voordat je verder leest.",
        options={
            "pieces": "Vier losse gebogen lijnen",
            "right": "Eén cirkel, met een paar openingen",
            "square": "Een vierkant, want er zijn vier stukken",
            "nothing": "Niets bijzonders: een omtrek die niet gesloten is, vormt voor het oog geen figuur",
        },
        reveal="**Eén cirkel.** Volgens de Engelstalige Wikipedia verwijst het principe van geslotenheid naar de neiging van de geest om complete figuren of vormen te zien, ook als een afbeelding onvolledig is. De openingen houden je niet tegen: je ziet één vorm.",
    )
    guess_closure
    return (guess_closure,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Eerst het geheel.** De gestaltpsychologie groeide uit werk van Max Wertheimer, samen met Wolfgang Köhler en Kurt Koffka, in het begin van de twintigste eeuw. Een psychologieboek van OpenStax legt de naam uit: het woord gestalt betekent letterlijk vorm of patroon, en het gebruik ervan drukt uit dat het geheel iets anders is dan de som van de delen.

        **De principes.** Volgens de Engelstalige Wikipedia zijn de principes van groepering, of gestaltwetten van groepering, een reeks principes uit de psychologie, voor het eerst voorgesteld door gestaltpsychologen. De **gestaltprincipes** beschrijven hoe mensen delen als één geheel zien. Vier ervan:

        - Nabijheid: dingen dicht bij elkaar worden meestal samen gegroepeerd (OpenStax).
        - Gelijkheid: dingen die op elkaar lijken, worden meestal samen gegroepeerd (OpenStax).
        - Voortzetting: mensen groeperen lijnen en bochten die een vaste richting volgen (Wikipedia).
        - Geslotenheid: we maken van wat we zien complete objecten, geen reeks losse delen (OpenStax).

        Daarnaast deelt het oog een beeld op in een figuur en een grond: de figuur is het object of de persoon in het middelpunt van het blikveld, en de grond is de achtergrond. Soms wijzen twee principes naar verschillende groepen; Oefening 3 vraagt wat er dan gebeurt.

        **Regels voor een computer.** In een lijst posities ziet een computer geen groepen, dus geef je de computer een regel. Nabijheid wordt dan: een stip begint een nieuwe groep waar de stip meer dan een grens van de buur af staat. Gelijkheid wordt: een stip begint een nieuwe groep waar de tint meer dan een stap verschilt van de tint van de buur. Ook [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl) groepeert op afstand, maar daar kies je k, het aantal groepen; met een grens kies je hoe ver twee groepen uit elkaar moeten liggen, en het aantal groepen volgt uit de stippen.

        **Of de computer leert het.** Een paper op arXiv uit 2019 onderzocht de wet van geslotenheid in een netwerk dat van foto's leerde. Volgens de paper vertoont een modern convolutional neural network, getraind om natuurlijke foto's in te delen, geslotenheid, gemeten aan hoe sterk de interne representaties op elkaar lijken. Niemand schreef een regel voor geslotenheid in dat netwerk.

        De afbeelding toont de vier principes:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Nabijheid: acht stippen in twee groepjes, gezien als twee groepen. Gelijkheid: een raster met gelijke afstanden, met om en om een rij gevulde en een rij open stippen, gezien als rijen. Voortzetting: twee vloeiende lijnen die elkaar kruisen, gezien als twee lijnen en niet als vier stukken. Geslotenheid: een cirkel met vier openingen, gezien als één cirkel.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **gestaltprincipes** | ge-STALT-prin-SIE-pes | regels die beschrijven hoe mensen delen als één geheel zien: wat dicht bij elkaar staat of op elkaar lijkt, vormt een groep, een lijn in één richting blijft één lijn, en een omtrek met openingen zie je als gesloten | `groups(xs, gap)`, `alike(shades, step)` |
        """),
        L.watch_out("De gestaltprincipes beschrijven wat mensen meestal zien; het zijn geen natuurwetten. In de code van deze les is een vaste grens of stap een model van een principe, niet de manier waarop mensen groeperen."),
        L.watch_out("Nabijheid verbindt in deze les buren: een lange ketting van stippen dicht bij elkaar is één groep, hoe breed de ketting ook wordt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo verdeel je een rij stippen van links naar rechts in groepen:

    1. Begin de eerste groep met de eerste stip.
    2. Meet voor elke volgende stip hoe ver de stip van de buur links staat, of hoeveel de tint verschilt.
    3. Is dat meer dan de grens of de stap, begin dan een nieuwe groep met deze stip.
    4. Voeg de stip anders toe aan de laatste groep.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 3 voor de stippen op 1, 2, 3 en 7, met grens 2: de afstand van de stip op 2 tot de buur links, de afstand van de stip op 7 tot de buur links, en of de tweede afstand groter is dan de grens. Voer de cel uit.
    """)
    return


@app.cell
def example_distances():
    xs = [1, 2, 3, 7]
    gap = 2
    print(xs[1] - xs[0])
    print(xs[3] - xs[2])
    print(xs[3] - xs[2] > gap)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De stippen op 1 en 2 liggen `1` uit elkaar, dicht genoeg om in één groep te blijven. De stippen op 3 en 7 liggen `4` uit elkaar, meer dan de grens van 2, dus geeft de test `True`: de stip op 7 begint een nieuwe groep. In Oefening 1 schrijf je deze test voor elke stip van een rij; in Oefening 2 doe je hetzelfde met tinten.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_groups():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Dicht bij elkaar

        `groups(xs, gap)` krijgt de posities `xs` van stippen langs een lijn, van links naar rechts, en een grens `gap`, en geeft de stippen in groepen terug: een lijst van lijsten. `out` begint met één groep met de eerste stip. De `for`-loop `for k in range(1, len(xs))` gaat langs elke volgende stip, `xs[k]`. Is de test waar, dan begint `out.append([xs[k]])` een nieuwe groep met deze stip; anders is `out[-1]` de laatste groep tot nu toe, en voegt `out[-1].append(xs[k])` de stip daaraan toe. Vervang de `...` door de test: de stip op plek `k` staat meer dan `gap` van de buur links.

        De check roept `groups([1, 2, 3, 7, 8, 12], 2)` aan, en dat moet `[[1, 2, 3], [7, 8], [12]]` geven. Daarna `groups([5, 7, 12], 2)`, dat `[[5, 7], [12]]` moet geven, want 5 en 7 liggen precies 2 uit elkaar en blijven bij elkaar, en `groups([4], 3)`, één stip, dat `[[4]]` moet geven. Daarna andere rijen, waaronder `ROW`.
        """),
        L.task("Schrijf de test voor een stip die een nieuwe groep begint omdat de stip ver van de buur staat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_groups():
    box_groups = L.code_box("groups", lines=9)
    box_groups
    return (box_groups,)


@app.cell(hide_code=True)
def check_groups(box_groups):
    result_groups = L.check("groups", box_groups.value)
    result_groups
    return (result_groups,)


@app.cell(hide_code=True)
def hints_groups():
    L.hints(
        "groups",
        [
            "In de `for`-loop is `xs[k]` de stip op plek `k`, en de buur links ervan staat op plek `k - 1`. De `if` hoort waar te zijn als deze twee stippen meer dan `gap` uit elkaar liggen.",
            "Reken na met `groups([1, 2, 3, 7, 8, 12], 2)`: van 3 naar 7 is een afstand van 4, meer dan 2, dus begint 7 een nieuwe groep; van 7 naar 8 is 1, dus komt 8 bij de groep van 7. De check verwacht `[[1, 2, 3], [7, 8], [12]]`.",
            "`        if ___:`",
        ],
        why="`xs[k] - xs[k - 1] > gap` is waar als de stip op plek `k` meer dan `gap` van de buur links staat; dan begint de stip een nieuwe groep, en anders komt de stip bij de laatste groep, `out[-1]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_alike():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Op elkaar lijken

        `alike(shades, step)` krijgt de tinten van stippen in een rij op gelijke afstand, van 0 (vaag) tot 9 (vol), en een getal `step`, en geeft de tinten in groepen terug, net als `groups`: `out`, de `for`-loop `for k in range(1, len(shades))`, `out.append` en `out[-1].append`. Nu begint een stip een nieuwe groep als de tint meer dan `step` verschilt van de tint van de buur links. Een tint kan hoger of lager zijn dan de tint van de buur, en `abs` geeft de grootte van een verschil zonder het teken: `abs(-4)` is `4`, en `abs(4)` ook. Vervang de `...` door de test.

        De check roept `alike([1, 2, 6, 7, 9], 2)` aan, en dat moet `[[1, 2], [6, 7, 9]]` geven. Daarna `alike([3, 3, 3], 1)`, dat `[[3, 3, 3]]` moet geven, en `alike([0, 9], 4)`, dat `[[0], [9]]` moet geven. Daarna andere rijen, waaronder `SHADES`.
        """),
        L.task("Schrijf de test voor een stip die een nieuwe groep begint omdat de tint verschilt van de tint van de buur."),
    ])
    return


@app.cell(hide_code=True)
def exercise_alike():
    box_alike = L.code_box("alike", lines=9)
    box_alike
    return (box_alike,)


@app.cell(hide_code=True)
def check_alike(box_alike):
    result_alike = L.check("alike", box_alike.value)
    result_alike
    return (result_alike,)


@app.cell(hide_code=True)
def hints_alike():
    L.hints(
        "alike",
        [
            "`shades[k]` is de tint op plek `k`, en `shades[k - 1]` de tint links ervan. Het verschil is kleiner dan nul als de tint daalt, dus neem de grootte met `abs`, en vergelijk de grootte met `step`.",
            "Reken na met `alike([1, 2, 6, 7, 9], 2)`: van 2 naar 6 verandert de tint 4, meer dan 2, dus begint 6 een nieuwe groep; van 7 naar 9 verandert de tint 2, niet meer dan 2, dus blijft 9 in de groep. De check verwacht `[[1, 2], [6, 7, 9]]`.",
            "`        if ___:`",
        ],
        why="`abs(shades[k] - shades[k - 1]) > step` is waar als twee buren meer dan `step` verschillen, of de tint nu stijgt of daalt; dan begint de stip een nieuwe groep.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_conflict():
    mo.md(r"""
    ### Oefening 3. Als principes elkaar tegenspreken

    Gebruik wat je weet over de principes.
    """)
    return


@app.cell(hide_code=True)
def choice_conflict_cell():
    choice_conflict = L.choice(
        "conflict",
        question="In een raster van stippen wijst nabijheid naar de ene indeling in groepen en gelijkheid naar een andere. Wat gebeurt er volgens de Engelstalige Wikipedia als twee principes elkaar tegenspreken?",
        options={
            "proximity": "Nabijheid wint altijd, want afstand gaat voor",
            "right": "Elk van de twee kan winnen, afhankelijk van de figuur",
            "similarity": "Gelijkheid wint altijd, want vorm en kleur gaan voor",
            "neither": "Mensen zien dan helemaal geen groepen meer, alleen losse stippen, tot de blik verder gaat",
        },
        correct="right",
        why={
            "right": "Goed: volgens de Engelstalige Wikipedia kan elk principe het andere overheersen, afhankelijk van de toepassing en de combinatie van de twee. In één figuur van de pagina wint gelijkheid van nabijheid: je ziet de rijen waarschijnlijk eerder dan de kolommen. Hoe zou je de figuur veranderen om nabijheid te laten winnen?",
            "proximity": "In één figuur van de pagina wint gelijkheid van nabijheid, dus wint nabijheid niet altijd. Wat bepaalt welk principe wint?",
            "similarity": "Volgens de pagina kan elk principe winnen; dat hangt af van de figuur. Wat kan nabijheid laten winnen?",
            "neither": "Mensen zien nog steeds groepen; de vraag is welke groepen. Welk principe wint, en wat bepaalt dat?",
        },
    )
    choice_conflict
    return (choice_conflict,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl) reageerden losse cellen op randen op één plek; hier zag je hoe mensen zulke delen tot gehelen groeperen. [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl) groepeerde voorbeelden op afstand, met k vooraf gekozen; de regel voor nabijheid van deze les groepeert met een grens, en het aantal groepen volgt vanzelf. In *Wat je mist: de grenzen van aandacht* kijk je naar wat mensen niet zien, ook als het pal voor je staat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_conflict, result_alike, result_groups):
    L.wrap_up(result_groups, result_alike, choice_conflict)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
