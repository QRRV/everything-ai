# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-turing-test-llms. Route: course/route/lessen/mens.yaml. Checks, de getallen uit het onderzoek en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai.lesson import lesson

    L = lesson("phil-turing-test-llms", "nl")
    C = L.checks   # de getallen uit het onderzoek, de seed en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl), en een over [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_blockhead():
    quick_blockhead = L.choice(
        "quick-blockhead",
        question="Blockhead van Ned Block zou een Turingtest van een uur halen door opgeslagen antwoorden op te zoeken. Wat concludeerde Block hieruit?",
        options={
            "pass": "Dat zo'n machine intelligent is, want de machine haalt de test",
            "right": "Dat goede antwoorden alleen geen intelligentie bewijzen: de herkomst telt mee",
            "build": "Dat zo'n machine gebouwd wordt zodra computers snel genoeg zijn",
            "table": "Dat een beoordelaar de tabel binnen het uur zou opmerken, met de juiste vragen erbij",
        },
        correct="right",
        why={
            "right": "Block concludeerde dat zinnige antwoorden geven niet genoeg is voor intelligentie: ook hoe het gedrag tot stand komt telt mee. In deze les halen language models een Turingtest, en komt dezelfde vraag terug.",
            "pass": "Volgens Block heeft de machine het verstand van een broodrooster, hoe goed de machine de test ook doet. Wat liet dat zien over goede antwoorden? Zie [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl).",
            "build": "De tabel zou veel te groot zijn om te bouwen, en Block wist dat: het argument is een gedachte-experiment. Wat liet het zien over goede antwoorden? Zie [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl).",
            "table": "De machine van Block heeft voor elk gesprek een zinnig antwoord opgeslagen, dus verraadt geen enkele vraag de machine. Wat concludeerde Block over goede antwoorden? Zie [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl).",
        },
    )
    quick_blockhead
    return (quick_blockhead,)


@app.cell(hide_code=True)
def quick_check_random():
    quick_random = L.choice(
        "quick-random",
        question="Waarom geven de simulaties in deze les `np.random.default_rng` een seed, zoals 2025?",
        options={
            "better": "Omdat getallen met een seed willekeuriger zijn dan getallen zonder",
            "fast": "Omdat een generator zonder seed veel trager werkt",
            "right": "Zodat elke run dezelfde willekeurige getallen geeft, en uitkomsten te herhalen zijn",
            "needed": "Omdat `default_rng` met een fout stopt zodra je de functie zonder enige seed aanroept",
        },
        correct="right",
        why={
            "right": "Met dezelfde seed geeft de generator bij elke run dezelfde getallen, dus krijgt iedereen die de les doet dezelfde gesimuleerde onderzoeken. In deze les maakt de seed 2025 de checks en de afbeeldingen voor iedereen gelijk.",
            "better": "Een seed maakt getallen niet meer of minder willekeurig: de seed legt vast waar de generator begint. Wat levert dat op? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "fast": "Een seed verandert niets aan de snelheid: de seed legt alleen vast waar de generator begint. Wat levert dat op? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "needed": "`np.random.default_rng()` werkt ook zonder seed, en geeft dan bij elke run andere getallen. Wat voegt een seed toe? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
        },
    )
    quick_random
    return (quick_random,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Turing stelde het imitatiespel voor in 1950. De chatbots van nu schrijven vloeiende tekst over elk onderwerp, dus is de vraag of een machine de test haalt concreet geworden. In 2025 beantwoordde een onderzoek deze vraag met ja, in de vorm van het spel zoals Turing het beschreef. In deze les lees je de getallen uit dit onderzoek, en controleer je met een simulatie of de uitslag toeval kan zijn.

    **Een voorbeeld uit het dagelijks leven.** Iemand zegt twee colamerken uit elkaar te kunnen proeven, en heeft 6 van de 10 proeverijen goed. Dat klinkt goed, alleen heeft iemand die gokt in ongeveer 38 van de 100 pogingen ook 6 of meer goed. Alleen met veel meer proeverijen of een veel hogere score is te zien dat het verschil echt te proeven is.
    """)
    return


@app.cell(hide_code=True)
def predict_persona():
    guess_persona = L.guess(
        "persona",
        question="In een onderzoek uit 2025 chatten beoordelaars vijf minuten tegelijk met een mens en een machine, en kozen daarna wie van de twee de mens leek. GPT-4.5 had de opdracht gekregen om te doen als een jonge, introverte persoon met verstand van internetcultuur, met veel straattaal. Hoe vaak kozen de beoordelaars GPT-4.5 als de mens?",
        options={
            "rare": "In ongeveer 1 op de 5 spellen, zoals een chatbot uit 1966",
            "half": "In ongeveer de helft van de spellen, alsof de beoordelaars alleen gokten",
            "right": "In 73% van de spellen: vaker dan de echte mensen",
            "always": "Bijna altijd, want beoordelaars vertrouwen vloeiende tekst",
        },
        reveal="**In 73% van de spellen: vaker dan de echte mensen.** In elk spel was een van de twee getuigen een mens, dus werden de mensen gekozen in de andere 27%. Zonder de opdracht om zo'n persoon te spelen werd GPT-4.5 gekozen in 36% van de spellen, en ELIZA, een chatbot uit 1966, in 23%.",
    )
    guess_persona
    return (guess_persona,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie partijen.** In het spel van Turing zelf chat een ondervrager tegelijk met twee getuigen, een mens en een machine, en zegt daarna wie van de twee de mens is. In 2025 speelden Cameron Jones en Benjamin Bergen van UC San Diego dit spel met language models, en zetten de uitslag online in een stuk met als titel "Large Language Models Pass the Turing Test". Er deden 284 mensen mee: 126 studenten van UC San Diego en 158 mensen die betaald werden via Prolific, een website voor onderzoek online. Elke deelnemer speelde 8 rondes van hoogstens 5 minuten, 4 als ondervrager en 4 als menselijke getuige. De onderzoekers analyseerden 1023 spellen, na het weglaten van spellen die niet meetelden.

        **De getuigen.** De machines waren GPT-4.5, LLaMa-3.1-405B, GPT-4o en ELIZA, een chatbot uit 1966. Elk language model kreeg een prompt met de regels van het spel, met daarin de opdracht om mee te doen aan een Turingtest en de ondervrager ervan te overtuigen een mens te zijn. Met de persona-prompt kregen GPT-4.5 en LLaMa ook de opdracht om te doen als een jonge, introverte persoon met verstand van internetcultuur, met veel straattaal.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        | Getuige | Gekozen als de mens |
        |---|---|
        | GPT-4.5 met de persona | 73% (studenten 69%, Prolific 76%) |
        | LLaMa met de persona | 56% (studenten 45%, Prolific 65%) |
        | LLaMa zonder persona | 38% |
        | GPT-4.5 zonder persona | 36% |
        | ELIZA | 23% |
        | GPT-4o zonder persona | 21% |

        In elk spel is een van de twee getuigen een mens, dus wordt een mens gekozen precies wanneer de machine niet gekozen wordt: naast GPT-4.5 met de persona werden de mensen gekozen in 27% van de spellen. Gokt een beoordelaar, dan kiest de beoordelaar elke getuige in de helft van de gevallen, dus is 50% toeval. Volgens de onderzoekers is de uitslag het eerste empirische bewijs dat een kunstmatig systeem slaagt voor een standaard Turingtest met drie partijen.

        **Boven toeval?** Een aandeel boven 50% kan nog steeds toeval zijn: ook beoordelaars die alleen gokken kiezen in sommige onderzoeken in meer dan de helft van de spellen de machine. Dus toetsten de onderzoekers elke uitslag tegen 50%. LLaMa met de persona lag boven toeval bij Prolific, gekozen in 90 van de 139 spellen, maar niet bij de studenten, gekozen in 49 van de 108. In deze les controleer je dit zelf: je laat de computer 10.000 onderzoeken spelen met beoordelaars die gokken, en telt hoe vaak gokken net zo goed scoort als de machine.

        **Wat laat slagen zien?** Volgens de onderzoekers is de Turingtest in de kern geen directe test van intelligentie, wel een test van hoe menselijk iets overkomt. De beoordelaars praatten vooral over koetjes en kalfjes, in 61% van de spellen, of vroegen naar gevoelens en ervaringen, in 50%. Slechts 12% van de deelnemers stelde vragen over kennis en redeneren, zoals Turing voor ogen had. Als reden noemden beoordelaars het vaakst de manier van schrijven van een getuige (27%) of hoe het gesprek verliep (23%). Het vaakst gelijk hadden beoordelaars die iets vreemds zeiden, om te zien hoe de getuige zou reageren.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **Turingtest met drie partijen** | TUU-ring-test met drie par-TIJ-en | de vorm van het spel zoals Turing het bedacht: een ondervrager chat tegelijk met een mens en een machine, en zegt wie van de twee de mens is; gokt een beoordelaar, dan heeft de beoordelaar in de helft van de gevallen gelijk | `C.guessing(C.SEED, 147, 5)` |
        """),
        L.watch_out("Een geslaagde Turingtest betekent dat beoordelaars in chats van vijf minuten een machine niet van een mens konden onderscheiden. Het betekent niet dat de machine denkt of begrijpt: de kamer van Searle en de machine van Block gingen precies over dit verschil."),
        L.watch_out("De getallen in deze les komen uit de versie van het stuk van maart 2025. De onderzoekers rekenden de kansen bij gokken uit met een formule in plaats van een simulatie; met 10.000 onderzoeken komt de simulatie dichtbij."),
        L.watch_out("De beoordelaars waren studenten en mensen die via een website betaald werden, in chats van vijf minuten; het onderzoek zegt niets over andere beoordelaars of langere chats."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Controleer of een uitslag toeval kan zijn:

    1. Neem de uitslag: hoe vaak de machine gekozen werd, in hoeveel spellen.
    2. Laat de computer veel onderzoeken spelen met evenveel spellen, met een beoordelaar die in elk spel willekeurig kiest.
    3. Tel in hoeveel van deze onderzoeken de machine minstens zo vaak gekozen werd als in het echte onderzoek.
    4. Een heel klein aandeel betekent dat gokken bijna nooit zo goed scoort: de uitslag ligt boven toeval. Een groot aandeel betekent dat de uitslag toeval kan zijn.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Eén onderzoek van 10 spellen, met een beoordelaar die gokt. `np.random.default_rng(C.SEED)` maakt een random number generator met de seed van de course, 2025, en `integers(0, 2, size=10)` geeft voor elk spel een 0 of een 1: 1 betekent dat de beoordelaar de machine koos. Voer de cel uit.
    """)
    return


@app.cell
def example_one_study():
    _rng = np.random.default_rng(C.SEED)
    _picks = _rng.integers(0, 2, size=10)
    print(_picks)
    print(_picks.sum(), "of", len(_picks))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In dit onderzoek koos de beoordelaar die gokt de machine 8 van de 10 keer, alsof de machine slaagde met 80%. Met zo weinig spellen lijkt gokken makkelijk op een uitslag. Met een andere seed verandert het aantal: soms meer dan de helft, soms minder. In Oefening 1 speel je in één keer 10.000 onderzoeken van 147 spellen; in Oefening 2 tel je hoe vaak deze onderzoeken de echte score van een machine halen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_guessing():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Beoordelaars die gokken

        `guessing(seed, games, studies)` speelt `studies` onderzoeken van elk `games` spellen, met beoordelaars die gokken. Met `import numpy as np` bovenaan is `rng` een random number generator, gemaakt met `np.random.default_rng(seed)`. `picks = rng.integers(0, 2, size=(studies, games))` geeft een 0 of een 1 voor elk spel van elk onderzoek: 1 betekent dat de beoordelaar de machine koos. Zo heeft `picks` een rij voor elk onderzoek en een kolom voor elk spel. Vervang de `...` zodat de functie per onderzoek teruggeeft hoe vaak de machine gekozen werd.

        De check roept `guessing(7, 10, 3)` aan, wat `array([7, 4, 4])` moet geven, en `guessing(2025, 147, 5)`, vijf onderzoeken van 147 spellen, net zoveel spellen als GPT-4.5 met de persona bij Prolific speelde, wat `array([68, 73, 69, 64, 68])` moet geven. Daarna andere onderzoeken. De afbeelding toont je 10.000 onderzoeken van 147 spellen naast de 111 keer dat GPT-4.5 echt gekozen werd.
        """),
        L.task("Tel per onderzoek hoe vaak de machine gekozen werd."),
    ])
    return


@app.cell(hide_code=True)
def exercise_guessing():
    box_guessing = L.code_box("guessing", lines=8)
    box_guessing
    return (box_guessing,)


@app.cell(hide_code=True)
def check_guessing(box_guessing):
    result_guessing = L.check("guessing", box_guessing.value)
    result_guessing
    return (result_guessing,)


@app.cell(hide_code=True)
def hints_guessing():
    L.hints(
        "guessing",
        [
            "`picks` heeft een rij voor elk onderzoek en een kolom voor elk spel, met een 1 waar de beoordelaar de machine koos. `sum` telt getallen op, en `axis` zegt in welke richting: `axis=0` telt elke kolom op, `axis=1` elke rij. Welke van de twee geeft één getal per onderzoek?",
            "Reken een klein geval uit: bij twee onderzoeken van drie spellen, met de rijen `[1, 0, 1]` en `[0, 0, 1]`, moet het antwoord `array([2, 1])` zijn. In welke richting tel je op?",
            "`    return ___`",
        ],
        why="`picks.sum(axis=1)` telt elke rij op: de keuzes van één onderzoek. Bij 147 spellen kiezen beoordelaars die gokken de machine ongeveer 73 of 74 keer, de helft van 147; in de 10.000 onderzoeken van de course nooit meer dan 100 keer, ver onder de 111 keer van GPT-4.5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_at_least():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Net zo goed als de machine?

        `share_at_least(counts, wins)` krijgt `counts`, de keuzes in een aantal onderzoeken met beoordelaars die gokken, en `wins`, hoe vaak een machine echt gekozen werd. `hits` begint bij 0; de `for`-loop gaat met `count` door `counts`, en telt 1 op bij `hits` voor elk onderzoek waarin gokken minstens net zo goed scoorde als de machine. Aan het eind is `hits / len(counts)` het aandeel van deze onderzoeken. Vervang de `...` door de voorwaarde voor zo'n onderzoek.

        De check roept `share_at_least([70, 75, 81, 66], 75)` aan, wat `0.5` moet geven, en `share_at_least([80, 90], 75)`, wat `1.0` moet geven. Daarna andere onderzoeken. De afbeelding toont de 10.000 onderzoeken van de course bij drie uitslagen uit het stuk, met jouw aandeel bij elke uitslag.
        """),
        L.task("Tel de onderzoeken waarin gokken net zo goed scoort als de machine."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_at_least():
    box_share_at_least = L.code_box("share_at_least", lines=7)
    box_share_at_least
    return (box_share_at_least,)


@app.cell(hide_code=True)
def check_share_at_least(box_share_at_least):
    result_share_at_least = L.check("share_at_least", box_share_at_least.value)
    result_share_at_least
    return (result_share_at_least,)


@app.cell(hide_code=True)
def hints_share_at_least():
    L.hints(
        "share_at_least",
        [
            "`count` is het aantal keuzes in één onderzoek, en `wins` hoe vaak de machine echt gekozen werd. Een onderzoek telt mee als `count` minstens `wins` is: vergelijk de twee met `>=` na `if`.",
            "Reken `share_at_least([70, 75, 81, 66], 75)` uit: in welke van de vier onderzoeken scoorde gokken minstens 75 keer? Welk aandeel van de vier is dat?",
            "`        if ___:`",
        ],
        why="`count >= wins` telt de onderzoeken waarin gokken minstens net zo goed scoorde als de machine. GPT-4.5 met de persona werd 111 van de 147 keer gekozen, en dat haalt gokken in geen van de 10.000 onderzoeken: gokken verklaart deze uitslag niet. LLaMa met de persona werd bij de studenten 49 van de 108 keer gekozen, en dat haalt gokken in een aandeel van ongeveer 0,86: gokken scoort in de meeste onderzoeken net zo goed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_meaning():
    mo.md(r"""
    ### Oefening 3. Wat slagen laat zien

    Je simulatie laat zien dat 73% voor GPT-4.5 met de persona geen toeval is. De betekenis van de uitslag is een andere vraag.
    """)
    return


@app.cell(hide_code=True)
def choice_meaning_cell():
    choice_meaning = L.choice(
        "meaning",
        question="GPT-4.5 met de persona-prompt werd in 73% van de spellen als de mens gekozen. Wat laat dat zien, volgens de onderzoekers?",
        options={
            "thinks": "Dat GPT-4.5 denkt en begrijpt zoals mensen dat doen",
            "right": "Dat GPT-4.5 in korte chats menselijk overkomt: de test meet menselijkheid",
            "luck": "Niets: bij zoveel spellen kan 73% makkelijk door gokken komen",
            "knows": "Dat GPT-4.5 meer weet dan de mensen waarmee de machine in het onderzoek werd vergeleken",
        },
        correct="right",
        why={
            "right": "Volgens de onderzoekers is de Turingtest geen directe test van intelligentie, wel een test van hoe menselijk iets overkomt. De beoordelaars praatten vooral over koetjes en kalfjes en letten op de manier van schrijven, en de persona-prompt liet GPT-4.5 schrijven zoals een jong iemand online.",
            "thinks": "De test laat alleen zien wat beoordelaars uit korte chats concluderen; Searle en Block betoogden dat dit niets zegt over denken of begrijpen. Wat meet de test volgens de onderzoekers?",
            "luck": "Bij 147 spellen kozen beoordelaars die gokken de machine in de 10.000 onderzoeken van de course nooit 111 keer: de uitslag ligt ver boven toeval. Wat laat de uitslag dan wel zien?",
            "knows": "Slechts 12% van de beoordelaars vroeg naar kennis of redeneren. Waar letten de meeste beoordelaars op, en wat meet de test volgens de onderzoekers?",
        },
    )
    choice_meaning
    return (choice_meaning,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl) zag je dat goede antwoorden alleen geen intelligentie bewijzen; in deze les geven language models zulke antwoorden, en noemen de onderzoekers zelf de test een test van menselijkheid. Met wat je leerde in [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) simuleerde je beoordelaars die gokken, en zag je welke uitslagen toeval kunnen zijn. In *Kan een machine iets nieuws maken? Het bezwaar van Lovelace* bekijk je de volgende vraag: of een machine iets kan maken wat niemand erin stopte.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_meaning, result_guessing, result_share_at_least):
    L.wrap_up(result_guessing, result_share_at_least, choice_meaning)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
