# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-literacy-programme. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-literacy-programme", "nl")
    C = L.checks   # modules_for, gaps en progress, de rollen, modules, niveaus en mensen van de verzekeraar, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_omnibus():
    quick_omnibus = L.choice(
        "quick-omnibus",
        question="Sinds de Digital Omnibus op 27 juli 2026 in werking trad: wat vraagt artikel 4 van de AI Act van aanbieders en gebruiksverantwoordelijken?",
        options={
            "nothing": "Niets; de plicht is geschrapt",
            "right": "Maatregelen nemen om de AI-geletterdheid van het personeel te ondersteunen",
            "exam": "Elke medewerker elk jaar een AI-examen laten halen",
            "level": "Zorgen voor een toereikend niveau van AI-geletterdheid, met een certificaat voor elke medewerker als bewijs",
        },
        correct="right",
        why={
            "right": "Goed: sinds 27 juli 2026 nemen aanbieders en gebruiksverantwoordelijken maatregelen om de ontwikkeling van AI-geletterdheid van het personeel te ondersteunen, zonder vast niveau. Welke maatregelen passen bij welke persoon?",
            "nothing": "De Omnibus verzachtte artikel 4; de plicht bestaat nog steeds. Wat vraagt het artikel nu? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
            "exam": "Artikel 4 vraagt geen toets: volgens de Commissie verplicht het artikel niemand om te meten wat het personeel over AI weet. Wat vraagt het artikel wel? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
            "level": "Dat ligt dicht bij de eerste tekst, met \"ensure\", en zelfs toen was een certificaat niet nodig. Wat veranderde er met de Omnibus? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
        },
    )
    quick_omnibus
    return (quick_omnibus,)


@app.cell(hide_code=True)
def quick_check_steps():
    quick_steps = L.choice(
        "quick-steps",
        question="De Commissie noemt vier stappen om minstens te overwegen voor AI-geletterdheid: een algemeen begrip van AI in de organisatie, de rol van de organisatie, het risico van de AI-systemen, en een vierde. Welke is de vierde?",
        options={
            "exam": "Een jaarlijks examen voor al het personeel",
            "cert": "Een certificaat van een goedgekeurde cursus",
            "right": "Training op basis van deze drie stappen, afgestemd op de kennis van het personeel en op de context",
            "hours": "Minstens 16 uur training per jaar voor elke medewerker, wat de rol, het risico van de systemen of de context ook is",
        },
        correct="right",
        why={
            "right": "Goed: de vierde stap bouwt de training op de eerste drie, afgestemd op wat mensen weten en op de context van gebruik. Wat betekent dat voor mensen met verschillende rollen?",
            "exam": "De Commissie vraagt geen examen. Waarop bouwt de vierde stap? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
            "cert": "Een certificaat is niet nodig. Waarop bouwt de vierde stap? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
            "hours": "De AI Act noemt geen uren, en dezelfde uren voor iedereen negeren de rol en de context. Waarop bouwt de vierde stap? Zie [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl).",
        },
    )
    quick_steps
    return (quick_steps,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl) zag je dat artikel 4 van de AI Act aanbieders en gebruiksverantwoordelijken vraagt om maatregelen te nemen voor de AI-geletterdheid van het personeel, afgestemd op wat het personeel weet en op de context. Hoe ziet dat eruit in een organisatie waar de een een model bouwt, een ander met de output beslist, en een derde kiest welke systemen er komen? Eén cursus voor iedereen is makkelijk af te vinken, en mist makkelijk het doel. Met wat je al van Python weet, geef je iedereen de modules van elke eigen rol, vind je waar mensen tekortkomen voor een rol, en reken je uit hoe ver iedereen is.

    **Een voorbeeld uit het dagelijks leven.** In een restaurantkeuken leert iedereen handen wassen en eten koel bewaren. De kok leert daarnaast met messen werken en de allergenen van elk gerecht, de ober hoe je een gast met een vraag over allergenen antwoordt, en de eigenaar wat de voedselinspectie controleert. Een cursus met messenwerk voor iedereen kost de ober tijd, en laat de eigenaar zonder de regels.
    """)
    return


@app.cell(hide_code=True)
def predict_modules():
    guess_modules = L.guess(
        "modules",
        question="In een verzonnen programma heeft een beslisser de modules basics, limits en oversight nodig, en een manager basics, limits, law en risk. Een hoofd claims is beslisser en manager tegelijk. Hoeveel verschillende modules heeft het hoofd claims nodig? Antwoord voordat je verder leest.",
        options={
            "three": "3, de modules van de beslisser",
            "right": "5",
            "seven": "7, de modules van beide rollen bij elkaar opgeteld",
            "all": "Alle modules van het programma, want met twee rollen moet iemand alles weten",
        },
        reveal="**5.** Basics en limits tellen één keer, oversight komt van de beslisser, en law en risk komen van de manager. In een set staat elke module één keer: in Oefening 1 voegt `modules_for` de modules van alle rollen van iemand samen.",
    )
    guess_modules
    return (guess_modules,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Rolgerichte training.** Eén video voor iedereen behandelt al het personeel hetzelfde, terwijl mensen op verschillende manieren met AI werken. Rolgerichte training geeft elke rol de kennis voor het eigen werk, op het niveau van dat werk. Artikel 4 van de AI Act wijst dezelfde kant op: aanbieders en gebruiksverantwoordelijken nemen maatregelen voor de AI-geletterdheid van het personeel, rekening houdend met de technische kennis, ervaring, opleiding en training en met de context waarin de AI-systemen worden gebruikt, en met de personen of groepen op wie de AI-systemen worden gebruikt. De vierde stap van de Commissie zegt het ook: bouw de training concreet op de analyse van de eerdere stappen.

        **Drie rollen.** De course deelt mensen in naar wat iemand met AI doet. Een developer bouwt of verandert AI-systemen: de data, de training, de tests en het bewaken. Een beslisser (in code `decider`) neemt beslissingen met de output van een AI-systeem, zoals een claimbehandelaar bij een verzekeraar met de score van een model, voordat een claim wordt uitbetaald; een beslisser moet weten waar deze output fout gaat, en wanneer je ervan afwijkt. Een manager beslist welke AI waarvoor wordt ingezet, met welke risico's en onder welke wet. Eén persoon kan meer dan één rol hebben: een hoofd claims beslist over claims en leidt een team. De drie rollen zijn de indeling van de course; een organisatie kan een eigen indeling maken.

        **Long en Magerko.** In 2020 gingen Duri Long en Brian Magerko, van Georgia Tech, 150 documenten door om vast te stellen wat AI-geletterdheid is. Het onderzoek omschrijft AI-geletterdheid als een geheel van competenties waarmee mensen AI-technologie kritisch beoordelen, met AI communiceren en samenwerken, en AI als hulpmiddel gebruiken: online, thuis en op het werk. Het onderzoek deelt 17 competenties in onder vijf vragen: wat AI is, wat het kan, hoe het werkt, hoe het gebruikt moet worden, en hoe mensen AI zien. Daaronder vallen AI herkennen, de sterke en zwakke kanten van AI, de rol van mensen in AI, datageletterdheid en ethiek. Daarnaast geeft het onderzoek 15 ontwerpoverwegingen voor wie lesmateriaal maakt.

        **DigComp 2.2.** Voor alle burgers publiceerde het JRC, het onderzoeksinstituut van de Europese Commissie, op 17 maart 2022 DigComp 2.2: het Digital Competence Framework for Citizens. Het kader geeft een gedeeld begrip van wat digitale competentie is, voor digitale competentie in het algemeen en niet alleen voor AI, en deze versie voegt meer dan 250 nieuwe voorbeelden toe van kennis, vaardigheden en houdingen.

        **Het AILit Framework.** De OESO en de Europese Commissie schreven in mei 2025 een ontwerp van een AI Literacy Framework, vroegen om reacties, van meer dan 2000 mensen uit meer dan 100 landen, en presenteerden het kader op 18 juni 2026. Het kader telt 19 competenties, rond kennis, vaardigheden en houdingen, in vier domeinen: Engage with AI, Create with AI, Manage AI en Shape AI. De niveaus lopen van basis via gemiddeld naar gevorderd. Het kader is geschreven voor het primair en voortgezet onderwijs, dus leent een werkgever de bouwstenen, niet de lessen.

        **Van kader naar programma.** Een kader zegt wat mensen zouden kunnen weten; een programma zegt wie wat leert, en hoe ver. De course bouwt een verzonnen programma voor een verzonnen verzekeraar in drie stappen. Eerst geeft een rolmatrix de modules van elke rol, en krijgt iemand de modules van elke eigen rol. Daarna vraagt elke rol een niveau in elk van de eigen modules, van 1, basis, tot 3, gevorderd, en geeft een vaardigheidsscan het huidige niveau van elke persoon, van 0, geen, tot 3; een module onder het doelniveau heet een tekort. Ten slotte houdt de organisatie bij welke modules klaar zijn, zoals de Commissie voorstelt: een interne registratie van trainingen. De voortgang van iemand is het deel van de geplande modules dat klaar is. De namen van de niveaus komen uit het AILit Framework; de 0 is van de course.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De rolmatrix van het verzonnen programma van de course: een rij voor elk van de zeven modules, met een paar woorden over de inhoud, en een kolom voor elke rol. De stippen in een vakje geven het niveau dat de rol vraagt: één stip voor basis, twee voor gemiddeld, drie voor gevorderd; een streepje betekent dat de rol de module niet nodig heeft. Elke rol heeft basics en limits nodig; alleen de developer heeft data en building nodig, alleen de beslisser oversight, en alleen de manager law en risk. Onderaan de drie kaders waaruit het programma bouwstenen leent.

        **De data in code.** `C.ROLES` is de lijst met de drie rollen: `["developer", "decider", "manager"]`, en `C.MODULES` de lijst met de zeven modules. `C.MATRIX` is de rolmatrix, een dict met een lijst modules voor elke rol, zoals `C.MATRIX["decider"]`, en dat is `["basics", "limits", "oversight"]`. `C.TARGETS` geeft voor elke rol een dict met het doelniveau van elk van de eigen modules, zoals `C.TARGETS["decider"]`, en dat is `{"basics": 1, "limits": 2, "oversight": 3}`. `C.ROLES_OF` geeft de rollen van vijf verzonnen mensen bij een verzekeraar, per functie, zoals `C.ROLES_OF["head of claims"]`, en dat is `["decider", "manager"]`. `C.LEVELS` geeft het huidige niveau van elke persoon in elk van de zeven modules, `C.DONE` de set met afgeronde modules van elke persoon, en `C.PLAN` de set met benodigde modules van elke persoon. De kaders komen uit de bronnen; de modules, niveaus, mensen en registraties zijn verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **rolgerichte training** | rol-ghe-RICH-te TREE-ning | training met voor elke rol de modules en niveaus van het eigen werk, in plaats van één cursus voor iedereen | `C.MATRIX` |
        | **rolmatrix** | ROL-maa-triks | een tabel met de modules van elke rol | `C.MATRIX["decider"]` |
        | **doelniveau** | DOEL-nie-voo | het niveau dat een rol vraagt in een module, hier van 1, basis, tot 3, gevorderd | `C.TARGETS["decider"]["oversight"]` geeft `3` |
        | **tekort** | te-KORT | een module waar het niveau van iemand onder het doelniveau ligt | `"oversight"` |
        | `set(a_list)` | | een set met de items van een lijst, elk één keer | `set(["law", "law"])` geeft `{"law"}` |
        | `a & b`, <code>a &#124; b</code> | | de items in beide sets, en de items in minstens een van de twee | `{"law"} & {"law", "risk"}` geeft `{"law"}` |
        | `round(x)` | | het hele getal het dichtst bij `x` | `round(66.7)` geeft `67` |
        """),
        L.watch_out("Deze les is geen juridisch advies. Artikel 4 en de kaders staan hier samengevat zoals de course deze teksten las op 3 december 2026. De modules, de rolmatrix, de niveaus, de verzekeraar en de mensen zijn verzonnen door de course: de AI Act noemt geen modules en geen niveaus."),
        L.watch_out("Een kader is geen programma. Het AILit Framework is geschreven voor scholen en DigComp voor alle burgers; geen van beide zegt welke rol in een organisatie welke module nodig heeft, op welk niveau. Deze keuze ligt bij de organisatie."),
        L.watch_out("Een afgeronde module is geen bereikt niveau. De claimbehandelaar deed de module limits en zit nog steeds op niveau 1, waar de rol 2 vraagt: `progress` telt wat er gedaan is, en `gaps` wat er nog ontbreekt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo zet je een programma voor AI-geletterdheid per rol op:

        1. Maak een lijst van de rollen in de organisatie naar wat mensen met AI doen: AI bouwen, met de output beslissen, of over het gebruik beslissen.
        2. Kies voor elke rol de modules, met kaders als bouwstenen, zoals het werk van Long en Magerko, DigComp 2.2 en het AILit Framework, en kies het doelniveau van elke module.
        3. Geef iedereen de modules van elke eigen rol, elke module één keer.
        4. Zoek uit waar iedereen staat, en markeer de tekorten: de modules onder het doelniveau.
        5. Houd bij wat er klaar is, volg de voortgang, en kijk opnieuw als een rol, een systeem of de wet verandert.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel toont de rollen van het hoofd claims en de modules van een beslisser. Daarna vergelijkt de cel het niveau van de claimbehandelaar in oversight met het doelniveau van een beslisser, toont de cel wat de analist gedaan heeft naast de grootte van het plan van de analist, en rondt de cel een deel af. Voer de cel uit.
    """)
    return


@app.cell
def example_roles():
    print(C.ROLES_OF["head of claims"])
    print(C.MATRIX["decider"])
    print(C.LEVELS["claims handler"]["oversight"], C.TARGETS["decider"]["oversight"])
    print(sorted(C.DONE["analyst"]), len(C.PLAN["analyst"]))
    print(round(100 * 2 / 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Het hoofd claims heeft twee rollen, `decider` en `manager`, en een beslisser heeft 3 modules nodig: `basics`, `limits` en `oversight`. De claimbehandelaar heeft niveau `2` in oversight, en de beslisser vraagt `3`: één niveau te weinig, dus is oversight een tekort. `sorted(...)` maakt een lijst van een set, van A tot Z: de analist heeft 3 modules gedaan van een plan van `4`. En `round(100 * 2 / 3)` geeft `67`: 2 van de 3 is 67 procent, afgerond. In Oefening 1 geeft `modules_for` de modules van alle rollen van iemand; in Oefening 2 vindt `gaps` de modules onder het doelniveau; in Oefening 3 geeft `progress` het deel van het plan dat iemand gedaan heeft.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_modules_for():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke modules heeft iemand nodig?

        `modules_for(roles, matrix)` geeft de set met benodigde modules voor alle rollen van iemand. `roles` is een lijst met rollen zoals `C.ROLES_OF["head of claims"]`, en `matrix` een rolmatrix zoals `C.MATRIX`, met een lijst modules voor elke rol. `plan` begint als een lege `set()`, en de loop gaat de rollen langs, één `role` per keer. Vervang de `...` door `plan` samen met de modules van `role`, als set gemaakt met `set(...)`.

        De check roept eerst `modules_for(C.ROLES_OF["claims handler"], C.MATRIX)` aan, en dat moet `{"basics", "limits", "oversight"}` geven. Daarna `modules_for(C.ROLES_OF["analyst"], C.MATRIX)`, en dat moet `{"basics", "building", "data", "limits"}` geven. Daarna volgen meer gevallen, onder andere met mensen met twee rollen en met een lege lijst.
        """),
        L.task("Voeg de modules van elke rol toe aan het plan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_modules_for():
    box_modules_for = L.code_box("modules_for", lines=6)
    box_modules_for
    return (box_modules_for,)


@app.cell(hide_code=True)
def check_modules_for(box_modules_for):
    result_modules_for = L.check("modules_for", box_modules_for.value)
    result_modules_for
    return (result_modules_for,)


@app.cell(hide_code=True)
def hints_modules_for():
    L.hints(
        "modules_for",
        [
            "`plan` bevat de modules tot nu toe, en `set(matrix[role])` de modules van één `role`, als set. Welk teken geeft de items in minstens een van twee sets?",
            "Controleer met de hand met `modules_for(C.ROLES_OF[\"head of claims\"], C.MATRIX)`: de beslisser brengt basics, limits en oversight mee, en de manager basics, limits, law en risk. Samen zijn dat vijf modules, met basics en limits één keer.",
            "`        plan = plan ___ set(matrix[role])`",
        ],
        why="`plan | set(matrix[role])` voegt de modules van elke rol toe aan wat `plan` al bevat. De check laat eerst mensen met één rol zien, en daar geeft `set(matrix[role])` alleen hetzelfde; alleen heeft het hoofd claims twee rollen, en `modules_for(C.ROLES_OF[\"head of claims\"], C.MATRIX)` moet vijf modules geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gaps():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Waar komt iemand tekort?

        `gaps(levels, target)` geeft de modules waar iemand onder het niveau van een rol zit, in de volgorde van `target`. `levels` is een dict met het niveau van iemand in elke module, zoals `C.LEVELS["analyst"]`, en `target` een dict met het gevraagde niveau van een rol in elk van de eigen modules, zoals `C.TARGETS["developer"]`. De loop gaat de modules van de rol langs, één `name` per keer, en telkens als de voorwaarde klopt, voegt `short.append(name)` de module toe aan `short`. Vervang de `...` door een voorwaarde: het niveau van de persoon in `name` ligt onder het niveau dat de rol vraagt.

        De check roept eerst `gaps(C.LEVELS["analyst"], C.TARGETS["developer"])` aan, en dat moet `["building"]` geven. Daarna `gaps(C.LEVELS["team lead"], C.TARGETS["manager"])`, en dat moet `["law", "risk"]` geven. Daarna volgen meer gevallen, onder andere met niveaus net onder het doel.
        """),
        L.task("Laat de voorwaarde kloppen voor een module onder het doelniveau."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gaps():
    box_gaps = L.code_box("gaps", lines=7)
    box_gaps
    return (box_gaps,)


@app.cell(hide_code=True)
def check_gaps(box_gaps):
    result_gaps = L.check("gaps", box_gaps.value)
    result_gaps
    return (result_gaps,)


@app.cell(hide_code=True)
def hints_gaps():
    L.hints(
        "gaps",
        [
            "`levels[name]` is het niveau van de persoon in de module `name`, en `target[name]` het niveau dat de rol vraagt. Welk teken zegt dat het ene getal kleiner is dan het andere?",
            "Controleer met de hand met `gaps(C.LEVELS[\"analyst\"], C.TARGETS[\"developer\"])`: de analist heeft 2 voor basics, waar de developer 2 vraagt, 3 voor limits, waar 2 gevraagd is, 3 voor data, waar 3 gevraagd is, en 0 voor building, waar 3 gevraagd is. Alleen building zit eronder, dus verwacht de check `[\"building\"]`.",
            "`        if levels[name] ___ target[name]:`",
        ],
        why="`levels[name] < target[name]` klopt voor elke module onder het doel, welk niveau het ook is. De check laat eerst mensen zien met alleen tekorten bij 0, en daar geeft `levels[name] == 0` hetzelfde; alleen heeft de claimbehandelaar 1 voor limits, waar de beslisser 2 vraagt: `gaps(C.LEVELS[\"claims handler\"], C.TARGETS[\"decider\"])` moet `[\"limits\", \"oversight\"]` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_progress():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe ver is iemand?

        `progress(done, plan)` geeft het deel van het plan dat iemand gedaan heeft, als heel percentage. `done` is de set met afgeronde modules van iemand, zoals `C.DONE["analyst"]`, en `plan` de set met benodigde modules, zoals `C.PLAN["analyst"]`, gemaakt met `modules_for`. Een leeg plan telt als klaar, dus geeft de eerste `if` het getal `100`. Daarna maakt `round(...)` een heel getal van 100 keer het aantal, gedeeld door `len(plan)`. Vervang de `...` door het aantal modules in zowel `done` als `plan`.

        De check roept eerst `progress(C.DONE["analyst"], C.PLAN["analyst"])` aan, en dat moet `75` geven. Daarna `progress(C.DONE["team lead"], C.PLAN["team lead"])`, en dat moet `25` geven. Daarna volgen meer gevallen, onder andere met een module buiten het plan en met een leeg plan.
        """),
        L.task("Tel de afgeronde modules uit het plan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_progress():
    box_progress = L.code_box("progress", lines=5)
    box_progress
    return (box_progress,)


@app.cell(hide_code=True)
def check_progress(box_progress):
    result_progress = L.check("progress", box_progress.value)
    result_progress
    return (result_progress,)


@app.cell(hide_code=True)
def hints_progress():
    L.hints(
        "progress",
        [
            "`done` en `plan` zijn sets, `len(...)` geeft het aantal items in een set, en `round(...)` staat er al. Welk teken geeft de items in beide sets?",
            "Controleer met de hand met `progress(C.DONE[\"analyst\"], C.PLAN[\"analyst\"])`: de analist deed basics, limits en data, en het plan bevat basics, limits, data en building. 3 van de 4 modules staan in allebei, en 100 keer 3, gedeeld door 4, is 75, dus verwacht de check `75`.",
            "`    return round(100 * len(done ___ plan) / len(plan))`",
        ],
        why="`len(done & plan)` telt alleen de afgeronde modules uit het plan. De check laat eerst mensen zien met alleen modules uit het eigen plan, en daar geeft `len(done)` hetzelfde; alleen deed de claimbehandelaar ook law, buiten het plan: `progress(C.DONE[\"claims handler\"], C.PLAN[\"claims handler\"])` moet `67` geven, niet `100`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Een verzonnen verzekeraar voldoet aan artikel 4 met één video van een uur over AI voor al het personeel: de analisten achter het claimmodel, de claimbehandelaars met de score van dat model als basis voor elk besluit, en de managers met de keuze voor het model. Na de video zet iedereen een vinkje bij klaar.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat zou een rolgericht programma anders doen?",
        options={
            "longer": "Iedereen een langere video laten zien met elke module voor elke rol",
            "experts": "Alleen de analisten trainen, want alleen deze groep werkt met het model",
            "right": "Elke rol de modules en niveaus geven voor het eigen werk, zoals de score leren controleren voor wie ermee beslist",
            "exam": "De ene video houden, en er een zwaar examen met certificaat aan toevoegen, voor elke medewerker verplicht bij het eerste gebruik van een AI-systeem",
        },
        correct="right",
        why={
            "right": "Goed: rolgerichte training begint bij het werk. De claimbehandelaar moet weten waar de score fout gaat en wanneer je ervan afwijkt, de analist hoe je het model bouwt en test, en de manager wat de risico's en de wet zijn. Welke van je drie functies vindt wat elke persoon nog mist?",
            "longer": "Een langere video geeft iedereen meer van wat de meesten niet nodig hebben, en controleert nog steeds niets. Wat heeft elke rol nodig?",
            "experts": "De claimbehandelaars beslissen met de score, dus werken de claimbehandelaars ook met het model, en artikel 4 geldt voor iedereen met direct werk aan een AI-systeem. Wat heeft elke rol nodig?",
            "exam": "Volgens de Commissie is een certificaat niet nodig, en een examen over één algemene video mist nog steeds wat elke rol nodig heeft. Wat past bij elke rol?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De plicht tot AI-geletterdheid](/course/open/gov-ai-literacy-duty?lang=nl) vroeg artikel 4 om maatregelen afgestemd op de mensen en de context; hier maakte je daar een programma per rol van. Volgens jouw `modules_for` hebben de vijf mensen van de verzekeraar samen 22 modules nodig, van 3 voor de claimbehandelaar tot 6 voor de data lead, met twee rollen. Volgens jouw `gaps` zijn er 9 tekorten verdeeld over 7 paren van persoon en rol, en mist het hoofd claims als manager alleen law. Volgens jouw `progress` zijn 13 van de 22 geplande modules klaar, en zit de claimbehandelaar op 67, niet op 100, want de module law viel buiten het plan. Hierna volgt op de route van dit domein *Taken, geen banen: automatisering en augmentatie*: hoe AI de taken binnen een baan verandert.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_gaps, result_modules_for, result_progress):
    L.wrap_up(result_modules_for, result_gaps, result_progress, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
