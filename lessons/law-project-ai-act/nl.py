# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-project-ai-act. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-project-ai-act", "nl")
    C = L.checks   # level en duties, de feiten van TownBot, elf bedachte toepassingen, de afbeeldingen en het rapport


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) en [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fines():
    quick_fines = L.choice(
        "quick-fines",
        question="Wie beboet sinds 2 augustus 2026 de aanbieder van een AI-model voor algemene doeleinden dat de AI Act overtreedt?",
        options={
            "authority": "De markttoezichthouder van elk land waar het model gebruikt wordt",
            "right": "De Europese Commissie zelf",
            "court": "Een nationale rechter",
            "board": "Het Europees Comité voor gegevensbescherming, omdat elk model van data leerde en gegevensbescherming de taak van het comité is",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 101 beboet de Commissie aanbieders van AI-modellen voor algemene doeleinden, tot 3% van de omzet of 15 miljoen euro, welk bedrag hoger is. Welke vragen stelt de AI Act over je eigen toepassing?",
            "authority": "Een markttoezichthouder controleert AI-systemen in het eigen land, en aanbieders van AI-modellen voor algemene doeleinden leggen verantwoording af aan een andere partij. Aan welke? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "court": "Een rechter kan over een zaak oordelen, en toch noemt de AI Act een andere partij voor de boetes aan aanbieders van AI-modellen voor algemene doeleinden. Welke? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
            "board": "De EDPB brengt de toezichthouders voor gegevensbescherming onder de AVG samen, en beboet niemand onder de AI Act. Wie wel? Zie [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl).",
        },
    )
    quick_fines
    return (quick_fines,)


@app.cell(hide_code=True)
def quick_check_anonymous():
    quick_anonymous = L.choice(
        "quick-anonymous",
        question="Wanneer telt een AI-model met persoonsgegevens in de training volgens het advies van de EDPB van december 2024 als anoniem?",
        options={
            "never": "Nooit",
            "names": "Als de namen uit de trainingsdata gehaald zijn",
            "right": "Als de gegevens waarschijnlijk niet terugkomen, door extractie noch door vragen",
            "always": "Altijd, want een model bevat getallen en geen gegevens over mensen, en getallen zijn geen persoonsgegevens",
        },
        correct="right",
        why={
            "right": "Goed: beide kansen moeten verwaarloosbaar zijn, en de toezichthouders beoordelen dat per geval. Welke vragen van de AVG roept je eigen toepassing op?",
            "never": "Ook een model met persoonsgegevens in de training kan anoniem zijn, als de gegevens er niet meer uit komen. Wanneer is dat zo? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
            "names": "Zonder namen is iemand nog te vinden via de rest, en een model kan herhalen wat het leerde. Wat moet onwaarschijnlijk zijn? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
            "always": "Een model kan geleerde persoonsgegevens teruggeven, door extractie of in antwoorden op vragen. Wanneer telt een model dan als anoniem? Zie [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl).",
        },
    )
    quick_anonymous
    return (quick_anonymous,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In de module over recht leerde je de AI Act deel voor deel kennen: wat telt als AI-systeem, voor wie de wet geldt, welke rollen de wet kent, wat de wet verbiedt, wanneer een systeem een hoog risico heeft en wanneer mensen het moeten horen. In [Project: je AI-toepassing, beschreven en getest met mensen](/course/open/hai-project-user-test?lang=nl) beschreef je een eigen AI-toepassing. In deze tweede projectstap komen de twee samen. Je neemt je toepassing in vaste volgorde door de vragen van de AI Act, en vindt het niveau van de risicopiramide waar de toepassing stopt, de plichten die dat niveau voor je rol meebrengt, en de vragen die de AVG toevoegt. Bij elk antwoord hoort een reden, zodat iemand anders kan nagaan hoe je erop kwam.

    **Een voorbeeld uit het dagelijks leven.** Een formulier aan de grens stelt een paar vragen in vaste volgorde: heb je voedsel bij je, planten, veel contant geld? Bij nee loop je door; één ja stuurt je naar een andere rij, wat je ook op de vragen erna zou antwoorden.
    """)
    return


@app.cell(hide_code=True)
def predict_unclear():
    guess_unclear = L.guess(
        "unclear",
        question="In 2023 nam het appliedAI Initiative 106 AI-systemen van bedrijven door een ontwerp van de AI Act. Bij ongeveer hoeveel van elke 100 systemen bleef onduidelijk of een systeem een hoog risico had? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer 40",
            "few": "Ongeveer 5",
            "high": "Ongeveer 18",
            "most": "Ongeveer 90: bijna geen systeem kon met enige zekerheid ingedeeld worden",
        },
        reveal="**Ongeveer 40.** Van de 106 systemen kwam 18% uit op een hoog risico, 42% op een klein risico en 1% op een verboden praktijk; bij 40% bleef het onduidelijk. Volgens de studie lag het deel van de systemen met een hoog risico in deze steekproef dus ergens tussen 18% en 58%. De meeste onduidelijke gevallen zaten in kritieke infrastructuur, werkgelegenheid, rechtshandhaving en productveiligheid, vaak omdat een woord van de wet op meer dan één manier te lezen was, zoals wat telt als een taak bij het werven van personeel. De studie gebruikte het ontwerp van de Commissie van april 2021, en de definitieve wet veranderde sindsdien, en toch rust een indeling nog steeds op feiten en woorden die mensen moeten beoordelen. Zo krijgt in deze les elk antwoord een reden.",
    )
    guess_unclear
    return (guess_unclear,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De vragen op volgorde.** De lessen van deze module stelden elk één vraag van de AI Act. In vaste volgorde geven vijf van deze vragen één niveau van de risicopiramide uit *Reguleren naar risico: vooraf of achteraf*. Eerste vraag: is het een AI-systeem? Een AI-systeem leidt volgens artikel 3, punt 1, uit de invoer af hoe het de uitvoer maakt, zoals voorspellingen, content, aanbevelingen of beslissingen; een programma dat alleen regels van mensen volgt, telt niet, en daar stopt de AI Act. Tweede vraag: valt het onder de wet? Volgens artikel 2 geldt de wet voor een systeem dat in de EU aangeboden of gebruikt wordt, of waarvan de uitvoer in de EU gebruikt wordt, en niet voor een systeem alleen voor militaire doelen of alleen voor wetenschappelijk onderzoek. Op beide vragen is het antwoord vaak ja, en dan geldt de AI Act.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Verboden, hoog of beperkt.** Derde vraag: doet de toepassing een van de praktijken die artikel 5 verbiedt, zoals social scoring of emoties afleiden van mensen op het werk? Dan is het risico onaanvaardbaar, en mag de toepassing in de EU niet aangeboden of gebruikt worden. Vierde vraag: heeft de toepassing een hoog risico? Een systeem met een gebruik in een van de acht gebieden van bijlage III heeft volgens artikel 6, lid 2, een hoog risico, tenzij het systeem volgens artikel 6, lid 3, alleen een van vier kleine taken doet, zoals een beperkte procedurele taak, en geen profielen van mensen maakt, zoals in *Wanneer heeft een systeem een hoog risico?*. De regels voor deze systemen gelden vanaf 2 december 2027. Vijfde vraag: heeft de toepassing transparantieverplichtingen? Volgens artikel 50 heeft een systeem dat met mensen praat, of dat tekst, beelden, geluid of video maakt, plichten vanaf 2 augustus 2026, zoals in *Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes*. Het niveau komt van de eerste vraag waar de toepassing stopt; een toepassing voorbij alle vijf vragen heeft een minimaal risico, zonder nieuwe plichten.
        """),
        mo.md(r"""
        **Je rol bepaalt je plichten.** Het niveau hoort bij de toepassing, en de plichten bij de mensen eromheen, zoals in *Aanbieder, gebruiksverantwoordelijke, importeur: rollen in de waardeketen*. De **aanbieder** maakt de toepassing en biedt de toepassing onder eigen naam aan; de **gebruiksverantwoordelijke** gebruikt de toepassing onder eigen gezag, op het werk. Bij een toepassing met een hoog risico zorgt de aanbieder voor een conformiteitsbeoordeling, een EU-conformiteitsverklaring en de CE-markering, zoals in *CE-markering: hoe Europese productwetgeving werkt*. Een gebruiksverantwoordelijke heeft dan drie plichten (artikel 26): de toepassing volgens de gebruiksaanwijzing gebruiken, het toezicht geven aan mensen met de juiste bekwaamheid, opleiding en bevoegdheid, en de logs minstens zes maanden bewaren. Artikel 50 geeft de plichten om mensen te informeren en om gemaakte content te markeren aan de aanbieder. Een gebruiksverantwoordelijke van een chatbot informeert mensen dus zelf niet: de gebruiksverantwoordelijke gaat na of de aanbieder de chatbot zo bouwde.
        """),
        mo.md(r"""
        **De AVG ernaast.** De AVG wacht niet op de AI Act: een toepassing die in de EU persoonsgegevens gebruikt, heeft een van de zes grondslagen nodig, gebruikt de gegevens alleen voor het genoemde doel, en laat mensen de gegevens wissen, zoals in *De AVG voor AI*. Leerde een model van de toepassing van persoonsgegevens, dan komt de vraag van de EDPB terug: is het model anoniem? Dit geldt ook voor een programma dat geen AI-systeem is.

        **Wat het betekent voor het ontwerp.** Een plicht wordt een keuze in het ontwerp: een eerste regel met "je praat met een AI", een markering in elk beeld, een mens die elke beslissing van een toepassing met een hoog risico bekijkt voordat de beslissing telt, een formulier dat alleen vraagt om de gegevens die het doel nodig heeft. De feiten van een toepassing veranderen ook met het ontwerp: een chatbot die stopt met het scoren van sollicitanten, verlaat het gebied werkgelegenheid, en het niveau verandert mee.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | `facts` | | in je project: de dictionary met de antwoorden van je toepassing op de vragen van de AI Act | `facts["role"]` |
        | `level` | | in je project: het niveau van de risicopiramide waar de feiten van een toepassing stoppen | `level(facts)` |
        | `duties` | | in je project: de lijst met plichten die een niveau en een rol meebrengen | `duties(facts, rank)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de AI Act en de AVG zoals de wetten op 2 december 2026 waren, en vereenvoudigt: de les laat de route van bijlage I weg, voor producten zoals speelgoed en medische hulpmiddelen, en ook de uitzondering voor opensourcesystemen, importeurs en distributeurs, de plichten van gebruiksverantwoordelijken bij emotieherkenning en deepfakes, en AI-modellen voor algemene doeleinden; een toepassing met een hoog risico kan ook transparantieverplichtingen hebben. Vraag bij een echte toepassing een jurist."),
        L.watch_out("Gebruik je een toepassing alleen voor jezelf, buiten je werk, dan sluit artikel 2 de plichten van een gebruiksverantwoordelijke uit, en ben je ook geen aanbieder: de AI Act vraagt dan niets van je. Kies voor dit project de rol die je zou hebben als je de toepassing maakte, of als je werk de toepassing gebruikte."),
        L.watch_out("TownBot en de tien andere toepassingen zijn bedacht door de course; de studie van appliedAI is echt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo neem je een AI-toepassing door de AI Act:

    1. Beantwoord elke vraag over de toepassing als een feit: ja of nee, of een woord uit een vaste lijst.
    2. Neem de feiten in vaste volgorde door de vijf vragen: is het een AI-systeem, valt het onder de wet, een verboden praktijk, een hoog risico, transparantieverplichtingen. Het niveau komt van het eerste antwoord waar de toepassing stopt; voorbij alle vijf is het risico minimaal.
    3. Zet uit het niveau en je rol je plichten onder de AI Act op een rij, en voeg een grondslag onder de AVG toe als de toepassing in de EU persoonsgegevens gebruikt.
    4. Schrijf bij elk antwoord op waarom, en wat elke plicht in het ontwerp verandert.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    TownBot, de bedachte chatbot van de eerste projectstap, beantwoordt vragen over afval en vergunningen op de website van een gemeente. De gemeente gebruikt TownBot, en een bedrijf maakte TownBot, dus is de gemeente een gebruiksverantwoordelijke. De course bewaart de feiten van TownBot in `C.FACTS`, een dictionary met tien keys. De cel print de feiten waar de vijf vragen naar kijken, en de twee feiten die de plichten bepalen. Voer de cel uit.
    """)
    return


@app.cell
def example_townbot():
    facts = C.FACTS
    print(facts["infers"], facts["eu"], facts["purpose"])
    print(facts["practice"], facts["area"], facts["narrow"])
    print(facts["talks"] or facts["makes"])
    print(facts["role"] == "provider", facts["eu"] and facts["personal"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    TownBot is een AI-systeem, gebruikt in de EU, voor geen militair doel en geen onderzoek: de eerste twee vragen laten TownBot door. TownBot doet geen van de verboden praktijken, en het gebruik valt in geen gebied van bijlage III. TownBot praat met mensen en maakt tekst, dus stopt TownBot bij de vijfde vraag: beperkt risico. De gemeente is niet de aanbieder, dus horen de plichten om mensen te informeren en de tekst te markeren bij het bedrijf dat TownBot maakte; had de gemeente TownBot zelf gebouwd, dan had de gemeente deze plichten ook. Sommige mensen geven TownBot een postcode, dus heeft de gemeente een grondslag onder de AVG nodig. In oefening 1 schrijf je de feiten van je eigen toepassing; in oefening 2 en 3 de functies die een niveau en plichten uit feiten halen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_facts():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De feiten van je toepassing

        `facts` is een dictionary met de antwoorden van je eigen toepassing op de vragen van de AI Act: de toepassing uit de eerste projectstap, of een toepassing die je gebruikt, zoals een chatbot of de zoekfunctie in de foto-app van je telefoon. Vervang elke `...` door een waarde uit de tabel:

        | Key | De vraag | Waarde |
        |---|---|---|
        | `"infers"` | leidt de toepassing uit de invoer af hoe het de uitvoer maakt? | `True` of `False` |
        | `"eu"` | wordt de toepassing in de EU aangeboden of gebruikt, of de uitvoer in de EU gebruikt? | `True` of `False` |
        | `"purpose"` | is de toepassing alleen voor militaire doelen, alleen voor onderzoek, of voor iets anders? | `"military"`, `"research"` of `"other"` |
        | `"role"` | maak je de toepassing en bied je de toepassing aan, of gebruik je de toepassing op het werk? | `"provider"` of `"deployer"` |
        | `"practice"` | welke praktijk van artikel 5 doet de toepassing? | een woord uit `C.PRACTICES`, of `"none"` |
        | `"area"` | in welk gebied van bijlage III wordt de toepassing gebruikt? | een woord uit `C.ANNEX_III`, of `"none"` |
        | `"narrow"` | doet de toepassing in dat gebied alleen een beperkte taak, zonder profielen van mensen? | `True` of `False` |
        | `"talks"` | praat de toepassing met mensen, voor wie misschien niet te zien is dat het een AI is? | `True` of `False` |
        | `"makes"` | maakt de toepassing tekst, beelden, geluid of video, meer dan kleine aanpassingen? | `True` of `False` |
        | `"personal"` | gebruikt de toepassing persoonsgegevens? | `True` of `False` |

        De woorden van `C.PRACTICES` zijn `"manipulation"`, `"exploitation"`, `"social scoring"`, `"crime prediction"`, `"face scraping"`, `"emotions at work"`, `"sensitive sorting"`, `"remote identification"`, `"sexual deepfakes"` en `"abuse material"`, in de volgorde van artikel 5. De woorden van `C.ANNEX_III` zijn `"biometrics"`, `"critical infrastructure"`, `"education"`, `"employment"`, `"essential services"`, `"law enforcement"`, `"migration"` en `"justice"`.

        De check kijkt of de tabel de waarde van elke key toestaat. De antwoorden kies je zelf. Klopt het, dan gaan je feiten je project in.
        """),
        L.task("Beantwoord de tien vragen voor je eigen toepassing."),
    ])
    return


@app.cell(hide_code=True)
def exercise_facts():
    box_facts = L.code_box("facts", lines=14)
    box_facts
    return (box_facts,)


@app.cell(hide_code=True)
def check_facts(box_facts):
    result_facts = L.check("facts", box_facts.value)
    result_facts
    return (result_facts,)


@app.cell(hide_code=True)
def hints_facts():
    L.hints(
        "facts",
        [
            "Een dictionary koppelt elke key aan een waarde, met een komma na elk paar. `True` en `False` staan zonder aanhalingstekens, en een woord zoals `\"deployer\"` staat tussen aanhalingstekens. Onder `\"role\"` komt `\"provider\"` als je de toepassing maakt en aanbiedt, en `\"deployer\"` als je de toepassing op het werk gebruikt.",
            "Controleer met de hand met `facts[\"area\"] in C.ANNEX_III`: dat geeft `True` bij een gebied dat de les kent. De check verwacht dus `True`, tenzij je gebied `\"none\"` is, en bij elke andere key een waarde uit de tabel.",
            "`    \"role\": \"___\",`",
        ],
        why="De oplossing geeft de feiten van TownBot, uit het uitgewerkte voorbeeld: de gemeente gebruikt TownBot, gemaakt door een bedrijf, dus is de rol `\"deployer\"`. De check kijkt alleen of de tabel elke waarde toestaat, dus zijn de feiten van elke eigen toepassing ook goed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_level():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het niveau van een toepassing

        `level(facts)` neemt `facts` door de vijf vragen en geeft het niveau waar de feiten stoppen: `"outside"`, `"unacceptable"`, `"high"`, `"limited"` of `"minimal"`. De startcode stelt de eerste vragen. Is `facts["infers"]` of `facts["eu"]` gelijk aan `False`, dan is de toepassing `"outside"`; is `facts["purpose"]` niet `"other"`, dan ook `"outside"`; en is `facts["practice"]` niet `"none"`, dan is de toepassing `"unacceptable"`. Vervang de `...` door de voorwaarde voor `"high"`: het gebied in `facts` is niet `"none"`, en de taak is niet beperkt. Daarna geeft de startcode `"limited"` als `facts["talks"]` of `facts["makes"]` waar is, en `"minimal"` bij de rest. `C.SYSTEMS` bevat de feiten van elf toepassingen, bedacht door de course.

        De check roept `level(C.SYSTEMS["TownBot"])` aan, en dat moet `"limited"` geven. Daarna `level(C.SYSTEMS["cv ranker"])`, dat `"high"` moet geven. Daarna volgen meer gevallen, onder andere met de `form sorter` en drie toepassingen buiten de AI Act.
        """),
        L.task("Geef het niveau `\"high\"` als het gebied niet `\"none\"` is en de taak niet beperkt is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_level():
    box_level = L.code_box("level", lines=13)
    box_level
    return (box_level,)


@app.cell(hide_code=True)
def check_level(box_level):
    result_level = L.check("level", box_level.value)
    result_level
    return (result_level,)


@app.cell(hide_code=True)
def hints_level():
    L.hints(
        "level",
        [
            "`facts` is een dictionary, dus geeft `facts[\"area\"]` het gebied, `\"none\"` als de toepassing in geen gebied uit bijlage III valt, en `facts[\"narrow\"]` of de taak beperkt is. `!=` vraagt of twee waarden verschillen, `not` maakt van `True` een `False`, en `and` vraagt om allebei.",
            "Controleer met de hand met `level(C.SYSTEMS[\"form sorter\"])`: het gebied is `\"essential services\"`, en toch is de taak beperkt, dus heeft de `form sorter` geen hoog risico, en de `form sorter` praat niet met mensen en maakt geen content. De check verwacht dus `\"minimal\"`.",
            "`    if facts[\"area\"] != ___ and not facts[___]:`",
        ],
        why="`facts[\"area\"] != \"none\" and not facts[\"narrow\"]` vraagt om een gebied uit bijlage III en meer dan een beperkte taak. De check laat eerst gevallen zien waarin geen toepassing een beperkte taak heeft, zodat een voorwaarde zonder `facts[\"narrow\"]` pas bij de andere gevallen fout gaat, zoals bij de `form sorter`, in een gebied uit bijlage III, met als enige taak het sorteren van formulieren: een beperkte taak, en artikel 6, lid 3, haalt zo'n taak uit het hoge niveau.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_duties():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De plichten van een toepassing

        `duties(facts, rank)` geeft de lijst met plichten voor `facts`, met `rank` het niveau dat `level` geeft. De startcode geeft `["stop"]` terug als `rank` gelijk is aan `"unacceptable"`. Anders begint de startcode een lege lijst `found`, en is `provider` gelijk aan `True` als `facts["role"]` gelijk is aan `"provider"`. Is `rank` gelijk aan `"high"`, dan voegt `found.append` `"conformity"` toe bij een aanbieder, en `"oversight"` bij een gebruiksverantwoordelijke. Vervang de `...` door de voorwaarde voor `"tell"`: `rank` is niet `"outside"`, de rol is aanbieder, en de toepassing praat met mensen. Daarna voegt de startcode op dezelfde manier `"mark"` toe als `facts["makes"]` waar is, en `"lawful basis"` als `facts["eu"]` en `facts["personal"]` waar zijn. Ten slotte geeft de startcode `found` terug.

        De check roept `duties(C.SYSTEMS["shop chatbot"], "limited")` aan, en dat moet `["tell", "mark", "lawful basis"]` geven. Daarna `duties(C.SYSTEMS["TownBot"], "limited")`, dat `["lawful basis"]` moet geven. Daarna volgen meer gevallen, onder andere met de `help desk bot`, buiten de AI Act.
        """),
        L.task("Voeg `\"tell\"` toe als `rank` niet `\"outside\"` is, de rol aanbieder is, en de toepassing met mensen praat."),
    ])
    return


@app.cell(hide_code=True)
def exercise_duties():
    box_duties = L.code_box("duties", lines=17)
    box_duties
    return (box_duties,)


@app.cell(hide_code=True)
def check_duties(box_duties):
    result_duties = L.check("duties", box_duties.value)
    result_duties
    return (result_duties,)


@app.cell(hide_code=True)
def hints_duties():
    L.hints(
        "duties",
        [
            "`rank` is het niveau, dus vraagt `rank != \"outside\"` of de toepassing onder de AI Act valt. `provider` is `True` bij een aanbieder, en `facts[\"talks\"]` zegt of de toepassing met mensen praat. `and` vraagt om alle drie.",
            "Controleer met de hand met `duties(C.SYSTEMS[\"help desk bot\"], \"outside\")`: de `help desk bot` praat met mensen, en wordt niet in de EU gebruikt, dus vraagt de AI Act niets, en zonder de EU vraagt de AVG hier ook niets. De check verwacht dus `[]`.",
            "`    if rank != ___ and ___ and facts[\"talks\"]:`",
        ],
        why="`rank != \"outside\" and provider and facts[\"talks\"]` vraagt om een toepassing onder de AI Act, een aanbieder, en een systeem dat met mensen praat. De check laat eerst gevallen zien waarin beide toepassingen onder de AI Act vallen, zodat een voorwaarde zonder `rank` pas bij de andere gevallen fout gaat, zoals bij de `help desk bot`: buiten de EU vraagt de AI Act niets, ook geen informatie voor mensen.",
    )
    return


@app.cell(hide_code=True)
def text_own_report():
    mo.md(r"""
    ### Wat je project nu kan

    Je project bevat nu vier delen: de beschrijving van je toepassing uit de eerste projectstap, en je `facts`, `level` en `duties`. Het rapport hieronder leest alle vier uit je project; een deel dat je nog niet maakte, komt van de course, met TownBot. Elke vraag krijgt je antwoord en de reden van de course; daarna volgen het niveau en de plichten, elke plicht met wat de plicht voor het ontwerp betekent. Lees de redenen: past elke reden bij je toepassing? Past een reden niet, verander dan je feiten in oefening 1 en check opnieuw; het rapport volgt.
    """)
    return


@app.cell(hide_code=True)
def demo_report(result_duties, result_facts, result_level):
    _r = (result_facts, result_level, result_duties)   # so that this cell runs after every check
    mo.Html(C.report(L.lang))
    return


@app.cell(hide_code=True)
def text_exercise_tell():
    mo.md(r"""
    ### Oefening 4. Wie informeert de gebruikers van TownBot?

    De gemeente gebruikt TownBot op de website, en een bedrijf maakte TownBot en biedt TownBot aan gemeenten aan. Volgens je functies heeft TownBot het niveau `"limited"`, en krijgt de gemeente alleen `"lawful basis"`.
    """)
    return


@app.cell(hide_code=True)
def choice_tell_cell():
    choice_tell = L.choice(
        "tell",
        question="Wie moet zorgen dat elke gebruiker van TownBot weet dat het gesprek met een AI is?",
        options={
            "town": "De gemeente, want de gemeente zet TownBot op de website",
            "right": "Het bedrijf dat TownBot maakte, de aanbieder",
            "nobody": "Niemand, want een beperkt risico brengt geen plichten mee",
            "people": "De inwoners zelf, want elke inwoner ziet op de website of een antwoord van een ambtenaar of van een computer komt",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 50, lid 1, ontwerpt de aanbieder een systeem dat met mensen praat zo dat mensen het te horen krijgen; de gemeente, een gebruiksverantwoordelijke, kan nagaan of TownBot dat doet voordat de gemeente TownBot gebruikt. Wat zou er veranderen als de gemeente TownBot zelf had gebouwd?",
            "town": "De gemeente is een gebruiksverantwoordelijke, en deze plicht ligt volgens artikel 50, lid 1, bij de aanbieder. Wie ontwerpt TownBot?",
            "nobody": "Beperkt is juist het niveau van de transparantieverplichtingen, dus heeft hier wel iemand een plicht. Wie?",
            "people": "Mensen informeren is een plicht onder de AI Act, geen taak voor de mensen zelf. Bij wie ligt deze plicht?",
        },
    )
    choice_tell
    return (choice_tell,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie handhaaft de AI Act: boetes, klachten en uitleg](/course/open/law-ai-act-enforcement?lang=nl) en [De AVG en AI: modellen, grondslagen en handhaving](/course/open/law-gdpr-and-ai?lang=nl) leerde je de twee wetten deel voor deel kennen; hier zet je de delen samen voor één toepassing, je eigen uit [Project: je AI-toepassing, beschreven en getest met mensen](/course/open/hai-project-user-test?lang=nl). Volgens je `level` vallen drie van de elf toepassingen buiten de AI Act; van de rest heeft er één een onaanvaardbaar risico, twee een hoog risico, drie een beperkt risico en twee een minimaal risico. Volgens je `duties` hebben zes toepassingen een grondslag onder de AVG nodig, waaronder de `tax calculator`, al is de `tax calculator` geen AI-systeem; alleen de `shop chatbot` moet mensen vertellen dat het gesprek met een AI is, want de gemeente van TownBot is een gebruiksverantwoordelijke. Een systeem indelen is niet altijd duidelijk: in de studie van appliedAI kon 40% van 106 systemen niet met zekerheid ingedeeld worden, dus telt de reden bij elk antwoord even zwaar als het antwoord. Je feiten, `level` en `duties` staan nu in je project. In *AI-risico beheren: kaders, risicobereidheid en restrisico* kijk je hoe een organisatie de overgebleven risico's beheert.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_tell, result_duties, result_facts, result_level):
    L.wrap_up(result_facts, result_level, result_duties, choice_tell)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
