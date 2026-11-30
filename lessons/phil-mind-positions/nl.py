# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-mind-positions. Route: course/route/lessen/mens.yaml. Checks, de zes wezens en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-mind-positions", "nl")
    C = L.checks   # de zes wezens, de rollen, de tests van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_strong():
    quick_strong = L.choice(
        "quick-strong",
        question="Searle richtte de Chinese kamer tegen een bewering die sterke AI heet. Wat zegt sterke AI?",
        options={
            "tool": "Dat computers nuttig gereedschap zijn om de geest te bestuderen",
            "right": "Dat een computer met het juiste programma echt een geest is en echt begrijpt",
            "faster": "Dat AI ooit sneller zal denken dan mensen",
            "test": "Dat een programma dat in het Chinees een Turingtest haalt, gemaakt is door iemand die Chinees leest, en zo via de maker begrijpt",
        },
        correct="right",
        why={
            "right": "Goed: volgens sterke AI is een computer met het juiste programma echt een geest. In deze les leer je de opvatting over de geest kennen waar deze bewering op leunt: het functionalisme. Volgens het functionalisme is een geest wat een geest doet, op welk materiaal ook.",
            "tool": "Dat is zwakke AI, en daar had Searle geen bezwaar tegen. Wat zei de sterkere bewering over een computer met een programma? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "faster": "Sterke AI gaat niet over snelheid. Wat is een computer met het juiste programma volgens sterke AI? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "test": "De maker van het programma doet er niet toe. Wat zei sterke AI over de computer die het programma uitvoert? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
        },
    )
    quick_strong
    return (quick_strong,)


@app.cell(hide_code=True)
def quick_check_syntax():
    quick_syntax = L.choice(
        "quick-syntax",
        question="Searle vatte het punt samen in één zin: syntaxis alleen vormt geen semantiek, en is er ook niet genoeg voor. Wat betekent dat?",
        options={
            "right": "Regels voor de vorm van symbolen geven de symbolen geen betekenis",
            "slow": "Programma's zijn te traag om taal te begrijpen",
            "grammar": "Een programma heeft grammaticaregels nodig om te kunnen begrijpen",
            "more": "Met genoeg regels voor symbolen ontstaat betekenis vanzelf, als het regelboek maar groot genoeg is",
        },
        correct="right",
        why={
            "right": "Goed: in de kamer telt alleen de vorm van de symbolen, en de betekenis komt er nooit in. Een van de vragen achter de posities in deze les: is een geest meer dan de juiste regels?",
            "slow": "Het argument van Searle hangt niet af van snelheid: de kamer mag zo snel antwoorden als je wilt. Wat laten regels voor symbolen weg? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "grammar": "Syntaxis is de vorm en de volgorde van symbolen, grammatica inbegrepen, en de kamer heeft dat allemaal. Wat mist de kamer? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
            "more": "Searle beweerde het omgekeerde: hoeveel regels ook, vorm alleen geeft geen betekenis. Wat zei de zin? Zie [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl).",
        },
    )
    quick_syntax
    return (quick_syntax,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Kan een machine denken, begrijpen of pijn hebben? Elk antwoord leunt op een oudere vraag: wat is een geest eigenlijk? Filosofen van de geest gaven verschillende antwoorden, en elk antwoord zegt iets anders over machines. In deze les leer je er vier kennen, dualisme, behaviorisme, de identiteitstheorie en functionalisme, en nog een radicalere opvatting. Je schrijft de test van de functionalist als code, past de test toe op zes wezens, van een persoon tot een androïde en een pop, en ziet welke wezens volgens elke positie pijn hebben.

    **Een voorbeeld uit het dagelijks leven.** Een hart is alles wat het bloed rondpompt in een lichaam. Een hart van een donor en een kunsthart van metaal en plastic zijn dan allebei een hart: het werk maakt iets tot een hart, niet het materiaal. Het functionalisme zegt hetzelfde over pijn en over denken.
    """)
    return


@app.cell(hide_code=True)
def predict_android():
    guess_android = L.guess(
        "android",
        question="Een androïde is gebouwd van siliciumchips. Schade aan het lichaam van de androïde brengt binnenin een proces op gang, `S7`, waardoor de androïde wil dat de schade stopt, denkt dat er iets mis is, en au zegt. In jouw lichaam doet schade hetzelfde via een proces in je hersenen. Heeft de androïde pijn?",
        options={
            "no": "Nee: alleen levende hersenen kunnen pijn hebben",
            "right": "Dat hangt af van wat pijn is: sommige opvattingen zeggen ja, andere nee",
            "yes": "Ja: de androïde zegt au, en meer is pijn niet",
            "maybe": "Niemand kan het weten, want de androïde kan doen alsof, en de enige manier om een pijn te kennen is de pijn zelf voelen",
        },
        reveal="**Dat hangt af van wat pijn is.** Het behaviorisme kijkt naar wat je ziet, en zegt dus ja. De identiteitstheorie zegt dat pijn één soort proces in de hersenen is, en een androïde van silicium heeft zo'n proces niet. Het functionalisme vraagt of `S7` de rol van pijn speelt, en dat doet `S7`: ja. Het dualisme plaatst pijn in een geest los van het lichaam, en geen beschrijving van chips kan uitmaken of de androïde zo'n geest heeft.",
    )
    guess_android
    return (guess_android,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Mentale verschijnselen.** Pijn, een overtuiging, een wens: dat zijn mentale verschijnselen. De vraag van deze les is wat iets tot pijn maakt, of tot een overtuiging. Hier volgen vijf antwoorden, elk met het grootste bezwaar ertegen.

        **Dualisme.** In de woorden van Ralph Weir in de Stanford Encyclopedia of Philosophy is dualisme de theorie dat geest en lichaam, of het mentale en het fysieke, in een fundamentele zin verschillende soorten dingen zijn. René Descartes (1596–1650) zag de geest als iets wat denkt, en het lichaam als iets wat ruimte inneemt. De moeilijkste vraag voor het dualisme is hoe de twee op elkaar inwerken: hoe beweegt iets zonder plaats in de ruimte een arm? Weir noemt het probleem van de wisselwerking tussen geest en lichaam het grootste bezwaar tegen het dualisme. Voor AI laat het dualisme de vraag op een vreemde manier open: geen lijst van de onderdelen van een machine kan laten zien of er een geest bij hoort.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Behaviorisme.** Het behaviorisme kijkt alleen naar gedrag. In de filosofie houdt het logisch behaviorisme vol dat elke uitspraak over mentale verschijnselen hetzelfde betekent als een uitspraak over de neiging om je op een bepaalde manier te gedragen: pijn hebben is geneigd zijn om ineen te krimpen, te kreunen en au te zeggen. Een van de verdedigers is Gilbert Ryle (1900–1976): in 1949 noemde Ryle het beeld van Descartes de officiële leer, en verzette zich ertegen. In de psychologie maakten John Watson (1878–1958) en B. F. Skinner (1904–1990) van gedrag het hele onderwerp van onderzoek. Het bezwaar, in de woorden van George Graham: pijn hebben is meer dan het juiste pijngedrag vertonen in de juiste omstandigheden. Een acteur kan pijn laten zien zonder pijn te hebben, en iemand kan pijn hebben zonder pijn te laten zien. De test van Turing, uit *Kunnen machines denken? Het imitatiespel van Turing*, beoordeelt een machine ook alleen op wat de machine doet.

        **De identiteitstheorie.** In 1956 en 1959 stelden U. T. Place en J. J. C. Smart voor dat processen in de geest hetzelfde zijn als processen in de hersenen. Place vergeleek het met de zin dat bliksem een elektrische ontlading is: geen twee dingen die samengaan, wel één ding op twee manieren beschreven. Pijn is dan één bepaald soort proces in de hersenen; de course noemt dat proces `B7`. Het bezwaar, in de woorden van Janet Levin: volgens deze opvatting kan geen wezen met andere hersenen dan de onze dezelfde gevoelens, overtuigingen en wensen hebben als wij. Een androïde, of een wezen van een andere planeet, zou dan nooit pijn kunnen hebben. Functionalisten noemen dat chauvinisme: ons soort hersenen wordt de maat van elke geest.

        **Functionalisme.** Volgens het functionalisme hangt wat iets tot een gedachte, een wens of pijn maakt alleen af van de functie: de rol die het speelt (Levin). Een rol is een plaats tussen oorzaken en gevolgen: wat het proces op gang brengt, en wat het proces zelf teweegbrengt, in andere processen en in gedrag. Levin geeft een eenvoudig voorbeeld: pijn als wat meestal door lichamelijk letsel ontstaat en meestal tot ineenkrimpen of kreunen leidt. Zoals alles wat bloed rondpompt in een levend organisme een hart is, van welk materiaal ook, zo is alles wat de rol van pijn speelt pijn. De machinetheorieën van Hilary Putnam, uit 1960 en 1967, vergeleken een geest met een geïdealiseerde digitale computer.

        **Meervoudige realiseerbaarheid.** Is pijn een rol, dan kan pijn volgens Levin in verschillende soorten wezens door verschillende fysieke processen gerealiseerd worden: pijn is meervoudig realiseerbaar. Neuronen in jou, chips in een androïde, en in het voorbeeld van Levin processen op basis van silicium in denkbeeldige marsbewoners. Daardoor doet het functionalisme ertoe voor AI: klopt het functionalisme, dan kan een computer met de juiste organisatie een geest hebben. Op dit idee leunt de sterke AI waar Searle de Chinese kamer tegen richtte. Critici van het functionalisme vragen of een rol kan vangen hoe pijn voelt. Volgens critici kan geen enkele beschrijving van rollen het fenomenale karakter van een mentaal verschijnsel vangen: de qualia, hoe het is om pijn of een kleur te ervaren. Twee wezens zouden dezelfde rol kunnen spelen en iets anders voelen, of een van de twee zou helemaal niets voelen. Deze bezwaren komen terug in *Bewustzijn en het moeilijke probleem*.

        **Eliminativisme.** Het eliminatief materialisme wordt verbonden met Paul en Patricia Churchland en doet de radicale bewering dat ons gewone, alledaagse begrip van de geest diep verkeerd is. Sommige mentale verschijnselen, zoals overtuigingen en wensen, bestaan volgens deze opvatting niet echt en hebben geen plaats in een volwassen wetenschap van de geest, net zoals we demonen uit ons wereldbeeld hebben geschrapt. Critici antwoorden dat zulke argumenten niet opwegen tegen wat de alledaagse ervaring van onze eigen geest laat zien.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **dualisme** | du-a-LIS-me | de opvatting dat geest en lichaam in de grond twee verschillende soorten dingen zijn | — |
        | **behaviorisme** | bi-hee-vjuh-RIS-me | de opvatting dat een mentaal verschijnsel neerkomt op gedrag, of op de neiging om je op een bepaalde manier te gedragen; in de psychologie: alleen gedrag bestuderen | `C.behaviorist(being)` |
        | **identiteitstheorie** | ie-den-ti-TEITS-tee-o-rie | de opvatting dat elk soort mentaal verschijnsel één soort proces in de hersenen is | `C.identity(being)` |
        | **functionalisme** | fung-sjo-na-LIS-me | de opvatting dat iets mentaals bepaald wordt door wat het doet, door de oorzaken en gevolgen, en niet door het materiaal; in principe zou een geest dus even goed op silicium als op hersencellen kunnen draaien | `functionalist` |
        | **meervoudige realiseerbaarheid** | MEER-vou-di-ge re-a-li-ZEER-baar-heit | het idee dat één soort mentaal verschijnsel, zoals pijn, in veel materialen gerealiseerd kan worden | `materials(beings, role)` |
        """),
        L.watch_out("De wezens en rollen van de course zijn veel eenvoudiger dan elke echte theorie. Echte pijn heeft veel meer oorzaken en gevolgen, en een functionalist bepaalt elk mentaal verschijnsel door de plaats tussen alle andere; critici noemen dat holisme. De code laat de vorm van elke positie zien, niet de hele positie."),
        L.watch_out("Geen van deze posities heeft gewonnen. Elke positie heeft sterke bezwaren. Kan een machine een geest hebben? Daarover wordt nog steeds gediscussieerd. De code laat zien wat elke positie zegt, niet welke positie klopt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vraag je per positie of een wezen pijn heeft:

    1. Behaviorisme: kijk naar wat je ziet. Krimpt het wezen ineen, of zegt het wezen au?
    2. Identiteitstheorie: kijk naar binnen. Is het proces daar het hersenproces `B7`?
    3. Functionalisme: kijk naar de rol. Ontstaat het proces door schade, en brengt het proces elk gevolg van de rol van pijn teweeg?
    4. Dualisme: geen beschrijving van de onderdelen geeft antwoord, want de geest is een ander soort ding.
    5. Vergelijk: welke wezens telt elke positie mee, en waarom?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.BEINGS` bevat zes wezens. Elk wezen is een dictionary: de naam (`"name"`), het materiaal (`"made_of"`), het proces binnenin (`"inside"`), de oorzaak van dat proces (`"cause"`), de gevolgen van het proces (`"effects"`) en wat je van buiten ziet (`"shows"`). De persoon (`"person"`) voelt pijn; de androïde (`"android"`) doet hetzelfde met chips; de acteur (`"actor"`) speelt pijn op een toneel; de stoïcijn (`"stoic"`) voelt pijn en laat niets zien; de pop (`"doll"`) zegt au als je op de knop drukt; en de marsbewoner (`"martian"`) uit het eigen verhaal van de course is gemaakt van een gel die nergens op aarde voorkomt, en licht blauw op. `C.behaviorist(being)` is de behavioristische test van de course: laat het wezen een teken van pijn zien? `C.identity(being)` is de identiteitstest: is het proces binnenin `B7`? De cel print elk wezen met het materiaal en beide oordelen. Voer de cel uit.
    """)
    return


@app.cell
def example_beings():
    for being in C.BEINGS:
        print(being["name"], being["made_of"], C.behaviorist(being), C.identity(being))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het behaviorisme telt de acteur en de pop mee, en mist de stoïcijn en de marsbewoner. De identiteitstheorie telt de persoon en de stoïcijn mee, en mist de androïde en de marsbewoner: geen van beide heeft `B7`. In Oefening 1 schrijf je de test van de functionalist; in Oefening 2 maak je een lijst van de materialen waarop de rol van pijn gespeeld wordt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_functionalist():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De test van de functionalist

        `functionalist` vraagt of het proces binnenin `being` de rol `role` speelt. Een rol is een dictionary met `"cause"`, wat het proces op gang brengt, en `"effects"`, een lijst van wat het proces moet teweegbrengen. `C.PAIN` is de rol van pijn van de course: veroorzaakt door `"damage"`, met de gevolgen `"want it to stop"` en `"think something is wrong"`. De eerste `if` stopt met `return False` als de oorzaak verschilt. De `for` gaat langs elk gevolg `effect` van de rol, en de tweede `return False` stopt bij een gevolg dat het wezen mist. `return True` zegt dat het wezen alle gevolgen heeft. Vervang de `...` door de voorwaarde om te stoppen: dit `effect` staat niet tussen de gevolgen van het wezen.

        De check roept `functionalist(ANDROID, PAIN)` aan, wat `True` moet geven, en `functionalist(ACTOR, PAIN)`, wat `False` moet geven. `ANDROID`, `ACTOR` en `PAIN` zijn `C.ANDROID`, `C.ACTOR` en `C.PAIN` uit het uitgewerkte voorbeeld. Daarna de andere wezens en andere rollen. De afbeelding toont voor alle zes wezens de oordelen van de drie posities, met je `functionalist` in de laatste kolom.
        """),
        L.task("Stop met `False` bij een gevolg van de rol dat het wezen mist."),
    ])
    return


@app.cell(hide_code=True)
def exercise_functionalist():
    box_functionalist = L.code_box("functionalist", lines=8)
    box_functionalist
    return (box_functionalist,)


@app.cell(hide_code=True)
def check_functionalist(box_functionalist):
    result_functionalist = L.check("functionalist", box_functionalist.value)
    result_functionalist
    return (result_functionalist,)


@app.cell(hide_code=True)
def hints_functionalist():
    L.hints(
        "functionalist",
        [
            "`effect` is één gevolg van de rol, en `being[\"effects\"]` is de lijst van wat het proces binnenin het wezen teweegbrengt. Welke test met `not` en `in` vraagt na `if` of een waarde ontbreekt in een lijst?",
            "Werk het tweede geval met de hand uit: het proces van de acteur ontstaat door `\"script\"`, niet door `\"damage\"`, dus geeft de eerste `if` al `False`. Neem nu de stoïcijn: staan `\"want it to stop\"` en `\"think something is wrong\"` tussen de gevolgen, ook al laat de stoïcijn niets zien?",
            "`        if ___:`",
        ],
        why="`effect not in being[\"effects\"]` is `True` als het wezen dit gevolg mist, en dan speelt het proces de rol niet. De stoïcijn laat niets zien en speelt toch de rol van pijn; de pop zegt au en speelt de rol niet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_materials():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Eén rol, veel materialen

        `materials(beings, role)` maakt een lijst van de materialen van de wezens waarvan het proces binnenin de rol `role` speelt. `found` begint als een lege lijst. De `for` gaat langs elk wezen `being` van `beings`, en `stuff` is waar het wezen van gemaakt is (`"made_of"`). De binnenste `if stuff not in found:` zorgt dat elk materiaal één keer voorkomt, en `found.append(stuff)` voegt het materiaal toe. `return found` geeft de lijst. De `functionalist` van de course staat klaar in het vak. Vervang de `...` door de voorwaarde om het materiaal te nemen: het proces binnenin dit wezen speelt de rol.

        De check roept `materials(BEINGS, PAIN)` aan, wat `["neurons", "silicon", "gel"]` moet geven, en `materials(BEINGS, OUCH)`, wat `["neurons", "silicon"]` moet geven. `BEINGS` is `C.BEINGS`, en `OUCH` is `C.OUCH`: een rol die door schade ontstaat, met als enige gevolg `"say ouch"`. Daarna andere lijsten en andere rollen. De afbeelding toont de rol van pijn, de zes wezens en de lijst die je `materials` teruggeeft.
        """),
        L.task("Neem het materiaal van elk wezen waarvan het proces binnenin de rol speelt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_materials():
    box_materials = L.code_box("materials", lines=9)
    box_materials
    return (box_materials,)


@app.cell(hide_code=True)
def check_materials(box_materials):
    result_materials = L.check("materials", box_materials.value)
    result_materials
    return (result_materials,)


@app.cell(hide_code=True)
def hints_materials():
    L.hints(
        "materials",
        [
            "`being` is een van de wezens, en `role` is de rol om te spelen. Welke aanroep van de `functionalist` van de course geeft na `if` de waarde `True` als het proces binnenin dit wezen de rol speelt?",
            "Werk het eerste geval met de hand uit: de persoon, de androïde, de stoïcijn en de marsbewoner spelen de rol van pijn. Welke materialen horen daarbij, op volgorde en elk één keer?",
            "`        if ___:`",
        ],
        why="`functionalist(being, role)` laat precies de wezens door waarvan het proces binnenin de rol speelt. Voor pijn geeft dat neuronen, silicium en gel: één rol op drie materialen, meervoudige realiseerbaarheid in een lijst.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_position():
    mo.md(r"""
    ### Oefening 3. Welke positie?

    De posities geven verschillende antwoorden over machines. Herken een positie aan wat iemand zegt.
    """)
    return


@app.cell(hide_code=True)
def choice_position_cell():
    choice_position = L.choice(
        "position",
        question="Iemand zegt: \"Een AI-systeem kan nooit pijn hebben. Pijn is gewoon één bepaald proces in hersenen van neuronen, en chips hebben zo'n proces niet.\" Welke positie is dat?",
        options={
            "behavior": "Behaviorisme",
            "function": "Functionalisme",
            "right": "De identiteitstheorie",
            "dual": "Dualisme, de opvatting dat geest en lichaam twee verschillende soorten dingen zijn",
        },
        correct="right",
        why={
            "right": "Goed: de identiteitstheorie maakt van pijn één soort proces in de hersenen, dus heeft een wezen zonder zo'n proces geen pijn, hoe het wezen zich ook gedraagt. Functionalisten antwoorden dat ons soort hersenen zo de maat van elke geest wordt.",
            "behavior": "Het behaviorisme kijkt alleen naar wat je ziet, en een AI-systeem kan au zeggen. Welke positie verbindt pijn met de hersenen zelf?",
            "function": "Het functionalisme zegt dat pijn alles is wat de rol van pijn speelt, ook in chips. Welke positie verbindt pijn met één soort proces in de hersenen?",
            "dual": "Het dualisme plaatst de geest los van het lichaam, en zo ook los van de hersenen. Welke positie zegt dat pijn een proces in de hersenen is?",
        },
    )
    choice_position
    return (choice_position,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De Chinese kamer: sterke en zwakke AI](/course/open/phil-chinese-room?lang=nl) betoogde Searle dat het juiste programma uitvoeren niet genoeg is om iets te begrijpen. Sterke AI, de bewering waar Searle tegen inging, leunt op het functionalisme: is een geest wat een geest doet, dan zou het juiste programma op elke hardware een geest zijn. Je `functionalist` en `materials` maakten dat idee concreet: één rol, gespeeld op neuronen, op silicium en op gel. In *Bewustzijn en het moeilijke probleem* vraag je of een rol ooit kan vangen hoe pijn voelt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_position, result_functionalist, result_materials):
    L.wrap_up(result_functionalist, result_materials, choice_position)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
