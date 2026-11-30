# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-cognitive-science. Route: course/route/lessen/mens.yaml. Checks, the numbers and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-cognitive-science", "nl")
    C = L.checks   # de getallen van een brein en van een GPU, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Denken als rekenen: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=nl), en een over [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_symbols():
    quick_symbols = L.choice(
        "quick-symbols",
        question="Wat beweert de physical symbol system hypothesis van Newell en Simon?",
        options={
            "meaning": "Dat een symbool alleen telt als het systeem de betekenis kent",
            "right": "Dat een physical symbol system de noodzakelijke en voldoende middelen heeft voor algemeen intelligent handelen",
            "brain": "Dat alleen hersenen van neuronen kunnen denken",
            "chatbot": "Dat elk programma dat in hele zinnen antwoordt, ook begrijpt wat het zegt, omdat hele zinnen dezelfde symbolen vragen als een geest vanbinnen gebruikt",
        },
        correct="right",
        why={
            "right": "Goed: symbolen, structuren van symbolen en processen die ermee werken, meer heeft intelligentie niet nodig. In deze les gaat het over de wetenschap die deze kijk op denken toepaste op de menselijke geest.",
            "meaning": "De processen van een physical symbol system kijken nooit naar wat een symbool betekent; dat is juist een van de twijfels bij de hypothese. Welke middelen heeft zo'n systeem volgens de hypothese? Zie [Denken als rekenen: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=nl).",
            "brain": "De hypothese bindt denken niet aan neuronen: elk physical symbol system zou het kunnen, van neuronen of van chips. Welke middelen heeft zo'n systeem volgens de hypothese? Zie [Denken als rekenen: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=nl).",
            "chatbot": "Over antwoorden in zinnen zegt de hypothese niets. Welke middelen heeft een physical symbol system volgens de hypothese? Zie [Denken als rekenen: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=nl).",
        },
    )
    quick_symbols
    return (quick_symbols,)


@app.cell(hide_code=True)
def quick_check_log_scale():
    quick_log_scale = L.choice(
        "quick-log-scale",
        question="Hoe ver liggen 20 en 20.000 uit elkaar op een logaritmische schaal met grondtal 10?",
        options={
            "difference": "19.980, het verschil",
            "one": "Eén stap",
            "right": "Drie stappen: 20.000 is 1.000 keer 20",
            "thousand": "Duizend stappen, omdat elke stap op een logaritmische schaal het kleinste getal nog een keer optelt, en 20 duizend keer in 20.000 past",
        },
        correct="right",
        why={
            "right": "Goed: gelijke stappen zijn gelijke factoren, en 1.000 is drie factoren 10. In deze les zet je hersenen en een computer naast elkaar op zo'n schaal.",
            "difference": "Op een logaritmische schaal zijn gelijke stappen geen gelijke verschillen. Wat zijn het dan wel? Zie [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).",
            "one": "Eén stap is één factor 10, zoals van 20 naar 200. Hoeveel factoren 10 liggen er tussen 20 en 20.000? Zie [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).",
            "thousand": "Elke stap vermenigvuldigt met dezelfde factor en telt niets op. Hoeveel factoren 10 maken samen 1.000? Zie [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl).",
        },
    )
    quick_log_scale
    return (quick_log_scale,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Hoe zie je een woord, hoe onthoud je een naam en hoe volg je een zin? Lange tijd stelden veel psychologen de vraag niet eens, en bestudeerden alleen wat er bij een mens binnenkomt en wat eruit komt. In de jaren vijftig veranderde dat, en een nieuwe wetenschap ging de geest bestuderen als een systeem dat informatie verwerkt, net als een computer. Deze wetenschap, de cognitiewetenschap, groeide samen met AI op: dezelfde onderzoekers schreven de eerste redenerende programma's en vroegen zich af hoe mensen redeneren. Veel van waarmee AI vergeleken wordt, zoals het menselijk geheugen, aandacht en taal, heeft de cognitiewetenschap het eerst gemeten. In deze les leer je de omslag kennen van het behaviorisme naar de cognitieve revolutie en de vakgebieden waaruit de cognitiewetenschap bestaat, en zet je hersenen en een computer in getallen naast elkaar: beide verwerken informatie, op heel verschillende manieren.

    **Een voorbeeld uit het dagelijks leven.** Je leest het woord trein en weet meteen wat het betekent. Licht valt in je ogen, en een moment later zou je het woord kunnen uitspreken, je een trein kunnen voorstellen of aan de reis naar huis kunnen denken. Niemand kan zien wat er tussenin gebeurt. De ene psycholoog zegt: praat er dan ook niet over, en meet alleen wat erin gaat en wat eruit komt. De andere zegt: wat er tussenin gebeurt is precies wat we willen verklaren, en onze ideeën erover zijn te toetsen.
    """)
    return


@app.cell(hide_code=True)
def predict_power():
    guess_power = L.guess(
        "power",
        question="Al het zien, onthouden en denken van je hersenen loopt op de energie uit je eten. Hoeveel vermogen gebruiken menselijke hersenen ongeveer?",
        options={
            "two": "Ongeveer 2 watt, zoals een klein nachtlampje",
            "right": "Ongeveer 20 watt, zoals een zwakke gloeilamp",
            "two_hundred": "Ongeveer 200 watt, zoals een desktopcomputer aan het werk",
            "kilowatt": "Ongeveer 2.000 watt, zoals een waterkoker, omdat denken het zwaarste werk van het lichaam is en de meeste energie kost",
        },
        reveal="**Ongeveer 20 watt.** Een volwassen lichaam in rust gebruikt ongeveer 100 watt, en de hersenen, met 2% van de massa van het lichaam, ongeveer 20% daarvan (Herculano-Houzel, 2011). Eén H100-GPU gebruikt tot 700 watt. In Oefening 1 vergelijk je zulke getallen op een logaritmische schaal.",
    )
    guess_power
    return (guess_power,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Behaviorisme.** In 1913 zette de psycholoog John B. Watson een programma neer: psychologie hoort volgens Watson een zuiver objectieve, experimentele tak van de natuurwetenschap te zijn, met als doel om gedrag te voorspellen en te sturen. Watson wilde een psychologie zonder introspectie, de methode waarbij je je eigen gedachten beschrijft, en zonder te praten over een geest. Over bleef wat iedereen van buitenaf kan zien: een prikkel die erin gaat, en een reactie die eruit komt. Ken je de prikkel, schreef Watson, dan kun je de reactie voorspellen. In *Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme* leerde je het behaviorisme kennen als opvatting in de filosofie; in de psychologie bepaalde het tientallen jaren de regels, en onderzoekers zoals B. F. Skinner verklaarden gedrag met prikkels, reacties en beloningen. Tussen prikkel en reactie zat een gesloten doos.

        **De cognitieve revolutie.** In de jaren vijftig twijfelden veel onderzoekers of het behaviorisme taal, geheugen of plannen kon verklaren. Halverwege de jaren vijftig was duidelijk geworden dat het behaviorisme niet kon slagen, schreef de psycholoog George A. Miller in 2003. Miller gaf zelfs een datum: de cognitiewetenschap werd volgens Miller verwekt op 11 september 1956, de tweede dag van een symposium van de Special Interest Group in Information Theory aan het Massachusetts Institute of Technology. Op diezelfde dag presenteerden Allen Newell en Herbert Simon een logic machine, een programma dat bewijzen in de logica zocht; Noam Chomsky presenteerde een grammatica met regels die de zinnen van een taal voortbrengen; en Miller sprak over hoe we de flessenhals omzeilen van ons beperkte kortetermijngeheugen. Miller noemde de omslag een contrarevolutie, tegen het behaviorisme; nu heet de omslag de **cognitieve revolutie**. Miller haalt een opmerking van Chomsky aan: psychologie omschrijven als de wetenschap van gedrag is als natuurkunde omschrijven als de wetenschap van het aflezen van meters.

        **Informatieverwerking.** In de plaats van het behaviorisme kwam een nieuw beeld: de geest neemt via de zintuigen informatie op, maakt er een voorstelling van, verandert en bewaart de voorstelling in het geheugen, en gebruikt de uitkomst om te handelen. Een computer werkt met dezelfde stappen: invoer, stappen op voorstellingen, uitvoer. Het physical symbol system uit [Denken als rekenen: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=nl) is één versie van dit beeld van **informatieverwerking**. Het verschil met het behaviorisme zie je in de afbeelding hieronder: het behaviorisme tekent een gesloten doos tussen prikkel en reactie; de cognitiewetenschap maakt de doos open, vraagt welke stappen erin gebeuren, en toetst de antwoorden met experimenten, zoals de experimenten van Miller over hoeveel mensen tegelijk kunnen onthouden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Cognitiewetenschap.** Het nieuwe vakgebied had verschillende namen. Volgens Miller sprak Harvard van cognitive studies, Carnegie Mellon van information-processing psychology en La Jolla van cognitive science. In 1978 tekende een rapport voor de Alfred P. Sloan Foundation het vakgebied als een zeshoek, en Miller betoogde dat er minstens zes vakgebieden bij betrokken waren: psychologie, taalkunde, neurowetenschap, informatica, antropologie en filosofie. Elke lijn tussen twee ervan stond voor gedeeld onderzoek, zoals de cybernetica, waarin begrippen uit de informatica dienden om functies van de hersenen te modelleren. **Cognitiewetenschap** is de wetenschap van de geest en hoe de geest werkt, waarin psychologie, neurowetenschap, taalkunde, filosofie, antropologie en AI samenkomen; cognitiewetenschap ziet denken als een vorm van informatieverwerking. Miller sprak zelf liever over de cognitive sciences, in het meervoud.

        **Hersenen en computer.** Als hersenen en een computer allebei informatie verwerken, hoe verhouden de twee zich dan? Menselijke hersenen hebben ongeveer 86 miljard neuronen (Azevedo en anderen, 2009); de H100-GPU van NVIDIA bevat ongeveer 80 miljard transistors: bijna hetzelfde aantal. In snelheid liggen de twee ver uit elkaar. Neuronen werken op de tijdschaal van milliseconden, onderdelen van computers op de tijdschaal van nanoseconden, schreef de cognitiewetenschapper David Rumelhart in 1989. Na elke spike heeft een neuron minstens ongeveer een milliseconde nodig voordat het opnieuw kan vuren, en vuurt het dus hooguit ongeveer 1.000 keer per seconde, en gemiddeld veel minder: een beste schatting voor het menselijk brein is 0,1 tot 2 keer per seconde (AI Impacts, 2015). De onderdelen van een chip schakelen ongeveer een miljard keer per seconde. En het vermogen: een volwassen lichaam in rust gebruikt ongeveer 100 watt, en de hersenen ongeveer 20% daarvan, zo'n 20 watt; één H100 gebruikt tot 700 watt. Zulke ver uiteenliggende getallen passen alleen op een logaritmische schaal, waar elke factor 10 één **orde van grootte** is: 20 en 2.000 liggen twee ordes van grootte uit elkaar.

        **Honderd stappen.** De snelheid bepaalt hoe een geest kan werken. Jerome Feldman schreef in 1986 dat menselijke reacties, bij heel veel soorten taken, een paar honderd milliseconden duren: ongeveer 100 keer de schakeltijd van een neuron. Rumelhart trok de conclusie: menselijke processen van een seconde of minder kunnen hooguit een honderdtal stappen na elkaar omvatten. Feldman noemde dit de **100-stappenregel**. Een programma van honderd stappen na elkaar doet heel weinig. Een woord herkennen kan een brein niet stap voor stap doen, zoals een chip; miljarden neuronen moeten tegelijk werken, parallel. Zo kwamen veel cognitiewetenschappers uit bij modellen waarin veel eenvoudige eenheden tegelijk werken.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **cognitiewetenschap** | kog-nie-TIE-we-ten-schap | de wetenschap van de geest en hoe de geest werkt, waarin psychologie, neurowetenschap, taalkunde, filosofie, antropologie en AI samenkomen; cognitiewetenschap ziet denken als een vorm van informatieverwerking | — |
        | **cognitieve revolutie** | kog-nie-TIE-ve ree-vo-LUU-tsie | de omslag, in de jaren vijftig, van het behaviorisme naar het onderzoek van de geest als een systeem dat informatie verwerkt | — |
        | **informatieverwerking** | infor-MAA-tsie-ver-wer-king | informatie opnemen, er een voorstelling van maken, de voorstelling veranderen en bewaren, en de uitkomst gebruiken om te handelen: wat een geest volgens de cognitiewetenschap doet | — |
        | **orde van grootte** | OR-de van GROO-te | een factor 10: 20 en 2.000 liggen twee ordes van grootte uit elkaar | `orders` |
        | **100-stappenregel** | HON-derd-stap-pen-ree-gel | het punt van Feldman dat een reactie van een paar honderd milliseconden neuronen tijd laat voor hooguit ongeveer 100 stappen na elkaar | `steps` |
        """),
        L.watch_out("Een neuron is geen transistor. Een neuron is een levende cel die de signalen van veel synapsen combineert; een transistor is een schakelaar. Zo vergelijk je aantallen, niet wat elk onderdeel kan."),
        L.watch_out("Informatieverwerking beschrijft wat een geest doet; het zegt niet dat hersenen gebouwd zijn als een laptop. En het behaviorisme liet blijvend gereedschap na: met zorgvuldige experimenten op gedrag toetst de cognitiewetenschap nog steeds de eigen ideeën."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om hersenen en een computer in getallen te vergelijken:

    1. Kies een grootheid die beide hebben: eenheden, stappen per seconde of watt.
    2. Zoek voor elk één getal op, met de bron.
    3. Deel het getal van de computer door dat van de hersenen: hoeveel keer zoveel.
    4. Zoek de macht van 10 waarmee je dat getal krijgt: het aantal ordes van grootte ertussen. Onder 0 hebben de hersenen meer.
    5. Vraag je af wat de getallen weglaten: een neuron is geen transistor, en een snelle stap is geen slimme stap.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een neuron vuurt hooguit ongeveer 1.000 keer per seconde, en de onderdelen van een chip schakelen ongeveer een miljard keer per seconde. Hoeveel keer zo snel is de chip, en hoeveel factoren 10 is dat? `times = chip / neuron` geeft het eerste. Voor het tweede telt de cel cijfers: `round` maakt er een geheel getal van, `str` maakt er tekst van, `len` telt de tekens, en één minder is het aantal nullen na de 1. Voer de cel uit.
    """)
    return


@app.cell
def example_times():
    neuron = 1000
    chip = 1000000000
    times = chip / neuron
    print(times)
    print(len(str(round(times))) - 1)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Een miljoen keer, met zes nullen: zes ordes van grootte. Cijfers tellen werkt voor een macht van 10, maar niet daartussen: voor 35, de watt van een H100 gedeeld door de watt van hersenen, geeft het 1, terwijl 35 op een logaritmische schaal net voorbij het midden tussen 10 en 100 ligt. `math.log10` geeft de precieze macht van 10, ook daartussen; in Oefening 1 gebruikt je `orders` deze functie.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_orders():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Brein tegen chip op een logaritmische schaal

        `orders(brain, chip)` geeft terug hoeveel ordes van grootte het getal van een chip boven dat van een brein ligt, en een getal onder 0 als het brein het grootste getal heeft. `import math` maakt `math.log10` beschikbaar, en `math.log10` doet voor één getal wat `np.log10` doet. `ratio = chip / brain` is hoeveel keer zo groot het getal van de chip is, en `return` geeft het aantal ordes van grootte terug. Vervang de `...` door het aantal ordes van grootte: de macht van 10 waarmee je `ratio` krijgt.

        De check roept `orders(20, 700)` aan, de watt van een brein en van een H100, en dat moet `1.5440680443502757` geven, en `orders(1000, 1000000000)`, stappen per seconde, en dat moet `6.0` geven. Daarna andere paren, zoals 86 miljard neuronen tegen 80 miljard transistors. De afbeelding zet het brein en de chip op één logaritmische schaal, met de chip op de plek waar je `orders` de chip neerzet.
        """),
        L.task("Geef het aantal ordes van grootte tussen een brein en een chip."),
    ])
    return


@app.cell(hide_code=True)
def exercise_orders():
    box_orders = L.code_box("orders", lines=7)
    box_orders
    return (box_orders,)


@app.cell(hide_code=True)
def check_orders(box_orders):
    result_orders = L.check("orders", box_orders.value)
    result_orders
    return (result_orders,)


@app.cell(hide_code=True)
def hints_orders():
    L.hints(
        "orders",
        [
            "`return` geeft het aantal ordes van grootte terug. `ratio` is hoeveel keer zo groot het getal van de chip is, en `math` heeft een functie voor de macht van 10 waarmee je een getal krijgt. Welke functie, uit de laatste zin van het uitgewerkte voorbeeld?",
            "Reken het na: een brein van 10 en een chip van 1.000 geven een `ratio` van 100, en dat is 10 keer 10: twee ordes van grootte.",
            "`    return ___`",
        ],
        why="`math.log10(ratio)` geeft de macht van 10 waarmee je `ratio` krijgt: 2 bij 100, en 1,54 bij 35. Bij de watt ligt de chip 1,54 ordes van grootte boven het brein; bij stappen per seconde 6; bij eenheden ligt het brein net voor.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steps():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De 100-stappenregel

        Hoeveel stappen na elkaar passen er in een reactie van een halve seconde? `steps(limit, step)` geeft terug hoeveel stappen, de een na de ander, er in `limit` milliseconden passen als elke stap `step` milliseconden duurt. `count` begint bij 0 en telt de stappen; `time` begint bij `step`, het moment waarop de eerste stap eindigt. De `while`-loop voegt een stap toe zolang de stap binnen de grens eindigt: `count = count + 1` telt de stap, en `time = time + step` gaat door naar het einde van de volgende stap. `return count` geeft het aantal terug. Vervang de `...` door de voorwaarde: de stap die op `time` eindigt, past nog binnen `limit`.

        De check roept `steps(500, 5)` aan, een halve seconde met neuronen die 5 milliseconden per stap nodig hebben, en dat moet `100` geven, en `steps(300, 4)`, en dat moet `75` geven. Daarna stappen die er geen heel aantal keer in passen, zoals `steps(500, 7)`. De afbeelding laat je stappen in een halve seconde zien, naast wat een chip in dezelfde tijd doet.
        """),
        L.task("Tel hoeveel stappen na elkaar binnen een grens passen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steps():
    box_steps = L.code_box("steps", lines=8)
    box_steps
    return (box_steps,)


@app.cell(hide_code=True)
def check_steps(box_steps):
    result_steps = L.check("steps", box_steps.value)
    result_steps
    return (result_steps,)


@app.cell(hide_code=True)
def hints_steps():
    L.hints(
        "steps",
        [
            "De `while`-loop gaat door zolang de voorwaarde waar is. `time` is wanneer de volgende stap eindigt, en `limit` is het einde van de beschikbare tijd. Welke vergelijking zegt dat `time` hooguit `limit` is?",
            "Reken het na voor `steps(10, 5)`: de eerste stap eindigt op 5 en de tweede op 10, allebei binnen 10, en de derde zou op 15 eindigen: 2 stappen.",
            "`    while ___:`",
        ],
        why="`time <= limit` houdt de loop gaande zolang de volgende stap binnen de grens eindigt, ook precies op de grens. Een halve seconde met stappen van 5 milliseconden geeft 100 stappen: de 100-stappenregel. Een chip zet in dezelfde tijd 500 miljoen stappen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_approach():
    mo.md(r"""
    ### Oefening 3. Behaviorisme of cognitiewetenschap?

    Twee onderzoeksplannen bestuderen hetzelfde. Welk plan is het plan van de cognitiewetenschap?
    """)
    return


@app.cell(hide_code=True)
def choice_approach_cell():
    choice_approach = L.choice(
        "approach",
        question="Onderzoekers willen verklaren hoe mensen een telefoonnummer lang genoeg onthouden om het in te typen. Welk plan hoort bij de cognitiewetenschap?",
        options={
            "watch": "Nummers laten zien en alleen vastleggen welke cijfers mensen intypen, zonder iets te beweren over wat er tussenin gebeurt",
            "right": "Voorstellen hoe het nummer in het geheugen wordt vastgehouden en herhaald, en dat toetsen met experimenten over wat mensen onthouden",
            "ask": "Mensen vragen de eigen gedachten te beschrijven, en dat als antwoord nemen",
            "count": "De actieve neuronen in een hersenscan tellen, omdat een geest uit niets anders bestaat dan actieve neuronen, zodat het aantal alleen al verklaart hoe het geheugen werkt",
        },
        correct="right",
        why={
            "right": "Goed: een model van wat er vanbinnen gebeurt, getoetst op gedrag van buitenaf. Zo werkte ook de voordracht van Miller over het geheugen, op de dag waarop het vakgebied begon.",
            "watch": "Dat is het plan van een behaviorist: alleen prikkel en reactie. Wat voegt de cognitiewetenschap toe over wat er tussenin gebeurt?",
            "ask": "Dat is introspectie, en Watson wilde introspectie juist schrappen; de cognitiewetenschap vertrouwt er niet alleen op. Hoe toetst de cognitiewetenschap een idee over wat er vanbinnen gebeurt?",
            "count": "Een telling van actieve neuronen zegt waar iets gebeurt, niet hoe het nummer wordt vastgehouden. Wat wil de cognitiewetenschap beschrijven, en hoe toetst de cognitiewetenschap dat?",
        },
    )
    choice_approach
    return (choice_approach,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Denken als rekenen: physical symbol systems](/course/open/phil-physical-symbol-systems?lang=nl) beschreven Newell en Simon denken als rekenen met symbolen; op de dag die Miller het begin van de cognitiewetenschap noemde, presenteerden de twee een programma dat precies dat deed, en de cognitiewetenschap paste deze kijk toe op de menselijke geest. Met [Logaritmische schalen en machtswetten](/course/open/math-log-scales?lang=nl) passen een brein en een chip op één schaal: je `orders` liet zien dat de twee ongeveer evenveel onderdelen hebben, terwijl de chip zes ordes van grootte meer stappen per seconde zet op veel meer watt, en je `steps` liet zien waarom een brein parallel moet werken. In *Drie niveaus van verklaring: Marr* leer je een manier kennen om elk systeem dat informatie verwerkt, een brein of een programma, op drie niveaus te verklaren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_approach, result_orders, result_steps):
    L.wrap_up(result_orders, result_steps, choice_approach)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
