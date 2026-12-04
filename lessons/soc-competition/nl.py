# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-competition. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-competition", "nl")
    C = L.checks   # undercut, punish en play, de markt van twee winkels van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Een investeringsgolf of een bubbel?](/course/open/soc-ai-bubble?lang=nl) en [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_circular():
    quick_circular = L.choice(
        "quick-circular",
        question="Nvidia investeert in OpenAI, en OpenAI koopt met dat geld chips bij Nvidia. Wat voor deal is dat?",
        options={
            "fair": "Een gewone ruil: elke kant krijgt waarvoor het betaalt",
            "right": "Een circulaire deal: het geld van Nvidia komt als omzet terug bij Nvidia",
            "merger": "Een fusie: de twee bedrijven worden één",
            "loan": "Een lening: OpenAI moet het geld binnen een jaar met rente terugbetalen, want tot dan blijven de chips van Nvidia",
        },
        correct="right",
        why={
            "right": "Goed: het geld gaat van Nvidia naar OpenAI en komt als omzet terug bij Nvidia. Wat zou een toezichthouder op de mededinging willen weten als een groot bedrijf zo een lab aan zich bindt?",
            "fair": "Beide kanten krijgen iets, alleen is het geld voor Nvidia het eigen geld, terug als omzet. Hoe heet zo'n deal? Zie [Een investeringsgolf of een bubbel?](/course/open/soc-ai-bubble?lang=nl).",
            "merger": "De twee bedrijven blijven gescheiden; alleen geld gaat heen en weer. Wat gebeurt er met het geld van de investering van Nvidia? Zie [Een investeringsgolf of een bubbel?](/course/open/soc-ai-bubble?lang=nl).",
            "loan": "Een investering is geen lening: Nvidia krijgt een belang in OpenAI, geen belofte van terugbetaling. Wat gebeurt er met het geld van de investering van Nvidia? Zie [Een investeringsgolf of een bubbel?](/course/open/soc-ai-bubble?lang=nl).",
        },
    )
    quick_circular
    return (quick_circular,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="`price = 10`, dan `while price > 4: price = price - 2`, dan `print(price)`. Wat print de code?",
        options={
            "six": "`6`: de loop stopt een ronde te vroeg",
            "right": "`4`: na 10, 8 en 6 is de voorwaarde `price > 4` `False`",
            "two": "`2`: de loop draait nog één keer na 4",
            "ten": "`10`: een `while`-loop toetst de voorwaarde alleen aan het begin, en niets in de loop kan deze toets nog veranderen",
        },
        correct="right",
        why={
            "right": "Goed: de loop gaat door zolang `price > 4` `True` is: 10, 8, 6, en bij 4 stopt de loop. Welke voorwaarde houdt in deze les een spel van prijzen gaande?",
            "six": "Bij 6 is `price > 4` nog `True`, en de loop draait nog een keer. Wanneer wordt `price > 4` `False`? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "two": "Bij 4 is `price > 4` `False`, en de loop stopt zonder nog 2 af te trekken. Wanneer toetst de loop de voorwaarde? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "ten": "Een `while`-loop toetst de voorwaarde aan het begin van elke ronde, en `price = price - 2` verandert `price` elke keer. Wanneer wordt `price > 4` `False`? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Een investeringsgolf of een bubbel?](/course/open/soc-ai-bubble?lang=nl) gaven een paar bedrijven honderden miljarden dollars uit aan AI, en ging geld rond in circulaire deals tussen chipmakers, clouds en labs. Wie houdt zo'n markt open? Het mededingingsrecht vraagt of bedrijven elkaar in toom houden, of dat een paar bedrijven de rest aan zich binden. In deze les zie je hoe toezichthouders kijken naar belangen in AI-labs en naar het inhuren van het hele team van een startup, hoe prijsalgoritmen prijzen hoog kunnen houden zonder enige afspraak, en hoe een platform de eigen producten vooraan kan zetten. Met de while-loop van [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl) laat je twee prijsregels tegen elkaar spelen, ronde na ronde.

    **Een voorbeeld uit het dagelijks leven.** Twee tankstations staan tegenover elkaar aan een weg. Verlaagt het ene station de prijs, dan volgt het andere nog dezelfde dag, en wint het eerste niets. Beide stations weten dat, en geen van beide begint. Niemand sprak iets af, en de prijs blijft hoog.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_stations = L.guess(
        "stations",
        question="Vanaf 2017 konden tankstations in Duitsland software kopen om de eigen prijzen te bepalen. Een studie uit 2024 vergeleek de marges van de stations voor en na de software. Wat gebeurde er met de marges in plaatsen met twee stations? Antwoord voordat je verder leest.",
        options={
            "fell": "De marges daalden, want de software concurreerde harder dan mensen",
            "right": "De marges stegen, alleen waar beide stations de software gebruikten",
            "one": "De marges stegen overal waar één station de software gebruikte",
            "flat": "De marges bleven gelijk, want de brandstofprijs volgt de olieprijs en laat een station bijna geen ruimte voor een eigen prijs",
        },
        reveal="**De marges stegen, alleen waar beide stations de software gebruikten.** Volgens de studie van Stephanie Assad en drie collega's stegen de marges alleen bij stations met een concurrent in de buurt, en in markten van twee of drie stations alleen als elk station de software gebruikte.",
    )
    guess_stations
    return (guess_stations,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Mededingingsrecht.** Het **mededingingsrecht** bevat de regels voor open concurrentie op markten: bedrijven mogen geen prijzen afspreken of klanten verdelen, een bedrijf met een machtspositie mag deze positie niet misbruiken, en een toezichthouder kan een fusie tegenhouden als de concurrentie eronder lijdt. Een geheime afspraak over prijzen heet een **kartel**. In de EU handhaaft de Europese Commissie deze regels, in Nederland de ACM, de Autoriteit Consument & Markt, in de VS de Federal Trade Commission (FTC) en het ministerie van Justitie (DOJ), en in het Verenigd Koninkrijk de Competition and Markets Authority (CMA). AI brengt drie vragen: banden tussen grote techbedrijven en AI-labs, algoritmen voor prijzen, en platforms met een rangorde voor de eigen producten. Hieronder staat de stand van december 2026; deze les geeft geen juridisch advies.

        **Partnerschappen.** Microsoft investeerde vanaf 2019 in OpenAI, en Amazon en Alphabet investeerden in Anthropic. De labs krijgen geld en compute, vaak als tegoed voor de cloud van de investeerder, en besteden een groot deel ervan weer bij de investeerder; de labs blijven zelfstandige bedrijven. In januari 2025 publiceerde de staf van de FTC een studie van deze drie partnerschappen. De studie zag drie risico's: de partnerschappen kunnen de toegang tot compute en technisch talent beïnvloeden, overstappen naar een andere cloud wordt duurder voor de labs, en de cloudbedrijven krijgen toegang tot gevoelige informatie over de labs.

        **Acqui-hires.** Bij een **acqui-hire** neemt een groot bedrijf de oprichters en het grootste deel van het team van een startup in dienst, vaak met een licentie op de technologie, in plaats van het bedrijf te kopen. De startup blijft een zelfstandig bedrijf, en zo is de deal formeel geen fusie en begint de gewone toetsing van een fusie misschien nooit. Sinds 2024 sloten de grootste bedrijven in AI er een paar:

        | Wanneer | Bedrijf | Startup | De deal |
        |---|---|---|---|
        | maart 2024 | Microsoft | Inflection | nam de twee oprichters en bijna het hele team in dienst; ongeveer 650 miljoen dollar voor een licentie |
        | augustus 2024 | Google | Character.AI | een licentie, en nam de oprichters in dienst |
        | juni 2025 | Meta | Scale AI | meer dan 14 miljard dollar voor 49% van het bedrijf; de CEO ging naar Meta |
        | juli 2025 | Google | Windsurf | 2,4 miljard dollar voor een licentie; nam de CEO en een onderzoeksteam in dienst |
        | december 2025 | Nvidia | Groq | 20 miljard dollar voor een licentie; nam de oprichter en de president in dienst |

        In september 2024 besloot de Britse CMA dat het inhuren van het team van Inflection door Microsoft toch als fusie telde, en keurde de CMA de fusie goed: Inflection was geen sterke concurrent van Copilot of ChatGPT. Over de deal met Groq zei Nvidia dat het niet om de overname van het bedrijf ging. In februari 2026 vroegen drie Amerikaanse senatoren de DOJ en de FTC om zulke deals streng te bekijken: grote bedrijven halen het beste talent en een licentie op de technologie weg bij kleinere concurrenten, en laten de rest achter. Een paar weken eerder had de voorzitter van de FTC gezegd dat de FTC acqui-hires zou onderzoeken.

        **Samenspannende algoritmen.** Steeds meer bedrijven laten software de prijzen bepalen. Bij **algoritmische collusie** leiden de prijsalgoritmen van concurrenten tot hogere prijzen, alsof de bedrijven de prijzen hadden afgesproken. Dat kan op twee manieren. Bij de eerste manier gebruiken veel bedrijven dezelfde software, als de naaf van een wiel met de bedrijven als spaken. In januari 2016 keek het Hof van Justitie van de EU in de zaak Eturas naar een boekingssysteem voor reisbureaus in Litouwen: de beheerder stuurde de reisbureaus een bericht met een maximum van 3% voor kortingen, en bouwde de grens daarna in het systeem in. Volgens het Hof mag een toezichthouder aannemen dat reisbureaus met kennis van het bericht meededen aan het kartel, tenzij een reisbureau publiek afstand nam, het bericht meldde of grotere kortingen bleef geven. In de VS stelde de DOJ dat RealPage voor het advies aan verhuurders over huren steunde op niet-openbare, gevoelige informatie van concurrerende verhuurders. In november 2025 ging RealPage akkoord met een schikking, nog onder voorbehoud van goedkeuring door een rechter: het advies mag geen niet-openbare gegevens van concurrenten meer gebruiken, de modellen mogen alleen trainen op gegevens van minstens 12 maanden oud, en functies om prijsverlagingen af te remmen moeten weg.

        Bij de tweede manier deelt niemand iets: de algoritmen leren uit zichzelf om niet te concurreren. In 2020 lieten Emilio Calvano en drie collega's twee programma's met reinforcement learning de prijzen van twee winkels bepalen. De programma's leerden beide prijzen hoog te houden, en een prijsverlaging te beantwoorden met een paar rondes lage prijzen, zonder ooit te communiceren. De studie van de Duitse tankstations wijst dezelfde kant op: de marges stegen alleen waar elk station in een kleine markt zulke software gebruikte. Het mededingingsrecht verbiedt afspraken, en deze algoritmen spraken niets af; of dit tegen de wet ingaat is nog onduidelijk.

        **Waarom een prijs hoog kan blijven.** In elke ronde kan een winkel de prijs een beetje verlagen en alle kopers winnen. Beantwoordt de concurrent elke verlaging direct met een ronde op de kostprijs, dan wint een verlaging één ronde en kost de verlaging de ronde erna. Beide winkels houden de hoge prijs zolang verlagen niet loont, zonder één woord tussen de winkels. De prijs van een concurrent nadoen mag; de prijs afspreken mag niet.

        **Self-preferencing.** Bij **self-preferencing** toont een platform de eigen producten of diensten gunstiger dan de producten of diensten van concurrenten. In juni 2017 legde de Europese Commissie Google een boete op van 2,42 miljard euro, omdat Google de eigen prijsvergelijker voortrok in de zoekresultaten: de eigen resultaten van Google stonden bovenaan, in kaders met afbeeldingen, terwijl prijsvergelijkers van concurrenten als blauwe links verschenen; algoritmen konden deze links omlaag duwen, gemiddeld tot pagina vier. In september 2024 bevestigde het Hof van Justitie de boete definitief: volgens het Hof discrimineerde Google, en viel het gedrag buiten gewone concurrentie op kwaliteit. De Digital Markets Act van de EU verbiedt de grootste platforms, de poortwachters, om de eigen diensten voor te trekken, en in juli 2026 gaf de Commissie Google onder deze wet een boete van 890 miljoen euro, waarvan 460 miljoen omdat Google de eigen diensten opvallender toonde in de zoekresultaten, zoals winkelen, hotels en vervoer. Dezelfde vraag speelt bij AI-assistenten met aanbevelingen voor producten: welke producten komen eerst?

        **Wat het betekent.** Partnerschappen en acqui-hires laten de grootste bedrijven labs, compute en mensen aan zich binden zonder een fusie met een toetsing vooraf. Gedeelde en lerende prijsalgoritmen kunnen prijzen hoog houden zonder de afspraak waar de wet naar zoekt. En een platform met eigen producten kan het speelveld scheef zetten. Toezichthouders passen de eigen middelen per zaak aan, en zo verdient elk feit een datum.

        **Van onderzoek naar code.** De course maakt van het prijsspel drie functies, in een markt van twee winkels. Een stuk kost 4 euro, een koper betaalt hoogstens 10, en de 100 kopers van een ronde gaan allemaal naar de goedkoopste winkel, of verdelen zich gelijk bij dezelfde prijs. In elke ronde kiest elke winkel een prijs uit de prijzen van de vorige ronde. `undercut` is een regel voor concurrentie: één euro onder de concurrent, nooit onder de kostprijs. `punish` is een regel om te volgen en te straffen: de hoge prijs na een ronde met gelijke prijzen, de kostprijs na een ronde zonder. En `play` laat twee regels tegen elkaar spelen, ronde na ronde.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Twee spellen van acht rondes. Boven verlagen beide winkels steeds de prijs: vanaf 10 euro elke ronde één euro lager, tot beide winkels in ronde 7 de kostprijs van 4 bereiken en niets meer verdienen; over de acht rondes verdient elke winkel 1.050 euro. Onder straffen beide winkels, en begint winkel A bij 9 om in ronde 1 alle kopers te winnen. In ronde 2 vragen beide winkels de kostprijs, en vanaf ronde 3 vragen beide weer 10. Winkel A verdient 2.300 euro en winkel B 1.800, terwijl zonder de verlaging beide 2.400 hadden verdiend. De verlaging loonde niet.

        **De gegevens in code.** `C.COST` is `4`, `C.HIGH` is `10` en `C.CUSTOMERS` is `100`. `C.profit(mine, theirs)` geeft de winst van een winkel in één ronde, uit de eigen prijs en de prijs van de concurrent: `(mine - C.COST) * C.CUSTOMERS` voor de goedkoopste winkel, de helft daarvan bij dezelfde prijs, en `0` voor de duurste winkel. `C.totals(prices)` telt de winst van winkel A en winkel B over een spel op.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **acqui-hire** | EK-wie-hai-er | een deal waarbij een groot bedrijf de oprichters en het grootste deel van het team van een startup in dienst neemt, vaak met een licentie, in plaats van het bedrijf te kopen | |
        | **algoritmische collusie** | al-goo-RIT-mie-se kol-LUU-zie | hogere prijzen door de prijsalgoritmen van concurrenten, alsof de bedrijven de prijzen hadden afgesproken: via gedeelde software, of doordat de algoritmen leren niet te concurreren | `play(C.punish, C.punish, 9, 10, 8)` |
        | **self-preferencing** | self-PREF-e-ren-sing | een platform toont de eigen producten of diensten gunstiger dan de producten of diensten van concurrenten | |
        """),
        L.watch_out("De markt van de course is speelgoed: twee winkels, één product, hele euro's, en kopers met altijd de goedkoopste winkel als keuze. Echte markten hebben meer verkopers, kopers met een vaste winkel, en veranderende kosten, en zo ziet een echte prijsoorlog of een echte wapenstilstand er minder netjes uit."),
        L.watch_out("Hoge prijzen alleen bewijzen geen collusie: kosten, vraag of een tekort kunnen prijzen ook opdrijven. En de prijs van een concurrent nadoen mag; de prijs afspreken mag niet."),
        L.watch_out("De deals in de tabel verschillen: een licentie en een team, of een belang van 49%. De bedragen komen uit de pers en uit de brief van de senatoren, en de bedrijven bevestigden niet elk bedrag."),
        L.watch_out("Zaken lopen door: de schikking met RealPage moet nog langs een rechter, en Google kan in beroep gaan tegen de boete van juli 2026. Deze les geeft de stand van december 2026 en geen juridisch advies."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo kijk je naar een deal of een markt zoals een toezichthouder op de mededinging:

        1. Vraag wie de zeggenschap krijgt: via een fusie, een belang, een team of een licentie.
        2. Vraag wat het grote bedrijf wint: compute, gegevens, mensen, of één concurrent minder.
        3. Vraag bij prijzen wie de prijzen bepaalt, met welke gegevens, en of concurrenten dezelfde software delen.
        4. Vraag wat er gebeurt met een bedrijf na een prijsverlaging: straft een concurrent direct?
        5. Vraag bij een platform of het platform de eigen producten boven de producten van concurrenten zet.
        6. Geef elk juridisch feit een datum, want zaken en wetten veranderen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Waarom zou een winkel de prijs niet verlagen? De cel rekent de winst van één ronde uit voor drie paren prijzen: beide op 10, winkel A op 9 tegen 10, en andersom. Dan de winst als beide winkels de kostprijs vragen. Dan vergelijkt de cel een verlaging met een ronde straf erna met twee rustige rondes. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.profit(10, 10), C.profit(9, 10), C.profit(10, 9))
    print(C.profit(4, 4))
    print(C.profit(9, 10) + C.profit(4, 4), 2 * C.profit(10, 10))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `300` is de winst van elke winkel als beide 10 vragen: 50 kopers met 6 euro boven de kostprijs. Een verlaging naar 9 wint alle 100 kopers met 5 euro boven de kostprijs, `500`, en laat de concurrent `0` over. Op de kostprijs verdienen beide `0`. Een verlaging met één ronde straf erna geeft zo `500`, tegenover `600` voor twee rondes op 10: tegen een straffende concurrent loont verlagen niet. In Oefening 1 verlaagt de regel `undercut` toch de prijs; in Oefening 2 beantwoordt `punish` een verlaging; in Oefening 3 laat `play` de regels elkaar ontmoeten.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_undercut():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een regel voor concurrentie

        `undercut(mine, theirs)` is een regel voor concurrentie. De regel geeft de prijs van een winkel in de volgende ronde, uit `mine`, de eigen prijs in de laatste ronde, en `theirs`, de prijs van de concurrent in de laatste ronde. De regel vraagt één euro minder dan `theirs`, om alle kopers te winnen, en nooit minder dan de kostprijs van een stuk: daaronder kost elke verkoop geld. Het vak kent deze kostprijs als `COST`. `max(x, y)` geeft het grootste van twee getallen, en zo komt `max(..., COST)` nooit onder `COST`. Vervang de `...` door de prijs één euro onder de prijs van de concurrent.

        De check roept `undercut(10, 10)` aan, en dat moet `9` geven. Daarna `undercut(10, 4)`, dat `4` moet geven. Daarna volgen meer gevallen, onder andere met een concurrent onder de kostprijs.
        """),
        L.task("Laat `undercut` één euro minder vragen dan de concurrent, en nooit minder dan `COST`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_undercut():
    box_undercut = L.code_box("undercut", lines=3)
    box_undercut
    return (box_undercut,)


@app.cell(hide_code=True)
def check_undercut(box_undercut):
    result_undercut = L.check("undercut", box_undercut.value)
    result_undercut
    return (result_undercut,)


@app.cell(hide_code=True)
def hints_undercut():
    L.hints(
        "undercut",
        [
            "`theirs` is de laatste prijs van de concurrent, en de regel moet één euro minder vragen. `max(x, y)` geeft het grootste van `x` en `y`: `max(3, COST)` is `4`. Welk getal ligt één euro onder `theirs`?",
            "Reken het na: de concurrent vroeg 10, en één euro minder is 9, boven de kostprijs van 4. Een verborgen geval is `undercut(10, 3)`: de concurrent zit onder de kostprijs, en één euro minder zou 2 zijn; het antwoord moet `4` zijn.",
            "`    return max(theirs ___ 1, COST)`",
        ],
        why="`theirs - 1` ligt één euro onder de concurrent, en `max(theirs - 1, COST)` houdt deze prijs op de kostprijs of erboven; twee winkels met deze regel gaan zo ronde na ronde onder elkaar, tot beide winkels de kostprijs bereiken.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_punish():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een regel om te volgen en te straffen

        `punish(mine, theirs)` is een regel om te volgen en te straffen. Vroegen beide winkels in de laatste ronde dezelfde prijs, dan vraagt de regel `HIGH`, het meeste wat een koper betaalt: 10 euro. Verschilden de prijzen, dan verlaagde iemand de prijs, en straft de regel met één ronde op `COST`, waar niemand iets verdient. De winkel met de verlaging vraagt ook `COST`: zo zijn beide prijzen na één ronde weer gelijk, en gaan beide regels samen terug naar `HIGH`. Vervang de `...` door een voorwaarde, waar als `mine` en `theirs` gelijk zijn.

        De check roept `punish(10, 10)` aan, en dat moet `10` geven. Daarna `punish(10, 9)`, dat `4` moet geven. Daarna volgen meer gevallen, onder andere met een ronde met beide winkels op de kostprijs.
        """),
        L.task("Laat `punish` `HIGH` vragen na een ronde met gelijke prijzen, en `COST` na een ronde zonder."),
    ])
    return


@app.cell(hide_code=True)
def exercise_punish():
    box_punish = L.code_box("punish", lines=5)
    box_punish
    return (box_punish,)


@app.cell(hide_code=True)
def check_punish(box_punish):
    result_punish = L.check("punish", box_punish.value)
    result_punish
    return (result_punish,)


@app.cell(hide_code=True)
def hints_punish():
    L.hints(
        "punish",
        [
            "`mine` is de laatste prijs van je winkel en `theirs` de laatste prijs van de concurrent. Een vergelijking geeft `True` of `False`, zoals `price > 4`. Welke vergelijking is `True` als beide prijzen gelijk waren?",
            "Reken het na: na een ronde met 10 en 10 vraagt de regel 10; na 10 en 9 verlaagde iemand de prijs, en vraagt de regel 4. Een verborgen geval is `punish(4, 4)`: beide winkels vroegen de kostprijs in de ronde van de straf; het antwoord moet `10` zijn, en beide winkels gaan weer omhoog.",
            "`    if mine ___ theirs:`",
        ],
        why="`mine == theirs` is waar als beide winkels dezelfde prijs vroegen; zo houdt de regel de hoge prijs zolang niemand de prijs verlaagt, straft de regel een verlaging met één ronde op de kostprijs, en gaat de regel weer omhoog zodra beide prijzen weer gelijk zijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_play():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Twee regels spelen

        `play(rule_a, rule_b, a, b, rounds)` laat twee regels tegen elkaar spelen. `rule_a` is de regel van winkel A en `rule_b` de regel van winkel B, zoals `C.undercut` of `C.punish`. `a` en `b` zijn de prijzen van de twee winkels in ronde 1, en `rounds` is het aantal rondes. `prices` begint als een lijst met het paar `(a, b)` van ronde 1, en `while len(prices) < rounds:` gaat door zolang er rondes ontbreken. In elke ronde kiezen beide winkels tegelijk een nieuwe prijs, uit de prijzen van de vorige ronde: `a, b = ..., ...` geeft beide namen tegelijk een nieuwe waarde, en zo ziet winkel B nog de oude `a`. Elke regel krijgt eerst de eigen laatste prijs en dan de prijs van de concurrent; winkel A vraagt zo `rule_a(a, b)`. `prices.append((a, b))` zet het nieuwe paar achteraan. Vervang de `...` door de prijs van winkel B.

        De check roept `play(C.punish, C.punish, 9, 10, 4)` aan, en dat moet `[(9, 10), (4, 4), (10, 10), (10, 10)]` geven. Daarna `play(C.undercut, C.punish, 10, 10, 5)`, dat `[(10, 10), (9, 10), (9, 4), (4, 4), (4, 10)]` moet geven. Daarna volgen meer gevallen, onder andere met een spel van één ronde.
        """),
        L.task("Laat `play` winkel B de prijs van de eigen regel geven, uit de eigen laatste prijs en de laatste prijs van winkel A."),
    ])
    return


@app.cell(hide_code=True)
def exercise_play():
    box_play = L.code_box("play", lines=7)
    box_play
    return (box_play,)


@app.cell(hide_code=True)
def check_play(box_play):
    result_play = L.check("play", box_play.value)
    result_play
    return (result_play,)


@app.cell(hide_code=True)
def hints_play():
    L.hints(
        "play",
        [
            "`rule_b` is de regel van winkel B, en een regel krijgt eerst de eigen laatste prijs: winkel A vraagt `rule_a(a, b)`, met `a` eerst. Voor winkel B is `b` de eigen laatste prijs en `a` de prijs van de concurrent. Hoe roept winkel B de eigen regel aan?",
            "Reken het na: in `play(C.punish, C.punish, 9, 10, 4)` is ronde 1 `(9, 10)`; de prijzen verschillen, beide regels vragen 4, en ronde 2 is `(4, 4)`; daarna vragen beide regels 10. Een verborgen geval is `play(C.undercut, C.undercut, 10, 7, 5)`: winkel B gaat onder de 10 van winkel A en vraagt 9; ronde 2 moet `(6, 9)` zijn.",
            "`        a, b = rule_a(a, b), rule_b(___, a)`",
        ],
        why="`rule_b(b, a)` geeft winkel B de prijs van de eigen regel, met de eigen laatste prijs eerst; zo beantwoorden beide winkels de prijzen van de vorige ronde, en voegt de while-loop telkens één ronde toe, tot de lijst `rounds` paren bevat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Drie hotels in een stad laten dezelfde prijssoftware de prijzen van de kamers bepalen. De software gebruikt de boekingen en prijzen van alle drie voor advies aan elk hotel, en de hotels volgen het advies bijna altijd. De eigenaren van de hotels praten nooit met elkaar.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat zou een toezichthouder op de mededinging willen weten?",
        options={
            "right": "Of de software doorgeeft wat de hotels voor elkaar geheimhouden, en de prijzen op elkaar afstemt",
            "talks": "Niets: zonder gesprekken tussen de eigenaren is een kartel onmogelijk",
            "price": "Alleen of de prijzen hoog zijn",
            "quality": "Of de software goed genoeg is, want een toezichthouder grijpt alleen in bij fouten van software met schade voor de hotels, en na klachten van de hotels",
        },
        correct="right",
        why={
            "right": "Goed: gedeelde software met de geheime gegevens van concurrenten kan werken als de naaf van een kartel, zoals bij Eturas en in de zaak van RealPage. Met welke gegevens stopt RealPage volgens de schikking?",
            "talks": "Gesprekken zijn niet nodig: bij Eturas was een bericht van het boekingssysteem genoeg voor een vermoeden, en het advies van RealPage gebruikte gegevens van verhuurders via de software. Wat geeft de software door tussen de hotels?",
            "price": "Hoge prijzen alleen bewijzen weinig, want kosten of vraag kunnen prijzen opdrijven. Het gaat om de manier waarop de prijzen ontstaan: welke gegevens gebruikt de software?",
            "quality": "Toezichthouders kijken naar concurrentie, niet naar de kwaliteit van de software of naar klachten van de hotels. Wat doet de software met de gegevens van de drie concurrenten?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een investeringsgolf of een bubbel?](/course/open/soc-ai-bubble?lang=nl) ging geld rond tussen chipmakers, clouds en labs; hier vragen toezichthouders of zulke banden en acqui-hires concurrenten buiten houden. In [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl) herhaalde een while-loop tot de voorwaarde `False` werd; hier speelt `while len(prices) < rounds:` een spel ronde na ronde. Volgens jouw `undercut` zakken twee winkels van 10 euro naar de kostprijs in ronde 7; volgens jouw `punish` kost een verlaging beide winkels een ronde op de kostprijs, en staat de prijs daarna weer op 10; en met jouw `play` kunnen elke twee regels elkaar ontmoeten. Hierna volgt op de route van dit domein *De winst delen: belastingen, windfall clauses en basisinkomen*: als AI rijkdom bij een paar mensen legt, hoe zou de winst dan gedeeld kunnen worden?
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_play, result_punish, result_undercut):
    L.wrap_up(result_undercut, result_punish, result_play, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
