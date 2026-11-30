# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les cog-two-systems. Route: course/route/lessen/mens.yaml. Checks, de functies van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-two-systems", "nl")
    C = L.checks   # ball_price en shares van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_conjunction():
    quick_conjunction = L.choice(
        "quick-conjunction",
        question="Voor mensen zoals Linda is P(bankmedewerker) = 0,04 en P(feminist | bankmedewerker) = 0,25. Wat is P(bankmedewerker en feminist)?",
        options={
            "given": "0,25",
            "right": "0,04 × 0,25 = 0,01",
            "sum": "0,04 + 0,25 = 0,29",
            "fits": "Meer dan 0,04, want de beschrijving van Linda past veel beter bij een feminist dan bij een bankmedewerker",
        },
        correct="right",
        why={
            "right": "Goed: P(T en F) = P(T) × P(F | T), en dat komt nooit boven P(T) uit. In deze les leer je de twee manieren van denken achter zo'n snel oordeel kennen.",
            "given": "0,25 is het deel feministen onder de bankmedewerkers alleen. Waarmee vermenigvuldig je dat om onder alle mensen zoals Linda te tellen? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
            "sum": "Bij optellen wordt 'bankmedewerker en feminist' waarschijnlijker dan 'bankmedewerker', en dat verbiedt de regel. Wat doe je met P(T) en P(F | T) om de kans op beide te krijgen? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
            "fits": "Dat is de conjunction fallacy: de beschrijving past, maar elke feministische bankmedewerker is een bankmedewerker. Kan een deel van een groep groter zijn dan de groep? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
        },
    )
    quick_conjunction
    return (quick_conjunction,)


@app.cell(hide_code=True)
def quick_check_overconfidence():
    quick_overconfidence = L.choice(
        "quick-overconfidence",
        question="Iemand gaf 20 antwoorden met 90 procent zekerheid, en 14 daarvan waren goed. Wat laat dat zien?",
        options={
            "anchor": "Anchoring",
            "right": "Overconfidence: 0,7 goed bij 0,9 gezegd",
            "fine": "Een goed oordeel: 14 van 20 ligt dicht bij 90 procent",
            "available": "De availability heuristic: de antwoorden met de meeste zekerheid kwamen het makkelijkst op, als eerste",
        },
        correct="right",
        why={
            "right": "Goed: 14 / 20 = 0,7, onder de gezegde 0,9, dus was de persoon zekerder dan terecht. In deze les zie je waarom een snel antwoord zo zeker kan voelen.",
            "anchor": "Anchoring is een eerste getal dat een schatting naar zich toe trekt. Welke twee getallen worden hier vergeleken? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
            "fine": "14 / 20 = 0,7, en 90 procent van 20 is 18. Liggen 14 goede antwoorden dicht bij de beloofde 18? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
            "available": "De availability heuristic schat hoe vaak iets voorkomt aan de hand van hoe makkelijk voorbeelden opkomen. Wat meet de vergelijking van 14 van 20 met 90 procent? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
        },
    )
    quick_overconfidence
    return (quick_overconfidence,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel vragen hebben al een antwoord voordat je erover hebt nagedacht. Psychologen beschrijven dat als twee manieren van denken: een snelle manier die meteen een antwoord geeft, en een langzame manier die dingen uitrekent en het snelle antwoord kan controleren. Dat beeld verklaart waar de vuistregels uit [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl) vandaan komen. Zo praten mensen ook over AI: een language model dat meteen antwoordt, wordt vergeleken met de snelle manier, en een reasoning model, een language model dat getraind is om eerst de tussenstappen uit te schrijven, met de langzame. In deze les leer je de twee systemen kennen, een vraag waarop de helft van een groep studenten in Princeton het fout had, en wat er gebeurde toen onderzoekers zulke vragen aan language models stelden. Met Python reken je het goede antwoord uit en sorteer je de antwoorden van mensen en modellen.

    **Een voorbeeld uit het dagelijks leven.** 2 + 2 kost geen moeite: het antwoord is er al voordat je besluit na te denken. 17 × 24 kost wel moeite: je stopt, houdt getallen vast en rekent stap voor stap. Beide gebeuren in hetzelfde hoofd, op een heel andere manier.
    """)
    return


@app.cell(hide_code=True)
def predict_bat():
    guess_bat = L.guess(
        "bat",
        question="Een knuppel en een bal kosten samen 1,10 dollar. De knuppel kost 1 dollar meer dan de bal. Hoeveel kost de bal? Antwoord voordat je het uitrekent.",
        options={
            "ten": "10 cent",
            "right": "5 cent",
            "dollar": "1 dollar",
            "unknown": "Dat is niet uit te rekenen, want de vraag geeft de twee prijzen samen en niet elke prijs apart",
        },
        reveal="**5 cent.** De knuppel kost dan 1,05 dollar, 1 dollar meer, en de twee samen 1,10. Met een bal van 10 cent kost de knuppel 1,10 dollar en de twee samen 1,20. Volgens Kahneman voelt bijna iedereen eerst de neiging om 10 cent te zeggen, en van een groep studenten in Princeton gaf 50 procent het foute antwoord.",
    )
    guess_bat
    return (guess_bat,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee systemen.** Daniel Kahneman beschreef in de Nobellezing van 2002, in 2003 herzien voor een tijdschrift, twee soorten denken, System 1 en System 2, met namen van Stanovich en West (2000), bewust neutraal gekozen. System 1 werkt snel, automatisch, zonder moeite en via associaties, vaak met emotie erbij; het volgt gewoontes, en is moeilijk te sturen of te veranderen. System 2 werkt langzamer en stap voor stap, kost moeite en wordt bewust gestuurd; het is ook vrij flexibel en kan regels volgen. Dit idee van twee manieren van denken heet **dual-process theory**.

        **De knuppel en de bal.** De vraag van de gok komt van Shane Frederick. Volgens Kahneman voelt bijna iedereen eerst de neiging om 10 cent te zeggen: 1,10 valt vanzelf uiteen in 1 dollar en 10 cent, en 10 cent heeft ongeveer de goede grootte. Frederick zag veel intelligente mensen toegeven aan de eerste ingeving: in Princeton gaf 50 procent van een groep studenten (47 van 93) het foute antwoord, aan de University of Michigan 56 procent (164 van 293). Een controle kost één optelling: met een bal van 10 cent kost de knuppel 1,10, en de twee samen 1,20, geen 1,10. Volgens Kahneman laten de fouten zien hoe licht het snelle, associatieve denken gecontroleerd wordt: mensen zijn niet gewend om hard na te denken, en vertrouwen vaak tevreden op een aannemelijk oordeel dat snel opkomt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een test van reflectie.** In 2005 publiceerde Frederick de knuppel en de bal met nog twee vragen als de Cognitive Reflection Test. Eén vraag luidt: als 5 machines in 5 minuten 5 dingen maken, hoe lang doen 100 machines dan over 100 dingen? Als eerste komt 100 minuten op; het goede antwoord is 5 minuten, want elke machine maakt één ding in 5 minuten. De test meet volgens Frederick het vermogen of de neiging om over een vraag na te denken, en het eerste antwoord dat opkomt niet zomaar te geven. De test werd bekend. In een onderzoek uit 2016 had 72% van de deelnemers minstens één van de vragen al eerder gezien, en deze deelnemers hadden meer van de drie vragen goed: gemiddeld 1,90, tegen 1,29 bij de anderen.

        **Language models.** In 2023 legden Thilo Hagendorff, Sarah Fabi en Michal Kosinski nieuwe vragen van deze soort voor aan language models, zoals: in 60 dagen is een grot vol vleermuizen, in hoeveel dagen is de grot half vol? Het goede antwoord is 59 dagen, want het aantal vleermuizen verdubbelt elke dag; het intuïtieve antwoord is 30. GPT-3 gaf in 5% van de taken het goede antwoord en in 80% het intuïtieve; mensen deden dat in 38% en 55%. ChatGPT-3.5 had 59% goed, en ChatGPT-4 96%. GPT-3 ging van 5% naar 28% goed met de toevoeging dat het model algebra moest gebruiken. De ChatGPT-modellen schreven eerst de tussenstappen uit; zonder tussenstappen had ChatGPT-4 nog steeds 88% goed, tegen 95%. De onderzoekers schrijven er wel bij dat het onderzoek AI en menselijk denken niet gelijk wil stellen.

        **Langer nadenken.** Een reasoning model is getraind om zulke tussenstappen, een lange chain of thought, uit te schrijven voordat het antwoordt. Mensen vergelijken dat met System 2: de tussenstappen zijn tekst die het model kan teruglezen, en zo kan een eerste antwoord gecontroleerd worden voordat het gegeven wordt. De vergelijking is ruw. In 2023 schreven Hagendorff en collega's dat de language models van nu geen ingebouwde manier hebben om System 2 vanbinnen te laten werken; de modellen uit het onderzoek deden het rekenwerk in de eigen tekst.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **dual-process theory** | djoe-el-PRO-ses TIE-o-rie | de theorie dat mensen op twee manieren denken: System 1 is snel, automatisch en intuïtief, en System 2 is langzaam, kost moeite en gaat bewust te werk | — |
        """),
        L.watch_out("System 1 en System 2 zijn neutrale namen voor twee soorten werk in het denken. Kahneman gebruikt 'System 2 controleert System 1' als korte vorm van een hypothese. Het is een manier om over denken te praten, geen twee delen van het brein om naar te wijzen."),
        L.watch_out("System 1 is niet de slechte van de twee. Een woord lezen of een bal vangen loopt erover, meestal goed; System 2 controleert normaal gesproken losjes en laat veel intuïtieve oordelen door, ook enkele foute. De knuppel en de bal zijn gemaakt om juist de foute te vangen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo controleer je een snel antwoord op een vraag met getallen:

    1. Let op het antwoord dat als eerste opkomt, en schrijf het op.
    2. Schrijf elk feit uit de vraag als een optelling, zoals bal + knuppel = 110 en knuppel = bal + 100.
    3. Vul het eerste antwoord in elk feit in; klopt één feit niet, dan is het eerste antwoord fout.
    4. Reken het antwoord stap voor stap uit de feiten uit: bal + bal + 100 = 110.
    5. Vul dat antwoord opnieuw in elk feit in.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 en 5 van het recept, in centen: de cel vult het eerste antwoord, een bal van 10, in beide feiten in, en daarna een bal van 5. Voer de cel uit.
    """)
    return


@app.cell
def example_check():
    ball = 10
    bat = ball + 100
    print(bat - ball)
    print(bat + ball)
    ball = 5
    bat = ball + 100
    print(bat - ball)
    print(bat + ball)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `100` en `120` voor het eerste antwoord: de knuppel kost wel 100 meer, alleen kosten de twee samen 120, geen 110. `100` en `110` voor een bal van 5: beide feiten kloppen. Het eerste antwoord haalt alleen het eerste feit. In Oefening 1 reken je de bal uit voor elke prijs samen en elk verschil, zodat beide feiten meteen kloppen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_price():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Reken het uit

        `ball_price(total, more)` geeft de prijs van de bal in centen terug, als bal en knuppel samen `total` kosten en de knuppel `more` meer kost dan de bal. Vervang de `...` door de prijs van de bal, uitgerekend uit de twee feiten: bal + knuppel = `total`, en knuppel = bal + `more`.

        De check roept `ball_price(110, 100)` aan, en dat moet `5.0` geven, en `ball_price(300, 200)`, en dat moet `50.0` geven. Daarna andere prijzen. De afbeelding laat voor drie vragen je bal zien, en de knuppel die eruit volgt.
        """),
        L.task("Geef de prijs van de bal terug, zodat bal en knuppel samen total kosten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_price():
    box_price = L.code_box("price", lines=3)
    box_price
    return (box_price,)


@app.cell(hide_code=True)
def check_price(box_price):
    result_price = L.check("price", box_price.value)
    result_price
    return (result_price,)


@app.cell(hide_code=True)
def hints_price():
    L.hints(
        "price",
        [
            "De twee feiten zijn bal + knuppel = `total` en knuppel = bal + `more`. Vul het tweede in het eerste in: bal + bal + `more` = `total`. Wat is dan één bal?",
            "Reken het na met de eerste aanroep: samen 110, en de knuppel 100 meer. Twee ballen en 100 maken 110, dus zijn twee ballen samen 10 cent, en één bal is 5.",
            "`    return ___`",
        ],
        why="`(total - more) / 2` haalt het verschil van de prijs samen af, en dan blijven twee ballen over; de helft daarvan is één bal. Het eerste antwoord is `total - more`: twee ballen, niet één.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Drie soorten antwoorden

        `shares(answers, right, intuitive)` geeft een lijst van drie delen terug: het deel van `answers` gelijk aan `right`, het deel gelijk aan `intuitive`, en het deel van alle andere antwoorden, zoals Hagendorff en collega's de antwoorden van mensen en modellen sorteerden. De `for`-loop gaat langs elk `answer` in `answers`; `n_right` telt de goede en `n_intuitive` de intuïtieve, en `n = len(answers)` is het aantal antwoorden. Vervang de `...` door het deel van de andere antwoorden.

        De check roept `shares([59, 30, 30, 59, 45], 59, 30)` aan, en dat moet `[0.4, 0.4, 0.2]` geven, en `shares([30, 59, 30, 30, 1, 30, 59, 30, 60, 30], 59, 30)`, en dat moet `[0.2, 0.6, 0.2]` geven. Daarna andere antwoorden. De afbeelding laat je delen zien voor mensen en drie language models.
        """),
        L.task("Geef het deel van de antwoorden terug dat goed noch intuïtief is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=11)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "`n` is het aantal van alle antwoorden, `n_right` het aantal goede en `n_intuitive` het aantal intuïtieve. Hoeveel antwoorden blijven er over, en welk deel van `n` is dat?",
            "Reken het na met de eerste aanroep: van de vijf antwoorden zijn er twee 59 en twee 30, en dan blijft één ander antwoord over, de 45. Eén van vijf is 0,2.",
            "`    return [n_right / n, n_intuitive / n, ___]`",
        ],
        why="`(n - n_right - n_intuitive) / n` telt de antwoorden die goed noch intuïtief zijn, en deelt door alle antwoorden, zodat de drie delen samen 1 zijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_system():
    mo.md(r"""
    ### Oefening 3. Welk deel is System 2?

    Een reasoning model wordt vergeleken met System 2. Welk deel van het werk van het model past bij dat beeld?
    """)
    return


@app.cell(hide_code=True)
def choice_system_cell():
    choice_system = L.choice(
        "system",
        question="Een reasoning model schrijft een lange chain of thought voordat het antwoordt. Welk deel daarvan lijkt het meest op System 2 in het beeld van Kahneman?",
        options={
            "fast": "Meteen antwoorden met wat het eerst opkomt",
            "right": "De tussenstappen uitschrijven, zodat een eerste antwoord nog gecontroleerd kan worden",
            "never": "Nooit een fout maken",
            "brain": "Een tweede, apart deel in het netwerk hebben dat aangaat bij moeilijke vragen, zoals een brein er een heeft",
        },
        correct="right",
        why={
            "right": "Goed: de tussenstappen zijn tekst die het model kan teruglezen, zoals System 2 een eerste antwoord controleert. Het model heeft vanbinnen geen tweede systeem; het schrijft meer tekst voordat het antwoordt.",
            "fast": "Dat is het beeld van System 1: meteen antwoorden met wat het eerst opkomt. Wat voegt een lange chain of thought toe voordat het antwoord komt?",
            "never": "Hagendorff en collega's vonden nog steeds fouten, en System 2 maakt ook fouten. Maakt een chain of thought controle mogelijk, of zeker?",
            "brain": "System 1 en System 2 zijn neutrale namen voor twee soorten werk, en een reasoning model schrijft meer tekst met één en hetzelfde netwerk. Waar vindt de controle plaats?",
        },
    )
    choice_system
    return (choice_system,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl) leerde je de vuistregels van het oordeel kennen, en de fouten waartoe de vuistregels leiden; hier kregen de vuistregels een plek: een snel System 1 met meteen een antwoord, en een System 2 dat licht controleert. De knuppel en de bal zijn dezelfde soort val als Linda: een passend antwoord komt eerst, en niemand controleert het. In *Een regel testen: de selectietaak van Wason* zie je hoe mensen een regel testen, en welke gevallen daarbij vergeten worden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_system, result_price, result_shares):
    L.wrap_up(result_price, result_shares, choice_system)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
