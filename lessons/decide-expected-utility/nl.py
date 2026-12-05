# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les decide-expected-utility. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("decide-expected-utility", "nl")
    C = L.checks   # de paraplu, het weer van drie jaar, de voorspellers, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl) en [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_calibrated():
    quick_calibrated = L.choice(
        "quick-calibrated",
        question="Op de 77 dagen waarop de zorgvuldige voorspeller 70 % zei, regende het op 55. Wat zegt dat over deze voorspellingen?",
        options={
            "right": "De voorspellingen kloppen ongeveer",
            "wrong": "De voorspellingen kloppen niet, want het bleef op 22 dagen droog",
            "low": "De kans had hoger gemoeten",
            "nothing": "Niets, want een kans op regen voor één dag kun je nooit naast het weer van dezelfde dag leggen",
        },
        correct="right",
        why={
            "right": "55 van 77 is ongeveer 0,71: op de dagen met 70 % regende het op ongeveer 70 % ervan. Dat is een goede kalibratie, en in deze les worden zulke kansen beslissingen.",
            "wrong": "Bij een kans van 70 % verwacht je op ongeveer 3 van de 10 dagen droog weer. Hoeveel droge dagen passen erbij? Zie [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl).",
            "low": "55 van 77 is ongeveer 0,71. Ligt dat ver boven 0,7? Zie [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl).",
            "nothing": "Eén dag kun je niet controleren, alle dagen met dezelfde voorspelling samen wel. Op welk deel ervan hoort het te regenen? Zie [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl).",
        },
    )
    quick_calibrated
    return (quick_calibrated,)


@app.cell(hide_code=True)
def quick_check_false():
    quick_false = L.choice(
        "quick-false",
        question="Een spamfilter verplaatst een echte mail naar de spammap. Met spam als positieve klasse: hoe heet deze fout?",
        options={
            "right": "Een false positive",
            "negative": "Een false negative",
            "true": "Een true positive",
            "fine": "Een true negative, want de mail was echt negatief en het filter heeft er iets mee gedaan",
        },
        correct="right",
        why={
            "right": "Het filter zei spam, de positieve klasse, en had het mis. In deze les krijgt zo'n fout een prijs, en de prijs bepaalt de threshold.",
            "negative": "Een false negative is een doorgelaten spam. Wat zei het filter over deze mail? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
            "true": "De mail was geen spam, en de voorspelling klopte niet. Welk woord zegt dat de voorspelling fout was? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
            "fine": "Een true negative is een echte mail in de inbox. Wat voorspelde het filter hier? Zie [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl).",
        },
    )
    quick_false
    return (quick_false,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een model geeft kansen: 30 % regen, 80 % spam, 5 % kans op een tumor op een scan. Iemand moet nog beslissen: de paraplu meenemen, de mail verplaatsen, de patiënt terugroepen. De kans alleen zegt niet wat je moet doen, want de ene fout is veel erger dan de andere. Beslistheorie voegt samen wat je gelooft en wat je wilt, en maakt van een kans een keuze.

    **Een voorbeeld uit het dagelijks leven.** Een rookmelder gaat vaker af bij aangebrand brood dan je lief is. De makers kozen dat zelf: een vals alarm kost je een minuut, een gemiste brand kan alles kosten. Zo'n melder gaat af, ook als brand onwaarschijnlijk is.
    """)
    return


@app.cell(hide_code=True)
def predict_thirty():
    guess_thirty = L.guess(
        "thirty",
        question="De weerapp geeft 30 % kans op regen. Neem je een paraplu mee?",
        options={
            "right": "Dat hangt af van hoe erg je nat worden vindt",
            "no": "Nee: een droge dag is waarschijnlijker",
            "yes": "Ja: 30 % is een echte kans",
            "half": "Pas vanaf 50 %, want je moet altijd gokken op het waarschijnlijkste weer van de dag",
        },
        reveal="**Dat hangt af van hoe erg je nat worden vindt.** Een kans zegt wat je gelooft, en niet wat je wilt. Met de getallen van deze les wint de paraplu vanaf een kans van ongeveer 0,21, en bij 0,3 neem je de paraplu mee; vind je nat worden minder erg, dan ligt de grens hoger.",
    )
    guess_thirty
    return (guess_thirty,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat je gelooft en wat je wilt.** In *Hoe zeker ben je? Kans als mate van geloof* was een voorspelling een mate van geloof: hoe zeker je bent van regen. Een beslissing vraagt nog iets: hoe goed elke uitkomst voor jou is.

        **Utiliteit.** Geef elke uitkomst van elke keuze een getal voor hoe goed de uitkomst voor jou is: de **utiliteit**. Voor de paraplu, van 0 voor de slechtste tot 100 voor de beste:

        | | het regent | het blijft droog |
        |---|---|---|
        | paraplu | 75: droog, en je sjouwt de paraplu mee | 80: je sjouwt de paraplu voor niets mee |
        | geen paraplu | 0: doorweekt | 100: droog en niets te dragen |

        **Verwachte utiliteit.** Weeg elke utiliteit met de kans erop en tel alles op: de **verwachte utiliteit** van een keuze. Bij een kans op regen van 0,3 geeft de paraplu 0,3 × 75 + 0,7 × 80 = 78,5, en geen paraplu 0,3 × 0 + 0,7 × 100 = 70.

        **De beste keuze.** Neem de keuze met de hoogste verwachte utiliteit: hier de paraplu, ook al is een droge dag waarschijnlijker. Deze regel is de kern van de **beslistheorie**: de studie van kiezen onder onzekerheid.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Waar de keuze omslaat.** De twee lijnen snijden elkaar waar beide keuzes evenveel waard zijn: 80 − 5 × kans = 100 − 100 × kans, bij een kans van 20/95, ongeveer 0,21. Onder deze kans laat je de paraplu thuis, erboven neem je de paraplu mee. Geef je nat worden een utiliteit van 50 in plaats van 0, dan neem je de paraplu pas mee vanaf 20/45, ongeveer 0,44.

        **Een classifier beslist net zo.** Een spamfilter geeft een mail een kans p op spam. Een echte mail naar de spammap verplaatsen kost `lost`, een spam in de inbox laten staan kost `missed`. Verplaatsen kost gemiddeld (1 − p) × `lost`, houden p × `missed`: verplaats de mail als verplaatsen minder kost. De grens ligt bij `lost` / (`lost` + `missed`): bij 0,5 als beide evenveel kosten, de threshold uit *Meer dan accuracy: precision en recall*, en bij 10/11, ongeveer 0,91, als een verloren echte mail tien keer zoveel kost.
        """),
        L.watch_out("Een verwachte utiliteit is zo goed als de kansen erin. Een voorspeller met een goede kalibratie, zoals in *Hoe zeker ben je? Kans als mate van geloof*, geeft kansen om mee te wegen; een te zekere voorspeller zegt 0 % op dagen met toch regen, en je paraplu blijft thuis."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **utiliteit** | een getal voor hoe goed een uitkomst voor jou is | 0 voor doorweekt, 100 voor droog zonder paraplu |
    | **verwachte utiliteit** | de utiliteiten van de uitkomsten van een keuze, elk gewogen met de kans erop, opgeteld | 0,3 × 75 + 0,7 × 80 = 78,5 |
    | **beslistheorie** | de studie van kiezen onder onzekerheid, met als regel de hoogste verwachte utiliteit te kiezen | paraplu of niet, spammap of inbox |
    | `for option in table` | loopt langs de keys van een dictionary, één per ronde | `option` is `'umbrella'`, daarna `'none'` |
    | `highest is None` | `True` zolang `highest` nog `None` bevat, en de eerste ronde nog niets bewaard heeft | de eerste keuze wordt altijd bewaard |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kies je met de verwachte utiliteit:

    1. Zet de keuzes en de uitkomsten op een rij, zoals paraplu of niet, en regen of droog.
    2. Geef elke uitkomst van elke keuze een utiliteit.
    3. Weeg voor elke keuze elke utiliteit met de kans op de uitkomst en tel alles op: de verwachte utiliteit.
    4. Neem de keuze met de hoogste verwachte utiliteit.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 tot en met 4 voor de paraplu, bij een kans op regen van 0,3. Voer de cel uit.
    """)
    return


@app.cell
def example_umbrella():
    utilities = {"umbrella": [75, 80], "none": [0, 100]}   # bij regen, bij droog weer
    rain = 0.3
    for option in utilities:
        when_rain = utilities[option][0]
        when_dry = utilities[option][1]
        value = rain * when_rain + (1 - rain) * when_dry
        print(option, round(value, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De paraplu is 0,3 × 75 + 0,7 × 80 = 22,5 + 56 = 78,5 waard, en geen paraplu 0,3 × 0 + 0,7 × 100 = 70. De paraplu wint met 8,5: een droge dag is waarschijnlijker, toch is doorweekt raken zoveel erger dan een paraplu dragen dat zelfs een kans van 0,3 de doorslag geeft.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_expected_utility():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Verwachte utiliteit

        `expected_utility(probs, utilities)` krijgt de kansen op de uitkomsten en de utiliteiten ervan, in dezelfde volgorde, en geeft de verwachte utiliteit. `total` begint bij 0, en `for i in range(len(probs))` loopt langs de uitkomsten. Vervang de `...`: `total` plus de kans op uitkomst `i` keer de utiliteit ervan.

        De check roept `expected_utility([0.3, 0.7], [75, 80])` aan: de paraplu bij een kans op regen van 0,3, en 78,5 moet terugkomen. Daarna nog vijf, met onder meer drie uitkomsten en één enkele uitkomst.
        """),
        L.task("Tel elke utiliteit keer de kans erop bij elkaar op."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_utility():
    box_expected_utility = L.code_box("expected_utility", lines=5)
    box_expected_utility
    return (box_expected_utility,)


@app.cell(hide_code=True)
def check_expected_utility(box_expected_utility):
    result_expected_utility = L.check("expected_utility", box_expected_utility.value)
    result_expected_utility
    return (result_expected_utility,)


@app.cell(hide_code=True)
def hints_expected_utility():
    L.hints(
        "expected_utility",
        [
            "In het uitgewerkte voorbeeld was `value` gelijk aan `rain * when_rain + (1 - rain) * when_dry`: een kans keer een utiliteit, voor elke uitkomst, opgeteld.",
            "`probs[i]` is de kans op uitkomst `i`, en `utilities[i]` de utiliteit ervan. Elke ronde telt het product op bij wat `total` al bevat.",
            "`        total = total + ___ * utilities[i]`",
        ],
        why="`total = total + probs[i] * utilities[i]` telt voor elke uitkomst de kans keer de utiliteit op bij het lopende totaal: 0,3 × 75 + 0,7 × 80 = 78,5 voor de paraplu.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_best():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De beste keuze

        `best(rain, table)` krijgt een kans op regen en een tabel met voor elke keuze de utiliteit bij regen en bij droog weer. De functie geeft de naam van de keuze met de hoogste verwachte utiliteit: stap 4 van het recept. `choice` en `highest` onthouden de beste keuze tot nu toe en de waarde ervan, en `for option in table` loopt langs de keuzes. Vervang de twee keer `...`: `value`, de verwachte utiliteit van `table[option]` met de kansen `[rain, 1 - rain]`, met de `expected_utility` van de course; en `option, value`, om te onthouden als `value` hoger is dan `highest`.

        De check roept `best(0.3, UMBRELLA)` aan, met `UMBRELLA` de tabel `{'umbrella': [75, 80], 'none': [0, 100]}`: `'umbrella'` moet terugkomen. Daarna nog zes: de kansen 0,1, 0,9, 0,2 en 0,25, een tabel met drie manieren van reizen, en een tabel met één keuze.
        """),
        L.task("Reken voor elke keuze de verwachte utiliteit uit, en geef de naam van de hoogste terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_best():
    box_best = L.code_box("best", lines=7)
    box_best
    return (box_best,)


@app.cell(hide_code=True)
def check_best(box_best):
    result_best = L.check("best", box_best.value)
    result_best
    return (result_best,)


@app.cell(hide_code=True)
def hints_best():
    L.hints(
        "best",
        [
            "`table[option]` is de lijst met twee utiliteiten van één keuze, zoals `[75, 80]`: de eerste bij regen, de tweede bij droog weer.",
            "De kansen staan in dezelfde volgorde als de utiliteiten: `[rain, 1 - rain]`. Is `value` hoger dan `highest`, dan krijgen `choice` en `highest` allebei een nieuwe waarde.",
            "`        value = expected_utility([rain, 1 - rain], ___)` en `            choice, highest = option, ___`",
        ],
        why="`value = expected_utility([rain, 1 - rain], table[option])` is de verwachte utiliteit van één keuze, en `choice, highest = option, value` onthoudt de keuze als de keuze alle eerdere keuzes verslaat. Na de loop bevat `choice` de beste: de paraplu bij 0,3, met 78,5 tegen 70.",
    )
    return


@app.cell(hide_code=True)
def text_flip():
    mo.md(r"""
    Je `best` neemt de beslissing bij elke kans op regen. De afbeelding onder je check laat zien waar je `best` omslaat van geen paraplu naar de paraplu.

    ### Oefening 3. Waar de keuze omslaat
    """)
    return


@app.cell(hide_code=True)
def choice_flip_cell():
    choice_flip = L.choice(
        "flip",
        question="Vanaf ongeveer welke kans op regen is de paraplu de betere keuze, met de utiliteiten van de paraplu?",
        options={
            "right": "Vanaf ongeveer 0,21",
            "half": "Vanaf 0,5",
            "seventy": "Vanaf 0,75",
            "always": "Bij elke kans, want met de paraplu zak je nooit onder 75 en zonder paraplu kun je tot 0 zakken",
        },
        correct="right",
        why={
            "right": "De paraplu is 80 − 5 × kans waard en geen paraplu 100 − 100 × kans. Beide zijn gelijk bij 20/95, ongeveer 0,21: vanaf daar wint de paraplu.",
            "half": "Bij 0,5 is de paraplu 77,5 waard en geen paraplu 50. Is de paraplu bij een lagere kans al beter?",
            "seventy": "75 is de utiliteit van de paraplu bij regen, en geen kans. Waar zijn de twee verwachte utiliteiten gelijk?",
            "always": "Bij een kans van 0 geeft geen paraplu 100 en de paraplu 80. Welke keuze wint op een dag met zeker droog weer?",
        },
    )
    choice_flip
    return (choice_flip,)


@app.cell(hide_code=True)
def text_exercise_to_spam():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. Een spamfilter dat zijn fouten weegt

        `to_spam(p, lost, missed)` krijgt de kans `p` dat een mail spam is, de prijs `lost` van een echte mail in de spammap, en de prijs `missed` van een spam in de inbox. De functie geeft `True` als verplaatsen gemiddeld minder kost. Vervang de twee keer `...`: `move`, de kans op een echte mail, `1 - p`, keer `lost`; en `keep`, de kans op spam, `p`, keer `missed`. De beslissing staat in de laatste regel: `return move < keep`.

        De check roept `to_spam(0.8, 10, 1)` aan: een verloren echte mail kost tien keer zoveel als een spam in de inbox, en `False` moet terugkomen, ook al is de mail waarschijnlijk spam. Daarna nog vijf, met andere kansen en prijzen.
        """),
        L.task("Weeg elke prijs met de kans op de fout, en verplaats de mail als verplaatsen minder kost."),
    ])
    return


@app.cell(hide_code=True)
def exercise_to_spam():
    box_to_spam = L.code_box("to_spam", lines=4)
    box_to_spam
    return (box_to_spam,)


@app.cell(hide_code=True)
def check_to_spam(box_to_spam):
    result_to_spam = L.check("to_spam", box_to_spam.value)
    result_to_spam
    return (result_to_spam,)


@app.cell(hide_code=True)
def hints_to_spam():
    L.hints(
        "to_spam",
        [
            "Verplaatsen gaat alleen mis als de mail echt is, en de kans daarop is `1 - p`; houden gaat alleen mis als de mail spam is, met kans `p`.",
            "Elke gemiddelde prijs is een kans keer een prijs: de kans op de fout, keer wat de fout kost.",
            "`    move = (1 - p) * ___` en `    keep = p * ___`",
        ],
        why="`move = (1 - p) * lost` is de gemiddelde prijs van verplaatsen, en `keep = p * missed` de gemiddelde prijs van houden. Bij p = 0,8 met prijzen 10 en 1 kost verplaatsen 2 en houden 0,8: de mail blijft staan.",
    )
    return


@app.cell(hide_code=True)
def text_threshold():
    mo.md(r"""
    Je `to_spam` verplaatst een mail zodra `p` voorbij `lost` / (`lost` + `missed`) komt: ongeveer 0,91 als een verloren mail 10 kost en een gemiste spam 1.

    ### Oefening 5. De threshold van 0,5
    """)
    return


@app.cell(hide_code=True)
def choice_threshold_cell():
    choice_threshold = L.choice(
        "threshold",
        question="Een spamfilter verplaatst elke mail met een kans op spam boven 0,5. Wanneer is dat de beste threshold?",
        options={
            "right": "Als beide fouten evenveel kosten",
            "middle": "Altijd, want 0,5 ligt in het midden",
            "rare": "Als spam zeldzaam is",
            "never": "Nooit, want een filter mag een mail alleen verplaatsen als het helemaal zeker is, bij een kans van 1",
        },
        correct="right",
        why={
            "right": "De grens ligt bij `lost` / (`lost` + `missed`), en dat is precies 0,5 als `lost` en `missed` gelijk zijn. Met andere prijzen schuift de beste threshold op.",
            "middle": "Met `lost` 10 en `missed` 1 lag de grens bij ongeveer 0,91. Wat maakt de twee kanten van 0,5 gelijk?",
            "rare": "Hoe vaak spam komt, zit al in `p`. Wat bepaalt verder waar de grens ligt?",
            "never": "Bij een threshold van 1 blijft elke spam in de inbox, en elke spam kost `missed`. Is dat goedkoper dan af en toe een verloren mail?",
        },
    )
    choice_threshold
    return (choice_threshold,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Drie jaar paraplu's

    Het weer uit *Hoe zeker ben je? Kans als mate van geloof* komt terug: 1.095 dagen, met regen op 437 ervan, en de drie voorspellers. Kies een voorspeller en hoe erg je nat worden vindt, en zie wat het oplevert om dag na dag deze voorspeller te volgen met `best`. Komt je eigen `best` door de check, dan gebruikt de afbeelding je eigen functie.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_forecaster = mo.ui.dropdown(options=C.FORECASTER_NAMES["nl"], value="zorgvuldig", label="Voorspeller")
    explore_wet = mo.ui.slider(steps=list(C.WET_STEPS), value=0, show_value=True, label="Utiliteit van nat worden")
    mo.hstack([explore_forecaster, explore_wet], justify="start")
    return explore_forecaster, explore_wet


@app.cell(hide_code=True)
def explore_picture(box_best, explore_forecaster, explore_wet):
    mo.Html(C.explore_html(explore_forecaster.value, explore_wet.value, L.lang, C.learner_fn("best", box_best.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Met de zorgvuldige voorspeller en een utiliteit van 0 voor nat worden neem je de paraplu op 651 van de 1.095 dagen mee en krijg je 81,9 per dag: 3,9 meer dan altijd een paraplu, goed voor 78,0, en 8,1 minder dan het weer van tevoren weten, goed voor 90,0. De klimaatvoorspeller zegt elke dag 40 %, boven 0,21: deze voorspeller volgen betekent altijd de paraplu, en 78,0, net zoveel als zonder voorspelling. Een voorspelling is pas iets waard als je er anders door kiest. Hoe minder erg je nat worden vindt, hoe minder vaak je de paraplu meeneemt: bij een utiliteit van 50 pas vanaf een kans van ongeveer 0,44, op 435 dagen.

    ### Waar dit idee vandaan komt

    In 1738 schreef Daniel Bernoulli dat je een gok moet beoordelen op de utiliteit van wat de gok oplevert, en niet op het geld: duizend dukaten betekenen voor een arme meer dan voor een rijke, ook al krijgen de arme en de rijke hetzelfde bedrag. In 1947, in de tweede druk van het boek *Theory of Games and Economic Behavior*, lieten John von Neumann en Oskar Morgenstern zien dat een paar consequente regels voor keuzes tussen gokken genoeg zijn: je kiest dan alsof je utiliteiten met kansen weegt. Daaruit groeide de beslistheorie, en elk model dat van een kans een action maakt, van een spamfilter tot een zelfrijdende auto, maakt ergens deze keuze.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl) gaf voorspellingen als mate van geloof en controleerde de kalibratie ervan; hier werd dat geloof, gewogen met utiliteiten, een beslissing, en waren de voorspellingen van de zorgvuldige voorspeller 3,9 per dag waard. [Meer dan accuracy: precision en recall](/course/open/ml-confusion-matrix?lang=nl) zei dat de threshold afhangt van welke fout meer kost; hier reken je de threshold uit met de twee prijzen. De volgende les, *Wat een jaar gezondheid mag kosten: utiliteiten in publieke beslissingen*, zet utiliteiten in op grotere schaal: hoe overheden een getal plakken op een jaar gezondheid.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_flip, choice_threshold, result_best, result_expected_utility, result_to_spam):
    L.wrap_up(result_expected_utility, result_best, choice_flip, result_to_spam, choice_threshold)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
