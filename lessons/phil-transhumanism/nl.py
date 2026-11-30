# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-transhumanism. Route: course/route/lessen/mens.yaml. Checks, de getallen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-transhumanism", "nl")
    C = L.checks   # de getallen van de hersenen die tot nu toe in kaart zijn gebracht, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Een intelligentie-explosie? Zelfverbetering, takeoff en de singulariteit](/course/open/phil-intelligence-explosion?lang=nl), en een over [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_returns():
    quick_returns = L.choice(
        "quick-returns",
        question="In het model van zelfverbetering van de course telt elke stap een tiende van `level ** returns` op. Bij welke meeropbrengst groeit het niveau sneller dan een gelijkmatige verdubbeling?",
        options={
            "zero": "Bij meeropbrengst 0",
            "one": "Bij meeropbrengst 1, want elke stap telt 10 procent op",
            "right": "Bij meeropbrengst boven 1",
            "below": "Bij meeropbrengst onder 1, want elke stap kost dan minder moeite, en zo spaart het systeem kracht voor de volgende stap",
        },
        correct="right",
        why={
            "right": "Goed: boven 1 maakt elke stap de volgende naar verhouding groter, en het niveau explodeert. In deze les gaat het over mensen die zo'n singulariteit niet alleen verwachten, maar ook toejuichen.",
            "zero": "Bij meeropbrengst 0 telt elke stap dezelfde 0,1 op, hoe goed het systeem al is. Bij welke meeropbrengst groeit het niveau sneller dan een gelijkmatige verdubbeling? Zie [Een intelligentie-explosie? Zelfverbetering, takeoff en de singulariteit](/course/open/phil-intelligence-explosion?lang=nl).",
            "one": "Bij meeropbrengst 1 groeit het niveau elke stap met dezelfde factor: precies een gelijkmatige verdubbeling. Bij welke meeropbrengst groeit het niveau sneller? Zie [Een intelligentie-explosie? Zelfverbetering, takeoff en de singulariteit](/course/open/phil-intelligence-explosion?lang=nl).",
            "below": "Onder 1 krimpt het deel van het niveau dat elke stap optelt, en de groei vertraagt. Bij welke meeropbrengst groeit het niveau sneller dan een gelijkmatige verdubbeling? Zie [Een intelligentie-explosie? Zelfverbetering, takeoff en de singulariteit](/course/open/phil-intelligence-explosion?lang=nl).",
        },
    )
    quick_returns
    return (quick_returns,)


@app.cell(hide_code=True)
def quick_check_realize():
    quick_realize = L.choice(
        "quick-realize",
        question="Wat zegt meervoudige realiseerbaarheid?",
        options={
            "places": "Dat een geest op veel plekken tegelijk kan zijn",
            "right": "Dat één soort mentaal verschijnsel, zoals pijn, in veel materialen gerealiseerd kan worden",
            "all": "Dat elk materiaal een geest heeft",
            "identity": "Dat elk soort mentaal verschijnsel één soort proces in de hersenen is, en dan heeft een wezen hersenen als de onze nodig om pijn te voelen of iets te geloven",
        },
        correct="right",
        why={
            "right": "Goed: neuronen in jou, chips in een androïde. Mind uploading heeft precies dit idee nodig, want een upload draait op een computer en niet op neuronen.",
            "places": "Op veel plekken tegelijk zijn is niet waar het idee over gaat. Waarin kan één soort mentaal verschijnsel gerealiseerd worden? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
            "all": "Het idee geeft niet elk materiaal een geest; het idee zegt dat een geest niet aan één materiaal vastzit. Waarin kan één soort mentaal verschijnsel gerealiseerd worden? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
            "identity": "Dat is de identiteitstheorie, en functionalisten noemen dat chauvinisme. Wat zegt meervoudige realiseerbaarheid in plaats daarvan? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
        },
    )
    quick_realize
    return (quick_realize,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Er zijn mensen die een singulariteit niet alleen verwachten, maar ook toejuichen, en sommigen willen meer: veel langer leven, sneller denken, samensmelten met machines, of de eigen geest naar een computer kopiëren. Deze wensen hebben namen, zoals transhumanisme en mind uploading. Anderen vinden dat de grens tussen mens en machine nooit scherp was, en noemen zich posthumanisten. De ideeën klinken als sciencefiction, maar komen terug in debatten over de toekomst van AI, en critici nemen de ideeën serieus. In deze les leer je de bewegingen kennen, de critici en de filosofie eronder: mind uploading werkt alleen als het functionalisme klopt. En je drukt hersenen uit in getallen: hoeveel synapsen heeft een kopie nodig, hoeveel data, en hoe zou je hersenen stukje voor stukje vervangen?

    **Een voorbeeld uit het dagelijks leven.** Een bril, een pacemaker en een cochleair implantaat laten een lichaam samenwerken met technologie. Of neem een oude fiets waarvan je de onderdelen één voor één vervangt: een nieuwe ketting, nieuwe banden, nieuwe wielen, en ten slotte een nieuw frame. Na een paar jaar is er geen enkel oorspronkelijk onderdeel meer over. Is het nog dezelfde fiets? Mind uploading stelt dezelfde vraag over hersenen.
    """)
    return


@app.cell(hide_code=True)
def predict_h01():
    guess_h01 = L.guess(
        "h01",
        question="In 2024 brachten onderzoekers één kubieke millimeter menselijke hersenen in kaart, zo groot als een zandkorrel, tot op elke synaps. Hoeveel data kostte dat?",
        options={
            "film": "Ongeveer 1,4 gigabyte, één film",
            "right": "Ongeveer 1,4 petabyte, 1,4 miljoen gigabyte",
            "disk": "Ongeveer 1,4 terabyte, één grote schijf",
            "text": "Heel weinig: in een kubieke millimeter zitten slechts een paar cellen, en een lijst van alle verbindingen past in een kort tekstbestand",
        },
        reveal="**Ongeveer 1,4 petabyte.** H01 is een kubieke millimeter menselijke temporale cortex met ongeveer 57.000 cellen, 230 millimeter bloedvaten en 150 miljoen synapsen (Shapson-Coe en anderen, 2024). Hele menselijke hersenen zijn ongeveer anderhalve liter: zo'n 1,5 miljoen kubieke millimeter. In Oefening 1 schaal je het stukje op naar de grootte van hele hersenen.",
    )
    guess_h01
    return (guess_h01,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Transhumanisme.** In 1957 verklaarde de bioloog Julian Huxley in een essay te geloven in transhumanisme. Huxley gebruikte het woord voor een mensheid die boven zichzelf uitstijgt door nieuwe mogelijkheden van de eigen natuur te verwezenlijken. In 1990 beschreef de filosoof Max More transhumanisme als een groep filosofieën met een posthumaan bestaan als doel. Begin 1998 richtten Nick Bostrom en David Pearce de World Transhumanist Association op, nu Humanity+, en in hetzelfde jaar schreef een groep auteurs de Transhumanistische Verklaring. De verklaring begint met de zin dat wetenschap en technologie de mensheid in de toekomst diep zullen raken, en zegt verderop dat het potentieel van de mensheid nog grotendeels onbenut is. **Transhumanisme** werd de naam van een beweging met een duidelijk programma: technologie, zoals AI, genetica en hersenimplantaten, inzetten om menselijke grenzen als ouder worden, ziekte en de dood te overwinnen.

        **Singularitarians.** Sommigen gaan nog een stap verder: een singularitarian verwacht de singulariteit uit [Een intelligentie-explosie? Zelfverbetering, takeoff en de singulariteit](/course/open/phil-intelligence-explosion?lang=nl) en wil de komst ervan bespoedigen. Volgens Eliezer Yudkowsky (2000) is een singularitarian iemand die een intelligentie groter dan de menselijke wenselijk vindt, en eraan werkt om zo'n intelligentie met technologie te maken. Ray Kurzweil zette de singulariteit op 2045, en noemde een hoofdstuk van The Singularity Is Near (2005) Ich bin ein Singularitarian: Duits voor ik ben een singularitarian.

        **Een waarschuwing.** In 2004 vroeg het tijdschrift Foreign Policy acht denkers welk idee de grootste bedreiging voor het welzijn van de mensheid zou zijn als de wereld het idee omarmde. De politicoloog Francis Fukuyama noemde transhumanisme, volgens Fukuyama een vreemde bevrijdingsbeweging, en waarschuwde dat juist de schijnbare redelijkheid van het project, zeker in kleine stapjes bekeken, een deel van het gevaar is. Elke kleine stap lijkt redelijk; de vraag is waar de stappen heen leiden. Bostrom antwoordde met het essay Transhumanism: The World's Most Dangerous Idea?

        **Cyborgs.** Het woord cyborg is ouder dan deze bewegingen. In 1960 schreven Manfred Clynes en Nathan Kline de tekst Cyborgs and Space voor het tijdschrift Astronautics. Clynes en Kline stelden voor om het lichaam van een astronaut aan te passen aan de ruimte, met apparaten die het lichaam automatisch regelen. Een cyborg was voor Clynes en Kline een geheel dat van buitenaf is uitgebreid en dat zichzelf onbewust in evenwicht houdt: een cybernetisch organisme. Robotachtige problemen worden dan automatisch geregeld, en de astronaut heeft de handen vrij om te verkennen, te scheppen, te denken en te voelen. Een cochleair implantaat zet geluid om in elektrische signalen voor de gehoorzenuw, en komt dicht bij dat beeld; in december 2019 waren er wereldwijd ongeveer 736.900 geplaatst. Let op: in *AI op je werk: centaur of cyborg* gebruikt de course het woord cyborg anders, voor een manier van werken waarbij een persoon en een AI elke stap samen doen.

        **Posthumanisme.** In 1985 schreef Donna Haraway A Cyborg Manifesto. Een cyborg is daarin een cybernetisch organisme, een mengvorm van machine en organisme, een wezen uit de sociale werkelijkheid en ook een wezen uit fictie. Voor Haraway is de cyborg een manier om na te denken over grenzen die nooit scherp waren, zoals de lekkende grens tussen mens en dier, en tussen organisme en machine. Denkers die de grens tussen mens en machine ter discussie stellen, heten **posthumanisten**. In How We Became Posthuman (1999) beschreef en bekritiseerde N. Katherine Hayles een opvatting waarin een mens vooral een patroon van informatie is, met het lichaam als drager. Mind uploading heeft precies deze opvatting nodig.

        **Mind uploading.** In 2008 schreven Anders Sandberg en Nick Bostrom een roadmap voor **mind uploading**, wat Sandberg en Bostrom whole brain emulation noemen. Het idee: neem een bepaald brein, scan de bouw tot in detail, en maak er een softwaremodel van dat zo trouw is aan het origineel dat het model op geschikte hardware in wezen net zo werkt als het oorspronkelijke brein. Sandberg en Bostrom scheiden twee dingen die in gewone taal allebei simulatie heten: een simulatie bootst de uiterlijke resultaten na, een **emulatie** bootst de oorzakelijke werking binnenin na, op een geschikt niveau van beschrijving. Met training op alle berichten van één persoon kan een chatbot de uiterlijke resultaten nabootsen; een emulatie kopieert de werking binnenin. Maar op welk niveau van detail? De roadmap noemt elf niveaus, van een paar grote modules tot losse moleculen. Op de bijeenkomst achter de roadmap kwam een informele peiling uit op niveau 4 tot 6: neuronen die spikes sturen, de elektrische details van elk neuron, en de chemie in elke cel.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De roadmap zegt open wat er aangenomen wordt: emulatie volgens succescriterium 6b veronderstelt meervoudige realiseerbaarheid. Criterium 6b is een emulatie met echt bewustzijn, op dezelfde manier als een gewoon mens. Dat is de premisse van het functionalisme uit [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl): is een geest wat hersenen doen, dan heeft een computer die hetzelfde doet dezelfde geest. Volgens de identiteitstheorie zou een kopie op chips helemaal geen mentale verschijnselen hebben, hoe goed de kopie ook praat.

        **In getallen.** Menselijke hersenen hebben ongeveer 86 miljard neuronen (Azevedo en anderen, 2009). Elk neuron geeft signalen door aan andere neuronen op contactpunten: synapsen. De sterkte van een synaps kan veranderen, en zo leert het brein. Alleen de neocortex bevat al ongeveer 150 biljoen synapsen, en één schatting voor de hele hersenen is 180 tot 320 biljoen. Vergelijk dat met wat in kaart is gebracht. De 302 neuronen van de worm C. elegans zijn in 1986 in kaart gebracht, maar na meer dan 25 jaar pogingen is een simulatie van de worm nog altijd een open probleem: de kaart zegt niet hoe sterk elke verbinding is, of hoe de verbinding verandert. In 2024 bracht het project FlyWire de hele hersenen van een fruitvlieg in kaart: 139.255 neuronen en ongeveer 50 miljoen synapsen. In 2025 bracht het project MICrONS een kubieke millimeter cortex van een muis in kaart, met meer dan 200.000 cellen en een half miljard synapsen. Een rapport van Wellcome (2023) noemt een kaart van de hele hersenen van een muis een doel voor over 10 tot 15 jaar, en volgens het State of Brain Emulation Report 2025 kosten hele menselijke hersenen 2 tot 2,8 zettabyte aan data.

        **Twijfels.** Een kaart is nog geen geest. De roadmap zelf rekent synaptische aanpassing en neuromodulatoren die nog niemand gevonden heeft tot de dingen die een emulatie zeer waarschijnlijk nodig heeft. In 2014 stelde de filosoof David Chalmers twee vragen over een upload: zal een geüploade versie van mij bewust zijn, en zal het mij zijn? Op de eerste vraag antwoordde Chalmers dat functionalistische theorieën dichter bij de waarheid zitten. Over de tweede vraag schreef Chalmers zeker te weten dat geleidelijk uploaden de veiligste vorm is: hersenen stukje voor stukje vervangen, zodat de geest nooit stopt met werken. Laat een scan het origineel juist in leven naast de kopie, dan zijn er twee, en hoogstens één van de twee kan de oorspronkelijke persoon zijn: het kopieerprobleem. En de kleine stapjes van Fukuyama komen hier terug: elke stap van een geleidelijke upload lijkt onschuldig.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **transhumanisme** | trans-hu-ma-NIS-me | de beweging die technologie, zoals AI, genetica en hersenimplantaten, wil inzetten om menselijke grenzen als ouder worden, ziekte en de dood te overwinnen | — |
        | **mind uploading** | majnd ap-LOO-ding | het hypothetisch kopiëren van iemands geest door de hersenen tot in detail te scannen en als simulatie op een computer te draaien | `scale` |
        | **emulatie** | ee-mu-LAA-tsie | in de roadmap van Sandberg en Bostrom: een kopie van de werking binnenin hersenen, op een bepaald niveau van detail; een simulatie kopieert alleen de uiterlijke resultaten | — |
        | **posthumanisten** | post-hu-ma-NIS-ten | denkers die de grens tussen mens en machine ter discussie stellen | — |
        """),
        L.watch_out("Eén kubieke millimeter opschalen is een ruwe schets. De dichtheid van synapsen verschilt per deel van de hersenen, de course neemt hersenen van precies 1,5 liter, en niemand weet nog welk niveau van detail een emulatie nodig heeft: één niveau fijner kan veel meer data betekenen."),
        L.watch_out("Een kopie met jouw manier van praten laat alleen zien dat de uiterlijke resultaten kloppen, niet dat er een geest is. Open vragen zijn: zou een upload bewust zijn, en zou de upload jou zijn?"),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo schat je wat een kopie van hele hersenen zou vragen:

    1. Zoek een stukje dat gemeten is, en wat erin zit: synapsen, cellen of data.
    2. Deel door de grootte van het stukje voor het aantal in één eenheid, zoals één kubieke millimeter.
    3. Vermenigvuldig met het aantal eenheden in het geheel, zoals de kubieke millimeters van hersenen.
    4. Vergelijk het antwoord met andere schattingen, en met wat tot nu toe echt gedaan is.
    5. Vraag wat het aantal weglaat: een kaart van synapsen zegt niets over hoe sterk elke synaps is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een geleidelijke upload zou neuronen één voor één kunnen vervangen. Hoe lang duurt dat voor 86 miljard neuronen, met één neuron per seconde? `seconds = neurons / per_second` is de tijd in seconden. Delen door 60, 60, 24 en 365 maakt van seconden minuten, uren, dagen en jaren, en `round` geeft het hele getal dat het dichtst bij de uitkomst ligt. Voer de cel uit.
    """)
    return


@app.cell
def example_seconds():
    neurons = 86000000000
    per_second = 1
    seconds = neurons / per_second
    years = seconds / 60 / 60 / 24 / 365
    print(round(years))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Ongeveer 2.727 jaar: één neuron per seconde is veel te traag voor één leven. Het verhaal van de course in Oefening 2 vervangt dan ook 2 miljard neuronen per dag; in dat tempo kosten 86 miljard neuronen 43 dagen. Elke stap in de cel maakt van de ene eenheid de volgende. In Oefening 1 zet je `scale` ook zo'n stap: van één kubieke millimeter naar hele hersenen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_scale():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van een kubieke millimeter naar hele hersenen

        `scale(count, sample, brain)` schaalt een aantal op van een klein stukje hersenen naar hele hersenen. `count` is wat het stukje bevat, zoals synapsen of terabytes aan data, `sample` is de grootte van het stukje in kubieke millimeter, en `brain` is de grootte van de hele hersenen in kubieke millimeter. `per_mm3 = count / sample` is het aantal in één kubieke millimeter, en `return` geeft het aantal voor de hele hersenen terug. Vervang de `...` door het aantal voor de hele hersenen.

        De check roept `scale(150000000, 1, 1500000)` aan, de synapsen van H01 opgeschaald naar hersenen van 1,5 liter, en dat moet `225000000000000.0` geven, en `scale(1400, 1, 1500000)`, de terabytes van H01, en dat moet `2100000000.0` geven. Daarna stukjes van een andere grootte, zoals een halve kubieke millimeter. De afbeelding zet jouw hele menselijke hersenen naast wat tot nu toe in kaart is gebracht.
        """),
        L.task("Schaal een stukje hersenen op naar hele hersenen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scale():
    box_scale = L.code_box("scale", lines=4)
    box_scale
    return (box_scale,)


@app.cell(hide_code=True)
def check_scale(box_scale):
    result_scale = L.check("scale", box_scale.value)
    result_scale
    return (result_scale,)


@app.cell(hide_code=True)
def hints_scale():
    L.hints(
        "scale",
        [
            "`return` geeft het aantal voor de hele hersenen terug. `per_mm3` is het aantal in één kubieke millimeter, en `brain` is hoeveel kubieke millimeters de hele hersenen hebben. Welke operator combineert de twee?",
            "Reken het na: een stukje van 1 kubieke millimeter met 10 synapsen, in hersenen van 3 kubieke millimeter, geeft samen 30 synapsen.",
            "`    return ___`",
        ],
        why="`per_mm3 * brain` neemt het aantal van één kubieke millimeter zo vaak als de hersenen kubieke millimeters hebben. Voor H01 geeft dat 225 biljoen synapsen en 2,1 miljard terabyte, en dat is 2,1 zettabyte: allebei binnen het bereik van de schattingen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hersenen stukje voor stukje vervangen

        In het verhaal van de course worden de neuronen van hersenen vervangen door chips met dezelfde taak, elke dag evenveel, tot er geen neuron meer over is: het geleidelijke uploaden dat Chalmers de veiligste vorm noemde. `shares(neurons, per_day)` geeft een lijst terug met voor elke dag het aandeel van de hersenen dat nog biologisch is, van 1 tot 0. `left` begint bij `neurons`, en `result` begint als een lege lijst. De `while`-loop loopt zolang `left > 0`; elke dag gaat `left` omlaag met `per_day`, en `result.append(...)` voegt het aandeel na deze dag toe aan de lijst. `return result` geeft de lijst terug. Vervang de `...` door het aandeel dat nog biologisch is: het deel van alle `neurons` dat nog `left` is.

        `per_day` past een geheel aantal keer in `neurons`, en het laatste aandeel is dan precies 0. De check roept `shares(10, 2)` aan, en dat moet `[0.8, 0.6, 0.4, 0.2, 0.0]` geven, en `shares(86, 43)`, en dat moet `[0.5, 0.0]` geven. Daarna andere hersenen en snelheden, zoals 3 neuronen, één per dag. De afbeelding laat je `shares` zien voor 86 miljard neuronen, 2 miljard per dag.
        """),
        L.task("Maak een lijst van het aandeel dat na elke dag nog biologisch is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=8)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "`result.append` voegt elke dag één aandeel toe aan de lijst `result`. Het aandeel vergelijkt de neuronen die nog `left` zijn met alle `neurons`. Welke operator maakt van twee getallen een aandeel, zoals 8 van de 10 een aandeel van 0,8 is?",
            "Reken het na voor `shares(10, 2)`: na de eerste dag zijn er nog 8 van de 10 neuronen over, een aandeel van 0,8.",
            "`        result.append(___)`",
        ],
        why="`left / neurons` deelt de neuronen die nog over zijn door alle neuronen, en dat geeft het aandeel dat nog biologisch is. Bij 86 miljard neuronen en 2 miljard per dag daalt het aandeel elke dag met dezelfde kleine stap, en na 43 dagen is het aandeel 0.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_emulation():
    mo.md(r"""
    ### Oefening 3. Simulatie of emulatie?

    Twee programma's kunnen allebei praten als één persoon en toch heel verschillende kopieën zijn. Welk programma noemt de roadmap een emulatie?
    """)
    return


@app.cell(hide_code=True)
def choice_emulation_cell():
    choice_emulation = L.choice(
        "emulation",
        question="Programma A is getraind op alle berichten die een persoon ooit schreef, en antwoordt precies zoals deze persoon. Programma B is gebouwd uit een scan van de hersenen van de persoon, en draait een model van elk neuron en elke synaps daarin. Welk programma is een emulatie in de zin van Sandberg en Bostrom?",
        options={
            "a": "A, want de antwoorden zijn hetzelfde",
            "right": "B, want B kopieert de werking binnenin, niet alleen de antwoorden",
            "both": "Allebei, want elk programma gedraagt zich als de persoon",
            "neither": "Geen van beide, want een emulatie moet op echte neuronen draaien, en beide programma's draaien op gewone computers, dus telt geen van de twee mee",
        },
        correct="right",
        why={
            "right": "Goed: B bootst de oorzakelijke werking binnenin na, A alleen de uiterlijke resultaten. Een functionalist zou zeggen dat B een geest kan hebben; of B de persoon zou zijn, is de tweede vraag van Chalmers.",
            "a": "Dezelfde antwoorden zijn de uiterlijke resultaten, en een simulatie bootst de uiterlijke resultaten ook na. Wat kopieert een emulatie dat een simulatie weglaat?",
            "both": "Allebei gedragen de programma's zich als de persoon, en toch scheidt de roadmap de twee. Wat kopieert een emulatie dat een simulatie weglaat?",
            "neither": "De roadmap gaat uit van meervoudige realiseerbaarheid, en een emulatie draait dan op gewone hardware. Wat kopieert een emulatie dat een simulatie weglaat?",
        },
    )
    choice_emulation
    return (choice_emulation,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een intelligentie-explosie? Zelfverbetering, takeoff en de singulariteit](/course/open/phil-intelligence-explosion?lang=nl) vroeg je hoe snel een systeem kan groeien dat zichzelf verbetert; singularitarians juichen zo'n groei toe, en sommige transhumanisten hopen mee te groeien door te uploaden. Uploaden leunt op het functionalisme en de meervoudige realiseerbaarheid uit [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl). Je `scale` liet zien hoe groot een kopie van hersenen zou zijn, en je `shares` hoe een geleidelijke upload zou verlopen, dag na dag. In *Cognitiewetenschap: de geest als informatieverwerking* gaat het over de wetenschap die de geest ziet als informatieverwerking: het idee dat uploaden als vanzelfsprekend aanneemt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_emulation, result_scale, result_shares):
    L.wrap_up(result_scale, result_shares, choice_emulation)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
