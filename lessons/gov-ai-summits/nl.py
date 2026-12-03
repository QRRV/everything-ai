# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-ai-summits. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-ai-summits", "nl")
    C = L.checks   # dropped, everywhere en came_back, de lijsten van ondertekenaars, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) en [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_residual():
    quick_residual = L.choice(
        "quick-residual",
        question="Wat is restrisico?",
        options={
            "willing": "Het risico dat een organisatie wil nemen",
            "right": "Het risico dat overblijft na de maatregelen",
            "stop": "Een risico op of boven de grens",
            "transfer": "Het deel van een risico dat een contract overdraagt aan een ander bedrijf, zoals de aanbieder van het model",
        },
        correct="right",
        why={
            "right": "Goed: na de maatregelen gingen de risico's van PickCV van een totaal van 110 naar 56, en geen enkel risico kwam onder 4. Eén bedrijf kan de eigen risico's verkleinen; hoe maken landen afspraken over risico's over elke grens heen?",
            "willing": "Dat is de risicobereidheid, vastgelegd voordat er iets een score krijgt. Wat blijft er over van een risico na de maatregelen? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
            "stop": "Een risico op of boven de grens vraagt om een stop, voor of na de maatregelen. Welke score beschrijft het restrisico? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
            "transfer": "Overdragen is één van de vier antwoorden onder MANAGE, en het deel buiten het contract blijft bestaan. Wat blijft er over van een risico na alle maatregelen? Zie [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl).",
        },
    )
    quick_residual
    return (quick_residual,)


@app.cell(hide_code=True)
def quick_check_set():
    quick_set = L.choice(
        "quick-set",
        question="Wat houdt `set([\"Kenya\", \"Chile\", \"Kenya\"])` over?",
        options={
            "list": "Alle drie, in dezelfde volgorde",
            "right": "`\"Kenya\"` en `\"Chile\"`, elk één keer",
            "first": "Alleen `\"Kenya\"`",
            "sorted": "`\"Chile\"` en `\"Kenya\"`, als lijst van A tot Z, omdat een set de waarden op volgorde zet",
        },
        correct="right",
        why={
            "right": "Goed: een set houdt elke waarde één keer, zonder vaste volgorde. Hoe vind je de landen in de ene set en niet in de andere?",
            "list": "Zo ziet de lijst zelf eruit; `set(...)` maakt er iets nieuws van. Wat gebeurt er met de tweede `\"Kenya\"`? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).",
            "first": "Een set houdt elke verschillende waarde, niet alleen de eerste. Hoeveel verschillende waarden staan er in de lijst? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).",
            "sorted": "`sorted` geeft een lijst op volgorde; een set heeft geen eigen volgorde. Wat houdt de set over? Zie [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl).",
        },
    )
    quick_set
    return (quick_set,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    AI houdt niet op bij een grens. Een model uit het ene land wordt in een ander land gebruikt. Regeringen maken zich de meeste zorgen over risico's zoals hulp bij wapens of cyberaanvallen, en zulke risico's raken elk land tegelijk. In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) legde één organisatie de eigen risicobereidheid en grens vast. Tussen landen kan niemand één grens voor iedereen vastleggen: regeringen komen samen op toppen, schrijven verklaringen, en elk land beslist zelf over een handtekening. Sinds 2023 eindigden vier toppen over AI elk met een verklaring, en elke keer tekenden sommige landen wel en andere niet. Wetenschappers vragen om iets strengers: rode lijnen, verboden terrein voor elk AI-systeem. In deze les werk je met de lijsten van wie wat tekende, als sets in Python, en zoek je uit wie afhaakte, wie elke keer tekende, en wie terugkwam.

    **Een voorbeeld uit het dagelijks leven.** Een groep vrienden plant elk jaar een reis. Elk jaar schrijft iemand een plan en vraagt wie er meegaat. Een paar zeggen elk jaar ja, sommigen slaan een jaar over en komen terug, en één zegt ja tegen het plan maar nee tegen het delen van de kosten.
    """)
    return


@app.cell(hide_code=True)
def predict_delhi():
    guess_delhi = L.guess(
        "delhi",
        question="In februari 2026 eindigde de AI Impact Summit in New Delhi met de New Delhi Declaration on AI Impact. Hoeveel landen en organisaties steunden de verklaring op 5 maart 2026? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer 90",
            "thirty": "Ongeveer 30",
            "sixty": "Ongeveer 60",
            "all": "Alle 193 lidstaten van de Verenigde Naties, omdat elk land iets over AI te zeggen wil hebben",
        },
        reveal="**Ongeveer 90: 92.** De lijst van 5 maart 2026 bevat 90 landen, de Europese Unie en IFAD, het landbouwfonds van de Verenigde Naties. Bletchley had er 29, en Parijs 65. De Verenigde Staten en China steunden de verklaring allebei, net als het Verenigd Koninkrijk en Rusland; een jaar eerder tekenden de Verenigde Staten en het Verenigd Koninkrijk niet in Parijs. In Oefening 1 zoek je uit wie afhaakte tussen twee verklaringen.",
    )
    guess_delhi
    return (guess_delhi,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vier toppen.** In november 2023 bracht het Verenigd Koninkrijk regeringen, bedrijven en onderzoekers samen in Bletchley Park voor de AI Safety Summit. 28 landen en de Europese Unie tekenden de Bletchley Declaration, onder andere de Verenigde Staten en China. De verklaring waarschuwt voor ernstige, zelfs catastrofale schade door de krachtigste modellen, gewild of ongewild, en noemt internationale samenwerking de beste aanpak van zulke risico's. In mei 2024 hielden Zuid-Korea en het Verenigd Koninkrijk de AI Seoul Summit: 10 landen en de EU tekenden een verklaring van de leiders, en een dag later tekenden 27 landen en de EU een verklaring van de ministers, zonder China, over grenzen waarboven de risico's van de krachtigste AI-modellen ernstig zouden zijn. In februari 2025 zaten Frankrijk en India samen de AI Action Summit in Parijs voor. 63 landen, de Commissie van de Afrikaanse Unie en de EU tekenden de verklaring van deze top, over AI met plek voor iedereen en duurzaam voor mens en planeet; de Verenigde Staten en het Verenigd Koninkrijk tekenden niet. In februari 2026 hield India de AI Impact Summit in New Delhi, en tot 5 maart 2026 steunden 92 landen en organisaties de verklaring.

        **Van veiligheid naar impact.** De namen van de toppen laten een verschuiving zien: van veiligheid, via handelen, naar impact. Bletchley ging over de risico's van de krachtigste modellen. Parijs zette toegang tot AI en het energiegebruik van AI voorop, met prioriteiten zoals AI toegankelijker maken om digitale kloven te dichten. New Delhi sprak over het delen van de voordelen van AI met de hele mensheid, rond zeven thema's met de naam chakra, onder andere veilige en betrouwbare AI. Geen enkele verklaring bindt de landen achter de verklaring: een handtekening is een belofte om samen te werken, geen wet.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Rode lijnen.** Een rode lijn is een grens voor elk AI-systeem, ongeacht de voordelen. In maart 2024 spraken wetenschappers uit China en het Westen, onder andere Yoshua Bengio, Geoffrey Hinton en Andrew Yao, bij de International Dialogues on AI Safety (IDAIS) in Beijing vijf rode lijnen af: geen enkel AI-systeem mag zichzelf kopiëren of verbeteren zonder uitdrukkelijke toestemming van mensen, meer macht zoeken dan gepast, substantieel helpen bij het ontwerpen van massavernietigingswapens, op eigen houtje zware cyberaanvallen uitvoeren, of de eigen ontwerpers of toezichthouders misleiden over de risico's. Over de eerste lijn zegt de verklaring dat geen enkel AI-systeem zichzelf mag kunnen kopiëren of verbeteren zonder uitdrukkelijke goedkeuring en hulp van mensen. Bij de opening van de week op hoog niveau van de 80e Algemene Vergadering van de VN, in september 2025, kondigde de journalist Maria Ressa de Global Call for AI Red Lines aan: een open brief met meer dan 200 handtekeningen bij de start, onder andere van 10 winnaars van een Nobelprijs. De brief vraagt regeringen om voor eind 2026 een internationale afspraak over rode lijnen voor AI te maken, en noemt zelf geen lijst van rode lijnen. Niet elke regering wil zo'n afspraak: een paar dagen later zei Michael Kratsios, directeur van het White House Office of Science and Technology Policy, bij de Verenigde Naties dat de Verenigde Staten elke poging van internationale organen tot centrale controle en mondiaal bestuur van AI volledig afwijzen.

        **Rode lijn of risicobereidheid?** In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) kreeg elk risico een score: boven de risicobereidheid volgde behandeling, en op de grens stopte het systeem tot het risico beheersbaar was. Een rode lijn slaat het afwegen over. De lijn geldt voor elke ontwikkelaar, en werkt alleen als landen het eens worden over de plek van de lijn, en daar zouden de toppen bij kunnen helpen.

        **De lijsten in code.** `C.BLETCHLEY`, `C.SEOUL_LEADERS`, `C.SEOUL`, `C.PARIS` en `C.NEW_DELHI` bevatten de ondertekenaars van vijf verklaringen als sets met namen, zoals `"Kenya"` en `"European Union"`: Bletchley, de twee teksten van Seoul (de verklaring van de leiders, en de verklaring van de ministers, de tekst voor Seoul in deze les), Parijs, en New Delhi met de stand van 5 maart 2026. De namen zijn kort en Engels: `"South Korea"` voor de Republiek Korea, `"United States"` voor de Verenigde Staten van Amerika. Python toont deze sets als `frozenset`, een onveranderlijke set, dus kan je code de sets niet beschadigen; `-`, `&` en <code>&#124;</code> werken erop zoals op elke set.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-top** | aa-ie-TOP | een bijeenkomst van regeringen over AI, vaak met bedrijven en onderzoekers, meestal met een verklaring als uitkomst; sinds 2023: Bletchley Park, Seoul, Parijs en New Delhi | `C.BLETCHLEY` |
        | **rode lijn** | ROO-de lijn | een grens voor elk AI-systeem, ongeacht de voordelen, zoals: zichzelf niet kopiëren of verbeteren zonder toestemming van mensen | |
        | `-`, `&`, <code>&#124;</code> op sets | | `a - b` is de set van de items in `a` en niet in `b`, `a & b` van de items in allebei, <code>a &#124; b</code> van de items in minstens één | `{"Chile", "Kenya"} - {"Kenya"}` geeft `{"Chile"}` |
        """),
        L.watch_out("Deze les is geen juridisch advies. Geen van deze verklaringen is een verdrag: de verklaringen binden niemand, en een land kan tekenen en toch anders handelen. De course las de teksten en de lijsten op 3 december 2026."),
        L.watch_out("De aantallen verschillen per bron. Voor Parijs noemen berichten van februari 2025 58, 61 of 62 landen; de course volgt de lijst van het Élysée, met 63 landen en twee organisaties. Voor New Delhi steunden 88 landen en organisaties de verklaring op 21 februari 2026, en 92 op 5 maart; de course volgt de lijst van 5 maart. Nieuw-Zeeland sloot zich in oktober 2024 aan bij de Bletchley Declaration; `C.BLETCHLEY` bevat de lijst zoals getekend op de top."),
        L.watch_out("De vijf rode lijnen van IDAIS zijn een verklaring van wetenschappers, en de Global Call vraagt regeringen om een afspraak; geen van beide is zelf een afspraak tussen landen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vergelijk je met sets wie wat tekende:

    1. Maak één set per verklaring, met één korte naam per ondertekenaar, zodat een land in elke set dezelfde naam heeft.
    2. Wie tekende allebei? `a & b`. Wie tekende minstens één? <code>a &#124; b</code>.
    3. Wie tekende de eerste en niet de tweede? `a - b`. Omgekeerd geeft `b - a` de nieuwkomers.
    4. Wie tekende elke verklaring van een lijst? Begin met de eerste, en combineer de uitkomst met `&` met elke volgende.
    5. Tel met `len`, en zet namen op volgorde met `sorted`.
    6. Kijk voor een conclusie naar de datum van elke lijst, en of er een organisatie zoals de EU tussen de namen staat.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wie tekende in Bletchley en in Parijs? De cel toont de grootte van de twee sets, de eerste vijf namen in allebei, van A tot Z, het aantal namen in minstens één van de twee, en of China de verklaring van de ministers in Seoul tekende. Voer de cel uit.
    """)
    return


@app.cell
def example_summits():
    print(len(C.BLETCHLEY), len(C.PARIS))
    print(sorted(C.BLETCHLEY & C.PARIS)[:5])
    print(len(C.BLETCHLEY | C.PARIS))
    print("China" in C.SEOUL)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.BLETCHLEY & C.PARIS` houdt de namen in allebei de sets over, 22 namen, en `sorted(...)[:5]` toont de eerste vijf van A tot Z: `['Australia', 'Brazil', 'Canada', 'Chile', 'China']`. <code>C.BLETCHLEY &#124; C.PARIS</code> bevat elke naam in minstens één van de twee: `72`, oftewel 29 plus 65 min de 22 dubbel getelde namen. `"China" in C.SEOUL` is `False`: China tekende de verklaring van de ministers in Seoul niet. In Oefening 1 geeft `dropped` de namen onder de ene verklaring en niet onder een latere; in Oefening 2 geeft `everywhere` de namen onder elke verklaring van een lijst; in Oefening 3 geeft `came_back` de namen met een gat bij één verklaring en een nieuwe handtekening daarna.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_dropped():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wie haakte af?

        `dropped(before, after)` geeft de namen onder de verklaring in `before` en niet onder de verklaring in `after`: de namen van `before` zonder plek in `after`. `before` en `after` zijn sets met namen, zoals `C.BLETCHLEY` en `C.PARIS`. Vervang de `...` door een expressie met deze set als uitkomst.

        De check roept `dropped(C.BLETCHLEY, C.PARIS)` aan, en dat moet `{"Israel", "Philippines", "Saudi Arabia", "Türkiye", "United Arab Emirates", "United Kingdom", "United States"}` geven. Daarna `dropped(C.BLETCHLEY, C.SEOUL)`, dat `{"Brazil", "China", "Ireland"}` moet geven. Daarna volgen meer gevallen, onder andere met New Delhi, met een verklaring tegenover zichzelf, en met kleine sets van een paar landen.
        """),
        L.task("Laat `dropped` de namen in `before` zonder plek in `after` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dropped():
    box_dropped = L.code_box("dropped", lines=3)
    box_dropped
    return (box_dropped,)


@app.cell(hide_code=True)
def check_dropped(box_dropped):
    result_dropped = L.check("dropped", box_dropped.value)
    result_dropped
    return (result_dropped,)


@app.cell(hide_code=True)
def hints_dropped():
    L.hints(
        "dropped",
        [
            "`before` en `after` zijn sets, en de tabel met nieuwe woorden heeft een teken om de items van de ene set uit de andere weg te halen. Welk van de drie tekens houdt de items van de eerste set over zonder plek in de tweede set?",
            "Controleer met de hand met `dropped(C.BLETCHLEY, C.SEOUL)`: Brazilië, China en Ierland tekenden in Bletchley en staan niet op de lijst van de ministers in Seoul, en elke andere naam van Bletchley wel. De check verwacht dus `{\"Brazil\", \"China\", \"Ireland\"}`.",
            "`    return before ___ after`",
        ],
        why="`before - after` houdt de namen van `before` over zonder plek in `after`; omgekeerd geeft het teken de nieuwkomers. De check laat eerst gevallen zien waarin `before` Bletchley is, zodat een functie voor alleen deze gevallen pas bij de andere gevallen fout gaat, zoals bij `dropped(C.PARIS, C.NEW_DELHI)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_everywhere():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie tekende elke keer?

        `everywhere(declarations)` geeft de namen onder elke verklaring in de lijst `declarations`. `common` begint als `set(declarations[0])`, een nieuwe set met de namen van de eerste verklaring. De `for`-loop gaat daarna door de andere verklaringen, één `declaration` per ronde, en in elke ronde moet `common` alleen de eigen namen met ook een plek in `declaration` houden. De laatste regel geeft `common` terug. Vervang de `...` door de inhoud van `common` na elke ronde.

        De check roept `everywhere([C.SEOUL_LEADERS, C.PARIS])` aan, en dat moet `{"Australia", "Canada", "European Union", "France", "Germany", "Italy", "Japan", "Singapore", "South Korea"}` geven. Daarna `everywhere([C.SEOUL_LEADERS])`, dat alle 11 namen van `C.SEOUL_LEADERS` moet geven. Daarna volgen meer gevallen, onder andere met alle vier de toppen en met drie verklaringen.
        """),
        L.task("Laat `common` in elke ronde alleen de namen met ook een plek in `declaration` houden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_everywhere():
    box_everywhere = L.code_box("everywhere", lines=6)
    box_everywhere
    return (box_everywhere,)


@app.cell(hide_code=True)
def check_everywhere(box_everywhere):
    result_everywhere = L.check("everywhere", box_everywhere.value)
    result_everywhere
    return (result_everywhere,)


@app.cell(hide_code=True)
def hints_everywhere():
    L.hints(
        "everywhere",
        [
            "In elke ronde bevat `common` de namen onder elke verklaring tot nu toe, en `declaration` is de volgende. Welk teken uit de tabel met nieuwe woorden houdt alleen de namen in allebei de sets over?",
            "Controleer met de hand met `everywhere([C.SEOUL_LEADERS, C.PARIS])`: van de 11 namen van de leiders in Seoul tekenden de Verenigde Staten en het Verenigd Koninkrijk niet in Parijs, en de andere 9 wel. De check verwacht dus de 9 namen `{\"Australia\", \"Canada\", \"European Union\", \"France\", \"Germany\", \"Italy\", \"Japan\", \"Singapore\", \"South Korea\"}`.",
            "`        common = common ___ declaration`",
        ],
        why="`common & declaration` houdt de namen van `common` over met ook een plek in `declaration`, dus blijven na de laatste ronde alleen de namen onder elke verklaring over. De check laat eerst gevallen zien waarin de lijst één of twee verklaringen bevat, en daar geeft `set(declarations[0]) & declaration` hetzelfde, zodat een functie zonder geheugen voor `common` pas bij de andere gevallen fout gaat, zoals bij alle vier de toppen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_came_back():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wie kwam terug?

        `came_back(first, middle, last)` geeft de namen onder `first`, niet onder `middle` en weer onder `last`: de namen van `first` zonder plek in `middle`, en daarvan de namen in `last`. Vervang de `...` door een expressie met deze set als uitkomst; haakjes bepalen wat Python eerst uitrekent.

        De check roept `came_back(C.BLETCHLEY, C.SEOUL, C.PARIS)` aan, en dat moet `{"Brazil", "China", "Ireland"}` geven. Daarna `came_back(C.SEOUL_LEADERS, C.PARIS, C.NEW_DELHI)`, dat `{"United Kingdom", "United States"}` moet geven. Daarna volgen meer gevallen, onder andere met Bletchley, Parijs en New Delhi.
        """),
        L.task("Laat `came_back` de namen van `first` geven zonder plek in `middle` en met een plek in `last`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_came_back():
    box_came_back = L.code_box("came_back", lines=3)
    box_came_back
    return (box_came_back,)


@app.cell(hide_code=True)
def check_came_back(box_came_back):
    result_came_back = L.check("came_back", box_came_back.value)
    result_came_back
    return (result_came_back,)


@app.cell(hide_code=True)
def hints_came_back():
    L.hints(
        "came_back",
        [
            "Twee stappen: eerst de namen van `first` zonder plek in `middle`, met het ene teken, en daarna de namen van deze set met ook een plek in `last`, met een ander teken. Zet de eerste stap tussen haakjes, zodat Python deze stap eerst uitrekent.",
            "Controleer met de hand met `came_back(C.SEOUL_LEADERS, C.PARIS, C.NEW_DELHI)`: van de leiders in Seoul tekenden alleen de Verenigde Staten en het Verenigd Koninkrijk niet in Parijs, en allebei steunden de verklaring van New Delhi. De check verwacht dus `{\"United Kingdom\", \"United States\"}`.",
            "`    return (first ___ middle) ___ last`",
        ],
        why="`(first - middle) & last` neemt de namen zonder plek in `middle`, en houdt de namen in `last` over. De check laat eerst gevallen zien waarin elke naam zonder plek in de middelste verklaring terugkwam, zodat een functie zonder `last` pas bij de andere gevallen fout gaat, zoals bij `came_back(C.BLETCHLEY, C.PARIS, C.NEW_DELHI)`, met Turkije als blijvende afwezige.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_redline():
    mo.md(r"""
    ### Oefening 4. Een rode lijn of een grens?

    In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) zei `respond` `"stop"` bij een risico met een score op of boven de grens. De wetenschappers van IDAIS trokken een rode lijn: geen enkel AI-systeem mag zichzelf kopiëren of verbeteren zonder uitdrukkelijke toestemming van mensen.
    """)
    return


@app.cell(hide_code=True)
def choice_redline_cell():
    choice_redline = L.choice(
        "redline",
        question="Hoe verschilt deze rode lijn van de stop van `respond`?",
        options={
            "same": "Het is hetzelfde soort grens, door elk bedrijf zelf gekozen",
            "after": "De lijn geldt pas na een incident",
            "right": "De lijn verbiedt een gedrag helemaal, ongeacht de score of het voordeel",
            "lower": "Het is een lagere risicobereidheid, zodat het bedrijf meer risico's behandelt en minder risico's accepteert",
        },
        correct="right",
        why={
            "right": "Goed: `respond` weegt elk risico met een score, en de stop duurt tot het risico beheerst is; een rode lijn weegt niets af, en geldt voor elke ontwikkelaar. Wat zou de lijn in elk land laten gelden?",
            "same": "Een bedrijf kiest de eigen risicobereidheid en grens, en een ander bedrijf kan anders kiezen. Wie wil rode lijnen trekken, en voor wie?",
            "after": "Een rode lijn ligt vooraf vast, zodat het gedrag nooit gebeurt. Wat bepaalt of een rode lijn geldt?",
            "lower": "Een risicobereidheid weegt nog steeds risico's tegen voordelen af, alleen strenger. Weegt een rode lijn iets af?",
        },
    )
    choice_redline
    return (choice_redline,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-risico beheren: kaders, risicobereidheid en restrisico](/course/open/gov-risk-management?lang=nl) legde één organisatie de eigen risicobereidheid en grens vast; in [Tuples, sets en sorteren](/course/open/py-tuples-sets?lang=nl) hield een set elke waarde één keer. Hier bevatten sets wie wat tekende. Volgens je `dropped` ontbraken zeven namen van Bletchley in Parijs, onder andere de Verenigde Staten en het Verenigd Koninkrijk, en ontbreken in New Delhi alleen Nigeria en Turkije. Volgens je `everywhere` tekenden 18 namen elke verklaring van Bletchley tot en met New Delhi. Volgens je `came_back` tekenden zes van de zeven afwezigen in Parijs weer in New Delhi. De verklaringen binden niemand, en rode lijnen zijn nog een oproep, geen afspraak. In *Wie bestuurt AI wereldwijd? Een regimecomplex* zie je welke internationale organen aan AI werken, en hoe dit werk overlapt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_redline, result_came_back, result_dropped, result_everywhere):
    L.wrap_up(result_dropped, result_everywhere, result_came_back, choice_redline)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
