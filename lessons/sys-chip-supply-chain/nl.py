# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-chip-supply-chain. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-chip-supply-chain", "nl")
    C = L.checks   # de keten van een AI-GPU als graaf, de demo, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl) en [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_peak():
    quick_peak = L.choice(
        "quick-peak",
        question="Een NPU heeft een systolic array van 128 bij 128 cellen, en de klok geeft een miljard tikken per seconde. Wat is de piek?",
        options={
            "half": "Ongeveer 16 TOPS: één bewerking per cel bij elke tik",
            "right": "Ongeveer 33 TOPS: 2 bewerkingen per cel bij elke tik",
            "tick": "32.768 bewerkingen: 2 voor elk van 16.384 cellen",
            "sum": "Ongeveer 0,5 TOPS: 128 + 128 = 256 cellen, elk met 2 bewerkingen bij een miljard tikken per seconde",
        },
        correct="right",
        why={
            "right": "2 × 128 × 128 = 32.768 bewerkingen per tik, keer een miljard tikken per seconde: 32.768 miljard bewerkingen per seconde, ongeveer 33 TOPS. Deze les gaat over wie zulke chips kan maken.",
            "half": "Elke cel vermenigvuldigt en telt op bij elke tik. Hoeveel bewerkingen zijn dat per cel? Zie [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl).",
            "tick": "Zoveel doet de array in één tik. Hoeveel tikken geeft de klok per seconde? Zie [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl).",
            "sum": "De cellen vormen een rooster, rijen bij kolommen, en 128 + 128 telt slechts één rij en één kolom. Hoeveel cellen heeft een rooster van 128 bij 128? Zie [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl).",
        },
    )
    quick_peak
    return (quick_peak,)


@app.cell(hide_code=True)
def quick_check_reach():
    quick_reach = L.choice(
        "quick-reach",
        question='`graph = {"A": ["B"], "B": ["C"], "C": [], "D": ["A"]}` is een gerichte graaf: de lijst van elke node bevat de nodes waar de pijlen naartoe wijzen. Welke nodes bereik je vanaf A langs de pijlen?',
        options={
            "near": "Alleen B: de enige node in de lijst van A",
            "all": "A, B, C en D: alle vier hangen met pijlen samen",
            "right": "B en C: van A naar B, en van B verder naar C",
            "back": "B, C en D: D heeft een pijl naar A, en een pijl kun je in beide richtingen volgen",
        },
        correct="right",
        why={
            "right": "Vanaf A gaat een pijl naar B, en vanaf B een pijl naar C; C wijst nergens heen. D wijst naar A, en geen pijl leidt van A naar D. In deze les bereikt een onderdeel een chip alleen langs zulke pijlen.",
            "near": "B ligt één pijl van A af. Kun je vanaf B verder lopen? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "all": "D hangt met een pijl aan A, maar welke kant wijst deze pijl op? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
            "back": "In een gerichte graaf gaat een pijl slechts één kant op, zoals iemand volgen op een sociaal netwerk. Welke kant wijst de pijl tussen D en A op? Zie [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl).",
        },
    )
    quick_reach
    return (quick_reach,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Elke chip uit [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl) moet ergens gemaakt worden, en de meest geavanceerde chips komen van heel weinig plekken. Een handvol bedrijven ontwerpt AI-chips, één bedrijf in Nederland bouwt de machines die de kleinste patronen afdrukken, en één bedrijf in Taiwan maakt bijna alle chips. Valt een van deze schakels stil, dan wacht elk AI-lab ter wereld, hoeveel geld het lab ook heeft. En een chip is pas bruikbaar met software: de software rond de GPU's van NVIDIA houdt klanten net zo stevig vast als de chips. Deze les tekent de keten als graaf, zoals in [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl), en laat een zoektocht de schakels vinden waar alles aan hangt.

    **Een voorbeeld uit het dagelijks leven.** Een dorp heeft tien bakkers, en alle tien kopen het meel bij één molen. Tien bakkers lijken genoeg keus. Brandt de molen af, dan stoppen alle tien op dezelfde dag met bakken.
    """)
    return


@app.cell(hide_code=True)
def predict_taiwan():
    guess_taiwan = L.guess(
        "taiwan",
        question="De meest geavanceerde chips hebben transistors kleiner dan 10 nm. Hoeveel van de capaciteit in de wereld om zulke chips te maken stond in 2019 in Taiwan, denk je?",
        options={
            "quarter": "Ongeveer 25%, net als elk van de andere grote chiplanden",
            "half": "Ongeveer 50%",
            "right": "Ongeveer 92%",
            "all": "Ongeveer 99%: geen ander land kon zulke chips maken",
        },
        reveal="**Ongeveer 92%**, volgens een rapport van de Boston Consulting Group en de Semiconductor Industry Association uit 2021, en bijna alles bij TSMC. Bijna elke geavanceerde chip ter wereld kwam van één bedrijf op één eiland. Het idee hieronder laat zien waar de keten nog meer zo smal is.",
    )
    guess_taiwan
    return (guess_taiwan,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Veel handen, weinig bedrijven.** De H100 van NVIDIA bevat 80 miljard transistors op 814 mm<sup>2</sup> silicium, naast stapels HBM. Voordat de chip in een server zit, gaat de chip door veel handen: een bedrijf dat de chip ontwerpt, machines die de patronen op het silicium afdrukken, een fabriek die de chip maakt, makers van geheugen, en een fabriek die de chip en het geheugen samen verpakt. Alle bedrijven en stappen van ontwerp tot afgewerkte chip samen vormen de **toeleveringsketen** van chips.

        **Fabless en foundry.** NVIDIA en AMD ontwerpen chips, maar maken zelf geen enkele chip: deze bedrijven zijn **fabless**. Een **foundry** maakt chips die andere bedrijven ontworpen hebben. Voor de meest geavanceerde chips is dat bijna altijd TSMC, in Taiwan. De H100 en de B200 van NVIDIA worden daar gemaakt, en AMD laat de eigen GPU's voor AI daar ook maken.

        **EUV.** De kleinste patronen op een chip worden afgedrukt met **EUV-lithografie**: extreem ultraviolet licht, met een golflengte van 13,5 nm, schijnt door een masker met het patroon op het silicium. Eén bedrijf ter wereld maakt EUV-machines: ASML, in Veldhoven. Een machine kost ongeveer 170 miljoen euro; de nieuwste soort, High-NA, ongeveer 350 miljoen.

        **Advanced packaging.** Een GPU heeft het HBM dichtbij nodig, met duizenden korte draadjes ertussen. **Advanced packaging** zet meerdere chips naast of op elkaar in één behuizing, met veel meer en veel kortere verbindingen dan een printplaat kan geven. Voor de H100 zet TSMC de GPU-chip en de stapels HBM naast elkaar op een dun plaatje silicium: CoWoS, chip on wafer on substrate. In 2023 kon TSMC slechts ongeveer 80% van de CoWoS maken waar klanten om vroegen. Het tekort aan AI-chips zat dat jaar meer in de packaging dan in de chips.

        **Geheugen.** Drie bedrijven maken bijna al het HBM: SK hynix en Samsung in Zuid-Korea, en Micron in de Verenigde Staten. In 2024 maakte SK hynix ongeveer de helft.

        **De software eromheen.** Een chip is pas bruikbaar met software. NVIDIA bracht in 2006 CUDA uit, het platform om de GPU's van NVIDIA te programmeren. Sindsdien zijn rond CUDA bibliotheken gegroeid voor matrixvermenigvuldiging, convolutie en attention, samen met de code en de gewoontes van onderzoekers, en PyTorch draait daarbovenop. **ROCm** is de tegenhanger van AMD, sinds 2016: PyTorch heeft er een versie voor, waarin het device nog steeds `"cuda"` heet, dus draait dezelfde code. **XLA**, kort voor accelerated linear algebra, is sinds 2017 een compiler van Google: XLA zet een complete berekening om in code voor TPU's, GPU's en CPU's. JAX gebruikt XLA, en PyTorch gebruikt XLA op TPU's. Software bindt klanten net zo sterk als chips: overstappen op een andere chip betekent nagaan of elke bibliotheek erop draait, en net zo snel.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De keten als graaf.** In het plaatje is de keten een gerichte graaf, zoals in [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl): elk bedrijf of elke stap is een node, en een pijl van A naar B betekent dat wat A maakt verder gaat naar B. Drie starts staan voor wat elke GPU nodig heeft: een ontwerp, de EUV-machines die het ontwerp afdrukken, en HBM. Vanaf een start gaan de pijlen naar de bedrijven die het maken. Een GPU kan gemaakt worden zolang elke start nog langs de pijlen bij de GPU komt. Laat het wegvallen van een node een start zonder pad achter, dan is de node een zwakke schakel: één storing daar legt de hele keten stil. Om de zwakke schakels te vinden haal je elke node om de beurt weg en zoek je vanaf elke start.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **toeleveringsketen** | "toe-lee-ve-rings-kee-ten" | alle bedrijven en stappen van het ontwerp van een chip tot de afgewerkte chip | `CHAIN` |
        | **fabless** | "fab-les" | een bedrijf dat chips ontwerpt en door anderen laat maken | |
        | **foundry** | "faun-drie" | een fabriek waar chips gemaakt worden voor de bedrijven die de chips ontwerpen | |
        | **EUV-lithografie** | "ee-uu-vee-lie-too-gra-fie" | de kleinste patronen van een chip afdrukken met extreem ultraviolet licht van 13,5 nm | |
        | **advanced packaging** | "ed-venst pek-ke-djing" | meerdere chips naast of op elkaar in één behuizing zetten, met veel korte verbindingen | |
        | **ROCm** | "rok em" | de software van AMD om de GPU's van AMD te programmeren, de tegenhanger van CUDA | |
        | **XLA** | "iks el aa" | een compiler van Google: maakt van een complete berekening code voor TPU's, GPU's en CPU's | |
        """),
        L.watch_out("Namen zoals 4N of 3 nm staan voor een generatie van het productieproces van een fabriek, en passen niet meer bij de maat van een onderdeel van de transistor. Vergelijk deze namen alleen binnen één bedrijf."),
        L.watch_out("Een tweede fabriek haalt een zwakke schakel pas weg als de fabriek niets nodig heeft wat de eerste fabriek ook nodig heeft. De fabriek van TSMC in Arizona maakt sinds eind 2024 chips uit de 4 nm-familie, met EUV-machines van ASML, net als elke fabriek voor zulke chips."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je de zwakke schakels van een toeleveringsketen:

    1. Maak een node voor elk bedrijf of elke stap, met een pijl naar waar het product verder gaat.
    2. Voeg een start toe voor alles wat elke chip nodig heeft, met pijlen naar de bedrijven die het maken.
    3. Haal één node weg, en zoek vanaf elke start met breadth-first search, zonder deze node.
    4. Komt een start niet meer bij de chip, dan is de weggehaalde node een zwakke schakel.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel schrijft de keten uit het plaatje als een dict met lijsten, zoals in [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl): de lijst van elke node bevat de nodes waar de pijlen naartoe wijzen. Daarna volgt de cel vanaf elke start steeds de eerste pijl, tot een node zonder pijlen, en print het pad. Voer de cel uit.
    """)
    return


@app.cell
def example_paths():
    CHAIN = {
        "design": ["NVIDIA", "AMD"],
        "EUV": ["ASML"],
        "HBM": ["SK hynix", "Samsung", "Micron"],
        "NVIDIA": ["TSMC"],
        "AMD": ["TSMC"],
        "ASML": ["TSMC"],
        "SK hynix": ["CoWoS"],
        "Samsung": ["CoWoS"],
        "Micron": ["CoWoS"],
        "TSMC": ["CoWoS"],
        "CoWoS": ["GPU"],
        "GPU": [],
    }
    for start in ["design", "EUV", "HBM"]:
        node = start
        path = [node]
        while len(CHAIN[node]) > 0:
            node = CHAIN[node][0]                  # volg de eerste pijl
            path.append(node)
        print(path)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke start komt bij de GPU: design via NVIDIA en TSMC, EUV via ASML en TSMC, HBM via SK hynix. Alle drie de paden lopen via CoWoS, en twee via TSMC. De eerste pijl is slechts één weg: een ontwerp kan ook via AMD, en HBM via Samsung of Micron. In Oefening 2 zoek je met een zoektocht langs elke weg uit of een start er zonder een bepaalde node nog doorheen komt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_suppliers():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie levert aan wie

        In `CHAIN` bevat de lijst van elke node de afnemers: de nodes waar de pijlen naartoe wijzen. `suppliers(graph, node)` moet de leveranciers van `node` teruggeven: elke node met een pijl naar `node`. De functie gaat door `graph.items()`, met elke `name` en de lijst `customers`, en geeft de lijst `found` terug. Vervang de `...` zodat elke `name` met `node` tussen de `customers` in `found` komt. De check roept `suppliers(CHAIN, "TSMC")` aan, met de `CHAIN` van het uitgewerkte voorbeeld: dat moet `["NVIDIA", "AMD", "ASML"]` geven.
        """),
        L.task("Laat `suppliers` elke node met een pijl naar `node` teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_suppliers():
    box_suppliers = L.code_box("suppliers", lines=6)
    box_suppliers
    return (box_suppliers,)


@app.cell(hide_code=True)
def check_suppliers(box_suppliers):
    result_suppliers = L.check("suppliers", box_suppliers.value)
    result_suppliers
    return (result_suppliers,)


@app.cell(hide_code=True)
def hints_suppliers():
    L.hints(
        "suppliers",
        [
            "`customers` is de lijst met nodes waaraan `name` levert. Het woord `in` vraagt of een waarde in een lijst zit: `\"TSMC\" in [\"CoWoS\"]` is `False`. Voeg bij een ware test `name` toe met `found.append(name)`, één niveau verder ingesprongen.",
            "Voor TSMC: de lijst van NVIDIA is `[\"TSMC\"]`, met TSMC erin, dus is NVIDIA een leverancier. De lijst van SK hynix is `[\"CoWoS\"]`, zonder TSMC.",
            "`        if ___:`",
        ],
        why="`if node in customers:` met `found.append(name)` eronder voegt elke node toe met `node` in de eigen lijst. CoWoS heeft 4 leveranciers, TSMC 3, en een start geen: daar begint de keten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reaches():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Komt een start er nog door?

        `reaches(graph, start, goal, lost)` moet `True` teruggeven als een pad van `start` naar `goal` loopt langs de pijlen van `graph` zonder door `lost` te gaan, de weggevallen node, en `False` als er geen pad is. Het is een breadth-first search met `from collections import deque`: `frontier` bevat de nodes die nog bezocht moeten worden, en `seen` elke node die ooit op de frontier kwam. Zolang `len(frontier) > 0` pakt de zoektocht `here = frontier.popleft()`, en bekijkt elke `nxt` in `graph[here]`. `seen.add(nxt)` en `frontier.append(nxt)` zetten een node op de frontier. Vervang de `...` door de test die `nxt` alleen op de frontier laat als de node nog niet in `seen` zit en niet de weggevallen node is. De check roept `reaches(CHAIN, "EUV", "GPU", "ASML")` aan: dat moet `False` geven.
        """),
        L.task("Laat `reaches` de weggevallen node overslaan, en elke node die al gezien is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reaches():
    box_reaches = L.code_box("reaches", lines=16)
    box_reaches
    return (box_reaches,)


@app.cell(hide_code=True)
def check_reaches(box_reaches):
    result_reaches = L.check("reaches", box_reaches.value)
    result_reaches
    return (result_reaches,)


@app.cell(hide_code=True)
def hints_reaches():
    L.hints(
        "reaches",
        [
            "`nxt` mag alleen op de frontier als de node nog niet in `seen` zit, en als de node niet `lost` is. Verbind de twee tests met `and`.",
            "Vanaf EUV gaat de enige pijl naar ASML. Is ASML `lost`, dan blijft de frontier na EUV leeg, en geeft de zoektocht `False` terug.",
            "`            if nxt not in seen and ___:`",
        ],
        why="`if nxt not in seen and nxt != lost:` zet de weggevallen node nooit op de frontier, dus kan geen pad erdoorheen lopen. Zonder ASML is EUV afgesneden; zonder Samsung komt HBM nog bij de GPU via SK hynix of Micron.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_weak():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De zwakke schakels

        `weak_links(graph, starts, goal)` moet elke node teruggeven waarvan het wegvallen minstens één start zonder pad naar `goal` achterlaat. Het vak begint met `reaches(graph, start, goal, lost)` uit Oefening 2, ingevuld: `from collections import deque`, en een zoektocht die `here = frontier.popleft()` pakt zolang `len(frontier) > 0`, en elke nieuwe `nxt` in `seen` zet met `seen.add(nxt)` en op de frontier met `frontier.append(nxt)`. Daaronder gaat `weak_links` langs elke `node` in `graph`, behalve de `starts` en het `goal`. Voor elke node zet de functie `cut = False` en vraagt voor elke `start` in `starts` of de start nog bij `goal` komt zonder `node`. Komt een start er niet meer, dan wordt `cut` `True`, en komt `node` in `weak` met `weak.append(node)`. Vervang de `...` door deze test. De check roept `weak_links(CHAIN, STARTS, "GPU")` aan, met `STARTS = ["design", "EUV", "HBM"]`: dat moet `["ASML", "TSMC", "CoWoS"]` geven. Daarna probeert de check `TWO_FOUNDRIES`, de keten met een tweede foundry en een tweede fabriek voor packaging.
        """),
        L.task("Laat `cut` `True` worden als een start zonder `node` niet meer bij het doel komt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_weak():
    box_weak = L.code_box("weak", lines=29)
    box_weak
    return (box_weak,)


@app.cell(hide_code=True)
def check_weak(box_weak):
    result_weak = L.check("weak", box_weak.value)
    result_weak
    return (result_weak,)


@app.cell(hide_code=True)
def hints_weak():
    L.hints(
        "weak",
        [
            "Roep je eigen `reaches` aan met `node` als weggevallen node: `reaches` geeft `True` zolang `start` nog bij `goal` komt. Je wilt het omgekeerde, en dat geeft `not`.",
            "Voor TSMC komen design en EUV niet meer bij de GPU, dus wordt `cut` `True`. Voor Samsung komen alle drie de starts er nog, en blijft `cut` `False`.",
            "`                if not ___:`",
        ],
        why="`if not reaches(graph, start, goal, node):` markeert `node` zodra één start is afgesneden. In de keten: ASML, TSMC en CoWoS. Met een tweede foundry en een tweede fabriek voor packaging blijft alleen ASML over, want beide foundry's hebben de EUV-machines van ASML nodig.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Als één bedrijf wegvalt

    De keten uit het plaatje, met één bedrijf weg. Een onderbroken paarse rand markeert het bedrijf dat wegviel. Een start met een paarse rand komt niet meer bij de GPU, en de GPU krijgt dan ook een paarse rand. Kies wie wegvalt: 0 is niemand, en 1 tot en met 8 zijn NVIDIA, AMD, ASML, SK hynix, Samsung, Micron, TSMC en CoWoS.
    """)
    return


@app.cell(hide_code=True)
def demo_lost():
    L.explore("lost", "bedrijf", lambda _v: C.frame(_v, L.lang), start=0, values=C.DEMO_VALUES, role="",
              task="Ga van 0 naar 8: welke bedrijven snijden een start af, en welke bedrijven overleeft de keten?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Valt alleen ASML, TSMC of CoWoS weg, dan ligt de hele keten al stil. CoWoS is de packaging van TSMC, dus zitten twee van de drie zwakke schakels in één bedrijf, in Taiwan. De vijf andere bedrijven hebben elk een vervanger: AMD voor NVIDIA, en twee andere makers voor elke maker van HBM. De echte keten heeft meer schakels dan deze graaf, zoals de makers van siliciumwafers en van de gassen en chemicaliën voor de fabrieken, en een deel van deze schakels is net zo smal.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_software():
    mo.md(r"""
    ### Oefening 4. Waarom een goedkopere chip niet genoeg is

    Een lab traint de modellen met PyTorch op GPU's van NVIDIA, met CUDA eronder. AMD biedt GPU's met meer geheugen voor minder geld, en PyTorch heeft een versie voor ROCm.
    """)
    return


@app.cell(hide_code=True)
def choice_software_cell():
    choice_software = L.choice(
        "software",
        question="Wat maakt het overstappen van het lab op AMD het meeste werk?",
        options={
            "right": "Bibliotheken en code die op CUDA zijn afgestemd, elk opnieuw te controleren en af te stellen op ROCm",
            "pytorch": "PyTorch draait alleen op GPU's van NVIDIA",
            "factory": "De GPU's van AMD komen uit een andere fabriek, dus rekent een model er andere getallen mee uit",
            "weights": "De modellen moeten opnieuw vanaf nul getraind worden, omdat weights die op de ene soort GPU zijn opgeslagen op een andere niet te lezen zijn",
        },
        correct="right",
        why={
            "right": "PyTorch voor ROCm draait de meeste code ongewijzigd, met het device nog steeds `\"cuda\"` genoemd. Het werk zit in de rest: kernels die in CUDA zelf geschreven zijn, bibliotheken die alleen voor NVIDIA bestaan, en snelheid die opnieuw gemeten en afgesteld moet worden. Dat werk houdt veel klanten bij NVIDIA, wat de chips ook kosten.",
            "pytorch": "Het lab las dat PyTorch een versie heeft voor ROCm, de tegenhanger van CUDA van AMD. Wat moet er nog gecontroleerd worden als dezelfde code op een andere GPU draait?",
            "factory": "De GPU's van AMD voor AI worden ook bij TSMC gemaakt, en een matrixproduct geeft op beide dezelfde getallen, op afronding na. Waar zit het echte werk van overstappen?",
            "weights": "Weights zijn getallen in een bestand, en PyTorch laadt deze getallen op elk device. Welk deel van het werk van het lab hangt aan NVIDIA, als het niet de weights zijn?",
        },
    )
    choice_software
    return (choice_software,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De chips uit [Meer dan de GPU: TPU's, NPU's en andere chips](/course/open/sys-tpus-npus?lang=nl) worden ontworpen door een paar bedrijven, gemaakt door nog minder bedrijven, en in gebruik gehouden door de software eromheen. De keten is een gerichte graaf zoals in [Grafen: nodes, edges en paden](/course/open/math-graphs?lang=nl), en een breadth-first search die één node overslaat vindt de schakels waar alles aan hangt. De volgende les is *Stroom en koeling: het datacenter*: waar deze chips terechtkomen, en wat er nodig is om de chips draaiend te houden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_software, result_reaches, result_suppliers, result_weak):
    L.wrap_up(result_suppliers, result_reaches, result_weak, choice_software)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
