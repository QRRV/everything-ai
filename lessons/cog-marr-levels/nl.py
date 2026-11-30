# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les cog-marr-levels. Route: course/route/lessen/mens.yaml. Checks, de functies van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-marr-levels", "nl")
    C = L.checks   # add_columns en one_and_zeros van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl), en een over [Functies](/course/open/py-functions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cogsci():
    quick_cogsci = L.choice(
        "quick-cogsci",
        question="Wat deed de cognitiewetenschap, en het behaviorisme niet?",
        options={
            "measure": "Gedrag meten in experimenten",
            "right": "De stappen tussen prikkel en reactie beschrijven, en de beschrijving toetsen met experimenten",
            "introspect": "Afgaan op wat mensen zelf over de eigen gedachten vertellen",
            "neurons": "Elke gedachte verklaren met de neuronen die erbij vuren, want een geest is niets anders dan neuronen en heeft geen andere beschrijving nodig",
        },
        correct="right",
        why={
            "right": "Goed: de cognitiewetenschap opende de doos tussen prikkel en reactie. In deze les leer je een manier om op drie niveaus te verklaren wat er in zo'n doos gebeurt.",
            "measure": "Behavioristen maten ook gedrag, en heel zorgvuldig. Wat voegde de cognitiewetenschap toe over wat er tussenin gebeurt? Zie [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl).",
            "introspect": "De cognitiewetenschap toetst ideeën met experimenten, niet alleen met wat mensen over de eigen gedachten zeggen. Wat voegde de cognitiewetenschap toe aan het behaviorisme? Zie [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl).",
            "neurons": "De cognitiewetenschap beschrijft een geest als informatieverwerking, niet als een lijst neuronen. Wat voegde de cognitiewetenschap toe aan het behaviorisme? Zie [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl).",
        },
    )
    quick_cogsci
    return (quick_cogsci,)


@app.cell(hide_code=True)
def quick_check_return():
    quick_return = L.choice(
        "quick-return",
        question="Wat doet `return` in een functie?",
        options={
            "print": "Een waarde op het scherm laten zien",
            "name": "De functie een naam geven",
            "right": "Een waarde teruggeven aan de code die de functie aanriep, en de functie beëindigen",
            "repeat": "De functie opnieuw vanaf boven laten lopen, zo vaak als er regels in staan, tot de laatste regel bereikt is",
        },
        correct="right",
        why={
            "right": "Goed: de waarde na `return` is wat de aanroep teruggeeft. In deze les geven je functies een lijst cijfers en `True` of `False` terug.",
            "print": "Een waarde laten zien doet `print`; de waarde komt dan niet uit de functie. Wat doet `return` met de waarde? Zie [Functies](/course/open/py-functions?lang=nl).",
            "name": "De naam staat na `def`. Wat doet `return` met de waarde erachter? Zie [Functies](/course/open/py-functions?lang=nl).",
            "repeat": "Een functie loopt één keer per aanroep, en `return` beëindigt de functie. Wat gebeurt er met de waarde na `return`? Zie [Functies](/course/open/py-functions?lang=nl).",
        },
    )
    quick_return
    return (quick_return,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Hersenen lezen een woord; een neural network op een GPU leest het ook. Doen de twee hetzelfde? De vraag heeft geen antwoord zolang je niet zegt welk soort hetzelfde je bedoelt: dezelfde taak, dezelfde stappen, of hetzelfde materiaal waarin het gebeurt. David Marr, een onderzoeker van het zien, gaf een manier om deze vragen uit elkaar te houden: elk systeem dat informatie verwerkt, kun je op drie niveaus verklaren, en elk niveau stelt een andere vraag. Onderzoekers gebruiken de drie niveaus nog altijd, om hersenen met een AI-systeem te vergelijken en om te zeggen wat een verklaring van een geest, of van een model, nog mist. In deze les leer je de drie niveaus van Marr kennen, schrijf je een algoritme voor optellen, en test je in Python hoeveel het uitmaakt hoe je een getal opschrijft.

    **Een voorbeeld uit het dagelijks leven.** Een kind telt 37 en 48 op met pen en papier: 7 en 8 is 15, schrijf 5 op en onthoud 1; 3 en 4 en de 1 is 8: 85. In de winkel telt de kassa de prijzen van je boodschappen op. Beide tellen op, misschien zelfs met dezelfde stappen, terwijl de een van draden en transistors is gemaakt en de ander van hersenen, pen en papier.
    """)
    return


@app.cell(hide_code=True)
def predict_same():
    guess_same = L.guess(
        "same",
        question="Een kind telt twee getallen op met pen en papier, en een kassa telt dezelfde twee getallen op. Waarin zijn de twee hetzelfde?",
        options={
            "nothing": "Nergens in: de een is een mens en de ander een machine",
            "right": "In wat er berekend wordt, en misschien in hoe, maar niet in het materiaal",
            "everything": "In alles, want dezelfde som is hetzelfde proces",
            "answer": "Alleen in de uitkomst: het kind onthoudt cijfers, terwijl een machine vanbinnen zo anders werkt dat geen enkele stap van de twee te vergelijken is",
        },
        reveal="**In wat er berekend wordt, misschien in hoe, en niet in het materiaal.** Marr schreef dat het kind misschien hetzelfde algoritme gebruikt als de draden en transistors van de kassa in de supermarkt om de hoek. In deze les zijn dat drie verschillende niveaus van verklaren.",
    )
    guess_same
    return (guess_same,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **David Marr.** David Marr bestudeerde het zien: hoe hersenen, of een machine, van het licht in de ogen een beeld van de wereld maken. Vanaf 1973 werkte Marr bij het Artificial Intelligence Laboratory van het Massachusetts Institute of Technology, en vanaf 1977 bij de afdeling psychologie daar. Marr overleed in 1980; een boek over het zien, geschreven in de laatste maanden van het leven van Marr, verscheen in 1982. Het eerste hoofdstuk beschrijft een manier om elk systeem te verklaren dat informatie verwerkt, uitgewerkt samen met Tomaso Poggio.

        **Drie niveaus.** Volgens Marr moet je elke machine die informatie verwerkt op drie niveaus begrijpen. Het bovenste niveau heet de **computationele theorie** en vraagt: wat is het doel van de berekening, waarom past dat doel, en wat is de logica van de aanpak? Het middelste niveau vraagt om een representatie en een algoritme: hoe zijn invoer en uitvoer voorgesteld, en met welk algoritme wordt de invoer de uitvoer? Het onderste niveau heet de **hardware-implementatie** en vraagt: hoe worden representatie en algoritme fysiek gebouwd? Tegenwoordig heten de drie meestal het computationele, het algoritmische en het implementatieniveau: samen de **niveaus van Marr**.

        **De kassa.** Het voorbeeld van Marr zelf is een kassa. Op het bovenste niveau doet een kassa rekenkunde, en dus is de eerste taak de theorie van het optellen te begrijpen. Waarom optellen, en niet iets anders? Omdat een kassa regels moet volgen zoals deze: wie niets koopt, betaalt niets; de volgorde waarin de boodschappen op de band komen, verandert niets aan het totaal; en wie iets koopt en het terugbrengt, heeft in totaal niets uitgegeven. Marr voegt toe dat deze voorwaarden in de wiskunde precies het optellen vastleggen, en dus is optellen de juiste berekening. Dat is het wat en het waarom. Het tweede niveau beschrijft het hoe. Voor optellen koos Marr Arabische cijfers als representatie, en als algoritme: eerst de cijfers met de kleinste waarde optellen, en 1 **onthouden** als de som boven 9 komt. Op het derde niveau kunnen dezelfde stappen in heel ander materiaal draaien: een kind dat netjes van rechts naar links optelt en waar nodig een cijfer onthoudt, gebruikt misschien hetzelfde algoritme als de draden en transistors van de kassa in de supermarkt om de hoek, terwijl de fysieke uitvoering heel anders is.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Representatie.** Een representatie is volgens Marr een formeel systeem dat bepaalde informatie expliciet maakt, samen met een beschrijving van hoe het systeem dat doet. Het getal zevenendertig is 37 in Arabische cijfers, XXXVII in Romeinse cijfers en **binair** 100101, met het getal opgedeeld in machten van 2. De keuze doet ertoe: met Arabische cijfers zie je makkelijk of een getal een macht van 10 is, en moeilijk of het een macht van 2 is; met binaire cijfers is het andersom. Met Romeinse cijfers is optellen lastig, en vermenigvuldigen nog lastiger. Elke representatie maakt volgens Marr bepaalde informatie expliciet, ten koste van informatie die naar de achtergrond verdwijnt en soms moeilijk terug te halen is.

        **Los gekoppeld.** De drie niveaus hangen samen, maar los. Eén berekening kan verschillende algoritmen hebben, ook bij een vaste representatie. En één algoritme kan in heel verschillende technologieën draaien. Daardoor vraagt elk niveau een eigen antwoord. Marr vond het bovenste niveau het belangrijkst: wie het zien wil begrijpen door alleen neuronen te bestuderen, is als iemand die het vliegen van vogels wil begrijpen door alleen veren te bestuderen. Dat lukt gewoon niet; voor het vliegen van vogels moet je de aerodynamica begrijpen. Marr was net zo kritisch over programma's: te lang gold een heuristisch programma voor een taak als een theorie van de taak, en nam niemand het verschil serieus tussen wat een programma deed en hoe het programma dat deed.

        **Van beeld naar vorm.** De eigen theorie van Marr over het zien gaat langs een rij representaties. Een beeld is een helderheid per punt. De **primal sketch** maakt expliciet waar de helderheid verandert, zoals bij randen en vlekken. De 2½-D sketch voegt de richting en de ruwe diepte van de zichtbare oppervlakken toe, gezien vanaf de kijker. Het 3-D model beschrijft vormen en de ordening in de ruimte vanuit het object zelf: de vorm van het object, van welke kant je ook kijkt. Elke fase maakt expliciet wat in de vorige fase op de achtergrond bleef.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **niveaus van Marr** | nie-VOOS fan MAR | de drie niveaus van Marr om elk systeem te verklaren dat informatie verwerkt: welk probleem het oplost en waarom (computationeel), hoe het de informatie voorstelt en verwerkt (algoritmisch), en hoe dat in hardware of hersenweefsel is gebouwd (implementatie) | — |
        | **computationele theorie** | kom-puu-taa-sjoo-NEE-le tee-oo-RIE | het bovenste niveau: wat een systeem berekent, en waarom dat het juiste is om te berekenen | `sum` |
        | **hardware-implementatie** | HART-weer-im-plee-men-TAA-tsie | het onderste niveau: waarin representatie en algoritme draaien, zoals transistors of neuronen | — |
        | **onthouden** | ont-HOU-den | bij optellen een 1 doorgeven aan de volgende kolom, als de som van een kolom boven 9 komt | `carry` |
        | **binair** | bie-NAIR | getallen schrijven met alleen 0 en 1, in machten van 2: 37 is 100101 | `format(37, "b")` |
        | **primal sketch** | PRAI-mel SKETSJ | de eerste fase van het zien bij Marr: waar de helderheid van een beeld verandert, zoals bij randen | — |
        """),
        L.watch_out("De drie niveaus zijn geen drie onderdelen van een machine. Het zijn drie vragen over dezelfde machine, en elke vraag heeft een eigen antwoord nodig."),
        L.watch_out("Dezelfde antwoorden betekenen niet hetzelfde algoritme. Twee systemen met dezelfde uitkomst op elke test zijn het eens op het bovenste niveau; of de stappen ook hetzelfde zijn, is een aparte vraag."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo verklaar je een systeem dat informatie verwerkt op de drie niveaus van Marr:

    1. Computationele theorie: zeg wat het systeem berekent, en waarom dat het juiste is; schrijf de regels op waaraan een goed antwoord moet voldoen.
    2. Representatie: zeg hoe invoer en uitvoer opgeschreven worden, en wat daardoor makkelijk te zien is.
    3. Algoritme: geef de stappen waarmee de invoer de uitvoer wordt, in deze representatie.
    4. Hardware-implementatie: zeg waarin de stappen draaien, zoals transistors of neuronen.
    5. Houd de niveaus uit elkaar: dezelfde berekening kan andere algoritmen hebben, en hetzelfde algoritme andere hardware.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Begin op het bovenste niveau: de regels van Marr voor een kassa, gecontroleerd met `sum`, de functie van Python voor de som van een lijst. Drie prijzen geven een totaal; dezelfde prijzen in een andere volgorde horen hetzelfde totaal te geven; niets kopen hoort niets te kosten; en een product van 4 kopen en terugbrengen hoort niets te veranderen. Voer de cel uit.
    """)
    return


@app.cell
def example_theory():
    prices = [3, 5, 2]
    print(sum(prices))
    print(sum([2, 5, 3]))
    print(sum([]))
    print(sum([3, 5, 2, 4, -4]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    10, 10, 0 en 10: `sum` volgt alle drie de regels. Dat is de computationele theorie van de kassa: wat er berekend wordt, en waarom dat het juiste is. De theorie zegt niets over hoe `sum` het doet. In Oefening 1 schrijf je het hoe: het algoritme van het kind en de kassa van Marr.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_columns():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Optellen met onthouden

        `add_columns(a, b)` telt twee getallen kolom voor kolom op. Elk getal is een lijst cijfers, van rechts opgeslagen: `[7, 3]` is 37, eerst de eenheden en dan de tientallen, in de volgorde waarin je optelt. De twee lijsten hebben evenveel cijfers; een korter getal krijgt nullen, en 995 + 5 wordt `add_columns([5, 9, 9], [5, 0, 0])`. `digits` verzamelt de cijfers van de som, en `carry` houdt bij wat je onthoudt, aan het begin 0. De `for`-loop gaat langs de kolommen met `i` in `range(len(a))`, en `total = a[i] + b[i] + carry` telt een kolom op, met wat je bij de vorige kolom onthield. Klopt de voorwaarde, dan schrijft `digits.append(total - 10)` de eenheden van de som op en geeft `carry = 1` een 1 door aan de volgende kolom; anders schrijft `digits.append(total)` de som op en wordt `carry` weer 0. Na de loop voegt `digits.append(carry)` de laatste `carry` toe, en `return digits` geeft de lijst terug. Vervang de `...` door de voorwaarde om 1 te onthouden: de som van de kolom is te groot voor één cijfer.

        De check roept `add_columns([6, 4], [4, 6])` aan, 46 + 64, en dat moet `[0, 1, 1]` geven, 110, en `add_columns([5, 4], [4, 5])`, 45 + 54, en dat moet `[9, 9, 0]` geven: 99, met een laatste `carry` van 0. Daarna andere sommen, zoals 995 + 5. De afbeelding schrijft drie sommen op de gewone manier op, met jouw cijfers onderaan.
        """),
        L.task("Onthoud 1 als de som van een kolom te groot is voor één cijfer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_columns():
    box_columns = L.code_box("columns", lines=14)
    box_columns
    return (box_columns,)


@app.cell(hide_code=True)
def check_columns(box_columns):
    result_columns = L.check("columns", box_columns.value)
    result_columns
    return (result_columns,)


@app.cell(hide_code=True)
def hints_columns():
    L.hints(
        "columns",
        [
            "De `if` beslist wanneer een kolom 1 doorgeeft. `total` is de som van de kolom, met wat je bij de vorige kolom onthield. Welke vergelijking is waar als `total` niet meer in één cijfer past, in de woorden van Marr: als de som boven 9 komt?",
            "Reken het na voor 46 + 64: de eenheden geven 6 + 4 = 10, te groot voor één cijfer: schrijf 0 op en onthoud 1. De tientallen geven 4 + 6 + 1 = 11: schrijf 1 op en onthoud 1. De lijst is `[0, 1, 1]`, 110.",
            "`        if ___:`",
        ],
        why="`total > 9` geeft een 1 door zodra de som van een kolom te groot is voor één cijfer, ook bij 10, met de onthouden 1 van de vorige kolom erbij. Dat is het algoritme van Marr: eerst de eenheden, en 1 onthouden als de som boven 9 komt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_zeros():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Dezelfde functie in twee representaties

        `one_and_zeros(text)` geeft `True` terug als `text` een 1 is met alleen nullen erachter, zoals `"1000"`, en anders `False`. Tientallig is zo'n tekst een macht van 10; binair een macht van 2. De eerste `if` geeft `False` terug als `text` niet met een 1 begint: `text[0]` is het eerste teken. De `for`-loop gaat langs elk `digit` na het eerste, in `text[1:]`, en de tweede `if` geeft `False` terug zodra een `digit` het patroon breekt. Komt een tekst de hele loop door, dan is de tekst een 1 met nullen, en `return True` zegt dat. Vervang de `...` door de voorwaarde voor een `digit` dat het patroon breekt: een cijfer dat geen nul is.

        `format(n, "b")` schrijft een heel getal `n` binair, zoals `str(n)` het tientallig schrijft: `format(37, "b")` geeft `"100101"`, het voorbeeld van Marr zelf. De check roept `one_and_zeros("1000")` aan, en dat moet `True` geven, en `one_and_zeros("100101")`, 37 binair, en dat moet `False` geven. Daarna andere teksten, tientallig en binair. De afbeelding geeft je functie tien getallen, elk in beide representaties.
        """),
        L.task("Geef False zodra een cijfer na het eerste het patroon breekt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_zeros():
    box_zeros = L.code_box("zeros", lines=8)
    box_zeros
    return (box_zeros,)


@app.cell(hide_code=True)
def check_zeros(box_zeros):
    result_zeros = L.check("zeros", box_zeros.value)
    result_zeros
    return (result_zeros,)


@app.cell(hide_code=True)
def hints_zeros():
    L.hints(
        "zeros",
        [
            "De loop kijkt naar elk `digit` na het eerste. Een 1 met nullen heeft daar alleen nullen, en de functie kan `False` teruggeven zodra één `digit` iets anders is. Welke vergelijking is waar voor een `digit` dat niet de tekst `\"0\"` is?",
            "Reken het na voor \"1024\": de tekst begint met 1, het volgende cijfer is 0, en dan komt 2, geen nul: `False`. Binair is 1024 \"10000000000\": `True`.",
            "`        if ___:`",
        ],
        why="`digit != \"0\"` stopt bij het eerste cijfer dat geen nul is. Dezelfde functie vindt machten van 10 in tientallige tekst en machten van 2 in binaire tekst: wat de functie kan zien, hangt af van de representatie, zoals Marr zei.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_levels():
    mo.md(r"""
    ### Oefening 3. Op welk niveau hetzelfde?

    Twee systemen geven dezelfde antwoorden. Wat zegt dat, op de niveaus van Marr?
    """)
    return


@app.cell(hide_code=True)
def choice_levels_cell():
    choice_levels = L.choice(
        "levels",
        question="Een neural network op een GPU en een programma met regels op een laptop geven op elke som die je probeert hetzelfde antwoord. Op welk niveau van Marr weet je dat de twee hetzelfde zijn?",
        options={
            "all": "Op alle drie de niveaus, want dezelfde antwoorden vragen dezelfde stappen",
            "right": "Op het computationele niveau: beide berekenen hetzelfde, terwijl het hoe en het waarin kunnen verschillen",
            "hardware": "Op het implementatieniveau, want beide draaien op chips",
            "none": "Op geen enkel niveau, want een neural network en een programma met regels zijn te verschillend om te vergelijken, en de niveaus van Marr gelden dan helemaal niet",
        },
        correct="right",
        why={
            "right": "Goed: dezelfde antwoorden laten dezelfde berekening zien. Het algoritmische niveau gaat over de vraag of de stappen hetzelfde zijn, en de hardware verschilt hoe dan ook.",
            "all": "Dezelfde antwoorden kunnen uit verschillende stappen komen: het kind en de kassa van Marr kunnen verschillende algoritmen gebruiken en het toch eens zijn. Over welk niveau zeggen de antwoorden alleen iets?",
            "hardware": "Een GPU en de processor van een laptop zijn allebei chips, maar heel verschillende, en de antwoorden zeggen niets over de chips. Over welk niveau zeggen dezelfde antwoorden iets?",
            "none": "De niveaus van Marr gelden voor elk systeem dat informatie verwerkt, een netwerk of een programma met regels. Over welk niveau zeggen dezelfde antwoorden iets?",
        },
    )
    choice_levels
    return (choice_levels,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Cognitiewetenschap: de geest als informatieverwerking](/course/open/cog-cognitive-science?lang=nl) opende de cognitiewetenschap de doos tussen prikkel en reactie; Marr zegt wat er nodig is om te verklaren wat er vanbinnen gebeurt: wat er berekend wordt en waarom, hoe, en waarin. Met [Functies](/course/open/py-functions?lang=nl) schreef je twee algoritmen: je `add_columns` is het kolomsgewijs optellen van het kind en de kassa van Marr, en je `one_and_zeros` liet zien dat dezelfde stappen machten van 10 of machten van 2 vinden, afhankelijk van de representatie. In *Een geest meten: reactietijden en hersenscans* zie je hoe psychologen ideeën over het algoritme van een geest van buitenaf toetsen, en hoe hersenscans naar de implementatie kijken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_levels, result_columns, result_zeros):
    L.wrap_up(result_columns, result_zeros, choice_levels)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
