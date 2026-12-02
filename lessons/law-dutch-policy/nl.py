# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-dutch-policy. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-dutch-policy", "nl")
    C = L.checks   # per_year, gap en first_year, de cijfers van het CBS, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_register():
    quick_register = L.choice(
        "quick-register",
        question="Welke algoritmes horen volgens de handreiking van mei 2025 hoe dan ook in het Nederlandse Algoritmeregister?",
        options={
            "all": "Elk algoritme dat een overheidsorganisatie gebruikt",
            "right": "Hoog-risico AI-systemen volgens de definitie van de AI Act",
            "none": "Geen: publiceren is voor elke soort een vrije keuze",
            "investigation": "Algoritmes voor opsporing en handhaving, want deze algoritmes beslissen het meest over mensen",
        },
        correct="right",
        why={
            "right": "Goed: categorie A, de hoog-risico AI-systemen volgens de definitie van de AI Act, hoort hoe dan ook in het register, en de handreiking vraagt ook om de impactvolle algoritmes. Wie kiest de categorie van een beschrijving?",
            "all": "De handreiking vraagt om de hoog-risico AI-systemen en de impactvolle algoritmes, en om andere algoritmes alleen als er een reden is, zoals het publieke debat. Welke categorie moet er hoe dan ook in? Zie [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl).",
            "none": "Er is nog geen enkel veld wettelijk verplicht. Toch noemt de handreiking één categorie die hoe dan ook in het register hoort. Welke? Zie [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl).",
            "investigation": "Opsporing, handhaving, defensie en inlichtingen vallen onder categorie D, de uitzonderingen, en zulke algoritmes kunnen gedeeltelijk of helemaal niet gepubliceerd worden. Welke categorie moet er hoe dan ook in? Zie [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl).",
        },
    )
    quick_register
    return (quick_register,)


@app.cell(hide_code=True)
def quick_check_mean():
    quick_mean = L.choice(
        "quick-mean",
        question="Een tabel `df` heeft een kolom `\"risks\"`, met `1` waar een veld ingevuld is en `0` waar het veld leeg is. Wat geeft `df[\"risks\"].mean()`?",
        options={
            "count": "Het aantal ingevulde velden",
            "right": "Het deel van de rijen met een ingevuld veld",
            "half": "Altijd 0,5, halverwege tussen 0 en 1",
            "empty": "Het deel van de rijen met een leeg veld, want een leeg veld is wat het gemiddelde telt",
        },
        correct="right",
        why={
            "right": "Goed: het gemiddelde telt de enen op en deelt door het aantal rijen, en geeft zo het deel ingevulde velden, zoals ongeveer `0.92` voor de risico's in het register. Hoe krijg je hieruit het deel lege velden?",
            "count": "Dat geeft `.sum()`, het aantal enen; `.mean()` deelt dat aantal door het aantal rijen. Wat geeft dat? Zie [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl).",
            "half": "Het gemiddelde hangt af van hoeveel enen de kolom bevat: het gemiddelde is alleen 0,5 als de helft van de velden ingevuld is. Wat telt het gemiddelde op, en waardoor deelt het gemiddelde? Zie [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl).",
            "empty": "Een leeg veld is een 0, en een 0 voegt niets toe aan de som; het gemiddelde telt de enen. Welk deel geeft het gemiddelde dan? Zie [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl).",
        },
    )
    quick_mean
    return (quick_mean,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een overheid doet meer met AI dan het gebruiken: een overheid financiert onderzoek, bouwt eigen modellen, schrijft een visie, en luistert naar adviseurs die waarschuwen voor de risico's. In [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl) telde je wat Nederlandse overheidsorganisaties over de eigen algoritmes schrijven. Deze les zoomt uit: hoe stuurt de Nederlandse overheid AI als geheel, en wie vormt het publieke debat erover? In 2021 noemde de WRR, de raad die de Nederlandse regering adviseert over beleid voor de lange termijn, AI een systeemtechnologie, net als de stoommachine en elektriciteit: een technologie die de hele samenleving verandert, over tientallen jaren. Hoe ver AI al verspreid is, zie je aan cijfers. In deze les lees je cijfers van het CBS, het Centraal Bureau voor de Statistiek, over hoeveel bedrijven AI gebruiken, en schrijf je functies voor hoe snel een aandeel per jaar groeide, hoe ver grote en kleine bedrijven uit elkaar liggen, en het eerste jaar waarin een aandeel een niveau bereikte.

    **Een voorbeeld uit het dagelijks leven.** Elektriciteit kwam niet in één keer in elk huis. Eerst kwamen fabrieken en straten in de stad, en tientallen jaren later bijna elk huis; onderweg kwamen er stroomkabels, stekkers, veiligheidsregels en elektriciens. Of een nieuwe technologie zich echt verspreidt, zie je aan wie de technologie gebruikt, en hoe snel dat aantal groeit.
    """)
    return


@app.cell(hide_code=True)
def predict_companies():
    guess_companies = L.guess(
        "companies",
        question="Welk deel van de Nederlandse bedrijven met 10 of meer werknemers gebruikte in 2025 AI, volgens het CBS? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer een derde",
            "tenth": "Ongeveer één op de tien",
            "half": "Ongeveer de helft",
            "most": "Ongeveer negen op de tien: bijna elk bedrijf gebruikt inmiddels een chatbot",
        },
        reveal="**Ongeveer een derde**: 33%, volgens het voorlopige cijfer van het CBS. In 2021 was het 13,1%: het aandeel groeide in vier jaar met 19,9 procentpunt. Het CBS telt een bedrijf als gebruiker als het bedrijf minstens één van zeven AI-technologieën gebruikte. In Oefening 1 reken je uit hoe snel zo'n aandeel per jaar groeit, en in Oefening 3 het eerste jaar waarin het aandeel een niveau bereikte.",
    )
    guess_companies
    return (guess_companies,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een systeemtechnologie.** In het rapport Opgave AI van 11 november 2021 noemde de WRR, de Wetenschappelijke Raad voor het Regeringsbeleid, AI een systeemtechnologie, te vergelijken met de stoommachine, elektriciteit, de verbrandingsmotor en de computer. Zo'n technologie werkt in veel domeinen, en komt zo overal terecht; de technologie wordt steeds beter en goedkoper; en samen met andere technologieën zorgt de technologie voor meer innovatie. De term benadrukt dat technologie en samenleving samen veranderen: het duurt tientallen jaren, en het vraagt nieuwe regels, vaardigheden en instituties, voordat een systeemtechnologie goed werkt in een samenleving. De WRR noemde vijf opgaven, zonder vaste volgorde, zoals de afbeelding laat zien, en gaf elf aanbevelingen, onder andere algoritmeregisters, om het publiek wijzer te maken over AI, en een coördinatiecentrum voor AI binnen de regering.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de overheid deed.** In april 2021 kende het Nationaal Groeifonds onder voorwaarden 276 miljoen euro toe aan de eerste fase van AiNed, het programma van de Nederlandse AI Coalitie (NL AIC), een publiek-private samenwerking van meer dan 250 deelnemers. In november 2023 begon GPT-NL: TNO, het Nederlands Forensisch Instituut (NFI) en SURF bouwen een open Nederlands language model, met 13,5 miljoen euro van het ministerie van Economische Zaken (EZK). Het model wordt alleen getraind op data met uitdrukkelijke toestemming van de eigenaren, zoals de archieven van Nederlandse nieuwsuitgevers en het persbureau ANP, en de eigenaren van de data krijgen een vergoeding. Sinds eind februari 2026 testen vijf organisaties een eerste versie; de weights zijn niet helemaal open, en particuliere gebruikers kunnen het model nog niet gebruiken. Op 18 januari 2024 presenteerde staatssecretaris Van Huffelen, met de ministers Adriaansens (EZK) en Dijkgraaf (Onderwijs, OCW), de overheidsbrede visie op generatieve AI: generatieve AI moet veilig en rechtvaardig ontwikkeld en gebruikt worden, ten dienste van het welzijn en de autonomie van mensen, en bijdragen aan duurzaamheid en welvaart, langs zes actielijnen, zoals wet- en regelgeving, kennis en vaardigheden, een overheid die zelf veilig experimenteert, en stevig toezicht. Op 27 juni 2025 zette de regering in op 200 miljoen euro voor een AI-fabriek in Groningen, als de Europese cofinanciering toegekend wordt: 70 miljoen van het Rijk, 60 miljoen van de regio en 70 miljoen van Europa, voor een plek om AI te bouwen en te testen, data veilig op te slaan en een supercomputer te gebruiken.
        """),
        mo.md(r"""
        **Het debat.** Het Rathenau Instituut onderzoekt hoe wetenschap en technologie de samenleving beïnvloeden. Op verzoek van het ministerie van Binnenlandse Zaken en Koninkrijksrelaties (BZK) maakte het instituut een scan van generatieve AI, in het Nederlands in december 2023 en in het Engels in maart 2024. Volgens de scan versterkt generatieve AI bekende risico's van digitalisering en voegt generatieve AI nieuwe risico's toe, zoals makkelijkere desinformatie, moeilijkere bescherming van persoonsgegevens, weinig transparantie, en meer invloed van een paar grote techbedrijven; het huidige en geplande beleid is misschien niet genoeg. Twee van de vijf opties voor de overheid: het mogelijk maken om schadelijke toepassingen van de markt te halen, en een publiek debat stimuleren over de vraag of deze systemen wel wenselijk zijn.
        """),
        mo.md(r"""
        **De cijfers.** `C.COMPANIES` bevat voor elk jaar van 2021 tot en met 2025 het aandeel in procenten van de Nederlandse bedrijven met 10 of meer werknemers dat AI gebruikte, volgens het CBS; de jaren vanaf 2022 zijn voorlopig. `C.SIZES` bevat voor elke grootte van bedrijf een dict met de jaren 2023 tot en met 2025 en het aandeel bedrijven dat AI gebruikte, onder de bedrijven met 2 of meer werkzame personen: `"2-9"`, `"10-49"`, `"50-249"` en `"250+"` werkzame personen. De twee reeksen tellen verschillende bedrijven, en je kunt de reeksen niet mengen: in 2025 gebruikte 33% van de bedrijven met 10 of meer werknemers AI, en 17% van alle bedrijven met 2 of meer werkzame personen.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **systeemtechnologie** | sis-TEEM-tech-no-lo-GIE | een technologie die, net als de stoommachine, elektriciteit en de computer, in veel domeinen terechtkomt, steeds beter wordt, en samen met andere technologieën voor meer innovatie zorgt, zodat samenleving en technologie elkaar over tientallen jaren veranderen; de term van de WRR voor AI | `per_year(shares)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de course deze bronnen op 2 december 2026 las. Plannen en budgetten hebben een datum: de 200 miljoen euro voor de AI-fabriek hangt af van de Europese cofinanciering, de fabriek zou volgens plan in 2026 in gebruik gaan, en de course kon niet nagaan of dat gebeurd is. Een visie zegt wat een overheid wil, niet wat een overheid gedaan heeft."),
        L.watch_out("De twee reeksen van het CBS tellen verschillende bedrijven: `C.COMPANIES` de bedrijven met 10 of meer werknemers, `C.SIZES` de bedrijven met 2 of meer werkzame personen, en veel cijfers zijn voorlopig. Een groeiend aandeel zegt hoeveel bedrijven AI gebruiken, niet hoeveel de bedrijven AI gebruiken, of hoe goed AI voor de bedrijven werkt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een bewering over AI-beleid te lezen, zoals de course het vereenvoudigt:

    1. Wie doet de bewering: de overheid, een adviseur zoals de WRR, een onderzoeksinstituut zoals het Rathenau Instituut, of een bedrijf?
    2. Wanneer kwam de bewering, en gaat het om een plan, een budget of een resultaat?
    3. Welke van de vijf opgaven van de WRR raakt de bewering?
    4. Welke cijfers onderbouwen de bewering, en wie telde deze cijfers, en hoe?
    5. Wie betaalt, en onder welke voorwaarden?
    6. Wie doet mee aan het debat, en wie ontbreekt?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.COMPANIES` bevat de aandelen van de bedrijven met 10 of meer werknemers, per jaar, en `C.SIZES` de aandelen per grootte van bedrijf. De cel laat `C.COMPANIES` zien, het eerste en het laatste jaar, de groei van 2021 tot en met 2025, en de aandelen van de grootste en de kleinste bedrijven van `C.SIZES` in 2025. Voer de cel uit.
    """)
    return


@app.cell
def example_companies():
    print(C.COMPANIES)
    print(min(C.COMPANIES), max(C.COMPANIES))
    print(round(C.COMPANIES[2025] - C.COMPANIES[2021], 1))
    print(C.SIZES["250+"][2025], C.SIZES["2-9"][2025])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `min` en `max` van een dict kijken naar de keys, hier de jaren: `2021` en `2025`. Van 2021 tot 2025 groeide het aandeel met `19.9` procentpunt: een procentpunt is het verschil tussen twee percentages, en van 13,1% naar 33,0% is 19,9 punten, niet 19,9%. In 2023 daalde het aandeel een jaar, van 15,8% naar 14,0%. De laatste regel geeft `66` en `14`: in 2025 gebruikte 66% van de bedrijven met 250 of meer werkzame personen AI, en 14% van de bedrijven met 2 tot en met 9. In Oefening 1 geeft `per_year` hoeveel punten een aandeel gemiddeld per jaar groeide; in Oefening 2 geeft `gap` hoe ver het grootste aandeel van een jaar boven het kleinste ligt; in Oefening 3 geeft `first_year` het eerste jaar waarin een aandeel een niveau bereikte.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_per_year():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe snel groeit een aandeel?

        `per_year(shares)` geeft hoeveel procentpunt een aandeel gemiddeld per jaar groeide, van het eerste tot het laatste jaar. `shares` is een dict met jaren en aandelen, zoals `C.COMPANIES`. De startcode zet al `first`, het eerste jaar, met `min(shares)`, en `last`, het laatste jaar, met `max(shares)`. Vervang de `...` door de groei van het eerste tot het laatste jaar, gedeeld door het aantal jaren ertussen.

        De check roept `per_year(C.COMPANIES)` aan, en dat moet `4.975` geven. Daarna `per_year(C.SIZES["250+"])`, dat `12.0` moet geven. Daarna volgen meer gevallen, onder andere met de andere groottes en een reeks die een jaar overslaat.
        """),
        L.task("Laat `per_year` de groei van `shares` per jaar geven, van `first` tot `last`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_per_year():
    box_per_year = L.code_box("per_year", lines=5)
    box_per_year
    return (box_per_year,)


@app.cell(hide_code=True)
def check_per_year(box_per_year):
    result_per_year = L.check("per_year", box_per_year.value)
    result_per_year
    return (result_per_year,)


@app.cell(hide_code=True)
def hints_per_year():
    L.hints(
        "per_year",
        [
            "`shares[first]` geeft het aandeel van het eerste jaar, en `shares[last]` het aandeel van het laatste jaar; de groei is het laatste aandeel min het eerste. Hoeveel jaren liggen er tussen `first` en `last`?",
            "Controleer met de hand met `C.COMPANIES`: het aandeel ging van 13,1 in 2021 naar 33,0 in 2025, een groei van 19,9 punten in 4 jaar, en `19.9 / 4` is `4.975`. De check verwacht dus `4.975`.",
            "`    return (shares[___] - shares[___]) / (___ - ___)`",
        ],
        why="`(shares[last] - shares[first]) / (last - first)` neemt de groei van het eerste tot het laatste jaar, en deelt de groei door het aantal jaren ertussen. De check laat eerst gevallen zien waarin geen jaar ontbreekt, zodat delen door `len(shares) - 1` pas bij de andere gevallen fout gaat, zoals bij een reeks die een jaar overslaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe ver liggen grote en kleine bedrijven uit elkaar?

        `gap(sizes, year)` geeft voor één jaar hoeveel procentpunt het grootste aandeel boven het kleinste ligt. `sizes` is een dict zoals `C.SIZES`, met groottes en de aandelen per jaar, en `year` is een van de jaren. De startcode gaat met een for-loop langs elke `size` in `sizes`, en voegt `sizes[size][year]`, het aandeel van deze grootte in `year`, met `append` toe aan de lijst `shares`. Vervang de `...` door het grootste aandeel in `shares` min het kleinste.

        De check roept `gap(C.SIZES, 2025)` aan, en dat moet `52` geven. Daarna `gap(C.SIZES, 2023)`, dat `35` moet geven. Daarna volgen meer gevallen, onder andere met het jaar 2024 en groottes in een andere volgorde.
        """),
        L.task("Laat `gap` het grootste aandeel in `shares` min het kleinste geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=6)
    box_gap
    return (box_gap,)


@app.cell(hide_code=True)
def check_gap(box_gap):
    result_gap = L.check("gap", box_gap.value)
    result_gap
    return (result_gap,)


@app.cell(hide_code=True)
def hints_gap():
    L.hints(
        "gap",
        [
            "`max` geeft de grootste waarde van een lijst, en `min` de kleinste. De lijst `shares` bevat de aandelen van `year`, één voor elke `size` in `sizes`: welke twee aandelen heb je nodig?",
            "Controleer met de hand met `C.SIZES` in 2025: de aandelen zijn 14, 27, 45 en 66, het grootste is 66, het kleinste 14, en de kloof is `66 - 14`, en dat is `52`. De check verwacht dus `52`.",
            "`    return ___(shares) - ___(shares)`",
        ],
        why="`max(shares) - min(shares)` neemt het grootste aandeel van het jaar en trekt het kleinste ervan af. De check laat eerst gevallen zien waarin de groottes van klein naar groot lopen, zodat `shares[-1] - shares[0]` pas bij de andere gevallen fout gaat, zoals bij groottes in een andere volgorde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_first_year():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wanneer bereikte een aandeel een niveau?

        `first_year(shares, level)` geeft het eerste jaar waarin een aandeel minstens `level` procent was, of `None` als dat nooit zo was. `shares` is een dict met jaren en aandelen, zoals `C.COMPANIES`, en `level` is een getal. De startcode gaat langs elke `year` van `sorted(shares)`, de jaren van vroeg naar laat, en geeft het eerste `year` terug waarvoor de voorwaarde klopt; na de for-loop geeft de functie `None` terug. Vervang de `...` door een voorwaarde die `True` is als het aandeel van `year` minstens `level` is.

        De check roept `first_year(C.COMPANIES, 20)` aan, en dat moet `2024` geven. Daarna `first_year(C.SIZES["50-249"], 40)`, dat `2025` moet geven. Daarna volgen meer gevallen, onder andere met een niveau dat geen enkel jaar haalt en een aandeel van precies het niveau.
        """),
        L.task("Laat de voorwaarde van `first_year` kloppen als het aandeel van `year` minstens `level` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_first_year():
    box_first_year = L.code_box("first_year", lines=6)
    box_first_year
    return (box_first_year,)


@app.cell(hide_code=True)
def check_first_year(box_first_year):
    result_first_year = L.check("first_year", box_first_year.value)
    result_first_year
    return (result_first_year,)


@app.cell(hide_code=True)
def hints_first_year():
    L.hints(
        "first_year",
        [
            "`shares[year]` geeft het aandeel van `year`. Welke vergelijking is `True` als dat aandeel groter is dan `level`, en als het aandeel gelijk is aan `level`?",
            "Controleer met de hand met `C.COMPANIES` en het niveau 20: de aandelen zijn 13,1 in 2021, 15,8 in 2022 en 14,0 in 2023, allemaal onder 20, en 22,7 in 2024, het eerste aandeel van minstens 20. De check verwacht dus `2024`.",
            "`        if shares[___] ___ ___:`",
        ],
        why="`shares[year] >= level` is `True` als het aandeel van `year` minstens `level` is. De check laat eerst gevallen zien waarin geen aandeel precies het niveau is, zodat `>` pas bij de andere gevallen fout gaat, zoals bij het niveau 7 voor de bedrijven met 2 tot en met 9 werkzame personen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Grote en kleine bedrijven

    In 2025 gebruikte volgens het CBS 66% van de bedrijven met 250 of meer werkzame personen AI, en 14% van de bedrijven met 2 tot en met 9.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Wat vertellen deze twee cijfers van het CBS je?",
        options={
            "better": "Dat AI beter werkt in grote bedrijven",
            "right": "Dat grote bedrijven vaker AI gebruiken; de cijfers zeggen niet waarom",
            "catch_up": "Dat de kleine bedrijven binnen een paar jaar bijtrekken",
            "cause": "Dat AI gebruiken een bedrijf laat groeien, want de bedrijven met het meeste AI-gebruik zijn de grootste",
        },
        correct="right",
        why={
            "right": "Goed: een aandeel zegt hoeveel bedrijven AI gebruiken, niet waarom. Grote bedrijven hebben misschien meer geld, meer data of meer mensen met de vaardigheden, en een aandeel zegt niets over hoe goed AI voor de bedrijven werkt. Welke vraag zou je stellen om uit te zoeken waarom?",
            "better": "De cijfers tellen welke bedrijven AI gebruiken, niet hoe goed AI voor de bedrijven werkt. Wat laten de cijfers dan zien?",
            "catch_up": "De cijfers laten het verleden zien, tot en met 2025, en in deze jaren groeide de kloof, van 35 punten in 2023 naar 52 in 2025. Wat laten de cijfers zeker zien?",
            "cause": "De cijfers laten niet zien wat eerst komt: grote bedrijven gebruiken misschien vaker AI omdat de bedrijven groot zijn. Wat laten de cijfers zeker zien?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Het Nederlandse algoritmeregister](/course/open/law-algorithm-register?lang=nl) telde je wat Nederlandse overheidsorganisaties over de eigen algoritmes schrijven; hier zoomde je uit naar hoe de overheid AI als geheel stuurt. De WRR noemde AI een systeemtechnologie, met vijf opgaven voor de samenleving; de overheid financierde AiNed, GPT-NL en een AI-fabriek, en schreef een visie op generatieve AI; en het Rathenau Instituut waarschuwde dat het beleid misschien niet genoeg is. Volgens je `per_year` groeide het aandeel bedrijven met 10 of meer werknemers dat AI gebruikt met bijna 5 punten per jaar, van 13,1% in 2021 naar 33% in 2025. Volgens je `gap` lag er in 2025 een kloof van 52 punten tussen de grootste en de kleinste bedrijven, tegen 35 in 2023. Volgens je `first_year` kwam dat aandeel in 2024 voor het eerst boven 20%, en in 2025 boven 30%. In *Wie houdt toezicht op algoritmes in Nederland* zie je wie controleert of de regels voor algoritmes nageleefd worden.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_first_year, result_gap, result_per_year):
    L.wrap_up(result_per_year, result_gap, result_first_year, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
