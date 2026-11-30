# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-wason. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-wason", "nl")
    C = L.checks   # the course's breaks and effects, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Snel en langzaam: System 1 en System 2](/course/open/cog-two-systems?lang=nl) en [Keuzes maken: if en else](/course/open/py-if?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_machines():
    quick_machines = L.choice(
        "quick-machines",
        question="Als 5 machines in 5 minuten 5 dingen maken, hoe lang doen 100 machines dan over 100 dingen?",
        options={
            "hundred": "100 minuten",
            "right": "5 minuten: elke machine maakt één ding in 5 minuten",
            "twenty": "20 minuten",
            "unknown": "Dat is niet uit te rekenen zonder de snelheid van elke machine apart, en de vraag noemt geen snelheid",
        },
        correct="right",
        why={
            "right": "Goed: de 100 machines maken elk één ding in dezelfde 5 minuten. In deze les zie je een test van redeneren waarop het eerste antwoord ook bij de meeste mensen fout is.",
            "hundred": "100 minuten is het antwoord dat als eerste opkomt, zoals 10 cent bij de bal. Hoe lang doet één machine over één ding? Zie [Snel en langzaam: System 1 en System 2](/course/open/cog-two-systems?lang=nl).",
            "twenty": "100 is 20 keer 5, maar meer machines werken tegelijk en doen er niet langer over. Hoe lang werkt elke machine aan het eigen ding? Zie [Snel en langzaam: System 1 en System 2](/course/open/cog-two-systems?lang=nl).",
            "unknown": "De vraag geeft de snelheid wel: 5 machines maken 5 dingen in 5 minuten, dus maakt één machine één ding in 5 minuten. Beslist dat feit de vraag? Zie [Snel en langzaam: System 1 en System 2](/course/open/cog-two-systems?lang=nl).",
        },
    )
    quick_machines
    return (quick_machines,)


@app.cell(hide_code=True)
def quick_check_if():
    quick_if = L.choice(
        "quick-if",
        question="`age = 18`. Wat geeft `age > 21`, en wordt het blok onder `if age > 21:` uitgevoerd?",
        options={
            "true": "`True`, en het blok wordt uitgevoerd",
            "right": "`False`, en het blok wordt overgeslagen",
            "error": "Een fout: een if heeft een else nodig",
            "both": "`False`, maar het blok draait toch, want Python voert de eerste regel van een blok uit voordat de voorwaarde bekeken wordt",
        },
        correct="right",
        why={
            "right": "Goed: 18 > 21 is `False`, en Python slaat het blok onder de `if` over. In deze les voeg je twee van zulke tests samen met `and`.",
            "true": "18 is niet meer dan 21. Wat geeft een vergelijking als de vergelijking niet klopt? Zie [Keuzes maken: if en else](/course/open/py-if?lang=nl).",
            "error": "Een `if` mag alleen staan; `else` is alleen nodig voor wat anders moet gebeuren. Draait de code zonder `else`? Zie [Keuzes maken: if en else](/course/open/py-if?lang=nl).",
            "both": "Python kijkt eerst naar de voorwaarde en voert het blok alleen uit als de voorwaarde `True` is. Wat gebeurt er bij `False`? Zie [Keuzes maken: if en else](/course/open/py-if?lang=nl).",
        },
    )
    quick_if
    return (quick_if,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een regel testen is dagelijks werk: een arts kijkt of een behandeling werkt, een ontwikkelaar of code doet wat de code moet doen, een onderzoeker of een model zo goed is als beweerd. Je kunt een regel van de vorm 'als dit, dan dat' alleen onderuithalen met een geval waarin 'dit' geldt en 'dat' niet, en mensen zoeken liever naar de gevallen die passen. In deze les zie je een test met vier kaarten waarop de meeste mensen de fout ingaan, zie je hoe de inhoud van een regel en wat mensen al geloven de antwoorden verandert, en zie je dat language models hetzelfde patroon laten zien. Met Python schrijf je de ene test waar het bij een regel om draait, en meet je hoeveel geloof een oordeel verschuift.

    **Een voorbeeld uit het dagelijks leven.** Een winkel belooft: 'wie hier koopt, betaalt minder dan online'. Vind je een klant die hier kocht en weinig betaalde? Dat zegt niets nieuws. Vind je een klant die hier kocht en meer betaalde? Dan klopt de belofte niet.
    """)
    return


@app.cell(hide_code=True)
def predict_cards():
    guess_cards = L.guess(
        "cards",
        question="Op tafel liggen vier kaarten, met A, K, 4 en 7 zichtbaar. Elke kaart heeft aan de ene kant een letter en aan de andere kant een getal. De regel: heeft een kaart aan de ene kant een klinker, dan staat aan de andere kant een even getal. Welke kaarten moet je omdraaien om te zien of de regel gebroken wordt? Antwoord voordat je erover nadenkt.",
        options={
            "a": "Alleen de A",
            "a4": "De A en de 4",
            "right": "De A en de 7",
            "all": "Alle vier, want achter elke kaart kan een overtreding van de regel zitten",
        },
        reveal="**De A en de 7.** Alleen een klinker met een oneven getal breekt de regel. Achter de A kan een oneven getal zitten, en achter de 7 een klinker. Wat er ook achter de 4 staat, de regel klopt: de regel zegt niets over wat bij een even getal hoort. Koos je de 4? Dan zit je in groot gezelschap.",
    )
    guess_cards
    return (guess_cards,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vier kaarten.** In 1966 beschreef de psycholoog Peter Wason een taak met vier kaarten, elk met een letter aan de ene kant en een getal aan de andere, onder de regel: als er aan de ene kant van de kaart een klinker staat, dan staat er aan de andere kant een even getal. Eén kaart toont een klinker, één een medeklinker, één een even getal en één een oneven getal. De opdracht: kies precies de kaarten die je moet omdraaien om te ontdekken of de proefleider liegt. In een verslag uit 1968 schrijft Wason dat bijna iedereen de klinker kiest en 60 tot 75 procent het even getal, terwijl weinig mensen het oneven getal kiezen. Deze test heet nu de **selectietaak van Wason**.

        **Waarom de A en de 7.** Schrijf de regel als 'als P, dan Q': P is een klinker, Q een even getal. Slechts één soort kaart breekt de regel: P samen met niet-Q, een klinker met een oneven getal. Volgens Wason hangt een geldige conclusie af van de mogelijkheid om juist dat geval, P met niet-Q, tegen te komen. Dus moet de A om, want daarachter kan een oneven getal zitten, en ook de 7, want daarachter kan een klinker zitten. De K is geen P, en de regel zegt er niets over; achter de 4 past elke letter. Wason gaf ook een versie met de regel 'staat er aan de ene kant een D, dan staat er aan de andere kant een 3'. Daarbij koos 50 procent van de deelnemers eerst precies P en Q, uit 15 mogelijke combinaties. Keith Stanovich en Richard West vatten het onderzoek in 1998 samen: meestal kiest minder dan 10% van de mensen de goede kaarten, de A (P) en de 7 (niet-Q).
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Inhoud verandert het antwoord.** Dezelfde logica met bekende inhoud is veel makkelijker. In het onderzoek van Stanovich en West met 294 studenten controleert een politieagent of mensen die bier drinken ouder zijn dan 21 jaar, en de vier kaarten tonen iemand met bier, iemand met cola, iemand van 22 en iemand van 18. Van de studenten koos 85,7% de goede kaarten: wie bier drinkt en wie 18 is. De taak met letters en getallen loste 11,6% van dezelfde studenten op.

        **Belief bias.** Ook wat mensen al geloven verandert de antwoorden. In 1983 legden Jonathan Evans, Julie Barston en Paul Pollard mensen syllogismen voor, zoals: geen verslavende dingen zijn goedkoop; sommige sigaretten zijn goedkoop; dus zijn sommige verslavende dingen geen sigaretten. De conclusie is geloofwaardig, maar volgt niet: uit de premissen volgt alleen dat sommige sigaretten niet verslavend zijn. Het derde experiment had 32 deelnemers: 67% nam een ongeldige maar geloofwaardige conclusie aan, en 6% een ongeldige en ongeloofwaardige; van de geldige conclusies nam 91% de geloofwaardige aan en 53% de ongeloofwaardige. Een redenering beoordelen op de conclusie in plaats van op de logica heet **belief bias**. Volgens de auteurs was belief bias sterker bij ongeldige dan bij geldige syllogismen.

        **Mentale modellen.** Philip Johnson-Laird verklaart redeneren met de **theorie van mentale modellen**: mensen maken een mentaal model van elke mogelijkheid en trekken daaruit een conclusie. In 2010 schreef Johnson-Laird dat mentale modellen laten zien wat waar is, en niet wat onwaar is: het principe van waarheid. Op de kaarten toegepast, als lezing van deze les: de regel roept het geval op dat de regel waar maakt, een klinker met een even getal, en zo lijken de A en de 4 ertoe te doen; het geval dat de regel onwaar maakt, een klinker met een oneven getal, blijft buiten beeld, en daarmee de 7. Wason zocht de oorzaak zelf in een neiging om te verwachten dat zinnen en de wereld overeenkomen. Voor Johnson-Laird is redeneren een simulatie van de wereld, aangevuld met wat je weet, en geen formeel herschikken van het logische skelet van zinnen; dat past bij hoe een bekende regel helpt.

        **Language models.** In 2024 gaven Andrew Lampinen en collega's language models de selectietaak met realistische regels, willekeurige regels en regels met verzonnen woorden, en syllogismen met geloofwaardige en ongeloofwaardige conclusies. Realistische inhoud hielp mensen, en ook de modellen Chinchilla, PaLM 2-L en GPT-3.5. Bij de syllogismen was het grootste effect dat mensen en modellen een redenering geldig noemen als de conclusie strookt met wat al geloofd wordt. Een language model leert van tekst die mensen schreven, en neemt de effecten van inhoud daarbij over.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **selectietaak van Wason** | se-LEK-sie-taak van WEE-sen | een test van redeneren met vier kaarten en een regel 'als P, dan Q': je kiest welke kaarten je omdraait om te zien of de regel gebroken wordt; de goede keuze is P en niet-Q, en de meeste mensen kiezen P en Q | — |
        | **belief bias** | bie-LIEF BAI-es | een redenering beoordelen op hoe geloofwaardig de conclusie is, in plaats van op of de conclusie uit de premissen volgt | — |
        | **theorie van mentale modellen** | tee-o-RIE van men-TAA-le mo-DEL-len | de theorie dat mensen redeneren door zich elke mogelijkheid voor te stellen waarmee een beschrijving klopt, met één mentaal model per mogelijkheid, en dat de modellen laten zien wat waar is en weglaten wat onwaar is | — |
        | `and` | ènd | geeft `True` als beide kanten `True` zijn, en anders `False` | `drink in alcohol and age < 21` |
        """),
        L.watch_out("De regel werkt één kant op. 'Als een klinker, dan een even getal' zegt niets over wat achter een even getal staat, dus is een K achter de 4 in orde. Lees je de regel als 'een klinker precies als er een even getal staat', dan lijkt de 4 het omdraaien waard."),
        L.watch_out("Een ongeloofwaardige conclusie kan toch volgen. 'Sommige sigaretten zijn niet verslavend' is moeilijk te geloven, en volgt wel uit de twee premissen hierboven. Logica vraagt alleen of een conclusie uit de premissen volgt, niet of de conclusie klopt met de wereld."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een regel van de vorm 'als P, dan Q' te testen:

    1. Schrijf de regel als 'als P, dan Q', en zeg wat P en wat Q is.
    2. Noem het ene geval dat de regel breekt: P samen met niet-Q.
    3. Vraag bij elke kaart, of elk geval dat je kunt controleren, of de verborgen kant dat geval kan afmaken.
    4. Controleer de kaart met P en de kaart met niet-Q.
    5. Laat de rest liggen: een kaart met Q of niet-P houdt de regel, wat er ook achter zit.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept voor de regel 'wie bier of wijn drinkt, is 21 of ouder': het ene geval dat de regel breekt is een drankje uit de lijst `alcohol` samen met een leeftijd onder 21. `in` kijkt of een waarde in een lijst staat, zoals `in` bij een dictionary kijkt of een key bestaat. Voer de cel uit.
    """)
    return


@app.cell
def example_rule():
    alcohol = ["beer", "wine"]
    drink = "beer"
    age = 18
    print(drink in alcohol)
    print(age < 21)
    print(drink in alcohol and age < 21)
    age = 22
    print(drink in alcohol and age < 21)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `True` en `True`, dus is ook de derde uitkomst `True`: iemand van 18 met bier breekt de regel. Bij 22 geeft de test op leeftijd `False`, en dan is de hele uitkomst `False`. In Oefening 1 schrijf je dezelfde soort test voor de kaarten.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_breaks():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De kaart die de regel breekt

        `breaks(letter, number)` geeft `True` terug als een kaart met `letter` aan de ene kant en `number` aan de andere kant de regel breekt: als een klinker aan de ene kant, dan een even getal aan de andere. `VOWELS` bevat de klinkers en `ODD` de oneven getallen van 1 tot en met 9. Vervang de `...` door de test.

        De check roept `breaks("A", 7)` aan, wat `True` moet geven, `breaks("A", 4)`, wat `False` moet geven, en `breaks("K", 7)`, wat `False` moet geven. Daarna andere kaarten. De afbeelding toont voor elke kaart op tafel de twee mogelijke kaarten, en welke daarvan volgens je `breaks` de regel breken.
        """),
        L.task("Geef alleen True terug voor een kaart die de regel breekt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_breaks():
    box_breaks = L.code_box("breaks", lines=7)
    box_breaks
    return (box_breaks,)


@app.cell(hide_code=True)
def check_breaks(box_breaks):
    result_breaks = L.check("breaks", box_breaks.value)
    result_breaks
    return (result_breaks,)


@app.cell(hide_code=True)
def hints_breaks():
    L.hints(
        "breaks",
        [
            "De regel is 'als P, dan Q' met P een klinker en Q een even getal. Welke twee dingen moeten allebei gelden voor een kaart die de regel breekt? `letter in VOWELS` test de ene kant, `number in ODD` de andere, en `and` voegt twee tests samen.",
            "Controleer met de hand met de drie aanroepen: A met 7 is een klinker met een oneven getal, en breekt de regel. A met 4 volgt de regel, en over K zegt de regel niets.",
            "`    return ___`",
        ],
        why="`letter in VOWELS and number in ODD` is alleen `True` als de kaart P en niet-Q is, een klinker met een oneven getal; dat is het ene geval dat de regel verbiedt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_effects():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Logica tegen geloof

        `effects(vb, vu, ib, iu)` geeft twee effecten terug, in procentpunten, uit de percentages mensen die een conclusie aannamen: `vb` geldig en geloofwaardig, `vu` geldig en ongeloofwaardig, `ib` ongeldig en geloofwaardig, en `iu` ongeldig en ongeloofwaardig. `logic` staat er al: het gemiddelde van de twee geldige min het gemiddelde van de twee ongeldige. Vervang de `...` door `belief`, op dezelfde manier opgebouwd voor de geloofwaardige tegenover de ongeloofwaardige.

        De check roept `effects(100, 100, 0, 0)` aan, wat `[100.0, 0.0]` moet geven, en `effects(90, 50, 70, 10)`, wat `[30.0, 50.0]` moet geven. Daarna andere percentages. De afbeelding toont je twee effecten voor de studenten van Evans en collega's en voor twee verzonnen redeneerders.
        """),
        L.task("Geef het effect van geloof terug: geloofwaardig tegenover ongeloofwaardig."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effects():
    box_effects = L.code_box("effects", lines=5)
    box_effects
    return (box_effects,)


@app.cell(hide_code=True)
def check_effects(box_effects):
    result_effects = L.check("effects", box_effects.value)
    result_effects
    return (result_effects,)


@app.cell(hide_code=True)
def hints_effects():
    L.hints(
        "effects",
        [
            "`logic` zet de geldige, `vb` en `vu`, tegenover de ongeldige, `ib` en `iu`. Welke twee zijn voor `belief` geloofwaardig, en welke twee ongeloofwaardig?",
            "Controleer met de hand met de tweede aanroep: de geloofwaardige zijn 90 en 70, gemiddeld 80; de ongeloofwaardige 50 en 10, gemiddeld 30. 80 min 30 is 50.",
            "`    belief = ___`",
        ],
        why="`(vb + ib) / 2 - (vu + iu) / 2` zet het gemiddelde van de geloofwaardige conclusies tegenover het gemiddelde van de ongeloofwaardige, zoals `logic` geldig tegenover ongeldig zet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_skydive():
    mo.md(r"""
    ### Oefening 3. Een regel met echte inhoud

    Lampinen en collega's gaven language models regels over gewone dingen. Gebruik het recept op een van deze regels.
    """)
    return


@app.cell(hide_code=True)
def choice_skydive_cell():
    choice_skydive = L.choice(
        "skydive",
        question="De regel: 'Als de klanten gaan skydiven, dan moeten de klanten een parachute hebben.' Elke kaart toont aan de ene kant wat een klant gaat doen, en aan de andere kant wat de klant bij zich heeft. Op tafel liggen de kaarten skydiven, duiken, parachute en duikpak. Welke kaarten moet je omdraaien om de regel te controleren?",
        options={
            "match": "Skydiven en parachute",
            "right": "Skydiven en duikpak",
            "dive": "Duiken en duikpak",
            "all": "Alle vier, want bij echte klanten kan achter elke kaart iemand in gevaar zitten",
        },
        correct="right",
        why={
            "right": "Goed: skydiven is P en het duikpak is niet-Q; alleen een klant die gaat skydiven zonder parachute breekt de regel. Met inhoud als deze kozen mensen en een deel van de geteste modellen vaker goed dan met willekeurige regels.",
            "match": "Skydiven en parachute zijn P en Q, de kaarten die bij de regel passen. Kan de kaart met de parachute de regel breken, wat er ook achter staat?",
            "dive": "Duiken is geen P, en de regel zegt er niets over. Welke kaart aan de kant van wat klanten doen kan de regel breken?",
            "all": "De regel klopt bij een klant die gaat duiken, en bij een klant met een parachute, wat er ook op de andere kant staat. Welke twee kaarten kunnen skydiven zonder parachute verbergen?",
        },
    )
    choice_skydive
    return (choice_skydive,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Snel en langzaam: System 1 en System 2](/course/open/cog-two-systems?lang=nl) kwam het eerste antwoord ongecontroleerd door; hier komen de kaarten die bij de regel passen als eerste op, en de kaart die de regel kan breken niet. In [Keuzes maken: if en else](/course/open/py-if?lang=nl) testte je één voorwaarde; met `and` test je er twee tegelijk, de vorm van elk geval dat een regel 'als P, dan Q' breekt. In *Kwijtraken weegt zwaarder: prospect theory* zie je hoe mensen kiezen tussen winst en het risico om bezit kwijt te raken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_skydive, result_breaks, result_effects):
    L.wrap_up(result_breaks, result_effects, choice_skydive)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
