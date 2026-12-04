# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-surveillance. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-surveillance", "nl")
    C = L.checks   # failings, false_matches en creep, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI bij het kiezen van doelwitten en het oorlogsrecht](/course/open/soc-targeting-and-law?lang=nl) en [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_checked():
    quick_checked = L.choice(
        "quick-checked",
        question="Een systeem maakt 600 markeringen op een dag, en één persoon controleert de markeringen 8 uur lang, met 60 seconden voor een zorgvuldige controle van één markering. Wat geeft `checked(600, 1, 8, 60)`?",
        options={
            "true": "`600`",
            "right": "`480`: één persoon heeft tijd voor 480 zorgvuldige controles",
            "rest": "`120`",
            "large": "`600`, want `checked` geeft het aantal markeringen van het systeem, en één persoon met een volle werkdag van 8 uur kan naar elke markering kijken",
        },
        correct="right",
        why={
            "right": "Goed: één persoon heeft in 8 uur 28.800 seconden, genoeg voor 480 controles van 60 seconden, en zo krijgen 120 van de 600 markeringen geen controle. Wat zou `checked(600, 2, 8, 60)` geven?",
            "true": "`600` is elke markering. Heeft één persoon de tijd om elke markering zorgvuldig te controleren? Zie [AI bij het kiezen van doelwitten en het oorlogsrecht](/course/open/soc-targeting-and-law?lang=nl).",
            "rest": "`120` is het aantal markeringen zonder zorgvuldige controle. Welke markeringen telt `checked`? Zie [AI bij het kiezen van doelwitten en het oorlogsrecht](/course/open/soc-targeting-and-law?lang=nl).",
            "large": "`checked` geeft het kleinste van de markeringen en de controles in de beschikbare tijd. Hoeveel controles van 60 seconden passen in 8 uur? Zie [AI bij het kiezen van doelwitten en het oorlogsrecht](/course/open/soc-targeting-and-law?lang=nl).",
        },
    )
    quick_checked
    return (quick_checked,)


@app.cell(hide_code=True)
def quick_check_verdict():
    quick_verdict = L.choice(
        "quick-verdict",
        question="De politie doorzoekt de opnamen van vorige week met gezichtsherkenning, om een persoon op een lijst te vinden. Wat geeft `verdict(use)` voor dit gebruik, met `\"kind\"` `\"identify\"`, `\"who\"` `\"police\"`, `\"realtime\"` `False` en `\"public\"` `True`?",
        options={
            "joint": "`\"forbidden\"`",
            "none": "`\"allowed\"`",
            "right": "`\"high\"`: identificatie achteraf heeft een hoog risico",
            "large": "`\"forbidden\"`, want punt h van artikel 5 verbiedt de politie om mensen in een openbaar toegankelijke ruimte met gezichtsherkenning te identificeren, live of achteraf",
        },
        correct="right",
        why={
            "right": "Goed: het verbod van punt h gaat over live identificatie, en zo valt een zoektocht achteraf in opnamen erbuiten, en bijlage III geeft zo'n zoektocht een hoog risico. Wat zou `verdict` geven als de zoektocht live was, voor een lijst van winkeldieven?",
            "joint": "`\"forbidden\"` is voor live identificatie in een openbare ruimte buiten de drie uitzonderingen. Is een zoektocht in de opnamen van vorige week live? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
            "none": "Bijlage III noemt biometrische identificatie op afstand een hoog risico. Is een zoektocht achteraf nog steeds biometrische identificatie op afstand? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
            "large": "Punt h verbiedt alleen identificatie in realtime, en een zoektocht achteraf valt erbuiten. Waar plaatst de AI Act zo'n zoektocht dan? Zie [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl).",
        },
    )
    quick_verdict
    return (quick_verdict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI bij het kiezen van doelwitten en het oorlogsrecht](/course/open/soc-targeting-and-law?lang=nl) zag je dat een systeem met veel markeringen mensen nodig heeft met de tijd om elke markering te controleren. In [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl) zag je welk gebruik van gezichtsherkenning en andere biometrie de AI Act verbiedt. Deze les blijft bij camera's in straten en stations, in vredestijd. Een camera met gezichtsherkenning kan een gezochte persoon vinden in een menigte van duizenden mensen, en dezelfde camera kijkt naar alle andere mensen in de menigte. Wat zei een rechter over het gebruik door de politie, wat gebeurt er als gegevens voor één doel een ander gebruik krijgen, en wat doet bekeken worden met mensen die niets fout deden? Daarna reken je het zelf uit: wat het hof miste, hoeveel valse matches een camera geeft bij het scannen van veel gezichten, en hoe ver een verzonnen camerasysteem van het doel afdreef.

    **Een voorbeeld uit het dagelijks leven.** Een winkel hangt een camera bij de deur om te tellen hoeveel mensen er binnenkomen. Een jaar later gebruikt de manager dezelfde opnamen om na te gaan wanneer elke medewerker komt en gaat. Niemand vroeg het de medewerkers. Is het nog hetzelfde systeem?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_faces = L.guess(
        "scan",
        question="Van mei 2017 tot april 2019 gebruikte de politie van Zuid-Wales, in het Verenigd Koninkrijk, live gezichtsherkenning bij ongeveer 50 grote openbare evenementen, met zoeklijsten van 400 tot 800 mensen. Hoeveel gezichten scanden de camera's ongeveer in 2017 en 2018, volgens de schatting van het hof van beroep? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer 800",
            "tenth": "Ongeveer 5000",
            "right": "Ongeveer 500.000",
            "none": "Ongeveer 50.000, want de camera's bewaarden alleen de gezichten van mensen dicht bij de politiebusjes, zo'n duizend bij elk van de 50 evenementen",
        },
        reveal="**Ongeveer 500.000.** Volgens het hof zijn er mogelijk zo'n 500.000 gezichten gescand, en de overgrote meerderheid van deze mensen werd nergens van verdacht. Om de paar honderd mensen op een zoeklijst te vinden kijken de camera's naar iedereen die voorbijloopt. Hieronder zie je wat het hof vond, en wat zulke camera's kunnen doen met alle anderen.",
    )
    guess_faces
    return (guess_faces,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Camera's met gezichtsherkenning.** Surveillance is het gepland en langere tijd bekijken van mensen, of van wat mensen doen. Gezichtsherkenning zoekt uit wie iemand is aan het gezicht, door het gezicht te vergelijken met opgeslagen gezichten. Bij live gezichtsherkenning in een openbare ruimte scannen camera's het gezicht van iedereen die voorbijloopt, en vergelijken elk gezicht met een zoeklijst: een lijst van mensen naar wie de politie zoekt. In het systeem van de politie van Zuid-Wales bekijkt een agent na elke melding de twee foto's, en beslist of de politie ingrijpt. Volgens het hof van beroep van Engeland en Wales worden de gegevens van iedereen zonder match automatisch gewist, zonder dat een mens ernaar kijkt, en het hof noemde dat cruciaal.

        **Een rechtszaak.** De politie van Zuid-Wales gebruikte het systeem bij ongeveer 50 grote openbare evenementen tussen mei 2017 en april 2019, met zoeklijsten van 400 tot 800 mensen. Op deze lijsten stonden mensen met een arrestatiebevel en verdachten, maar ook mensen die alleen mogelijk interessant waren voor het inlichtingenwerk van de politie. Edward Bridges was op 21 december 2017 en op 27 maart 2018 in Cardiff bij de camera's, en stapte naar de rechter. Op 11 augustus 2020 vond het hof van beroep het gebruik onrechtmatig, op drie gronden. Ten eerste de wie-vraag en de waar-vraag: de regels maakten niet duidelijk wie er op een zoeklijst mocht, en ook niet waar de camera's mochten staan, en zo liet de politie volgens het hof te veel over aan de keuze van individuele agenten, in strijd met het recht op privéleven in artikel 8 van het Europees Verdrag voor de Rechten van de Mens. Ten tweede schoot de gegevensbeschermingseffectbeoordeling (DPIA) tekort. Zo'n beoordeling van de risico's voor de rechten van mensen vraagt de wet op gegevensbescherming voordat zulke verwerking begint, en deze beoordeling ging uit van de gedachte dat artikel 8 niet in het spel was. Ten derde de gelijkheidsplicht voor de publieke sector: publieke organisaties in Groot-Brittannië moeten serieus rekening houden met de noodzaak om discriminatie te voorkomen. De politie controleerde nooit of de software geen onaanvaardbare vooroordelen had op grond van ras of geslacht. De maker wilde de details niet delen, maar volgens het hof ontslaat dat een publieke organisatie niet van een eigen plicht, en zo'n plicht kan een organisatie niet aan een ander overlaten. Het hof vond het gebruik niet onevenredig: de voordelen waren mogelijk groot, en de gevolgen voor Bridges klein.

        **Eén tussen velen.** Bij de finale van de UEFA Champions League in Cardiff in juni 2017 kwamen zo'n 170.000 mensen naar de stad. De gezichtsherkenning van de politie van Zuid-Wales gaf daar 2470 meldingen, en 2297 daarvan waren false positives; 173 waren goed, ongeveer 13 foute meldingen per goede melding. De politie wees op beelden van slechte kwaliteit van andere organisaties, zoals UEFA en Interpol, en zei dat niemand was gearresteerd na ingrijpen op een false positive. De reden is de prior, zoals bij de regel van Bayes: in een menigte van vele duizenden staan weinig mensen op de zoeklijst, en zo geeft zelfs een klein deel valse matches onder alle anderen veel foute meldingen. Elke foute melding kan betekenen dat agenten een onschuldige voorbijganger aanhouden.

        **Function creep.** **Function creep** is als een systeem of gegevens voor één doel gaandeweg voor andere doelen worden gebruikt. Singapore begon in maart 2020 met TraceTogether, een app en een token om contacten op te sporen tijdens de pandemie van COVID-19; meer dan 80% van de 5,7 miljoen inwoners deed mee. In juni 2020 zei de verantwoordelijke minister, Vivian Balakrishnan, dat de app en de gegevens alleen voor het opsporen van contacten waren. In januari 2021 bevestigde de regering dat de politie de gegevens kon opvragen voor strafrechtelijk onderzoek, en de politie had dat één keer gedaan, voor een moord in mei 2020. In februari 2021 beperkte een nieuwe wet dat gebruik tot zeven soorten zware misdrijven, zoals moord en terrorisme. De zoeklijsten van de politie van Zuid-Wales laten dezelfde verschuiving op kleine schaal zien: van mensen met een arrestatiebevel naar mensen die alleen mogelijk interessant waren. De AVG heeft een regel tegen function creep, doelbinding: persoonsgegevens voor één doel mogen later niet gebruikt worden voor iets wat niet bij dat doel past.

        **Je bekeken voelen.** Een **chilling effect** is als mensen zich inhouden bij gedrag dat gewoon mag, zoals demonstreren of informatie opzoeken, omdat mensen weten of vermoeden dat iemand meekijkt. In een paper uit 2016 keek Jonathon Penney naar 48 artikelen van de Engelstalige Wikipedia over onderwerpen van een lijst met trefwoorden over terrorisme van het Amerikaanse ministerie van Binnenlandse Veiligheid, van januari 2012 tot augustus 2014. Op 6 juni 2013 begonnen kranten te berichten over surveillance van internet door de National Security Agency (NSA) van de Verenigde Staten. Tot juni 2013 hadden de artikelen gemiddeld 2.775.709 weergaven per maand, en daarna 2.249.095: ongeveer een vijfde minder. Penney vond direct na juni 2013 een statistisch significante daling van het verkeer naar deze artikelen, terwijl een vergelijkingsgroep van 25 artikelen over binnenlandse veiligheid weinig effect liet zien. Penney noemt ook de grenzen: de lijst met trefwoorden is geen willekeurige keuze, en de resultaten gaan vooral over de Engelstalige wereld.

        **Wat de AI Act zegt.** Bij de redenen voor het verbod op live biometrische identificatie op afstand door de politie noemt de AI Act dezelfde risico's: zulk gebruik is bijzonder ingrijpend voor de rechten en vrijheden van de betrokken mensen, want het kan het privéleven van een groot deel van de bevolking raken, een gevoel van voortdurende surveillance oproepen, en mensen indirect weerhouden van het gebruik van de vrijheid van vergadering en andere grondrechten. Volgens de AI Act kunnen technische fouten van deze systemen ook leiden tot vertekende resultaten en discriminerende effecten. Sinds 2 februari 2025 is live identificatie door de politie in openbaar toegankelijke ruimten in de EU verboden, op drie uitzonderingen na met voorafgaande toestemming, zoals je zag in [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl). Het Verenigd Koninkrijk zit niet in de EU, en de AI Act geldt daar niet.

        **Wat het betekent.** Wil een stad of de politie gezichtsherkenning in openbare ruimten? Dan helpen vijf vragen: wie mag er op de zoeklijst, en waar mogen de camera's staan, volgens duidelijke regels; wat gebeurt er met de gegevens van iedereen buiten de lijst; is het systeem getest op vooroordelen naar ras en geslacht, op de plek waar het systeem gebruikt wordt; waarvoor kunnen de camera's en de gegevens later nog meer dienen, en wat houdt dat tegen; en wat doet het met de mensen die voorbijlopen en niets fout deden?

        **Van wet naar code.** `failings(who, where, assessed, tested)` geeft de lijst van wat het hof in de zaak van Bridges miste: `"Article 8"` als een duidelijke regel over de zoeklijst of over de plekken ontbreekt, `"DPIA"` als de effectbeoordeling niet inging op de risico's voor de rechten van mensen, en `"equality duty"` als niemand de software testte op vooroordelen. `false_matches(faces, listed, rate)` geeft hoeveel valse matches een camera geeft onder de gezichten van mensen buiten de zoeklijst. `creep(purpose, uses)` geeft welk deel van het gebruik van een systeem buiten het doel valt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de drie gebreken die het hof van beroep in 2020 vond. In het midden de meldingen van Cardiff in juni 2017 als een balk: 173 goed en 2297 fout. Onderaan de weergaven per maand van de 48 Wikipedia-artikelen uit het onderzoek van Penney, tot juni 2013 en daarna.

        **De gegevens in code.** `C.DEPLOYMENTS` bevat zes verzonnen gevallen van inzet, elk als een lijst van `who`, `where`, `assessed` en `tested`, zoals `[False, False, False, False]`, wat het hof vond. `C.CROWDS` bevat vijf verzonnen evenementen, elk als een lijst van het aantal gezichten dat een camera scant, hoeveel daarvan bij mensen op de zoeklijst horen, en de kans op een valse match, zoals `[500000, 400, 0.0001]`. `C.YEARS` bevat het gebruik van een verzonnen camerasysteem op een station in vier jaar, zoals `[2022, ["crowds", "crowds", "crowds", "theft"]]`, en `C.PURPOSE` is het doel, `"crowds"`: mensenmassa's tellen. `C.VIEWS` bevat de weergaven per maand uit het onderzoek van Penney, `(2775709, 2249095)`. `C.failings`, `C.false_matches` en `C.creep` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **function creep** | FUNK-sjun KRIEP | als een systeem of gegevens voor één doel gaandeweg voor andere doelen worden gebruikt | `C.creep` |
        | **chilling effect** | TSJIL-ling ie-FEKT | als mensen zich inhouden bij gedrag dat gewoon mag, zoals demonstreren of informatie opzoeken, omdat mensen weten of vermoeden dat iemand meekijkt | `C.VIEWS` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les geeft de rechtszaak en de regels kort weer, zoals de stand was op 4 december 2026, en laat veel weg van wat juristen afwegen."),
        L.watch_out("Een gezicht dat meteen gewist wordt is toch gescand: snel wissen beperkt de schade, en de camera keek nog steeds naar iedereen."),
        L.watch_out("Een kleine kans op een valse match zegt op zichzelf weinig: in een menigte met bijna niemand op de zoeklijst geeft de kans toch veel foute meldingen."),
        L.watch_out("Een daling van de weergaven past bij een chilling effect, maar bewijst het op zichzelf niet: de vergelijkingsgroep helpt uitsluiten dat mensen gewoon minder naar Wikipedia gingen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om een plan voor gezichtsherkenning in een openbare ruimte te beoordelen:

        1. Zoek uit wat het systeem doet: zoekt het systeem naar mensen op een lijst, live of achteraf, en wie handelt na een melding?
        2. Vraag wie er op de zoeklijst mag en waar de camera's mogen staan, en of duidelijke regels dat zeggen.
        3. Vraag wat er gebeurt met de gegevens van iedereen buiten de lijst, en hoe snel de gegevens gewist worden.
        4. Tel hoeveel gezichten het systeem scant en hoeveel valse matches dat geeft, en vraag of het systeem getest is op vooroordelen.
        5. Vraag waarvoor de camera's en de gegevens later nog meer kunnen dienen, en welke regel dat tegenhoudt.
        6. Vraag wat de camera's doen met de mensen die voorbijlopen, zoals mensen op weg naar een demonstratie.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Welke gebreken heeft een inzet zonder duidelijke regels, zonder beoordeling en zonder test, zoals het hof vond voor de politie van Zuid-Wales? Hoeveel valse matches geeft een camera bij het scannen van 500.000 gezichten, waarvan 400 van mensen op de zoeklijst, bij een verzonnen kans op een valse match van 1 op 1000? En welk deel van het gebruik van het verzonnen camerasysteem viel in 2024 buiten het doel? De cel toont `C.failings` van vier keer `False`, `C.false_matches(500000, 400, 0.001)`, afgerond op één decimaal, en `C.creep` van het doel en het gebruik van 2024. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.failings(False, False, False, False))
    print(round(C.false_matches(500000, 400, 0.001), 1))
    print(C.creep(C.PURPOSE, C.YEARS[-1][1]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `['Article 8', 'DPIA', 'equality duty']`: alle drie de gebreken, de drie gronden waarop het hof het hoger beroep toewees. `499.6`: van de 499.600 gezichten van mensen buiten de zoeklijst geeft één op de duizend een valse match, en zo komen er ongeveer 500 foute meldingen, meer dan alle 400 gezichten waar de camera's naar zochten. `0.75`: in 2024 ging het bij drie van de vier keer gebruik van het verzonnen systeem niet om het tellen van mensenmassa's. In Oefening 1 schrijf je `failings`, in Oefening 2 `false_matches`, en in Oefening 3 `creep`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_failings():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat vond het hof?

        `failings(who, where, assessed, tested)` geeft de lijst van wat het hof van beroep miste in de zaak van Bridges. `who` is `True` als duidelijke regels zeggen wie er op de zoeklijst mag, `where` is `True` als duidelijke regels zeggen waar de camera's mogen staan, `assessed` is `True` als de effectbeoordeling inging op de risico's voor de rechten van mensen, en `tested` is `True` als de politie zelf of via een onafhankelijke test controleerde of de software vooroordelen heeft naar ras of geslacht. Het hof vond te veel ruimte voor de keuze van agenten als een van de twee regels ontbreekt, en zo komt `"Article 8"` in de lijst, behalve als `who` klopt en `where` ook. `found.append` zet een gebrek achteraan in de lijst. Vervang de `...` door de test die klopt als beide regels duidelijk zijn: `and` klopt als beide kanten kloppen.

        De check roept `failings(False, False, False, False)` aan, en dat moet `["Article 8", "DPIA", "equality duty"]` geven. Daarna `failings(True, True, True, True)`, dat `[]` moet geven. Daarna volgen meer gevallen van inzet, onder andere met één ontbrekende regel, zoals `failings(True, False, True, True)`.
        """),
        L.task("Laat de test binnen `not (...)` alleen kloppen als de regel over `who` duidelijk is, en de regel over `where` ook."),
    ])
    return


@app.cell(hide_code=True)
def exercise_failings():
    box_failings = L.code_box("failings", lines=10)
    box_failings
    return (box_failings,)


@app.cell(hide_code=True)
def check_failings(box_failings):
    result_failings = L.check("failings", box_failings.value)
    result_failings
    return (result_failings,)


@app.cell(hide_code=True)
def hints_failings():
    L.hints(
        "failings",
        [
            "`\"Article 8\"` hoort in de lijst als de regels over `who` en over `where` niet allebei duidelijk zijn. De test binnen `not (...)` moet alleen kloppen als `who` klopt, en `where` net zo goed. Welk woord verbindt twee tests die allebei moeten kloppen?",
            "Reken het na: `failings(False, False, False, False)` heeft geen duidelijke regels, geen beoordeling en geen test, en zo moet het alle drie de gebreken geven. Een verborgen geval is `failings(True, False, True, True)`: de regel over de zoeklijst is duidelijk, maar niets zegt waar de camera's mogen staan, en zo moet het `[\"Article 8\"]` geven.",
            "`    if not (who and ___):`",
        ],
        why="`who and where` klopt alleen als beide regels duidelijk zijn; ontbreekt een van de twee, dan blijft er te veel over aan de agenten, en komt `\"Article 8\"` in de lijst.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_false_matches():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel valse matches?

        `false_matches(faces, listed, rate)` geeft hoeveel valse matches een camera gemiddeld geeft. `faces` is het aantal gezichten dat de camera scant, `listed` hoeveel van deze gezichten bij mensen op de zoeklijst horen, en `rate` de kans op een valse match: het deel van de gezichten van andere mensen dat het systeem per vergissing matcht met iemand op de lijst. `others` is het aantal gezichten van mensen buiten de zoeklijst. Vervang de `...` door het aantal valse matches: van de `others` geeft een deel `rate` er één.

        De check roept `false_matches(100000, 0, 0.001)` aan, en dat moet `100` geven. Daarna `false_matches(500000, 400, 0.0001)`, dat `49.96` moet geven. Daarna volgen meer evenementen, onder andere met een kleine menigte, zoals `false_matches(1000, 1, 0.0005)`.
        """),
        L.task("Laat de functie het aantal gezichten geven van mensen buiten de zoeklijst dat het systeem per vergissing matcht."),
    ])
    return


@app.cell(hide_code=True)
def exercise_false_matches():
    box_false_matches = L.code_box("false_matches", lines=4)
    box_false_matches
    return (box_false_matches,)


@app.cell(hide_code=True)
def check_false_matches(box_false_matches):
    result_false_matches = L.check("false_matches", box_false_matches.value)
    result_false_matches
    return (result_false_matches,)


@app.cell(hide_code=True)
def hints_false_matches():
    L.hints(
        "false_matches",
        [
            "Alleen de gezichten van mensen buiten de zoeklijst kunnen een valse match geven: dat is `others`. Het systeem matcht een deel `rate` daarvan per vergissing. Hoe krijg je in Python een deel van een getal?",
            "Reken het na: in `false_matches(100000, 0, 0.001)` loopt niemand van de zoeklijst voorbij, en zo zijn alle 100.000 gezichten van anderen, en geeft één op de duizend een valse match: `100`. Een verborgen geval is `false_matches(1000, 1, 0.0005)`: 999 anderen keer 0,0005 geeft `0.4995`.",
            "`    return others * ___`",
        ],
        why="`others * rate` is het deel `rate` van de gezichten van mensen buiten de zoeklijst: de valse matches.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_creep():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe ver dreef het af?

        `creep(purpose, uses)` geeft welk deel van het gebruik van een systeem buiten het doel valt. `purpose` is waarvoor het systeem is opgezet, zoals `"crowds"`, en `uses` is een lijst met één woord voor elke keer dat het systeem gebruikt werd, zoals `["crowds", "theft"]`. `other` moet de lijst zijn van het gebruik dat afwijkt van het doel: `[use for use in uses if ...]` houdt elk `use` uit `uses` waarvoor de test na `if` klopt. De laatste regel deelt `len(other)` door `len(uses)`. Vervang de `...` door de test na `if`: `!=` klopt als twee waarden verschillen.

        De check roept `creep("crowds", ["crowds", "theft"])` aan, en dat moet `0.5` geven. Daarna `creep("crowds", ["crowds", "crowds", "crowds", "fines"])`, dat `0.25` moet geven. Daarna volgen meer systemen, onder andere met een doel dat niet het eerste gebruik is, zoals `creep("crowds", ["theft", "crowds", "crowds"])`.
        """),
        L.task("Laat `other` alleen het gebruik bevatten dat afwijkt van `purpose`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_creep():
    box_creep = L.code_box("creep", lines=4)
    box_creep
    return (box_creep,)


@app.cell(hide_code=True)
def check_creep(box_creep):
    result_creep = L.check("creep", box_creep.value)
    result_creep
    return (result_creep,)


@app.cell(hide_code=True)
def hints_creep():
    L.hints(
        "creep",
        [
            "`other` moet elk `use` uit `uses` houden dat niet het `purpose` is. `!=` klopt als twee waarden verschillen: welke twee waarden vergelijk je?",
            "Reken het na: in `creep(\"crowds\", [\"crowds\", \"theft\"])` is één van de twee keer gebruik geen tellen van mensenmassa's, en zo moet het `0.5` geven. Een verborgen geval is `creep(\"crowds\", [\"theft\", \"crowds\", \"crowds\"])`: één van de drie, en zo ongeveer `0.3333`.",
            "`    other = [use for use in uses if use != ___]`",
        ],
        why="`use != purpose` houdt het gebruik dat afwijkt van waarvoor het systeem is opgezet: de function creep.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Oefening 4. Voordat de camera's er hangen

    In een land buiten de EU wil een stad live gezichtsherkenning op de camera's van het grootste station, om mensen op een zoeklijst van de politie te vinden. De leverancier zegt dat het systeem weinig fouten maakt, en dat elk gezicht zonder match meteen gewist wordt.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="Wat moet de stad vragen voordat de stad instemt?",
        options={
            "tests": "Hoe weinig fouten het systeem maakte in de tests van de leverancier",
            "right": "Wie er op de zoeklijst mag en waar de camera's mogen staan, volgens duidelijke regels; of het systeem getest is op vooroordelen naar ras en geslacht; en wat voorkomt dat de camera's en de gegevens later voor andere doelen worden gebruikt",
            "approve": "Niets: elk gezicht zonder match wordt meteen gewist, en zo merken de mensen die voorbijlopen er niets van",
            "tool": "Niets meer, want een systeem dat elk gezicht zonder match meteen wist bewaart geen gegevens over de mensen die voorbijlopen, en zo kan het systeem niet raken aan het privéleven, de vrijheid om samen te komen of te demonstreren, of een ander recht van deze mensen, waar het systeem ook hangt en wie er ook op de lijst staat",
        },
        correct="right",
        why={
            "right": "Goed: het hof van beroep miste in de zaak van Bridges duidelijke regels over de zoeklijst en de plekken, en een test op vooroordelen, en de laatste vraag beschermt tegen function creep. Hoe kan de stad de antwoorden laten zien aan de mensen die langs het station komen?",
            "tests": "Tests van de leverancier zeggen hoe het systeem het daar deed, en niet met de gezichten en de menigten op dit station. Hoeveel valse matches geeft een kleine kans onder tienduizenden reizigers per dag?",
            "approve": "Elk gezicht zonder match meteen wissen beperkt de schade, en toch is elk gezicht gescand. Wat kunnen camera's met zicht op iedereen doen met mensen op weg naar een demonstratie?",
            "tool": "Het hof van beroep vond het gebruik door de politie van Zuid-Wales onrechtmatig, terwijl het systeem elk gezicht zonder match meteen wiste. Wat miste het hof?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI bij het kiezen van doelwitten en het oorlogsrecht](/course/open/soc-targeting-and-law?lang=nl) zag je dat een systeem met veel markeringen mensen nodig heeft met de tijd om elke markering te controleren. In [Gezichten en lichamen in de AI Act: biometrie](/course/open/law-ai-act-biometrics?lang=nl) zag je welk gebruik van biometrie de AI Act verbiedt. Hier zag je wat gezichtsherkenning in openbare ruimten doet met iedereen die voorbijloopt: een rechter vond het gebruik door de politie onrechtmatig, systemen drijven af van het doel, en mensen met het gevoel bekeken te worden houden zich in. Je `failings` liet zien dat de inzet uit de rechtszaak alle drie de gebreken heeft, en dat slechts één van de zes gevallen in de afbeelding geen gebrek heeft. Je `false_matches` liet zien dat een camera met 500.000 gescande gezichten ongeveer 50 valse matches geeft bij een kans van 1 op 10.000, en ongeveer 500 bij 1 op 1000. En je `creep` liet zien hoe het verzonnen camerasysteem afdreef van het tellen van mensenmassa's: van geen enkele keer in 2021 naar drie van de vier keer in 2024. Hierna komt op de route van dit domein *Predictive policing*: systemen die voorspellen waar misdaad zal plaatsvinden of wie een misdaad zal plegen, en hoe je zo'n voorspelling kunt controleren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_creep, result_failings, result_false_matches):
    L.wrap_up(result_failings, result_false_matches, result_creep, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
