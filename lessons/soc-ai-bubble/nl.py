# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-bubble. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-bubble", "nl")
    C = L.checks   # needed, back en comes_back, de capex-getallen, de kaart van deals van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl) en [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_graph():
    quick_graph = L.choice(
        "quick-graph",
        question="`graph = {\"A\": [\"B\", \"C\"], \"B\": [\"C\"], \"C\": []}` slaat een gerichte graaf op als adjacency list. Wat geeft `graph[\"B\"]`?",
        options={
            "name": "`\"B\"`, de naam van de node zelf",
            "right": "`[\"C\"]`, de nodes aan het eind van de edges vanuit B",
            "both": "`[\"A\", \"C\"]`, alle nodes verbonden met B",
            "all": "`[\"A\", \"B\", \"C\"]`, want in een adjacency list noemt elke node alle nodes van de graaf, zodat een zoektocht elke node kan vinden",
        },
        correct="right",
        why={
            "right": "Goed: de waarde bij een key is de lijst met nodes aan het eind van de edges, en vanuit B gaat één edge naar C. Wat zou de lijst van een bedrijf bevatten in een kaart van deals?",
            "name": "De key is de naam; de waarde bij de key is een lijst. Naar welke nodes gaan de edges vanuit B? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "both": "Een edge van A gaat naar B, alleen hoort deze edge in een gerichte graaf bij de lijst van A. Naar welke nodes gaan de edges vanuit B? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "all": "Elke node noemt alleen de eigen buren, de nodes aan het eind van de eigen edges. Naar welke nodes gaan de edges vanuit B? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
        },
    )
    quick_graph
    return (quick_graph,)


@app.cell(hide_code=True)
def quick_check_dotcom():
    quick_dotcom = L.choice(
        "quick-dotcom",
        question="Van maart 2000 tot oktober 2002 daalde de NASDAQ Composite met 78%: de dotcombubbel barstte. Wat gebeurde er met het internet zelf?",
        options={
            "gone": "Het internet verdween met de bubbel",
            "law": "Het internet groeide tien jaar niet, zoals bij elke hype cycle moet",
            "right": "Het internet bleef groeien: de koersen daalden, de techniek bleef",
            "record": "Het internet raakte vergeten tot 2015, het jaar van een nieuw record van de index, want de gebruikers vertrokken samen met de beleggers en kwamen pas terug met de koersen",
        },
        correct="right",
        why={
            "right": "Goed: een bubbel gaat over prijzen, en een val van de prijzen maakt een techniek niet nutteloos. Zou dat ook kunnen gelden voor de datacenters voor AI van nu?",
            "gone": "De koersen van de bedrijven daalden, alleen bleven mensen het internet gebruiken. Wat daalde er, en wat bleef? Zie [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl).",
            "law": "De hype cycle is een beeld, geen wet, en het internet bleef groeien. Wat daalde er, en wat bleef? Zie [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl).",
            "record": "Het record van 2015 ging over de index, de prijzen van aandelen, niet over het gebruik van het internet. Wat daalde er, en wat bleef? Zie [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl).",
        },
    )
    quick_dotcom
    return (quick_dotcom,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Open of gesloten: modellen als machtsvraag](/course/open/soc-open-vs-closed?lang=nl) spreidden open weights een deel van de macht, terwijl de compute en de data om een model vanaf nul te trainen bij een paar bedrijven bleven. Deze bedrijven geven elk jaar meer uit aan deze compute. In [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl) liep het geld twee keer voor op de resultaten, en barstte de dotcombubbel terwijl het internet bleef. Is de uitgave aan AI van nu een investeringsgolf in wat de toekomst nodig heeft, of een bubbel? In deze les zie je hoeveel de grootste techbedrijven uitgeven, hoeveel omzet zo'n uitgave vraagt, en waarom sommige deals in een kring gaan. Met de adjacency lists en de zoektocht van [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl) volg je het geld door de deals.

    **Een voorbeeld uit het dagelijks leven.** Een stad bouwt een enorm stadion, nog voordat er een club is om het stadion te vullen. Komt het publiek, dan was het een slimme gok; komt het publiek niet, dan is het geld weg. Stel nu dat de bouwer de club geld leent voor de kaartjes van het eerste seizoen: de tribunes lijken vol, alleen ging een deel van het geld gewoon rond.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_capex = L.guess(
        "capex",
        question="In februari 2026 planden Alphabet, Amazon, Meta en Microsoft de uitgaven aan gebouwen, servers en chips voor het jaar. Hoeveel was dat ongeveer, voor de vier samen? Antwoord voordat je verder leest.",
        options={
            "small": "Ongeveer 65 miljard dollar",
            "right": "Ongeveer 650 miljard dollar",
            "huge": "Ongeveer 6.500 miljard dollar",
            "flat": "Ongeveer 30 miljard dollar, net als tien jaar eerder, want het geld voor AI komt vooral van startups en niet van de grootste bedrijven",
        },
        reveal="**Ongeveer 650 miljard dollar.** Axios meldt na sommen van Bloomberg: de vier verwachten samen dit jaar ongeveer 650 miljard dollar aan kapitaaluitgaven, na 359 miljard in 2025. Tien jaar eerder was dat volgens Axios nog slechts 31 miljard.",
    )
    guess_capex
    return (guess_capex,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Capex.** Kapitaaluitgaven, kort **capex** (capital expenditure), zijn uitgaven van een bedrijf aan zaken met een levensduur van jaren, zoals gebouwen, servers en chips, anders dan het geld voor de lonen en de stroom van dit jaar. Bij AI gaat capex vooral naar datacenters: gebouwen vol GPU's, met de stroom en de koeling om de GPU's te laten draaien. In 2025 gaven Alphabet, Amazon, Meta en Microsoft samen 359 miljard dollar uit aan capex. In februari 2026 telde Bloomberg plannen van ongeveer 650 miljard voor 2026: Alphabet tot 185 miljard, Amazon 200 miljard en Meta tot 135 miljard, en analisten verwachtten bijna 105 miljard voor Microsoft in het boekjaar tot juni. Volgens Bloomberg is deze golf van uitgaven ongeëvenaard in deze eeuw. Meta alleen gaf in 2025 72,22 miljard uit aan capex, meer dan een derde van de omzet van 200,97 miljard.

        **De vraag naar omzet.** Uitgaven betalen zich alleen terug als iemand betaalt voor wat de datacenters maken. In juni 2024 gaf David Cahn van het investeringsbedrijf Sequoia een vuistregel. Begin bij de verwachte omzet van Nvidia uit GPU's, en vermenigvuldig met 2 voor de hele kosten van de datacenters: GPU's zijn volgens Cahn de helft van wat een datacenter in de hele levensduur kost, en de andere helft is energie, gebouwen en de rest. Vermenigvuldig daarna nog eens met 2 voor een brutomarge van 50% bij de eindgebruikers van de GPU's: de bedrijven met AI op de GPU's willen de helft van de omzet zelf houden. Eén dollar voor GPU's vraagt zo om vier dollar omzet van de eindgebruikers. In 2023 begon Cahn bij 50 miljard omzet uit GPU's en kwam uit op 200 miljard; in 2024 maakte de regel van ongeveer 150 miljard een bedrag van 600 miljard. In 2026 telde Cahn volgens TechCrunch in juli 1,5 biljoen dollar aan uitgaven aan AI voor het jaar, en dan zou de sector 3 biljoen moeten verdienen, volgens Cahn waarschijnlijk een onderschatting. Daartegenover verdiende OpenAI in 2025 naar verluidt 13 miljard, en zou Anthropic in 2026 op een jaartempo van 60 miljard zitten.

        **Circulaire deals.** Een **circulaire deal** is een deal waarbij geld van een bedrijf als omzet terugkomt bij datzelfde bedrijf: een chipmaker investeert in een lab, en het lab koopt de chips van de chipmaker. In september 2025 tekenden Nvidia en OpenAI een intentieverklaring: OpenAI zou minstens 10 gigawatt aan AI-datacenters met systemen van Nvidia neerzetten, en Nvidia zou tot 100 miljard dollar in OpenAI investeren, stap voor stap bij elke nieuwe gigawatt. In oktober 2025 gaf AMD OpenAI een warrant: het recht op tot 160 miljoen aandelen AMD, in delen bij het halen van mijlpalen. Hoe meer AMD-chips OpenAI neerzet, hoe meer AMD-aandelen OpenAI krijgt. NBC News beschreef een kring van drie: Nvidia investeert in OpenAI, OpenAI koopt cloud computing bij Oracle, en Oracle koopt chips bij Nvidia. Volgens The Register zijn deze deals zo circulair dat dollars van de ene speler vaak als omzet bij een andere speler terugkomen. En volgens NBC bestaat het risico dat het geld tussen deze bedrijven een schijn van groei wekt. Omzet uit je eigen investering zegt weinig over het aantal klanten van buiten met interesse in je product.

        **Golf of bubbel?** Als golf bouwen de uitgaven datacenters voor jaren gebruik, net als spoorlijnen en de kabels van het internet na de crashes van destijds; Bloomberg vergeleek de uitgaven van nu met allebei. Cahn schreef zelf dat speculatieve golven bij technologie horen, en geen reden voor angst zijn. Als bubbel blijft de omzet ver achter bij wat de uitgaven vragen, en gaat een deel van de omzet in een kring rond. In 2024 schreef Cahn dat de AI-bubbel een kantelpunt nadert, en dat speculatieve golven van investeringen vaak veel kapitaal verbranden. In 2026 waarschuwde Torsten Slok van het investeringsbedrijf Apollo dat een tragere terugverdientijd de economie in een recessie kan duwen. Een bubbel of niet: het antwoord hangt af van de vraag naar AI in de toekomst, en niemand kent deze vraag al. Pas achteraf zie je het antwoord.

        **Wat het betekent.** Komt de vraag, dan dragen de datacenters de volgende jaren van AI; komt de vraag niet, dan raken beleggers geld kwijt, en een crash kan ook mensen zonder één aandeel raken. Het geld volgen door de deals laat zien hoeveel van de omzet van klanten van buiten komt, en hoeveel alleen rondgaat.

        **Van onderzoek naar code.** De course maakt hier drie functies van. `needed` geeft de omzet voor een uitgave aan GPU's, volgens de vuistregel van Cahn. `back` geeft de bedrijven met een directe betaling terug aan een bedrijf. En `comes_back` volgt het geld door een keten van deals, met breadth-first search, en zegt of het geld terugkomt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de capex van de vier bedrijven samen: 31 miljard dollar in 2016, 359 miljard in 2025, meer dan elf keer zoveel, en ongeveer 650 miljard gepland voor 2026, 1,8 keer zoveel als in 2025. Daaronder de vereenvoudigde kaart van deals van de course: een pijl is geld, als investering of als betaling voor chips of cloud. Twee pijlen tussen twee bedrijven zijn een paar met betalingen over en weer, zoals Nvidia en OpenAI: Nvidia investeert, en OpenAI koopt de chips van Nvidia. De vette pijlen zijn de kring van drie: Oracle koopt chips bij Nvidia, Nvidia investeert in OpenAI, en OpenAI koopt cloud bij Oracle. Het gestippelde kader met `customers` is de enige bron van geld van buiten de kaart: de klanten.

        **De gegevens in code.** `C.CAPEX` is `{2016: 31, 2025: 359, 2026: 650}`, in miljarden dollars. `C.DEALS` is de kaart van deals als adjacency list: elk bedrijf is een key, en de waarde is de lijst met ontvangers van geld van dat bedrijf, zoals `C.DEALS["Oracle"]`, gelijk aan `["Nvidia"]`. `C.GPU_SHARE` is `0.5`, het aandeel van de GPU's in de kosten, en `C.MARGIN` is `0.5`, de marge van de eindgebruikers: de getallen van Cahn.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **capex** | KEP-eks | kapitaaluitgaven: geld van een bedrijf voor zaken met een levensduur van jaren, zoals datacenters, servers en chips | `C.CAPEX[2026]` |
        | **circulaire deal** | sir-kuu-LEE-rə DEEL | een deal waarbij geld van een bedrijf als omzet terugkomt bij datzelfde bedrijf, zoals bij een chipmaker met een investering in een lab als klant voor de eigen chips | `comes_back(deals, start)` |
        """),
        L.watch_out("De kaart van deals is een vereenvoudiging van de course: echte deals verschillen in grootte en timing, veel deals zijn plannen of intentieverklaringen, en een pijl zegt niets over de hoeveelheid geld. De pijl van AMD naar OpenAI is een warrant, betaald in aandelen."),
        L.watch_out("Plannen voor capex zijn plannen: bedrijven verhogen en verlagen deze plannen elk kwartaal, en het getal voor Microsoft is een schatting van analisten."),
        L.watch_out("De vuistregel van Cahn is grof: het aandeel van de GPU's in de kosten en de marge van de eindgebruikers verschillen per bedrijf en per jaar. Verander de twee getallen een beetje, en de omzet voor de uitgaven verandert flink."),
        L.watch_out("Een circulaire deal is op zich niet nep of illegaal: de chips zijn echt, en de datacenters ook. De vraag is hoeveel van de omzet van klanten buiten de kring komt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je of de uitgaven aan AI een golf zijn of een bubbel:

        1. Zoek de capex: hoeveel de bedrijven uitgeven, waaraan, en volgens welke bron en datum.
        2. Reken uit hoeveel omzet zo'n uitgave vraagt: deel door het aandeel van de GPU's in de kosten, en daarna door het deel van elke dollar omzet na de marge.
        3. Vergelijk dat met de omzet van nu, uit bronnen met een datum.
        4. Teken de deals als graaf: wie betaalt wie, als investering of voor chips of cloud.
        5. Volg het geld: welk deel komt terug, en welk deel komt van klanten van buiten.
        6. Zeg wat er moet gebeuren om de uitgaven terug te verdienen; een bubbel zie je pas achteraf.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe wordt 150 miljard dollar voor GPU's 600 miljard? De cel deelt de uitgave door het aandeel van de GPU's, en daarna door het deel van elke dollar na een marge van 50%. Daarna print de cel de lijsten van Oracle en Nvidia in `C.DEALS`, en vraagt de cel of Oracle in de lijst van OpenAI staat. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(150 / 0.5)
    print(150 / 0.5 / (1 - 0.5))
    print(C.DEALS["Oracle"], C.DEALS["Nvidia"])
    print("Oracle" in C.DEALS["OpenAI"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `150 / 0.5` is `300.0`: met GPU's als de helft van de kosten kosten de datacenters samen 300 miljard. Delen door `1 - 0.5` geeft `600.0`: bij een marge van 50% moeten de eindgebruikers twee keer deze kosten verdienen. Oracle betaalt `['Nvidia']`, Nvidia betaalt `['OpenAI', 'CoreWeave']`, en `True` zegt dat OpenAI Oracle betaalt: het geld van Oracle komt na drie stappen terug. In oefening 1 rekent `needed` de omzet uit voor elke uitgave; in oefening 2 vindt `back` de bedrijven met betalingen over en weer; in oefening 3 volgt `comes_back` het geld door de hele kaart.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_needed():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De omzet voor de uitgave

        `needed(spend, gpu_share, margin)` geeft de omzet voor een uitgave aan GPU's, volgens de vuistregel van Cahn, in miljarden dollars. `spend` is de uitgave aan GPU's, `gpu_share` het aandeel van de GPU's in de hele kosten, zoals `0.5`, en `margin` het deel van elke dollar omzet voor de eindgebruikers zelf, zoals `0.5`. In de startcode is `cost` al de hele kosten: de uitgave gedeeld door `gpu_share`. De eindgebruikers houden `margin` van de omzet, en de rest moet precies `cost` betalen. Vervang de `...` door deze omzet.

        De check roept `needed(50, 0.5, 0.5)` aan, en dat moet `200.0` geven. Daarna `needed(1500, 1, 0.5)`, dat `3000.0` moet geven. Daarna volgen meer gevallen, onder andere met een marge van 60% en een uitgave van 0.
        """),
        L.task("Laat `needed` de omzet geven met de marge `margin` bovenop de kosten `cost`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_needed():
    box_needed = L.code_box("needed", lines=4)
    box_needed
    return (box_needed,)


@app.cell(hide_code=True)
def check_needed(box_needed):
    result_needed = L.check("needed", box_needed.value)
    result_needed
    return (result_needed,)


@app.cell(hide_code=True)
def hints_needed():
    L.hints(
        "needed",
        [
            "`cost` is de hele kosten van de datacenters, en `margin` het deel van elke dollar omzet voor de eindgebruikers zelf. `1 - margin` is het deel van elke dollar voor de kosten: bij een marge van `0.5` een halve dollar. Welke omzet houdt precies `cost` over als alleen dat deel naar de kosten gaat?",
            "Reken het na: bij een marge van 50% gaat de helft van elke dollar naar de kosten, en dan is de omzet twee keer de kosten: 50 / 0,5 is 100, en twee keer zoveel is 200. Een verborgen geval is `needed(100, 0.5, 0.6)`: de kosten zijn 200, en slechts 40% van elke dollar gaat naar de kosten, en dan moet het `500.0` geven.",
            "`    return cost / (1 ___ margin)`",
        ],
        why="`cost / (1 - margin)` deelt de kosten door het deel van elke dollar voor de kosten, en zo houden de eindgebruikers `margin` van de omzet en is de rest precies de kosten. De check toont eerst gevallen met een marge van 50%, en daar geeft `cost / margin` hetzelfde; alleen moet `needed(100, 0.5, 0.6)` `500.0` geven, niet `333.33`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_back():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie betaalt wie terug?

        `back(deals, a)` geeft de bedrijven met een betaling van het bedrijf `a` en een betaling terug aan `a`, in de volgorde van `deals[a]`. `deals` is net als `C.DEALS`: elk bedrijf als key, en de lijst met ontvangers van geld van dat bedrijf als waarde. De functie begint met een lege lijst `found`. Voor elk bedrijf `b` in `deals[a]` voegt de functie `b` toe aan `found` met `found.append`, als de voorwaarde klopt. Vervang de `...` door een voorwaarde, waar als `b` ook `a` betaalt.

        De check roept `back(C.DEALS, "OpenAI")` aan, en dat moet `["Nvidia", "AMD", "Microsoft"]` geven. Daarna `back(C.DEALS, "Oracle")`, dat `[]` moet geven. Daarna volgen meer gevallen, onder andere met een bedrijf met een betaling aan zichzelf en bedrijven zonder deals.
        """),
        L.task("Laat `back` de bedrijven `b` overhouden met een betaling terug aan `a`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_back():
    box_back = L.code_box("back", lines=7)
    box_back
    return (box_back,)


@app.cell(hide_code=True)
def check_back(box_back):
    result_back = L.check("back", box_back.value)
    result_back
    return (result_back,)


@app.cell(hide_code=True)
def hints_back():
    L.hints(
        "back",
        [
            "`b` is een bedrijf met een betaling van `a`, en `deals[b]` is de lijst met ontvangers van geld van `b`. In Python vraagt `in` of een waarde in een lijst staat: `\"Oracle\" in C.DEALS[\"OpenAI\"]` is `True`. Welke naam moet in de lijst van `b` staan?",
            "Reken het na: OpenAI betaalt Oracle, alleen is `C.DEALS[\"Oracle\"]` gelijk aan `[\"Nvidia\"]`, zonder OpenAI, en zo staat Oracle niet in de eerste lijst. Een verborgen geval is `back({\"A\": [\"A\"]}, \"A\")`, een bedrijf met een betaling aan zichzelf: A staat in de eigen lijst, en dan moet het `[\"A\"]` geven.",
            "`        if a ___ deals[b]:`",
        ],
        why="`a in deals[b]` is waar als `b` het bedrijf `a` betaalt, en zo houdt de functie precies de bedrijven over met een betaling van `a` en een betaling terug aan `a`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_comes_back():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Komt het geld terug?

        `comes_back(deals, start)` zegt of geld van het bedrijf `start` via een keten van deals terugkomt bij `start`: `True` of `False`. De functie werkt als de breadth-first search van [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl). `frontier` bevat de bedrijven op de route van het geld, nog te bezoeken, en begint als `list(deals[start])`, een kopie van de lijst met ontvangers van geld van `start`; `seen` bevat de bedrijven met een bezoek achter de rug. `while len(frontier) > 0:` gaat door zolang er bedrijven over zijn, en `frontier.pop(0)` haalt het eerste bedrijf van de lijst en geeft het terug, hier als `company`. Is `company` gelijk aan `start`, dan is het geld terug. Anders voegt de functie `company` bij de eerste ontmoeting toe aan `seen` met `seen.append`, en zet de functie de ontvangers van geld van `company` achteraan in `frontier`. Vervang de `...` door deze lijst.

        De check roept `comes_back(C.DEALS, "Oracle")` aan, en dat moet `True` geven. Daarna `comes_back(C.DEALS, "customers")`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere met geld in een kring tussen twee bedrijven, zonder terugkeer bij `start`.
        """),
        L.task("Laat `comes_back` de ontvangers van geld van `company` toevoegen aan `frontier`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_comes_back():
    box_comes_back = L.code_box("comes_back", lines=12)
    box_comes_back
    return (box_comes_back,)


@app.cell(hide_code=True)
def check_comes_back(box_comes_back):
    result_comes_back = L.check("comes_back", box_comes_back.value)
    result_comes_back
    return (result_comes_back,)


@app.cell(hide_code=True)
def hints_comes_back():
    L.hints(
        "comes_back",
        [
            "`company` is het bedrijf net van `frontier` gehaald, en `deals` bevat voor elk bedrijf de lijst met ontvangers van geld: `deals[\"Oracle\"]` is `[\"Nvidia\"]`. `frontier + [\"X\"]` is een nieuwe lijst met `\"X\"` achteraan `frontier`. Welke lijst bevat de ontvangers van geld van `company`?",
            "Reken het na: vanuit Oracle begint `frontier` als `[\"Nvidia\"]`; Nvidia voegt `[\"OpenAI\", \"CoreWeave\"]` toe, en OpenAI voegt onder andere Oracle toe, en zo komt het geld terug. Een verborgen geval is `comes_back({\"A\": [\"B\"], \"B\": [\"C\"], \"C\": [\"B\"]}, \"A\")`: het geld gaat rond tussen B en C en nooit terug naar A, en dan moet het `False` geven.",
            "`            frontier = frontier + deals[___]`",
        ],
        why="`deals[company]` is de lijst met ontvangers van geld van `company`, en zo gaat de zoektocht vanuit elk bezocht bedrijf één stap verder, en komt de zoektocht `start` weer tegen als een keten van deals terugleidt. `seen` zorgt dat elk bedrijf de eigen deals één keer toevoegt, en zo stopt de zoektocht.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een chipmaker investeert 10 miljard dollar in een AI-lab. Het lab huurt met dat geld datacenters vol chips van de chipmaker, en de chipmaker meldt een recordomzet.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat laat de recordomzet zien?",
        options={
            "demand": "Dat klanten de chips meer willen dan ooit",
            "right": "Weinig: een deel ervan is eigen geld van de chipmaker, terug als omzet",
            "fraud": "Dat de deal fraude is, en illegaal",
            "nothing": "Helemaal niets, want omzet van een investeerder telt nooit mee, en de gehuurde chips blijven ongebruikt staan",
        },
        correct="right",
        why={
            "right": "Goed: een circulaire deal maakt van het eigen geld van de investeerder omzet; de echte vraag blijkt uit wat klanten buiten de kring betalen. Welk geld op de kaart van de les komt van buiten?",
            "demand": "Het lab betaalt met het eigen geld van de chipmaker, en zo laat de omzet niet zien wat klanten van buiten willen. Waar komt het geld voor de chips vandaan?",
            "fraud": "Een circulaire deal is op zich niet illegaal: de chips en de datacenters zijn echt. Wat laat de omzet niet zien?",
            "nothing": "De chips zijn echt en komen in gebruik; alleen een deel van de omzet is eigen geld van de chipmaker. Welk deel laat vraag van buiten zien?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Open of gesloten: modellen als machtsvraag](/course/open/soc-open-vs-closed?lang=nl) bleef de compute om modellen vanaf nul te trainen bij een paar bedrijven; hier plannen deze bedrijven ongeveer 650 miljard dollar per jaar voor deze compute. In [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl) sloeg een adjacency list een graaf op en vond breadth-first search een pad; hier volgt dezelfde zoektocht het geld door een kaart van deals. In [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl) liep het geld twee keer voor op de resultaten; hier meet je hoe ver de omzet achterblijft bij de uitgaven. Volgens jouw `needed` vraagt 150 miljard dollar voor GPU's om 600 miljard omzet; volgens jouw `back` betalen vier paren van bedrijven elkaar; en volgens jouw `comes_back` komt het geld van elk bedrijf op de kaart terug, behalve het geld van de klanten. Hierna volgt op de route van dit domein *Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen*: hoe toezichthouders kijken naar belangen in AI-labs, naar het inhuren van een heel team, en naar algoritmen met invloed op prijzen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_back, result_comes_back, result_needed):
    L.wrap_up(result_needed, result_back, result_comes_back, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
