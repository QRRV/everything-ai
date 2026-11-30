# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-physical-symbol-systems. Route: course/route/lessen/mens.yaml. Checks, de gedachten en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-physical-symbol-systems", "nl")
    C = L.checks   # de gedachten, de regels, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_intent():
    quick_intent = L.choice(
        "quick-intent",
        question="Wat betekent intentionaliteit in de filosofie?",
        options={
            "plan": "Iets bewust doen, volgens een plan",
            "right": "Het over iets gaan van gedachten: een gedachte gaat ergens over",
            "aware": "Je bewust zijn van jezelf, van je gevoelens en van alles wat er vanbinnen in je hoofd gebeurt",
            "rule": "Een regel volgen",
        },
        correct="right",
        why={
            "right": "Goed: intentionaliteit betekent over iets gaan, niet iets van plan zijn. In deze les leer je een gedurfd idee kennen over hoe een fysiek ding gedachten over iets zou kunnen hebben: door structuren van symbolen te bouwen.",
            "plan": "Dat is iets van plan zijn, en het woord van de filosofen betekent iets anders. Wat heeft een gedachte over Parijs? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "aware": "Dat ligt dichter bij bewustzijn. Wat heeft een gedachte over regen, of iemand zich daar nu bewust van is of niet? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "rule": "Ook een thermostaat volgt een regel, en het woord van de filosofen gaat over iets anders. Wat heeft een gedachte over Parijs? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
        },
    )
    quick_intent
    return (quick_intent,)


@app.cell(hide_code=True)
def quick_check_wire():
    quick_wire = L.choice(
        "quick-wire",
        question="Een thermostaat met een losse draad houdt de verwarming uit, hoe koud de kamer ook wordt. Welke stance verklaart dat?",
        options={
            "intent": "De intentional stance: de thermostaat wil een koude kamer",
            "design": "De design stance: zo is het ontwerp",
            "right": "De physical stance: zoek de losse draad",
            "none": "Geen enkele stance: een kapot systeem is niet te verklaren, hoeveel je er ook over weet",
        },
        correct="right",
        why={
            "right": "Goed: geen overtuiging of verlangen verklaart een losse draad, en zo is de thermostaat ook niet ontworpen. In deze les gaat de vraag een niveau dieper: is een geest misschien een machine die met symbolen werkt?",
            "intent": "Een wens voor een koude kamer toeschrijven voorspelt verder niets van wat de thermostaat doet. Welke stance kijkt naar waar de thermostaat van gemaakt is? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "design": "De thermostaat is gebouwd om de verwarming aan te zetten als de kamer koud is, dus voorspelt de design stance juist het omgekeerde. Welke stance kijkt naar waar de thermostaat van gemaakt is? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "none": "Eén stance verklaart het wel. Welke stance kijkt naar waar de thermostaat van gemaakt is? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
        },
    )
    quick_wire
    return (quick_wire,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een rekenmachine weet niet wat getallen zijn, en telt getallen toch goed bij elkaar op. De rekenmachine verandert patronen van symbolen volgens vaste regels, en het juiste antwoord komt eruit. Zou denken ook zo werken? In 1976 kwamen Allen Newell en Herbert Simon met een gedurfd antwoord: volgens Newell en Simon heeft een machine die structuren van symbolen bouwt en verandert de middelen voor algemeen intelligent handelen. In deze les leer je de physical symbol system hypothesis van Newell en Simon kennen, het computationalisme, de opvatting dat denken rekenen is, en de taal van het denken van Jerry Fodor: een taal in je hoofd waarin gedachten zinnen zijn. Je schrijft twee functies: een functie die een gedachte symbool voor symbool herschrijft volgens regels, en een functie die uit een paar symbolen elke mogelijke gedachte bouwt.

    **Een voorbeeld uit het dagelijks leven.** Op een receptkaart staat: vervang boter door olie, en suiker door honing. Je kunt de kaart volgen zonder iets te proeven, door woorden te wisselen. Is de kaart goed, dan lukt de taart. Volgens Newell en Simon kan een machine die uit zulke stappen bestaat, groot genoeg en goed georganiseerd, intelligent handelen.
    """)
    return


@app.cell(hide_code=True)
def predict_productive():
    guess_productive = L.guess(
        "productive",
        question="Een kleine taal van het denken heeft 1.000 namen en de relatie LOVES. Hoeveel verschillende gedachten A LOVES B kan de taal bouwen, met A en B twee verschillende namen?",
        options={
            "thousand": "1.000, één voor elke naam",
            "two": "2.000, want elke naam kan liefhebben of geliefd zijn",
            "right": "999.000, bijna een miljoen",
            "infinite": "Oneindig veel, want je kunt een zin altijd nog langer maken",
        },
        reveal="**999.000.** Elk van de 1.000 namen kan vooraan staan, en elk van de 999 andere namen achteraan: 1.000 × 999 = 999.000. Een kleine woordenschat met een grammatica bouwt een enorm aantal gedachten, ook gedachten die nog niemand had. En wie ADA LOVES BO kan denken, kan ook BO LOVES ADA denken, met dezelfde symbolen in een andere volgorde. Voorstanders van een taal van het denken zien hierin een teken dat gedachten gebouwd zijn zoals zinnen.",
    )
    guess_productive
    return (guess_productive,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Symbolen.** Allen Newell en Herbert Simon hielden de lezing bij de ACM Turing Award van 1975, en de tekst van de lezing verscheen in 1976: "Computer Science as Empirical Inquiry: Symbols and Search". Een physical symbol system bestaat volgens Newell en Simon uit een verzameling symbolen, en symbolen zijn fysieke patronen. Fysiek betekent echt: inkt op papier, gaatjes in een kaart, spanningen in een chip. Symbolen vormen samen expressies, door Newell en Simon ook symboolstructuren genoemd, zoals de drie symbolen ADA LOVES BO op een rij. En het systeem heeft processen van maken, wijzigen, kopiëren en vernietigen: het systeem maakt nieuwe expressies, verandert expressies, kopieert expressies en haalt expressies weg. Een computer met een programma is zo'n systeem, en op papier ook een mens die geschreven regels volgt.

        **De hypothese.** De kern, in de woorden van Newell en Simon: een physical symbol system heeft de noodzakelijke en voldoende middelen voor algemeen intelligent handelen. Noodzakelijk betekent dat elk systeem met algemene intelligentie bij nader onderzoek een physical symbol system blijkt te zijn. Voldoende betekent dat elk physical symbol system dat groot genoeg is verder georganiseerd kan worden tot algemene intelligentie. Is de hypothese waar, dan is elk intelligent wezen, ook een mens, op een bepaald niveau een symboolsysteem, en kan een computer die groot genoeg is in principe intelligent gemaakt worden. Handelen betekent hier doen in het algemeen, zoals een probleem oplossen of een vraag beantwoorden; reinforcement learning, een later deel van de course, gebruikt het Engelse woord action voor één keuze van een agent. Newell en Simon benadrukten dat dit een empirische hypothese is: een empirische generalisatie en geen theorema. Waarnemingen in de wereld beslissen erover, geen bewijs.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Computationalisme.** De hypothese hoort bij een bredere opvatting. Volgens Michael Rescorla in de Stanford Encyclopedia of Philosophy brengt de vooruitgang van computers de mogelijkheid in beeld dat de geest zelf een rekensysteem is. Deze opvatting heet de computationele theorie van de geest, in het Engels afgekort tot CTM. Computationalisten zijn volgens Rescorla onderzoekers die CTM aanhangen, in elk geval voor bepaalde belangrijke mentale processen. Rescorla noemt de klassieke versie CCTM. CCTM vergelijkt de geest met een **Turingmachine**: een abstract model van een ideaal rekenapparaat met onbeperkt veel tijd en opslagruimte, dat volgens vaste regels symbolen leest en schrijft op een band. Volgens CCTM is de geest letterlijk een rekensysteem. Letterlijk: niet als beeldspraak. Denken zou rekenen zijn, in dezelfde zin waarin je Python-code rekent.

        **De taal van het denken.** Is denken rekenen met symbolen, met welke symbolen denk je dan? Rescorla beschrijft in een ander lemma de hypothese van een taal van het denken, in het Engels afgekort tot LOTH: denken gebeurt in een mentale taal. Vaak heet deze mentale taal Mentalese, en Mentalese lijkt in een paar belangrijke opzichten op gesproken taal: er zijn woorden, en woorden vormen samen zinnen. Het keerpunt was volgens Rescorla het verschijnen van "The Language of Thought" van Jerry Fodor, in 1975. Net als in het Nederlands worden ingewikkelde expressies gebouwd uit eenvoudigere: uit de woorden voor walvis en zoogdier bouw je de gedachte dat walvissen zoogdieren zijn. Een gedachte is in deze opvatting een zin in Mentalese, en denken is rekenen met zulke zinnen.

        **Weinig symbolen, veel gedachten.** De course schrijft gedachten als lijsten van symbolen in hoofdletters, zoals `["ADA", "LOVES", "BO"]`. Zet een grammatica een naam, een relatie en nog een naam op een rij, dan worden een paar symbolen veel gedachten: 1.000 namen en één relatie leveren 999.000 gedachten op. En wie ADA LOVES BO kan bouwen, kan ook BO LOVES ADA bouwen, met dezelfde symbolen in een andere volgorde. Voorstanders van een taal van het denken zien in zulke patronen een teken dat gedachten gebouwd zijn zoals zinnen: het zou vreemd zijn als een geest het ene kan denken en het andere niet.

        **Twijfels.** Niet iedereen is het ermee eens. In *Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later* zag je netwerken van eenvoudige eenheden die leren van voorbeelden, zonder regels die iemand met de hand schreef; connectionisten denken dat veel van het denken zo werkt, in patronen van activiteit en niet in zinnen. In *De Chinese kamer: sterke en zwakke AI* betoogde Searle dat een programma uitvoeren, hoe goed ook, niet genoeg is voor begrip. En kijk wat je `rewrite` straks doet: je `rewrite` wisselt namen, vertaalt naar het Engels en zet er een verzonnen symbool in, zonder te weten wat een symbool betekent.

        **En AI?** Klassieke AI-programma's, zoals de expertsystemen van de jaren tachtig, waren zo ontworpen: als physical symbol systems, met symbolen en regels die mensen schreven. Een moderne chatbot rekent ook, maar met lange lijsten getallen die de chatbot uit data leerde, niet met symbolen die een programmeur koos. Zit er in zo'n systeem iets als een taal van het denken, of laat zo'n systeem zien dat intelligentie geen taal van het denken nodig heeft? Daarover is nog steeds discussie.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **physical symbol system** | FIE-zie-kul SIM-bol SIS-tum | voor Newell en Simon een verzameling symbolen, fysieke patronen, met processen om expressies uit symbolen te maken, te kopiëren, te wijzigen en te vernietigen | `rewrite` |
        | **physical symbol system hypothesis** | FIE-zie-kul SIM-bol SIS-tum hai-PO-thuh-sis | de bewering van Allen Newell en Herbert Simon (1976) dat een systeem dat symbolen volgens regels bewerkt alles heeft wat nodig is voor algemeen intelligent handelen, en dat elk intelligent systeem zo'n systeem is | — |
        | **computationalisme** | kom-pjoe-taa-sjo-naa-LIS-me | de opvatting dat denken een vorm van rekenen is, zodat een geest lijkt op software die op de hersenen draait | — |
        | **taal van het denken** | TAAL van het DEN-ken | de hypothese dat denken gebeurt in een mentale taal, Mentalese, met zinnen die uit woorden gebouwd zijn, zoals in het boek van Jerry Fodor uit 1975 | `thoughts` |
        """),
        L.watch_out("De course schrijft de symbolen in hoofdletters zodat jij de symbolen kunt lezen, maar het systeem leest geen woorden. Voor je `rewrite` zijn `\"LOVES\"` en `\"BLORKS\"` even goed: patronen om te vergelijken en te kopiëren."),
        L.watch_out("De physical symbol system hypothesis is een bewering, geen resultaat: Newell en Simon noemden de hypothese empirisch, dus beslissen waarnemingen erover. Klassieke AI-programma's werkten met symbolen; dat bewijst niet dat ook een geest met symbolen werkt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo bekijk je een systeem als physical symbol system:

    1. Zoek de symbolen: de patronen waar het systeem mee werkt, zoals woorden, getallen of spanningen.
    2. Zoek de expressies: hoe symbolen samen een geheel vormen, zoals ADA LOVES BO.
    3. Zoek de processen: hoe het systeem expressies maakt, kopieert, wijzigt en vernietigt, volgens regels.
    4. Controleer dat de processen alleen naar de vorm van de symbolen kijken, niet naar de betekenis.
    5. Vraag wat de hypothese beweert: dat zo'n systeem, groot genoeg en goed georganiseerd, intelligent kan handelen, en dat elk intelligent systeem op een bepaald niveau zo'n systeem is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.THOUGHT` is een gedachte in de kleine taal van het denken van de course: een lijst van drie symbolen, `["ADA", "LOVES", "BO"]`. `C.THOUGHT[:]` maakt een kopie, een nieuwe lijst met dezelfde symbolen, en `thought[1] = "HELPS"` wijzigt de kopie op index 1. De twee `print`-regels laten het origineel en de kopie zien, en `" ".join(thought)` schrijft de kopie als één tekst. Voer de cel uit.
    """)
    return


@app.cell
def example_copy():
    thought = C.THOUGHT[:]
    thought[1] = "HELPS"
    print(C.THOUGHT)
    print(thought)
    print(" ".join(thought))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het origineel zegt nog steeds `LOVES`: de kopie veranderde, en het origineel niet. Kopiëren en wijzigen zijn twee van de vier processen van Newell en Simon. In Oefening 1 maakt je `rewrite` volgens regels een gewijzigde kopie van een hele gedachte; in Oefening 2 maakt je `thoughts` elke gedachte die een paar symbolen toelaten.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rewrite():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een gedachte herschrijven volgens regels

        `rewrite(expression, rules)` geeft een nieuwe expressie: een kopie van `expression` waarin elk symbool met een regel vervangen is door wat de regel zegt. `rules` is een dictionary: elke key is een symbool, en de waarde bij de key is het nieuwe symbool. `new` begint als lege lijst. De `for` gaat langs elk `symbol` van de `expression`; `if symbol in rules` kijkt of het symbool een regel heeft, en anders voegt `new.append(symbol)` het `symbol` zelf toe. `return new` geeft de nieuwe expressie. Vervang de `...` door wat er komt voor een symbool met een regel: wat de regel voor dit `symbol` zegt.

        De check roept `rewrite(THOUGHT, SWAP)` aan, wat `["BO", "LOVES", "ADA"]` moet geven, en `rewrite(THOUGHT, ENGLISH)`, wat `["Ada", "loves", "Bo"]` moet geven. `THOUGHT`, `SWAP` en `ENGLISH` zijn `C.THOUGHT`, `C.SWAP` en `C.ENGLISH`. Daarna andere expressies en andere regels, waaronder een lege expressie en een lege dictionary met regels. De afbeelding laat de gedachte zien met drie sets regels, en wat je `rewrite` bij elke set geeft.
        """),
        L.task("Voeg bij een symbool met een regel toe wat de regel zegt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rewrite():
    box_rewrite = L.code_box("rewrite", lines=9)
    box_rewrite
    return (box_rewrite,)


@app.cell(hide_code=True)
def check_rewrite(box_rewrite):
    result_rewrite = L.check("rewrite", box_rewrite.value)
    result_rewrite
    return (result_rewrite,)


@app.cell(hide_code=True)
def hints_rewrite():
    L.hints(
        "rewrite",
        [
            "`rules` is een dictionary van elk symbool naar het nieuwe symbool, en `symbol` is het symbool waar de `for` nu is. Hoe haal je de waarde bij een key uit een dictionary? `new.append` voegt deze waarde toe aan `new`.",
            "Reken het eerste geval met de hand na: in `SWAP` is de regel voor `\"ADA\"` het symbool `\"BO\"`, en `\"LOVES\"` heeft geen regel. Wat moet `new` krijgen voor `\"ADA\"`, voor `\"LOVES\"` en voor `\"BO\"`?",
            "`            new.append(___)`",
        ],
        why="`rules[symbol]` is de waarde bij de key `symbol`: het symbool waar dit symbool in verandert. Niets in `rewrite` kijkt naar wat een symbool betekent: `rewrite` wisselt namen, vertaalt naar het Engels en zet er net zo makkelijk BLORKS in. Newell en Simon noemden dit een proces van wijzigen, een van de vier processen van een physical symbol system.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_thoughts():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Veel gedachten uit een paar symbolen

        `thoughts(names, relations)` bouwt elke gedachte van de vorm A R B: een naam, een relatie en een andere naam. `made` begint als lege lijst. De drie `for`-regels gaan langs elke `a` in `names`, elke `r` in `relations` en elke `b` in `names`, en `if a != b` slaat een gedachte als ADA LOVES ADA over, waarin een naam zichzelf tegenkomt. `made.append` voegt een gedachte toe aan `made`, en `return made` geeft de lijst. Vervang de `...` door de gedachte als één tekst: de eerste naam, de relatie en de tweede naam, met een spatie ertussen. Een f-string uit [Tekst: strings](/course/open/py-strings?lang=nl) doet dat.

        De check roept `thoughts(NAMES, RELATIONS)` aan, wat `["ADA LOVES BO", "ADA HELPS BO", "BO LOVES ADA", "BO HELPS ADA"]` moet geven, en `thoughts(["ADA", "BO", "CY"], ["SEES"])`, wat zes gedachten moet geven. `NAMES` en `RELATIONS` zijn `C.NAMES` en `C.RELATIONS`. Daarna andere lijsten, ook lege lijsten en een lijst met één naam. De afbeelding laat als raster zien welke gedachten je `thoughts` uit vier namen bouwt.
        """),
        L.task("Voeg elke gedachte toe als één tekst: naam, relatie, naam."),
    ])
    return


@app.cell(hide_code=True)
def exercise_thoughts():
    box_thoughts = L.code_box("thoughts", lines=9)
    box_thoughts
    return (box_thoughts,)


@app.cell(hide_code=True)
def check_thoughts(box_thoughts):
    result_thoughts = L.check("thoughts", box_thoughts.value)
    result_thoughts
    return (result_thoughts,)


@app.cell(hide_code=True)
def hints_thoughts():
    L.hints(
        "thoughts",
        [
            "`made.append` voegt één tekst toe aan `made`. Een f-string, zoals `f\"Hallo {name}\"`, vult de waarde in van elke naam tussen accolades. Welke drie namen komen tussen accolades, en wat komt ertussen?",
            "Reken het eerste geval met de hand na: met `NAMES` en `RELATIONS` is de eerste gedachte `\"ADA LOVES BO\"`. Welke gedachten volgen, en waarom staat `\"ADA LOVES ADA\"` er niet bij?",
            "`                    made.append(___)`",
        ],
        why="`f\"{a} {r} {b}\"` vult de eerste naam, de relatie en de tweede naam in, met een spatie ertussen. Drie keer `for` en één `if` bouwen elke combinatie: uit 1.000 namen 999.000 gedachten per relatie. In deze zin is een taal van het denken productief: weinig woorden, veel gedachten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_brain():
    mo.md(r"""
    ### Oefening 3. En je hersenen?

    Wat zou de hypothese over mensen zeggen? Gebruik de noodzakelijke helft van de hypothese.
    """)
    return


@app.cell(hide_code=True)
def choice_brain_cell():
    choice_brain = L.choice(
        "brain",
        question="Stel dat de physical symbol system hypothesis waar is. Wat volgt er dan uit voor de hersenen van een mens?",
        options={
            "nothing": "Niets: de hypothese gaat alleen over computers",
            "right": "Op een bepaald niveau van beschrijving zijn de hersenen ook een physical symbol system",
            "words": "Mensen denken in Nederlandse of Engelse woorden, het ene woord na het andere",
            "proof": "Dat bewezen is dat hersenen computers zijn: Newell en Simon leidden de hypothese af als wiskundig theorema",
        },
        correct="right",
        why={
            "right": "Goed: volgens de noodzakelijke helft blijkt elk systeem met algemene intelligentie bij nader onderzoek een physical symbol system te zijn, en mensen hebben algemene intelligentie. Dus zouden hersenen op een bepaald niveau zo'n systeem zijn, zoals een computer zo'n systeem is boven het niveau van de stroompjes. Newell en Simon lieten aan waarnemingen over of de hypothese waar is.",
            "nothing": "De hypothese gaat over elk systeem met algemene intelligentie, niet alleen over computers. Heeft een mens algemene intelligentie?",
            "words": "Is er een taal van het denken, dan is het Mentalese, geen Nederlands of Engels, en nergens staat dat je de zinnen ervan voorbij kunt zien komen. Wat zegt de noodzakelijke helft over elk intelligent systeem?",
            "proof": "Newell en Simon noemden de hypothese een empirische generalisatie en geen theorema: waarnemingen beslissen erover, geen bewijs. Wat zou er volgen als de hypothese waar is?",
        },
    )
    choice_brain
    return (choice_brain,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl) voorspelde je systemen uit de overtuigingen en verlangens die je de systemen toeschreef, en bleef open of er vanbinnen echt iets gelooft. Newell en Simon gaven een antwoord op wat er vanbinnen zou kunnen zitten: symbolen, en processen die met symbolen werken. Je `rewrite` veranderde gedachten volgens regels zonder naar betekenis te kijken, en je `thoughts` bouwde elke gedachte uit een paar symbolen, met een f-string uit [Tekst: strings](/course/open/py-strings?lang=nl). Werken geesten zo? Dat is een empirische vraag, en nog steeds open. In *Smal, algemeen, super: wat AGI betekent en hoe je het zou testen* kijk je naar wat algemene intelligentie voor een machine zou betekenen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_brain, result_rewrite, result_thoughts):
    L.wrap_up(result_rewrite, result_thoughts, choice_brain)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
