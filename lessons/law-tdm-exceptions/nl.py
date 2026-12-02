# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-tdm-exceptions. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-tdm-exceptions", "nl")
    C = L.checks   # allowed, blocked en may_mine, de robots.txt, de crawlers, de pagina's, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Fair use in de VS, en output die kopieert](/course/open/law-fair-use?lang=nl) en [Code uit modules gebruiken](/course/open/py-imports?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_kadrey():
    quick_kadrey = L.choice(
        "quick-kadrey",
        question="In Kadrey tegen Meta vond rechter Vince Chhabria op 25 juni 2025 dat het trainen van Llama op boeken fair use was. Welke factor noemde de rechter de belangrijkste?",
        options={
            "bought": "Of Meta de boeken kocht",
            "right": "Het effect van het gebruik op de markt voor de boeken",
            "amount": "Hoeveel van elk boek gebruikt werd",
            "nature": "Of de boeken romans of non-fictie waren, want de wet beschermt creatief werk sterker dan werk met feiten",
        },
        correct="right",
        why={
            "right": "Goed: de rechter schreef dat rechter Alsup de belangrijkste factor bij fair use wegwuifde, het effect op de markt, en de auteurs brachten geen bewijs van schade aan deze markt. Hoe beslist de EU over training?",
            "bought": "Meta downloadde de boeken uit schaduwbibliotheken, en won toch over de training. Welke factor woog de rechter het zwaarst? Zie [Fair use in de VS, en output die kopieert](/course/open/law-fair-use?lang=nl).",
            "amount": "Meta trainde op hele boeken, en de rechter vond toch fair use. Welke factor noemde de rechter de belangrijkste? Zie [Fair use in de VS, en output die kopieert](/course/open/law-fair-use?lang=nl).",
            "nature": "De aard van het werk is de tweede factor, en de rechter zette een andere factor voorop. Welke? Zie [Fair use in de VS, en output die kopieert](/course/open/law-fair-use?lang=nl).",
        },
    )
    quick_kadrey
    return (quick_kadrey,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="Wat laat dit programma zien?\n\n```python\nfrom math import sqrt\nprint(sqrt(16) + 1)\n```",
        options={
            "five": "`5`",
            "error": "Een foutmelding: voor `sqrt` hoort `math.` te staan, ook na `from math import sqrt`",
            "seventeen": "`17.0`: Python telt de 1 erbij voordat de wortel getrokken wordt",
            "right": "`5.0`",
        },
        correct="right",
        why={
            "right": "Goed: `from math import sqrt` haalt de naam `sqrt` zelf binnen, en `sqrt(16)` geeft de float `4.0`, dus is de som `5.0`. In deze les haalt `import urllib.robotparser` een module uit een package binnen: hoe bereik je een naam in deze module?",
            "five": "`sqrt` geeft een float, ook bij 16. Wat geeft `4.0 + 1`? Zie [Code uit modules gebruiken](/course/open/py-imports?lang=nl).",
            "error": "Na `from math import sqrt` werkt de naam `sqrt` op zichzelf; alleen na `import math` hoort `math.` erbij. Wat geeft `sqrt(16) + 1`? Zie [Code uit modules gebruiken](/course/open/py-imports?lang=nl).",
            "seventeen": "Python rekent eerst `sqrt(16)` uit, en telt er daarna 1 bij op. Wat geeft `4.0 + 1`? Zie [Code uit modules gebruiken](/course/open/py-imports?lang=nl).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Fair use in de VS, en output die kopieert](/course/open/law-fair-use?lang=nl) wogen twee Amerikaanse rechters vier factoren af om te beslissen of trainen op boeken fair use was. Het recht van de EU werkt anders: het heeft twee uitzonderingen voor tekst- en datamining, geschreven in 2019, en rechthebbenden kunnen zich voor één ervan afmelden, bij content online op een machinaal leesbare manier, zoals met regels in robots.txt, het bestand waarin een website crawlers vertelt wat een crawler mag ophalen. Sinds 2 augustus 2025 vraagt de AI-verordening van de aanbieders van AI-modellen voor algemene doeleinden om deze opt-outs te respecteren. In deze les lees je met Python een robots.txt, zoals een crawler dat doet, maak je een lijst van de crawlers die een pagina buitensluit, en schrijf je de regel die zegt wanneer de uitzonderingen datamining toestaan.

    **Een voorbeeld uit het dagelijks leven.** Een bordje op de voordeur met de vraag om geen folders doet de brievenbus niet op slot: iedereen kan er nog steeds een folder door duwen. Toch weet een bezorger die het bordje negeert dat de bewoner nee zei. En een bordje dat alleen één bedrijf noemt laat de andere bedrijven vrij om te bezorgen.
    """)
    return


@app.cell(hide_code=True)
def predict_crisis():
    guess_crisis = L.guess(
        "crisis",
        question="Onderzoekers bekeken de robots.txt-bestanden en de gebruiksvoorwaarden van 14.000 webdomeinen. C4 is een grote verzameling tekst van het web, gebruikt om language models te trainen. Hoeveel van de meest actief onderhouden, belangrijke bronnen van C4 werden in één jaar, van 2023 tot 2024, volledig afgeschermd? Antwoord voordat je verder leest.",
        options={
            "few": "Minder dan 1%",
            "five": "Ongeveer 5%",
            "right": "28% of meer",
            "all": "Bijna allemaal, want elke nieuwssite in de verzameling sloot dat jaar elke AI-crawler buiten",
        },
        reveal="**28% of meer.** In *Consent in Crisis: The Rapid Decline of the AI Data Commons* (2024) vonden Shayne Longpre en collega's dat nieuwe beperkingen in één jaar ongeveer 5% van alle tokens in C4 volledig afschermden, en 28% of meer van de meest actief onderhouden, belangrijke bronnen. Via gebruiksvoorwaarden was 45% van C4 afgeschermd. Een robots.txt werkt alleen als een crawler het bestand leest en volgt, en een opt-out in robots.txt noemt crawlers één voor één.",
    )
    guess_crisis
    return (guess_crisis,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee uitzonderingen.** Tekst- en datamining is het automatisch analyseren van grote hoeveelheden tekst en data om patronen te vinden. In 2019 kreeg de EU een richtlijn over auteursrecht, Richtlijn (EU) 2019/790, met twee uitzonderingen voor tekst- en datamining. Artikel 3 is voor onderzoeksorganisaties en instellingen voor cultureel erfgoed, zoals universiteiten, bibliotheken en archieven: deze instellingen mogen aan datamining doen op werken waartoe de instellingen rechtmatige toegang hebben, voor wetenschappelijk onderzoek, en een opt-out kan dat niet wegnemen, en een contract ook niet. Artikel 4 is voor alle anderen, ook bedrijven: iedereen met rechtmatige toegang mag aan datamining doen, tenzij de rechthebbende het recht op een passende manier heeft voorbehouden, bij content online op een machinaal leesbare manier; de kopieën mogen bewaard blijven zolang de datamining de kopieën nodig heeft. Rechtmatige toegang betekent dat je het werk mag lezen, gratis op het web of via een abonnement, en niet via een illegale kopie. Nederland nam beide uitzonderingen op in de Auteurswet, als artikel 15n en artikel 15o, met een wet van 16 december 2020. Het plaatje laat de twee uitzonderingen zien, de manieren om je af te melden, en wat de AI-verordening vraagt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Training en antwoorden.** Is het trainen van een model tekst- en datamining? Op 3 november 2026 adviseerde advocaat-generaal Szpunar het Hof van Justitie van de EU, in Like Company tegen Google, een zaak van een Hongaarse rechter over Gemini, dat kopieën om een language model te trainen in de regel onder artikel 4 vallen als aan de voorwaarden is voldaan. Antwoorden die een chatbot opbouwt door artikelen op te halen zijn iets anders: de uitzondering dekt deze antwoorden niet. Een conclusie van een advocaat-generaal bindt het Hof niet, en de bronnen die de course las melden nog geen arrest. In Kneschke tegen LAION oordeelde het Oberlandesgericht Hamburg op 10 december 2025 dat een voorbehoud in gewone taal niet machinaal leesbaar genoeg was voor deze download. In april 2026 schreef de KVAN, de vereniging van archivarissen in Nederland, dat de uitspraken tot nu toe van lagere rechters komen, zonder brede overeenstemming.
        """),
        mo.md(r"""
        **Afmelden met robots.txt.** Een robots.txt staat in de hoofdmap van een website, op `/robots.txt`, en bevat groepen regels. Elke groep begint met regels `User-agent:` met de namen van crawlers, en de regels `Disallow:` en `Allow:` geven het begin van de paden die deze crawlers niet, of wel, mogen ophalen. RFC 9309, de standaard van september 2022, zegt dat een crawler de groep volgt met de naam van de crawler erin, en de groep `*` alleen als geen groep de crawler noemt; binnen een groep wint de meest specifieke regel, het langste pad dat past. De standaard zegt ook dat deze regels geen vorm van toegangsautorisatie zijn: een crawler die het bestand negeert kan de pagina's nog steeds ophalen. Zo noemt een opt-out crawlers één voor één: GPTBot verzamelt data voor de training van OpenAI, CCBot crawlt voor Common Crawl, ClaudeBot verzamelt data voor de training van Anthropic, en Googlebot crawlt voor Google Search. Google-Extended is een naam zonder eigen crawler: een site die Google-Extended buitensluit blijft in Google Search, en vraagt Google om Gemini niet op de pagina's van de site te trainen. De KVAN zegt het zo: een opt-out voor ChatGPT is geen opt-out voor Anthropic. Naast robots.txt is er TDMRep, een protocol van een communitygroep van het W3C, om datamining per bestand voor te behouden.
        """),
        mo.md(r"""
        **De AI-verordening.** Sinds 2 augustus 2025 vraagt artikel 53 van de AI-verordening van de aanbieders van AI-modellen voor algemene doeleinden om een beleid dat het Unierecht over auteursrecht en naburige rechten naleeft, en dat opt-outs opspoort en respecteert, ook met de nieuwste technologieën, en om een openbare samenvatting van de content waarop het model getraind is, volgens een vast format van het AI-bureau. Bij data van het web noemt deze samenvatting de crawlers, de periode van verzamelen en de top 10% van de domeinen. Het AI-bureau kan deze plichten vanaf 2 augustus 2026 handhaven. In de praktijkcode van 10 juli 2025 beloven de ondertekenaars het volgende: crawlers die het bestand robots.txt lezen en volgen zoals RFC 9309 het beschrijft, geen omzeilde betaalmuren, en geen websites waarvan rechters of autoriteiten keer op keer inbreuk op auteursrecht vaststelden. Van 1 december 2025 tot 23 januari 2026 vroeg de Europese Commissie welke andere protocollen voor een opt-out zouden moeten tellen.
        """),
        mo.md(r"""
        **robots.txt in Python.** `import urllib.robotparser` haalt de module `robotparser` binnen uit het package `urllib`, dat bij Python hoort. `urllib.robotparser.RobotFileParser()` maakt een parser. De methode `.parse(lines)` leest een robots.txt als een lijst regels, en `text.splitlines()` knipt een tekst in deze lijst. Daarna geeft `.can_fetch(name, path)` `True` als de crawler met deze naam de pagina op dit pad mag ophalen, en `False` als de crawler dat niet mag. `C.ROBOTS` is de robots.txt van een nieuwssite, bedacht door de course, `C.AGENTS` bevat vijf echte namen van crawlers, en `C.PAGES` vier pagina's van de site.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **robots.txt** | roo-bots punt tee-iks-tee | een tekstbestand op een website dat crawlers vertelt welke pagina's een crawler mag bezoeken; het naleven ervan is een afspraak, geen technische barrière | `allowed(robots, agent, page)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden. De conclusie van een advocaat-generaal bindt het Hof van Justitie niet, en de uitspraken tot nu toe komen van lagere rechters. Voor de AI-verordening las de course de tekst op een site buiten de EU, en de pagina's van de Europese Commissie."),
        L.watch_out("Een robots.txt vraagt; het bestand doet niets op slot. Een crawler die het bestand negeert kan de pagina's nog steeds ophalen, en een opt-out in robots.txt geldt alleen voor de crawlers die de opt-out noemt, of voor alle crawlers met de groep `*`. De uitzonderingen gaan over de kopieën voor de datamining, niet over wat een model later teruggeeft."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te controleren of datamining op een website in de EU mag, zoals de course het vereenvoudigt:

    1. Heb je rechtmatige toegang, gratis op het web of via een abonnement, en niet via een illegale kopie of een omzeilde betaalmuur?
    2. Ben je een onderzoeksorganisatie of een erfgoedinstelling die aan datamining doet voor wetenschappelijk onderzoek? Dan staat artikel 3 het toe, met of zonder opt-out.
    3. Zo niet, heeft de rechthebbende zich afgemeld? Zoek in de robots.txt naar de naam van je crawler, en kijk naar andere machinaal leesbare signalen, zoals TDMRep.
    4. Bewaar de kopieën alleen zolang de datamining de kopieën nodig heeft.
    5. Ben je een aanbieder van een AI-model voor algemene doeleinden? Dan vraagt de AI-verordening om een beleid voor auteursrecht dat opt-outs respecteert, en om een openbare samenvatting van de content voor de training.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.ROBOTS` is de robots.txt van de nieuwssite. De cel haalt de module binnen en maakt een parser om `C.ROBOTS` te lezen. Daarna laat de cel de eerste drie regels en het aantal regels zien, vraagt de cel of CCBot en ClaudeBot /news/today mogen ophalen, en toont de cel de vijf crawlers. Voer de cel uit.
    """)
    return


@app.cell
def example_tdm():
    import urllib.robotparser

    _parser = urllib.robotparser.RobotFileParser()
    _parser.parse(C.ROBOTS.splitlines())
    print(C.ROBOTS.splitlines()[:3], len(C.ROBOTS.splitlines()))
    print(_parser.can_fetch("CCBot", "/news/today"))
    print(_parser.can_fetch("ClaudeBot", "/news/today"))
    print(C.AGENTS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.ROBOTS.splitlines()` geeft een lijst van `11` regels: eerst een regel commentaar, waar de parser overheen gaat, en dan `User-agent: GPTBot`. `_parser.can_fetch("CCBot", "/news/today")` geeft `False`: de eerste groep noemt CCBot en bevat `Disallow: /`, en `/` is het begin van elk pad. `_parser.can_fetch("ClaudeBot", "/news/today")` geeft `True`: geen groep noemt ClaudeBot, dus volgt ClaudeBot de groep `*`, en deze groep sluit alleen /account/ af. In Oefening 1 vraagt `allowed` de parser naar elke crawler en pagina; in Oefening 2 geeft `blocked` de crawlers zonder toestemming voor een pagina; in Oefening 3 zegt `may_mine` wanneer de uitzonderingen datamining toestaan.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_allowed():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Mag deze crawler de pagina ophalen?

        `allowed(robots, agent, page)` zegt of de crawler `agent` de pagina `page` mag ophalen volgens de robots.txt `robots`. De eerste regel, `import urllib.robotparser`, haalt de module binnen. In de functie maakt `parser = urllib.robotparser.RobotFileParser()` een parser, en `parser.parse(robots.splitlines())` laat de parser `robots` lezen als een lijst regels. Vervang de `...` door het antwoord van `parser` voor deze crawler en deze pagina.

        De check roept `allowed(C.ROBOTS, "GPTBot", "/news/today")` aan, en dat moet `False` geven. Daarna `allowed(C.ROBOTS, "Googlebot", "/news/today")`, dat `True` moet geven. Daarna meer gevallen, met /account/login, de pagina's van Google-Extended, een lege robots.txt, en een robots.txt zonder groep `*`, erbij.
        """),
        L.task("Laat `allowed` het antwoord van `parser` geven: mag `agent` de pagina `page` ophalen?"),
    ])
    return


@app.cell(hide_code=True)
def exercise_allowed():
    box_allowed = L.code_box("allowed", lines=7)
    box_allowed
    return (box_allowed,)


@app.cell(hide_code=True)
def check_allowed(box_allowed):
    result_allowed = L.check("allowed", box_allowed.value)
    result_allowed
    return (result_allowed,)


@app.cell(hide_code=True)
def hints_allowed():
    L.hints(
        "allowed",
        [
            "`parser` heeft de robots.txt al gelezen. De methode `can_fetch` krijgt de naam van een crawler en een pagina, in deze volgorde, en geeft `True` of `False`: welke twee namen van je functie geef je mee, `agent` en `page`?",
            "Controleer met de hand met `C.ROBOTS`: de eerste groep noemt GPTBot en bevat `Disallow: /`, dus mag GPTBot geen enkele pagina van de site ophalen, ook /news/today niet. De check verwacht dus `False`.",
            "`    return parser.can_fetch(___, ___)`",
        ],
        why="`parser.can_fetch(agent, page)` vraagt de parser of de crawler `agent` de pagina `page` mag ophalen, volgens de groepen en regels in de robots.txt. De check laat eerst gevallen zien waarin de crawler GPTBot is, zonder toegang tot enige pagina, of Googlebot op een pagina die de groep `*` openlaat, zodat naar de startpagina vragen alleen pas bij de andere gevallen fout gaat, zoals bij `allowed(C.ROBOTS, \"ClaudeBot\", \"/account/login\")`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_blocked():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke crawlers moeten buiten blijven?

        `blocked(robots, agents, page)` geeft de crawlers uit de lijst `agents` zonder toestemming voor de pagina `page` volgens de robots.txt `robots`, in de volgorde van `agents`. `allowed` is gegeven: de oplossing van de course voor Oefening 1. Vervang de `...` door een list comprehension met elke crawler waarvoor `allowed` nee zegt.

        De check roept `blocked(C.ROBOTS, ["GPTBot", "Googlebot"], "/news/today")` aan, en dat moet `["GPTBot"]` geven. Daarna `blocked(C.ROBOTS, ["Googlebot", "Google-Extended"], "/news/today")`, dat `["Google-Extended"]` moet geven. Daarna meer gevallen, met alle vijf crawlers uit `C.AGENTS` op elke pagina, een robots.txt waarin alles mag, en een lege lijst, erbij.
        """),
        L.task("Laat `blocked` op volgorde elke crawler uit `agents` geven zonder toestemming voor `page`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blocked():
    box_blocked = L.code_box("blocked", lines=3)
    box_blocked
    return (box_blocked,)


@app.cell(hide_code=True)
def check_blocked(box_blocked):
    result_blocked = L.check("blocked", box_blocked.value)
    result_blocked
    return (result_blocked,)


@app.cell(hide_code=True)
def hints_blocked():
    L.hints(
        "blocked",
        [
            "Een comprehension kan door elke `agent` uit `agents` gaan en de `agent` houden met een `if`. `allowed(robots, agent, page)` is `True` als de crawler de pagina mag ophalen: welk woord zet je vooraan, zodat de comprehension juist de crawlers zonder toestemming houdt?",
            "Controleer met de hand met `[\"GPTBot\", \"Googlebot\"]` op /news/today: GPTBot mag geen enkele pagina ophalen, en Googlebot volgt de groep `*`, en deze groep sluit alleen /account/ af. De check verwacht dus `[\"GPTBot\"]`.",
            "`    return [agent for agent in ___ if ___ allowed(robots, agent, ___)]`",
        ],
        why="`[agent for agent in agents if not allowed(robots, agent, page)]` houdt op volgorde elke crawler uit `agents` zonder toestemming voor `page`. De check laat eerst gevallen zien waarin in elke lijst één crawler geblokkeerd is, zodat een `for` met meteen de eerste geblokkeerde crawler als antwoord alleen pas bij de andere gevallen fout gaat, zoals bij `blocked(C.ROBOTS, C.AGENTS, \"/news/today\")`, met drie geblokkeerde crawlers.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_may_mine():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Staan de uitzonderingen de datamining toe?

        `may_mine(who, lawful, opted_out)` zegt of de uitzonderingen van de EU de datamining toestaan, zoals de course de uitzonderingen vereenvoudigt. `who` is `"research"` voor een onderzoeksorganisatie of erfgoedinstelling die aan datamining doet voor wetenschappelijk onderzoek, en `"company"` voor alle anderen. `lawful` is `True` bij rechtmatige toegang tot de werken, en `opted_out` is `True` als de rechthebbende zich op een machinaal leesbare manier afmeldde. Vervang de `...` door een voorwaarde: rechtmatige toegang, en dan onderzoek, of geen opt-out.

        De check roept `may_mine("company", True, False)` aan, en dat moet `True` geven. Daarna `may_mine("company", True, True)`, dat `False` moet geven. Daarna meer gevallen, met onderzoek met en zonder rechtmatige toegang, en met en zonder opt-out, erbij.
        """),
        L.task("Laat `may_mine` alleen `True` geven met rechtmatige toegang, en dan voor onderzoek, of zonder opt-out."),
    ])
    return


@app.cell(hide_code=True)
def exercise_may_mine():
    box_may_mine = L.code_box("may_mine", lines=3)
    box_may_mine
    return (box_may_mine,)


@app.cell(hide_code=True)
def check_may_mine(box_may_mine):
    result_may_mine = L.check("may_mine", box_may_mine.value)
    result_may_mine
    return (result_may_mine,)


@app.cell(hide_code=True)
def hints_may_mine():
    L.hints(
        "may_mine",
        [
            "Beide artikelen vragen om rechtmatige toegang, dus moet `lawful` in elk geval `True` zijn. Daarna mag onderzoek met of zonder opt-out, en een bedrijf alleen als `opted_out` `False` is: hoe verbind je `lawful`, `who` en `opted_out` met `and`, `or` en `not`?",
            "Controleer met de hand met `may_mine(\"company\", True, True)`: het bedrijf heeft rechtmatige toegang, de rechthebbende meldde zich af, en een bedrijf is geen onderzoeksorganisatie. De check verwacht dus `False`.",
            "`    return ___ and (who == ___ or not ___)`",
        ],
        why="`lawful and (who == \"research\" or not opted_out)` is `False` zonder rechtmatige toegang, en met rechtmatige toegang `True` voor onderzoek en voor iedereen zonder opt-out. De check laat eerst gevallen zien waarin een bedrijf met rechtmatige toegang aan datamining doet, zodat onderzoek zonder rechtmatige toegang laten doorgaan alleen pas bij de andere gevallen fout gaat, zoals bij `may_mine(\"research\", False, False)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een universiteit en een gesloten site

    Een universiteit wil de taal van Nederlands nieuws onderzoeken.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een Nederlandse universiteit wil aan datamining doen op de artikelen van een nieuwssite, voor een onderzoek naar politieke taal. De universiteit betaalt voor een abonnement, en de robots.txt van de site sluit elke crawler buiten. Houdt deze opt-out de universiteit tegen, volgens de uitzonderingen van de EU voor tekst- en datamining?",
        options={
            "right": "Nee: bij wetenschappelijk onderzoek met rechtmatige toegang telt een opt-out niet",
            "binds": "Ja: een opt-out in robots.txt bindt iedereen die aan datamining doet",
            "subscription": "Ja: een abonnement geeft het recht om te lezen, niet het recht op datamining",
            "fairuse": "Nee, want onderzoek is fair use, en fair use beslist voor elke site op de servers van een Amerikaans bedrijf, waar de lezers ook wonen",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 3 mogen onderzoeksorganisaties aan datamining doen op werken waartoe de organisaties rechtmatige toegang hebben, voor wetenschappelijk onderzoek, en een opt-out kan dat niet wegnemen. Wat zou er veranderen voor een bedrijf met dezelfde datamining, om een model te trainen en te verkopen?",
            "binds": "Een opt-out bindt wie aan datamining doet onder artikel 4, niet onderzoeksorganisaties onder artikel 3. Welk artikel geldt voor een universiteit met datamining voor een onderzoek?",
            "subscription": "Een abonnement is rechtmatige toegang, en rechtmatige toegang is waar beide artikelen om vragen. Wat zegt artikel 3 over een opt-out?",
            "fairuse": "Fair use is een rechtsleer uit het Amerikaanse recht, en een Nederlandse universiteit met datamining in de EU valt onder de uitzonderingen van de EU. Welk artikel geldt voor onderzoek?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Fair use in de VS, en output die kopieert](/course/open/law-fair-use?lang=nl) wogen twee Amerikaanse rechters vier factoren af; de EU heeft in plaats daarvan twee uitzonderingen voor tekst- en datamining, en een opt-out voor iedereen behalve onderzoek. In [Code uit modules gebruiken](/course/open/py-imports?lang=nl) haalde `import` de modules `math` en `random` binnen; hier haalde `import urllib.robotparser` een parser voor robots.txt binnen, meegeleverd met Python. Met je `allowed` mogen GPTBot en CCBot geen enkele pagina van de nieuwssite ophalen, terwijl ClaudeBot de groep `*` volgt, want de site noemt ClaudeBot nergens. Met je `blocked` moeten drie van de vijf crawlers buiten /news/today blijven. Met je `may_mine` mag onderzoek met rechtmatige toegang aan datamining doen, wat de opt-out ook zegt, en een bedrijf alleen zonder opt-out. Sinds 2 augustus 2025 vraagt de AI-verordening van de aanbieders van AI-modellen voor algemene doeleinden om deze opt-outs te respecteren, en om een samenvatting te publiceren van de content waarop het model getraind is. In *Van wie is wat een AI maakt?* zie je wie de eigenaar is van wat er uit een model komt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_allowed, result_blocked, result_may_mine):
    L.wrap_up(result_allowed, result_blocked, result_may_mine, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
