# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-neuroethics. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-neuroethics", "nl")
    C = L.checks   # used and verdict, the made-up users and uses of brain data, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Het brein lezen: brain-computer interfaces](/course/open/neuro-bci?lang=nl) en [Wat is privacy?](/course/open/rai-what-is-privacy?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bci():
    quick_bci = L.choice(
        "quick-bci",
        question="Een P300-speller laat de rijen en kolommen van een rooster met letters oplichten. Wat leest de speller uit het EEG?",
        options={
            "thoughts": "Het woord waar iemand aan denkt",
            "right": "Welke flits een reactie kreeg, ongeveer 300 ms later",
            "where": "De plek in het brein waar elke letter zit",
            "every": "Elke letter van elke persoon tegelijk, zonder training of herhaalde flitsen, want de P300 ziet er bij iedereen hetzelfde uit",
        },
        correct="right",
        why={
            "right": "Goed: een P300-speller leest één klein signaal, de reactie op de flits van de letter waar iemand op let. Toch kunnen hersendata meer zeggen, en daar begint deze les.",
            "thoughts": "Een speller leest geen woorden uit het brein: de speller vindt alleen welke flits een reactie kreeg. Wat vangt de speller op? Zie [Het brein lezen: brain-computer interfaces](/course/open/neuro-bci?lang=nl).",
            "where": "Het brein bewaart geen letters op een vaste plek voor de speller. Wat vangt de speller op na elke flits? Zie [Het brein lezen: brain-computer interfaces](/course/open/neuro-bci?lang=nl).",
            "every": "De P300 is klein en zit verstopt in ruis, dus heeft een speller herhaalde flitsen en een gemiddelde nodig. Wat vangt de speller op na elke flits? Zie [Het brein lezen: brain-computer interfaces](/course/open/neuro-bci?lang=nl).",
        },
    )
    quick_bci
    return (quick_bci,)


@app.cell(hide_code=True)
def quick_check_flow():
    quick_flow = L.choice(
        "quick-flow",
        question="Een meditatie-app geeft de EEG-data van de gebruikers door aan een verzekeraar, en de verzekeraar bepaalt er premies mee. De gebruikers gingen hiermee akkoord in de voorwaarden van de app. Welke opvatting van privacy ziet toch een probleem?",
        options={
            "secret": "Geheimhouding: de data waren eerst geheim",
            "control": "Zeggenschap: de gebruikers hadden niets te zeggen",
            "right": "Gepaste stroom: de stroom past niet bij de context",
            "none": "Geen van de drie, want data die mensen zelf wilden delen, zijn in alle drie de opvattingen niet meer privé",
        },
        correct="right",
        why={
            "right": "Goed: EEG-data uit een meditatie-app passen bij de context van de app, niet bij het bepalen van een premie, en een vinkje in de voorwaarden maakt dat niet vanzelf goed.",
            "secret": "De data waren niet verborgen: de gebruikers deelden de data met de app, en als informatie gedeeld is, ziet geheimhouding geen probleem meer. Welke opvatting kijkt naar waar de data daarna heen gaan? Zie [Wat is privacy?](/course/open/rai-what-is-privacy?lang=nl).",
            "control": "De gebruikers hadden wel iets te zeggen, in elk geval op papier, en gingen akkoord in de voorwaarden. Welke opvatting kijkt of een stroom bij de context past? Zie [Wat is privacy?](/course/open/rai-what-is-privacy?lang=nl).",
            "none": "Eén van de drie opvattingen ziet na toestemming nog steeds een probleem: deze opvatting vraagt of een stroom bij de context past. Welke? Zie [Wat is privacy?](/course/open/rai-what-is-privacy?lang=nl).",
        },
    )
    quick_flow
    return (quick_flow,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een speller leest één klein signaal uit het EEG, maar hersendata kunnen meer zeggen. Er zijn headsets te koop voor slaap, meditatie en concentratie, en wat zo'n headset opneemt, kan bewaard, verkocht en later ontcijferd worden, voor doelen waar niemand naar vroeg. Wie mag hersendata dan opnemen, bewaren en ontcijferen? In deze les schrijf je twee kleine regels in Python: een regel die zegt van wie een app de hersendata mag gebruiken bij opt-in en bij opt-out, en een regel die een toepassing van hersendata toetst aan een paar regels.

    **Een voorbeeld uit het dagelijks leven.** Een dagboek op een bureau is privé, ook zonder slot: wie het leest zonder te vragen, gaat over een grens. Een headset voor het brein werkt als een dagboek dat zichzelf schrijft, met dingen die je nooit zelf wilde opschrijven. Wie zou dat dagboek mogen lezen?
    """)
    return


@app.cell(hide_code=True)
def predict_default():
    guess_default = L.guess(
        "default",
        question="Een verzonnen app voor een headset heeft 100 gebruikers. De app vraagt of de hersendata gebruikt mogen worden voor onderzoek: 20 zeggen ja, 10 zeggen nee, en 70 geven nooit antwoord. Bij opt-in mag de app de data gebruiken van de 20 met een ja. Bij opt-out van hoeveel gebruikers? Antwoord voordat je verder leest.",
        options={
            "same": "20, evenveel: alleen een ja telt",
            "few": "10, de gebruikers met een nee",
            "right": "90: iedereen behalve de 10 met een nee",
            "all": "100, want bij opt-out mag de app de data van elke gebruiker gebruiken, ook van de gebruikers met een nee",
        },
        reveal="**90.** Bij opt-out telt zwijgen als ja: alleen de 10 met een nee blijven buiten. De 70 zonder antwoord maken het verschil tussen 20 en 90, dus beslist de standaard over de meeste data. In oefening 1 schrijf je deze regel.",
    )
    guess_default
    return (guess_default,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat hersendata kunnen zeggen.** In 2012 testten Ivan Martinovic en anderen EEG-headsets voor consumenten, apparaten van een paar honderd dollar. Uit het EEG viel privé-informatie af te leiden, bijvoorbeeld over bankpassen, pincodes, de buurt waar iemand woont en bekende personen. Het effect was bescheiden: de onzekerheid over zulke geheimen daalde met ongeveer 15% tot 40%, vergeleken met zomaar gokken. In 2023 zetten Jerry Tang en anderen fMRI-opnames om in de grote lijn van de verhalen die iemand hoorde, na training op 16 uur aan gesproken verhalen van diezelfde persoon. UNESCO zegt het zo: deze zeer gevoelige data kunnen gedachten, emoties en reacties verraden, en kunnen zonder toestemming gedeeld worden.

        **Nieuwe rechten voor de geest.** In 2017 vroegen de bio-ethici Marcello Ienca en Roberto Andorno zich af of de mensenrechten van nu genoeg zijn voor neurotechnologie, en stelden vier nieuwe rechten voor: het recht op cognitieve vrijheid, op mentale privacy, op mentale integriteit en op psychologische continuïteit. In een blog legt Ienca het tweede recht uit: een recht op mentale privacy zou mensen beschermen tegen inbreuk door anderen op de eigen hersendata zonder toestemming, en tegen het verzamelen van zulke data zonder toestemming. Dat is **mentale privacy**: bescherming van iemands hersendata, en van wat de data over de geest verraden, tegen inzage, verzameling of gebruik door anderen zonder toestemming van de persoon zelf. Zulke rechten heten **neurorechten**: voorgestelde mensenrechten die het brein en de geest beschermen tegen misbruik van neurotechnologie, zoals het recht op mentale privacy, mentale integriteit en cognitieve vrijheid. Een stichting voor neurorechten noemt er vijf, te beginnen met mentale privacy: mensen moeten gegevens over de eigen mentale activiteit kunnen beschermen tegen ongewenste openbaarmaking.

        **Opt-in of opt-out.** In hetzelfde jaar noemden Rafael Yuste, Sara Goering en anderen, de Morningside Group, vier prioriteiten voor neurotechnologie en AI: privacy en toestemming; zeggenschap en identiteit; versterking van de geest; en vooroordelen. Over de eerste prioriteit schreef de groep: bij alle neurale data hoort de keuze om niet te delen de standaard te zijn, en deze keuze moet goed beschermd worden. Dus moet iemand eerst uitdrukkelijk ja zeggen, voordat data van een apparaat gedeeld worden. Bij opt-in blijven data buiten tenzij de persoon ja zegt. Bij opt-out komen data binnen tenzij de persoon nee zegt, dus telt zwijgen als ja. En over verkopen: de groep stelde voor om de verkoop, de commerciële overdracht en het gebruik van neurale data streng te regelen.

        **Wetten.** In oktober 2021 voegde Chili een alinea toe aan de grondwet: de wet moet hersenactiviteit en de informatie daaruit in het bijzonder beschermen. In augustus 2023 droeg het hooggerechtshof van Chili het bedrijf Emotiv op om de data te wissen van de Insight-headset van de persoon die had geklaagd, en liet de gezondheidsautoriteit en de douane het apparaat beoordelen. In april 2024 rekende Colorado neurale data, als deel van biologische data om iemand te herkennen, tot de gevoelige data in de privacywet. Volgens deze wet mag een bedrijf gevoelige data pas verwerken na toestemming van de persoon. Dat is opt-in. In september 2024 voegde Californië neurale data toe aan de gevoelige persoonsgegevens in de wet voor consumentenprivacy, met een recht om het gebruik te beperken: een consument mag een bedrijf op elk moment vragen om het gebruik van zulke gegevens te beperken. Dat ligt dichter bij opt-out.

        **Tussen landen.** In december 2019 spraken de OESO-landen negen principes af voor verantwoorde innovatie in neurotechnologie; het zevende principe luidt: bescherm persoonlijke hersendata en andere informatie uit neurotechnologie. In november 2025 namen de lidstaten van UNESCO een aanbeveling aan over de ethiek van neurotechnologie, met nadruk op uitdrukkelijke toestemming en volledige openheid. Een aanbeveling bindt een land minder sterk dan een wet.

        De afbeelding zet deze stappen op een lijn:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Boven de lijn: de voorstellen van 2017, de grondwet van Chili in 2021 en de wetten van Colorado en Californië in 2024. Eronder: de principes van de OESO in 2019, het hof in Chili in 2023 en de aanbeveling van UNESCO in 2025.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **neurorechten** | NEU-roo-rech-ten | voorgestelde mensenrechten die het brein en de geest beschermen tegen misbruik van neurotechnologie, zoals het recht op mentale privacy, mentale integriteit en cognitieve vrijheid | `verdict(answer, sold)` |
        | **mentale privacy** | men-TAA-le PRIE-vuh-sie | bescherming van iemands hersendata, en van wat de data over de geest verraden, tegen inzage, verzameling of gebruik door anderen zonder toestemming van de persoon zelf | `used(answer, rule)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. Wetten over neurale data verschillen per land en per staat, en veranderen; wat de les erover zegt, geldt per december 2026."),
        L.watch_out("De 100 gebruikers van oefening 1 en de regels van oefening 2 zijn verzonnen door de course, naar de voorstellen en wetten hierboven; geen wet heeft precies deze regels."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een toepassing van hersendata toetsen aan drie regels, verzonnen door de course naar de voorstellen en wetten hierboven:

    1. Worden de data verkocht, dan mag de toepassing niet, wat de persoon ook zei.
    2. Zei de persoon nee, dan mag de toepassing niet.
    3. Zei de persoon ja, dan mag de toepassing.
    4. Gaf de persoon nooit antwoord, dan vraagt de toepassing eerst om toestemming.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.vstack([
        mo.md(r"""
        ### Uitgewerkt voorbeeld

        De antwoorden van vijf verzonnen gebruikers: `"yes"`, `"no"`, of `""`, een lege tekst, voor iemand die nooit antwoord gaf. De loop print voor elk antwoord of het een ja is en of het een nee is. Voer de cel uit.
        """),
    ])
    return


@app.cell
def example_answers():
    answers = ["yes", "", "", "no", "yes"]

    for answer in answers:
        print(answer == "yes", answer == "no")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Een gebruiker zonder antwoord geeft twee keer `False`: geen ja, en geen nee. Bij opt-in laat alleen een ja de data binnen, dus blijft deze gebruiker buiten. Bij opt-out houdt alleen een nee de data buiten, dus telt deze gebruiker mee. In oefening 1 schrijf je de regel voor opt-out. In oefening 2 schrijf je regel 1 en 2 van het recept als één test.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_used():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Opt-in of opt-out

        `used(answer, rule)` zegt of een app iemands hersendata mag gebruiken. `answer` is wat de persoon zei: `"yes"`, `"no"`, of `""` voor iemand die nooit antwoord gaf. `rule` is `"opt-in"` of `"opt-out"`. Bij opt-in geeft de functie `answer == "yes"`: alleen een ja laat de data binnen. De laatste regel is voor opt-out: deze regel hoort `True` te geven voor iedereen behalve de mensen die nee zeiden. Vervang de `...`.

        De check roept `used("yes", "opt-out")` aan, wat `True` moet geven. Daarna `used("no", "opt-out")`, wat `False` moet geven, en `used("yes", "opt-in")`, wat `True` moet geven. Daarna mensen die nooit antwoord gaven.
        """),
        L.task("Laat de data binnen bij opt-out, behalve na een nee."),
    ])
    return


@app.cell(hide_code=True)
def exercise_used():
    box_used = L.code_box("used", lines=5)
    box_used
    return (box_used,)


@app.cell(hide_code=True)
def check_used(box_used):
    result_used = L.check("used", box_used.value)
    result_used
    return (result_used,)


@app.cell(hide_code=True)
def hints_used():
    L.hints(
        "used",
        [
            "`answer` bevat wat de persoon zei: `\"yes\"`, `\"no\"` of `\"\"`. Bij opt-out houdt één antwoord van de drie de data buiten. `==` vraagt of twee waarden gelijk zijn, en `!=` vraagt of twee waarden verschillen.",
            "Reken het na met `used(\"\", \"opt-out\")`, iemand die nooit antwoord gaf. Bij opt-out telt zwijgen als ja, dus verwacht de check `True`. En `used(\"no\", \"opt-out\")` hoort `False` te geven.",
            "`    return ___`",
        ],
        why="`answer != \"no\"` is `True` bij een ja en bij zwijgen, en `False` alleen bij een nee. Dat is opt-out: de data komen binnen, tenzij de persoon nee zegt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verdict():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Drie regels voor hersendata

        `verdict(answer, sold)` toetst een toepassing van hersendata aan het recept. `answer` is `"yes"`, `"no"` of `""`, net als in oefening 1, en `sold` is `True` als de data verkocht worden. De eerste `if` hoort `True` te zijn bij regel 1 en 2: de data worden verkocht, of de persoon zei nee. Dan geeft de functie `"not allowed"`. Anders geeft de functie `"allowed"` na een ja, en `"needs consent"` als de persoon nooit antwoord gaf. Vervang de `...`.

        De check roept `verdict("yes", False)` aan, wat `"allowed"` moet geven. Daarna `verdict("no", False)`, wat `"not allowed"` moet geven, en `verdict("yes", True)`, wat ook `"not allowed"` moet geven. Daarna mensen die nooit antwoord gaven.
        """),
        L.task("Stop elke verkoop, en elk gebruik na een nee."),
    ])
    return


@app.cell(hide_code=True)
def exercise_verdict():
    box_verdict = L.code_box("verdict", lines=7)
    box_verdict
    return (box_verdict,)


@app.cell(hide_code=True)
def check_verdict(box_verdict):
    result_verdict = L.check("verdict", box_verdict.value)
    result_verdict
    return (result_verdict,)


@app.cell(hide_code=True)
def hints_verdict():
    L.hints(
        "verdict",
        [
            "`sold` is al `True` of `False`, dus kan `sold` op zichzelf in een test staan. `answer` bevat wat de persoon zei, en `==` vergelijkt `answer` met een tekst. `or` verbindt twee tests: het geheel is `True` als minstens één van de twee `True` is.",
            "Reken het na met `verdict(\"yes\", True)`: de persoon zei ja, en toch worden de data verkocht, dus stopt regel 1 het gebruik, en verwacht de check `\"not allowed\"`. Bij `verdict(\"\", False)` wordt niets verkocht en zei niemand nee, dus hoort de eerste test `False` te zijn, en eindigt de functie bij `\"needs consent\"`.",
            "`    if ___:`",
        ],
        why="`sold or answer == \"no\"` is `True` bij elke verkoop en bij elke nee. Pas na deze test kijkt de functie naar een ja of naar zwijgen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Elk brein lezen?

    Gebruik wat je weet over mentale privacy.
    """)
    return


@app.cell(hide_code=True)
def choice_which_anyone():
    choice_which = L.choice(
        "which",
        question="In 2023 zetten Jerry Tang en anderen fMRI-opnames om in de grote lijn van de verhalen die iemand hoorde. Kan hetzelfde model het brein van een voorbijganger lezen, zonder te vragen?",
        options={
            "yes": "Ja: eenmaal getraind werkt het model bij elk brein",
            "never": "Nee: fMRI kan het brein niet meten",
            "right": "Nee: het model had uren training op diezelfde persoon nodig, en de medewerking van de persoon",
            "near": "Ja, zolang de voorbijganger dicht genoeg bij de scanner staat om het signaal door de lucht te laten komen",
        },
        correct="right",
        why={
            "right": "Goed: volgens het onderzoek is de medewerking van de persoon nodig, zowel om het model te trainen als om het model toe te passen. De onderzoekers voegen eraan toe dat latere methoden hier misschien omheen kunnen, en vragen om regels die mentale privacy beschermen. Welke regel uit deze les zou je willen voor zo'n model?",
            "yes": "Elk brein is een beetje anders: een model dat op de opnames van één persoon getraind was, deed het bij een ander nauwelijks beter dan toeval. Wat had het model nodig van de persoon die het leest?",
            "never": "fMRI meet het brein wel: fMRI volgt de bloedstroom, seconden na de activiteit. Wat had het model nodig om bij één persoon te werken?",
            "near": "fMRI werkt alleen terwijl de persoon stil in een grote scanner ligt. Wat had het model verder nodig van deze persoon?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Het brein lezen: brain-computer interfaces](/course/open/neuro-bci?lang=nl) las een speller één klein signaal uit het EEG; hier vroeg je wie zulke data mag opnemen, bewaren en ontcijferen. In [Wat is privacy?](/course/open/rai-what-is-privacy?lang=nl) beoordeelden drie opvattingen een stroom van data, en loste toestemming niet elk geval op; mentale privacy stelt dezelfde vragen over het brein. In *Mens en AI als team: van symbiose tot hybride intelligentie* stap je van het brein over naar hoe mensen en AI samenwerken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_used, result_verdict):
    L.wrap_up(result_used, result_verdict, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
