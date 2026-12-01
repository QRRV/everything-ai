# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-showing-uncertainty. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-showing-uncertainty", "nl")
    C = L.checks   # out_of en chance_by, de verzonnen voorspellingen en buslijnen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Richtlijnen voor AI-producten: PAIR en HAX](/course/open/hai-design-guidelines?lang=nl) en [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_guideline():
    quick_guideline = L.choice(
        "quick-guideline",
        question="Richtlijn 2 van de 18 richtlijnen vraagt om duidelijk te maken hoe goed het systeem kan wat het kan. In welke fase hoort deze richtlijn?",
        options={
            "right": "Aan het begin, bij de start",
            "during": "Tijdens de interactie",
            "wrong": "Bij een fout",
            "time": "Na verloop van tijd, als het systeem heeft geleerd van wat de gebruiker doet",
        },
        correct="right",
        why={
            "right": "Goed: richtlijn 1 zegt wat het systeem kan, en richtlijn 2 hoe goed, vanaf de eerste keer dat iemand het systeem gebruikt. Deze les gaat over dat tweede deel: hoe laat je zien hoe zeker een model is?",
            "during": "Tijdens de interactie horen de richtlijnen 3 tot en met 6, zoals het goede moment en sociale normen. Wanneer moet iemand leren hoe goed het systeem werkt? Zie [Richtlijnen voor AI-producten: PAIR en HAX](/course/open/hai-design-guidelines?lang=nl).",
            "wrong": "Bij een fout horen de richtlijnen 7 tot en met 11, zoals makkelijk verbeteren. Richtlijn 2 komt nog voordat er iets misgaat: in welke fase? Zie [Richtlijnen voor AI-producten: PAIR en HAX](/course/open/hai-design-guidelines?lang=nl).",
            "time": "Na verloop van tijd horen de richtlijnen 12 tot en met 18, zoals voorzichtig leren. Richtlijn 2 helpt vanaf het allereerste begin: in welke fase? Zie [Richtlijnen voor AI-producten: PAIR en HAX](/course/open/hai-design-guidelines?lang=nl).",
        },
    )
    quick_guideline
    return (quick_guideline,)


@app.cell(hide_code=True)
def quick_check_boundary():
    quick_boundary = L.choice(
        "quick-boundary",
        question="Een model voor logistische regressie geeft een voorbeeld de kans 0,5. Wat zegt dat over het voorbeeld?",
        options={
            "sure": "Het model is zeker dat het klasse 1 is",
            "right": "Het ligt op de decision boundary: het model twijfelt",
            "half": "De helft van de features is 0",
            "data": "Het model zag te weinig voorbeelden om er een echte kans aan te geven, zodat 0,5 niets betekent",
        },
        correct="right",
        why={
            "right": "Goed: waar de logit 0 is, is de kans 0,5, en het model neigt naar geen van beide klassen. In deze les zegt een product dat zo'n kans krijgt dat het twijfelt. Wat zou het product kunnen laten zien?",
            "sure": "Klasse 1 hoort bij meer dan 0,5, en 0,5 ligt precies ertussenin. Wat ligt er bij 0,5? Zie [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).",
            "half": "De kans komt uit de logit, niet uit hoeveel features 0 zijn. Waar is de logit 0? Zie [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).",
            "data": "0,5 is een echte kans: de logit is 0, en het model neigt naar geen van beide klassen. Waar liggen zulke voorbeelden? Zie [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl).",
        },
    )
    quick_boundary
    return (quick_boundary,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een weer-app zegt "30% kans op regen". Een bus-app zegt dat de bus over 9 minuten komt, en de bus komt na 15. Een planten-app noemt een plant bij een wazige foto, even zeker als bij een scherpe. Een model zoals logistische regressie geeft een kans, en het product beslist hoe het deze kans laat zien: als getal, als percentage, als woord, als afbeelding, of helemaal niet. Mensen lezen dezelfde kans op verschillende manieren, en één getal kan zekerder lijken dan het model is. In [Richtlijnen voor AI-producten: PAIR en HAX](/course/open/hai-design-guidelines?lang=nl) vroeg richtlijn 2 om duidelijk te maken hoe goed het systeem kan wat het kan. Deze les laat manieren zien om dat te doen.

    **Een voorbeeld uit het dagelijks leven.** Een vriend appt "om 8 uur daar". Een ander appt "tussen 8 en kwart over 8, waarschijnlijk rond 5 over 8, en ik app je als de trein vertraging heeft". Misschien komen allebei om 10 over 8 aan, en toch kun je alleen met het tweede bericht plannen.
    """)
    return


@app.cell(hide_code=True)
def predict_rain():
    guess_rain = L.guess(
        "rain",
        question="750 mensen in Amsterdam, Athene, Berlijn, Milaan en New York kregen de vraag wat \"30% kans op regen morgen\" betekent. In New York koos twee derde voor regen op 30% van de dagen zoals morgen, wat weerdiensten ermee bedoelen. Hoeveel mensen kozen voor deze lezing in de vier Europese steden? Antwoord voordat je verder leest.",
        options={
            "most": "De meesten, net als in New York",
            "right": "Slechts een derde tot een vijfde",
            "all": "Allemaal, want een weersverwachting betekent in elke stad hetzelfde",
            "nobody": "Niemand",
        },
        reveal="**Slechts een derde tot een vijfde.** In New York koos twee derde van de ondervraagden voor de dagen, terwijl in Amsterdam, Berlijn, Milaan en Athene slechts een derde tot een vijfde voor de dagen koos. In Europa kozen de meeste mensen voor regen gedurende 30% van de tijd. Dezelfde 30% betekende voor verschillende mensen iets anders.",
    )
    guess_rain
    return (guess_rain,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Zeggen hoe zeker.** Een model zoals logistische regressie geeft een kans, zoals 0,7. Het People + AI Guidebook van Google PAIR noemt in het hoofdstuk Explainability + Trust een paar manieren om deze kans te laten zien. Groepen: in plaats van een getal toont het product een groep, zoals hoge, gemiddelde of lage zekerheid. De paar waarschijnlijkste antwoorden: deze foto is misschien van New York, Tokio of Los Angeles. Of een getal, vaak een gewoon percentage. Het guidebook waarschuwt dat zekerheid in getallen riskant is, omdat getallen ervan uitgaan dat gebruikers kansen goed begrijpen. En: als het getal niets verandert aan wat de gebruiker beslist, laat het getal dan weg.
        """),
        mo.md(r"""
        **Aantallen uit een groep.** Gigerenzer en Hoffrage (1995) gaven 60 studenten in Salzburg 15 opgaven, zoals een medische test, één keer met kansen, zoals 1%, 80% en 9,6%, en één keer als aantallen: 1% werd 10 van de 1000, 80% werd 8 van de 10, enzovoort. Met aantallen kwam 46% van de antwoorden langs de goede stappen bij de uitkomst, met kansen 16%. Een **frequentieformaat** is een manier om een kans te schrijven als een aantal uit een groep gevallen, zoals "7 van de 10" of "op 3 van de 10 dagen zoals morgen" in plaats van 0,7 of 30%, wat veel mensen makkelijker volgen dan een kans.
        """),
        mo.md(r"""
        **Uit welke groep?** Een aantal heeft een groep nodig. In het onderzoek van de gok hierboven boden Gigerenzer en anderen (2005) lezingen aan zoals regen morgen in 30% van het gebied, regen morgen gedurende 30% van de tijd, en regen op 30% van de dagen zoals morgen. Weerdiensten bedoelen de dagen. De onderzoekers raden aan om dat erbij te zeggen: misverstanden worden veel kleiner als je vermeldt over welke groep de kans gaat. Een weer-app kan zo zeggen: "regen op 3 van de 10 dagen zoals morgen".
        """),
        mo.md(r"""
        **Een spreiding, in stippen.** Matthew Kay en anderen (2016) onderzochten apps die zeggen wanneer de bus komt, te beginnen bij 172 gebruikers van OneBusAway, een app voor bustijden. De onderzoekers waarschuwen dat één getal zonder onzekerheid vaak een valse zekerheid geeft: de app zegt 9 minuten, en de bus komt misschien na 5 of na 15. De onderzoekers tekenden de voorspelling als stippen, een quantile dotplot. Met 20 stippen staat elke stip voor een twintigste van de kans, en je telt: wie 3 van de 50 keer de bus wil missen, telt bij 50 stippen 3 stippen van links af. In een online onderzoek met 541 deelnemers kregen de deelnemers de vraag hoe groot de kans is dat de bus over 10 minuten of eerder komt. Met 20 stippen liepen de antwoorden het minst uiteen, minder dan bij een vloeiende kromme van de kans: de antwoorden zaten ongeveer 1,15 keer zo dicht bij elkaar. Meer stippen hielpen niet: met 100 stippen liepen de antwoorden even ver uiteen als bij de kromme. En de deelnemers vonden de stippen minder mooi om te zien.
        """),
        mo.md(r"""
        **Als het model het niet weet.** Bij een kans rond 0,5 twijfelt het model: het voorbeeld ligt dicht bij de decision boundary. Een product hoort dan niet zelfverzekerd te gokken. Het hoofdstuk Errors + Graceful Failure van het guidebook raadt aan om uit te leggen waarom er geen antwoord kwam, en andere wegen verder te bieden. En: als een AI-systeem faalt, is het vaak het makkelijkst om de gebruiker het te laten overnemen. Het voorbeeld uit het hoofdstuk: er zijn niet genoeg gegevens om de prijzen van vluchten naar Parijs volgend jaar te voorspellen, probeer het over een maand nog eens. **Graceful failure** is de manier waarop een AI-product zich gedraagt als het geen goed antwoord kan geven: het zegt dat het twijfelt of niet kan helpen, en biedt een weg verder, zoals om meer invoer vragen of de mens het laten overnemen, in plaats van zelfverzekerd te gokken. De andere kant is ook een risico: een misleidend hoge zekerheid kan gebruikers een uitkomst blind laten aannemen.

        De afbeelding laat één kans in drie vormen zien, en één voorspelling van een bus als één getal en als 20 stippen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De kans, het percentage en het aantal zeggen hetzelfde, en alleen het aantal noemt de eigen groep. De ene stip bij 9 minuten verbergt dat de bus ook na 3 minuten kan komen, of na 22.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **frequentieformaat** | free-KWEN-sie-formaat | een manier om een kans te schrijven als een aantal uit een groep gevallen, zoals "7 van de 10" of "op 3 van de 10 dagen zoals morgen" in plaats van 0,7 of 30%, wat veel mensen makkelijker volgen dan een kans | `out_of(p, group)` |
        | **graceful failure** | GREES-ful FEE-ljur | de manier waarop een AI-product zich gedraagt als het geen goed antwoord kan geven: het zegt dat het twijfelt of niet kan helpen, en biedt een weg verder, zoals om meer invoer vragen of de mens het laten overnemen, in plaats van zelfverzekerd te gokken | |
        """),
        L.watch_out("De voorspellingen, de buslijnen en de planten-app in deze les zijn verzonnen door de course. De getallen uit de onderzoeken zijn echt, zoals 46% en 16%."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo laat je zien hoe zeker een AI-product is:

    1. Vraag wat iemand met de kans gaat doen, en laat de kans weg als de kans niets verandert.
    2. Schrijf een kans als een aantal uit een groep: 0,68 wordt 7 van de 10.
    3. Zeg uit welke groep het aantal komt, zoals dagen zoals morgen.
    4. Laat een spreiding zien in plaats van één getal, zoals 20 stippen, en laat mensen de stippen tellen tot de minuut waar het om gaat.
    5. Zeg het als het model twijfelt, en bied een weg verder, zoals om meer invoer vragen of de mens het laten overnemen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De 20 stippen van lijn 12, een verzonnen buslijn: de voorspelling van wanneer de bus komt, in minuten vanaf nu. De code telt de stippen na 12 minuten. Voer de cel uit.
    """)
    return


@app.cell
def example_later():
    dots = [3, 4, 5, 6, 6, 7, 7, 8, 8, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19, 22]
    later = 0
    for dot in dots:
        if dot > 12:
            later += 1
    print(later)
    print(later / len(dots))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    6 van de 20 stippen liggen na 12 minuten: de kans dat de bus van lijn 12 later komt is 0,3, en de kans dat de bus binnen 12 minuten komt is 0,7. In Oefening 1 schrijf je een kans als een aantal uit een groep. In Oefening 2 tel je de stippen op een minuut of eerder: telt een stip die precies op de minuut ligt mee?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_out_of():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een kans als aantal

        `out_of(p, group)` geeft de kans `p` als een aantal uit een groep van `group` gevallen, zoals 7 van de 10. `count` bevat dat aantal, een heel getal. Vervang de `...`.

        De check roept `out_of(0.7, 10)` aan, en dat moet `7` geven. Daarna `out_of(0.3, 10)`, dat `3` moet geven, en `out_of(0.85, 20)`, dat `17` moet geven. Daarna meer gevallen, met de vier verzonnen voorspellingen erbij.
        """),
        L.task("Geef het aantal uit de groep, een heel getal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_out_of():
    box_out_of = L.code_box("out_of", lines=4)
    box_out_of
    return (box_out_of,)


@app.cell(hide_code=True)
def check_out_of(box_out_of):
    result_out_of = L.check("out_of", box_out_of.value)
    result_out_of
    return (result_out_of,)


@app.cell(hide_code=True)
def hints_out_of():
    L.hints(
        "out_of",
        [
            "`p` is een deel van 0 tot 1, en `group` het aantal gevallen. `count` moet een heel getal zijn: `round(6.8)` geeft `7`.",
            "Controleer met de hand met `out_of(0.68, 10)`: 0,68 van 10 ochtenden is 6,8, en het dichtstbijzijnde hele getal is 7. De check verwacht dus `7`.",
            "`    count = ___`",
        ],
        why="`round(p * group)` neemt het deel `p` van de groep, en rondt dat af op het dichtstbijzijnde hele getal. `int(p * group)` kapt de decimalen juist af, en geeft 6 voor 0,68 van 10, waar 7 dichterbij ligt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_chance_by():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De stippen tellen

        `chance_by(dots, minute)` geeft de kans dat de bus op de `minute` of eerder komt. `dots` is de voorspelling van de app, een lijst met minuten, zoals de 20 stippen van een lijn. De `for`-loop gaat langs elke `dot`, en `count` telt de stippen die de test in de `if`-regel doorstaan. De `return`-regel deelt `count` door `len(dots)`, het aantal stippen. Vervang de `...` door de test.

        De check roept `chance_by([6, 8, 9, 12], 10)` aan, en dat moet `0.75` geven. Daarna `chance_by([3, 5, 11, 14, 15], 10)`, dat `0.4` moet geven, en `chance_by([12, 13], 10)`, dat `0.0` moet geven. Daarna meer gevallen, met de drie verzonnen lijnen erbij.
        """),
        L.task("Tel elke stip op de minuut of eerder."),
    ])
    return


@app.cell(hide_code=True)
def exercise_chance_by():
    box_chance_by = L.code_box("chance_by", lines=7)
    box_chance_by
    return (box_chance_by,)


@app.cell(hide_code=True)
def check_chance_by(box_chance_by):
    result_chance_by = L.check("chance_by", box_chance_by.value)
    result_chance_by
    return (result_chance_by,)


@app.cell(hide_code=True)
def hints_chance_by():
    L.hints(
        "chance_by",
        [
            "`dot` is één minuut van de voorspelling, en `minute` de minuut waarop de reiziger de bus wil hebben. Welke vergelijking is waar voor een stip eerder dan de minuut, en voor een stip precies op de minuut?",
            "Controleer met de hand met `chance_by([10, 10, 11], 10)`: twee stippen liggen precies op minuut 10, en één erna. De check verwacht dus `0.6667`.",
            "`        if ___:`",
        ],
        why="`dot <= minute` is waar voor een stip op de minuut of eerder. `minute >= dot` zegt hetzelfde. `dot < minute` laat de stippen precies op de minuut weg, en klopt alleen als daar geen stip ligt, zoals in de eerste gevallen van de check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een wazige foto

    Gebruik wat je las over graceful failure, en wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_plant():
    choice_which = L.choice(
        "which",
        question="Een verzonnen planten-app krijgt een wazige foto. Het model geeft 0,38 voor de waarschijnlijkste plant, 0,33 voor de tweede en 0,29 voor de derde. Wat moet de app laten zien?",
        options={
            "first": "De waarschijnlijkste plant als antwoord, met 38%",
            "right": "Dat de app twijfelt, de drie planten waartussen de app twijfelt, en een tip om een scherpere foto te maken",
            "nothing": "Een foutmelding, en verder niets",
            "high": "De waarschijnlijkste plant als zeker antwoord, want drie planten op het scherm brengen de gebruiker alleen in verwarring en maken de app minder slim",
        },
        correct="right",
        why={
            "right": "Goed: dit is graceful failure. De app zegt dat de app twijfelt, toont de paar waarschijnlijkste antwoorden, en biedt een weg verder, want een scherpere foto geeft één plant misschien 0,9. Welk van de drie delen telt het zwaarst als een plant giftig kan zijn?",
            "first": "38% lijkt op een antwoord, maar het model geeft de andere twee bijna evenveel: 0,33 en 0,29. Wat zou de gebruiker vertellen dat de app twijfelt?",
            "nothing": "Alleen een foutmelding laat de gebruiker vastlopen, zonder iets om te proberen. Welke weg verder zou de app kunnen bieden?",
            "high": "Een zeker antwoord bij een twijfelend model is precies de misleidend hoge zekerheid waar het guidebook voor waarschuwt: gebruikers nemen dan misschien een verkeerde plant aan. Wat moet de app in plaats daarvan laten zien?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Richtlijnen voor AI-producten: PAIR en HAX](/course/open/hai-design-guidelines?lang=nl) vroeg richtlijn 2 om duidelijk te maken hoe goed het systeem kan wat het kan. In [Logistische regressie en de decision boundary](/course/open/ml-logistic-regression?lang=nl) gaf een model een kans, en twijfelde het model bij 0,5. Hier schreef je kansen als aantallen uit een groep, zoals de bus binnen 10 minuten op 7 van de 10 ochtenden, en telde je 20 stippen: lijn 12 komt in 10 van de 20 stippen binnen 8 minuten, 0,5, terwijl één getal 9 minuten zou zeggen. Bij twijfel zegt een product met graceful failure dat ook, en biedt het een weg verder. In *Aanwijzen, praten of uitbesteden: stijlen van interactie* vergelijk je de manieren waarop mensen een systeem vertellen wat mensen willen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_chance_by, result_out_of):
    L.wrap_up(result_out_of, result_chance_by, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
