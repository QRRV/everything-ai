# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-architectures. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-architectures", "nl")
    C = L.checks   # the made-up rules for tea, fits, choose and fire, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Denken met lichaam en wereld: 4E-cognitie](/course/open/cog-4e-cognition?lang=nl) en [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_walker():
    quick_walker = L.choice(
        "quick-walker",
        question="Een loopmachine zonder motor loopt een helling af, alleen op de zwaartekracht en het zwaaien van de benen. Waar is dit een voorbeeld van?",
        options={
            "tom": "Theory of mind",
            "extended": "De extended mind, want de helling buiten de loopmachine doet een deel van het denken",
            "right": "Morphological computation",
            "cost": "Een hoge cost of transport",
        },
        correct="right",
        why={
            "right": "Goed: de vorm van de benen en de zwaartekracht doen wat anders een besturing zou uitrekenen. In deze les gaat het erom hoe de delen van een geest samenwerken.",
            "tom": "Theory of mind gaat over weten wat anderen geloven, en de loopmachine gelooft helemaal niets. Wat doet hier het werk van een besturing? Zie [Denken met lichaam en wereld: 4E-cognitie](/course/open/cog-4e-cognition?lang=nl).",
            "extended": "De extended mind gaat over dingen zoals een notitieboekje met de rol van het geheugen; de helling draagt de loopmachine alleen. Wat doet hier het werk van een besturing? Zie [Denken met lichaam en wereld: 4E-cognitie](/course/open/cog-4e-cognition?lang=nl).",
            "cost": "Zulke loopmachines hebben een lage cost of transport, ongeveer 0,20, net als mensen. Wat doet hier het werk van een besturing? Zie [Denken met lichaam en wereld: 4E-cognitie](/course/open/cog-4e-cognition?lang=nl).",
        },
    )
    quick_walker
    return (quick_walker,)


@app.cell(hide_code=True)
def quick_check_phone():
    quick_phone = L.choice(
        "quick-phone",
        question="Je houdt een telefoonnummer in je hoofd terwijl je het intoetst, en een minuut later is het weg. Welk geheugen hield het vast?",
        options={
            "episodic": "Episodisch geheugen",
            "right": "Werkgeheugen",
            "semantic": "Semantisch geheugen, want een telefoonnummer is een feit dat je weet",
            "priming": "Priming",
        },
        correct="right",
        why={
            "right": "Goed: het werkgeheugen houdt een paar dingen vast zolang je ermee werkt. In deze les kijken de regels van een geest in het werkgeheugen.",
            "episodic": "Het episodisch geheugen bewaart wat je meemaakte, met wanneer en waar, voor lange tijd. Welk geheugen houdt een paar dingen alleen vast zolang je ermee werkt? Zie [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl).",
            "semantic": "Het semantisch geheugen bewaart feiten voor lange tijd, en dit nummer was na een minuut weg. Welk geheugen houdt een paar dingen vast zolang je ermee werkt? Zie [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl).",
            "priming": "Door priming herken je een woord dat je net zag iets sneller, zonder het te merken; een nummer om in te toetsen houdt priming niet vast. Welk geheugen wel? Zie [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl).",
        },
    )
    quick_phone
    return (quick_phone,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De psychologie test vaak één kleine vraag tegelijk: hoeveel dingen passen er in het werkgeheugen, of welk van twee antwoorden kiezen mensen? Allen Newell waarschuwde dat zulke antwoorden samen nog geen geest vormen, en vroeg om één theorie van de hele geest, gebouwd als een programma dat veel taken met dezelfde onderdelen uitvoert. In deze les zie je cognitieve architecturen zoals Soar en ACT-R: production rules op een werkgeheugen. Je ziet het Common Model of Cognition, een samenvatting van wat de twee gemeen hebben, en de society of mind van Marvin Minsky: een geest als veel kleine agents. Met Python schrijf je de twee helften van een productiesysteem: of een regel past bij wat er in het werkgeheugen staat, en welke van de passende regels mag vuren.

    **Een voorbeeld uit het dagelijks leven.** Je zet thee zonder plan op papier. Je ziet een lege waterkoker, dus vul je de waterkoker; je ziet een volle waterkoker, dus zet je de waterkoker aan. Elke stap is een kleine als-dan, in gang gezet door wat er nu voor je staat. Als twee stappen allebei aan de beurt kunnen komen, zoals een kopje pakken of de waterkoker vullen, wat bepaalt dan welke je eerst doet?
    """)
    return


@app.cell(hide_code=True)
def predict_firing():
    guess_firing = L.guess(
        "firing",
        question="In ACT-R kunnen op hetzelfde moment meerdere regels passen bij wat er in het werkgeheugen staat. Hoeveel daarvan vuren er op dat moment? Antwoord voordat je verder leest.",
        options={
            "all": "Alle passende regels, tegelijk",
            "none": "Geen, tot er één regel overblijft",
            "right": "Eén",
            "span": "Ongeveer vier tot zeven, zoveel als het werkgeheugen vasthoudt",
        },
        reveal="**Eén.** Volgens de Engelstalige Wikipedia zoekt een patroonherkenner op elk moment naar een production met een match op wat er in de buffers staat, en kan er per moment slechts één zo'n production uitgevoerd worden. Een production is een production rule, en de buffers bevatten wat de regels op dit moment kunnen zien, zoals een werkgeheugen.",
    )
    guess_firing
    return (guess_firing,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twintig vragen.** In 1973 gaf de informaticus Allen Newell van Carnegie Mellon University commentaar op de bijdragen van een symposium over visuele informatieverwerking. Newells diagnose: de wetenschap komt vooruit door twintig vragen te spelen met de natuur. Elk experiment stelt de natuur één kleine vraag met twee mogelijke antwoorden, zoals of een proces stap voor stap verloopt of alles tegelijk doet. Helaas lijken de vragen nooit echt beantwoord te worden, en lijkt de strategie niet te werken. Newell raadde aan om volledige modellen te bouwen van hoe iemand een taak uitvoert, en voor zulke modellen sprong één soort eruit: Newell kende op dat moment slechts één model van de menselijke controleprocessen, het productiesysteem. De titel van Newells bijdrage vat het samen: *You can't play 20 questions with nature and win*.

        **Eén theorie, gebouwd als programma.** In 1990 vroeg Newell in het boek *Unified Theories of Cognition* de cognitieve wetenschap om theorieën over de hele geest, en in een samenvatting van het boek (1992) onderbouwde Newell dit met één voorbeeld: Soar, een cognitieve architectuur die als software draait. Een **cognitieve architectuur** is een vast ontwerp voor een hele geest in software, met onderdelen zoals geheugens, een manier om de volgende stap te kiezen en een manier om te leren, bedoeld om veel verschillende taken met dezelfde onderdelen te modelleren. John Laird (2022), een van de makers van Soar, schrijft dat zo'n architectuur een verenigde theorie van de cognitie probeert te belichamen.

        **Production rules.** Soar en ACT-R, allebei van Carnegie Mellon University, zijn in de woorden van Laird de twee oudste en meest gebruikte cognitieve architecturen. Soar is oorspronkelijk gemaakt door John Laird, Allen Newell en Paul Rosenbloom, en begon in 1983 als het proefschrift van Laird; ACT-R werd vooral ontwikkeld door John Anderson en Christian Lebiere. Beide architecturen hebben een werkgeheugen: de feiten die de regels op dit moment kunnen zien, zoals in [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl). En beide bewaren vaardigheden in het procedureel geheugen: volgens de Engelstalige Wikipedia over Soar is de kennis in het procedureel geheugen vastgelegd als als-danregels, met voorwaarden en wat er dan gebeurt. Zo'n regel is een **production rule**. Een regel past als alle voorwaarden in het werkgeheugen staan. Vuurt de regel, dan haalt de regel feiten uit het werkgeheugen of zet de regel er nieuwe feiten in, en de volgende cyclus kijkt opnieuw. In Oefening 1 schrijf je de test of een regel past.

        **Eén regel tegelijk.** Vaak past er meer dan één regel. Volgens de Engelstalige Wikipedia verloopt cognitie in ACT-R als een reeks vurende productions: op elk moment één regel, gekozen met getallen die elke regel meedraagt. In Soar vuren alle passende regels tegelijk; zulke regels stellen alleen stappen voor en wegen de stappen af, en per stap kan er slechts één operator gekozen worden. Kan Soar niet beslissen, dan zit Soar vast in een impasse; Soar zoekt dan de keuze uit, en leert van de oplossing een nieuwe regel. Ook een mens doet één stap na de andere: de volgorde waarin de regels vuren is het model van de volgorde van de stappen van een mens, en een model in zo'n architectuur is te vergelijken met wat mensen doen, stap voor stap. In Oefening 2 schrijf je de keuze: de regel met de hoogste score.

        **Wat de architecturen delen.** Het Common Model of Cognition begon als een eerste consensus op het AAAI Fall Symposium on Integrated Cognition van 2013. In 2017 beschreven John Laird, Christian Lebiere en Paul Rosenbloom het model in *AI Magazine* als *A Standard Model of the Mind*: een synthese van drie bestaande cognitieve architecturen, ACT-R, Sigma en Soar, over structuur en verwerking, geheugen en inhoud, leren, en waarneming en motoriek. Het model bevat de onderdelen die Soar en ACT-R delen: een werkgeheugen, een geheugen voor regels, een geheugen voor feiten, en waarneming en motoriek als verbinding met de wereld. Later veranderde de naam in Common Model of Cognition, een nieuwe naam waarover de onderzoeksgemeenschap het samen eens werd.

        **Een society of mind.** Marvin Minsky koos een andere weg. Minsky schreef *The Society of Mind* (1986), een boek van 270 korte essays in 30 hoofdstukken. Daarin is een geest een enorme samenleving van afzonderlijk eenvoudige processen, agents genoemd. Elke agent doet één klein ding, en geen enkele agent is op zichzelf intelligent: intelligentie komt van veel verschillende agents samen. In de woorden van Minsky komt de kracht van intelligentie voort uit onze grote verscheidenheid, niet uit één enkel, perfect principe. Newell zoekt één ontwerp met dezelfde onderdelen voor elke taak; Minsky verwacht juist veel verschillende onderdelen. In Oefening 3 plaats je een systeem tussen de twee.

        **En AI?** Het woord agent is terug in AI, voor een programma rond een language model dat zelf stappen zet, en zo'n agent kan veel meer dan een van de agents van Minsky. In [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl) kwam je *Cognitive Architectures for Language Agents* tegen: de titel leent de woorden van deze les, en de paper geeft zulke agents een werkgeheugen en langetermijngeheugens, net als Soar en ACT-R. De vragen zijn de oude: wat gaat er in het werkgeheugen, welke herinneringen blijven, en wat bepaalt de volgende stap?

        De afbeelding laat de drie ideeën naast elkaar zien:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Links: een productiesysteem. Regels passen bij het werkgeheugen, er wordt één regel gekozen, en het vuren van deze regel verandert het werkgeheugen. Midden: de onderdelen van het Common Model, met het werkgeheugen in het midden. Rechts: een samenleving van kleine agents, elk verbonden met een paar andere.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **cognitieve architectuur** | kog-nie-TIE-ve ar-gie-tek-TUUR | een vast ontwerp voor een hele geest in software, met onderdelen zoals geheugens, een manier om de volgende stap te kiezen en een manier om te leren, bedoeld om veel verschillende taken met dezelfde onderdelen te modelleren | — |
        | **production rule** | pro-DUK-sjun ROEL | een als-danregel in een regelgebaseerd systeem of een cognitieve architectuur: staan alle voorwaarden in het werkgeheugen, dan kan de regel vuren, en het dan-deel verandert wat het werkgeheugen bevat | `fits(conditions, memory)` |
        | **Society of Mind** | so-SAI-ie-tie of MAJND | de theorie van Marvin Minsky (1986) dat een geest bestaat uit veel eenvoudige processen, agents genoemd: geen enkele agent is op zichzelf intelligent, maar samen leveren de agents intelligentie op | — |
        """),
        L.watch_out("De regels voor thee in deze les zijn verzonnen, en veel eenvoudiger dan de regels van Soar of ACT-R: een echt model heeft veel meer regels, voorwaarden met variabelen, en manieren om te leren."),
        L.watch_out("Het werkgeheugen is hier het werkgeheugen van een cognitieve architectuur: de feiten die de regels kunnen zien. Het is niet het werkgeheugen van een computer, en slechts een eenvoudig model van het werkgeheugen uit de psychologie."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Eén cyclus van een productiesysteem:

    1. Bekijk elke regel: een regel past als elke voorwaarde in het werkgeheugen staat.
    2. Kies van de passende regels er één: de regel met de hoogste score, en bij een gelijke stand de eerste in de lijst.
    3. Laat de gekozen regel vuren: haal de feiten van het remove-deel uit het werkgeheugen, en zet de feiten van het add-deel erin.
    4. Begin aan de volgende cyclus, en stop als er geen regel meer past.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 voor de regel `fill kettle`, met de voorwaarden `"want tea"` en `"kettle empty"`. Het werkgeheugen is een lijst feiten, elk een string, en `in` vraagt of een waarde in een lijst staat. Voer de cel uit.
    """)
    return


@app.cell
def example_kettle():
    memory = ["want tea", "kettle empty", "cup in cupboard"]
    for condition in ["want tea", "kettle empty"]:
        print(condition, condition in memory)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Beide voorwaarden staan in het werkgeheugen, twee keer `True`, dus past `fill kettle`. Bij `boil water` is de enige voorwaarde `"kettle full"`, en het antwoord `False`: de waterkoker is nog leeg. In Oefening 1 schrijf je deze test voor elke regel; in Oefening 2 kies je tussen de passende regels.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fits():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Past de regel?

        `fits(conditions, memory)` krijgt de voorwaarden van een regel, `conditions`, een lijst feiten, en het werkgeheugen, `memory`, ook een lijst feiten. De loop `for condition in conditions` loopt de voorwaarden één voor één langs; `return False` zegt dat de regel niet past, en `return True` aan het eind zegt dat de regel wel past. Vervang de `...` door de test voor een voorwaarde die in het werkgeheugen ontbreekt.

        De check roept `fits(["want tea", "kettle empty"], ["want tea", "kettle empty", "cup in cupboard"])` aan, wat `True` moet geven. Daarna `fits(["kettle full"], ["want tea", "kettle empty", "cup in cupboard"])`, wat `False` moet geven, en `fits(["water hot", "cup on table"], ["cup on table", "water hot", "want tea"])`, wat `True` moet geven, want de volgorde van de feiten maakt niet uit. Daarna andere regels en andere werkgeheugens.
        """),
        L.task("Schrijf de test voor een voorwaarde die in het werkgeheugen ontbreekt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fits():
    box_fits = L.code_box("fits", lines=6)
    box_fits
    return (box_fits,)


@app.cell(hide_code=True)
def check_fits(box_fits):
    result_fits = L.check("fits", box_fits.value)
    result_fits
    return (result_fits,)


@app.cell(hide_code=True)
def hints_fits():
    L.hints(
        "fits",
        [
            "`condition` is de voorwaarde waar de loop is, en `memory` de lijst feiten in het werkgeheugen. `not in` vraagt of een waarde in een lijst ontbreekt: de test is of `condition` in `memory` ontbreekt.",
            "Reken na met `fits([\"kettle full\"], [\"want tea\", \"kettle empty\", \"cup in cupboard\"])`: de enige voorwaarde, `\"kettle full\"`, is geen van de drie feiten, dus hoort de functie meteen te stoppen met `False`. De check verwacht `False`.",
            "`        if ___:`",
        ],
        why="`condition not in memory` is waar voor een voorwaarde die in het werkgeheugen ontbreekt: één ontbrekende voorwaarde is genoeg voor `return False`, en alleen een regel met alle voorwaarden aanwezig komt bij `return True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_choose():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke regel mag vuren?

        `choose(fitting, scores)` krijgt de namen van de passende regels, `fitting`, een lijst strings, en een dictionary `scores` met de score van elke regel, een geheel getal vanaf 1. `best = "none"` en `top = 0` bevatten de beste regel tot nu toe en de score daarvan; de loop `for name in fitting` loopt de regels op volgorde langs. Is de test waar, dan houden `best = name` en `top = scores[name]` deze regel vast. `return best` geeft de naam van de gekozen regel, of `"none"` als er geen regel past. Vervang de `...` door de test voor een regel met een score boven de beste tot nu toe. Bij een gelijke stand hoort de eerste regel in de lijst te winnen.

        De check roept `choose(["fill kettle", "get cup"], {"fill kettle": 2, "get cup": 1})` aan, wat `"fill kettle"` moet geven. Daarna `choose(["get cup", "pour tea"], {"get cup": 1, "pour tea": 3})`, wat `"pour tea"` moet geven, en `choose([], {"pour tea": 3})`, wat `"none"` moet geven, want er past geen regel. Daarna andere regels en andere scores.
        """),
        L.task("Schrijf de test voor een regel met een score boven de beste tot nu toe."),
    ])
    return


@app.cell(hide_code=True)
def exercise_choose():
    box_choose = L.code_box("choose", lines=9)
    box_choose
    return (box_choose,)


@app.cell(hide_code=True)
def check_choose(box_choose):
    result_choose = L.check("choose", box_choose.value)
    result_choose
    return (result_choose,)


@app.cell(hide_code=True)
def hints_choose():
    L.hints(
        "choose",
        [
            "`name` is de regel waar de loop is, `scores[name]` de score daarvan, en `top` de hoogste score tot nu toe. `>` vraagt of het ene getal groter is dan het andere: de test is of de score van `name` groter is dan `top`. Een regel met dezelfde score als de beste tot nu toe is dan niet groter, dus blijft de eerste staan.",
            "Reken na met `choose([\"fill kettle\", \"get cup\"], {\"fill kettle\": 2, \"get cup\": 1})`: 2 is groter dan 0, dus wordt `fill kettle` de beste, en wordt `top` 2; 1 is niet groter dan 2, dus wint `get cup` niet. De check verwacht `\"fill kettle\"`.",
            "`        if ___:`",
        ],
        why="`scores[name] > top` is alleen waar voor een regel met een hogere score dan elke eerdere regel: de loop houdt de regel met de hoogste score over, en bij een gelijke stand de eerste. Zo kiest dit productiesysteem welke regel mag vuren.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Eén ontwerp of veel agents?

    Gebruik wat je weet over Newell en Minsky.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Een team bouwt een assistent uit veel kleine programma's: één vindt datums in een tekst, één controleert de spelling, één kiest een beleefd antwoord. Geen van de programma's kan op zichzelf een gesprek voeren, maar samen lukt het wel. Welk idee uit deze les ligt hier het dichtst bij?",
        options={
            "unified": "Een verenigde theorie van de cognitie, want één assistent doet nu veel taken",
            "right": "De society of mind van Minsky",
            "rule": "Eén production rule",
            "common": "Het Common Model of Cognition",
        },
        correct="right",
        why={
            "right": "Goed: veel kleine onderdelen, geen enkel onderdeel op zichzelf intelligent, en samen doen de onderdelen wat geen enkel onderdeel kan. Wat zou Newell in plaats daarvan zoeken?",
            "unified": "De verenigde theorie van Newell gebruikt één ontwerp met dezelfde onderdelen voor elke taak, geen menigte verschillende programma's. Welk idee ziet een geest als veel eenvoudige onderdelen?",
            "rule": "Een production rule is één als-danstap binnen een architectuur; hier werken hele programma's samen. Welk idee ziet een geest als veel eenvoudige onderdelen?",
            "common": "Het Common Model vat de gedeelde onderdelen samen van architecturen zoals Soar en ACT-R: geheugens, waarneming en motoriek. Welk idee ziet een geest als veel kleine agents?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Denken met lichaam en wereld: 4E-cognitie](/course/open/cog-4e-cognition?lang=nl) reikte de geest tot in het lichaam en de wereld; een cognitieve architectuur heeft ook waarneming en motoriek, maar legt het beslissen in regels op een werkgeheugen. In [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl) kwam je het werkgeheugen en het procedureel geheugen tegen; hier zijn het de twee helften van een productiesysteem: de feiten die de regels kunnen zien, en vaardigheden in de vorm van regels. In *Neuronen, synapsen en hersengebieden* ga je een niveau dieper, naar de cellen waaruit een brein bestaat.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_choose, result_fits):
    L.wrap_up(result_fits, result_choose, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
