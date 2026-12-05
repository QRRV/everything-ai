# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les fuzzy-control. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("fuzzy-control", "nl")
    C = L.checks   # de ventilator en de verwarming, de kamer, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Eerst twee korte vragen over [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cut():
    quick_cut = L.choice(
        "quick-cut",
        question="Middel is 1 bij 50 %, en de regel vuurt met 0,5. Wat is de afgekapte verzameling bij 50 %, bij Mamdani inference?",
        options={
            "right": "0,5",
            "full": "1",
            "zero": "0",
            "sum": "1,5, de graad plus de sterkte, want een vurende regel telt op bij de eigen outputverzameling",
        },
        correct="right",
        why={
            "right": "De regel kapt middel af op 0,5, en de graad 1 wordt 0,5. Deze les maakt van zo’n afgekapte en samengevoegde vorm één getal.",
            "full": "1 is middel zonder afkappen. Wat gebeurt er met elke graad boven de hoogte waarmee de regel vuurt? Zie [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl).",
            "zero": "Een regel met sterkte 0,5 houdt een deel van de verzameling over. Tot welke hoogte? Zie [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl).",
            "sum": "Een graad loopt van 0 tot 1, en een regel kapt de verzameling af. Waar past 1,5? Zie [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl).",
        },
    )
    quick_cut
    return (quick_cut,)


@app.cell(hide_code=True)
def quick_check_sugeno():
    quick_sugeno = L.choice(
        "quick-sugeno",
        question="Twee regels vuren met 0,6 en 0,2; de eerste geeft 50 %, de tweede 90 %. Wat is het antwoord van Sugeno?",
        options={
            "right": "60 %",
            "no-divide": "48 %",
            "plain": "70 %",
            "strongest": "50 %, de snelheid van de sterkste regel, want Sugeno houdt alleen de sterkst vurende regel over",
        },
        correct="right",
        why={
            "right": "(0,6 × 50 + 0,2 × 90) / (0,6 + 0,2) = 48 / 0,8 = 60. In deze les werkt de centroid net zo, met alle 101 snelheden van een vorm.",
            "no-divide": "48 is de som van de gewogen snelheden. Door welk getal deel je nog? Zie [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl).",
            "plain": "70 is het gewone gemiddelde van 50 en 90, alsof beide regels even hard vuren. Welke regel vuurt harder? Zie [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl).",
            "strongest": "Sugeno weegt de snelheden van alle regels met hoe sterk elke regel vuurt. Wat voegt de regel met 0,2 toe? Zie [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl).",
        },
    )
    quick_sugeno
    return (quick_sugeno,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De regels van Mamdani eindigen met een vorm, en een machine heeft één getal nodig: een snelheid voor de ventilator, een vermogen voor de verwarming, een kracht op de rem. Defuzzificatie maakt dit getal, en zo worden fuzzy regels een controller: meten, beslissen en bijsturen, keer op keer. Zulke controllers sturen treinen, wasmachines en klimaatsystemen, en in deze les bouw je er een voor een gesimuleerde kamer.

    **Een voorbeeld uit het dagelijks leven.** Een goede bestuurder achter een langzamere auto remt niet op het laatste moment hard om daarna weer op te trekken, en gaat geleidelijk van het gas af, een beetje en dan nog een beetje, tot de afstand goed is. Vuistregels als *is de afstand klein, rem dan wat af* geven een rustige rit; met alleen vol gas en vol remmen wordt iedereen in de auto wagenziek.
    """)
    return


@app.cell(hide_code=True)
def predict_thermostat():
    guess_thermostat = L.guess(
        "thermostat",
        question="Een aan-uitthermostaat verwarmt een koude kamer op vol vermogen onder 20 °C en slaat af bij 20 °C of warmer. Wat gebeurt er met de temperatuur van de kamer?",
        options={
            "right": "De temperatuur blijft rond 20 °C schommelen",
            "settles": "De temperatuur komt precies op 20 °C tot rust",
            "climbs": "De temperatuur stijgt ver boven 20 °C",
            "never": "De kamer haalt 20 °C nooit, want de verwarming slaat af voordat de kamer warm genoeg is",
        },
        reveal="**De temperatuur blijft rond 20 °C schommelen.** Net onder 20 °C werkt de verwarming op vol vermogen, en de kamer schiet voorbij 20 °C; boven 20 °C staat de verwarming uit, en de kamer koelt weer af tot onder 20 °C. In de kamer van deze les schommelt de temperatuur eindeloos tussen ongeveer 19,2 en 20,8 °C. Een fuzzy controller zet het vermogen geleidelijk lager naarmate de kamer dichter bij 20 °C komt.",
    )
    guess_thermostat
    return (guess_thermostat,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Eén getal uit een vorm.** De vorm van Mamdani inference omzetten in één getal heet **defuzzificatie**. Bij 22 °C heeft de vorm van de ventilator een vlakke top op 0,5 van 38 tot 62 % (de afgekapte top van middel) en een lagere top op 0,4 van 70 tot 100 % (de afgekapte top van snel). Welke snelheid past het best?

    **De centroid.** De centroid is het zwaartepunt van de vorm: elke snelheid gewogen met de graad, gedeeld door de som van de graden. Dit is het gewogen gemiddelde van Sugeno, met alle 101 snelheden als getallen en de graden van de vorm als gewichten. Bij 22 °C geeft de centroid 63,8 %: de top van middel trekt richting 50 %, en de lange top van snel trekt richting de hoge snelheden.

    **Het midden van de top.** Het midden van de top (in het Engels *mean of maximum*) kijkt alleen naar het hoogste deel van de vorm en neemt het midden van deze snelheden. Bij 22 °C is het hoogste deel de top van middel van 38 tot 62 %, en het antwoord is 50 %. Deze methode is snel, en negeert alles onder de top.

    **Fuzzy control.** Bij **fuzzy control** draait een machine op fuzzy regels en defuzzificatie: meten, de regels toepassen, defuzzificeren, de machine instellen, en opnieuw meten. Een verwarming heeft drie regels over het vermogen van 0 tot 100 %: als te koud, dan veel vermogen; als goed, dan middel; als te warm, dan weinig vermogen. Te koud is 1 bij 16 °C of kouder en 0 bij 20 °C, goed is een driehoek van 16 °C via 20 °C naar 24 °C, en te warm is 0 bij 20 °C en 1 bij 24 °C of warmer. Weinig, middel en veel vermogen hebben de vormen van langzaam, middel en snel. Met de centroid is het vermogen 83,7 % bij 16 °C, 65,7 % bij 18 °C, 50 % bij 20 °C, 34,3 % bij 22 °C en 16,3 % bij 24 °C: hoe warmer de kamer, hoe zachter de verwarming.

    **De kamer.** Elke stap lekt een tiende van het verschil met buiten (5 °C) weg, en de verwarming voegt 0,03 °C toe per procent vermogen. Bij 20 °C lekt 1,5 °C weg, en 50 % vermogen brengt 1,5 °C terug: de fuzzy verwarming houdt de kamer op deze temperatuur. Een aan-uitthermostaat geeft 100 % onder 20 °C en niets vanaf 20 °C.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("nl"))
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **defuzzificatie** | de vorm van Mamdani inference omzetten in één getal | de vorm bij 22 °C wordt 63,8 % |
    | centroid | het zwaartepunt van een vorm: elke waarde gewogen met de graad, gedeeld door de som van de graden | 63,8 % bij 22 °C |
    | midden van de top | het gemiddelde van de waarden waar de vorm het hoogst is | 50 % bij 22 °C |
    | **fuzzy control** | een machine besturen met fuzzy regels en defuzzificatie, bij elke stap opnieuw gemeten en ingesteld | een verwarming houdt een kamer op 20 °C |
    | `a == a.max()` | een boolean mask met `True` waar de array `a` de hoogste waarde haalt | `np.array([0.2, 0.5, 0.5]) == 0.5` geeft `[False, True, True]` |
    | `a[mask].mean()` | het gemiddelde van de waarden van `a` waar `mask` `True` is | `np.array([38, 50, 62]).mean()` is 50,0 |
    | een functie als waarde | een functie kan naar een andere functie gaan, net als een getal | `simulate(on_off, 15, 3)` geeft `on_off` aan `simulate` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo houdt een fuzzy controller een kamer warm:

    1. Meet de temperatuur en pas de fuzzy regels toe: de samengevoegde vorm van Mamdani over het vermogen van 0 tot 100 %.
    2. Bepaal één getal. Centroid: vermenigvuldig elke waarde met de graad, tel deze producten op, en deel door de som van de graden. Midden van de top: neem de waarden waar de vorm het hoogst is, en het gemiddelde van deze waarden.
    3. Zet de verwarming op dit vermogen.
    4. Laat de kamer veranderen: een tiende van het verschil met buiten lekt weg, en er komt 0,03 °C bij per procent vermogen. Begin daarna weer bij stap 1.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept met de hand: de centroid van de vorm van de ventilator bij 22 °C, met vier snelheden in plaats van alle 101. De dictionary `shape` bevat de graad van de samengevoegde vorm bij elk van de vier snelheden, uit het uitgewerkte voorbeeld van de les over fuzzy regels. Voer de cel uit.
    """)
    return


@app.cell
def example_centroid():
    shape = {30: 0.2, 50: 0.5, 70: 0.4, 90: 0.4}   # snelheid: graad, bij 22 °C
    top = 0
    bottom = 0
    for speed, degree in shape.items():
        top = top + speed * degree   # elke snelheid keer de graad, opgeteld
        bottom = bottom + degree     # de graden, opgeteld
        print(speed, degree, round(top, 2), round(bottom, 2))
    print(round(top / bottom, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke geprinte regel toont de snelheid, de graad, en de twee lopende sommen: boven de gewogen snelheden en onder de graden. Na de vier snelheden geeft 95 gedeeld door 1,5 het getal 63,33 %. Met alle 101 snelheden is de centroid 63,8 %: vier snelheden zijn een ruwe schets van de vorm, en elke snelheid ertussen telt ook mee.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_centroid():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De centroid

        `centroid(shape)` neemt een array `shape` met de graden van een samengevoegde vorm, één voor elke snelheid in `SPEEDS` (0 tot 100 %), en geeft de centroid. Vervang de twee keer `...`, stap 2 van het recept: `weighted`, elke snelheid keer de graad, en de som van `weighted` gedeeld door de som van `shape`.

        De check roept `centroid(shape_22)` aan, de samengevoegde vorm van de ventilator bij 22 °C: ongeveer 63,83 moet terugkomen. Daarna nog vijf: de vormen bij 24, 12 en 26 °C, `MEDIUM` alleen, en een vorm met overal 1.
        """),
        L.task("Weeg elke snelheid met de graad, en deel door de som van de graden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_centroid():
    box_centroid = L.code_box("centroid", lines=3)
    box_centroid
    return (box_centroid,)


@app.cell(hide_code=True)
def check_centroid(box_centroid):
    result_centroid = L.check("centroid", box_centroid.value)
    result_centroid
    return (result_centroid,)


@app.cell(hide_code=True)
def hints_centroid():
    L.hints(
        "centroid",
        [
            "In het uitgewerkte voorbeeld telde `top` elke snelheid keer de graad op, en `bottom` de graden. Met arrays past elk van de twee in één regel.",
            "`shape * SPEEDS` vermenigvuldigt twee arrays plek voor plek, en `.sum()` telt alle waarden van een array op.",
            "`    weighted = shape * ___` en `    return weighted.sum() / ___.sum()`",
        ],
        why="`weighted = shape * SPEEDS` geeft elke snelheid keer de graad, en `weighted.sum() / shape.sum()` deelt de som door het totale gewicht: ongeveer 63,83 bij 22 °C. `np.average(SPEEDS, weights=shape)` doet hetzelfde in één keer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_mean_of_max():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het midden van de top

        `mean_of_max(shape)` neemt hetzelfde soort array en geeft het gemiddelde van de snelheden waar `shape` het hoogst is. Vervang de twee keer `...`: `top`, een boolean mask met `True` waar `shape` gelijk is aan het maximum `shape.max()`, en het gemiddelde van de snelheden in `SPEEDS` met `True` in `top`.

        De check roept `mean_of_max(shape_22)` aan: 50,0 moet terugkomen, het midden van de top van 38 tot 62 %. Daarna dezelfde vijf vormen als bij oefening 1.
        """),
        L.task("Kies de snelheden waar de vorm het hoogst is, en neem het gemiddelde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_mean_of_max():
    box_mean_of_max = L.code_box("mean_of_max", lines=3)
    box_mean_of_max
    return (box_mean_of_max,)


@app.cell(hide_code=True)
def check_mean_of_max(box_mean_of_max):
    result_mean_of_max = L.check("mean_of_max", box_mean_of_max.value)
    result_mean_of_max
    return (result_mean_of_max,)


@app.cell(hide_code=True)
def hints_mean_of_max():
    L.hints(
        "mean_of_max",
        [
            "In *Warm is vaag: fuzzy verzamelingen* maakte `degrees > 1` een boolean mask. Hier is de vergelijking met de hoogste graad, `shape.max()`.",
            "`SPEEDS[top]` houdt alleen de snelheden met `True` in `top`, en `.mean()` geeft het gemiddelde.",
            "`    top = shape == ___` en `    return SPEEDS[___].mean()`",
        ],
        why="`top = shape == shape.max()` is `True` bij elke snelheid van het hoogste deel, en `SPEEDS[top].mean()` geeft het midden van deze snelheden: 50,0 bij 22 °C, voor de top van 38 tot 62 %.",
    )
    return


@app.cell(hide_code=True)
def text_jump():
    mo.md(r"""
    Je twee functies zijn het bij 22 °C oneens: 63,8 % tegenover 50 %. Bij 24 °C schuift de centroid door naar 71,9 %, en het midden van de top springt naar 90 %. Tussen de twee temperaturen vuurt de regel voor mild steeds zwakker, en de regel voor warm steeds sterker.

    ### Oefening 3. Waarom de sprong?
    """)
    return


@app.cell(hide_code=True)
def choice_jump_cell():
    choice_jump = L.choice(
        "jump",
        question="Van 22 °C naar 24 °C schuift de centroid van 63,8 % naar 71,9 %, en springt het midden van de top van 50 % naar 90 %. Waarom springt het midden van de top?",
        options={
            "right": "Het hoogste deel verschuift van middel naar snel",
            "rounding": "Afrondingsfouten in de vorm",
            "faster": "Warme lucht vraagt een veel snellere ventilator",
            "sum": "Het midden van de top telt alle graden van de vorm op, en bij 24 °C zijn dat er veel meer",
        },
        correct="right",
        why={
            "right": "Bij 22 °C is de afgekapte top van middel (0,5) hoger dan de top van snel (0,4); bij 24 °C is de top van snel (0,6) hoger dan de top van middel (0,25). Het midden van de top ziet alleen het hoogste deel, en springt van de ene top naar de andere; de centroid weegt elke snelheid en schuift geleidelijk.",
            "rounding": "De vormen zijn exact berekend. Welk deel van de vorm is het hoogst bij 22 °C, en welk deel bij 24 °C?",
            "faster": "Beide methoden krijgen dezelfde vorm uit dezelfde regels. Waar kijkt het midden van de top naar, en waar kijkt de centroid naar?",
            "sum": "Alle graden optellen doet de centroid. Welke snelheden gebruikt het midden van de top?",
        },
    )
    choice_jump
    return (choice_jump,)


@app.cell(hide_code=True)
def text_exercise_simulate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. De kamer simuleren

        `simulate(controller, start, steps)` laat de kamer `steps` stappen lopen vanaf de temperatuur `start`, en geeft de lijst `temps` met alle temperaturen, het begin meegeteld. `controller` is een functie zoals `on_off` of `fuzzy_heater`: de functie neemt een temperatuur en geeft het vermogen van de verwarming, van 0 tot 100 %. `fuzzy_heater` past de drie regels van de verwarming toe en neemt de centroid. De `for`-loop `for k in range(steps)` loopt één keer per stap, en `power` is wat `controller` zegt bij de laatste temperatuur, `temps[-1]`. Vervang de `...` door één regel, stap 4 van het recept: voeg de volgende temperatuur toe aan `temps`, de laatste temperatuur plus `LEAK` (0,1) keer `OUTSIDE - temps[-1]`, plus `HEAT` (0,03) keer `power`. `OUTSIDE` is 5.

        De check roept `simulate(on_off, 15, 3)` aan: `[15, 17.0, 18.8, 20.42]` moet terugkomen. Daarna nog vijf: aan-uit vanaf 22 °C, de fuzzy verwarming bij 20 °C, een verwarming met altijd half vermogen vanaf 5 °C, helemaal geen stappen, en de fuzzy verwarming vanaf 15 °C voor 10 stappen.
        """),
        L.task("Tel de laatste temperatuur, het weglekken naar buiten en de warmte van deze stap op, en voeg de uitkomst toe aan de lijst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_simulate():
    box_simulate = L.code_box("simulate", lines=6)
    box_simulate
    return (box_simulate,)


@app.cell(hide_code=True)
def check_simulate(box_simulate):
    result_simulate = L.check("simulate", box_simulate.value)
    result_simulate
    return (result_simulate,)


@app.cell(hide_code=True)
def hints_simulate():
    L.hints(
        "simulate",
        [
            "Vanaf 15 °C met vol vermogen: 15 + 0,1 × (5 − 15) + 0,03 × 100 = 15 − 1 + 3 = 17. Het middelste deel is negatief zolang de kamer warmer is dan buiten.",
            "`temps.append(x)` zet `x` achteraan de lijst `temps`, en `temps[-1]` is de laatste temperatuur tot nu toe.",
            "`        temps.append(temps[-1] + LEAK * (___ - temps[-1]) + HEAT * ___)`",
        ],
        why="`temps.append(temps[-1] + LEAK * (OUTSIDE - temps[-1]) + HEAT * power)` neemt de laatste temperatuur, haalt een tiende van het verschil met buiten eraf, en telt 0,03 °C per procent vermogen op. Vanaf 15 °C geeft aan-uit 17,0, 18,8 en 20,42 °C.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### De kamer bij elk weer

    Stel de temperatuur buiten in en kijk 60 stappen lang naar beide controllers, vanaf 15 °C. Komt je `centroid` door de check, dan gebruikt de fuzzy verwarming je eigen functie.
    """)
    return


@app.cell(hide_code=True)
def explore_outside():
    explore_outside_slider = mo.ui.slider(steps=list(C.OUTSIDES), value=C.OUTSIDE, show_value=True,
                                          label="Buiten (°C)")
    explore_outside_slider
    return (explore_outside_slider,)


@app.cell(hide_code=True)
def explore_picture(box_centroid, explore_outside_slider):
    mo.Html(C.explore_html(explore_outside_slider.value, L.lang, C.learner_fn("centroid", box_centroid.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Bij 5 °C buiten kruipt de fuzzy kamer naar 20 °C en blijft daar. Bij 0 °C komt de kamer tot rust op 18,5 °C, bij −5 °C op 17,0 °C, en bij 15 °C op 23,0 °C: de regels geven bij 20 °C in elk weer 50 %, en alleen bij 5 °C buiten vult 50 % precies aan wat er weglekt. De aan-uitkamer blijft in elk weer dicht bij 20 °C, en blijft schommelen, van 17,7 tot 20,2 °C bij −5 °C. Echte fuzzy controllers hebben vaak een tweede input (hoe snel de temperatuur verandert), en zo zien de regels de kamer afdrijven en sturen de regels bij.

    ### Fuzzy control in de praktijk

    Fuzzy control werd eind jaren tachtig beroemd in Japan. Sinds 1987 laat de metro van Sendai de treinen optrekken en remmen met fuzzy regels, en kort daarna kwamen wasmachines, rijstkokers en videocamera’s met fuzzy control op de markt. De regels zijn goed te lezen en bij te stellen, en hebben geen exacte formule van de machine nodig. Veel controllers gebruiken nu exacte formules of geleerde modellen; fuzzy regels blijven waar een ingenieur kennis in woorden wil opschrijven.

    ### Oefening 5. Waarom schommelt aan-uit?
    """)
    return


@app.cell(hide_code=True)
def choice_swing_cell():
    choice_swing = L.choice(
        "swing",
        question="Waarom blijft de aan-uitkamer bij 5 °C buiten schommelen tussen ongeveer 19,2 en 20,8 °C, terwijl de fuzzy kamer op 20 °C blijft?",
        options={
            "right": "Het vermogen springt alleen tussen 0 en 100 %",
            "outside": "Het is buiten kouder dan binnen",
            "model": "De kamer koelt te langzaam af",
            "target": "De aan-uitthermostaat mikt op 21 °C, een graad boven het doel, om de kamer veilig te houden",
        },
        correct="right",
        why={
            "right": "Net onder 20 °C duwt vol vermogen de kamer voorbij 20 °C; net boven 20 °C laat geen vermogen de kamer weer onder 20 °C zakken. De fuzzy verwarming zet het vermogen geleidelijk lager naarmate de kamer dichter bij 20 °C komt, en komt uit op de 50 % waarmee de kamer op 20 °C blijft.",
            "outside": "Beide kamers hebben buiten dezelfde 5 °C. Wat doen de twee controllers anders rond 20 °C?",
            "model": "Beide kamers koelen op dezelfde manier af. Welk vermogen geeft de aan-uitthermostaat net onder 20 °C?",
            "target": "`on_off` schakelt precies bij 20 °C. Welke vermogens kan de thermostaat geven, en wat doet dat net onder en net boven 20 °C?",
        },
    )
    choice_swing
    return (choice_swing,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Mamdani eindigde in [Als het warm is, draait de ventilator snel: fuzzy regels](/course/open/fuzzy-inference?lang=nl) met een vorm; hier maakten de centroid en het midden van de top er één getal van, en drie regels met een centroid hielden een gesimuleerde kamer op 20 °C, rustiger dan een aan-uitthermostaat. Hiermee eindigt het fuzzy deel van de basis. Daarna volgt *Oorzaken en aanwijzingen in één afbeelding: een Bayesian network*: terug naar kansen, met een afbeelding van oorzaken en aanwijzingen, om te redeneren van wat je ziet naar wat je niet ziet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_jump, choice_swing, result_centroid, result_mean_of_max, result_simulate):
    L.wrap_up(result_centroid, result_mean_of_max, choice_jump, result_simulate, choice_swing)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
