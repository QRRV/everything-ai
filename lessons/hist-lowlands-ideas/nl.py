# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-lowlands-ideas. Route: course/route/lessen/mens.yaml. Checks, de kaart, de mieren en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    import numpy as np
    from everything_ai.lesson import lesson

    L = lesson("hist-lowlands-ideas", "nl")
    C = L.checks   # de kaart, de functies van de course voor de mieren, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Drie korte vragen over [Wie schrijft de geschiedenis van AI?](/course/open/hist-writing-history?lang=nl), [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl) en [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_history():
    quick_history = L.choice(
        "quick-history",
        question="Bronnen geven 1957, 1958 en 1960 voor het perceptron. Wat vraag je eerst?",
        options={
            "latest": "Welk jaartal het laatste is, want dat jaartal is definitief?",
            "right": "Wat elk jaartal markeert: een rapport, een paper of een machine?",
            "most": "Welk jaartal de meeste websites geven?",
            "one": "Niets: twee van de bronnen moeten fout zijn, want een uitvinding heeft slechts één geboortejaar",
        },
        correct="right",
        why={
            "right": "Elke stap heeft een eigen datum: het rapport van 1957, het paper van 1958 en de machine van 1960. In deze les ontmoet je drie ideeën met een eigen datum en plaats.",
            "latest": "Het laatste jaartal is niet juister dan de andere: het markeert een latere stap. Wat wil je weten over elk jaartal? Zie [Wie schrijft de geschiedenis van AI?](/course/open/hist-writing-history?lang=nl).",
            "most": "Veel websites kunnen dezelfde bron overnemen. Waar staat elk jaartal voor? Zie [Wie schrijft de geschiedenis van AI?](/course/open/hist-writing-history?lang=nl).",
            "one": "Alle drie kunnen tegelijk kloppen: een rapport, een paper en een machine hebben elk een eigen datum. Wat markeert elk jaartal? Zie [Wie schrijft de geschiedenis van AI?](/course/open/hist-writing-history?lang=nl).",
        },
    )
    quick_history
    return (quick_history,)


@app.cell(hide_code=True)
def quick_check_astar():
    quick_astar = L.choice(
        "quick-astar",
        question="A* neemt uit de prioriteitswachtrij het pad met de kleinste f = g + h. Wat is g?",
        options={
            "h": "Een schatting van de stappen die nog komen",
            "queue": "Het aantal paden in de wachtrij",
            "right": "De stappen die het pad al gezet heeft",
            "goal": "De lengte van het kortste pad van de start naar het doel, al bekend voordat het zoeken begint",
        },
        correct="right",
        why={
            "right": "g telt wat het pad tot nu toe gekost heeft, en h schat wat er nog komt. In deze les ontmoet je het algoritme dat alleen g gebruikt.",
            "h": "Dat is h, de schatting. Wat telt het andere deel van f? Zie [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl).",
            "queue": "De grootte van de wachtrij hoort niet bij f. Wat telt f op bij de schatting h? Zie [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl).",
            "goal": "Was deze lengte al bekend, dan viel er niets meer te zoeken. Welk deel van f kent A* zeker? Zie [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl).",
        },
    )
    quick_astar
    return (quick_astar,)


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="Twee runs van een simulatie beginnen allebei met `np.random.default_rng(7)`. Wat doen de willekeurige getallen van de twee runs?",
        options={
            "differ": "Elke run krijgt andere getallen, want het zijn willekeurige getallen",
            "seven": "Alle getallen zijn 7",
            "right": "Beide runs krijgen dezelfde getallen",
            "half": "De eerste paar getallen zijn gelijk en daarna niet meer, want de generator vergeet de seed na een tijdje",
        },
        correct="right",
        why={
            "right": "Dezelfde seed geeft dezelfde getallen, in elke run. In deze les kiezen de mieren met seed 7, dus zien jij en de course dezelfde run.",
            "differ": "De getallen lijken willekeurig, maar volgen uit de seed. Wat doet een vaste seed? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "seven": "De 7 is de seed, niet de getallen. Wat bepaalt de seed? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "half": "De generator vergeet niets: elk getal volgt uit de seed. Wat gebeurt er met dezelfde seed in twee runs? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een routeplanner vindt de snelste weg naar huis, een bezorgdienst plant de routes van de busjes, en een programma redeneert met feiten die alleen waarschijnlijk waar zijn. Ideeën achter zulke programma's kwamen uit Nederland en België: kortste paden uit Amsterdam, ant colony optimization uit Brussel, en logica met kansen uit Leuven. In deze les ontmoet je de mensen en de ideeën, en laat je gesimuleerde mieren de kortste van twee routes vinden.

    **Een voorbeeld uit het dagelijks leven.** In een park steken mensen het gras over waar anderen al liepen. Een uitgesleten pad in het gras lokt de volgende wandelaar, en een pad zonder wandelaars groeit dicht. De oversteek van de meeste mensen raakt het meest uitgesleten. Mieren doen iets vergelijkbaars met een geurstof.
    """)
    return


@app.cell(hide_code=True)
def predict_bridges():
    guess_bridges = L.guess(
        "bridges",
        question="Biologen gaven een kolonie Argentijnse mieren twee routes vanaf het nest, de ene twee keer zo lang als de andere. Wat deden de mieren na een tijdje, bij de meeste proeven?",
        options={
            "half": "Ongeveer de helft nam elke route",
            "long": "De meeste namen de lange route",
            "right": "Bijna alle mieren namen de korte route",
            "stay": "Elke mier hield de route aan van de eerste keer, dus bleef de verdeling zoals het toeval begon",
        },
        reveal="**Bijna alle mieren namen de korte route.** Bij de meeste proeven kwamen uiteindelijk alle mieren op het kortere pad uit. Bij twee routes van dezelfde lengte kwamen bijna alle mieren op één van de twee uit, en het toeval besliste welke route. In deze les zie je hoe een kolonie dat doet zonder dat één mier de lengtes kent.",
    )
    guess_bridges
    return (guess_bridges,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Kortste paden: Amsterdam, 1956.** Edsger Dijkstra werkte van 1952 tot 1962 bij het Mathematisch Centrum in Amsterdam. In 1956 kreeg het instituut een nieuwe computer, de ARMAC, en voor de officiële presentatie zocht Dijkstra een probleem dat mensen zonder computer konden begrijpen: wat is de kortste weg van Rotterdam naar Groningen? Het algoritme bedacht Dijkstra op een ochtend in Amsterdam, op een caféterras, samen met Ria, de verloofde van Dijkstra. In een interview noemde Dijkstra het een uitvinding van twintig minuten, bedacht zonder potlood en papier. Op de ARMAC draaide het algoritme op een wat vereenvoudigde kaart met 64 steden in Nederland, en in 1959 verscheen het in een paper van drie pagina's.

        Het algoritme van Dijkstra werkt als de A* uit [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl), zonder de schatting: het neemt steeds uit de prioriteitswachtrij het pad met de kleinste lengte tot nu toe, g, en een plaats is af zodra deze voor het eerst uit de wachtrij komt. De wegen hebben een lengte, dus is het pad met de minste wegen niet altijd het kortste. Op deze kleine kaart met verzonnen lengtes heeft de directe weg van A naar B lengte 4, en de weg via C lengte 3:
        """),
        mo.Html(C.map_picture(L.lang)),
        mo.md(r"""
        | Stap | Af | Afstand vanaf A | Komt van | Minste wegen vanaf A |
        |---|---|---|---|---|
        | 1 | A | 0 | | 0 |
        | 2 | C | 1 | A | 1 |
        | 3 | B | 3 | C | 1 |
        | 4 | D | 4 | B | 2 |
        | 5 | E | 7 | D | 3 |

        In 1968 publiceerden Peter Hart, Nils Nilsson en Bertram Raphael A*, met de schatting h erbij; Nilsson is de onderzoeker van de geschiedenis van AI uit [Wie schrijft de geschiedenis van AI?](/course/open/hist-writing-history?lang=nl). Het algoritme van Dijkstra is A* met h = 0 voor elke plaats.

        **Mieren: Brussel en Milaan.** Bij veel soorten mieren leggen mieren op weg naar voedsel en terug een stof op de grond, **feromoon**, en andere mieren volgen bij voorkeur de plek met het meeste feromoon. In 1989 en 1990 testten biologen rond Jean-Louis Deneubourg van de Université Libre de Bruxelles, met Simon Goss en anderen, dit idee met Argentijnse mieren. Bij twee bruggen van dezelfde lengte tussen het nest en voedsel gebruikten na een tijdje bijna alle mieren dezelfde brug, en het toeval besliste welke brug. Bij één veel langere brug waren de mieren op de korte brug het eerst terug. De korte brug kreeg zo eerder feromoon, en bij de meeste proeven kwam de kolonie op de korte brug uit.

        In het proefschrift van 1992 aan het Politecnico di Milano maakte Marco Dorigo hier een algoritme van, Ant System: gesimuleerde mieren bouwen stap voor stap routes, en een getal op elke weg speelt de rol van feromoon. Het eerste testprobleem was het handelsreizigersprobleem: de kortste rondreis langs elke stad precies één keer. Later werd Dorigo een van de directeuren van IRIDIA, het AI-lab van de Université Libre de Bruxelles, en in 1999 beschreven Dorigo, Di Caro en Gambardella **ant colony optimization** als algemene methode. Twee regels komen er steeds in terug: het feromoon op elke weg verdampt elke ronde een beetje, en goede routes krijgen nieuw feromoon. Zonder verdampen blijft feromoon van het begin, deels door toeval gelegd, altijd meetellen: in de run van deze les zonder verdampen ligt er na 40 rondes nog 51,5 op de lange route, en met verdampen 1,5.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Logica met kansen: Leuven, 2007.** Een logisch programma is een lijst feiten en regels, in een taal als Prolog, en een query vraagt of iets uit deze feiten en regels volgt: het antwoord is ja of nee. In 2007 presenteerden Luc De Raedt, Angelika Kimmig en Hannu Toivonen **ProbLog**, uit het DTAI-lab van de KU Leuven; Toivonen werkte ook aan de Universiteit van Helsinki. In ProbLog kan een feit een kans hebben. In dit verzonnen voorbeeld is de weg van `a` naar `b` open met kans 0,6, en de weg van `b` naar `c` met kans 0,9:

        ```
        0.6::open(a, b).
        0.9::open(b, c).
        route(X, Y) :- open(X, Y).
        route(X, Z) :- open(X, Y), route(Y, Z).
        ```

        Zie het programma als willekeurig getrokken: elk feit zit erin met de eigen kans. De kans van een query is de kans dat de query in zo'n programma slaagt. De query `route(a, c)` heeft beide wegen nodig: in 60 van de 100 programma's is de eerste weg open, en in 9 van elke 10 daarvan ook de tweede, dus is het antwoord 0,54. De makers gebruikten ProbLog om verbanden te vinden in echte biologische netwerken.

        **Van wie zijn deze ideeën?** Net als in [Wie schrijft de geschiedenis van AI?](/course/open/hist-writing-history?lang=nl) is een label als "uit de Lage Landen" een keuze van wat je meetelt. Ant System werd eerst in Milaan geschreven, vanuit proeven met mieren in Brussel, en groeide verder in Brussel; ProbLog had ook een maker in Helsinki. Een plaats is één manier om te zeggen waar een idee vandaan komt, niet de enige.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **algoritme van Dijkstra** | al-go-RIT-muh van DEIK-stra | vindt de kortste paden van één plaats naar alle andere, als geen weg een negatieve lengte heeft, door steeds de dichtstbijzijnde plaats af te maken van de plaatsen die nog niet af zijn | `C.dijkstra(C.ROADS, "A")` |
        | **feromoon** | fee-ro-MOON | een stof die een mier op de grond legt; andere mieren volgen bij voorkeur de plek met het meeste feromoon | `pheromone["short"]` |
        | **verdampingsfactor** | ver-DAM-pings-fak-tor | het deel van het feromoon dat elke ronde verdwijnt | `rho` |
        | **ant colony optimization** | ent KO-luh-nie op-ti-mai-ZEE-sjun | een methode waarin gesimuleerde mieren stap voor stap oplossingen bouwen, gestuurd door feromoon dat op goede oplossingen groeit en langzaam verdampt | |
        | **ProbLog** | PROB-lok | een taal voor logisch programmeren waarin feiten een kans kunnen hebben, zodat een query een kans geeft in plaats van ja of nee | `0.6::open(a, b).` |
        """),
        L.watch_out("Het algoritme van Dijkstra werkt alleen met lengtes die nooit negatief zijn. Het algoritme bekijkt een plaats die af is nooit meer. Vindt het algoritme later nog een weg met een negatieve lengte, dan kan een eerder antwoord fout zijn."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Eén ronde van de kolonie van de les:

    1. De kans op de korte route voor een mier is het feromoon op de korte route gedeeld door het feromoon op beide routes.
    2. Elk van de 20 mieren trekt een willekeurig getal van 0 tot 1, en neemt de korte route als het getal onder deze kans ligt.
    3. Verdampen: elke route houdt het deel `1 - rho` van het feromoon.
    4. Elke mier legt 1 gedeeld door de lengte van de eigen route: een mier op een twee keer zo lange route loopt in dezelfde tijd half zo vaak heen en weer.
    5. Begin de volgende ronde met het nieuwe feromoon.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.START` bevat het feromoon aan het begin: 1,0 op elke route, dus is de kans op de korte route 0,5. De cel maakt een generator voor willekeurige getallen met seed 7, net als de run van de les, en laat 20 mieren kiezen met `C.choose`. Daarna toont de cel de twee helften van een update, met `rho` op 0,1: `C.evaporated` geeft wat er na het verdampen over is, en `C.laid` wat de mieren leggen, met `C.LENGTHS` voor de lengtes van de routes. Voer de cel uit.
    """)
    return


@app.cell
def example_round():
    _rng = np.random.default_rng(7)
    _short = C.choose(_rng, 0.5, 20)
    _ants = {"short": _short, "long": 20 - _short}
    print(_ants)
    print(C.evaporated(C.START, 0.1))
    print(C.laid(_ants, C.LENGTHS))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    In ronde 1 namen door toeval 8 van de 20 mieren de korte route, minder dan de helft. Toch krijgt de korte route meer nieuw feromoon: 8 mieren op de korte route leggen 8,0, en 12 mieren op de lange route leggen 6,0. Samen met de overgebleven 0,9 op elke route gaat de korte route ronde 2 in met 8,9 en de lange route met 6,9. In Oefening 1 schrijf je de kans op de korte route; in Oefening 2 de hele update.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_chance():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De kans op de korte route

        `chance(pheromone)` krijgt een dictionary met het feromoon op de twee routes, bij `"short"` en `"long"`. `total` is het feromoon op beide routes samen. Vervang de `...` door de kans dat een mier de korte route neemt: het deel van `total` dat op de korte route ligt.

        De check roept `chance({"short": 3.0, "long": 1.0})` aan, en dat moet `0.75` geven: 3 van de 4. Daarna andere dictionaries. De afbeelding laat je functie de 40 rondes van de les draaien.
        """),
        L.task("Schrijf de kans op de korte route."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance():
    box_chance = L.code_box("chance", lines=4)
    box_chance
    return (box_chance,)


@app.cell(hide_code=True)
def check_chance(box_chance):
    result_chance = L.check("chance", box_chance.value)
    result_chance
    return (result_chance,)


@app.cell(hide_code=True)
def hints_chance():
    L.hints(
        "chance",
        [
            "`pheromone[\"short\"]` is het feromoon op de korte route, en `total` het feromoon op beide. Een kans is een deel van het geheel, een getal van 0 tot 1.",
            "Deel het deel door het geheel: met 3,0 op de korte route en 4,0 in totaal is de kans 0,75.",
            "`    return ___`",
        ],
        why="`return pheromone[\"short\"] / total` geeft het deel van al het feromoon dat op de korte route ligt. Bij de start is dat 0,5, met 1,0 op elke route; in ronde 2 van de run van de les 8,9 van 15,8, ongeveer 0,56.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_update():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Verdampen en leggen

        `update(pheromone, ants, lengths, rho)` krijgt vier waarden: het feromoon op elke route, hoeveel mieren (`ants`) elke route namen, de lengtes (`lengths`) van de routes en de verdampingsfactor `rho`. De functie maakt een nieuwe dictionary `new`, met voor elke `route` in `pheromone` het feromoon voor de volgende ronde. Vervang de `...` door wat er na het verdampen over is van `pheromone[route]`, plus wat de mieren op deze route leggen: voor elke mier 1 gedeeld door de lengte van de route.

        De check roept `update({"short": 6.0, "long": 4.0}, {"short": 15, "long": 5}, {"short": 1, "long": 2}, 0.25)` aan, en dat moet `{"short": 19.5, "long": 5.5}` geven: op de korte route blijft 4,5 over en leggen 15 mieren 15,0; op de lange route blijft 3,0 over en leggen 5 mieren 2,5. Daarna andere waarden, waaronder een geval met drie routes. De afbeelding laat je functie de 40 rondes van de les draaien.
        """),
        L.task("Schrijf het feromoon van een route voor de volgende ronde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_update():
    box_update = L.code_box("update", lines=6)
    box_update
    return (box_update,)


@app.cell(hide_code=True)
def check_update(box_update):
    result_update = L.check("update", box_update.value)
    result_update
    return (result_update,)


@app.cell(hide_code=True)
def hints_update():
    L.hints(
        "update",
        [
            "`new[route]` is het feromoon van `route` in de volgende ronde. Twee delen samen: wat er na het verdampen over is van `pheromone[route]`, en wat de `ants[route]` mieren op de route leggen.",
            "Een deel `rho` verdampt, dus blijft het deel `1 - rho` over: vermenigvuldig. Elke mier legt 1 gedeeld door de lengte: deel `ants[route]` door `lengths[route]`. Tel daarna de twee delen op.",
            "`        new[route] = ___`",
        ],
        why="`new[route] = (1 - rho) * pheromone[route] + ants[route] / lengths[route]` houdt het deel `1 - rho` van het oude feromoon en telt er voor elke mier 1 bij op, gedeeld door de lengte van de route. In ronde 1 van de run van de les wordt 1,0 zo 8,9 op de korte route en 6,9 op de lange route.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_problog():
    mo.md(r"""
    ### Oefening 3. Een feit met een kans

    Terug naar het ProbLog-voorbeeld van deze les, met de twee wegen.
    """)
    return


@app.cell(hide_code=True)
def choice_problog_cell():
    choice_problog = L.choice(
        "problog",
        question="Wat zegt de regel `0.6::open(a, b).`?",
        options={
            "length": "De weg van a naar b is 0,6 lang",
            "order": "De weg is open bij de eerste 6 van elke 10 runs",
            "right": "De weg van a naar b is open met kans 0,6",
            "every": "Elke route over de weg van a naar b krijgt kans 0,6, hoeveel andere wegen de route ook nodig heeft",
        },
        correct="right",
        why={
            "right": "Dat is een feit met een kans: `open(a, b)` geldt met kans 0,6. Een query met dit feit krijgt een kans uit alle feiten die de query nodig heeft: 0,54 voor `route(a, c)`.",
            "length": "De 0,6 voor `::` is geen lengte: het getal zegt hoe waarschijnlijk het feit is. Wat geeft een getal voor een feit in ProbLog?",
            "order": "ProbLog werkt niet om de beurt in een vaste volgorde: het programma wordt willekeurig getrokken, en 0,6 is de kans dat het feit erin zit. Welk woord past bij dit getal?",
            "every": "Een route met meer wegen krijgt een kleinere kans: `route(a, c)` heeft beide wegen nodig en krijgt 0,54, niet 0,6. Waar hoort de 0,6 bij?",
        },
    )
    choice_problog
    return (choice_problog,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie schrijft de geschiedenis van AI?](/course/open/hist-writing-history?lang=nl) vroeg je wie een geschiedenis vertelt; hier ontmoette je drie ideeën, verteld vanuit een plaats. De A* uit [A*: zoeken met richtinggevoel](/course/open/search-astar?lang=nl) is het algoritme van Dijkstra met een schatting erbij, en met de willekeurige getallen uit [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) kiezen 20 mieren, in elke run op dezelfde manier. De volgende les heet *Knowledge engineering, taalspellen en instituten in de Lage Landen*. Daar ontmoet je meer AI in Nederland en België: methoden, labs en de instituten eromheen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_problog, result_chance, result_update):
    L.wrap_up(result_chance, result_update, choice_problog)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
