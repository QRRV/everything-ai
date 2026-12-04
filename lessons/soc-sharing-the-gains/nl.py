# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-sharing-the-gains. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-sharing-the-gains", "nl")
    C = L.checks   # part, owed en months, het schema van de windfall clause, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_acqui_hire():
    quick_acqui_hire = L.choice(
        "quick-acqui-hire",
        question="Microsoft nam de twee oprichters en bijna het hele team van Inflection in dienst, en betaalde voor een licentie, zonder het bedrijf te kopen. Hoe heet zo'n deal?",
        options={
            "merger": "Een fusie: twee bedrijven worden één",
            "right": "Een acqui-hire: een groot bedrijf neemt het team van een startup over in plaats van de startup te kopen",
            "cartel": "Een kartel: concurrenten spreken in het geheim prijzen af",
            "license": "Een gewone licentie: het ene bedrijf betaalt om de techniek van het andere te gebruiken, en de makers van de techniek blijven bij het eigen bedrijf werken",
        },
        correct="right",
        why={
            "right": "Goed: de startup blijft een eigen bedrijf, en formeel is de deal geen fusie; zo begint de gewone toetsing misschien nooit. Als een paar bedrijven het grootste deel van de winst van AI krijgen, hoe kan iedereen dan meedelen?",
            "merger": "Inflection bleef een eigen bedrijf: Microsoft nam het team over, niet het bedrijf. Hoe heet dat? Zie [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl).",
            "cartel": "Een kartel is een prijsafspraak tussen concurrenten, en hier sprak niemand prijzen af. Hoe heet het overnemen van het team van een startup? Zie [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl).",
            "license": "Er was een licentie, alleen gingen de oprichters en bijna het hele team naar Microsoft. Hoe heet dat? Zie [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl).",
        },
    )
    quick_acqui_hire
    return (quick_acqui_hire,)


@app.cell(hide_code=True)
def quick_check_punish():
    quick_punish = L.choice(
        "quick-punish",
        question="Twee winkels gebruiken allebei de regel `punish`: de hoge prijs van 10 na een ronde met gelijke prijzen, de kostprijs van 4 na een ronde zonder. Winkel A begint op 9 en winkel B op 10. Wat zijn de prijzen in de twee rondes daarna?",
        options={
            "war": "`(4, 4)`, dan `(4, 4)`: na een verlaging houdt de prijsoorlog nooit op",
            "cut": "`(9, 8)`, dan `(7, 6)`: elke winkel gaat ronde na ronde één euro onder de andere",
            "right": "`(4, 4)`, dan `(10, 10)`: één ronde op de kostprijs, en dan gaan beide terug omhoog",
            "calm": "`(10, 10)`, dan `(10, 10)`: een straffende regel vergeeft een eerste verlaging meteen, want één verlaging van één euro doet bijna geen kwaad",
        },
        correct="right",
        why={
            "right": "Goed: de prijzen verschilden, en beide regels vragen de kostprijs; daarna zijn beide prijzen gelijk, en vragen beide weer 10. Zo'n dreiging houdt een prijs hoog zonder enige afspraak: wie krijgt de extra winst?",
            "war": "Na een ronde op de kostprijs zijn beide prijzen gelijk, en `punish` vraagt dan weer 10. Wat vraagt de regel na gelijke prijzen? Zie [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl).",
            "cut": "Eén euro onder de concurrent gaan is de regel `undercut`, niet `punish`. Wat vraagt `punish` na een ronde met verschillende prijzen? Zie [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl).",
            "calm": "De prijzen 9 en 10 verschillen, en `punish` beantwoordt elk verschil met een ronde op de kostprijs. Wat vraagt de regel na een ronde met verschillende prijzen? Zie [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl).",
        },
    )
    quick_punish
    return (quick_punish,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl) vroegen toezichthouders zich af of een paar grote bedrijven labs, compute en mensen aan zich binden, en zag je hoe prijzen hoog kunnen blijven zonder enige afspraak. Stel dat AI een paar bedrijven echt extreem rijk maakt, doordat AI werk overneemt waar mensen nu voor betaald krijgen. Wie krijgt dan de winst? Economen en AI-labs stelden manieren voor om deze winst te delen: belastingen, een windfall clause, een basisinkomen voor iedereen, en publieke belangen in AI-bedrijven. In deze les bekijk je elk voorstel, en wat de eerste proeven met een basisinkomen opleverden. Daarna reken je in code uit wat de windfall clause van 2020 zou vragen van een heel rijk bedrijf, en hoe ver dat geld komt als iedereen op aarde een deel krijgt.

    **Een voorbeeld uit het dagelijks leven.** De inkomstenbelasting werkt in veel landen met schijven, ook in Nederland: over het eerste deel van een inkomen betaal je een klein percentage, en alleen over het deel boven een vast bedrag een hoger percentage. Een loonsverhoging laat je zo nooit met minder geld achter, want alleen het extra deel valt in de hogere schijf. De windfall clause in deze les werkt net zo, met schijven naar de grootte van een winst, vergeleken met de economie van de hele wereld.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_finland = L.guess(
        "finland",
        question="Van 2017 tot 2018 gaf Finland 2.000 werklozen, gekozen door loting, elke maand 560 euro, zonder voorwaarden en los van ander inkomen. Het werk van deze groep werd vergeleken met een controlegroep. Wat vond de proef? Antwoord voordat je verder leest.",
        options={
            "less": "De groep werkte veel minder, want een baan was niet meer nodig",
            "right": "De groep werkte iets meer, en voelde zich beter",
            "much": "De groep werkte veel meer, want het geld stopte niet bij een nieuwe baan",
            "same": "Er veranderde niets: niet aan het werk en niet aan het welzijn, want 560 euro per maand was te weinig om enig verschil te maken in het leven van deze mensen",
        },
        reveal="**De groep werkte iets meer, en voelde zich beter.** Van november 2017 tot oktober 2018 werkte de groep met basisinkomen 6 dagen meer, gemiddeld 78 dagen. Volgens het Finse ministerie van sociale zaken waren de deelnemers tevredener over het eigen leven, en ervoer de groep minder mentale druk dan de controlegroep. En volgens Hämäläinen, onderzoeker bij het instituut VATT, waren de effecten op werk alles bij elkaar klein.",
    )
    guess_finland
    return (guess_finland,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Waarom de winst delen?** AI kan misschien veel werk doen waar mensen nu voor betaald krijgen. Geld voor lonen kan dan naar de eigenaren van de AI gaan: een paar bedrijven en de aandeelhouders. Niemand weet of dat gebeurt, of hoe snel. Een aantal voorstellen wil zorgen dat de winst in dat geval iedereen bereikt. De voorstellen vallen in vier groepen: belastingen, een windfall clause, een basisinkomen, en publiek eigendom. Hierna volgt de stand van december 2026.

        **Belastingen.** De eenvoudigste manier om winst te delen is een belasting. In februari 2017 stemde het Europees Parlement tegen een belasting voor eigenaren van robots, en in dezelfde week stelde Bill Gates in een interview met Quartz voor om robots te belasten: een robot met hetzelfde werk als een mens hoort volgens Gates ongeveer evenveel belasting te betalen. Het geld kan de zorg voor ouderen betalen, kleinere groepen in het onderwijs mogelijk maken, en kinderen met speciale behoeften meer hulp geven. Een belasting op robots of AI is alleen lastig om op te schrijven: wat telt als robot, en welk werk nam de robot over? Andere voorstellen belasten de winst van bedrijven, of de waarde van het bezit van bedrijven, zoals het fonds verderop.

        **De windfall clause.** In 2020 stelden Cullen O'Keefe en vijf collega's een **windfall clause** voor: een toezegging vooraf van AI-bedrijven om een groot deel van extreem hoge winsten in de toekomst weg te geven. *Ex ante* betekent vooraf: een bedrijf belooft nu iets, en niemand weet nog of het bedrijf ooit zulke winsten maakt. Met *windfall* bedoelen de auteurs winsten uit fundamentele doorbraken in AI, doorbraken met de kracht om de hele economie te veranderen. Het paper meet een winst af aan het bruto wereldproduct, de waarde van alles wat de wereld in een jaar maakt, en stelt als voorbeeld een schema voor met de werking van een inkomstenbelasting:

        | Winst, als deel van het bruto wereldproduct | Deel van dat stuk voor de afdracht |
        |---|---|
        | tot 0,1% | 0% |
        | van 0,1% tot 1% | 1% |
        | van 1% tot 10% | 20% |
        | boven 10% | 50% |

        Elk tarief geldt alleen voor het stuk van de winst binnen de eigen schijf. Het paper werkt een voorbeeld uit: in 2060 is het bruto wereldproduct 268 biljoen dollar, in dollars van 2010, en een bedrijf maakt 5 biljoen winst, 1,87% van het bruto wereldproduct. Over de eerste 268 miljard draagt het bedrijf niets af, over de volgende 2.412 miljard 1%, ofwel 24,12 miljard, en over de laatste 2.320 miljard 20%, ofwel 464 miljard. In totaal is de afdracht 488,12 miljard, 9,8% van de winst.

        Waarom zou een bedrijf tekenen? Volgens de auteurs zijn de verwachte kosten van de toezegging vrij klein: een bedrijf betaalt alleen bij zo'n winst, en zo'n winst is onwaarschijnlijk en ver weg. Met een kans van 1% op de winst van het voorbeeld komen de verwachte kosten vandaag uit op 649,34 miljoen dollar, tegen 488,12 miljard als het voorbeeld uitkomt. En anders dan een belasting vraagt de clause alleen de instemming van afzonderlijke bedrijven, geen politieke meerderheid. De zwakke punten noemen de auteurs zelf: goed toezicht en handhaving regelen is een flinke klus, en bedrijven kunnen de clause misschien ontwijken.

        **Basisinkomen.** Een **universeel basisinkomen** is een bedrag dat iedereen regelmatig krijgt, zonder voorwaarden: met of zonder werk, en los van ander inkomen. Sommige mensen zien een basisinkomen als de manier om de winst van AI te delen met mensen van wie AI het werk overneemt. Twee grote proeven keken naar het effect van zulk geld. In Finland kregen 2.000 werklozen van 2017 tot 2018 elke maand 560 euro, en de vraag hierboven liet zien wat er gebeurde. In de Verenigde Staten volgde de studie van OpenResearch van 2020 tot 2023 3.000 mensen van 21 tot 40 jaar in Illinois en Texas: 1.000 deelnemers kregen drie jaar lang 1.000 dollar per maand, de anderen 50 dollar per maand. Sam Altman en OpenAI gaven er samen meer dan 24 miljoen dollar aan. De groep met 1.000 dollar gaf meer uit aan eten, huur en vervoer, 67, 52 en 50 dollar per maand meer, en werkte ongeveer 1,3 uur per week minder. Volgens Luke Shaefer waren de effecten op werk hooguit bescheiden. En volgens Elizabeth Rhodes is geld een grof instrument als je bij iedereen hetzelfde wilt bereiken. Geen van beide proeven was universeel: elke proef gaf geld aan een gekozen groep, voor een beperkte tijd.

        **Publiek eigendom.** Een vierde idee: laat het publiek een deel van AI bezitten, zodat de winst naar iedereen gaat. In 2021 stelde Sam Altman in het essay *Moore's Law for Everything* een American Equity Fund voor: grote bedrijven storten elk jaar 2,5% van de eigen beurswaarde in het fonds, en eigenaren van grond 2,5% van de waarde van de grond, en volgens Altman kan het fonds zo elke Amerikaanse volwassene 13.500 dollar per jaar betalen. In oktober 2025 maakte OpenAI van het commerciële deel een bedrijf met een maatschappelijk doel, OpenAI Group PBC. De non-profit heet nu de OpenAI Foundation, en houdt aandelen in dit bedrijf ter waarde van ongeveer 130 miljard dollar, en begint met een toezegging van 25 miljard dollar voor gezondheid en voor *AI resilience*. Volgens OpenAI houdt de non-profit de controle over het commerciële deel, en krijgt de non-profit nu een directe weg naar veel middelen, nog voor de komst van AGI. Het bestuur van de stichting beslist over de uitgaven, niet de kiezers. In 2026 kwamen in de Verenigde Staten ideeën op voor een publiek belang in OpenAI. Een analyse in MIT Technology Review rekende een belang van 5% door: bij een waarde van 852 miljard dollar is dat ongeveer 42,6 miljard, ofwel ongeveer 320 dollar voor elk van de ongeveer 133 miljoen Amerikaanse huishoudens. Zulke plannen werken voorlopig meer als verhaal dan als beleid, volgens de analyse.

        **Wat het betekent.** Elk voorstel beantwoordt drie vragen: wie betaalt, wie ontvangt, en wie beslist. Bij een belasting beslissen de kiezers, alleen is een meerderheid nodig, en de wet moet zeggen wat er belast wordt. Een windfall clause vraagt alleen de belofte van een bedrijf, en hangt zo af van een bedrijf dat de belofte nakomt. Een basisinkomen bereikt iedereen, maar kost veel, en de proeven tot nu toe waren klein en kort. Een publiek belang geeft iedereen een deel, alleen niet van bedrijven zonder publiek belang. En alle vier bereiden zich voor op een toekomst, en misschien komt deze toekomst nooit: geen voorstel weet hoe groot de winst van AI wordt.

        **Van onderzoek naar code.** De course maakt van de windfall clause drie functies. `part(profit, low, high)` geeft het stuk van een winst binnen één schijf, van `low` tot `high`. `owed(profit, gwp)` telt schijf voor schijf de afdracht van een bedrijf op onder het schema van het paper, met bruto wereldproduct `gwp`. En `months(fund, people, amount)` telt hoeveel hele maanden een fonds iedereen een vast bedrag kan betalen. Net als in het paper staan alle bedragen in miljarden dollars van 2010.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Boven de tarieven van de vier schijven, uitgezet tegen de winst als deel van het bruto wereldproduct. De schaal groeit bij elk streepje met een factor tien, en elke schijf neemt zo evenveel ruimte in, hoewel elke schijf tien keer zo breed is als de vorige schijf. De gestreepte lijn wijst het voorbeeld uit het paper aan, bij 1,87%. Onder de winst van het voorbeeld, 5.000 miljard, geknipt bij 268 en 2.680 miljard: over het eerste stuk gaat niets af, over het tweede 24,12 miljard en over het derde 464 miljard. De korte balk is de totale afdracht van 488,12 miljard: 9,8% van de winst.

        **De gegevens in code.** `C.BRACKETS` is het schema als lijst van vier tuples `(low, high, rate)`, met `low` en `high` als deel van het bruto wereldproduct: `(0.0, 0.001, 0.0)`, `(0.001, 0.01, 0.01)`, `(0.01, 0.1, 0.2)` en `(0.1, 1.0, 0.5)`. `C.GWP` is `268000` en `C.PROFIT` is `5000`, allebei in miljarden dollars van 2010. `C.PEOPLE` is `8`: volgens een schatting van de Verenigde Naties telde de wereld in november 2022 8 miljard mensen. `C.part`, `C.owed` en `C.months` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **windfall clause** | WIND-fol klooz | een belofte vooraf van een AI-bedrijf om een groot deel van extreem hoge winsten weg te geven, met hogere tarieven bij hogere winsten | `C.owed(C.PROFIT, C.GWP)` |
        | **universeel basisinkomen** | uu-nie-ver-SEEL BAA-sis-in-koo-men | een bedrag dat iedereen regelmatig krijgt, zonder voorwaarden, los van ander inkomen | |
        """),
        L.watch_out("De windfall clause is een voorstel, en het schema een voorbeeld: het paper noemt de functie voorlopig. Het bruto wereldproduct in 2060 en een winst van 5 biljoen zijn aannames van het paper, in dollars van 2010."),
        L.watch_out("De proeven met een basisinkomen waren niet universeel: een gekozen groep kreeg twee of drie jaar lang geld, en wist van het einde. Een blijvend basisinkomen voor iedereen kan anders uitpakken, en iemand moet het betalen."),
        L.watch_out("Niemand weet of AI rijkdom bij een paar mensen en bedrijven legt. De voorstellen bereiden zich voor op een mogelijke toekomst, zonder te laten zien dat deze toekomst komt."),
        L.watch_out("Plannen en structuren veranderen: wat OpenAI en anderen zeggen te doen zijn aangekondigde plannen. Deze les geeft de stand van december 2026, en geeft geen juridisch of financieel advies."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo weeg je een voorstel om de winst van AI te delen:

        1. Vraag wie betaalt: alle bedrijven, de grootste bedrijven, of de eigenaren van grond en aandelen.
        2. Vraag wie ontvangt: iedereen, de mensen van wie AI het werk overnam, of een fonds.
        3. Vraag wie over het geld beslist: de kiezers, een bestuur, of het bedrijf zelf.
        4. Reken uit hoeveel het voorstel per persoon per maand oplevert.
        5. Vraag wat de belofte bindend maakt: een wet, een contract, of goede wil.
        6. Geef elk feit een datum en een bron, want plannen veranderen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoeveel levert het voorbeeld uit het paper per persoon op? De cel toont het stuk van de winst van het voorbeeld in de tweede schijf, van 268 tot 2.680 miljard. Daarna de totale afdracht van het bedrijf. Daarna dat bedrag gedeeld door 8 miljard mensen. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.part(C.PROFIT, 268, 2680))
    print(C.owed(C.PROFIT, C.GWP))
    print(C.owed(C.PROFIT, C.GWP) / C.PEOPLE)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `2412` is het stuk van de winst tussen 268 en 2.680 miljard. `488.12` is de afdracht van het bedrijf uit het voorbeeld, in miljarden dollars. Gedeeld door 8 miljard mensen is dat `61.015` dollar per persoon, één keer: miljarden gedeeld door miljarden geeft dollars. Als basisinkomen van 5 dollar per maand is het geld na een jaar op; met de 560 euro per maand van de proef in Finland is het geld nog geen maand genoeg. In oefening 1 schrijf je `part`, in oefening 2 `owed`, en in oefening 3 `months`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_part():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een stuk van de winst

        `part(profit, low, high)` geeft het stuk van `profit` binnen één schijf, van `low` tot `high`. Een winst boven de schijf vult de hele schijf, een winst binnen de schijf vult de schijf tot aan de winst, en bij een winst onder de schijf blijft de schijf leeg. `min(x, y)` geeft het kleinste van twee getallen, en `max(..., 0)` in het vak maakt van een stuk onder nul `0`. Vervang de `...` door het stuk van `profit` tussen `low` en `high`, nog zonder de grens bij nul.

        De check roept `part(5000, 268, 2680)` aan, en dat moet `2412` geven. Daarna `part(5000, 2680, 26800)`, dat `2320` moet geven. Daarna volgen meer gevallen, onder andere een winst onder de schijf.
        """),
        L.task("Laat `part` het stuk van `profit` tussen `low` en `high` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_part():
    box_part = L.code_box("part", lines=3)
    box_part
    return (box_part,)


@app.cell(hide_code=True)
def check_part(box_part):
    result_part = L.check("part", box_part.value)
    result_part
    return (result_part,)


@app.cell(hide_code=True)
def hints_part():
    L.hints(
        "part",
        [
            "`profit` is de winst, en `low` en `high` zijn de onderkant en de bovenkant van de schijf. `min(x, y)` geeft het kleinste van `x` en `y`, en `max(x, 0)` geeft `x`, of `0` als `x` onder nul ligt. Welk getal is de winst, afgekapt bij de bovenkant van de schijf?",
            "Reken het na: bij `part(5000, 268, 2680)` loopt de winst voorbij de bovenkant, en het stuk loopt van 268 tot 2.680, samen 2.412. Een verborgen geval is `part(1000, 268, 2680)`: de winst houdt binnen de schijf op, en het stuk loopt van 268 tot 1.000, en dat moet `732` geven.",
            "`    return max(min(profit, ___) - low, 0)`",
        ],
        why="`min(profit, high) - low` is de winst, afgekapt bij de bovenkant van de schijf, min de onderkant: bij een grote winst is het stuk de hele schijf, bij een winst binnen de schijf het deel tot aan de winst, en met `max(..., 0)` niets bij een winst onder de schijf.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_owed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De afdracht van het bedrijf

        `owed(profit, gwp)` geeft de afdracht onder de windfall clause van een bedrijf met een winst van `profit`, bij een bruto wereldproduct van `gwp`. `total` begint op `0`. `for low, high, rate in BRACKETS:` gaat langs de vier schijven, en `low * gwp` en `high * gwp` maken van de grenzen miljarden in plaats van delen. `amount` is het stuk van de winst binnen de schijf, uitgerekend met `part` van de course. Elke schijf telt de afdracht over het eigen stuk op tegen het tarief `rate`, en `return total` geeft de som. Vervang de `...` door de afdracht over het stuk.

        De check roept `owed(5000, 268000)` aan, en dat moet `488.12` geven. Daarna `owed(1000, 268000)`, dat `7.32` moet geven. Daarna volgen meer gevallen, onder andere een winst van 0.
        """),
        L.task("Laat `owed` voor elke schijf de afdracht over het stuk tegen het tarief optellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_owed():
    box_owed = L.code_box("owed", lines=7)
    box_owed
    return (box_owed,)


@app.cell(hide_code=True)
def check_owed(box_owed):
    result_owed = L.check("owed", box_owed.value)
    result_owed
    return (result_owed,)


@app.cell(hide_code=True)
def hints_owed():
    L.hints(
        "owed",
        [
            "`amount` is het stuk van de winst in één schijf, en `rate` het deel van dat stuk voor de afdracht, zoals `0.2` voor 20%. `total = total + x` telt `x` op bij `total`. Hoeveel is de afdracht over een stuk van 2.320 miljard bij een tarief van `0.2`?",
            "Reken het na: bij `owed(5000, 268000)` zijn de stukken 268, 2.412 en 2.320, tegen 0%, 1% en 20%, samen 0 + 24,12 + 464 = 488,12. Een verborgen geval is `owed(26800, 268000)`: de stukken zijn 268, 2.412 en 24.120, en dat moet `4848.12` geven.",
            "`        total = total + amount * ___`",
        ],
        why="`amount * rate` is de afdracht over het stuk van één schijf tegen het tarief van deze schijf; zo telt de loop 0% van het eerste stuk op, 1% van het tweede, 20% van het derde en 50% van het vierde, net als bij een inkomstenbelasting met schijven.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_months():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe lang het geld genoeg is

        `months(fund, people, amount)` telt hoeveel hele maanden een fonds van `fund` miljard dollar `people` miljard mensen elk `amount` dollar kan betalen. Een maand kost `people * amount` miljard. `count` begint op `0`, en zolang het fonds een volle maand kan betalen, haalt de `while`-loop een maand uit `fund` en telt de loop één op bij `count`. Vervang de `...` door een voorwaarde, waar zolang het fonds genoeg bevat voor nog een maand.

        De check roept `months(488.12, 8, 5)` aan, en dat moet `12` geven. Daarna `months(488.12, 8, 50)`, dat `1` moet geven. Daarna volgen meer gevallen, onder andere een fonds van precies één maand.
        """),
        L.task("Laat `months` de hele maanden tellen waarin het fonds iedereen `amount` kan betalen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_months():
    box_months = L.code_box("months", lines=7)
    box_months
    return (box_months,)


@app.cell(hide_code=True)
def check_months(box_months):
    result_months = L.check("months", box_months.value)
    result_months
    return (result_months,)


@app.cell(hide_code=True)
def hints_months():
    L.hints(
        "months",
        [
            "`fund` is het geld dat over is, en één maand voor iedereen kost `people * amount`. De loop mag nog een maand betalen zolang het fonds minstens zoveel bevat. Hoort een fonds van precies één maand deze maand te betalen?",
            "Reken het na: bij `months(80, 8, 5)` kost een maand 40, en het fonds gaat van 80 naar 40 naar 0: twee maanden, en 0 is te weinig. Een verborgen geval is `months(40, 8, 5)`: het fonds bevat precies één maand, en dat moet `1` geven.",
            "`    while fund ___ people * amount:`",
        ],
        why="`fund >= people * amount` is waar zolang het fonds minstens één volle maand voor iedereen bevat: zo betaalt de loop ook de laatste volle maand, en stopt de loop voor een maand zonder genoeg geld.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Welk voorstel is het?

    Een groot AI-lab tekent vandaag een contract: als de winst in een jaar meer is dan 1% van het bruto wereldproduct, gaat 20% van het deel boven deze grens naar een fonds voor iedereen. Vandaag ligt de winst van het lab ver onder deze grens.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welk voorstel is dit?",
        options={
            "right": "Een windfall clause: een belofte vooraf om extreem hoge winsten te delen, mochten zulke winsten komen",
            "tax": "Een robotbelasting: een staat belast machines met het werk van mensen",
            "income": "Een basisinkomen: iedereen krijgt elke maand geld",
            "stake": "Een publiek belang: de staat bezit een deel van het lab en krijgt een deel van elk dividend, hoe groot of klein de winst ook is",
        },
        correct="right",
        why={
            "right": "Goed: het lab belooft iets voordat iemand weet of het lab ooit zoveel verdient, en betaalt alleen als het zover komt. Wat maakt zo'n belofte bindend als het zover is?",
            "tax": "Een staat legt een belasting op, en hier tekent het lab zelf een belofte. Hoe heet een belofte om extreem hoge winsten te delen?",
            "income": "Het fonds betaalt misschien ooit een basisinkomen, alleen gaat het contract over de winst van het lab. Wat belooft het lab?",
            "stake": "Niemand krijgt een deel van het lab: het lab belooft alleen een deel van een heel hoge winst. Hoe heet dat?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Mededingingsrecht en AI: partnerschappen, acqui-hires en samenspannende algoritmen](/course/open/soc-competition?lang=nl) vroegen toezichthouders zich af of een paar grote bedrijven labs, compute en mensen aan zich binden; hier keek je naar wat er kan gebeuren als zulke bedrijven de winst echt in handen krijgen: een belasting, een windfall clause, een basisinkomen of een publiek belang. Met jouw `part` valt een winst uiteen in stukken, één per schijf; met jouw `owed` vraagt de windfall clause van het paper 488,12 miljard van een winst van 5 biljoen; en met jouw `months` betaalt dat geld 8 miljard mensen een jaar lang 5 dollar per maand. Hierna volgt op de route van dit domein *De AI-race en de racemetafoor*: waarom landen en bedrijven racen om de leiding in AI, en wat het woord race met deze landen en bedrijven doet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_months, result_owed, result_part):
    L.wrap_up(result_part, result_owed, result_months, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
