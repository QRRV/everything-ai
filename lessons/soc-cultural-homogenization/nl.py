# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-cultural-homogenization. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-cultural-homogenization", "nl")
    C = L.checks   # pairs, distinct en agree, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Van wie is de kunst? Auteurschap, toestemming en het inkomen van makers](/course/open/soc-makers-rights?lang=nl), en een vraag over [Lijsten en dictionaries bouwen in één regel](/course/open/py-comprehensions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_replica():
    quick_replica = L.choice(
        "quick-replica",
        question="In `replica_ok` houdt een gebruik buiten de postproductie zich aan de regel als `use[\"consent\"] and use[\"paid\"] >= use[\"owed\"]`. De acteur gaf toestemming, en krijgt 1.199,50 betaald, terwijl het werk in persoon 1.200 had opgebracht. Wat geeft `replica_ok`?",
        options={
            "agreed": "`True`",
            "right": "`False`: 1.199,50 is minder dan wat de acteur toekomt",
            "error": "Een fout",
            "close": "`True`, want de acteur gaf toestemming, en een betaling van slechts 50 cent minder dan het volle bedrag telt nog als betaald",
        },
        correct="right",
        why={
            "right": "Goed: `>=` vraagt om minstens wat de acteur toekomt, en 1.199,50 is minder dan 1.200, en zo breekt de betaling de regel. Hoeveel moet de acteur minstens krijgen om aan de regel te voldoen?",
            "agreed": "De toestemming is slechts één kant van `and`: wat geeft `1199.5 >= 1200`? Zie [Van wie is de kunst? Auteurschap, toestemming en het inkomen van makers](/course/open/soc-makers-rights?lang=nl).",
            "error": "Beide kanten zijn gewone waarden, een `True` en twee bedragen, en Python kan het uitrekenen. Wat geeft `True and False`? Zie [Van wie is de kunst? Auteurschap, toestemming en het inkomen van makers](/course/open/soc-makers-rights?lang=nl).",
            "close": "Het contract zegt niet minder dan het bedrag, en de code zegt hetzelfde met `>=`. Is 1.199,50 minstens 1.200? Zie [Van wie is de kunst? Auteurschap, toestemming en het inkomen van makers](/course/open/soc-makers-rights?lang=nl).",
        },
    )
    quick_replica
    return (quick_replica,)


@app.cell(hide_code=True)
def quick_check_keep():
    quick_keep = L.choice(
        "quick-keep",
        question="Wat geeft `[w for w in [\"a\", \"b\", \"a\"] if w != \"b\"]`?",
        options={
            "only": "`[\"b\"]`",
            "right": "`[\"a\", \"a\"]`: elke `\"a\"` blijft, en de `\"b\"` gaat eruit",
            "all": "`[\"a\", \"b\", \"a\"]`",
            "once": "`[\"a\"]`: een comprehension houdt elke waarde slechts één keer, zoals een set, en zo valt de tweede `\"a\"` ook weg",
        },
        correct="right",
        why={
            "right": "Goed: de comprehension gaat de lijst op volgorde langs, en houdt elke waarde waarvoor `w != \"b\"` `True` is. Wat zou `[w for w in [\"a\", \"b\", \"a\"] if w == \"a\"]` geven?",
            "only": "`if w != \"b\"` houdt de waarden ongelijk aan `\"b\"`, niet de `\"b\"` zelf. Welke waarden zijn niet `\"b\"`? Zie [Lijsten en dictionaries bouwen in één regel](/course/open/py-comprehensions?lang=nl).",
            "all": "De `if` aan het eind filtert: een waarde komt er alleen in als de voorwaarde `True` is. Is `\"b\" != \"b\"` `True`? Zie [Lijsten en dictionaries bouwen in één regel](/course/open/py-comprehensions?lang=nl).",
            "once": "Een list comprehension bouwt een lijst, en een lijst bewaart elke waarde, ook twee keer. Welke waarden komen door de `if`? Zie [Lijsten en dictionaries bouwen in één regel](/course/open/py-comprehensions?lang=nl).",
        },
    )
    quick_keep
    return (quick_keep,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Van wie is de kunst? Auteurschap, toestemming en het inkomen van makers](/course/open/soc-makers-rights?lang=nl) keek je naar de makers van de werken waarvan een model leerde, en naar wat deze makers terug mogen vragen. In [Lijsten en dictionaries bouwen in één regel](/course/open/py-comprehensions?lang=nl) bouwde je een lijst in één regel. Deze les kijkt verder dan de enkele maker, naar cultuur als geheel. Gaat iedereen een beetje op elkaar lijken, als miljoenen mensen schrijven en beelden maken met hulp van dezelfde paar modellen? Studies sinds 2023 geven een ongemakkelijk antwoord: werk met een model kan op zichzelf beter zijn en als geheel meer gelijk, en modellen antwoorden het meest als de mensen van sommige culturen. Daarna meet je het zelf: je knipt teksten in woordparen, telt hoe gevarieerd een groep teksten is, en vergelijkt de antwoorden van een model met de antwoorden van vijf verzonnen landen.

    **Een voorbeeld uit het dagelijks leven.** Dertig leerlingen schrijven elk een opstel over een favoriete feestdag, allemaal met dezelfde schrijfhulp op de telefoon. Elk opstel leest prettig. Alleen: als de docent alle dertig leest, komen steeds dezelfde zinnetjes terug, zoals een onvergetelijke ervaring en een moment om samen te komen. Zouden dertig leerlingen zonder hulp dezelfde woorden gekozen hebben?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_alike = L.guess(
        "alike",
        question="In een studie uit 2024 schreven 293 mensen elk een kort verhaal van acht zinnen: een deel zonder hulp, een deel met verhaalideeën van een large language model. 600 andere mensen beoordeelden de verhalen. Wat vond de studie voor de verhalen met ideeën van het model? Antwoord voordat je verder leest.",
        options={
            "less": "Minder creatief, en meer gelijk aan elkaar",
            "same": "Geen verschil",
            "right": "Creatiever, en meer gelijk aan elkaar",
            "wider": "Creatiever en minder gelijk aan elkaar, want elke schrijver nam de ideeën een eigen kant op, en het model gaf elke schrijver andere ideeën",
        },
        reveal="**Creatiever, en meer gelijk.** Volgens Anil Doshi en Oliver Hauser (Science Advances, 12 juli 2024) maakten ideeën van een generatief model de verhalen creatiever in het oordeel van de lezers. Met tot vijf ideeën kregen de verhalen een 8,1% hoger oordeel voor nieuwheid en 9,0% voor bruikbaarheid, en de minder creatieve schrijvers wonnen het meest, 10,7% voor nieuwheid. Alleen leken de verhalen met ideeën van het model meer op elkaar dan de verhalen van mensen zonder hulp. Hieronder zie je hoe je deze eenvormigheid in een getal vangt, en op welke culturen een model het meest lijkt.",
    )
    guess_alike
    return (guess_alike,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Homogenisering.** **Homogenisering** is als het werk van veel mensen meer op elkaar gaat lijken, omdat iedereen dezelfde paar modellen gebruikt: elk werk kan op zichzelf goed zijn, terwijl het geheel aan verscheidenheid inboet. Doshi en Hauser vatten het samen: met ideeën van een model ontstaat er samen een smallere waaier aan nieuwe inhoud. Ook winnen juist de minder creatieve schrijvers het meest: de hulp is echt, en de prijs ook. Homogenisering is een eigenschap van een groep werken, niet van één werk. Op de conferentie Creativity and Cognition in 2024 analyseerden Barrett Anderson, Jash Shah en Max Kreminski de ideeën van 33 mensen met ChatGPT of met een stapel kaarten met creatieve opdrachten, de Oblique Strategies. Met ChatGPT bedachten mensen meer ideeën, gemiddeld 8,39 tegen 7,32, en leken de ideeën van verschillende mensen meer op elkaar dan met de kaarten; de ideeën van één persoon waren niet minder gevarieerd.

        **Eenvormigheid meten.** Hoe vang je verscheidenheid in een getal? Een eenvoudige manier telt groepen woorden. Een n-gram is een groep van n woorden op een rij: in `the map showed a` zijn de 2-grams, of woordparen, `the map`, `map showed` en `showed a`. **distinct-n** is het aantal verschillende n-grams in een groep teksten, gedeeld door het aantal van alle n-grams erin: 1 als geen groep woorden terugkomt, en dicht bij 0 als steeds dezelfde paar groepen terugkomen. Jiwei Li en anderen kwamen er in 2016 mee, voor modellen voor gesprekken: distinct-1 en distinct-2 zijn het aantal verschillende losse woorden en woordparen, gedeeld door het totale aantal gegenereerde woorden. Zulke modellen gaven vaak veilige, alledaagse antwoorden met veelvoorkomende zinnetjes, zoals ik weet het niet of het gaat goed, in 32% van alle antwoorden in de test. Deze les deelt door het aantal n-grams in plaats van woorden, zoals Vishakh Padmakumar en een coauteur deden, en zo ligt een waarde altijd tussen 0 en 1. Op de conferentie ICLR in 2024 lieten de twee 38 schrijvers 300 essays schrijven, zonder hulp of met een model: essays met InstructGPT leken meer op elkaar, en hadden de minste verscheidenheid voor elke grootte van n-gram. Schrijven met een eerder model uit dezelfde familie maakte de essays niet meer gelijk.

        **Welke cultuur?** Eenvormigheid heeft een richting. In 2023 vergeleken Mohammad Atari en anderen de antwoorden van een large language model op de vragen van de World Values Survey met de antwoorden van 94.278 mensen in 65 landen. Het model leek het meest op mensen uit westerse, hoogopgeleide, geïndustrialiseerde, rijke en democratische samenlevingen, in het Engels samen WEIRD. Over 49 landen vonden de onderzoekers een sterk verband: hoe verder een land in cultuur van de Verenigde Staten af ligt, hoe minder het model antwoordde als de mensen van dat land, met r = −0,70, waarbij −1 een volmaakt dalende lijn zou zijn. De titel stelt een vraag, Which Humans?, en het antwoord volgens de onderzoekers is: WEIRD erin, WEIRD eruit. Voor CHI 2025 lieten Dhruv Agarwal, Mor Naaman en Aditya Vashistha 118 mensen schrijven, 60 in India en 58 in de Verenigde Staten, over een favoriet gerecht, een beroemdheid en een feest, met of zonder suggesties om de zin af te maken tijdens het typen. AI leverde Amerikanen meer tijdwinst op dan Indiërs. En door de suggesties gingen deelnemers uit India schrijven in een westerse stijl: Indiërs verloren culturele nuance, en beschreven het eigen eten en de eigen feesten door een westerse bril.

        **Wat het betekent.** Eenvormigheid is te meten, in elk geval voor een deel. distinct-n telt woorden, geen betekenis: twee teksten kunnen hetzelfde idee in andere woorden vertellen en toch als gevarieerd scoren, en de studies van Doshi en Hauser en van Anderson en anderen vergelijken ook de betekenis, met getallen van een ander model. De twee soorten eenvormigheid stellen verschillende vragen: lijken de werken op elkaar, en op welke cultuur lijken de werken? Een model kan het werk van elke persoon beter maken, en tegelijk het geheel armer.

        **Van onderzoek naar code.** `pairs(text)` geeft de woordparen van een tekst, als tuples van twee woorden in kleine letters. `distinct(texts, n)` geeft distinct-n van een lijst teksten. `agree(model, people)` geeft het deel van de vragen waarop de antwoorden van een model gelijk zijn aan de antwoorden van mensen, op de manier waarop Atari en anderen een model vergeleken met de mensen van een land.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de twaalf verzonnen verhalen van deze les: in de zes verhalen zonder hulp zijn alle 48 woordparen verschillend; in de zes verhalen met hetzelfde model slechts 28 van de 48, een distinct-2 van 0,58. De paren `mysterious map` en `young sailor` komen in alle zes terug. Daaronder een tijdlijn van de studies van deze les, van distinct-n in 2016 tot de studie naar schrijvers in India en de Verenigde Staten in 2025.

        **De gegevens in code.** `C.ALONE` bevat zes verzonnen verhalen van negen woorden, elk geschreven door iemand zonder hulp, en `C.HELPED` zes verhalen van negen woorden met suggesties van hetzelfde model, zoals `"a young sailor found a mysterious map on deck"`. `C.SENTENCE` is een van deze verhalen met een hoofdletter: `"The mysterious map showed a young sailor the way"`. `C.MODEL` bevat de verzonnen antwoorden van een model op tien vragen uit een enquête, elk een keuze uit 1 tot 4, en `C.PEOPLE` het meest gegeven antwoord in elk van vijf verzonnen landen, zoals `C.PEOPLE["A"]`. `C.DISTANCE` zegt hoe ver elk land in cultuur van de Verenigde Staten af ligt, van `0.03` voor `"A"` tot `0.24` voor `"E"`, ook verzonnen. `C.pairs`, `C.distinct` en `C.agree` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **homogenisering** | hoo-moo-gee-nie-SEE-ring | als het werk van veel mensen meer op elkaar gaat lijken, omdat iedereen dezelfde paar modellen gebruikt; elk werk kan goed zijn, terwijl het geheel aan verscheidenheid inboet | `C.distinct(C.HELPED, 2) < C.distinct(C.ALONE, 2)` |
        | **distinct-n** | dis-TINKT EN | het aantal verschillende groepen van n woorden op een rij in een groep teksten, gedeeld door het aantal van alle zulke groepen; 1 betekent dat geen groep terugkomt | `C.distinct(C.HELPED, 2)` |
        """),
        L.watch_out("distinct-n telt woorden, geen betekenis: twee verhalen kunnen hetzelfde vertellen in andere woorden en toch 1,00 halen."),
        L.watch_out("distinct-n hangt af van de lengte: vergelijk groepen teksten van ongeveer dezelfde lengte, zoals de verhalen van deze les, elk van negen woorden."),
        L.watch_out("Homogenisering hoort bij een groep: elk verhaal met het model haalt op zichzelf 1,00, en pas samen halen de verhalen 0,58."),
        L.watch_out("De verhalen, de antwoorden en de landen van deze les zijn verzonnen; de studies werkten met echte schrijvers en echte enquêtes."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo meet je of teksten met een model op elkaar gaan lijken:

        1. Verzamel teksten van ongeveer dezelfde lengte, van een groep met het model en een groep zonder.
        2. Breng elke tekst in dezelfde vorm: kleine letters, geknipt in woorden.
        3. Knip elke tekst in groepen van n woorden op een rij.
        4. Tel de verschillende groepen van een hele groep teksten, en deel door alle groepen.
        5. Vergelijk de twee groepen teksten, en ook elke tekst op zichzelf, om te zien of de eenvormigheid in de teksten zit of tussen de teksten.
        6. Vraag je af op welke mensen de teksten en antwoorden van het model lijken: vergelijk de antwoorden met de antwoorden van mensen uit verschillende plaatsen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe gevarieerd zijn de verhalen zonder hulp, hoe gevarieerd zijn de verhalen met het model, en hoe vaak antwoordt het model als land A? De cel toont `C.distinct` van `C.ALONE` en van `C.HELPED` met woordparen, `n` gelijk aan 2, en `C.agree` van `C.MODEL` en `C.PEOPLE["A"]`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.distinct(C.ALONE, 2))
    print(C.distinct(C.HELPED, 2))
    print(C.agree(C.MODEL, C.PEOPLE["A"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `1.0`: in de zes verhalen zonder hulp zijn alle 48 woordparen verschillend. `0.5833333333333334`: in de zes verhalen met het model zijn 28 van de 48 verschillend, want `young sailor` en `mysterious map` komen in elk verhaal terug. `0.9`: het model geeft op 9 van de 10 vragen het meest gegeven antwoord van land A. In oefening 1 schrijf je `pairs`, in oefening 2 `distinct`, en in oefening 3 `agree`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_pairs():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Woordparen

        `pairs(text)` geeft de woordparen van een tekst: elk woord met het woord direct erna, als tuple van twee strings in kleine letters. `words = text.split()` knipt de tekst in woorden bij de spaties. `range(len(words) - 1)` geeft de posities `i` van elk woord behalve het laatste, want het laatste woord heeft geen woord erna. `words[i]` is woord `i`, `words[i + 1]` het woord erna, en `.lower()` schrijft een string in kleine letters, en zo tellen `The` en `the` als hetzelfde woord. Een tuple schrijf je met ronde haakjes, zoals `("a", "map")`. Vervang de `...` door het paar van woord `i` en het woord erna.

        De check roept `pairs("we found a map")` aan, en dat moet `[("we", "found"), ("found", "a"), ("a", "map")]` geven. Daarna `pairs("the map the map")`, dat `[("the", "map"), ("map", "the"), ("the", "map")]` moet geven. Daarna volgen meer gevallen, onder andere met hoofdletters, een lege tekst, één woord en extra spaties, zoals `pairs("Once upon a time")`.
        """),
        L.task("Laat `pairs` elk woord met het woord erna geven, in kleine letters."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pairs():
    box_pairs = L.code_box("pairs", lines=4)
    box_pairs
    return (box_pairs,)


@app.cell(hide_code=True)
def check_pairs(box_pairs):
    result_pairs = L.check("pairs", box_pairs.value)
    result_pairs
    return (result_pairs,)


@app.cell(hide_code=True)
def hints_pairs():
    L.hints(
        "pairs",
        [
            "`words` is de lijst woorden, en `i` loopt langs de posities uit `range(len(words) - 1)`. Woord `i` is `words[i]`: welke index hoort bij het woord direct erna? En welke methode schrijft een woord in kleine letters?",
            "Reken het na: in `pairs(\"we found a map\")` is `words` gelijk aan `[\"we\", \"found\", \"a\", \"map\"]`, en `i` loopt van 0 tot 2. Bij `i` 0 is het paar `(\"we\", \"found\")`. Een verborgen geval is `pairs(\"Once upon a time\")`: het eerste paar moet `(\"once\", \"upon\")` zijn, in kleine letters.",
            "`    return [(words[i].lower(), ___) for i in range(len(words) - 1)]`",
        ],
        why="`(words[i].lower(), words[i + 1].lower())` zet woord `i` en het woord erna in een tuple, allebei in kleine letters, en zo tellen `The` en `the` als één woord.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_distinct():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe gevarieerd zijn de teksten?

        `distinct(texts, n)` geeft distinct-n van een lijst teksten: het aantal verschillende groepen van `n` woorden op een rij, gedeeld door het aantal van alle zulke groepen. `grams = []` begint een lege lijst, en `for text in texts:` gaat de teksten langs. `words = text.lower().split()` schrijft een tekst in kleine letters en knipt de tekst in woorden. Een tekst van 5 woorden heeft 4 groepen van 2, met als begin de posities 0 tot en met 3: `range(len(words) - n + 1)` geeft deze beginposities `i`. `grams += [...]` voegt de groepen van één tekst toe aan `grams`. Een slice `words[a:b]` geeft de woorden vanaf positie `a` tot positie `b`, zonder positie `b` zelf, en `tuple(...)` maakt van de lijst een tuple, want een set kan tuples bevatten, en geen lists. `if not grams:` vangt een lijst zonder één enkele groep op, en geeft dan `0.0` terug; `len(set(grams))` telt de verschillende groepen, want een set bewaart elke waarde één keer. Vervang de `...` door de groep van `n` woorden vanaf positie `i`, als tuple.

        De check roept `distinct(["the map the map"], 2)` aan, en dat moet `0.6667` geven. Daarna `distinct(["a young sailor", "a young cook"], 2)`, dat `0.75` moet geven. Daarna volgen meer gevallen, onder andere met de verhalen van de les voor `n` van 1 tot 3, een lege lijst en teksten korter dan `n`, zoals `distinct(C.HELPED, 1)`.
        """),
        L.task("Laat `distinct` de groepen van `n` woorden op een rij tellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_distinct():
    box_distinct = L.code_box("distinct", lines=9)
    box_distinct
    return (box_distinct,)


@app.cell(hide_code=True)
def check_distinct(box_distinct):
    result_distinct = L.check("distinct", box_distinct.value)
    result_distinct
    return (result_distinct,)


@app.cell(hide_code=True)
def hints_distinct():
    L.hints(
        "distinct",
        [
            "Bij elk begin `i` uit `range(len(words) - n + 1)` is de groep de `n` woorden vanaf positie `i`. Een slice `words[i:...]` stopt net voor de eindpositie: op welke positie eindigt een groep van `n` woorden? En `tuple` maakt van de slice een tuple voor `grams`.",
            "Reken het na: in `distinct([\"the map the map\"], 2)` zijn de groepen `(\"the\", \"map\")`, `(\"map\", \"the\")` en `(\"the\", \"map\")`: 2 verschillende van 3, en dat is `0.6667`. Een verborgen geval is `distinct(C.HELPED, 1)`: met `n` gelijk aan 1 is elke groep één woord, en 20 van de 54 woorden zijn verschillend, en zo moet het `0.3704` geven.",
            "`        grams += [tuple(words[i:___]) for i in range(len(words) - n + 1)]`",
        ],
        why="`tuple(words[i:i + n])` neemt de `n` woorden vanaf positie `i` tot positie `i + n`, zonder positie `i + n` zelf, als tuple, en zo kan de set de groep tellen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Op wie lijkt het model?

        `agree(model, people)` geeft het deel van de vragen uit een enquête waarop een model hetzelfde antwoord geeft als mensen, zoals Atari en anderen een model vergeleken met de mensen van 65 landen. `model` en `people` zijn lijsten antwoorden, zoals `C.MODEL` en `C.PEOPLE["A"]`. `same = [model[i] == people[i] for i in range(len(model))]` bouwt een lijst met `True` voor elke vraag `i` met hetzelfde antwoord, en `False` voor de andere vragen. `sum` telt een lijst op, en telt `True` als 1 en `False` als 0, en zo is `sum([True, False, True])` gelijk aan `2`. Vervang de `...` door het deel van de vragen met hetzelfde antwoord.

        De check roept `agree(C.MODEL, C.PEOPLE["A"])` aan, en dat moet `0.9` geven. Daarna `agree(C.MODEL, C.PEOPLE["C"])`, dat `0.5` moet geven. Daarna volgen meer gevallen, onder andere met één vraag, antwoorden als woorden en lijsten van een andere lengte, zoals `agree([1], [1])`.
        """),
        L.task("Laat `agree` het deel van de vragen met hetzelfde antwoord geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree():
    box_agree = L.code_box("agree", lines=4)
    box_agree
    return (box_agree,)


@app.cell(hide_code=True)
def check_agree(box_agree):
    result_agree = L.check("agree", box_agree.value)
    result_agree
    return (result_agree,)


@app.cell(hide_code=True)
def hints_agree():
    L.hints(
        "agree",
        [
            "`same` bevat één `True` of `False` per vraag, en `sum(same)` telt de vragen met hetzelfde antwoord. Waardoor deel je dat aantal voor een deel van het geheel? `len` geeft de lengte van een lijst.",
            "Reken het na: in `agree(C.MODEL, C.PEOPLE[\"A\"])` zijn de antwoorden op 9 van de 10 vragen gelijk, en zo moet het `0.9` geven. Een verborgen geval is `agree([3, 1, 4, 2], [3, 1, 4, 1])`: gelijk op 3 van de 4 vragen, en zo moet het `0.75` geven.",
            "`    return sum(same) / ___`",
        ],
        why="`sum(same) / len(same)` deelt de vragen met hetzelfde antwoord door alle vragen: een deel van 0 tot 1, voor een vragenlijst van elke lengte.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Gelijk, alleen waar?

    Een school geeft 30 leerlingen dezelfde schrijfhulp voor een opstel over een favoriete feestdag. Elk opstel is op zichzelf even gevarieerd als de opstellen van vorig jaar, woordpaar voor woordpaar. Alleen merkt de docent dat dezelfde zinnetjes van opstel tot opstel terugkomen.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat laat distinct-2 zien, voor elk opstel op zichzelf en voor alle 30 opstellen samen?",
        options={
            "right": "Elk opstel scoort als vroeger, en alle 30 samen scoren lager",
            "each": "Elk opstel scoort lager, en alle samen hetzelfde",
            "both": "Allebei lager",
            "neither": "Geen van beide verandert: distinct-2 telt alleen woorden, en de leerlingen kozen nog steeds zelf elk woord van het opstel, en zo ziet de maat geen eenvormigheid",
        },
        correct="right",
        why={
            "right": "Goed: elk opstel is op zichzelf even gevarieerd als vroeger, en pas als je alle 30 samen neemt, komen dezelfde paren terug, net als bij de verhalen van deze les, 1,00 per verhaal en 0,58 samen. Hoe zou je uitzoeken welke zinnetjes van de schrijfhulp kwamen?",
            "each": "Elk opstel is op zichzelf even gevarieerd als vroeger. Waar duiken de terugkerende zinnetjes op: in één opstel, of tussen opstellen?",
            "both": "De opstellen op zichzelf veranderden niet. Verlaagt eenvormigheid tussen opstellen de score van één opstel?",
            "neither": "distinct-2 over alle opstellen samen telt de paren van alle 30 tegelijk, en daar komen dezelfde zinnetjes terug. Maakt het uit wie een woord koos, als het hetzelfde woord is?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Van wie is de kunst? Auteurschap, toestemming en het inkomen van makers](/course/open/soc-makers-rights?lang=nl) keek je naar de enkele maker van de werken waarvan een model leerde. In [Lijsten en dictionaries bouwen in één regel](/course/open/py-comprehensions?lang=nl) bouwde je lijsten in één regel, zoals `pairs` en `distinct` hier doen. Hier keek je naar cultuur als geheel: homogenisering, waarbij werk met dezelfde paar modellen op elkaar gaat lijken, ook als elk werk beter wordt, en de culturen waarop een model het meest lijkt. Je `pairs` knipte een verhaal in woordparen, en liet zien dat twee paren in alle zes verhalen met het model terugkomen. Je `distinct` mat distinct-n: 1,00 voor de verhalen zonder hulp en 0,58 voor de verhalen met het model, terwijl elk verhaal op zichzelf 1,00 haalt. En je `agree` liet zien dat het model op 9 van de 10 vragen antwoordt als land A, en op 2 als land E. Hierna volgt op de route van dit domein *AI-companions en emotionele afhankelijkheid*: wat er gebeurt als mensen bij een model vriendschap en troost zoeken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_agree, result_distinct, result_pairs):
    L.wrap_up(result_pairs, result_distinct, result_agree, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
