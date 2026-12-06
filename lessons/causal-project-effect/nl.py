# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les causal-project-effect. Route: course/route/lessen/onzekerheid.yaml. Checks, de wereld van de course, de afbeeldingen en het verslag: checks.py; het bestand dat de course in je project zet: project/prob/sim.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import draw
    from everything_ai.lesson import lesson

    L = lesson("causal-project-effect", "nl")
    C = L.checks   # de wereld van de bijles, de functies van de course, de afbeeldingen en het verslag


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Confounder, mediator of collider: een causaal diagram lezen](/course/open/causal-diagrams?lang=nl) en [Project: je eigen Bayesian network](/course/open/prob-project-network?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="Door regen nemen mensen vaker de bus, en door regen komen mensen vaker te laat; de bus zelf verandert ook hoe laat iemand is. Hoe vergelijk je, om te vinden wat de bus doet met te laat komen?",
        options={
            "right": "Binnen de groepen van regen: eerst op regendagen, dan op droge dagen",
            "all": "Iedereen samen, zonder groepen",
            "late": "Binnen de groepen van te laat komen",
            "bus": "Binnen de groepen van de bus, zodat je mensen met de bus met elkaar vergelijkt",
        },
        correct="right",
        why={
            "right": "Goed: regen veroorzaakt de bus en te laat komen, en is een confounder. Binnen één soort dag mengt regen niet meer mee in de vergelijking. Je project doet in deze les hetzelfde, voor elke set confounders.",
            "all": "Op regendagen nemen meer mensen de bus en komen meer mensen hoe dan ook te laat. Wat doet dat met de vergelijking van iedereen samen? Zie [Confounder, mediator of collider: een causaal diagram lezen](/course/open/causal-diagrams?lang=nl).",
            "late": "Te laat komen is de uitkomst om te verklaren. Wat valt er te vergelijken in een groep waarin iedereen te laat is? Zie [Confounder, mediator of collider: een causaal diagram lezen](/course/open/causal-diagrams?lang=nl).",
            "bus": "Binnen een groep van de bus nam iedereen de bus, of niemand. Wat valt er dan nog te vergelijken? Zie [Confounder, mediator of collider: een causaal diagram lezen](/course/open/causal-diagrams?lang=nl).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def quick_check_row():
    quick_row = L.choice(
        "quick-row",
        question="In je netwerk is `parents[\"late\"]` gelijk aan `[\"tree\", \"works\"]`. Welke key van de tabel van late hoort bij een boom op het spoor zonder werk aan het spoor?",
        options={
            "right": "`(True, False)`",
            "flip": "`(False, True)`",
            "dict": "`{\"tree\": True, \"works\": False}`",
            "names": "`(\"tree\", \"works\")`, de namen van de ouders in de volgorde van de lijst",
        },
        correct="right",
        why={
            "right": "Goed: de key van een rij is een tuple van de waarden van de ouders, in de volgorde van de lijst: eerst de boom, dan het werk. In deze les volgen de ouders van je wereld de rijen op dezelfde manier.",
            "flip": "Welke ouder staat eerst in de lijst `[\"tree\", \"works\"]`, en welke waarde heeft deze ouder hier? Zie [Project: je eigen Bayesian network](/course/open/prob-project-network?lang=nl).",
            "dict": "Dat zegt hetzelfde, alleen gebruikt een tabel een kortere key voor elke rij. Wat voor key gaf `row`? Zie [Project: je eigen Bayesian network](/course/open/prob-project-network?lang=nl).",
            "names": "De namen zijn hetzelfde voor elke rij van de tabel. Wat verandert er van rij tot rij? Zie [Project: je eigen Bayesian network](/course/open/prob-project-network?lang=nl).",
        },
    )
    quick_row
    return (quick_row,)


@app.cell(hide_code=True)
def text_why():
    mo.vstack([
        mo.md(r"""
        ## Waarom

        In [Confounder, mediator of collider: een causaal diagram lezen](/course/open/causal-diagrams?lang=nl) bouwde de course drie werelden, en vergeleek jij binnen groepen. Bij echte data vertelt niemand je of een schatting het echte effect vond. Een gesimuleerde wereld is de enige plek waar je het effect wel kent, omdat je het zelf in de tabellen hebt gezet: daar test je een manier van schatten, voordat je erop vertrouwt bij data uit de echte wereld. In deze tweede stap van je project krijgt je wereld een `draw` om er mensen uit te trekken, een `intervene` om een oorzaak vast te zetten, en een `within` om binnen groepen te vergelijken; een verslag zet drie schattingen naast het effect dat je erin bouwde.

        **Een voorbeeld uit het dagelijks leven.** Een school ziet dat leerlingen met bijles minder vaak slagen dan leerlingen zonder bijles. Moet de school stoppen met de bijles? Eerst hoort de school te vragen wie bijles krijgt: vooral leerlingen met een achterstand.
        """),
        draw.project_steps(["Je Bayesian network", "Verband of oorzaak?"], 1,
                           here_label="← vandaag", title="Waar je project staat: prob"),
    ])
    return


@app.cell(hide_code=True)
def predict_tutoring():
    guess_tutoring = L.guess(
        "tutoring",
        question="In de wereld van de course met 5.000 leerlingen slaagt 69 % van de leerlingen met bijles, en 80 % van de leerlingen zonder. Wat heeft de course in de tabellen van deze wereld gezet?",
        options={
            "right": "Bijles maakt de kans om te slagen 0,13 groter",
            "lowers": "Bijles maakt de kans om te slagen ongeveer 0,11 kleiner",
            "nothing": "Bijles verandert de kans om te slagen niet",
            "mixed": "Bijles maakt de kans om te slagen kleiner bij een achterstand, en groter voor de rest",
        },
        reveal="**Bijles maakt de kans om te slagen 0,13 groter.** Bij een achterstand komt er 0,2 bij, voor de rest 0,1. Maar leerlingen met een achterstand krijgen veel vaker bijles, 70 % tegenover 10 %, en slagen hoe dan ook minder vaak. De meeste leerlingen met bijles hadden een achterstand, en voor iedereen samen wijst de vergelijking de verkeerde kant op. In deze les bouw je zelf zo'n wereld en vind je de 0,13 terug.",
    )
    guess_tutoring
    return (guess_tutoring,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een gesimuleerde wereld.** Je wereld is een netwerk zoals in [Project: je eigen Bayesian network](/course/open/prob-project-network?lang=nl), met `"parents"` en `"tables"`, en nu beweert elke pijl een oorzaak. Om één persoon te trekken ga je de nodes langs, zo dat elke node na de ouders komt: `order(parents)` geeft zo'n volgorde. Elke node krijgt een eigen willekeurig getal tussen 0 en 1, en is ja als dat getal onder de kans op ja in de rij ligt. Een rij met 0,3 maakt dan ongeveer 30 % van de mensen ja. Doe dat 5.000 keer, en je hebt 5.000 mensen uit een wereld waarvan je alles weet: een **simulatie**.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Het effect dat je erin bouwde.** Het **causaal effect** van een oorzaak op een uitkomst is hoeveel de kans op de uitkomst verandert als je de oorzaak verandert. In je wereld reken je het uit met de tabellen: geef iedereen de oorzaak, dan niemand, en vraag je netwerk hoe vaak de uitkomst ja is. In de wereld van de course slaagt 84,5 % van de leerlingen als iedereen bijles krijgt, en 71,5 % als niemand bijles krijgt: een effect van 0,13. Voor de oorzaak bij iedereen haalt `intervene` de pijlen naar de oorzaak weg, en krijgt de oorzaak een tabel met één rij, ja met kans `p`: met `p` 1 krijgt iedereen de oorzaak, met 0 niemand.

        **Drie schattingen.** Bij echte data ken je de tabellen niet, alleen de mensen. De *ruwe vergelijking* neemt het aandeel ja voor de uitkomst onder de mensen met de oorzaak, min het aandeel onder de mensen zonder: `gap` in je project. *Binnen groepen* van een confounder vergelijk je in elke groep apart, en weeg je elke groep met het aandeel; bij meer confounders is elke combinatie van de waarden een groep, en `situations` uit je eerste stap geeft alle groepen. In een *experiment* beslist een munt wie de oorzaak krijgt: `intervene` met `p` 0,5. De munt weet niets van de mensen, en verder gaat niets meer samen met de oorzaak: de ruwe vergelijking van het experiment geeft het causaal effect. Zo werkt ook een **randomized controlled trial**, de manier om nieuwe medicijnen te testen: het toeval beslist wie het medicijn krijgt.
        """),
        L.watch_out("Binnen groepen vind je het effect alleen als je diagram klopt en er geen confounder ontbreekt. Een munt heeft geen diagram nodig, maar je kunt niet altijd een munt gebruiken: niemand mag mensen laten roken op het opgooien van een munt."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **simulatie** | data gemaakt met willekeurige getallen, door een model met regels van je eigen keuze | 5.000 leerlingen getrokken uit de wereld van de bijles |
    | **causaal effect** | hoeveel de kans op een uitkomst verandert als je de oorzaak verandert: met de oorzaak voor iedereen, min met de oorzaak voor niemand | 0,845 − 0,715 = 0,13 voor bijles |
    | **randomized controlled trial** | een experiment waarin het toeval beslist wie de behandeling krijgt | een munt beslist wie bijles krijgt |
    | `order(parents)` | de nodes in een volgorde waarin elke node na de ouders komt | `["behind", "tutoring", "passes"]` |
    | `numbers[node] < p` | `True` met kans `p`, voor een willekeurig getal tussen 0 en 1 | `0.12 < 0.3` is `True` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit of een schatting een causaal effect vindt:

    1. Schrijf een wereld met het effect erin: een netwerk met pijlen voor oorzaken.
    2. Trek er mensen uit: ga de nodes op volgorde langs, en maak elke node ja als het willekeurige getal onder de kans op ja in de rij ligt.
    3. Reken het ingebouwde effect uit: de kans op de uitkomst met de oorzaak voor iedereen, min met de oorzaak voor niemand.
    4. Schat het effect met alleen de mensen: de ruwe vergelijking, de vergelijking binnen groepen van de confounders, en een experiment met een munt.
    5. Zet elke schatting naast het ingebouwde effect.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 voor één leerling, met de hand, en dan voor dezelfde leerling als een munt beslist. Voer de cel uit.
    """)
    return


@app.cell
def example_one():
    tables = C.WORLD["tables"]
    numbers = {"behind": 0.12, "tutoring": 0.62, "passes": 0.55}
    behind = numbers["behind"] < tables["behind"][()][True]
    tutoring = numbers["tutoring"] < tables["tutoring"][(behind,)][True]
    passes = numbers["passes"] < tables["passes"][(tutoring, behind)][True]
    print(behind, tutoring, passes)
    tutoring = numbers["tutoring"] < 0.5
    passes = numbers["passes"] < tables["passes"][(tutoring, behind)][True]
    print(tutoring, passes)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    0,12 ligt onder 0,3, en deze leerling heeft een achterstand. 0,62 ligt onder 0,7, de kans op bijles bij een achterstand, en de leerling krijgt bijles; 0,55 ligt onder 0,6, en de leerling slaagt. In het experiment beslist een munt: 0,62 ligt niet onder 0,5, en de leerling krijgt geen bijles. Met dezelfde 0,55 zakt de leerling nu, want zonder bijles slaagt een leerling met een achterstand met kans 0,4. Dezelfde leerling met hetzelfde geluk, in een andere wereld.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_world():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Je wereld

        Een wereld is een dictionary zoals het netwerk van je eerste stap, met `"parents"` en `"tables"`. De tabellen van de wereld van de course staan er al: een achterstand (`behind`) voor 30 % van de leerlingen, bijles (`tutoring`) voor 70 % van de leerlingen met een achterstand en 10 % van de rest, en slagen (`passes`) voor elke combinatie van bijles en achterstand. Vervang de twee `...` door de lijsten met ouders van `tutoring` en van `passes`: de nodes met een pijl ernaartoe. In de rijen van `passes` staat bijles eerst en achterstand als tweede: rij `(True, False)` is een leerling met bijles zonder achterstand. Maak `world` daarna gerust je eigen wereld, met andere getallen, andere namen of meer nodes.

        De check kijkt of de course je wereld kan gebruiken: een tabel voor elke node, een rij voor elke combinatie van de waarden van de ouders, en geen pijlen in een kring. Lukt dat, dan bewaart de check je wereld in je project, als `work/projects/prob/world.py`.
        """),
        L.task("Vul de ouders van `tutoring` en van `passes` in, en maak de wereld gerust je eigen wereld."),
    ])
    return


@app.cell(hide_code=True)
def exercise_world():
    box_world = L.code_box("world", lines=11)
    box_world
    return (box_world,)


@app.cell(hide_code=True)
def check_world(box_world):
    result_world = L.check("world", box_world.value)
    result_world
    return (result_world,)


@app.cell(hide_code=True)
def hints_world():
    L.hints(
        "world",
        [
            "Een pijl gaat van elke oorzaak naar wat de oorzaak verandert. Een achterstand verandert de kans op bijles; welke twee nodes veranderen de kans om te slagen?",
            "Een lijst met ouders volgt de volgorde van de waarden in de rijen van de tabel. Een rij van `tutoring` heeft één waarde, de achterstand; een rij van `passes` heeft er twee, eerst bijles.",
            "`    \"parents\": {\"behind\": [], \"tutoring\": [\"behind\"], \"passes\": [___, ___]},`",
        ],
        why="`\"tutoring\": [\"behind\"]` en `\"passes\": [\"tutoring\", \"behind\"]`: bijles heeft één ouder, de achterstand, en slagen heeft er twee, in de volgorde van de waarden in de rijen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_draw():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Trek een persoon

        `draw(network, numbers)` maakt één persoon uit een netwerk: een dictionary van elke node naar `True` of `False`. `numbers` bevat een willekeurig getal tussen 0 en 1 voor elke node, en `person` groeit node voor node, in de volgorde van `order(parents)`, uit `work/projects/prob/sim.py`, een bestand van de course in je project. Vervang de `...`: `p` is de kans dat `node` ja is, het getal voor `True` in de rij van de ouders in `tables[node]`. `row(person, parents[node])` uit je eerste stap geeft de key van deze rij: de waarden van de ouders in `person`.

        De check roept `draw(WORLD, {"behind": 0.12, "tutoring": 0.62, "passes": 0.55})` aan, de leerling van het uitgewerkte voorbeeld, en `{"behind": True, "tutoring": True, "passes": True}` moet terugkomen. Dan nog vijf: twee andere leerlingen, dezelfde wereld met `passes` vooraan (`BACKWARDS`), het treinnetwerk van je eerste stap (`TRAIN`) en één munt (`COIN`). Is het goed, dan bewaart de check je functie in je project, als `work/projects/prob/draw.py`.
        """),
        L.task("Geef `p` de kans op ja uit de rij van de ouders van `node`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_draw():
    box_draw = L.code_box("draw", lines=12)
    box_draw
    return (box_draw,)


@app.cell(hide_code=True)
def check_draw(box_draw):
    result_draw = L.check("draw", box_draw.value)
    result_draw
    return (result_draw,)


@app.cell(hide_code=True)
def hints_draw():
    L.hints(
        "draw",
        [
            "In het uitgewerkte voorbeeld was `tables[\"tutoring\"][(behind,)][True]` de kans op bijles voor een leerling met een achterstand.",
            "Hier is de rij `row(person, parents[node])`, voor elke node.",
            "`        p = tables[node][___][True]`",
        ],
        why="`tables[node][row(person, parents[node])][True]` neemt de tabel van de node, de rij met de waarden van de ouders in `person`, en de kans op ja in deze rij.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_intervene():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Zet de oorzaak vast

        `intervene(network, cause, p)` geeft een nieuw netwerk waarin alleen het toeval nog over `cause` beslist, met kans `p`. `parents` en `tables` beginnen als kopieën, gemaakt met `dict`, en het oude netwerk blijft zoals het was. Vervang de twee `...`: de oorzaak krijgt geen ouders, en een tabel met één rij, het lege tuple `()`, met kans `p` voor ja en `1 - p` voor nee. Met `p` 1 krijgt iedereen de oorzaak, met 0 niemand, en met 0,5 beslist een munt.

        De check roept `intervene(WORLD, "tutoring", 0.5)` aan, en de wereld met `parents["tutoring"] = []` en `tables["tutoring"] = {(): {True: 0.5, False: 0.5}}` moet terugkomen. Dan nog vijf: bijles voor iedereen en voor niemand, slagen en een achterstand vastgezet, en de late trein van `TRAIN`. Is het goed, dan bewaart de check je functie in je project, als `work/projects/prob/intervene.py`.
        """),
        L.task("Neem de oorzaak de ouders af, en geef de oorzaak één rij met `p` voor ja."),
    ])
    return


@app.cell(hide_code=True)
def exercise_intervene():
    box_intervene = L.code_box("intervene", lines=7)
    box_intervene
    return (box_intervene,)


@app.cell(hide_code=True)
def check_intervene(box_intervene):
    result_intervene = L.check("intervene", box_intervene.value)
    result_intervene
    return (result_intervene,)


@app.cell(hide_code=True)
def hints_intervene():
    L.hints(
        "intervene",
        [
            "Een node zonder ouders, zoals `behind`, heeft de ouders `[]` en een tabel met één rij: `{(): {True: 0.3, False: 0.7}}`.",
            "De oorzaak wordt zo'n node, met `p` voor ja.",
            "`    tables[cause] = {(): {True: ___, False: ___}}`",
        ],
        why="`parents[cause] = []` haalt de pijlen naar de oorzaak weg, en `tables[cause] = {(): {True: p, False: 1 - p}}` geeft de oorzaak één rij: ja met kans `p`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_within():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. Binnen groepen, voor elke set confounders

        `within(people, cause, effect, confounders)` vergelijkt binnen groepen, zoals de `within` van [Confounder, mediator of collider: een causaal diagram lezen](/course/open/causal-diagrams?lang=nl), nu voor een lijst mensen en een willekeurig aantal confounders. `situations(confounders)` uit je eerste stap geeft elke combinatie van de waarden, één `values` per keer: met `["behind"]` twee, `{"behind": True}` en `{"behind": False}`; zonder confounders één, `{}`, waar elke persoon bij past. Vervang de twee `...`: `group`, de mensen waarvoor `fits(person, values)` waar is, en het gewicht van de groep, het aandeel van alle `people`, met `len`. `gap(group, cause, effect)` uit `work/projects/prob/sim.py` geeft de ruwe vergelijking binnen de groep, en `total` telt de gewogen verschillen op.

        `PEOPLE` bevat de 5.000 leerlingen van de wereld van de course, getrokken met de `draw` van de course. De check roept `within(PEOPLE, "tutoring", "passes", ["behind"])` aan, en ongeveer 0,134 moet terugkomen. Dan nog vijf, waaronder helemaal geen confounders, de leerlingen van het experiment (`COIN_PEOPLE`) en twee confounders in het treinnetwerk (`TRAIN_PEOPLE`). Is het goed, dan bewaart de check je functie in je project, als `work/projects/prob/within.py`.
        """),
        L.task("Houd de mensen bij deze waarden, en weeg elke groep met het aandeel van alle mensen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_within():
    box_within = L.code_box("within", lines=10)
    box_within
    return (box_within,)


@app.cell(hide_code=True)
def check_within(box_within):
    result_within = L.check("within", box_within.value)
    result_within
    return (result_within,)


@app.cell(hide_code=True)
def hints_within():
    L.hints(
        "within",
        [
            "`[person for person in people if ...]` houdt de mensen waarvoor de voorwaarde waar is.",
            "De voorwaarde is `fits(person, values)`, en het aandeel van een groep is de grootte gedeeld door het aantal van alle mensen.",
            "`        total = total + len(group) / ___ * gap(group, cause, effect)`",
        ],
        why="`[person for person in people if fits(person, values)]` houdt de groep, en `len(group) / len(people)` is het aandeel: gewogen en opgeteld 0,134 binnen de groepen van de achterstand, dicht bij het ingebouwde 0,13.",
    )
    return


@app.cell(hide_code=True)
def text_report():
    mo.md(r"""
    ### Je verslag

    Het verslag laat je project draaien op je wereld. Je `draw` maakt 5.000 mensen, en je `intervene` met `p` 0,5 maakt de wereld van het experiment, met 5.000 eigen mensen, getrokken met dezelfde willekeurige getallen. Dan volgen drie schattingen: de ruwe vergelijking met `gap`, je `within` met de groepen van je keuze, en `gap` in het experiment. Het ingebouwde effect komt van je `ask` uit de eerste stap, op je wereld met de oorzaak voor iedereen en voor niemand. Kies een oorzaak, een gevolg en de groepen: de afbeelding markeert je keuze in je wereld. Haalt een deel van je project de check nog niet, dan neemt de versie van de course de plaats in, en de afbeelding zegt welke.
    """)
    return


@app.cell(hide_code=True)
def report_choose(result_draw, result_intervene, result_within, result_world):
    (result_world, result_draw, result_intervene, result_within)   # opnieuw gemaakt na een check, die je code bewaart
    _start = C.report_choices()
    report_cause = mo.ui.dropdown(options=_start["names"], value=_start["cause"], label="Oorzaak")
    report_effect = mo.ui.dropdown(options=_start["names"], value=_start["effect"], label="Gevolg")
    report_groups = mo.ui.multiselect(options=_start["names"], value=_start["groups"], label="Vergelijk binnen groepen van")
    mo.hstack([report_cause, report_effect, report_groups], justify="start", wrap=True)
    return report_cause, report_effect, report_groups


@app.cell(hide_code=True)
def report_picture(report_cause, report_effect, report_groups):
    mo.Html(C.report(L.lang, report_cause.value, report_effect.value, report_groups.value))
    return


@app.cell(hide_code=True)
def save_cell():
    save_button = mo.ui.run_button(label="Bewaar het verslag")
    save_button
    return (save_button,)


@app.cell(hide_code=True)
def demo_save(report_cause, report_effect, report_groups, save_button):
    _msg = None
    if save_button.value:
        try:
            _text = C.report_text(L.lang, report_cause.value, report_effect.value, report_groups.value)
            _msg = f"*Bewaard als `{C.save(_text)}`, met je oorzaak, gevolg en groepen.*"
        except OSError:
            _msg = "*Het verslag kon niet bewaard worden: bestaat de map `work/projects/prob/`, en mag de course erin schrijven?*"
    mo.output.replace(mo.md(_msg)) if _msg else mo.output.clear()
    return


@app.cell(hide_code=True)
def text_after_report():
    mo.md(r"""
    In de wereld van de course geeft de ruwe vergelijking −0,107: de leerlingen met bijles slagen minder vaak. Binnen de groepen van `behind` komt er 0,134 uit, en uit het experiment 0,130, allebei dicht bij het ingebouwde 0,130. Probeer in dezelfde wereld ook een andere vraag: `behind` als oorzaak en `passes` als gevolg, binnen de groepen van `tutoring`. Nu is `tutoring` een mediator, en binnen de groepen mist de schatting het deel van het effect via de bijles.

    ### Oefening 5. Waarom de munt werkt
    """)
    return


@app.cell(hide_code=True)
def choice_coin_cell():
    choice_coin = L.choice(
        "coin",
        question="In je verslag vindt het experiment met een munt het ingebouwde effect, zonder iets te weten over `behind`. Waarom werkt dat?",
        options={
            "right": "De munt beslist wie bijles krijgt, en een achterstand verandert niet meer wie bijles krijgt",
            "more": "Het experiment heeft meer leerlingen dan de wereld zonder munt",
            "bigger": "Een munt maakt het effect van bijles groter",
            "arrow": "De munt haalt de pijl van `tutoring` naar `passes` weg, en slagen hangt dan niet meer af van bijles",
        },
        correct="right",
        why={
            "right": "Goed: de munt weet niets van de leerlingen, en de leerlingen met en zonder bijles lijken in al het andere op elkaar, ook in de achterstand. Wat er overblijft van de ruwe vergelijking is het effect van bijles. In de afbeelding van je wereld is de pijl van `behind` naar `tutoring` weg.",
            "more": "Beide werelden hebben 5.000 leerlingen, getrokken met dezelfde willekeurige getallen. Wat beslist in elke wereld wie bijles krijgt?",
            "bigger": "De tabellen van slagen zijn in beide werelden hetzelfde. Wat verandert er aan wie bijles krijgt?",
            "arrow": "Als slagen niet meer afhing van bijles, zou het experiment 0 vinden. Welke pijlen haalt `intervene` weg: de pijlen naar de oorzaak, of de pijlen vanuit de oorzaak?",
        },
    )
    choice_coin
    return (choice_coin,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1926 betoogde de statisticus Ronald Fisher, van het landbouwonderzoeksstation Rothamsted in Engeland, in *The arrangement of field experiments* dat elk stuk grond van een proefveld de behandeling door het toeval hoort te krijgen: zo kan geen verschil in de bodem doorgaan voor het effect van een meststof. In 1951 beschreef Edward Simpson in het *Journal of the Royal Statistical Society* hoe een verband in een hele tabel de andere kant op kan wijzen dan het verband in elk deel van de tabel; dat heet nu de paradox van Simpson, en de wereld van de bijles is er een voorbeeld van. In 1974 schreef Donald Rubin in het *Journal of Educational Psychology* hoe je het causaal effect van een behandeling schat, in onderzoek waarin het toeval beslist en in onderzoek zonder toeval.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Project: je eigen Bayesian network](/course/open/prob-project-network?lang=nl) gaf je project een manier om een netwerk op te schrijven en een `ask` voor elke vraag erover; hier werd het netwerk een wereld van oorzaken, en rekent je `ask` het ingebouwde effect uit. [Confounder, mediator of collider: een causaal diagram lezen](/course/open/causal-diagrams?lang=nl) vergeleek binnen de groepen van een confounder in drie werelden van de course; hier doet je `within` dat voor elke set confounders in een wereld van jezelf, en vindt een experiment met een munt het effect zonder confounders. Je project bevat nu `world.py`, `draw.py`, `intervene.py`, `within.py` en je verslag.

    Dit is de laatste les van de basis van Onzekerheid en causaliteit. Je hebt voorspellingen beoordeeld en gezien waarom geloof de kansregels moet volgen, toeval en niet weten uit elkaar gehouden, een fuzzy regelaar gebouwd, je eigen Bayesian network gebouwd en bevraagd, een getal geleerd met Bayes, gekozen met verwachte utiliteit en de prijs van een levensjaar in gezondheid, en een oorzaak achter een verband gevonden. Na de basis volgt dit domein onzekerheid in de tijd met hidden Markov models en het Kalman filter, en vindt het een posterior door te samplen en met variational inference.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_coin, result_draw, result_intervene, result_within, result_world):
    L.wrap_up(result_world, result_draw, result_intervene, result_within, choice_coin)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
