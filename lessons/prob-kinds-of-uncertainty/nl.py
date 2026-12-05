# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les prob-kinds-of-uncertainty. Route: course/route/lessen/onzekerheid.yaml. Checks, de modellen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-kinds-of-uncertainty", "nl")
    C = L.checks   # de punaise, de cijfermodellen, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) en [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="Een cel maakt `rng = np.random.default_rng(5)` en print daarna twee keer `rng.random(3)`. Je voert de cel uit, en daarna nog een keer. Wat print de tweede keer?",
        options={
            "right": "Dezelfde twee rijen getallen als de eerste keer",
            "same": "Twee keer dezelfde drie getallen",
            "new": "Twee rijen nieuwe getallen, want willekeurige getallen komen nooit hetzelfde terug",
            "error": "Een fout: een seed is na één keer gebruiken op",
        },
        correct="right",
        why={
            "right": "De seed legt de hele reeks vast: de tweede `rng.random(3)` gaat verder met de reeks, en de cel opnieuw uitvoeren begint de reeks opnieuw. In deze les heeft elke simulatie een seed, zodat de simulatie elke keer hetzelfde uitkomt.",
            "same": "De tweede `rng.random(3)` gaat verder waar de eerste stopte. Geven twee aanroepen van één generator dezelfde getallen? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "new": "Een generator met een seed geeft elke keer dezelfde reeks als de cel opnieuw begint. Wat legt de seed 5 vast? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "error": "Een seed zegt alleen waar de reeks begint, en de cel maakt elke keer een nieuwe generator. Waarom zou dat een fout geven? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def quick_check_boundary():
    quick_boundary = L.choice(
        "quick-boundary",
        question="Een logistische regressie geeft een plaatje een logit van 0. Welke kans geeft het model, en waar ligt het plaatje?",
        options={
            "right": "0,5, op de decision boundary",
            "zero": "0, ver van de decision boundary",
            "one": "1, want de sigmoid van 0 is 1",
            "side": "0,5, aan de kant van de positieve klasse, want 0 telt als positief",
        },
        correct="right",
        why={
            "right": "De sigmoid van 0 is 0,5: het model kan niet kiezen tussen de twee klassen. Deze les gaat over wat zo'n model dan moet antwoorden.",
            "zero": "Een logit van 0 ligt tussen negatieve en positieve logits in. Wat is de sigmoid van 0? Zie [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).",
            "one": "De sigmoid komt pas dicht bij 1 bij grote logits. Wat geeft de sigmoid halverwege, bij 0? Zie [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).",
            "side": "Bij een kans van 0,5 zijn beide klassen even waarschijnlijk. Welke kant is dat? Zie [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).",
        },
    )
    quick_boundary
    return (quick_boundary,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een weerapp zegt 30% kans op regen. Achter dat ene getal kunnen twee soorten niet weten zitten. Een deel is toeval: zelfs een perfect model kan vandaag niet zeggen wat het weer morgen doet. Een deel is onwetendheid: het model heeft te weinig data gezien, of de verkeerde. Meer data haalt de tweede soort weg, de eerste niet. Voor een AI-systeem bepaalt het verschil wat je daarna doet: meer data verzamelen, of aanvaarden dat sommige gevallen onzeker blijven en een mens ernaar laten kijken. Een cijferlezer met het antwoord *een 4 of een 9, ik weet het niet* is nuttiger dan een cijferlezer met een zelfverzekerde verkeerde gok.

    **Een voorbeeld uit het dagelijks leven.** Je gooit een punaise op tafel: de punaise landt met de punt omhoog, of op de zijkant. Je weet niet hoe vaak de punt omhoog wijst; na vijf worpen heb je een ruw idee, na vijfhonderd een goed idee. Die twijfel gaat over de punaise, en wordt kleiner. Maar ook als je weet dat de punt in 60% van de worpen omhoog wijst, kun je niet zeggen hoe de volgende worp landt. Die twijfel gaat over de worp, en blijft.
    """)
    return


@app.cell(hide_code=True)
def predict_drops():
    guess_drops = L.guess(
        "drops",
        question="Je gooit de punaise 10 keer en telt hoe vaak de punt omhoog wijst. Daarna gooi je 1.000 keer. Hoe zeker ben je na de 1.000 worpen, denk je?",
        options={
            "right": "Zekerder van hoe vaak de punt omhoog wijst, niet van de volgende worp",
            "both": "Zekerder van allebei",
            "same": "Even zeker van allebei, want het blijft uiteindelijk gewoon dezelfde punaise",
            "next": "Zekerder van de volgende worp, niet van hoe vaak de punt omhoog wijst",
        },
        reveal="**Zekerder van hoe vaak de punt omhoog wijst, niet van de volgende worp.** Met 10 worpen heeft je schatting van het aandeel een spreiding van ongeveer 0,15; met 1.000 worpen ongeveer 0,016. De volgende worp blijft toeval: met kans 0,6 de punt omhoog en met kans 0,4 op de zijkant, hoeveel worpen je ook zag. Deze les meet beide soorten.",
    )
    guess_drops
    return (guess_drops,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Twee soorten onzekerheid.** **Aleatorische onzekerheid** (van *alea*, Latijn voor dobbelsteen) is de spreiding in de uitkomsten zelf: wat onzeker blijft als je alles van het proces weet, zoals de volgende worp van een punaise met een bekend aandeel. **Epistemische onzekerheid** (van *epistēmē*, Grieks voor kennis) is wat je niet weet van het proces: het aandeel van de punaise, zolang je nog weinig worpen zag. Data haalt epistemische onzekerheid weg, aleatorische onzekerheid niet.

    **Beide meten.** Simuleer de punaise met een aandeel van 0,6 dat je zelf kiest: dan ken je het echte antwoord. Herhaal een experiment van n worpen vaak, en schat in elk experiment het aandeel. De spreiding van deze schattingen (de standaardafwijking) meet de epistemische onzekerheid na n worpen, en krimpt naarmate n groeit. De spreiding van losse worpen meet de aleatorische onzekerheid: bij een aandeel p is deze √(p(1 − p)), ongeveer 0,49 bij 0,6, hoeveel worpen je ook ziet. De spreiding van de schatting is deze spreiding gedeeld door √n, de wortel uit het aantal worpen.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("nl"))
    return


@app.cell(hide_code=True)
def text_idea_sets():
    mo.md(r"""
    **Een getal voor hoe onzeker.** Het geven van een voorspelling samen met de mate van onzekerheid heet **uncertainty quantification**. Een classifier geeft al een kans voor elk label, en toch verbergt één label alleen hoe onzeker het model is. Een **prediction set** laat het zien: neem de labels vanaf het waarschijnlijkste, tot de kansen samen een gekozen kansmassa halen, zoals 0,9. Een zeker model antwoordt met één label, een onzeker model met meer, zoals "9 of 4". Hoe groter de set, hoe groter de onzekerheid.

    ### Nieuwe woorden en tekens

    | Woord | Betekenis | Voorbeeld |
    |---|---|---|
    | **aleatorische onzekerheid** | spreiding in de uitkomsten, ook als je alles van het proces weet | de volgende worp van een punaise |
    | **epistemische onzekerheid** | wat je niet weet van het proces zelf; krimpt met data | het aandeel worpen met de punt omhoog na 10 worpen |
    | **uncertainty quantification** | een voorspelling geven samen met hoe onzeker de voorspelling is | een spreiding, of een set labels |
    | **prediction set** | de labels vanaf het waarschijnlijkste, tot de kansen samen een gekozen kansmassa halen | [9, 4] bij een kansmassa van 0,9 |
    | √n | de wortel uit het aantal worpen: 10 bij 100 worpen | `n ** 0.5` |
    | `rng.random((repeats, n)) < p` | een tabel met `True` en `False`, één rij per experiment, met ongeveer een aandeel p `True` | `rng.random((3, 5)) < 0.6` |
    | `drops.mean(axis=1)` | het gemiddelde van elke rij: met `True` als 1 en `False` als 0 het aandeel `True` in elke rij | `[0.6, 0.4, 0.8]` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo meet je de twee soorten onzekerheid, en laat je een classifier antwoorden met een set:

    1. Simuleer veel experimenten van elk n worpen met een bekend aandeel p: `drops = rng.random((repeats, n)) < p`.
    2. Schat het aandeel in elk experiment: het gemiddelde van elke rij.
    3. De standaardafwijking van deze schattingen is de epistemische onzekerheid na n worpen. De standaardafwijking van losse worpen (√(p(1 − p))) is de aleatorische onzekerheid.
    4. Voorspel de eerste uit de tweede: deel door √n.
    5. Loop bij een classifier de labels af vanaf het waarschijnlijkste, en neem een label zolang de labels tot nu toe samen minder kans hebben dan de gekozen kansmassa. De genomen labels vormen de *prediction set*.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 tot en met 3 van het recept met een dobbelsteen, met kans 1/6 op een zes: vijf experimenten van tien worpen. Voer de cel uit.
    """)
    return


@app.cell
def example_die():
    import numpy as np

    rng = np.random.default_rng(3)
    throws = rng.random((5, 10)) < 1 / 6   # 5 experimenten van 10 worpen: zes of niet
    shares = throws.mean(axis=1)           # het aandeel zessen in elk experiment
    print(shares)
    print(round(shares.std(), 3))          # de spreiding van de schattingen
    print(round(throws.std(), 3))          # de spreiding van losse worpen
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Met tien worpen per experiment lopen de vijf schattingen van het aandeel zessen van 0,0 tot 0,4, rond het echte 1/6 ≈ 0,17: de spreiding van deze schattingen is 0,136, dicht bij √(1/6 × 5/6) / √10 ≈ 0,118. Losse worpen hebben een spreiding van 0,367, dicht bij √(1/6 × 5/6) ≈ 0,373. Vijf experimenten meten een spreiding ruw; de oefeningen gebruiken er duizend.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_spread_of_estimates():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De spreiding van de schatting

        `spread_of_estimates(p, n, repeats, seed)` simuleert `repeats` experimenten van elk `n` worpen, met een punaise met kans `p` op de punt omhoog, en geeft de standaardafwijking van de geschatte aandelen. `np` is NumPy, `rng` maakt de willekeurige getallen uit `seed`, en `drops` is de tabel, één rij per experiment. Vervang de `...` in de regel met `estimates`: het aandeel worpen met de punt omhoog in elke rij.

        De check roept `spread_of_estimates(0.6, 100, 1000, 1)` aan: er moet ongeveer 0,051 uitkomen. Daarna nog vijf: 10 worpen, 1.000 worpen, een aandeel van 0,5, een aandeel van 0,9, en één worp per experiment.
        """),
        L.task("Neem het aandeel worpen met de punt omhoog in elke rij."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spread_of_estimates():
    box_spread_of_estimates = L.code_box("spread_of_estimates", lines=8)
    box_spread_of_estimates
    return (box_spread_of_estimates,)


@app.cell(hide_code=True)
def check_spread_of_estimates(box_spread_of_estimates):
    result_spread_of_estimates = L.check("spread_of_estimates", box_spread_of_estimates.value)
    result_spread_of_estimates
    return (result_spread_of_estimates,)


@app.cell(hide_code=True)
def hints_spread_of_estimates():
    L.hints(
        "spread_of_estimates",
        [
            "In het uitgewerkte voorbeeld gaf `throws.mean(axis=1)` het aandeel zessen in elk experiment.",
            "`drops` heeft één rij per experiment, en `axis=1` loopt langs een rij: het gemiddelde van een rij `True` en `False` is het aandeel `True`.",
            "`    estimates = drops.mean(axis=___)`",
        ],
        why="`drops.mean(axis=1)` geeft één geschat aandeel per experiment, 1.000 in totaal; `estimates.std()` is hoe ver deze schattingen van elkaar liggen. Met 100 worpen is dat ongeveer 0,05.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_predicted_spread():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Voorspel de spreiding

        `predicted_spread(p, n)` voorspelt de spreiding van oefening 1 zonder simulatie. `outcome_spread` is de spreiding van één worp, √(p(1 − p)). Vervang de `...`: de spreiding van het aandeel in `n` worpen, stap 4 van het recept.

        De check roept `predicted_spread(0.6, 100)` aan: er moet ongeveer 0,049 uitkomen. Daarna nog vijf, met dezelfde aandelen en aantallen worpen als in oefening 1.
        """),
        L.task("Deel de spreiding van één worp door de wortel uit het aantal worpen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_predicted_spread():
    box_predicted_spread = L.code_box("predicted_spread", lines=3)
    box_predicted_spread
    return (box_predicted_spread,)


@app.cell(hide_code=True)
def check_predicted_spread(box_predicted_spread):
    result_predicted_spread = L.check("predicted_spread", box_predicted_spread.value)
    result_predicted_spread
    return (result_predicted_spread,)


@app.cell(hide_code=True)
def hints_predicted_spread():
    L.hints(
        "predicted_spread",
        [
            "Stap 4 van het recept: de spreiding van de schatting is de spreiding van één worp gedeeld door √n.",
            "In Python is √n gelijk aan `n ** 0.5`.",
            "`    return outcome_spread / ___`",
        ],
        why="`outcome_spread / n ** 0.5` is 0,49 / 10 ≈ 0,049 bij 100 worpen: honderd keer zoveel worpen maakt de spreiding tien keer zo klein, zoals de simulatie van oefening 1 mat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_prediction_set():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een set labels

        De course trainde een logistische regressie op de 1.224 vieren en negens van de eigen handgeschreven cijfers, elk plaatje verkleind tot 14 bij 14 pixels; hoe een model de gewichten leert, is het onderwerp van [Logistische regressie trainen](/course/open/ml-train-logistic?lang=nl). Voor elk cijfer geeft het model de kans op een 9. Het model leest 197 van de 204 testcijfers goed, en is niet altijd zeker.

        `prediction_set(ranked, mass)` maakt van kansen een set. `ranked` is een lijst paren van een label en de kans erop, het waarschijnlijkste eerst, zoals `[(9, 0.8), (4, 0.2)]`. `chosen` is de set tot nu toe, een lijst, en `total` de kans van deze labels samen; de `for`-regel gaat langs elk `label` met de kans `p`. Vervang de twee keer `...`: neem het label zolang `total` nog onder `mass` ligt, en tel de kans erop bij `total` op.

        De check roept `prediction_set([(9, 0.8), (4, 0.2)], 0.9)` aan: er moet `[9, 4]` uitkomen. Daarna nog zes: een zekere 4, drie labels met samen precies de kansmassa, twee labels met samen precies de kansmassa, drie labels waarvan elk meetelt, één label, en een lage kansmassa.
        """),
        L.task("Neem labels zolang de labels tot nu toe minder kans hebben dan de kansmassa."),
    ])
    return


@app.cell(hide_code=True)
def exercise_prediction_set():
    box_prediction_set = L.code_box("prediction_set", lines=8)
    box_prediction_set
    return (box_prediction_set,)


@app.cell(hide_code=True)
def check_prediction_set(box_prediction_set):
    result_prediction_set = L.check("prediction_set", box_prediction_set.value)
    result_prediction_set
    return (result_prediction_set,)


@app.cell(hide_code=True)
def hints_prediction_set():
    L.hints(
        "prediction_set",
        [
            "Stap 5 van het recept: een label gaat de set in zolang de eerdere labels samen minder kans hebben dan de kansmassa.",
            "`total` houdt de kans van de genomen labels bij; vergelijk `total` met `mass`, en tel na `chosen.append(label)` de `p` erbij op.",
            "`        if total < ___:` en `            total = total + ___`",
        ],
        why="`if total < mass:` neemt een label zolang er nog niet genoeg kans is, en `total = total + p` houdt de som bij. Een 9 met 0,8 is niet genoeg voor 0,9, en de 4 komt erbij; een 4 met 0,97 is alleen al genoeg.",
    )
    return


@app.cell(hide_code=True)
def text_ambiguous():
    mo.md(r"""
    Bij een kansmassa van 0,9 bevatten de sets het juiste cijfer bij 203 van de 204 testcijfers, en 57 sets hebben twee cijfers. Dat is meer dan 9 op 10: dit model is voorzichtig, de kansen blijven iets te dicht bij het midden. Een model met een goede kalibratie, zoals in [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl), zou met kleinere sets dicht bij 9 op 10 uitkomen.

    ### Oefening 4. Een cijfer dat niemand kan lezen
    """)
    return


@app.cell(hide_code=True)
def choice_ambiguous_cell():
    choice_ambiguous = L.choice(
        "ambiguous",
        question="Stel je een cijfer voor met een handschrift waarin de helft van de lezers een 4 ziet, en de andere helft een 9. Het model geeft het cijfer een kans van 0,5. Welke soort onzekerheid is dat, vooral?",
        options={
            "right": "Aleatorisch: het plaatje zelf past bij beide",
            "epistemic": "Epistemisch: meer trainingsbeelden maken het model zeker",
            "pixels": "Epistemisch: het model heeft meer pixels van hetzelfde plaatje nodig",
            "none": "Geen van beide: een kans van 0,5 betekent dat het model kapot is en opnieuw getraind moet worden",
        },
        correct="right",
        why={
            "right": "Ook een perfecte lezer kan niet zien wat de schrijver bedoelde: de onzekerheid zit in het plaatje, net als bij de volgende worp van de punaise. Meer trainingsbeelden veranderen dit plaatje niet, en een goed model houdt de set [9, 4].",
            "epistemic": "Meer trainingsbeelden leren het model iets over andere cijfers. Verandert dat wat dit ene plaatje laat zien?",
            "pixels": "Mensen zien elke pixel en zijn het nog steeds oneens. Zou een scherpere kopie van hetzelfde cijfer de knoop doorhakken?",
            "none": "Als de lezers half om half verdeeld zijn, welke kans zou een perfect model dan geven?",
        },
    )
    choice_ambiguous
    return (choice_ambiguous,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Vijf modellen, steeds meer beelden

    Vijf logistische regressies leren elk van een eigen willekeurige greep uit de trainingsbeelden. Stel in hoeveel beelden elk model krijgt, en kijk naar acht testcijfers: elk punt is de kans op een 9 volgens één model, en boven de punten staat de *prediction set* van de vijf samen. Komt je `prediction_set` door de check, dan gebruikt de afbeelding je eigen functie.
    """)
    return


@app.cell(hide_code=True)
def explore_size():
    explore_images = mo.ui.slider(steps=list(C.TRAIN_SIZES), value=C.TRAIN_SIZES[0], show_value=True,
                                  label="Trainingsbeelden per model")
    explore_images
    return (explore_images,)


@app.cell(hide_code=True)
def explore_picture(box_prediction_set, explore_images):
    mo.Html(C.explore_html(explore_images.value, L.lang, C.learner_fn("prediction_set", box_prediction_set.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Met 20 beelden per model liggen de vijf modellen verspreid over de lijn, gemiddeld 0,50 uit elkaar: de modellen weten nog te weinig, en dat is epistemische onzekerheid. Met 600 beelden zijn de modellen het bijna eens, op 0,05 na, toch blijven cijfer 5 tot en met 8 ver van 0 en 1, en cijfer 7 staat precies in het midden. Voor deze cijfers helpen meer beelden van deze soort niet meer: voor dit eenvoudige model lijken deze cijfers half een 4 en half een 9. Een deel van zo'n rest kan aleatorisch zijn, een cijfer dat echt onduidelijk is; een deel kan het model zelf zijn, een rechte grens op 14 bij 14 pixels, en een beter model maakt dat deel kleiner.

    ### Onzekerheid in de praktijk

    Een model met een maat voor de eigen onzekerheid kan de moeilijke gevallen aan een mens geven: een scan met als set [gezond, ziek] gaat naar een arts, en een zekere scan niet. Epistemische onzekerheid waarschuwt ook als een model iets nieuws tegenkomt, zoals een besneeuwde weg voor een model dat alleen van zomerse wegen leerde: modellen met verschillende trainingsdata zijn het daar oneens. Methoden zoals *conformal prediction* bouwen *prediction sets* met een belofte over hoe vaak het juiste antwoord erin zit; deze methoden komen op een later niveau.

    ### Oefening 5. Een handschrift dat het model nooit zag
    """)
    return


@app.cell(hide_code=True)
def choice_new_style_cell():
    choice_new_style = L.choice(
        "new_style",
        question="Je geeft de vijf cijfermodellen vieren en negens geschreven met een dikke stift, een stijl uit geen enkel trainingsbeeld. De vijf modellen zijn het over deze cijfers erg oneens. Welke soort onzekerheid is dat, en wat helpt?",
        options={
            "right": "Epistemisch: trainingsbeelden in deze stijl",
            "aleatoric": "Aleatorisch: deze cijfers zijn onduidelijk, en niets helpt",
            "longer": "Aleatorisch: dezelfde modellen langer trainen",
            "mass": "Epistemisch: een set met een grotere kansmassa, zoals 0,99, zodat de sets altijd goed zijn",
        },
        correct="right",
        why={
            "right": "De modellen zagen deze stijl nooit, en weten niet hoe de stijl eruitziet: een gebrek aan kennis, en dat krimpt met voorbeelden van de stijl. Onenigheid tussen modellen met verschillende trainingsdata is precies een teken van deze soort onzekerheid.",
            "aleatoric": "Mensen lezen deze cijfers zonder moeite; alleen de modellen zijn de weg kwijt. Zit de twijfel in de cijfers, of in wat de modellen weten?",
            "longer": "Langer trainen op dezelfde beelden leert niets over de nieuwe stijl. Waar zouden de modellen de stijl leren?",
            "mass": "Een grotere kansmassa maakt de sets groter, en toch weten de modellen nog steeds niets van de stijl. Wat zou de modellen de stijl leren?",
        },
    )
    choice_new_style
    return (choice_new_style,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Een mate van geloof uit [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl) heeft nu twee bronnen: toeval in de uitkomsten, dat blijft, en onwetendheid over het proces, dat data wegneemt. Met de seeds uit [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) simuleerde je beide: de spreiding van een geschat aandeel daalt met √n, terwijl de spreiding van één worp 0,49 blijft. De kans op een 9 uit [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl) werd een *prediction set*, één cijfer als het model zeker is en twee als het model twijfelt, en vijf modellen met onenigheid lieten epistemische onzekerheid krimpen met meer beelden. De volgende les, *Warm is vaag: fuzzy verzamelingen*, gaat over een derde soort niet weten: woorden zonder scherpe grens, waar helemaal niets onbekend is.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(
    choice_ambiguous,
    choice_new_style,
    result_predicted_spread,
    result_prediction_set,
    result_spread_of_estimates,
):
    L.wrap_up(result_spread_of_estimates, result_predicted_spread, result_prediction_set, choice_ambiguous,
              choice_new_style)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
