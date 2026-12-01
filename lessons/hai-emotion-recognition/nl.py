# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-emotion-recognition. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-emotion-recognition", "nl")
    C = L.checks   # count en raised, de verzonnen woordenlijst, berichten en het halfuur hartslag, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wat is een emotie? Basisemoties, dimensies en constructie](/course/open/hai-emotion-theories?lang=nl) en [Tekst: strings](/course/open/py-strings?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_plane():
    quick_plane = L.choice(
        "quick-plane",
        question="Welke twee van deze emotiewoorden liggen op het vlak van valentie en arousal het dichtst bij elkaar?",
        options={
            "calm": "Kalm en blij",
            "right": "Boos en angstig",
            "sad": "Blij en verdrietig",
            "strong": "Moe en opgewonden, want beide zijn sterke gevoelens",
        },
        correct="right",
        why={
            "right": "Goed: allebei onprettig en geactiveerd, een kwart uit elkaar. Kan het lichaam de twee uit elkaar houden, als het lichaam vooral laat zien hoe geactiveerd iemand is?",
            "calm": "Kalm en blij zijn allebei prettig, maar kalm is veel minder geactiveerd: de twee liggen ver uit elkaar. Welke twee woorden zijn allebei onprettig en geactiveerd? Zie [Wat is een emotie? Basisemoties, dimensies en constructie](/course/open/hai-emotion-theories?lang=nl).",
            "sad": "Blij en verdrietig liggen aan tegenovergestelde kanten van het vlak, prettig en onprettig. Welke twee woorden zijn allebei onprettig en geactiveerd? Zie [Wat is een emotie? Basisemoties, dimensies en constructie](/course/open/hai-emotion-theories?lang=nl).",
            "strong": "Moe is kalm en onprettig, en opgewonden is geactiveerd en prettig: tegenovergestelde hoeken. Welke twee woorden zijn allebei onprettig en geactiveerd? Zie [Wat is een emotie? Basisemoties, dimensies en constructie](/course/open/hai-emotion-theories?lang=nl).",
        },
    )
    quick_plane
    return (quick_plane,)


@app.cell(hide_code=True)
def quick_check_index():
    quick_index = L.choice(
        "quick-index",
        question="Wat geeft `\"Sad!\"[0]`?",
        options={
            "second": "`\"a\"`",
            "right": "`\"S\"`, het eerste teken",
            "last": "`\"!\"`, het laatste teken",
            "error": "Een fout, want alleen een lijst heeft een index, en een tekst niet",
        },
        correct="right",
        why={
            "right": "Goed: index 0 is het eerste teken, en een tekst heeft een index voor elk teken, zoals een lijst voor elk element. Wat doe je met de `!` aan het eind, om het woord op te zoeken?",
            "second": "Index 0 is het eerste teken, niet het tweede. Welk teken komt eerst? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
            "last": "Het laatste teken heeft index -1, of hier 3. Welke index heeft het eerste teken? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
            "error": "Een tekst heeft een index voor elk teken, net als een lijst voor elk element. Welke index heeft het eerste teken? Zie [Tekst: strings](/course/open/py-strings?lang=nl).",
        },
    )
    quick_index
    return (quick_index,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wat is een emotie? Basisemoties, dimensies en constructie](/course/open/hai-emotion-theories?lang=nl) zag je dat een gezicht alleen niet laat zien wat iemand voelt. Toch proberen veel systemen emotie te lezen: uit een recensie, een chatbericht, een stem aan de telefoon of een horloge om je pols. Deze les laat zien hoe twee eenvoudige methodes werken, een woordenlijst voor een tekst en een grens voor de hartslag, en waar het bij allebei misgaat. Je werkt met teksten zoals in [Tekst: strings](/course/open/py-strings?lang=nl).

    **Een voorbeeld uit het dagelijks leven.** Een horloge om je pols trilt: "Je stressniveau is hoog." Je rende net de trap op. Het horloge mat je hart, niet je hoofd.
    """)
    return


@app.cell(hide_code=True)
def predict_readers():
    guess_readers = L.guess(
        "readers",
        question="Troiano, Padó en Klinger (2019) vroegen mensen om te schrijven over een gebeurtenis waarbij de schrijver een bepaalde emotie voelde. Vijf andere mensen lazen elke tekst en kozen de emotie die de schrijver het waarschijnlijkst voelde. Bij hoeveel van de 1001 Engelse teksten kozen alle vijf lezers de emotie van de schrijver? Antwoord voordat je verder leest.",
        options={
            "tenth": "Ongeveer één op de tien",
            "right": "Ongeveer de helft",
            "most": "Ongeveer drie op de vier",
            "all": "Bijna allemaal, want elke tekst beschrijft de gebeurtenis achter de emotie",
        },
        reveal="**Ongeveer de helft.** Volgens het paper kozen alle vijf lezers de emotie van de schrijver bij 505 Duitse en 499 Engelse teksten. Bij 782 van de Engelse teksten kozen minstens drie van de vijf lezers de emotie van de schrijver, en bij 74 teksten geen enkele lezer. Lezers die een tekst een label geven, gokken naar wat iemand voelde, en een systeem dat van deze labels leert, doet dat ook.",
    )
    guess_readers
    return (guess_readers,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Affective computing.** Rosalind Picard (1997) beschreef affective computing als rekenwerk dat met emoties te maken heeft, eruit voortkomt of emoties bewust beïnvloedt. **Affective computing** is het vakgebied dat systemen bouwt die menselijke emoties herkennen, interpreteren of zelf tonen, bijvoorbeeld uit tekst, stem, gezicht of hartslag. Een onderdeel daarvan is **emotieherkenning**: inschatten welke emotie iemand toont uit signalen als tekst, stem, gezichtsuitdrukking of hartslag; het verband tussen zulke signalen en wat iemand echt voelt is zwak en verschilt per persoon en cultuur.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Uit tekst: woordenlijsten.** De eenvoudigste methode telt woorden. De NRC Emotion Lexicon van Mohammad en Turney (2013) koppelt 14.182 Engelse woorden aan acht emoties, zoals boosheid, angst, blijdschap en verdriet, en aan positief en negatief. Mensen op Mechanical Turk, een website voor kleine betaalde klusjes, gaven de labels. De gebruiksvoorwaarden vragen om de gegevens niet verder te verspreiden, en deze les gebruikt een eigen woordenlijst. LIWC is een programma dat woorden per soort telt. Volgens de handleiding kan LIWC alleen de woorden uit de eigen woordenboeken tellen. Een woordenlijst leest niet: `not happy` telt als blij.
        """),
        mo.md(r"""
        **Uit gelabelde voorbeelden.** Een model kan ook leren van teksten die mensen een label gaven. GoEmotions (Demszky en anderen, 2020) bevat 58.009 reacties van Reddit, elk met labels uit 27 emoties of neutraal, van drie beoordelaars, allemaal mensen uit India met Engels als moedertaal. Bij 94% van de reacties kozen minstens twee beoordelaars hetzelfde label. De beoordelaars zijn echter lezers: geen van de beoordelaars schreef de reactie, en elk label is een gok naar wat iemand voelde.
        """),
        mo.md(r"""
        **Uit het lichaam.** Picard, Vyzas en Healey (2001) maten vier signalen van één persoon, waaronder de polsslag en hoe goed de huid stroom geleidt, eenmaal per dag, ruim twintig dagen lang, terwijl de persoon elk van acht gevoelens probeerde te voelen, zoals boosheid, rouw, blijdschap en eerbied. Een programma hield de acht in 81% van de gevallen goed uit elkaar; willekeurig gokken is één keer op de acht goed. Toch zaten de metingen van verschillende emoties op dezelfde dag dichter bij elkaar dan de metingen van dezelfde emotie op verschillende dagen. Een snelle hartslag zegt iets over arousal, en weinig over welke emotie: op de trap slaat het hart ook sneller.
        """),
        mo.md(r"""
        **De wet.** In de Europese Unie verbiedt de AI Act (Verordening (EU) 2024/1689) sinds 2 februari 2025 AI-systemen die emoties van mensen afleiden op het werk en in het onderwijs, tenzij het systeem bedoeld is om medische redenen of voor de veiligheid. De wet omschrijft een systeem voor emotieherkenning als een systeem dat werkt op basis van biometrische gegevens, zoals een gezicht, een stem of een hartslag, en volgens de richtsnoeren van de Europese Commissie (februari 2025) vallen systemen die alleen geschreven tekst lezen buiten het verbod. De wet geeft ook de reden: er zijn ernstige twijfels over de wetenschappelijke basis van AI-systemen die emoties willen herkennen of afleiden, vooral omdat mensen emoties heel verschillend uiten, per cultuur, per situatie en zelfs binnen één persoon. Gecontroleerd op 1 december 2026; dit is geen juridisch advies. In Oefening 1 telt `count(text, words)` de emotiewoorden in een tekst, en in Oefening 2 vindt `raised(beats, rest)` de minuten met een verhoogde hartslag.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **affective computing** | ə-FEK-tiv kom-PJOE-ting | het vakgebied dat systemen bouwt die menselijke emoties herkennen, interpreteren of zelf tonen, bijvoorbeeld uit tekst, stem, gezicht of hartslag | — |
        | **emotieherkenning** | ee-MOO-sie-her-ken-ning | inschatten welke emotie iemand toont uit signalen als tekst, stem, gezichtsuitdrukking of hartslag; het verband tussen zulke signalen en wat iemand echt voelt is zwak en verschilt per persoon en cultuur | `count(text, words)`, `raised(beats, rest)` |
        """),
        L.watch_out("De woordenlijst van twaalf woorden, de zes berichten aan een webwinkel, het halfuur hartslag, de zin van het uitgewerkte voorbeeld en de systemen van Oefening 3 zijn verzonnen door de course. De studies en de getallen daaruit zijn echt, zoals de 58.009 reacties van GoEmotions en de 81% van Picard, Vyzas en Healey."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je emotiewoorden in een tekst, of een verhoogde hartslag:

    1. Splits de tekst in woorden, en schrijf elk woord zoals de woordenlijst het schrijft: in kleine letters, zonder leestekens aan de uiteinden.
    2. Zoek elk woord op in de woordenlijst, en tel de woorden van elke emotie.
    3. Vergelijk voor het hart elke minuut met de eigen rusthartslag van de persoon plus een marge, en niet met één getal voor iedereen.
    4. Noem wat je gemeten hebt: emotiewoorden in een tekst, of een verhoogde hartslag, en niet wat iemand voelde.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `text.split()` knipt een tekst bij de spaties in een lijst van woorden. `word.lower()` geeft een woord in kleine letters, en `word.strip(".,!?")` haalt de tekens `.,!?` van beide uiteinden van een woord. De `for`-loop drukt elk woord drie keer af: zoals het is, in kleine letters, en zonder leestekens. Voer de cel uit.
    """)
    return


@app.cell
def example_split():
    text = "So happy, so glad!"
    for word in text.split():
        print(word, word.lower(), word.strip(".,!?"))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `split` laat de leestekens bij het woord: `happy,` houdt de komma en `glad!` het uitroepteken. `lower` verandert alleen de hoofdletters, en `strip` alleen de uiteinden. In Oefening 1 combineer je allebei, zodat `Happy!` het woord `happy` uit de woordenlijst wordt, en in Oefening 2 ga je van woorden naar hartslagen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_count():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Emotiewoorden tellen

        `count(text, words)` telt hoe vaak de woorden van elke emotie in een tekst voorkomen. `text` is een tekst, en `words` is een woordenlijst: een dictionary van een woord naar de emotie van het woord, zoals `{"happy": "joy"}`. De functie loopt woord voor woord door `text.split()` en maakt van elk `word` een `clean`. Staat `clean` in `words`, dan zoekt de functie de `emotion` op en telt 1 op bij `counts` met `counts.get(emotion, 0) + 1`. Vervang de `...` door `word` in kleine letters, zonder de tekens `.,!?` aan de uiteinden.

        De check roept `count("so happy, so glad!", {"happy": "joy", "glad": "joy"})` aan, en dat moet `{"joy": 2}` geven. Daarna `count("i hate it. so angry, so sad.", {"hate": "anger", "angry": "anger", "sad": "sadness"})`, dat `{"anger": 2, "sadness": 1}` moet geven, en `count("not scared at all", {"scared": "fear"})`, dat `{"fear": 1}` moet geven: een woordenlijst ziet de `not` niet. Daarna meer gevallen, met de zes berichten uit de afbeelding erbij.
        """),
        L.task("Schrijf het woord zoals de woordenlijst het schrijft: in kleine letters, zonder leestekens aan de uiteinden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_count():
    box_count = L.code_box("count", lines=9)
    box_count
    return (box_count,)


@app.cell(hide_code=True)
def check_count(box_count):
    result_count = L.check("count", box_count.value)
    result_count
    return (result_count,)


@app.cell(hide_code=True)
def hints_count():
    L.hints(
        "count",
        [
            "`word.lower()` geeft `word` in kleine letters, en `.strip(\".,!?\")` haalt de tekens `.,!?` van de uiteinden. Een method kan op een andere method volgen: de tweede werkt op wat de eerste geeft. `clean` krijgt het resultaat.",
            "Controleer met de hand met `count(\"Sad, so sad.\", {\"sad\": \"sadness\"})`: `Sad,` wordt `sad`, en `sad.` wordt ook `sad`, twee woorden uit de lijst. De check verwacht dus `{\"sadness\": 2}`.",
            "`        clean = ___`",
        ],
        why="`word.lower().strip(\".,!?\")` maakt eerst elke hoofdletter klein, en haalt daarna `.,!?` van beide uiteinden, zodat `Happy!` het woord `happy` wordt. De andere volgorde werkt net zo goed. De check laat eerst gevallen zien met alleen kleine letters, en een functie zonder `lower()` gaat pas bij de andere gevallen mis.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_raised():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een verhoogde hartslag

        `raised(beats, rest)` geeft de minuten waarin het hart meer dan 20 slagen boven de rusthartslag slaat. `beats` is een lijst van hartslagen, één per minuut, en `rest` is de rusthartslag van dezelfde persoon. De functie loopt met `range(len(beats))` door de nummers van de minuten, `i`, en voegt `i` met `minutes.append(i)` toe aan `minutes` als de voorwaarde klopt. Vervang de `...` door de voorwaarde: de hartslag in minuut `i`, `beats[i]`, ligt meer dan 20 boven `rest`.

        De check roept `raised([70, 95, 88, 100], 70)` aan, en dat moet `[1, 3]` geven. Daarna `raised([60, 60, 85], 60)`, dat `[2]` moet geven, en `raised([75, 80], 75)`, dat `[]` moet geven. Daarna meer gevallen, met het halfuur uit de afbeelding erbij.
        """),
        L.task("Vergelijk de hartslag in minuut i met de rusthartslag plus 20."),
    ])
    return


@app.cell(hide_code=True)
def exercise_raised():
    box_raised = L.code_box("raised", lines=7)
    box_raised
    return (box_raised,)


@app.cell(hide_code=True)
def check_raised(box_raised):
    result_raised = L.check("raised", box_raised.value)
    result_raised
    return (result_raised,)


@app.cell(hide_code=True)
def hints_raised():
    L.hints(
        "raised",
        [
            "`beats[i]` is de hartslag in minuut `i`, en `rest + 20` ligt 20 slagen boven de rusthartslag. `if` heeft een vergelijking nodig: waar of onwaar, zoals `a > b`.",
            "Controleer met de hand met `raised([65, 90, 80], 65)`: 65 + 20 = 85, en alleen minuut 1, met 90, ligt boven 85. De check verwacht dus `[1]`.",
            "`        if ___:`",
        ],
        why="`beats[i] > rest + 20` vergelijkt de hartslag in minuut `i` met de rusthartslag plus 20. Met `>=` telt een hartslag van precies 85 ook mee, terwijl 85 precies 20 boven de rust ligt, en niet meer. De check laat eerst gevallen zien zonder hartslag van precies 20 boven de rust, en `>=` gaat pas bij de andere gevallen mis.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_ban():
    mo.md(r"""
    ### Oefening 3. Wat verbiedt de wet?

    Gebruik wat je over de AI Act las.
    """)
    return


@app.cell(hide_code=True)
def choice_ban_system():
    choice_ban = L.choice(
        "ban",
        question="Welk van deze verzonnen systemen verbiedt de AI Act sinds 2 februari 2025 in de Europese Unie?",
        options={
            "words": "Een woordenlijst die emotiewoorden telt in de recensies van een webwinkel",
            "right": "Een camera in een klaslokaal die aan gezichten afleest of leerlingen verdrietig zijn",
            "therapy": "Een app waarmee een therapeut volgt hoe een patiënt zich voelt, voor de behandeling",
            "none": "Geen van de drie, want de wet verbiedt alleen systemen die emotie uit geschreven woorden lezen",
        },
        correct="right",
        why={
            "right": "Goed: een gezicht is een biometrisch gegeven, een school is een onderwijsinstelling, en de camera heeft geen medische reden of veiligheidsreden. Zou de camera bij veel gezichten eigenlijk wel gelijk hebben?",
            "words": "Een woordenlijst leest geschreven tekst, geen biometrische gegevens zoals een gezicht, een stem of een hartslag, en de richtsnoeren van de Commissie laten een woordenlijst buiten het verbod. Welk systeem leest het lichaam van mensen op school of op het werk?",
            "therapy": "Het verbod maakt een uitzondering om medische redenen of voor de veiligheid, zoals therapie. Welk systeem leest het lichaam van mensen op school of op het werk?",
            "none": "Het is net andersom: het verbod gaat over biometrische gegevens, zoals een gezicht of een stem, en geschreven tekst valt erbuiten. Welk systeem leest het lichaam van mensen op school of op het werk?",
        },
    )
    choice_ban
    return (choice_ban,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat is een emotie? Basisemoties, dimensies en constructie](/course/open/hai-emotion-theories?lang=nl) zag je dat een gezicht alleen niet laat zien wat iemand voelt. Hier geldt hetzelfde voor woorden en voor het hart. Met je `count` vindt de verzonnen woordenlijst 10 emotiewoorden in zes berichten, maar telt `not happy` als blij, en met je `raised` stijgt de hartslag bij de trap, een schrik en goed nieuws evengoed, en helemaal niet bij verdrietig nieuws. Zoals in [Tekst: strings](/course/open/py-strings?lang=nl) werkte je met de tekens van een tekst, hier om elk woord schoon te maken voordat je het opzoekt. De AI Act verbiedt emotieherkenning uit biometrische gegevens op het werk en op school. In *Kan een machine creatief zijn? Soorten creativiteit en hoe je creativiteit beoordeelt* kijk je naar wat AI maakt, en naar hoe mensen dat beoordelen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_ban, result_count, result_raised):
    L.wrap_up(result_count, result_raised, choice_ban)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
