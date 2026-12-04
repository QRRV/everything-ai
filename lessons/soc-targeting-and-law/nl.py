# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-targeting-and-law. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-targeting-and-law", "nl")
    C = L.checks   # review, wrong_share en checked, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Autonome wapens en betekenisvolle menselijke controle](/course/open/soc-autonomous-weapons?lang=nl) en [De regel van Bayes](/course/open/prob-bayes?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_consensus():
    quick_consensus = L.choice(
        "quick-consensus",
        question="Bij consensus stemmen 152 staten voor een voorstel en 4 staten tegen. Wat geeft `passes(152, 4, \"consensus\")`?",
        options={
            "true": "`True`",
            "share": "`0.97`",
            "right": "`False`: de 4 staten tegen blokkeren het voorstel",
            "large": "`True`, want `passes` vraagt bij `\"consensus\"` om een grote meerderheid, en 152 van de 156 uitgebrachte stemmen zijn voor, veel meer dan twee derde",
        },
        correct="right",
        why={
            "right": "Goed: bij consensus haalt een voorstel het alleen als niemand bezwaar maakt, en 4 staten maken bezwaar. Wat zou `passes(152, 4, \"two-thirds\")` geven?",
            "true": "`True` is wat een meerderheid of twee derde zou geven. Hoeveel staten mogen bij consensus bezwaar maken? Zie [Autonome wapens en betekenisvolle menselijke controle](/course/open/soc-autonomous-weapons?lang=nl).",
            "share": "`passes` geeft `True` of `False`, en geen deel van de stemmen. Welke van de twee? Zie [Autonome wapens en betekenisvolle menselijke controle](/course/open/soc-autonomous-weapons?lang=nl).",
            "large": "Consensus telt geen stemmen: één staat tegen is genoeg om te blokkeren. Wat doen 4 staten tegen? Zie [Autonome wapens en betekenisvolle menselijke controle](/course/open/soc-autonomous-weapons?lang=nl).",
        },
    )
    quick_consensus
    return (quick_consensus,)


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="Een test vindt een zeldzame ziekte bij 90% van de mensen met de ziekte, en geeft vals alarm bij 5% van de mensen zonder de ziekte. Eén op de honderd mensen heeft de ziekte. Wat geeft `bayes(0.01, 0.9, 0.05)`?",
        options={
            "hit": "`0.9`",
            "right": "`0.1538`: de meeste positieve tests zijn vals alarm",
            "joint": "`0.009`",
            "rest": "`0.95`, want `bayes` geeft de kans op een goede positieve test, en dat is één min het deel vals alarm van 5%",
        },
        correct="right",
        why={
            "right": "Goed: een deel van 0,009 van alle mensen heeft de ziekte en test positief, en 0,0495 test positief zonder de ziekte; van de 0,0585 met een positieve test heeft 0,009 de ziekte. Wat zou `bayes(0.1, 0.9, 0.05)` geven?",
            "hit": "`0.9` is P(B | A), hoe waarschijnlijk een positieve test is bij de ziekte. Is dat hoe waarschijnlijk de ziekte is na een positieve test? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "joint": "`0.009` is het deel van alle mensen met de ziekte en een positieve test. Waardoor deel je dat getal nog? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "rest": "Eén min het vals alarm laat weg hoe zeldzaam de ziekte is. Wat doet de prior van 0,01? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Autonome wapens en betekenisvolle menselijke controle](/course/open/soc-autonomous-weapons?lang=nl) vroeg je wie de controle houdt over een wapen dat zelf doelwitten kiest en aanvalt. In [De regel van Bayes](/course/open/prob-bayes?lang=nl) zag je dat een positieve test voor een zeldzame ziekte vaak vals alarm is. Deze les brengt de twee samen bij AI zonder eigen geweld, met alleen voorstellen: systemen als hulp voor krijgsmachten bij het doorzoeken van grote hoeveelheden informatie, terwijl mensen beslissen. Het oorlogsrecht stelt regels voor elke aanval, met welk hulpmiddel de aanval ook is voorbereid. Wat vragen deze regels, wie controleert of een nieuw systeem binnen deze regels te gebruiken is, en wat gebeurt er als een systeem veel voorstellen doet en mensen weinig tijd hebben om de voorstellen te controleren? Daarna reken je het zelf uit: welke toetsing een systeem nodig heeft, hoeveel markeringen van een verzonnen systeem fout zijn, en hoeveel markeringen een team zorgvuldig kan controleren.

    **Een voorbeeld uit het dagelijks leven.** Je bank blokkeert een betaling met je pas, want het systeem van de bank ziet mogelijke fraude. De meeste van zulke meldingen blijken onschuldig: iemand bij de bank controleert de betaling, of je bevestigt de betaling zelf. Wat zou er gebeuren als de bank veel meer meldingen had dan mensen om de meldingen te controleren?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_wrong = L.guess(
        "wrong-share",
        question="Een verzonnen beslissingsondersteunend systeem bekijkt 1000 objecten, en 20 daarvan zijn militaire doelen. Het systeem markeert 90% van de militaire doelen, en bij vergissing 5% van de andere objecten. Welk deel van alle markeringen is fout? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer 5%",
            "right": "Ongeveer 73%",
            "tenth": "Ongeveer 10%",
            "none": "Bijna geen, want een systeem met 90% van de militaire doelen gevonden maakt weinig fouten, en 5% vals alarm is een klein deel",
        },
        reveal="**Ongeveer 73%.** Het systeem markeert 18 van de 20 militaire doelen, en 5% van de 980 andere objecten: 49 objecten. Van de 67 markeringen zijn er 49 fout. Bij zeldzame militaire doelen geeft zelfs een klein deel vals alarm veel foute markeringen. Hieronder zie je wat het oorlogsrecht vraagt, en waarom elke markering een zorgvuldige controle door een mens nodig heeft.",
    )
    guess_wrong
    return (guess_wrong,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het oorlogsrecht.** Het **humanitair oorlogsrecht** is het geheel van regels voor de manier van vechten van de partijen in een gewapend conflict, om de schade van het conflict te beperken. Veel ervan staat in de vier Verdragen van Genève van 1949 en de Aanvullende Protocollen daarbij. Het Eerste Aanvullend Protocol van 8 juni 1977 bevat drie regels voor elke aanval, met welk hulpmiddel de aanval ook is voorbereid. Onderscheid: volgens artikel 48 maken de partijen in het conflict altijd onderscheid tussen de burgerbevolking en strijders, en mogen aanvallen alleen gericht zijn op militaire doelen. Proportionaliteit: artikel 51 verbiedt een aanval als de verwachte schade aan burgers en burgerobjecten buiten verhouding staat tot het verwachte concrete en directe militaire voordeel. Voorzorg: volgens artikel 57 moet er steeds zorg zijn om de burgerbevolking, burgers en burgerobjecten te sparen.

        **Een toetsing van elk nieuw wapen.** Artikel 36 van hetzelfde protocol vraagt elke staat om na te gaan of een nieuw wapen, middel of methode van oorlogvoering binnen het recht te gebruiken is. Een staat moet volgens het ICRC, het Internationaal Comité van het Rode Kruis, zorgen dat de nieuwe wapens, middelen of methoden in studie, ontwikkeling, aanschaf of gebruik voldoen aan de regels van het humanitair oorlogsrecht. Het protocol zegt niet hoe: elke staat richt zelf een manier van toetsen in. In 2011 schreef het ICRC dat een formele toetsing van nieuwe wapens slechts bekend was van een paar landen. Voor gevallen zonder passende regel in een verdrag is er nog de Martensclausule, voor het eerst in het Haagse Verdrag (II) van 1899. In een ruime lezing betekent de clausule dat wat een verdrag niet verbiedt, daarmee nog niet is toegestaan; maar zoals Rupert Ticehurst in 1997 schreef, bestaat er geen algemeen aanvaarde uitleg van de Martensclausule.

        **AI met voorstellen.** Niet elk militair AI-systeem is een wapen. Een **beslissingsondersteunend AI-systeem** is een AI-systeem met beoordelingen, aanbevelingen of voorspellingen als hulp bij een beslissing van mensen, terwijl de beslissing bij mensen blijft. Volgens het ICRC kunnen zulke systemen in bepaalde omstandigheden voordelen bieden. In 2024 beschreven Wen Zhou van het ICRC en Anna Rosalie Greipl van de Geneva Academy wat zulke systemen geven: complexe beoordelingen en genuanceerde uitkomsten, zoals analyses, aanbevelingen en voorspellingen, als hulp voor mensen. Ook noemden de twee de risico's: onvoorziene fouten, problematische vooroordelen, en dat mensen moeilijk kunnen zien hoe en waarom een systeem een uitkomst geeft. Eén risico is automation bias: volgens het ICRC de neiging van mensen om te veel te vertrouwen op aanbevelingen of uitkomsten van een machine. Dan kan een mens een stempel worden, met een goedkeuring voor elk voorstel van het systeem. Het ICRC waarschuwt dat zulke systemen de snelheid en de schaal van fouten kunnen vergroten, met een risico op onbedoelde escalatie. Zhou en Greipl schreven dat staten een juridische toetsing moeten overwegen van alle beslissingsondersteunende AI-systemen met een rol in militaire beslissingen over het gebruik van geweld. In oktober 2026 deed het ICRC 16 voorlopige aanbevelingen, zoals een betekenisvolle menselijke betrokkenheid en de mogelijkheid om uitkomsten van AI aan te vechten, en schreef dat deze aanbevelingen laten zien hoe belangrijk het is om menselijk oordeel en menselijke controle te bewaren.

        **Een bedrijf en de werknemers.** In 2018 werkte Google aan Project Maven, een project van het Amerikaanse ministerie van Defensie om met AI video van drones te analyseren. In april 2018 ondertekenden ongeveer 4000 werknemers van Google een brief tegen dit werk, met de zin dat Google zich niet met oorlog hoort bezig te houden. Ongeveer twaalf werknemers namen ontslag. Op 1 juni 2018 vertelde Google de werknemers dat het bedrijf het contract niet zou verlengen, en op 7 juni publiceerde Google principes: volgens deze principes zou Google geen technologie ontwikkelen om letsel bij mensen te veroorzaken of direct mogelijk te maken. In februari 2025 haalde Google dit deel uit de principes, met als titel de toepassingen waar Google niet aan zou werken; de nieuwe principes spreken van algemeen aanvaarde principes van internationaal recht en mensenrechten. De regels van een bedrijf kunnen veranderen; het oorlogsrecht bindt staten.

        **Vals alarm en de prior.** Een beslissingsondersteunend systeem met markeringen voor een nadere blik maakt fouten, zoals elk model. Het aantal foute markeringen hangt van meer af dan het deel vals alarm: het hangt net zo goed af van de prior uit de regel van Bayes, hier hoe zeldzaam de militaire doelen zijn tussen de bekeken objecten. Bij een lage prior geeft zelfs een klein deel vals alarm veel foute markeringen. Een systeem met goede resultaten in tests met de helft militaire doelen kan veel vaker fout zitten waar militaire doelen zeldzaam zijn.

        **Tijd om te controleren.** Een mens met een zorgvuldige controle van een markering heeft tijd nodig: om te begrijpen waarom het systeem de markering gaf, om de markering te vergelijken met andere informatie, en om na te gaan of aan de regels hierboven is voldaan. Bij meer markeringen dan mensen in de beschikbare tijd kunnen controleren krijgen sommige markeringen geen zorgvuldige controle, of krijgt elke controle minder tijd. In beide gevallen wordt een mens sneller een stempel.

        **Wat staten afspraken.** In februari 2023 hield Nederland in Den Haag de eerste top over verantwoorde AI in het militaire domein, REAIM, met Zuid-Korea als medeorganisator. Daar ondertekenden 57 staten een gezamenlijke oproep voor verantwoorde ontwikkeling, inzet en gebruik van AI; China en de Verenigde Staten steunden de oproep allebei. Op dezelfde dag kondigden de Verenigde Staten een politieke verklaring aan over verantwoord militair gebruik van AI en autonomie; op 27 november 2024 hadden 58 staten de verklaring ondertekend. In september 2024 steunden op de top in Seoul ongeveer 60 landen een blauwdruk, met de Verenigde Staten en zonder China. In december 2024 nam de Algemene Vergadering van de Verenigde Naties resolutie 79/239 aan over AI in het militaire domein, een voorstel van Nederland en Zuid-Korea, met 159 stemmen voor, 2 tegen en 5 onthoudingen. In februari 2026 steunden op de derde top in A Coruña in Spanje slechts 35 van de 85 aanwezige landen de verklaring van de top, ongeveer 41%, en China en de Verenigde Staten niet. Geen van deze teksten bindt een staat.

        **Wat het betekent.** Als een staat of een bedrijf zegt dat mensen beslissen en dat de AI alleen ondersteunt, helpen vier vragen: is het systeem getoetst voordat het in gebruik ging, en door wie; hoe vaak zit het systeem fout waar het gebruikt wordt, en niet alleen in tests; hebben de mensen met de beslissing de tijd en de informatie om elk voorstel te controleren en nee te zeggen; en wie staat in voor een foute beslissing?

        **Van recht naar code.** `review(new, changed, supports)` geeft welke toetsing een systeem nodig heeft: `"Article 36"` voor een nieuw of gewijzigd wapen, middel of methode, `"advised"` voor een AI-systeem met een rol in beslissingen over het gebruik van geweld, zoals het ICRC aanraadt, en anders `"none"`. `wrong_share(base, hit, false_alarm)` geeft met de regel van Bayes het deel van de markeringen van een systeem dat fout is. `checked(marks, people, hours, needed)` geeft hoeveel markeringen een team zorgvuldig kan controleren in de beschikbare tijd.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de drie regels van het Eerste Aanvullend Protocol en de toetsing van artikel 36. In het midden het verzonnen systeem uit de vraag hierboven, als een balk van de 67 markeringen: 18 goed en 49 fout. Onderaan wat staten van 2023 tot en met 2026 afspraken over militaire AI.

        **De gegevens in code.** `C.KINDS` bevat de acht soorten systemen, elk als een lijst van `new`, `changed` en `supports`, zoals `[False, False, True]`. `C.SETTINGS` bevat zes verzonnen beslissingsondersteunende systemen, elk als een lijst van de prior, het deel van de militaire doelen met een markering van het systeem, en het deel van de andere objecten met een markering bij vergissing, zoals `[0.02, 0.9, 0.05]`. `C.DAYS` bevat vijf verzonnen dagen, elk als een lijst van de markeringen van een systeem, de mensen voor de controle, de uren per persoon, en de seconden voor een zorgvuldige controle van één markering, zoals `[1000, 2, 8, 120]`. `C.review`, `C.wrong_share` en `C.checked` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **humanitair oorlogsrecht** | hu-maa-ni-TAIR OOR-logs-recht | de regels voor de manier van vechten van de partijen in een gewapend conflict, zoals onderscheid, proportionaliteit en voorzorg | `C.review` |
        | **beslissingsondersteunend AI-systeem** | be-SLIS-sings-on-der-steu-nend aa-IE-sies-teem | een AI-systeem met beoordelingen, aanbevelingen of voorspellingen als hulp bij een beslissing, terwijl de beslissing bij mensen blijft | `C.wrong_share` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les geeft de regels van het oorlogsrecht in het kort, en laat veel weg van wat juristen afwegen."),
        L.watch_out("Een mens met een goedkeuring voor elk voorstel is nog geen controle: de mens heeft ook de tijd, de informatie en de macht nodig om nee te zeggen."),
        L.watch_out("Een deel vals alarm zegt op zichzelf weinig: het aantal foute markeringen hangt ook af van hoe zeldzaam de militaire doelen zijn."),
        L.watch_out("Geen enkele staat is gebonden aan de teksten van Den Haag, Seoul en A Coruña, of aan de resoluties van de Algemene Vergadering."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om te beoordelen of een beslissingsondersteunend AI-systeem binnen het oorlogsrecht te gebruiken is:

        1. Zoek uit wat het systeem doet: doet het systeem alleen voorstellen, of beslist het systeem?
        2. Vraag of het systeem een juridische toetsing kreeg onder artikel 36, of de toetsing op advies van het ICRC, en wie de toetsing uitvoerde.
        3. Vraag hoe vaak het systeem fout zit waar het gebruikt wordt, en hoe zeldzaam het gezochte daar is.
        4. Tel hoeveel voorstellen het systeem doet, en hoeveel tijd mensen hebben om elk voorstel te controleren.
        5. Ga na of mensen de informatie en de macht hebben om nee te zeggen, en of de mensen een training kregen over automation bias.
        6. Vraag wie instaat voor een foute beslissing.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Welke toetsing heeft een nieuw systeem met een rol in beslissingen over het gebruik van geweld nodig, en welke een systeem dat niet nieuw en niet gewijzigd is, met zo'n rol? Welk deel van de markeringen van het systeem uit de vraag hierboven is fout, en hoeveel van 1000 markeringen kunnen 2 mensen controleren in 8 uur, met 120 seconden per markering? De cel toont `C.review` van `True`, `False` en `True`, en van `False`, `False` en `True`, `C.wrong_share` van het systeem uit de vraag, afgerond op vier decimalen, en `C.checked` van deze dag. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.review(True, False, True))
    print(C.review(False, False, True))
    print(round(C.wrong_share(0.02, 0.9, 0.05), 4))
    print(C.checked(1000, 2, 8, 120))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `Article 36`: een nieuw systeem heeft een toetsing onder artikel 36 nodig, zelfs met een rol in beslissingen over geweld, want de eerste `if` komt eerst. `advised`: een systeem met een rol in beslissingen over geweld krijgt de toetsing op advies van het ICRC als het systeem niet nieuw en niet gewijzigd is. `0.7313`: net als in de vraag hierboven zijn 49 van de 67 markeringen fout. `480`: 2 mensen hebben in 8 uur 57.600 seconden, genoeg voor 480 zorgvuldige controles van 120 seconden, en 520 van de 1000 markeringen krijgen geen controle. In Oefening 1 schrijf je `review`; in Oefening 2 `wrong_share`; en in Oefening 3 `checked`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_review():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke toetsing?

        `review(new, changed, supports)` geeft welke toetsing een systeem nodig heeft. `new` is `True` als het systeem een nieuw wapen, middel of methode van oorlogvoering is, in studie, ontwikkeling, aanschaf of gebruik bij een staat; `changed` is `True` als een staat een bestaand systeem wijzigde; en `supports` is `True` voor een AI-systeem met een rol in beslissingen over het gebruik van geweld. In deze les telt een gewijzigd systeem als nieuw, want na een wijziging kan een systeem anders werken dan het getoetste systeem. De test na de eerste `if` moet kloppen voor een nieuw systeem, en voor een gewijzigd systeem; dan geeft de functie `"Article 36"`. Anders geeft `if supports:` het antwoord `"advised"`, en de laatste regel `"none"`. Vervang de `...` door deze test: `or` klopt als een van de twee kanten klopt.

        De check roept `review(True, False, False)` aan, en dat moet `"Article 36"` geven. Daarna `review(False, False, True)`, dat `"advised"` moet geven. Daarna volgen de andere soorten, onder andere een gewijzigd systeem zoals `review(False, True, False)`.
        """),
        L.task("Laat de test na de eerste `if` kloppen voor een systeem dat `new` is, en voor een systeem dat `changed` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_review():
    box_review = L.code_box("review", lines=7)
    box_review
    return (box_review,)


@app.cell(hide_code=True)
def check_review(box_review):
    result_review = L.check("review", box_review.value)
    result_review
    return (result_review,)


@app.cell(hide_code=True)
def hints_review():
    L.hints(
        "review",
        [
            "De test moet kloppen voor een systeem dat `new` is, en net zo goed voor een systeem dat `changed` is. Verbind de twee met `or`, dat klopt als een van de kanten klopt. Is een van de twee genoeg?",
            "Reken het na: `review(True, False, False)` is een nieuw systeem, en zo moet het `\"Article 36\"` geven. Een verborgen geval is `review(False, True, False)`: een systeem met een wijziging door een staat, met een nieuwe toetsing als gevolg, en zo moet het ook `\"Article 36\"` geven.",
            "`    if new or ___:`",
        ],
        why="`new or changed` klopt voor een nieuw systeem, voor een gewijzigd systeem, of voor beide; elk op zichzelf vraagt om een toetsing onder artikel 36.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_wrong_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel markeringen zijn fout?

        `wrong_share(base, hit, false_alarm)` geeft met de regel van Bayes het deel van de markeringen van een beslissingsondersteunend systeem dat fout is. `base` is de prior, het deel van de objecten dat een militair doel is; `hit` is het deel van de militaire doelen met een markering van het systeem; en `false_alarm` is het deel van de andere objecten met een markering bij vergissing. `right` is het deel van alle objecten dat een militair doel is en een markering krijgt. `wrong` moet het deel van alle objecten zijn dat geen militair doel is en toch een markering krijgt. De laatste regel deelt de foute markeringen door alle markeringen. Vervang de `...` door `wrong`: hoe groot is het deel van de andere objecten, en hoe vaak markeert het systeem een van deze objecten?

        De check roept `wrong_share(0.5, 0.9, 0.2)` aan, en dat moet ongeveer `0.1818` geven. Daarna `wrong_share(0.5, 0.6, 0.3)`, ongeveer `0.3333`. Daarna volgen meer systemen, onder andere met zeldzame militaire doelen, zoals `wrong_share(0.02, 0.9, 0.05)`.
        """),
        L.task("Maak van `wrong` het deel van alle objecten dat geen militair doel is en bij vergissing een markering krijgt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_wrong_share():
    box_wrong_share = L.code_box("wrong_share", lines=5)
    box_wrong_share
    return (box_wrong_share,)


@app.cell(hide_code=True)
def check_wrong_share(box_wrong_share):
    result_wrong_share = L.check("wrong_share", box_wrong_share.value)
    result_wrong_share
    return (result_wrong_share,)


@app.cell(hide_code=True)
def hints_wrong_share():
    L.hints(
        "wrong_share",
        [
            "`wrong` moet de objecten tellen zonder militair doel en met een markering. Het deel van deze objecten in het geheel is één min `base`, en het systeem markeert een deel `false_alarm` ervan. Vermenigvuldig de twee: hoe schrijf je één min `base` in Python?",
            "Reken het na: in `wrong_share(0.5, 0.9, 0.2)` is de helft van de objecten een militair doel, en zo is `right` 0,45 en `wrong` 0,2 keer 0,5, dat is 0,1; het geeft 0,1 gedeeld door 0,55, ongeveer `0.1818`. Een verborgen geval is `wrong_share(0.02, 0.9, 0.05)`: `right` is 0,018 en `wrong` is 0,05 keer 0,98, dat is 0,049, en zo moet het ongeveer `0.7313` geven.",
            "`    wrong = false_alarm * (___)`",
        ],
        why="`false_alarm * (1 - base)` is het deel van alle objecten zonder militair doel en toch met een markering: het vals alarm bij de andere objecten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_checked():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Tijd om te controleren

        `checked(marks, people, hours, needed)` geeft hoeveel markeringen van een systeem op één dag een zorgvuldige controle door mensen krijgen. `marks` is het aantal markeringen van het systeem, `people` het aantal mensen voor de controle, `hours` het aantal uren werk per persoon, en `needed` het aantal seconden voor een zorgvuldige controle van één markering. `capacity` is het aantal zorgvuldige controles in de tijd van het team: `//` deelt en rondt naar beneden af op een geheel getal. Een team kan niet meer markeringen controleren dan er zijn, en niet meer dan de `capacity`. Vervang de `...` door dat getal: `min` geeft de kleinste van de waarden.

        De check roept `checked(1000, 2, 8, 120)` aan, en dat moet `480` geven. Daarna `checked(300, 1, 4, 60)`, dat `240` moet geven. Daarna volgen meer dagen, onder andere met minder markeringen dan tijd, zoals `checked(100, 2, 8, 120)`.
        """),
        L.task("Laat de functie het aantal markeringen met een zorgvuldige controle geven: hoogstens `marks`, en hoogstens `capacity`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_checked():
    box_checked = L.code_box("checked", lines=4)
    box_checked
    return (box_checked,)


@app.cell(hide_code=True)
def check_checked(box_checked):
    result_checked = L.check("checked", box_checked.value)
    result_checked
    return (result_checked,)


@app.cell(hide_code=True)
def hints_checked():
    L.hints(
        "checked",
        [
            "Het team kan niet meer markeringen controleren dan er zijn, `marks`, en niet meer dan in de tijd past, `capacity`. `min` geeft de kleinste van de waarden: welke twee waarden geef je mee?",
            "Reken het na: in `checked(1000, 2, 8, 120)` hebben 2 mensen in 8 uur 57.600 seconden, genoeg voor 480 controles, minder dan de 1000 markeringen, en zo moet het `480` geven. Een verborgen geval is `checked(100, 2, 8, 120)`: er is tijd voor 480 controles, en er zijn slechts 100 markeringen, en zo moet het `100` geven.",
            "`    return min(___, capacity)`",
        ],
        why="`min(marks, capacity)` is de kleinste van de markeringen en de controles in de beschikbare tijd: een team kan niet meer markeringen controleren dan er zijn, of meer dan de tijd toelaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Oefening 4. Mensen beslissen

    Een staat zegt dat het beslissingsondersteunende AI-systeem van de staat voldoet aan het oorlogsrecht: het systeem doet alleen voorstellen, en een mens keurt elk voorstel goed voordat er iets gebeurt.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="Wat moet je vragen voordat je dat gelooft?",
        options={
            "tests": "Of het systeem goed scoorde in de tests",
            "approve": "Niets: een mens met een goedkeuring voor elk voorstel zit in de loop, en zo is aan het oorlogsrecht voldaan",
            "right": "Of het systeem een juridische toetsing kreeg, hoe vaak het systeem fout zit waar het gebruikt wordt, en of de mensen met de goedkeuring de tijd en de informatie hebben om elk voorstel te controleren en nee te zeggen",
            "tool": "Niets, want het oorlogsrecht geldt alleen voor wapens met een eigen gebruik van geweld, en een systeem met alleen voorstellen is geen wapen, en zo geldt geen regel van het Eerste Aanvullend Protocol en geen toetsing onder artikel 36 voor het systeem of voor de manier van gebruik",
        },
        correct="right",
        why={
            "right": "Goed: een mens met een goedkeuring is pas een controle als het systeem getoetst is, als de fouten van het systeem bekend zijn, en als de mens kan oordelen en weigeren. Hoe kan de staat dat laten zien?",
            "tests": "Goede tests zeggen hoe het systeem het deed in de tests, en niet hoe vaak het systeem fout zit waar het gebruikt wordt, waar militaire doelen zeldzamer kunnen zijn. Wat doet een lagere prior met het deel foute markeringen?",
            "approve": "Een mens met een goedkeuring voor veel voorstellen zonder tijd voor controle kan een stempel worden. Is dat een beslissing?",
            "tool": "Onderscheid, proportionaliteit en voorzorg gelden voor elke aanval, met welk hulpmiddel de aanval ook is voorbereid, en het ICRC raadt net zo goed een juridische toetsing aan van beslissingsondersteunende AI-systemen. Wie moet deze regels toepassen?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Autonome wapens en betekenisvolle menselijke controle](/course/open/soc-autonomous-weapons?lang=nl) vroeg je wie de controle houdt over een wapen dat zelf doelwitten kiest en aanvalt. In [De regel van Bayes](/course/open/prob-bayes?lang=nl) zag je dat een positieve test voor een zeldzame ziekte vaak vals alarm is. Hier zag je wat het oorlogsrecht vraagt van elke aanval, en wat dat betekent voor AI met alleen voorstellen. Je `review` liet zien dat van de acht soorten systemen er zes een toetsing onder artikel 36 nodig hebben, één soort de toetsing op advies van het ICRC krijgt, en één soort niets hoeft. Je `wrong_share` liet zien: hoe zeldzamer de militaire doelen, hoe meer markeringen fout zijn, van ongeveer 18% als de helft van de objecten een militair doel is, tot 73% bij een prior van 0,02. En je `checked` liet zien dat op de eerste dag 520 van de 1000 markeringen geen zorgvuldige controle krijgen, en op de laatste dag 80 van de 2000. Hierna komt op de route van dit domein *Surveillance en gezichtsherkenning*: AI om mensen in openbare ruimtes te bekijken, en de regels voor zulke systemen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_checked, result_review, result_wrong_share):
    L.wrap_up(result_review, result_wrong_share, result_checked, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
