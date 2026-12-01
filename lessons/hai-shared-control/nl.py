# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-shared-control. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-shared-control", "nl")
    C = L.checks   # blend and steer, the made-up drive, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_kind():
    quick_kind = L.choice(
        "quick-kind",
        question="Een team van mens en AI heeft 15 van de 20 mails goed. De AI alleen heeft er 16 goed, en de mens alleen 13. Wat laat het team zien?",
        options={
            "synergy": "Synergie",
            "right": "Augmentatie",
            "neither": "Geen van beide",
            "both": "Synergie, want het team heeft meer goed dan de mens, en meer vraagt synergie niet",
        },
        correct="right",
        why={
            "right": "Goed: het team verslaat de mens, niet de AI, en dat is augmentatie. In deze les wisselen een mens en een systeem niet om de beurt hele antwoorden af: de twee werken tegelijk aan hetzelfde.",
            "synergy": "Synergie vraagt meer: het team moet allebei de leden verslaan, en de AI alleen heeft er 16 goed. Welke van de twee verslaat het team? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "neither": "Het team verslaat wel één van de twee: 15 is meer dan de 13 van de mens. Hoe heet het als een team alleen de mens verslaat? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "both": "De mens verslaan is augmentatie; synergie betekent dat het team ook de AI verslaat, en de AI alleen heeft er 16 goed. Welk woord blijft over? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
        },
    )
    quick_kind
    return (quick_kind,)


@app.cell(hide_code=True)
def quick_check_trust():
    quick_trust = L.choice(
        "quick-trust",
        question="Een verzonnen team nam het antwoord van de AI over als de AI zeker genoeg was, en anders het antwoord van de mens. Waarom versloeg dat team elk van beide alleen?",
        options={
            "right": "De AI had het vooral fout waar de AI onzeker was",
            "more": "De AI had meer goed dan de mens",
            "always": "Het team volgde altijd de AI",
            "explain": "De AI legde elk antwoord uit, en uitleg zorgt dat mensen de goede antwoorden aannemen en de foute afwijzen",
        },
        correct="right",
        why={
            "right": "Goed: de zekerheid van de AI wees naar de fouten, zodat het team wist wie het wanneer moest vertrouwen. In deze les sturen een mens en een systeem tegelijk, en beslist een grens wie het kan overnemen.",
            "more": "De AI had er 14 goed en de mens 13. Met een beter lid alleen verslaat een team nog niet allebei de leden. Wat vertelde de zekerheid van de AI het team? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "always": "Een team dat altijd de AI volgt, haalt precies wat de AI haalt: 14 van de 20. Wanneer volgde het team de mens? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "explain": "In het onderzoek van Bansal en anderen (2021) namen mensen door uitleg het advies van de AI vaker over, goed of fout. Waar ging het verzonnen team in plaats daarvan op af? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
        },
    )
    quick_trust
    return (quick_trust,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Je stuurt een auto, en de auto stuurt mee. Sinds 7 juli 2024 moet elke nieuwe auto en bestelauto in de EU bij de eerste registratie een noodsysteem voor de rijstrook hebben: een systeem dat de bestuurder helpt het voertuig veilig binnen de rijstrook of de rand van de weg te houden (Verordening (EU) 2019/2144, stand van 1 december 2026; voor auto's met hydraulische stuurbekrachtiging gelden latere data). Drijft de auto naar de streep, dan draait het stuur vanzelf een stukje terug. Jij en het systeem werken op hetzelfde moment aan hetzelfde stuur. Zolang jullie hetzelfde willen, merk je er weinig van; wil je iets anders, zoals om een obstakel heen sturen, dan kan het voelen als een gevecht. In deze les meng je hoe een mens en een systeem sturen, op één verzonnen rit met een vermoeide mens en een obstakel, en ontdek je wie wie moet kunnen overrulen.

    **Een voorbeeld uit het dagelijks leven.** Twee mensen dragen een tafel door een deur. Allebei duwen en trekken de twee tegelijk, en elk voelt wat de ander doet. Het gaat soepel zolang de twee hetzelfde willen; draait de een naar links en de ander naar rechts, dan stoot de tafel tegen het kozijn.
    """)
    return


@app.cell(hide_code=True)
def predict_split():
    guess_split = L.guess(
        "split",
        question="Een robotrolstoel en de gebruiker zien allebei recht vooruit een paal. De gebruiker stuurt 10 naar links om de paal daar te passeren, en het systeem van de rolstoel stuurt 10 naar rechts om aan de andere kant langs te gaan. De rolstoel mengt de twee, half om half. Wat doet de rolstoel? Antwoord voordat je verder leest.",
        options={
            "left": "De rolstoel gaat links langs de paal",
            "other": "De rolstoel gaat rechts langs de paal",
            "right": "De rolstoel rijdt recht op de paal af",
            "stop": "De rolstoel stopt, want een mix van twee stuurbewegingen in tegengestelde richting is voor het systeem een teken om op de gebruiker te wachten",
        },
        reveal="**Recht op de paal af.** De helft van 10 plus de helft van −10 is 0: twee veilige plannen, gemengd, geven een derde plan dat niet veilig is. In 2015 schreef Pete Trautman dat het gemiddelde van twee veilige routes een onveilige route kan opleveren. In 2016 tekende Trautman het plaatje erbij: het plan van de bestuurder links, het plan van het systeem rechts, en de mix in het midden, met een mogelijke botsing. Mengen werkt als de twee ongeveer hetzelfde willen; zijn de twee het oneens, dan moet iemand beslissen.",
    )
    guess_split
    return (guess_split,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Tegelijk sturen.** In [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl) nam een team per mail het antwoord van de AI of van de mens. Vaak wisselen de twee niet om de beurt af: een rijstrooksysteem stuurt terwijl jij stuurt. Dat heet **shared control**: besturing van een taak die op hetzelfde moment tussen een mens en een AI-systeem verdeeld is, zoals een auto die bijstuurt terwijl de bestuurder stuurt.

        **Het systeem voelen.** Aan de TU Delft onderzoeken David Abbink en Mark Mulder shared control via het stuur zelf: de mens en het ondersteunende systeem oefenen allebei kracht uit op het stuur, zodat de bestuurder voelt wat het systeem doet. De bestuurder merkt dan niet alleen wat het systeem doet, maar kan het systeem ook overrulen. Het systeem neemt het stuur niet af: het systeem duwt, en de bestuurder kan harder duwen.

        **Mengen met een aandeel.** In 2013 schreven Anca Dragan en Siddhartha Srinivasa over een robot onder besturing van een mens, waarbij de robot probeert te helpen. Op elk moment combineert de robot wat de mens doet met wat de robot denkt dat de mens wil, met een arbitragefunctie α tussen 0 en 1: een aandeel. Bij 0 stuurt de mens alleen, bij 1 de robot. Het aandeel hoort af te hangen van hoe zeker de robot is: hoe zekerder de robot van de voorspelling, hoe meer de robot mag bijsturen.

        **Wie wie mag overrulen.** De EU-regel zegt het ook: de bestuurder moet het systeem kunnen overrulen. De bestuurder kan het systeem ook uitzetten, één systeem tegelijk, en bij elke start van de auto staat het systeem weer aan. Bij twee ongelukken met een Boeing 737 MAX kwamen 346 mensen om: in oktober 2018 en in maart 2019. Een systeem met de naam MCAS, dat werkte met één van de twee invalshoeksensoren van het vliegtuig, duwde de neus omlaag op basis van foute metingen van deze sensor. Over de eerste vlucht schrijft een rapport van het Amerikaanse Huis van Afgevaardigden (2020) dat dit meer dan 20 keer gebeurde, terwijl de piloten tegen MCAS vochten om het toestel onder controle te houden. Zo wordt shared control een gevecht: met een systeem dat steeds opnieuw reageert op één fout signaal, en dat de mensen aan de knoppen niet makkelijk kunnen stoppen.

        **Samen iets maken.** Shared control gaat niet alleen over sturen. In 2017 trainden David Ha en Douglas Eck van Google Brain sketch-rnn, een model dat tekent, op heel veel tekeningen. Met sketch-rnn kun je een onaffe schets laten afmaken: jij begint een tekening, en het model stelt manieren voor om de tekening af te maken. Dat is **co-creatie**: samen met een AI-systeem iets maken, zoals een tekst, een ontwerp of een muziekstuk, waarbij mens en AI allebei bijdragen en de mens de regie over het resultaat houdt. Georgios Yannakakis en collega's (2014) omschrijven het als samen maken waarbij mens en computer allebei uit zichzelf bijdragen. Ook hier gaat het om wie welk aandeel krijgt, en wie wie mag overrulen: bij co-creatie kan de mens een voorstel overnemen, aanpassen of weggooien.

        De afbeelding toont een mix met een aandeel. De mens stuurt 12, het systeem −4, en de vijf punten zijn de mix bij vijf aandelen van het systeem:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Bij aandeel 0 is de mix wat de mens doet, en bij aandeel 1 wat het systeem doet. Daartussen schuift de mix in gelijke stappen van de een naar de ander.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **co-creatie** | koo-kree-AA-sie | samen met een AI-systeem iets maken, zoals een tekst, een ontwerp of een muziekstuk, waarbij mens en AI allebei bijdragen en de mens de regie over het resultaat houdt | — |
        | **shared control** | SJÈRD kon-TROOL | besturing van een taak die op hetzelfde moment tussen een mens en een AI-systeem verdeeld is, zoals een auto die bijstuurt terwijl de bestuurder stuurt | `blend(person, system, share)` |
        """),
        L.watch_out("De course verzon de rit in de afbeeldingen, het obstakel en hoe de mens stuurt. Echte systemen mengen niet met één vast aandeel: echte systemen passen het aandeel aan, bijvoorbeeld aan hoe zeker het systeem is. De les legt de EU-regel uit; het is geen juridisch advies."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om het sturen van een auto moment voor moment te verdelen tussen een mens en een systeem:

    1. Neem hoe de mens stuurt en hoe het systeem stuurt: positief is naar links, negatief naar rechts.
    2. Meng de twee: het systeem krijgt zijn aandeel, van 0 tot 1, en de mens de rest.
    3. Stuurt de mens harder dan een grens, naar welke kant ook, dan neemt de mens het over, wat de mix ook is.
    4. Stuur de auto met de uitkomst, en kijk waar de auto heen gaat: blijft de auto op de weg, en komt de auto langs het obstakel?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een mens stuurt 12, en een systeem −4. Elke regel hieronder geeft het systeem een deel en de mens de rest. Voer de cel uit.
    """)
    return


@app.cell
def example_mix():
    person = 12
    system = -4

    print(0.25 * system + 0.75 * person)
    print(0.5 * system + 0.5 * person)
    print(0.75 * system + 0.25 * person)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De twee delen op elke regel tellen op tot 1. Hoe groter het deel van het systeem, hoe dichter de mix bij de −4 van het systeem ligt: 8,0, dan 4,0, dan 0,0, de punten van de afbeelding. In Oefening 1 schrijf je de mix voor elk aandeel. In Oefening 2 schrijf je stap 3 van het recept.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_blend():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Meng de twee

        `blend(person, system, share)` geeft hoe de auto stuurt als een mens en een systeem tegelijk sturen. `person` en `system` zijn hoe elk van beide stuurt: positief is naar links, negatief naar rechts. `share` is het aandeel van het systeem, van 0 tot 1, en de mens krijgt de rest. Vervang de `...`.

        De check roept `blend(10, -10, 0.5)` aan, wat `0.0` moet geven. Daarna `blend(12, 0, 0.25)`, wat `9.0` moet geven, en `blend(8, -4, 0.75)`, wat `-1.0` moet geven. Daarna andere aandelen, en mixen tussen twee hele getallen in.
        """),
        L.task("Geef het systeem zijn aandeel en de mens de rest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blend():
    box_blend = L.code_box("blend", lines=3)
    box_blend
    return (box_blend,)


@app.cell(hide_code=True)
def check_blend(box_blend):
    result_blend = L.check("blend", box_blend.value)
    result_blend
    return (result_blend,)


@app.cell(hide_code=True)
def hints_blend():
    L.hints(
        "blend",
        [
            "`share` is het deel van `system`, van 0 tot 1. Het deel van `person` is wat er van het geheel overblijft: bij een aandeel van 0,25 is dat 0,75. Elk van beide telt mee voor het eigen deel.",
            "Reken met de hand na met `blend(4, 8, 0.75)`: het systeem krijgt 0,75 van 8, dat is 6, en de mens 0,25 van 4, dat is 1. Zo verwacht de check `7.0`.",
            "`    return ___`",
        ],
        why="`share * system + (1 - share) * person` geeft het systeem zijn aandeel en de mens de rest, zodat de twee delen altijd optellen tot 1. Bij een aandeel van 0 stuurt de mens alleen, en bij 1 het systeem.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steer():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie mag wie overrulen?

        `steer(person, blended, limit)` geeft hoe de auto uiteindelijk stuurt. `person` is hoe de mens stuurt, `blended` is de mix van Oefening 1, en `limit` is hoe hard de mens moet sturen om het over te nemen. De `if` moet `True` zijn als de mens harder stuurt dan de grens, naar links of naar rechts; dan geeft de functie `person`, en anders `blended`. `abs` geeft de grootte van een getal zonder het teken: `abs(-12)` is `12`. Vervang de `...`.

        De check roept `steer(12, 1.5, 8)` aan, wat `12` moet geven. Daarna `steer(6, 1.5, 8)`, wat `1.5` moet geven, en `steer(6, 1.5, 4)`, wat `6` moet geven. Daarna een mens met een stuurbeweging naar rechts, en gevallen precies op de grens.
        """),
        L.task("Laat de mens het overnemen als de mens harder stuurt dan de grens."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steer():
    box_steer = L.code_box("steer", lines=5)
    box_steer
    return (box_steer,)


@app.cell(hide_code=True)
def check_steer(box_steer):
    result_steer = L.check("steer", box_steer.value)
    result_steer
    return (result_steer,)


@app.cell(hide_code=True)
def hints_steer():
    L.hints(
        "steer",
        [
            "`abs(person)` is hoe hard `person` stuurt, naar links of naar rechts. `limit` is de grens voor de mens, en `>` vraagt of de linkerwaarde groter is dan de rechter.",
            "Reken met de hand na met `steer(-12, 1.5, 8)`: de mens stuurt hard naar rechts, harder dan de grens van 8. Zo verwacht de check `-12`.",
            "`    if ___:`",
        ],
        why="`abs(person) > limit` is `True` als de mens harder stuurt dan de grens, naar welke kant ook. Dan neemt de mens het over, en onder de grens stuurt de mix.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Waar de grens ligt

    Gebruik wat de afbeeldingen van Oefening 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_limit():
    choice_which = L.choice(
        "which",
        question="In Oefening 2 nam de mens het over bij harder sturen dan de grens. Op de verzonnen rit drijft de vermoeide mens af met 6, en stuurt de mens om het obstakel heen met 12. Waar moet de grens liggen?",
        options={
            "low": "Onder 6, zodat de mens het altijd kan overnemen",
            "right": "Boven 6 en onder 12",
            "exact": "Precies op 12",
            "high": "Boven 12, want met een systeem dat nooit loslaat, raakt een vermoeide of afgeleide bestuurder nooit van de weg",
        },
        correct="right",
        why={
            "right": "Goed: boven 6 neemt een vermoeide afwijking het niet over, zodat het systeem de auto op de weg houdt; onder 12 neemt een uitwijking in nood het wel over. Echte systemen staan voor dezelfde vraag, met heel veel bestuurders en wegen: hoe hard stuurt iemand bewust, en hoe hard per ongeluk?",
            "low": "Dan is het afdrijven met 6 ook hard genoeg om het over te nemen, en raakt de vermoeide mens van de weg, net als bij grens 4. Wie moet winnen als de mens afdrijft?",
            "exact": "De mens neemt het alleen over bij harder sturen dan de grens, en 12 is niet harder dan 12: de uitwijking blijft een mix, net als bij grens 12. Welke grenzen laten de uitwijking door?",
            "high": "Dan neemt de uitwijking van 12 het nooit over, en botst de auto op het obstakel, net als bij de grenzen 12 en 16. De EU-regel zegt zelfs dat de bestuurder het systeem moet kunnen overrulen: wie moet winnen in een noodgeval?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl) nam een team het antwoord van de AI of van de mens, en besliste een grens op de zekerheid van de AI welk antwoord; hier werken een mens en een systeem op hetzelfde moment, beslist een aandeel hoeveel van elk in de mix gaat, en beslist een grens wie wie mag overrulen. In *Veel beoordelaars: de wijsheid van de menigte, met mensen en AI* combineer je de schattingen van veel mensen en systemen, en kijk je wanneer de fouten tegen elkaar wegvallen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_blend, result_steer):
    L.wrap_up(result_blend, result_steer, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
