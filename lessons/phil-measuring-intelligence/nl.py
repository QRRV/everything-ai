# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-measuring-intelligence. Route: course/route/lessen/mens.yaml. Checks, de taak van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-measuring-intelligence", "nl")
    C = L.checks   # de taak van de course in de stijl van ARC, de roosters, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_competent():
    quick_competent = L.choice(
        "quick-competent",
        question="Wanneer haalt een systeem in Levels of AGI het niveau Competent bij een taak?",
        options={
            "any": "Als het de taak al enigszins kan",
            "right": "Als het minstens zo goed is als het 50e percentiel van vakkundige volwassenen",
            "all": "Als het beter is dan alle mensen",
            "average": "Als het zo goed is als een gemiddeld mens zonder oefening in de taak, zoals iemand bij een eerste poging met een nieuw spel",
        },
        correct="right",
        why={
            "right": "Goed: Competent betekent beter dan de helft van de mensen met vaardigheid in de taak. Een niveau zegt hoe goed een systeem een taak nu doet. In deze les zie je de opvatting dat zo'n niveau nog geen intelligentie meet.",
            "any": "Een taak al enigszins kunnen ligt dichter bij Emerging, het niveau eronder. Welke grens legde de paper bij Competent? Zie [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl).",
            "all": "Beter dan alle mensen is het hoogste niveau, Superhuman. Welke grens legde de paper bij Competent? Zie [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl).",
            "average": "De paper vergelijkt Competent met vakkundige volwassenen, niet met mensen zonder oefening. Welke grens legde de paper? Zie [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl).",
        },
    )
    quick_competent
    return (quick_competent,)


@app.cell(hide_code=True)
def quick_check_general():
    quick_general = L.choice(
        "quick-general",
        question="Wat maakt een systeem in Levels of AGI algemeen in plaats van smal?",
        options={
            "fast": "Het antwoordt snel",
            "right": "Het haalt een niveau bij een breed scala aan taken, met nieuwe vaardigheden leren erbij",
            "big": "Het draait op een grote computer",
            "data": "Het leerde van een enorme hoeveelheid data uit veel bronnen, zoals het hele web, en heeft zo bijna elke soort taak gezien",
        },
        correct="right",
        why={
            "right": "Goed: de algemene kolom is voor een breed scala aan niet-fysieke taken, met metacognitieve taken zoals nieuwe vaardigheden leren. Over nieuwe vaardigheden leren gaat deze les.",
            "fast": "Snelheid meet het rooster niet. Wat vraagt de algemene kolom van een systeem? Zie [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl).",
            "big": "De grootte van de computer hoort niet bij het rooster. Wat vraagt de algemene kolom van een systeem? Zie [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl).",
            "data": "Veel taken gezien hebben is iets anders dan er een niveau bij halen. Wat vraagt de algemene kolom van een systeem? Zie [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl).",
        },
    )
    quick_general
    return (quick_general,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In Levels of AGI klimt een systeem door meer taken beter te doen. Maar hoe kwam het systeem aan de vaardigheid? Een schaakprogramma kan elke mens verslaan omdat de makers er jaren aan schaakkennis in stopten, of omdat het programma oefende op miljoenen partijen, en geen van beide zegt hoe goed het programma een spel leert dat het nooit zag. In 2019 betoogde François Chollet, toen bij Google, dat vaardigheid in een taak geen maat is voor intelligentie: met genoeg ingebouwde kennis of genoeg oefening koop je bijna elke vaardigheid. Chollet stelde voor om in plaats daarvan te meten hoe efficiënt een systeem nieuwe vaardigheden leert, en bouwde er een test bij: ARC, kleine puzzels op roosters, elk met een eigen regel. In deze les zie je de definitie, de test en de resultaten van 2019 tot 2026, en schrijf je twee functies: de eerste lost een taak op in de stijl van ARC, de tweede beoordeelt een antwoord zoals ARC dat doet.

    **Een voorbeeld uit het dagelijks leven.** Twee mensen spreken genoeg Spaans om eten te bestellen en de weg te vragen. De een woont al tien jaar in Spanje; de ander begon drie maanden geleden. Vandaag is de vaardigheid van de twee gelijk, en toch zou je erop wedden dat de tweede sneller een derde taal oppikt. Vaardigheid laat zien waar iemand nu staat; de tijd tot daar zegt meer over hoe goed iemand leert.
    """)
    return


@app.cell(hide_code=True)
def predict_kaggle():
    guess_kaggle = L.guess(
        "kaggle",
        question="In 2020 nodigde een wedstrijd op Kaggle iedereen uit om een programma te bouwen voor de geheime taken van ARC. Welk deel van de taken loste het beste programma op?",
        options={
            "few": "Bijna niets: minder dan 1 procent",
            "right": "Ongeveer 20 procent",
            "most": "Ongeveer 80 procent",
            "all": "Allemaal: een programma kan elke mogelijke regel proberen op roosters met tien kleuren, en zo vielen de taken in de eerste week",
        },
        reveal="**Ongeveer 20 procent.** De winnaar, met de naam icecuber, loste 20 procent van de geheime taken op. Volgens de organisatoren kwam geen aanpak op basis van deep learning boven 1 procent, en vier jaar later was de beste score in een wedstrijd pas 33 procent. Mensen doen het veel beter: in een onderzoek uit 2024 losten 1.729 mensen gemiddeld 64,2 procent van de openbare evaluatietaken op, met drie pogingen per taak.",
    )
    guess_kaggle
    return (guess_kaggle,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vaardigheid is geen intelligentie.** Vrij vertaald luidt de definitie van Chollet: de intelligentie van een systeem is de efficiëntie waarmee het systeem vaardigheden verwerft over een reeks taken, gemeten tegen de priors, de ervaring en de moeilijkheid van generaliseren. Direct daarna schrijft Chollet dat intelligentie iets anders is dan vaardigheid: vaardigheid is alleen de uitkomst van het proces van intelligentie. Vaardigheid is wat een systeem nu kan; intelligentie is hoeveel nieuwe vaardigheid een systeem haalt uit wat het meekreeg. De moeilijkheid van generaliseren is hoe ver een nieuwe taak afligt van alles wat het systeem al zag: hoe verder weg, hoe zwaarder het leren van de taak telt.

        **Wat je kunt kopen.** Volgens Chollet kunnen onderzoekers met onbeperkte priors of onbeperkte training data elk gewenst niveau van vaardigheid voor een systeem kopen, en zo'n aankoop verbergt hoe goed het systeem zelf generaliseert. Priors zijn de kennis waarmee een systeem begint, ingebouwd door de makers of, bij mensen, door de evolutie; ervaring is de data of oefening die het systeem onderweg krijgt. Met genoeg van een van beide lijkt een systeem vaardig zonder iets nieuws te leren. Een goede test noemt dan de priors waar de test van uitgaat, en geeft iedere deelnemer dezelfde kleine hoeveelheid ervaring.

        **ARC.** De test van Chollet is het Abstraction and Reasoning Corpus, kortweg ARC, nu ARC-AGI genoemd. Elke taak is een handvol roosters: een paar demonstraties, elk een paar van een invoer en de uitvoer erbij, gemiddeld 3,3, en een testinvoer. De deelnemer leidt de verborgen regel af uit de demonstraties en bouwt de uitvoer bij de testinvoer, cel voor cel. Een rooster heeft tussen 1x1 en 30x30 cellen, en elke cel heeft een van 10 kleuren. De eerste versie had 400 trainingstaken en 600 evaluatietaken, en daarvan bleven er 200 geheim: zo kon niemand erop oefenen. Een uitvoer telt alleen als elke cel klopt, en de deelnemer had drie pogingen per testinvoer, later twee.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De taak in de afbeelding is van de course zelf, en veel makkelijker dan een echte taak van ARC: elke invoer heeft een rand, en de uitvoer is wat binnen de rand ligt. Echte taken vragen om andere regels, zoals gesloten vormen opvullen of een patroon voortzetten, en elke taak heeft een eigen regel.

        **Core Knowledge.** ARC noemt de eigen priors, en houdt de lijst zo dicht mogelijk bij **Core Knowledge**: de kennis die mensen volgens onderzoek bij baby's en jonge kinderen al heel vroeg hebben. De lijst van ARC heeft vier groepen: objecten, doelen die een agent nastreeft, getallen en tellen, en eenvoudige meetkunde en topologie. Volgens Chollet zijn alle hoeveelheden in ARC kleiner dan ongeveer 10. ARC laat alle aangeleerde kennis weg, zoals taal.

        **Mensen en programma's.** In 2019 schreef Chollet dat een doorsnee mens het grootste deel van de evaluatietaken van ARC kan oplossen zonder eerdere training. In een onderzoek uit 2024 gaven Solim LeGris en anderen van New York University alle 800 openbare taken aan 1.729 mensen. Bij de evaluatietaken losten de deelnemers gemiddeld 64,2 procent op met drie pogingen, en minstens één persoon loste 790 van de 800 taken op. Programma's hadden het veel moeilijker:

        | Wanneer | Wat er gebeurde |
        |---|---|
        | 2019 | Chollet publiceert de definitie en ARC. |
        | 2020 | Eerste wedstrijd op Kaggle: beste score 20 procent. |
        | 2024 | ARC Prize: beste gedeelde oplossing 53,5 procent op de geheime taken, van het team ARChitects; MindsAI haalde 55,5 procent en deelde de oplossing niet. Niemand won de hoofdprijs voor 85 procent. |
        | december 2024 | o3 van OpenAI, getraind op de openbare trainingstaken, haalt 75,7 procent op de semi-geheime taken, een set apart gehouden om te testen, en 87,5 procent met 172 keer zoveel compute. |
        | maart 2025 | ARC-AGI-2, met moeilijkere taken: elke taak werd opgelost door minstens 2 mensen in hooguit 2 pogingen; o3 haalt naar schatting 4 procent. |
        | 2025 | ARC Prize 2025: beste score 24,03 procent op ARC-AGI-2, van NVARC. |
        | maart 2026 | ARC-AGI-3, spellen zonder uitleg: mensen halen 100 procent, de beste AI-systemen 0,51 procent. |
        | september 2026 | GPT-6 Astra haalt 62,7 procent op de semi-geheime spellen van ARC-AGI-3. |

        **Twijfels.** Een paar twijfels volgen uit de eigen regels van Chollet. In 2019 schreef Chollet dat je prestatie op de benchmark niet mag kunnen kopen door onbeperkt training data te nemen. Toch was o3 getraind op de openbare trainingstaken, en de hoogste score kostte 172 keer zoveel compute: je kunt je afvragen of zo'n score vaardigheid koopt. Chollet schreef zelf over het resultaat dat slagen voor ARC-AGI niet betekent dat AGI bereikt is, en dat o3 nog geen AGI was. ARC Prize schreef hetzelfde over GPT-6 Astra: de organisatie beweert niet dat het systeem AGI is. En ARC test één soort leren, puzzels op roosters, terwijl de definitie spreekt over een reeks taken: een hoge score laat efficiënt leren bij ARC zien, niet bij alles.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **skill-acquisition efficiency** | skil-ek-wi-ZI-sjun i-FI-sjun-sie | de maat voor intelligentie van Chollet: hoeveel nieuwe vaardigheid een systeem haalt uit de eigen priors en ervaring, over een reeks taken; dezelfde vaardigheid uit minder ervaring is intelligenter | — |
        | **ARC-AGI** | ark-ee-dzjie-AAI | een benchmark van François Chollet met kleine visuele puzzels op roosters, elk met een eigen verborgen regel; de benchmark test hoe goed een systeem een nieuwe vaardigheid leert uit een paar voorbeelden, wat voor mensen makkelijk is en voor AI lang moeilijk was | `solve`, `exact` |
        | **priors** | PRAAI-ers | in de betekenis van Chollet: de kennis waarmee een systeem begint voordat het een taak ziet, ingebouwd door de makers of, bij mensen, door de evolutie | — |
        | **Core Knowledge** | kor-NOL-idzj | een klein stel basissystemen voor objecten, aantallen, plaatsen en andere agents, dat baby's al heel vroeg lijken te hebben; ARC gaat alleen uit van priors dicht bij deze systemen | — |
        | **demonstratie** | de-mon-STRAA-sie | bij ARC: een paar van een rooster als invoer en het rooster als uitvoer, dat de verborgen regel van een taak laat zien | `EXAMPLE_1` |
        """),
        L.watch_out("Priors betekent hier alles wat een systeem weet voordat het aan een taak begint. De statistiek kent ook een prior, later in de course: een smaller begrip, namelijk wat je over een onbekend getal gelooft voordat je de data ziet, uitgedrukt in kansen. De twee delen een woord en een idee, kennis van tevoren, maar niet de details."),
        L.watch_out("Scores op ARC veranderen snel, en hangen af van de versie, de set taken en de regels, zoals het aantal pogingen en de toegestane compute. Vergelijk een score alleen met scores van dezelfde datum, versie, set en regels."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo los je een taak in de stijl van ARC op:

    1. Bekijk elke demonstratie: wat is gelijk in de invoer en de uitvoer, en wat veranderde?
    2. Raad een regel die elke invoer omzet in de uitvoer erbij.
    3. Controleer de regel op elke demonstratie; past er een niet, raad dan opnieuw.
    4. Pas de regel toe op de testinvoer, ook als de grootte verschilt van de demonstraties.
    5. Vergelijk je uitvoer cel voor cel met de verwachte uitvoer: een uitvoer telt alleen als elke cel klopt en de grootte goed is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.TEST_1` is de testinvoer van de taak van de course, als NumPy-array: `0` is een lege cel, `5` een cel van de rand, en de andere getallen zijn kleuren. `grid.shape` geeft het aantal rijen en kolommen, `grid[1]` de tweede rij, en `grid[:, 1]` de tweede kolom. Een negatieve index telt vanaf het eind, net als bij een lijst: `grid[-1]` is de laatste rij. Voer de cel uit.
    """)
    return


@app.cell
def example_grid():
    grid = C.TEST_1
    print(grid.shape)
    print(grid[1])
    print(grid[:, 1])
    print(grid[-1])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De testinvoer heeft 6 rijen en 4 kolommen. De tweede rij, `[5 1 2 5]`, begint en eindigt in de rand; de tweede kolom, `[5 1 0 3 2 5]`, ook; en de laatste rij, `[5 5 5 5]`, is helemaal rand. In Oefening 1 zet jouw `solve` elke invoer van de taak om in de uitvoer; in Oefening 2 beslist jouw `exact` of een antwoord telt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_solve():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Los de taak op

        `solve(grid)` geeft de uitvoer van de taak van de course bij een invoer `grid`: de cellen binnen de rand, zonder de eerste en de laatste rij en zonder de eerste en de laatste kolom. `inside` is dat deel van `grid`, en `return inside` geeft het terug. Vervang de `...` door een slice van `grid` met alleen de rijen en de kolommen binnen de rand, voor een rooster van elke grootte.

        De check roept `solve(EXAMPLE_1)` aan, wat `array([[1, 0, 2], [0, 3, 0]])` moet geven, en `solve(EXAMPLE_2)`. `EXAMPLE_1` is `C.EXAMPLE_1`, de invoer van demonstratie 1, en `EXAMPLE_2` is `C.EXAMPLE_2`. Daarna demonstratie 3, de twee testinvoeren, waarvan je de uitvoer nooit ziet, en twee andere roosters. De afbeelding laat alle vijf invoeren van de taak zien, met wat jouw `solve` geeft naast de verwachte uitvoer.
        """),
        L.task("Haal de rand van elk rooster af."),
    ])
    return


@app.cell(hide_code=True)
def exercise_solve():
    box_solve = L.code_box("solve", lines=4)
    box_solve
    return (box_solve,)


@app.cell(hide_code=True)
def check_solve(box_solve):
    result_solve = L.check("solve", box_solve.value)
    result_solve
    return (result_solve,)


@app.cell(hide_code=True)
def hints_solve():
    L.hints(
        "solve",
        [
            "`inside` is het deel van `grid` dat je teruggeeft. Tussen de vierkante haken van `grid` geef je een slice voor de rijen, een komma, en een slice voor de kolommen. Waar begint elke slice, en waar stopt elke slice?",
            "Een slice neemt het eind dat je opgeeft zelf niet mee, en een negatieve index telt vanaf het eind. Met welke index begin je na de eerste rij, en met welk eind stop je voor de laatste?",
            "`    inside = ___`",
        ],
        why="`grid[1:-1, 1:-1]` begint bij rij 1 en stopt voor de laatste rij, en doet hetzelfde met de kolommen: zo werkt de regel voor een rooster van elke grootte. Vaste getallen in de slice passen alleen bij roosters met de grootte van voorbeeld 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_exact():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Telt het antwoord?

        `exact(answer, expected)` geeft `True` als het rooster `answer` in elke cel klopt, en anders `False`. Bij `answer.shape != expected.shape` verschillen de groottes en telt het antwoord niet: `return False`. Anders houdt `wrong` de cellen van `answer` die verschillen van `expected`, en `return len(wrong) == 0` geeft `True` als er geen zijn. Vervang de `...` in `answer[...]` door een boolean mask van de cellen waar `answer` en `expected` verschillen.

        De check roept `exact(SAME, EXPECTED)` aan, wat `True` moet geven, en `exact(ONE_OFF, EXPECTED)`, wat `False` moet geven. `EXPECTED` is `C.EXPECTED`, de verwachte uitvoer van test 1; `SAME` is `C.SAME`, een antwoord met dezelfde cellen; en `ONE_OFF` is `C.ONE_OFF`, een antwoord met één cel anders. Daarna andere antwoorden en roosters. De afbeelding laat vier antwoorden voor test 1 zien, met wat jouw `exact` over elk antwoord zegt.
        """),
        L.task("Laat een antwoord alleen tellen als elke cel klopt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_exact():
    box_exact = L.code_box("exact", lines=6)
    box_exact
    return (box_exact,)


@app.cell(hide_code=True)
def check_exact(box_exact):
    result_exact = L.check("exact", box_exact.value)
    result_exact
    return (result_exact,)


@app.cell(hide_code=True)
def hints_exact():
    L.hints(
        "exact",
        [
            "`wrong` houdt de cellen van `answer` die een mask kiest. Je zet een vergelijking van `answer` met `expected` tussen de vierkante haken van `answer`. Welke vergelijking geeft `True` precies waar de twee verschillen?",
            "Reken `ONE_OFF` met de hand na: één cel heeft een 0 waar `EXPECTED` een 3 heeft. Een vergelijking van twee arrays geeft één `True` of `False` per cel; welke vergelijking is `True` voor de cel met de 0, en `False` voor elke andere?",
            "`    wrong = answer[___]`",
        ],
        why="`answer != expected` is `True` in elke cel waar de twee verschillen, welke van de twee ook groter is. `answer[answer != expected]` houdt de cellen die verschillen, en een antwoord telt alleen als er geen zijn, net als bij ARC, waar alleen een uitvoer telt met elke cel goed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_efficiency():
    mo.md(r"""
    ### Oefening 3. Zelfde score, andere ervaring

    Wat zegt de definitie van Chollet over twee systemen met dezelfde vaardigheid?
    """)
    return


@app.cell(hide_code=True)
def choice_efficiency_cell():
    choice_efficiency = L.choice(
        "efficiency",
        question="Systemen A en B lossen allebei 60 procent van nieuwe roostertaken op. A oefende eerst op een miljoen roostertaken, B op driehonderd, en beide begonnen met dezelfde priors. Welk systeem is volgens de definitie van Chollet intelligenter?",
        options={
            "a": "A, want A heeft meer taken gezien",
            "same": "Even intelligent, want de scores zijn gelijk",
            "right": "B: dezelfde vaardigheid uit veel minder ervaring",
            "neither": "Geen van beide is intelligent te noemen, want alleen een systeem dat elke taak oplost, zo goed als de beste mensen, telt als intelligent",
        },
        correct="right",
        why={
            "right": "Goed: intelligentie in de zin van Chollet is skill-acquisition efficiency. Met dezelfde priors en dezelfde vaardigheid leerde het systeem met minder ervaring efficiënter, en de extra oefening van A is de vaardigheid die ervaring koopt.",
            "a": "Meer taken gezien hebben is de ervaring, niet de intelligentie. Wat zegt de definitie over vaardigheid uit veel oefening?",
            "same": "De score laat de vaardigheid zien, en volgens Chollet is vaardigheid alleen de uitkomst. Waar houdt de definitie nog meer rekening mee?",
            "neither": "De definitie vraagt geen perfecte score: de definitie vergelijkt hoe efficiënt systemen leren. Welk van de twee leerde efficiënter?",
        },
    )
    choice_efficiency
    return (choice_efficiency,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Levels of AGI: prestatie en algemeenheid](/course/open/phil-levels-of-agi?lang=nl) mat een niveau vaardigheid: hoe goed een systeem een taak doet, vergeleken met mensen. Chollet voegt een vraag toe: hoeveel ervaring kostte de vaardigheid? Jouw `solve` en `exact` gebruikten de slices en masks uit [Delen van een array kiezen](/course/open/np-indexing?lang=nl) om een kleine taak in de stijl van ARC op te lossen en antwoorden te beoordelen zoals ARC dat doet. ARC vraagt hoe snel een systeem leert; in *Een intelligentie-explosie? Zelfverbetering, takeoff en de singulariteit* zie je de vraag wat er gebeurt als een systeem zichzelf kan verbeteren, en daarna steeds sneller.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_efficiency, result_exact, result_solve):
    L.wrap_up(result_solve, result_exact, choice_efficiency)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
