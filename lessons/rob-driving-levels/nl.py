# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-driving-levels. Route: course/route/lessen/robotica.yaml. Checks, the features and domains of the lesson, the trip, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-driving-levels", "nl")
    C = L.checks   # the features and the operational design domains of the lesson, the trip, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Races en toernooien: hoe wedstrijden de robotica vooruit helpen](/course/open/rob-challenges?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_race():
    quick_race = L.choice(
        "quick-race",
        question="Hoe ver kwam de beste auto in de Grand Challenge van DARPA, in maart 2004, op de route van 142 mijl?",
        options={
            "right": "7,4 mijl",
            "all": "Alle 142 mijl, binnen de tijdslimiet",
            "half": "Ongeveer 71 mijl, halverwege",
        },
        correct="right",
        why={
            "right": "Sandstorm van het Red Team reed 7,4 mijl, ongeveer 5% van de route, en geen enkele auto haalde de finish; in 2005 reden vijf auto's de hele route. In deze les rijden zulke auto's op de openbare weg, en wordt de vraag wie er rijdt.",
            "all": "Haalde een auto de finish van de race van 2004? Zie [Races en toernooien: hoe wedstrijden de robotica vooruit helpen](/course/open/rob-challenges?lang=nl).",
            "half": "Kwam de beste auto ergens in de buurt van halverwege? Zie [Races en toernooien: hoe wedstrijden de robotica vooruit helpen](/course/open/rob-challenges?lang=nl).",
        },
    )
    quick_race
    return (quick_race,)


@app.cell(hide_code=True)
def quick_check_rules():
    quick_rules = L.choice(
        "quick-rules",
        question="Waarom geeft een robotwedstrijd elk team dezelfde taak en dezelfde regels?",
        options={
            "right": "Zo zijn uitslagen te vergelijken",
            "fast": "Zo kunnen de teams de robots sneller bouwen",
            "cheap": "Zo geeft elk team evenveel geld uit",
        },
        correct="right",
        why={
            "right": "Met dezelfde taak, regels en score laat een uitslag zien hoe ver robots zijn. In deze les doen de niveaus van SAE J3016 iets vergelijkbaars voor auto's: één schaal voor elke fabrikant.",
            "fast": "Maakt een vaste taak het bouwen sneller, of de uitslagen vergelijkbaar? Zie [Races en toernooien: hoe wedstrijden de robotica vooruit helpen](/course/open/rob-challenges?lang=nl).",
            "cheap": "Leggen de regels van een wedstrijd vast wat teams uitgeven, of wat teams moeten doen? Zie [Races en toernooien: hoe wedstrijden de robotica vooruit helpen](/course/open/rob-challenges?lang=nl).",
        },
    )
    quick_rules
    return (quick_rules,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Reclames voor auto's hebben het over autopilot, zelfrijden en handsfree. Toch moet de persoon achter het stuur in bijna elke auto op de weg zelf rijden: op de weg letten en meteen ingrijpen als er iets misgaat. Met de zes niveaus van de norm SAE J3016 zeggen fabrikanten, wetgevers en verzekeraars wat een auto zelf doet en wat de mens nog moet doen. De niveaus bepalen of je in een opstopping een boek mag lezen, wie verantwoordelijk is als er iets misgaat, en of een taxi zonder iemand achter het stuur mag rijden. In deze les bepaal je het niveau van een systeem met drie vragen, en of een systeem op een bepaald moment mag rijden.

    **Een voorbeeld uit het dagelijks leven.** Tijdens een rijles stuurt en remt de leerling en geeft de leerling gas. Toch let de instructeur op de weg, met een eigen rempedaal. Wie rijdt er? De leerling beweegt de auto, en de instructeur kijkt mee en neemt over als er iets misgaat. De niveaus stellen dezelfde vragen over een auto en de mens erin.
    """)
    return


@app.cell(hide_code=True)
def predict_level():
    guess_level = L.guess(
        "guess-level",
        question="Een auto houdt zelf afstand tot de voorligger en blijft zelf midden in de rijstrook. De handleiding zegt: blijf op de weg letten. Welk niveau is dat?",
        options={
            "right": "Niveau 2: jij rijdt nog",
            "three": "Niveau 3: de auto rijdt zelf",
            "four": "Niveau 4: er is geen bestuurder nodig",
        },
        reveal="**Niveau 2: jij rijdt nog.** Het systeem stuurt en houdt de snelheid tegelijk, en jij let op de weg en neemt meteen over als er iets misgaat. Autopilot van Tesla en Super Cruise van General Motors, waarmee je op sommige snelwegen je handen van het stuur mag halen, zijn ook niveau 2.",
    )
    guess_level
    return (guess_level,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Zes niveaus.** In januari 2014 publiceerde de ingenieursvereniging SAE International de norm J3016, met zes niveaus van automatisch rijden, van 0 tot 5; de nieuwste editie, van september 2026, houdt dezelfde zes. Een niveau zegt niet hoe slim een auto is, wel wie wat doet. Rijden bestaat uit drie taken: sturen en de snelheid houden, op de weg letten en reageren op wat er gebeurt, en overnemen als er iets misgaat, zoals bij een kapotte sensor of aan het einde van de weg. Een vierde vraag gaat over waar een systeem werkt.

        **Rijhulp: niveau 0 tot 2.** Op niveau 0 rijdt de mens. Waarschuwingen en noodremmen voor een kort moment tellen niet als automatisch rijden: een auto met alleen zulke systemen is niveau 0. Niveau 1 is een systeem dat langere tijd stuurt, zoals rijstrookcentrering, of een systeem voor de snelheid en de afstand tot de voorligger, zoals adaptieve cruisecontrol. Allebei tegelijk is niveau 2. Zulke systemen heten **advanced driver-assistance systems**, of ADAS. Op niveau 1 en 2 rijdt de mens nog steeds, ook met de handen van het stuur en de voeten van de pedalen. Op de kaart van SAE staat dat je deze systemen voortdurend in de gaten moet houden.

        **Automatisch rijden: niveau 3 tot 5.** Vanaf niveau 3 doet het systeem al het rijwerk en let het zelf op de weg. Op niveau 3 mag de persoon op de bestuurdersstoel wegkijken, en neemt de persoon over als het systeem erom vraagt. Op niveau 4 neemt het systeem ook zelf over: als er iets misgaat, brengt het systeem het voertuig veilig tot stilstand, en niemand hoeft te rijden. Op niveau 5 doet het systeem dat op elke weg en onder alle omstandigheden waarin een mens kan rijden; geen auto kan dat nu. Het **SAE-niveau** van een systeem volgt uit drie vragen, van boven naar beneden.
        """),
        mo.Html(C.levels_html(L.lang)),
        mo.md(r"""
        **Waar het werkt.** Niveau 1 tot 4 werken alleen onder vaste omstandigheden. Het **operational design domain**, of ODD, van een systeem zegt op welke wegen, bij welke snelheden, bij welk weer en op welke tijden van de dag het systeem werkt. Daarbuiten vraagt een systeem van niveau 3 de mens om over te nemen, en stopt een systeem van niveau 4 veilig of start het niet. Drive Pilot van Mercedes-Benz, een systeem van niveau 3, mocht in Californië vanaf juni 2023 rijden op bepaalde snelwegen, tot 40 mijl per uur, ongeveer 64 km/u, en alleen overdag. De robotaxi's van Waymo rijden op niveau 4, binnen een vast gebied in elke stad. Ook makers van bezorgrobots op de stoep spreken van niveau 4, al gaat J3016 over voertuigen op de weg.
        """),
        mo.Html(C.odd_html(L.lang)),
        mo.md(r"""
        **Wat het betekent.** Een niveau hoort bij een systeem, niet bij een auto: één auto kan een systeem van niveau 2 hebben voor buitenwegen en een systeem van niveau 3 voor opstoppingen. Ook de naam op de knop zegt niets over het niveau: Full Self-Driving (Supervised) van Tesla is niveau 2. En mensen halen de niveaus door elkaar. In een enquête van het Amerikaanse instituut voor verkeersveiligheid IIHS uit 2022 zei 53% van de bestuurders met Super Cruise en 42% van de bestuurders met Autopilot de eigen auto als zelfrijdend te behandelen.

        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **SAE-niveau** | een van de zes niveaus van de norm SAE J3016, van 0 tot 5: wie stuurt en de snelheid houdt, wie op de weg let, wie overneemt, en waar | `sae_level` |
        | **advanced driver-assistance system** (ADAS) | een systeem dat de mens helpt met rijden, zoals adaptieve cruisecontrol of rijstrookcentrering, terwijl de mens zelf blijft rijden: niveau 1 en 2 | `support_level` |
        | **operational design domain** (ODD) | de omstandigheden waarin een systeem mag werken: welke wegen, snelheden, weer en tijden van de dag | `inside_odd` |
        | fallback | overnemen als er iets misgaat: door de mens tot en met niveau 3, door het systeem op niveau 4 en 5 | `"fallback"` |
        """),
        L.watch_out("De domeinen en ritten in deze les zijn verzonnen. Een echt systeem heeft een domein van de fabrikant met goedkeuring van de overheid, en de handleiding zegt wat de persoon op de bestuurdersstoel moet doen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je het niveau van een systeem:

    1. Vraag of het systeem zelf overneemt als er iets misgaat. Zo ja: niveau 5 als het systeem overal werkt, en niveau 4 als het systeem in een vast gebied werkt, het ODD.
    2. Zo nee: vraag of het systeem zelf op de weg let. Zo ja: niveau 3. De mens mag wegkijken, en neemt over als het systeem erom vraagt.
    3. Zo nee: tel hoeveel van sturen en snelheid het systeem tegelijk doet. Geen is niveau 0, één is niveau 1, allebei is niveau 2. De mens rijdt nog steeds.
    4. Controleer het ODD: het systeem werkt alleen op de wegen, bij de snelheden en onder de omstandigheden waarin het mag werken.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept, voor een filepiloot op niveau 3. Het systeem blijft rijden na de vraag aan de mens om over te nemen: de VN-regels voor zulke systemen, R157, laten het systeem op zijn vroegst 10 seconden na de vraag zelf stoppen. Hoe ver komt de auto in deze 10 seconden? `_kmh` loopt over drie snelheden, `_ms` is de snelheid in meter per seconde, en de cel print de snelheid en de meters in 10 seconden, afgerond. Voer de cel uit.
    """)
    return


@app.cell
def example_takeover():
    for _kmh in [30, 60, 130]:     # speeds in km/h
        _ms = _kmh / 3.6               # meters per second
        print(_kmh, round(_ms * 10))   # meters in 10 seconds
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Op 60 km/u rijdt de auto 167 m voordat de mens weer moet rijden; op 130 km/u, de topsnelheid van R157 sinds januari 2023, 361 m. Mensen hebben deze tijd nodig: in een overzicht van 129 studies uit 2019 deden bestuurders gemiddeld 2,7 seconden over het overnemen, en sommige bijna 20 seconden. Op niveau 3 moet de mens klaarzitten om over te nemen, en op niveau 2 mag de mens nooit wegkijken.

    Hieronder zet de schuif het niveau; het plaatje toont wie elke taak doet.
    """)
    return


@app.cell(hide_code=True)
def explore_level_cell():
    explore_level = L.explore("level", "Niveau", lambda _v: C.level_frame(_v, L.lang),
                              start=C.START_LEVEL, values=list(C.STOPS), role="",
                              task="Zoek het laagste niveau waarop je je ogen van de weg mag halen terwijl het systeem rijdt.")
    explore_level
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Tot en met niveau 2 let je zelf op de weg, ook als het systeem stuurt en de snelheid houdt. Vanaf niveau 3 let het systeem op de weg: niveau 3 is het laagste niveau waarop je mag wegkijken, en je neemt nog steeds over als het systeem erom vraagt. Vanaf niveau 4 hoeft niemand over te nemen, en een voertuig van niveau 4 kan zelfs zonder stuur of pedalen komen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_support_level():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Sturen, snelheid of allebei

        `support_level(feature)` krijgt een systeem van een auto als dict, met `True` of `False` onder `"steers"` en `"speed"`, en moet het niveau als rijhulp geven: hoeveel van de twee taken het systeem tegelijk doet. `level` begint op 0, en elke `if`-regel telt 1 op als het systeem deze taak doet. Vervang de twee keer `...`. De check roept `support_level(HIGHWAY_ASSIST)` aan, een systeem dat stuurt en de snelheid houdt, en probeert vier andere systemen. Het plaatje toont het niveau volgens jouw functie voor vijf systemen.
        """),
        L.task("Vul de twee keer `...` in, zodat `support_level` telt hoeveel van sturen en snelheid een systeem doet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_support_level():
    box_support_level = L.code_box("support_level", lines=8)
    box_support_level
    return (box_support_level,)


@app.cell(hide_code=True)
def check_support_level(box_support_level):
    result_support_level = L.check("support_level", box_support_level.value)
    result_support_level
    return (result_support_level,)


@app.cell(hide_code=True)
def hints_support_level():
    L.hints(
        "support_level",
        [
            "Stap 3 van het recept. `level` begint op 0. Wat moet er met `level` gebeuren als het systeem stuurt?",
            "Elk van de twee `if`-regels telt 1 op bij wat er al in `level` staat; `level = 1` gooit weg wat er stond.",
            "`level = level + 1` op de regel van `\"steers\"`, en `level = ___` op de regel van `\"speed\"`",
        ],
        why="`HIGHWAY_ASSIST` stuurt, en zo gaat `level` van 0 naar 1; het systeem houdt ook de snelheid, en zo gaat `level` van 1 naar 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sae_level():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het niveau van een systeem

        `sae_level(feature)` krijgt een systeem met `True` of `False` onder vijf keys: `"steers"` en `"speed"` zoals in oefening 1, `"watches"` als het systeem zelf op de weg let, `"fallback"` als het systeem zelf overneemt als er iets misgaat, en `"everywhere"` als het systeem op elke weg werkt. De functie moet het SAE-niveau geven, met de vragen van het recept in dezelfde volgorde. De eerste `if` stelt de vraag van stap 1, de `if` daarbinnen kiest tussen 5 en 4, de volgende `if` beslist over niveau 3, en de laatste regel roept `support_level` aan, de eigen versie van de course uit oefening 1, voor niveau 0 tot 2. Vervang de twee keer `...` door een key van `feature` tussen vierkante haken, zoals `feature["speed"]`. De check roept `sae_level(ROBOTAXI)` aan, een taxi zonder bestuurder in een vast gebied, en probeert zeven andere voertuigen. Het plaatje toont het niveau volgens jouw functie voor zeven voertuigen.
        """),
        L.task("Vul de twee keer `...` in, zodat `sae_level` het SAE-niveau van een systeem geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sae_level():
    box_sae_level = L.code_box("sae_level", lines=9)
    box_sae_level
    return (box_sae_level,)


@app.cell(hide_code=True)
def check_sae_level(box_sae_level):
    result_sae_level = L.check("sae_level", box_sae_level.value)
    result_sae_level
    return (result_sae_level,)


@app.cell(hide_code=True)
def hints_sae_level():
    L.hints(
        "sae_level",
        [
            "Stap 1 en 2 van het recept. Wat onderscheidt niveau 5 van niveau 4, en wat onderscheidt niveau 3 van niveau 2?",
            "Niveau 5 werkt overal, niveau 4 in een vast gebied. Op niveau 3 let het systeem op de weg, op niveau 2 de mens.",
            "`if feature[\"everywhere\"]:` binnenin, en `if ___:` voor niveau 3",
        ],
        why="`ROBOTAXI` neemt zelf over, en zo klopt de eerste `if`; de robotaxi werkt niet overal, en zo klopt de `if` daarbinnen niet, en de functie geeft 4.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_inside_odd():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Binnen het domein

        `inside_odd(odd, now)` krijgt het operational design domain van een systeem en een moment van een rit, allebei als dict, en moet `True` geven als het systeem op dat moment mag rijden. `odd` bevat het soort weg onder `"road"`, de topsnelheid in km/u onder `"max_speed"` en het minste zicht in meter onder `"min_sight"`; `now` bevat de weg, de snelheid en het zicht van dit moment onder `"road"`, `"speed"` en `"sight"`. Elke `if`-regel geeft `False` zodra één voorwaarde niet klopt: een ander soort weg, te snel, of te weinig zicht. Vervang de twee keer `...` door de weg en de topsnelheid uit `odd`. De check roept `inside_odd(JAM_ODD, {"road": "highway", "speed": 80, "sight": 400})` aan en probeert nog negen momenten en domeinen. Het plaatje toont de minuten van een rit waarin jouw functie de filepiloot laat rijden.
        """),
        L.task("Vul de twee keer `...` in, zodat `inside_odd` zegt of een systeem op dit moment mag rijden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_inside_odd():
    box_inside_odd = L.code_box("inside_odd", lines=9)
    box_inside_odd
    return (box_inside_odd,)


@app.cell(hide_code=True)
def check_inside_odd(box_inside_odd):
    result_inside_odd = L.check("inside_odd", box_inside_odd.value)
    result_inside_odd
    return (result_inside_odd,)


@app.cell(hide_code=True)
def hints_inside_odd():
    L.hints(
        "inside_odd",
        [
            "Stap 4 van het recept. De derde `if` vergelijkt het zicht van `now` al met het zicht in `odd`. Welke keys van `odd` bevatten de weg en de topsnelheid?",
            "`now` bevat dit moment en `odd` de grenzen van het systeem: vergelijk elke waarde van `now` met de grens in `odd`.",
            "`if now[\"road\"] != odd[\"road\"]:`, en `if now[\"speed\"] > ___:`",
        ],
        why="Op 80 km/u is `now[\"speed\"] > odd[\"max_speed\"]` gelijk aan `80 > 60`, en dat is `True`: de functie geeft `False`, en de mens moet rijden.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_manual():
    mo.md(r"""
    ### Oefening 4. Wat de handleiding zegt
    """)
    return


@app.cell(hide_code=True)
def choice_manual_cell():
    choice_manual = L.choice(
        "manual",
        question="In de handleiding van een auto staat: op snelwegen stuurt het systeem en houdt het afstand, en je houdt steeds je ogen op de weg. Welk niveau is het?",
        options={
            "right": "Niveau 2: jij rijdt nog",
            "three": "Niveau 3: het systeem stuurt en houdt zelf afstand",
            "four": "Niveau 4: het rijdt zelf op snelwegen",
        },
        correct="right",
        why={
            "right": "Het systeem stuurt en houdt de snelheid tegelijk, twee van de taken, en jij let op de weg: niveau 2, welke naam er ook op de knop staat. Op niveau 3 zou het systeem op de weg letten, en zou jij mogen wegkijken.",
            "three": "Wie let hier op de weg: het systeem, of jij?",
            "four": "Wie neemt over als er iets misgaat: het systeem, of jij?",
        },
    )
    choice_manual
    return (choice_manual,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Auto's namen de taken van de bestuurder één voor één over. In 1958 verkocht Chrysler cruisecontrol onder de naam Auto-Pilot, naar een patent van de ingenieur Ralph Teetor uit 1948. Mitsubishi bood in 1995 een cruisecontrol met een laser voor de afstand, en Mercedes-Benz vanaf eind 1998 een versie met radar, Distronic. Na de robotauto's van de DARPA-races van 2004 tot 2007 hadden fabrikanten en overheden woorden nodig voor hoeveel een auto zelf doet. Het Duitse onderzoeksinstituut voor wegen BASt beschreef in 2012 vijf graden, van alleen de bestuurder tot volledig geautomatiseerd, en de Amerikaanse verkeersveiligheidsdienst NHTSA in mei 2013 vijf niveaus, van 0 tot 4. SAE International publiceerde J3016 in januari 2014, met zes niveaus, en herzag de norm in 2016, in 2018, in 2021 samen met ISO, en in september 2026; in september 2016 nam de Amerikaanse overheid de niveaus over. In maart 2021 leasede Honda in Japan 100 auto's met een filepiloot op niveau 3, en Mercedes-Benz verkocht Drive Pilot vanaf mei 2022 in Duitsland en vanaf 2023 in Nevada en Californië. In 2026 haalde Mercedes-Benz Drive Pilot voorlopig uit de nieuwe S-Klasse, en schrapte BMW het eigen systeem van niveau 3, terwijl de robotaxi's van Waymo in een week in december meer dan 925.000 ritten reden, in 15 Amerikaanse steden.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De robotauto's uit [Races en toernooien: hoe wedstrijden de robotica vooruit helpen](/course/open/rob-challenges?lang=nl) reden zonder iemand erin door de woestijn en door een stad, in een race met vaste regels. Op de openbare weg is de vraag wie er rijdt, en de niveaus geven het antwoord: tot en met niveau 2 de mens, vanaf niveau 3 het systeem, binnen het operational design domain. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les bekijk je auto's op niveau 4 met betalende passagiers, en hoe je de ongelukken van deze auto's vergelijkt met de ongelukken van mensen, in *Auto's zonder bestuurder: robotaxi's vandaag*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_manual, result_inside_odd, result_sae_level, result_support_level):
    L.wrap_up(result_support_level, result_sae_level, result_inside_odd, choice_manual)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
