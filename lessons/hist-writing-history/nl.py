# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-writing-history. Route: course/route/lessen/mens.yaml. Checks, the claims and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-writing-history", "nl")
    C = L.checks   # de claims voor vijf uitvindingen, de functies van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl) en [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hype():
    quick_hype = L.choice(
        "quick-hype",
        question="Van 1989 tot 2012 drukten Engelse boeken de woorden *artificial intelligence* steeds minder vaak. Wat meet deze reeks?",
        options={
            "money": "Hoeveel geld er naar AI-onderzoek ging",
            "progress": "Hoe snel AI-onderzoek vooruitging",
            "right": "Hoeveel aandacht boeken aan de woorden gaven",
            "winters": "De exacte jaren van de AI-winters, van begin tot eind, zoals historici de winters dateren",
        },
        correct="right",
        why={
            "right": "Een telling van woorden in boeken meet aandacht, geen geld of vooruitgang: in de jaren zeventig bleef de lijn stijgen terwijl het geld voor onderzoek werd gekort. In deze les kijk je naar een andere bron over het verleden: de jaartallen in geschiedenisboeken.",
            "money": "Geld zit niet in de reeks: in de jaren zeventig werd het geld voor AI-onderzoek gekort, terwijl de lijn bleef stijgen. Waar komen de tellingen vandaan? Zie [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl).",
            "progress": "Onderzoek ging door onder andere namen, zoals machine learning, terwijl de woorden daalden. Wat meet een telling van woorden in boeken? Zie [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl).",
            "winters": "De eerste winter zie je bijna niet in de reeks: boeken bleven de woorden in de jaren zeventig drukken. Wat meet een telling van woorden in boeken? Zie [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl).",
        },
    )
    quick_hype
    return (quick_hype,)


@app.cell(hide_code=True)
def quick_check_claim():
    quick_claim = L.choice(
        "quick-claim",
        question="Een persbericht zegt: \"Ons model begrijpt taal beter dan mensen.\" Wat vraag je als eerste?",
        options={
            "right": "Wat is er gemeten, en waartegen?",
            "who": "Wie schreef het persbericht?",
            "size": "Hoe groot is het model?",
            "trust": "Niets: een bedrijf publiceert geen onware claims, dus is het persbericht te vertrouwen zoals het er staat",
        },
        correct="right",
        why={
            "right": "Eerst de meting: welke test, welke score, tegen welke baseline; dan wat de claim meer zegt dan de meting. In deze les vraag je hetzelfde over claims over het verleden: wie was de eerste, en wanneer?",
            "who": "Wie het schreef doet ertoe, maar zegt niet wat er gemeten is. Welke vraag gaat over de meting zelf? Zie [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).",
            "size": "Een groot model kan nog steeds laag scoren op de test die telt. Wat wil je weten over de meting? Zie [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).",
            "trust": "Een persbericht is de kortste en stelligste versie van een claim, en staat het verst van de meting af. Wat controleer je voordat je het gelooft? Zie [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).",
        },
    )
    quick_claim
    return (quick_claim,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Wie vond backpropagation uit? Vraag het aan drie bronnen, en je krijgt misschien drie antwoorden: 1986, 1974 of 1970. Wanneer begon AI: in 1956, in 1950, of nog eerder? Geschiedenis lijkt een lijst feiten, maar iemand koos welke feiten erin komen, welke jaartallen tellen en welke namen we onthouden. In deze les leg je de jaartallen uit verschillende bronnen naast elkaar. Je zoekt uit waarom de jaartallen verschillen, en je leert te vragen wie het verhaal vertelt.

    **Een voorbeeld uit het dagelijks leven.** Vraag aan twee mensen uit een familie wanneer een familietraditie begon. De een noemt het jaar waarin een grootouder ermee begon, de ander een later jaar, toen de hele familie meedeed. Beiden kunnen gelijk hebben: elk telt een ander moment. Wie vertelt het verhaal, en wat telt deze persoon?
    """)
    return


@app.cell(hide_code=True)
def predict_spread():
    guess_spread = L.guess(
        "backprop",
        question="Meerdere mensen vonden of gebruikten backpropagation voordat de methode breed bekend werd. Hoeveel jaar ligt er tussen de vroegste vondst en het paper dat de methode breed bekend maakte?",
        options={
            "none": "Geen: iedereen bedoelt hetzelfde jaar",
            "few": "Ongeveer 5 jaar",
            "right": "Ongeveer 25 jaar",
            "fifty": "Ongeveer 50 jaar, van de eerste computers in de jaren veertig tot de deep learning van de jaren negentig",
        },
        reveal="**Ongeveer 25 jaar: precies 26.** Henry Kelley gebruikte in 1960 een gradiëntmethode van deze soort, Seppo Linnainmaa beschreef de berekening in 1970, Paul Werbos schreef er in 1974 een proefschrift over, en in 1986 maakten Rumelhart, Hinton en Williams de methode breed bekend. De uitvinder hangt af van wat je telt; in deze les zie je waarom.",
    )
    guess_spread
    return (guess_spread,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie vond backpropagation uit?** In 1986 lieten David Rumelhart, Geoffrey Hinton en Ronald Williams in het tijdschrift Nature zien hoe backpropagation netwerken met hidden layers traint, en na dat paper was de methode breed bekend; de les *Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later* vertelt dat verhaal. Maar anderen waren eerder. In 1960 gebruikte de ingenieur Henry Kelley een gradiëntmethode van dezelfde soort om de beste vliegbanen te berekenen, stap voor stap achteruit. In 1970 beschreef de Finse student Seppo Linnainmaa in een masterscriptie over afrondfouten hoe je alle afgeleiden van een lange berekening in één keer achteruit uitrekent: nu heet dat de *reverse mode* van *automatic differentiation*. De scriptie zei niets over neural networks. In 1974 rondde Paul Werbos aan Harvard een proefschrift over de methode af, en in 1981 paste Werbos de methode uitdrukkelijk toe op neural networks. In 1985 publiceerden David Parker en Yann LeCun verwant werk. Wie vond backpropagation nu echt uit? Dat hangt af van wat je telt: de berekening, het gebruik voor neural networks, of het werk waardoor iedereen de methode ging gebruiken.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Waarom bronnen verschillende jaartallen geven.** Vier redenen komen steeds terug.

        1. **Een idee wordt vaker dan één keer gevonden.** Backpropagation werd meerdere keren gevonden, door mensen met niet altijd kennis van elkaars werk.
        2. **Elke stap heeft een eigen datum.** Frank Rosenblatt beschreef het perceptron in 1957 in een rapport van het Cornell Aeronautical Laboratory. In juli 1958 liet de Amerikaanse marine een nabootsing op een IBM 704 aan de pers zien. Een paper volgde in hetzelfde jaar. De Mark I was de machine zelf: in 1959 gebouwd en op 23 juni 1960 voor het eerst in het openbaar getoond. In 1948 schreven Alan Turing en David Champernowne Turochamp, een schaakprogramma dat tijdens het leven van Turing nooit op een computer draaide: in 1952 rekende Turing de zetten met de hand uit, op papier, in een partij tegen een collega.
        3. **Bronnen tellen verschillende dingen.** In november 1951 liet Dietrich Prinz een schaakprogramma draaien op de Ferranti Mark I van de universiteit van Manchester. Het programma kon alleen mat-in-twee-problemen oplossen: een schaakmat in twee zetten vinden. In 1957 speelde het programma van Alex Bernstein op een IBM 704 hele partijen. Was het eerste schaakprogramma dan van 1948, 1951 of 1957? Zo gaat het ook met het eerste AI-programma. Eén geschiedenis rekent het damprogramma van Christopher Strachey (begonnen in mei 1951) en het schaakprogramma van Prinz tot de eerste werkende AI-programma's. De Logic Theorist van Allen Newell, Cliff Shaw en Herbert Simon (klaar in 1956) is weer het eerste AI-programma genoemd.
        4. **Bronnen zijn het oneens over dezelfde gebeurtenis.** De geschiedenis van schaakprogramma's op Wikipedia geeft 1957 voor het programma van Bernstein, en het Computer History Museum geeft 1958. Het voorstel voor de zomerbijeenkomst in Dartmouth draagt de datum 31 augustus 1955, en volgens Wikipedia werd het project op 2 september 1955 formeel voorgesteld.

        **Wanneer begon AI?** De zomerbijeenkomst aan Dartmouth College in 1956 geldt breed als het begin van AI als vakgebied. John McCarthy, Marvin Minsky, Nathaniel Rochester en Claude Shannon schreven het voorstel voor de bijeenkomst in 1955, en dat voorstel gaf het vakgebied de naam. In 1950 vroeg Alan Turing zich af of machines kunnen denken, en sommige tijdlijnen beginnen in 1943, toen Warren McCulloch en Walter Pitts neuronen beschreven als kleine logische schakelingen.

        **Wie de geschiedenis schrijft.** De bekendste geschiedenissen van AI zijn elk ergens vandaan geschreven:

        - Pamela McCorduck, schrijver en docent Engels aan Carnegie Mellon University, schreef "Machines Who Think" (1979; tweede druk 2004). De universiteit betaalde het boek, en McCorduck interviewde veel van de onderzoekers in het boek.
        - Daniel Crevier, hoogleraar techniek in Quebec en oprichter van AI-bedrijven, schreef "AI: The Tumultuous History of the Search for Artificial Intelligence" (1993): een verhaal van hoogtijdagen en ineenstortingen.
        - Margaret Boden, cognitiewetenschapper, schreef "Mind as Machine: A History of Cognitive Science" (2006), in twee delen: AI als één onderdeel van de studie van de geest.
        - Nils Nilsson, 23 jaar onderzoeker bij het AI Center van SRI International en later hoofd van de afdeling informatica van Stanford, schreef "The Quest for Artificial Intelligence" (2009): geschiedenis verteld door een deelnemer.

        Elke schrijver kiest wat in het midden staat, welk werk verteld wordt en wat als AI telt. **Historiografie** is de studie van hoe geschiedenis geschreven wordt: uit welke bronnen, en vanuit welk standpunt.

        **Winnaars en terugblik.** Geschiedenis wordt vaak verteld door wie met de eigen ideeën won, als een rechte weg naar nu. In 1931 bekritiseerde de historicus Herbert Butterfield geschiedschrijving als reis naar een glorieus heden; Butterfield noemde dat whiggistische geschiedschrijving. Het verleden beoordelen met wat we nu weten heet **presentisme**: een programma uit de jaren vijftig uitlachen omdat het naar de maatstaven van nu traag is, of de jaren van regels en symbolen vertellen als een omweg naar deep learning. Mensen in 1958 of 1980 wisten niet wat zou werken; om de keuzes van toen te begrijpen heb je de kennis van toen nodig. En over de eer wordt nog steeds gestreden. In 2015 schreef Jürgen Schmidhuber een overzicht van deep learning. Volgens het overzicht zelf was een van de doelen om de eer te geven aan iedereen met een bijdrage aan de huidige stand van het vak; het overzicht noemde zichzelf niet meer dan een momentopname van een proces dat nog doorgaat.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **historiografie** | his-to-ri-o-gra-FIE | de studie van hoe geschiedenis geschreven wordt: uit welke bronnen, wat er meetelt en wat er wegvalt, en vanuit welk standpunt | |
        | **presentisme** | pree-zen-TIS-muh | het verleden beoordelen met de kennis en waarden van nu, bijvoorbeeld vroege AI-onderzoekers naïef noemen omdat we nu weten welke ideeën werkten | |
        """),
        L.watch_out("Een naam op een idee zegt wie er bekend mee werd, niet altijd wie de eerste was. In 1980 schreef de statisticus Stephen Stigler dat geen wetenschappelijke ontdekking de naam van de oorspronkelijke ontdekker draagt. Stigler noemde de socioloog Robert K. Merton als de eerste ontdekker, dus houdt de wet zichzelf in stand."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Jaartallen uit verschillende bronnen vergelijken:

    1. Verzamel voor één uitvinding elk jaartal uit een bron, met wie of wat bij dat jaartal hoort.
    2. Vraag wat elk jaartal markeert: een idee, een rapport, een paper, een werkende machine, of het moment waarop veel mensen ervan hoorden.
    3. Zoek de vroegste claim, en hoeveel jaar er tussen de vroegste en de laatste ligt.
    4. Vraag wie het verhaal vertelt: een deelnemer, een schrijver met contact met de deelnemers, of een latere historicus.
    5. Lees het verleden met wat mensen toen wisten, niet met wat we nu weten.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.CLAIMS` is een dictionary met vijf uitvindingen als keys, zoals `"chess"` en `"backpropagation"`. De value bij elke key is weer een dictionary: een jaartal voor elke claim, met als key wie of wat bij dat jaartal hoort. De cel neemt de claims voor backpropagation, en print elke naam met het jaartal, en hoeveel jaar eerder dan 1986 de claim kwam. Voer de cel uit.
    """)
    return


@app.cell
def example_claims():
    _dates = C.CLAIMS["backpropagation"]
    for _name in _dates:
        print(_name, _dates[_name], 1986 - _dates[_name])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Vier claims, van 1960 tot 1986: Kelley kwam 26 jaar eerder dan het paper in Nature, Linnainmaa 16 en Werbos 12. In oefening 1 zoek je de vroegste claim voor elke uitvinding; in oefening 2 hoeveel jaar er tussen de vroegste claim en de laatste ligt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_earliest():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De vroegste claim

        `earliest(dates)` krijgt een dictionary zoals in `C.CLAIMS`, met een jaartal voor elke claim. De functie geeft de naam terug van de claim met het vroegste jaartal. Hebben twee claims hetzelfde vroegste jaartal, dan geeft de functie de eerste van de twee. `first` begint als lege tekst, en `year` bij 3000, later dan elk jaartal in de tabel. De loop gaat langs elke `name` in `dates`. Vervang de `...` door een test die waar is als het jaartal van `name` vroeger is dan `year`, zodat `first` en `year` naar deze claim gaan.

        De check roept `earliest({"Strachey": 1951, "Prinz": 1951, "Samuel": 1952})` aan, en dat moet `"Strachey"` geven: Strachey en Prinz hebben allebei 1951, en Strachey komt eerst. Daarna andere dictionaries. De afbeelding laat je functie los op alle vijf uitvindingen.
        """),
        L.task("Schrijf de test die `first` naar een vroegere claim zet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_earliest():
    box_earliest = L.code_box("earliest", lines=9)
    box_earliest
    return (box_earliest,)


@app.cell(hide_code=True)
def check_earliest(box_earliest):
    result_earliest = L.check("earliest", box_earliest.value)
    result_earliest
    return (result_earliest,)


@app.cell(hide_code=True)
def hints_earliest():
    L.hints(
        "earliest",
        [
            "`dates[name]` is het jaartal van de claim `name`, en `year` bevat het vroegste jaartal tot nu toe. De test moet alleen waar zijn als het jaartal van `name` nog vroeger is.",
            "Een vroeger jaartal is een kleiner getal. Welke vergelijking is waar voor 1950 en 1951, en onwaar voor 1951 en 1951, zodat `first` niet verandert bij een latere claim met hetzelfde jaartal?",
            "`        if ___:`",
        ],
        why="`if dates[name] < year:` zet `first` alleen op een claim met een vroeger jaartal dan alle claims tot dan toe, dus laat een latere claim met hetzelfde jaartal `first` staan. Bij backpropagation geeft dat Kelley, 1960.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_spread():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe ver uit elkaar

        `spread(dates)` geeft terug hoeveel jaar er tussen de vroegste en de laatste claim in `dates` ligt. `years` is een lijst van alle jaartallen in `dates`, van vroegst naar laatst: de list comprehension neemt het jaartal van elke `name`, en `sorted` zet de jaartallen op volgorde. Vervang de `...` door het laatste jaartal min het vroegste, allebei uit `years`.

        De check roept `spread({"Bernstein": 1957, "Turing & Champernowne": 1948, "Prinz": 1951, "Shannon": 1950})` aan, en dat moet `9` geven: van 1948 tot 1957. Daarna andere dictionaries. De afbeelding laat je functie los op alle vijf uitvindingen.
        """),
        L.task("Schrijf het laatste jaartal min het vroegste."),
    ])
    return


@app.cell(hide_code=True)
def exercise_spread():
    box_spread = L.code_box("spread", lines=4)
    box_spread
    return (box_spread,)


@app.cell(hide_code=True)
def check_spread(box_spread):
    result_spread = L.check("spread", box_spread.value)
    result_spread
    return (result_spread,)


@app.cell(hide_code=True)
def hints_spread():
    L.hints(
        "spread",
        [
            "`years` staat op volgorde, dus is het vroegste jaartal het eerste item en het laatste jaartal het laatste item. Welke index geeft het eerste item van een lijst, en welke het laatste, hoe lang de lijst ook is?",
            "Neem het laatste jaartal min het vroegste, zodat het antwoord een aantal jaren boven nul is: van 1948 tot 1957 is 9.",
            "`    return ___`",
        ],
        why="`return years[-1] - years[0]` neemt het laatste item van de gesorteerde lijst, het laatste jaartal, min het eerste, het vroegste. Bij backpropagation geeft 1986 min 1960 precies 26.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_presentism():
    mo.md(r"""
    ### Oefening 3. Het verleden lezen

    Vier zinnen over de geschiedenis van AI.
    """)
    return


@app.cell(hide_code=True)
def choice_presentism_cell():
    choice_presentism = L.choice(
        "presentism",
        question="Welke van deze zinnen over de geschiedenis van AI is presentisme?",
        options={
            "dates": "Bronnen geven verschillende jaartallen voor backpropagation, van 1960 tot 1986",
            "right": "Rosenblatt was naïef, want we weten nu dat één layer niet genoeg is",
            "credit": "Werbos beschreef de methode in 1974, en na 1986 was de methode breed bekend",
            "context": "In 1958 hadden weinig mensen ooit een machine iets zien leren, dus klonken grote beloften voor velen mogelijk",
        },
        correct="right",
        why={
            "right": "Dat is presentisme: de zin beoordeelt 1958 met wat later bleek. In 1958 wist nog niemand hoe ver één layer zou komen, en de zin zegt meer over nu dan over Rosenblatt.",
            "dates": "Deze zin geeft alleen weer wat bronnen zeggen, zonder iemand te beoordelen. Welke zin beoordeelt iemand uit het verleden met wat we nu weten?",
            "credit": "Deze zin zet alleen twee gebeurtenissen op volgorde. Welke zin beoordeelt iemand uit het verleden met kennis van later?",
            "context": "Deze zin leest 1958 met wat mensen in 1958 wisten: het omgekeerde van presentisme. Welke zin gebruikt de kennis van nu om het verleden te beoordelen?",
        },
    )
    choice_presentism
    return (choice_presentism,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Hype, winters en bubbels](/course/open/hist-hype-cycles?lang=nl) mat je golven van belofte en teleurstelling; in deze les vroeg je wie zo'n geschiedenis vertelt, en waarom de jaartallen erin verschillen. Ook voor het verleden werken de vragen van [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl): wat markeert dit jaartal, en wie zegt dat? De volgende les is *Ideeën uit de Lage Landen: kortste paden, mieren en probabilistische logica*: daar leer je drie ideeën uit Nederland en België kennen, alle drie in gebruik in AI.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_presentism, result_earliest, result_spread):
    L.wrap_up(result_earliest, result_spread, choice_presentism)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
