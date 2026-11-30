# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-senses. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-senses", "nl")
    C = L.checks   # the made-up heights and spreads, combine and combined_sd, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl), en één over [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_scan():
    quick_scan = L.choice(
        "quick-scan",
        question="Een onderzoeker wil weten wanneer het brein op een geluid reageert, tot op milliseconden. Welke methode past het best?",
        options={
            "fmri": "fMRI, scherp tot op een millimeter",
            "right": "EEG, dat veranderingen binnen milliseconden volgt",
            "line": "Een lijn door reactietijden, omdat zo'n lijn het brein direct meet",
            "late": "Geen van alle: elke hersenscan loopt seconden achter, welke methode je ook gebruikt",
        },
        correct="right",
        why={
            "right": "Goed: EEG is scherp in de tijd en vaag over de plek; fMRI is scherp over de plek en loopt seconden achter. Elke methode is scherp in het ene en vaag in het andere. In deze les zie je hoe het brein zelf zintuigen combineert, elk op een eigen manier scherp.",
            "fmri": "fMRI is scherp over de plek, maar volgt de zuurstof in het bloed en loopt seconden achter. Welke methode volgt veranderingen binnen milliseconden? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "line": "Een lijn door reactietijden zegt iets over de stappen van een geest, niet over het brein zelf. Welke hersenscan volgt veranderingen binnen milliseconden? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "late": "fMRI loopt seconden achter, omdat fMRI de zuurstof in het bloed volgt; een van de methodes is veel sneller. Welke? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
        },
    )
    quick_scan
    return (quick_scan,)


@app.cell(hide_code=True)
def quick_check_spread():
    quick_spread = L.choice(
        "quick-spread",
        question="Twee mensen schatten elk vijf keer de hoogte van dezelfde richel, in millimeters: A zegt 54, 55, 55, 55 en 56, en B zegt 51, 53, 55, 57 en 59. Welk rijtje schattingen heeft de grootste standaardafwijking?",
        options={
            "a": "A, omdat de meeste waarden gelijk zijn",
            "right": "B: de waarden liggen verder van het gemiddelde van 55",
            "same": "Geen van beide: beide hebben gemiddelde 55, dus dezelfde spreiding",
            "median": "Dat kun je niet zeggen zonder de waarden eerst te sorteren en de mediaan te nemen",
        },
        correct="right",
        why={
            "right": "Goed: de waarden van B liggen 0 tot 4 millimeter van het gemiddelde, de waarden van A hooguit 1. In deze les is elk zintuig zo'n persoon: hoe kleiner de spreiding van de schattingen, hoe meer het brein het zintuig vertrouwt.",
            "a": "Bijna gelijke waarden liggen dicht bij het gemiddelde, en dat maakt de spreiding klein, niet groot. Welk rijtje ligt verder van het gemiddelde? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "same": "Het gemiddelde zegt waar de waarden liggen, niet hoe ver de waarden uit elkaar liggen. Hoe ver liggen de waarden van B van 55? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "median": "De standaardafwijking komt uit de afstanden tot het gemiddelde, niet uit de mediaan. Welk rijtje ligt verder van het gemiddelde? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
        },
    )
    quick_spread
    return (quick_spread,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Je kent de wereld alleen via je zintuigen, en elk zintuig is een meting met ruis: bij weinig licht zie je minder scherp, en met handschoenen aan voel je minder. Andere dieren meten andere dingen: bijen zien ultraviolet licht, en sommige dieren vinden de weg met echo's. Melden twee zintuigen iets over hetzelfde, dan moet het brein de twee combineren. In deze les maak je kennis met multisensorische integratie en cue combination: het brein weegt elk zintuig naar hoe betrouwbaar het zintuig is, dicht bij het best mogelijke. Voor een robot met een camera en een sensor voor aanraking geldt dezelfde vraag. Met Python combineer je twee metingen met ruis van één hoogte, en zie je dat de combinatie een kleinere spreiding heeft dan elk zintuig apart.

    **Een voorbeeld uit het dagelijks leven.** Je houdt een kop thee vast en wilt weten hoe vol de kop is. Je kijkt ernaar, en je voelt in je hand hoe zwaar de kop is. Bij goed licht ga je af op wat je ziet; in het donker telt wat je hand voelt zwaarder.
    """)
    return


@app.cell(hide_code=True)
def predict_combine():
    guess_combine = L.guess(
        "combine",
        question="Je kijkt naar een richel en voelt de richel met je hand. Je ogen zeggen 54 mm, je hand zegt 58 mm, en je ogen zijn twee keer zo scherp: een spreiding van 1 mm tegen 2 mm (verzonnen getallen). Op welke hoogte komt je brein uit, volgens de regel van Ernst en Banks? Antwoord voordat je verder leest.",
        options={
            "eyes": "54 mm: de ogen winnen, omdat de ogen scherper zijn",
            "middle": "56 mm: precies in het midden van de twee",
            "right": "Ongeveer 54,8 mm: dicht bij de ogen, iets naar de hand toe",
            "hand": "58 mm: voelen wint, omdat de hand de richel zelf aanraakt en de ogen de richel alleen zien",
        },
        reveal="**Ongeveer 54,8 mm.** Twee keer zo scherp is vier keer zo betrouwbaar: de betrouwbaarheid van een zintuig is 1 gedeeld door het kwadraat van de spreiding, zo komt de betrouwbaarheid op 1 voor de ogen en op 0,25 voor de hand. De ogen krijgen 1 / 1,25 = 0,8 van de weging en de hand 0,2: 0,8 × 54 + 0,2 × 58 = 54,8. Ernst en Banks (2002) vonden dat de geschatte hoogtes opvallend goed klopten met het model dat volgens deze regel combineert.",
    )
    guess_combine
    return (guess_combine,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De zintuigen.** Volgens de Engelstalige Wikipedia is een zintuig een biologisch systeem waarmee een organisme waarneemt: het verzamelt informatie door prikkels op te vangen, zoals licht, geluid of druk. In sommige culturen telde men traditioneel vijf zintuigen bij de mens: zien, ruiken, voelen, proeven en horen; nu worden er veel meer erkend, zoals de evenwichtszin. En bij andere organismen zijn de zintuigen nog gevarieerder en talrijker. Sommige dieren nemen elektrische en magnetische velden waar, luchtvochtigheid of gepolariseerd licht; andere gebruiken echolocatie, zoals vleermuizen; en sommige hebben zintuigen die mensen missen, zoals de warmtesensoren van slangen en de sensoren voor ultraviolet licht van bijen. Elke soort neemt een andere wereld waar: een bij ziet ultraviolet licht dat je ogen niet opvangen.

        **Elk zintuig is een meting met ruis.** Schat je tien keer de hoogte van dezelfde richel, dan verschillen je antwoorden elke keer een beetje: de antwoorden hebben een spreiding, de standaardafwijking van [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl). Een scherp zintuig heeft een kleine spreiding; bij weinig licht, of met ruis in het beeld, krijgt zien een grotere spreiding.

        **Multisensorische integratie.** Vaak melden meerdere zintuigen iets over hetzelfde: je ziet een bal en hoort de bal stuiteren, je ziet een kop en voelt de kop. **Multisensorische integratie** is volgens een psychologische begrippenlijst van Lancaster University het proces waarin losse zintuiglijke cues over (meestal) dezelfde gebeurtenis in de omgeving samengevoegd worden tot één multisensorische indruk. Een cue is zo'n stukje informatie, zoals wat je ogen over een hoogte zeggen.

        **Cue combination.** Hoe moet het brein twee cues combineren als de cues elkaar tegenspreken? Het gemiddelde nemen? Het scherpste zintuig vertrouwen? In 2002 testten Marc Ernst en Martin Banks een derde antwoord. In het experiment keken proefpersonen naar een verhoogde richel en voelden de richel, of deden een van de twee, en schatten de hoogte. Vier proefpersonen deden mee. Om zien minder betrouwbaar te maken, voegden de onderzoekers ruis toe aan het beeld van de richel, in vier stappen van 0 tot 200 procent: naarmate de ruis groeide, groeide het kleinste hoogteverschil dat proefpersonen met zien nog opmerkten van 0,04 tot 0,2 keer de gemiddelde hoogte. Het onderzoek testte **cue combination** naar betrouwbaarheid:

        - De betrouwbaarheid van een zintuig is 1 gedeeld door het kwadraat van de spreiding: de halve spreiding is vier keer zo betrouwbaar.
        - Elk zintuig krijgt als weging het eigen aandeel in de betrouwbaarheid van beide: voor zien de betrouwbaarheid van zien, gedeeld door de twee betrouwbaarheden bij elkaar opgeteld. De wegingen tellen op tot 1.
        - De gecombineerde hoogte is elke hoogte maal de eigen weging, bij elkaar opgeteld.
        - Ook de betrouwbaarheden tellen op, dus is de combinatie betrouwbaarder dan elk zintuig apart: de spreiding is kleiner dan de kleinste van de twee spreidingen.

        Met een scherp beeld krijgt zien het grootste deel van de weging; met veel ruis neemt voelen het over. De proefpersonen deden precies dat: de geschatte hoogtes klopten opvallend goed met het model dat volgens deze regel combineert. De afbeelding toont de regel voor een richel die er 54 mm hoog uitziet en 58 mm hoog voelt (de getallen van deze les):
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Hoe smaller en hoger een curve, hoe kleiner de spreiding. Zien, met een spreiding van 1 mm, is scherper dan voelen, met 2 mm. De twee samen liggen op 54,8 mm, dicht bij zien, met een spreiding van 0,89 mm: smaller dan elk zintuig apart.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **multisensorische integratie** | mul-tie-sen-SOO-rie-se in-tee-GRAA-sie | hoe het brein informatie uit verschillende zintuigen, zoals zien en horen, combineert tot één beeld, waarbij het zintuig dat op dat moment betrouwbaarder is zwaarder meetelt | — |
        | **cue combination** | KJOE kom-bie-NEE-sjun | het combineren van meerdere cues voor dezelfde grootheid, waarbij elke cue meetelt naar de betrouwbaarheid, 1 gedeeld door het kwadraat van de spreiding; de combinatie heeft een kleinere spreiding dan elke cue apart | `w_seen * seen + w_felt * felt` |
        """),
        L.watch_out("Wegen naar betrouwbaarheid is niet het gemiddelde nemen, en ook niet het scherpste zintuig vertrouwen: met spreidingen van 1 en 2 mm krijgt zien 0,8 van de weging en voelen 0,2, en als zien meer ruis krijgt, telt voelen zwaarder."),
        L.watch_out("De betrouwbaarheid is 1 gedeeld door het kwadraat van de spreiding, niet 1 gedeeld door de spreiding: een zintuig met de halve spreiding telt vier keer zo zwaar, niet twee keer."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo combineer je twee zintuigen met elk een meting van dezelfde hoogte:

    1. Geef elk zintuig een betrouwbaarheid: 1 gedeeld door het kwadraat van de spreiding.
    2. Geef elk zintuig een weging: de eigen betrouwbaarheid, gedeeld door de twee betrouwbaarheden bij elkaar opgeteld. De wegingen tellen op tot 1.
    3. Vermenigvuldig elke hoogte met de eigen weging, en tel de twee op: de gecombineerde hoogte.
    4. Tel de twee betrouwbaarheden op: de betrouwbaarheid van de combinatie. De spreiding van de combinatie is 1 gedeeld door de wortel uit deze betrouwbaarheid.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 en 3 voor zien met een spreiding van 1 mm en voelen met een spreiding van 2 mm, met de wegingen 0,8 en 0,2 al gegeven. `**` verheft een getal tot een macht: `2 ** 2` is 4. Voer de cel uit.
    """)
    return


@app.cell
def example_weights():
    sd_eyes = 1
    sd_hand = 2
    print(1 / sd_eyes ** 2)
    print(1 / sd_hand ** 2)
    print(round(0.8 * 54 + 0.2 * 58, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Zien is vier keer zo betrouwbaar als voelen: `1.0` tegen `0.25`, bij de halve spreiding. Met 0,8 van de weging voor zien en 0,2 voor voelen is de gecombineerde hoogte `54.8`, dicht bij wat je ziet. In Oefening 1 reken je de wegingen zelf uit de spreidingen uit; in Oefening 2 reken je de spreiding van de combinatie uit.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_combine():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Weeg de zintuigen

        `combine(seen, felt, sd_seen, sd_felt)` krijgt de hoogte die je ziet en de hoogte die je voelt, in millimeters, en de spreiding van elk zintuig. `r_seen` en `r_felt` zijn de betrouwbaarheden van de twee zintuigen. Vervang de `...` door de weging van zien, `w_seen`: het aandeel van zien in de betrouwbaarheid van beide. `w_felt` krijgt de rest, en de functie geeft de gecombineerde hoogte terug, met `round` afgerond op 2 decimalen.

        De check roept `combine(54, 58, 1, 2)` aan, en dat moet `54.8` geven. Daarna `combine(55, 55, 1, 2)`, dat `55.0` moet geven, en `combine(50, 60, 1, 2)`, dat `52.0` moet geven. Daarna andere hoogtes en spreidingen, waaronder de vier stappen ruis, met een spreiding van 1 tot 4 mm voor zien.
        """),
        L.task("Schrijf de weging van zien, uit de twee betrouwbaarheden."),
    ])
    return


@app.cell(hide_code=True)
def exercise_combine():
    box_combine = L.code_box("combine", lines=7)
    box_combine
    return (box_combine,)


@app.cell(hide_code=True)
def check_combine(box_combine):
    result_combine = L.check("combine", box_combine.value)
    result_combine
    return (result_combine,)


@app.cell(hide_code=True)
def hints_combine():
    L.hints(
        "combine",
        [
            "`r_seen` en `r_felt` zijn de betrouwbaarheden van zien en voelen, en `w_seen` hoort het aandeel van zien in de twee samen te zijn: een getal van 0 tot 1, groter voor het betrouwbaarste zintuig.",
            "Reken na met `combine(54, 58, 1, 2)`: `r_seen` is 1,0 en `r_felt` is 0,25, samen 1,25. Welk deel van 1,25 is 1,0? De check verwacht `54.8`.",
            "`    w_seen = ___`",
        ],
        why="`w_seen` is `r_seen` gedeeld door de betrouwbaarheden van beide zintuigen bij elkaar opgeteld: het aandeel van zien. `w_felt` krijgt de rest.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_combined_sd():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Samen scherper

        `combined_sd(sd_seen, sd_felt)` krijgt de spreiding van zien en de spreiding van voelen, en geeft de spreiding van de combinatie terug. `r_seen` en `r_felt` zijn weer de betrouwbaarheden. Vervang de `...` door `r_both`, de betrouwbaarheid van de twee zintuigen samen. De laatste regel maakt daar weer een spreiding van: `** 0.5` neemt de wortel, en `round` houdt 3 decimalen.

        De check roept `combined_sd(1, 2)` aan, en dat moet `0.894` geven, minder dan de 1 mm van alleen zien. Daarna `combined_sd(2, 2)`, dat `1.414` moet geven, en `combined_sd(4, 2)`, dat `1.789` moet geven. Daarna andere spreidingen.
        """),
        L.task("Schrijf de betrouwbaarheid van de twee zintuigen samen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_combined_sd():
    box_combined_sd = L.code_box("combined_sd", lines=6)
    box_combined_sd
    return (box_combined_sd,)


@app.cell(hide_code=True)
def check_combined_sd(box_combined_sd):
    result_combined_sd = L.check("combined_sd", box_combined_sd.value)
    result_combined_sd
    return (result_combined_sd,)


@app.cell(hide_code=True)
def hints_combined_sd():
    L.hints(
        "combined_sd",
        [
            "`r_seen` en `r_felt` zijn de betrouwbaarheden van de twee zintuigen, en `r_both` hoort de betrouwbaarheid van de twee samen te zijn. Bij cue combination voegt een tweede zintuig de eigen betrouwbaarheid toe.",
            "Reken na met `combined_sd(2, 2)`: `r_seen` en `r_felt` zijn allebei 0,25, en samen horen de twee 0,5 te maken; 1 gedeeld door de wortel uit 0,5 is afgerond `1.414`. Op welke manier maken 0,25 en 0,25 samen 0,5?",
            "`    r_both = ___`",
        ],
        why="`r_seen + r_felt` is de betrouwbaarheid van de combinatie: de betrouwbaarheden tellen op, dus is de spreiding van de combinatie kleiner dan de spreiding van elk zintuig apart.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_noise():
    mo.md(r"""
    ### Oefening 3. Meer ruis

    Gebruik wat Ernst en Banks vonden.
    """)
    return


@app.cell(hide_code=True)
def choice_noise_cell():
    choice_noise = L.choice(
        "noise",
        question="Ernst en Banks voegden in vier stappen ruis toe aan het beeld van de richel, terwijl voelen gelijk bleef. Wat gebeurde er met de geschatte hoogte, zoals cue combination voorspelt?",
        options={
            "eyes": "De hoogte bleef dicht bij wat de proefpersonen zagen, omdat mensen de eigen ogen het meest vertrouwen",
            "half": "De hoogte bleef halverwege, omdat het brein niet kan zien welk zintuig beter is",
            "right": "De hoogte schoof op naar wat de proefpersonen voelden, naarmate zien minder betrouwbaar werd",
            "switch": "De hoogte bleef bij zien tot het beeld onbruikbaar was, en sprong toen in één keer naar voelen, zonder de stappen ertussen",
        },
        correct="right",
        why={
            "right": "Goed: met meer ruis krijgt zien een kleiner aandeel in de betrouwbaarheid, dus krijgt voelen meer weging; Ernst en Banks vonden schattingen dicht bij deze regel. Een robot met een camera en een tastsensor zou de twee op dezelfde manier kunnen wegen. Waar zou je zelf twee metingen met ruis combineren?",
            "eyes": "Met een beeld vol ruis groeit de spreiding van zien, en de betrouwbaarheid zakt met het kwadraat van de spreiding. Wat doet dat met de weging van zien?",
            "half": "De wegingen volgen de spreidingen, en de spreiding van zien groeide met de ruis. Blijven de wegingen dan op de helft voor elk?",
            "switch": "De wegingen veranderen stap voor stap met de spreidingen, zonder sprong. Waar ligt de hoogte als beide zintuigen een spreiding van 2 mm hebben?",
        },
    )
    choice_noise
    return (choice_noise,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl) zag je dat elke manier om een geest te meten scherp is in het ene en vaag in het andere; de zintuigen van het brein zijn metingen van dezelfde soort. Met [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl) werd de spreiding een getal om mee te wegen: 1 gedeeld door het kwadraat. In *Van oog tot object: hoe zien werkt* volg je één zintuig, zien, van het oog tot het herkennen van een object.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_noise, result_combine, result_combined_sd):
    L.wrap_up(result_combine, result_combined_sd, choice_noise)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
