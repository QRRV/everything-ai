# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-before-computers. Route: course/route/lessen/mens.yaml. Checks, de vier vormen, de kleine werelden en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-before-computers", "nl")
    C = L.checks   # de vier vormen, de kleine werelden en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Een korte geschiedenis van AI](/course/open/start-short-history?lang=nl) en [Functies](/course/open/py-functions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_wave():
    quick_wave = L.choice(
        "quick-wave",
        question="In de eerste golf van AI, van 1956 tot in de jaren negentig, waar kwam de kennis van een programma vandaan?",
        options={
            "data": "Uit miljoenen voorbeelden, waarvan het programma leerde",
            "web": "Van het internet, waarop het programma elk antwoord zocht",
            "right": "Uit regels die mensen één voor één in het programma schreven",
            "chips": "Uit speciale chips met alle antwoorden van de wereld, vooraf ingebouwd",
        },
        correct="right",
        why={
            "right": "De eerste golf van AI redeneerde met regels die mensen schreven. Deze les gaat veel verder terug: de droom van redeneren met alleen regels is meer dan 2.000 jaar oud.",
            "data": "Leren van miljoenen voorbeelden is de laatste golf, met deep learning. Waar kwam de kennis van de eerste programma's vandaan? Zie [Een korte geschiedenis van AI](/course/open/start-short-history?lang=nl).",
            "web": "Het internet kwam lang na 1956. Wat stopten mensen in de eerste programma's? Zie [Een korte geschiedenis van AI](/course/open/start-short-history?lang=nl).",
            "chips": "Een chip bevat geen antwoorden vooraf: een programma doet wat de code zegt. Wie schreef de kennis in de code? Zie [Een korte geschiedenis van AI](/course/open/start-short-history?lang=nl).",
        },
    )
    quick_wave
    return (quick_wave,)


@app.cell(hide_code=True)
def quick_check_return():
    quick_return = L.choice(
        "quick-return",
        question="Een functie `big(x)` heeft één regel: `return x > 3`. Wat laat `print(big(5))` zien?",
        options={
            "five": "`5`",
            "right": "`True`",
            "text": "`x > 3`",
            "none": "Niets, want `big` heeft geen `print` erin",
        },
        correct="right",
        why={
            "right": "`5 > 3` is `True`, en `return` geeft de waarde terug aan `print`. Met waarden die `True` of `False` zijn, rekent deze les.",
            "five": "`big` geeft niet `x` zelf terug, maar wat `x > 3` geeft. Wat geeft een vergelijking? Zie [Functies](/course/open/py-functions?lang=nl).",
            "text": "Python geeft niet de tekst van de regel terug: Python rekent de regel uit. Wat is `5 > 3`? Zie [Functies](/course/open/py-functions?lang=nl).",
            "none": "`print(big(5))` laat zien wat `big` met `return` teruggeeft. Wat geeft `big` terug voor 5? Zie [Functies](/course/open/py-functions?lang=nl).",
        },
    )
    quick_return
    return (quick_return,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Elk programma in deze course volgt regels: een `if` test of iets waar is, en een functie doet elke keer dezelfde stappen. Al eeuwen voordat er een computer was, vroegen mensen zich af of redeneren zelf zo kon werken: met regels die iedereen, of elke machine, kan volgen zonder te begrijpen waar de redenering over gaat. De antwoorden gaven computers de ideeën die je in elke les gebruikt: logica, een programma als een lijst instructies, en rekenen met waar en onwaar. En één antwoord was een grens: sommige vragen kan geen enkele procedure beslissen. In deze les volg je de lijn van Aristoteles tot 1936, en schrijf je twee van de ideeën als functies in Python.

    **Een voorbeeld uit het dagelijks leven.** Een scheidsrechter bij een schaaktoernooi hoeft niet goed te spelen om te controleren of een zet mag: de regels zijn duidelijk genoeg om stap voor stap na te gaan. Kun je een redenering op dezelfde manier controleren, alleen aan de vorm, zonder te weten waar de redenering over gaat?
    """)
    return


@app.cell(hide_code=True)
def predict_age():
    guess_age = L.guess(
        "age",
        question="Aristoteles schreef regels op voor welke redeneringen altijd kloppen, zoals: alle vierkanten zijn rechthoeken; alle rechthoeken hebben vier hoeken; dus: alle vierkanten hebben vier hoeken. Hoe lang geleden?",
        options={
            "medieval": "Ongeveer 800 jaar geleden",
            "right": "Ongeveer 2.400 jaar geleden",
            "renaissance": "Ongeveer 300 jaar geleden",
            "computers": "Ongeveer 90 jaar geleden, samen met de eerste computers",
        },
        reveal="**Ongeveer 2.400 jaar geleden.** Aristoteles beschreef het syllogisme in de *Analytica priora*, rond 350 voor Christus. In de tweeduizend jaar daarna veranderde de logica nauwelijks, tot Boole en anderen er in de negentiende eeuw algebra van maakten.",
    )
    guess_age
    return (guess_age,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het syllogisme.** Rond 350 voor Christus beschreef de Griekse filosoof Aristoteles welke vormen van redeneren altijd kloppen. De bekendste is het **syllogisme**: twee premissen en een conclusie. *Alle vierkanten zijn rechthoeken. Alle rechthoeken hebben vier hoeken. Dus: alle vierkanten hebben vier hoeken.* De vorm maakt de redenering goed, niet de woorden: schrijf A voor vierkanten, B voor rechthoeken en C voor dingen met vier hoeken, en je krijgt *Alle A zijn B. Alle B zijn C. Dus: alle A zijn C.* Een redenering is **geldig** als de conclusie waar is in elke situatie waarin de premissen waar zijn, wat A, B en C ook betekenen. Bij *Alle vierkanten hebben vier hoeken. Alle rechthoeken hebben vier hoeken. Dus: alle vierkanten zijn rechthoeken.* is de conclusie waar, toch is de vorm niet geldig: *Alle A zijn C. Alle B zijn C. Dus: alle A zijn B.* Zet driehoeken in plaats van rechthoeken, en dingen met hoeken in plaats van vier hoeken: dan zijn beide premissen waar en is de conclusie, alle vierkanten zijn driehoeken, onwaar.

        **Redeneren als rekenen.** Rond 1305 maakte de filosoof Ramon Llull, van Mallorca, papieren schijven die over elkaar draaien, met basisideeën rond de randen: door te draaien kreeg je elke combinatie, een manier om te redeneren door te draaien in plaats van na te denken. In 1685 droomde de Duitse filosoof en wiskundige Gottfried Wilhelm Leibniz van een taal waarin elke gedachte een formule is, zodat twee mensen met een meningsverschil het konden beslechten met de woorden ‘Laten we rekenen’. Leibniz bouwde ook een van de eerste machines die konden vermenigvuldigen.

        **Een machine met een programma.** Vanaf 1837 ontwierp de Engelse wiskundige Charles Babbage de Analytical Engine: een machine van tandwielen die instructies op ponskaarten zou volgen. De machine is nooit gebouwd. In 1843 publiceerde de wiskundige Ada Lovelace aantekeningen bij de machine, met stap voor stap de instructies om een reeks getallen uit te rekenen, de getallen van Bernoulli: vaak het eerste gepubliceerde computerprogramma genoemd. Lovelace zag dat zo'n machine met meer dan getallen kon werken, zoals muziek, maar schreef ook dat de machine niets zelf kan bedenken: de machine doet wat wij weten op te dragen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een algebra van waar en onwaar.** In 1854 publiceerde de Engelse wiskundige George Boole een boek over de wetten van het denken, dat redeneren verandert in algebra met twee waarden: waar en onwaar. Drie operaties combineren de waarden: *en* geeft waar als beide waar zijn, *of* geeft waar als minstens één waar is, en *niet* maakt van waar onwaar en van onwaar waar. Dit is **Booleaanse logica**, en Python heeft het ingebouwd: de waarden `True` en `False`, en de woorden `and`, `or` en `not`. Een **waarheidstabel** geeft de uitkomst voor elke combinatie van waarden; met twee waarden heeft de tabel vier rijen. In de jaren dertig liet Claude Shannon zien dat schakelingen van elektrische schakelaars de algebra van Boole kunnen uitvoeren, en zo rekent elke chip nog steeds.

        **Als p, dan q.** Een winkel zegt: ‘Als je met je pas betaalt, typ je je pincode.’ Wie breekt de regel? Alleen wie met de pas betaalt en geen pincode typt. Contant betalen breekt de regel niet, met of zonder pincode. Dus is ‘als p, dan q’ in één rij van de waarheidstabel onwaar: p waar en q onwaar. En ‘alle A zijn B’ zegt hetzelfde over elk ding tegelijk: voor elk ding geldt dat het B is als het A is.

        **Het beslissingsprobleem.** In 1928 stelden de Duitse wiskundigen David Hilbert en Wilhelm Ackermann een vraag die beroemd werd onder de Duitse naam, het **Entscheidungsproblem**, het beslissingsprobleem: bestaat er een procedure die voor elke logische uitspraak beslist of de uitspraak geldig is? Een procedure is een lijst stappen die een mens of een machine zonder nadenken kan volgen. Met zo'n procedure zou een groot deel van de wiskunde rekenen worden, zoals Leibniz had gedroomd. In 1936 lieten de Amerikaanse logicus Alonzo Church en de Engelse wiskundige Alan Turing elk zien dat zo'n procedure niet bestaat. Voor het bewijs beschreef Turing op papier een heel eenvoudige machine die elke procedure kan uitvoeren: het idee van een computer die elk programma draait, een paar jaar voordat de eerste elektronische computers werden gebouwd.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **syllogisme** | sil-lo-GIS-me | een redenering met twee premissen en een conclusie, zoals alle A zijn B, alle B zijn C, dus: alle A zijn C | |
        | **geldig** | | een redenering waarvan de conclusie waar is in elke situatie waarin de premissen waar zijn | |
        | **Booleaanse logica** | boo-lee-AAN-se | de algebra van waar en onwaar van Boole, met *en*, *of* en *niet* | `True`, `False` |
        | `and` | | waar als beide kanten waar zijn | `True and False` geeft `False` |
        | `or` | | waar als minstens één kant waar is | `True or False` geeft `True` |
        | `not` | | maakt van waar onwaar, en van onwaar waar | `not True` geeft `False` |
        | **waarheidstabel** | | een tabel met de uitkomst voor elke combinatie van waar en onwaar | |
        | **Entscheidungsproblem** | ent-SJAI-doengs-pro-bleem | Duits voor beslissingsprobleem: bestaat er een procedure die voor elke logische uitspraak beslist of de uitspraak geldig is? Nee, sinds 1936 | |
        """),
        L.watch_out("In gewone taal betekent ‘koffie of thee?’ meestal één van de twee. De `or` van Python is ook `True` als beide kanten `True` zijn: `True or True` geeft `True`."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een regel omzetten in een test in Python:

    1. Geef elk deel dat waar of onwaar is een naam, zoals `p` en `q`, of `a[k]` en `b[k]` voor ding `k`.
    2. Vraag je af wanneer de regel gebroken wordt, en schrijf dat geval met `and`, `or` en `not`.
    3. Voor een regel over alle dingen: loop met `for` langs de dingen, en `return False` bij het eerste ding dat de regel breekt.
    4. Na de loop heeft geen enkel ding de regel gebroken: `return True`.
    5. Probeer het uit op een geval waarvan je het antwoord weet.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel laat eerst een waarheidstabel zien: voor elke combinatie van `p` en `q` de waarden van `p and q`, `p or q` en `not p`. Dan bewaart de cel vier vormen in lijsten, met één waarde per vorm, in de volgorde een vierkant, een lange rechthoek, een vlieger en een cirkel: `squares`, `rectangles`, `corners` voor de vormen met vier hoeken, en `curved` voor de ronde vorm. `some_are(a, b)` test ‘sommige A zijn B’: de functie loopt langs de dingen, en geeft `True` terug bij het eerste ding dat A en B is. Voer de cel uit.
    """)
    return


@app.cell
def example_logic():
    for p in [False, True]:
        for q in [False, True]:
            print(p, q, "|", p and q, p or q, not p)

    squares = [True, False, False, False]
    rectangles = [True, True, False, False]
    corners = [True, True, True, False]
    curved = [False, False, False, True]


    def some_are(a, b):
        for k in range(len(a)):
            if a[k] and b[k]:
                return True
        return False


    print(some_are(rectangles, squares))
    print(some_are(curved, corners))
    return corners, curved, p, q, rectangles, some_are, squares


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De tabel heeft vier rijen, één voor elke combinatie van `p` en `q`: `p and q` is alleen in de laatste rij `True`, `p or q` in de laatste drie, en `not p` in de eerste twee. Dan geeft `some_are(rectangles, squares)` al bij de eerste vorm `True`: het vierkant is een rechthoek en een vierkant. `some_are(curved, corners)` loopt langs alle vier de vormen zonder een ronde vorm met vier hoeken te vinden, en geeft na de loop `False`. Eén ding is genoeg om ‘sommige A zijn B’ waar te maken; één ding is genoeg om ‘alle A zijn B’ onwaar te maken.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_implies():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Als p, dan q

        `implies(p, q)` krijgt twee waarden die elk `True` of `False` zijn, en geeft terug of ‘als p, dan q’ waar is. `broken` zegt of de belofte gebroken wordt, en de functie geeft `not broken` terug: waar als de belofte gehouden wordt. Vervang de `...` door een waarde voor `broken`, gemaakt van `p` en `q`.

        De check roept `implies(True, False)` aan: je betaalt met je pas en typt geen pincode. Dan `implies(False, False)`, je betaalt contant en typt geen pincode, en de andere twee rijen van de waarheidstabel.
        """),
        L.task("Maak `broken` alleen waar als de belofte gebroken wordt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_implies():
    box_implies = L.code_box("implies", lines=4)
    box_implies
    return (box_implies,)


@app.cell(hide_code=True)
def check_implies(box_implies):
    result_implies = L.check("implies", box_implies.value)
    result_implies
    return (result_implies,)


@app.cell(hide_code=True)
def hints_implies():
    L.hints(
        "implies",
        [
            "In de winkel is `p` met je pas betalen en `q` je pincode typen. `broken` is in één rij waar: welke waarden hebben `p` en `q` daar?",
            "`p` moet daar `True` zijn, en `q` moet `False` zijn. Een waarde omdraaien doe je met `not`; twee dingen die allebei waar moeten zijn, verbind je met `and`.",
            "`    broken = p and ___`",
        ],
        why="`broken = p and not q` is alleen waar als je met je pas betaalt en geen pincode typt. `return not broken` geeft dan `False` in deze rij, en `True` in de andere drie.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_all():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Alle A zijn B

        `all_are(a, b)` krijgt twee lijsten met één waarde per ding: `a[k]` zegt of ding `k` een A is, en `b[k]` of het een B is. De functie geeft terug of ‘alle A zijn B’ waar is. De loop gaat met `k` in `range(len(a))` langs de dingen, en geeft `False` terug bij het eerste ding dat de regel breekt; na de loop komt `return True`. Vervang de `...` door een test die `True` is voor een ding dat de regel breekt.

        De check roept `all_are(C.SQUARES, C.RECTANGLES)` aan: zijn alle vierkanten rechthoeken? `C.SQUARES` is `[True, False, False, False]` en `C.RECTANGLES` is `[True, True, False, False]`, voor de vier vormen van het uitgewerkte voorbeeld. Dan of alle rechthoeken vierkanten zijn, of alle dingen met vier hoeken rechthoeken zijn, met `C.CORNERS`, dat `[True, True, True, False]` is, of alle rechthoeken vier hoeken hebben, en vier korte lijsten van de check zelf.
        """),
        L.task("Test of ding `k` de regel ‘alle A zijn B’ breekt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_all():
    box_all = L.code_box("all", lines=6)
    box_all
    return (box_all,)


@app.cell(hide_code=True)
def check_all(box_all):
    result_all = L.check("all", box_all.value)
    result_all
    return (result_all,)


@app.cell(hide_code=True)
def hints_all():
    L.hints(
        "all",
        [
            "Oefening 1 nog eens, voor één ding: de regel ‘als het A is, dan is het B’ wordt gebroken door een ding waarvoor `a[k]` waar is en `b[k]` onwaar.",
            "Bij de vier vormen en ‘alle vierkanten zijn rechthoeken’: het vierkant is allebei, en de andere drie zijn geen vierkanten. De regel breekt pas bij een vierkant dat geen rechthoek is.",
            "`        if a[k] and ___:`",
        ],
        why="`if a[k] and not b[k]:` vindt een ding dat A is en geen B. Eén zo'n ding is genoeg om ‘alle A zijn B’ onwaar te maken; als de loop er geen vindt, geeft de functie `True` terug. Een lijst zonder dingen geeft ook `True`: niets breekt de regel.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_decide():
    mo.md(r"""
    ### Oefening 3. Wat 1936 liet zien

    Het beslissingsprobleem van 1928, en het antwoord van 1936.
    """)
    return


@app.cell(hide_code=True)
def choice_decide_cell():
    choice_decide = L.choice(
        "decide",
        question="In 1928 vroegen Hilbert en Ackermann of een procedure voor elke logische uitspraak kan beslissen of de uitspraak geldig is. Wat lieten Church en Turing in 1936 zien?",
        options={
            "faster": "Dat zo'n procedure bestaat, alleen met een snellere machine dan in 1936 bestond",
            "boole": "Dat de algebra van Boole een fout bevat, en de logica opnieuw moest beginnen",
            "right": "Dat geen enkele procedure, op welke machine ook, dit voor elke uitspraak kan beslissen",
            "engine": "Dat de Analytical Engine van Babbage zo'n procedure was geweest, als de machine was gebouwd",
        },
        correct="right",
        why={
            "right": "Church en Turing lieten in 1936 elk zien dat zo'n procedure niet bestaat, hoe snel de machine ook is: sommige vragen in de logica zijn niet te beslissen door stappen te volgen. Voor het bewijs beschreef Turing een eenvoudige machine die elke procedure kan uitvoeren: het idee achter elke computer sindsdien.",
            "faster": "Snelheid was het probleem niet: het antwoord geldt voor elke machine, hoe snel ook. Wat lieten Church en Turing zien over elke procedure?",
            "boole": "De algebra van Boole bleef overeind, en elke chip gebruikt de algebra nog. Wat zei het antwoord van 1936 over procedures?",
            "engine": "De Analytical Engine kon een programma volgen, maar geen enkel programma beslist elke logische uitspraak. Wat lieten Church en Turing zien over elke procedure?",
        },
    )
    choice_decide
    return (choice_decide,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een korte geschiedenis van AI](/course/open/start-short-history?lang=nl) begon AI in 1956 met programma's die met regels redeneren. Deze les liet zien waar dat idee vandaan komt: de syllogismen van Aristoteles, de droom van Leibniz om te rekenen in plaats van te twisten, de machine met een programma van Babbage en Lovelace, en de algebra van waar en onwaar van Boole, waarmee elke `if` in je programma's werkt, zoals in [Functies](/course/open/py-functions?lang=nl). En de les liet een grens voor elke computer zien: geen enkele procedure beslist elke logische uitspraak. In de volgende les, *Cybernetica: feedback voordat er AI was*, volg je een tweede lijn uit de tijd voordat er AI was: machines die zichzelf sturen door te meten hoe ver een doel nog is.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_decide, result_all, result_implies):
    L.wrap_up(result_implies, result_all, choice_decide)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
