# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-dutch-supervision. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-dutch-supervision", "nl")
    C = L.checks   # supervisor, share en rules_on, de cijfers van de Algemene Rekenkamer, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_system():
    quick_system = L.choice(
        "quick-system",
        question="In het rapport Opgave AI van 2021 noemde de WRR AI een systeemtechnologie. Wat betekent deze term?",
        options={
            "computers": "Een technologie die alleen in grote computersystemen werkt",
            "right": "Een technologie die in veel domeinen terechtkomt en de samenleving over tientallen jaren verandert",
            "rules": "Een set regels voor AI-systemen",
            "fast": "Een technologie die binnen een paar jaar de meeste banen vervangt, zoals de stoommachine in de eigen tijd deed",
        },
        correct="right",
        why={
            "right": "Goed: net als de stoommachine, elektriciteit en de computer werkt AI in veel domeinen, wordt AI steeds beter, en verandert AI de samenleving samen met nieuwe regels, vaardigheden en instellingen, over tientallen jaren. Welke vijf opgaven noemde de WRR hierbij?",
            "computers": "De term gaat over hoe ver een technologie zich verspreidt, niet over waar de technologie draait: de WRR vergeleek AI met de stoommachine en elektriciteit. Wat hebben deze twee gemeen? Zie [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl).",
            "rules": "De WRR vroeg om regels, als één van de vijf opgaven. De term zelf zegt wat voor technologie AI is. Wat voor technologie? Zie [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl).",
            "fast": "De WRR benadrukte juist het omgekeerde: een systeemtechnologie verandert de samenleving langzaam, over tientallen jaren. Welke vergelijking maakte de WRR? Zie [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl).",
        },
    )
    quick_system
    return (quick_system,)


@app.cell(hide_code=True)
def quick_check_growth():
    quick_growth = L.choice(
        "quick-growth",
        question="Een aandeel groeide van 13,1% in 2021 naar 33,0% in 2025. Met hoeveel procentpunt groeide het aandeel gemiddeld per jaar?",
        options={
            "total": "Met ongeveer 20 punten",
            "right": "Met ongeveer 5 punten per jaar",
            "last": "Met ongeveer 33 punten",
            "five": "Met ongeveer 4 punten, want de reeks bevat vijf aandelen voor de vijf jaren",
        },
        correct="right",
        why={
            "right": "Goed: 33,0 min 13,1 is 19,9 punten, over 4 jaar, en `19.9 / 4` is `4.975`. Waarom deel je door 4, en niet door de 5 aandelen?",
            "total": "Ongeveer 20 punten, precies 19,9, is de groei over alle vier de jaren samen. Hoeveel is dat per jaar? Zie [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl).",
            "last": "33 is het aandeel in 2025 zelf, niet hoeveel het aandeel groeide. Hoeveel groeide het aandeel per jaar? Zie [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl).",
            "five": "Vijf aandelen liggen slechts vier jaar uit elkaar: van 2021 tot 2025 is 4 jaar. Waardoor deel je dan? Zie [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl).",
        },
    )
    quick_growth
    return (quick_growth,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Regels voor AI werken alleen als iemand controleert of de regels nageleefd worden. In [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl) zag je hoe de Nederlandse overheid AI stuurt met geld, plannen en een visie. Deze les gaat over toezicht: wie controleert in Nederland algoritmes en AI, en wat vonden deze toezichthouders? De AI Act laat elk EU-land de eigen toezichthouders kiezen, en Nederland is nog bezig te regelen wie wat doet. In deze les schrijf je een functie die de toezichthouder van een AI-systeem kiest zoals de Nederlandse ontwerpwet dat zou doen, een functie die de aantallen van de Algemene Rekenkamer in percentages omzet, en een functie die geeft welke delen van de AI Act op een dag gelden.

    **Een voorbeeld uit het dagelijks leven.** Een restaurant krijgt bezoek van de voedselinspecteur, een lift wordt gekeurd door een keuringsinstantie, en een bank legt verantwoording af aan de centrale bank. Elke sector heeft een eigen toezichthouder, met eigen kennis van de sector. AI komt in al deze sectoren tegelijk terecht, dus moet een land kiezen: één nieuwe toezichthouder voor alle AI, of de toezichthouders die het land al heeft, elk in de eigen sector?
    """)
    return


@app.cell(hide_code=True)
def predict_systems():
    guess_systems = L.guess(
        "systems",
        question="In 2024 vroeg de Algemene Rekenkamer aan 70 organisaties van de Nederlandse rijksoverheid welke AI-systemen in gebruik waren, getest werden of al gestopt waren. Hoeveel systemen noemden de organisaties? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer 430",
            "few": "Ongeveer 40",
            "hundred": "Ongeveer 100",
            "thousands": "Ongeveer 5.000, want elk ministerie heeft er honderden",
        },
        reveal="**Ongeveer 430**: 433 AI-systemen, genoemd door 69 van de 70 organisaties, en 40 van de 69 zeiden AI te gebruiken. Slechts 120 van de systemen waren in gebruik; 167 waren experimenten en 141 waren gestopt. In Oefening 2 reken je uit welk aandeel van alle systemen zo'n groep is.",
    )
    guess_systems
    return (guess_systems,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie houdt toezicht op de AI Act.** De AI Act laat elk EU-land de eigen markttoezichthouders kiezen: toezichthouders die controleren of de AI-systemen op de markt van het land de regels naleven. Elk land moest deze toezichthouders uiterlijk 2 augustus 2025 aanwijzen, en Nederland haalde deze datum niet. De Autoriteit Persoonsgegevens (AP) en de Rijksinspectie Digitale Infrastructuur (RDI) adviseerden de regering drie keer over het inrichten van het toezicht, samen met ongeveer 20 andere toezichthouders; het eindadvies kwam op 7 november 2024. Op 20 april 2026 legde de regering het ontwerp van een uitvoeringswet, de Uitvoeringswet AI-verordening, ter consultatie voor, tot 1 juni 2026. Het ontwerp volgt het advies en noemt tien markttoezichthouders, zoals de afbeelding laat zien. De AP houdt toezicht op de verboden praktijken, op de meeste hoog-risico AI-systemen van bijlage III, zoals AI voor werving, onderwijs en uitkeringen, en op de transparantieverplichtingen. De RDI en de Inspectie Leefomgeving en Transport (ILT) houden toezicht op AI in kritieke infrastructuur. AI in een product uit bijlage I houdt de toezichthouder die het product al heeft, zoals de Nederlandse Voedsel- en Warenautoriteit (NVWA) voor speelgoed, de Inspectie Gezondheidszorg en Jeugd (IGJ) voor medische hulpmiddelen en de Nederlandse Arbeidsinspectie (NLA) voor liften. De Autoriteit Financiële Markten (AFM) en De Nederlandsche Bank (DNB) houden toezicht op AI van financiële instellingen. Voor AI bij de rechtspraak krijgen twee van de hoogste ambten in de rechtspraak deze rol: de procureur-generaal bij de Hoge Raad en de voorzitter van de Afdeling bestuursrechtspraak van de Raad van State. De RDI is het centrale contactpunt voor de AI Act, en de RDI en de AP delen de coördinatie: de RDI voor bijlage I, de AP voor bijlage III.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De AP en de DCA.** Sinds begin 2023 is de AP in Nederland de coördinerende toezichthouder voor algoritmes en AI, met een nieuwe directie: de Directie Coördinatie Algoritmes (DCA). De directie begon na de toeslagenaffaire, waarover het Nederlandse kabinet in januari 2021 aftrad, met ongeveer 1 miljoen euro in het eerste jaar, oplopend tot 3,6 miljoen in 2026. De DCA controleert geen losse algoritmes: de DCA brengt de risico's van algoritmes en AI in kaart, helpt toezichthouders samenwerken, en geeft handvatten. Elk half jaar publiceert de AP de Rapportage AI- & Algoritmerisico's Nederland (RAN); in de editie van februari 2026 stonden vier van de negen meters van de AI-Impactbarometer op rood, tegen twee in de vorige editie. De verboden van de AI Act gelden sinds 2 februari 2025, en de AP bereidt het toezicht op de verboden voor. Formeel is de AP nog niet de toezichthouder: de uitvoeringswet is nog niet van kracht. In oktober 2026 richtte de AP volgens het blad Binnenlands Bestuur een directie op voor het toezicht op AI.
        """),
        mo.md(r"""
        **De Algemene Rekenkamer.** De Algemene Rekenkamer is een onafhankelijke instelling, los van regering en parlement: de Rekenkamer controleert hoe de rijksoverheid het geld uitgeeft, en sinds 2021 ook de algoritmes van de rijksoverheid. In januari 2021 publiceerde de Rekenkamer een toetsingskader voor algoritmes; in mei 2022 toetste de Rekenkamer hiermee negen algoritmes van de overheid, en drie voldeden aan alle basiseisen. Op 16 oktober 2024 beschreef de Rekenkamer in Focus op AI bij de rijksoverheid wat 69 organisaties over de eigen AI vertelden: 433 systemen, waarvan slechts 22 in het Algoritmeregister stonden. Voor de 287 systemen in gebruik of in een experiment was er voor 132 een risicoafweging, en de organisaties schatten 30 van de 287 zelf in als hoog risico. Anders dan de AP en de RDI controleert de Rekenkamer alleen de overheid zelf, en de Rekenkamer kan geen boetes geven: de Rekenkamer rapporteert aan het parlement.
        """),
        mo.md(r"""
        **De cijfers.** `C.STATUS` bevat de 433 systemen van de Algemene Rekenkamer per status: `"in use"` (in gebruik), `"experiment"`, `"terminated"` (gestopt) en `"unknown"` (onbekend). `C.RISK` bevat de 287 systemen in gebruik of in een experiment per risicoklasse, en `C.ASSESSED` dezelfde 287 naar of er een risicoafweging was. `C.REGISTERED` bevat de 433 naar of de systemen in het Algoritmeregister staan. `C.SYSTEMS` bevat acht AI-systemen die de course bedacht, elk een dict met de keys `"product"`, `"user"` en `"area"`; `C.PRODUCTS` bevat producten uit bijlage I met de toezichthouder, en `C.FINANCIAL` een set met de gebruikers die in deze les als financiële instelling tellen. `C.STARTS` bevat de dag waarop elk deel van de AI Act gaat gelden, na de wijzigingen van de Digital Omnibus over AI, geschreven als een geheel getal van de vorm YYYYMMDD: `20250202` is 2 februari 2025.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **algoritmetoezicht** | al-go-RIT-me-toe-zicht | controleren of organisaties algoritmes en AI binnen de regels gebruiken, door een toezichthouder die informatie mag opvragen, opdrachten mag geven en boetes mag opleggen; in Nederland coördineert de AP het algoritmetoezicht, en het ontwerp van de uitvoeringswet van de AI Act verdeelt het toezicht over tien markttoezichthouders | `supervisor(system, products, financial)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de course deze bronnen op 2 december 2026 las. De uitvoeringswet is een ontwerp: de course vond geen teken dat het ontwerp toen al bij het parlement lag, het ontwerp kan nog veranderen, en geen Nederlandse instantie heeft de bevoegdheden van een markttoezichthouder onder de AI Act zolang de wet niet van kracht is. `supervisor` volgt het ontwerp zoals de course het ontwerp vereenvoudigt: een echt systeem kan onder meer dan één toezichthouder vallen."),
        L.watch_out("De cijfers van de Algemene Rekenkamer zijn wat de organisaties in 2024 zelf meldden, ook de risicoklasse van elk systeem. De cijfers laten zien hoe de rijksoverheid AI toen gebruikte, niet hoe de rijksoverheid AI nu gebruikt, en niet hoe andere overheden, zoals gemeenten, AI gebruiken."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je wie in Nederland toezicht zou houden op een AI-systeem, volgens het ontwerp van de uitvoeringswet zoals de course het ontwerp vereenvoudigt:

    1. Is het systeem deel van een product uit bijlage I, zoals speelgoed, een lift of een medisch hulpmiddel? Dan de toezichthouder van dat product.
    2. Zo niet: gebruikt een financiële instelling het systeem, zoals een bank of een verzekeraar? Dan de AFM en DNB.
    3. Zo niet: wordt het systeem gebruikt in kritieke infrastructuur, zoals het stroomnet? Dan de RDI en de ILT.
    4. Zo niet: de AP, de toezichthouder voor de meeste andere systemen.
    5. Gebruikt de rijksoverheid het systeem? Dan kan de Algemene Rekenkamer het systeem ook controleren, wie er ook toezicht op houdt.
    6. Kijk naar de dag: welke delen van de AI Act gelden op de dag waarnaar je vraagt?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SYSTEMS` bevat de acht systemen van de course, en `C.PRODUCTS` de producten met de toezichthouder. De cel neemt de pratende pop uit `C.SYSTEMS`, laat de dict zien, zoekt het product op in `C.PRODUCTS`, test twee gebruikers met `in` tegen `C.FINANCIAL`, en laat een aantal uit `C.STATUS` en een begindag uit `C.STARTS` zien. Voer de cel uit.
    """)
    return


@app.cell
def example_doll():
    doll = C.SYSTEMS["talking doll"]
    print(doll)
    print(doll["product"] in C.PRODUCTS, C.PRODUCTS[doll["product"]])
    print("insurer" in C.FINANCIAL, "hospital" in C.FINANCIAL)
    print(C.STATUS["in use"], C.STARTS["prohibited practices"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `doll["product"]` is `"toy"`, en `"toy" in C.PRODUCTS` geeft `True`, want `in` kijkt naar de keys van een dict; `C.PRODUCTS["toy"]` geeft de toezichthouder van speelgoed, `NVWA`. Bij een set vraagt `in` of een waarde een van de elementen is: `"insurer"` is dat wel, `"hospital"` niet. De laatste regel geeft `120`, de systemen in gebruik, en `20250202`, 2 februari 2025, de dag waarop de verboden gingen gelden. Gehele getallen van de vorm YYYYMMDD vergelijk je net als dagen: een latere dag is een groter getal, want eerst komt het jaar, dan de maand, dan de dag. In Oefening 1 kiest `supervisor` de toezichthouder van een systeem; in Oefening 2 geeft `share` een aantal als percentage van alle aantallen; in Oefening 3 geeft `rules_on` welke delen van de AI Act op een dag gelden.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_supervisor():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie houdt toezicht op dit systeem?

        `supervisor(system, products, financial)` geeft de toezichthouder van een AI-systeem, volgens het ontwerp van de uitvoeringswet zoals de course het ontwerp vereenvoudigt. `system` is een dict zoals de dicts in `C.SYSTEMS`, `products` een dict met producten en de toezichthouder, zoals `C.PRODUCTS`, en `financial` een set met gebruikers, zoals `C.FINANCIAL`. De startcode geeft eerst de toezichthouder van het product terug als `system["product"]` in `products` staat. Na jouw regel geeft de startcode `"RDI and ILT"` terug als `system["area"]` gelijk is aan `"critical infrastructure"`, en `"AP"` voor elk ander systeem. Vervang de `...` door een voorwaarde die `True` is als de gebruiker van `system` in `financial` staat, zodat de functie `"AFM and DNB"` teruggeeft.

        De check roept `supervisor(C.SYSTEMS["credit scoring"], C.PRODUCTS, C.FINANCIAL)` aan, en dat moet `"AFM and DNB"` geven. Daarna `supervisor(C.SYSTEMS["CV screening"], C.PRODUCTS, C.FINANCIAL)`, dat `"AP"` moet geven. Daarna volgen meer gevallen, onder andere met een verzekeraar en speelgoed.
        """),
        L.task("Laat de voorwaarde van `supervisor` gelden als de gebruiker van `system` in `financial` staat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_supervisor():
    box_supervisor = L.code_box("supervisor", lines=9)
    box_supervisor
    return (box_supervisor,)


@app.cell(hide_code=True)
def check_supervisor(box_supervisor):
    result_supervisor = L.check("supervisor", box_supervisor.value)
    result_supervisor
    return (result_supervisor,)


@app.cell(hide_code=True)
def hints_supervisor():
    L.hints(
        "supervisor",
        [
            "`system[\"user\"]` geeft wie het systeem gebruikt, zoals `\"bank\"`, en `in` vraagt of een waarde een element van een set is. Welke set bevat de financiële instellingen: `products` of `financial`?",
            "Controleer met de hand met `C.SYSTEMS[\"credit scoring\"]`: het product is `None`, en dat staat niet in `C.PRODUCTS`, en de gebruiker is `\"bank\"`, en dat staat wel in `C.FINANCIAL`. De check verwacht dus `\"AFM and DNB\"`.",
            "`    if system[___] in ___:`",
        ],
        why="`system[\"user\"] in financial` is `True` als de gebruiker van het systeem een van de financiële instellingen in de set is. De check laat eerst gevallen zien waarin de enige financiële instelling een bank is, zodat `system[\"user\"] == \"bank\"` pas bij de andere gevallen fout gaat, zoals bij de premieberekening van een verzekeraar.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welk aandeel van de systemen?

        `share(counts, key)` geeft het aantal van één groep als percentage van alle aantallen in een dict. `counts` is een dict met groepen en aantallen, zoals `C.STATUS`, en `key` is een van de groepen. De startcode telt alle aantallen op met een for-loop: voor elk `part` van `counts` telt de startcode `counts[part]` op bij `total`. Vervang de `...` door het aantal van `key` als percentage van `total`.

        De check roept `share(C.STATUS, "in use")` aan, en dat moet `27.714` geven. Daarna `share(C.STATUS, "terminated")`, dat `32.564` moet geven. Daarna volgen meer gevallen, onder andere met `C.RISK` en `C.ASSESSED`, met aantallen die samen 287 zijn.
        """),
        L.task("Laat `share` het aantal van `key` geven als percentage van `total`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=6)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "`counts[key]` geeft het aantal van de groep `key`, en `total` de som van alle aantallen. Een percentage is een deel gedeeld door het geheel, keer `100`: wat is het deel, en wat is het geheel?",
            "Controleer met de hand met `C.STATUS` en `\"in use\"`: 120 van de 433 systemen waren in gebruik, `120 / 433` is ongeveer `0.27714`, en keer 100 is dat ongeveer `27.714`. De check verwacht dus `27.714`.",
            "`    return 100 * ___[___] / ___`",
        ],
        why="`100 * counts[key] / total` deelt het aantal van de groep door het totaal van alle aantallen, en maakt er een percentage van. De check laat eerst gevallen zien met aantallen die samen 433 zijn, zodat delen door `433` pas bij de andere gevallen fout gaat, zoals bij de risicoklassen van de 287 systemen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rules_on():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke regels gelden op een dag?

        `rules_on(starts, day)` geeft een lijst met de delen van de AI Act: elk deel dat op `day` geldt. `starts` is een dict zoals `C.STARTS`, met delen en de dag waarop elk deel gaat gelden, en `day` is een dag van de vorm YYYYMMDD. De startcode loopt met een for-loop elk `part` van `starts` af, en voegt het deel met `append` toe aan de lijst `parts` als de voorwaarde geldt; na de for-loop geeft de startcode `parts` terug. Vervang de `...` door een voorwaarde die `True` is als de begindag van `part` uiterlijk op `day` valt.

        De check roept `rules_on(C.STARTS, 20261202)` aan, en dat moet `["prohibited practices", "general-purpose AI", "transparency"]` geven. Daarna `rules_on(C.STARTS, 20250601)`, dat `["prohibited practices"]` moet geven. Daarna volgen meer gevallen, onder andere met een dag voordat enig deel geldt en met een begindag zelf.
        """),
        L.task("Laat de voorwaarde van `rules_on` gelden als de begindag van `part` uiterlijk op `day` valt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rules_on():
    box_rules_on = L.code_box("rules_on", lines=7)
    box_rules_on
    return (box_rules_on,)


@app.cell(hide_code=True)
def check_rules_on(box_rules_on):
    result_rules_on = L.check("rules_on", box_rules_on.value)
    result_rules_on
    return (result_rules_on,)


@app.cell(hide_code=True)
def hints_rules_on():
    L.hints(
        "rules_on",
        [
            "`starts[part]` geeft de begindag van `part`, als geheel getal, en `day` is de dag waarnaar je vraagt. Een deel geldt als het deel op `day` of eerder begon: welke vergelijking is `True` als het ene getal kleiner is dan het andere, en als de twee gelijk zijn?",
            "Controleer met de hand met `C.STARTS` en de dag `20250601`, 1 juni 2025: de verboden praktijken beginnen op `20250202`, en dat is kleiner, en elk ander deel begint op `20250802` of later, en dat is groter. De check verwacht dus `[\"prohibited practices\"]`.",
            "`        if starts[___] ___ ___:`",
        ],
        why="`starts[part] <= day` is `True` als het deel op `day` of eerder begon. De check laat eerst gevallen zien waarin geen deel op de dag zelf begint, zodat `<` pas bij de andere gevallen fout gaat, zoals bij `20271202`, de dag waarop de regels voor bijlage III beginnen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. 46% van wat?

    In Focus op AI bij de rijksoverheid schreef de Algemene Rekenkamer dat er voor 132 (46%) van de AI-systemen een risicoafweging was.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="46% van welke systemen?",
        options={
            "all": "Van alle 433 systemen die de organisaties noemden",
            "right": "Van de 287 systemen in gebruik of in een experiment",
            "in_use": "Van de 120 systemen in gebruik",
            "organizations": "Van de 70 organisaties die de Rekenkamer vroeg, want de Rekenkamer telde organisaties en geen systemen",
        },
        correct="right",
        why={
            "right": "Goed: 132 van de 287 systemen in gebruik of in een experiment, en `100 * 132 / 287` is ongeveer 46. Een percentage zegt weinig zolang je niet weet waarvan het een percentage is. Welke systemen liet de Rekenkamer weg, en waarom is dat logisch?",
            "all": "132 van 433 zou ongeveer 30% zijn. De Rekenkamer telde alleen de systemen in gebruik of in een experiment: hoeveel waren dat er?",
            "in_use": "132 is meer dan de 120 systemen in gebruik, dus moet de 46% van een grotere groep zijn. Welke groep?",
            "organizations": "De 132 zijn systemen, geen organisaties, en 46% van 70 organisaties zou ongeveer 32 zijn. Welke groep systemen is het dan?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Nederlands AI-beleid en het publieke debat](/course/open/law-dutch-policy?lang=nl) zag je hoe de Nederlandse overheid AI stuurt; hier zag je wie controleert of de regels nageleefd worden. De AP coördineert het algoritmetoezicht met de DCA, en volgens het ontwerp van de uitvoeringswet van 20 april 2026 zouden tien markttoezichthouders het toezicht op de AI Act verdelen, elk op het eigen terrein. Je `supervisor` gaf zes verschillende antwoorden voor de acht systemen van de course. Volgens je `share` noemde de rijksoverheid 433 AI-systemen, en daarvan was slechts ongeveer 28% in gebruik en stond slechts ongeveer 5% in het Algoritmeregister. Volgens je `rules_on` gelden op 2 december 2026 de verboden, de regels voor AI-modellen voor algemene doeleinden en de transparantieverplichtingen, en volgen de regels voor hoog-risico AI-systemen in 2027 en 2028. In *Regels voor overheidsalgoritmes: het Algoritmekader en het bestuursrecht* zie je welke regels een overheid moet naleven als de overheid algoritmes gebruikt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_rules_on, result_share, result_supervisor):
    L.wrap_up(result_supervisor, result_share, result_rules_on, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
