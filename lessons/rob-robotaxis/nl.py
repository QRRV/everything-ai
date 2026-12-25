# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-robotaxis. Route: course/route/lessen/robotica.yaml. Checks, the made-up fleet and the rates of people, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-robotaxis", "nl")
    C = L.checks   # the made-up fleet, the rates of people per kind of road, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_level():
    quick_level = L.choice(
        "quick-level",
        question="Een taxi rijdt in één deel van een stad met niemand achter het stuur. Gaat er iets mis, dan stopt de taxi zelf veilig. Welk niveau is dat?",
        options={
            "right": "Niveau 4",
            "five": "Niveau 5, want niemand hoeft te rijden",
            "three": "Niveau 3, want het werkt in één vast gebied",
        },
        correct="right",
        why={
            "right": "Het systeem neemt zelf over als er iets misgaat, en alleen in een vast gebied: niveau 4. De robotaxi's van deze les rijden op dat niveau.",
            "five": "Werkt een auto van niveau 5 in één deel van een stad, of op elke weg? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
            "three": "Wie neemt op niveau 3 over als er iets misgaat? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
        },
    )
    quick_level
    return (quick_level,)


@app.cell(hide_code=True)
def quick_check_odd():
    quick_odd = L.choice(
        "quick-odd",
        question="Wat zegt het operational design domain (ODD) van een systeem?",
        options={
            "right": "Waar en wanneer het mag werken",
            "level": "Welk van de zes niveaus van SAE J3016 het heeft",
            "maker": "Welk bedrijf het bouwde, en wanneer het getest is",
        },
        correct="right",
        why={
            "right": "Het ODD noemt de wegen, snelheden, het weer en de tijden van de dag waarin een systeem mag werken. Het ODD van een robotaxi is vaak een deel van een stad, en dat telt mee in de cijfers over ongelukken, zoals deze les laat zien.",
            "level": "Geeft het ODD het niveau, of de omstandigheden? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
            "maker": "Gaat het ODD over wie een systeem maakte, of over waar het werkt? Zie [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl).",
        },
    )
    quick_odd
    return (quick_odd,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In één week van december 2026 gaf Waymo meer dan 925.000 ritten met robotaxi's in 15 Amerikaanse steden, met meer dan 7000 auto's en niemand achter het stuur (Waymo, 22 december 2026). Apollo Go van Baidu rijdt in 30 steden, de meeste in China (oktober 2026), en in Zagreb, in Kroatië, begonnen op 10 september 2026 ritten zonder iemand achter het stuur, voor genodigden. Twee vragen komen steeds terug: zijn deze auto's veiliger dan mensen, en wie helpt als er een vastloopt? Het antwoord op de eerste vraag komt in ongelukken per miljoen mijl, en dat antwoord klopt alleen als de robotaxi's en de mensen op dezelfde soort wegen reden. In deze les bereken je de ongelukscijfers van een verzonnen vloot en vergelijk je de cijfers met mensen op dezelfde wegen; ook zie je wat remote assistance doet.

    **Een voorbeeld uit het dagelijks leven.** Twee fietsers houden een dagboek bij van elke val. De ene fietser rijdt door een drukke binnenstad, de andere over rustige landweggetjes, en de fietser in de stad valt per kilometer twee keer zo vaak. Fietst de fietser in de stad slechter? Dat weet je pas als allebei dezelfde wegen rijden. Robotaxi's rijden vooral in drukke steden, en mensen rijden overal: een zuivere vergelijking zet robotaxi's en mensen op dezelfde wegen.
    """)
    return


@app.cell(hide_code=True)
def predict_roads():
    guess_roads = L.guess(
        "guess-roads",
        question="Een verzonnen vloot robotaxi's heeft 2,5 ongelukken per miljoen mijl. Mensen in hetzelfde land hebben 2,1 op alle wegen samen. Zijn de robotaxi's minder veilig?",
        options={
            "right": "Dat hangt af van de wegen",
            "yes": "Ja, 2,5 is meer dan 2,1",
            "no": "Nee, robots zijn altijd de veiligere bestuurders",
        },
        reveal="**Dat hangt af van de wegen.** De robotaxi's van deze les rijden 70% van de mijlen in drukke stadsstraten, waar mensen 4 ongelukken per miljoen mijl hebben; mensen rijden de helft van de mijlen op snelwegen, waar mensen 1,2 hebben. Op de wegen van de robotaxi's zelf zouden mensen 3,32 ongelukken per miljoen mijl hebben: de robotaxi's hebben er ongeveer een kwart minder. Dat reken je uit in oefening 3.",
    )
    guess_roads
    return (guess_roads,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Robotaxi's.** Een **robotaxi** is een taxi op niveau 4: niemand zit achter het stuur, en de auto neemt zelf over als er iets misgaat, binnen het operational design domain, zoals een deel van een stad. Passagiers bestellen een rit in een app, net als bij elke andere taxidienst. Waymo, een bedrijf van Alphabet, rijdt in 15 Amerikaanse steden (december 2026). Apollo Go en Pony.ai rijden in Chinese steden, Pony.ai eind september 2026 met 2768 robotaxi's, en WeRide rijdt in China, Abu Dhabi en Dubai. Tesla begon in juni 2025 in Austin met een veiligheidsmedewerker in de auto, en reed vanaf januari 2026 ook zonder zo iemand. Zoox, van Amazon, rijdt in Las Vegas in een voertuig zonder stuur of pedalen.

        **Hulp op afstand.** Ook een auto op niveau 4 komt situaties tegen waar de auto alleen niet uitkomt: een straat afgezet door de politie, een omgevallen boom, een wegwerker met een gebaar om door te rijden. De auto stopt dan op een veilige plek en vraagt een persoon op afstand om hulp. Dat is **remote assistance**: de persoon bekijkt de beelden van de camera's en geeft informatie, zoals welke kant de auto op kan, en de auto beslist zelf en rijdt verder. SAE J3016 houdt dit apart van remote driving, waarbij een persoon op afstand de auto bestuurt.
        """),
        mo.Html(C.assist_html(L.lang)),
        mo.md(r"""
        Waymo noemt de eigen remote assistance fleet response. In februari 2026 schreef Waymo dat er wereldwijd ongeveer 70 helpers aan het werk waren, voor ongeveer 3000 auto's, en tijdens een hoorzitting in de Amerikaanse Senaat zei het bedrijf in dezelfde maand dat een deel van deze helpers in de Filipijnen werkt. Cruise, het robotaxibedrijf van General Motors, zei in november 2023 dat de eigen auto's 2 tot 4% van de tijd hulp op afstand kregen, ongeveer elke vier à vijf mijl. Toen een stroomstoring op 20 december 2025 de verkeerslichten in ongeveer een derde van San Francisco uitschakelde, vroegen de auto's van Waymo bij donkere kruispunten om zoveel bevestigingen dat de antwoorden laat kwamen; auto's stonden stil in het verkeer, en Waymo legde de dienst stil. Daarna kreeg de hele vloot een update.

        **Ongelukken per miljoen mijl.** Voor een vergelijking van de veiligheid tel je ongelukken per afstand: het aantal ongelukken gedeeld door de mijlen, maal een miljoen, het ongelukscijfer per miljoen mijl. De bedrijven tellen in mijlen, de maat van de Verenigde Staten; een mijl is ongeveer 1,6 km. Waymo publiceert de eigen ongelukken naast een menselijke maatstaf: in 339,1 miljoen mijl met niemand op de bestuurdersstoel, tot september 2026, hadden de auto's van Waymo 95% minder ongelukken met ernstig letsel of erger dan mensen op dezelfde wegen gehad zouden hebben, en 84% minder ongelukken met enig letsel (Waymo, december 2026). Deze maatstaf komt uit bij de politie gemelde ongelukken en de mijlen van mensen in dezelfde gebieden, op de soorten weg waar Waymo rijdt, zonder snelwegen. De verzekeraar Swiss Re vergeleek de schadeclaims van 25,3 miljoen mijl van Waymo met de schadeclaims van mensen, en vond 88% minder claims voor schade aan spullen en 92% minder voor letsel (december 2024).

        **Dezelfde wegen.** Een ongelukscijfer hangt af van waar je rijdt. Stadsstraten, met kruispunten, fietsers en geparkeerde auto's, hebben meer ongelukken per mijl dan snelwegen, en robotaxi's rijden vooral in steden. Een zuivere vergelijking vraagt hoeveel ongelukken mensen op de wegen van de robotaxi's zelf zouden hebben: per soort weg het cijfer van mensen maal de mijlen van de robotaxi's.
        """),
        mo.Html(C.mix_html(L.lang)),
        mo.md(r"""
        In de verzonnen getallen hierboven hebben de robotaxi's meer ongelukken per miljoen mijl dan mensen op alle wegen samen, 2,5 tegen 2,1, en minder op elk soort weg. Mensen rijden de helft van de mijlen op veilige snelwegen, en de robotaxi's 70% in drukke stadsstraten: door elkaar gehaald verdwijnt dat verschil. Ook de andere omstandigheden moeten kloppen: het weer, de tijd van de dag, en welke ongelukken meetellen, zoals alleen ongelukken met letsel, of ook een kras op een parkeerplaats.

        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **robotaxi** | een taxi op niveau 4: niemand achter het stuur, binnen het operational design domain, zoals een deel van een stad | `ROBOT_MILES` |
        | **remote assistance** | een persoon op afstand geeft een vastgelopen robotaxi informatie, zoals welke kant de auto op kan, en de auto rijdt zelf verder | |
        | ongelukscijfer | ongelukken per miljoen mijl: het aantal ongelukken gedeeld door de mijlen, maal een miljoen | `crash_rate` |
        | menselijke maatstaf | het ongelukscijfer dat mensen op dezelfde wegen, onder dezelfde omstandigheden, zouden hebben | `expected_human` |
        """),
        L.watch_out("De vloot, de wegen en de cijfers in deze les zijn verzonnen, met getallen van dezelfde grootte als gepubliceerde cijfers. Echte vergelijkingen letten ook op de soort ongeluk, het weer en de tijd van de dag, en bedrijven en onderzoekers zijn het niet altijd eens over hoe dat moet."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vergelijk je de ongelukken van een vloot robotaxi's met de ongelukken van mensen:

    1. Bereken het ongelukscijfer: het aantal ongelukken gedeeld door de mijlen, maal een miljoen.
    2. Tel voor een hele vloot eerst alle ongelukken en alle mijlen op, en deel dan. Een maand met weinig mijlen zegt op zichzelf weinig.
    3. Bereken de menselijke maatstaf: per soort weg geeft het cijfer van mensen maal de mijlen van de vloot, gedeeld door een miljoen, het aantal ongelukken; alle ongelukken samen over alle mijlen geven het cijfer.
    4. Kijk of de rest ook klopt: dezelfde soort ongeluk, hetzelfde weer, dezelfde tijden van de dag.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept, voor de verzonnen vloot van deze les. In de eerste maand reed de vloot 0,2 miljoen mijl en had de vloot 2 ongelukken; in maand 6 reed de vloot 3,5 miljoen mijl in één maand. `_crashes` en `_miles` bevatten de zes maanden, `_rates` deelt de twee maand voor maand, en de cel print het cijfer van elke maand en het gemiddelde van de zes cijfers, afgerond. Voer de cel uit.
    """)
    return


@app.cell
def example_months():
    import numpy as np

    _crashes = np.array([2, 0, 3, 5, 6, 9])               # crashes per month
    _miles = np.array([0.2, 0.5, 1.3, 2.0, 2.5, 3.5])     # millions of miles per month
    _rates = _crashes / _miles                            # crashes per million miles
    print(np.round(_rates, 1))
    print(round(np.mean(_rates), 1))
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Maand 1 geeft op zichzelf 10 ongelukken per miljoen mijl, en maand 2 geeft 0: met weinig mijlen verschuift één ongeluk meer of minder het cijfer flink. Het gemiddelde van de zes cijfers is 3,3 en telt de kleine maanden even zwaar als de grote. Alle ongelukken over alle mijlen geven 2,5, want 25 in 10 miljoen is 2,5 per miljoen: dat berekent oefening 2. Zeldzame ongelukken vragen veel mijlen: in 2016 rekenden onderzoekers van RAND uit dat een vloot ongeveer 275 miljoen mijl zonder dode zou moeten rijden om met 95% zekerheid te laten zien dat de vloot niet meer doden geeft dan Amerikaanse bestuurders, met toen 1,09 doden per 100 miljoen mijl. Voor 20% minder doden zou het ongeveer 5 miljard mijl kosten.

    Hieronder zet de schuif hoeveel van de mijlen van de robotaxi's in stadsstraten liggen; de rest gaat naar doorgaande wegen en snelwegen, twee tegen één.
    """)
    return


@app.cell(hide_code=True)
def explore_share_cell():
    explore_share = L.explore("share", "Stadsstraten (%)", lambda _v: C.share_frame(_v, L.lang),
                              start=C.START_SHARE, values=list(C.SHARES), role="",
                              task="Zoek het laagste aandeel stadsstraten waarbij de robotaxi's slechter lijken dan mensen op alle wegen, terwijl de robotaxi's op de eigen wegen beter blijven.")
    explore_share
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Vanaf 50% stadsstraten hebben de robotaxi's meer ongelukken per miljoen mijl dan de 2,1 van mensen op alle wegen, en nog steeds ongeveer een kwart minder dan mensen op dezelfde wegen. Een vloot met vooral drukke steden kan er in een simpele vergelijking slechter uitzien en toch veiliger zijn op de eigen wegen. Bedrijven vergelijken dan ook met een menselijke maatstaf op dezelfde wegen, en onderzoekers van buiten kijken na hoe de maatstaf gemaakt is.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_crash_rate():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Ongelukken per miljoen mijl

        `crash_rate(crashes, miles)` krijgt een aantal ongelukken en de gereden mijlen, en moet de ongelukken per miljoen mijl geven. `per_mile` is het aantal ongelukken per mijl, en de `return`-regel maakt daar een cijfer per miljoen mijl van; `MILLION` is `1_000_000`. Vervang de twee keer `...`. De check roept `crash_rate(25, 10_000_000)` aan, de hele verzonnen vloot, en probeert er nog vijf. Het plaatje toont het cijfer volgens jouw functie voor de vloot en voor elk soort weg.
        """),
        L.task("Vul de twee keer `...` in, zodat `crash_rate` de ongelukken per miljoen mijl geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_crash_rate():
    box_crash_rate = L.code_box("crash_rate", lines=5)
    box_crash_rate
    return (box_crash_rate,)


@app.cell(hide_code=True)
def check_crash_rate(box_crash_rate):
    result_crash_rate = L.check("crash_rate", box_crash_rate.value)
    result_crash_rate
    return (result_crash_rate,)


@app.cell(hide_code=True)
def hints_crash_rate():
    L.hints(
        "crash_rate",
        [
            "Stap 1 van het recept. De ongelukken per mijl zijn het aantal ongelukken gedeeld door wat?",
            "`crashes / miles` is een heel klein getal, zoals 0,0000025 ongelukken per mijl. Maal een miljoen zijn dat ongelukken per miljoen mijl, en de les noemt een miljoen `MILLION`.",
            "`per_mile = crashes / miles`, en `return per_mile * ___`",
        ],
        why="`25 / 10_000_000` is `0.0000025` ongelukken per mijl, en maal `MILLION` is dat `2.5` ongelukken per miljoen mijl.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fleet_rate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De hele vloot

        `fleet_rate(crashes, miles)` krijgt twee arrays met één getal per maand, de ongelukken en de mijlen van een vloot, en moet één cijfer voor de hele vloot geven: alle ongelukken over alle mijlen, per miljoen mijl. `all_crashes` en `all_miles` tellen de maanden op, en de laatste regel roept `crash_rate` aan, de eigen versie van de course uit oefening 1. Vervang de twee keer `...`, elk door `np.sum` van een array. De check roept `fleet_rate(CRASHES, MILES)` aan, de zes maanden van de verzonnen vloot, en probeert er nog vijf vloten. Het plaatje toont elke maand en het cijfer volgens jouw functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `fleet_rate` het ongelukscijfer van de hele vloot geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fleet_rate():
    box_fleet_rate = L.code_box("fleet_rate", lines=6)
    box_fleet_rate
    return (box_fleet_rate,)


@app.cell(hide_code=True)
def check_fleet_rate(box_fleet_rate):
    result_fleet_rate = L.check("fleet_rate", box_fleet_rate.value)
    result_fleet_rate
    return (result_fleet_rate,)


@app.cell(hide_code=True)
def hints_fleet_rate():
    L.hints(
        "fleet_rate",
        [
            "Stap 2 van het recept. Het cijfer van een vloot is alle ongelukken over alle mijlen. Hoe tel je de getallen in een array op?",
            "`np.sum(crashes)` telt de ongelukken van alle maanden op tot één getal. Doe hetzelfde voor de mijlen.",
            "`all_crashes = np.sum(crashes)`, en `all_miles = ___`",
        ],
        why="`np.sum(CRASHES)` is 25 en `np.sum(MILES)` is 10.000.000, en `crash_rate(25, 10_000_000)` geeft `2.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_expected_human():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Mensen op dezelfde wegen

        `expected_human(human_rates, miles)` krijgt de ongelukscijfers van mensen op elk soort weg en de mijlen van de robotaxi's op elk soort weg, en moet het cijfer geven dat mensen op de mijlen van de robotaxi's zouden hebben: de menselijke maatstaf. `crashes` bevat de ongelukken van mensen op elk soort weg, het cijfer maal de mijlen gedeeld door `MILLION`, en de `return`-regel roept `crash_rate` aan met alle ongelukken samen en alle mijlen, `np.sum(miles)`. Vervang de twee keer `...`. De check roept `expected_human(HUMAN_RATES, ROBOT_MILES)` aan: de cijfers van mensen, 4, 2 en 1,2 in stadsstraten, op doorgaande wegen en op snelwegen, en de 7, 2 en 1 miljoen mijl van de robotaxi's daar. De check probeert er nog vijf. Het plaatje toont de robotaxi's naast wat jouw functie geeft voor mensen op dezelfde wegen en op de eigen wegen.
        """),
        L.task("Vul de twee keer `...` in, zodat `expected_human` het cijfer van mensen op de wegen van de robotaxi's geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected_human():
    box_expected_human = L.code_box("expected_human", lines=6)
    box_expected_human
    return (box_expected_human,)


@app.cell(hide_code=True)
def check_expected_human(box_expected_human):
    result_expected_human = L.check("expected_human", box_expected_human.value)
    result_expected_human
    return (result_expected_human,)


@app.cell(hide_code=True)
def hints_expected_human():
    L.hints(
        "expected_human",
        [
            "Stap 3 van het recept. Mensen hebben in stadsstraten 4 ongelukken per miljoen mijl, en de robotaxi's reden daar 7 miljoen mijl. Hoeveel ongelukken zouden mensen daar gehad hebben?",
            "Ongelukken krijg je met het cijfer maal de mijlen gedeeld door een miljoen: 4 × 7.000.000 / 1.000.000 is 28. `crashes` doet dat voor elk soort weg tegelijk; daarna gaan alle ongelukken samen naar `crash_rate`.",
            "`crashes = human_rates * miles / MILLION`, en `return crash_rate(___, np.sum(miles))`",
        ],
        why="`crashes` is `[28, 4, 1.2]`, samen 33,2 ongelukken in 10 miljoen mijl, en `crash_rate(33.2, 10_000_000)` geeft `3.32`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_remote():
    mo.md(r"""
    ### Oefening 4. Hulp op afstand
    """)
    return


@app.cell(hide_code=True)
def choice_remote_cell():
    choice_remote = L.choice(
        "remote",
        question="Een robotaxi stopt bij een straat afgezet met lint en vraagt om hulp. Wat doet de persoon van remote assistance?",
        options={
            "right": "Zeggen welke kant de auto op kan",
            "drive": "Het stuur op afstand overnemen en de auto om het lint heen sturen",
            "tow": "De rit stoppen en een sleepwagen sturen",
        },
        correct="right",
        why={
            "right": "Remote assistance geeft de auto informatie, zoals een weg om het lint heen, en de auto toetst dat aan wat de auto zelf ziet en rijdt zelf verder. Een auto op afstand besturen is remote driving, en SAE J3016 houdt dat apart.",
            "drive": "Wie bestuurt een robotaxi op niveau 4 de hele tijd, ook als de auto om hulp vraagt?",
            "tow": "Heeft een auto een sleepwagen nodig als de auto alleen wil weten welke kant de auto op kan?",
        },
    )
    choice_remote
    return (choice_remote,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Google begon in 2009 aan een project voor zelfrijdende auto's, en op 20 oktober 2015 gaf een van de auto's van het project een rit op de openbare weg in Austin, met niemand achter het stuur; in december 2016 werd het project Waymo, een bedrijf van Alphabet. In augustus 2016 begon nuTonomy in Singapore, in de wijk one-north, een proef met robotaxi's voor genodigde bewoners, met een ingenieur aan boord. In september 2016 gaf Uber ritten in Pittsburgh in vier zelfrijdende auto's, elk met een veiligheidsbestuurder en een ingenieur aan boord, en om de paar mijl nam een mens het stuur over. Waymo One begon in december 2018 in Phoenix met getrainde bestuurders achter het stuur, en stelde ritten zonder bestuurder op 8 oktober 2020 open voor iedereen. Op 10 augustus 2023 liet de California Public Utilities Commission Waymo en Cruise in San Francisco op elk uur van de dag ritprijzen vragen. Op 2 oktober 2023 reed een auto van Cruise een voetganger aan, nadat een doorrijdende automobilist de voetganger voor de auto had geslingerd; daarna trok de auto ongeveer 20 voet op, zo'n 6 m, en sleepte de voetganger mee. Op 24 oktober schorste de Californische DMV de vergunningen van Cruise voor rijden zonder bestuurder, en in december 2024 stopte General Motors met het geld voor de robotaxi's van Cruise. Waymo groeide van 50.000 betaalde ritten per week in mei 2024 naar 500.000 in maart 2026.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Wie rijdt er? De niveaus van automatisch rijden](/course/open/rob-driving-levels?lang=nl) deelde systemen in naar wie er rijdt; een robotaxi is niveau 4, met niemand achter het stuur en een persoon op afstand als helper als de auto vastloopt. De veiligheid van robotaxi's is een kwestie van goed tellen: ongelukken per miljoen mijl, vergeleken met mensen op dezelfde wegen. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les zoek je uit waar een auto staat, door wat de lidar ziet te vergelijken met een gedetailleerde kaart, in *Weten waar je rijdt: sensoren en HD-kaarten van een zelfrijdende auto*.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_remote, result_crash_rate, result_expected_human, result_fleet_rate):
    L.wrap_up(result_crash_rate, result_fleet_rate, result_expected_human, choice_remote)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
