# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-skills. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-skills", "nl")
    C = L.checks   # skills_needed, skill_demand en task_share, de verzonnen beroepen en opleidingen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_so_so():
    quick_so_so = L.choice(
        "quick-so-so",
        question="Wat is *so-so automation*?",
        options={
            "right": "Automatisering met vervangen werkenden en weinig extra productiviteit",
            "new": "Automatisering met veel nieuwe taken voor werkenden",
            "faster": "Elke technologie met iets snellere werkenden",
            "help": "AI gebouwd om naast mensen te werken, met meer van de winst voor werkenden in plaats van voor de eigenaren van de machines",
        },
        correct="right",
        why={
            "right": "Goed: *so-so automation* brengt het verdringingseffect met nauwelijks een productiviteitseffect, zoals bij veel geautomatiseerde klantenservice. Welke vaardigheden hebben mensen nodig in de overgebleven taken?",
            "new": "Nieuwe taken brengen arbeid terug, met het effect van nieuwe taken; *so-so automation* doet het omgekeerde. Wat doet *so-so automation* met werkenden? Zie [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl).",
            "faster": "Een technologie met snellere werkenden verhoogt de productiviteit, terwijl *so-so automation* werkenden vervangt en weinig toevoegt. Waarin verschilt *so-so automation*? Zie [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl).",
            "help": "Dat is augmentatie, de weg uit de Turingval. Wat doet *so-so automation* in plaats daarvan? Zie [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl).",
        },
    )
    quick_so_so
    return (quick_so_so,)


@app.cell(hide_code=True)
def quick_check_effects():
    quick_effects = L.choice(
        "quick-effects",
        question="Acemoglu en Restrepo splitsen het effect van technologie op de vraag naar arbeid. Welk effect brengt werk voor mensen terug bij nieuwe taken?",
        options={
            "displacement": "het verdringingseffect",
            "trap": "de Turingval",
            "right": "het effect van nieuwe taken",
            "productivity": "het productiviteitseffect, en alleen dat effect",
        },
        correct="right",
        why={
            "right": "Goed: nieuwe taken met weer werk voor mensen brengen arbeid terug, het spiegelbeeld van het verdringingseffect. Welke vaardigheden vragen zulke nieuwe taken?",
            "displacement": "Het verdringingseffect is negatief: machines nemen taken van werkenden over. Welk effect werkt andersom? Zie [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl).",
            "trap": "De Turingval is de weg van AI gebouwd om mensen te vervangen, geen effect op de vraag naar arbeid. Welk effect komt van nieuwe taken? Zie [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl).",
            "productivity": "Het productiviteitseffect komt van goedkopere productie, met of zonder nieuwe taken. Welk effect komt van de nieuwe taken zelf? Zie [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl).",
        },
    )
    quick_effects
    return (quick_effects,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl) nam AI sommige taken over en liet AI andere taken staan, en nieuwe taken konden mensen terugbrengen. Alleen: wat moeten mensen leren om mee te kunnen? In deze les zie je welke vaardigheden volgens werkgevers groeien tot 2030, waarom vaardigheden in het werken met mensen meer waard werden, en welke opleidingen het inkomen van mensen verhogen. Daarna koppel je de taken van verzonnen beroepen aan de vaardigheden voor deze taken, tel je welke vaardigheden de meeste werkenden nodig hebben, en meet je hoeveel van een opleiding naar de echte behoeften van een beroep gaat.

    **Een voorbeeld uit het dagelijks leven.** Bij een bank beantwoordt een chatbot nu de eenvoudige vragen over een pas. De mensen aan de balie krijgen de moeilijkere gevallen: een boze klant, een vreemde fout, een verkeerd antwoord van de chatbot. Het werk aan de balie vraagt nu minder om elke regel uit het hoofd te kennen, en meer om kalmte, oordeel en het controleren van de chatbot.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_training = L.guess(
        "training",
        question="In *The Future of Jobs Report 2025* schatten werkgevers hoeveel van 100 werkenden scholing nodig hebben tot 2030. Hoeveel denk jij? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer 10 van 100, vooral in technische banen",
            "third": "Ongeveer 30 van 100",
            "right": "Ongeveer 60 van 100, al krijgen niet alle 60 scholing",
            "all": "Alle 100, want AI verandert elke baan zo sterk dat geen werkende hetzelfde werk kan blijven doen zonder een nieuwe cursus",
        },
        reveal="**Ongeveer 60 van 100.** Voor 100 werkenden telt het rapport 29 werkenden met bijscholing in de eigen functie en 19 met nieuwe vaardigheden voor een andere functie. Nog 11 hebben scholing nodig, zonder toegang in de nabije toekomst. 29 plus 19 plus 11 is 59; deze som is van de course zelf.",
    )
    guess_training
    return (guess_training,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vaardigheden in beweging.** Het World Economic Forum peilt bij werkgevers over de hele wereld de verwachtingen voor banen en vaardigheden. In *The Future of Jobs Report 2025* verwachten werkgevers een verandering van 39 procent van de kernvaardigheden van werkenden tot 2030. In de editie van 2023 was dat aandeel groter: 44 procent. De snelste stijgers zijn technisch: AI en big data groeien het snelst, gevolgd door netwerken en cyberveiligheid en door technologische geletterdheid. Ook menselijke vaardigheden worden belangrijker: creatief denken, veerkracht, flexibiliteit en wendbaarheid, en nieuwsgierigheid en een leven lang leren. Analytisch denken blijft de belangrijkste kernvaardigheid voor werkgevers: zeven van de tien bedrijven vinden analytisch denken onmisbaar. Vaardigheden van de handen gaan omlaag: handvaardigheid en uithoudingsvermogen dalen duidelijk.

        **Wie scholing nodig heeft.** Voor een groep van 100 werkenden verwacht het rapport dat 41 geen grote scholing nodig hebben tot 2030. 29 krijgen scholing in de eigen functie: dat is **bijscholing**, meer leren voor het werk van nu. 19 krijgen nieuwe vaardigheden voor een andere functie binnen de eigen organisatie: dat is **omscholing**, nieuwe vaardigheden leren voor ander werk. En 11 hebben scholing nodig zonder toegang in de nabije toekomst. Samen hebben 59 van 100 werkenden scholing nodig; deze som is van de course zelf.

        **Vaardigheden naast machines.** De econoom David Deming schrijft in *The Growing Importance of Social Skills in the Labor Market* uit 2017 dat de arbeidsmarkt sociale vaardigheden steeds meer beloont. Van 1980 tot 2012 groeiden banen met veel sociale interactie met bijna 12 procentpunt, als aandeel van alle banen in de VS. In dezelfde tijd krompen wiskundige banen met weinig sociaal contact met 3,3 procentpunt, en daaronder vallen veel banen in techniek en wetenschap. Waarom? De samenvatting van het NBER zegt het zo: computers zijn nog altijd erg slecht in het nabootsen van menselijke interactie. In het model van Deming verlagen sociale vaardigheden de kosten van samenwerken: werkenden kunnen zich specialiseren en efficiënter samenwerken. Het meest telt de combinatie: werk en lonen groeiden vooral in banen met veel wiskunde én veel sociale vaardigheden. Zulke vaardigheden heten **aanvullende vaardigheden**: vaardigheden met meer waarde naast een technologie, omdat de technologie deze vaardigheden slecht beheerst. Denk naast AI aan oordeel, zorg en omgaan met mensen.

        **Scholing met resultaat.** Niet elke cursus helpt. In 2022 vergeleken Lawrence Katz, Jonathan Roth, Richard Hendra en Kelsey Schaberg gelote proeven met sectorgerichte opleidingen in de VS: opleidingen voor banen in één sector. De opleidingen combineren een selectie vooraf, training in beroepsvaardigheden en sociale vaardigheden, en steun voor de deelnemers naast de training. De opleidingen werken samen met lokale werkgevers in de gekozen sectoren om beroepen met veel vraag te vinden. Het resultaat: deelnemers verdienden na de opleiding flink en blijvend meer, 11 tot 40 procent. In het tweede jaar na de loting voor deelname liep de winst van 14 procent bij WorkAdvance tot 39 procent bij Year Up. Hoe? Vooral doordat deelnemers in beter betaalde banen, sectoren en beroepen terechtkwamen, en niet alleen doordat meer deelnemers werk vonden. De auteurs schrijven ook dat de markt te weinig training kan geven in vaardigheden voor meerdere werkgevers in een sector: één bedrijf betaalt niet graag voor vaardigheden waarmee werkenden naar een concurrent kunnen gaan.

        **Wat dit betekent voor AI.** Samen: de taken voor AI verschuiven wat een beroep vraagt. Het werk voor mensen vraagt vaak om vaardigheden met een zwakke plek bij AI, en het nieuwe werk rond AI vraagt om kennis van het gebruik en het controleren van AI; het rapport van het World Economic Forum voegt toe dat menselijk toezicht cruciaal blijft, ook waar generatieve AI kan helpen. Scholing werkt het best vanuit de echte taken van mensen en het echte werk voor werkgevers.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `skills_needed` bewaart de vaardigheden van de taken zonder overname door AI. `skill_demand` telt hoeveel werkenden elke vaardigheid nodig hebben. En `task_share` meet hoeveel van een opleiding naar de behoeften van een beroep gaat.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan staan 100 werkenden, zoals werkgevers het verwachten tot 2030: 41 hebben geen grote scholing nodig, 29 leren meer in de eigen functie, 19 leren nieuwe vaardigheden voor een andere functie, en 11 hebben scholing nodig zonder scholing te krijgen. Daaronder staat de verandering in het aandeel van de banen in de VS van 1980 tot 2012: banen met veel sociale interactie groeiden met bijna 12 punten, wiskundige banen met weinig sociaal contact krompen met 3,3.

        **De data in code.** `C.TASKS` is een dict met drie verzonnen beroepen, `"support agent"`, `"bookkeeper"` en `"nurse"`: een klantenservicemedewerker, een boekhouder en een verpleegkundige. Elk beroep bevat een lijst met taken, en elke taak is een tuple `(task, ai_share, skill)`: de naam van de taak, het aandeel voor AI, en de vaardigheid voor de taak. `C.LIMIT` is `0.7`: in deze les neemt AI een taak over vanaf een aandeel van 70 procent, een regel verzonnen door de course. `C.NEEDED` bevat voor elk beroep de vaardigheden van de taken voor mensen. `C.WORKERS` geeft het verzonnen aantal werkenden in elk beroep, in duizenden. `C.PROGRAMS` bevat twee verzonnen opleidingen, `"general"` en `"tasks"`, elk een dict met de uren voor elke vaardigheid in de opleiding.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **bijscholing** | BEI-sgoo-ling | meer leren voor het werk van nu; in het Engels *upskilling* | |
        | **omscholing** | OM-sgoo-ling | nieuwe vaardigheden leren voor ander werk, vaak in een andere functie; in het Engels *reskilling* | `task_share` |
        | **aanvullende vaardigheden** | AAN-vul-len-de VAAR-dig-hee-den | vaardigheden met meer waarde naast een technologie, omdat de technologie deze vaardigheden slecht beheerst, zoals oordeel en omgaan met mensen; in het Engels *complementary skills* | `skills_needed` |
        | **sociale vaardigheden** | soo-SJAA-le VAAR-dig-hee-den | vaardigheden voor werken met mensen: luisteren, uitleggen, samenwerken | |
        | **sectorgerichte opleiding** | SEK-tor-ge-rich-te OP-lei-ding | training voor beroepen met veel vraag in één sector, opgezet samen met lokale werkgevers | `C.PROGRAMS` |
        """),
        L.watch_out("De beroepen, de taken, de aandelen voor AI, de werkenden en de opleidingen zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen."),
        L.watch_out("De 39 procent en de 59 van 100 zijn verwachtingen van werkgevers in een enquête, geen metingen van de toekomst. Kijk naar de datum en naar de ondervraagden, voordat je de getallen gebruikt."),
        L.watch_out("Een stijgende vaardigheid op een lijst betekent niet dat iedereen hetzelfde moet leren: de nodige vaardigheden van een persoon hangen af van de taken in het eigen werk."),
        L.watch_out("De proeven van Katz en collega's maten opleidingen in de VS met een selectie vooraf: de winst geldt voor deze opleidingen en deze deelnemers, niet voor elke cursus."),
        L.watch_out("De zwakke plekken van AI kunnen veranderen: kijk opnieuw naar de taken van een beroep bij nieuwe hulpmiddelen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om te plannen welke vaardigheden je leert of doceert:

        1. Maak een lijst van de taken van het beroep, niet alleen van de functienaam.
        2. Vraag voor elke taak hoeveel AI ervan kan doen.
        3. Bewaar de vaardigheden van de taken voor mensen, en voeg de vaardigheid toe om met AI te werken en AI te controleren.
        4. Tel welke vaardigheden de meeste werkenden nodig hebben, over alle beroepen.
        5. Controleer of een opleiding de uren aan deze vaardigheden besteedt, samen met werkgevers met behoefte aan deze vaardigheden.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel gaat door de taken van de verzonnen klantenservicemedewerker in `C.TASKS` en laat elke taak zien met het aandeel voor AI en de vaardigheid. Daarna laat de cel `C.LIMIT` en de klantenservicemedewerkers in `C.WORKERS` zien, en de uren van de opleiding `"general"` in `C.PROGRAMS`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    for task, ai_share, skill in C.TASKS["support agent"]:
        print(task, ai_share, skill)

    print(C.LIMIT, C.WORKERS["support agent"])

    for module, hours in C.PROGRAMS["general"].items():
        print(module, hours)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Elke taak geeft drie waarden. AI kan `0.9` van het beantwoorden van routinevragen, met de vaardigheid `product knowledge`; van klachten afhandelen kan AI slechts `0.2`, met de vaardigheid `empathy`. `C.LIMIT` is `0.7`, en er zijn `60` duizend klantenservicemedewerkers. De algemene opleiding besteedt `6` uur aan `AI history`, `12` aan `coding` en `6` aan `AI use`: 24 uur in totaal. In Oefening 1 bewaart `skills_needed` de vaardigheden van de taken onder de grens; in Oefening 2 telt `skill_demand` de werkenden voor elke vaardigheid; in Oefening 3 geeft `task_share` het aandeel van de uren voor vaardigheden uit een beroep.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_skills_needed():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat blijft bij mensen?

        `skills_needed(tasks, limit)` geeft de vaardigheden van de taken voor mensen, in de volgorde van `tasks`. `tasks` is een lijst zoals `C.TASKS["support agent"]`, met een tuple `(task, ai_share, skill)` voor elke taak, en `limit` is het aandeel vanaf waar AI een taak overneemt, zoals `0.7`. `skills` begint als een lege lijst, en de `for`-regel gaat door `tasks`: `task` is de naam van een taak, `ai_share` het aandeel voor AI, en `skill` de vaardigheid voor de taak. Klopt de `if`, dan voegt `skills.append(skill)` de vaardigheid toe aan de lijst. Vervang de `...` door de test voor een taak voor mensen: een aandeel voor AI onder `limit`.

        De check roept eerst `skills_needed(C.TASKS["support agent"], 0.7)` aan, en dat moet `["AI use", "empathy", "judgment"]` geven. Daarna `skills_needed(C.TASKS["bookkeeper"], 0.7)`, en dat moet `["communication", "judgment", "AI use"]` geven. Daarna volgen meer gevallen, onder andere met andere grenzen.
        """),
        L.task("Laat de `if` de taken houden met een aandeel voor AI onder `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skills_needed():
    box_skills_needed = L.code_box("skills_needed", lines=7)
    box_skills_needed
    return (box_skills_needed,)


@app.cell(hide_code=True)
def check_skills_needed(box_skills_needed):
    result_skills_needed = L.check("skills_needed", box_skills_needed.value)
    result_skills_needed
    return (result_skills_needed,)


@app.cell(hide_code=True)
def hints_skills_needed():
    L.hints(
        "skills_needed",
        [
            "`ai_share` is het aandeel van een taak voor AI, en AI neemt een taak over vanaf `limit`. Een taak blijft bij mensen bij een aandeel onder de grens. Welk teken betekent kleiner dan?",
            "Reken het na voor de klantenservicemedewerker: routinevragen beantwoorden heeft `0.9`, niet onder `0.7`, en gaat naar AI; antwoorden schrijven heeft `0.6`, en blijft, met `\"AI use\"`. Betalingen koppelen van de boekhouder heeft precies `0.7`: deze taak gaat naar AI. Een verborgen geval heeft de grens `0.5`: dan moet `skills_needed(C.TASKS[\"support agent\"], 0.5)` het antwoord `[\"empathy\", \"judgment\"]` geven.",
            "`        if ai_share ___ limit:`",
        ],
        why="`ai_share < limit` houdt precies de taken met een aandeel voor AI onder de grens. De check laat eerst gevallen met de grens 0,7 zien, en daar geeft `ai_share < 0.7` hetzelfde; alleen moet `skills_needed(C.TASKS[\"support agent\"], 0.5)` het antwoord `[\"empathy\", \"judgment\"]` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_skill_demand():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke vaardigheden zijn het meest gevraagd?

        `skill_demand(needed, workers)` geeft voor elke vaardigheid de werkenden van alle beroepen met deze vaardigheid, in duizenden. `needed` is een dict zoals `C.NEEDED`, met een lijst vaardigheden voor elk beroep, en `workers` is een dict zoals `C.WORKERS`, met de werkenden van elk beroep. `demand` begint als een lege dict. De buitenste `for`-regel gaat door `needed.items()`: `name` is een beroep, en `skills` de lijst vaardigheden; de binnenste `for`-regel gaat door `skills`, één `skill` per keer. Komt een vaardigheid voor het eerst langs, dan begint `demand[skill]` bij `0`. Vervang de `...` door de telling tot nu toe plus de werkenden van dit beroep.

        De check roept eerst `skill_demand({"nurse": ["empathy", "AI use", "communication"]}, C.WORKERS)` aan, en dat moet `{"empathy": 90, "AI use": 90, "communication": 90}` geven. Daarna `skill_demand({"pilot": ["judgment", "communication"], "cook": ["taste", "planning"]}, {"pilot": 5, "cook": 20})`, en dat moet `{"judgment": 5, "communication": 5, "taste": 20, "planning": 20}` geven. Daarna volgen meer gevallen, onder andere met vaardigheden voor meerdere beroepen.
        """),
        L.task("Laat `demand[skill]` groeien met de werkenden van het beroep `name`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skill_demand():
    box_skill_demand = L.code_box("skill_demand", lines=9)
    box_skill_demand
    return (box_skill_demand,)


@app.cell(hide_code=True)
def check_skill_demand(box_skill_demand):
    result_skill_demand = L.check("skill_demand", box_skill_demand.value)
    result_skill_demand
    return (result_skill_demand,)


@app.cell(hide_code=True)
def hints_skill_demand():
    L.hints(
        "skill_demand",
        [
            "`demand[skill]` is de telling tot nu toe, `workers` is de dict met werkenden, en `name` is het beroep van deze ronde van de `for`-regel. Hoe zoek je de werkenden van `name` op in `workers`, en hoe tel je dit aantal op bij de telling?",
            "Reken het na voor empathie: de klantenservicemedewerkers hebben empathie nodig, `60` duizend, en de verpleegkundigen ook, `90` duizend, samen `150`. Een verborgen geval is `skill_demand(C.NEEDED, C.WORKERS)`, en dat moet `190` geven voor `\"AI use\"`: alle drie de beroepen hebben AI-gebruik nodig.",
            "`            demand[skill] = demand[skill] + ___[___]`",
        ],
        why="`demand[skill] + workers[name]` telt de werkenden van dit beroep op bij wat de vaardigheid al had. De check laat eerst gevallen zien zonder vaardigheid in een tweede beroep, en daar geeft `workers[name]` alleen hetzelfde; alleen moet `skill_demand(C.NEEDED, C.WORKERS)` voor empathie `150` geven, niet `90`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_task_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Past de opleiding bij het beroep?

        `task_share(program, needed)` geeft het percentage van de uren van een opleiding voor vaardigheden uit een beroep, afgerond op een geheel getal. `program` is een dict zoals `C.PROGRAMS["general"]`, met de uren voor elke vaardigheid in de opleiding, en `needed` is een lijst vaardigheden zoals `C.NEEDED["support agent"]`. De `for`-regel gaat door `program.items()`: `module` is een vaardigheid uit de opleiding, en `hours` het aantal uren. `total` telt alle uren op, en `useful` alleen de uren van vaardigheden in `needed`. `share` hoort het nuttige aandeel van de uren te bevatten; de `return`-regel vermenigvuldigt dit aandeel met 100 en rondt af. Vervang de `...` door het aandeel van de uren voor vaardigheden uit het beroep.

        De check roept eerst `task_share(C.PROGRAMS["general"], C.NEEDED["support agent"])` aan, en dat moet `25` geven. Daarna `task_share(C.PROGRAMS["tasks"], C.NEEDED["support agent"])`, en dat moet `83` geven. Daarna volgen meer gevallen, onder andere met opleidingen van een andere lengte.
        """),
        L.task("Maak van `share` de nuttige uren gedeeld door alle uren."),
    ])
    return


@app.cell(hide_code=True)
def exercise_task_share():
    box_task_share = L.code_box("task_share", lines=10)
    box_task_share
    return (box_task_share,)


@app.cell(hide_code=True)
def check_task_share(box_task_share):
    result_task_share = L.check("task_share", box_task_share.value)
    result_task_share
    return (result_task_share,)


@app.cell(hide_code=True)
def hints_task_share():
    L.hints(
        "task_share",
        [
            "`useful` bevat de uren voor vaardigheden uit het beroep, en `total` alle uren van de opleiding; `share` hoort het nuttige aandeel van de uren te bevatten. Een aandeel is een deel gedeeld door het geheel: welke naam staat boven de deelstreep?",
            "Reken het na voor de algemene opleiding en de klantenservicemedewerker: alleen `\"AI use\"` is nuttig, `6` van `24` uur, en dat is `0.25`; de `return`-regel maakt er `25` van. Een verborgen geval heeft een opleiding van 10 uur met alleen nuttige uren: dan moet het antwoord `100` zijn.",
            "`    share = ___ / ___`",
        ],
        why="`useful / total` is het aandeel van de uren voor vaardigheden uit het beroep. De check laat eerst twee opleidingen van 24 uur zien, en daar geeft `useful / 24` hetzelfde; alleen moet een opleiding met 10 nuttige uren `100` geven, niet `42`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een verzonnen gemeente wil 2.000 kantoormedewerkers voorbereiden op AI. Een adviseur biedt drie plannen: één algemene online cursus voor iedereen, programmeerlessen voor iedereen, of een plan vanuit de taken van elk beroep. Een vierde stem zegt: wacht af.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welk plan past het best bij de les?",
        options={
            "general": "Eén algemene cursus over de geschiedenis van AI, voor iedereen hetzelfde",
            "right": "Begin bij de taken met een verandering door AI in elk beroep, en train de vaardigheden voor deze taken",
            "coding": "Programmeerlessen voor iedereen, want programmeren wordt de meest gevraagde vaardigheid in elk beroep",
            "wait": "Wacht tot AI taken heeft overgenomen, en school dan de mensen zonder werk om tot programmeur, want straks zijn alleen programmeurs nog nodig",
        },
        correct="right",
        why={
            "right": "Goed: de les begint bij taken: wat bij mensen blijft, welke vaardigheden dat vraagt, en scholing gekoppeld aan het werk. Naar welke taken zou jij eerst kijken in je eigen werk?",
            "general": "Een algemene cursus besteedt de meeste uren aan vaardigheden buiten de behoeften van een beroep, zoals de algemene opleiding in Oefening 3. Wat past beter bij het werk?",
            "coding": "AI-gebruik staat bovenaan in Oefening 2, alleen tellen de menselijke vaardigheden daarna samen meer werkenden, en niet elk beroep heeft programmeren nodig. Waar hoort de scholing te beginnen?",
            "wait": "Wachten laat mensen zonder scholing als de taken veranderen, en de opleidingen met resultaat trainden mensen voor banen met vraag bij werkgevers. Wat kan de gemeente eerder doen?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [So-so automation en de Turingval](/course/open/soc-macroeconomics?lang=nl) woog je wat AI doet met werk als geheel; hier volgde je wat AI van mensen vraagt. Volgens je `skills_needed` neemt AI 5 van de 14 taken van de verzonnen beroepen over, en het werk voor mensen vraagt om empathie, communicatie, oordeel en AI-gebruik. Volgens je `skill_demand` staat AI-gebruik bovenaan met 190 duizend werkenden, alleen komen de drie menselijke vaardigheden daarna samen op 380 duizend. Volgens je `task_share` besteedt de algemene opleiding 25 procent van de uren aan de behoeften van de beroepen, en de opleiding op basis van de taken 50 tot 83 procent. Hierna volgt op de route van dit domein *Leren met je eigen AI-assistent*: een assistent als hulp bij het leren, terwijl jij het denkwerk doet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_skill_demand, result_skills_needed, result_task_share):
    L.wrap_up(result_skills_needed, result_skill_demand, result_task_share, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
