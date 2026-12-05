# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les prob-dutch-book. Route: course/route/lessen/onzekerheid.yaml. Checks, de prijzen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("prob-dutch-book", "nl")
    C = L.checks   # de prijzen, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl) en [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_brier():
    quick_brier = L.choice(
        "quick-brier",
        question="Een voorspeller zegt een heel jaar lang elke dag 50%. Wat is de Brier score?",
        options={
            "right": "0,25, wat het weer ook doet",
            "zero": "0: 50% zit er nooit ver naast",
            "half": "0,5: de helft van de voorspellingen is fout",
            "depends": "Dat hangt af van het aantal regendagen, en is nog niet te zeggen",
        },
        correct="right",
        why={
            "right": "Elke dag is het verschil 0,5, bij regen en bij droog weer, en 0,5 in het kwadraat is 0,25. In deze les wordt een mate van geloof een prijs.",
            "zero": "Op een regendag is (0,5 − 1)² geen 0. Wat is het wel? Zie [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl).",
            "half": "De Brier score telt geen foute dagen, maar neemt het kwadraat van het verschil op elke dag. Wat is 0,5 in het kwadraat? Zie [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl).",
            "depends": "Op een regendag is het verschil 0,5, en op een droge dag ook. Doet het aantal regendagen er dan nog toe? Zie [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl).",
        },
    )
    quick_brier
    return (quick_brier,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="Een lot kost 2 euro. Met kans 0,1 levert het 10 euro op, en anders niets. Wat win je gemiddeld?",
        options={
            "right": "−1 euro",
            "prize": "8 euro: de hoofdprijs min de prijs van het lot",
            "one": "1 euro",
            "fair": "0 euro: bij elk kansspel speel je gemiddeld quitte",
        },
        correct="right",
        why={
            "right": "Gemiddeld is de hoofdprijs 0,1 × 10 = 1 euro waard, en het lot kost 2: −1 euro. Oefening 1 doet dit voor elke prijs.",
            "prize": "Je wint de 10 euro alleen met kans 0,1. Wat is de hoofdprijs gemiddeld waard? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "one": "1 euro is wat de hoofdprijs gemiddeld waard is. Heb je het lot al betaald? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "fair": "Je speelt quitte als de prijs gelijk is aan wat het spel gemiddeld uitbetaalt. Wat betaalt dit lot gemiddeld uit? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een mate van geloof is een getal van 0 tot 1, zoals de 70% van een weerapp. Tot nu toe hoeft je geloof over verschillende dingen niet bij elkaar te passen: je kunt 0,6 geloven dat het morgen regent, en 0,5 dat het droog blijft. Deze les laat zien wat er dan misgaat. Koop en verkoop je weddenschappen tegen de prijzen van je geloof, dan kan iemand een rij weddenschappen samenstellen waarmee je geld kwijtraakt, wat er ook gebeurt: een **Dutch book**.

    Bookmakers rekenen hetzelfde, van de andere kant. Maak van de prijzen van een bookmaker voor één wedstrijd kansen, en de kansen tellen op tot meer dan 100%: het extra deel houdt de bookmaker, wie er ook wint. De regels van de kansrekening bieden de uitweg: geloof volgens deze regels is niet zeker te verslaan. Een mate van geloof moet zich daardoor aan dezelfde regels houden als een frequentie.

    **Een voorbeeld uit het dagelijks leven.** Je betaalt 1 euro om je fiets te ruilen voor een bakfiets, 1 euro om de bakfiets te ruilen voor een tandem, en 1 euro om de tandem te ruilen voor je fiets. Een handelaar laat je de cirkel rond ruilen: je eindigt met je eigen fiets en 3 euro minder, en de handelaar kan nog een rondje doen. Geloof dat niet optelt, is op dezelfde manier te gebruiken.
    """)
    return


@app.cell(hide_code=True)
def predict_tomorrow():
    guess_tomorrow = L.guess(
        "tomorrow",
        question="Je gelooft 0,6 dat het morgen regent, en 0,5 dat het droog blijft. Een bookmaker verkoopt je twee loten tegen je eigen prijzen: een lot van 0,60 euro dat 1 euro oplevert als het regent, en een lot van 0,50 euro dat 1 euro oplevert als het droog blijft. Wat gebeurt er morgen, denk je?",
        options={
            "rain": "Je wint 0,40 euro als het regent, en raakt 0,50 euro kwijt als het droog blijft",
            "even": "Gemiddeld niets: elk lot is redelijk tegen je eigen prijs",
            "right": "Je raakt 0,10 euro kwijt, wat het weer ook doet",
            "win": "Je wint, want een van de loten betaalt altijd uit",
        },
        reveal="**Je raakt 0,10 euro kwijt, wat het weer ook doet.** De twee loten kosten samen 1,10 euro, en morgen betaalt precies één lot 1 euro uit: bij regen en bij droog weer krijg je 1 euro terug. Elk lot lijkt op zichzelf redelijk, tegen je eigen prijs; samen kosten de loten je zeker geld. Zo'n rij weddenschappen is een Dutch book tegen je.",
    )
    guess_tomorrow
    return (guess_tomorrow,)


@app.cell(hide_code=True)
def text_idea():
    mo.md(r"""
    ## Het idee

    **Geloof als prijs.** Denk aan een lot dat 1 euro oplevert als iets gebeurt, en niets als het niet gebeurt. Hoeveel is zo'n lot je waard? Geloof je 0,6 dat het morgen regent, dan is het regenlot gemiddeld 0,60 euro waard: 1 euro met kans 0,6. Onder 0,60 euro zou je het lot kopen; erboven verkoop je het liever. Bij deze prijs is de verwachte winst 0: dat is de **redelijke prijs**, je mate van geloof uitgedrukt in geld. Frank Ramsey schreef dit in 1926 op, en Bruno de Finetti bouwde er in de jaren dertig een theorie van de kansrekening op.

    **Een Dutch book.** Een bookmaker mag tegen je redelijke prijzen loten kopen en verkopen, en bekijkt alle loten samen. Van regen en droog gebeurt er precies één. Tellen je prijzen op tot meer dan 1, dan verkoopt de bookmaker je elk lot: je betaalt meer dan 1 euro, en precies één lot betaalt 1 euro terug. Tellen je prijzen op tot minder dan 1, dan koopt de bookmaker elk lot van je: je krijgt nu minder dan 1 euro, en betaalt morgen 1 euro uit. Hoe dan ook raak je het verschil kwijt, wat er ook gebeurt. Zo'n rij weddenschappen heet een **Dutch book**.
    """)
    return


@app.cell(hide_code=True)
def idea_picture():
    mo.Html(C.idea_html("nl"))
    return


@app.cell(hide_code=True)
def text_idea_rules():
    mo.md(r"""
    **De regels van de kansrekening als bescherming.** Alleen prijzen met een totaal van precies 1 laten geen Dutch book toe, en hetzelfde geldt voor de andere regels van de kansrekening: elk geloof tegen een van deze regels in is zeker te verslaan. Frequenties volgen de regels vanzelf, want de delen regendagen en droge dagen tellen altijd op tot 1. Een mate van geloof moet de regels bewust volgen. Prijzen met een totaal van 1,10 zijn makkelijk te repareren: deel elke prijs door 1,10. Dan wordt 0,60 ongeveer 0,545 en 0,50 ongeveer 0,455; regen blijft waarschijnlijker dan droog, en het totaal is 1.

    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | lot | een weddenschap: 1 euro als iets gebeurt, anders niets | 1 euro als het morgen regent |
    | **redelijke prijs** | de prijs waarbij de verwachte winst van een lot 0 is: je mate van geloof, in geld | 0,60 euro bij een geloof van 0,6 |
    | bookmaker | koopt of verkoopt loten tegen je prijzen | verkoopt je beide loten |
    | **Dutch book** | een rij weddenschappen tegen je eigen prijzen waarmee je geld kwijtraakt, wat er ook gebeurt | regen 0,60 en droog 0,50 |
    | `for event in prices:` | gaat één voor één langs elke key van de dict `prices` | `"rain"`, daarna `"dry"` |
    | `prices[event] / total` | één prijs gedeeld door het totaal van alle prijzen | `0.6 / 1.1` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je een Dutch book tegen je geloof, en zo repareer je het geloof:

    1. Schrijf elk geloof als de redelijke prijs van een lot van 1 euro: `prices = {"rain": 0.6, "dry": 0.5}`.
    2. Tel de prijzen op van alle uitkomsten waarvan er precies één gebeurt.
    3. Boven 1 verkoopt de bookmaker je elk lot; onder 1 koopt de bookmaker elk lot van je. Het verschil met 1 is zekere winst voor de bookmaker.
    4. Deel elke prijs door het totaal om het geloof te repareren.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 en 3 van het recept, met drie uitkomsten. Voer de cel uit.
    """)
    return


@app.cell
def example_three_outcomes():
    prices = {"sun": 0.5, "clouds": 0.3, "rain": 0.35}   # wat je gelooft over morgen
    total = 0
    for event in prices:
        total = total + prices[event]
    print(round(total, 2))       # wat de drie loten samen kosten
    print(round(total - 1, 2))   # wat je kwijtraakt: één lot betaalt 1 euro
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De drie loten kosten samen 1,15 euro. Morgen is het zonnig, bewolkt of regenachtig, en precies één lot betaalt 1 euro terug: je raakt 0,15 euro kwijt, wat het weer ook doet. De bookmaker hoeft niets van het weer te weten; je prijzen zijn genoeg. De `round` staat er omdat `total - 1` in Python uitkomt op `0.1499999999999999`: computers bewaren de meeste kommagetallen met een heel kleine fout.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_expected_gain():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De verwachte winst van één lot

        `expected_gain(belief, price)` geeft wat een lot van 1 euro je gemiddeld oplevert, als je het koopt voor `price` en met `belief` gelooft dat het uitbetaalt. `win` is wat je wint als het lot uitbetaalt, en `lose` wat je wint als het niet uitbetaalt. Vervang de `...`: elke winst keer de kans erop, opgeteld, zoals bij elke verwachtingswaarde.

        De check roept `expected_gain(0.6, 0.5)` aan: er moet ongeveer 0,1 uitkomen. Daarna nog vijf: je eigen prijs, een te hoge prijs, een geloof van 0, een geloof van 1, en een klein geloof bij een lagere prijs.
        """),
        L.task("Weeg elke winst met de kans erop, en tel de twee op."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_gain():
    box_expected_gain = L.code_box("expected_gain", lines=4)
    box_expected_gain
    return (box_expected_gain,)


@app.cell(hide_code=True)
def check_expected_gain(box_expected_gain):
    result_expected_gain = L.check("expected_gain", box_expected_gain.value)
    result_expected_gain
    return (result_expected_gain,)


@app.cell(hide_code=True)
def hints_expected_gain():
    L.hints(
        "expected_gain",
        [
            "Zoals bij elke verwachtingswaarde: elke waarde keer de kans erop, opgeteld. Hier zijn er twee waarden, `win` en `lose`.",
            "Het lot betaalt uit met kans `belief`, en betaalt niet uit met kans `1 - belief`.",
            "`    return belief * ___ + (1 - belief) * ___`",
        ],
        why="`belief * win + (1 - belief) * lose` is de verwachte winst: 0,6 × 0,5 + 0,4 × (−0,5) = 0,1 bij de prijs 0,50. Uitgewerkt is het `belief - price`: precies 0 als de prijs gelijk is aan je geloof.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_buy_all():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Koop elk lot

        `buy_all(prices, outcome)` geeft wat je wint als je elk lot in `prices` koopt tegen de eigen prijs, en `outcome` gebeurt. `prices` is een dict van elke uitkomst naar je prijs, zoals `{"rain": 0.6, "dry": 0.5}`. `gain` begint bij 0, en de `for`-regel gaat langs elke `event` in `prices`. Vervang de twee keer `...`: elk lot kost de eigen prijs, en alleen het lot van `outcome` betaalt 1 euro uit.

        De check roept `buy_all(prices, "rain")` aan, waarin `prices` de prijzen van de les bevat: er moet ongeveer −0,1 uitkomen. Daarna nog vier: dezelfde prijzen als het droog blijft, drie uitkomsten, prijzen met een totaal van 0,80, en prijzen met een totaal van 1.
        """),
        L.task("Betaal de prijs van elk lot, en tel 1 op voor het lot van wat er gebeurde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_buy_all():
    box_buy_all = L.code_box("buy_all", lines=7)
    box_buy_all
    return (box_buy_all,)


@app.cell(hide_code=True)
def check_buy_all(box_buy_all):
    result_buy_all = L.check("buy_all", box_buy_all.value)
    result_buy_all
    return (result_buy_all,)


@app.cell(hide_code=True)
def hints_buy_all():
    L.hints(
        "buy_all",
        [
            "In het uitgewerkte voorbeeld was `prices[event]` de prijs van het lot van `event`. Hier gaat elke prijs van `gain` af.",
            "Het lot van `event` betaalt alleen uit als `event` gelijk is aan de uitkomst van morgen: vergelijk de twee met `==`.",
            "`        gain = gain - prices[___]` en `        if event == ___:`",
        ],
        why="`gain - prices[event]` betaalt voor elk lot, en `if event == outcome:` telt 1 op voor het ene lot dat uitbetaalt: 1 − 1,10 = −0,10 euro, bij regen en bij droog weer.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fix():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Repareer de prijzen

        `fix(prices)` geeft nieuwe prijzen met een totaal van 1: elke prijs gedeeld door het totaal van alle prijzen. De eerste `for`-regel telt `total` op, en de tweede vult de dict `fixed` met een nieuwe prijs voor elke `event`. Vervang de `...`.

        De check roept `fix(prices)` aan: er moet ongeveer `{'rain': 0.545455, 'dry': 0.454545}` uitkomen. Daarna nog vier: drie uitkomsten, prijzen met een totaal van 0,80, prijzen met al een totaal van 1, en één uitkomst alleen.
        """),
        L.task("Deel de prijs van elke uitkomst door het totaal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fix():
    box_fix = L.code_box("fix", lines=8)
    box_fix
    return (box_fix,)


@app.cell(hide_code=True)
def check_fix(box_fix):
    result_fix = L.check("fix", box_fix.value)
    result_fix
    return (result_fix,)


@app.cell(hide_code=True)
def hints_fix():
    L.hints(
        "fix",
        [
            "Stap 4 van het recept: deel elke prijs door het totaal.",
            "`prices[event]` is de oude prijs van `event`, en `total` is al uitgerekend door de eerste `for`-regel.",
            "`        fixed[event] = prices[___] / ___`",
        ],
        why="`prices[event] / total` geeft elke uitkomst een eigen deel van het totaal: 0,6 / 1,1 ≈ 0,545 en 0,5 / 1,1 ≈ 0,455. De volgorde blijft gelijk, en de nieuwe prijzen tellen op tot 1.",
    )
    return


@app.cell(hide_code=True)
def text_low():
    mo.md(r"""
    ### Oefening 4. Prijzen met een totaal onder 1
    """)
    return


@app.cell(hide_code=True)
def choice_low_cell():
    choice_low = L.choice(
        "low",
        question="Je prijzen zijn 0,30 euro voor regen en 0,50 euro voor droog: samen 0,80. Wat doet een bookmaker om zeker van je te winnen?",
        options={
            "right": "Beide loten van je kopen, voor 0,80 euro",
            "sell": "Je beide loten verkopen, voor 0,80 euro",
            "nothing": "Niets: prijzen onder 1 zijn veilig",
            "one": "Alleen het regenlot kopen, het lot met je laagste prijs, en op regen hopen",
        },
        correct="right",
        why={
            "right": "Je krijgt nu 0,80 euro, en morgen betaal je 1 euro voor het lot van wat er gebeurde: je raakt 0,20 euro kwijt, wat het weer ook doet. Een totaal boven 1 en een totaal onder 1 kosten je allebei zeker geld; alleen precies 1 is veilig.",
            "sell": "Verkoopt de bookmaker je beide loten voor 0,80 euro, dan betaal je 0,80 en krijg je zeker 1 euro terug. Wie wint er dan?",
            "nothing": "Je `buy_all` gaf met deze prijzen 0,20 euro voor elke uitkomst. Wie betaalt deze 0,20 als de bookmaker bij elk lot de andere kant kiest?",
            "one": "Met één lot hangt de winst van de bookmaker af van het weer. Welke weddenschappen winnen, wat het weer ook doet?",
        },
    )
    choice_low
    return (choice_low,)


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Kies je eigen prijzen

    Kies je prijs voor regen en je prijs voor droog. De afbeelding laat zien wat de bookmaker doet en wat je morgen overhoudt, bij regen en bij droog weer. Komt je `buy_all` door de check, dan gebruikt de afbeelding je eigen functie, en komt je `fix` erdoor, dan toont de afbeelding ook de gerepareerde prijzen.
    """)
    return


@app.cell(hide_code=True)
def explore_prices():
    explore_rain = mo.ui.slider(C.SLIDER[0], C.SLIDER[1], step=C.SLIDER[2], value=0.6, show_value=True, label="Regen")
    explore_dry = mo.ui.slider(C.SLIDER[0], C.SLIDER[1], step=C.SLIDER[2], value=0.5, show_value=True, label="Droog")
    mo.hstack([explore_rain, explore_dry], justify="start")
    return explore_dry, explore_rain


@app.cell(hide_code=True)
def explore_picture(box_buy_all, box_fix, explore_dry, explore_rain):
    mo.Html(C.explore_html(explore_rain.value, explore_dry.value, L.lang, C.learner_fn("buy_all", box_buy_all.value),
                           C.learner_fn("fix", box_fix.value)))
    return


@app.cell(hide_code=True)
def text_markets():
    mo.md(r"""
    ### Kloppende prijzen in de praktijk

    Op een voorspellingsmarkt handelen mensen in loten met een uitbetaling van 1 als iets gebeurt, zoals de uitslag van een verkiezing. Kosten het ja-lot en het nee-lot samen minder dan 1, dan kopen handelaren allebei en winnen de handelaren zeker; kosten de loten samen meer, dan verkopen handelaren allebei. Zo gaan de prijzen terug naar een totaal van 1, en zijn de prijzen te lezen als kansen. Modellen met een keuze uit meer antwoorden geven ook kansen met een totaal van 1: een model met kansen voor de tien cijfers met een totaal van 1,2 zou zeker geld kwijtraken aan een bookmaker. De meeste modellen delen door het totaal, zoals je `fix`; een latere les laat zien hoe.

    ### Oefening 5. Regen, en regen met wind
    """)
    return


@app.cell(hide_code=True)
def choice_wind_cell():
    choice_wind = L.choice(
        "wind",
        question="Je gelooft 0,5 dat het morgen regent, en 0,6 dat het regent en waait. Waarom kan een bookmaker zeker van je winnen?",
        options={
            "right": "Regen met wind kan niet waarschijnlijker zijn dan regen",
            "sum": "De twee getallen tellen op tot meer dan 1",
            "wind": "Je zei nooit hoe waarschijnlijk wind alleen is",
            "fine": "Dat kan niet: regen en wind kunnen samen gebeuren, en de regel van een totaal van 1 zegt hier niets",
        },
        correct="right",
        why={
            "right": "Elke dag met regen en wind is een dag met regen, en regen met wind is hoogstens even waarschijnlijk als regen. De bookmaker verkoopt je het lot voor regen met wind voor 0,60 euro en koopt je regenlot voor 0,50: je betaalt nu 0,10. Bij regen en wind heffen de twee loten elkaar op, bij regen zonder wind betaal je nog 1 euro, en zonder regen gebeurt er verder niets. Je raakt minstens 0,10 euro kwijt, wat het weer ook doet.",
            "sum": "Regen en regen met wind kunnen op dezelfde dag gebeuren, en niets zegt dat de twee optellen tot 1: 0,5 en 0,4 zouden prima zijn. Wat is er mis als 0,6 meer is dan 0,5?",
            "wind": "Geloof over wind alleen verandert niets aan deze twee loten. Kan een dag regen en wind hebben zonder regen?",
            "fine": "Een totaal van 1 is één regel van de kansrekening; er zijn er meer. Welke regel zegt hoe waarschijnlijk A en B samen kunnen zijn, vergeleken met A alleen?",
        },
    )
    choice_wind
    return (choice_wind,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Een mate van geloof uit [Hoe zeker ben je? Kans als mate van geloof](/course/open/prob-degrees-of-belief?lang=nl) is nu een redelijke prijs: de prijs waarbij de verwachte winst van een lot 0 is, uitgerekend zoals in [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl). Prijzen voor uitkomsten waarvan er precies één gebeurt moeten optellen tot 1, anders wint een bookmaker van je, wat er ook gebeurt; je `fix` deelt door het totaal om de prijzen te repareren, en regen met wind is nooit waarschijnlijker dan regen. Frequenties volgen de regels van de kansrekening vanzelf, en een mate van geloof volgens deze regels is niet zeker te verslaan. De volgende les, *Twee soorten niet weten: toeval en onwetendheid*, splitst onzekerheid in wat meer data kan wegnemen en wat niet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_low, choice_wind, result_buy_all, result_expected_gain, result_fix):
    L.wrap_up(result_expected_gain, result_buy_all, result_fix, choice_low, choice_wind)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
