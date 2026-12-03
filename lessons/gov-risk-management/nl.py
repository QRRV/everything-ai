# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-risk-management. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-risk-management", "nl")
    C = L.checks   # scores, above en respond, het register van PickCV, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl) en [Tabellen met pandas](/course/open/data-pandas?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_limits():
    quick_limits = L.choice(
        "quick-limits",
        question="Acht bedachte toepassingen van AI hadden elk een score voor de verwachte schade, en grenzen deelden de toepassingen in klassen van risico in. Daarna gingen de grenzen omlaag. Wat gebeurde er?",
        options={
            "nothing": "Niets: elke toepassing hield de eigen klasse",
            "right": "Een paar toepassingen gingen een klasse omhoog, terwijl de toepassingen gelijk bleven",
            "all": "Alle acht kregen een hoog risico",
            "scores": "De scores gingen omlaag, omdat een lagere grens ook de verwachte schade van elke toepassing verlaagt",
        },
        correct="right",
        why={
            "right": "Goed: met lagere grenzen gingen 3 van de 8 toepassingen een klasse omhoog. Waar de grenzen liggen is een keuze, geen feit over de toepassingen. Wie maakt deze keuze binnen één organisatie?",
            "nothing": "De scores bleven gelijk, en de grenzen tussen de klassen verschoven, en een klasse hangt van allebei af. Wat gebeurt er met een toepassing net onder een grens als de grens omlaag gaat? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
            "all": "Lagere grenzen verplaatsen alleen de toepassingen dicht bij een grens; een toepassing met een heel kleine score blijft minimaal, zoals een tegenstander in een spel. Hoeveel gingen er omhoog? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
            "scores": "De verwachte schade komt van de kans en de ernst van elke schade, en de grenzen veranderen niets aan de kans of de ernst. Wat veranderen de grenzen dan wel? Zie [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl).",
        },
    )
    quick_limits
    return (quick_limits,)


@app.cell(hide_code=True)
def quick_check_rows():
    quick_rows = L.choice(
        "quick-rows",
        question="`df` is een tabel met het weer van een week, met de kolommen `day`, `temp` en `rain`. Wat geeft `df[df[\"rain\"] > 0][\"day\"]`?",
        options={
            "mask": "`True` of `False` per dag",
            "right": "De namen van de dagen met regen",
            "count": "Hoeveel dagen regen hadden",
            "table": "De hele tabel, met alleen de kolom `day` erin, omdat een masker elke rij van de tabel houdt",
        },
        correct="right",
        why={
            "right": "Goed: het masker houdt de rijen met regen over, en `[\"day\"]` pakt daarna de namen. Hoe houd je de risico's van een register over met een score boven een grens?",
            "mask": "Zo'n masker geeft `df[\"rain\"] > 0` als losse expressie. Wat gebeurt er als het masker tussen de vierkante haken van `df` staat? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
            "count": "De expressie houdt rijen over en pakt een kolom; er wordt niets geteld. Wat blijft er over na het masker? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
            "table": "Tussen de vierkante haken van `df` houdt een masker alleen de rijen met `True` over. Welke rijen zijn dat? Zie [Tabellen met pandas](/course/open/data-pandas?lang=nl).",
        },
    )
    quick_rows
    return (quick_rows,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een organisatie met een eigen of gekocht AI-systeem neemt ook de risico's van het systeem op zich: een model dat mensen scheef rangschikt, gegevens lekt, of meer vertrouwen krijgt dan het model verdient. In [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl) zag je hoe een wet hele toepassingen van AI naar risico indeelt. Deze les gaat over het werk binnen één organisatie: de risico's van één systeem vinden, elk risico een getal geven, beslissen hoeveel risico aanvaardbaar is, en iets doen aan de rest. Bij systemen met een hoog risico vraagt de AI Act om dit werk in artikel 9. In deze les houd je het risicoregister bij van PickCV, een bedacht systeem dat sollicitaties rangschikt, en schrijf je functies om de risico's een score te geven, de risico's te vinden boven wat het bedrijf accepteert, en per risico te zeggen wat er moet gebeuren.

    **Een voorbeeld uit het dagelijks leven.** Voor een lange fietstocht pomp je de banden op en neem je een reparatieset en een regenjas mee. Een lekke band kan nog steeds gebeuren, alleen kost een lekke band je nu twintig minuten, en niet de hele dag. De rest accepteer je: thuisblijven zou je de hele tocht kosten.
    """)
    return


@app.cell(hide_code=True)
def predict_coverage():
    guess_coverage = L.guess(
        "coverage",
        question="In 2024 vergeleken onderzoekers van MIT 43 kaders voor AI-risico met een lijst van 23 soorten AI-risico. Hoeveel van de 23 soorten noemde één kader gemiddeld? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer een derde",
            "half": "Ongeveer de helft",
            "most": "Ongeveer vier op de vijf",
            "all": "Bijna alle 23, omdat elk kader de risico's van AI wil afdekken",
        },
        reveal="**Ongeveer een derde: 34%.** Zelfs het meest volledige kader noemde 70% van de 23 soorten, en samen noemden de 43 kaders 777 risico's. In december 2025 bevatte de MIT AI Risk Repository meer dan 1600 risico's uit 65 kaders. Geen enkele lijst vindt elk risico van een systeem: het vinden van de risico's is een eigen stap, in het NIST AI RMF de functie MAP. In Oefening 1 geef je de risico's van één register een score.",
    )
    guess_coverage
    return (guess_coverage,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het NIST AI RMF.** Op 26 januari 2023 bracht het Amerikaanse National Institute of Standards and Technology (NIST) het AI Risk Management Framework uit, het AI RMF. Het kader is vrijwillig: geen enkele wet verplicht het, en veel organisaties gebruiken het om het werk aan AI-risico te ordenen. Het kader omschrijft risico als een combinatie van de kans op een gebeurtenis en de ernst van de gevolgen, net als de course, en verdeelt het werk over vier functies, zoals de afbeelding laat zien. GOVERN loopt door de andere drie heen: een cultuur van risicobeheer, beleid, en wie verantwoordelijk is. MAP schetst de context van een systeem, het gebruik en de mensen om het systeem heen, en vindt de risico's. MEASURE beoordeelt en volgt de risico's, met getallen waar het kan. MANAGE beslist per risico wat er gebeurt, en blijft opletten. In juli 2024 voegde NIST een profiel voor generatieve AI toe, NIST AI 600-1, en in december 2026 werkt NIST aan een herziening van het AI RMF zelf, nog zonder datum voor de nieuwe versie.

        **ISO/IEC 23894.** In februari 2023 publiceerden ISO en IEC de norm ISO/IEC 23894, een handleiding voor het beheer van AI-risico. De norm hoort bij ISO 31000, de algemene norm voor risicobeheer, en volgt de opbouw van ISO 31000: principes, een kader met leiderschap en betrokkenheid, en een proces van communicatie, het vastleggen van scope, context en criteria, het beoordelen van risico's (identificeren, analyseren en evalueren), het behandelen, monitoren en herzien, en het vastleggen en rapporteren. Bijlage C legt het proces naast de levenscyclus van een AI-systeem. Andere woorden, grotendeels hetzelfde werk.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Risicobereidheid, behandeling en restrisico.** Nog voor er een score komt, beslist een organisatie hoeveel risico de organisatie wil nemen of houden om de eigen doelen te halen: de risicobereidheid, in de woorden van ISO Guide 73. Het AI RMF laat deze keuze aan de organisatie: het kader schrijft geen risicotolerantie voor, en vraagt onder MAP alleen om de toleranties te bepalen en vast te leggen. Elk risico boven de risicobereidheid krijgt een antwoord, en MANAGE noemt vier opties: beperken, overdragen, vermijden en accepteren. Na de maatregelen blijft het restrisico over, het risico na de behandeling. Het restrisico raakt de mensen met het systeem in handen of onder het oordeel van het systeem, dus vraagt MANAGE om de restrisico's vast te leggen voor de kopers van het systeem en voor de eindgebruikers. En bij een onaanvaardbaar risico zegt het AI RMF dat ontwikkeling en inzet op een veilige manier moeten stoppen, tot het risico beheerst kan worden.

        **De AI Act.** Voor AI-systemen met een hoog risico eist artikel 9 van de AI Act een systeem voor risicobeheer: een doorlopend, herhalend proces, gepland en uitgevoerd over de hele levenscyclus van het systeem. Risico's verdwijnen eerst of worden kleiner door het ontwerp, daarna volgen beperkende en controlerende maatregelen, en de gebruiksverantwoordelijken krijgen informatie en zo nodig training; daarna moet het restrisico van elk gevaar, en van het systeem als geheel, aanvaardbaar zijn.
        """),
        mo.md(r"""
        **Het register van PickCV.** PickCV rangschikt sollicitaties voor een bedrijf, dus is het onder bijlage III van de AI Act een systeem met een hoog risico. Het risicoregister `C.REGISTER` heeft een rij per risico, met de kolommen `"risk"`, `"likelihood"` (kans), `"impact"`, `"likelihood_after"` en `"impact_after"`: de kans en de impact van elk risico op een schaal van 1 tot 5, voor en na de maatregelen. De score van een risico is kans maal impact, van 1 tot 25. Het bedrijf accepteert een score tot en met 6, de risicobereidheid, en stopt het systeem bij een score van 15 of meer, de grens.

        | `"risk"` | wat er mis kan gaan | de maatregel |
        |---|---|---|
        | `bias` | het systeem zet sommige groepen lager, zoals sollicitanten boven de 50 | elk kwartaal per groep testen |
        | `overtrust` | recruiters volgen de rangorde zonder te kijken | recruiters lezen een steekproef van de afgewezen sollicitaties |
        | `injection` | verborgen tekst in een sollicitatie duwt de sollicitatie omhoog | verborgen tekst uit elke sollicitatie halen |
        | `leak` | de persoonsgegevens van sollicitanten lekken uit | de gegevens met encryptie beveiligen, en na zes maanden wissen |
        | `opaque` | sollicitanten horen niet waarom de sollicitatie is afgewezen | een korte reden bij elk besluit |
        | `drift` | de rangorde wordt slechter als vacatures veranderen | elke maand vergelijken met de keuzes van recruiters |
        | `outage` | het systeem ligt plat tijdens een wervingsronde | geen |
        | `language` | het systeem leest sollicitaties in andere talen verkeerd | een recruiter leest deze sollicitaties |
        | `dates` | het systeem leest datums verkeerd, en telt ervaring verkeerd | geen |
        | `vendor` | de leverancier verandert het model zonder bericht | een contract: de leverancier kondigt elke wijziging aan |

        Eén risico staat niet meer in het register. Volgens het eerste plan las PickCV emoties af uit video-interviews, en artikel 5 van de AI Act verbiedt dat op het werk; het bedrijf vermeed het risico door de functie te schrappen. Het contract met de leverancier draagt een deel van het leveranciersrisico over.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **NIST AI RMF** | nist aa-ie er-em-EF | het AI Risk Management Framework van het Amerikaanse National Institute of Standards and Technology, uit 2023: vrijwillig, met vier functies, GOVERN, MAP, MEASURE en MANAGE | |
        | **risicobereidheid** | rie-sie-koo-buh-REID-heid | hoeveel risico een organisatie wil nemen of houden om de eigen doelen te halen, vooraf vastgelegd; in een risicoregister vaak een score waarboven een risico een antwoord nodig heeft | `appetite` |
        | **restrisico** | REST-rie-sie-koo | het risico dat na de maatregelen overblijft; het AI RMF vraagt om het vast te leggen, en de AI Act om het aanvaardbaar te maken | `"likelihood_after"`, `"impact_after"` |
        """),
        L.watch_out("Deze les is geen juridisch advies, en het NIST AI RMF en ISO/IEC 23894 zijn geen wetten: het eerste is vrijwillig, en het tweede is een norm die een organisatie zelf kiest. De course las de teksten zoals de teksten op 3 december 2026 waren. ISO verkoopt de volledige tekst van ISO/IEC 23894, dus volgt de course de inhoudsopgave."),
        L.watch_out("Een kans van 4 is een oordeel, geen meting, en kans maal impact geeft een risicomatrix, met de zwakke punten die Cox (2008) in zulke matrices vond, zoals je zag in [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl). Twee teams kunnen hetzelfde risico verschillend scoren."),
        L.watch_out("De woorden verschillen per tekst. ISO Guide 73 noemt risicobereidheid de hoeveelheid en soort risico om na te streven of te houden, en risicotolerantie de bereidheid om een risico na de behandeling te dragen; het AI RMF spreekt van risicotolerantie. In deze les is de risicobereidheid één score, gelijk voor elk risico."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om de risico's van één AI-systeem te beheren, in de volgorde van het AI RMF:

    1. GOVERN: beslis wie verantwoordelijk is, en leg de risicobereidheid en de grens vast voordat je iets een score geeft.
    2. MAP: beschrijf het systeem, het gebruik en de mensen om het systeem heen, en zet de risico's op een rij, met meer dan één lijst als hulp.
    3. MEASURE: geef elk risico een kans en een impact, en een score.
    4. MANAGE: op of boven de grens stop je tot het risico beheerst is; boven de risicobereidheid beperk je het risico, draag je het over of vermijd je het; op of onder de risicobereidheid accepteer je het.
    5. Geef na de maatregelen opnieuw een score: het restrisico is wat overblijft. Leg het restrisico vast, en vertel het aan de mensen met het systeem in handen.
    6. Begin opnieuw zodra het systeem, het gebruik of de wereld eromheen verandert.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.REGISTER` bevat de tien risico's van PickCV. De cel laat de kolommen `"risk"`, `"likelihood"` en `"impact"` zien, daarna kans maal impact voor elk risico, en de som van deze scores. Voer de cel uit.
    """)
    return


@app.cell
def example_register():
    print(C.REGISTER[["risk", "likelihood", "impact"]])
    before = C.REGISTER["likelihood"] * C.REGISTER["impact"]
    print(before)
    print(before.sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.REGISTER["likelihood"] * C.REGISTER["impact"]` vermenigvuldigt de twee kolommen rij voor rij, zoals `*` twee NumPy-arrays element voor element vermenigvuldigt: bias krijgt `4 * 5`, dus `20`, en de uitkomst is een Series met één score per rij, onder dezelfde rijlabels. Voor de maatregelen liggen drie risico's op of boven de grens van 15: bias op `20`, overtrust op `16` en opaque op `15`. Alleen outage (`4`) en dates (`6`) vallen binnen de risicobereidheid. `.sum()` telt alle tien scores op: `110`. In Oefening 1 geeft `scores` de scores voor elk tweetal kolommen; in Oefening 2 geeft `above` de risico's boven de risicobereidheid na de maatregelen; in Oefening 3 zegt `respond` wat er met een score moet gebeuren.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_scores():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een score voor elk risico

        `scores(register, likelihood, impact)` geeft de score van elk risico van `register`: de kolom met de naam in `likelihood`, maal de kolom met de naam in `impact`, rij voor rij. `register` is een tabel zoals `C.REGISTER`, en `likelihood` en `impact` zijn namen van kolommen, zoals `"likelihood"` en `"impact"` voor de scores voor de maatregelen, of `"likelihood_after"` en `"impact_after"` voor de scores erna. Vervang de `...` door een expressie met een Series als uitkomst, met één score per rij.

        De check roept `scores(C.REGISTER, "likelihood", "impact")` aan, en dat moet `[20, 16, 12, 10, 15, 9, 4, 9, 6, 9]` geven, zoals de check een Series schrijft. Daarna volgen meer gevallen, onder andere met de kolommen na de maatregelen en met `C.SHOP`, een kleiner register van een bedachte chatbot in een webwinkel.
        """),
        L.task("Laat `scores` voor elke rij van `register` de kolom met de naam in `likelihood` maal de kolom met de naam in `impact` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scores():
    box_scores = L.code_box("scores", lines=3)
    box_scores
    return (box_scores,)


@app.cell(hide_code=True)
def check_scores(box_scores):
    result_scores = L.check("scores", box_scores.value)
    result_scores
    return (result_scores,)


@app.cell(hide_code=True)
def hints_scores():
    L.hints(
        "scores",
        [
            "`register[likelihood]` pakt de kolom met de naam in `likelihood`, zonder aanhalingstekens, omdat `likelihood` de naam bevat; `register[impact]` doet hetzelfde voor `impact`. Welk teken vermenigvuldigt twee kolommen rij voor rij?",
            "Controleer met de hand met `C.REGISTER`: bias heeft een kans van 4 en een impact van 5, dus is de score `4 * 5`, oftewel `20`; overtrust heeft 4 en 4, dus `16`. De check verwacht dus `[20, 16, 12, 10, 15, 9, 4, 9, 6, 9]`.",
            "`    return register[___] * register[___]`",
        ],
        why="`register[likelihood] * register[impact]` pakt de twee kolommen met de namen van de check, en vermenigvuldigt de kolommen rij voor rij. De check laat eerst gevallen zien waarin de kolommen `\"likelihood\"` en `\"impact\"` zijn, zodat vaste namen pas bij de andere gevallen fout gaan, zoals bij de kolommen na de maatregelen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_above():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke risico's blijven boven de risicobereidheid?

        `above(register, appetite)` geeft de namen van de risico's van `register` met een score boven `appetite` na de maatregelen: vermenigvuldig de kolom `"likelihood_after"` met de kolom `"impact_after"`, houd de rijen over met een score groter dan `appetite`, en pak de kolom `"risk"` van deze rijen. Een score gelijk aan de risicobereidheid valt erbinnen. Vervang de `...` door een expressie voor alle drie de stappen.

        De check roept `above(C.REGISTER, 6)` aan, en dat moet `["bias", "overtrust"]` geven. Daarna `above(C.SHOP, 6)`, dat `["price"]` moet geven. Daarna volgen meer gevallen, onder andere met een andere risicobereidheid.
        """),
        L.task("Laat `above` de `\"risk\"` geven van de rijen van `register` met een score boven `appetite` na de maatregelen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_above():
    box_above = L.code_box("above", lines=3)
    box_above
    return (box_above,)


@app.cell(hide_code=True)
def check_above(box_above):
    result_above = L.check("above", box_above.value)
    result_above
    return (result_above,)


@app.cell(hide_code=True)
def hints_above():
    L.hints(
        "above",
        [
            "`register[\"likelihood_after\"] * register[\"impact_after\"]` geeft de score van elke rij na de maatregelen, en een vergelijking met `>` en `appetite` maakt er een masker van. `register[...]` met dit masker houdt de rijen met `True` over, en `[\"risk\"]` pakt daarna de namen.",
            "Controleer met de hand met `C.REGISTER`: na de maatregelen heeft bias `2 * 4`, oftewel `8`, en overtrust `3 * 3`, oftewel `9`, allebei boven 6; opaque, language en dates hebben precies 6, en de andere risico's minder. De check verwacht dus `[\"bias\", \"overtrust\"]`.",
            "`    return register[register[___] * register[___] > ___][___]`",
        ],
        why="`register[register[\"likelihood_after\"] * register[\"impact_after\"] > appetite][\"risk\"]` geeft elk risico een score na de maatregelen, houdt de rijen boven `appetite` over, en pakt de namen. De check laat eerst gevallen zien waarin de risicobereidheid 6 is, zodat een vaste `6` pas bij de andere gevallen fout gaat, zoals bij een risicobereidheid van 4.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_respond():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Accepteren, behandelen of stoppen

        `respond(score, appetite, limit)` zegt wat het bedrijf doet met een risico met score `score`: `"stop"` als `score` op `limit` ligt of erboven, omdat het AI RMF zegt te stoppen tot zo'n risico beheerst is; `"treat"` (behandelen) als `score` boven `appetite` ligt; en anders `"accept"`. De tweede `if` en de laatste `return` staan er al. Vervang de `...` door de voorwaarde voor een stop.

        De check roept `respond(20, 6, 15)` aan, en dat moet `"stop"` geven. Daarna `respond(9, 6, 15)`, dat `"treat"` moet geven. Daarna volgen meer gevallen, onder andere met een score van precies `limit` en met andere grenzen.
        """),
        L.task("Laat `respond` `\"stop\"` geven als `score` op `limit` ligt of erboven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_respond():
    box_respond = L.code_box("respond", lines=7)
    box_respond
    return (box_respond,)


@app.cell(hide_code=True)
def check_respond(box_respond):
    result_respond = L.check("respond", box_respond.value)
    result_respond
    return (result_respond,)


@app.cell(hide_code=True)
def hints_respond():
    L.hints(
        "respond",
        [
            "`score` en `limit` zijn getallen, en een vergelijking zoals `>` of `>=` geeft `True` of `False`. Welke van de twee telt ook een `score` gelijk aan `limit` mee?",
            "Controleer met de hand met `respond(9, 6, 15)`: 9 ligt onder de grens van 15, dus stopt de functie niet, en 9 ligt boven de risicobereidheid van 6. De check verwacht dus `\"treat\"`.",
            "`    if score ___ limit:`",
        ],
        why="`score >= limit` geeft `True` voor een score op de grens of erboven, zodat `respond` stopt voordat de functie naar de risicobereidheid kijkt. De check laat eerst gevallen zien waarin de scores ver van de grens liggen, zodat `score > limit` pas bij de andere gevallen fout gaat, zoals bij `respond(15, 6, 15)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_function():
    mo.md(r"""
    ### Oefening 4. Welke functie?

    Na de maatregelen blijven twee risico's van PickCV boven de risicobereidheid. Het team beslist nu voor allebei: het risico verder verkleinen, een deel aan een ander overdragen, het risico vermijden, of het accepteren.
    """)
    return


@app.cell(hide_code=True)
def choice_function_cell():
    choice_function = L.choice(
        "function",
        question="Welke functie van het NIST AI RMF dekt deze beslissing?",
        options={
            "govern": "GOVERN",
            "map": "MAP",
            "measure": "MEASURE",
            "right": "MANAGE",
        },
        correct="right",
        why={
            "right": "Goed: MANAGE vraagt om de antwoorden op de risico's met de hoogste prioriteit te plannen en vast te leggen, met beperken, overdragen, vermijden of accepteren als opties, en om de restrisico's vast te leggen. Welke functie legde de risicobereidheid vast waar deze beslissingen op steunen?",
            "govern": "GOVERN is de cultuur, het beleid en wie verantwoordelijk is, en loopt door de andere drie heen; GOVERN kan de risicobereidheid vastleggen, en de beslissing per risico komt later. Welke functie behandelt de risico's één voor één?",
            "map": "MAP schetst de context van het systeem en vindt de risico's; hier zijn de risico's al gevonden en gescoord. Welke functie komt daarna?",
            "measure": "MEASURE geeft de risico's een getal, net als je `scores`; hier zijn de getallen al bekend. Welke functie beslist wat er met de risico's gebeurt?",
        },
    )
    choice_function
    return (choice_function,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Reguleren naar risico: vooraf of achteraf](/course/open/law-risk-based-regulation?lang=nl) vermenigvuldigde je kans met ernst, en zag je dat de plaats van de grenzen een keuze is; in [Tabellen met pandas](/course/open/data-pandas?lang=nl) pakte je kolommen en hield je rijen over met een masker. Hier maakt een organisatie deze keuze zelf: de risicobereidheid en de grens. Volgens je `scores` brengen de maatregelen de risico's van PickCV van een totaal van 110 naar 56, en komt geen enkel risico onder 4. Volgens je `above` blijven bias en overtrust boven de risicobereidheid van 6. Volgens je `respond` vroegen drie risico's om een stop voor de maatregelen, en geen enkel risico erna. Het NIST AI RMF en ISO/IEC 23894 ordenen dit werk, en de AI Act eist het voor systemen met een hoog risico. In *AI-toppen en rode lijnen* zie je hoe regeringen over AI vergaderen, en welke lijnen wetenschappers voor elke AI verboden willen maken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_function, result_above, result_respond, result_scores):
    L.wrap_up(result_scores, result_above, result_respond, choice_function)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
