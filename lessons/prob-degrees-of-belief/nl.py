# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les prob-degrees-of-belief. Route: course/route/lessen/onzekerheid.yaml. Checks, het weer, de voorspellers en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-degrees-of-belief", "nl")
    C = L.checks   # het weer, de drie voorspellers, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [De regel van Bayes](/course/open/prob-bayes?lang=nl) en [Broadcasting](/course/open/np-broadcasting?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="De regel van Bayes neemt een prior en nieuw bewijs. Wat geeft de regel terug?",
        options={
            "right": "De posterior: wat je gelooft na het bewijs",
            "stays": "Weer de prior: bewijs verandert niets aan een prior",
            "evidence": "Het bewijs alleen: de prior gaat weg",
            "average": "Het gemiddelde van prior en bewijs, half om half, wat het bewijs ook zegt",
        },
        correct="right",
        why={
            "right": "De posterior is de prior, bijgewerkt met het bewijs. Zo'n kans verandert met wat je weet: een mate van geloof, het idee van deze les.",
            "stays": "Bij een positieve test voor een zeldzame ziekte ging de kans op ziek zijn omhoog, al veel minder dan de test doet denken. Bleef de prior staan? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "evidence": "De prior vergeten heeft een eigen naam: de base-rate fallacy. Wat doet de regel met de prior? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "average": "De regel van Bayes vermenigvuldigt de prior met hoe waarschijnlijk het bewijs is, en deelt door de kans op het bewijs. Is dat een gemiddelde? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def quick_check_broadcast():
    quick_broadcast = L.choice(
        "quick-broadcast",
        question="`p` heeft de shape (3, 7) en `rained` de shape (7,). Welke shape heeft `p - rained`?",
        options={
            "right": "(3, 7)",
            "seven": "(7,)",
            "three": "(3,)",
            "error": "Geen: de shapes passen niet, en NumPy stopt met een fout",
        },
        correct="right",
        why={
            "right": "Rechts uitgelijnd zijn 7 en 7 gelijk, en de ontbrekende lengte telt als 1 en rekt uit tot 3: `rained` gaat van elke rij van `p` af. Oefening 2 heeft precies dat nodig.",
            "seven": "Broadcasting rekt de kleinere shape uit tot de grotere; een rij valt nooit weg. Hoeveel rijen heeft `p`? Zie [Broadcasting](/course/open/np-broadcasting?lang=nl).",
            "three": "Een aftrekking werkt getal voor getal, en geeft zoveel getallen als de grootste array bevat. Hoeveel is dat? Zie [Broadcasting](/course/open/np-broadcasting?lang=nl).",
            "error": "Lijn de shapes rechts uit: 7 tegen 7, en 3 tegen niets. Telt een ontbrekende lengte als 1? Zie [Broadcasting](/course/open/np-broadcasting?lang=nl).",
        },
    )
    quick_broadcast
    return (quick_broadcast,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Morgen gebeurt slechts één keer. Zegt een weerapp dat er morgen 70% kans op regen is, dan kan dat niet betekenen dat het op 70% van alle morgens regent: er is er slechts één. De 70% zegt hoe zeker de voorspeller is dat het gaat regenen: een **mate van geloof**. Veel kansen in AI zijn van deze soort. Geeft een model 0,9 voor een handgeschreven 7, dan zegt het model hoe zeker het is over dit ene beeld.

    Eén dag laat niet zien of een mate van geloof goed was: regen op een dag met 70% bewijst niets, en een droge dag ook niet. Veel dagen kunnen het wel. Regende het op ongeveer 70% van alle dagen met 70%? Klopt dat op elk niveau, dan heeft de voorspeller een goede **kalibratie**, en de **Brier score** geeft elke voorspeller één getal voor hoe goed de voorspellingen waren. In deze les geef je drie voorspellers over drie jaar een score, en teken je een afbeelding waarop je ziet welke voorspeller je kunt vertrouwen.

    **Een voorbeeld uit het dagelijks leven.** Een vriend zegt over veel dingen dat het zeker is. Na een tijdje weet je hoe vaak het klopt, en lees je *zeker* als *waarschijnlijk*. Je hebt de woorden van je vriend bijgesteld: je vergeleek wat er gezegd werd met wat er gebeurde, vele keren.
    """)
    return


@app.cell(hide_code=True)
def predict_meaning():
    guess_meaning = L.guess(
        "meaning",
        question="Een weerapp zegt: morgen 70% kans op regen in Utrecht. Wat betekent de 70%, denk je?",
        options={
            "time": "Het regent 70% van de dag",
            "area": "Het regent op 70% van de regio",
            "right": "Op elke plek is de kans op regen 70%",
            "experts": "Zeven van de tien voorspellers bij de weerdienst verwachten morgen regen",
        },
        reveal="**Op elke plek is de kans op regen 70%.** Het KNMI geeft de kans dat er op een vaste plek in de loop van de dag minstens 0,3 mm regen valt; de weerdienst van de Verenigde Staten neemt minstens 0,01 inch. In een onderzoek uit 2005 vroegen Gigerenzer en anderen aan mensen in Amsterdam, Athene, Berlijn, Milaan en New York wat 30% kans op regen betekent. In de Europese steden was het vaakst gekozen antwoord regen gedurende 30% van de tijd, en daarna regen op 30% van het gebied; alleen in New York gaf een meerderheid de lezing van de weerdienst zelf.",
    )
    guess_meaning
    return (guess_meaning,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Twee lezingen van een kans.** Een kans kan een frequentie zijn: een zuivere dobbelsteen geeft op de lange duur een zes bij ongeveer 1 op de 6 worpen. Of een kans is een **mate van geloof**: hoe zeker je bent van één ding dat één keer gebeurt, van 0 (zeker dat het niet gebeurt) tot 1 (zeker dat het wel gebeurt). De regel van Bayes verandert een mate van geloof als er bewijs komt: de prior wordt de posterior. Beide lezingen volgen dezelfde regels van de kansrekening; de volgende les laat zien waarom een mate van geloof dat moet.

    **De weerdienst van de course.** Drie voorspellers geven elke dag een kans op regen voor één plek, drie jaar lang: 1.095 dagen. Zoals op een weerapp is elke voorspelling een veelvoud van 10%. De course simuleerde het weer, en kent de echte kans op regen van elke dag:

    - de klimaatvoorspeller zegt elke dag 40%: het deel van de regendagen over de drie jaar;
    - de zorgvuldige voorspeller zegt de echte kans van elke dag, afgerond op 10%;
    - de stellige voorspeller begint bij dezelfde echte kans, en schuift de kans verder van 40% af: een echte kans van 70% wordt 90%, en een kans van 20% wordt 10%. Op bijna de helft van de dagen zegt deze voorspeller 0% of 100%.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("nl"))
    return


@app.cell(hide_code=True)
def text_idea_score():
    mo.md(r"""
    **Voorspellingen scoren: de Brier score.** Schrijf een voorspelling als een getal p tussen 0 en 1, en wat er gebeurde als o: 1 als het regende, 0 als het droog bleef. Het kwadratische verschil (p − o)² is 0 bij 100% op een regendag, 0,49 bij 70% op een droge dag, en 1 bij 100% op een droge dag. De **Brier score** is het gemiddelde van deze kwadratische verschillen over alle dagen, en hoe lager, hoe beter. Een voorspeller met elke dag 50% scoort 0,25, wat het weer ook doet. Glenn Brier stelde de score in 1950 voor om weersverwachtingen te beoordelen.

    **Kalibratie.** Een voorspeller heeft een goede **kalibratie** als wat de voorspeller zegt ook gebeurt: op alle dagen met 70% regende het op ongeveer 70% van de dagen, en zo bij elk niveau. Een kalibratiediagram heeft een stip voor elke voorspelling: naar rechts wat er gezegd werd, omhoog op welk deel van deze dagen het regende. De stippen van een voorspeller met een goede kalibratie liggen op de diagonaal. Is een voorspeller te zeker, dan liggen de stippen rechts onder de diagonaal (de voorspeller zei 90%, en het regende minder vaak) en links erboven.

    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **mate van geloof** | hoe zeker je bent van één ding, als kans van 0 tot 1 | 70% kans op regen morgen |
    | **Brier score** | het gemiddelde van (p − o)² over veel voorspellingen; lager is beter | 0,25 bij elke dag 50% |
    | **kalibratie** | hoe goed voorspellingen kloppen met wat er gebeurt: van de dagen met p kwam een deel p uit | 70% gezegd, regen op 71% |
    | kalibratiediagram | een stip voor elke voorspelling: naar rechts wat er gezegd werd, omhoog wat er gebeurde | stippen op de diagonaal |
    | `(p - rained) ** 2` | het kwadratische verschil van alle dagen tegelijk | `[0.01 0.49]` |
    | `.mean(axis=1)` | het gemiddelde langs elke rij: één getal per rij | één score per voorspeller |
    | `rained[percent == 70]` | de uitkomsten van de dagen met de voorspelling 70%, gekozen met een mask | `rained[days].mean()` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo geef je voorspellers een score en kijk je naar de kalibratie:

    1. Maak van de percentages getallen tussen 0 en 1: `p = percent / 100`.
    2. Score: neem het gemiddelde van `(p - rained) ** 2` over de dagen; voor meer voorspellers tegelijk langs elke rij.
    3. Kalibratie: kies voor elk percentage de dagen met deze voorspelling met een mask, en neem het gemiddelde van `rained` op deze dagen.
    4. Vergelijk: een lagere Brier score is beter, en stippen op de diagonaal betekenen dat wat er gezegd werd ook gebeurde.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept, op vier dagen. Voer de cel uit.
    """)
    return


@app.cell
def example_four_days():
    import numpy as np

    p = np.array([0.9, 0.7, 0.2, 0.5])   # vier voorspellingen
    rained = np.array([1, 0, 0, 1])      # 1: het regende, 0: het bleef droog
    errors = (p - rained) ** 2
    print(errors)
    print(round(errors.mean(), 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De 90% op de eerste dag zat er dichtbij en kost 0,01. De 70% op de droge tweede dag kost 0,49, het meest van de vier, en de 50% op de vierde dag kost 0,25, zoals 50% altijd doet. De Brier score van deze vier dagen is het gemiddelde: 0,1975. Er komt 0,01 uit en niet 0,1, want het verschil staat in het kwadraat: een kleine misser kost heel weinig, en een grote misser veel.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_brier():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De Brier score

        `brier(p, rained)` geeft de Brier score van de voorspellingen `p`, getallen tussen 0 en 1, tegen de uitkomsten `rained`, 1 voor regen en 0 voor een droge dag: twee arrays van dezelfde lengte. Vervang de `...`: `errors` is het kwadratische verschil van elke dag. De `return`-regel neemt het gemiddelde met `errors.mean()` en maakt er een gewoon getal van met `float`.

        De check roept `brier(week, week_rained)` aan, waarin `week` de eerste week van de zorgvuldige voorspeller bevat, `[0.6, 0.4, 1.0, 0.2, 0.2, 0.8, 0.0]`, en `week_rained` wat er gebeurde, `[0, 0, 1, 0, 0, 0, 0]`: er moet ongeveer 0,177 uitkomen. Daarna nog vier: zeker en goed, elke dag 50%, zeker en fout, en de zorgvuldige voorspeller over alle drie jaar.
        """),
        L.task("Neem het kwadraat van het verschil tussen voorspelling en uitkomst, voor alle dagen tegelijk."),
    ])
    return


@app.cell(hide_code=True)
def exercise_brier():
    box_brier = L.code_box("brier", lines=3)
    box_brier
    return (box_brier,)


@app.cell(hide_code=True)
def check_brier(box_brier):
    result_brier = L.check("brier", box_brier.value)
    result_brier
    return (result_brier,)


@app.cell(hide_code=True)
def hints_brier():
    L.hints(
        "brier",
        [
            "Stap 2 van het recept, zoals in het uitgewerkte voorbeeld: ook daar waren de voorspellingen `p` en de uitkomsten `rained`.",
            "`p - rained` haalt de uitkomst van elke dag van de voorspelling af, en `** 2` neemt het kwadraat van elk verschil.",
            "`    errors = (p - ___) ** ___`",
        ],
        why="`(p - rained) ** 2` is het kwadratische verschil van elke dag, en `errors.mean()` het gemiddelde: 0,177 voor de eerste week, waarin de 80% op de droge zesde dag het meest kost, 0,64.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_brier_each():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Eén score per voorspeller

        `brier_each(p, rained)` geeft één Brier score per voorspeller. `p` heeft een rij per voorspeller en een kolom per dag, de shape (3, 1095): de klimaatvoorspeller, de zorgvuldige en de stellige voorspeller, als getallen tussen 0 en 1. `rained` heeft één getal per dag, de shape (1095,), en `p - rained` haalt `rained` van elke rij af, door broadcasting. Vervang de twee keer `...`: `errors` is het kwadratische verschil van elke dag van elke voorspeller, en de functie geeft het gemiddelde van elke rij terug.

        De check roept `brier_each(p, rained)` aan: er moeten drie getallen uitkomen, ongeveer 0,240, 0,152 en 0,163. Daarna nog drie: twee kleine rijen van drie dagen, één rij, en de eerste week van alle drie de voorspellers.
        """),
        L.task("Neem het kwadraat van de verschillen in de hele matrix, en geef het gemiddelde langs elke rij terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_brier_each():
    box_brier_each = L.code_box("brier_each", lines=3)
    box_brier_each
    return (box_brier_each,)


@app.cell(hide_code=True)
def check_brier_each(box_brier_each):
    result_brier_each = L.check("brier_each", box_brier_each.value)
    result_brier_each
    return (result_brier_each,)


@app.cell(hide_code=True)
def hints_brier_each():
    L.hints(
        "brier_each",
        [
            "Stap 2 van het recept, voor drie voorspellers tegelijk. De eerste regel is de regel van oefening 1: broadcasting laat de regel werken op de hele matrix.",
            "Een gemiddelde per rij gaat langs elke rij: `axis=1` laat één getal per rij over, en `axis=0` één per kolom.",
            "`    errors = (p - rained) ** 2` en `    return errors.mean(axis=___)`",
        ],
        why="`(p - rained) ** 2` heeft de shape (3, 1095), en `errors.mean(axis=1)` geeft één Brier score per voorspeller: 0,240 voor klimaat, 0,152 voor zorgvuldig en 0,163 voor stellig.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rain_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een stip van het kalibratiediagram

        `rain_share(percent, rained, level)` geeft het deel van de regendagen onder de dagen waarop een voorspeller `level` procent zei. `percent` bevat de hele percentages van de voorspeller, één per dag, en `rained` de uitkomsten. Vervang de twee keer `...`: `days` is de mask van de dagen waarop `percent` gelijk is aan `level`, en de functie geeft het gemiddelde van `rained` op deze dagen terug, als gewoon getal met `float`.

        De check roept `rain_share(careful, rained, 70)` aan, waarin `careful` de 1.095 percentages van de zorgvuldige voorspeller bevat: er moet ongeveer 0,714 uitkomen. Daarna nog vier: de stellige voorspeller bij 100% en bij 0%, de klimaatvoorspeller bij 40%, en vijf dagen waarvan er twee 30% kregen.
        """),
        L.task("Kies de dagen met deze voorspelling met een mask, en geef het deel ervan met regen terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rain_share():
    box_rain_share = L.code_box("rain_share", lines=3)
    box_rain_share
    return (box_rain_share,)


@app.cell(hide_code=True)
def check_rain_share(box_rain_share):
    result_rain_share = L.check("rain_share", box_rain_share.value)
    result_rain_share
    return (result_rain_share,)


@app.cell(hide_code=True)
def hints_rain_share():
    L.hints(
        "rain_share",
        [
            "Stap 3 van het recept. Een vergelijking op een array geeft een mask: `percent == level` is `True` op de dagen met deze voorspelling.",
            "`rained[days]` houdt alleen de uitkomsten van deze dagen, en het gemiddelde van nullen en enen is het deel enen.",
            "`    days = percent == ___` en `    return float(rained[___].mean())`",
        ],
        why="`days = percent == level` markeert de dagen met de voorspelling, en `rained[days].mean()` is het deel ervan met regen: 55 van de 77, ongeveer 0,714, voor de zorgvuldige voorspeller bij 70%.",
    )
    return


@app.cell(hide_code=True)
def text_bold():
    mo.md(r"""
    ### Oefening 4. Wat is er mis met de stellige voorspeller?

    Hier is het kalibratiediagram van de stellige voorspeller, getekend door de course.
    """)
    return


@app.cell(hide_code=True)
def bold_picture():
    mo.Html(C.bold_html("nl"))
    return


@app.cell(hide_code=True)
def choice_bold_cell():
    choice_bold = L.choice(
        "bold",
        question="Zei de stellige voorspeller 100%, dan regende het op 89% van deze dagen; zei de voorspeller 0%, dan op 8%. Wat is er mis met de voorspellingen?",
        options={
            "right": "Te zeker: verder van 40% af dan het weer was",
            "unsure": "Niet zeker genoeg: dichter bij 40% dan het weer was",
            "fine": "Niets: 89% ligt dicht genoeg bij 100%",
            "luck": "Niet te zeggen: drie jaar zijn te weinig dagen om een voorspeller te beoordelen",
        },
        correct="right",
        why={
            "right": "Aan beide kanten was het weer minder zeker dan de voorspelling: de stippen liggen rechts onder de diagonaal en links erboven. Dat kost Brier score: 0,163, tegen 0,152 voor de zorgvuldige voorspeller, met de echte kans.",
            "unsure": "Een voorspeller met te weinig zekerheid zegt 70% op dagen waarop het negen van de tien keer regent. Aan welke kant van het echte deel vallen de 100% en de 0% van de stellige voorspeller?",
            "fine": "Op een dag met 100% kost een droge dag (1 − 0)² = 1, het meest wat een dag kan kosten. Op hoeveel van de 175 dagen met 100% bleef het droog?",
            "luck": "Op 175 dagen met 100% bleef het 19 keer droog, en op 357 dagen met 0% regende het 28 keer. Ziet een voorspeller met terecht zoveel zekerheid zoveel verrassingen?",
        },
    )
    choice_bold
    return (choice_bold,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Hoe stellig is het best?

    De slider bepaalt hoe ver een voorspeller de echte kans van 40% af schuift: 0 geeft de klimaatvoorspeller, 1 de zorgvuldige en 1,6 de stellige. Links het kalibratiediagram van deze voorspeller; rechts de Brier score bij elke stelligheid, met deze gemarkeerd. Komen je `brier` en je `rain_share` door de check, dan gebruikt de afbeelding je eigen functies.
    """)
    return


@app.cell(hide_code=True)
def explore_boldness():
    explore_bold = mo.ui.slider(C.RANGE[0], C.RANGE[1], step=C.RANGE[2], value=1.6, show_value=True, label="Stelligheid")
    explore_bold
    return (explore_bold,)


@app.cell(hide_code=True)
def explore_picture(box_brier, box_rain_share, explore_bold):
    mo.Html(C.explore_html(explore_bold.value, L.lang, C.learner_fn("brier", box_brier.value),
                           C.learner_fn("rain_share", box_rain_share.value)))
    return


@app.cell(hide_code=True)
def text_models():
    mo.md(r"""
    ### Modellen zijn ook voorspellers

    Geeft een model een kans, dan is dat een voorspelling, en je controleert het model op dezelfde manier: met de Brier score van de kansen, en met een kalibratiediagram van hoe vaak het model bij elke kans goed zat. In 2017 vonden Guo en anderen dat grote moderne modellen voor beelden en tekst vaak te zeker zijn, zoals de stellige voorspeller: het model geeft een hogere kans dan hoe vaak het goed zit. Na het trainen bracht een kleine correctie op extra data de modellen veel dichter bij de diagonaal.

    ### Oefening 5. Een goede kalibratie, en toch de slechtste
    """)
    return


@app.cell(hide_code=True)
def choice_climate_cell():
    choice_climate = L.choice(
        "climate",
        question="De klimaatvoorspeller zegt elke dag 40%, en het regende op 39,9% van de dagen: de ene stip ligt op de diagonaal. Waarom is de Brier score, 0,240, toch de slechtste van de drie?",
        options={
            "right": "Het onderscheidt nooit een regendag van een droge dag",
            "level": "40% is het verkeerde getal: het moet 39,9% zijn",
            "always": "Een goede kalibratie scoort altijd slecht",
            "rounding": "De voorspellingen zijn afgerond op hele tientallen, en het afronden kost het meest",
        },
        correct="right",
        why={
            "right": "Kalibratie zegt dat de getallen kloppen, niet dat de getallen helpen. De zorgvuldige voorspeller heeft ook een goede kalibratie, en de voorspellingen verschillen per dag: gemiddeld 24% op de droge dagen en 61% op de regendagen, met kleinere kwadratische verschillen. De klimaatvoorspeller zegt op allebei 40%. De Brier score beloont beide: kloppende voorspellingen, zo zeker als het weer toelaat.",
            "level": "Met elke dag 39,9% wordt de score minder dan een miljoenste beter. Wat zou de voorspeller op een regendag anders moeten zeggen dan op een droge dag?",
            "always": "Ook de stippen van de zorgvuldige voorspeller liggen dicht bij de diagonaal, en deze voorspeller scoort 0,152, de beste van de drie. Wat doet de zorgvuldige voorspeller wat de klimaatvoorspeller niet doet?",
            "rounding": "De klimaatvoorspeller zegt precies 40% en rondt niets af. Wat kost 0,16 op elke droge dag en 0,36 op elke regendag?",
        },
    )
    choice_climate
    return (choice_climate,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Een mate van geloof is wat [De regel van Bayes](/course/open/prob-bayes?lang=nl) bijwerkt: de prior en de posterior zijn de mate van geloof zonder en met het bewijs. Je `brier_each` haalt `rained` van elke rij af met [Broadcasting](/course/open/np-broadcasting?lang=nl) en neemt het gemiddelde langs elke rij, en je `rain_share` kiest de dagen van één voorspelling met een mask, zoals in [Delen van een array kiezen](/course/open/np-indexing?lang=nl). Een voorspeller kan een goede kalibratie hebben en je toch weinig vertellen, zoals de klimaatvoorspeller; de Brier score beloont een goede kalibratie samen met zoveel zekerheid als het weer toelaat. De volgende les laat zien waarom een mate van geloof de regels van de kansrekening moet volgen, want anders kan een bookmaker van je winnen, wat het weer ook doet: *Waarom geloof moet optellen: het Dutch book*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_bold, choice_climate, result_brier, result_brier_each, result_rain_share):
    L.wrap_up(result_brier, result_brier_each, result_rain_share, choice_bold, choice_climate)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
