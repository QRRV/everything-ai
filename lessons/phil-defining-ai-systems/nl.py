# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-defining-ai-systems. Route: course/route/lessen/mens.yaml. Checks, de tabel met systemen, het logboek met ochtenden en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-defining-ai-systems", "nl")
    C = L.checks   # de tabel met systemen van de les, het logboek met ochtenden en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Drie stromingen: symbolen, statistiek en netwerken](/course/open/phil-tribes?lang=nl), en een over [Functies](/course/open/py-functions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tribes():
    quick_tribes = L.choice(
        "quick-tribes",
        question="Een programma voor belastingaangiftes volgt als-danregels die belastingexperts opschreven. Bij welke van de drie stromingen hoort het programma?",
        options={
            "statistics": "Statistische AI, omdat een aangifte vol getallen staat",
            "right": "Symbolische AI, omdat de kennis bestaat uit regels die mensen kunnen lezen",
            "networks": "Connectionisme, omdat de regels met elkaar verbonden zijn",
            "none": "Geen van de drie: regels die mensen zelf opschreven, horen helemaal niet bij AI",
        },
        correct="right",
        why={
            "right": "Regels en feiten die mensen kunnen lezen, zijn de inzet van symbolische AI. Een andere vraag is of de wet zo'n programma ook als AI-systeem telt: de vraag van deze les.",
            "statistics": "Getallen in de data maken nog geen stroming; het gaat erom waar de kennis vandaan komt, en hier komt de kennis uit regels die experts schreven. Welke stroming werkt met zulke regels? Zie [Drie stromingen: symbolen, statistiek en netwerken](/course/open/phil-tribes?lang=nl).",
            "networks": "Het connectionisme leert weights uit voorbeelden, en niemand schrijft de kennis op als regels. Welke stroming werkt met regels die mensen kunnen lezen? Zie [Drie stromingen: symbolen, statistiek en netwerken](/course/open/phil-tribes?lang=nl).",
            "none": "In de geschiedenis van AI zijn regels die mensen opschreven het hart van een van de drie stromingen. Van welke? Zie [Drie stromingen: symbolen, statistiek en netwerken](/course/open/phil-tribes?lang=nl).",
        },
    )
    quick_tribes
    return (quick_tribes,)


@app.cell(hide_code=True)
def quick_check_function():
    quick_function = L.choice(
        "quick-function",
        question="De functie `cold(temp)` bestaat uit de `def`-regel en één regel daaronder: `return temp < 19`. Wat geeft `cold(21)`?",
        options={
            "true": "`True`, omdat de functie zonder fout werkt",
            "number": "`21`, het getal dat erin ging",
            "right": "`False`, omdat 21 niet onder 19 ligt",
            "nothing": "Niets: er staat geen `print` in de functie, dus komt er niets terug",
        },
        correct="right",
        why={
            "right": "`temp < 19` is een vergelijking, en een vergelijking geeft `True` of `False`; `return` geeft de uitkomst terug. In deze les is de regel van een thermostaat zo'n vergelijking.",
            "true": "Werken zonder fout zegt niets over de waarde die terugkomt. Ligt 21 onder 19? Zie [Functies](/course/open/py-functions?lang=nl).",
            "number": "De functie geeft terug wat na `return` staat: niet `temp` zelf, maar `temp < 19`. Wat is dat voor 21? Zie [Functies](/course/open/py-functions?lang=nl).",
            "nothing": "`return` geeft een waarde terug, ook zonder `print`. Wat is `21 < 19`? Zie [Functies](/course/open/py-functions?lang=nl).",
        },
    )
    quick_function
    return (quick_function,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Wasmachines, tandenborstels en foto-apps worden verkocht als "met AI". Voor een wet is zo'n woord niet genoeg. De AI Act van de EU geeft plichten aan wie een AI-systeem bouwt of gebruikt, dus beslist de definitie wie deze plichten heeft en wie niet. In deze les lees je de definitie deel voor deel, zoals een jurist of een technicus dat doet, en je maakt er een functie van.

    **Een voorbeeld uit het dagelijks leven.** Twee thermostaten zetten de verwarming aan onder 19 °C. Bij de ene tikte iemand de 19 in; de andere vond de 19 in een logboek van eerdere dagen. De twee doen precies hetzelfde, en toch kan volgens de definitie alleen de tweede een AI-systeem zijn.
    """)
    return


@app.cell(hide_code=True)
def predict_thermostat():
    guess_thermostat = L.guess(
        "thermostat",
        question="Een thermostaat zet de verwarming aan als de kamer kouder is dan 19 °C; iemand stelde de 19 in. Is deze thermostaat volgens de definitie in de AI Act van de EU een AI-systeem?",
        options={
            "sensor": "Ja, want de thermostaat meet de kamer en handelt zelf",
            "right": "Nee, want de thermostaat volgt een regel die iemand instelde",
            "online": "Alleen als de thermostaat met internet verbonden is",
            "every": "Ja, want elke machine die zelf een beslissing neemt, telt als AI",
        },
        reveal="**Nee, want de thermostaat volgt een regel die iemand instelde.** De AI Act laat systemen op basis van regels die alleen mensen vastlegden, buiten de definitie. De thermostaat vergelijkt de temperatuur met een getal dat iemand koos: de thermostaat leidt niets af. In deze les zie je waarom dat ene woord, afleiden, zoveel beslist.",
    )
    guess_thermostat
    return (guess_thermostat,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De definitie van de OESO.** In 2019 nam de OESO, een organisatie waarin de regeringen van veel landen samenwerken aan beleid, principes voor AI aan, met een definitie van een AI-systeem. In 2023 paste de OESO de tekst aan. Er kwam bij dat een systeem uit de input die het krijgt afleidt hoe het output maakt; content kwam bij de soorten output, voor generatieve AI; fysiek kwam in de plaats van echt; doelen mogen expliciet of impliciet zijn; en er kwam bij dat systemen verschillen in hoe sterk elk systeem zich na het inzetten aanpast.

        **De definitie van de AI Act.** De AI Act van de EU (verordening (EU) 2024/1689) is sinds 1 augustus 2024 in werking. De definitie (art. 3, punt 1) volgt de nieuwe tekst van de OESO bijna woord voor woord. Een AI-systeem is volgens de AI Act "een op een machine gebaseerd systeem dat is ontworpen om met verschillende niveaus van autonomie te werken", dat zich na het inzetten kan aanpassen, en dat voor expliciete of impliciete doelen uit de input die het krijgt afleidt hoe het output maakt, zoals voorspellingen, content, aanbevelingen of beslissingen die invloed kunnen hebben op een fysieke of virtuele omgeving. Het eerste stuk staat hier letterlijk; de rest is in het kort.

        **Deel voor deel.** Zo'n definitie is een lijst voorwaarden. Sommige moeten kloppen; één mag alleen:

        | Deel | Wat het vraagt |
        |---|---|
        | op een machine gebaseerd | een machine, geen mens |
        | verschillende niveaus van autonomie | het werkt met enige onafhankelijkheid van mensen; een beetje is genoeg |
        | kan zich na het inzetten aanpassen | het mag tijdens het gebruik blijven leren, maar het hoeft niet |
        | expliciete of impliciete doelen | het werkt naar een doel toe, opgeschreven of niet |
        | leidt af hoe het output maakt | het bepaalt zelf uit de input hoe het de output maakt, in plaats van alleen de stappen van iemand anders te volgen |
        | output met invloed op een omgeving | voorspellingen, content, aanbevelingen of beslissingen die de fysieke of de virtuele wereld bereiken |

        De course verzon zes systemen om de definitie op uit te proberen. Elke machine daarvan werkt met enige autonomie en heeft output die de wereld bereikt, dus maken drie delen het verschil:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Waar de grens ligt.** Overweging 12 van de AI Act legt de definitie uit. De definitie mag geen betrekking hebben op "systemen die gebaseerd zijn op regels die uitsluitend door natuurlijke personen zijn vastgesteld om automatisch handelingen uit te voeren". Volgens dezelfde overweging is het vermogen om af te leiden een van de belangrijkste eigenschappen van een AI-systeem. De overweging noemt twee soorten technieken die afleiden: machine learning, dat uit data leert hoe een doel te bereiken, en benaderingen op basis van logica en kennis, waarbij iets wordt afgeleid uit vastgelegde kennis. Dus loopt de grens van de wet dwars door de stromingen van [Drie stromingen: symbolen, statistiek en netwerken](/course/open/phil-tribes?lang=nl): een thermostaat met een regel die iemand instelde, valt erbuiten, terwijl een expertsysteem dat redeneert met regels en feiten, kan meetellen.

        **Het grijze gebied.** In februari 2025 publiceerde de Europese Commissie richtsnoeren over de definitie. Daarin staan groepen systemen die erbuiten kunnen vallen, ook al leiden sommige systemen een beetje af: deze systemen kunnen patronen maar beperkt analyseren en de output maar beperkt zelf aanpassen. Het gaat om eenvoudige gegevensverwerking, zoals een kolom getallen optellen; klassieke heuristieken; wiskundige optimalisatie; en eenvoudige voorspellende systemen. Uiteindelijk beslist de rechter waar de grens voor één bepaald product ligt. Deze les is geen juridisch advies.

        **Normen.** Naast wetten zijn er normen: afspraken die technici en bedrijven kunnen volgen, en waar een wet naar kan verwijzen. De internationale norm ISO/IEC 22989 (2022) legt de basisbegrippen en -woorden van AI vast, zoals de fasen in het leven van een AI-systeem en de rollen van de betrokken partijen, zodat een aanbieder en een klant met hetzelfde woord hetzelfde bedoelen. Een norm is een afspraak; een wet is bindend.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **AI-systeem** | aa-IE-sie-steem | een computersysteem dat met enige zelfstandigheid uit de input die het krijgt afleidt hoe het output maakt, zoals voorspellingen, content, aanbevelingen of beslissingen; in het kort de definitie van de OESO en de AI Act | `C.counts(C.SYSTEMS["spam_filter"])` |
        """),
        L.watch_out("In machine learning betekent *inference* vaak: een getraind model op nieuwe input draaien. Het afleiden van de definitie is breder: bepalen hoe je een output maakt, door te leren uit data of door te redeneren met vastgelegde kennis."),
        L.watch_out("De zes systemen en de 12 ochtenden van deze les zijn verzonnen door de course, als eenvoudige gevallen. Hoe een echt product vanbinnen werkt, de richtsnoeren en uiteindelijk de rechter bepalen of het product meetelt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Toets een systeem aan een definitie:

    1. Splits de definitie in delen.
    2. Geef aan welke delen moeten kloppen en welk deel alleen mag: mogen is geen moeten.
    3. Kijk bij elk systeem naar elk deel dat moet kloppen, en verbind de delen met `and`.
    4. Kijk hoe het systeem aan de output komt: uit stappen die iemand schreef, of zelf afgeleid uit de input?
    5. Is een deel onduidelijk, zoals hoeveel afleiden genoeg is, zeg dat dan: dat is het grijze gebied.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SYSTEMS` is een dictionary met een key voor elk van de zes systemen, zoals `"spam_filter"`. De waarde is een tweede dictionary met drie delen van de definitie, elk `True` of `False`: `"machine"`, `"infers"` en `"adapts"`. De cel laat elk systeem zien, met de delen. Voer de cel uit.
    """)
    return


@app.cell
def example_systems():
    for _name in C.SYSTEMS:
        print(_name, C.SYSTEMS[_name])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De thermostaat en de spreadsheet volgen alleen stappen die iemand schreef. Het spamfilter leerde uit gelabelde mail welke mail spam is, en de chatbot maakt tekst; geen van beide verandert nog als het systeem in gebruik is. De muziekapp blijft leren van de nummers die je overslaat. De radioloog leidt ook af, maar is een mens. In Oefening 1 maak je van de definitie een functie; in Oefening 2 bouw je een thermostaat die afleidt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_counts():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De definitie als functie

        `counts(system)` krijgt een dictionary `system` met de drie delen `"machine"`, `"infers"` en `"adapts"`, elk `True` of `False`. Vervang de `...` zodat de functie `True` geeft als het systeem volgens de definitie een AI-systeem is, en anders `False`.

        De check roept eerst `counts({"machine": True, "infers": True, "adapts": False})` aan, een spamfilter dat in gebruik niet meer verandert: dat moet `True` geven. Daarna `counts({"machine": False, "infers": True, "adapts": True})`, een radioloog: dat moet `False` geven. Dan de andere systemen. De afbeelding zet je functie op de zes systemen uit de tabel.
        """),
        L.task("Schrijf de definitie als voorwaarde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_counts():
    box_counts = L.code_box("counts", lines=3)
    box_counts
    return (box_counts,)


@app.cell(hide_code=True)
def check_counts(box_counts):
    result_counts = L.check("counts", box_counts.value)
    result_counts
    return (result_counts,)


@app.cell(hide_code=True)
def hints_counts():
    L.hints(
        "counts",
        [
            '`system["machine"]` is `True` voor een machine, en `system["infers"]` is `True` voor een systeem dat uit de input bepaalt hoe het de output maakt. `and` verbindt twee voorwaarden en geeft alleen `True` als beide `True` zijn; `return` geeft de uitkomst terug.',
            'De definitie zegt dat een systeem zich na het inzetten *mag* aanpassen. Mogen is geen moeten: hoort `system["adapts"]` in je voorwaarde?',
            "`    return ___`",
        ],
        why='`system["machine"] and system["infers"]` is alleen `True` voor een machine die afleidt. Het spamfilter en de chatbot tellen mee zonder zich aan te passen, omdat aanpassen alleen mag; de radioloog leidt af, maar is een mens, en de thermostaat en de spreadsheet zijn machines die niets afleiden.',
    )
    return


@app.cell(hide_code=True)
def text_exercise_agree():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een thermostaat die afleidt

        De ene thermostaat zet de verwarming aan onder 19 °C, omdat iemand de 19 instelde. Een tweede thermostaat vindt de eigen drempel in een logboek van 12 ochtenden: `temps` heeft de temperatuur van elke ochtend, en `ons` heeft `True` als iemand op deze dag de verwarming met de hand aanzette, en `False` als de verwarming uit bleef. Voor elke drempel van 13 tot 24 °C telt de thermostaat op hoeveel dagen de regel "aan onder de drempel" doet wat de persoon deed, en de thermostaat houdt de drempel met de meeste dagen.

        `agree(temps, ons, threshold)` doet het tellen. `right` telt de dagen, `for i in range(len(temps))` loopt langs de dagen, en `on` is wat de regel op dag `i` zou doen. Vervang de `...` door de voorwaarde voor een dag waarop de regel met het logboek klopt.

        De check roept `agree([16, 18, 20], [True, True, False], 19)` aan, wat `3` moet geven, en dezelfde dagen met de drempel `17`, wat `2` moet geven. Daarna langere logboeken. De afbeelding laat de thermostaat met je functie elke drempel uitproberen op het logboek van 12 ochtenden.
        """),
        L.task("Tel de dagen waarop de regel met het logboek klopt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agree():
    box_agree = L.code_box("agree", lines=8)
    box_agree
    return (box_agree,)


@app.cell(hide_code=True)
def check_agree(box_agree):
    result_agree = L.check("agree", box_agree.value)
    result_agree
    return (result_agree,)


@app.cell(hide_code=True)
def hints_agree():
    L.hints(
        "agree",
        [
            "`on` is `True` als `temps[i]` onder `threshold` ligt: dan zou de regel op dag `i` de verwarming aanzetten. `ons[i]` is wat de persoon op deze dag deed. De regel klopt met het logboek als de twee gelijk zijn: vergelijk de twee met `==` na `if`.",
            "Reken één dag uit: 18 °C, met de verwarming met de hand aan, en de drempel 17. `on` is `18 < 17`, en dat is `False`, terwijl `ons[i]` `True` is: de regel en de persoon verschillen, dus telt deze dag niet mee.",
            "`        if ___:`",
        ],
        why="`on == ons[i]` is `True` op de dagen waarop de regel doet wat de persoon deed. Op het logboek van 12 ochtenden klopt de drempel 19 op 11 dagen, meer dan bij elke andere drempel: zo vindt de thermostaat zelf het getal dat de andere thermostaat van een persoon kreeg.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_loan():
    mo.md(r"""
    ### Oefening 3. Telt het mee?

    Je twee thermostaten schakelen bij dezelfde 19 °C, en toch heeft alleen de tweede de 19 zelf uit data afgeleid. De definitie kijkt naar hoe een systeem aan de output komt, niet alleen naar de output zelf. Telt een lerend systeem zo klein als deze thermostaat al mee? Dat is het grijze gebied: de richtsnoeren zetten eenvoudige voorspellende systemen erbuiten. Nu een geval dat duidelijker is.
    """)
    return


@app.cell(hide_code=True)
def choice_loan_cell():
    choice_loan = L.choice(
        "loan",
        question="Een bank gebruikt een programma dat uit tienduizend eerdere leningen leerde welke aanvragers de lening terugbetaalden. Het programma is niet meer veranderd sinds de bank het in gebruik nam; een medewerker leest het advies en beslist. Telt het programma volgens de definitie van de AI Act als AI-systeem?",
        options={
            "right": "Ja: het leidt het advies af uit de input, en zich aanpassen is geen eis",
            "adapts": "Nee: het stopte met leren toen het in gebruik ging, dus past het zich niet aan",
            "person": "Nee: een medewerker beslist, dus heeft het programma helemaal geen autonomie",
            "network": "Alleen als het een neural network is, want andere methoden leiden helemaal niets af",
        },
        correct="right",
        why={
            "right": "Het programma bepaalt het advies uit de gegevens van elke aanvrager, na het leren van eerdere leningen: het leidt af. Het maakt niet uit dat het programma niet meer verandert, want de definitie zegt dat een systeem zich mag aanpassen.",
            "adapts": "De definitie zegt dat een systeem zich na het inzetten mag aanpassen: mogen, niet moeten. Welk deel heeft het programma wel?",
            "person": "Verschillende niveaus van autonomie omvatten ook weinig autonomie: het programma bepaalt het advies zelf, ook als een persoon beslist. Welk deel van de definitie heeft het programma duidelijk?",
            "network": "Overweging 12 noemt machine learning in het algemeen, en ook benaderingen op basis van logica en kennis, niet alleen neural networks. Leidt het programma af?",
        },
    )
    choice_loan
    return (choice_loan,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Drie stromingen: symbolen, statistiek en netwerken](/course/open/phil-tribes?lang=nl) kwam kennis uit regels, tellingen of weights. Hier zag je dat de wet de grens trekt bij het woord afleiden, een grens die dwars door de stroming van de symbolen loopt; met wat je leerde in [Functies](/course/open/py-functions?lang=nl) maakte je van de definitie de functie `counts`. In *Kunnen machines denken? Het imitatiespel van Turing* ontmoet je een oudere manier om te beslissen wat als denken telt: geen definitie, wel een test.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_loan, result_agree, result_counts):
    L.wrap_up(result_counts, result_agree, choice_loan)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
