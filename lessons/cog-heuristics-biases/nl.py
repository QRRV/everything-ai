# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les cog-heuristics-biases. Route: course/route/lessen/mens.yaml. Checks, de functies van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-heuristics-biases", "nl")
    C = L.checks   # share_fallacy en share_right van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl), en een over [Voorwaardelijke kans](/course/open/prob-conditional?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_experiments():
    quick_experiments = L.choice(
        "quick-experiments",
        question="In het experiment van Shepard en Metzler groeide de reactietijd in een rechte lijn met de hoek tussen twee tekeningen. Wat laat deze lijn zien?",
        options={
            "proof": "Dat mensen een afbeelding in het hoofd draaien",
            "right": "Dat de uitkomst past bij een afbeelding in het hoofd draaien, zonder dat te bewijzen",
            "nothing": "Niets over de geest",
            "speed": "Dat iedereen een afbeelding in het hoofd met precies 60 graden per seconde draait, zoals de lijn van het gemiddelde laat zien",
        },
        correct="right",
        why={
            "right": "Goed: gedrag geeft aanwijzingen, en een andere verklaring, zoals meer oogbewegingen, kan dezelfde lijn voorspellen. In deze les komen de aanwijzingen uit fouten in oordelen.",
            "proof": "De lijn past bij mentale rotatie, maar meer oogbewegingen voorspellen dezelfde lijn. Kan een lijn bewijzen welke van de twee verklaringen klopt? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "nothing": "De lijn zegt hoeveel werk de taak kost, op het niveau van de stappen van een geest. Waar geeft een reactietijd een aanwijzing over? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "speed": "Ongeveer 60 graden per seconde was een gemiddelde, en mensen deden 4 tot 6 seconden over 180 graden. Draait iedereen even snel? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
        },
    )
    quick_experiments
    return (quick_experiments,)


@app.cell(hide_code=True)
def quick_check_conditional():
    quick_conditional = L.choice(
        "quick-conditional",
        question="Van 1000 mensen zijn er 40 bankmedewerker, en 10 van deze 40 zijn actief feminist. Wat is P(feminist | bankmedewerker)?",
        options={
            "flip": "40 / 10 = 4",
            "right": "10 / 40 = 0,25",
            "all": "10 / 1000 = 0,01",
            "tellers": "40 / 1000 = 0,04, het deel bankmedewerkers onder alle 1000 mensen",
        },
        correct="right",
        why={
            "right": "Goed: je telt alleen onder de 40 bankmedewerkers, en 10 daarvan zijn feminist. In deze les laat dit getal zien waarom één oordeel nooit kan kloppen.",
            "flip": "Een kans is nooit groter dan 1. Onder welke mensen tel je de feministen? Zie [Voorwaardelijke kans](/course/open/prob-conditional?lang=nl).",
            "all": "10 / 1000 is de kans op bankmedewerker en feminist onder alle mensen. Onder welke mensen zegt de voorwaarde dat je telt? Zie [Voorwaardelijke kans](/course/open/prob-conditional?lang=nl).",
            "tellers": "40 / 1000 is P(bankmedewerker), zonder iets over feministen. Welk deel van de 40 is feminist? Zie [Voorwaardelijke kans](/course/open/prob-conditional?lang=nl).",
        },
    )
    quick_conditional
    return (quick_conditional,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Mensen rekenen zelden een kans uit; mensen oordelen, snel en meestal goed. In de jaren zeventig lieten Amos Tversky en Daniel Kahneman zien dat zulke snelle oordelen een paar vuistregels volgen, en dat de vuistregels op voorspelbare manieren misgaan. Voor AI telt dat dubbel. De mensen die AI bouwen, de data labelen en de antwoorden lezen, oordelen met dezelfde vuistregels. En een language model leert van tekst die mensen schreven: in een test met GPT-3 maakte het model een van de klassieke fouten, net als mensen. In deze les leer je vier vuistregels kennen en de fouten waar de vuistregels toe leiden, en je meet twee van de fouten met Python.

    **Een voorbeeld uit het dagelijks leven.** Een winkel zet "was 199, nu 99" op een prijskaartje. De 199 zegt niets over wat het ding waard is, en toch voelt 99 nu goedkoop. Het eerste getal doet het werk.
    """)
    return


@app.cell(hide_code=True)
def predict_linda():
    guess_linda = L.guess(
        "linda",
        question="Linda is 31 jaar, alleenstaand, uitgesproken en heel slim. Linda studeerde filosofie, was als student sterk betrokken bij discriminatie en sociale rechtvaardigheid, en liep mee in anti-atoomdemonstraties. Wat is waarschijnlijker?",
        options={
            "equal": "Beide zijn even waarschijnlijk",
            "both": "Linda is bankmedewerker en actief in de feministische beweging",
            "right": "Linda is bankmedewerker",
            "unknown": "Dat valt niet te zeggen, want niets in de beschrijving zegt iets over het werk van Linda, nu of vroeger",
        },
        reveal="**Linda is bankmedewerker.** Elke feministische bankmedewerker is een bankmedewerker, en de tweede optie kan dus nooit waarschijnlijker zijn dan de eerste. Toch vond in 1983 van 142 studenten 85% T&F waarschijnlijker dan T: bankmedewerker en feminist boven alleen bankmedewerker.",
    )
    guess_linda
    return (guess_linda,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vuistregels.** In 1974 schreven Tversky en Kahneman in het tijdschrift Science dat mensen steunen op een klein aantal heuristieken. Een heuristiek is een vuistregel: een snelle weg naar een antwoord, zonder alles uit te rekenen. Meestal zijn deze heuristieken heel nuttig, schreven Tversky en Kahneman, maar soms leiden deze heuristieken tot ernstige en systematische fouten. Zo'n systematische fout heet een **cognitive bias**: geen vergissing die de ene dag naar links gaat en de andere dag naar rechts, wel een trek in dezelfde richting, bij veel mensen.

        **Wat in je opkomt.** Soms schatten mensen hoe vaak iets voorkomt, of hoe waarschijnlijk het is, aan de hand van hoe makkelijk voorbeelden in het hoofd opkomen. Tversky en Kahneman noemden dat availability, en vroegen bijvoorbeeld: is het waarschijnlijker dat een Engels woord met een r begint, of dat de r de derde letter is? Woorden zoeken op de eerste letter gaat veel makkelijker dan op de derde letter, en de meeste mensen denken daardoor dat woorden die met een bepaalde medeklinker beginnen talrijker zijn. Dat is de **availability heuristic**: wat makkelijk te herinneren is, lijkt vaak voor te komen, of het nu zo is of niet.

        **Wat bij het beeld past.** De beschrijving van Linda was zo gemaakt dat Linda op een actieve feminist leek. In 1983 vroegen Tversky en Kahneman aan 142 studenten wat waarschijnlijker is: "Linda is bankmedewerker" (T) of "Linda is bankmedewerker en actief in de feministische beweging" (T&F). 85% vond T&F waarschijnlijker dan T. De tweede past beter bij het beeld van Linda, maar kan niet waarschijnlijker zijn: een 'en' van twee gebeurtenissen kan nooit waarschijnlijker zijn dan een van de twee alleen. Met voorwaardelijke kans: P(T en F) = P(T) × P(F | T), en P(F | T) is hooguit 1, dus is P(T en F) hooguit P(T). Breekt iemand deze regel in een rechtstreekse vergelijking, dan heet dat de **conjunction fallacy**. Een language model kan de conjunction fallacy ook maken. In 2022 legden Marcel Binz en Eric Schulz het probleem van Linda voor aan GPT-3, en GPT-3 koos net als mensen de tweede optie. Binz en Schulz waarschuwen er wel bij: deze verhaaltjes, of vergelijkbare teksten, zaten misschien in de training data van GPT-3.

        **Het eerste getal.** In een ander experiment uit 1974 draaiden Tversky en Kahneman aan een rad van fortuin, met een getal tussen 0 en 100, en daarna schatten mensen welk percentage van de landen in de Verenigde Naties Afrikaans is. Met 10 als beginpunt kwam de mediaan van de schattingen uit op 25, met 65 op 45. Een beloning voor een goede schatting maakte het effect niet kleiner. In een derde experiment schatten twee groepen scholieren binnen 5 seconden de uitkomst van een vermenigvuldiging op het bord: 8×7×6×5×4×3×2×1 voor de ene groep en 1×2×3×4×5×6×7×8 voor de andere. De mediaan van de oplopende reeks was 512, van de aflopende reeks 2.250, en het goede antwoord is 40.320. De eerste paar stappen zetten een beginpunt, en de schatting blijft daar dicht bij: **anchoring**.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Hoe een keuze gesteld wordt.** In 1981 beschreven Tversky en Kahneman een ongewone Aziatische ziekte, waaraan naar verwachting 600 mensen zullen sterven, en twee programma's om de ziekte te bestrijden. Aan 152 mensen werd het veilige programma zo voorgelegd: met programma A worden 200 mensen gered. 72 procent koos programma A boven een gok. Aan 155 anderen: met programma C sterven 400 mensen. Nu koos slechts 22 procent het veilige programma. Toch zijn de twee problemen in feite hetzelfde, schreven Tversky en Kahneman. 200 van de 600 gered is 400 van de 600 dood; alleen het kader veranderde, van geredde levens naar doden, en de keuze draaide mee.

        **Zekerder dan je gelijk hebt.** Zeg je 80 procent, dan hoor je op den duur in 80 procent van de gevallen gelijk te hebben. Klopt slechts 70 procent, dan ben je te zeker, schreven Sarah Lichtenstein, Baruch Fischhoff en L. D. Phillips in 1976. Dat bleek bij de meeste taken: mensen denken meer te weten dan zo is. Vroegen onderzoekers om een bereik dat de echte waarde met 98 procent zekerheid bevat, dan viel de echte waarde in 20 tot 50% van de gevallen buiten het bereik, in plaats van in 2%. Dat is **overconfidence**. Ook hier zit een voorwaardelijke kans in: hoe vaak je gelijk hebt als je 80 procent zegt, P(goed | 80 procent gezegd). Weersvoorspellers, met jaren oefening in het noemen van kansen, komen dicht in de buurt.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **cognitive bias** | KOG-ni-tiv BAI-es | een systematische manier waarop het menselijk oordeel afwijkt van wat logica of kansrekening zou zeggen, zoals vasthouden aan het eerste getal dat je hoort of overschatten wat makkelijk in je opkomt | — |
        | **availability heuristic** | e-vee-le-BI-li-tie hjoe-RIS-tik | inschatten hoe vaak iets gebeurt, of hoe waarschijnlijk het is, aan de hand van hoe makkelijk voorbeelden in je opkomen; dat misleidt als sommige voorbeelden makkelijker te herinneren zijn dan andere | — |
        | **conjunction fallacy** | ken-DZJUNK-sjen FE-le-sie | twee dingen samen waarschijnlijker vinden dan een van de twee alleen, zoals 'bankmedewerker en feminist' boven 'bankmedewerker'; P(A en B) is nooit groter dan P(A) | `share_fallacy` |
        | **anchoring** | ENG-ke-ring | een schatting laten trekken naar een getal dat je eerst zag, ook als dat getal niets met de vraag te maken heeft | — |
        | **overconfidence** | oo-ver-KON-fi-dens | zekerder zijn dan je gelijk hebt: van alle antwoorden die met 80 procent zekerheid gegeven worden, blijkt minder dan 80 procent goed | `share_right` |
        """),
        L.watch_out("Een cognitive bias is een trek in het menselijk oordeel. Het is niet de bias van een dataset of van een model, en niet de bias term van een neuron; de course zegt altijd welke bias bedoeld is."),
        L.watch_out("Een vuistregel kennen zet de vuistregel niet uit. Volgens Tversky en Kahneman maken ook ervaren onderzoekers dezelfde fouten, bij een oordeel op gevoel. Tellen, zoals in de oefeningen, is een manier om een oordeel na te gaan."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo leg je een snel oordeel naast de regels van kansrekening:

    1. Schrijf het oordeel als de kans op een gebeurtenis, zoals P(T) of P(T en F).
    2. Staat er "en" in de gebeurtenis, vergelijk de gebeurtenis dan met elk deel apart: P(T en F) = P(T) × P(F | T), en P(T en F) komt dus nooit boven P(T).
    3. Vraag bij een schatting welk getal je het eerst zag, en of dat getal iets met de vraag te maken heeft.
    4. Zet een keuze één keer in wat je wint en één keer in wat je kwijtraakt; draait de keuze om, dan besliste het kader, niet de feiten.
    5. Tel bij je eigen zekerheid: van alle antwoorden die je met 80 procent zekerheid gaf, hoeveel waren goed?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept voor Linda, met verzonnen getallen: onder 1000 mensen zoals Linda zijn er 40 bankmedewerker, en 10 van deze 40 zijn actief feminist. De cel rekent P(T), P(F | T) en het product van de twee uit. Voer de cel uit.
    """)
    return


@app.cell
def example_conjunction():
    people = 1000
    tellers = 40
    feminist_tellers = 10
    p_teller = tellers / people
    p_feminist_given_teller = feminist_tellers / tellers
    print(p_teller)
    print(p_feminist_given_teller)
    print(p_teller * p_feminist_given_teller)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `0.04`, `0.25` en `0.01`: P(T en F) is P(T) keer een getal van hooguit 1, en komt hier uit op 0,01, hetzelfde als 10 / 1000, en onder de 0,04 van P(T). Bij elke keuze van getallen horen de feministische bankmedewerkers bij de bankmedewerkers. In Oefening 1 tel je hoeveel mensen deze regel breken.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fallacy():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie breekt de regel?

        `share_fallacy(p_teller, p_both)` geeft het deel van de mensen terug dat de conjunction fallacy maakt. `p_teller[i]` is de kans volgens persoon `i` op "Linda is bankmedewerker", en `p_both[i]` de kans volgens persoon `i` op "Linda is bankmedewerker en actief in de feministische beweging". `count` begint bij 0, de `for`-loop gaat met `range(len(p_teller))` langs elke persoon `i`, en `count = count + 1` telt één persoon; `return count / len(p_teller)` geeft het deel terug. Vervang de `...` door de toets dat persoon `i` de regel uit het uitgewerkte voorbeeld breekt.

        De check roept `share_fallacy([0.1, 0.2, 0.3, 0.4], [0.3, 0.2, 0.1, 0.5])` aan, en dat moet `0.5` geven, en `share_fallacy([0.05, 0.1, 0.2, 0.15, 0.3], [0.2, 0.3, 0.35, 0.3, 0.2])`, en dat moet `0.8` geven. Daarna andere mensen. De afbeelding laat de oordelen van twintig verzonnen mensen zien, en welke je functie meetelt.
        """),
        L.task("Tel elke persoon die bankmedewerker en feminist boven bankmedewerker zet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fallacy():
    box_fallacy = L.code_box("fallacy", lines=7)
    box_fallacy
    return (box_fallacy,)


@app.cell(hide_code=True)
def check_fallacy(box_fallacy):
    result_fallacy = L.check("fallacy", box_fallacy.value)
    result_fallacy
    return (result_fallacy,)


@app.cell(hide_code=True)
def hints_fallacy():
    L.hints(
        "fallacy",
        [
            "`p_teller[i]` en `p_both[i]` zijn de twee kansen volgens persoon `i`. Volgens de regel mag `p_both[i]` hooguit `p_teller[i]` zijn. Welke vergelijking is precies dan waar als iemand de regel breekt?",
            "Reken het na met de eerste aanroep: de eerste persoon geeft 0,1 en 0,3, en bankmedewerker en feminist is hoger: meetellen. De tweede geeft 0,2 en 0,2, en dat mag volgens de regel: niet meetellen. Twee van de vier tellen mee, en dat geeft `0.5`.",
            "`        if ___:`",
        ],
        why="`p_both[i] > p_teller[i]` is waar als deze persoon bankmedewerker en feminist boven bankmedewerker zet, en dat verbiedt de regel. Met `>=` telt ook een persoon met twee gelijke kansen mee, terwijl dat kan kloppen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Zekerder dan goed?

        `share_right(confidences, correct, level)` geeft terug hoe vaak de antwoorden met zekerheid `level` goed waren. `confidences[i]` is hoe zeker antwoord `i` was, van 0,5 tot 1,0, en `correct[i]` is `True` als dat antwoord goed was. `said` telt de antwoorden met deze zekerheid, en `right` de goede antwoorden daaronder: de `for`-loop gaat met `range(len(confidences))` langs elk antwoord `i`, `if confidences[i] == level:` houdt alleen de antwoorden op dit niveau over, en `if correct[i]:` alleen de goede. Vervang de `...` door het deel goede antwoorden, P(goed | `level` gezegd), uit de twee tellingen.

        De check roept `share_right([0.8, 0.8, 0.5, 0.8, 0.8], [True, False, False, True, False], 0.8)` aan, en dat moet `0.5` geven, en `share_right([0.9, 0.6, 0.9, 0.9, 0.9], [True, True, False, True, True], 0.9)`, en dat moet `0.75` geven. Daarna andere antwoorden en niveaus. De afbeelding laat het deel goede antwoorden volgens je functie zien bij elk niveau voor één verzonnen persoon die 60 quizvragen beantwoordde.
        """),
        L.task("Geef het deel goede antwoorden onder de antwoorden op dit niveau terug."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rate():
    box_rate = L.code_box("rate", lines=10)
    box_rate
    return (box_rate,)


@app.cell(hide_code=True)
def check_rate(box_rate):
    result_rate = L.check("rate", box_rate.value)
    result_rate
    return (result_rate,)


@app.cell(hide_code=True)
def hints_rate():
    L.hints(
        "rate",
        [
            "Na de loop bevat `said` hoeveel antwoorden met deze `level` gegeven zijn, en `right` hoeveel daarvan goed waren. Een voorwaardelijke kans telt alleen onder de gevallen waarin de voorwaarde geldt. Welke telling deel je door welke?",
            "Reken het na met de eerste aanroep: vier antwoorden zijn met 0,8 gegeven, en twee van deze vier waren goed; het deel goede antwoorden is 2 / 4 = 0,5. Het antwoord met 0,5 telt niet mee.",
            "`    return ___`",
        ],
        why="`right / said` is het deel goede antwoorden onder de antwoorden op dit niveau: P(goed | `level` gezegd). Delen door `len(confidences)` telt onder alle antwoorden, en geeft P(goed en `level` gezegd).",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shortcut():
    mo.md(r"""
    ### Oefening 3. Welke vuistregel?

    Elke vuistregel uit deze les laat een eigen spoor na. Welke past bij dit oordeel?
    """)
    return


@app.cell(hide_code=True)
def choice_shortcut_cell():
    choice_shortcut = L.choice(
        "shortcut",
        question="Na een week met nieuws over vliegtuigongelukken vindt iemand vliegen veel gevaarlijker dan de aantallen ongelukken per vlucht zeggen. Welke vuistregel is aan het werk?",
        options={
            "anchor": "Anchoring op een getal uit het nieuws",
            "right": "De availability heuristic: ongelukken komen makkelijk op",
            "conjunction": "De conjunction fallacy",
            "over": "Overconfidence, want deze persoon is zeker van iets wat de aantallen tegenspreken, en zekerder dan de feiten toelaten",
        },
        correct="right",
        why={
            "right": "Goed: door het nieuws zijn ongelukken makkelijk te herinneren, en wat makkelijk te herinneren is, lijkt vaak voor te komen. De aantallen per vlucht veranderden in deze week niet.",
            "anchor": "Anchoring vraagt om een eerste getal dat een schatting naar zich toe trekt. Waar leunt deze persoon op: een getal, of voorbeelden die opkomen?",
            "conjunction": "De conjunction fallacy zet twee dingen samen boven een van de twee alleen. Welke twee dingen worden hier samengevoegd?",
            "over": "Overconfidence gaat over zekerder zijn dan je gelijk hebt, over veel antwoorden. Waardoor leek vliegen in de eerste plaats gevaarlijker?",
        },
    )
    choice_shortcut
    return (choice_shortcut,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl) timede je een geest om iets over de stappen te leren; hier vroegen de experimenten mensen om te oordelen, en lieten de fouten zien welke vuistregels de oordelen volgen. [Voorwaardelijke kans](/course/open/prob-conditional?lang=nl) gaf je P(F | T); hier liet P(F | T) zien waarom P(T en F) nooit boven P(T) kan komen, en je `share_right` was ook een voorwaardelijke kans: P(goed | 80 procent gezegd). In *Snel en langzaam: System 1 en System 2* leer je een beeld van twee manieren van denken kennen: een snelle manier die deze vuistregels volgt, en een langzame manier die de vuistregels kan nagaan.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_shortcut, result_fallacy, result_rate):
    L.wrap_up(result_fallacy, result_rate, choice_shortcut)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
