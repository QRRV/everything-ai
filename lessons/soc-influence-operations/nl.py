# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-influence-operations. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-influence-operations", "nl")
    C = L.checks   # span, accounts en coordinated, de verzonnen posts van een verkiezingsdag, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Deepfakes, verkiezingen en het liar's dividend](/course/open/soc-deepfakes?lang=nl) en [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_deepfakes():
    quick_deepfakes = L.choice(
        "quick-deepfakes",
        question="Een politicus wordt betrapt op een echte opname en noemt de opname een deepfake. Sommige kiezers geloven de ontkenning. Hoe noemden Bobby Chesney en Danielle Citron de winst van de politicus hier?",
        options={
            "label": "Een ontbrekend label",
            "right": "Het liar's dividend: nep bestaat, en zo kun je een echte opname nep noemen",
            "prior": "Het aandeel nep",
            "fine": "Een boete van de AI Act: een echte opname nep noemen valt onder de regels voor deepfakes, en de boete gaat naar de misleide kiezers",
        },
        correct="right",
        why={
            "right": "Goed: zodra mensen weten dat nep bestaat, kost een ontkenning weinig en kan de ontkenning toch overtuigen. Wat wint een leugenaar als veel nepstemmen een boodschap ook nog kunnen overschreeuwen?",
            "label": "Een label hoort bij een deepfake; hier is de opname echt, en noemt de politicus de opname nep. Hoe heet de winst van zo'n ontkenning? Zie [Deepfakes, verkiezingen en het liar's dividend](/course/open/soc-deepfakes?lang=nl).",
            "prior": "Het aandeel nep is de prior van de regel van Bayes voor een opname; hoe meer nep er rondgaat, hoe groter de winst van een ontkenning. Hoe heet deze winst? Zie [Deepfakes, verkiezingen en het liar's dividend](/course/open/soc-deepfakes?lang=nl).",
            "fine": "De AI Act vraagt makers van deepfakes om een label, en zegt niets over ontkenningen. Hoe noemden Chesney en Citron de winst van een ontkenning? Zie [Deepfakes, verkiezingen en het liar's dividend](/course/open/soc-deepfakes?lang=nl).",
        },
    )
    quick_deepfakes
    return (quick_deepfakes,)


@app.cell(hide_code=True)
def quick_check_groupby():
    quick_groupby = L.choice(
        "quick-groupby",
        question="`df` is een tabel met dagen, met de kolommen `sky` en `temp`. Wat geeft `df.groupby(\"sky\")[\"temp\"].max()`?",
        options={
            "one": "Eén getal: de hoogste temperatuur van alle dagen",
            "rows": "De rijen van de warmste dag",
            "right": "Voor elke soort lucht de hoogste temperatuur",
            "count": "Voor elke soort lucht het aantal dagen, want `max` telt de waarden van elke groep en houdt het grootste aantal over",
        },
        correct="right",
        why={
            "right": "Goed: `groupby` verdeelt de dagen per soort lucht, `[\"temp\"]` neemt de temperaturen, en `.max()` geeft één getal per groep. Wat zegt één getal per groep over posts, gegroepeerd per tekst?",
            "one": "Zonder `groupby` geeft `df[\"temp\"].max()` één getal; `groupby(\"sky\")` verdeelt de dagen eerst in groepen. Hoeveel getallen krijg je dan? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "rows": "`.max()` na een kolom geeft een getal, geen rijen, en na `groupby` één getal per groep. Welk getal, voor welke groepen? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "count": "Waarden per groep tellen doet `.count()`; `.max()` neemt de grootste waarde van elke groep. Wat geeft dat per soort lucht? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
        },
    )
    quick_groupby
    return (quick_groupby,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Deepfakes, verkiezingen en het liar's dividend](/course/open/soc-deepfakes?lang=nl) werd de eerste ronde van een verkiezing in Roemenië ongeldig verklaard, na rapporten over een campagne met duizenden accounts op sociale media. Een paar mensen met veel accounts kunnen een standpunt populair laten lijken, en mensen zien wat veel anderen lijken te denken als een teken van wat waar is. In deze les zie je hoe campagnes zulke steun nabootsen, hoe de mensen achter een campagne in Zuid-Korea werden gevonden, en of boodschappen op maat van elke kleine groep beter overtuigen. Daarna gebruik je [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) op verzonnen posts van een verkiezingsdag, om de teksten te vinden waarvan veel accounts op hetzelfde moment een post plaatsten.

    **Een voorbeeld uit het dagelijks leven.** Een nieuw restaurant krijgt binnen een week tweehonderd lovende recensies, veel met dezelfde zinnen en allemaal geschreven op dezelfde twee avonden. Tweehonderd tevreden gasten kunnen dat schrijven, alleen doen het moment en de gedeelde zinnen je afvragen wie de recensies schreef.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_bots = L.guess(
        "bots",
        question="Onderzoekers bestudeerden 702 accounts waarmee de inlichtingendienst van Zuid-Korea een geheime campagne voerde tijdens de verkiezing van 2012. Hoeveel daarvan zou een gangbare test als sterk geautomatiseerd hebben aangemerkt, als bots? Antwoord voordat je verder leest.",
        options={
            "n600": "Ongeveer 600: zo'n campagne draait op bots",
            "n350": "Ongeveer 350, de helft",
            "right": "Ongeveer 94",
            "n10": "Ongeveer 10",
        },
        reveal="**Ongeveer 94.** Franziska Keller en anderen schrijven dat van de 702 accounts van de dienst slechts 94 als sterk geautomatiseerd zouden worden aangemerkt. De meeste accounts werden bediend door mensen: medewerkers in de rol van gewone burgers. Zo'n campagne glipt grotendeels langs een test die account voor account naar bots zoekt.",
    )
    guess_bots
    return (guess_bots,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Veel stemmen uit een paar handen.** Een **beïnvloedingsoperatie** is een gecoördineerde poging, vaak van een staat, om de publieke opinie te sturen met verborgen of misleidende middelen, zoals nepaccounts, bots en geplante verhalen. Zo'n operatie werkt omdat mensen een standpunt beoordelen op hoeveel anderen het standpunt lijken te delen. Een campagne die eruitziet als honderd burgers overtuigt meer dan een campagne die eruitziet als één kantoor.

        **Nepbeweging van onderop.** **Astroturfing** bootst een beweging van onderop na: het laat lijken alsof veel gewone mensen iets steunen, terwijl er één organisatie achter zit. Het woord komt van AstroTurf, een merk kunstgras. Tijdens de presidentsverkiezing van 2012 in Zuid-Korea voerde de nationale inlichtingendienst (NIS) zo'n campagne op Twitter, met accounts in de rol van gewone burgers. Franziska Keller, David Schoch, Sebastian Stier en JungHwan Yang bestudeerden de campagne in 2020. De onderzoekers keken niet naar elk account apart, maar naar de sporen van coördinatie tussen de accounts. Eén spoor was dezelfde tweet van twee accounts binnen korte tijd; in de studie was dat binnen één minuut. En netwerken van mensen bleken sterker gecoördineerd te posten dan bots.

        **Bots.** Een bot is een account dat een programma bestuurt. In 2017 schatten Onur Varol en anderen dat tussen 9 en 15 procent van de actieve accounts op Twitter bots waren. Veel bots zijn onschuldig, zoals accounts die het weer posten. Alleen mist een bottest die één account tegelijk bekijkt wat Keller en anderen vonden: mensen bedienden de meeste accounts van de NIS, en mensen coördineerden onderling.

        **Coordinated inauthentic behavior.** Meta, het bedrijf achter Facebook en Instagram, verwijdert netwerken van nepaccounts onder de naam **coordinated inauthentic behavior**, gecoördineerd onecht gedrag. Daarbij werken groepen accounts en pagina's samen om mensen te misleiden over wie er achter de accounts zit en wat de accounts doen. In het dreigingsrapport van februari 2025 omschrijft Meta het als gecoördineerde pogingen om het publieke debat te manipuleren voor een strategisch doel, waarbij nepaccounts centraal staan. Meta kijkt naar gedrag, niet naar inhoud. In het laatste kwartaal van 2024 haalde Meta drie zulke netwerken neer, in Benin, Ghana en China; bij het netwerk in Ghana ging het om 42 accounts op Facebook, één pagina en 33 accounts op Instagram.

        **Goedkoper met AI.** Generatieve AI maakt de vele stemmen goedkoper. In juni 2025 beschreef OpenAI een operatie van waarschijnlijk Chinese herkomst. De operatie schreef met de modellen van OpenAI honderden korte reacties in het Engels en het Chinees, om de indruk te wekken dat veel mensen meepraatten. Een model kan bovendien elke post in andere woorden schrijven, zodat geen twee posts gelijk zijn.

        **Microtargeting.** **Microtargeting** toont kleine groepen mensen politieke boodschappen op maat, gekozen met data over eigenschappen en gedrag van de mensen in de groep. In 2018 schreef Facebook dat de gegevens van tot 87 miljoen mensen, vooral in de VS, mogelijk onrechtmatig bij Cambridge Analytica waren beland, een bedrijf voor politieke campagnes. Overtuigt het beter? In een studie van Ben Tappin en anderen met meer dan 23.000 deelnemers was een advertentie op maat van één eigenschap van het publiek, zoals partij, volgens MIT News tot 70 procent effectiever in het winnen van steun voor beleid dan de ene advertentie met het beste effect op iedereen; meer eigenschappen erbij voegden niets toe. Kobi Hackenburg en Helen Margetts lieten in 2024 een large language model boodschappen schrijven: de boodschappen overtuigden in het algemeen, maar boodschappen op maat van kleine groepen overtuigden over het geheel niet aantoonbaar meer dan boodschappen voor iedereen. In de Europese Unie geldt sinds 10 oktober 2025 Verordening (EU) 2024/900 over politieke advertenties: bijzondere persoonsgegevens, zoals gegevens over politieke opvattingen, mogen niet dienen voor profilering, en andere persoonsgegevens alleen als mensen uitdrukkelijk en apart toestemming gaven voor politieke advertenties.

        **Coördinatie herkennen.** Mensen met dezelfde mening posten vaak hetzelfde, maar zelden met dezelfde woorden in dezelfde minuut. Een eenvoudige test kijkt per tekst naar twee getallen: de **tijdspanne**, de minuten van de eerste tot de laatste post, en hoeveel verschillende accounts de tekst plaatsten. Plaatsen veel accounts een tekst binnen een paar minuten, dan lijkt de tekst gecoördineerd. De course gebruikt een venster van 5 minuten en minstens 3 accounts.

        **Wat het betekent.** Veel accounts alleen bewijzen niets: een tekst over de stembussen kan van zes mensen komen, verspreid over een hele dag. Een korte tijdspanne alleen bewijst ook niets: twee mensen kunnen in dezelfde minuut dezelfde woorden schrijven. Pas de twee samen zijn een teken, en ook dan een reden om beter te kijken, geen bewijs. En wie achter een operatie zit, past de aanpak aan: posts verspreiden over de dag, of een model de woorden laten variëren.

        **Van onderzoek naar code.** De course maakt hier drie functies van. `span` geeft voor elke tekst in een tabel met posts de minuten van de eerste tot de laatste post. `accounts` geeft voor elke tekst het aantal verschillende accounts dat de tekst plaatste. En `coordinated` geeft de teksten met een tijdspanne van hoogstens een venster en minstens een minimum aantal accounts.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Eén verzonnen verkiezingsdag, van 8 uur 's ochtends tot 8 uur 's avonds, met een rij voor elke tekst en een stip voor elke post. Gewone mensen posten verspreid over de dag een tekst. Twee teksten komen binnen één minuut van 6 en 5 accounts: de kaders omlijnen beide groepen. Ook twee mensen posten de tekst over het weer in dezelfde minuut; twee accounts kunnen toeval zijn, en daar staat geen kader.

        **De gegevens in code.** `C.POSTS` is een tabel met 29 verzonnen posts, met de kolommen `account`, `text` en `minute`: wie postte, wat, en hoeveel minuten na 8 uur 's ochtends. De 16 accounts heten `a01` tot en met `a16`, in de volgorde van de eerste post van elk account. `C.EVENING` bevat nog 6 posts van de avond, in de volgorde van binnenkomst. `C.SPANS` en `C.COUNTS` zijn dicts met de tijdspanne en het aantal accounts van elke tekst van `C.POSTS`, en `C.WINDOW` en `C.LEAST` zijn `5` en `3`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **beïnvloedingsoperatie** | bə-IN-vloe-dings-oo-pə-raa-sie | een gecoördineerde poging, vaak van een staat, om de publieke opinie te sturen met verborgen of misleidende middelen | |
        | **astroturfing** | AS-troo-tur-fing | een beweging van onderop nabootsen: veel schijnbare burgers, één organisatie erachter | |
        | **coordinated inauthentic behavior** | koo-OR-di-nee-tid in-o-THEN-tik bi-HEE-vjer | de naam van Meta voor netwerken van accounts die samen mensen misleiden over wie er achter de accounts zit | `coordinated(spans, counts, window, least)` |
        | **tijdspanne** | TEIT-span-nə | de minuten van de eerste tot de laatste post van een tekst | `span(posts)` |
        | **nunique** | EN-joe-niek | per groep, hoeveel verschillende waarden een kolom heeft | `.nunique()` |
        """),
        L.watch_out("De posts in `C.POSTS` en `C.EVENING` zijn verzonnen door de course, net als het venster van 5 minuten en de 3 accounts; het venster van één minuut komt van Keller en anderen."),
        L.watch_out("Dezelfde woorden op hetzelfde moment kunnen toeval zijn, of een echte beweging waarvan de leden een leus overnemen. Een aanwijzing is een reden om beter te kijken, geen bewijs."),
        L.watch_out("Laat een netwerk een model elke post in andere woorden schrijven, dan glipt het netwerk langs een test op dezelfde tekst. Onderzoekers kijken dan naar andere sporen, zoals gedeelde links of accounts van dezelfde dag."),
        L.watch_out("Het onderzoek naar microtargeting mat het effect van losse boodschappen in experimenten; in een echte campagne, met veel boodschappen en tegenstanders, kan het effect anders zijn."),
        L.watch_out("De EU-regels staan hier in de stand van 4 december 2026; deze les is geen juridisch advies."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om een golf van posts met dezelfde boodschap te beoordelen, zoals lof voor een kandidaat vlak voor een stemming:

        1. Tel wie er post, niet alleen wat: hoeveel verschillende accounts posten dezelfde woorden?
        2. Kijk wanneer: posts binnen een minuut of twee van elkaar zijn een teken van coördinatie.
        3. Bekijk de accounts: gemaakt op dezelfde dag, posten over één onderwerp, op dezelfde uren.
        4. Bedenk dat een populair standpunt zich ook snel verspreidt: een aanwijzing is een reden om beter te kijken, geen bewijs.
        5. Vraag je af wie er wint als het standpunt populair lijkt, voordat je de posts deelt of als publieke opinie opvat.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de gegevens van de les? De cel toont de eerste zes rijen van `C.POSTS`; daarna het aantal posts en het aantal verschillende accounts; daarna de minuut van de eerste post van elke tekst; en ten slotte `C.WINDOW` en `C.LEAST`. `.nunique()` telt de verschillende waarden van een kolom, elke waarde één keer. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.POSTS.head(6))
    print(len(C.POSTS), C.POSTS["account"].nunique())
    print(C.POSTS.groupby("text")["minute"].min())
    print(C.WINDOW, C.LEAST)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        De eerste rijen tonen drie posts van `"Polls are open"`, door `a01`, `a03` en `a05`, op de minuten `5`, `62` en `140`. De tabel heeft `29` posts van `16` verschillende accounts. `C.POSTS.groupby("text")["minute"].min()` geeft de eerste minuut van elke tekst, van `5` voor `"Polls are open"` tot `420` voor `"Everyone I know votes Blue"`; `.max()` zou de laatste geven. In oefening 1 maakt `span` van de eerste en de laatste minuut een tijdspanne; in oefening 2 telt `accounts` de verschillende accounts van elke tekst; in oefening 3 vindt `coordinated` de teksten met een korte tijdspanne en veel accounts.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_span():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van de eerste post tot de laatste

        `span(posts)` geeft voor elke tekst de minuten van de eerste tot de laatste post. `posts` is een tabel zoals `C.POSTS`. De regel `times = posts.groupby("text")["minute"]` verdeelt de minuten in groepen, één per tekst. Vervang de `...` na `return` door de laatste minuut van elke tekst min de eerste: één getal per groep.

        De check roept `span(C.POSTS)` aan, en dat moet per tekst `{"Bridge closed for repairs": 130, "Debate starts at eight": 670, "Everyone I know votes Blue": 1, "Nice weather today": 0, "Polls are open": 650, "Rain all afternoon": 390, "The mayor lied again": 1}` geven. Daarna `span(C.POSTS.head(12))`, dat `{"Bridge closed for repairs": 2, "Debate starts at eight": 170, "Nice weather today": 0, "Polls are open": 228, "Rain all afternoon": 0, "The mayor lied again": 0}` moet geven. Daarna volgen meer gevallen, onder andere met de posts van de avond in de volgorde van binnenkomst.
        """),
        L.task("Laat `span` de laatste minuut van elke tekst min de eerste geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_span():
    box_span = L.code_box("span", lines=4)
    box_span
    return (box_span,)


@app.cell(hide_code=True)
def check_span(box_span):
    result_span = L.check("span", box_span.value)
    result_span
    return (result_span,)


@app.cell(hide_code=True)
def hints_span():
    L.hints(
        "span",
        [
            "`times` bevat de minuten van elke tekst, in groepen. `times.max()` geeft de laatste minuut van elke tekst, en `times.min()` de eerste. Hoe luidt de regel na `return`?",
            "Reken het na: in `C.POSTS` komt `\"Bridge closed for repairs\"` op de minuten 250, 252 en 380, en dan is de tijdspanne 130. Een verborgen geval is `span(C.EVENING)`, waarin de posts van `\"Count starts now\"` niet op volgorde binnenkwamen: de tijdspanne moet daar `12` zijn.",
            "`    return times.___() - times.___()`",
        ],
        why="`times.max() - times.min()` haalt de kleinste minuut van elke tekst van de grootste af, in welke volgorde de rijen ook staan. De check toont eerst gevallen met de posts op volgorde van de minuut, en daar geeft `times.last() - times.first()` hetzelfde; alleen moet `span(C.EVENING)` voor `\"Count starts now\"` `12` geven, niet `-12`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_accounts():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel accounts

        `accounts(posts)` geeft voor elke tekst het aantal verschillende accounts dat de tekst plaatste. De regel `by_text = posts.groupby("text")["account"]` verdeelt de accounts in groepen, één per tekst. Vervang de `...` na `return` door het aantal verschillende accounts in elke groep, elk account één keer geteld.

        De check roept `accounts(C.POSTS)` aan, en dat moet per tekst `{"Bridge closed for repairs": 3, "Debate starts at eight": 4, "Everyone I know votes Blue": 5, "Nice weather today": 2, "Polls are open": 6, "Rain all afternoon": 3, "The mayor lied again": 6}` geven. Daarna `accounts(C.POSTS.head(12))`, dat `{"Bridge closed for repairs": 2, "Debate starts at eight": 2, "Nice weather today": 2, "Polls are open": 4, "Rain all afternoon": 1, "The mayor lied again": 1}` moet geven. Daarna volgen meer gevallen, onder andere met een account dat dezelfde tekst meer dan eens post.
        """),
        L.task("Laat `accounts` de verschillende accounts van elke tekst tellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_accounts():
    box_accounts = L.code_box("accounts", lines=4)
    box_accounts
    return (box_accounts,)


@app.cell(hide_code=True)
def check_accounts(box_accounts):
    result_accounts = L.check("accounts", box_accounts.value)
    result_accounts
    return (result_accounts,)


@app.cell(hide_code=True)
def hints_accounts():
    L.hints(
        "accounts",
        [
            "`by_text` bevat de accounts van elke tekst, in groepen. In het uitgewerkte voorbeeld telde `.nunique()` de verschillende accounts van de hele tabel. Hoe tel je de accounts in elke groep van `by_text`?",
            "Reken het na: in `C.POSTS` komt `\"Debate starts at eight\"` van 4 accounts. Een verborgen geval is `accounts(C.EVENING)`, waarin één account `\"Polls close soon\"` drie keer post: de tekst komt van `2` accounts, niet van 4.",
            "`    return by_text.___()`",
        ],
        why="`by_text.nunique()` telt elk account één keer per tekst. De check toont eerst gevallen waarin geen account een tekst twee keer post, en daar geeft `by_text.count()` hetzelfde; alleen moet `accounts(C.EVENING)` voor `\"Polls close soon\"` `2` geven, niet `4`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_coordinated():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Kort en veel

        `coordinated(spans, counts, window, least)` geeft de lijst met teksten die gecoördineerd lijken: een tijdspanne van hoogstens `window` minuten, en minstens `least` verschillende accounts. `spans` en `counts` zijn dicts zoals `C.SPANS` en `C.COUNTS`, met de tijdspanne en het aantal accounts van elke tekst. De lijst `found` begint leeg; de loop gaat langs elke `text` van `spans`, en `found.append(text)` voegt een tekst toe aan `found`. In Python vraagt `<=` of de linkerkant hoogstens de rechterkant is, `>=` of de linkerkant minstens de rechterkant is, en `and` geldt als de voorwaarden aan beide kanten gelden. Vervang de `...` na `if` door de voorwaarde.

        De check roept `coordinated(C.SPANS, C.COUNTS, 5, 3)` aan, en dat moet `["Everyone I know votes Blue", "The mayor lied again"]` geven. Daarna `coordinated(C.SPANS, C.COUNTS, 5, 2)`, dat `["Everyone I know votes Blue", "Nice weather today", "The mayor lied again"]` moet geven. Daarna volgen meer gevallen, onder andere met andere vensters.
        """),
        L.task("Laat de `if` gelden bij een tijdspanne van hoogstens `window` en minstens `least` accounts."),
    ])
    return


@app.cell(hide_code=True)
def exercise_coordinated():
    box_coordinated = L.code_box("coordinated", lines=7)
    box_coordinated
    return (box_coordinated,)


@app.cell(hide_code=True)
def check_coordinated(box_coordinated):
    result_coordinated = L.check("coordinated", box_coordinated.value)
    result_coordinated
    return (result_coordinated,)


@app.cell(hide_code=True)
def hints_coordinated():
    L.hints(
        "coordinated",
        [
            "De tijdspanne van een tekst is `spans[text]`, en het aantal accounts `counts[text]`. De tekst telt mee als de tijdspanne hoogstens `window` is en het aantal minstens `least`; `and` vraagt om allebei. Hoe luidt de `if`?",
            "Reken het na voor `C.SPANS` en `C.COUNTS`: `\"Nice weather today\"` heeft een tijdspanne van 0 en 2 accounts, en telt mee bij een minimum van 2, niet bij een minimum van 3. Een verborgen geval is `coordinated(C.SPANS, C.COUNTS, 1, 3)`, met twee tijdspannes van precies 1 minuut: dat moet beide teksten geven.",
            "`        if spans[text] ___ window ___ counts[text] >= least:`",
        ],
        why="`spans[text] <= window and counts[text] >= least` houdt een tijdspanne van precies `window` minuten over. De check toont eerst gevallen zonder tijdspanne precies gelijk aan het venster, en daar geeft `spans[text] < window and counts[text] >= least` hetzelfde; alleen moet `coordinated(C.SPANS, C.COUNTS, 1, 3)` `[\"Everyone I know votes Blue\", \"The mayor lied again\"]` geven, niet `[]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    In de weken voor een stemming posten driehonderd accounts dezelfde lof voor een kandidaat, telkens binnen een paar minuten van elkaar. Alle accounts zijn in dezelfde week gemaakt en noemen zich gewone kiezers; twintig medewerkers van een bedrijf met de campagne als betalende klant bedienen de accounts.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke beschrijving past het best bij de les?",
        options={
            "bots": "Bots, want alleen programma's posten zo snel",
            "right": "Astroturfing: een betaalde campagne in de rol van veel gewone kiezers; Meta zou zo'n netwerk verwijderen als coordinated inauthentic behavior",
            "micro": "Microtargeting, want de lof richt zich op kiezers",
            "free": "Gewone campagne, want een kandidaat mag steun betalen, en posts met lof voor een kandidaat zijn politieke uitingen, en platforms laten zulke posts met rust, hoe de posts ook gemaakt zijn en wie er ook achter zit",
        },
        correct="right",
        why={
            "right": "Goed: één bedrijf doet zich voor als driehonderd burgers, en dezelfde woorden in dezelfde minuten verraden het netwerk. Welke twee getallen van je functies wijzen de lof aan?",
            "bots": "Twintig mensen posten met driehonderd accounts ook snel; Keller en anderen vonden dat mensen sterker coördineren dan bots. Hoe heet het als een campagne zich voordoet als veel burgers?",
            "micro": "Microtargeting stuurt elke kleine groep een eigen boodschap, gekozen met data over de mensen in de groep; hier posten veel nepstemmen dezelfde lof. Hoe heet dat?",
            "free": "Een campagne mag advertenties betalen met vermelding van de betaler; hier verbergen de accounts wie er achter zit, en Meta verwijdert zulke netwerken. Hoe noemde de les het nabootsen van een beweging van onderop?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Deepfakes, verkiezingen en het liar's dividend](/course/open/soc-deepfakes?lang=nl) maakte nep een enkele opname twijfelachtig; hier laten nepaccounts een enkel standpunt populair lijken, zoals bij de campagne met duizenden accounts in Roemenië. [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) gaf één getal per groep, en hier zijn de groepen de teksten. Volgens jouw `span` kwamen drie teksten binnen een minuut online, en waren de andere vier verspreid over 130 tot 670 minuten. Volgens jouw `accounts` komen twee teksten elk van 6 accounts, alleen is één daarvan de tekst over de stembussen, verspreid over de hele dag. En volgens jouw `coordinated` wijzen een venster van 5 minuten en minstens 3 accounts twee teksten aan, van dezelfde 6 accounts; met minstens 2 accounts komt de tekst over het weer van twee mensen erbij. Hierna volgt op de route van dit domein *Prebunking, community notes en debunking met AI*: wat mensen en platforms helpt tegen zulke campagnes.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_accounts, result_coordinated, result_span):
    L.wrap_up(result_span, result_accounts, result_coordinated, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
