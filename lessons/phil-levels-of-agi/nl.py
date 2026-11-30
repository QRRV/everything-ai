# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-levels-of-agi. Route: course/route/lessen/mens.yaml. Checks, the levels, the six systems and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-levels-of-agi", "nl")
    C = L.checks   # the levels, the six systems, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_narrow():
    quick_narrow = L.choice(
        "quick-narrow",
        question="Wat maakt een AI-systeem tot smalle AI?",
        options={
            "weak": "Het doet de ene taak slecht",
            "right": "Het is goed in één taak of een beperkt aantal, en kan niet zomaar andere taken aan",
            "small": "Het is een klein programma",
            "data": "Het leerde van een smal stuk data, zoals alleen Engelse teksten, en weet zo minder dan een algemeen systeem",
        },
        correct="right",
        why={
            "right": "Goed: smal gaat over hoeveel soorten taken een systeem kan, niet over hoe goed het één taak doet. In deze les zie je een kader dat beide vragen apart stelt: hoe goed, en bij hoeveel taken.",
            "weak": "Een smal schaakprogramma verslaat elke mens met schaken. Waar gaat smal over, zo niet over hoe goed? Zie [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl).",
            "small": "Over grootte gaat het woord niet. Wat zegt smal over de taken van een systeem? Zie [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl).",
            "data": "Data kan breed of smal zijn, en daar gaat het woord niet over. Wat zegt smal over de taken van een systeem? Zie [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl).",
        },
    )
    quick_narrow
    return (quick_narrow,)


@app.cell(hide_code=True)
def quick_check_employ():
    quick_employ = L.choice(
        "quick-employ",
        question="Wat stelde Nils Nilsson voor in plaats van de Turingtest?",
        options={
            "coffee": "Koffie zetten in een vreemd huis",
            "right": "Een banentest: kunnen machines de banen van mensen doen?",
            "chess": "Een partij schaak tegen een wereldkampioen",
            "talk": "Een langer gesprek op schrift, van een uur of meer, met meerdere beoordelaars in plaats van één beoordelaar",
        },
        correct="right",
        why={
            "right": "Goed: Nilsson wilde vooruitgang meten aan het deel van de banen dat machines kunnen doen. In deze les komt een deel terug: bij hoeveel taken haalt een systeem een niveau?",
            "coffee": "De koffietest ging terug op een opmerking van Steve Wozniak, en heette later een speciaal geval van de test van Nilsson. Wat stelde Nilsson voor? Zie [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl).",
            "chess": "Schaken laat zien hoe goed één smal programma is, niet hoe algemeen een systeem is. Wat stelde Nilsson voor? Zie [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl).",
            "talk": "Dat blijft een gesprek, net als het spel van Turing. Wat stelde Nilsson in de plaats voor? Zie [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl).",
        },
    )
    quick_employ
    return (quick_employ,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Jouw `kind` trok één grens tussen smal en algemeen, en de chatbot zat er vlak naast. Eén grens verbergt twee vragen. Hoe goed doet een systeem een taak, vergeleken met mensen? En bij hoeveel taken doet het dat zo goed? Een chatbot kan een kort opstel schrijven als een vakkundig mens, en toch fout rekenen bij sommen van de basisschool. In 2023 stelden Meredith Ringel Morris en zeven collega's bij Google DeepMind Levels of AGI voor: een rooster met prestatie als rijen en algemeenheid als kolommen. In deze les zie je het rooster, de niveaus en de zes principes erachter, en schrijf je twee functies: de eerste zet een percentiel om in een niveau, de tweede meet bij welk deel van de taken een systeem een niveau haalt.

    **Een voorbeeld uit het dagelijks leven.** Een rapport heeft een cijfer voor elk vak. De ene leerling heeft een 10 voor wiskunde en onvoldoendes voor de rest; de andere heeft overal een 7. Wie is de betere leerling? Hier lopen twee vragen door elkaar: hoe hoog de cijfers zijn, en bij hoeveel vakken. Een rapport houdt de twee uit elkaar, en het rooster ook.
    """)
    return


@app.cell(hide_code=True)
def predict_chatbots():
    guess_chatbots = L.guess(
        "chatbots",
        question="In 2023 plaatsten Morris en anderen chatbots zoals ChatGPT, Bard en Llama 2 in het rooster. In welke cel?",
        options={
            "narrow": "Superhuman Narrow AI: beter dan alle mensen in schrijven",
            "right": "Emerging AGI: algemeen, op een eenvoudig niveau",
            "competent": "Competent AGI: zo goed als een vakkundig mens bij de meeste taken",
            "none": "Niveau 0, geen AI, naast software voor rekenmachines: een chatbot voorspelt alleen het volgende woord, en telt zo niet mee als AI",
        },
        reveal="**Emerging AGI.** De tabel zet ChatGPT, Bard, Llama 2 en, in de latere versie, Gemini in de cel Emerging AGI: een breed scala aan taken, op het niveau van een ongeoefend mens of iets beter. Volgens de auteurs halen zulke modellen het niveau Competent bij sommige taken, zoals korte opstellen schrijven en eenvoudig programmeren, en blijven de modellen bij de meeste taken op Emerging, zoals bij rekenen en bij taken waar feiten moeten kloppen. Geen enkel systeem kwam op Competent AGI of hoger: de cellen daar waren nog niet bereikt.",
    )
    guess_chatbots
    return (guess_chatbots,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee vragen.** Morris en anderen splitsen de vraag naar AGI in tweeën. Prestatie gaat volgens de auteurs over de diepte van wat een AI-systeem kan: hoe het zich bij een taak verhoudt tot mensen. Algemeenheid gaat over de breedte: de reeks taken waarbij een systeem een gekozen niveau haalt. Diepte meet je per taak; breedte tel je over veel taken.

        **Vijf niveaus en een nul.** Prestatie heeft zes niveaus. Op niveau 0 staat geen AI, zoals software voor rekenmachines. Niveau 1 heet Emerging: gelijk aan of iets beter dan een ongeoefend mens. Niveau 2 heet Competent: minstens het 50e percentiel van vakkundige volwassenen, ofwel beter dan de helft van de mensen met vaardigheid in de taak. Niveau 3 heet Expert, vanaf het 90e percentiel; niveau 4 heet Virtuoso, vanaf het 99e; niveau 5 heet Superhuman en doet het beter dan alle mensen. Een versie van de paper uit 2025 noemt niveau 4 Exceptional in plaats van Virtuoso.

        **Het rooster.** Elk niveau komt in twee soorten: smal, voor een duidelijk afgebakende taak of reeks taken, en algemeen, voor een breed scala aan niet-fysieke taken, met metacognitieve taken zoals nieuwe vaardigheden leren. Zo ontstaat een rooster van twaalf cellen. De paper vult de smalle kolom met voorbeelden, van SHRDLU bij Emerging tot Deep Blue en AlphaGo bij Virtuoso en AlphaFold, AlphaZero en Stockfish bij Superhuman. In de algemene kolom zet de paper de chatbots van 2023 bij Emerging AGI, en elke cel daarboven is nog niet bereikt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Competent AGI.** Volgens de auteurs past het niveau Competent AGI het best bij veel eerdere opvattingen over AGI. Zo'n systeem moet bij de meeste denktaken minstens het 50e percentiel van vakkundige volwassenen halen, en mag bij een deel van de taken Expert, Virtuoso of zelfs Superhuman zijn. Een algemeen systeem mag ongelijk zijn: het gaat om het niveau bij de meeste taken.

        **Zes principes.** Het rooster rust op zes principes, elk een korte opdracht: kijk naar wat een systeem kan, niet naar hoe het werkt; kijk naar algemeenheid en prestatie; kijk naar denktaken en metacognitieve taken, niet naar fysieke taken; kijk naar wat een systeem zou kunnen, niet naar wat er al in gebruik is; kijk naar ecologische validiteit; en kijk naar de weg naar AGI, niet naar één eindpunt. Bij het eerste principe schrijven de auteurs dat de meeste definities gaan over wat een AGI kan bereiken, niet over het mechanisme erachter. Het derde laat robots buiten de eis: fysieke taken maken een systeem algemener, maar zijn volgens de auteurs geen voorwaarde voor AGI. Ecologische validiteit betekent testen op taken die mensen echt waardevol vinden, en het laatste principe vraagt om niveaus onderweg in plaats van één finish.

        **Autonomie is een andere vraag.** Een tweede tabel scheidt wat een systeem kan van hoeveel het zelf doet, in zes niveaus van autonomie: geen AI, AI als gereedschap, AI als adviseur, AI als medewerker, AI als expert en AI als agent. Veel kunnen betekent niet zelf moeten handelen: mensen kiezen hoe een systeem gebruikt wordt, en elke stap naar meer autonomie brengt eigen risico's mee.

        **Zoals niveaus voor auto's.** De auteurs vergelijken het idee met de zes niveaus van automatisch rijden voor zelfrijdende auto's. Zo'n schaal maakte volgens de auteurs heldere gesprekken over beleid en vooruitgang mogelijk. Met een gedeelde schaal kun je zeggen waar een systeem staat, zonder te twisten over één woord.

        **Twijfels.** De plaatsingen zijn grof, en de auteurs zeggen dat zelf: de indeling van de voorbeelden in cellen is bij benadering. Een plaatsing zonder twijfel vraagt een vaste benchmark van taken, en niemand is het eens over zo'n benchmark. Welke taken, welke vakkundige volwassenen, en hoeveel taken tellen als de meeste: elke keuze verschuift een systeem in het rooster.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **Levels of AGI** | LE-vels-ov-ee-dzjie-AAI | een raamwerk van Google DeepMind (2023) dat AI-systemen indeelt naar prestatie, van opkomend tot bovenmenselijk, en naar algemeenheid, van smal tot algemeen, ongeveer zoals de niveaus van automatisch rijden bij zelfrijdende auto's | `level`, `breadth` |
        | **prestatie** | pre-STAA-sie | in Levels of AGI: hoe goed een systeem een taak doet vergeleken met mensen, als niveau van Emerging tot Superhuman | `level` |
        | **algemeenheid** | al-ge-MEEN-heid | in Levels of AGI: de reeks taken waarbij een systeem een gekozen niveau haalt, van smal tot algemeen | `breadth` |
        | **percentiel** | per-sen-TIEL | het deel van een groep dat het slechter doet: op het 90e percentiel doe je het beter dan 90 procent van de groep | `percentile` |
        | **niveau van autonomie** | nie-VOO van au-too-no-MIE | hoeveel een systeem zelf doet, van gereedschap in handen van een mens tot een agent die helemaal zelf handelt | — |
        | **ecologische validiteit** | ee-ko-LOO-gie-se va-li-die-TEIT | testen op taken die mensen in het echte leven belangrijk vinden, niet alleen op taken met een makkelijke score | — |
        """),
        L.watch_out("De percentielen van de course zijn verzonnen om het idee te laten zien: de paper geeft geen getallen voor systemen, alleen cellen, en noemt de eigen plaatsingen bij benadering. De course gebruikt ook één schaal voor elk niveau, het percentiel van vakkundige volwassenen, terwijl de paper Emerging vergelijkt met ongeoefende mensen en Superhuman met alle mensen."),
        L.watch_out("Een hoger niveau van prestatie beslist niet over het niveau van autonomie. Mensen kiezen hoeveel een systeem zelf mag doen, en elke keuze heeft eigen risico's."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo plaats je een systeem in het rooster:

    1. Kies een breed scala aan niet-fysieke taken die mensen waardevol vinden, met nieuwe vaardigheden leren erbij.
    2. Meet bij elke taak welk percentiel van vakkundige volwassenen het systeem haalt.
    3. Zet elk percentiel om in een niveau: Emerging, Competent, Expert, Virtuoso of Superhuman.
    4. Tel bij elk niveau het deel van de taken op dat niveau of hoger.
    5. Het systeem is algemeen op het hoogste niveau dat het bij de meeste taken haalt; haalt het bij de meeste taken geen niveau, dan is het smal, op het niveau van de beste taak.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.BARS` is de dictionary met de niveaus van de course: elke key is een niveau, en de waarde bij de key is het kleinste percentiel van vakkundige volwassenen dat het niveau haalt. Emerging begint bij `1`, voor een systeem dat de taak al enigszins kan. De `for` gaat langs elke `name`, en print het niveau en de grens. Voer de cel uit.
    """)
    return


@app.cell
def example_bars():
    for name in C.BARS:
        print(name, C.BARS[name])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De grenzen klimmen van `1` naar `100`, en de laatste drie liggen dicht bij elkaar: op het 90e percentiel doet 10 procent van de vakkundige volwassenen het nog beter; op het 99e 1 procent; op het 100e niemand. In Oefening 1 zet jouw `level` een percentiel om in het hoogste niveau dat het haalt; in Oefening 2 meet jouw `breadth` bij welk deel van de taken een systeem een grens haalt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_level():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van percentiel naar niveau

        `level(percentile, bars)` geeft de naam van het hoogste niveau dat `percentile` haalt. `bars` is een dictionary zoals `C.BARS`, van het onderste niveau naar het hoogste: elke key is een niveau, en de waarde bij de key is de grens. `best` begint als `"none"`, voor een percentiel onder elke grens. De `for` gaat langs elke `name` in `bars`, en `best = name` onthoudt een niveau; de niveaus gaan van onder naar boven, en zo is het laatst onthouden niveau het hoogste. `return best` geeft het terug. Vervang de `...` door de voorwaarde: `percentile` is minstens de grens van deze `name`.

        De check roept `level(95, BARS)` aan, wat `"Expert"` moet geven, en `level(50, BARS)`, wat `"Competent"` moet geven. `BARS` is `C.BARS`. Daarna andere percentielen, waaronder `0`, `89.5` en `100`, en andere dictionary's met grenzen. De afbeelding laat acht percentielen zien met wat jouw `level` geeft.
        """),
        L.task("Onthoud elk niveau waarvan het percentiel de grens haalt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_level():
    box_level = L.code_box("level", lines=7)
    box_level
    return (box_level,)


@app.cell(hide_code=True)
def check_level(box_level):
    result_level = L.check("level", box_level.value)
    result_level
    return (result_level,)


@app.cell(hide_code=True)
def hints_level():
    L.hints(
        "level",
        [
            "`bars[name]` is de grens van dit niveau, en `percentile` het percentiel dat je plaatst. Welke vergelijking na `if` geeft `True` als `percentile` minstens de grens is, de grens zelf meegeteld?",
            "Reken het eerste geval met de hand uit: 95 haalt de grenzen `1`, `50` en `90`, en niet `99` of `100`. Welk niveau is het laatste dat 95 haalt?",
            "`        if ___:`",
        ],
        why="`percentile >= bars[name]` is `True` vanaf de grens en daarboven: precies 50 is Competent, zoals de paper met minstens het 50e percentiel bedoelt. `best` wordt bij elk gehaald niveau overschreven en eindigt zo bij het hoogste.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_breadth():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Bij hoeveel taken?

        `breadth(percentiles, bar)` geeft het deel van de taken, in procenten, waarbij een systeem `bar` haalt. `percentiles` is een dictionary zoals `C.CHATBOT`: elke key is een taak, en de waarde bij de key is het percentiel van het systeem bij de taak. `count` begint bij `0`. De `for` gaat langs elke `task`, en `if percentiles[task] >= bar` telt één op bij `count` voor elke taak die de grens haalt. Vervang de `...` door het deel in procenten: `count` van het aantal taken, `len(percentiles)`, maal `100`.

        De check roept `breadth(CHATBOT, 50)` aan, wat `40.0` moet geven, en `breadth(CHATBOT, 1)`, wat `100.0` moet geven. `CHATBOT` is `C.CHATBOT`, de chatbot van de course, met vijf taken: schrijven, programmeren, rekenen, feiten en leren. Daarna de andere systemen, andere grenzen en dictionary's met twee of drie taken. De afbeelding laat de zes systemen zien met jouw `breadth` bij de grens van elk niveau, en welke plek in het rooster daaruit volgt.
        """),
        L.task("Geef het deel van de taken dat de grens haalt, in procenten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_breadth():
    box_breadth = L.code_box("breadth", lines=7)
    box_breadth
    return (box_breadth,)


@app.cell(hide_code=True)
def check_breadth(box_breadth):
    result_breadth = L.check("breadth", box_breadth.value)
    result_breadth
    return (result_breadth,)


@app.cell(hide_code=True)
def hints_breadth():
    L.hints(
        "breadth",
        [
            "`count` is het aantal taken dat de grens haalt, en `len(percentiles)` het aantal taken. Wat geeft `return` terug voor het deel in procenten? Een deel van `1` op `2` is `50.0`.",
            "Reken het eerste geval met de hand uit: de chatbot haalt 50 bij schrijven, `60`, en bij programmeren, `55`, en zo bij 2 van de 5 taken. Hoeveel procent is 2 van 5?",
            "`    return ___`",
        ],
        why="`100 * count / len(percentiles)` is het deel in procenten: 2 van 5 taken is 40 procent. De chatbot haalt Emerging bij alle vijf taken, `100.0`, en Competent bij twee, `40.0`: algemeen op Emerging, waar Morris en anderen de chatbots van 2023 plaatsten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_autonomy():
    mo.md(r"""
    ### Oefening 3. Kunnen en autonomie

    Wat volgt uit een hoog niveau voor hoe een systeem gebruikt wordt?
    """)
    return


@app.cell(hide_code=True)
def choice_autonomy_cell():
    choice_autonomy = L.choice(
        "autonomy",
        question="Een lab laat zien dat het eigen systeem Expert AGI haalt op een breed scala aan tests. Wat volgt er in het kader van Morris en anderen voor hoeveel het systeem zelf doet?",
        options={
            "agent": "Het moet helemaal zelf handelen, als agent",
            "tool": "Het mag voortaan alleen als gereedschap dienen",
            "right": "Nog niets: het niveau van autonomie, van gereedschap tot agent, is een aparte keuze",
            "deploy": "Het telt pas als Expert AGI als het in de echte wereld draait en elke dag gebruikt wordt, want kunnen zonder gebruik telt niet",
        },
        correct="right",
        why={
            "right": "Goed: de paper houdt kunnen en autonomie apart. Ook met veel kunnen blijft een systeem bruikbaar als gereedschap of adviseur, en elke stap naar een agent brengt eigen risico's mee: mensen kiezen de stap met zorg.",
            "agent": "Veel kunnen betekent niet alles alleen moeten doen. Koppelt de paper het niveau van autonomie aan het niveau van kunnen?",
            "tool": "Niets in de niveaus verbiedt meer autonomie. Wie beslist hoeveel een systeem zelf doet?",
            "deploy": "Een van de principes zegt het omgekeerde: kijk naar wat een systeem zou kunnen, niet naar wat er al in gebruik is. Wat volgt er dan voor autonomie?",
        },
    )
    choice_autonomy
    return (choice_autonomy,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Smal, algemeen, super: wat AGI betekent en hoe je het zou testen](/course/open/phil-what-is-agi?lang=nl) trok jouw `kind` één grens tussen smal en algemeen. Levels of AGI maakt van de grens een rooster: jouw `level` mat de diepte bij één taak, en jouw `breadth` mat bij hoeveel taken een systeem een niveau haalt, wat samen een cel geeft zoals Emerging AGI. Het rooster heeft nog tests nodig waar iedereen achter staat, en een keuze van taken. In *Intelligentie meten: vaardigheid, of nieuwe vaardigheden leren? ARC-AGI* zie je de opvatting dat intelligentie is hoe efficiënt een systeem nieuwe vaardigheden leert, en een test op basis van de opvatting.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_autonomy, result_breadth, result_level):
    L.wrap_up(result_level, result_breadth, choice_autonomy)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
