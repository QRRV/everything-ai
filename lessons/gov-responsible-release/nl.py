# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-responsible-release. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-responsible-release", "nl")
    C = L.checks   # more_open, released en may_open, de gradient, de stappen van GPT-2, de verzonnen scores, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Leren van incidenten](/course/open/gov-incidents?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_days():
    quick_days = L.choice(
        "quick-days",
        question="Hoeveel dagen heeft een aanbieder onder artikel 73 van de AI Act hoogstens om een ernstig incident te melden dat kritieke infrastructuur verstoort?",
        options={
            "right": "Twee dagen",
            "ten": "10 dagen",
            "fifteen": "15 dagen",
            "year": "365 dagen, want een melding kan wachten op de jaarlijkse controle van het systeem en de documentatie",
        },
        correct="right",
        why={
            "right": "Goed: 2 dagen bij kritieke infrastructuur en bij een wijdverbreide inbreuk, 10 na een overlijden, en 15 voor de rest. Deze regels gelden zodra een systeem op de markt is. Wat kan een ontwikkelaar al eerder beslissen?",
            "ten": "10 dagen is de termijn na een overlijden. Hoeveel is het bij kritieke infrastructuur? Zie [Leren van incidenten](/course/open/gov-incidents?lang=nl).",
            "fifteen": "15 dagen is de langste termijn, voor de soorten zonder haast. Hoort kritieke infrastructuur daarbij? Zie [Leren van incidenten](/course/open/gov-incidents?lang=nl).",
            "year": "Een ernstig incident kan niet wachten op een controle. Hoeveel dagen geeft de AI Act bij kritieke infrastructuur? Zie [Leren van incidenten](/course/open/gov-incidents?lang=nl).",
        },
    )
    quick_days
    return (quick_days,)


@app.cell(hide_code=True)
def quick_check_rise():
    quick_rise = L.choice(
        "quick-rise",
        question="De AI Incident Database telde 233 incidenten over 2024 en 362 over 2025. Wat zeggen deze twee getallen op zichzelf?",
        options={
            "right": "Dat er meer incidenten gemeld zijn, niet of er meer schade was",
            "harm": "Dat AI in 2025 55% meer schade deed",
            "all": "Dat er in 2025 in de hele wereld 362 AI-incidenten waren",
            "safer": "Dat AI veiliger werd, want een database met steeds meer meldingen laat zien dat de problemen een voor een gevonden en opgelost worden",
        },
        correct="right",
        why={
            "right": "Goed: een telling bevat wat iemand opmerkte en meldde, dus kan een stijging wijzen op meer schade, meer aandacht, of allebei. Meldingen komen na de release; deze les gaat over de keuzes vooraf.",
            "harm": "Een telling van meldingen hangt af van wie er kijkt. Meet de telling schade? Zie [Leren van incidenten](/course/open/gov-incidents?lang=nl).",
            "all": "De database bevat wat iemand meldde, vooral uit Engelstalig nieuws. Komt elk incident erin terecht? Zie [Leren van incidenten](/course/open/gov-incidents?lang=nl).",
            "safer": "Meer meldingen betekent niet minder problemen. Wat laat een telling van meldingen zien, en wat niet? Zie [Leren van incidenten](/course/open/gov-incidents?lang=nl).",
        },
    )
    quick_rise
    return (quick_rise,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Leren van incidenten](/course/open/gov-incidents?lang=nl) lieten meldingen zien wat er misging zodra een systeem in gebruik was. Deze les gaat over het moment vooraf: hoeveel van een model je vrijgeeft, en aan wie. In februari 2019 gaf OpenAI een kleine versie van het language model GPT-2 vrij, en hield de grotere versies achter, uit zorg dat iemand de grotere modellen zou misbruiken, zo schreef het bedrijf later in een rapport. In augustus 2025 zette hetzelfde bedrijf de weights van twee nieuwe modellen, gpt-oss, online, voor iedereen om te downloaden, na een test van hoe ver een aanvaller deze modellen kon krijgen. Tussen een model binnen het lab houden en alles online zetten ligt een hele reeks keuzes, en elke keuze ruilt controle tegen de kans voor anderen om het model te onderzoeken, opnieuw te gebruiken en te controleren. Met je kennis van Python vergelijk je plaatsen op deze reeks, volg je de stappen van GPT-2 per maand, en schrijf je een verzonnen regel voor wanneer een lab de weights van een model mag vrijgeven.

    **Een voorbeeld uit het dagelijks leven.** Een kok kan een nieuw gerecht alleen in het restaurant serveren, het kant-en-klaar in een paar winkels verkopen, of het recept in een boek zetten. In het restaurant beslist de kok wie een bord krijgt, en kan de kok het gerecht morgen van de kaart halen. Staat het recept eenmaal in een boek, dan kan iedereen het gerecht koken, aanpassen en doorgeven, en haalt niemand het recept nog terug.
    """)
    return


@app.cell(hide_code=True)
def predict_months():
    guess_months = L.guess(
        "months",
        question="In februari 2019 gaf OpenAI GPT-2 vrij met 124 miljoen parameters, en hield de grootste versie achter, met 1,5 miljard. Hoe lang duurde het voordat ook deze grootste versie uitkwam? Antwoord voordat je verder leest.",
        options={
            "week": "Eén week",
            "right": "Negen maanden",
            "years": "Drie jaar",
            "never": "Nooit, want een model dat één keer achtergehouden is, blijft voorgoed gesloten",
        },
        reveal="**Negen maanden.** OpenAI gaf GPT-2 in 2019 in vier groottes vrij, met steeds meer parameters, verspreid over negen maanden. Tussen de stappen zochten OpenAI en onderzoekers van buiten naar misbruik, en naar manieren om de tekst van het model te herkennen. In Oefening 2 volg je deze vier stappen per maand.",
    )
    guess_months
    return (guess_months,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Staged release.** Een staged release brengt een model stap voor stap uit, zodat je de risico's kunt onderzoeken, en pas daarna de volgende stap zet. GPT-2 kwam in 2019 uit in vier groottes: 124 miljoen parameters in februari, 355 miljoen in mei, 774 miljoen in augustus en 1,5 miljard in november. Tussen de stappen onderzochten vier groepen van buiten de grotere modellen, onder een juridische overeenkomst zonder commercieel doel: Cornell University keek hoe mensen gegenereerde tekst geloven, het Middlebury Institute naar misbruik door extremisten, de University of Oregon naar bias, en de University of Texas at Austin naar het herkennen van de tekst. Bij de laatste stap schreef OpenAI geen sterk bewijs van misbruik te zien. De detector van OpenAI herkende tekst van het grootste model in ongeveer 95% van de gevallen, en volgens OpenAI was deze trefkans niet hoog genoeg om alleen op een detector te vertrouwen. De conclusie in augustus 2019: een staged release samen met het delen van modellen met partners is waarschijnlijk een belangrijk fundament voor verantwoord publiceren.

        **De release gradient.** In februari 2023 beschreef Irene Solaiman, toen bij Hugging Face, het vrijgeven van een model als een gradient van zes niveaus. **Fully closed**: niets verlaat de ontwikkelaar, zoals bij Gopher en Imagen. **Staged**: stap voor stap, zoals bij GPT-2. **Hosted**: mensen gebruiken het model in de eigen app van de ontwikkelaar, zoals bij Midjourney en ChatGPT. **API**: mensen roepen het model aan vanuit eigen code, zoals bij GPT-3. **Downloadable**: mensen krijgen de weights en draaien het model zelf, zoals bij OPT-175B. **Fully open**: de weights, de code en de data, zoals bij BLOOM en GPT-J. Het woord gradient betekent hier een schaal, niet de gradient van training. Hoe opener een systeem, hoe beter anderen het kunnen auditen en onderzoeken, en hoe lastiger het is om de risico's te beheersen. Solaiman wijst ook op een tweede spanning, tussen macht bij een paar spelers en het beperken van risico's: een gesloten model houdt de macht bij de paar labs met genoeg geld om zo'n model te bouwen.

        **Controle langs de gradient.** De gesloten helft van de gradient houdt een handvat: via een API ziet een ontwikkelaar hoe het model gebruikt wordt, kan het aantal verzoeken beperken, een account blokkeren, en het model uitzetten. Ook een licentie kan regels voor het gebruik stellen, zoals de Responsible AI License, alleen zijn zulke licenties volgens Solaiman lastig te handhaven bij een model om te downloaden of een volledig open model. En controle kan wegglippen: bij Stable Diffusion lekten de weights 12 dagen na de hosted release uit. Een volledig open systeem kun je volgens Solaiman niet meer afschermen.

        **Open weights.** Een model met open weights kan iedereen onderzoeken, aanpassen en draaien, ook op een computer zonder internet. Sayash Kapoor, Rishi Bommasani en 23 anderen noemen een model een open foundation model als de weights breed beschikbaar zijn, zoals bij Llama 2 en Stable Diffusion XL, en vragen naar het marginale risico: wat een open model toevoegt aan het risico van wat er al is, zoals een zoekmachine. In juli 2024 adviseerde de NTIA de regering van de Verenigde Staten om de risico's actief te volgen, zonder de beschikbaarheid van open weights te beperken, in drie stappen: bewijs verzamelen, het bewijs beoordelen, en zo nodig ingrijpen. Voordat gpt-oss in augustus 2025 uitkwam, deed OpenAI bewust een fine-tuning van de modellen, zodat de modellen zo goed mogelijk werden in biologie en cybersecurity, zoals een aanvaller zou doen; het resultaat bleef onder o3, een model dat OpenAI zelf onder het niveau High voor biologische risico's en cybersecurity rekende. De model card zegt waarom zo'n test eerst komt: zijn de weights eenmaal vrij, dan kan een vastberaden aanvaller met fine-tuning de weigeringen van het model omzeilen.

        **De AI Act.** Sinds 2 augustus 2025 vraagt artikel 53 van elke aanbieder van een AI-model voor algemene doeleinden technische documentatie voor het AI-bureau, informatie voor aanbieders van systemen met het model erin, een beleid om het auteursrecht na te leven, en een openbare samenvatting van de trainingsdata. Een model onder een vrije en open-source licentie, met openbare weights, architectuur en informatie over het gebruik, hoeft de eerste twee niet. Voor een AI-model voor algemene doeleinden met een systeemrisico geldt deze uitzondering niet. Volgens de richtsnoeren van de Commissie mag de release ook geen manier zijn om geld te verdienen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** De zes niveaus van de release gradient, van boven naar beneden, elk met wat mensen buiten de ontwikkelaar krijgen en een model dat als eerste zo vrijkwam. De pijl links loopt van meer controle voor de ontwikkelaar bovenaan naar meer onderzoek, hergebruik en toezicht door anderen onderaan. Een model kan later verder omlaag op de gradient, zoals GPT-2; een model met weights buiten de deur kan niet meer omhoog.

        **De data in code.** `C.GRADIENT` is de lijst met de zes niveaus, in de volgorde van de afbeelding: `["fully closed", "staged", "hosted", "API", "downloadable", "fully open"]`. `C.GPT2` is de staged release van GPT-2: een lijst met paren, elk met de maand van 2019 en de grootte in miljoenen parameters, `[(2, 124), (5, 355), (8, 774), (11, 1500)]`. `C.EVALS` bevat de namen van drie verzonnen evaluaties, `["bio", "cyber", "autonomy"]`; `C.SCORES` bevat vijf verzonnen modellen, van `"A"` tot `"E"`, elk met een dict met scores van 0 tot 100, zoals `C.SCORES["A"]`, en dat is `{"bio": 20, "cyber": 35, "autonomy": 10}`; en `C.LIMITS` bevat de grenzen van een verzonnen lab, 50 voor elke evaluatie. De gradient en de stappen van GPT-2 komen uit de bronnen; de evaluaties, scores en grenzen zijn verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **staged release** | steedzjd rie-LIES | een model stap voor stap vrijgeven, bijvoorbeeld bij elke stap een grotere versie, zodat je de risico's kunt onderzoeken voor je de volgende stap zet | `C.GPT2` |
        | **release gradient** | rie-LIES GREE-die-ent | de schaal van zes manieren om een model vrij te geven, van fully closed tot fully open (Solaiman, 2023) | `C.GRADIENT` |
        | **open weights** | OO-pen weets | de getrainde parameters van een model, gepubliceerd zodat iedereen de parameters kan downloaden en draaien | `"downloadable"` |
        | **misbruik** | MIS-bruik | schade doordat mensen een AI-systeem bewust voor kwade doelen inzetten, zoals fraude of desinformatie | |
        | `a_list.index(x)` | | de plaats van `x` in `a_list`, geteld vanaf 0 | `C.GRADIENT.index("API")` geeft `3` |
        | `for a, b in pairs:` | | loopt door een lijst met paren, met de twee waarden van elk paar in `a` en `b` | `for when, size in C.GPT2:` |
        | `return` in een loop | | stopt de functie meteen, met deze waarde, midden in de loop | `return False` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De AI Act staat hier samengevat zoals de course de geconsolideerde tekst van 27 juli 2026 las, op 3 december 2026. De evaluaties, de scores, de grenzen en de regel van Oefening 3 zijn verzonnen door de course: een echte beslissing weegt veel meer mee, zoals de voordelen, wat het model toevoegt aan wat er al is, en wat anderen ermee kunnen doen."),
        L.watch_out("Open weights is niet hetzelfde als open source. De weights kunnen openbaar zijn terwijl de training data en de code geheim blijven, en een licentie kan nog voorwaarden stellen. Kijk wat een release echt geeft, niet alleen hoe de release heet."),
        L.watch_out("Een staged release helpt alleen als iemand tussen de stappen kijkt: wie zoekt naar misbruik, wat houdt de volgende stap tegen, en wie beslist. Zonder dat is het alleen een tragere release."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beslis je hoe je een AI-model vrijgeeft:

        1. Schrijf op waarvoor het model te gebruiken is, het goede en het slechte, en wat het toevoegt aan wat er al is.
        2. Kies een niveau op de gradient voor nu, niet voorgoed: fully closed, staged, hosted, API, downloadable of fully open.
        3. Test bij elke stap omlaag eerst het ergste geval: wat kan een vastberaden aanvaller met het model, zonder de beveiliging?
        4. Kijk tussen de stappen: verzamel meldingen van misbruik, laat onderzoekers van buiten meekijken, en leg vooraf vast wat de volgende stap tegenhoudt.
        5. Zet de volgende stap als het bewijs het toelaat, en onthoud dat de stap naar weights om te downloaden niet terug te draaien is.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel telt de niveaus en toont het eerste en het laatste. Daarna zoekt de cel de plaats van `"API"`, gaat de cel door de stappen van GPT-2, en vergelijkt de cel één score met de grens. Voer de cel uit.
    """)
    return


@app.cell
def example_gradient():
    print(len(C.GRADIENT), C.GRADIENT[0], C.GRADIENT[-1])
    print(C.GRADIENT.index("API"), C.GRADIENT.index("fully open"))
    for when, size in C.GPT2:
        print(when, size)
    print(C.SCORES["B"]["cyber"], C.LIMITS["cyber"], C.SCORES["B"]["cyber"] >= C.LIMITS["cyber"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        De gradient heeft 6 niveaus, van `fully closed` tot `fully open`. `C.GRADIENT.index("API")` geeft `3`: geteld vanaf 0 is `"API"` het vierde niveau; `"fully open"` heeft plaats `5`. De loop `for when, size in C.GPT2:` neemt de paren een voor een, met de maand in `when` en de grootte in `size`: 124 miljoen parameters in maand 2, 355 in maand 5, 774 in maand 8 en 1500 in maand 11. Model `"B"` scoort 62 voor cyber, en de grens is 50, dus `62 >= 50` geeft `True`: de score is te hoog. In Oefening 1 vergelijkt `more_open` de plaatsen van twee niveaus; in Oefening 2 geeft `released` het grootste model dat in een bepaalde maand uit is; in Oefening 3 zegt `may_open` of elke score van een model onder de grens blijft.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_more_open():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welk niveau is opener?

        `more_open(a, b, gradient)` geeft `True` als niveau `a` verder op de gradient ligt dan niveau `b`, richting fully open, en anders `False`. `a` en `b` zijn niveaus, zoals `"API"`, en `gradient` is een lijst met niveaus zoals `C.GRADIENT`, van gesloten naar open. Vervang de `...` door een vergelijking: de plaats van `a` in `gradient` is groter dan de plaats van `b`.

        De check roept eerst `more_open("API", "hosted", C.GRADIENT)` aan, en dat moet `True` geven. Daarna `more_open("staged", "fully open", C.GRADIENT)`, en dat moet `False` geven. Daarna volgen meer gevallen, onder andere met een niveau tegenover zichzelf en met een kortere gradient van drie niveaus.
        """),
        L.task("Laat de functie de plaatsen van de twee niveaus vergelijken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_more_open():
    box_more_open = L.code_box("more_open", lines=3)
    box_more_open
    return (box_more_open,)


@app.cell(hide_code=True)
def check_more_open(box_more_open):
    result_more_open = L.check("more_open", box_more_open.value)
    result_more_open
    return (result_more_open,)


@app.cell(hide_code=True)
def hints_more_open():
    L.hints(
        "more_open",
        [
            "`gradient.index(a)` geeft de plaats van `a` in de lijst, geteld vanaf 0, en `gradient.index(b)` de plaats van `b`. Een grotere plaats betekent verder richting fully open. Welk teken zegt dat het ene getal groter is dan het andere?",
            "Controleer met de hand met `more_open(\"API\", \"hosted\", C.GRADIENT)`: `\"API\"` heeft plaats 3 en `\"hosted\"` plaats 2, en 3 is groter dan 2. De check verwacht dus `True`.",
            "`    return gradient.index(a) ___ gradient.index(b)`",
        ],
        why="`gradient.index(a) > gradient.index(b)` klopt als `a` later in de lijst staat dan `b`, in elke lijst met niveaus. De check laat eerst twee verschillende niveaus zien, en daar geeft `>=` hetzelfde; alleen is een niveau niet opener dan zichzelf, en `more_open(\"hosted\", \"hosted\", C.GRADIENT)` moet `False` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_released():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De stappen van GPT-2

        `released(stages, month)` geeft de grootte van het grootste model dat in een bepaalde maand uit is: 0 als er nog geen stap is uitgekomen. `stages` is een lijst met paren zoals `C.GPT2`, elk met een maand en een grootte, van de eerste stap tot de laatste, en `month` is een maand van het jaar, van 1 tot 12. De loop gaat door de stappen, met de maand in `when` en de grootte in `size`, en `largest` wordt de grootte van deze stap, telkens als de voorwaarde klopt. Vervang de `...` door een voorwaarde: de stap kwam uit in `month` of eerder.

        De check roept eerst `released(C.GPT2, 6)` aan, en dat moet `355` geven. Daarna `released(C.GPT2, 1)`, en dat moet `0` geven. Daarna volgen meer gevallen, onder andere met de maand van een stap zelf en met een andere verzonnen staged release.
        """),
        L.task("Laat de voorwaarde kloppen voor een stap uit deze maand of eerder."),
    ])
    return


@app.cell(hide_code=True)
def exercise_released():
    box_released = L.code_box("released", lines=7)
    box_released
    return (box_released,)


@app.cell(hide_code=True)
def check_released(box_released):
    result_released = L.check("released", box_released.value)
    result_released
    return (result_released,)


@app.cell(hide_code=True)
def hints_released():
    L.hints(
        "released",
        [
            "In de loop is `when` de maand van een stap en `month` de gevraagde maand. Een stap telt mee als de stap in deze maand uitkwam of eerder. Welk teken zegt dat het ene getal kleiner is dan het andere, of gelijk?",
            "Controleer met de hand met `released(C.GPT2, 6)`: de stappen van maand 2 en maand 5 waren in maand 6 al uit, de stappen van maand 8 en 11 nog niet. De laatste stap om mee te tellen is de stap van maand 5, dus verwacht de check `355`.",
            "`        if when ___ month:`",
        ],
        why="`when <= month` klopt voor elke stap tot en met deze maand, de maand zelf meegeteld. De check laat eerst maanden tussen twee stappen zien, en daar geeft `<` hetzelfde; alleen is een stap in de eigen maand al uit: `released(C.GPT2, 11)` moet `1500` geven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_may_open():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Mogen de weights naar buiten?

        Een verzonnen lab heeft een regel: het lab geeft de weights van een model alleen vrij als elke score op een evaluatie onder de grens blijft. `may_open(scores, limits)` geeft `True` als het model erdoor komt, en `False` zodra één score op de grens ligt of erboven. `scores` is een dict met scores zoals `C.SCORES["A"]`, en `limits` een dict met grenzen zoals `C.LIMITS`. De loop gaat door de namen van de grenzen; als de voorwaarde klopt, stopt `return False` de functie meteen. Vervang de `...` door een voorwaarde: de score van `name` ligt op de grens of erboven.

        De check roept eerst `may_open(C.SCORES["A"], C.LIMITS)` aan, en dat moet `True` geven. Daarna `may_open(C.SCORES["B"], C.LIMITS)`, en dat moet `False` geven. Daarna volgen meer gevallen, onder andere met een score precies op de grens en met andere grenzen.
        """),
        L.task("Laat de voorwaarde kloppen voor een score op de grens of erboven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_may_open():
    box_may_open = L.code_box("may_open", lines=6)
    box_may_open
    return (box_may_open,)


@app.cell(hide_code=True)
def check_may_open(box_may_open):
    result_may_open = L.check("may_open", box_may_open.value)
    result_may_open
    return (result_may_open,)


@app.cell(hide_code=True)
def hints_may_open():
    L.hints(
        "may_open",
        [
            "`scores[name]` is de score van het model op één evaluatie, en `limits[name]` de grens. Welk teken zegt dat het ene getal groter is dan het andere, of gelijk?",
            "Controleer met de hand met `may_open(C.SCORES[\"B\"], C.LIMITS)`: model B scoort 30 voor bio, onder 50, maar 62 voor cyber, boven 50. De functie hoort dus te stoppen bij `return False`.",
            "`        if scores[name] ___ limits[name]:`",
        ],
        why="`scores[name] >= limits[name]` vergelijkt elke score met de eigen grens, welke grenzen het ook zijn. De check laat eerst `C.LIMITS` zien, met 50 voor elke evaluatie, en daar geeft `scores[name] >= 50` hetzelfde; alleen hoort model C, met 40 voor bio, er bij andere grenzen niet door te komen, zoals bij een grens van 30 voor bio.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een zaak uit de praktijk

    Op 5 augustus 2025 gaf OpenAI de weights van gpt-oss-120b en gpt-oss-20b vrij, onder de licentie `Apache 2.0`. Voor de release deed OpenAI bewust een fine-tuning van de modellen, zodat de modellen zo goed mogelijk werden in biologie en cybersecurity, zoals een aanvaller zou doen, en mat hoe ver de modellen kwamen.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Waarom telt zo'n test zwaarder bij een release van open weights dan bij een release via een API?",
        options={
            "faster": "Open weights maken een model sneller, en zo kan het model meer schade doen in minder tijd",
            "right": "Zijn de weights eenmaal buiten, dan kan iedereen met fine-tuning de beveiliging weghalen, en het lab haalt de weights niet terug",
            "law": "De AI Act verbiedt open weights voor elk model, tenzij het lab deze test doet",
            "same": "De test telt even zwaar, want een lab kan een gedownload model op afstand uitzetten, op dezelfde manier als een model achter een API",
        },
        correct="right",
        why={
            "right": "Goed: volgens de model card kan een vastberaden aanvaller na de release met fine-tuning de weigeringen van het model omzeilen. Achter een API houdt het lab een handvat: het lab kan een account blokkeren of het model uitzetten. In welke van je drie functies gebeurt de stap naar open weights?",
            "faster": "Open weights veranderen de snelheid van een model niet. Wat verandert er voor het lab zodra iedereen de weights kan downloaden?",
            "law": "De AI Act verbiedt open weights niet; voor sommige open modellen vervallen zelfs twee plichten. Wat verandert er voor het lab zodra iedereen de weights kan downloaden?",
            "same": "Een gedownload model draait op de computer van wie het model heeft. Kan het lab het dan nog uitzetten?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Leren van incidenten](/course/open/gov-incidents?lang=nl) kwamen de meldingen na de release, en de kring uit deze les maakte er veranderingen van; hier komt de keuze voor de release, en elke stap omlaag op de gradient geeft een deel van deze kring weg: achter een API kan een lab een model na een incident nog uitzetten, maar zodra de weights buiten zijn niet meer. Volgens je `more_open` hebben 15 van de 36 paren niveaus een opener eerste niveau, en is geen niveau opener dan zichzelf. Volgens je `released` was er in januari 2019 nog niets van GPT-2 uit, vanaf februari 124 miljoen parameters, en vanaf november alle 1,5 miljard, negen maanden na de eerste stap. Volgens je `may_open` blijven alleen de modellen A en C onder elke grens van het verzonnen lab; D, met 50 voor cyber, wacht ook. Hierna volgt op de route van dit domein *De plicht tot AI-geletterdheid*: wat de AI Act vraagt van wie AI-systemen bouwt en gebruikt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_may_open, result_more_open, result_released):
    L.wrap_up(result_more_open, result_released, result_may_open, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
