# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-language-debates. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-language-debates", "nl")
    C = L.checks   # the made-up words a day of a child, heard and orders, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Taal in het brein: Broca, Wernicke en het taalnetwerk](/course/open/cog-language-in-the-brain?lang=nl), en één over [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_double():
    quick_double = L.choice(
        "quick-double",
        question="In een verzonnen groep is bij patiënt A het spreken aangetast en het begrijpen intact, en bij patiënt B het begrijpen aangetast en het spreken intact. Wat laten A en B samen zien?",
        options={
            "harder": "Dat spreken de moeilijkere taak is",
            "right": "Een dubbele dissociatie van spreken en begrijpen",
            "one": "Een enkele dissociatie, omdat elke patiënt één vermogen aangetast heeft",
            "where": "Precies waar in het brein spreken en begrijpen elk zitten, tot op het gebied",
        },
        correct="right",
        why={
            "right": "Goed: elke patiënt apart is een enkele dissociatie, en de twee hebben de omgekeerde patronen, dus kan \"spreken is moeilijker\" niet allebei verklaren. In deze les gaat het om een vraag over taal waar patiënten geen antwoord op geven: hoeveel van taal met de genen meekomt.",
            "harder": "Dan zou bij B het spreken ook aangetast zijn, en B spreekt goed. Wat laten de twee omgekeerde patronen samen zien? Zie [Taal in het brein: Broca, Wernicke en het taalnetwerk](/course/open/cog-language-in-the-brain?lang=nl).",
            "one": "Elke patiënt apart is een enkele dissociatie, terwijl A en B de omgekeerde patronen hebben. Wat vormen A en B samen? Zie [Taal in het brein: Broca, Wernicke en het taalnetwerk](/course/open/cog-language-in-the-brain?lang=nl).",
            "where": "Een dubbele dissociatie laat zien dat twee vermogens niet op precies dezelfde delen van het brein steunen, niet waar elk vermogen zit. Wat laten A en B zien? Zie [Taal in het brein: Broca, Wernicke en het taalnetwerk](/course/open/cog-language-in-the-brain?lang=nl).",
        },
    )
    quick_double
    return (quick_double,)


@app.cell(hide_code=True)
def quick_check_factor():
    quick_factor = L.choice(
        "quick-factor",
        question="Op een logaritmische schaal liggen de streepjes 1, 10, 100 en 1.000 op gelijke afstanden. Een staaf eindigt drie stappen verder dan een andere. Hoeveel keer zo groot is de hoeveelheid bij de langere staaf?",
        options={
            "three": "3 keer, één per stap",
            "thirty": "30 keer, tien per stap",
            "right": "1.000 keer: een factor 10 per stap",
            "start": "Dat hangt af van waar de staven beginnen; de stappen alleen zeggen dat niet",
        },
        correct="right",
        why={
            "right": "Goed: elke stap is een factor 10, dus zijn drie stappen 10 × 10 × 10 = 1.000. In deze les tel je zulke stappen tussen wat een kind aan woorden hoort en wat een language model aan tokens leest.",
            "three": "Op een logaritmische schaal telt een stap niet 1 op; een stap vermenigvuldigt. Met hoeveel? Zie [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).",
            "thirty": "Tien per stap zou de factoren optellen; op een logaritmische schaal worden de factoren vermenigvuldigd. Wat is 10 × 10 × 10? Zie [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).",
            "start": "Op een logaritmische schaal zijn gelijke stappen gelijke factoren, waar de stappen ook beginnen. Wat is de factor bij drie stappen? Zie [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).",
        },
    )
    quick_factor
    return (quick_factor,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een kind leert in een paar jaar een taal, zonder lessen, uit wat de mensen om het kind heen zeggen. Hoe kan dat? Noam Chomsky betoogde dat een kind veel te weinig hoort om er grammatica uit te leren, dus moet een deel van de grammatica aangeboren zijn. Anderen denken dat een kind veel meer uit het gehoorde haalt dan dat argument aanneemt. Language models geven het debat een nieuwe wending: een language model leert grammatica uit tekst alleen, maar uit veel meer tekst dan een kind ooit hoort. En een tweede oude vraag gaat de andere kant op: vormt de taal die je spreekt hoe je denkt? In deze les leer je universele grammatica, de armoede van de stimulus, de kritieke periode en taalkundige relativiteit kennen. Met Python tel je op hoeveel woorden een kind in tien jaar hoort, en tel je de stappen van 10 tussen dat aantal en wat een language model leest.

    **Een voorbeeld uit het dagelijks leven.** Een peuter zegt "ik loopte" of "ik heb geslaapt". Niemand zei zulke woorden tegen het kind: het kind maakte een regel voor de verleden tijd en paste de regel te breed toe. Kinderen doen het gehoorde niet alleen na; kinderen bouwen regels.
    """)
    return


@app.cell(hide_code=True)
def predict_gap():
    guess_gap = L.guess(
        "gap",
        question="Een kind hoort 2 tot 7 miljoen woorden per jaar. Qwen3, de familie van Qwen3-0.6B, het chatmodel van de course, las ongeveer 36 biljoen tokens. Hoeveel keer zoveel is dat als wat een kind in tien jaar hoort? Antwoord voordat je verder leest.",
        options={
            "ten": "Ongeveer 10 keer zoveel",
            "thousand": "Ongeveer 1.000 keer zoveel",
            "right": "Honderdduizenden keren zoveel, of meer",
            "less": "Minder: een kind hoort meer woorden, want een kind luistert de hele dag, elke dag",
        },
        reveal="**Honderdduizenden keren zoveel, of meer.** Tien jaar met 2 tot 7 miljoen woorden per jaar is 20 tot 70 miljoen woorden. 36 biljoen gedeeld door 70 miljoen is ongeveer 514.000; gedeeld door 20 miljoen is het 1,8 miljoen. Michael Frank (2023) telt een verschil van tot vijf ordes van grootte tussen wat language models en kinderen aan taal binnenkrijgen, met GPT-3 als een van de modellen; Qwen3 las meer dan 70 keer zoveel als GPT-3.",
    )
    guess_gap
    return (guess_gap,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Universele grammatica.** Volgens de Engelstalige Wikipedia is universele grammatica de theorie van het aangeboren, biologische deel van het taalvermogen, meestal toegeschreven aan Noam Chomsky. De genen zouden een kind geen Nederlands of Engels geven, wel een kader waar elke menselijke taal in past; het gehoorde vult in welke taal het wordt. De theorie is volgens Wikipedia nog altijd een onderwerp van debat onder taalkundigen.

        **De armoede van de stimulus.** Chomsky gebruikte de term in 1980, in een boek over regels en representaties. De **armoede van de stimulus** is de bewering dat de taal rond een kind niet rijk genoeg is om elk onderdeel van de taal te leren zonder ingebouwde hulp. Een klassiek voorbeeld gaat over ja-neevragen in het Engels. Neem "The man who is tall is happy." (het voorbeeld van deze les). De regel "zet de eerste *is* vooraan" kijkt naar de volgorde van de woorden en geeft "Is the man who tall is happy?", en dat is fout. Een regel op structuur ziet eerst *the man who is tall* als één deel en zet de *is* na dat deel vooraan: "Is the man who is tall happy?". Volgens het argument maken kinderen alleen fouten die passen bij regels op hiërarchische structuur, terwijl de voorbeelden in wat kinderen horen ook uit een eenvoudigere regel op lineaire volgorde kunnen komen. Daaruit besluit het argument dat kinderen geboren worden met de kennis dat grammaticale regels hiërarchische structuur gebruiken, al moeten kinderen zelf uitzoeken welke regels het zijn. Het bewijs is omstreden: Geoffrey Pullum en anderen trokken de empirische basis van zulke argumenten in twijfel, en volgens Wikipedia leren sommige recurrent neural networks hiërarchische structuur zonder een ingebouwde beperking.

        **Een kritieke periode.** Volgens de hypothese van de kritieke periode haal je het niveau van een moedertaalspreker alleen als je jong genoeg met een taal begint. Wilder Penfield en Lamar Roberts stelden de hypothese in 1959 voor, en Eric Lenneberg maakte de hypothese in 1967 bekend met het boek Biological Foundations of Language: wie tot de puberteit geen taal leert, leert volgens Lenneberg nooit meer een taal op een normale, functionele manier. En volwassenen met een tweede taal houden bijna altijd een accent dat je meteen hoort. In 2018 maten Joshua Hartshorne, Josh Tenenbaum en Steven Pinker de periode voor grammatica met een online quiz van 10 minuten, "Which English?", ingevuld door 669.498 mensen: het vermogen om grammatica te leren blijft sterk tot 17 of 18 jaar, en daalt dan. Voor de grammatica van een moedertaalspreker moet je volgens Hartshorne rond je tiende beginnen. Niemand weet waarom de periode eindigt: misschien door een biologische verandering, misschien door iets sociaals of cultureels. Een klok in het brein zou passen bij een programma voor taal in de genen; een verandering in hoe volwassenen leven en leren heeft zo'n programma niet nodig.

        **Wat language models toevoegen.** Een language model leert uit tekst alleen, zonder ingebouwde grammatica. BLiMP, een benchmark van Alex Warstadt en collega's (2020), test of het model toch grammatica leert: 67 datasets met elk 1.000 minimale paren, zoals "The cats annoy Tim." en "The cats annoys Tim.". Een model scoort een paar als het de correcte zin een grotere kans geeft. GPT-2 scoort volgens de makers 8 punten onder mensen: een model zonder universele grammatica leert veel van de Engelse grammatica. Dat beslecht het debat niet, want het model las veel meer. Volgens de BabyLM-challenge hoort een kind 2 tot 7 miljoen woorden per jaar, naar een schatting van Gilkerson en collega's (2017). GPT-3 las 500 miljard tokens, en Qwen3 ongeveer 36 biljoen. Datasets voor training worden meestal in tokens gemeten, en tokens tellen naast woorden ook leestekens mee, dus zijn tokens en woorden alleen ruwweg te vergelijken, in ordes van grootte:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De staaf van het kind is vaag tot 20 miljoen en duidelijk van 20 tot 70 miljoen: 2 tot 7 miljoen woorden per jaar, tien jaar lang. Elke rasterlijn is een stap van 10. Michael Frank (2023) telt een verschil van tot vijf ordes van grootte tussen wat language models en kinderen aan taal binnenkrijgen. Zo'n model laat zien dat grammatica uit tekst te leren is. Het laat niet zien of grammatica te leren is uit de woorden van een kind. De BabyLM-challenge vraagt modellen dus om te leren van ongeveer 100 miljoen woorden, of van 10 miljoen.

        **Taalkundige relativiteit.** De tweede vraag gaat de andere kant op: niet waar taal vandaan komt, maar wat taal met het denken doet. Volgens Wikipedia stelt taalkundige relativiteit dat taal het wereldbeeld of het denken beïnvloedt. De andere naam van het idee is de Sapir–Whorf-hypothese, naar Edward Sapir en Benjamin Lee Whorf. De sterke vorm heet *taaldeterminisme*: je taal bepaalt wat je kunt denken; taalkundigen aanvaarden de sterke vorm niet meer. Voor een zwakkere vorm is er positief bewijs uit onderzoek. Een voorbeeld: anders dan het Engels maakt het Russisch een verplicht onderscheid tussen lichtere blauwtinten (goluboy) en donkerdere (siniy). Jonathan Winawer en collega's (2007) lieten 26 Russischtalige en 24 Engelstalige proefpersonen drie blauwe vierkantjes zien, en vroegen zo snel mogelijk welk van de onderste twee gelijk was aan het bovenste. Russischtalige proefpersonen waren sneller als de twee blauwtinten verschillende Russische namen hadden; bij Engelstalige proefpersonen trad zo'n voordeel in geen enkele versie van de taak op. Het voordeel verdween als de Russischtalige proefpersonen ondertussen acht cijfers onthielden, en bleef bij het onthouden van een patroon in een rooster van 4 bij 4: een taak met woorden nam het voordeel weg, een ruimtelijke taak niet. Beide groepen onderscheidden de blauwtinten; de namen maakten de Russischtalige proefpersonen sneller, zolang de woorden vrij te gebruiken waren.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **universele grammatica** | uu-nie-ver-SEE-le gram-MAA-tie-kaa | de theorie dat een deel van het vermogen tot grammatica aangeboren is en bij alle mensen gelijk, zodat een kind alleen hoeft te leren wat tussen talen verschilt | — |
        | **armoede van de stimulus** | AR-moe-de van de STIE-mulus | het argument dat de taal rond een kind te weinig en te arm is om de grammatica uit te leren, zodat een deel van de grammatica aangeboren moet zijn | — |
        | **taalkundige relativiteit** | taal-KUN-di-ge ree-laa-tie-vie-TEIT | het idee dat de taal die je spreekt invloed heeft op hoe je denkt en waarneemt; in de sterke vorm, dat de taal dat bepaalt | — |
        """),
        L.watch_out("Leert een language model grammatica uit tekst alleen, dan weet je dat veel grammatica uit tekst te leren is. Je weet dan niet hoe een kind grammatica leert: het model las honderdduizenden keren zoveel als een kind hoort."),
        L.watch_out("De zwakke vorm van taalkundige relativiteit zegt dat een taal sommige taken sneller of trager maakt. De zwakke vorm zegt niet dat je niet kunt denken waar je taal geen woord voor heeft: de Engelstalige proefpersonen onderscheidden de twee blauwtinten ook."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te vergelijken hoeveel woorden een kind hoort en hoeveel een language model leest:

    1. Vermenigvuldig voor elk jaar de woorden per dag met 365: de woorden van dat jaar.
    2. Tel de jaren op: het aantal gehoorde woorden tot dan.
    3. Deel wat het model las door wat het kind hoorde: hoeveel keer zoveel.
    4. Neem van de factor de log met grondtal 10: het aantal stappen van 10 tussen de twee op een logaritmische schaal, de ordes van grootte.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1, 3 en 4 voor één jaar met 10.000 woorden per dag, tegenover de 500 miljard tokens van GPT-3. In Python mag je `500_000_000_000` schrijven voor 500 miljard: de lage streepjes maken het getal alleen makkelijker leesbaar. `math.log10` geeft de log met grondtal 10 van één getal, net als `np.log10`. Voer de cel uit.
    """)
    return


@app.cell
def example_year():
    import math

    year = 365 * 10000
    gpt3 = 500_000_000_000
    print(year)
    print(gpt3 / year)
    print(math.log10(gpt3 / year))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Eén jaar met 10.000 woorden per dag is `3650000` woorden. GPT-3 las ongeveer 137.000 keer zoveel, en dat is `5.13...` stappen van 10. In Oefening 1 tel je de jaren op van een kind dat elk jaar een ander aantal woorden per dag hoort; in Oefening 2 schrijf je het tellen van de stappen van 10 als functie.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_heard():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tien jaar woorden

        `heard(per_day)` krijgt een lijst met het aantal woorden per dag dat een kind hoort, één getal voor elk levensjaar, zoals de verzonnen `PER_DAY`: 5.000 woorden per dag in het eerste jaar, 8.000 in het tweede, tot 16.000 in het tiende. De functie geeft terug hoeveel woorden het kind in alle jaren samen hoort. `total` begint bij 0, en de loop `for words in per_day` gaat de jaren één voor één langs: `words` is het aantal woorden per dag in dat jaar. Vervang de `...` door het aantal woorden dat het kind in dat jaar hoort.

        De check roept `heard(STEADY)` aan, tien jaar met 10.000 woorden per dag, en dat moet `36500000` geven. Daarna `heard([20000, 20000])` en `heard([7000])`, en daarna `heard(PER_DAY)` en andere lijsten, waaronder een lege lijst.
        """),
        L.task("Schrijf de woorden van één jaar op, en laat de loop de jaren optellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_heard():
    box_heard = L.code_box("heard", lines=6)
    box_heard
    return (box_heard,)


@app.cell(hide_code=True)
def check_heard(box_heard):
    result_heard = L.check("heard", box_heard.value)
    result_heard
    return (result_heard,)


@app.cell(hide_code=True)
def hints_heard():
    L.hints(
        "heard",
        [
            "`words` is het aantal woorden dat het kind op één dag van dit jaar hoort, en `total` moet groeien met de woorden van het hele jaar. Een jaar heeft 365 dagen, en `*` vermenigvuldigt.",
            "Controleer met de hand met `heard([7000])`: één jaar met 7.000 woorden per dag. Wat moet `total` na de loop zijn? De check verwacht `2555000`.",
            "`        total = total + ___`",
        ],
        why="`365 * words` is het aantal woorden van één jaar: 365 dagen met elk `words` woorden. De loop telt de jaren op.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_orders():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Stappen van 10

        `orders(child, model)` krijgt hoeveel woorden een kind hoorde en hoeveel woorden of tokens een model las, en geeft terug hoeveel ordes van grootte daartussen liggen: het aantal stappen van 10 op een logaritmische schaal. `ratio` is hoeveel keer zoveel het model las. Vervang de `...` door de log met grondtal 10 van `ratio`; `import math` geeft je `math.log10`.

        De check roept `orders(1000000, 1000000000)` aan, en dat moet `3.0` geven: duizend keer zoveel is drie stappen van 10. Daarna `orders(10, 1000000)`, dat `5.0` moet geven, en `orders(100, 100)`, dat `0.0` moet geven. Daarna `orders(CHILD, QWEN3)` en andere hoeveelheden: `CHILD` is de 45.260.000 woorden van `PER_DAY`, `QWEN3` de 36 biljoen tokens van Qwen3, `GPT3` de 500 miljard van GPT-3 en `BABYLM` de 100 miljoen woorden van de BabyLM-dataset.
        """),
        L.task("Schrijf het aantal stappen van 10 tussen het kind en het model."),
    ])
    return


@app.cell(hide_code=True)
def exercise_orders():
    box_orders = L.code_box("orders", lines=7)
    box_orders
    return (box_orders,)


@app.cell(hide_code=True)
def check_orders(box_orders):
    result_orders = L.check("orders", box_orders.value)
    result_orders
    return (result_orders,)


@app.cell(hide_code=True)
def hints_orders():
    L.hints(
        "orders",
        [
            "`ratio` is hoeveel keer zoveel het model las, en `math.log10` geeft hoeveel stappen van 10 een getal vormen: 3 voor 1.000. `math` wordt bovenaan het vak geïmporteerd.",
            "Controleer met de hand met `orders(1000000, 1000000000)`: `ratio` is 1.000, drie stappen van 10. Welke aanroep op `ratio` geeft `3.0`?",
            "`    return ___`",
        ],
        why="`math.log10(ratio)` telt de stappen van 10 in `ratio`: de ordes van grootte tussen het kind en het model.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_relativity():
    mo.md(r"""
    ### Oefening 3. Wat laten de blauwtinten zien?

    Gebruik wat Winawer en collega's vonden.
    """)
    return


@app.cell(hide_code=True)
def choice_relativity_cell():
    choice_relativity = L.choice(
        "relativity",
        question="Winawer en collega's (2007) vonden dat Russischtalige proefpersonen een licht en een donker blauw sneller onderscheidden als de twee verschillende namen hadden, goluboy en siniy; een taak met woorden nam dat voordeel weg, en Engelstalige proefpersonen hadden zo'n voordeel niet. Welke vorm van taalkundige relativiteit steunt dit?",
        options={
            "strong": "De sterke vorm: zonder de twee namen zien mensen de twee blauwtinten niet als verschillend",
            "right": "Een zwakke vorm: namen voor kleuren versnellen het onderscheiden, zolang de woorden in gebruik zijn",
            "eyes": "Geen van beide: Russischtaligen hebben gewoon scherpere ogen voor blauw",
            "grammar": "Universele grammatica: alle talen verdelen de kleuren op dezelfde manier, dus is het effect overal hetzelfde",
        },
        correct="right",
        why={
            "right": "Goed: de namen gaven Russischtalige proefpersonen een voordeel, en een taak met woorden nam het voordeel weg; Engelstalige proefpersonen onderscheidden de blauwtinten ook, zonder het voordeel. Taal beïnvloedt hier het denken zonder het denken te begrenzen. Kan een language model, dat alleen van woorden leert, helpen om zulke ideeën te toetsen?",
            "strong": "Engelstalige proefpersonen, met één woord voor beide blauwtinten, deden dezelfde taak; alleen waren Engelstaligen niet sneller over de grens. Wat blijft er dan over van de sterke vorm?",
            "eyes": "Scherpere ogen zouden niet afhangen van een taak met woorden: met cijfers in het hoofd verdween het voordeel, met een rooster in het hoofd bleef het. Waar hangt het voordeel van af?",
            "grammar": "Russisch en Engels verdelen de blauwtinten verschillend: het Russisch heeft twee namen waar het Engels er één heeft. Welke vorm van taalkundige relativiteit past bij een verschil tussen de twee groepen?",
        },
    )
    choice_relativity
    return (choice_relativity,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Taal in het brein: Broca, Wernicke en het taalnetwerk](/course/open/cog-language-in-the-brain?lang=nl) zag je waar taal in het brein werkt; hier vroeg je waar taal vandaan komt, en wat taal met het denken doet. Met [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl) past het verschil tussen een kind en een language model in één afbeelding: bijna zes stappen van 10. In *Zintuigen, en het combineren daarvan* laat je taal achter je voor de zintuigen: hoe het brein zien, horen en voelen combineert.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_relativity, result_heard, result_orders):
    L.wrap_up(result_heard, result_orders, choice_relativity)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
