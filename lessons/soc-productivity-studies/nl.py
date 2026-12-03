# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-productivity-studies. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-productivity-studies", "nl")
    C = L.checks   # effect, effect_by_level en points, de verzonnen medewerkers en consultants, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Welke banen zijn blootgesteld, en waar het eerst zichtbaar wordt](/course/open/soc-exposure-and-starters?lang=nl) en [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_exposure():
    quick_exposure = L.choice(
        "quick-exposure",
        question="Een blootstellingsindex geeft een verzonnen schrijver 0,8 en een verzonnen verpleegkundige 0,2. Wat zegt dat?",
        options={
            "loss": "Schrijvers raken vier keer zo snel werk kwijt als verpleegkundigen",
            "right": "AI kan veel meer taken van de schrijver doen of versnellen dan van de verpleegkundige",
            "use": "Schrijvers gebruiken AI vier keer zo vaak als verpleegkundigen",
            "pay": "Schrijvers verdienen meer, want elke studie sinds 2013 vond een hoger loon bij banen met een hoge blootstelling, in elk land",
        },
        correct="right",
        why={
            "right": "Goed: blootstelling gaat over taken binnen het bereik van AI, niet over wat er met de baan gebeurt. Een experiment meet of AI het werk van een schrijver in de praktijk sneller maakt. Hoe zou je zo'n experiment opzetten?",
            "loss": "Blootstelling gaat over taken binnen het bereik van AI, niet over verdwijnende banen. Wat meet 0,8? Zie [Welke banen zijn blootgesteld, en waar het eerst zichtbaar wordt](/course/open/soc-exposure-and-starters?lang=nl).",
            "use": "Een blootstellingsindex zegt wat AI zou kunnen doen met de taken van een baan; het echte gebruik van AI meet je op een andere manier, zoals met de Anthropic Economic Index. Wat meet de index? Zie [Welke banen zijn blootgesteld, en waar het eerst zichtbaar wordt](/course/open/soc-exposure-and-starters?lang=nl).",
            "pay": "Een blootstellingsindex geeft taken een score, en zegt niets over loon. Wat meten de scores? Zie [Welke banen zijn blootgesteld, en waar het eerst zichtbaar wordt](/course/open/soc-exposure-and-starters?lang=nl).",
        },
    )
    quick_exposure
    return (quick_exposure,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="Vijf medewerkers lossen in een uur 2, 2, 3, 3 en 15 vragen op. Welk getal beschrijft een gewone medewerker het best?",
        options={
            "right": "De mediaan, 3, want één uitschieter trekt het gemiddelde omhoog",
            "mean": "Het gemiddelde, 5, want het gebruikt elke waarde",
            "max": "15, de hoogste waarde",
            "std": "De standaardafwijking, want deze maat zegt hoe ver de waarden van het gemiddelde af liggen, en zo ziet een gewone medewerker eruit",
        },
        correct="right",
        why={
            "right": "Goed: de mediaan is de middelste waarde, en één medewerker met 15 verschuift deze waarde niet, terwijl deze ene medewerker het gemiddelde omhoog trekt naar 5. Wanneer wil je toch het gemiddelde, omdat elke opgeloste vraag meetelt?",
            "mean": "Het gemiddelde gebruikt elke waarde, en zo trekt één medewerker met 15 het gemiddelde omhoog naar 5, boven vier van de vijf medewerkers. Welk getal blijft in het midden? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "max": "15 is één medewerker ver boven de rest, een uitschieter. Welk getal beschrijft het midden? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "std": "De standaardafwijking zegt hoe ver de waarden uit elkaar liggen, niet waar het midden ligt. Welk getal geeft het midden? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Welke banen zijn blootgesteld, en waar het eerst zichtbaar wordt](/course/open/soc-exposure-and-starters?lang=nl) zag je welke banen AI zou kunnen raken, en waar de eerste veranderingen in banen zichtbaar worden. Alleen: laat AI mensen echt sneller of beter werken? Blootstelling zegt wat AI zou kunnen doen; een experiment meet wat er gebeurt als mensen met AI werken. In deze les lees je drie experimenten met wisselende antwoorden, en reken je zelf dit soort getallen uit, met de gemiddelden van [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl): het effect van AI in procent, het effect per ervaringsniveau, en een verschil in procentpunten.

    **Een voorbeeld uit het dagelijks leven.** Een hardloper koopt nieuwe schoenen, en loopt een week later een minuut sneller. Kwam het door de schoenen? Misschien, of de hardloper trainde meer, of het weer was koeler. Je weet pas wat de schoenen doen als het toeval bepaalt wie op de nieuwe schoenen loopt en wie op de oude, en je veel hardlopers vergelijkt.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_slower = L.guess(
        "slower",
        question="Begin 2025 werkten 16 ervaren ontwikkelaars aan taken in grote eigen opensourceprojecten. Voor elke taak bepaalde het toeval of AI-hulpmiddelen mochten. Vooraf verwachtten de ontwikkelaars met AI ongeveer een kwart van de tijd te besparen. Wat liet de meting zien? Antwoord voordat je verder leest.",
        options={
            "quarter": "Ongeveer 24 procent sneller, zoals verwacht",
            "more": "Nog sneller dan verwacht: ongeveer 40 procent",
            "right": "Met AI deden de ontwikkelaars ongeveer 19 procent langer",
            "same": "Geen enkel verschil, want ervaren ontwikkelaars gebruiken de toegestane hulpmiddelen nauwelijks",
        },
        reveal="**Met AI deden de ontwikkelaars ongeveer 19 procent langer.** Dat schrijft METR, de onderzoeksgroep achter de studie: met toegang tot AI-hulpmiddelen duurde een taak 19 procent langer. Achteraf schatten de ontwikkelaars toch dat AI de ontwikkelaars 20 procent sneller had gemaakt. In Oefening 1 vergelijkt `effect` het gemiddelde van een groep met AI met het gemiddelde van een groep zonder.",
    )
    guess_slower
    return (guess_slower,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Productiviteit.** Productiviteit is hoeveel werk er per tijdseenheid af komt, zoals het aantal vragen van klanten dat een klantenservicemedewerker per uur oplost. Het effect van AI op productiviteit is de verandering als mensen met AI werken, vergeleken met hetzelfde werk zonder AI.

        **Waarom een experiment.** Stel, een bedrijf geeft een AI-hulpmiddel eerst aan het beste team, en dat team krijgt meer gedaan. Kwam het door het hulpmiddel, of door het team? Een **experiment** verandert bewust één ding en houdt de rest gelijk; daarna meet het experiment wat er gebeurt. In een **randomized controlled trial** (RCT) bepaalt het toeval wie met AI werkt en wie zonder; de groep zonder AI is de **controlegroep**. Omdat het toeval de groepen maakte, verschillen de groepen alleen door toeval, en het verschil in uitkomst laat het effect van AI zien.

        **Klantenservice.** Erik Brynjolfsson, Danielle Li en Lindsey Raymond bestudeerden een AI-assistent voor de chats van klantenservicemedewerkers bij één bedrijf, met data van 5179 medewerkers. De belangrijkste uitkomst: met de assistent losten medewerkers gemiddeld 14 procent meer vragen per uur op, beginners en minder vaardige medewerkers zelfs 34 procent meer, en ervaren en zeer vaardige medewerkers nauwelijks meer. Volgens de auteurs wijst het erop dat de assistent de werkwijze van de beste medewerkers doorgeeft, en nieuwe medewerkers zo sneller leren. De studie verscheen in april 2023 als werkdocument, en in 2025 in het tijdschrift *The Quarterly Journal of Economics*.

        **Skill leveling.** De kloof met de meest ervaren werkenden wordt kleiner als AI de minst ervaren werkenden het meest helpt. Dit patroon heet **skill leveling**. Het betekent niet dat iedereen even goed wordt, en ook niet dat ervaring er niet meer toe doet; het betekent dat een hulpmiddel een deel van de kennis van de beste werkenden naar de rest kan brengen.

        **De jagged frontier.** Fabrizio Dell'Acqua, Ethan Mollick en zeven andere onderzoekers deden een experiment met Boston Consulting Group, een adviesbureau. Het plan van het experiment lag vooraf vast, en er deden 758 consultants mee, ongeveer 7 procent van de consultants zonder leidinggevende rol bij het bureau. Volgens de onderzoekers vormen de mogelijkheden van AI een onregelmatige grens, een jagged frontier: sommige taken doet AI met gemak, terwijl andere taken, even moeilijk op het oog, buiten het bereik van AI liggen. Bij taken binnen de frontier waren consultants met AI productiever: gemiddeld 12,2 procent meer afgemaakte taken, 25,1 procent sneller werk, en ruim 40 procent betere kwaliteit dan een controlegroep. Bij een taak buiten de frontier hadden consultants met AI het 19 procentpunt minder vaak goed dan consultants zonder AI. Ook hier wonnen de minst vaardige consultants het meest: 43 procent, tegen 17 procent voor de vaardigste helft.

        **Ervaren ontwikkelaars.** METR, een onderzoeksgroep naar wat AI-modellen kunnen, deed een RCT met 16 ontwikkelaars met enige ervaring met AI, in grote eigen opensourceprojecten, samen goed voor 246 taken. Voor elke taak bepaalde het toeval of AI-hulpmiddelen van begin 2025 mochten, vooral Cursor Pro met de beste Claude-modellen van dat moment. Vooraf verwachtten de ontwikkelaars met AI 24 procent tijd te besparen. Achteraf schatten de deelnemers de besparing op 20 procent. De meting zei het omgekeerde: met AI duurde een taak 19 procent langer. METR noemt het resultaat een momentopname van de mogelijkheden van AI begin 2025, in één situatie, en schrijft inmiddels op de eigen pagina dat de resultaten verouderd zijn. In februari 2026 publiceerde METR nieuwe data over de hulpmiddelen van eind 2025.

        **Drie antwoorden.** Plus 14 procent voor klantenservicemedewerkers, plus of min voor consultants, afhankelijk van de taak, en min 19 procent voor ervaren ontwikkelaars. De experimenten maten andere mensen, nieuw en ervaren; andere taken, binnen en buiten de frontier, of in grote projecten met veel eigen kennis; andere hulpmiddelen; en andere momenten. Eén getal geldt zelden voor elke baan.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `effect` berekent een relatief effect: het gemiddelde met AI gedeeld door het gemiddelde zonder, min 1, in procent. `effect_by_level` doet hetzelfde voor elk ervaringsniveau, zodat je skill leveling ziet. En `points` berekent een verschil in procentpunten tussen twee aandelen goede antwoorden, zoals in het experiment met de consultants.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Voor elke studie een balk per gemeld getal, vanaf een nullijn. Klantenservicemedewerkers losten 14 procent meer vragen per uur op, beginners en minder vaardige medewerkers 34 procent meer, en ervaren en zeer vaardige medewerkers nauwelijks meer. Consultants waren bij taken binnen de frontier 25,1 procent sneller en ruim 40 procent beter, en bij een taak erbuiten 19 procentpunt minder vaak goed. Ervaren ontwikkelaars verwachtten 24 procent tijd te besparen, voelden achteraf een besparing van 20 procent, en deden er 19 procent langer over. Bij de ontwikkelaars betekent een balk naar rechts meer tijd per taak: trager.

        **De data in code.** `C.WITH_AI` en `C.WITHOUT` zijn lijsten met de verzonnen opgeloste vragen per uur van de medewerkers van één verzonnen klantenservicecentrum, het noorden: 8 medewerkers met een AI-assistent, 10 zonder. `C.CENTERS` is een dict met drie verzonnen centra, `"north"`, `"south"` en `"east"`, elk met een paar van zulke lijsten. `C.AGENTS` is een tabel met de kolommen `level`, `group` en `resolved`: 20 verzonnen medewerkers, elk met een ervaringsniveau, `"novice"`, `"middle"` of `"experienced"`, een groep, `"ai"` of `"control"`, en het aantal opgeloste vragen per uur. `C.LEVELS` bevat de drie niveaus. `C.INSIDE_AI`, `C.INSIDE`, `C.OUTSIDE_AI` en `C.OUTSIDE` zijn lijsten met nullen en enen: de antwoorden van 10 verzonnen consultants met AI en 10 zonder, bij een taak binnen de frontier en bij een taak erbuiten, met 1 voor een goede oplossing.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **productiviteit** | pro-duk-tie-vie-TEIT | hoeveel werk er per tijdseenheid af komt, zoals opgeloste vragen per uur | `C.WITH_AI` |
        | **experiment** | eks-pee-rie-MENT | een geplande test: bewust één ding veranderen, de rest gelijk houden, en meten wat er gebeurt | |
        | **randomized controlled trial** (RCT) | REN-duh-majzd kun-TROOLD TRAJ-ul | een experiment waarin het toeval bepaalt wie de behandeling krijgt, hier AI, zodat de groepen alleen door toeval verschillen | |
        | **controlegroep** | kon-TRO-le-groep | de groep zonder de behandeling, om mee te vergelijken | `C.WITHOUT` |
        | **relatief effect** | ree-laa-TIEF ef-FEKT | de verandering als deel van de waarde zonder AI, in procent: van 2,0 naar 2,28 is 14 procent | `effect` |
        | **skill leveling** | SKIL LEV-uh-ling | AI helpt de minst ervaren werkenden het meest, en zo wordt de kloof tussen werkenden kleiner | `effect_by_level` |
        | **jagged frontier** | DZJEG-id frun-TIER | de onregelmatige grens tussen taken waarin AI goed is en taken waarin AI faalt; twee taken van ogenschijnlijk dezelfde moeilijkheid kunnen aan verschillende kanten liggen | `points` |
        """),
        L.watch_out("De medewerkers, de aantallen per uur en de antwoorden van de consultants zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen."),
        L.watch_out("Elk experiment mat één soort werkenden, taken, hulpmiddelen en moment: klantenservicemedewerkers bij één bedrijf, consultants van één bureau, ervaren ontwikkelaars in grote eigen projecten met hulpmiddelen van begin 2025. Een getal uit één studie geldt niet zomaar voor elke baan."),
        L.watch_out("AI-hulpmiddelen veranderen snel. METR noemt het eigen resultaat een momentopname van begin 2025, en schrijft nu dat de resultaten verouderd zijn. Kijk naar de datum en het hulpmiddel, voordat je een getal gebruikt."),
        L.watch_out("Sneller voelen is nog geen sneller zijn: de ontwikkelaars schatten een tijdwinst van 20 procent door AI, en de meting liet 19 procent meer tijd zien. Alleen een vergelijking met een controlegroep laat het effect zien."),
        L.watch_out("Een relatief effect in procent en een verschil in procentpunten zijn niet hetzelfde. Van 70 naar 90 procent goed is 20 procentpunt meer, en tegelijk ongeveer 29 procent meer. Kijk welke van de twee een studie meldt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om uit te zoeken of AI werk sneller of beter maakt:

        1. Kies wat je meet, zoals opgeloste vragen per uur, of het aandeel goede antwoorden.
        2. Laat het toeval bepalen wie met AI werkt en wie zonder: de controlegroep.
        3. Vergelijk de gemiddelden: deel voor een relatief effect in procent, of trek twee aandelen van elkaar af voor een verschil in procentpunten.
        4. Splits op groep, zoals het ervaringsniveau: wie wint het meest?
        5. Lees de datum, het hulpmiddel en de taken, voordat je een getal toepast op ander werk.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel neemt met `np.mean` het gemiddelde van de twee lijsten van het noorden, afgerond op 2 decimalen, en met `np.median` de mediaan. Daarna telt de cel de rijen van `C.AGENTS` voor elk niveau, en laat het aandeel goede antwoorden van de consultants met AI zien, binnen en buiten de frontier. Voer de cel uit.
    """)
    return


@app.cell
def example_productivity():
    import numpy as np

    print(round(np.mean(C.WITH_AI), 2), np.mean(C.WITHOUT))
    print(np.median(C.WITH_AI), np.median(C.WITHOUT))

    print(C.AGENTS.groupby("level").size())
    print(np.mean(C.INSIDE_AI), np.mean(C.OUTSIDE_AI))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        In het noorden lossen medewerkers met AI gemiddeld `2.28` vragen per uur op, en medewerkers zonder AI `2.0`. De medianen zijn hetzelfde, `2.28` en `2.0`, omdat de waarden van elke lijst gelijkmatig rond het midden liggen. `C.AGENTS` bevat 7 beginners, 7 medewerkers uit de middengroep en 6 ervaren medewerkers. Met AI hebben 9 van de 10 consultants het goed binnen de frontier, een aandeel van `0.9`, en 6 van de 10 erbuiten, `0.6`. In Oefening 1 maakt `effect` van twee gemiddelden een effect in procent; in Oefening 2 doet `effect_by_level` hetzelfde voor elk ervaringsniveau; in Oefening 3 trekt `points` twee aandelen van elkaar af.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_effect():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het effect in procent

        `effect(with_ai, without)` geeft het effect van AI in procent: hoeveel hoger het gemiddelde van `with_ai` ligt dan het gemiddelde van `without`, als deel van het gemiddelde van `without`, afgerond op 1 decimaal. `with_ai` en `without` zijn lijsten met getallen, zoals `C.WITH_AI` en `C.WITHOUT`, en de twee lijsten kunnen verschillen in lengte. De eerste regel importeert `numpy` als `np`. `gain` hoort een aandeel te zijn, zoals 0,14 bij 14 procent meer; de `return`-regel vermenigvuldigt het met 100 en rondt het af. Vervang de `...` door het gemiddelde van `with_ai` gedeeld door het gemiddelde van `without`, min 1.

        De check roept eerst `effect(C.WITH_AI, C.WITHOUT)` aan, en dat moet `14.0` geven. Daarna `effect([3.06, 3.36, 3.66], [3.0, 3.0, 3.2, 3.4, 3.4])`, en dat moet `5.0` geven. Daarna volgen meer gevallen, onder andere met een centrum met één medewerker veel sneller dan de rest.
        """),
        L.task("Maak van `gain` het gemiddelde van `with_ai` gedeeld door het gemiddelde van `without`, min 1."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effect():
    box_effect = L.code_box("effect", lines=7)
    box_effect
    return (box_effect,)


@app.cell(hide_code=True)
def check_effect(box_effect):
    result_effect = L.check("effect", box_effect.value)
    result_effect
    return (result_effect,)


@app.cell(hide_code=True)
def hints_effect():
    L.hints(
        "effect",
        [
            "`np.mean` geeft het gemiddelde van een lijst, `with_ai` bevat de medewerkers met AI en `without` de medewerkers zonder, en `gain` is het deel waarmee het eerste gemiddelde hoger ligt. Welk gemiddelde staat boven de deelstreep, en wat trek je eraf om alleen de verandering te houden?",
            "Controleer met de hand voor het noorden: het gemiddelde met AI is 2,28, en het gemiddelde zonder is 2,0. 2,28 gedeeld door 2,0 is 1,14, min 1 is 0,14, en de `return`-regel maakt er `14.0` van. Een verborgen geval heeft een centrum in het oosten met één medewerker met 4 opgeloste vragen per uur: met AI hebben 1,0 en 1,2 en 1,4 en 4,0 een gemiddelde van 1,9, tegen 1,1 zonder AI, en zo hoort `effect` `72.7` te geven.",
            "`    gain = np.mean(___) / np.mean(___) - 1`",
        ],
        why="`np.mean(with_ai) / np.mean(without) - 1` telt elke opgeloste vraag mee, ook de vragen van een heel snelle medewerker, en past zo bij het werk van een heel team. De check laat eerst centra zien met de waarden van elke lijst gelijkmatig rond het midden, dus geeft de mediaan daar hetzelfde; toch moet `effect` in het oosten, met één medewerker op 4,0, `72.7` geven, en geen `18.2`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_effect_by_level():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie wint het meest?

        `effect_by_level(table, level)` geeft het effect van AI in procent voor de medewerkers van één ervaringsniveau, afgerond op 1 decimaal. `table` is een tabel zoals `C.AGENTS`, en `level` is een niveau zoals `"novice"`. `rows` hoort de rijen van `table` van dat niveau te bevatten. Daarna bevat `means`, met `groupby` en `mean`, het gemiddelde van `resolved` voor elke waarde van `group`: één getal voor `"ai"`, en één voor `"control"`. De `return`-regel maakt van de twee een effect in procent, net als in Oefening 1. Vervang de `...` door de rijen van `table` waarin de kolom `"level"` gelijk is aan `level`.

        De check roept eerst `effect_by_level(C.AGENTS, "novice")` aan, en dat moet `34.0` geven. Daarna volgen meer gevallen, onder andere met de andere niveaus.
        """),
        L.task("Maak van `rows` de rijen van `table` waarin de kolom `\"level\"` gelijk is aan `level`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effect_by_level():
    box_effect_by_level = L.code_box("effect_by_level", lines=5)
    box_effect_by_level
    return (box_effect_by_level,)


@app.cell(hide_code=True)
def check_effect_by_level(box_effect_by_level):
    result_effect_by_level = L.check("effect_by_level", box_effect_by_level.value)
    result_effect_by_level
    return (result_effect_by_level,)


@app.cell(hide_code=True)
def hints_effect_by_level():
    L.hints(
        "effect_by_level",
        [
            "`table[\"level\"] == level` geeft `True` voor elke rij van het niveau, en `table[...]` met zo'n kolom van `True` en `False` tussen de vierkante haken houdt deze rijen over. `rows` bevat het resultaat. Hoe zet je het een in het ander?",
            "Controleer met de hand voor de ervaren medewerkers: de controlegroep lost 2,9 en 3,0 en 3,1 vragen per uur op, een gemiddelde van 3,0, en de groep met AI 2,93 en 3,03 en 3,13, een gemiddelde van 3,03. 3,03 gedeeld door 3,0 is 1,01, en zo is het effect `1.0`: bijna niets, tegen `34.0` voor de beginners.",
            "`    rows = table[table[___] == ___]`",
        ],
        why="`table[table[\"level\"] == level]` houdt de rijen over van het niveau uit de aanroep van de check. De check laat eerst de beginners zien, dus geeft het houden van de rijen van `\"novice\"` daar hetzelfde; toch moet `effect_by_level(C.AGENTS, \"experienced\")` `1.0` geven, en geen `34.0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_points():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Binnen en buiten de frontier

        `points(with_ai, without)` geeft het verschil in het aandeel goede antwoorden, met AI min zonder, in procentpunten, afgerond op 1 decimaal. `with_ai` en `without` zijn lijsten met nullen en enen, zoals `C.INSIDE_AI` en `C.INSIDE`, met 1 voor een goede oplossing. Het gemiddelde van zo'n lijst is het aandeel enen: het aandeel goede antwoorden. De eerste regel importeert `numpy` als `np`. `diff` hoort het verschil van de twee aandelen te zijn, zoals 0,2 bij 20 procentpunt meer; de `return`-regel vermenigvuldigt het met 100 en rondt het af. Onder nul hadden consultants met AI het minder vaak goed. Vervang de `...` door het aandeel goede antwoorden met AI min het aandeel zonder AI.

        De check roept eerst `points(C.INSIDE_AI, C.INSIDE)` aan, en dat moet `20.0` geven. Daarna `points(C.OUTSIDE_AI, C.OUTSIDE)`, en dat moet `-20.0` geven. Daarna volgen meer gevallen, onder andere met groepen van verschillende grootte.
        """),
        L.task("Maak van `diff` het aandeel goede antwoorden met AI min het aandeel zonder AI."),
    ])
    return


@app.cell(hide_code=True)
def exercise_points():
    box_points = L.code_box("points", lines=7)
    box_points
    return (box_points,)


@app.cell(hide_code=True)
def check_points(box_points):
    result_points = L.check("points", box_points.value)
    result_points
    return (result_points,)


@app.cell(hide_code=True)
def hints_points():
    L.hints(
        "points",
        [
            "`np.mean` van een lijst met nullen en enen geeft het aandeel enen, `with_ai` bevat de consultants met AI en `without` de consultants zonder, en `diff` is het verschil van de twee aandelen. Welk teken geeft een verschil?",
            "Controleer met de hand bij groepen van verschillende grootte: met AI hebben 7 van de 8 consultants het goed, een aandeel van 0,875; zonder AI 8 van de 12, een aandeel van 0,667. Het verschil is 0,208, en zo komt `points` uit op `20.8`. Het verschil van de aantallen, 7 min 8, delen door de 8 van de eerste groep zou `-12.5` geven.",
            "`    diff = np.mean(with_ai) ___ np.mean(without)`",
        ],
        why="`np.mean(with_ai) - np.mean(without)` deelt elk aantal goede antwoorden door de grootte van de eigen groep. De check laat eerst groepen van elk 10 consultants zien, dus geeft het verschil van de aantallen delen door 10 daar hetzelfde; toch moet `points` bij 8 consultants met AI en 12 zonder `20.8` geven, en geen `-12.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een verzonnen softwarebedrijf laat de programmeurs een maand lang een nieuw AI-hulpmiddel voor code gebruiken. Volgens iedereen voelt het werk veel sneller. Op basis van wat het team zegt, wil de teamleider aan het bestuur melden dat het hulpmiddel het team 30 procent productiever maakte.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat moet de teamleider als eerste doen?",
        options={
            "trust": "De 30 procent melden: de mensen met het werk in handen weten het best hoe snel het gaat",
            "right": "Meten: het toeval laten bepalen welke taken met het hulpmiddel gaan, en de tijd per taak vergelijken met een controlegroep",
            "survey": "Het team nog eens vragen, nu met een enquête met een schaal van 1 tot 10",
            "copy": "In plaats daarvan 14 procent melden, het getal uit de studie naar klantenservice: een gepubliceerd experiment geldt voor elke baan en elk hulpmiddel, en zo ook voor programmeurs",
        },
        correct="right",
        why={
            "right": "Goed: in de studie van METR schatten ontwikkelaars een tijdwinst van 20 procent door AI, terwijl de meting 19 procent meer tijd liet zien. Alleen een vergelijking met een controlegroep laat het effect zien. Wat zou je meten bij dit team?",
            "trust": "Sneller voelen en sneller zijn kunnen verschillen: in de studie van METR voelden ontwikkelaars zich 20 procent sneller, en bleken 19 procent trager. Wat laat het echte effect zien?",
            "survey": "Een enquête meet nog steeds een gevoel, nu als getal. Wat laat zien hoeveel tijd een taak echt kost?",
            "copy": "De studie naar klantenservice mat klantenservicemedewerkers bij één bedrijf, met één hulpmiddel, en ervaren ontwikkelaars waren in de studie van METR juist trager. Welk getal past bij dit team?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Welke banen zijn blootgesteld, en waar het eerst zichtbaar wordt](/course/open/soc-exposure-and-starters?lang=nl) keek je welke banen AI zou kunnen raken; hier keek je wat experimenten meten als mensen met AI werken, met de gemiddelden en medianen van [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl). Volgens je `effect` lossen medewerkers met AI in het verzonnen noorden 14 procent meer vragen per uur op, en trekt in het oosten één heel snelle medewerker het effect omhoog naar 72,7 procent. Volgens je `effect_by_level` winnen beginners 34 procent en ervaren medewerkers 1: skill leveling. Volgens je `points` voegt AI binnen de frontier 20 procentpunt goede antwoorden toe, en haalt AI er buiten de frontier 20 af. Hierna volgt op de route van dit domein *Een baas van code: algoritmisch management*: wat er gebeurt als software het werk verdeelt, beoordeelt en betaalt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_effect, result_effect_by_level, result_points):
    L.wrap_up(result_effect, result_effect_by_level, result_points, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
