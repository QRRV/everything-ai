# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-new-digits. Route: course/route/lessen/generatief.yaml. Checks, de groepen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-new-digits", "nl")
    C = L.checks   # de cijfers, de groepen en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl) en [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_sample():
    quick_sample = L.choice(
        "quick-sample",
        question="Na \"q\" geeft je bigram-model \"u\" een kans van 0,9 en \"a\" een kans van 0,1. Je laat het model 100 keer het teken na \"q\" trekken, elke keer met een andere seed. Hoe vaak krijg je ongeveer \"a\"?",
        options={
            "never": "Nooit: sampling neemt altijd het meest waarschijnlijke teken",
            "right": "Ongeveer 10 keer: één op de tien",
            "half": "Ongeveer 50 keer: er zijn twee tekens, en elk krijgt de helft",
            "ninety": "Ongeveer 90 keer",
        },
        correct="right",
        why={
            "right": "Sampling trekt elk teken met de eigen kans: \"a\" ongeveer één keer op de tien. Deze les trekt pixels op dezelfde manier, elk met een eigen kans op inkt.",
            "never": "Altijd het meest waarschijnlijke teken nemen is greedy decoding. Hoe vaak trekt sampling een teken met kans 0,1? Zie [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).",
            "half": "De twee tekens zijn niet even waarschijnlijk: \"u\" heeft 0,9. Hoe vaak komt een teken met kans 0,1? Zie [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).",
            "ninety": "90 keer is hoe vaak \"u\" komt, met 0,9. Hoe vaak komt \"a\", met 0,1? Zie [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).",
        },
    )
    quick_sample
    return (quick_sample,)


@app.cell(hide_code=True)
def quick_check_centroid():
    quick_centroid = L.choice(
        "quick-centroid",
        question="k-means deelt 6.000 afbeeldingen van cijfers in groepen in. Elke afbeelding is 784 getallen: 1 waar een pixel inkt heeft, 0 waar geen inkt is. Wat is de centroid van een groep?",
        options={
            "random": "Een van de afbeeldingen in de groep: de willekeurige afbeelding waarmee k-means als centroid begon",
            "right": "Per pixel het gemiddelde over de afbeeldingen van de groep: een getal van 0 tot 1",
            "count": "Het aantal afbeeldingen in de groep",
            "digit": "Het cijfer dat de meeste afbeeldingen in de groep tonen",
        },
        correct="right",
        why={
            "right": "Een centroid is het gemiddelde, feature voor feature, en hier is elke pixel een feature. Het gemiddelde van nullen en enen is het aandeel enen: welk deel van de cijfers in de groep op deze pixel inkt heeft. Deze les gebruikt dat aandeel als kans.",
            "random": "k-means begint met willekeurig gekozen voorbeelden, maar verschuift dan elke centroid naar het gemiddelde van de groep. Wat is het gemiddelde van een groep afbeeldingen? Zie [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).",
            "count": "Het aantal afbeeldingen zegt hoe groot een groep is; de centroid zegt waar de groep ligt, met één getal per feature. Wat is dat getal voor een pixel? Zie [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).",
            "digit": "k-means ziet nooit welk cijfer een afbeelding toont: het heeft alleen de pixels. Wat berekent k-means uit de pixels? Zie [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl).",
        },
    )
    quick_centroid
    return (quick_centroid,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl) schreef je bigram-model tekst die in geen enkel toneelstuk stond: het trok het ene teken na het andere, met de kansen die het geteld had. Beeldgeneratoren, chatbots en muziekgeneratoren doen hetzelfde op veel grotere schaal: deze systemen leerden hoe de voorbeelden verdeeld zijn, en trekken nieuwe voorbeelden. Zo'n model is een generatief model. Deze les bouwt er een voor handgeschreven cijfers, uit tellingen, willekeurige getallen en de k-means van [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl): een voorproefje van het domein *Generatieve AI en multimodale modellen*, waar netwerken afbeeldingen tekenen bij een beschrijving.

    **Een voorbeeld uit het dagelijks leven.** Een kind dat veel bomen gezien heeft tekent een boom. Het is geen kopie van één boom die het kind zag: de stam staat onderaan en de bladeren zitten erboven, in een vorm die bomen hebben. Had het kind slechts één boom gezien, dan was elke tekening diezelfde boom.
    """)
    return


@app.cell(hide_code=True)
def predict_blob():
    guess_blob = L.guess(
        "blob",
        question="Je telt voor elk van de 784 pixels hoeveel van de 6.000 trainingscijfers daar inkt hebben, en trekt een nieuw cijfer met één gewogen munt per pixel: inkt met de kans die je telde. Wat krijg je?",
        options={
            "digit": "Een duidelijk cijfer, bij elke trekking een ander",
            "right": "Een gespikkelde vlek, een mengsel van alle tien cijfers",
            "noise": "Spikkels, gelijkmatig verdeeld over de hele afbeelding, ook aan de randen",
            "copy": "Een kopie van een van de trainingscijfers",
        },
        reveal="**Een gespikkelde vlek.** De pixel met de meeste inkt, in het midden, heeft inkt in 57% van de trainingscijfers, en 153 pixels langs de randen hebben nooit inkt. Een getrokken cijfer heeft de inkt in het midden, gemiddeld 104 pixels, evenveel als een echt cijfer. Maar elke munt wordt los opgegooid: een pixel weet niet of de buren inkt hebben, en de inkt van een 1, een 0 en een 8 komt in één vlek terecht.",
    )
    guess_blob
    return (guess_blob,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een **generatief model** leert hoe de voorbeelden verdeeld zijn, en trekt dan nieuwe voorbeelden uit wat het leerde. Je bigram-model was er een: het telde welk teken op welk teken volgt, en trok met deze tellingen nieuwe tekst. Voor afbeeldingen van cijfers werken tellingen ook.

        **Eén munt per pixel.** Maak eerst van elke pixel inkt of geen inkt: `ink = images > 127` is `True` waar een pixel lichter is dan halverwege. Het deel van de 6.000 trainingscijfers met inkt op een pixel is de kans op inkt daar: `p = ink.mean(axis=0)`, 784 getallen. Om een cijfer te trekken gooi je voor elke pixel een gewogen munt op: `rng.random(784) < p` (hetzelfde als `rng.random(size=784) < p`) geeft `True` waar een willekeurig getal van 0 tot 1 onder de kans van de pixel ligt, en een pixel met kans 0,57 krijgt inkt in 57% van de trekkingen. Dat geeft de vlek van de gok.

        **Eerst groepen.** k-means verdeelt de trainingscijfers in k groepen cijfers die op elkaar lijken. De centroid van een groep is het gemiddelde van de afbeeldingen, pixel voor pixel: per pixel het deel van de cijfers met inkt, en dat zijn de kansen op inkt van de groep. Om een cijfer te trekken trek je eerst een groep, met het aandeel van de groep in de trainingscijfers als kans: `j = rng.choice(k, p=shares)`. Daarna gooi je de munten op met de kansen van groep `j`. Binnen een groep lijken de cijfers op elkaar, en munten die elk los opgegooid worden doen minder kwaad.

        **Nieuw, of een kopie?** Een model dat de trainingscijfers teruggeeft trekt perfecte cijfers, en niets nieuws. Om dat te controleren zoek je het dichtstbijzijnde trainingscijfer: tel voor elk van de 6.000 hoeveel pixels van het getrokken cijfer verschillen, en neem het kleinste aantal. 0, of slechts een paar pixels, betekent een kopie. Ter vergelijking: een echt testcijfer, van een andere schrijver, verschilt gemiddeld 45 pixels van het dichtstbijzijnde trainingscijfer.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **generatief model** | een model dat leert hoe de voorbeelden verdeeld zijn, zodat het nieuwe voorbeelden kan trekken zoals de oude | |
        | `ink = images > 127` | elke pixel als inkt, `True`, of geen inkt, `False`: één rij van 784 per cijfer | |
        | `rng.random(784) < p` | 784 gewogen munten tegelijk: `True` waar het willekeurige getal onder de kans van de pixel ligt | |
        | `(ink != digit).sum(axis=1)` | voor elk trainingscijfer hoeveel pixels van `digit` verschillen | |
        """),
        L.watch_out("Ver van elk trainingscijfer liggen maakt een cijfer nog niet goed: een afbeelding van pure ruis ligt ook ver van alle 6.000. Een generatief model moet twee dingen tegelijk: op de data lijken, en geen kopieën ervan trekken."),
        mo.md(r"""
        De afbeelding trekt vijf cijfers, met de seeds 0 tot en met 4, voor zoveel groepen als de slider aangeeft, gevonden door k-means in de 6.000 trainingscijfers. Bovenaan de kansen op inkt van de groep waaruit elk cijfer getrokken is: wit waar bijna alle cijfers van de groep inkt hebben, grijs waar een deel inkt heeft. In het midden de getrokken cijfers. Onderaan bij elk het dichtstbijzijnde van de 6.000 trainingscijfers, met het aantal pixels dat verschilt. Beweeg de slider.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_groups_cell():
    def _frame(k):
        return C.explore_frame(int(k), L.lang)

    explore_groups = L.explore("groups", "k", _frame, start=1, values=C.KS, role="",
                               task="Ga van 1 groep naar 6.000. Wanneer gaan de getrokken cijfers op cijfers lijken, en wanneer zijn de cijfers niet meer nieuw?")
    explore_groups
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    Met meer groepen lijken de getrokken cijfers meer op cijfers, en komen dichter bij de trainingscijfers: gemiddeld verschillen 95 pixels met 1 groep, 75 met 10, 64 met 50 en 55 met 200. Met 6.000 groepen, één per trainingscijfer, verschillen 0 pixels: elk getrokken cijfer is een kopie. De getrokken cijfers blijven verder van de trainingscijfers dan echte testcijfers (gemiddeld 45 pixels), door de spikkels: een losse stip naast de lijn, of een gat erin, telt als een pixel die verschilt. Tussen de vlekken en de kopieën ligt een model dat nieuwe cijfers trekt, en elk generatief model moet zo'n plek vinden, van dit model tot een beeldgenerator.

    ### Recept

    Nieuwe cijfers trekken uit de trainingscijfers:

    1. Maak van elk trainingscijfer inkt of geen inkt: `ink = images > 127`.
    2. Verdeel de cijfers met k-means in k groepen. De centroids zijn de kansen op inkt van elke groep, en het aandeel van de cijfers in elke groep is de kans op de groep.
    3. Trek een groep, met deze aandelen als de kansen.
    4. Gooi voor elke pixel een gewogen munt op, met de kansen van de getrokken groep.
    5. Zoek het dichtstbijzijnde trainingscijfer: hoeveel pixels verschillen er? 0, of een handvol, betekent een kopie.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 en 2 van het recept, met k = 50. De cijfers komen uit QMNIST, een verzameling handgeschreven cijfers; de course bewaart 6.000 trainingscijfers en 1.000 testcijfers ervan in `data/qmnist-small.npz`, elk als 784 getallen van 0, geen inkt, tot 255. De cel maakt van de trainingscijfers inkt of geen inkt en rekent per pixel het aandeel inkt over alle cijfers uit: de cel print het grootste aandeel, de pixel waar het zit, en hoeveel pixels nooit inkt hebben. Daarna k-means met 50 groepen; `n_init=1` laat k-means vanaf één start lopen, wat hier genoeg is en een fractie van de tijd kost. De centroids zijn de kansen van elke groep, en de aandelen komen uit de labels, als een lijst van 50 gemiddelden. De cel print de shape van de kansen, het kleinste en het grootste aandeel, en tekent de kansen van groep 29. Het commentaar met `#` zegt welke stap van het recept elk stuk is. Voer de cel uit.
    """)
    return


@app.cell
def example_groups():
    import numpy as np
    import matplotlib.pyplot as plt
    from sklearn.cluster import KMeans

    # np.load opent de bewaarde arrays van het bestand: 6.000 trainingscijfers van 28 bij 28 pixels
    _images = np.load("data/qmnist-small.npz")["train_images"]
    # 1. inkt of geen inkt, voor elk van de 784 pixels van elk cijfer
    _ink = _images > 127
    _p = _ink.mean(axis=0)
    print(_ink.shape, round(_p.max(), 3), np.argmax(_p), np.sum(_p == 0))
    # 2. 50 groepen; een centroid is het aandeel inkt op elke pixel in de groep
    _km = KMeans(n_clusters=50, n_init=1, random_state=0).fit(_ink)
    # cluster_centers_ bevat de 50 centroids, elk een rij van 784 getallen
    _probs = _km.cluster_centers_
    _shares = np.array([np.mean(_km.labels_ == j) for j in range(50)])
    print(_probs.shape, _shares.min(), _shares.max())
    # reshape(28, 28) zet de 784 getallen terug in 28 rijen van 28 pixels
    plt.imshow(_probs[29].reshape(28, 28), cmap="gray")
    plt.show()
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De cel print `(6000, 784) 0.569 407 153`: 6.000 cijfers van 784 pixels; de pixel met de meeste inkt is nummer 407, rij 14 en kolom 15, in het midden, met inkt in 57% van de cijfers; en 153 pixels, langs de randen, hebben nooit inkt. Daarna `(50, 784) 0.0095 0.0345`: 50 rijen kansen, en groepen met 0,95% tot 3,45% van de cijfers, van 57 tot 207 cijfers. De afbeelding is groep 29: een grijze 2, wit waar bijna alle 142 cijfers van de groep inkt hebben en grijs waar een deel inkt heeft. k-means zag nooit een label, en toch zijn 136 van deze 142 een 2, en gemiddeld tonen 82% van de cijfers in een groep hetzelfde cijfer.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_draw():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén munt per pixel

        `draw(p, seed)` krijgt de kans op inkt van elk van de 784 pixels en een seed, en geeft een getrokken cijfer terug: 784 keer `True` of `False`. `rng` is de random number generator met deze seed. Vervang de `...` in `digit = ...` door 784 gewogen munten: `True` waar een willekeurig getal van 0 tot 1 onder de kans van de pixel ligt.

        De check roept `draw(C.P, 0)` aan: `C.P` is de `_p` van het uitgewerkte voorbeeld, per pixel het deel van alle 6.000 trainingscijfers met inkt. Daarna de seeds 1 en 2, een kans van 0,5, van 0 en van 1 voor elke pixel, en de kansen van groep 29.
        """),
        L.task("Trek een cijfer met één gewogen munt per pixel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_draw():
    box_draw = L.code_box("draw", lines=7)
    box_draw
    return (box_draw,)


@app.cell(hide_code=True)
def check_draw(box_draw):
    result_draw = L.check("draw", box_draw.value)
    result_draw
    return (result_draw,)


@app.cell(hide_code=True)
def hints_draw():
    L.hints(
        "draw",
        [
            "In [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) gaf `rng.random(size=n)` n floats van 0 tot 1. Een willekeurige float ligt in 57% van de trekkingen onder 0,57.",
            "`rng.random(784)` geeft één willekeurig getal per pixel, en `<` vergelijkt twee arrays van dezelfde lengte pixel voor pixel, met `True` of `False` voor elke pixel.",
            "`    digit = rng.random(___) < ___`",
        ],
        why="`rng.random(784) < p` geeft 784 booleans: `True` waar het willekeurige getal van een pixel onder de kans van de pixel ligt. Een pixel met kans 0,57 krijgt dan inkt bij 57% van de seeds, een pixel met kans 0 nooit, en een pixel met kans 1 altijd.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_groups():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Eerst groepen

        `draw_from_groups(probs, shares, seed)` krijgt de kansen op inkt van de groepen, één rij per groep, het aandeel van elke groep, en een seed. De regel onder de `...`, `digit = rng.random(784) < probs[j]`, gooit de munten op met de kansen van groep `j`. Vervang de `...` door het nummer van een groep, getrokken met `shares` als de kansen, zoals `rng.choice` een teken trok in [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).

        De check roept `draw_from_groups(C.PROBS, C.SHARES, 0)` aan: de 50 groepen van het uitgewerkte voorbeeld, de `_probs` en `_shares` daarvan. Daarna de seeds 1 tot en met 3, en drie verzonnen groepen, `C.THREE`, met de aandelen `C.THREE_SHARES`.
        """),
        L.task("Trek een groep, en daarna een cijfer met de kansen van de groep."),
    ])
    return


@app.cell(hide_code=True)
def exercise_groups():
    box_groups = L.code_box("groups", lines=8)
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
            "In [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl) trok `rng.choice(n, p=probs)` een van de getallen 0 tot en met n − 1, met de kansen in `probs`.",
            "Er is één getal per groep, `len(shares)` getallen. Een groep met aandeel 0,0345 hoort meer dan drie keer zo vaak te komen als een groep met 0,0095.",
            "`    j = rng.choice(___, p=___)`",
        ],
        why="`rng.choice(len(shares), p=shares)` trekt groep `j` met kans `shares[j]`, en een grote groep komt vaker, naar verhouding van het aantal trainingscijfers in de groep. De munten van de groep maken dan een cijfer dat op de cijfers in de groep lijkt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_nearest():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Nieuw, of een kopie?

        `nearest(digit, ink)` krijgt een getrokken cijfer en de trainingscijfers, één per rij, en geeft de rij terug van het trainingscijfer met de minste pixels verschil, en hoeveel pixels daar verschillen. Vervang de twee `...`: `diffs`, voor elk trainingscijfer het aantal pixels dat van `digit` verschilt, en `i`, de rij met het kleinste aantal.

        De check roept `nearest(C.DRAWN, C.INK)` aan: `C.DRAWN` is het cijfer dat `draw_from_groups(C.PROBS, C.SHARES, 0)` trekt, en `C.INK` is de `_ink` van het uitgewerkte voorbeeld. Daarna een trainingscijfer zelf, `C.INK[42]`, een lege afbeelding, het eerste testcijfer, en een verzonnen cijfer van vier pixels.
        """),
        L.task("Zoek het dichtstbijzijnde trainingscijfer, en hoeveel pixels verschillen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_nearest():
    box_nearest = L.code_box("nearest", lines=8)
    box_nearest
    return (box_nearest,)


@app.cell(hide_code=True)
def check_nearest(box_nearest):
    result_nearest = L.check("nearest", box_nearest.value)
    result_nearest
    return (result_nearest,)


@app.cell(hide_code=True)
def hints_nearest():
    L.hints(
        "nearest",
        [
            "`ink != digit` vergelijkt elk trainingscijfer pixel voor pixel met `digit`: `True` waar de twee verschillen. Hoe tel je de `True`'s in elke rij?",
            "`.sum(axis=1)` telt op langs elke rij, zoals in [Sommen en gemiddelden langs een axis](/course/open/np-axis?lang=nl); `np.argmin` geeft de plaats van het kleinste getal, zoals bij k-means.",
            "`    diffs = (ink != digit).sum(axis=___)` en `    i = np.___(diffs)`",
        ],
        why="`ink != digit` heeft 6.000 rijen van 784 booleans; `.sum(axis=1)` telt voor elk trainingscijfer de pixels die verschillen, en `np.argmin` neemt de rij met de minste. Voor `C.DRAWN` is dat rij 3179, met 79 pixels verschil: een nieuwe 2, geen kopie.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_greedy():
    mo.md(r"""
    ### Oefening 4. Greedy pixels
    """)
    return


@app.cell(hide_code=True)
def choice_greedy_cell():
    choice_greedy = L.choice(
        "greedy",
        question="In plaats van munten op te gooien geef je een pixel inkt als de kans in de groep boven 0,5 ligt, zoals greedy decoding altijd het meest waarschijnlijke teken nam. Hoeveel verschillende cijfers kun je trekken uit de 50 groepen?",
        options={
            "right": "50: elke groep geeft steeds dezelfde afbeelding",
            "all": "6.000: één voor elk trainingscijfer",
            "endless": "Zoveel je wilt: de willekeurige getallen maken elke trekking nieuw",
            "none": "Geen enkel: geen pixel heeft een kans boven 0,5",
        },
        correct="right",
        why={
            "right": "Greedy decoding schreef vanaf dezelfde start steeds dezelfde tekst; greedy pixels geven elke groep één afbeelding, de pixels boven 0,5. Netjes, maar nooit meer dan 50 cijfers, elk de gemiddelde vorm van de groep. Munten geven bij elke trekking een nieuw cijfer, met spikkels als prijs.",
            "all": "Bij het trekken worden de trainingscijfers niet gebruikt: alleen de 50 rijen kansen. Wat geeft één groep, keer op keer?",
            "endless": "Alleen de groep wordt nog willekeurig getrokken; binnen een groep is niets willekeurigs meer over, en de kansen van de groep bepalen elke pixel. Uit hoeveel groepen kun je kiezen?",
            "none": "Binnen een groep hebben de pixels van de lijn inkt in de meeste cijfers: groep 29 heeft veel pixels boven 0,5. Wat geeft een groep als je de pixels boven 0,5 neemt?",
        },
    )
    choice_greedy
    return (choice_greedy,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl) trok je bigram-model nieuwe tekst uit getelde kansen; hier trok hetzelfde idee nieuwe cijfers: een kans op inkt per pixel, een gewogen munt per pixel, en de groepen van [Groepen zonder labels: k-means](/course/open/ml-kmeans?lang=nl) om de pixels van één cijfer bij elkaar te houden. Het dichtstbijzijnde trainingscijfer onderscheidde een nieuw cijfer van een kopie. Het domein *Generatieve AI en multimodale modellen* gaat veel verder: twee netwerken die tegen elkaar trainen, modellen die stap voor stap ruis weghalen tot er een afbeelding over is, en beeldgeneratoren die een afbeelding maken bij een beschrijving. Met *Toon verdieping* aan komt nu *Spam of niet: naive Bayes*, waarin getelde woorden berichten in spam en ok indelen. In de volgende les, *Wat een paper, een preprint en peer review zijn*, ga je zelf onderzoek lezen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_greedy, result_draw, result_groups, result_nearest):
    L.wrap_up(result_draw, result_groups, result_nearest, choice_greedy)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
