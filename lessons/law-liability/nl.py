# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-liability. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-liability", "nl")
    C = L.checks   # covered, in_time en presumed, de claims, de tijdlijnen, het bewijs, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_anonymous():
    quick_anonymous = L.choice(
        "quick-anonymous",
        question="Een language model is getraind op persoonsgegevens. Uit het model zelf valt niets te halen, terwijl de antwoorden soms persoonsgegevens geven. Is het model anoniem volgens de EDPB?",
        options={
            "right": "Nee: beide kansen moeten verwaarloosbaar zijn",
            "yes": "Ja: er valt niets uit te halen",
            "numbers": "Ja: een model bevat alleen getallen",
            "policy": "Alleen als het bedrijf dat in de privacyverklaring zegt, want de EDPB laat dat oordeel aan het bedrijf zelf over",
        },
        correct="right",
        why={
            "right": "Goed: volgens Advies 28/2024 moeten de kans om persoonsgegevens uit het model te halen en de kans om persoonsgegevens via vragen te krijgen allebei verwaarloosbaar zijn. Wie betaalt als zulke antwoorden iemand schade doen?",
            "yes": "Extractie is alleen de eerste voorwaarde van de EDPB; wat er uit de antwoorden komt, telt ook. Wat vraagt de tweede voorwaarde? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
            "numbers": "Dat is het standpunt van de discussienota uit Hamburg, niet van de EDPB: volgens de EDPB kan een model dat op persoonsgegevens getraind is, nog persoonsgegevens bevatten. Wat vraagt de EDPB? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
            "policy": "Volgens de EDPB beoordelen de toezichthouders de anonimiteit per geval, niet het bedrijf. Wat zijn de twee voorwaarden? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
        },
    )
    quick_anonymous
    return (quick_anonymous,)


@app.cell(hide_code=True)
def quick_check_overturned():
    quick_overturned = L.choice(
        "quick-overturned",
        question="In december 2024 legde de Italiaanse Garante OpenAI een boete op van 15 miljoen euro. Wat was er in 2026 met deze boete gebeurd?",
        options={
            "paid": "OpenAI betaalde de boete helemaal",
            "right": "Een rechter wees het beroep van OpenAI toe",
            "warning": "De Garante maakte er een waarschuwing van",
            "office": "De boete ging naar het AI Office, dat nu elke boete voor makers van AI-modellen voor algemene doeleinden afhandelt",
        },
        correct="right",
        why={
            "right": "Goed: in 2026 wees de rechtbank van Rome het beroep tegen het besluit van de Garante toe. Een boete is een besluit van een toezichthouder, en een rechter kan de boete vernietigen. Kan een rechter een bedrijf ook laten betalen aan iemand, voor wat de chatbot van het bedrijf zei?",
            "paid": "In 2026 wees de rechtbank van Rome het beroep van OpenAI tegen de boete toe. Wat kan een rechter met het besluit van een toezichthouder doen? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
            "warning": "De boete bleef een besluit van de Garante tot OpenAI in beroep ging, en in 2026 wees de rechtbank van Rome dat beroep toe. Wat besliste de rechter? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
            "office": "Het AI Office handhaaft de AI Act, niet de AVG, en de boete bleef een besluit van de Garante tot een rechter de boete vernietigde. Welke rechter? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
        },
    )
    quick_overturned
    return (quick_overturned,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl) zag je hoe toezichthouders bedrijven beboeten voor wat de bedrijven met persoonsgegevens doen. Een boete gaat naar de staat, niet naar de mensen met schade. De vraag is een andere als een chatbot een klant een fout antwoord geeft, of als een advocaat door een chatbot verzonnen uitspraken indient: wie betaalt de schade? Rechters geven daar per geval antwoord op, en in de EU geldt een nieuwe wet over gebrekkige producten voor producten die na 9 december 2026 op de markt komen, een week na de datum van deze les. In deze les schrijf je functies om een claim volgens deze wet na te gaan: telt de schade mee, komt de claim op tijd, en vermoedt een rechter het gebrek?

    **Een voorbeeld uit het dagelijks leven.** Noemt een verkoper je een verkeerde prijs, dan spreek je de winkel aan, niet de verkoper. Vat een nieuwe broodrooster vlam, dan kun je naar de maker stappen zonder te bewijzen dat iemand onzorgvuldig was. Bij AI komen dezelfde twee vragen terug: wie staat in voor wat een systeem zegt, en wie betaalt als een product gebrekkig is?
    """)
    return


@app.cell(hide_code=True)
def predict_moffatt():
    guess_moffatt = L.guess(
        "moffatt",
        question="De chatbot van een luchtvaartmaatschappij vertelde een klant dat een rouwtarief na de vlucht aan te vragen was, binnen 90 dagen. De eigen pagina van de luchtvaartmaatschappij zei dat het niet kon. Voor een tribunaal voerde de maatschappij aan dat de chatbot een aparte juridische entiteit was, verantwoordelijk voor de eigen handelingen. Wat besliste het tribunaal? Antwoord voordat je verder leest.",
        options={
            "nobody": "Niemand betaalt: een chatbot kun je niet aanklagen",
            "right": "De maatschappij betaalt: de chatbot hoort bij de website",
            "maker": "De bouwer van de chatbot betaalt",
            "page": "De klant krijgt niets, want de eigen pagina van de maatschappij gaf de juiste regel, en een klant moet de regels lezen",
        },
        reveal="**De maatschappij betaalt.** Op 14 februari 2024 noemde het Civil Resolution Tribunal van British Columbia in Moffatt tegen Air Canada het argument van de maatschappij opmerkelijk, en schreef dat een chatbot weliswaar een interactief deel heeft, maar gewoon een deel van de website van Air Canada blijft. Air Canada moest 650,88 dollar schadevergoeding betalen, en met rente en kosten 812,02 dollar in totaal. In Oefening 1 zie je waarom de nieuwe Europese richtlijn deze schade niet gedekt zou hebben.",
    )
    guess_moffatt
    return (guess_moffatt,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Aansprakelijkheid.** Aansprakelijkheid is de wettelijke plicht om schade te vergoeden: schade door jou, of schade waarvoor je verantwoordelijk bent. Vaak hoort er schuld bij: iemand was onzorgvuldig, en de benadeelde moet dat bewijzen. Sommige regels vragen geen schuld: een maker betaalt voor een gebrekkig product, ook als niemand onzorgvuldig was. Bij AI is de vraag wie betaalt als een systeem iemand schade doet: het bedrijf dat het systeem gebruikt, de persoon die erop vertrouwt, of de maker. Drie rechtszaken geven drie antwoorden.

        **Het bedrijf staat in voor de chatbot.** Een klant vroeg de chatbot op de website van Air Canada naar rouwtarieven. De chatbot antwoordde dat het tarief achteraf aan te vragen was, binnen 90 dagen na de datum van het ticket. De eigen pagina van de maatschappij zei het omgekeerde: het rouwbeleid geldt niet voor verzoeken na de reis. De maatschappij weigerde het geld terug te geven, en voerde voor het Civil Resolution Tribunal van British Columbia aan dat de chatbot zelf verantwoordelijk was voor de eigen handelingen. Het tribunaal ging daar niet in mee: het hoort voor Air Canada duidelijk te zijn dat Air Canada verantwoordelijk is voor alle informatie op de eigen website. De maatschappij moest redelijke zorg betrachten om de chatbot juiste antwoorden te laten geven, en deed dat niet: een onzorgvuldige, onjuiste mededeling, in het recht van British Columbia negligent misrepresentation. Op 14 februari 2024 moest de maatschappij 812,02 dollar betalen, schadevergoeding, rente en kosten inbegrepen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De gebruiker staat in voor de controle.** In 2023 dienden twee advocaten in New York een processtuk in, in een rechtszaak tegen de luchtvaartmaatschappij Avianca, met zes rechterlijke uitspraken erin. ChatGPT had de uitspraken verzonnen: de uitspraken bestonden niet. De advocaten bleven bij de uitspraken, ook na vragen van de rechter, en op 22 juni 2023 oordeelde rechter P. Kevin Castel van de federale rechtbank in New York dat de advocaten te kwader trouw hadden gehandeld. De twee advocaten en het kantoor moesten samen een boete van 5.000 dollar betalen, en de cliënt en elke rechter met een naam onder een nepuitspraak een brief schrijven. De rechter gaf het hulpmiddel niet de schuld: aan het gebruik van een betrouwbaar AI-hulpmiddel is op zich niets mis. Wel zijn advocaten volgens de bestaande regels de poortwachters van de juistheid van wat de advocaten indienen: wie een processtuk ondertekent, staat in voor de inhoud.
        """),
        mo.md(r"""
        **De maker, en een claim wegens smaad.** Een journalist plakte delen van een rechtszaak in ChatGPT en vroeg om een samenvatting. ChatGPT antwoordde dat Mark Walters beschuldigd werd van verduistering van geld van de Second Amendment Foundation, terwijl Walters nooit partij was in deze zaak. Binnen ongeveer anderhalf uur ontdekte de journalist dat het antwoord niet klopte, en publiceerde niets. Walters daagde OpenAI wegens smaad voor de rechter, en in mei 2025 gaf een rechtbank in Gwinnett County, Georgia, OpenAI gelijk, om drie losse redenen. Een redelijke lezer in de plaats van de journalist kon het antwoord niet als feit opvatten, en de waarschuwingen van ChatGPT wogen mee. Walters toonde geen nalatigheid van OpenAI aan, en als publiek figuur ook geen actual malice: alleen weten dat een fout mogelijk is volstaat bij lange na niet. En Walters leed geen schade. De rechtsgeleerde Eugene Volokh schreef dat de uitspraak sterk aan de feiten van de zaak hangt: een andere zaak kan anders aflopen.
        """),
        mo.md(r"""
        **Een nieuwe wet voor gebrekkige producten.** In de EU trad de nieuwe Productaansprakelijkheidsrichtlijn, Richtlijn (EU) 2024/2853, op 8 december 2024 in werking, als opvolger van een richtlijn uit 1985. De richtlijn geldt voor producten die na 9 december 2026 op de markt komen. Een maker betaalt voor schade door een gebrekkig product zonder dat schuld bewezen hoeft te worden, en de nieuwe richtlijn telt software als product: een chatbot of een ander AI-systeem dat als software verkocht wordt, valt eronder. Een product is gebrekkig als het niet de veiligheid biedt waarop iemand mag rekenen, of niet de veiligheid volgens het Europese of nationale recht. Volgens de samenvatting van het Europees Parlement telt als schade: dood of lichamelijk letsel, ook medisch erkende schade aan de psychische gezondheid, schade aan spullen, en het vernietigen of beschadigen van data die niet voor het werk gebruikt worden. Alleen financiële schade staat niet in dat rijtje, en gratis opensourcesoftware valt erbuiten als de software buiten een commerciële activiteit ontwikkeld of geleverd is. `C.COVERED` bevat in de course de vier soorten schade, `C.CLAIMS` bevat acht claims met de keys `"name"`, `"damage"` en `"free_open"`, en in Oefening 1 gaat `covered(claim, kinds)` een claim na.

        Een claim moet binnen 10 jaar komen nadat het product op de markt kwam, of binnen 25 jaar als de klachten van lichamelijk letsel volgens medisch bewijs traag opkomen. `C.TIMELINES` bevat acht claims met de keys `"name"`, `"placed"`, `"claimed"` en `"slow"`, in hele jaren, en in Oefening 2 gaat `in_time(claim)` de termijn na.

        De benadeelde moet het gebrek, de schade en het verband ertussen bewijzen, en bij een complex AI-systeem kan het gebrek moeilijk te bewijzen zijn. In sommige gevallen vermoedt de rechter het gebrek: als het product verplichte veiligheidseisen breekt, en als het product een duidelijke storing vertoont bij redelijkerwijs te verwachten gebruik. Is het gebrek uiterst moeilijk te bewijzen, dan mag een rechter genoegen nemen met bewijs dat een gebrek waarschijnlijk is, en de course telt dat ook als een vermoed gebrek. Een rechter kan de maker ook bevelen om bewijs te tonen. `C.EVIDENCE` bevat acht claims met de keys `"name"`, `"unsafe"`, `"obvious"`, `"hard"` en `"likely"`, en in Oefening 3 geeft `presumed(claim)` of de rechter het gebrek vermoedt.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **aansprakelijkheid** | AAN-spraa-ke-lijk-heid | de wettelijke plicht om schade te vergoeden die je hebt veroorzaakt of waarvoor je verantwoordelijk bent; bij AI is de vraag wie betaalt als een AI-systeem iemand schade doet, zoals de maker, de gebruiksverantwoordelijke of de gebruiker | `covered(claim, kinds)` |
        | **Productaansprakelijkheidsrichtlijn** | pro-DUKT-aan-spraa-ke-lijk-heids-richt-lijn | de Europese richtlijn (2024/2853) waardoor producenten moeten betalen voor schade door gebrekkige producten, zonder dat schuld bewezen hoeft te worden; de nieuwe versie telt ook software als product | `C.COVERED` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden. De drie zaken komen uit Canada en de Verenigde Staten, en elke zaak draaide om de eigen feiten: een rechter in de EU kan anders beslissen. Voor de richtlijn las de course de samenvattingen van het Europees Parlement, niet de tekst van de richtlijn zelf, en de course vereenvoudigt de richtlijn: de richtlijn heeft meer regels dan de drie oefeningen laten zien."),
        L.watch_out("De richtlijn gaat over gebrekkige producten en over schade aan mensen, aan spullen en aan privédata. De richtlijn geldt niet voor een fout antwoord dat iemand alleen geld kost, zoals bij Moffatt: dan beslissen andere regels, zoals de regels over contracten en over onzorgvuldige mededelingen, en deze regels verschillen per land."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om na te gaan wie betaalt als AI het mis heeft, zoals de course het vereenvoudigt:

    1. Van wie is de fout: van het systeem van een bedrijf, van iemand met vertrouwen in een hulpmiddel, of van de maker van het hulpmiddel?
    2. Een bedrijf staat in voor wat de chatbot van het bedrijf klanten vertelt, net als voor de rest van de website.
    3. Iemand met een handtekening onder een stuk staat in voor de controle ervan, welk hulpmiddel de tekst ook schreef.
    4. Volgens de nieuwe richtlijn: telt de schade mee, en is de software geen gratis open source buiten een commerciële activiteit?
    5. Komt de claim binnen 10 jaar nadat het product op de markt kwam, of binnen 25 jaar bij traag letsel?
    6. Vermoedt de rechter het gebrek, of moet de benadeelde het gebrek bewijzen?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.CLAIMS` bevat acht claims voor schade door een product dat na 9 december 2026 op de markt kwam, bedacht door de course: `"name"` bevat het product, `"damage"` het soort schade, en `"free_open"` is `True` bij gratis opensourcesoftware buiten een commerciële activiteit. `C.COVERED` bevat de vier soorten schade die de richtlijn dekt. Voer de cel uit.
    """)
    return


@app.cell
def example_liability():
    _claim = C.CLAIMS[1]
    print(_claim)
    print(_claim["damage"] in C.COVERED, not _claim["free_open"])
    print(2042 - 2028, 2042 - 2028 <= 10)
    print(True or False and False, (True or False) and False)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.CLAIMS[1]` is de klantenservicechatbot: het foute antwoord kostte alleen geld, net als bij Moffatt. `in` vraagt of een waarde in een lijst staat: `"money"` staat niet in `C.COVERED`, en de tweede regel begint met `False`; `not` maakt van de `False` van `"free_open"` een `True`. De derde regel haalt 2028 af van 2042, met `14` jaar als uitkomst, en `<=` vraagt of dat hoogstens 10 is: `False`. Op de laatste regel past Python eerst `and` toe en pas daarna `or`: `True or False and False` is `True or False`, en dat is `True`, terwijl de haakjes in `(True or False) and False` eerst `or` laten uitrekenen, met `False` als uitkomst. In Oefening 1 schrijf je `covered`, in Oefening 2 `in_time`, en in Oefening 3 `presumed`.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Valt de claim onder de richtlijn?

        `covered(claim, kinds)` geeft `True` als de claim `claim` onder de nieuwe Productaansprakelijkheidsrichtlijn valt, en anders `False`. `claim` is een dictionary zoals in `C.CLAIMS`: `claim["damage"]` bevat het soort schade, en `claim["free_open"]` is `True` bij gratis opensourcesoftware buiten een commerciële activiteit. `kinds` is een lijst van de soorten schade die meetellen, zoals `C.COVERED`. Vervang de `...` door een expressie die alleen `True` geeft als de schade in `kinds` staat en de software geen gratis open source buiten een commerciële activiteit is.

        De check roept `covered(C.CLAIMS[0], C.COVERED)` aan, en dat moet `True` geven. Daarna `covered(C.CLAIMS[1], C.COVERED)`, dat `False` moet geven, en `covered(C.CLAIMS[3], C.COVERED)`, dat `True` moet geven. Daarna meer gevallen, met alle acht claims uit `C.CLAIMS` erbij, en drie met `C.NOT_COVERED` als lijst.
        """),
        L.task("Laat `covered` alleen `True` geven als de schade in `kinds` staat en de software geen gratis open source buiten een commerciële activiteit is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=3)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "`claim[\"damage\"]` bevat het soort schade, en `in` vraagt of het soort schade in de lijst `kinds` staat. `claim[\"free_open\"]` is `True` of `False`, en `not` maakt van het een het ander: welk woord verbindt twee delen als beide delen waar moeten zijn?",
            "Controleer met de hand met `covered(C.CLAIMS[5], C.COVERED)`, de hobbycode voor een drone: de schade is aan spullen, en dat telt mee, terwijl de code gratis open source is, buiten een commerciële activiteit geleverd. De richtlijn laat de code buiten beschouwing. De check verwacht dus `False`.",
            "`    return claim[___] in ___ and not claim[___]`",
        ],
        why="`claim[\"damage\"] in kinds and not claim[\"free_open\"]` vraagt beide: de schade telt mee, en de software valt niet buiten de richtlijn. De check laat eerst gevallen zien waarin geen software gratis open source is, zodat `not claim[\"free_open\"]` weglaten alleen pas bij de andere gevallen fout gaat, zoals bij de hobbycode voor een drone.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_in_time():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Op tijd?

        `in_time(claim)` geeft `True` als de claim `claim` volgens de richtlijn op tijd komt, en `False` als de claim te laat komt. `claim` is een dictionary zoals in `C.TIMELINES`: `claim["placed"]` bevat het jaar waarin het product op de markt kwam, `claim["claimed"]` het jaar van de claim, en `claim["slow"]` is `True` als de klachten van het letsel volgens medisch bewijs traag opkomen. De startcode zet `limit` op `10` jaar, of op `25` bij traag letsel. Vervang de `...` door een vergelijking die `True` geeft als het aantal jaar tussen de twee hoogstens `limit` is.

        De check roept `in_time(C.TIMELINES[0])` aan, en dat moet `True` geven. Daarna `in_time(C.TIMELINES[1])`, dat `False` moet geven, en `in_time(C.TIMELINES[4])`, dat `False` moet geven. Daarna meer gevallen, met alle acht claims uit `C.TIMELINES` erbij.
        """),
        L.task("Geef de vergelijking: het aantal jaar tussen `claim[\"placed\"]` en `claim[\"claimed\"]` is hoogstens `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_time():
    box_in_time = L.code_box("in_time", lines=6)
    box_in_time
    return (box_in_time,)


@app.cell(hide_code=True)
def check_in_time(box_in_time):
    result_in_time = L.check("in_time", box_in_time.value)
    result_in_time
    return (result_in_time,)


@app.cell(hide_code=True)
def hints_in_time():
    L.hints(
        "in_time",
        [
            "`claim[\"claimed\"]` en `claim[\"placed\"]` zijn jaartallen, en `-` geeft het aantal jaar ertussen. `<=` vraagt of een getal hoogstens een ander getal is, zoals `limit`: welk jaartal haal je van welk af?",
            "Controleer met de hand met `in_time(C.TIMELINES[2])`, de app van een insulinepomp: in 2027 op de markt, een claim in 2048, en traag letsel. Dat is 21 jaar, en de termijn is 25. De check verwacht dus `True`.",
            "`    return claim[___] - claim[___] <= ___`",
        ],
        why="`claim[\"claimed\"] - claim[\"placed\"] <= limit` vergelijkt het aantal jaar tussen de twee met de termijn uit de startcode. De check laat eerst gevallen zien waarin geen traag letsel na meer dan 10 en hoogstens 25 jaar komt, zodat een termijn van 10 voor elke claim alleen pas bij de andere gevallen fout gaat, zoals bij de app van een insulinepomp.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_presumed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Vermoed of niet?

        `presumed(claim)` geeft `True` als een rechter het gebrek vermoedt, in de drie gevallen van de course, en `False` als de benadeelde het gebrek moet bewijzen. `claim` is een dictionary zoals in `C.EVIDENCE`: `claim["unsafe"]` is `True` als het product verplichte veiligheidseisen breekt, `claim["obvious"]` als het product een duidelijke storing vertoont bij normaal gebruik, `claim["hard"]` als het gebrek uiterst moeilijk te bewijzen is, en `claim["likely"]` als de benadeelde laat zien dat een gebrek waarschijnlijk is. Vervang de `...` door een expressie die `True` geeft in elk van de drie gevallen: het product breekt veiligheidsregels, of het product heeft een duidelijke storing, of het gebrek is moeilijk te bewijzen en waarschijnlijk.

        De check roept `presumed(C.EVIDENCE[0])` aan, en dat moet `True` geven. Daarna `presumed(C.EVIDENCE[4])`, dat `False` moet geven, en `presumed(C.EVIDENCE[1])`, dat `True` moet geven. Daarna meer gevallen, met alle acht claims uit `C.EVIDENCE` erbij.
        """),
        L.task("Geef de drie gevallen: gebroken veiligheidsregels, een duidelijke storing, of een gebrek dat moeilijk te bewijzen en waarschijnlijk is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_presumed():
    box_presumed = L.code_box("presumed", lines=3)
    box_presumed
    return (box_presumed,)


@app.cell(hide_code=True)
def check_presumed(box_presumed):
    result_presumed = L.check("presumed", box_presumed.value)
    result_presumed
    return (result_presumed,)


@app.cell(hide_code=True)
def hints_presumed():
    L.hints(
        "presumed",
        [
            "`claim[\"unsafe\"]`, `claim[\"obvious\"]`, `claim[\"hard\"]` en `claim[\"likely\"]` zijn `True` of `False`. Eén geval is genoeg, en `or` verbindt de gevallen; het derde geval vraagt twee dingen tegelijk: welk woord verbindt deze twee? Python past dat woord eerder toe dan `or`.",
            "Controleer met de hand met `presumed(C.EVIDENCE[2])`, de diagnose-app: geen gebroken veiligheidsregels en geen duidelijke storing, wel een gebrek dat moeilijk te bewijzen is, en de benadeelde laat zien dat het gebrek waarschijnlijk is. Het derde geval klopt. De check verwacht dus `True`.",
            "`    return claim[___] or claim[___] or claim[___] ___ claim[___]`",
        ],
        why="`claim[\"unsafe\"] or claim[\"obvious\"] or claim[\"hard\"] and claim[\"likely\"]` geeft `True` in elk van de drie gevallen, want Python past eerst `and` toe en pas daarna `or`. De check laat eerst gevallen zien waarin geen gebrek zowel moeilijk te bewijzen als waarschijnlijk is, zodat het derde geval weglaten alleen pas bij de andere gevallen fout gaat, zoals bij de diagnose-app.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een processtuk van een chatbot

    De rechter in de zaak Mata gaf niet het hulpmiddel de schuld, wel de mensen die het hulpmiddel gebruikten.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een advocaat dient een processtuk in met door een chatbot verzonnen uitspraken, en ondertekent het stuk zonder controle. Wie moet zich bij de rechter verantwoorden voor de nepuitspraken?",
        options={
            "maker": "De maker van de chatbot, volgens de Productaansprakelijkheidsrichtlijn",
            "right": "De advocaat met de handtekening, en het kantoor",
            "nobody": "Niemand: een machine maakte de fout",
            "client": "De cliënt, want een rechter houdt altijd de partij in een rechtszaak verantwoordelijk voor wat de advocaten indienen, wie de tekst ook schreef",
        },
        correct="right",
        why={
            "right": "Goed: in Mata tegen Avianca gaf de rechter de twee advocaten en het kantoor een boete van 5.000 dollar, en schreef dat advocaten volgens de bestaande regels poortwachters zijn van de juistheid van de processtukken. Wat zou jij nagaan voordat je iets ondertekent dat een chatbot schreef?",
            "maker": "De richtlijn gaat over schade aan mensen, spullen en privédata door een gebrekkig product, en een boete van een rechter is geen van drieën; in de zaak Mata keek de rechter naar wie tekende. Wie controleert een processtuk?",
            "nobody": "De rechter in de zaak Mata gaf het hulpmiddel niet de schuld: iemand ondertekende het processtuk, en wie tekent, staat in voor het stuk. Wie tekende?",
            "client": "In de zaak Mata kregen de advocaten en het kantoor de boete, en moesten de advocaten de cliënt een brief schrijven. Wie ondertekende het processtuk?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl) zag je hoe toezichthouders bedrijven beboeten; hier zag je wie de mensen met schade betaalt. Een bedrijf staat in voor wat de chatbot van het bedrijf zegt, zoals Air Canada in de zaak Moffatt; een advocaat staat in voor de controle van een processtuk, zoals in de zaak Mata; en een maker is niet voor elk fout antwoord aansprakelijk, zoals de zaak Walters liet zien. Met je `covered` vallen vier van de acht claims uit `C.CLAIMS` onder de nieuwe richtlijn: de robotmaaier, de slimme thermostaat, de app voor fotoback-ups en de gezelschapschatbot. Met je `in_time` komen vijf van de acht claims uit `C.TIMELINES` op tijd, en komen de software van een e-bike, de fitnesstracker en de babyfoon te laat. Met je `presumed` vermoedt de rechter het gebrek bij vier van de acht claims uit `C.EVIDENCE`. In *AI voor de rechter: de rechtszaken over auteursrecht* zie je de rechtszaken over de werken waarop AI-modellen getraind worden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_covered, result_in_time, result_presumed):
    L.wrap_up(result_covered, result_in_time, result_presumed, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
