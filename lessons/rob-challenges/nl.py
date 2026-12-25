# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson rob-challenges. Route: course/route/lessen/robotica.yaml. Checks, the race logs, the results, the stops of the slider and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-challenges", "nl")
    C = L.checks   # RACE_2004, RACE_2005, LIMIT, DRC_2015, the stops of the slider


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hours():
    quick_hours = L.choice(
        "quick-hours",
        question="Een robot heeft een accu van 1500 Wh en gebruikt gemiddeld 300 W. Hoeveel uur gaat één accu mee?",
        options={
            "right": "5 uur",
            "times": "450.000 uur: 1500 keer 300",
            "inverted": "0,2 uur: 300 / 1500",
        },
        correct="right",
        why={
            "right": "Uren = Wh / W: 1500 / 300 = 5 uur. In deze les reken je ook tijden om naar uren: de uren, minuten en seconden van een robotauto in een race.",
            "times": "Gaat een accu langer mee als de robot meer watt gebruikt? Zie [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).",
            "inverted": "Wat komt boven de deelstreep: de energie in de accu, of het vermogen dat de robot elk uur gebruikt? Zie [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).",
        },
    )
    quick_hours
    return (quick_hours,)


@app.cell(hide_code=True)
def quick_check_claim():
    quick_claim = L.choice(
        "quick-claim",
        question="Figure noemt 5 uur op één accu voor Figure 03, bij de hoogste prestaties. Wat voor getal is dat?",
        options={
            "right": "Een bewering van de maker",
            "measured": "Uren gemeten in echte diensten bij een klant",
            "average": "Het gemiddelde van alle Figure-robots aan het werk",
        },
        correct="right",
        why={
            "right": "De maker noemt het getal, voor het beste geval. In deze les zie je getallen uit een andere bron: een wedstrijd, waarin elk team dezelfde taak doet onder dezelfde regels, en de organisator alle teams meet.",
            "measured": "Wie noemde de 5 uur, en is het gemeten in een dienst bij een klant? Zie [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).",
            "average": "Telde de maker de uren van veel robots aan het werk, of noemde de maker één getal voor het beste geval? Zie [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl).",
        },
    )
    quick_claim
    return (quick_claim,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De meeste getallen over robots komen van de makers. Een wedstrijd geeft een ander soort getal: elk team krijgt dezelfde taak onder dezelfde regels, en de organisator meet alle teams op dezelfde manier. In maart 2004 kwalificeerden 15 robotauto's zich voor een race van 142 mijl door de woestijn, van Barstow in Californië naar Primm in Nevada, met een prijs van 1 miljoen dollar. Geen enkele auto haalde de finish: de verste, Sandstorm van het Red Team van Carnegie Mellon University, reed 7,4 mijl. In oktober 2005 reden vijf auto's de hele route van 132 mijl. In deze les zoek je de auto met de meeste mijlen in het logboek van een race. Je bewaart alleen de pogingen binnen de regels, en je rekent de plaats van een team uit als eerst de punten tellen en dan de tijd.

    **Een voorbeeld uit het dagelijks leven.** Bij een hardloopwedstrijd lopen alle lopers dezelfde afstand op dezelfde baan, en één klok meet alle tijden. Zo zijn de tijden te vergelijken: je ziet wie het snelst was, en een jaar later zie je of de tijden beter werden. Een loper buiten de baan telt niet mee, hoe snel ook. Een robotwedstrijd werkt net zo: één taak, dezelfde regels voor elk team, en één score.
    """)
    return


@app.cell(hide_code=True)
def predict_share():
    guess_share = L.guess(
        "share",
        question="In 2004 reed de verste auto 7,4 van de 142 mijl van de route. Welk deel van de route is dat?",
        options={
            "right": "Ongeveer 5%",
            "half": "Ongeveer de helft",
            "nineteen": "Ongeveer 19%",
        },
        reveal="**Ongeveer 5%.** 7,4 / 142 = 0,052. Sandstorm kwam vast te zitten op een wal, en de auto van Team ENSCO sloeg na 0,2 mijl over de kop. Achttien maanden later reden vijf auto's de hele route.",
    )
    guess_share
    return (guess_share,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een taak, regels en een score.** Een **robotwedstrijd** is een wedstrijd waarin robots van verschillende teams dezelfde taak proberen onder dezelfde regels, met dezelfde score. De taak is concreet: 132 mijl door de woestijn rijden, doelpunten maken, voorwerpen vinden in een grot. De regels zeggen wat telt: een **tijdslimiet**, wat een team met de hand mag doen, hoe een gelijke stand beslist wordt. De **score** zegt wie wint. Elk team krijgt dezelfde taak, en zo zijn de uitslagen te vergelijken: tussen teams, en over de jaren heen.

        **De woestijn en de stad.** DARPA, het onderzoeksbureau van het Amerikaanse ministerie van Defensie, hield op 13 maart 2004 de Grand Challenge: 142 mijl binnen 10 uur. Van de 15 auto's met een plek in de race haalde geen enkele de finish, en de prijs van 1 miljoen dollar ging naar niemand. Op 8 oktober 2005 haalden vijf van de 23 gestarte auto's de finish van een route van 132 mijl. Stanley van het Stanford Racing Team won 2 miljoen dollar in 6 uur en 54 minuten; TerraMax van Oshkosh reed ook de hele route, in ongeveer 12 uur en 51 minuten, over de limiet. Op 3 november 2007 zette de Urban Challenge robotauto's op de straten van een voormalige luchtmachtbasis in Victorville, Californië, tussen andere auto's, voor ongeveer 60 mijl binnen 6 uur: van de 11 finalisten haalden er 6 de finish. Boss van Tartan Racing, van Carnegie Mellon, won 2 miljoen dollar, en DARPA koos de winnaar op de tijd en op de manier van rijden, beoordeeld met data en video.
        """),
        mo.Html(C.finished_html(L.lang)),
        mo.md(r"""
        **Eerst punten, dan tijd.** In de finale van de DARPA Robotics Challenge op 5 en 6 juni 2015 hadden robots 60 minuten voor acht taken op een nagebouwde rampplek: een auto besturen, uitstappen, een deur openen, aan een afsluiter draaien, een gat in een muur zagen, een verrassingstaak, over puin gaan en een trap op klimmen. Elke taak gaf één punt, en de ranglijst ging eerst op punten en dan op tijd. Drie teams haalden alle acht punten: DRC-HUBO van Team KAIST in 44 minuten en 28 seconden, de robot van Team IHMC Robotics in 50:26 en CHIMP van Tartan Rescue in 55:15. KAIST won 2 miljoen dollar. De finale van de Subterranean Challenge was in september 2021 in de Louisville Mega Cavern in Kentucky: robots hadden een uur om zo veel mogelijk van 40 voorwerpen te vinden. CERBERUS en CSIRO Data61 haalden allebei 23 punten; bij deze gelijke stand won het team met het eerder gevonden laatste voorwerp, en CERBERUS was 46 seconden eerder.

        **RoboCup.** De eerste RoboCup was in augustus 1997 in Nagoya, Japan, met ruim 40 teams. Het doel: halverwege deze eeuw wint een team van humanoïde robots volgens de regels van de FIFA een voetbalwedstrijd van de laatste wereldkampioen. Elk jaar spelen teams in competities: kleine robots met een camera boven het veld, robots van eigen makelij in de Middle Size League, humanoïde robots, en teams in simulatie; er zijn ook competities voor reddingsrobots en robots in huis. RoboCup 2026 in Incheon, Zuid-Korea, had ongeveer 3000 deelnemers uit 45 landen. Het gat is nog groot: op RoboCup 2024 in Eindhoven speelden de winnaars van de Middle Size League, Tech United Eindhoven, tegen vijf bestuursleden van RoboCup, en de mensen wonnen met 5–2.
        """),
        mo.Html(C.robocup_html(L.lang)),
        mo.md(r"""
        **Wat een uitslag laat zien.** Een uitslag laat zien waar robots staan bij de taak van de wedstrijd, onder de regels van de wedstrijd. Vijf auto's aan de finish van 132 mijl woestijnweg lieten zien: zelf rijden op deze weg lukt, zonder ander verkeer; voor rijden tussen andere auto's was een nieuwe wedstrijd nodig. De regels beslissen wat telt: TerraMax reed de hele route, en toch telde de poging niet mee, want de tijd was over de limiet.

        ### Nieuwe woorden en tekens

        | Woord of teken | Betekenis | In code |
        |---|---|---|
        | **robotwedstrijd** | een wedstrijd waarin robots van verschillende teams dezelfde taak proberen onder dezelfde regels, met dezelfde score | — |
        | **score** | het getal waarop een wedstrijd rangschikt, zoals gedane taken of gereden mijlen; bij een gelijke stand beslist een tweede getal, zoals de tijd | `points` |
        | **tijdslimiet** | de tijd waarbinnen een poging klaar moet zijn om mee te tellen | `limit` |
        """),
        L.watch_out("Een uitslag geldt voor de taak en de regels van de wedstrijd. Vijf auto's aan de finish van een woestijnrace hebben nog niet laten zien dat rijden in een stad lukt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo lees je de uitslag van een robotwedstrijd:

    1. Zoek de taak en de regels: wat als klaar telt, de tijdslimiet, en hoe een gelijke stand beslist wordt.
    2. Schrijf elke tijd in één eenheid, zoals uren: uren + minuten / 60 + seconden / 3600.
    3. Zoek wie het verst kwam: loop het logboek door en onthoud de beste tot nu toe.
    4. Bewaar de pogingen volgens de regels: een poging over de tijdslimiet telt niet mee.
    5. Rangschik op de score: eerst meer punten, en bij evenveel punten de kortste tijd.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept, voor de vijf auto's bij de finish in 2005. `_times` bevat de tijden als uren, minuten en seconden, in de volgorde van aankomst, en de `for`-regel haalt elke tijd uit elkaar in `_h`, `_m` en `_s`. Een minuut is 1/60 uur en een seconde 1/3600 uur, en zo is `_hours` de tijd in uren. `_hours <= 10` zegt of de auto binnen de limiet van 10 uur aankwam. De cel print de tijd, de uren afgerond op twee decimalen, en `True` of `False`. Voer de cel uit.
    """)
    return


@app.cell
def example_times():
    _times = [(6, 53, 58), (7, 4, 50), (7, 14, 0), (7, 30, 16), (12, 51, 0)]
    for _h, _m, _s in _times:
        _hours = _h + _m / 60 + _s / 3600     # minuten en seconden als uren
        print(_h, _m, _s, round(_hours, 2), _hours <= 10)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Stanley deed er 6,9 uur over, en de volgende drie auto's tussen 7,08 en 7,5 uur. De 12,85 uur van TerraMax zijn over de limiet van 10.

    Hieronder zet de schuif de tijdslimiet van de race van 2005, van 6 tot 13 uur: de auto's binnen de limiet tellen mee, en de snelste daarvan wint.
    """)
    return


@app.cell(hide_code=True)
def explore_limit_cell():
    explore_limit = L.explore("limit", "Tijdslimiet", lambda _v: C.limit_frame(_v, L.lang),
                              start=C.START_LIMIT, values=list(C.STOPS), role="",
                              task="Zoek de kortste tijdslimiet waarbij vier van de vijf auto's meetellen.")
    explore_limit
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Met een limiet van 6 uur telt geen enkele auto mee, en wint niemand de prijs, net als in 2004; bij 7 uur telt alleen Stanley. Vanaf 8 uur tellen vier auto's mee, en TerraMax telt pas mee bij een limiet van 13 uur. Vanaf 7 uur blijft de winnaar dezelfde: Stanley, de snelste. De tijdslimiet beslist wie meetelt, en een wedstrijd noemt de limiet vooraf, voor elk team dezelfde.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_farthest():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De verste auto

        `farthest(log)` krijgt het logboek van een race als een lijst paren, zoals `("Red Team", 7.4)` voor een team met een auto van 7,4 mijl, en moet het team met de meeste mijlen geven, met de mijlen, als paar. `best_team` begint als `None`, nog geen team, en `best_miles` op -1, minder dan elke auto kan rijden, en zo verslaat de eerste auto `best_miles` altijd. De `for`-regel haalt elk paar uit elkaar in `team` en `miles`. Vervang de twee keer `...`: wat de `miles` van een auto moeten verslaan, en wat `best_miles` onthoudt als een auto verder komt. `return best_team, best_miles` geeft dan het paar. De check roept `farthest(RACE_2004)` aan: de negen auto's van 2004 met een gereden afstand, uit het rapport van DARPA, op alfabetische volgorde. De check probeert nog zes andere logboeken. De afbeelding tekent de mijlen van elke auto, met de auto volgens jouw functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `farthest` het team met de meeste mijlen geeft, met de mijlen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_farthest():
    box_farthest = L.code_box("farthest", lines=9)
    box_farthest
    return (box_farthest,)


@app.cell(hide_code=True)
def check_farthest(box_farthest):
    result_farthest = L.check("farthest", box_farthest.value)
    result_farthest
    return (result_farthest,)


@app.cell(hide_code=True)
def hints_farthest():
    L.hints(
        "farthest",
        [
            "Stap 3 van het recept. Een auto is de verste tot nu toe met meer mijlen dan de verste auto tot nu toe. Welke naam bevat het aantal mijlen van de verste auto?",
            "`best_miles` bevat de mijlen van de verste auto tot nu toe: vergelijk met `best_miles`, en als een auto verder komt, krijgt `best_miles` de mijlen van de nieuwe verste auto.",
            "`if miles > best_miles:`, en `best_miles = ___`",
        ],
        why="`miles > best_miles` onthoudt de verste tot nu toe, en `best_miles = miles` onthoudt de mijlen: de 7,4 van het Red Team verslaat elke andere auto, en bij gelijke mijlen blijft de eerste auto bovenaan, want `>` vraagt meer en niet evenveel.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_counted():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Binnen de tijdslimiet

        `counted(log, limit)` krijgt een logboek van de auto's bij de finish, als paren zoals `("Gray Team", 7.5)` voor een auto met 7,5 uur, en een tijdslimiet in uren. De functie moet de lijst geven van de teams met een tijd binnen de limiet, in de volgorde van het logboek. `teams` begint leeg, en de `for`-regel haalt elk paar uit elkaar in `team` en `hours`. Vervang de twee keer `...`: wat hoogstens `limit` mag zijn, en wat `teams.append(...)` toevoegt. Een tijd precies op de limiet telt mee, met `<=`. De check roept `counted(RACE_2005, 10)` aan: de vijf auto's bij de finish in 2005, met de tijden uit het uitgewerkte voorbeeld, en de limiet van 10 uur. De check probeert nog zes andere logboeken en limieten. De afbeelding tekent de uren van elke auto, met de limiet en jouw lijst.
        """),
        L.task("Vul de twee keer `...` in, zodat `counted` de teams binnen de tijdslimiet geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_counted():
    box_counted = L.code_box("counted", lines=7)
    box_counted
    return (box_counted,)


@app.cell(hide_code=True)
def check_counted(box_counted):
    result_counted = L.check("counted", box_counted.value)
    result_counted
    return (result_counted,)


@app.cell(hide_code=True)
def hints_counted():
    L.hints(
        "counted",
        [
            "Stap 4 van het recept. Wat moet binnen de limiet blijven: de uren van de auto, of de naam van het team? En wat komt er op de lijst?",
            "`hours <= limit` klopt voor een auto binnen de limiet, ook precies op de limiet. De lijst bevat de namen van de teams.",
            "`if hours <= limit:`, en `teams.append(___)`",
        ],
        why="`hours <= limit` houdt de auto's binnen de 10 uur, en `teams.append(team)` zet de namen op de lijst: vier teams tellen mee, en Team TerraMax met 12,85 uur niet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Eerst punten, dan tijd

        `place(points, minutes, results)` krijgt de punten en de minuten van een poging, en de uitslagen van een wedstrijd als een lijst drietallen, zoals `("Team KAIST", 8, 44.47)` voor een team met 8 punten in 44,47 minuten. De functie moet de plaats van de poging geven: 1 plus het aantal teams met een betere uitslag. Een team staat hoger met meer punten, of met evenveel punten en minder minuten. `ahead` begint op 0, en de `for`-regel haalt elk drietal uit elkaar in `team`, `p` en `m`. De eerste `if`-regel telt een team met meer punten, en de tweede een team met evenveel punten en een kortere tijd: `and` klopt alleen als beide vergelijkingen kloppen. Vervang de twee keer `...`: waar `p` groter dan moet zijn, en waar `m` kleiner dan moet zijn. `return ahead + 1` geeft dan de plaats. De check roept `place(8, 55.25, DRC_2015)` aan: de poging van Tartan Rescue, 8 punten in 55 minuten en 15 seconden, tussen de drie teams van 2015 met alle 8 punten. De check probeert nog zes andere pogingen en uitslagen. De afbeelding tekent de drie teams op volgorde van minuten, met de plaats volgens jouw functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `place` de plaats van een poging geeft, met eerst de punten en dan de tijd."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=9)
    box_place
    return (box_place,)


@app.cell(hide_code=True)
def check_place(box_place):
    result_place = L.check("place", box_place.value)
    result_place
    return (result_place,)


@app.cell(hide_code=True)
def hints_place():
    L.hints(
        "place",
        [
            "Stap 5 van het recept. Een team staat hoger met meer punten dan de poging. Wanneer staat een team bij evenveel punten hoger: met minder minuten, of met meer?",
            "`p > points` telt de teams met meer punten. Bij evenveel punten wint de kortste tijd: `m < minutes`, en een team met dezelfde tijd staat niet hoger.",
            "`if p > points:`, en `if p == points and m < ___:`",
        ],
        why="`p > points` telt geen enkel team, want alle drie hebben 8 punten, en `m < minutes` telt KAIST en IHMC, sneller dan 55,25 minuten: 2 teams hoger, plaats 3.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shows():
    mo.md(r"""
    ### Oefening 4. Wat een uitslag laat zien
    """)
    return


@app.cell(hide_code=True)
def choice_shows_cell():
    choice_shows = L.choice(
        "shows",
        question="Vijf auto's haalden de finish van de woestijnrace van 2005. Wat liet dat zien?",
        options={
            "right": "Robotauto's konden zelf één route door de woestijn rijden",
            "city": "Robotauto's waren klaar voor stadsverkeer, met andere auto's op de weg",
            "most": "De meeste van de 23 gestarte auto's konden de route rijden",
        },
        correct="right",
        why={
            "right": "De race liet één taak zien onder één stel regels: 132 mijl woestijnweg, zonder ander verkeer. Voor rijden tussen andere auto's hield DARPA in 2007 een nieuwe race, de Urban Challenge, en 6 van de 11 finalisten haalden de finish. Een wedstrijd laat zien waar robots staan bij de eigen taak, en de volgende wedstrijd legt de lat hoger.",
            "city": "Reden er andere auto's op de weg in de woestijnrace, met kruispunten en verkeersregels?",
            "most": "Hoeveel van de 23 gestarte auto's haalden de finish?",
        },
    )
    choice_shows
    return (choice_shows,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    Prijzen voor een duidelijke taak zijn ouder dan robots. In 1714 loofde het Britse parlement 20.000 pond uit voor een manier om op zee de lengtegraad van een schip te bepalen, en in 1919 kwam er een prijs van 25.000 dollar voor een vlucht zonder tussenstop tussen New York en Parijs. In 1999 raadde een rapport van de Amerikaanse National Academy of Engineering beperkte proeven met zulke prijzen aan. DARPA hield de Grand Challenge in 2004, en een rapport voor het Amerikaanse Congres uit 2009 noemt de wedstrijden van DARPA bij de prijzen van de overheid. Het idee van robotvoetbal kreeg vorm in 1992 en 1993, en de eerste RoboCup was in augustus 1997 in Nagoya, samen met de AI-conferentie IJCAI-97. Amazon hield in mei 2015 een Picking Challenge op de roboticaconferentie ICRA in Seattle: 26 teams hadden 20 minuten om 12 voorwerpen uit een kast te pakken, en Team RBO van de Technische Universiteit Berlijn won met 10 goede voorwerpen en één fout. In 2022 won het team NimbRo van de Universiteit Bonn de ANA Avatar XPRIZE van 5 miljoen dollar, met een robot bestuurd door een mens op afstand.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De meeste getallen over de robots uit [Humanoïde robots: de machines en de werkelijkheid](/course/open/rob-humanoids?lang=nl) komen van de makers; een wedstrijd meet elk team op dezelfde taak, onder dezelfde regels. De robots van de DARPA Robotics Challenge van 2015 bestuurden een auto en beklommen een trap op een nagebouwde rampplek: precies het werk waar een humanoïde robot voor gebouwd is. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Afstand, blik en uiterlijk: robots tussen mensen*, zie je welke afstand mensen van een robot verwachten, en waar de robot volgens mensen moet kijken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_shows, result_counted, result_farthest, result_place):
    L.wrap_up(result_farthest, result_counted, result_place, choice_shows)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
