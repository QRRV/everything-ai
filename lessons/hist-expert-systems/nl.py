# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-expert-systems. Route: course/route/lessen/mens.yaml. Checks, de regels en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-expert-systems", "nl")
    C = L.checks   # de regels van een computerbestelling, de engine van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl) en [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_small():
    quick_small = L.choice(
        "quick-small",
        question="SHRDLU deed het goed in de blokkenwereld. Waarom groeiden zulke programma's niet uit tot programma's voor de echte wereld?",
        options={
            "screen": "De computers van toen konden geen grotere wereld op een scherm tekenen",
            "right": "De echte wereld heeft veel meer dingen en uitzonderingen dan regels met de hand konden dekken",
            "lisp": "Lisp kon alleen met lijsten werken, en de echte wereld bestaat niet uit lijsten, dus moest elk programma opnieuw beginnen in een andere taal",
            "learned": "SHRDLU leerde van voorbeelden, en van de echte wereld waren er te weinig",
        },
        correct="right",
        why={
            "right": "In een microwereld kan een programma elk ding en elke regel kennen; daarbuiten raakten de regels op. In deze les proberen onderzoekers een andere weg: geen hele wereld, wel de kennis van één smal vakgebied.",
            "screen": "Het tekenen van de wereld was het probleem niet. Wat gebeurde er buiten de blokkenwereld met de regels die met de hand waren geschreven? Zie [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl).",
            "lisp": "Lisp was tientallen jaren de belangrijkste taal van het AI-onderzoek, en in Lisp past veel meer dan blokken. Wat raakte op toen de wereld groter werd? Zie [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl).",
            "learned": "SHRDLU leerde niets van voorbeelden: Winograd schreef de regels met de hand. Wat gebeurde er met deze regels buiten de kleine wereld? Zie [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl).",
        },
    )
    quick_small
    return (quick_small,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="Wat laat dit programma zien?\n\n```python\nn = 1\nrounds = 0\nwhile n < 20:\n    n = n * 3\n    rounds = rounds + 1\nprint(rounds, n)\n```",
        options={
            "two": "`2 9`: de loop stopt voordat `n` boven de 20 komt",
            "once": "`1 3`: de regels onder `while` lopen één keer, zoals onder `if`",
            "right": "`3 27`: de test wordt voor elke ronde gecontroleerd, en 9 is nog kleiner dan 20",
            "forever": "Niets: de loop stopt nooit, want `n < 20` wordt alleen aan het begin gecontroleerd en blijft daarna `True`",
        },
        correct="right",
        why={
            "right": "Voor elke ronde controleert `while` of `n < 20` waar is: 1, 3 en 9 zijn kleiner dan 20, dus lopen er drie rondes, en eindigt `n` op 27. In deze les gaat een `while`-loop ronde na ronde door, tot een ronde niets nieuws vindt.",
            "two": "`while` controleert de test voor een ronde, niet tijdens de ronde. Is `n < 20` nog `True` als `n` 9 is? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "once": "Anders dan `if` gaat `while` na elke ronde terug naar de test. Hoe vaak is `n < 20` `True`? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "forever": "`while` controleert de test opnieuw voor elke ronde, en `n` groeit elke keer. Wanneer wordt `n < 20` `False`? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Na de eerste AI-winter gooiden onderzoekers het roer om. Het nieuwe doel was een programma dat één smal vakgebied goed kent, in plaats van een programma dat van alles een beetje weet. Zo'n vakgebied is het terrein van een specialist, zoals welke bacteriën een infectie veroorzaken, of welke onderdelen in een computerbestelling horen. Zulke programma's waren de eerste AI waar bedrijven voor betaalden, en in de jaren tachtig maakten deze programma's van AI een bedrijfstak. Hetzelfde idee draait nog steeds in elk programma dat regels van mensen toepast, zoals de controles op een belastingaangifte of de regels van een spel. In deze les bouw je zelf het hart van zo'n programma: regels die andere regels laten vuren.

    **Een voorbeeld uit het dagelijks leven.** Een goede monteur hoort een motor en weet wat er mis is. Vraag hoe, en je krijgt regels: "als het klikt wanneer je de auto start, en de lampen zijn zwak, dan is de accu leeg." Schrijf genoeg van zulke regels op: kan een computer dan het werk van de monteur doen?
    """)
    return


@app.cell(hide_code=True)
def predict_mycin():
    guess_mycin = L.guess(
        "mycin",
        question="MYCIN, een programma uit de jaren zeventig, gaf artsen advies bij ernstige infecties: welke bacteriën waarschijnlijk de oorzaak waren, en welk antibioticum te geven. In een test uit 1979 beoordeelden experts het advies van MYCIN en van vijf artsen van de medische faculteit van Stanford. Hoe deed MYCIN het?",
        options={
            "worse": "Slechter dan alle vijf: regels op papier kunnen niet tippen aan de ervaring van een arts",
            "middle": "Ergens in het midden: beter dan sommige artsen en slechter dan andere",
            "right": "Beter dan alle vijf de artsen",
            "equal": "Even goed als de beste van de vijf en niet beter, want de regels kwamen van artsen zoals deze vijf",
        },
        reveal="**Beter dan alle vijf de artsen.** De experts vonden het advies van MYCIN in 65 procent van de gevallen acceptabel, en het advies van de vijf artsen in 42,5 tot 62,5 procent. En toch is MYCIN nooit in een ziekenhuis gebruikt. In deze les ontdek je hoe zo'n programma werkt, en waarom goed advies niet genoeg was.",
    )
    guess_mycin
    return (guess_mycin,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Kennis van één vakgebied.** In [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl) zag je dat programma's die in een kleine wereld schitterden, niet uitgroeiden tot programma's voor de echte wereld. Onderzoekers van Stanford University probeerden een andere weg. Vanaf het midden van de jaren zestig bouwden Edward Feigenbaum, Bruce Buchanan, Joshua Lederberg en Carl Djerassi DENDRAL, een programma dat uitzocht welk molecuul een scheikundige had, aan de hand van het patroon van een massaspectrometer, een apparaat dat de stukjes van een molecuul weegt. DENDRAL heet vaak het eerste expertsysteem: de kracht zat niet in slim redeneren in het algemeen, maar in wat het programma van scheikunde wist.

        **MYCIN.** Begin jaren zeventig schreef Edward Shortliffe MYCIN op Stanford, als proefschrift. MYCIN stelde vragen over de patiënt, zocht uit welke bacteriën waarschijnlijk een ernstige infectie veroorzaakten, en adviseerde een antibioticum, met een dosis die paste bij hoe zwaar de patiënt was. De kennis zat in ongeveer 600 regels van de vorm "als ..., dan ...", opgeschreven samen met artsen. Geneeskunde is zelden zeker, dus kreeg elke conclusie een *certainty factor*: een getal van −1 (zeker onwaar) tot +1 (zeker waar).

        **Regels en een engine.** In MYCIN stonden de regels los van het programma dat de regels toepaste, en deze scheiding werd de vorm van elk **expertsysteem**: een programma dat advies geeft in één smal vakgebied, met aan de ene kant regels die samen met menselijke experts zijn opgeschreven, en aan de andere kant een **inference engine**. De engine past de regels toe op de feiten van één geval. Staan alle voorwaarden van een regel bij de bekende feiten, dan vuurt de regel, en wordt de conclusie een nieuw feit. Een nieuw feit kan een andere regel laten vuren, dus gaat de engine opnieuw door de regels, ronde na ronde, tot een ronde niets nieuws vindt. De engine zelf weet niets van geneeskunde, dus werkt dezelfde engine ook met de regels van een ander vakgebied.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **XCON en de bloeitijd.** Expertsystemen werden een bedrijfstak met XCON, waar John McDermott van Carnegie Mellon University in 1978 mee begon voor de computermaker DEC. Klanten bestelden VAX-computers naar eigen wens, en XCON koos de onderdelen van elk systeem. Vanaf 1980 werd XCON gebruikt in de fabriek van DEC in Salem, New Hampshire. Tegen 1986 had XCON 80.000 bestellingen verwerkt, 95 tot 98 procent goed, en bespaarde het DEC zo'n 25 miljoen dollar per jaar. Overal begonnen bedrijven expertsystemen te bouwen. In 1982 begon Japan met het Fifth Generation-project, dat liep tot 1994 en ongeveer 57 miljard yen kostte, zo'n 320 miljoen dollar: computers die in logica redeneren, met veel processors tegelijk aan het werk. Groot-Brittannië antwoordde met het onderzoeksprogramma Alvey (1984 tot 1990), Europa met ESPRIT en de Verenigde Staten met het Strategic Computing Initiative.

        **De bottleneck.** De regels moesten uit de hoofden van experts komen, en dat ging langzaam. Experts weten vaak wat te doen zonder te kunnen zeggen waarom, en elke regel moest met de hand worden gevonden, opgeschreven en getest. Dit werd bekend als de **knowledge acquisition bottleneck**. Duizenden regels waren ook moeilijk bij te houden: in 1987 had XCON ongeveer 6200 regels en was het systeem lastig te onderhouden, en in 1989 had XCON er meer dan 10.000. MYCIN is, ondanks het goede advies, nooit in de praktijk gebruikt: het programma stond op zichzelf, een arts moest elk antwoord intypen, en dat was nog voor de personal computer er was. Aan het eind van de jaren tachtig was de bloeitijd voorbij, en het Fifth Generation-project eindigde zonder het commerciële succes waarop Japan had gehoopt.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **expertsysteem** | | een programma dat advies geeft in één smal vakgebied, door regels toe te passen, opgeschreven samen met menselijke experts | |
        | **inference engine** | IN-fe-rens EN-dzjin | het deel van een expertsysteem dat de regels toepast op de bekende feiten: de engine laat elke regel vuren waarvan alle voorwaarden bekend zijn, ronde na ronde, tot er niets nieuws meer uitkomt | `chain` |
        | **knowledge acquisition bottleneck** | NOL-litsj ek-wie-ZI-sjun BOT-tel-nek | de trage stap om kennis uit de hoofden van experts te halen en in regels te zetten | |
        | `not in` | | `True` als een item in een lijst ontbreekt, het omgekeerde van `in` | `"wifi" not in ["antenna"]` geeft `True` |
        """),
        L.watch_out("Een inference engine heeft niets te maken met inference in machine learning, waar het woord betekent: een getraind model laten draaien om een antwoord te krijgen. Hier betekent inference: conclusies trekken uit regels en feiten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een klein expertsysteem in Python, voor een computerbestelling zoals bij XCON:

    1. Schrijf elke regel als dictionary: onder `"if"` een lijst met voorwaarden, onder `"then"` de conclusie.
    2. Houd de feiten van één bestelling bij in een lijst, zoals `["graphics_card", "wifi"]`.
    3. Een regel kan vuren als elke voorwaarde in de lijst met feiten staat: één ontbrekende voorwaarde is genoeg voor nee.
    4. Ga alle regels langs, en zet de conclusie van elke regel die kan vuren bij de feiten, tenzij de conclusie er al staat.
    5. Doe dat opnieuw, ronde na ronde, tot een ronde niets nieuws toevoegt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel heeft twee regels over een printer: een printer heeft een printerkabel nodig, en een printerkabel een vrije poort. In de bestelling zit een printer. Eén `for`-loop gaat één keer door de regels, en zet de conclusie erbij van elke regel waarvan de ene voorwaarde bekend is. Voer de cel uit.
    """)
    return


@app.cell
def example_printer():
    rules = [
        {"if": ["printer_cable"], "then": "free_port"},
        {"if": ["printer"], "then": "printer_cable"},
    ]
    facts = ["printer"]
    for rule in rules:
        condition = rule["if"][0]
        if condition in facts:
            facts.append(rule["then"])
    print(facts)
    return (facts,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De feiten zijn `['printer', 'printer_cable']`. De eerste regel heeft `printer_cable` nodig, en dat feit stond er nog niet toen de loop bij deze regel was: het kwam van de tweede regel. Eén ronde is niet genoeg, dus moet een engine opnieuw door de regels, tot een ronde niets toevoegt. In oefening 1 schrijf je de test voor een regel met meer dan één voorwaarde; in oefening 2 de rondes.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fire():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Kan deze regel vuren?

        Een regel kan vuren als alle voorwaarden bekend zijn. `can_fire(rule, facts)` gaat de voorwaarden van `rule` langs met `for condition in rule["if"]:`, en geeft `False` terug zodra één voorwaarde ontbreekt in `facts`. Vindt de loop geen ontbrekende voorwaarde, dan geeft de functie `True` terug. Vervang de `...` door de test.

        De check roept `can_fire({"if": ["big_case", "graphics_card"], "then": "extra_fan"}, ["graphics_card", "big_case"])` aan, en het antwoord moet `True` zijn: allebei de voorwaarden zijn bekend. Met alleen `["graphics_card"]` als feiten is het antwoord `False`. Daarna komen de andere regels van een computerbestelling, met andere feiten.
        """),
        L.task("Schrijf de test: ontbreekt `condition` in `facts`?"),
    ])
    return


@app.cell(hide_code=True)
def exercise_fire():
    box_fire = L.code_box("fire", lines=6)
    box_fire
    return (box_fire,)


@app.cell(hide_code=True)
def check_fire(box_fire):
    result_fire = L.check("fire", box_fire.value)
    result_fire
    return (result_fire,)


@app.cell(hide_code=True)
def hints_fire():
    L.hints(
        "fire",
        [
            "`condition` is één voorwaarde uit de lijst `rule[\"if\"]`, zoals `\"big_case\"`. De test moet `True` zijn als deze `condition` ontbreekt in de lijst met feiten.",
            "`in` controleert of een item in een lijst staat, en geeft `True` of `False`. Hier heb je het omgekeerde nodig: eerst `not`, dan `in`, zoals in de tabel met nieuwe woorden.",
            "`        if condition ___:`",
        ],
        why="`if condition not in facts:` is `True` bij een voorwaarde die ontbreekt. De functie stopt met `False` bij de eerste ontbrekende voorwaarde; pas na de hele loop komt de functie bij `return True`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chain():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Ronde na ronde

        Nu de inference engine. In elke ronde gaat `chain(rules, facts)` alle regels langs met `for rule in rules:`, en zet de conclusie van elke regel die kan vuren, en nog niet bekend is, bij `facts`. `found` telt hoeveel nieuwe feiten een ronde oplevert. De `while`-loop moet doorgaan zolang de vorige ronde iets vond; `found` begint op 1, dus loopt de eerste ronde altijd. Vervang de `...` door de test. De functie mag `can_fire` gebruiken, de versie van de course van je functie uit oefening 1.

        De check roept `chain(rules, ["graphics_card", "wifi"])` aan, met de vier regels uit de afbeelding van oefening 1 als `rules`. Het antwoord moet `["graphics_card", "wifi", "big_power_supply", "antenna", "big_case", "extra_fan"]` zijn. Daarna komen andere bestellingen, en de regels in een andere volgorde.
        """),
        L.task("Schrijf de test van de `while`-loop: vond de vorige ronde een nieuw feit?"),
    ])
    return


@app.cell(hide_code=True)
def exercise_chain():
    box_chain = L.code_box("chain", lines=10)
    box_chain
    return (box_chain,)


@app.cell(hide_code=True)
def check_chain(box_chain):
    result_chain = L.check("chain", box_chain.value)
    result_chain
    return (result_chain,)


@app.cell(hide_code=True)
def hints_chain():
    L.hints(
        "chain",
        [
            "`found` telt de nieuwe feiten van de vorige ronde. De loop moet doorgaan zolang `found` meer dan nul is, en stoppen na een ronde zonder nieuw feit.",
            "Aan het begin is `found` gelijk aan 1, dus loopt de eerste ronde. Na een ronde zonder nieuwe feiten is `found` gelijk aan 0. Welke vergelijking is `True` bij 1, 2 of 3, en `False` bij 0?",
            "`    while found ___:`",
        ],
        why="`while found > 0:` gaat door zolang de vorige ronde een feit toevoegde. De rondes van de bestelling van de les leveren eerst twee feiten op, daarna één, nog eens één en ten slotte geen: na de vierde ronde stopt de loop.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bottleneck():
    mo.md(r"""
    ### Oefening 3. Waarom de bloeitijd ophield

    Goed advies, en toch moeilijk vol te houden.
    """)
    return


@app.cell(hide_code=True)
def choice_bottleneck_cell():
    choice_bottleneck = L.choice(
        "bottleneck",
        question="In 1989 had XCON meer dan 10.000 regels, en MYCIN had zo'n 600 regels nodig voor één deel van de geneeskunde. Waarom waren expertsystemen zo moeilijk te bouwen en bij te houden?",
        options={
            "right": "Elke regel moest uit het hoofd van een expert komen, en met de hand worden opgeschreven en getest",
            "slow": "De computers van de jaren tachtig waren te traag om meer dan een paar honderd regels langs te gaan",
            "learned": "De regels leerden van te weinig voorbeelden, en maakten daardoor bij elk nieuw geval weer dezelfde fouten, telkens opnieuw",
            "lisp": "Regels konden alleen in Lisp worden geschreven, en weinig mensen kenden Lisp",
        },
        correct="right",
        why={
            "right": "Experts weten vaak wat te doen zonder te kunnen zeggen waarom, en elke regel van de duizenden moest worden gevonden, opgeschreven en naast de andere regels gelegd. Dat is de knowledge acquisition bottleneck; later vonden systemen die leren van data een weg eromheen.",
            "slow": "XCON ging voor elke bestelling de duizenden regels langs, en had tegen 1986 al 80.000 bestellingen verwerkt. Waar kwam elke regel vandaan?",
            "learned": "Expertsystemen leerden niets van voorbeelden: mensen schreven elke regel. Wat kostte dat als een vakgebied duizenden regels nodig had?",
            "lisp": "Expertsystemen werden in Lisp en in andere talen geschreven: XCON in een taal met de naam OPS5. Wat moest er gebeuren voordat iemand een regel kon opschrijven?",
        },
    )
    choice_bottleneck
    return (choice_bottleneck,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De gouden jaren: LISP, microwerelden en SHRDLU](/course/open/hist-golden-years?lang=nl) werkten regels in een wereld die klein genoeg was om met regels te dekken; in deze les verlieten de regels de microwereld, gingen aan het werk in één smal vakgebied, en werden een bedrijfstak. Met wat je leerde in [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl) schreef je de rondes van een inference engine. In de volgende les, *Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later*, kiest AI weer de andere weg: netwerken die leren van voorbeelden, in plaats van regels die mensen opschrijven.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_bottleneck, result_chain, result_fire):
    L.wrap_up(result_fire, result_chain, choice_bottleneck)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
