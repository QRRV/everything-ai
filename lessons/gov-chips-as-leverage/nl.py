# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-chips-as-leverage. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-chips-as-leverage", "nl")
    C = L.checks   # training_flop, above en rules_crossed, het tempo, de modellen, de regels, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wie bestuurt AI wereldwijd? Een regimecomplex](/course/open/gov-multilateral?lang=nl) en [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_none():
    quick_none = L.choice(
        "quick-none",
        question="Wat gaf `in_none(C.UN, C.CLUBS)`?",
        options={
            "g7": "De 7 landen van de G7",
            "right": "De 119 lidstaten van de VN in geen enkel van de zeven initiatieven",
            "inside": "De 74 landen in minstens één initiatief",
            "counts": "Elke lidstaat van de VN, met het aantal initiatieven met deelname van het land, van 0 tot 7",
        },
        correct="right",
        why={
            "right": "Goed: 119 van de 193 doen nergens aan mee. Een regel met bereik buiten de eigen leden heeft iets nodig wat elke grote training gebruikt. Wat zou dat kunnen zijn?",
            "g7": "De 7 landen van de G7 doen mee aan alle zeven initiatieven, en `in_none` zoekt het omgekeerde. Welke landen blijven over in `countries` zonder `inside`? Zie [Wie bestuurt AI wereldwijd? Een regimecomplex](/course/open/gov-multilateral?lang=nl).",
            "inside": "De landen in minstens één initiatief verzamelde `inside`. Wat blijft er over van `countries` zonder deze landen? Zie [Wie bestuurt AI wereldwijd? Een regimecomplex](/course/open/gov-multilateral?lang=nl).",
            "counts": "Een telling per land kwam uit `how_many`, als dict. Wat voor waarde gaf `in_none` terug? Zie [Wie bestuurt AI wereldwijd? Een regimecomplex](/course/open/gov-multilateral?lang=nl).",
        },
    )
    quick_none
    return (quick_none,)


@app.cell(hide_code=True)
def quick_check_days():
    quick_days = L.choice(
        "quick-days",
        question="Wat gaf `days(gpu_hours, gpus)`, met `gpu_hours / (gpus * 24)`?",
        options={
            "gpus": "Hoeveel GPU's een training nodig heeft",
            "right": "Hoeveel dagen een training duurt op zoveel GPU's",
            "price": "De prijs in dollars",
            "hours": "Hoeveel GPU-uren elke GPU op één dag draait, opgeteld over alle runs van een project",
        },
        correct="right",
        why={
            "right": "Goed: GPU-uren gedeeld door GPU's geeft uren, en gedeeld door 24 dagen. Hoeveel rekenwerk zit er in al deze GPU-uren?",
            "gpus": "Het aantal GPU's is een van de twee invoerwaarden. Wat krijg je als je de GPU-uren over de GPU's verdeelt? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "price": "De prijs kwam uit `cost(runs, price)`, met de prijs van één GPU-uur. Wat maakt delen door 24 van uren? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "hours": "De functie deelt één aantal GPU-uren door de GPU's en door 24, en telt niets op. Wat blijft er over na deze twee delingen? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
        },
    )
    quick_days
    return (quick_days,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wie bestuurt AI wereldwijd? Een regimecomplex](/course/open/gov-multilateral?lang=nl) stond geen enkel orgaan boven de andere, en de meeste afspraken over AI bonden niemand. Een regel heeft iets nodig om te zien en te tellen. Data kun je kopiëren zonder dat iemand het merkt, en een algoritme is een idee op een paar bladzijden. Chips zijn anders: het zijn dingen, gemaakt door een paar bedrijven op een paar plekken, en een grote training heeft er duizenden van nodig, maandenlang. In [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) telde je dat werk in GPU-uren. Regels in de EU en in Californië trekken de grens bij de hoeveelheid rekenwerk zelf. In deze les schat je de trainingscompute van een model, en ga je na welke modellen en welke regels over een grens gaan.

    **Een voorbeeld uit het dagelijks leven.** Een gemeente kan niet nagaan hoe goed elke vrachtwagenchauffeur rijdt, maar wel elke vrachtwagen wegen. Een bord bij een oude brug zegt: geen vrachtwagens zwaarder dan 12 ton. De zwaarte van een vrachtwagen zegt niets over veilig rijden, maar is makkelijk te meten, en zware vrachtwagens slijten een brug het meest. Trainingscompute doet hetzelfde voor regels over AI: het zegt niet wat een model kan, maar is makkelijk te tellen, en de grootste modellen tot nu toe kwamen uit de grootste trainingen.
    """)
    return


@app.cell(hide_code=True)
def predict_count():
    guess_count = L.guess(
        "count",
        question="De AI Act trekt een grens bij 10²⁵ FLOP aan trainingscompute. Hoeveel AI-modellen, aangekondigd tot juni 2025, kregen een training met meer, denk je? Antwoord voordat je verder leest.",
        options={
            "right": "Meer dan 30",
            "three": "Ongeveer 3",
            "hundreds": "Meer dan 300",
            "none": "Geen enkel: geen training kwam nog in de buurt van deze grens, bedoeld voor modellen van later",
        },
        reveal="**Meer dan 30.** Epoch AI telde in juni 2025 meer dan 30 publiek aangekondigde modellen van 12 makers boven 10²⁵ FLOP; het vroegste model op deze schaal was GPT-4, uitgebracht in maart 2023. De meeste makers publiceren de trainingscompute niet, en Epoch AI schat de compute uit wat de makers wel publiceren, zoals de chips en de tijd. In Oefening 1 maak je zelf zo'n schatting.",
    )
    guess_count
    return (guess_count,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Compute als drukmiddel.** Girish Sastry, Lennart Heim en 17 anderen schreven in februari 2024 dat de compute voor AI een bijzonder doeltreffend punt is om in te grijpen: compute is zichtbaar, af te schermen en meetbaar, en komt uit een uiterst geconcentreerde keten van leveranciers. Zichtbaar: een grote training vult een datacenter met duizenden chips met een groot stroomverbruik. Af te schermen: chips zijn fysieke dingen, en je kunt iemand de chips onthouden. Meetbaar: je kunt chips tellen, en de rekenstappen van de chips. AI sturen via de benodigde chips en het benodigde rekenwerk, door de chips en het rekenwerk te volgen, te beperken of er voorwaarden aan te verbinden, heet compute governance. Data en algoritmes hebben deze drie eigenschappen veel minder.

        **Grenzen in de wet.** De AI Act trekt een grens voor AI-modellen voor algemene doeleinden, zoals large language models. Zo'n model heeft volgens artikel 51, lid 2, vermoedelijk capaciteiten met een grote impact, en daarmee een systeemrisico, zodra de totale hoeveelheid rekenwerk van de training, gemeten in FLOPs, groter is dan 10²⁵. De aanbieder heeft dan sinds 2 augustus 2025 extra plichten. Compute groeit snel, en volgens lid 3 mag de Commissie de grenzen met gedelegeerde handelingen aanpassen. SB 53 in Californië, getekend op 29 september 2025 en van kracht sinds 1 januari 2026, noemt een model een frontier model bij een training met meer dan 10²⁶ rekenstappen met gehele getallen of floats, fine-tuning en latere wijzigingen inbegrepen. Een grote frontier developer met een omzet boven 500 miljoen dollar per jaar moet een kader publiceren over de aanpak van de risico's. Dezelfde 10²⁶ was de grens van Executive Order 14110 van de Verenigde Staten, van 30 oktober 2023: bedrijven met een training boven deze grens moesten de overheid inlichten. Op 20 januari 2025 trok een nieuw presidentieel decreet deze order in.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een eerste filter.** Lennart Heim en Leonie Koessler (2024) noemen trainingscompute op dit moment de meest geschikte maat om de AI-modellen voor algemene doeleinden te vinden waar toezicht bij past. Volgens de twee is een grens een eerste filter: boven de grens kijken toezichthouders nader. Compute zegt niet wat een model kan. Betere methoden geven een model meer vermogen voor dezelfde compute, en volgens Epoch AI groeide de trainingscompute van de grootste modellen van 2010 tot mei 2024 ongeveer 5,3 keer per jaar. Een vaste grens vangt elk jaar meer modellen.

        **Compute tellen.** Een FLOP is één rekenstap met floats, zoals een vermenigvuldiging. Een GPU doet er elke seconde een aantal: het tempo, in FLOP/s. De trainingscompute van een model is het aantal GPU-uren, keer 3600 seconden per uur, keer het tempo van elke GPU. Meta meldt 3,8 × 10²⁵ FLOPs voor Llama 3.1 405B, en de model card geeft 30,84 miljoen GPU-uren op H100-GPU's. 3,8 × 10²⁵ / (30,84 miljoen × 3600) geeft ongeveer 3,42 × 10¹⁴ FLOP/s per GPU: het tempo van Meta, uitgerekend door de course. De meeste makers publiceren geen van beide getallen; DeepSeek publiceerde de GPU-uren van DeepSeek-V3, in drie delen.

        **De machines uit Veldhoven.** Een chip krijgt de patronen door lithografie: een machine schijnt licht door een masker op een schijf silicium, stap voor stap. Hoe fijner het patroon, hoe korter de golflengte van het licht moet zijn. DUV-machines gebruiken diep-ultraviolet licht van 248 of 193 nanometer; EUV-machines gebruiken extreem ultraviolet licht van 13,5 nanometer. ASML, met het hoofdkantoor in Veldhoven, schrijft over EUV dat de techniek uniek is voor ASML en chips afdrukt met licht van een golflengte van slechts 13,5 nm. Toen anderen stopten met EUV, werkte ASML met partners en leveranciers door tot een werkende machine. Volgens ASML drukken EUV-systemen de meest ingewikkelde patronen van een chip af, en DUV-systemen de rest, en maakt EUV de massaproductie van de meest geavanceerde chips ter wereld mogelijk. In 2025 had ASML meer dan 44.000 medewerkers (fte) en een netto-omzet van 32,7 miljard euro. Zo werd de vraag wie deze machines mag kopen een vraag van wereldpolitiek, en heeft een bedrijf in Veldhoven een drukmiddel in handen.

        **De getallen in code.** `C.RATE` is het tempo van Meta: `3.42e14`. Python schrijft 3,42 × 10¹⁴ als `3.42e14`, in wetenschappelijke notatie, en `1e25` is 10²⁵. Python print een grote float ook zo, zoals `3.6e+20` voor 3,6 × 10²⁰. `C.DEEPSEEK` bevat de H800-GPU-uren van de drie delen van DeepSeek-V3: pretraining, langere teksten en post-training. `C.MODELS` is een dict met de trainingscompute van zeven modellen in FLOP: OpenAI publiceerde de compute van BERT-Large, T5-11B en GPT-3 175B, en de course schat de compute van drie Llama 3.1-modellen en DeepSeek-V3 uit de GPU-uren en `C.RATE`. `C.RULES` bevat de grenzen van de twee regels: `{"AI Act": 1e25, "SB 53": 1e26}`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **compute governance** | kom-PJOET GAH-ver-nens | AI sturen via de benodigde chips en het benodigde rekenwerk: de chips en het rekenwerk volgen, beperken of er voorwaarden aan verbinden | `C.RULES` |
        | **EUV-lithografie** | ee-uu-vee-lie-too-gra-FIE | de fijnste patronen van een chip afdrukken met extreem ultraviolet licht van 13,5 nanometer; alleen ASML maakt de machines | |
        | `1e25` | één e vijfentwintig | wetenschappelijke notatie in Python: 1 × 10²⁵, als float | `C.RULES["AI Act"]` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De course las de regels zoals de regels op 3 december 2026 waren. De Commissie kan de 10²⁵ van de AI Act aanpassen, en kan ook een model onder deze grens aanwijzen als model met een systeemrisico. SB 53 telt de compute van fine-tuning en latere wijzigingen ook mee."),
        L.watch_out("Trainingscompute is geen maat voor risico: een grens vangt grote trainingen, wat het model ook kan. Heim en Koessler zien de grens als een eerste filter, met daarna een nadere blik."),
        L.watch_out("De schattingen van de course nemen één tempo voor elke GPU: het tempo van Meta. Het tempo van een echte training hangt af van de chip, het getalformaat en de software; DeepSeek trainde op H800-GPU's, niet op H100-GPU's."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo houd je een training tegen de grenzen van regels:

    1. Zoek de GPU-uren van elk deel van de training op, in een model card of een rapport.
    2. Vermenigvuldig de uren met 3600 voor seconden, en met het tempo per GPU in FLOP/s.
    3. Tel de delen op: dat is de trainingscompute, in FLOP.
    4. Vergelijk de uitkomst met een grens, zoals `1e25`, met `>`: de regels zeggen groter dan.
    5. Voor een dict met modellen: houd de namen boven de grens over, in een `set()`.
    6. Voor één training: verzamel de namen van de regels met een grens onder de training, in een lijst.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat staat er in `C.MODELS` en `C.RULES`? De cel laat `C.RATE` en `C.DEEPSEEK` zien, de trainingscompute van Llama 3.1 405B uit de GPU-uren, het aantal modellen en de compute van GPT-3 175B, de regels, en of Llama 3.1 405B over de grens van de AI Act gaat. Voer de cel uit.
    """)
    return


@app.cell
def example_compute():
    print(C.RATE, C.DEEPSEEK)
    print(30840000 * 3600 * C.RATE)
    print(len(C.MODELS), C.MODELS["GPT-3 175B"])
    print(C.RULES)
    print(C.MODELS["Llama 3.1 405B"] > C.RULES["AI Act"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Python print `C.RATE` als `342000000000000.0`, en gebruikt wetenschappelijke notatie pas vanaf 10¹⁶: 30,84 miljoen GPU-uren keer 3600 keer `C.RATE` geeft `3.7970208e+25`, ongeveer de 3,8 × 10²⁵ van Meta. `C.DEEPSEEK` is `[2664000, 119000, 5000]`. `C.MODELS` bevat `7` modellen, GPT-3 175B met `3.14e+23` FLOP. `print(C.RULES)` laat `{'AI Act': 1e+25, 'SB 53': 1e+26}` zien, en `True` zegt dat Llama 3.1 405B over de 10²⁵ van de AI Act gaat. In Oefening 1 schat `training_flop` de trainingscompute uit GPU-uren; in Oefening 2 geeft `above` de modellen boven een grens; in Oefening 3 geeft `rules_crossed` de regels voor een training.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_training_flop():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van GPU-uren naar FLOPs

        `training_flop(parts, rate)` schat de trainingscompute van een model in FLOP. `parts` is een lijst met de GPU-uren van elk deel van de training, zoals `C.DEEPSEEK`, en `rate` het aantal FLOP/s van elke GPU, zoals `C.RATE`. `total` begint bij 0, en de loop gaat door `parts`, één `hours` per keer. Vervang de `...` door de nieuwe waarde van `total`: de vorige waarde, plus de FLOPs van dit deel, met 3600 seconden in elk uur.

        De check roept `training_flop([1000], 1e14)` aan, en dat moet `3.6e+20` geven. Daarna `training_flop([500000], 4e14)`, dat `7.2e+23` moet geven. Daarna volgen meer gevallen, onder andere met `C.DEEPSEEK`, de 30,84 miljoen GPU-uren van Llama 3.1 405B, en een lege lijst.
        """),
        L.task("Laat `total` groeien met de FLOPs van elk deel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_training_flop():
    box_training_flop = L.code_box("training_flop", lines=6)
    box_training_flop
    return (box_training_flop,)


@app.cell(hide_code=True)
def check_training_flop(box_training_flop):
    result_training_flop = L.check("training_flop", box_training_flop.value)
    result_training_flop
    return (result_training_flop,)


@app.cell(hide_code=True)
def hints_training_flop():
    L.hints(
        "training_flop",
        [
            "Elk van de `hours` is 3600 seconden, en in elke seconde doet een GPU `rate` FLOPs. Wat tel je bij `total` op voor één deel, en hoe houdt `total` de eerdere delen vast?",
            "Controleer met de hand met `training_flop([1000], 1e14)`: 1000 uur is 3.600.000 seconden, en 3.600.000 × 10¹⁴ is 3,6 × 10²⁰. De check verwacht dus `3.6e+20`.",
            "`        total = total ___ hours ___ 3600 ___ rate`",
        ],
        why="`total + hours * 3600 * rate` telt de FLOPs van dit deel op bij de vorige waarde van `total`. De check laat eerst gevallen zien waarin elke training één deel heeft, zodat een functie zonder `total` pas bij de andere gevallen fout gaat, zoals bij `training_flop(C.DEEPSEEK, C.RATE)`, met dan alleen de 5000 uur post-training.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_above():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Boven de grens

        `above(models, threshold)` geeft de set met namen van de modellen in `models` met een trainingscompute groter dan `threshold`. `models` is een dict zoals `C.MODELS`, met een naam als key en een trainingscompute in FLOP als waarde. `names` begint als een lege `set()`, en de loop gaat door `models.items()`, één `name` en `flop` per keer; als de voorwaarde na `if` klopt, zet `names.add(name)` de naam in de set. Vervang de `...` door deze voorwaarde: `flop` is groter dan `threshold`.

        De check roept `above(C.MODELS, 1e24)` aan, en dat moet `{"DeepSeek-V3", "Llama 3.1 405B", "Llama 3.1 70B", "Llama 3.1 8B"}` geven. Daarna `above(C.MODELS, 1e25)`, dat `{"Llama 3.1 405B"}` moet geven. Daarna volgen meer gevallen, onder andere met 1e26, een lege dict, en een model met precies 1e25.
        """),
        L.task("Laat de voorwaarde kloppen als `flop` groter is dan `threshold`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_above():
    box_above = L.code_box("above", lines=7)
    box_above
    return (box_above,)


@app.cell(hide_code=True)
def check_above(box_above):
    result_above = L.check("above", box_above.value)
    result_above
    return (result_above,)


@app.cell(hide_code=True)
def hints_above():
    L.hints(
        "above",
        [
            "De voorwaarde vergelijkt twee getallen: `flop`, de trainingscompute van één model, en `threshold`. Welk teken vraagt of het eerste groter is dan het tweede, net als in de laatste regel van het uitgewerkte voorbeeld?",
            "Controleer met de hand met `above(C.MODELS, 1e25)`: Llama 3.1 405B heeft ongeveer 3,8 × 10²⁵ FLOP, en Llama 3.1 70B ongeveer 8,6 × 10²⁴, onder de grens. De check verwacht dus `{\"Llama 3.1 405B\"}`.",
            "`        if flop ___ threshold:`",
        ],
        why="`flop > threshold` klopt voor elk model met meer trainingscompute dan de grens, zoals de AI Act zegt: groter dan. De check laat eerst gevallen zien waarin geen enkel model precies op de grens zit, zodat een functie met `>=` pas bij de andere gevallen fout gaat, zoals bij `above({\"A\": 1e25, \"B\": 2e25}, 1e25)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rules_crossed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke regels?

        `rules_crossed(flop, rules)` geeft de lijst met namen van de regels in `rules` met een grens onder de trainingscompute `flop`. `rules` is een dict zoals `C.RULES`. `names` begint als een lege lijst, en de loop gaat door `rules.items()`, één `name` en `threshold` per keer; als `flop` groter is dan `threshold`, krijgt `names` een nieuwe waarde. Vervang de `...` door deze waarde: de lijst `names` met `name` erbij aan het eind. In Python plakt `+` twee lijsten aan elkaar: `[1, 2] + [3]` geeft `[1, 2, 3]`.

        De check roept `rules_crossed(3.8e25, C.RULES)` aan, en dat moet `["AI Act"]` geven. Daarna `rules_crossed(5e24, C.RULES)`, dat `[]` moet geven. Daarna volgen meer gevallen, onder andere met 2e26, precies 1e25, en een dict met drie verzonnen regels.
        """),
        L.task("Laat `names` er `name` bij krijgen aan het eind, als de training over de grens gaat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rules_crossed():
    box_rules_crossed = L.code_box("rules_crossed", lines=7)
    box_rules_crossed
    return (box_rules_crossed,)


@app.cell(hide_code=True)
def check_rules_crossed(box_rules_crossed):
    result_rules_crossed = L.check("rules_crossed", box_rules_crossed.value)
    result_rules_crossed
    return (result_rules_crossed,)


@app.cell(hide_code=True)
def hints_rules_crossed():
    L.hints(
        "rules_crossed",
        [
            "`name` is een stuk tekst, en `+` plakt alleen een lijst aan een lijst. Hoe maak je van `name` een lijst met één item, en plak je deze lijst aan `names`?",
            "Controleer met de hand met `rules_crossed(3.8e25, C.RULES)`: 3,8 × 10²⁵ is groter dan de 10²⁵ van de AI Act en kleiner dan de 10²⁶ van SB 53. De check verwacht dus `[\"AI Act\"]`.",
            "`            names = names ___ [name]`",
        ],
        why="`names + [name]` maakt een nieuwe lijst met alle namen tot nu toe en deze naam aan het eind. De check laat eerst gevallen zien waarin een training hooguit één grens overschrijdt, zodat een functie met `[name]` pas bij de andere gevallen fout gaat, zoals bij `rules_crossed(2e26, C.RULES)`, met allebei de regels.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_lever():
    mo.md(r"""
    ### Oefening 4. Een drukmiddel in Veldhoven

    Een bedrijf in Veldhoven speelt een rol in de wereldpolitiek, zonder zelf één AI-chip te maken.
    """)
    return


@app.cell(hide_code=True)
def choice_lever_cell():
    choice_lever = L.choice(
        "lever",
        question="Waarom is ASML een drukmiddel in compute governance?",
        options={
            "chips": "Het bedrijf maakt meer AI-chips dan elk ander bedrijf",
            "right": "Alleen ASML maakt EUV-machines, voor de fijnste patronen van de meest geavanceerde chips",
            "models": "Het bedrijf traint de grootste AI-modellen van Europa",
            "law": "De AI Act laat ASML beslissen welke modellen boven 10²⁵ FLOP in de EU getraind mogen worden, na een check van de risico's",
        },
        correct="right",
        why={
            "right": "Goed: niemand anders maakt deze machines, en de fabrieken voor de meest geavanceerde chips hebben de machines nodig. Wie zou moeten beslissen waar de machines heen mogen?",
            "chips": "ASML maakt de machines voor het afdrukken van chips, niet de chips zelf. Wat heeft een chipfabriek nodig van ASML?",
            "models": "ASML bouwt lithografiemachines en traint geen grote modellen. Welke machines zijn uniek voor ASML?",
            "law": "De AI Act geeft een bedrijf zo'n macht niet; boven 10²⁵ FLOP krijgt de aanbieder van een model extra plichten. Wat hebben anderen nodig van ASML?",
        },
    )
    choice_lever
    return (choice_lever,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie bestuurt AI wereldwijd? Een regimecomplex](/course/open/gov-multilateral?lang=nl) stond geen enkel orgaan boven de andere. Hier trekken regels op twee plekken een grens bij een hoeveelheid rekenwerk, want compute is te zien en te tellen. In [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) gaven GPU-uren de kosten van een training; hier geven de GPU-uren de compute. Volgens je `training_flop` kostte DeepSeek-V3 ongeveer 3,4 × 10²⁴ FLOP en Llama 3.1 405B ongeveer 3,8 × 10²⁵. Volgens je `above` zit alleen Llama 3.1 405B van `C.MODELS` boven de 10²⁵ van de AI Act, en volgens je `rules_crossed` valt geen enkel model onder de 10²⁶ van SB 53. De meest geavanceerde chips hebben EUV-machines nodig, en alleen ASML in Veldhoven maakt deze machines: een drukmiddel van compute governance. In *Exportcontroles op chips* zie je hoe landen dit drukmiddel gebruiken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_lever, result_above, result_rules_crossed, result_training_flop):
    L.wrap_up(result_training_flop, result_above, result_rules_crossed, choice_lever)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
