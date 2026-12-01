# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-design-guidelines. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-design-guidelines", "nl")
    C = L.checks   # missing en share, de verzonnen producten, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_feed():
    quick_feed = L.choice(
        "quick-feed",
        question="In een onderzoek gaven veel gebruikers van Facebook vrienden de schuld als berichten van deze vrienden ontbraken in de News Feed. Wat ontbrak er in het mentale model van deze gebruikers?",
        options={
            "friends": "Dat de vrienden minder vaak berichten plaatsten dan eerst",
            "right": "Dat een algoritme kiest welke berichten je ziet",
            "speed": "Een snelle internetverbinding",
            "nothing": "Niets: een mentaal model hoeft alleen te voorspellen wat het systeem doet, en dat deed dit model",
        },
        correct="right",
        why={
            "right": "Goed: 62,5% van de gebruikers wist niet dat een algoritme de berichten koos, en gaf de vrienden de schuld. In deze les beginnen richtlijnen voor AI-producten met duidelijk maken wat het systeem doet. Hoe zou een product dat duidelijk maken?",
            "friends": "De vrienden plaatsten wel berichten: het algoritme liet deze berichten weg. Wat wisten de gebruikers niet over de News Feed? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "speed": "De berichten laadden niet traag: de berichten werden nooit getoond. Wie koos welke berichten verschenen? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "nothing": "Het model voorspelde verkeerd: de gebruikers verwachtten elk bericht van de vrienden te zien. Wat misten de gebruikers over hoe de News Feed werkt? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
        },
    )
    quick_feed
    return (quick_feed,)


@app.cell(hide_code=True)
def quick_check_gulf():
    quick_gulf = L.choice(
        "quick-gulf",
        question="Je weet wat je een app wilt laten doen, maar je komt er niet achter hoe je de app dat laat doen. Hoe heet deze afstand?",
        options={
            "right": "Dat is de gulf of execution",
            "evaluation": "Dat is de gulf of evaluation",
            "conceptual": "Een conceptueel model",
            "image": "Het systeembeeld, dat de ontwerper aan de gebruiker laat zien",
        },
        correct="right",
        why={
            "right": "Goed: de gulf of execution is de afstand tussen wat je wilt doen en de mogelijkheden die een systeem biedt. De afstand wordt kleiner bij een product dat je makkelijk oproept en makkelijk verbetert. Welke andere richtlijn zou helpen?",
            "evaluation": "De gulf of evaluation gaat over zien wat het systeem deed, nadat je iets deed. Welke gulf komt eerst, nog voordat je handelt? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "conceptual": "Een conceptueel model is de vereenvoudigde uitleg van hoe het systeem werkt, gekozen door een ontwerper. Hoe heet de afstand tussen wat je wilt en wat het systeem biedt? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "image": "Het systeembeeld is hoe het model van de ontwerper de gebruiker bereikt, via het systeem zelf. Welke gulf gaat over het systeem laten doen wat je wilt? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
        },
    )
    quick_gulf
    return (quick_gulf,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een navigatie-app kiest een nieuwe route zonder te zeggen waarom. Een muziekapp blijft een soort nummer draaien dat je elke keer overslaat. Een spraakassistent wacht op een opdracht, en geeft geen enkele hint over wat je mag vragen. Elk van deze producten werkt meestal goed, en elk laat de gebruikers raden. In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) handelden gebruikers naar een mentaal model, gebouwd uit wat het systeem liet zien. Richtlijnen voor AI-producten verzamelen wat ontwerpers kunnen doen zodat mensen een model bouwen dat werkt: zeggen wat het systeem kan, het makkelijk maken om het systeem te verbeteren, en voorzichtig veranderen na verloop van tijd.

    **Een voorbeeld uit het dagelijks leven.** Een goede ober vertelt je op je eerste avond wat de keuken maakt en hoe lang dat duurt. De ober brengt het eten op een goed moment en neemt een verkeerd gerecht zonder gedoe terug, en zegt erbij waarom de soep langer duurde. Bij je volgende bezoek weet de ober nog dat je geen ui wilt, maar vraagt de ober eerst voordat de ui overal uit blijft.
    """)
    return


@app.cell(hide_code=True)
def predict_violations():
    guess_violations = L.guess(
        "violations",
        question="49 professionals in mens-computerinteractie keken 20 populaire AI-producten na op 18 richtlijnen. Hoe vaak vonden de onderzoekers een geschonden richtlijn, vergeleken met een toegepaste richtlijn? Antwoord voordat je verder leest.",
        options={
            "never": "Bijna nooit: populaire producten volgen de richtlijnen",
            "right": "Bijna even vaak als toegepast",
            "twice": "Twee keer zo vaak als toegepast",
            "always": "Altijd: de richtlijnen waren te nieuw voor elk product om te volgen",
        },
        reveal="**Bijna even vaak als toegepast.** Er waren 313 voorbeelden van een toegepaste richtlijn en 277 van een geschonden richtlijn, naast 89 ertussenin en 106 waar een richtlijn niet van toepassing was. Populaire producten schonden de richtlijnen ongeveer even vaak als de producten de richtlijnen volgden.",
    )
    guess_violations
    return (guess_violations,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Regels voor AI-producten.** Een AI-systeem zit af en toe fout, vaak op een manier die gebruikers niet kunnen voorspellen, en het systeem kan veranderen terwijl het leert. De gewone regels voor interfaces dekken dat niet, en onderzoeksteams en bedrijven schreven regels voor AI-producten. **Richtlijnen voor mens-AI-interactie** zijn ontwerpregels voor hoe een AI-product zich hoort te gedragen tegenover de mensen die het gebruiken, zoals duidelijk maken wat het systeem kan en hoe goed, en het makkelijk maken om het systeem te negeren of te verbeteren.
        """),
        mo.md(r"""
        **18 richtlijnen in vier fasen.** Saleema Amershi en anderen (2019), een team bij Microsoft, begonnen met een lange lijst van 168 mogelijke ontwerpregels voor AI. Het team voegde de regels samen, testte en herschreef de regels in vier rondes, en hield er 18 over. Het team deelde de richtlijnen in vier groepen in, naar het moment in de interactie waarop een richtlijn telt: aan het begin, tijdens de interactie, bij een fout, en na verloop van tijd. Aan het begin moet een product duidelijk maken wat het systeem kan, en hoe goed het systeem dat kan: de gebruiker moet begrijpen hoe vaak het systeem fouten kan maken. Tijdens de interactie moet het product op het goede moment helpen, passen bij de sociale normen van de gebruiker, en geen vooroordelen versterken.
        """),
        mo.md(r"""
        **Bij een fout, en na verloop van tijd.** Een AI-systeem zit soms fout, en de derde fase gaat over herstellen: het product moet makkelijk te negeren en makkelijk te verbeteren zijn, en duidelijk maken waarom het systeem deed wat het deed. De vierde fase gaat over veranderen: leren van wat de gebruiker doet, voorzichtig bijwerken en aanpassen, en melden wat er verandert. In deze les heten de vier fasen `"initially"`, `"during"`, `"when wrong"` en `"over time"`.
        """),
        mo.md(r"""
        **Getest op echte producten.** Het team vroeg 49 professionals in mens-computerinteractie om 20 populaire AI-producten van 10 soorten na te kijken, zoals navigatie, muziek, e-mail en spraakassistenten. Bij elke richtlijn zocht iemand een voorbeeld, en gaf een oordeel van duidelijk geschonden tot duidelijk toegepast, of niet van toepassing. Er kwamen 785 voorbeelden uit: 313 keer toegepast, 277 keer geschonden, 89 keer neutraal en 106 keer niet van toepassing. Een spraakassistent schond richtlijn 1: een deelnemer kreeg geen enkele aanwijzing over welke opdrachten mogelijk waren. Een navigatie-app paste richtlijn 11 toe: onder de route stond dat de app de snelste route had gekozen. Juist richtlijn 11, zeggen waarom, hoorde bij de richtlijnen die het vaakst werden geschonden.
        """),
        mo.md(r"""
        **Niet elke richtlijn past bij elk product.** De richtlijnen 3, 5 en 6 waren het vaakst niet van toepassing, en volgens het team passen sommige richtlijnen niet goed bij AI-systemen zonder scherm, zoals spraakassistenten en activiteitstrackers. Er valt niets te volgen of te missen bij een richtlijn die niet van toepassing is. Richtlijnen kunnen elkaar ook tegenwerken: het team verwacht situaties waarin het lastig is om meerdere richtlijnen tegelijk te volgen. Een review levert geen cijfer op om uit te delen: de review laat een team per fase zien wat ontbreekt, en het team kiest wat het eerst aanpakt. De HAX Toolkit van Microsoft zet de 18 richtlijnen bij elkaar met een werkboek voor deze keuze: samen met het team bepalen welke richtlijnen het product als eerste krijgt.
        """),
        mo.md(r"""
        **PAIR.** Het People + AI Research-team van Google (PAIR) schreef het People + AI Guidebook, voor het eerst verschenen in 2019 en later bijgewerkt met nieuwe inzichten. De zes hoofdstukken gaan van wat gebruikers nodig hebben en de data, via mentale modellen, uitleg en vertrouwen, en feedback en controle, tot fouten. Het hoofdstuk over mentale modellen sluit aan bij het begin van de 18 richtlijnen: mentale modellen helpen verwachtingen te scheppen over wat een product wel en niet kan. Het advies is om bij het eerste gebruik meteen open te zijn over wat je product wel en niet kan.

        De afbeelding laat de 18 richtlijnen zien langs de tijd die iemand met een product werkt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Elk vak is één fase, met een vierkantje voor elke richtlijn. Een review loopt een product langs alle 18, en geeft bij elke richtlijn een antwoord: toegepast, ontbreekt, of niet van toepassing.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **richtlijnen voor mens-AI-interactie** | RICHT-lij-nuh voor mens-aa-ie-in-tur-AK-sie | ontwerpregels voor hoe een AI-product zich hoort te gedragen tegenover de mensen die het gebruiken, zoals duidelijk maken wat het systeem kan en hoe goed, en het makkelijk maken om het systeem te negeren of te verbeteren | `review` |
        """),
        L.watch_out("De vier producten en alle antwoorden in de oefeningen zijn verzonnen door de course. De getallen uit het onderzoek zijn echt, zoals 313 en 277."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo loop je een AI-product langs de richtlijnen:

    1. Neem de 18 richtlijnen in de vier fasen: aan het begin, tijdens de interactie, bij een fout en na verloop van tijd.
    2. Zoek bij elke richtlijn een voorbeeld in het product, en antwoord `"yes"` (toegepast), `"no"` (ontbreekt) of `"n/a"` (niet van toepassing).
    3. Tel per fase de richtlijnen die het product mist.
    4. Reken uit welk deel van de richtlijnen die gelden het product volgt; een richtlijn die niet van toepassing is telt nergens mee.
    5. Kies met het team wat je eerst aanpakt, want richtlijnen kunnen elkaar tegenwerken.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De e-mailantwoorden, een verzonnen product dat korte antwoorden op een e-mail voorstelt, in de fase bij een fout: één antwoord voor elk van de richtlijnen 7 tot en met 11. De code telt de antwoorden `"no"`. Voer de cel uit.
    """)
    return


@app.cell
def example_when_wrong():
    answers = ["yes", "yes", "yes", "no", "no"]
    no = 0
    for answer in answers:
        if answer == "no":
            no += 1
    print(no)
    print(len(answers))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Twee van de vijf richtlijnen voor als het systeem fout zit ontbreken: de e-mailantwoorden houden zich niet in bij twijfel (richtlijn 10), en zeggen niet waarom een antwoord wordt voorgesteld (richtlijn 11). In Oefening 1 tel je dit voor elke fase van een review tegelijk. In Oefening 2 reken je een deel uit: wat moet een antwoord `"n/a"` meetellen?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Wat een product mist, fase voor fase

        `missing(review)` geeft voor elke fase hoeveel richtlijnen een product mist. `review` bevat voor elke fase de lijst met `answers`, één antwoord per richtlijn: `"yes"`, `"no"` of `"n/a"`. `review.items()` geeft elke `phase` met de `answers` erbij, en de binnenste `for` gaat langs elke `answer`. `counts` houdt de telling van elke fase tot nu toe bij: `counts[phase]` begint bij 0. Vervang de `...`.

        De check roept `missing({"initially": ["yes", "no"], "when wrong": ["no", "yes", "yes"]})` aan, en dat moet `{"initially": 1, "when wrong": 1}` geven. Daarna `missing({"during": ["yes", "yes", "n/a"]})`, dat `{"during": 0}` moet geven, en `missing({"initially": ["n/a", "yes"], "over time": ["no", "n/a"]})`, dat `{"initially": 0, "over time": 1}` moet geven. Daarna meer gevallen, met de hele reviews van de vier producten.
        """),
        L.task("Geef de nieuwe telling van de fase bij elk antwoord `\"no\"`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=9)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "`counts[phase]` houdt bij hoeveel richtlijnen van deze fase tot nu toe ontbreken. Wat moet de telling worden als er nog een `answer` `\"no\"` is?",
            "Controleer met de hand met `missing({\"over time\": [\"no\", \"yes\", \"no\", \"no\"]})`: drie van de vier antwoorden zijn `\"no\"`, en de telling gaat van 0 naar 1, 2 en 3. De check verwacht dus `{\"over time\": 3}`.",
            "`                counts[phase] = ___`",
        ],
        why="`counts[phase] + 1` telt één op bij de telling tot nu toe, bij elk antwoord `\"no\"`. `counts[phase] += 1` op een eigen regel doet hetzelfde. Met `1` op deze plek blijft de telling van een fase op 1 staan, hoeveel richtlijnen de fase ook mist.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het deel van de richtlijnen die gelden

        `share(answers)` geeft welk deel van de richtlijnen die gelden een product volgt, een getal van 0 tot 1. `answers` is een lijst met antwoorden, `"yes"`, `"no"` of `"n/a"`. De `for` gaat langs elke `answer`, en telt in `yes` de richtlijnen die het product toepast, en in `no` de richtlijnen die het product mist. Vervang de `...` in de regel met `return`.

        De check roept `share(["yes", "no", "yes", "yes"])` aan, en dat moet `0.75` geven. Daarna `share(["no", "no", "yes", "no", "no"])`, dat `0.2` moet geven, en `share(["yes", "yes"])`, dat `1.0` moet geven. Daarna meer gevallen, met antwoorden `"n/a"` ertussen.
        """),
        L.task("Geef het deel van de richtlijnen die gelden dat het product volgt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=10)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "`yes` telt de richtlijnen die het product toepast, en `no` de richtlijnen die het product mist; een antwoord `\"n/a\"` zit in geen van beide. Welke richtlijnen horen bij het deel, en waardoor deel je?",
            "Controleer met de hand met `share([\"n/a\", \"no\", \"yes\", \"n/a\"])`: één richtlijn toegepast, één gemist, en twee keer niet van toepassing. De check verwacht dus `0.5`.",
            "`    return ___`",
        ],
        why="`yes / (yes + no)` deelt de richtlijnen die het product toepast door alle richtlijnen die gelden. `yes / (len(answers) - answers.count(\"n/a\"))` geeft hetzelfde. `yes / len(answers)` telt een richtlijn die niet van toepassing is als gemist, en klopt alleen als elke richtlijn van toepassing is, zoals in de eerste gevallen van de check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een verwarrende update

    Gebruik wat je las over de vier fasen, en wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="Een navigatie-app gaat van de ene op de andere dag zelf routes veranderen om drukte op de weg te vermijden. Gebruikers klagen dat niemand uitlegt waarom de route verandert, en dat de eigen route niet terug te krijgen is. Welk plan past het best bij de richtlijnen?",
        options={
            "learn": "Sneller leren van wat gebruikers rijden, zodat de nieuwe routes beter passen",
            "screen": "Meer op het scherm laten zien, zoals het weer langs de route",
            "right": "De functie aankondigen, de reden van een nieuwe route laten zien, en de oude route met één tik terug",
            "off": "De functie voor iedereen uitzetten tot de app elke keer opnieuw voor elke gebruiker de allerbeste route kiest",
        },
        correct="right",
        why={
            "right": "Goed: zo volg je richtlijn 18, melden wat er verandert, richtlijn 11, duidelijk maken waarom, en richtlijn 9, makkelijk verbeteren, in de fasen na verloop van tijd en bij een fout. Welke van de drie zou jij als eerste bouwen?",
            "learn": "Leren van gedrag is richtlijn 13, maar dat zegt gebruikers niet waarom de route veranderde, en geeft de eigen route niet terug. Welke richtlijnen uit de fase bij een fout doen dat wel?",
            "screen": "Meer op het scherm beantwoordt de klacht niet: gebruikers weten nog steeds niet waarom de route veranderde. Wat zou gebruikers de reden vertellen?",
            "off": "Geen route is elke keer voor elke gebruiker de beste: een AI-systeem zit soms fout, en de richtlijnen gaan over wat er dan gebeurt. Wat helpt gebruikers als de route verkeerd is?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) handelden gebruikers naar een mentaal model, gebouwd uit wat het systeem liet zien. Hier liep je AI-producten langs de 18 richtlijnen van Amershi en anderen (2019), in vier fasen: aan het begin, tijdens de interactie, bij een fout en na verloop van tijd. In Oefening 1 miste elk verzonnen product het meest na verloop van tijd, samen 13 van de 28 richtlijnen van deze fase; in Oefening 2 volgde de navigatie 0,75 van de richtlijnen die gelden, en de spraakassistent 0,5. De richtlijnen 1 en 2 helpen gebruikers vanaf het begin aan een mentaal model dat werkt. In *Onzekerheid laten zien in de interface* zoek je uit hoe een systeem kan laten zien hoe zeker het is, zoals richtlijn 2 vraagt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_missing, result_share):
    L.wrap_up(result_missing, result_share, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
