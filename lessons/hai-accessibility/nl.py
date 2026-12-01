# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-accessibility. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-accessibility", "nl")
    C = L.checks   # contrast en luminance, de verzonnen busapp met zes kleurparen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rounds():
    quick_rounds = L.choice(
        "quick-rounds",
        question="Volgens het model van Nielsen en Landauer vinden vijf testgebruikers ongeveer 85% van de problemen van een ontwerp. Een team kan 15 testgebruikers betalen. Wat raadde Nielsen aan?",
        options={
            "all": "Eén test met alle 15 gebruikers",
            "right": "Drie tests met vijf gebruikers, met verbeteringen ertussen",
            "one": "Eén test met vijf gebruikers",
            "none": "Geen testgebruikers, want een SUS-vragenlijst na de lancering vindt dezelfde problemen",
        },
        correct="right",
        why={
            "right": "Goed: elke ronde verbetert wat vijf gebruikers vonden, en de volgende vijf testen het nieuwe ontwerp. Maar als alle vijf zonder moeite zien, horen en bewegen, mist de test hele groepen problemen. Wie hoort er bij de vijf testers?",
            "all": "Vijftien gebruikers tegelijk vinden steeds dezelfde problemen. Wat raadde Nielsen aan voor een budget van 15? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
            "one": "Eén test met vijf vindt de meeste problemen, maar niet de problemen die de verbeteringen meebrengen. Wat raadde Nielsen aan voor een budget van 15? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
            "none": "De SUS geeft een score, niet de problemen erachter, en een lancering is laat om de problemen te vinden. Wat raadde Nielsen aan voor een budget van 15? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
        },
    )
    quick_rounds
    return (quick_rounds,)


@app.cell(hide_code=True)
def quick_check_oz():
    quick_oz = L.choice(
        "quick-oz",
        question="Een verzonnen team test een spraakassistent die nog niet bestaat: een verborgen mens antwoordt, terwijl de testers denken dat een computer antwoordt. Hoe heet deze test?",
        options={
            "persona": "Een persona",
            "right": "Een Wizard of Oz-test",
            "sus": "De SUS",
            "scale": "Een test van de System Usability Scale, want de testers vullen achteraf tien stellingen in",
        },
        correct="right",
        why={
            "right": "Goed: Kelley deed zo'n test in 1984, en de testers horen achteraf wat er echt gebeurde. Juist bij spraakassistenten raken sommige mensen buitengesloten. Welke sprekers horen in zo'n test thuis?",
            "persona": "Een persona is een verzonnen gebruiker en geen test: een persona houdt een team bij dezelfde mensen. Hoe heet een test met een verborgen mens? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
            "sus": "De SUS is een vragenlijst van tien stellingen, na een test. Hoe heet een test met een verborgen mens? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
            "scale": "De testers vullen achteraf misschien de SUS in, maar zo heet de test zelf niet. Hoe heet een test met een verborgen mens? Zie [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl).",
        },
    )
    quick_oz
    return (quick_oz,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een systeem is er voor de gebruikers, maar makers denken al snel aan gebruikers zoals de makers zelf: mensen die het scherm goed zien, het geluid horen, een muis stil houden en zonder moeite lezen. De Wereldgezondheidsorganisatie schat dat 1,3 miljard mensen een ernstige beperking hebben: 16% van de wereldbevolking, of 1 op de 6 mensen. Nog veel meer mensen hebben een tijd lang een belemmering: een gebroken arm, een telefoon in fel zonlicht, een lawaaierige trein, ogen die ouder worden. In [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl) testte je een ontwerp met vijf gebruikers. Zien, horen en bewegen alle vijf zonder moeite, dan mist de test de problemen van iedereen bij wie dat anders gaat. Deze les gaat over ontwerpen voor iedereen, over AI als hulp, en over één regel om uit te rekenen: het contrast tussen tekst en achtergrond.

    **Een voorbeeld uit het dagelijks leven.** Een hellingbaan bij de ingang van een gebouw is er voor mensen in een rolstoel. Toch helpt de hellingbaan net zo goed iemand met een kinderwagen, een koffer op wieltjes of een steekwagen. Met ondertiteling bij een video gaat het net zo: gemaakt voor mensen die het geluid niet horen, en gelezen door iedereen in een stille trein zonder koptelefoon.
    """)
    return


@app.cell(hide_code=True)
def predict_contrast():
    guess_contrast = L.guess(
        "low-contrast",
        question="Elk jaar test WebAIM de homepages van de miljoen populairste websites op toegankelijkheidsproblemen. Op welk deel van de homepages vond WebAIM in februari 2026 tekst met te weinig contrast? Antwoord voordat je verder leest.",
        options={
            "few": "Ongeveer 10%",
            "third": "Ongeveer 35%",
            "right": "Ongeveer 84%",
            "all": "Allemaal, want bijna elke homepage heeft wel wat lichtgrijze tekst",
        },
        reveal="**83,9%.** Tekst met te weinig contrast was de meest voorkomende fout, nog vaker dan afbeeldingen zonder tekstalternatief, op 53,1% van de homepages. Gemiddeld vond WebAIM per homepage 34 verschillende plekken met tekst met te weinig contrast, 15% meer dan in 2025. En 95,9% van de homepages had fouten tegen WCAG 2. Contrast is een fout die een programma kan vinden, want contrast is een berekening, en in deze les schrijf je de berekening zelf.",
    )
    guess_contrast
    return (guess_contrast,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Toegankelijk ontwerpen.** **Toegankelijkheid** is hoe goed mensen met een beperking of een andere belemmering een product of dienst kunnen gebruiken; AI kan helpen, zoals met automatische ondertiteling, maar ook mensen buitensluiten, zoals met spraaksystemen die vastlopen op afwijkende spraak. Een ontwerp is toegankelijk als mensen het op meer dan één manier kunnen gebruiken: de tekst lezen, of laten voorlezen; het geluid van een video horen, of meelezen; een muis gebruiken, of alleen het toetsenbord, of de eigen stem.
        """),
        mo.md(r"""
        **AI als hulpmiddel.** Meerdere hulpmiddelen voor mensen met een beperking werken met AI. In 2009 schreef YouTube dat ondertitels maken veel makkelijker werd, dankzij automatische spraakherkenning (ASR). Een ondertitel is hier de tekst van wat er in een video gezegd wordt, in beeld, voor mensen die het geluid niet horen. Let op: in het Engels heet een ondertitel een caption, en in AI voor beelden is een caption iets anders, een zin die een afbeelding beschrijft. YouTube voegde eraan toe dat de techniek het best werkt bij video's met goed geluid en duidelijk gesproken Engels. Voor mensen die weinig of niets zien, beschrijven apps wat een telefooncamera ziet, en lezen apps tekst voor. Microsoft schreef in 2019 over de app Seeing AI, uit sinds 2017, dat de app helpt bij het lezen van gedrukte tekst in boeken, menukaarten, straatnaamborden en handgeschreven briefjes. In 2023 kreeg de app Be My Eyes de Virtual Volunteer: een AI-assistent voor elke vraag over een foto. Lukt een antwoord niet, dan biedt de app vanzelf een ziende vrijwilliger aan.
        """),
        mo.md(r"""
        **Waar AI mensen buitensluit.** Een hulpmiddel helpt alleen als het werkt voor wie het nodig heeft. In 2019 schreef Google Research over Project Euphonia dat systemen voor spraakherkenning vooral getraind worden op gewone spraak, zodat groepen zoals mensen met een spraakstoornis of een zwaar accent er minder aan hebben. ALS is een ziekte van de zenuwen die de spieren bewegen, en bij ongeveer 25% van de mensen met ALS is onduidelijke spraak het eerste symptoom. Spraakbesturing kan dan tekortschieten: de techniek sluit deze mensen in feite uit. Ook beschrijvingen kunnen fout zijn. Gonzalez en anderen (2024) lieten 16 blinde en slechtziende mensen twee weken lang een app gebruiken met AI-beschrijvingen van foto's. De beschrijvingen kregen 2,76 op 5 voor tevredenheid en 2,43 op 4 voor vertrouwen: volgens de onderzoekers moeten de beschrijvingen nog flink beter worden om tevreden te stellen en vertrouwen te verdienen. Test een hulpmiddel dus met de mensen die het gebruiken.
        """),
        mo.md(r"""
        **Toetsbare regels.** Goede bedoelingen zijn moeilijk te controleren. Het W3C maakt standaarden voor het web, en schreef toetsbare regels. **WCAG**, kort voor Web Content Accessibility Guidelines, zijn de toegankelijkheidsrichtlijnen voor webinhoud van het W3C: toetsbare regels die webinhoud bruikbaar maken voor mensen met een beperking, elk op een niveau, zoals AA of het strengere AAA. WCAG 2.0 is van 11 december 2008, en WCAG 2.2 van 5 oktober 2023. Wetten verwijzen naar deze regels. In de EU stelt de European Accessibility Act, een richtlijn uit 2019, toegankelijkheidseisen aan producten en diensten, en de wet geldt vanaf 28 juni 2025. In Nederland vroeg een besluit uit 2018 aan overheidsinstanties om websites en apps toegankelijk te maken volgens de Europese norm EN 301 549, met daarin de richtlijnen van WCAG 2.0. Dit is geen juridisch advies, en wetten veranderen: zoek op wat vandaag geldt.
        """),
        mo.md(r"""
        **Contrast.** Eén regel van WCAG gaat over hoe goed tekst afsteekt tegen de achtergrond. Succescriterium 1.4.3 vraagt op niveau AA een contrastverhouding van minstens 4,5 op 1 voor tekst en afbeeldingen van tekst, en minstens 3 op 1 voor grote tekst: tekst van minstens 18 punt, of 14 punt vet. Niveau AAA vraagt minstens 7 op 1. Waarom 4,5? Volgens WCAG vangt 4,5 op 1 op hoeveel contrast mensen minder goed zien bij een gezichtsscherpte van ongeveer 20/40, en 20/40 geldt als gewone gezichtsscherpte van ouderen rond de 80 jaar.
        """),
        mo.md(r"""
        **Contrast berekenen.** De **contrastverhouding** is een getal van 1 tot 21 voor hoeveel een tekstkleur en de achtergrond verschillen in lichtheid: de relatieve luminantie van de lichtste kleur plus 0,05, gedeeld door de relatieve luminantie van de donkerste kleur plus 0,05. In de formule van WCAG: `(L1 + 0.05) / (L2 + 0.05)`, met L1 de relatieve luminantie van de lichtste kleur en L2 de relatieve luminantie van de donkerste. De relatieve luminantie is de relatieve helderheid van een kleur, van 0 voor het donkerste zwart tot 1 voor het lichtste wit. Een scherm mengt elke kleur uit rood, groen en blauw, elk van 0 tot 255. Toch is een stap van 0 tot 255 geen vaste hoeveelheid licht. WCAG deelt elk kanaal door 255 en maakt het kanaal lineair, tot een hoeveelheid licht van 0 tot 1, en weegt de drie zoals het oog de kleuren ziet: `L = 0.2126 * R + 0.7152 * G + 0.0722 * B`. Groen telt bijna tien keer zo zwaar als blauw. De grens is scherp, en WCAG rondt niet af: zelfs 4,49 op 1 haalt 4,5 op 1 niet. In Oefening 1 berekent `contrast(l1, l2)` de contrastverhouding, en in Oefening 2 berekent `luminance(rgb)` de relatieve luminantie.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Dezelfde regel vraagt meer van kleine tekst dan van grote tekst, en niveau AAA vraagt meer dan niveau AA.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **toegankelijkheid** | toe-GANG-kə-lək-heit | hoe goed mensen met een beperking of een andere belemmering een product of dienst kunnen gebruiken; AI kan helpen, zoals met automatische ondertiteling, maar ook mensen buitensluiten, zoals met spraaksystemen die vastlopen op afwijkende spraak | — |
        | **WCAG** | wee-see-aa-GEE | de toegankelijkheidsrichtlijnen voor webinhoud van het W3C: toetsbare regels die webinhoud bruikbaar maken voor mensen met een beperking, elk op een niveau, zoals AA of het strengere AAA | `luminance(rgb)` |
        | **contrastverhouding** | kon-TRAST-vər-hou-ding | een getal van 1 tot 21 voor hoeveel een tekstkleur en de achtergrond verschillen in lichtheid: de relatieve luminantie van de lichtste kleur plus 0,05, gedeeld door de relatieve luminantie van de donkerste kleur plus 0,05 | `contrast(l1, l2)` |
        """),
        L.watch_out("De busapp met zes kleurparen, de grijstinten van het uitgewerkte voorbeeld en het museum van Oefening 3 zijn verzonnen door de course. De onderzoeken, de regels van WCAG en de getallen zijn echt, zoals 4,5 op 1 voor gewone tekst, en de 83,9% van de homepages met tekst met te weinig contrast in 2026."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo controleer je of tekst genoeg afsteekt tegen de achtergrond:

    1. Schrijf beide kleuren als rood, groen en blauw, elk van 0 tot 255.
    2. Deel elk kanaal door 255, en maak het kanaal lineair: tot en met `0.04045` deel je door `12.92`, en daarboven reken je `((c + 0.055) / 1.055) ** 2.4` uit.
    3. Weeg de drie kanalen, `0.2126` voor rood, `0.7152` voor groen en `0.0722` voor blauw, en tel de drie op: zo krijg je de relatieve luminantie, van 0 tot 1.
    4. Tel bij beide luminanties 0,05 op, en deel de lichtste door de donkerste.
    5. Vergelijk met 4,5 voor gewone tekst en 3 voor grote tekst, zonder af te ronden.

    Een goede contrastverhouding maakt een systeem nog niet toegankelijk: test het systeem met de mensen die het gaan gebruiken.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Welk grijs is het lichtste grijs dat op wit nog 4,5 op 1 haalt? Een grijs heeft evenveel rood, groen en blauw, en de drie weegfactoren zijn samen 1, zodat de relatieve luminantie van een grijs de lineaire waarde van één kanaal is. Wit heeft een relatieve luminantie van 1. De `for`-loop probeert vier grijstinten: `c` is het kanaal van 0 tot 1, lineair gemaakt met de formule voor waarden boven `0.04045`, en `ratio` is de contrastverhouding met wit. `round(ratio, 2)` rondt af op twee decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_grays():
    for gray in [117, 118, 119, 120]:
        c = gray / 255
        c = ((c + 0.055) / 1.055) ** 2.4
        ratio = (1 + 0.05) / (c + 0.05)
        print(gray, round(ratio, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Grijs 117 en grijs 118 halen de grens op wit, met 4,61 en 4,54, en grijs 119 niet, met 4,48: één stap van de 255 beslist. De tijd van de volgende bus in de verzonnen busapp staat in grijs 119. In Oefening 1 schrijf je de contrastverhouding voor elke twee luminanties, en in Oefening 2 de relatieve luminantie van elke kleur.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_contrast():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De contrastverhouding

        `contrast(l1, l2)` geeft de contrastverhouding van twee kleuren met relatieve luminanties `l1` en `l2`, in willekeurige volgorde: tekst kan donkerder of lichter zijn dan de achtergrond. `max(l1, l2)` geeft de grootste van de twee: `lighter` is de luminantie van de lichtste kleur. `min(l1, l2)` geeft de kleinste: `darker` is de luminantie van de donkerste kleur. Vervang de `...` door de contrastverhouding van WCAG.

        De check roept `contrast(0.45, 0.05)` aan, en dat moet `5.0` geven. Daarna `contrast(0.7, 0.2)`, dat `3.0` moet geven, en `contrast(1.0, 0.0)`, dat `21.0` moet geven. Daarna meer gevallen, met de zes kleurparen van de afbeelding erbij.
        """),
        L.task("Geef de verhouding van WCAG: de lichtste luminantie tegenover de donkerste, elk met 0,05 erbij."),
    ])
    return


@app.cell(hide_code=True)
def exercise_contrast():
    box_contrast = L.code_box("contrast", lines=5)
    box_contrast
    return (box_contrast,)


@app.cell(hide_code=True)
def check_contrast(box_contrast):
    result_contrast = L.check("contrast", box_contrast.value)
    result_contrast
    return (result_contrast,)


@app.cell(hide_code=True)
def hints_contrast():
    L.hints(
        "contrast",
        [
            "`lighter` en `darker` bevatten de twee luminanties, de lichtste eerst, en `return` geeft het resultaat terug. WCAG telt bij elke luminantie 0,05 op en deelt pas daarna, en haakjes laten Python eerst optellen en dan delen.",
            "Controleer met de hand met `contrast(0.0, 1.0)`: de lichtste luminantie is `1.0` en de donkerste `0.0`, en 1,05 gedeeld door 0,05 is 21. De check verwacht dus `21.0`.",
            "`    return ___`",
        ],
        why="`(lighter + 0.05) / (darker + 0.05)` geeft 1 voor twee gelijke kleuren en 21 voor zwart op wit. Zonder haakjes deelt `(lighter + 0.05) / darker + 0.05` alleen door `darker`, en `lighter / darker` deelt door nul bij zwart. Met `l1` en `l2` in plaats van `lighter` en `darker` krijgt donkere tekst op een lichte achtergrond een verhouding onder 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_luminance():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De relatieve luminantie

        `luminance(rgb)` geeft de relatieve luminantie van een kleur `rgb`: een lijst met rood, groen en blauw, elk van 0 tot 255. `weights` bevat de weegfactoren van rood, groen en blauw, en `total` begint bij 0. `for i in range(3):` loopt door de drie kanalen: `c` is kanaal `i` van 0 tot 1, en de `if` en de `else` maken het kanaal lineair, met de formule van het recept. Vervang de `...` door wat kanaal `i` bij `total` optelt.

        De check roept `luminance([255, 0, 0])` aan, en dat moet `0.2126` geven. Daarna `luminance([0, 255, 0])`, dat `0.7152` moet geven, en `luminance([255, 255, 0])`, dat `0.9278` moet geven. Daarna meer gevallen, met de zes kleuren van de afbeelding en een paar grijstinten erbij.
        """),
        L.task("Tel elk kanaal op, lineair gemaakt, maal de weegfactor van dat kanaal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_luminance():
    box_luminance = L.code_box("luminance", lines=12)
    box_luminance
    return (box_luminance,)


@app.cell(hide_code=True)
def check_luminance(box_luminance):
    result_luminance = L.check("luminance", box_luminance.value)
    result_luminance
    return (result_luminance,)


@app.cell(hide_code=True)
def hints_luminance():
    L.hints(
        "luminance",
        [
            "`c` is kanaal `i`, lineair gemaakt, en `weights[i]` is de weegfactor van dat kanaal: `0.2126` voor rood, `0.7152` voor groen en `0.0722` voor blauw. `total = total + ...` telt wat na de `+` staat op bij `total`.",
            "Controleer met de hand met `luminance([0, 0, 255])`: rood en groen tellen 0 op, en blauw wordt `1.0` en telt de weegfactor van blauw op. De check verwacht dus `0.0722`.",
            "`        total = total + ___`",
        ],
        why="`weights[i] * c` telt elk kanaal mee naar hoe licht het oog het kanaal ziet: groen telt bijna tien keer zo zwaar als blauw. `weights[i] * rgb[i] / 255` slaat de lineaire stap over, en geeft alleen hetzelfde bij kanalen van 0 en 255: het grijs van de tijd van de volgende bus krijgt dan 0,467 in plaats van 0,184.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Foto's zonder beschrijving

    Gebruik wat je las over AI als hulpmiddel.
    """)
    return


@app.cell(hide_code=True)
def choice_which_photos():
    choice_which = L.choice(
        "which",
        question="Een verzonnen museum wil een website die werkt voor blinde bezoekers, met een programma dat de pagina voorleest. De 4000 foto's hebben geen tekst met een beschrijving. Wat past bij wat je las?",
        options={
            "right": "AI beschrijvingen laten voorstellen, en mensen laten controleren",
            "trust": "AI elke foto laten beschrijven, en alles ongecontroleerd publiceren",
            "skip": "De foto's zonder beschrijving laten",
            "remove": "De foto's weghalen, want blinde bezoekers hebben toch niets aan een foto",
        },
        correct="right",
        why={
            "right": "Goed: AI maakt 4000 beschrijvingen haalbaar, en mensen vangen de fouten op, en dat is nodig: de 16 gebruikers in het onderzoek van Gonzalez en anderen gaven AI-beschrijvingen 2,43 op 4 voor vertrouwen. Be My AI biedt net zo een ziende vrijwilliger aan als de AI een vraag niet kan beantwoorden. Wie zou je vragen om de beschrijvingen te testen?",
            "trust": "AI-beschrijvingen bevatten nog fouten: blinde en slechtziende gebruikers gaven de beschrijvingen 2,76 op 5 voor tevredenheid. Wie moet de beschrijvingen controleren voordat de beschrijvingen online gaan?",
            "skip": "Dan hoort een blinde bezoeker niets over de foto's, en WebAIM vond afbeeldingen zonder tekstalternatief op 53,1% van de homepages. Wat kan 4000 beschrijvingen haalbaar maken?",
            "remove": "De foto's vertellen ziende bezoekers iets wat een goede beschrijving ook aan blinde bezoekers kan vertellen. Wat kan 4000 beschrijvingen haalbaar maken?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Ontwerpen met gebruikers: persona's, Wizard of Oz en usabilitytests](/course/open/hai-user-centred-design?lang=nl) testte je een ontwerp met vijf gebruikers. Hier keek je naar de gebruikers die zo'n test makkelijk mist, naar AI die helpt en tekortschiet, en naar één regel van WCAG om uit te rekenen. Met je `luminance` en `contrast` halen drie van de zes kleurparen van de verzonnen busapp de grens en drie niet: de hint in het zoekvak met 2,85, de waarschuwing voor vertraging met 1,51, en de tijd van de volgende bus met 4,48. In *Waarom we machines als mensen behandelen* kijk je waarom mensen tegen computers praten alsof computers mensen zijn.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_contrast, result_luminance):
    L.wrap_up(result_contrast, result_luminance, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
