# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-other-countries. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-other-countries", "nl")
    C = L.checks   # regulators, needs_representative en share_done, de sectoren van de course, de bedachte systemen, bedrijven en het bedachte rapport, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_startup():
    quick_startup = L.choice(
        "quick-startup",
        question="Een ontwikkelaar trainde in de grootste trainingsrun met `2 * 10**26` operaties, en heeft een omzet van 300 miljoen dollar per jaar. Is deze ontwikkelaar volgens de vereenvoudigde regel van de course voor SB 53 van Californië een grote frontier-ontwikkelaar?",
        options={
            "yes": "Ja, want de ontwikkelaar trainde een frontier-model",
            "right": "Nee: wel een frontier-ontwikkelaar, maar met een te lage omzet",
            "none": "Nee, want de ontwikkelaar trainde geen frontier-model",
            "revenue": "Ja: onder SB 53 telt elke ontwikkelaar met meer dan 100 miljoen dollar omzet per jaar als groot, welke modellen er ook zijn",
        },
        correct="right",
        why={
            "right": "Goed: meer dan `10**26` operaties maakt er een frontier-ontwikkelaar van, en pas een omzet boven 500 miljoen dollar per jaar maakt de ontwikkelaar groot. Gebruiken andere landen ook zulke drempels?",
            "yes": "De ontwikkelaar trainde een frontier-model, alleen heeft een grote frontier-ontwikkelaar ook een omzet boven 500 miljoen dollar per jaar nodig. Is de omzet zo hoog? Zie [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl).",
            "none": "`2 * 10**26` is meer dan `10**26`, dus trainde de ontwikkelaar wel een frontier-model. Wat heeft een grote frontier-ontwikkelaar nog meer nodig? Zie [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl).",
            "revenue": "SB 53 vraagt om een frontier-model en om een omzet boven 500 miljoen dollar per jaar, allebei. Heeft deze ontwikkelaar allebei? Zie [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl).",
        },
    )
    quick_startup
    return (quick_startup,)


@app.cell(hide_code=True)
def quick_check_override():
    quick_override = L.choice(
        "quick-override",
        question="Wat gaat op 2 december 2026 in de VS boven een staatswet over AI, zoals SB 53 van Californië?",
        options={
            "order": "Executive Order 14365",
            "right": "Nog niets: geen federale wet gaat boven staatswetten over AI",
            "plan": "America's AI Action Plan",
            "take": "De TAKE IT DOWN Act, met één federale regel voor elk gebruik van AI in elke staat",
        },
        correct="right",
        why={
            "right": "Goed: de Senaat haalde een bevriezing van staatswetten over AI uit een wetsvoorstel, en het Congres nam het raamwerk van het Witte Huis niet aan. Hoe maken andere landen de regels voor AI?",
            "order": "Executive Order 14365 vraagt om een federale wet boven staatswetten, terwijl de order zelf boven geen enkele staatswet gaat. Wat gaat er dan boven een staatswet? Zie [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl).",
            "plan": "Een plan zegt wat overheidsdiensten moeten doen, en is geen wet: het plan gaat boven geen enkele staatswet. Wat gaat er dan boven een staatswet? Zie [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl).",
            "take": "De TAKE IT DOWN Act gaat over intieme beelden zonder toestemming, niet over elk gebruik van AI. Wat gaat er dan boven een staatswet? Zie [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl).",
        },
    )
    quick_override
    return (quick_override,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    AI houdt niet op bij de grens: een model uit het ene land wordt in veel andere landen gebruikt, en een bedrijf moet zich houden aan de regels van elk land waar het model wordt aangeboden. In [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl) zag je hoe de VS de regels voor AI maakt. Deze les kijkt naar vijf andere landen, elk met een eigen mix: het VK laat AI over aan de toezichthouders die er al zijn, het wetsvoorstel voor AI van Canada stierf in het parlement, Japan nam een wet aan om AI te bevorderen, Zuid-Korea een brede wet met plichten en boetes, en Singapore biedt een toolkit om AI-systemen te testen. In deze les schrijf je een functie die de Britse toezichthouders van een AI-systeem vindt, een functie die bepaalt of een buitenlands bedrijf een vertegenwoordiger in Korea moet aanwijzen, en een functie die een score uitrekent in een rapport van AI Verify.

    **Een voorbeeld uit het dagelijks leven.** Denk aan vijf scholen, elk met een eigen aanpak voor telefoons. Op de eerste school bestaat geen enkele telefoonregel, en elke docent beslist voor de eigen lessen. De tweede school schreef een regel, alleen werd de stemming uitgesteld, en het voorstel verdween. De derde stuurt een brief die goed gebruik aanmoedigt, zonder straffen. De vierde stelt een strenge regel met nablijven, maar geeft iedereen een periode om te wennen. De vijfde deelt een checklist uit, en met de checklist kan een leerling laten zien dat de telefoon goed gebruikt wordt.
    """)
    return


@app.cell(hide_code=True)
def predict_fine():
    guess_fine = L.guess(
        "fine",
        question="De AI Promotion Act van Japan geldt sinds 1 september 2025 volledig. Wat is de hoogste boete die de wet een bedrijf oplegt bij een overtreding? Antwoord voordat je verder leest.",
        options={
            "right": "De wet kent helemaal geen boetes",
            "yen": "30 miljoen yen",
            "share": "7 procent van de wereldwijde omzet van een bedrijf",
            "license": "De wet neemt na één schriftelijke waarschuwing de vergunning van een bedrijf af om AI in Japan aan te bieden",
        },
        reveal="**De wet kent helemaal geen boetes**: de wet vraagt bedrijven alleen om te streven naar samenwerking met de maatregelen van de overheid, en bevat geen straffen. De overheid kan informatie verzamelen en gevallen onderzoeken waarin AI de rechten van mensen schaadt, en kan begeleiding of advies geven. Japan koos eerst voor een wet om AI te bevorderen; Zuid-Korea stelde juist boetes tot 30 miljoen won. In oefening 2 bepaal je welke bedrijven onder één plicht van de Koreaanse wet vallen.",
    )
    guess_fine
    return (guess_fine,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het Verenigd Koninkrijk.** Het VK heeft geen aparte wet voor AI. In een witboek van 29 maart 2023 legde de regering vijf principes vast: veiligheid, beveiliging en robuustheid; passende transparantie en uitlegbaarheid; rechtvaardigheid; verantwoording en bestuur; en de mogelijkheid om een beslissing aan te vechten en te laten herstellen. Achter de principes staat geen wet: de toezichthouders die al bestaan passen de principes toe, elk in de eigen sector, zoals de ICO bij persoonsgegevens, de FCA bij financiële diensten, de MHRA bij medicijnen en medische hulpmiddelen, Ofcom bij online veiligheid en omroep, en de CMA bij concurrentie en consumenten. Op 14 februari 2025 werd het AI Safety Institute het AI Security Institute, met de aandacht op ernstige risico's voor de veiligheid, zoals cyberaanvallen en fraude, en niet op vooroordelen of vrijheid van meningsuiting. In de King's Speech van 13 mei 2026 zette de regering de geplande wetten uiteen, en een wetsvoorstel voor AI zat er niet bij. De afbeelding laat de vijf landen zien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Canada.** Op 16 juni 2022 diende de Canadese regering Bill C-27 in, met de Artificial Intelligence and Data Act (AIDA) als derde deel: plichten voor bedrijven die AI-systemen met een grote impact bouwen of gebruiken. Een commissie van het Lagerhuis bestudeerde het wetsvoorstel van september 2023 tot het voorjaar van 2024. Op 6 januari 2025 werd het parlement geprorogeerd: de zitting eindigde, en met de zitting verviel elk wetsvoorstel dat nog niet was aangenomen, ook AIDA. In juni 2026 presenteerde Canada een nationale AI-strategie, AI for All, onder Evan Solomon, de minister voor AI en digitale innovatie: plannen en geld, zoals 50 miljoen Canadese dollar voor het Canadian AI Safety Institute, en nieuwe wetten alleen over gekozen onderwerpen, geen brede wet voor AI. Sommige provincies hebben eigen regels, zoals de privacywet van Quebec, Law 25, en twee wetten van Ontario over AI in de publieke sector en bij werving.
        """),
        mo.md(r"""
        **Japan.** Op 28 mei 2025 nam de Diet, het Japanse parlement, de AI Promotion Act aan; sinds 1 september 2025 geldt de wet volledig. Het doel is om onderzoek, ontwikkeling en gebruik van AI te bevorderen. De wet stelde een AI Strategic Headquarters in, onder leiding van de premier en met alle ministers, en de regering keurde op 23 december 2025 een AI Basic Plan goed. Bedrijven hoeven alleen te streven naar samenwerking met de maatregelen van de overheid, en de wet kent geen straffen. De overheid kan informatie verzamelen en gevallen onderzoeken waarin AI de rechten van mensen schaadt, en kan begeleiding of advies geven.
        """),
        mo.md(r"""
        **Zuid-Korea.** De Nationale Assemblee van Zuid-Korea nam de AI Basic Act aan op 26 december 2024; samen met het uitvoeringsbesluit geldt de wet sinds 22 januari 2026. De wet stelt plichten voor high-impact AI: AI met mogelijk grote gevolgen voor het leven, de veiligheid of de grondrechten van mensen, in sectoren zoals de zorg, energie, vervoer, werving en biometrische analyse. Een aanbieder van zulke AI moet de risico's beheren, de uitkomsten kunnen uitleggen, gebruikers beschermen, menselijk toezicht mogelijk maken en een administratie bijhouden. Een bedrijf moet gebruikers vooraf vertellen dat een product generatieve of high-impact AI gebruikt, en uitvoer labelen als de uitvoer moeilijk te onderscheiden is van echt geluid, echte beelden of echte video. Voor een model getraind met `10**26` floating-point-operaties of meer is een plan nodig om de risico's te beheren. Een buitenlands bedrijf zonder adres of kantoor in Korea moet een vertegenwoordiger in Korea aanwijzen bij een omzet van meer dan 1 biljoen won in het vorige jaar, een omzet uit AI-diensten van meer dan 10 miljard won, of gemiddeld meer dan 1 miljoen dagelijkse gebruikers in Korea over de laatste drie maanden van het jaar. De boetes gaan tot 30 miljoen won, ongeveer 21.000 dollar, bijvoorbeeld als een bedrijf gebruikers niets over AI vertelt of geen vertegenwoordiger aanwijst, maar in 2026 stelt de overheid boetes minstens een jaar uit, behalve bij ernstige schade voor de samenleving. Het ministerie van Wetenschap en ICT handhaaft de wet.
        """),
        mo.md(r"""
        **Singapore.** Singapore heeft evenmin een brede wet voor AI. Op 25 mei 2022 lanceerden twee overheidsinstanties, de IMDA en de PDPC, AI Verify: een raamwerk en een toolkit waarmee een bedrijf vrijwillig een AI-systeem kan testen aan 11 principes, zoals transparantie, uitlegbaarheid, veiligheid, rechtvaardigheid en verantwoording. Bij sommige principes doet de toolkit technische tests op het model, en bij elk principe loopt het bedrijf procescontroles langs, onderbouwd met documenten. AI Verify werd op 7 juni 2023 open source, en kreeg op 29 mei 2025 een update voor generatieve AI. Vergeleken met de EU, de VS en China: Zuid-Korea heeft net als de EU één brede wet met plichten en boetes; Japan heeft een brede wet zonder boetes; het VK en Canada hebben, net als de VS op federaal niveau, geen brede wet voor AI en leunen op de wetten en toezichthouders die er al waren.
        """),
        mo.md(r"""
        **De data.** `C.REGULATORS` is een dict met elf sectoren die de course koos, elk met de Britse toezichthouder van de sector, zoals `"banking"` met `"FCA"`. `C.SYSTEMS` bevat acht AI-systemen die de course bedacht, elk met een lijst van de sectoren waar het systeem wordt gebruikt. `C.COMPANIES` bevat acht bedrijven die de course bedacht, elk een dict met `"office"`, `True` als het bedrijf een kantoor in Korea heeft, de `"revenue"` in het vorige jaar en de `"ai_revenue"` uit AI-diensten, allebei in miljarden won, en het gemiddelde aantal dagelijkse `"users"` in Korea; 1 biljoen won is 1.000 miljard won. `C.REPORT` is een rapport van AI Verify dat de course bedacht: per principe van de 11 een lijst met de antwoorden op de procescontroles, elk `"yes"`, `"no"` of `"n/a"`, voor niet van toepassing.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **AI Verify** | ee-ai VER-ri-fai | het raamwerk en de toolkit van Singapore om een AI-systeem te testen aan 11 principes, met technische tests en procescontroles; een bedrijf gebruikt AI Verify vrijwillig | `share_done(answers)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de course deze bronnen op 2 december 2026 las, en de regels voor AI in deze landen veranderen snel: het VK en Canada kunnen alsnog wetten voor AI aannemen, en de details van de Koreaanse wet worden nog uitgewerkt."),
        L.watch_out("De systemen, bedrijven en het rapport in deze les zijn bedacht, en de functies vereenvoudigen: in het VK kunnen meer toezichthouders betrokken zijn dan de tabel van de course laat zien, de Koreaanse drempels hebben details buiten de tabel, en een echt rapport van AI Verify bevat meer dan antwoorden op procescontroles."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je welke regels voor AI in een ander land gelden:

    1. Is er een brede wet voor AI, en geldt de wet op de dag waarop je kijkt?
    2. Zo niet: welke toezichthouders houden al toezicht op de sectoren waar het systeem wordt gebruikt?
    3. Welke plichten legt een wet op, en voor welke systemen: high-impact, generatief, of de grootste modellen?
    4. Geldt de wet voor een buitenlands bedrijf, en moet dat bedrijf iemand in het land aanwijzen?
    5. Kan er een boete volgen, en is er een overgangsperiode?
    6. Welke vrijwillige hulpmiddelen, zoals AI Verify, helpen om te laten zien dat een systeem aan de principes voldoet?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel zoekt twee sectoren op in `C.REGULATORS`, en vraagt met `in` en `not in` of twee toezichthouders in een lijst staan. De cel laat zien of de `local bank` in `C.COMPANIES` een kantoor in Korea heeft, met en zonder `not`, en rekent twee regels uit met `and` en `or`, zonder en met haakjes. Daarna neemt de cel de antwoorden bij robuustheid uit `C.REPORT`, en telt de antwoorden `"yes"` met `count` en alle antwoorden met `len`. Voer de cel uit.
    """)
    return


@app.cell
def example_rules():
    print(C.REGULATORS["insurance"], C.REGULATORS["banking"])
    print("FCA" in ["FCA", "ICO"], "CMA" not in ["FCA", "ICO"])
    office = C.COMPANIES["local bank"]["office"]
    print(office, not office)
    print(False and False or True, False and (False or True))
    answers = C.REPORT["Robustness"]
    print(answers, answers.count("yes"), len(answers))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `"insurance"` en `"banking"` geven allebei `FCA`: één toezichthouder kan over meer dan één sector gaan. `"FCA" in ["FCA", "ICO"]` geeft `True`, en `"CMA" not in ["FCA", "ICO"]` geeft ook `True`: `not in` vraagt of een waarde in een lijst ontbreekt. De `local bank` heeft een kantoor in Korea, dus is `office` `True` en `not office` `False`. `False and False or True` geeft `True`: zonder haakjes rekent Python `and` uit voor `or`, dus leest Python `(False and False) or True`. Met de haakjes geeft `False and (False or True)` `False`. De antwoorden bij robuustheid zijn `['no', 'yes', 'n/a']`: één `"yes"`, tussen drie antwoorden. In oefening 1 geeft `regulators` de Britse toezichthouders van een systeem, elk één keer; in oefening 2 bepaalt `needs_representative` of een bedrijf een vertegenwoordiger in Korea moet aanwijzen; in oefening 3 rekent `share_done` uit welk deel van de geldende procescontroles een systeem haalde.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_regulators():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke toezichthouders?

        `regulators(sectors, table)` geeft een lijst van de Britse toezichthouders van een AI-systeem, elke toezichthouder één keer, in de volgorde waarin de toezichthouders opduiken. `sectors` is een lijst van de sectoren waar het systeem wordt gebruikt, zoals `C.SYSTEMS["loan chatbot"]`, en `table` een dict zoals `C.REGULATORS`, met de toezichthouder van elke sector. Twee sectoren kunnen dezelfde toezichthouder hebben: de FCA houdt toezicht op banken en op verzekeraars. De startcode gaat met een for-loop langs elke `sector` van `sectors` en zoekt de `regulator` op in `table`. Geldt de voorwaarde, dan voegt de startcode `regulator` met `append` toe aan de lijst `found`. Na de for-loop geeft de startcode `found` terug. Vervang de `...` door een voorwaarde die `True` is als `regulator` nog niet in `found` staat.

        De check roept `regulators(C.SYSTEMS["loan chatbot"], C.REGULATORS)` aan, en dat moet `["FCA", "ICO", "CMA"]` geven. Daarna `regulators(C.SYSTEMS["grid forecaster"], C.REGULATORS)`, dat `["Ofgem"]` moet geven. Daarna volgen meer gevallen, onder andere met de `claims checker` en de `pharmacy helper`.
        """),
        L.task("Laat `regulators` elke toezichthouder slechts één keer aan `found` toevoegen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_regulators():
    box_regulators = L.code_box("regulators", lines=8)
    box_regulators
    return (box_regulators,)


@app.cell(hide_code=True)
def check_regulators(box_regulators):
    result_regulators = L.check("regulators", box_regulators.value)
    result_regulators
    return (result_regulators,)


@app.cell(hide_code=True)
def hints_regulators():
    L.hints(
        "regulators",
        [
            "`regulator` is de toezichthouder van de sector waar de for-loop is, en `found` de lijst van de toezichthouders tot nu toe. `in` vraagt of een waarde in een lijst staat, zoals `\"FCA\" in found`. Je wilt `regulator` alleen toevoegen als de toezichthouder in `found` ontbreekt. Hoe draai je de vraag om?",
            "Controleer met de hand met `regulators(C.SYSTEMS[\"claims checker\"], C.REGULATORS)`: de sectoren zijn `\"insurance\"`, `\"personal data\"` en `\"banking\"`, met de toezichthouders `\"FCA\"`, `\"ICO\"` en opnieuw `\"FCA\"`, en de tweede `\"FCA\"` staat al in `found`. De check verwacht dus `[\"FCA\", \"ICO\"]`.",
            "`        if regulator ___ found:`",
        ],
        why="`regulator not in found` is alleen `True` als een toezichthouder voor het eerst opduikt. De check laat eerst gevallen zien waarin geen twee sectoren dezelfde toezichthouder hebben, zodat een voorwaarde die elke toezichthouder toevoegt pas bij de andere gevallen fout gaat, zoals bij de `claims checker`, met de FCA voor verzekeringen en voor banken.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_needs_representative():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een vertegenwoordiger in Korea?

        `needs_representative(company)` geeft `True` als een buitenlands bedrijf onder de AI Basic Act van Zuid-Korea een vertegenwoordiger in Korea moet aanwijzen, volgens een regel die de course vereenvoudigt: het bedrijf heeft geen kantoor in Korea, en haalt een of meer van drie drempels. `company` is een dict zoals in `C.COMPANIES`, met de keys `"office"`, `"revenue"`, `"ai_revenue"` en `"users"`. De startcode rekent de drie drempels uit: `big`, of `company["revenue"]` boven 1.000 miljard won ligt; `ai`, of `company["ai_revenue"]` boven 10 miljard won ligt; en `many`, of `company["users"]` boven 1 miljoen ligt. Zonder haakjes rekent Python `and` uit voor `or`, zoals in het uitgewerkte voorbeeld. Vervang de `...` door een voorwaarde die `True` is als `company` geen kantoor in Korea heeft, en `big`, `ai` of `many` geldt.

        De check roept `needs_representative(C.COMPANIES["photo app"])` aan, en dat moet `True` geven. Daarna `needs_representative(C.COMPANIES["small startup"])`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere met de `local bank` en de `car maker`.
        """),
        L.task("Laat `needs_representative` `True` geven bij een bedrijf zonder kantoor in Korea dat een of meer van de drie drempels haalt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_needs_representative():
    box_needs_representative = L.code_box("needs_representative", lines=6)
    box_needs_representative
    return (box_needs_representative,)


@app.cell(hide_code=True)
def check_needs_representative(box_needs_representative):
    result_needs_representative = L.check("needs_representative", box_needs_representative.value)
    result_needs_representative
    return (result_needs_representative,)


@app.cell(hide_code=True)
def hints_needs_representative():
    L.hints(
        "needs_representative",
        [
            "`company[\"office\"]` is `True` als het bedrijf een kantoor in Korea heeft, en `not` maakt van `True` `False`. `big`, `ai` en `many` zijn de drie drempels, en één drempel is genoeg, dus verbindt `or` de drie. Geen kantoor en een drempel moeten allebei gelden, dus verbindt `and` het kantoor met de drempels. Waar komen de haakjes, zodat Python eerst de drie drempels verbindt?",
            "Controleer met de hand met `needs_representative(C.COMPANIES[\"local bank\"])`: het bedrijf haalt alle drie de drempels, maar heeft een kantoor in Korea, en dus is er geen vertegenwoordiger nodig. De check verwacht dus `False`.",
            "`    return not company[___] and (___ or ___ or ___)`",
        ],
        why="`not company[\"office\"] and (big or ai or many)` vraagt om geen kantoor in Korea en een of meer drempels. De check laat eerst gevallen zien waarin geen enkel bedrijf een kantoor in Korea heeft, zodat een voorwaarde zonder het kantoor pas bij de andere gevallen fout gaat, zoals bij de `local bank`: dit bedrijf haalt alle drie de drempels, maar heeft een kantoor in Korea.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share_done():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een score van AI Verify

        `share_done(answers)` geeft het deel van de geldende procescontroles bij één principe dat een systeem haalde: het aantal antwoorden `"yes"`, gedeeld door het aantal antwoorden dat niet `"n/a"` is. `answers` is een lijst zoals in `C.REPORT`, bijvoorbeeld `C.REPORT["Robustness"]`. De startcode telt met `count` de antwoorden `"yes"` in `done`. Daarna gaat de startcode met een for-loop langs elk `answer` van `answers`, en telt 1 op bij `applicable` als de voorwaarde geldt. Aan het eind geeft de startcode `done / applicable` terug. Vervang de `...` door een voorwaarde die `True` is als `answer` niet `"n/a"` is.

        De check roept `share_done(["yes", "yes", "no", "yes"])` aan, en dat moet `0.75` geven. Daarna `share_done(["yes", "no"])`, dat `0.5` moet geven. Daarna volgen meer gevallen, onder andere met antwoorden `"n/a"` en `C.REPORT["Explainability"]`.
        """),
        L.task("Laat `share_done` in `applicable` elk antwoord tellen dat niet `\"n/a\"` is, en geen ander antwoord."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share_done():
    box_share_done = L.code_box("share_done", lines=8)
    box_share_done
    return (box_share_done,)


@app.cell(hide_code=True)
def check_share_done(box_share_done):
    result_share_done = L.check("share_done", box_share_done.value)
    result_share_done
    return (result_share_done,)


@app.cell(hide_code=True)
def hints_share_done():
    L.hints(
        "share_done",
        [
            "`answer` is één antwoord uit de lijst, `\"yes\"`, `\"no\"` of `\"n/a\"`, en `applicable` telt de antwoorden die gelden: `\"yes\"` en `\"no\"`. `==` vraagt of twee waarden gelijk zijn, en `!=` of twee waarden verschillen. Welke van de twee is `True` bij elk antwoord dat niet `\"n/a\"` is?",
            "Controleer met de hand met `share_done(C.REPORT[\"Explainability\"])`: de antwoorden zijn `\"yes\"`, `\"n/a\"`, `\"no\"` en `\"no\"`, dus één antwoord `\"yes\"` tussen drie antwoorden die gelden. De check verwacht dus `0.333`.",
            "`        if answer ___ \"n/a\":`",
        ],
        why="`answer != \"n/a\"` telt elk antwoord dat geldt, `\"yes\"` of `\"no\"`. De check laat eerst gevallen zien waarin geen enkel antwoord `\"n/a\"` is, zodat een voorwaarde die elk antwoord telt pas bij de andere gevallen fout gaat, zoals bij `C.REPORT[\"Explainability\"]`: met vier antwoorden wordt het deel één op vier in plaats van één op drie.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Waarom stierf het Canadese wetsvoorstel voor AI?

    AIDA, de Artificial Intelligence and Data Act van Canada, was het derde deel van Bill C-27, ingediend op 16 juni 2022. Een commissie van het Lagerhuis bestudeerde het wetsvoorstel tot het voorjaar van 2024. AIDA werd nooit een wet, zonder een stemming tegen en zonder een uitspraak van een rechter.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Waarom werd AIDA nooit een wet?",
        options={
            "court": "Het Hooggerechtshof vernietigde de wet",
            "right": "Op 6 januari 2025 werd het parlement geprorogeerd, en met de zitting verviel elk wetsvoorstel dat nog niet was aangenomen",
            "vote": "Het Lagerhuis stemde de wet weg",
            "eu": "Canada volgt in plaats daarvan de AI Act van de EU, want deze wet geldt al voor Canadese bedrijven die AI in Europa aanbieden en verkopen",
        },
        correct="right",
        why={
            "right": "Goed: een prorogatie beëindigt een zitting van het parlement, en met de zitting vervalt elk wetsvoorstel dat nog niet is aangenomen, ook AIDA. Wat kan Canada doen in plaats van één brede wet voor AI?",
            "court": "Geen rechter vernietigde de wet: het wetsvoorstel verviel voordat het parlement erover kon stemmen. Wat beëindigde de zitting?",
            "vote": "Het Lagerhuis stemde nooit voor het laatst over het wetsvoorstel: de commissie had de behandeling stilgelegd. Wat beëindigde de zitting?",
            "eu": "De AI Act van de EU geldt voor bedrijven die AI in de EU aanbieden, maar Canada nam de AI Act niet over als eigen wet. Wat gebeurde er met het wetsvoorstel?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-recht in de Verenigde Staten](/course/open/law-united-states?lang=nl) zag je hoe de VS de regels voor AI maakt: wetten die er al waren, executive orders en wetten van de staten. Hier kozen vijf andere landen een eigen mix. Je `regulators` vond dat de ICO in het VK toezicht houdt op zes van de acht systemen, omdat zes systemen persoonsgegevens gebruiken, en dat geen enkel systeem onder meer dan drie toezichthouders valt. Volgens je `needs_representative` moeten vier van de acht bedrijven een vertegenwoordiger in Korea aanwijzen. Je `share_done` vond drie principes waarbij alle geldende controles gedaan zijn, en uitlegbaarheid als laagste, met één op drie. In *Project: je AI-toepassing, ingedeeld onder de AI Act* neem je de toepassing van je project door de AI Act.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_needs_representative, result_regulators, result_share_done):
    L.wrap_up(result_regulators, result_needs_representative, result_share_done, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
