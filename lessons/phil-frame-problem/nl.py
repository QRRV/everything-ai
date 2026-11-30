# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-frame-problem. Route: course/route/lessen/mens.yaml. Checks, de blokkenwereld en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-frame-problem", "nl")
    C = L.checks   # de blokkenwereld van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl), en een over [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grounding():
    quick_grounding = L.choice(
        "quick-grounding",
        question="Het woordenboek Chinees-Chinees van Harnad is een draaimolen: elke omschrijving leidt naar meer symbolen. Hoe kom je er volgens Harnad af?",
        options={
            "more": "Voeg omschrijvingen toe tot elk woord uitgelegd is",
            "right": "Maak een paar symbolen vast aan wat de zintuigen opvangen, en laat omschrijvingen de rest doen",
            "bigger": "Neem een groter woordenboek, met langere omschrijvingen",
            "entry": "Niets, want een woordenboek met een eigen trefwoord voor elk woord maakt vanzelf alle woorden erin vast",
        },
        correct="right",
        why={
            "right": "Volgens Harnad moeten een paar symbolen van onderaf vastzitten aan wat de zintuigen opvangen. Zitten er een paar vast, dan doen omschrijvingen de rest, zoals zebra de grounding erft van horse en stripes. In deze les krijgt een systeem dat met symbolen redeneert een tweede probleem: wat de handelingen van het systeem niet veranderen.",
            "more": "In het woordenboek van de course had elk woord al een omschrijving, en toch ging elke tocht rond. Wat doorbreekt de rondjes? Zie [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl).",
            "bigger": "Een groter woordenboek heeft meer woorden, en nog steeds alleen woorden. Waar moeten de symbolen volgens Harnad aan vastzitten? Zie [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl).",
            "entry": "In een woordenboek met een eigen trefwoord voor elk woord kan een tocht nooit stoppen: dat is juist de draaimolen. Wat voegde Harnad toe? Zie [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl).",
        },
    )
    quick_grounding
    return (quick_grounding,)


@app.cell(hide_code=True)
def quick_check_world():
    quick_world = L.choice(
        "quick-world",
        question="Een blokkenwereld in een dictionary: `world = {\"A\": \"table\", \"B\": \"table\", \"C\": \"A\"}`. Een cel voert `world[\"C\"] = \"B\"` uit. Wat geeft `world[\"A\"]` daarna?",
        options={
            "moved": "`\"B\"`: blok A is met C meeverhuisd",
            "right": "`\"table\"`: de regel verandert alleen de waarde van `C`",
            "gone": "Niets: de regel maakt een nieuwe dictionary met alleen `C`",
            "error": "Een foutmelding, want op blok A staat geen blok meer en de dictionary moet eerst bijgewerkt worden",
        },
        correct="right",
        why={
            "right": "Een nieuwe waarde voor één key verandert alleen de waarde bij deze key, en elke andere waarde blijft staan. Dus blijft `world[\"A\"]` gewoon `\"table\"`. In deze les is dat de uitweg uit het frame problem volgens McCarthy en Hayes: in een programma blijft elk feit staan dat een handeling niet verandert.",
            "moved": "De dictionary zegt per blok waar het op staat, en `world[\"C\"] = \"B\"` raakt alleen de key `\"C\"`. Verandert de waarde van A? Zie [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl).",
            "gone": "Een nieuwe waarde voor één key verandert de dictionary zelf, en de andere keys blijven. Welke keys heeft `world` nog? Zie [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl).",
            "error": "Python controleert niet wat de blokken betekenen en verandert alleen de waarde van `C`. Wat staat er bij A? Zie [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl).",
        },
    )
    quick_world
    return (quick_world,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een programma dat plannen maakt moet uitzoeken wat de eigen handelingen doen. Opschrijven wat een handeling verandert is makkelijk. Het lastige is alles wat een handeling niet verandert: een blok verven verplaatst het blok niet, een blok verplaatsen verandert de kleur niet, en een programma dat in logica redeneert moet dat te horen krijgen. In 1969 noemden John McCarthy en Patrick Hayes dit het frame problem. In deze les tel je hoeveel regels er nodig zijn om op te schrijven wat niet verandert, en schrijf je de ene regel code die het in plaats daarvan bewaart.

    **Een voorbeeld uit het dagelijks leven.** Je loopt met een kopje van de keuken naar je bureau. Je controleert niet of het kopje nog blauw is, of de keuken er nog staat, of je naam nog hetzelfde is: je gaat ervan uit dat wat de wandeling niet raakte gebleven is zoals het was. Een programma moet dit feit voor feit te horen krijgen, of één regel meekrijgen met hetzelfde resultaat.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="De blokkenwereld van de course met 3 blokken heeft 6 feiten: waar elk blok op staat, en de kleur. Er zijn 18 handelingen: een blok verven in een van 3 kleuren, of het blok op de tafel of op een ander blok zetten. Elke handeling verandert 1 feit. Hoeveel frame axioms, één per handeling en per feit dat de handeling niet verandert, heeft logica nodig?",
        options={
            "six": "6: één per feit",
            "right": "90: 18 handelingen keer de 5 feiten die elke handeling met rust laat",
            "all": "108: elke handeling met elk feit, want ook een feit dat verandert heeft een eigen frame axiom nodig",
            "eighteen": "18: één per handeling",
        },
        reveal="**90: 18 handelingen keer de 5 feiten die elke handeling met rust laat.** 18 handelingen en 6 feiten geven 108 paren, en 18 daarvan zijn effecten. Elk van de andere 90 heeft een frame axiom nodig dat zegt dat een feit hetzelfde blijft. Met 5 blokken komt de telling op 360.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het frame problem.** In 1969 beschreven John McCarthy en Patrick Hayes een programma dat in logica redeneert over situaties en handelingen. Het bewijs dat iemand een ander kan bellen lukte pas met een extra aanname: iemand met een telefoon heeft de telefoon nog steeds na het opzoeken van een nummer in het telefoonboek. McCarthy en Hayes schreven dat je met n handelingen en m fluents misschien mn van zulke voorwaarden moet opschrijven. Een fluent is een feit dat van de ene situatie op de andere kan veranderen, zoals waar een blok op staat. McCarthy en Hayes noemden deze moeilijkheid het frame problem.

        **Frame axioms.** Murray Shanahan geeft een voorbeeld in de Stanford Encyclopedia of Philosophy. Blok A is rood en staat bij het huis; verf A blauw en zet A daarna in de tuin. Logica met alleen de twee effecten concludeert dat A in de tuin staat, maar niet dat A blauw is: niets sluit uit dat het verplaatsen van A de kleur verandert. De regels die het gat dichten zeggen wat een handeling niet verandert. Zulke regels heten frame axioms. De meeste handelingen veranderen de meeste feiten niet, dus heb je volgens Shanahan bij M handelingen en N eigenschappen in het algemeen bijna MN frame axioms nodig.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De uitweg in een programma.** McCarthy en Hayes zagen een uitweg: beschrijf het effect van een handeling door te zeggen welke fluents veranderen, en neem aan dat alle andere hetzelfde blijven. In een programma krijg je dat bijna gratis: een regel als `world["C"] = "B"` uit [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl) verandert één waarde en laat de rest staan. Shanahan noemt deze standaardaanname de common sense law of inertia. In logica was deze wet lastig op te schrijven, met valkuilen zoals het Yale shooting problem van Steve Hanks en Drew McDermott (1987). Inmiddels is het frame problem in de technische vorm volgens Shanahan min of meer opgelost.

        **Het bredere frame problem.** Filosofen namen de naam mee naar een grotere vraag. Daniel Dennett vertelde over de robot R1. R1 trok de reservebatterij op een wagentje uit een kamer en merkte niet dat de bom ook op het wagentje lag. De opvolger R1D1 werkte elk gevolg van het plan uit, en had net afgeleid dat het wagentje wegtrekken de kleur van de muren niet verandert toen de bom ontplofte. Robot R2D1 verdeelde daarna de gevolgen in relevante en irrelevante, en zat buiten de kamer, druk bezig met het negeren van duizenden irrelevante gevolgen. Shanahan stelt de bredere vraag zo: hoe kunnen wij beslissen op basis van alleen wat relevant is, zonder eerst alles te overwegen wat niet relevant is? Het smalle probleem noemt Shanahan grotendeels opgelost; over het bredere praten filosofen en cognitiewetenschappers nog steeds.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **frame problem** | FREEM PROB-lum | het probleem om in een logica van handelingen vast te leggen wat er allemaal niet verandert als er een handeling plaatsvindt, zonder voor elk feit en elke handeling een apart axioma te schrijven | `C.frame_axioms(C.actions(3), C.facts(3))` |
        """),
        L.watch_out("Het frame van het frame problem is geen frame van een film, en ook niet de frames uit \"A Framework for Representing Knowledge\" van Marvin Minsky, een ander idee met een verwante naam."),
        L.watch_out("De wereld van de course is netjes: elke handeling verandert één feit, en de course zegt welk. In de echte wereld hebben handelingen bijwerkingen, zoals de bom op het wagentje van Dennett, en uitzoeken welke feiten een handeling verandert hoort bij het probleem."),
        L.watch_out("Elk feit bewaren dat een handeling niet noemt is een standaardaanname, geen wet. Het voorbeeld van Shanahan: een voorwerp in een pot verf zetten verandert ook de kleur, een uitzondering waar de standaardaanname ruimte voor moet laten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Schrijf op wat handelingen doen, en wat handelingen met rust laten:

    1. Zet de feiten van de wereld op een rij: wat van de ene situatie op de andere kan veranderen.
    2. Schrijf per handeling alleen op welke feiten de handeling verandert: de effecten.
    3. Tel de frame axioms die logica nodig zou hebben: elk paar van een handeling en een feit dat de handeling met rust laat.
    4. Kopieer in een programma elk feit dat de handeling niet verandert en zet de feiten die wel veranderen, zodat er geen frame axiom meer nodig is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.START` is de blokkenwereld van de course als dictionary van feiten: waar elk blok op staat, en de kleur. `C.actions(3)` geeft elke handeling in een wereld van 3 blokken, elk met het feit dat de handeling verandert, en `C.facts(3)` geeft de lijst feiten. Voer de cel uit.
    """)
    return


@app.cell
def example_world():
    print(C.START)
    print(C.actions(3)["move C to table"])
    print(len(C.actions(3)), len(C.facts(3)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    C staat op A, en de handeling `"move C to table"` verandert één feit, `"C on"`. 18 handelingen en 6 feiten geven 108 paren van een handeling en een feit. In oefening 1 schrijf je de stand van de wereld na een handeling; in oefening 2 tel je de frame axioms.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_apply():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Bewaar wat niet verandert

        `apply(state, changes)` geeft de stand van de wereld na een handeling. `state` bevat elk feit, en `changes` alleen de feiten die de handeling verandert, met de nieuwe waarden. `new` begint als lege dictionary. Voor elke `fact` in `state` kijkt de `if` of `fact in changes` klopt; zo ja, dan zet `new[fact] = changes[fact]` de nieuwe waarde. Aan het eind geeft `return new` de nieuwe stand. Vervang de `...` door de waarde voor een feit dat de handeling niet verandert.

        De check roept `apply({"color": "red", "place": "house"}, {"color": "blue"})` aan, wat `{"color": "blue", "place": "house"}` moet geven, en `apply({"A on": "table", "B on": "table", "C on": "A", "A color": "red"}, {"C on": "table"})`, wat `{"A on": "table", "B on": "table", "C on": "table", "A color": "red"}` moet geven. Daarna andere standen. De afbeelding toont je standen door een plan van drie handelingen in de blokkenwereld van de course.
        """),
        L.task("Houd de oude waarde van een feit dat de handeling niet verandert."),
    ])
    return


@app.cell(hide_code=True)
def exercise_apply():
    box_apply = L.code_box("apply", lines=9)
    box_apply
    return (box_apply,)


@app.cell(hide_code=True)
def check_apply(box_apply):
    result_apply = L.check("apply", box_apply.value)
    result_apply
    return (result_apply,)


@app.cell(hide_code=True)
def hints_apply():
    L.hints(
        "apply",
        [
            "`state` bevat de feiten van voor de handeling, en `fact` is de naam van één feit. Hoe zoek je de waarde van `fact` op in `state`, en welke waarde hoort in `new[fact]`?",
            "Werk het eerste geval met de hand uit: de handeling verandert `\"color\"`, en `\"place\"` staat niet in `changes`. Wat was `\"place\"` voor de handeling?",
            "`            new[fact] = ___`",
        ],
        why="`state[fact]` houdt de waarde van voor de handeling. Deze ene regel doet het werk van een frame axiom voor elk feit dat de handeling niet verandert: in het plan van de course verandert elke handeling één feit en blijven de andere vijf staan.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_frame_axioms():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Tel de frame axioms

        `frame_axioms(effects, facts)` telt de frame axioms die logica nodig zou hebben. `effects` geeft elke handeling met de feiten die de handeling verandert, zoals `C.actions` doet, en `facts` is de lijst feiten. `count` begint bij 0. Voor elke `action` in `effects` en elke `fact` in `facts` telt `count = count + 1` er een bij op, en `return count` geeft het totaal. `effects[action]` is de dictionary met veranderingen van `action`, en `in` vertelt of een feit een van de keys is. Vervang de `...` door de voorwaarde voor een frame axiom: de handeling verandert het feit niet.

        De check roept `frame_axioms({"paint": {"color": "blue"}, "move": {"place": "garden"}}, ["color", "place"])` aan, wat `2` moet geven: het paar frame axioms van Shanahan, want verven verplaatst een blok niet en verplaatsen verft het blok niet. En `frame_axioms({"paint A blue": {"A color": "blue"}, "move C to table": {"C on": "table"}, "move A to B": {"A on": "B"}}, ["A on", "C on", "A color", "C color"])`, wat `9` moet geven. Daarna andere werelden. De afbeelding toont je telling voor werelden van 1 tot 5 blokken.
        """),
        L.task("Tel een paar als de handeling het feit niet verandert."),
    ])
    return


@app.cell(hide_code=True)
def exercise_frame_axioms():
    box_frame_axioms = L.code_box("frame_axioms", lines=8)
    box_frame_axioms
    return (box_frame_axioms,)


@app.cell(hide_code=True)
def check_frame_axioms(box_frame_axioms):
    result_frame_axioms = L.check("frame_axioms", box_frame_axioms.value)
    result_frame_axioms
    return (result_frame_axioms,)


@app.cell(hide_code=True)
def hints_frame_axioms():
    L.hints(
        "frame_axioms",
        [
            "`effects[action]` bevat de feiten die `action` verandert, en `fact` is één feit uit `facts`. `in` vertelt of een key in een dictionary staat, en `not in` geeft het omgekeerde. Wat schrijf je na `if` om de paren te tellen waarin `action` het feit `fact` met rust laat?",
            "Werk het eerste geval met de hand uit: 2 handelingen en 2 feiten geven 4 paren. Welke 2 daarvan zijn effecten?",
            "`            if ___:`",
        ],
        why="`fact not in effects[action]` klopt voor de feiten die een handeling met rust laat. In de wereld van de course met 3 blokken zijn dat 90 van de 108 paren, en met 5 blokken 360 van de 400: bijna elke handeling met elk feit, zoals McCarthy en Hayes al zagen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_relevance():
    mo.md(r"""
    ### Oefening 3. Wat ertoe doet

    Je `apply` lost het smalle probleem op voor een nette wereld, waarin elke handeling zegt wat er verandert. Een robot in de echte wereld moet eerst uitzoeken wat ertoe doet.
    """)
    return


@app.cell(hide_code=True)
def choice_relevance_cell():
    choice_relevance = L.choice(
        "relevance",
        question="De robot R2D1 van Dennett zat buiten de kamer met de bom, druk bezig met het negeren van duizenden gevolgen die de robot irrelevant vond. Wat vraagt dit bredere frame problem?",
        options={
            "count": "Hoeveel frame axioms een wereld met n handelingen en m feiten nodig heeft",
            "right": "Hoe een systeem vindt wat ertoe doet bij een handeling, zonder alles na te gaan wat er niet toe doet",
            "battery": "Of de batterij van de robot lang genoeg meegaat om het plan af te maken",
            "list": "Niets nieuws, want een lijst van wat elke handeling verandert vertelt een robot al welke gevolgen er allemaal toe doen",
        },
        correct="right",
        why={
            "right": "Dat is het bredere frame problem van de filosofen. Jerry Fodor vroeg hoe het programma van een robot beslist welke overtuigingen na een handeling opnieuw bekeken moeten worden, en Shanahan vraagt hoe wij beslissen op basis van wat relevant is zonder alles te overwegen wat niet relevant is. Een lijst effecten beantwoordt deze vraag alleen in een wereld waar iemand de lijst al geschreven heeft.",
            "count": "Dat is het smalle probleem uit oefening 2, en in een programma lost de standaardaanname het op: wat een handeling niet verandert blijft staan. Waar ging R2D1 mis?",
            "battery": "R2D1 had tijd en stroom genoeg; de bom ontplofte terwijl de robot gevolgen aan het sorteren was. Wat lukte niet snel genoeg?",
            "list": "Het wagentje van R1 droeg naast de batterij ook de bom, een bijwerking die niemand had opgeschreven. Wie schrijft de lijst effecten voor een wereld die niet netjes is?",
        },
    )
    choice_relevance
    return (choice_relevance,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl) hadden symbolen iets buiten de symbolen nodig om iets te betekenen; hier heeft een systeem van symbolen regels nodig voor alles wat een handeling niet verandert. In [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl) was de blokkenwereld klein genoeg om met regels te werken; de frame axioms die je telde laten zien hoe snel de regels groeien als de wereld groeit. In *Wat computers niet kunnen: Dreyfus en embodied cognition* lees je over een filosoof die betoogde dat de expertise van mensen helemaal niet bestaat uit regels volgen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_relevance, result_apply, result_frame_axioms):
    L.wrap_up(result_apply, result_frame_axioms, choice_relevance)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
