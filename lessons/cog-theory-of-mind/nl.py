# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-theory-of-mind. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-theory-of-mind", "nl")
    C = L.checks   # the made-up stories and record of looks, believes and joint, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl) en [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_zone():
    quick_zone = L.choice(
        "quick-zone",
        question="Een kind kan een puzzel van 20 stukjes afmaken met hulp van een volwassene, maar nog niet alleen. Waar ligt de puzzel, in de termen van Vygotski?",
        options={
            "stage": "In het sensomotorische stadium",
            "right": "In de zone van naaste ontwikkeling",
            "core": "In core knowledge",
            "anotb": "In de A-niet-B-fout, want het kind zoekt elk stukje steeds op de oude plek",
        },
        correct="right",
        why={
            "right": "Goed: tussen wat een kind alleen kan en wat het kind met hulp kan. In deze les zie je wanneer kinderen gaan begrijpen dat anderen iets kunnen geloven wat niet klopt.",
            "stage": "Het sensomotorische stadium is het eerste van de vier stadia van Piaget; het stadium zegt niets over hulp. Welk idee gaat over de ruimte tussen alleen en met hulp? Zie [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl).",
            "core": "Core knowledge is een klein stel basissystemen die baby's al vroeg lijken te hebben, niet wat hulp toevoegt. Welk idee gaat over de ruimte tussen alleen en met hulp? Zie [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl).",
            "anotb": "De A-niet-B-fout is een baby die op de oude verstopplek zoekt; hier gaat het om wat hulp mogelijk maakt. Welk idee gaat over de ruimte tussen alleen en met hulp? Zie [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl).",
        },
    )
    quick_zone
    return (quick_zone,)


@app.cell(hide_code=True)
def quick_check_stance():
    quick_stance = L.choice(
        "quick-stance",
        question="Met de intentional stance schrijf je een schaakprogramma overtuigingen en een verlangen toe: het programma wil winnen, en gelooft dat één zet meteen wint. Wat voorspel je?",
        options={
            "random": "Een willekeurige zet",
            "code": "Niets, tot je de code gelezen hebt",
            "right": "Het speelt de zet die wint",
            "people": "Niets, want alleen mensen hebben overtuigingen, dus geldt de stance niet voor een programma",
        },
        correct="right",
        why={
            "right": "Goed: van overtuigingen en een verlangen naar een voorspelling. In deze les voorspel je mensen op dezelfde manier, ook als wat iemand gelooft niet klopt.",
            "random": "Een rationele speler met deze overtuiging en dit verlangen kiest niet zomaar een zet. Wat zou een rationele speler doen? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "code": "De code lezen is de design stance, of zelfs de physical stance. Wat gebruikt de intentional stance in plaats daarvan? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
            "people": "De stance van Dennett werkt net zo goed voor mensen, schaakprogramma's en chatbots: de stance wordt beoordeeld op de voorspellingen. Wat voorspelt de stance hier? Zie [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).",
        },
    )
    quick_stance
    return (quick_stance,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Om met andere mensen samen te werken, hou je bij wat anderen weten. Heeft een collega een bericht gemist, dan werkt de collega nog met het oude plan, en dat kun je voorspellen, want je weet wat de collega gelooft, ook al klopt het niet. Psychologen noemen dit vermogen theory of mind, en testen het met een kort verhaal over twee personages, Sally en Anne. In deze les zie je wat theory of mind is, hoe de false-belief task het test, twee opvattingen over hoe mensen het doen, en gedeelde aandacht, iets wat veel eerder komt. Met Python schrijf je een model van wat elke persoon in een verhaal gelooft, en tel je momenten van gedeelde aandacht in een verzonnen verslag van blikken.

    **Een voorbeeld uit het dagelijks leven.** Terwijl een huisgenoot weg is, verplaats je de paraplu van de gang naar een kast in de keuken. Komt de huisgenoot thuis, dan weet je waar de huisgenoot eerst gaat zoeken: in de gang.
    """)
    return


@app.cell(hide_code=True)
def predict_ages():
    guess_ages = L.guess(
        "ages",
        question="Kinderen van 3 en kinderen van 5 horen het verhaal: Sally legt een knikker in een mand en gaat weg, Anne verplaatst de knikker naar een doos, en Sally komt terug. Wie zegt dat Sally in de mand gaat zoeken? Antwoord voordat je verder leest.",
        options={
            "right": "Vooral de kinderen van 5",
            "both": "Beide leeftijden",
            "three": "Vooral de kinderen van 3",
            "none": "Geen van beide, want kinderen begrijpen pas vanaf ongeveer 7 jaar wat anderen geloven",
        },
        reveal="**Vooral de kinderen van 5.** De cognitiewetenschapper Rebecca Saxe schreef in 2008 dat volwassenen de mand zeggen, en dat kinderen van 5 het net zo zien en de false-belief task moeiteloos doen. Kinderen van 3 doen dat niet. Volgens Saxe wijzen deze resultaten erop dat de theory of mind van kinderen zich tussen 3 en 5 jaar nog ontwikkelt.",
    )
    guess_ages
    return (guess_ages,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Theory of mind.** Mensen verklaren en voorspellen wat anderen doen uit wat anderen geloven en willen. Rebecca Saxe noemt het begrijpen van anderen, door af te leiden en te beredeneren wat er in iemands geest omgaat, de theory of mind. De naam zegt theorie, maar het debat hieronder gaat juist over de vraag of het een theorie is.

        **De false-belief task.** Volgens Saxe is de false-belief task in de cognitiewetenschap de meest gebruikte maat voor theory of mind. Eén versie is de Sally-Anne-test, volgens de Engelstalige Wikipedia gebruikt in de ontwikkelingspsychologie om te meten of iemand anderen onjuiste overtuigingen kan toeschrijven, en gebaseerd op het eerdere onderzoek van Wimmer en Perner (1983). Sally legt een knikker in een mand en gaat weg; Anne verplaatst de knikker naar een doos; Sally komt terug. Waar gaat Sally zoeken? Voor het goede antwoord moet een kind de overtuiging van Sally gescheiden houden van de plek waar de knikker echt is. In 1985 vroegen Baron-Cohen, Leslie en Frith in het tijdschrift *Cognition* of het autistische kind een theory of mind heeft. Van 27 kinderen zonder klinische diagnose antwoordden er 23 goed (85%), van 14 kinderen met het syndroom van Down 12 (86%), en van 20 autistische kinderen 4 (20%). Later onderzoek is voorzichtiger: volgens Wikipedia twijfelen wetenschappers steeds meer aan het belang van de theory-of-mind-hypothese van autisme. En Saxe waarschuwt dat een kind dat zakt voor de false-belief task niet zonder twijfel een specifieke achterstand in theory of mind heeft. Een mislukte test kan andere oorzaken hebben.

        **Twee opvattingen.** Hoe doen mensen het? Eén antwoord, in de Stanford Encyclopedia of Philosophy: meestal stellen mensen zich de overtuigingen van anderen voor door deze in de eigen geest na te bootsen. Deze simulatietheorie ontstond in 1986, met teksten van Gordon en van Heal. De grootste concurrent is de theorie-theorie, met Gopnik en Wellman (1992) als een van de bronnen: de opvatting dat een stille, onuitgesproken psychologische theorie ten grondslag ligt aan het vermogen om over de overtuigingen van anderen te redeneren. Gevraagd waar Sally gaat zoeken, stelt iemand met de simulatietheorie zich voor Sally te zijn; iemand met de theorie-theorie past een regel toe, zoals: mensen zoeken waar mensen denken dat iets ligt. In Oefening 1 schrijf je zo'n regel als code.

        **Gedeelde aandacht.** Al rond de eerste verjaardag, jaren eerder dan de false-belief task, delen kinderen aandacht. Tomasello en Carpenter schrijven in een paper uit 2007 dat gedeelde aandacht meer is dan twee mensen die tegelijk hetzelfde ervaren: de twee ervaren tegelijk hetzelfde en weten dit samen. Gedeelde aandacht hoort bij wat de auteurs shared intentionality noemen, soms ook we-intentionaliteit genoemd; de basisvaardigheden en de motivatie ontstaan meestal rond de eerste verjaardag, en baby's van 9 maanden beginnen de aandacht van anderen al op voorwerpen te richten. In vergelijkingen met chimpansees zagen de auteurs bij het delen van aandacht bijna geen relevant gedrag. De conclusie: wat het menselijk denken anders maakt, is niet meer individuele hersenkracht, maar het vermogen van mensen om te leren via andere personen en de dingen van anderen. In Oefening 2 tel je gedeelde aandacht in een verzonnen verslag van blikken.

        **En language models?** Volgens de Engelstalige Wikipedia-pagina over de Sally-Anne-test halen frontier models nu geregeld klassieke false-belief tasks zoals de Sally-Anne-test. Laat dat een theory of mind zien? Dat is een andere vraag. Het verhaal van Sally en Anne staat in veel versies op internet, dus kan een geslaagde test ook komen van tekst over het verhaal; en net als bij een kind dat zakt, laat een score alleen niet zien wat er vanbinnen gebeurt. Dat is het probleem van andere geesten uit [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl).

        De afbeelding toont het verhaal, en gedeelde aandacht:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        1 en 2: de knikker gaat in de mand terwijl Sally en Anne allebei kijken, en daarna in de doos terwijl alleen Anne kijkt. 3: Sally zoekt in de mand, waar Sally de knikker het laatst zag. Gedeelde aandacht: een baby en een ouder kijken naar hetzelfde speeltje, en naar elkaar.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **theory of mind** | THIE-e-rie of MAJND | het vermogen om te begrijpen dat anderen eigen overtuigingen, wensen en bedoelingen hebben, anders dan de jouwe en anders dan de werkelijkheid, en om daarmee te voorspellen wat anderen gaan doen | `believes(events, person)` |
        | **false-belief task** | FOLS bie-LIEF TAASK | een test van theory of mind: Sally legt een knikker in een mand en gaat weg, Anne legt de knikker in een doos, en het kind krijgt de vraag waar Sally zal zoeken; wie "in de mand" antwoordt, begrijpt dat een ander iets kan geloven wat niet klopt | `believes(events, "Sally")` |
        | **gedeelde aandacht** | ge-DEEL-de AAN-dacht | twee mensen die op hetzelfde letten en weten dat de ander dat ook doet, bijvoorbeeld als een baby de blik van een ouder volgt naar een speeltje en weer terugkijkt | `joint(moments)` |
        """),
        L.watch_out("`believes` is een model van het verhaal, niet van een geest: de functie volgt alleen wie welke verplaatsing zag, en laat alles weg wat iemand kan raden, horen of vergeten."),
        L.watch_out("Een telling van `joint` hangt af van de codeerregel: de regel in deze les is verzonnen, en een andere regel telt andere momenten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vindt het model wat één persoon gelooft over de knikker:

    1. Begin met `"?"`: de persoon heeft de knikker nog nergens heen zien gaan.
    2. Neem de verplaatsingen op volgorde.
    3. Zag de persoon een verplaatsing, dan denkt de persoon nu dat de knikker op de nieuwe plek is.
    4. Zag de persoon een verplaatsing niet, dan verandert er niets aan wat de persoon denkt.
    5. Na de laatste verplaatsing zoekt de persoon op deze plek.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 en 4 voor het verhaal van Sally en Anne. Elke verplaatsing is een dictionary, zoals in [Dictionaries](/course/open/py-dicts?lang=nl), met de plek onder `"to"` en iedereen die de verplaatsing zag onder `"seen_by"`; `in` vraagt of een naam in een lijst staat. Voer de cel uit.
    """)
    return


@app.cell
def example_story():
    story = [{"to": "basket", "seen_by": ["Sally", "Anne"]}, {"to": "box", "seen_by": ["Anne"]}]
    print("Sally" in story[0]["seen_by"], "Sally" in story[1]["seen_by"])
    print("Anne" in story[0]["seen_by"], "Anne" in story[1]["seen_by"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Sally zag de eerste verplaatsing, in de mand, maar niet de tweede, `True False`: Sally denkt nog steeds dat de knikker in de mand ligt, en zoekt daar. Anne zag beide verplaatsingen, `True True`, en denkt aan de doos, waar de knikker echt is. De overtuiging van Sally klopt niet; een kind met het antwoord mand houdt deze overtuiging gescheiden van de werkelijkheid. In Oefening 1 schrijf je dit voor elk verhaal en elke persoon; in Oefening 2 tel je momenten van gedeelde aandacht.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_believes():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Waar zoekt iedereen?

        `believes(events, person)` krijgt een lijst verplaatsingen, `events`, en een naam, `person`. Elke verplaatsing `event` is een dictionary met de plek waar de knikker heen gaat onder `"to"`, en de lijst van iedereen die de verplaatsing zag onder `"seen_by"`. `place` begint bij `"?"`, de loop `for event in events` neemt de verplaatsingen op volgorde, `place = event["to"]` neemt de nieuwe plek, en `return place` geeft waar `person` denkt dat de knikker is. Vervang de `...` door de test voor een verplaatsing die `person` zag.

        De check roept `believes([{"to": "basket", "seen_by": ["Sally", "Anne"]}, {"to": "box", "seen_by": ["Anne"]}], "Sally")` aan, het verhaal van Sally en Anne, en dat moet `"basket"` geven. Daarna `believes([{"to": "box", "seen_by": ["Sally"]}, {"to": "bag", "seen_by": ["Sally", "Anne"]}], "Sally")`, dat `"bag"` moet geven, en `believes([{"to": "basket", "seen_by": ["Anne"]}], "Sally")`, dat `"?"` moet geven, want Sally zag geen enkele verplaatsing. Daarna andere verhalen en andere personen.
        """),
        L.task("Schrijf de test voor een verplaatsing die `person` zag."),
    ])
    return


@app.cell(hide_code=True)
def exercise_believes():
    box_believes = L.code_box("believes", lines=7)
    box_believes
    return (box_believes,)


@app.cell(hide_code=True)
def check_believes(box_believes):
    result_believes = L.check("believes", box_believes.value)
    result_believes
    return (result_believes,)


@app.cell(hide_code=True)
def hints_believes():
    L.hints(
        "believes",
        [
            "`event[\"seen_by\"]` is de lijst van iedereen die de verplaatsing `event` zag, en `person` is de naam waar de aanroep naar vraagt. `in` vraagt of een waarde in een lijst staat: de test is of `person` in deze lijst staat.",
            "Reken na met `believes([{\"to\": \"basket\", \"seen_by\": [\"Sally\", \"Anne\"]}, {\"to\": \"box\", \"seen_by\": [\"Anne\"]}], \"Sally\")`: Sally zag de verplaatsing naar de mand, dus wordt `place` gelijk aan `\"basket\"`; Sally zag de verplaatsing naar de doos niet, dus blijft `place` gelijk. De check verwacht `\"basket\"`.",
            "`        if ___:`",
        ],
        why="`person in event[\"seen_by\"]` is alleen waar voor een verplaatsing die `person` zag: elke persoon volgt alleen de geziene verplaatsingen, dus blijft een overtuiging achter als de knikker ongezien verhuist.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_joint():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Samen kijken

        Gedeelde aandacht tellen in een video kan alleen met een regel voor wat telt. Deze oefening gebruikt een codeerregel die voor de les verzonnen is: een moment telt als de baby en de ouder naar hetzelfde kijken, en de baby direct daarna terugkijkt naar de ouder. In de regel staat de blik terug voor het samen weten.

        `joint(moments)` krijgt een lijst momenten, `moments`, op volgorde. Elk moment is een dictionary met waar de baby naar kijkt onder `"baby"`, en waar de ouder naar kijkt onder `"parent"`, zoals `"toy"`, of `"parent"` en `"baby"` voor een blik naar de ander. `count` begint bij 0, de loop `for k in range(len(moments) - 1)` gaat langs elk moment met een volgend moment, `now` is moment `k`, en `count = count + 1` telt het moment. De eerste test staat er al: `now["baby"] == now["parent"]`. Vervang de `...` door de tweede: in het volgende moment kijkt de baby naar de ouder.

        De check roept `joint([{"baby": "toy", "parent": "toy"}, {"baby": "parent", "parent": "toy"}])` aan, en dat moet `1` geven: beiden kijken naar het speeltje, daarna kijkt de baby naar de ouder. Daarna `joint([{"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "ball"}, {"baby": "cup", "parent": "cup"}])`, dat `1` moet geven, en `joint([{"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "ball"}, {"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "baby"}])`, dat `2` moet geven. Daarna andere verslagen.
        """),
        L.task("Schrijf de tweede test: in het volgende moment kijkt de baby naar de ouder."),
    ])
    return


@app.cell(hide_code=True)
def exercise_joint():
    box_joint = L.code_box("joint", lines=8)
    box_joint
    return (box_joint,)


@app.cell(hide_code=True)
def check_joint(box_joint):
    result_joint = L.check("joint", box_joint.value)
    result_joint
    return (result_joint,)


@app.cell(hide_code=True)
def hints_joint():
    L.hints(
        "joint",
        [
            "`now` is het moment `moments[k]`, en het volgende moment staat één plek verder in `moments`, op `k + 1`. Een moment is een dictionary: `\"baby\"` zegt waar de baby naar kijkt. De test vraagt of deze blik, in het volgende moment, `\"parent\"` is.",
            "Reken na met `joint([{\"baby\": \"toy\", \"parent\": \"toy\"}, {\"baby\": \"parent\", \"parent\": \"toy\"}])`: in moment 0 kijken beiden naar het speeltje, en in moment 1 kijkt de baby naar de ouder, dus telt moment 0. De check verwacht `1`.",
            "`        if now[\"baby\"] == now[\"parent\"] and ___:`",
        ],
        why="`moments[k + 1][\"baby\"] == \"parent\"` vraagt of de baby direct na de gedeelde blik naar de ouder kijkt; samen met de eerste test telt een moment alleen als beiden naar hetzelfde kijken en de baby daarna bij de ouder checkt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Twee opvattingen

    Gebruik wat je weet over de twee opvattingen over theory of mind.
    """)
    return


@app.cell(hide_code=True)
def choice_which_cell():
    choice_which = L.choice(
        "which",
        question="Je leest het verhaal van Sally en Anne, stelt je voor dat je Sally bent, en vraagt je af waar je zou zoeken. Welk idee past bij wat je doet?",
        options={
            "theory": "De theorie-theorie",
            "right": "De simulatietheorie",
            "design": "De design stance",
            "joint": "Gedeelde aandacht, want Sally en jij kijken naar dezelfde mand en weten dat allebei",
        },
        correct="right",
        why={
            "right": "Goed: je laat de geest van Sally in je eigen geest draaien, met de overtuigingen van Sally in plaats van de jouwe. Wat zou iemand met de theorie-theorie gebruiken?",
            "theory": "De theorie-theorie werkt met een stille theorie over geesten, een regel zoals: mensen zoeken waar mensen denken dat iets ligt. Hier verplaats je je in Sally: welke opvatting is dat?",
            "design": "De design stance voorspelt een systeem uit waarvoor het systeem gebouwd is, zoals een wekker. Sally heeft overtuigingen en verlangens: welke opvatting zet je op de plek van Sally?",
            "joint": "Gedeelde aandacht is twee mensen die tegelijk op hetzelfde letten en dat weten; jij zit niet eens in het verhaal. Welke opvatting laat je je voorstellen dat je Sally bent?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl) zag je wat baby's al vroeg lijken te weten; hier zag je wat later komt: tussen 3 en 5 jaar gaan kinderen begrijpen dat anderen iets kunnen geloven wat niet klopt. In [Een geest toeschrijven: intentionaliteit en de intentional stance](/course/open/phil-intentional-stance?lang=nl) gaf je een systeem overtuigingen en een verlangen, en voorspelde je daaruit wat het systeem deed; jouw `believes` houdt per persoon een overtuiging bij, en een onjuiste overtuiging leidt naar de verkeerde plek. Elke verplaatsing in je verhalen was een dictionary, zoals in [Dictionaries](/course/open/py-dicts?lang=nl). In *Denken met lichaam en wereld: 4E-cognitie* kijk je naar denken dat het lichaam en de wereld eromheen gebruikt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_believes, result_joint):
    L.wrap_up(result_believes, result_joint, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
