# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-ironies-of-automation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-ironies-of-automation", "nl")
    C = L.checks   # left_over en in_time, de verzonnen taken en overnametijden, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_veto():
    quick_veto = L.choice(
        "quick-veto",
        question="Een AI-systeem werkt op niveau 6. Het stelt voor om een betaling te blokkeren, en de analist bekijkt het voorstel niet op tijd. Wat gebeurt er met de betaling?",
        options={
            "consent": "De betaling gaat door, want op niveau 6 gebeurt er niets zonder akkoord van de analist",
            "right": "De betaling wordt geblokkeerd, want niemand maakte op tijd bezwaar",
            "wait": "De betaling wacht tot de analist kijkt",
            "again": "Het systeem vraagt het opnieuw",
        },
        correct="right",
        why={
            "right": "Goed: op niveau 6 handelt het systeem, tenzij iemand op tijd bezwaar maakt. Een voorstel dat niemand bekijkt gaat dus door. In deze les gaat het om wat dat doet met de mens die moet kijken: kan iemand elk voorstel bekijken, de hele dag?",
            "consent": "Zonder akkoord gebeurt er niets op niveau 5. Wat gebeurt er op niveau 6 met een voorstel dat niemand op tijd bekijkt? Zie [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl).",
            "wait": "Op niveau 6 krijgt de analist een beperkte tijd om bezwaar te maken. Wat gebeurt er als de tijd om is? Zie [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl).",
            "again": "Op niveau 6 doet het systeem één voorstel en handelt het als niemand op tijd bezwaar maakt. Wat doet het systeem met de betaling? Zie [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl).",
        },
    )
    quick_veto
    return (quick_veto,)


@app.cell(hide_code=True)
def quick_check_axes():
    quick_axes = L.choice(
        "quick-axes",
        question="Waar staat een goed ontworpen lift op de twee assen van Shneiderman?",
        options={
            "airbag": "Veel automatisering en weinig controle door de mens, zoals een airbag die uit zichzelf afgaat",
            "right": "Veel automatisering en veel controle door de mens",
            "clock": "Weinig op allebei",
            "bicycle": "Weinig automatisering en veel controle door de mens",
        },
        correct="right",
        why={
            "right": "Goed: de lift doet het meeste werk, en je kunt nog steeds de deuren openhouden, een verdieping kiezen of alarm slaan. In deze les zie je dat veel automatisering de rol van de mens niet kleiner maakt, maar soms wel moeilijker. Wat blijft er voor jou te doen als de lift vastzit?",
            "airbag": "Een airbag handelt vanzelf, zonder inspraak van de mens. Wat kun je in een lift nog zelf doen? Zie [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl).",
            "clock": "Een klok doet weinig en laat je weinig doen. Hoeveel doet een lift zelf, en hoeveel kun je nog zelf bepalen? Zie [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl).",
            "bicycle": "Op een fiets doe je het werk zelf. Wie sluit in een lift de deuren en kiest de snelheid? Zie [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl).",
        },
    )
    quick_axes
    return (quick_axes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Steeds meer systemen doen een taak zelf en laten een mens meekijken: een auto die zelf rijdt op de snelweg, een systeem dat code schrijft en een ontwikkelaar laat goedkeuren, een systeem dat betalingen aanmerkt. Het idee is dat de mens minder te doen heeft en minder fouten maakt. Lisanne Bainbridge (1983) betoogde in een kort paper dat automatisering de problemen met de menselijke operator eerder groter maakt dan wegneemt, en noemde dat de ironieën van automatisering. In [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl) koos je hoeveel een systeem zelf doet. Hier is de vraag wat deze keuze overlaat aan de mens die meekijkt.

    **Een voorbeeld uit het dagelijks leven.** Je rijdt een keer of twaalf naar het huis van een vriend, met een navigatie-app die elke afslag noemt. Dan valt de app halverwege uit, en je merkt dat je de weg niet weet, en zelfs niet waar je bent: je hoefde het nooit bij te houden. De app deed elke dag het makkelijke deel. Het moeilijke deel blijft voor jou: de weg vinden zonder app, op de ene dag dat de app het niet doet.
    """)
    return


@app.cell(hide_code=True)
def predict_takeover():
    guess_takeover = L.guess(
        "takeover",
        question="Alexander Eriksson en Neville Stanton (2017) lieten 26 bestuurders in een rijsimulator plaatsnemen, in een auto die zelf reed met 70 mijl per uur (113 km/u). Op willekeurige momenten vroeg de auto de bestuurder om de besturing terug te nemen, zonder noodgeval en zonder haast. Hoeveel tijd hadden de bestuurders nodig? Antwoord voordat je verder leest.",
        options={
            "fast": "Tussen 1 en 3 seconden, allemaal",
            "seven": "Allemaal minder dan 7 seconden, zelfs tijdens het lezen van een krant",
            "right": "Tussen 1,9 en 25,7 seconden, afhankelijk van de bestuurder",
            "minute": "Meer dan een minuut per persoon",
        },
        reveal="**Tussen 1,9 en 25,7 seconden.** Volgens Eriksson in een persbericht laat zo'n grote spreiding zien hoe verschillend bestuurders zich gedragen, en hoe verschillend de omstandigheden zijn. Bestuurders die een krant lazen reageerden trager, en met meer spreiding, dan bestuurders die naar de weg keken. Volgens Eriksson kan een te korte tijd, zoals zeven seconden, bestuurders beletten om goed te reageren. Het gaat volgens Eriksson niet alleen om de gemiddelde tijd, maar vooral om de hele spreiding van de overnametijden.",
    )
    guess_takeover
    return (guess_takeover,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Ironieën.** Bainbridge geeft in het paper een definitie van ironie: een samenloop van omstandigheden met een uitkomst die precies het omgekeerde is van wat je zou verwachten. Van automatisering verwacht je dat het mensen werk uit handen neemt. Toch wijst Bainbridge op de ironie dat de bijdrage van de menselijke operator belangrijker kan worden naarmate een regelsysteem geavanceerder is. Ontwerpers automatiseren wat te automatiseren valt, en laten de mens de taken over waarvoor de ontwerper geen manier van automatiseren kon bedenken: soms een willekeurige verzameling taken. De makkelijke taken van elke dag gaan naar het systeem; de zeldzame en moeilijke blijven bij de mens, en de mens doet deze taken nu minder vaak, zoals in *Een vaardigheid kwijtraken aan de machine*. Dat zijn de **ironieën van automatisering**: de manieren waarop het automatiseren van een taak het overgebleven werk van mensen belangrijker en moeilijker maakt in plaats van makkelijker, zoals uren naar een systeem kijken en het in een paar seconden overnemen als het systeem faalt.

        **Alleen meekijken.** Meekijken is een taak op zich, en een moeilijke. Volgens Bainbridge kan zelfs een zeer gemotiveerd mens niet langer dan ongeveer een half uur goed blijven opletten bij een bron waarop weinig gebeurt. Een mens kan ook niet controleren, terwijl het gebeurt, of een computer de eigen regels goed volgt. Volgens Bainbridge heeft de mens die moet toekijken een onmogelijke taak gekregen. Een mens die alleen meekijkt raakt ook het overzicht kwijt. Operators in fabrieken waar mensen alles met de hand bestuurden kwamen volgens Bainbridge een kwartier tot een half uur voor het begin van de dienst al de controlekamer in. Nadine Sarter en David Woods (1993) schrijven dat automatisering de piloot buitenspel kan zetten, waardoor de piloot minder goed weet wat het systeem doet. Dat is **out of the loop**: de situatie van een mens die niet meer meedoet aan een taak die een systeem zelf doet, en daardoor het overzicht kwijtraakt van wat er gebeurt en de vaardigheid om de taak te doen, zodat overnemen traag gaat en snel fout.

        **Modi.** Veel geautomatiseerde systemen hebben modi: dezelfde knop of dezelfde invoer doet in elke modus iets anders. Het systeem kan ook zelf van modus wisselen, schrijven Sarter en Woods: bijvoorbeeld als een vliegtuig een ingestelde hoogte bereikt. Anthony Andre en Asaf Degani (1997) beschrijven een voorval met een auto waarin niets liet zien dat de cruise control aanstond en ingeschakeld was. Earl Wiener (1989) hield een enquête onder piloten van de Boeing 757. Volgens de samenvatting van Sarter en Woods zei ongeveer 55% van de piloten nog steeds verrast te worden door de automatisering, en begreep ongeveer 20% niet alle modi. Zonder overzicht en zonder kennis van de modus kan een mens niet zien wat het systeem gaat doen.

        **Overnemen.** Sommige auto's kunnen zelf rijden op de snelweg, en geven de besturing terug aan de bestuurder bij een situatie die de auto niet aankan, zoals het eind van de snelweg. De auto stuurt dan een **overnameverzoek**: een signaal van een geautomatiseerd systeem, zoals een auto die zelf rijdt, dat een mens binnen een vaste tijd de controle moet terugnemen. Deze vaste tijd heet de beschikbare tijd. Daarin moet een bestuurder die het overzicht kwijt was zien wat er gebeurt, de modus achterhalen en handelen. In de conclusie komt Bainbridge hierop terug: mensen zonder tijdsdruk kunnen indrukwekkend goed problemen oplossen, maar onder tijdsdruk gaat het mensen minder goed af.

        De afbeelding laat zien wat de mens overhoudt, en een overnameverzoek.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Bovenaan neemt het systeem de makkelijke taken, en houdt de mens de moeilijkste over. Onderaan hadden de bestuurders van Eriksson en Stanton 1,9 tot 25,7 seconden nodig, en een beschikbare tijd van 7 seconden is voor een deel van de bestuurders te kort.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **ironieën van automatisering** | ie-roo-NIE-jun van oo-too-maa-tie-SEE-ring | de manieren waarop het automatiseren van een taak het overgebleven werk van mensen belangrijker en moeilijker maakt in plaats van makkelijker, zoals uren naar een systeem kijken en het in een paar seconden overnemen als het systeem faalt | `left_over` |
        | **out of the loop** | aut-of-de-LOEP | de situatie van een mens die niet meer meedoet aan een taak die een systeem zelf doet, en daardoor het overzicht kwijtraakt van wat er gebeurt en de vaardigheid om de taak te doen, zodat overnemen traag gaat en snel fout | `times` |
        | **overnameverzoek** | OO-vur-naa-mu-vur-zoek | een signaal van een geautomatiseerd systeem, zoals een auto die zelf rijdt, dat een mens binnen een vaste tijd de controle moet terugnemen | `in_time`, `lead` |
        """),
        L.watch_out("De course heeft de 20 taken met elk een moeilijkheid en de overnametijden van de 26 bestuurders verzonnen; alleen de kortste en de langste tijd, 1,9 en 25,7 seconden, komen van Eriksson en Stanton (2017). Een echte taak heeft niet één getal voor de moeilijkheid."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om de mens in staat te houden het over te nemen:

    1. Maak een lijst van de taken die het systeem aan mensen overlaat, en vraag je af welke zeldzaam en moeilijk zijn.
    2. Laat mensen deze taken oefenen: een oplossing van Bainbridge is om de operator in elke dienst even met de hand te laten besturen, en een andere is oefenen in een simulator.
    3. Laat zien wat het systeem doet en in welke modus, en maak elke wisseling van modus duidelijk.
    4. Stem de beschikbare tijd van een overnameverzoek af op de trage kant van de spreiding tussen mensen, niet op het gemiddelde.
    5. Tel, zoals in de oefeningen, wat er overblijft voor mensen en wie op tijd is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Eriksson en Stanton vonden een grote spreiding in overnametijden. Neem vijf verzonnen bestuurders: `times` bevat de seconden die elke bestuurder nodig heeft om het over te nemen. `times.mean()` geeft het gemiddelde, en `times > times.mean()` geeft een `True` voor elke bestuurder die langer nodig heeft. Voer de cel uit.
    """)
    return


@app.cell
def example_takeover():
    import numpy as np

    times = np.array([2.1, 3.4, 2.8, 15.0, 4.2])
    print(times.mean())
    print(times > times.mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het gemiddelde is 5,5 seconden, en 1 van de 5 bestuurders heeft 15,0 seconden nodig. Deze bestuurder is te laat als de beschikbare tijd het gemiddelde is: 5,5 seconden. In Oefening 1 reken je uit wat een systeem aan de mens overlaat, met een vergelijking zoals deze. In Oefening 2 reken je uit welk deel van de bestuurders het op tijd overneemt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_left_over():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat de mens overhoudt

        `left_over(difficulty, limit)` geeft de gemiddelde moeilijkheid van de taken die een systeem aan de mens overlaat. `difficulty` bevat een getal voor elke taak, van makkelijk tot moeilijk, in willekeurige volgorde; het systeem doet elke taak tot en met `limit`, en laat de moeilijkere over. Na `import numpy as np` maakt `np.array` van `difficulty` de array `d`. Vervang de `...`.

        De check roept `left_over([1, 2, 3, 4, 5, 6], 3)` aan, en dat moet `5.0` geven: het systeem doet de taken 1, 2 en 3, en de mens krijgt 4, 5 en 6. Daarna `left_over([1, 2, 3, 4], 1)`, dat `3.0` moet geven, en `left_over([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 7)`, dat `9.0` moet geven. Daarna gevallen met de taken in een andere volgorde.
        """),
        L.task("Geef de gemiddelde moeilijkheid van de taken die moeilijker zijn dan `limit`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_left_over():
    box_left_over = L.code_box("left_over", lines=7)
    box_left_over
    return (box_left_over,)


@app.cell(hide_code=True)
def check_left_over(box_left_over):
    result_left_over = L.check("left_over", box_left_over.value)
    result_left_over
    return (result_left_over,)


@app.cell(hide_code=True)
def hints_left_over():
    L.hints(
        "left_over",
        [
            "`d` bevat de moeilijkheid van elke taak, en `limit` de moeilijkste taak die het systeem zelf doet. Welke vergelijking geeft een `True` voor elke taak die het systeem overlaat, hoe houd je alleen deze waarden van `d` over, en welke methode geeft het gemiddelde: `.sum()` of `.mean()`?",
            "Controleer met de hand met `left_over([3, 8, 5, 9], 5)`: het systeem doet de taken 3 en 5, de 5 meegeteld, en de mens krijgt 8 en 9. De check verwacht dus `8.5`.",
            "`    return ___`",
        ],
        why="`d > limit` geeft een `True` voor elke taak die moeilijker is dan `limit`, `d[d > limit]` houdt deze taken over, en `.mean()` geeft het gemiddelde. `np.mean(d[d > limit])` geeft hetzelfde. `d[limit:]` slaat de eerste `limit` taken over, en dat zijn alleen de makkelijke als de taken op volgorde van moeilijkheid staan, zoals in de eerste gevallen van de check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_in_time():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Op tijd voor een overnameverzoek

        `in_time(times, lead)` geeft het deel van de bestuurders dat de besturing op tijd terugneemt. `times` bevat de overnametijd van elke bestuurder in seconden, en `lead` is de beschikbare tijd: een bestuurder die hoogstens `lead` seconden nodig heeft, de beschikbare tijd zelf meegeteld, is op tijd. Na `import numpy as np` maakt `np.array` van `times` de array `t`. Vervang de `...`.

        De check roept `in_time([2.0, 3.5, 9.0, 4.0], 5)` aan, en dat moet `0.75` geven: 3 van de 4 bestuurders zijn op tijd. Daarna `in_time([1.9, 25.7], 7)`, dat `0.5` moet geven, met de kortste en de langste tijd van Eriksson en Stanton, en `in_time([3.1, 6.4, 7.7, 12.5, 2.6], 10)`, dat `0.8` moet geven. Daarna meer gevallen.
        """),
        L.task("Geef het deel van de bestuurders met een overnametijd van hoogstens `lead`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_in_time():
    box_in_time = L.code_box("in_time", lines=7)
    box_in_time
    return (box_in_time,)


@app.cell(hide_code=True)
def check_in_time(box_in_time):
    result_in_time = L.check("in_time", box_in_time.value)
    result_in_time
    return (result_in_time,)


@app.cell(hide_code=True)
def hints_in_time():
    L.hints(
        "in_time",
        [
            "`t` bevat de overnametijd van elke bestuurder, en `lead` de beschikbare tijd. Welke vergelijking geeft een `True` voor elke bestuurder die op tijd is, de beschikbare tijd meegeteld, en welke van `.sum()` en `.mean()` maakt daar een deel tussen 0 en 1 van?",
            "Controleer met de hand met `in_time([7.0, 3.0, 9.5, 5.2], 7)`: de bestuurders met 7,0, 3,0 en 5,2 seconden zijn op tijd, de 7,0 meegeteld, en de bestuurder met 9,5 seconden is te laat. De check verwacht dus `0.75`.",
            "`    return ___`",
        ],
        why="`t <= lead` geeft een `True` voor elke bestuurder die op tijd is, en `.mean()` telt elke `True` als 1 en elke `False` als 0, en geeft zo het deel. `np.mean(t <= lead)` en `(t <= lead).sum() / len(t)` geven hetzelfde. Met `<` in plaats van `<=` telt een bestuurder die precies de beschikbare tijd nodig heeft als te laat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een plan voor de autofabrikant

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="Een autofabrikant bouwt een auto die zelf rijdt op de snelweg en een overnameverzoek stuurt als de auto niet verder kan. Welk plan houdt het best rekening met de ironieën van automatisering?",
        options={
            "reliable": "Maak de auto zo betrouwbaar dat de auto bijna nooit om overname vraagt, zodat bestuurders zelden hoeven over te nemen",
            "watch": "Vraag bestuurders de hele rit op de weg te letten, zodat bestuurders altijd klaar zijn",
            "right": "Een beschikbare tijd ook voor de trage bestuurders, een duidelijk teken van de modus, en geregeld zelf rijden",
            "average": "Zet de beschikbare tijd op de gemiddelde overnametijd van bestuurders in een test, zodat de tijd past bij de gemiddelde bestuurder",
        },
        correct="right",
        why={
            "right": "Goed: in de afbeelding van Oefening 2 waren bij een beschikbare tijd van 7 seconden 9 van de 26 bestuurders te laat, en pas 26 seconden was genoeg voor iedereen. Een duidelijk teken van de modus helpt een bestuurder die het overzicht kwijt was, en zelf rijden houdt de vaardigheid op peil, zoals Bainbridge voorstelt. Wat moet de auto doen als een bestuurder het toch niet overneemt?",
            "reliable": "In de afbeelding van Oefening 1 bleven er voor de mens minder en moeilijkere taken over naarmate het systeem meer kon. Wat gebeurt er met een bestuurder die één keer per jaar moet overnemen, op de moeilijkste dag?",
            "watch": "Volgens Bainbridge blijft niemand langer dan ongeveer een half uur goed opletten bij een bron waarop weinig gebeurt. Hoe lang duurt een rit op de snelweg?",
            "average": "In de afbeelding van Oefening 2 waren bij een beschikbare tijd gelijk aan het gemiddelde van 7,6 seconden 9 van de 26 bestuurders te laat. Voor wie is het overnameverzoek: voor de gemiddelde bestuurder, of voor elke bestuurder?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Niveaus van automatisering, en waarom één as niet genoeg is](/course/open/hai-levels-of-automation?lang=nl) koos je hoeveel een systeem zelf doet. Hier zag je wat dat overlaat aan de mens: de zeldzame en moeilijke taken, urenlang meekijken, modi die uit zichzelf wisselen, en in een paar seconden overnemen. Dat zijn de ironieën van automatisering van Bainbridge (1983): hoe meer een systeem doet, hoe belangrijker het overgebleven werk van mensen wordt, en hoe moeilijker. In Oefening 1 werden de taken van de mens minder en moeilijker naarmate het systeem meer kon; in Oefening 2 waren bij een beschikbare tijd gelijk aan het gemiddelde 9 van de 26 bestuurders te laat. In *Een vaardigheid kwijtraken aan de machine* zag je hoe een vaardigheid wegzakt als een systeem het werk doet. In *In, on of out of the loop* kijk je waar een mens rond een systeem kan staan, en wat de mens daar nodig heeft om te handelen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_in_time, result_left_over):
    L.wrap_up(result_left_over, result_in_time, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
