# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-intelligence-explosion. Route: course/route/lessen/mens.yaml. Checks, the course's model and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-intelligence-explosion", "nl")
    C = L.checks   # the course's model of self-improvement, the course's functions and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Intelligentie meten: vaardigheid, of nieuwe vaardigheden leren? ARC-AGI](/course/open/phil-measuring-intelligence?lang=nl), en een over [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_skill():
    quick_skill = L.choice(
        "quick-skill",
        question="Wat meet de intelligentie van een systeem volgens Chollet?",
        options={
            "now": "Hoe goed het systeem nu een taak doet",
            "right": "Hoe efficiënt het systeem nieuwe vaardigheden haalt uit priors en ervaring",
            "speed": "Hoe snel het antwoordt",
            "total": "Hoeveel het systeem in totaal weet, uit alle data en oefening die het ooit kreeg, opgeteld over elke taak die het kan",
        },
        correct="right",
        why={
            "right": "Goed: Chollet noemt het skill-acquisition efficiency. In deze les draait de vraag om: wat als een systeem steeds beter wordt in één vaardigheid, het verbeteren van zichzelf?",
            "now": "De vaardigheid van een systeem is hoe goed het systeem nu een taak doet, en voor Chollet is vaardigheid alleen de uitkomst. Wat meet de definitie in plaats daarvan? Zie [Intelligentie meten: vaardigheid, of nieuwe vaardigheden leren? ARC-AGI](/course/open/phil-measuring-intelligence?lang=nl).",
            "speed": "De snelheid van antwoorden hoort niet bij de definitie. Wat meet de definitie in plaats daarvan? Zie [Intelligentie meten: vaardigheid, of nieuwe vaardigheden leren? ARC-AGI](/course/open/phil-measuring-intelligence?lang=nl).",
            "total": "Alle data en oefening van een systeem vormen de ervaring, en volgens Chollet koop je met ervaring vaardigheid. Wat meet de definitie in plaats daarvan? Zie [Intelligentie meten: vaardigheid, of nieuwe vaardigheden leren? ARC-AGI](/course/open/phil-measuring-intelligence?lang=nl).",
        },
    )
    quick_skill
    return (quick_skill,)


@app.cell(hide_code=True)
def quick_check_doublings():
    quick_doublings = L.choice(
        "quick-doublings",
        question="Een getal verdubbelt elk jaar. Na hoeveel jaar is het getal 64 keer zo groot?",
        options={
            "half": "Na 32 jaar: de helft van 64",
            "times": "Na 64 jaar: één jaar per keer",
            "right": "Na 6 jaar: de log2 van 64, want 2 tot de macht 6 is 64",
            "root": "Na 8 jaar: de wortel van 64, want een getal steeds opnieuw verdubbelen werkt net als het getal kwadrateren",
        },
        correct="right",
        why={
            "right": "Goed: de log2 van een getal telt hoeveel verdubbelingen nodig zijn om bij het getal te komen. In deze les tel je zo de verdubbelingen tot een doel.",
            "half": "Bij 32 staat het getal een jaar voordat het 64 bereikt. Hoeveel verdubbelingen brengen 1 naar 64? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "times": "Eén jaar per keer betekent dat het getal elk jaar met hetzelfde stuk groeit, niet met dezelfde factor. Hoeveel verdubbelingen brengen 1 naar 64? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "root": "8 keer 8 is 64, maar verdubbelen vermenigvuldigt elke keer met 2. Hoeveel verdubbelingen brengen 1 naar 64? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
        },
    )
    quick_doublings
    return (quick_doublings,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Chollet vroeg hoe efficiënt een systeem nieuwe vaardigheden leert. Ga een stap verder: wat als een systeem heel goed wordt in één bepaalde vaardigheid, betere systemen bouwen? In 1965 betoogde de statisticus I.J. Good dat zo'n machine een betere machine zou ontwerpen, en de betere machine een nog betere, en Good noemde de uitkomst een intelligentie-explosie. Later spraken anderen van een singulariteit, een punt waarna niemand meer kan zeggen wat er komt, en sommigen plakten er een jaartal op. Of het gebeurt en hoe snel, daarover beslist een vraag die in een paar regels Python past: maakt elke verbetering de volgende makkelijker of moeilijker? In deze les zie je het idee, de geschiedenis en de critici, en schrijf je twee functies: de eerste telt de stappen van een systeem dat zichzelf verbetert, de tweede rekent een gelijkmatige verdubbeling om in maanden.

    **Een voorbeeld uit het dagelijks leven.** Geld op een spaarrekening levert rente op, en volgend jaar levert de rente ook rente op: het bedrag groeit elk jaar met hetzelfde deel en verdubbelt in een vast tempo. Een beginnende hardloper wordt eerst snel beter en daarna steeds langzamer: elke seconde winst is moeilijker te halen dan de vorige. Twee soorten meeropbrengst: gelijk en afnemend. Een intelligentie-explosie vraagt om een derde soort: elke verbetering maakt de volgende makkelijker.
    """)
    return


@app.cell(hide_code=True)
def predict_good():
    guess_good = L.guess(
        "good",
        question="In 1965 schreef I.J. Good dat er waarschijnlijk een ultraintelligente machine zou komen, een machine die elke mens in elke intellectuele bezigheid ver overtreft. Wanneer?",
        options={
            "decade": "Binnen tien jaar",
            "right": "Binnen de twintigste eeuw",
            "2045": "Uiterlijk in 2045",
            "never": "Helemaal niet: Good stelde de vraag alleen als gedachte-experiment, en schreef dat niemand ooit kon zeggen wanneer of of het zou gebeuren",
        },
        reveal="**Binnen de twintigste eeuw.** Good vond het waarschijnlijker dan niet dat zo'n machine binnen de twintigste eeuw gebouwd zou worden. De eeuw ging voorbij zonder zo'n machine. In 1993 verwachtte Vernor Vinge bovenmenselijke intelligentie tussen 2005 en 2030; Ray Kurzweil zette de singulariteit op 2045. Zulke jaartallen komen en gaan: deze les vraagt waar de snelheid van afhangt.",
    )
    guess_good
    return (guess_good,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het argument van Good.** Vrij vertaald schreef I.J. Good: noem een machine ultraintelligent als de machine alle intellectuele bezigheden van ieder mens, hoe slim ook, ver overtreft. Het ontwerpen van machines is ook zo'n bezigheid, en zo kan een ultraintelligente machine nog betere machines ontwerpen; dan komt er zonder twijfel een intelligentie-explosie, en de intelligentie van de mens blijft ver achter. De eerste ultraintelligente machine is dan de laatste uitvinding die de mens ooit hoeft te doen, mits de machine volgzaam genoeg is om ons te vertellen hoe we de machine onder controle houden. Het argument heeft twee stappen: machines ontwerpen is een intellectuele bezigheid, en een machine met meer talent voor ontwerpen dan mensen bouwt een opvolger met nog meer talent. Verbetert een systeem de methoden waar de eigen intelligentie uit voortkomt, dan heet dat **recursive self-improvement**. Let op de voorwaarde aan het eind: de machine moet volgzaam genoeg zijn om te vertellen hoe we de machine onder controle houden.

        **De singulariteit.** In 1958 beschreef de wiskundige Stanislaw Ulam een gesprek met John von Neumann over de steeds snellere vooruitgang van de techniek en de veranderingen in het menselijk leven; volgens Ulam leek het alsof de mensheid afstevende op een wezenlijke singulariteit, waarna het leven zoals we het kennen niet verder kon. In 1993 bracht Vernor Vinge, wiskundige aan San Diego State University, de twee ideeën samen in een voordracht op een symposium van NASA: binnen dertig jaar zouden we de technische middelen hebben om bovenmenselijke intelligentie te maken, en kort daarna zou het tijdperk van de mens voorbij zijn. Vinge noemde de gebeurtenis een singulariteit: een punt waarop onze modellen niet meer werken en een nieuwe werkelijkheid begint. En Vinge zou verbaasd zijn als het voor 2005 of na 2030 gebeurde. Ray Kurzweil zette de singulariteit op 2045.

        **Takeoff.** In 2014 vroeg de filosoof Nick Bostrom in het boek "Superintelligence" hoe zo'n systeem eruit zou kunnen zien en hoe snel het er zou kunnen komen. Bostrom beschrijft drie soorten superintelligentie: een snelheidssuperintelligentie kan alles wat een menselijke geest kan, alleen veel sneller; een collectieve bestaat uit veel kleinere geesten die samen elk huidig systeem overtreffen; een kwaliteitssuperintelligentie is minstens zo snel als een menselijke geest en van een veel slimmere soort. De overgang van ongeveer menselijk niveau naar superintelligentie is de takeoff: langzaam over decennia of eeuwen, gematigd over maanden of jaren, snel over minuten, uren of dagen. Bostrom denkt over de snelheid na met een verhouding: het tempo waarin de intelligentie groeit, is de optimalisatiekracht, de moeite om het systeem te verbeteren, gedeeld door de weerbarstigheid, hoe moeilijk het systeem te verbeteren is. Levert het systeem zelf het grootste deel van de moeite, dan brengt een slimmer systeem meer moeite mee; stijgt de weerbarstigheid minder hard, dan versnelt de groei.

        **Meeropbrengst.** De course stopt de vraag in een klein model. Een systeem heeft een niveau, dat begint bij 1. Elke stap van zelfverbetering telt er een tiende van `level ** returns` bij op: `**` is de macht, net als in [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl). De meeropbrengst zegt hoeveel een hoger niveau helpt bij de volgende verbetering. Bij meeropbrengst 1 telt elke stap 10 procent van het niveau op: gelijkmatige groei met dezelfde factor, een verdubbeling ongeveer elke 7 stappen. Bij meeropbrengst onder 1 wordt het deel kleiner naarmate het niveau stijgt, en de groei vertraagt. Bij meeropbrengst boven 1 groeit het deel mee met het niveau, en het niveau schiet omhoog. Bij meeropbrengst 0 telt elke stap dezelfde 0,1 op, hoe goed het systeem ook al is.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De schaal gaat bij elke lijn met een factor 10 omhoog, en gelijkmatige groei met dezelfde factor is dan een rechte lijn. Bij meeropbrengst 1 haalt het niveau 1.000 na 73 stappen; bij meeropbrengst 2 na 15 stappen, en een stap later is het voorbij een miljoen. In een versie van het model met oneindig kleine stappen zou een niveau met meeropbrengst boven 1 in een beperkte tijd oneindig groot worden: een singulariteit in wiskundige zin.

        **Afnemende meeropbrengst.** In 2010 haalde de filosoof David Chalmers het argument uit elkaar in stappen, elk met de toevoeging tenzij iets het tegenhoudt. De belangrijkste aanname noemt Chalmers de proportionaliteitsthese: meer intelligentie geeft altijd evenredig meer vermogen om intelligente systemen te ontwerpen. De these gaat niet op bij afnemende meeropbrengst: misschien geeft 10 procent meer intelligentie vanaf een bepaald punt nog 5 procent winst bij de volgende generatie, dan 2,5 procent, enzovoort. Samen komen de winsten nooit boven 20 procent. Chalmers noemde afnemende meeropbrengst misschien het ernstigste obstakel. In 2016 gaf de AI-onderzoeker Toby Walsh zes argumenten tegen een ontsporende groei, onder meer dat snelheid niet genoeg is (sneller denken leert een hond nog geen schaken), en afnemende meeropbrengst, waarbij een systeem nooit verder komt dan een verdubbeling van de eigen intelligentie.

        **Wat we kunnen meten.** Niemand kent de meeropbrengst van echt AI-onderzoek, maar je kunt meten hoe snel vaardigheden groeien. In 2025 mat de onderzoeksgroep METR de **time horizon** van AI-systemen: de lengte van een taak, gemeten in de tijd van een mens, waarbij een systeem in de helft van de gevallen slaagt. Voor de sterkste AI-modellen van begin 2025 was dat ongeveer 50 minuten, en de time horizon verdubbelde sinds 2019 ongeveer elke zeven maanden, misschien sneller in 2024. In januari 2026 mat METR een **verdubbelingstijd** van 196 dagen over de hele periode, 131 dagen sinds 2023 en 89 dagen sinds 2024. Een gelijkmatige verdubbeling gaat snel, maar is geen explosie: bij een explosie wordt de verdubbelingstijd zelf steeds korter. De metingen kunnen nog niet zeggen of de kortere verdubbelingstijd sinds 2024 het begin is van stijgende meeropbrengst of een hobbel, en METR noemt de eigen metingen boven 16 uur onbetrouwbaar met de huidige taken. Het scenario AI 2027 (april 2025) zette de mediaan op ongeveer een jaar van een AI die op bovenmenselijk niveau programmeert tot superintelligentie; een toevoeging uit december 2025 zegt dat de voorspelling sterk leunt op intuïtie en heel onzeker is.

        **Twijfels.** De twintigste eeuw van Good ging voorbij zonder ultraintelligente machine, en het venster van Vinge sluit in 2030. Zelfs als een systeem zichzelf kan verbeteren, beslist de meeropbrengst of dat jaren, dagen of een plafond oplevert, en het model van de course laat alleen zien dat elk antwoord kan. De verhouding van Bostrom heeft dezelfde open vraag: niemand weet hoe de weerbarstigheid verandert.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **intelligentie-explosie** | in-tel-lie-GENT-sie eks-PLOO-zie | het idee van I.J. Good (1965) dat een AI die het eigen ontwerp kan verbeteren een nog betere AI bouwt, en zo verder, zodat de intelligentie steeds sneller stijgt | `takeoff` |
        | **technologische singulariteit** | tek-noo-LOO-gie-se sin-gu-laa-rie-TEIT | een hypothetisch moment waarop technologie, aangedreven door AI die zichzelf verbetert, zo snel verandert dat de toekomst daarna niet meer te voorspellen is; na de eerste keer gewoon de singulariteit | — |
        | **takeoff** | TEEK-of | de overgang van AI op ongeveer menselijk niveau naar superintelligentie; Bostrom noemt de overgang langzaam over decennia of eeuwen, gematigd over maanden of jaren, en snel over minuten, uren of dagen | `takeoff` |
        | **meeropbrengst** | MEER-op-brengst | in deze les: hoeveel een hoger niveau helpt bij de volgende verbetering; stijgende meeropbrengst maakt elke stap groter, afnemende meeropbrengst maakt elke stap kleiner | `returns` |
        | `**` | macht | `a ** b` is a tot de macht b, zoals `2 ** 10`, wat 1024 geeft | `level ** returns` |
        """),
        L.watch_out("Het model van de course is verzonnen om de vormen te laten zien: het tiende per stap, de niveaus en de meeropbrengst zijn van de course zelf. Niemand kent de meeropbrengst van echt AI-onderzoek, en de meeropbrengst kan onderweg veranderen: eerst stijgend en later afnemend, of andersom."),
        L.watch_out("Een trend van jaren is geen wet. Het doortrekken van een verdubbeling tot een werkmaand gaat uit van een gelijk tempo; de verdubbelingstijd van METR ging binnen een paar jaar van ongeveer 7 naar ongeveer 3 maanden, en kan weer veranderen, in beide richtingen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo reken je uit hoe snel iets groeit dat zichzelf verbetert:

    1. Schrijf op waar het begint, en de regel voor één stap.
    2. Vraag je af hoe de grootte van een stap afhangt van het niveau: elke keer gelijk, evenredig met het niveau, of meer of minder dan evenredig.
    3. Herhaal de stap met `while` tot het niveau voorbij het doel is, en tel de stappen.
    4. Bij een gelijkmatige verdubbeling heb je geen loop nodig: het aantal verdubbelingen is de log2 van hoeveel keer zo groot het doel is, en de tijd is dat aantal keer de verdubbelingstijd.
    5. Vergelijk de antwoorden voor een paar soorten meeropbrengst voordat je op één antwoord vertrouwt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een niveau dat elke stap verdubbelt: hoeveel stappen brengen het van 1 naar 1.000? De `while`-loop herhaalt zolang `level < 1000`, verdubbelt `level` met `level * 2`, en telt de stappen. `import math` maakt `math.log2` beschikbaar, en `math.log2` geeft het aantal verdubbelingen in één keer. Voer de cel uit.
    """)
    return


@app.cell
def example_doubling():
    import math

    level = 1
    steps = 0
    while level < 1000:
        level = level * 2
        steps = steps + 1
    print(steps)
    print(math.log2(1000))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Tien verdubbelingen brengen 1 naar 1.024, de eerste macht van 2 voorbij 1.000; volgens `math.log2(1000)` ligt 1.000 zelf 9,97 verdubbelingen verderop. De loop telt hele stappen en werkt voor elke regel; de logaritme werkt alleen bij een gelijkmatige verdubbeling, en geeft het antwoord in één keer. In Oefening 1 gebruikt jouw `takeoff` een loop voor een regel waarin de grootte van een stap afhangt van de meeropbrengst; in Oefening 2 gebruikt jouw `months` de logaritme.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_takeoff():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tel de takeoff

        `takeoff(returns, limit)` telt de stappen die een systeem nodig heeft om van niveau 1 naar `limit` te gaan, in het model van de course. `level` begint bij 1 en `steps` bij 0. De `while`-loop draait zolang `level < limit and steps < 1000`: de tweede voorwaarde stopt de loop na 1.000 stappen, voor een meeropbrengst waarbij het niveau er nooit komt. Elke stap maakt `steps` één groter, en `return steps` geeft het aantal terug. Vervang de `...` door het nieuwe niveau: het oude `level` plus een tiende van `level` tot de macht `returns`.

        De check roept `takeoff(1, 1000)` aan, wat `73` moet geven, en `takeoff(2, 1000)`, wat `15` moet geven. Daarna andere waarden voor de meeropbrengst en de grens, zoals meeropbrengst 0,5 en een grens van een miljoen. De afbeelding laat jouw `takeoff` zien bij vijf soorten meeropbrengst, tot 1.000 en verder tot een miljoen.
        """),
        L.task("Tel de stappen van niveau 1 naar een grens."),
    ])
    return


@app.cell(hide_code=True)
def exercise_takeoff():
    box_takeoff = L.code_box("takeoff", lines=8)
    box_takeoff
    return (box_takeoff,)


@app.cell(hide_code=True)
def check_takeoff(box_takeoff):
    result_takeoff = L.check("takeoff", box_takeoff.value)
    result_takeoff
    return (result_takeoff,)


@app.cell(hide_code=True)
def hints_takeoff():
    L.hints(
        "takeoff",
        [
            "`level` krijgt elke stap een nieuwe waarde: het oude `level` plus een verbetering. Hoe schrijf je een tiende van `level` tot de macht `returns`, met `0.1`, `*` en `**`?",
            "Python rekent `**` uit voor `*`, en `*` voor `+`, net als in de wiskunde, en haakjes zijn niet nodig. Reken met de hand na voor meeropbrengst 1: vanaf niveau 1 hoort het volgende niveau 1,1 te zijn.",
            "`        level = ___`",
        ],
        why="`level + 0.1 * level ** returns` telt een tiende van het niveau tot de macht van de meeropbrengst op. Bij meeropbrengst 1 is dat elke stap 10 procent van het niveau, een verdubbeling ongeveer elke 7 stappen; bij meeropbrengst boven 1 groeit de stap harder dan het niveau, en het niveau schiet omhoog.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_months():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Van verdubbelingen naar maanden

        `months(now, goal, doubling)` geeft de maanden tot AI-systemen taken van `goal` uur afmaken, als de systemen nu taken van `now` uur afmaken en de lengte elke `doubling` maanden verdubbelt. `import math` maakt `math.log2` beschikbaar. `times = goal / now` is hoeveel keer zo lang het doel is, en `return` geeft de maanden terug. Vervang de `...` door de maanden: hoeveel verdubbelingen maken een taak `times` keer zo lang, en hoe lang duren de verdubbelingen samen?

        De check roept `months(1, 16, 7)` aan, wat `28.0` moet geven, en `months(2, 8, 7)`, wat `14.0` moet geven. Daarna andere taken en verdubbelingstijden, zoals 167 uur, ongeveer een werkmaand. De afbeelding laat jouw `months` zien van een taak van een uur, ongeveer waar METR begin 2025 mat, naar een werkdag, een werkweek en een werkmaand, bij een verdubbeling elke 7 en elke 4 maanden.
        """),
        L.task("Reken een gelijkmatige verdubbeling om in maanden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_months():
    box_months = L.code_box("months", lines=7)
    box_months
    return (box_months,)


@app.cell(hide_code=True)
def check_months(box_months):
    result_months = L.check("months", box_months.value)
    result_months
    return (result_months,)


@app.cell(hide_code=True)
def hints_months():
    L.hints(
        "months",
        [
            "`return` geeft de maanden terug. `math.log2` van `times` is het aantal verdubbelingen waarmee een taak `times` keer zo lang wordt. Hoe lang duren de verdubbelingen, met `doubling` maanden per verdubbeling?",
            "Van 1 uur naar 16 uur is 16 keer zo lang: 4 verdubbelingen, want 2 tot de macht 4 is 16. Met 7 maanden per verdubbeling, hoeveel maanden is dat?",
            "`    return ___`",
        ],
        why="`doubling * math.log2(times)` telt de verdubbelingen met de logaritme en vermenigvuldigt het aantal met de maanden per verdubbeling. Van 1 naar 167 uur is ongeveer 7,4 verdubbelingen: 51,7 maanden bij 7 maanden per verdubbeling, 29,5 maanden bij 4 maanden.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_returns():
    mo.md(r"""
    ### Oefening 3. Jaren of dagen?

    Twee mensen kunnen het eens zijn over de eerste stap van Good en toch een heel andere toekomst verwachten. Waarover verschillen de twee van mening?
    """)
    return


@app.cell(hide_code=True)
def choice_returns_cell():
    choice_returns = L.choice(
        "returns",
        question="Twee experts zijn het erover eens dat AI binnenkort helpt om AI te verbeteren. De een verwacht superintelligentie pas decennia later, de ander binnen dagen. Waarover verschillen de twee waarschijnlijk van mening?",
        options={
            "money": "Of iemand het onderzoek wil betalen",
            "speed": "Hoe snel computers nu zijn",
            "right": "Of elke verbetering de volgende makkelijker of moeilijker maakt",
            "word": "Of intelligentie wel te definiëren is, want een systeem kan niets verbeteren wat niemand heeft gedefinieerd, en de vraag heeft dan geen antwoord",
        },
        correct="right",
        why={
            "right": "Goed: bij stijgende meeropbrengst maakt elke stap de volgende groter, net als bij meeropbrengst boven 1 in jouw `takeoff`, en de takeoff duurt dagen. Bij afnemende meeropbrengst wordt elke stap moeilijker, en het niveau kruipt omhoog of stopt bij een plafond. Chalmers noemde dat misschien het ernstigste obstakel.",
            "money": "Geld kan het onderzoek versnellen of vertragen, maar beide experts verwachten hulp van AI. Wat beslist of de hulp bij elke stap groeit of krimpt?",
            "speed": "Beide experts weten hoe snel computers nu zijn. Wat beslist of een systeem dat zichzelf verbetert, versnelt of vertraagt?",
            "word": "Chollet gaf een definitie van intelligentie, en beide experts zijn het er al over eens dat AI helpt om AI te verbeteren. Wat beslist of de hulp groeit of krimpt?",
        },
    )
    choice_returns
    return (choice_returns,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Intelligentie meten: vaardigheid, of nieuwe vaardigheden leren? ARC-AGI](/course/open/phil-measuring-intelligence?lang=nl) was intelligentie hoe efficiënt een systeem leert; een intelligentie-explosie vraagt wat er gebeurt als het systeem leert zichzelf te verbeteren. Jouw `takeoff` herhaalt één stap met de `while`-loop uit [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl), en jouw `months` telt verdubbelingen met de log2 uit [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl). Sommige mensen verwachten een singulariteit niet alleen, maar verwelkomen de singulariteit ook, en willen zelf samensmelten met technologie: je leert de beweging kennen in *Transhumanisme, mind uploading en cyborgs*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_returns, result_months, result_takeoff):
    L.wrap_up(result_takeoff, result_months, choice_returns)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
