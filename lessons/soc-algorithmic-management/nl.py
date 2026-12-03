# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-algorithmic-management. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-algorithmic-management", "nl")
    C = L.checks   # flagged, window_mean en unlucky, de verzonnen bezorgers en de beoordelingen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl) en [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_trial():
    quick_trial = L.choice(
        "quick-trial",
        question="Waarom laat een randomized controlled trial het toeval bepalen wie met AI werkt?",
        options={
            "turn": "Zodat iedereen een beurt krijgt met AI",
            "right": "Zodat de groepen alleen door toeval verschillen, en het verschil in uitkomst het effect van AI laat zien",
            "best": "Zodat de beste werkenden AI als eerste krijgen",
            "cheap": "Omdat toeval goedkoper is dan een plan, en de uitkomst niet afhangt van de indeling van de groepen, zolang beide groepen groot genoeg zijn om te tellen",
        },
        correct="right",
        why={
            "right": "Goed: het toeval maakt de groepen gelijk, op AI na, en zo komt een verschil in uitkomst door AI. Zou je een regel voor het sluiten van accounts op een vergelijkbare manier kunnen testen, met alleen even goede werkenden?",
            "turn": "Een beurt voor iedereen is niet het doel: de groepen horen alleen door toeval te verschillen. Waarom is dat belangrijk voor de uitkomst? Zie [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl).",
            "best": "Bij voorrang voor de beste werkenden blijft onduidelijk of het hulpmiddel of de werkenden het verschil maakten. Wat voorkomt het toeval? Zie [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl).",
            "cheap": "De indeling van de groepen doet er veel toe: met de hand gekozen groepen kunnen in meer verschillen dan AI. Waar zorgt het toeval voor? Zie [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl).",
        },
    )
    quick_trial
    return (quick_trial,)


@app.cell(hide_code=True)
def quick_check_rng():
    quick_rng = L.choice(
        "quick-rng",
        question="`rng = np.random.default_rng(7)`, daarna `rng.random(size=(1000, 25))`. Wat krijg je?",
        options={
            "right": "Een matrix van 1000 rijen en 25 kolommen met floats van 0 tot 1, zonder 1 zelf",
            "turned": "Een matrix van 25 rijen en 1000 kolommen met floats van 0 tot 1",
            "ints": "1000 gehele getallen van 0 tot 25",
            "range": "Eén float tussen 25 en 1000, want `size` geeft de kleinste en de grootste mogelijke waarde, net als de twee getallen van `rng.integers`",
        },
        correct="right",
        why={
            "right": "Goed: `size=(rijen, kolommen)` geeft de vorm, en `rng.random` geeft floats van 0 tot 1. Met dezelfde seed 7 krijg je dezelfde matrix. Waar zou elke rij voor kunnen staan in een simulatie van bezorgers?",
            "turned": "Het eerste getal van `size` is het aantal rijen, het tweede het aantal kolommen. Welk getal komt eerst? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "ints": "`rng.random` geeft floats van 0 tot 1, geen gehele getallen, en `size` geeft de vorm. Welke vorm geeft `(1000, 25)`? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "range": "`size` geeft het aantal getallen, of de vorm; `size` bepaalt niet het bereik. Welk bereik gebruikt `rng.random`? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
        },
    )
    quick_rng
    return (quick_rng,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl) was AI een hulpmiddel in de handen van een werkende. Op platforms voor bezorging en taxiritten is software de baas. De software verdeelt het werk en het loon, beoordeelt de werkenden en kan een account sluiten. In deze les zie je hoe zo'n baas werkt, wat er misgaat als de baas beslist op getallen vol toeval, en welke regels nu gelden in de EU en in Nederland. Met de willekeurige getallen van [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) simuleer je alleen even goede bezorgers, en tel je hoeveel bezorgers bij toeval het account kwijtraken.

    **Een voorbeeld uit het dagelijks leven.** Een docent geeft een leerling een cijfer op alleen de laatste twee overhoringen: één slechte dag, en een goede leerling lijkt zwak. Een cijfer over het hele jaar zegt meer, en een docent met een gesprek met de leerling voor het besluit zegt nog meer.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_unlucky = L.guess(
        "unlucky",
        question="Op een verzonnen bezorgapp zijn alle bezorgers even goed: elke klant geeft met een kans van 5 procent 1 ster, en anders 5 sterren, en zo haalt een bezorger gemiddeld 4,8. De app sluit een account als het gemiddelde van de laatste 25 beoordelingen onder 4,6 zakt. Hoeveel van 1000 zulke bezorgers raken het account kwijt? Antwoord voordat je verder leest.",
        options={
            "none": "Geen enkele: het zijn allemaal goede bezorgers",
            "right": "Ongeveer 1 op de 8, zo'n 130 bezorgers",
            "half": "Ongeveer de helft",
            "fifty": "Precies 50, want 5 procent van alle beoordelingen is 1 ster, en 5 procent van 1000 bezorgers is 50",
        },
        reveal="**Ongeveer 1 op de 8.** In de simulatie van de course komen 130 van de 1000 even goede bezorgers onder 4,6 uit, 13 procent: drie keer 1 ster in 25 beoordelingen is genoeg, en dat gebeurt alleen door toeval. In Oefening 3 doet `unlucky` deze simulatie voor vensters van verschillende lengte.",
    )
    guess_unlucky
    return (guess_unlucky,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Algoritmisch management.** Op veel platforms doet software het werk van een manager. Min Kyung Lee en drie collega's van Carnegie Mellon University gaven dit in 2015 een naam, na gesprekken met 21 chauffeurs van Uber en Lyft: software met de taken van een manager heet **algoritmisch management**. De app verdeelt ritten en zet prijzen naar gelang de vraag, en beoordeelt de chauffeurs. Chauffeurs met meer begrip van de app vonden manieren om de app heen, zoals de app uitzetten om ongewenste ritten te ontlopen.

        **Beoordelingen als baas.** Na elke rit of bezorging geeft de klant een **beoordeling**, hier 1 tot 5 sterren. Alex Rosenblat en Luke Stark bestudeerden forums van chauffeurs van Uber van december 2014 tot september 2015. Volgens Rosenblat en Stark krijgen passagiers zo de rol van middenmanager boven de chauffeurs. Een chauffeur moest gemiddeld rond 4,6 van de 5 halen om actief te blijven op de app, met verschillen per stad. Het gemiddelde ging over de laatste 500 beoordeelde ritten, toch kregen sommige chauffeurs al een bericht over deactivering na lage beoordelingen voor de laatste 25 of 50 ritten. **Deactivering** betekent: het platform blokkeert of sluit het account van een werkende, en via het platform werken kan dan niet meer. In de gesprekken van Lee en collega's werd een beoordeling onder 4,7 een bron van teleurstelling, frustratie en angst om het werk kwijt te raken.

        **Toeval in een kort venster.** Het gemiddelde van de laatste 25 beoordelingen springt bij toeval op en neer. Neem een bezorger met voor elke klant een kans van 5 procent op 1 ster, om een reden buiten de macht van de bezorger, zoals regen of een restaurant met vertraging, en anders 5 sterren. Gemiddeld haalt deze bezorger 4,8. Toch brengen drie keer 1 ster in de laatste 25 beoordelingen het gemiddelde naar 4,52, onder 4,6. Hoe minder beoordelingen in het **venster**, hoe meer het toeval beslist; en dezelfde regel in software voor iedereen is daarmee nog niet rechtvaardig.

        **Beslist zonder mens.** In 2023 stapten chauffeurs uit Londen met steun van een vakbond in Amsterdam naar de rechter tegen Uber en Ola, op grond van de AVG, de Europese privacywet. Uber had accounts van chauffeurs gesloten op verdenking van fraude, zonder de chauffeurs te horen. Op 4 april 2023 oordeelde het gerechtshof Amsterdam dat zulke besluiten volledig automatisch werden genomen, zonder enige menselijke tussenkomst, en dat deze besluiten de chauffeurs in aanmerkelijke mate treffen. Uber en Ola moesten uitleggen op welke factoren zulke besluiten rusten.

        **De richtlijn platformwerk.** Op 23 oktober 2024 nam de EU Richtlijn (EU) 2024/2831 aan: de **richtlijn platformwerk**. Mensen met werk via een platform krijgen een recht op **transparantie**: het platform moet vertellen welke automatische systemen deze mensen volgen en besluiten over deze mensen nemen. Mensen moeten toezicht houden op deze systemen, met het recht om een automatisch besluit terzijde te schuiven. Besluiten om een account te beperken, op te schorten of te sluiten neemt altijd een mens. Een werkende kan om uitleg vragen, en om een herziening van een besluit, met een antwoord uiterlijk binnen twee weken na het verzoek. Platforms mogen geen data verwerken over emoties of de psychische gesteldheid van werkenden, of over privégesprekken. Deze regels gelden zowel voor werknemers als voor zelfstandigen met werk via een platform. De richtlijn gaat uit van een arbeidsrelatie als het platform het werk stuurt en controleert. De lidstaten hadden tot 2 december 2026 om de richtlijn in de eigen wet op te nemen.

        **Ondernemingsraden in Nederland.** In Nederland heeft een werkgever met een **ondernemingsraad** de instemming van de ondernemingsraad nodig voor regels over systemen voor het volgen of controleren van de aanwezigheid of de prestaties van het personeel, volgens de Wet op de ondernemingsraden. Het gaat om systemen gericht op of geschikt voor het volgen van personeel: ook een systeem met een ander doel heeft instemming nodig, zolang het systeem personeel kan volgen. Een besluit zonder deze instemming is nietig als de ondernemingsraad binnen een maand schriftelijk een beroep op de nietigheid doet.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `flagged` past een regel toe: de namen van de bezorgers met een gemiddelde onder een grens. `window_mean` geeft het gemiddelde van de laatste `n` beoordelingen, het venster van de regel. En `unlucky` simuleert 1000 even goede bezorgers, en telt hoeveel bezorgers bij toeval onder de grens zakken.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Drie stappen van een baas van code: klanten beoordelen elke rit of bezorging, de app middelt de laatste beoordelingen, en een regel sluit het account onder 4,6. Daarna twee mogelijke wegen: volledig automatisch, zonder mens en vaak zonder reden, zoals in de zaken bij het gerechtshof Amsterdam; of zoals de richtlijn platformwerk vraagt, met een mens voor het besluit, een uitleg en een herziening.

        **De data in code.** `C.AVERAGES` is een dict met 12 verzonnen bezorgers, van `"Ada"` tot `"Lin"`, met voor elke bezorger het gemiddelde van de laatste 25 beoordelingen. Alle 12 zijn even goed: elke beoordeling was met een kans van 5 procent 1 ster, en anders 5 sterren. `C.STARS` is een lijst met de 500 verzonnen beoordelingen van één zo'n bezorger, de oudste eerst, elk 1 of 5. `C.P_ONE` is de kans op 1 ster, `0.05`; `C.THRESHOLD` is de grens van de verzonnen regel, `4.6`; `C.WINDOWS` bevat de vensters van de afbeeldingen, `[25, 50, 100, 500]`; en `C.SEED` is de seed van de simulatie, `2026`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **algoritmisch management** | al-goo-RIET-mies MEN-idzj-ment | software met het werk van een manager: de software verdeelt werk, stelt loon vast, beoordeelt werkenden en kan werkenden ontslaan | `flagged` |
        | **beoordeling** | be-OOR-de-ling | een score van een klant na een rit of bezorging, hier 1 tot 5 sterren | `C.STARS` |
        | **deactivering** | dee-ak-tie-VEE-ring | het platform blokkeert of sluit het account van een werkende, en via het platform werken kan dan niet meer | |
        | **venster** | VEN-ster | de meest recente beoordelingen in een gemiddelde, zoals de laatste 25 | `window_mean` |
        | **richtlijn platformwerk** | RICHT-lijn PLAT-form-werk | de Europese wet van 2024 over werk via platforms: transparantie over automatische systemen, een mens voor besluiten over een account, en een herziening op verzoek | |
        | **ondernemingsraad** | on-der-NEE-mings-raat | de gekozen raad van het personeel van een bedrijf; in Nederland is de instemming van deze raad nodig voor systemen voor het volgen van personeel | |
        """),
        L.watch_out("De bezorgers, de beoordelingen, de regel en de kans op 1 ster zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen."),
        L.watch_out("De getallen 4,6 en 500 ritten komen uit een studie naar chauffeurs van Uber in 2014 en 2015, en de grens verschilde per stad. Platforms veranderen de eigen regels: kijk naar de datum, voordat je een getal gebruikt."),
        L.watch_out("Deze les geeft geen juridisch advies. De regels zijn de stand van december 2026: de lidstaten hadden tot 2 december 2026 om de richtlijn platformwerk in de eigen wet op te nemen, dus zoek de wet van je eigen land op, en hoe deze wet voor jou geldt."),
        L.watch_out("Een regel in software is niet rechtvaardig alleen omdat de regel voor iedereen hetzelfde is: met weinig beoordelingen in het venster beslist het toeval wie onder de grens zakt."),
        L.watch_out("Een beoordeling bevat meer dan het werk: een restaurant met vertraging of het weer kan erin terechtkomen. Chauffeurs in de studie van Rosenblat en Stark kregen een beoordeling zelden weggehaald, ook als de beoordeling volgens de chauffeur onterecht was."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om een regel voor het beoordelen of ontslaan van werkenden te controleren:

        1. Schrijf de regel op: welk getal, over welk venster van beoordelingen, en onder welke grens.
        2. Simuleer alleen even goede werkenden, met een seed, zodat iedereen de run kan herhalen.
        3. Tel hoeveel van deze goede werkenden de regel bij toeval treft.
        4. Maak het venster langer, of laat een mens kijken voordat een account dichtgaat.
        5. Vertel de werkenden de regel, de data van de regel, en hoe de werkenden een herziening kunnen vragen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel laat zien hoeveel beoordelingen `C.STARS` bevat, de eerste tien, en met `count` hoeveel beoordelingen 1 ster zijn. Daarna het gemiddelde van alle 500 met `np.mean`, en de gemiddelden van twee bezorgers in `C.AVERAGES`. Tot slot maakt een RNG met seed 2026 een matrix van 2 rijen en 4 kolommen met willekeurige getallen, en `< 0.5` maakt van elk getal `True` of `False`. Voer de cel uit.
    """)
    return


@app.cell
def example_ratings():
    import numpy as np

    print(len(C.STARS), C.STARS[:10], C.STARS.count(1))
    print(round(np.mean(C.STARS), 2))
    print(C.AVERAGES["Fay"], C.AVERAGES["Kai"])

    rng = np.random.default_rng(2026)
    print(rng.random(size=(2, 4)) < 0.5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.STARS` bevat `500` beoordelingen; de eerste tien zijn allemaal `5`, en `25` van de 500 zijn 1 ster. Het gemiddelde is `4.8`. Fay heeft een gemiddelde van `4.52`, en Kai `4.36`: beide onder 4,6, terwijl alle 12 bezorgers even goed zijn. De matrix bevat `True` waar een willekeurig getal onder 0,5 ligt, hier 5 van de 8: elke rij zou één bezorger kunnen zijn, en elke kolom één beoordeling. In Oefening 1 past `flagged` de regel toe; in Oefening 2 neemt `window_mean` het gemiddelde van de laatste `n` beoordelingen; in Oefening 3 maakt `unlucky` zo'n matrix voor 1000 bezorgers.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_flagged():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie raakt het account kwijt?

        `flagged(averages, threshold)` geeft de namen van de bezorgers met een gemiddelde onder `threshold`, in de volgorde van de dict. `averages` is een dict zoals `C.AVERAGES`, met een naam en een gemiddelde voor elke bezorger, en `threshold` is een getal zoals `4.6`. De `for`-regel gaat door `averages.items()`: `name` is de naam van een bezorger, en `average` het gemiddelde. Voor elke bezorger met `True` als uitkomst van de vergelijking voegt `names.append(name)` de naam toe aan de lijst `names`. Een bezorger precies op de grens houdt het account. Vervang de `...` door een vergelijking met `True` als `average` onder `threshold` ligt.

        De check roept eerst `flagged(C.AVERAGES, 4.6)` aan, en dat moet `["Fay", "Kai"]` geven. Daarna `flagged(C.AVERAGES, 4.7)`, en dat moet `["Dana", "Fay", "Hira", "Kai"]` geven. Daarna volgen meer gevallen, onder andere met een bezorger precies op de grens.
        """),
        L.task("Maak de `if`-regel `True` als `average` onder `threshold` ligt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flagged():
    box_flagged = L.code_box("flagged", lines=7)
    box_flagged
    return (box_flagged,)


@app.cell(hide_code=True)
def check_flagged(box_flagged):
    result_flagged = L.check("flagged", box_flagged.value)
    result_flagged
    return (result_flagged,)


@app.cell(hide_code=True)
def hints_flagged():
    L.hints(
        "flagged",
        [
            "`average` is het gemiddelde van één bezorger, `threshold` is de grens van de regel, en de `if`-regel heeft een vergelijking van de twee nodig. Welk teken geeft `True` als het getal links kleiner is dan het getal rechts?",
            "Controleer met de hand bij 4,7: Dana en Hira hebben 4,68, Fay 4,52 en Kai 4,36, allemaal onder 4,7, en zo bevat de lijst vier namen. Een verborgen geval heeft een bezorger op precies 4,6, met de grens 4,6: deze bezorger zit niet onder de grens, dus hoort de naam niet in de lijst.",
            "`        if average ___ threshold:`",
        ],
        why="`average < threshold` geeft alleen `True` onder de grens, en zo houdt een bezorger precies op de grens het account. De check laat eerst grenzen zien zonder bezorger precies op de grens, dus geeft `<=` daar hetzelfde; toch moet `flagged({\"Ana\": 4.6, \"Ben\": 4.59, \"Cas\": 4.61}, 4.6)` `[\"Ben\"]` geven, en geen `[\"Ana\", \"Ben\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_window_mean():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De laatste n beoordelingen

        `window_mean(ratings, n)` geeft het gemiddelde van de laatste `n` beoordelingen van `ratings`, afgerond op 2 decimalen. `ratings` is een lijst zoals `C.STARS`, de oudste eerst, en zo staan de nieuwste beoordelingen aan het eind; `n` is de grootte van het venster, zoals `25`. De eerste regel importeert `numpy` als `np`. `window` hoort de laatste `n` beoordelingen te bevatten; de `return`-regel neemt met `np.mean` het gemiddelde en rondt het af. Vervang de `...` door de laatste `n` beoordelingen van `ratings`.

        De check roept eerst `window_mean(C.STARS, 25)` aan, en dat moet `4.52` geven. Daarna `window_mean(C.STARS, 500)`, en dat moet `4.8` geven. Daarna volgen meer gevallen, onder andere met andere vensters en een bezorger met meer beoordelingen.
        """),
        L.task("Maak van `window` de laatste `n` beoordelingen van `ratings`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_window_mean():
    box_window_mean = L.code_box("window_mean", lines=7)
    box_window_mean
    return (box_window_mean,)


@app.cell(hide_code=True)
def check_window_mean(box_window_mean):
    result_window_mean = L.check("window_mean", box_window_mean.value)
    result_window_mean
    return (result_window_mean,)


@app.cell(hide_code=True)
def hints_window_mean():
    L.hints(
        "window_mean",
        [
            "`ratings` is een lijst, `n` is de grootte van het venster, en `window` bevat een stuk van de lijst. Een negatief getal tussen vierkante haken telt vanaf het eind: `ratings[-1]` is de nieuwste beoordeling. Welk stuk begint `n` plaatsen vanaf het eind en loopt door tot het eind?",
            "Controleer met de hand: de laatste 25 beoordelingen van `C.STARS` bevatten drie keer 1 ster en 22 keer 5 sterren, samen 113 sterren, en 113 gedeeld door 25 is 4,52. Een verborgen geval voegt aan het eind drie keer 1 ster toe, `C.STARS + [1, 1, 1]`: dan bevatten de laatste 25 beoordelingen vier keer 1 ster, en hoort `window_mean` `4.36` te geven.",
            "`    window = ratings[___:]`",
        ],
        why="`ratings[-n:]` telt vanaf het eind van de lijst, hoe lang de lijst ook is. De check laat eerst een bezorger met 500 beoordelingen zien, dus geeft `ratings[500 - n:]` daar hetzelfde; toch moet `window_mean(C.STARS + [1, 1, 1], 25)` `4.36` geven, en geen `4.14`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_unlucky():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Pech door toeval

        `unlucky(seed, n, threshold)` simuleert 1000 verzonnen bezorgers van precies dezelfde kwaliteit, elk met `n` beoordelingen, en geeft het aandeel in procent met een gemiddelde onder `threshold`, afgerond op 1 decimaal. De eerste regel importeert `numpy` als `np`, en `P_ONE` is de kans op 1 ster, `0.05`. `rng` is een generator van willekeurige getallen met de seed `seed`, uit `np.random.default_rng`. `one_star` hoort een matrix te zijn van 1000 rijen, één voor elke bezorger, en `n` kolommen, één voor elke beoordeling, met `True` waar een klant 1 ster geeft: waar een willekeurig getal van `rng` onder `P_ONE` ligt. Daarna wordt in `stars` elke `True` 1 ster en elke `False` 5 sterren, want `True` telt als 1 en `False` als 0: 5 min 4 keer 1 is 1. `stars.mean(axis=1)` geeft het gemiddelde van elke rij, en zo het gemiddelde van elke bezorger, in `means`; de `return`-regel geeft het aandeel onder `threshold` in procent. Vervang de `...` door een matrix van 1000 rijen en `n` kolommen, met `True` waar een willekeurig getal van `rng` onder `P_ONE` ligt.

        De check roept eerst `unlucky(2026, 25, 4.6)` aan, en dat moet `13.0` geven. Daarna `unlucky(2026, 25, 4.7)`, en dat moet `34.7` geven. Daarna volgen meer gevallen, onder andere met andere vensters en een andere seed.
        """),
        L.task("Maak van `one_star` een matrix van 1000 rijen en `n` kolommen, met `True` waar een willekeurig getal van `rng` onder `P_ONE` ligt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_unlucky():
    box_unlucky = L.code_box("unlucky", lines=12)
    box_unlucky
    return (box_unlucky,)


@app.cell(hide_code=True)
def check_unlucky(box_unlucky):
    result_unlucky = L.check("unlucky", box_unlucky.value)
    result_unlucky
    return (result_unlucky,)


@app.cell(hide_code=True)
def hints_unlucky():
    L.hints(
        "unlucky",
        [
            "`rng.random(size=(rijen, kolommen))` geeft een matrix met willekeurige getallen van 0 tot 1, en `<` met `P_ONE` maakt van elk getal `True` of `False`. `one_star` bevat deze matrix, `rng` is de generator, `n` is het aantal beoordelingen, en elke bezorger is één rij. Welke getallen horen in `size`, en in welke volgorde?",
            "Controleer met de hand voor één beoordeling: een willekeurig getal van 0 tot 1 ligt in 5 van de 100 gevallen onder 0,05, en zo wordt ongeveer 5 procent van de beoordelingen 1 ster. Een bezorger zakt met drie keer 1 ster in 25 beoordelingen onder 4,6: 22 keer 5 plus 3 is 113, en 113 gedeeld door 25 is 4,52. Een verborgen geval heeft 50 beoordelingen per bezorger: dan hoort `unlucky(2026, 50, 4.6)` `4.5` te geven.",
            "`    one_star = rng.random(size=(___, ___)) < ___`",
        ],
        why="`rng.random(size=(1000, n)) < P_ONE` geeft elk van de 1000 bezorgers `n` beoordelingen, elk met een kans van 5 procent op 1 ster. De check laat eerst 25 beoordelingen per bezorger zien, dus geeft `size=(1000, 25)` daar hetzelfde; toch moet `unlucky(2026, 50, 4.6)` `4.5` geven, en geen `13.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een verzonnen bezorgplatform in Nederland wil bezorgers automatisch blokkeren, zodra het gemiddelde van de laatste 25 beoordelingen onder 4,6 zakt. De software zou de bezorger een bericht sturen en het account nog dezelfde nacht sluiten, zonder dat een mens ernaar kijkt.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat past het best bij de les en de regels?",
        options={
            "keep": "Doorgaan: een regel in software behandelt elke bezorger hetzelfde, en is zo rechtvaardig",
            "right": "Een mens elk besluit over het sluiten van een account laten nemen, de bezorger de redenen geven, en meer dan 25 beoordelingen gebruiken",
            "secret": "De regel geheim houden, zodat bezorgers niet om de regel heen kunnen",
            "lower": "Een grens van 4,0 kiezen en accounts 's nachts automatisch blijven sluiten, want met deze grens zakt een goede bezorger nooit bij toeval onder de grens, en zo hoeft er geen mens te kijken",
        },
        correct="right",
        why={
            "right": "Goed: onder de richtlijn platformwerk neemt een mens besluiten over het sluiten van een account, en krijgt de bezorger de redenen en de mogelijkheid van een herziening; in een langer venster beslist het toeval minder. Wat moet het platform de bezorgers nog meer vertellen over de regel?",
            "keep": "Iedereen hetzelfde behandelen is niet genoeg: met 25 beoordelingen zakt ongeveer 1 op de 8 goede bezorgers bij toeval onder 4,6. Wie hoort te kijken voordat een account dichtgaat?",
            "secret": "De richtlijn platformwerk vraagt het omgekeerde: platforms moeten werkenden vertellen hoe de automatische systemen werken. Wat moeten de bezorgers te horen krijgen?",
            "lower": "Ook onder 4,0 kan een goede bezorger bij toeval zakken, al gebeurt dat zelden, en de richtlijn vraagt bij elke grens om een mens voor besluiten over het sluiten van een account. Wie neemt het besluit?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Maakt AI werk sneller? Studies naar productiviteit](/course/open/soc-productivity-studies?lang=nl) vergeleek je groepen met en zonder AI; hier deed software zelf het management, en testte je de regel met de willekeurige getallen van [Willekeurige getallen en seeds](/course/open/np-random?lang=nl). Volgens je `flagged` raken 2 van de 12 even goede bezorgers het account kwijt bij 4,6, en 4 bij 4,7. Volgens je `window_mean` heeft een bezorger met een gemiddelde van 4,8 over 500 beoordelingen een gemiddelde van 4,52 over de laatste 25. Volgens je `unlucky` zakt met 25 beoordelingen 13 procent van de goede bezorgers bij toeval onder 4,6, en met 500 niemand. De richtlijn platformwerk vraagt om een mens voor besluiten over het sluiten van een account, om redenen, en om een herziening op verzoek. Hierna volgt op de route van dit domein *So-so automation en de Turingval*: wat AI toevoegt aan de economie als geheel, en wie er beter van wordt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_flagged, result_unlucky, result_window_mean):
    L.wrap_up(result_flagged, result_window_mean, result_unlucky, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
