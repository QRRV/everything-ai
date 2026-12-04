# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-deepfakes. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-deepfakes", "nl")
    C = L.checks   # trust, with_labels en tipping, de aandelen nep, de slaagkansen van Mai en anderen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Drie vragen, over [Informatiewanorde: mis-, des- en malinformatie, en slop](/course/open/soc-information-disorder?lang=nl), [De regel van Bayes](/course/open/prob-bayes?lang=nl) en [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_disorder():
    quick_disorder = L.choice(
        "quick-disorder",
        question="Een account maakt een nepfragment van een burgemeester om de campagne van de burgemeester te schaden. Een kiezer gelooft het fragment en deelt het fragment om vrienden te waarschuwen. Welke soort informatiewanorde is het fragment voor de kiezer?",
        options={
            "mal": "Malinformatie, want het fragment schaadt de burgemeester",
            "dis": "Desinformatie",
            "right": "Misinformatie: onwaar, en gedeeld zonder kwade opzet",
            "info": "Gewone informatie, want de kiezer gelooft het fragment, en inhoud geldt als echt voor wie de inhoud gelooft en deelt",
        },
        correct="right",
        why={
            "right": "Goed: het fragment is onwaar, en de kiezer wil geen schade doen; voor het account van de maker is hetzelfde fragment desinformatie. Welke van de twee vragen maakt het verschil?",
            "mal": "Malinformatie is echte inhoud, gedeeld om schade te doen, en dit fragment is onwaar. Hoe heet onware inhoud zonder kwade opzet? Zie [Informatiewanorde: mis-, des- en malinformatie, en slop](/course/open/soc-information-disorder?lang=nl).",
            "dis": "Voor het account van de maker wel; de kiezer gelooft het fragment en wil waarschuwen, geen schade doen. Welke soort is het voor de kiezer? Zie [Informatiewanorde: mis-, des- en malinformatie, en slop](/course/open/soc-information-disorder?lang=nl).",
            "info": "Geloven maakt een fragment niet echt: de inhoud blijft onwaar. Welke soort is onware inhoud, te goeder trouw gedeeld? Zie [Informatiewanorde: mis-, des- en malinformatie, en slop](/course/open/soc-information-disorder?lang=nl).",
        },
    )
    quick_disorder
    return (quick_disorder,)


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="In de regel van Bayes is P(A | B) = P(B | A) · P(A) / P(B). Welk deel is de prior?",
        options={
            "post": "P(A | B), de kans na het bewijs",
            "right": "P(A), hoe waarschijnlijk A is voordat je B weet",
            "like": "P(B | A)",
            "total": "P(B), want P(B) is de som van alle manieren waarop het bewijs B kan optreden, en een som komt altijd eerst",
        },
        correct="right",
        why={
            "right": "Goed: de prior is hoe waarschijnlijk A is voordat je het bewijs kent, en de regel van Bayes maakt daar de posterior P(A | B) van. Wat kan de rol van de prior spelen als een opname je bereikt?",
            "post": "P(A | B) is wat de regel van Bayes geeft: de posterior, na het bewijs. Wat komt eerder? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "like": "P(B | A) is hoe waarschijnlijk het bewijs is als A klopt; P(B | A) gaat de regel in, maar is niet de prior. Hoe waarschijnlijk is A voordat je het bewijs kent? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "total": "P(B) is de totale kans op het bewijs, en de regel deelt erdoor; P(B) zegt niets over A alleen. Welk deel gaat over A voordat je het bewijs kent? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def quick_check_transparency():
    quick_transparency = L.choice(
        "quick-transparency",
        question="Een campagneteam plaatst een realistische video, gemaakt met AI, waarin een rivaal woorden lijkt te zeggen; in werkelijkheid zei de rivaal nooit zulke woorden. Wat vraagt artikel 50, lid 4 van de AI Act van het team?",
        options={
            "right": "Melden dat de video met AI gemaakt of veranderd is",
            "none": "Niets",
            "mark": "Alleen de machineleesbare markering van de aanbieder bewaren",
            "free": "Niets, want een campagne is politieke meningsuiting, en artikel 50 laat elke video over politiek of verkiezingen buiten beschouwing",
        },
        correct="right",
        why={
            "right": "Goed: het team is de gebruiksverantwoordelijke van een deepfake, en volgens artikel 50, lid 4 meldt het team dat de inhoud met AI gemaakt of veranderd is. Stopt een label iemand met een plan om te misleiden?",
            "none": "Het team publiceert een deepfake als gebruiksverantwoordelijke, en artikel 50, lid 4 geeft gebruiksverantwoordelijken een plicht. Welke plicht? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "mark": "De markering van artikel 50, lid 2 is van de aanbieder, en is voor software; de melding van lid 4 is voor de kijkers van de video. Wat doet de gebruiksverantwoordelijke? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "free": "Artikel 50 kent geen uitzondering voor politiek; alleen duidelijk artistieke, satirische of fictieve werken krijgen een lichtere plicht. Wat vraagt lid 4? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
        },
    )
    quick_transparency
    return (quick_transparency,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Informatiewanorde: mis-, des- en malinformatie, en slop](/course/open/soc-information-disorder?lang=nl) maakte generatieve AI tekst goedkoop; deepfakes doen hetzelfde voor geluid en video. In [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) vroeg de AI Act om een melding bij een deepfake. En in [De regel van Bayes](/course/open/prob-bayes?lang=nl) werkte je een kans bij met bewijs. Hier komen de drie samen: hoeveel moet een echt klinkende opname je overtuigen, als nep gewoon is? In deze les zie je drie verkiezingen met een rol voor nepstemmen of nepaccounts, het liar's dividend van Bobby Chesney en Danielle Citron, en hoe goed mensen een nepstem van een echte stem onderscheiden. Daarna schrijf je de regel van Bayes voor een opname, voeg je labels toe, en vind je het aandeel nep waarbij een ontkenning geloofwaardig wordt.

    **Een voorbeeld uit het dagelijks leven.** Een spraakbericht met de stem van je tante vraagt je om geld over te maken. Je weet dat zulke stemmen nep kunnen zijn, en belt je tante terug. Dezelfde twijfel helpt iedereen met een reden om een echt bericht te ontkennen.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_real = L.guess(
        "real",
        question="In een luistertest hoorden mensen korte fragmenten van spraak, en zeiden bij elk fragment of het fragment echt of nep was. Hoe vaak noemden de luisteraars een echt fragment echt? Antwoord voordat je verder leest.",
        options={
            "n95": "Ongeveer 95 procent: een echte stem is makkelijk te herkennen",
            "n85": "Ongeveer 85 procent",
            "right": "Ongeveer 68 procent",
            "n40": "Ongeveer 40 procent",
        },
        reveal="**Ongeveer 68 procent.** In de test van Kimberly Mai en anderen met 529 luisteraars herkenden de deelnemers 67,78 procent van de echte fragmenten als echt. Ongeveer een derde van de echte fragmenten heette nep, terwijl 27 procent van de nepfragmenten doorging voor echt. Kennis van nep maakt mensen ook wantrouwig tegenover echte opnamen.",
    )
    guess_real
    return (guess_real,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Goedkope nep van stemmen en gezichten.** In [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) was een deepfake een afbeelding, video of geluidsopname, met AI gemaakt of veranderd: een echt persoon, een echte plek of een echte gebeurtenis zoals het nooit was, terwijl het geheel toch echt lijkt. Generatieve AI maakt zulke nep goedkoop, net als tekst. Drie verkiezingen laten zien wat er kan gebeuren, en wat er niet gebeurde.

        **Slowakije, 2023.** Twee dagen voor de verkiezing van september 2023 ging een geluidsfragment rond met Michal Šimečka, de belangrijkste rivaal van Robert Fico en een pro-Europese kandidaat. In het fragment leek Šimečka met een bekende journalist over verkiezingsfraude te praten. Het fragment ging breed rond in Telegram-kanalen van aanhangers van Fico, en op Facebook. Beide sprekers ontkenden het gesprek meteen, en factcheckers vonden het fragment nep. Door het moment was antwoorden lastig: Slowakije kent voor de stemming een stilteperiode, een overblijfsel uit het tijdperk van de traditionele media, met een verbod voor de media op berichten over de verkiezing. Fico won. Besliste het fragment de verkiezing? Lluis de Nadal en Peter Jančárik betwijfelen het: een deepfake als verklaring voor de winst van Fico gaat volgens de twee voorbij aan belangrijke factoren in Slowakije.

        **New Hampshire, 2024.** Op 21 januari 2024 kregen kiezers in de Amerikaanse staat New Hampshire automatische telefoontjes met een deepfake van de gekloonde stem van president Biden: twee dagen voor de presidentiële voorverkiezing. De stem vroeg kiezers om thuis te blijven, en om pas in november te stemmen. De Federal Communications Commission van de VS stelde een boete voor van 6 miljoen dollar voor de politiek adviseur achter de telefoontjes.

        **Roemenië, 2024.** Calin Georgescu kwam op 24 november als koploper uit de eerste ronde van de presidentsverkiezing van Roemenië. Vrijgegeven rapporten van de inlichtingendiensten spraken van een campagne met duizenden accounts op sociale media, om Georgescu te promoten op platforms als TikTok en Telegram. Op 6 december 2024 vernietigde het Constitutionele Hof de eerste ronde. De rapporten noemen geen deepfake: het geval draait om gecoördineerde accounts, het onderwerp van een latere les.

        **Minder dan gevreesd.** In december 2024 schreef Meta over de vele verkiezingen van dat jaar: AI-content over verkiezingen, politiek en maatschappelijke onderwerpen was minder dan 1 procent van alle misinformatie met een oordeel van de factcheckers. Volgens Meta werden de risico's niet op een significante manier werkelijkheid. Onder de valse berichten met een oordeel van factcheckers was content zonder AI nog steeds de regel.

        **Het liar's dividend.** Nep doet ook op een tweede manier schade. In 2019 vroegen Bobby Chesney en Danielle Citron lezers om zich een deepfake voor te stellen, verspreid op de dag voor een verkiezing. De twee noemden ook een tweede schade: het **liar's dividend**. Deepfakes maken het voor leugenaars makkelijker om verantwoording te ontlopen voor ware feiten. Mensen weten inmiddels dat nep bestaat; een politicus op een echte opname kan de opname dan nep noemen, en sommige mensen geloven dat. Kaylyn Jackson Schiff, Daniel Schiff en Natália Bueno noemen dit misinformatie over misinformatie. In vijf experimenten met een enquête bij meer dan 15.000 Amerikaanse volwassenen wonnen politici steun terug met de valse claim van nepnieuws over een echt schandaal. De strategie werkte bij geschreven verslagen van een schandaal, en nauwelijks bij videobewijs. Voorlopig overtuigt een video nog meer dan een geschreven verslag.

        **Hoe goed mensen nep horen.** In 2023 lieten Kimberly Mai en anderen 529 mensen echte spraak en nepspraak horen, in het Engels en in het Mandarijn. De luisteraars herkenden slechts 73 procent van de deepfakes: 27 procent van de nepfragmenten ging door voor echt. En de deelnemers noemden 67,78 procent van de echte fragmenten echt; ongeveer een derde van de echte fragmenten heette nep. Vooraf voorbeelden van nep horen hielp slechts een beetje. De luisteraars wisten van nep in de test: kennis van nep maakt mensen ook wantrouwig tegenover echte opnamen.

        **De regel van Bayes voor een opname.** Een echt klinkende opname bereikt je. Is de opname echt? In [De regel van Bayes](/course/open/prob-bayes?lang=nl) was de prior hoe vaak iets voorkomt. Hier is de prior het **aandeel nep** onder de opnamen in omloop. Een opname kan op twee manieren echt klinken: de opname is echt en klinkt echt, met kans (1 − aandeel nep) · slaagkans echt, of de opname is nep en klinkt toch echt, met kans aandeel nep · slaagkans nep. De **slaagkans** is hoe vaak een opname echt klinkt voor luisteraars. De regel van Bayes deelt de eerste manier door beide manieren samen. Met de slaagkansen van Mai en anderen is een echt klinkende opname echt met kans 0,996 bij 1 nepopname op de 100, 0,716 bij de helft nep, en 0,219 bij 9 van de 10. Hoe meer nep er rondgaat, hoe minder een echte opname bewijst, en hoe makkelijker een echte opname nep te noemen is. Deze ruimte is het liar's dividend: de twijfel, één min het vertrouwen.

        **Labels.** Volgens artikel 50, lid 4 van de AI Act meldt de gebruiksverantwoordelijke van een deepfake dat de inhoud kunstmatig gemaakt of gemanipuleerd is, vanaf 2 augustus 2026. Een nepopname met een label gaat niet meer door voor echt, en alleen nepopnamen zonder label kunnen luisteraars nog misleiden. Oprechte makers zetten het label erbij; een misleider laat het label weg. Labels helpen alleen voor zover vervalsers de wet volgen.

        **Wat het betekent.** Een opname bewijst pas iets tegen de achtergrond van het aandeel nep eromheen. Bij weinig nep overtuigt een echte opname nog; bij veel nep worden echte opnamen zwakker bewijs, en krijgt een leugenaar ruimte om te ontkennen. Verkiezingen zijn het riskantste moment: een nepopname kan twee dagen voor de stemming opduiken, met weinig tijd om de opname te controleren.

        **Van onderzoek naar code.** De course maakt hier drie functies van. `trust` geeft met de regel van Bayes de kans dat een echt klinkende opname echt is. `with_labels` doet hetzelfde als een deel van de nepopnamen een label heeft. En `tipping` geeft het eerste aandeel nep waarbij de twijfel over een echt klinkende opname een niveau haalt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Horizontaal het aandeel nep onder de opnamen; verticaal de kans dat een echt klinkende opname echt is. De doorgetrokken lijn daalt eerst langzaam en dan snel. De paarse balk bij de helft nep is de twijfel van 0,284: de ruimte voor het liar's dividend. De gestippelde lijn toont labels op 9 van de 10 nepopnamen: de lijn blijft veel langer hoog.

        **De gegevens in code.** `C.SHARES` is een lijst met zes aandelen nep, verzonnen door de course, van `0.01` tot `0.9`. `C.REAL_PASS` is `0.68`, hoe vaak een echt fragment echt klonk in de test van Mai en anderen, en `C.FAKE_PASS` is `0.27`, hoe vaak een nepfragment echt klonk. `C.LABELED` bevat drie aandelen nepopnamen met een label, verzonnen door de course, en `C.TRUSTS` is een dict met voor elk aandeel nep het vertrouwen in een echt klinkende opname, afgerond op drie decimalen.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **liar's dividend** | LAI-ers DI-vi-dend | de winst van een leugenaar zodra mensen weten dat nep gewoon is: een echte opname kan dan nep heten, en sommige mensen geloven dat | `tipping(trusts, level)` |
        | **aandeel nep** | AAN-deel NEP | hoeveel van de opnamen in omloop nep zijn: hier de prior van de regel van Bayes | `fake_share` |
        | **slaagkans** | SLAAG-kans | hoe vaak een opname echt klinkt voor luisteraars, voor echte opnamen en voor nepopnamen | `real_pass`, `fake_pass` |
        """),
        L.watch_out("De aandelen in `C.SHARES` en `C.LABELED` zijn verzonnen door de course; de slaagkansen van Mai en anderen zijn echt, afgerond."),
        L.watch_out("De luisteraars van Mai en anderen wisten van nep in de test, en hoorden korte fragmenten. Buiten een test verwachten mensen een echte opname, en nep wordt elk jaar beter."),
        L.watch_out("De course houdt de slaagkans van een echte opname gelijk bij elk aandeel nep; mensen met veel nieuws over nep twijfelen misschien meer."),
        L.watch_out("De regel van Bayes vraagt het aandeel nep onder de opnamen op je pad, zoals schokkende fragmenten van een kandidaat vlak voor een stemming, niet onder alle content online."),
        L.watch_out("Een label helpt alleen als de maker het label toevoegt: een misleider laat het label weg."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je een echt klinkende opname, zoals een fragment van een kandidaat vlak voor een stemming:

        1. Vraag hoe vaak nep voorkomt onder opnamen van deze soort: dat is de prior.
        2. Onthoud dat echt klinken zwak bewijs is: nep klinkt vaak ook echt.
        3. Zoek een label, een bron en een tweede opname; een label beslist alleen iets bij oprechte makers.
        4. Wacht op een controle voordat je de opname deelt, vooral in de laatste dagen voor een stemming.
        5. Vraag ook bewijs als iemand een opname nep noemt: de claim kan het liar's dividend zijn.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat staat er in de gegevens van de les, en hoe werkt de regel van Bayes uit bij de helft nep? De cel toont eerst `C.SHARES`, `C.REAL_PASS` en `C.FAKE_PASS`. Daarna toont de cel de twee manieren waarop een opname echt kan klinken bij de helft nep, afgerond, en tot slot `C.TRUSTS` en `C.LABELED`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.SHARES)
    print(C.REAL_PASS, C.FAKE_PASS)
    print(round((1 - 0.5) * C.REAL_PASS, 3), round(0.5 * C.FAKE_PASS, 3))
    print(C.TRUSTS)
    print(C.LABELED)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `C.SHARES` gaat van `0.01` tot `0.9`, en de slaagkansen zijn `0.68` en `0.27`. Bij de helft nep is een opname echt en klinkt echt met kans `0.34`, en is een opname nep en klinkt toch echt met kans `0.135`. Op 1.000 opnamen klinken 340 echte opnamen en 135 nepopnamen echt: van de 475 echt klinkende opnamen zijn er 340 echt, ongeveer 0,716. `C.TRUSTS` bevat dat getal voor elk aandeel, van `0.996` tot `0.219`, en `C.LABELED` bevat `0.0`, `0.5` en `0.9`. In oefening 1 werkt `trust` de regel van Bayes uit; in oefening 2 voegt `with_labels` labels toe; in oefening 3 vindt `tipping` waar de twijfel een niveau haalt.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_trust():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De regel van Bayes voor een opname

        `trust(fake_share, real_pass, fake_pass)` geeft de kans dat een echt klinkende opname echt is. `fake_share` is het aandeel nep, `real_pass` hoe vaak een echte opname echt klinkt, en `fake_pass` hoe vaak een nepopname echt klinkt. De regel `real = ...` geeft de eerste manier waarop een opname echt kan klinken: de opname is echt, en klinkt echt. De regel `fake = ...` geeft de tweede manier: de opname is nep, en klinkt toch echt. Vervang de `...` na `return` door de regel van Bayes: de eerste manier, gedeeld door beide manieren samen.

        De check roept eerst `trust(0.5, 0.68, 0.27)` aan, en dat moet ongeveer `0.7158` geven. Daarna `trust(0.5, 0.9, 0.1)`, en dat moet ongeveer `0.9` geven. Daarna volgen meer gevallen, onder andere met andere aandelen nep.
        """),
        L.task("Laat `trust` de eerste manier delen door beide manieren samen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_trust():
    box_trust = L.code_box("trust", lines=5)
    box_trust
    return (box_trust,)


@app.cell(hide_code=True)
def check_trust(box_trust):
    result_trust = L.check("trust", box_trust.value)
    result_trust
    return (result_trust,)


@app.cell(hide_code=True)
def hints_trust():
    L.hints(
        "trust",
        [
            "De regel van Bayes deelt de kans op de manier waar je naar vraagt door de kans op alle manieren samen. `real` is de manier waarop een echte opname echt klinkt, en `fake` de manier waarop een nepopname echt klinkt. Hoe luidt de regel na `return`?",
            "Reken het na: bij `trust(0.5, 0.68, 0.27)` is `real` 0,34 en `fake` 0,135, en 0,34 gedeeld door 0,475 is ongeveer 0,7158. Een verborgen geval is `trust(0.01, 0.68, 0.27)`, en dat moet ongeveer `0.996` geven.",
            "`    return real ___ (real ___ fake)`",
        ],
        why="`real / (real + fake)` gebruikt het aandeel nep via `real` en `fake`. De check toont eerst twee gevallen met de helft nep, en daar geeft `real_pass / (real_pass + fake_pass)` hetzelfde; `trust(0.01, 0.68, 0.27)` moet ongeveer `0.996` geven, niet ongeveer `0.716`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_labels():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Labels op nepopnamen

        `with_labels(fake_share, labeled, real_pass, fake_pass)` geeft dezelfde kans als een deel `labeled` van de nepopnamen een label heeft, zoals artikel 50, lid 4 vraagt: een nepopname met een label gaat niet meer door voor echt. De regel `real = ...` is dezelfde als in `trust`, en de laatste regel deelt `real` door beide manieren samen. Alleen de tweede manier verandert: `fake` is nu de kans dat een opname een nepopname zonder label is, en toch echt klinkt. Vervang de `...` door deze kans.

        De check roept eerst `with_labels(0.5, 0.5, 0.68, 0.27)` aan, en dat moet ongeveer `0.8344` geven. Daarna `with_labels(0.9, 0.5, 0.68, 0.27)`, en dat moet ongeveer `0.3588` geven. Daarna volgen meer gevallen, onder andere met andere aandelen labels.
        """),
        L.task("Maak van `fake` de kans dat een opname een nepopname zonder label is, en toch echt klinkt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_labels():
    box_labels = L.code_box("labels", lines=5)
    box_labels
    return (box_labels,)


@app.cell(hide_code=True)
def check_labels(box_labels):
    result_labels = L.check("labels", box_labels.value)
    result_labels
    return (result_labels,)


@app.cell(hide_code=True)
def hints_labels():
    L.hints(
        "labels",
        [
            "Een opname is een verborgen nepopname als de opname nep is, met kans `fake_share`, en geen label heeft, met kans `1 - labeled`. Daarna moet de opname nog echt klinken, met kans `fake_pass`. Vermenigvuldig de drie: hoe luidt de regel `fake = ...`?",
            "Reken het na: bij `with_labels(0.5, 0.5, 0.68, 0.27)` is `real` 0,34 en `fake` 0,5 keer 0,5 keer 0,27, oftewel 0,0675, en de uitkomst is 0,34 gedeeld door 0,4075, ongeveer 0,8344. Een verborgen geval is `with_labels(0.5, 0.9, 0.68, 0.27)`, en dat moet ongeveer `0.9618` geven.",
            "`    fake = fake_share * (___ - ___) * fake_pass`",
        ],
        why="`fake_share * (1 - labeled) * fake_pass` houdt alleen de nepopnamen zonder label over. De check toont eerst twee gevallen met een label op de helft van de nepopnamen, en daar geeft `fake_share * labeled * fake_pass` hetzelfde; `with_labels(0.5, 0.9, 0.68, 0.27)` moet ongeveer `0.9618` geven, niet ongeveer `0.7367`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_tipping():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wanneer een ontkenning geloofwaardig wordt

        `tipping(trusts, level)` geeft het eerste aandeel nep waarbij de twijfel over een echt klinkende opname minstens `level` is, en `None` als er geen is. `trusts` is een dict zoals `C.TRUSTS`, met het vertrouwen bij elk aandeel, van kleine aandelen naar grote; de twijfel is één min het vertrouwen. De loop gaat door `trusts.items()`, en dat geeft elk aandeel `share` met het vertrouwen `t`. Klopt de voorwaarde na `if`, dan geeft `return share` dat aandeel terug, en verlaat Python de functie daar; eindigt de loop zonder `return`, dan geeft de functie `None`. In Python vraagt `>=` of de linkerkant minstens de rechterkant is. Vervang de `...` door de voorwaarde.

        De check roept eerst `tipping(C.TRUSTS, 0.25)` aan, en dat moet `0.5` geven. Daarna `tipping(C.TRUSTS, 0.1)`, en dat moet `0.3` geven. Daarna volgen meer gevallen, onder andere met niveaus zonder aandeel met genoeg twijfel.
        """),
        L.task("Laat de `if` kloppen als de twijfel, één min `t`, minstens `level` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_tipping():
    box_tipping = L.code_box("tipping", lines=6)
    box_tipping
    return (box_tipping,)


@app.cell(hide_code=True)
def check_tipping(box_tipping):
    result_tipping = L.check("tipping", box_tipping.value)
    result_tipping
    return (result_tipping,)


@app.cell(hide_code=True)
def hints_tipping():
    L.hints(
        "tipping",
        [
            "De twijfel is één min het vertrouwen `t`, en `>=` vraagt of de twijfel minstens `level` is. Hoe luidt de `if`?",
            "Reken het na voor `C.TRUSTS`: bij het aandeel `0.3` is het vertrouwen 0,855, en de twijfel 0,145, minstens 0,1; bij `0.1` is de twijfel slechts 0,042. Een verborgen geval is `tipping({0.1: 0.9, 0.5: 0.5, 0.9: 0.1}, 0.5)`, en dat moet `0.5` geven: daar ligt de twijfel precies op het niveau.",
            "`        if 1 - ___ ___ level:`",
        ],
        why="`1 - t >= level` klopt als de twijfel minstens het niveau is, ook als de twijfel precies op het niveau ligt. De check toont eerst gevallen zonder twijfel precies op het niveau, en daar geeft `1 - t > level` hetzelfde; `tipping({0.1: 0.9, 0.5: 0.5, 0.9: 0.1}, 0.5)` moet `0.5` geven, niet `0.9`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Twee dagen voor een verkiezing verschijnt een opname waarin een kandidaat een kiezer een baan lijkt aan te bieden in ruil voor een stem. De kandidaat noemt de opname een deepfake. Deskundigen vinden geen spoor van montage, en de kiezer achter de opname bevestigt het gesprek.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke beschrijving past het best bij de les?",
        options={
            "fake": "De opname moet nep zijn, want de kandidaat ontkent de opname",
            "right": "De kandidaat lijkt het liar's dividend te innen: nep bestaat, en daardoor kan een echte opname nep noemen nog geloofwaardig klinken",
            "label": "Zonder label volgens de AI Act geldt de opname als echt",
            "bayes": "Volgens de regel van Bayes is de opname nep, want nep komt elk jaar vaker voor, en bij genoeg nep is elke echt klinkende opname eerder nep dan echt, wat de deskundigen ook vinden",
        },
        correct="right",
        why={
            "right": "Goed: de ontkenning kost weinig, en hoe meer nep er rondgaat, hoe meer mensen de ontkenning misschien geloven. Welk bewijs wil je zien voordat je de kandidaat gelooft, of de opname?",
            "fake": "Een ontkenning is geen bewijs: een leugenaar op een echte opname ontkent net zo makkelijk. Wat zeggen de deskundigen en de kiezer?",
            "label": "Artikel 50, lid 4 vraagt makers van deepfakes om een label; een ontbrekend label bewijst niets, want een misleider laat het label weg. Waar zou je nog meer naar kijken?",
            "bayes": "De regel van Bayes weegt het aandeel nep tegen het bewijs, en hier is het bewijs sterk: geen spoor van montage, en een getuige. Wat wint de kandidaat bij het nep noemen van de opname?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Informatiewanorde: mis-, des- en malinformatie, en slop](/course/open/soc-information-disorder?lang=nl) beoordeelde je een boodschap op echtheid en kwade opzet: een deepfake om te misleiden is desinformatie, en een echte opname nep noemen kan ook desinformatie zijn. [De regel van Bayes](/course/open/prob-bayes?lang=nl) zette het aandeel nep om in hoeveel een echt klinkende opname bewijst. En [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) gaf de labels, met alleen effect als makers een label toevoegen. Volgens jouw `trust` is een echt klinkende opname echt met kans 0,996 bij 1 nepopname op de 100, en 0,219 bij 9 van de 10. Volgens jouw `with_labels` brengen labels op 9 van de 10 nepopnamen dat van 0,716 naar 0,962 bij de helft nep. Volgens jouw `tipping` haalt de twijfel 0,1 bij 3 van de 10 nep, en de helft pas bij 9 van de 10. Hierna volgt op de route van dit domein *Bots, astroturfing en microtargeting*: nepaccounts waarmee een paar stemmen klinken als heel veel stemmen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_labels, result_tipping, result_trust):
    L.wrap_up(result_trust, result_labels, result_tipping, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
