# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les causal-diagrams. Route: course/route/lessen/onzekerheid.yaml. Checks en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("causal-diagrams", "nl")
    C = L.checks   # de drie werelden, hun diagrammen, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Zien, doen, verbeelden: de ladder van causaliteit](/course/open/causal-ladder?lang=nl) en [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_ladder():
    quick_ladder = L.choice(
        "quick-ladder",
        question="In het dorp met de vitaminepil gaf zien 7,63 en doen 3,20. Waar komen de andere 4,43 punten vandaan?",
        options={
            "right": "Van sport: sporters nemen vaker de pil en scoren hoe dan ook hoger",
            "luck": "Van geluk: de ruis van elke persoon",
            "pill": "Van de pil, want de pil werkt beter dan doen laat zien",
            "coin": "Van de munt, want een muntexperiment vindt altijd een kleiner effect dan mensen met een eigen keuze",
        },
        correct="right",
        why={
            "right": "Sporters nemen de pil vaker en scoren hoe dan ook 10 punten hoger, en zien mengt sport door het effect van de pil. Deze les tekent dat als diagram, met sport als confounder.",
            "luck": "Geluk middelt uit over 2.000 mensen. Wat hadden de mensen met de pil vaker dan de rest? Zie [Zien, doen, verbeelden: de ladder van causaliteit](/course/open/causal-ladder?lang=nl).",
            "pill": "Doen zet de pil bij iedereen vast en meet alleen de pil. Wat verschilt er nog meer tussen de mensen met en zonder de pil? Zie [Zien, doen, verbeelden: de ladder van causaliteit](/course/open/causal-ladder?lang=nl).",
            "coin": "De munt veranderde niets aan de pil, alleen aan wie de pil neemt. Wat beslist dat als mensen zelf kiezen? Zie [Zien, doen, verbeelden: de ladder van causaliteit](/course/open/causal-ladder?lang=nl).",
        },
    )
    quick_ladder
    return (quick_ladder,)


@app.cell(hide_code=True)
def quick_check_parents():
    quick_parents = L.choice(
        "quick-parents",
        question="In het regennetwerk heeft nat gras twee ouders: regen en de sproeier. Wat zegt dat over de pijlen?",
        options={
            "right": "Er gaat een pijl van regen en een van de sproeier naar nat gras",
            "reverse": "Er gaan pijlen van nat gras naar regen en naar de sproeier",
            "each": "Regen en de sproeier veroorzaken elkaar",
            "both": "Het gras is alleen nat na regen en met de sproeier aan, allebei tegelijk op dezelfde dag",
        },
        correct="right",
        why={
            "right": "De ouders van een node zijn de nodes met een pijl naar deze node. In deze les zegt dezelfde dictionary met ouders welke rol een derde variabele speelt.",
            "reverse": "Welke kant wijst een pijl op: van een oorzaak naar het gevolg, of terug? Zie [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl).",
            "each": "Staat er in het netwerk een pijl tussen regen en de sproeier? Zie [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl).",
            "both": "De tabel van nat gras gaf 0,9 met alleen regen en 0,8 met alleen de sproeier. Wat zeggen de ouders, los van de getallen? Zie [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl).",
        },
    )
    quick_parents
    return (quick_parents,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een model leert uit data wat samengaat. Een beslissing vraagt wat oorzaak is en wat gevolg, en dat hangt vaak af van een derde variabele: wie een behandeling koos, welke patiënten het ziekenhuis haalden, welke sollicitanten een baan kregen en zo in de data belandden. Je kunt met deze variabele rekening houden door binnen de groepen te vergelijken of door naar één groep te kijken, en dat maakt een schatting goed of juist fout. Een causaal diagram tekent oorzaken en gevolgen met pijlen, en zegt welke van de twee gebeurt nog voordat je naar één getal kijkt.

    **Een voorbeeld uit het dagelijks leven.** Verhoogt studeren een cijfer? Vergelijk alleen leerlingen met evenveel goede antwoorden, en studeren lijkt niets te doen: via goede antwoorden verhoogt studeren het cijfer juist. Door de goede antwoorden vast te zetten verberg je precies het effect waar je naar zoekt.
    """)
    return


@app.cell(hide_code=True)
def predict_academy():
    guess_academy = L.guess(
        "academy",
        question="2.000 jonge sporters melden zich aan bij een sportacademie, en 555 komen erin. Onder de sporters met een plek scoren de sporters met talent 7,6 punten lager op inzet dan de rest. Hoe ver liggen sporters met en zonder talent uit elkaar onder alle 2.000 aanmeldingen?",
        options={
            "right": "Dicht bij 0 punten",
            "same": "7,6 punten, hetzelfde",
            "more": "Meer dan 7,6 punten",
            "half": "Ongeveer 4 punten, want de academie maakt alleen een deel van het verschil",
        },
        reveal="**0,00 punten.** In deze verzonnen wereld hebben talent en inzet niets met elkaar te maken. De academie neemt sporters met genoeg talent en inzet samen, en een sporter met talent komt dan binnen met minder inzet. Onder de toegelaten sporters lijken talent en inzet tegen elkaar in te gaan. Deze les laat zien wanneer zo'n vergelijking misleidt.",
    )
    guess_academy
    return (guess_academy,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een causaal diagram.** Een **causaal diagram** tekent elke variabele als een vak, met een pijl van elke oorzaak naar wat de oorzaak beïnvloedt. Het lijkt op het Bayesian network van [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl), en het beweert meer: elke pijl zegt dat het ene vak verandert als je het andere verandert. Wil je weten wat X met Y doet, kijk dan hoe een derde variabele Z met de twee samenhangt. Drie vormen dekken de basisgevallen.
        """),
        mo.Html(C.idea_html(L.lang)),
        mo.md(r"""
        **Confounder.** Z veroorzaakt X en Y: sport laat mensen vaker een pil nemen, en maakt mensen hoe dan ook fitter. Bij iedereen samen mengt de vergelijking het effect van de pil met het effect van sport, net als in het dorp van [Zien, doen, verbeelden: de ladder van causaliteit](/course/open/causal-ladder?lang=nl). Vergelijk in plaats daarvan binnen elke groep van sport, en weeg elke groep met het deel van de mensen in de groep: de confounder valt weg.

        **Mediator.** X veroorzaakt Z, en Z veroorzaakt Y: een deel van het effect loopt langs een weg via Z. Een leerapp laat mensen meer oefenen, en oefenen verhoogt de score op een toets; de app voegt ook zelf een beetje toe. Een **mediator** is een variabele op zo'n weg. Wil je het hele effect van de app zien, laat oefenen dan met rust: binnen een groep van oefenen is het deel via oefenen verdwenen.

        **Collider.** X en Y veroorzaken allebei Z: talent en inzet helpen allebei om op een academie te komen, en talent en inzet beïnvloeden elkaar niet. Een **collider** is een variabele met twee pijlen ernaartoe. Bij iedereen samen hangen talent en inzet niet samen, en dat klopt. Kijk alleen naar de toegelaten sporters, of vergelijk binnen de groepen van toelating, en er verschijnt een verband uit het niets: een sporter met talent kwam binnen met minder inzet. Dat is de **paradox van Berkson**, en data kiezen via een collider is een vorm van **selection bias**.
        """),
        mo.Html(C.academy_html(L.lang)),
        mo.md(r"""
        **Drie werelden.** De course simuleerde elke vorm met 2.000 verzonnen mensen en een ingebouwd effect. In de wereld van de pil voegt de pil 3 punten fitheid toe. In de wereld van de app beslist een munt wie de app krijgt; de app voegt zelf 1 punt toe en laat mensen vaker veel oefenen, 80 % tegen 30 %, en veel oefenen voegt 4 punten toe: gemiddeld 3 punten. In de wereld van de academie voegt talent niets toe aan inzet.
        """),
        L.watch_out("Uit data alleen haal je het verschil tussen een confounder, een mediator en een collider niet: in alle drie de vormen hangt Z samen met X en met Y. Het diagram komt uit wat je over de wereld weet, zoals wat eerst kwam: eerst sport en dan de pil, eerst de app en dan het oefenen."),
    ])
    return


@app.cell(hide_code=True)
def text_words():
    mo.md(r"""
    ### Nieuwe woorden en tekens

    | Woord | Wat het betekent | Voorbeeld |
    |---|---|---|
    | **causaal diagram** | vakken voor variabelen, met een pijl van elke oorzaak naar wat de oorzaak beïnvloedt | sport → pil |
    | **mediator** | een variabele op een weg van de oorzaak naar de uitkomst | oefenen, tussen de app en de score |
    | **collider** | een variabele met twee andere variabelen als oorzaak: twee pijlen wijzen ernaartoe | toelating, veroorzaakt door talent en inzet |
    | **selection bias** | een verband uit de manier waarop de data is gekozen, bijvoorbeeld alleen de mensen met een plek | alleen de toegelaten sporters |
    | `len(x_g) / len(x)` | het deel van alle mensen in een groep | 5 van 8 mensen: 0,625 |
    | `"Z" in parents["Y"]` | `True` als `"Z"` in de lijst met ouders van Y staat: er gaat een pijl van Z naar Y | `"Z" in ["X", "Z"]` is `True` |
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo lees je een causaal diagram om te schatten wat X met Y doet:

    1. Teken het diagram vanuit wat je over de wereld weet: een pijl van elke oorzaak naar wat de oorzaak beïnvloedt.
    2. Zoek de rol van de derde variabele Z: Z veroorzaakt X en Y (confounder), Z ligt op een weg van X naar Y (mediator), of X en Y veroorzaken allebei Z (collider).
    3. Vergelijk bij een confounder binnen de groepen van Z en weeg elke groep met het deel van de mensen. Vergelijk bij een mediator of een collider iedereen samen, en kies de data niet via Z.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 voor een confounder, met acht mensen uit een klein dorp. Voer de cel uit.
    """)
    return


@app.cell
def example_eight():
    import numpy as np

    pill = np.array([1, 1, 0, 1, 0, 0, 0, 0])
    sporty = np.array([1, 1, 1, 0, 0, 0, 0, 0])
    fitness = np.array([72.0, 74.0, 70.0, 64.0, 58.0, 60.0, 61.0, 61.0])
    print(fitness[pill == 1].mean() - fitness[pill == 0].mean())
    for group in (0, 1):
        p = pill[sporty == group]
        f = fitness[sporty == group]
        print(group, f[p == 1].mean() - f[p == 0].mean(), len(p) / len(pill))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Bij iedereen samen scoren de mensen met de pil 8,0 hoger. Binnen sport voegt de pil 4,0 toe bij de vijf mensen zonder sport en 3,0 bij de drie met sport. Groep 0, zonder sport, bevat 0,625 van de mensen, en groep 1 bevat 0,375. Gewogen: 4,0 × 0,625 + 3,0 × 0,375 = 3,625, minder dan de helft van 8,0.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_within():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Binnen groepen

        `within(x, y, z)` krijgt drie arrays van dezelfde lengte: `x`, 1 voor de oorzaak en 0 zonder, `y`, de uitkomst, en `z`, 1 of 0 voor de derde variabele. De `for` gaat door de twee groepen van `z`, één `group` tegelijk: `x_g` en `y_g` bevatten de `x` en `y` van de mensen met `z == group`. Vervang de twee keer `...`, stap 3 van het recept: `gap`, het gemiddelde van `y_g` waar `x_g == 1` min het gemiddelde waar `x_g == 0`, en het deel van alle mensen in deze groep. `total` telt de gewogen verschillen op.

        `PILL`, `FITNESS` en `SPORTY` bevatten de wereld van de pil. De check roept `within(PILL, FITNESS, SPORTY)` aan, en er moet ongeveer 3,00 uit komen. Daarna nog vijf, waaronder de werelden van de app en de academie en de acht mensen uit het uitgewerkte voorbeeld.
        """),
        L.task("Vergelijk binnen elke groep van `z`, en weeg elk verschil met het deel van de groep."),
    ])
    return


@app.cell(hide_code=True)
def exercise_within():
    box_within = L.code_box("within", lines=8)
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
            "In het uitgewerkte voorbeeld gaf `f[p == 1].mean() - f[p == 0].mean()` het verschil binnen één groep, en `len(p) / len(pill)` het deel van de groep.",
            "Hier heten de arrays van de groep `x_g` en `y_g`, en alle mensen staan in `x`.",
            "`        gap = y_g[x_g == 1].mean() - y_g[x_g == 0].mean()` en `        total = total + gap * len(x_g) / ___`",
        ],
        why="`y_g[x_g == 1].mean() - y_g[x_g == 0].mean()` is het verschil binnen één groep, en `len(x_g) / len(x)` het deel van de groep: gewogen en opgeteld 3,00 in de wereld van de pil, het ingebouwde effect.",
    )
    return


@app.cell(hide_code=True)
def text_explore():
    mo.md(r"""
    ### Drie werelden naast elkaar

    Kies een wereld: de afbeelding tekent het diagram, en vergelijkt iedereen samen, binnen de groepen van de derde variabele, en één groep apart. Gestreept: het ingebouwde effect. Komt je `within` door de check, dan gebruikt de afbeelding je eigen functie.
    """)
    return


@app.cell(hide_code=True)
def explore_choose():
    explore_world = mo.ui.dropdown(options={"De pil, met sport": "confounder", "De app, met oefenen": "mediator",
                                            "Talent, met toelating": "collider"},
                                   value="De pil, met sport", label="Wereld")
    explore_world
    return (explore_world,)


@app.cell(hide_code=True)
def explore_picture(box_within, explore_world):
    mo.Html(C.explore_html(explore_world.value, L.lang, C.learner_fn("within", box_within.value)))
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    In de wereld van de pil geeft iedereen samen 7,98 en binnen sport 3,00: de vergelijking binnen groepen vindt de ingebouwde 3. In de wereld van de app gaat het andersom: iedereen samen geeft 2,99, en binnen oefenen 1,00. In de academie geeft iedereen samen 0,00, en dat klopt, en binnen toelating −6,69; alleen de toegelaten sporters geven −7,56.

    ### Oefening 2. Wat een mediator verbergt
    """)
    return


@app.cell(hide_code=True)
def choice_mediator_cell():
    choice_mediator = L.choice(
        "mediator",
        question="In de wereld van de app geeft je `within` 1,00 met oefenen als `z`, en de app voegt gemiddeld 3 punten toe. Waarom vindt de vergelijking binnen groepen alleen 1?",
        options={
            "right": "Binnen een groep ligt oefenen vast, en de 2 punten via oefenen vallen weg",
            "small": "De groepen zijn te klein om het effect te meten",
            "confounder": "Oefenen is een confounder, en de vergelijking is gemengd",
            "weaker": "De app werkt slechter voor mensen met veel oefening, want zulke mensen scoren hoe dan ook hoog, en het effect krimpt",
        },
        correct="right",
        why={
            "right": "Bij de mensen met veel oefening veranderde de app niemands oefening, en bij de rest net zo min. Wat overblijft is het ene punt van de app zelf. Vergelijk iedereen samen om het hele effect te zien: 2,99.",
            "small": "Elke groep heeft ongeveer 1.000 mensen. Zou een grotere wereld veranderen wat er binnen een groep vastligt?",
            "confounder": "Is oefenen de oorzaak van de app, of de app de oorzaak van oefenen? Welke kant wijst de pijl op?",
            "weaker": "In deze wereld voegt de app voor iedereen zelf 1 punt toe, en veel oefenen voor iedereen 4. Waar blijven de andere 2 punten als oefenen vastligt?",
        },
    )
    choice_mediator
    return (choice_mediator,)


@app.cell(hide_code=True)
def text_exercise_role():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Lees het diagram

        Een diagram past in een dictionary, net als `PARENTS` in [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl): `parents` koppelt elke variabele aan de lijst met ouders, de variabelen met een pijl ernaartoe. `role(parents)` geeft de rol van Z voor het effect van X op Y. De eerste `if` vindt een confounder: `"Z"` staat in de ouders van X en in de ouders van Y. Vervang de twee keer `...`: de voorwaarde voor een mediator, waar X de oorzaak is van Z en Z van Y, en de voorwaarde voor een collider, waar X en Y allebei Z veroorzaken.

        `MEDIATOR` is het diagram van de wereld van de app: `{"X": [], "Y": ["X", "Z"], "Z": ["X"]}`. De check roept `role(MEDIATOR)` aan, en er moet `"mediator"` uit komen. Daarna nog acht diagrammen, waaronder `COLLIDER` en `CONFOUNDER`.
        """),
        L.task("Schrijf de voorwaarde voor een mediator en de voorwaarde voor een collider."),
    ])
    return


@app.cell(hide_code=True)
def exercise_role():
    box_role = L.code_box("role", lines=8)
    box_role
    return (box_role,)


@app.cell(hide_code=True)
def check_role(box_role):
    result_role = L.check("role", box_role.value)
    result_role
    return (result_role,)


@app.cell(hide_code=True)
def hints_role():
    L.hints(
        "role",
        [
            'Bij de nieuwe woorden was `"Z" in parents["Y"]` gelijk aan `True` als er een pijl van Z naar Y gaat.',
            "Een mediator heeft een pijl van X naar Z en een van Z naar Y nodig; een collider een pijl van X naar Z en een van Y naar Z. Koppel twee voorwaarden met `and`.",
            '`    if "X" in parents["Z"] and "Z" in parents["Y"]:` en `    if "X" in parents["Z"] and ___ in parents["Z"]:`',
        ],
        why='`"X" in parents["Z"] and "Z" in parents["Y"]` vindt de weg X → Z → Y van een mediator, en `"X" in parents["Z"] and "Y" in parents["Z"]` de twee pijlen naar een collider.',
    )
    return


@app.cell(hide_code=True)
def text_exercise_estimate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 4. Kies de vergelijking

        `estimate(x, y, z, parents)` krijgt de drie arrays van een wereld en het diagram, en geeft de schatting van het effect van `x` op `y` waar het diagram om vraagt. De course geeft drie functies: `role` leest het diagram, `within` vergelijkt binnen de groepen van `z`, en `seeing(x, y)` vergelijkt iedereen samen, `y[x == 1].mean() - y[x == 0].mean()`. Vervang de twee keer `...`, stap 3 van het recept.

        De check roept `estimate(PILL, FITNESS, SPORTY, CONFOUNDER)` aan, en er moet ongeveer 3,00 uit komen. Daarna nog vijf, waaronder de werelden van de app en de academie met het diagram van elke wereld.
        """),
        L.task("Vergelijk bij een confounder binnen de groepen van `z`, en bij elk ander diagram iedereen samen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_estimate():
    box_estimate = L.code_box("estimate", lines=4)
    box_estimate
    return (box_estimate,)


@app.cell(hide_code=True)
def check_estimate(box_estimate):
    result_estimate = L.check("estimate", box_estimate.value)
    result_estimate
    return (result_estimate,)


@app.cell(hide_code=True)
def hints_estimate():
    L.hints(
        "estimate",
        [
            "Stap 3 van het recept: vergelijk bij een confounder binnen de groepen van Z, en bij een mediator of een collider iedereen samen.",
            "`within(x, y, z)` vergelijkt binnen de groepen, en `seeing(x, y)` vergelijkt iedereen samen. Elk hoort achter een `return`.",
            "`        return within(x, y, z)` en `    return ___(x, y)`",
        ],
        why="`within(x, y, z)` haalt een confounder eruit, en `seeing(x, y)` houdt het hele effect langs een mediator en verzint er geen bij een collider: 3,00, 2,99 en 0,00 in de drie werelden.",
    )
    return


@app.cell(hide_code=True)
def text_berkson():
    mo.md(r"""
    Je `estimate` liet de collider met rust. Buiten een simulatie komt data vaak al gekozen door een collider, en niemand vertelt het je.

    ### Oefening 5. De paradox van Berkson
    """)
    return


@app.cell(hide_code=True)
def choice_berkson_cell():
    choice_berkson = L.choice(
        "berkson",
        question="Een eetgids noemt de restaurants van een stad. In de gids hebben de zaken met het beste eten vaak een slechte plek, en andersom. Wat is de waarschijnlijkste reden?",
        options={
            "right": "Een zaak met slecht eten en een slechte plek gaat dicht, en ontbreekt in de gids",
            "cooks": "Goede koks kiezen goedkope zaken op slechte plekken",
            "lazy": "Een goede plek maakt een keuken lui",
            "hungry": "Gasten op een slechte plek komen hongeriger aan, en hetzelfde eten smaakt dan beter dan in het centrum",
        },
        correct="right",
        why={
            "right": "Openblijven is een collider: goed eten en een goede plek houden allebei een zaak open. Onder de zaken met open deuren gaat een slechte plek samen met goed eten, ook als eten en plek bij alle ooit geopende zaken niets met elkaar te maken hebben. Dat is de paradox van Berkson.",
            "cooks": "Sommige koks misschien, maar wat zou de gids laten zien als eten en plek niets met elkaar te maken hadden, en alleen zaken met open deuren in de gids staan?",
            "lazy": "Welke zaken halen de gids nooit? Wat houdt een restaurant open?",
            "hungry": "Dat zou het oordeel over het eten veranderen, maar welke zaken ontbreken helemaal in de gids?",
        },
    )
    choice_berkson
    return (choice_berkson,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1946 liet de statisticus Joseph Berkson in *Biometrics Bulletin* zien dat patiënten in een ziekenhuis een verband tussen twee ziektes kunnen tonen dat buiten het ziekenhuis niet bestaat. Vergroot elke ziekte de kans om in het ziekenhuis te belanden, dan zijn de patiënten een selectie; in woorden van nu is het ziekenhuis een collider. In 1995 publiceerde de informaticus Judea Pearl *Causal diagrams for empirical research* in *Biometrika*: de publicatie laat zien hoe je uit een diagram afleest met welke variabelen je rekening houdt bij het schatten van een effect, en welke je met rust laat.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Zien, doen, verbeelden: de ladder van causaliteit](/course/open/causal-ladder?lang=nl) mat hoeveel van een verband een oorzaak is door de pil vast te zetten; hier zegt een diagram wanneer vergelijken binnen groepen hetzelfde antwoord haalt uit data waar je alleen naar kijkt: het haalt een confounder eruit, verbergt een deel van het effect achter een mediator, en maakt bij een collider een verband uit het niets. [Oorzaken en aanwijzingen in één afbeelding: een Bayesian network](/course/open/prob-bayes-network?lang=nl) tekende pijlen om kansen te verdelen; hier beweren de pijlen oorzaken, en dezelfde dictionary met ouders zegt welke rol een variabele speelt. De volgende les, *Project: verband of oorzaak?*, bouwt in je projectmap een wereld uit je eigen diagram en kijkt welke schatting het ingebouwde effect vindt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_berkson, choice_mediator, result_estimate, result_role, result_within):
    L.wrap_up(result_within, choice_mediator, result_role, result_estimate, choice_berkson)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
