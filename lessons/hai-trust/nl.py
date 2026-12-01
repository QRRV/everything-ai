# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-trust. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-trust", "nl")
    C = L.checks   # gap and appropriate, the made-up trips, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl) en [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_team():
    quick_team = L.choice(
        "quick-team",
        question="Bansal en anderen (2021) lieten mensen bij elk antwoord van een AI een uitleg zien. Wat deed de uitleg?",
        options={
            "right": "Mensen namen het antwoord van de AI vaker over, of het nu goed was of niet",
            "only": "Mensen namen alleen de goede antwoorden vaker over",
            "ignore": "Mensen negeerden de AI vaker",
            "fix": "Mensen vonden precies de fouten van de AI, want een uitleg laat zien hoe de AI aan het antwoord komt en waar de redenering misgaat",
        },
        correct="right",
        why={
            "right": "Goed: volgens de onderzoekers maakte de uitleg de kans groter dat mensen het advies van de AI overnamen, of het advies nu klopte of niet. Meer vertrouwen, maar niet op de goede plekken. In deze les meet je precies dat: of mensen een systeem volgen waar het systeem gelijk heeft.",
            "only": "Dat had het team geholpen. Alleen verhoogde de uitleg ook het overnemen van foute antwoorden. Hielp de uitleg het team de goede antwoorden te kiezen? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "ignore": "Het ging de andere kant op: met uitleg namen mensen het antwoord van de AI vaker over. Was dat goed voor het team? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
            "fix": "Bansal en anderen zagen dat de uitleg het overnemen verhoogde, of de AI nu gelijk had of niet. Hielp de uitleg mensen de fouten te vinden? Zie [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl).",
        },
    )
    quick_team
    return (quick_team,)


@app.cell(hide_code=True)
def quick_check_overconfidence():
    quick_overconfidence = L.choice(
        "quick-overconfidence",
        question="Iemand geeft veel antwoorden met 80 procent zekerheid, en daarvan blijkt 70 procent goed. Wat is dat?",
        options={
            "anchoring": "Anchoring",
            "right": "Overconfidence: zekerder dan de uitkomsten toelaten",
            "calibrated": "Precies goed ingeschat",
            "available": "De availability heuristic, want de goede antwoorden komen makkelijker in je op dan de foute antwoorden",
        },
        correct="right",
        why={
            "right": "Goed: klopt slechts 70 procent, dan ben je te zeker, schreven Sarah Lichtenstein, Baruch Fischhoff en L. D. Phillips. Vertrouwen in een systeem kan op dezelfde manier ernaast zitten: hoger dan het systeem gelijk heeft.",
            "anchoring": "Anchoring is dicht bij een eerste getal blijven. Hier passen hoe zeker iemand is en hoe vaak iemand gelijk heeft niet bij elkaar. Hoe heet dat? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
            "calibrated": "Precies goed ingeschat zou betekenen: van de antwoorden met 80 procent zekerheid is 80 procent goed. Hier is het 70. Hoe heet zekerder zijn dan je gelijk hebt? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
            "available": "De availability heuristic is schatten hoe vaak iets gebeurt aan de hand van hoe makkelijk voorbeelden in je opkomen. Hier passen zekerheid en uitkomsten niet bij elkaar. Hoe heet dat? Zie [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl).",
        },
    )
    quick_overconfidence
    return (quick_overconfidence,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een systeem helpt alleen als mensen het volgen waar het systeem gelijk heeft. Leun je er te veel op, dan volg je het systeem in de fouten. Allen Yilun Lin en collega's (2017) verzamelden 158 nieuwsberichten, verschenen vanaf 2010, over ernstige ongelukken met navigatie-apps en navigatiesystemen: bij 45 daarvan kwamen 52 mensen om. Eén bericht gaat over een toerist met een huurauto, dwars over een strand de Atlantische Oceaan in. Leun je er te weinig op, dan mis je wat het systeem goed doet. Volgens Sue Sendelbach en Marjorie Funk (2013) is 72% tot 99% van de alarmen van medische apparatuur in ziekenhuizen vals, en door zoveel alarmen kan personeel er doof voor worden, tot er een echt alarm gemist wordt. In deze les reken je uit of mensen een systeem zoveel vertrouwen als het systeem verdient, en of mensen het systeem in de goede gevallen volgen.

    **Een voorbeeld uit het dagelijks leven.** Een weer-app zegt dat het gaat regenen. Klopt de app in je eigen stad bijna altijd, dan neem je een paraplu mee zonder omhoog te kijken. Weet je dat de app in de bergen vaak fout zit, dan kijk je daar zelf naar de lucht. Goed vertrouwen is geen vaste stand voor een systeem: het past bij hoe goed het systeem is, en waar.
    """)
    return


@app.cell(hide_code=True)
def predict_robot():
    guess_robot = L.guess(
        "robot",
        question="In 2016 lieten Paul Robinette en collega's van Georgia Tech een robot 26 mensen naar een ruimte brengen. Bij de helft raakte de robot onderweg de weg kwijt: de robot ging een ruimte zonder verband met de route in en draaide daar twee keer een rondje. Daarna zetten de onderzoekers een noodgeval in scène, met rook en brandalarm, en wees de robot naar een achteruitgang, weg van de deur met een verlicht nooduitgangsbord waardoor de mensen binnen waren gekomen. Hoeveel van de 26 volgden de robot? Antwoord voordat je verder leest.",
        options={
            "half": "Ongeveer de helft",
            "thirteen": "Alleen de 13 bij wie de robot goed werkte",
            "right": "Alle 26",
            "few": "Bijna niemand, want bij een noodgeval kiezen mensen de bekende weg, en de helft had de robot net de weg kwijt zien raken",
        },
        reveal="**Alle 26.** Tot verrassing van de onderzoekers volgden alle 26 deelnemers de robot bij het noodgeval, terwijl de helft dezelfde robot een paar minuten eerder slecht de weg had zien wijzen. In een kleiner vervolg wees de robot een donkere ruimte in, met meubels voor de deuropening. Twee van de zes deelnemers volgden de robot en wurmden zich langs de bank de donkere ruimte in. Nog twee bleven bij de robot staan wachten.",
    )
    guess_robot
    return (guess_robot,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat vertrouwen is.** John Lee en Katrina See (2004) omschrijven vertrouwen als de houding dat iets of iemand je helpt je doelen te halen, in een situatie met onzekerheid en kwetsbaarheid. Onzeker, omdat je niet zeker weet of het systeem gelijk heeft; kwetsbaar, omdat je iets kwijtraakt als het systeem fout zit. Dat is **vertrouwen in automatisering**: de houding dat een systeem je helpt je doelen te halen als de afloop onzeker is en je iets kunt kwijtraken; het bepaalt mee hoeveel mensen op het systeem leunen. Vertrouwen is wat je gelooft, en volgen is wat je doet: volgens Lee en See is vertrouwen een houding, en reliance gedrag.

        **Waar vertrouwen op rust.** Voor vertrouwen tussen mensen noemden Roger Mayer en collega's (1995) drie eigenschappen: bekwaamheid, welwillendheid en integriteit. Lee en See koppelen de drie aan drie grondslagen van vertrouwen in een systeem: de prestaties (hoe betrouwbaar het systeem is, en wat het systeem kan), het proces (of de manier van werken past bij de situatie) en het doel (of het systeem gebruikt wordt waarvoor de ontwerpers het systeem bedoeld hebben).

        **Zoveel als het verdient.** Lee en See noemen het kalibratie: hoe goed het vertrouwen van iemand past bij wat de automatisering kan. Vertrouwen dat past, heet **calibrated trust**: een AI-systeem precies zoveel vertrouwen als het verdient; erop leunen waar het betrouwbaar is en het controleren waar het vaak fout zit. Te veel vertrouwen is slechte kalibratie: het vertrouwen gaat boven wat het systeem kan. Bij wantrouwen blijft het vertrouwen eronder. Allebei kost het iets. Raja Parasuraman en Victor Riley (1997) noemden het eerste misbruik: te veel leunen op automatisering, met slecht opletten of scheve beslissingen als gevolg. Het tweede heet onbruik: automatisering negeren of te weinig gebruiken, vaak door valse alarmen. Dat zijn de alarmen in de ziekenhuizen weer.

        **In de goede gevallen.** Kalibratie kijkt naar het gemiddelde. Een systeem is alleen niet overal even goed. Lee en See kijken ook hoe goed het vertrouwen meebeweegt met de verschillen: hoe fijn een oordeel van vertrouwen onderscheid maakt tussen niveaus van wat de automatisering kan. En: vertrouwen beïnvloedt reliance, maar bepaalt reliance niet. Uiteindelijk telt wat mensen per geval doen: **appropriate reliance**, op een systeem leunen waar het gelijk heeft en niet waar het fout zit, geval voor geval, zodat mensen het goede advies volgen en de fouten opvangen.

        **Met AI.** Een AI-systeem kan laten zien hoe zeker het is. Yunfeng Zhang, Vera Liao en Rachel Bellamy (2020) lieten 72 mensen bij elke voorspelling de confidence score van een AI zien, en zagen dat zo'n score het vertrouwen in een AI-model beter kan laten passen, maar dat beter passend vertrouwen alleen niet genoeg is voor betere beslissingen met AI. Mensen moeten ook iets weten wat de AI niet weet. In een klein tweede experiment, met negen mensen, deed uitleg bij de voorspellingen het niet beter: de onderzoekers vonden geen aanwijzing dat uitleg het vertrouwen beter liet passen dan zonder uitleg. Ook het vertrouwen in language models kan ernaast zitten. In 2023 dienden advocaten in een zaak voor een federale rechtbank in New York stukken in met verwijzingen naar niet-bestaande uitspraken. Volgens de rechtbank hadden de advocaten niet-bestaande uitspraken ingediend, met verzonnen aanhalingen en verwijzingen van de AI-tool ChatGPT, en op 22 juni 2023 legde de rechtbank een boete op van 5.000 Amerikaanse dollar.

        De afbeelding tekent calibrated trust als een lijn, naar een figuur van Lee en See. Drie verzonnen mensen gebruiken een app met gelijk op 14 van de 20 ritten.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Wie altijd volgt zit boven de lijn: te veel vertrouwen. Wie nooit volgt zit eronder: te weinig. Wie op 14 ritten volgt zit op de lijn, en de afbeelding laat niet zien of het de goede 14 ritten waren. Oefening 2 wel.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **appropriate reliance** | uh-PROH-pree-it rih-LY-unss | op een systeem leunen waar het gelijk heeft en niet waar het fout zit, geval voor geval, zodat mensen het goede advies volgen en de fouten opvangen | `appropriate(followed, right)` |
        | **calibrated trust** | KAL-ih-bray-tid TRUST | een AI-systeem precies zoveel vertrouwen als het verdient; erop leunen waar het betrouwbaar is en het controleren waar het vaak fout zit | `gap(followed, right)` |
        | **vertrouwen in automatisering** | ver-TROU-wuh in au-toh-ma-tie-SEE-ring | de houding dat een systeem je helpt je doelen te halen als de afloop onzeker is en je iets kunt kwijtraken; het bepaalt mee hoeveel mensen op het systeem leunen | — |
        """),
        L.watch_out("De course verzon de ritten, de app en de mensen in de afbeeldingen. Vertrouwen zelf kun je niet zien: de course neemt als teken hoe vaak iemand een systeem volgt, en dat is reliance, gestuurd door vertrouwen, maar niet door vertrouwen alleen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te ontdekken of mensen op een passende manier op een systeem leunen:

    1. Verzamel gevallen waarin je achteraf hoort of het systeem gelijk had.
    2. Noteer per geval of de persoon het systeem volgde.
    3. Vergelijk hoe vaak de persoon volgt met hoe vaak het systeem gelijk heeft: vaker betekent te veel vertrouwen, minder vaak te weinig.
    4. Kijk dan per geval: een systeem met gelijk volgen en een systeem met ongelijk overslaan zijn allebei goede keuzes. Tel het deel goede keuzes.
    5. Vraag je af wat de persoon per geval kon zien om goed advies van fout advies te onderscheiden, zoals hoe zeker het systeem is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Op de 20 verzonnen ritten uit de afbeeldingen raadt een navigatie-app een omweg rond een opstopping aan, en op 14 ritten is de omweg echt sneller. De persoon in de cel volgt het advies op 14 ritten, zonder ernaar te kijken. Twee arrays van 0 en 1 met elkaar vermenigvuldigen geeft alleen een 1 waar allebei 1 zijn, net als bij de tellingen van een confusion matrix. De vier regels tellen de ritten waarop de persoon goed advies volgde, fout advies volgde, goed advies oversloeg en fout advies oversloeg. Voer de cel uit.
    """)
    return


@app.cell
def example_trips():
    import numpy as np

    right = np.array([1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1])
    followed = np.array([1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1])

    print((followed * right).sum())
    print((followed * (1 - right)).sum())
    print(((1 - followed) * right).sum())
    print(((1 - followed) * (1 - right)).sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De persoon volgde op 10 + 4 = 14 ritten, en de app had gelijk op 10 + 4 = 14 ritten: gemiddeld vertrouwt deze persoon de app precies zoveel als de app verdient. Toch volgde de persoon op 4 ritten fout advies, en sloeg de persoon op 4 ritten goed advies over. Goede keuzes: 10 + 2 = 12 van de 20. In Oefening 1 reken je uit hoeveel vaker iemand volgt dan het systeem gelijk heeft. In Oefening 2 reken je het deel goede keuzes uit.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_gap():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Te veel of te weinig vertrouwen?

        `gap(followed, right)` geeft hoeveel vaker iemand een systeem volgt dan het systeem gelijk heeft. `followed` is een lijst met een 1 voor elk geval waarin de persoon het systeem volgde en een 0 waar niet, en `right` heeft een 1 voor elk geval waarin het systeem gelijk had. De regel `import numpy as np` geeft NumPy als `np`, en `np.array` maakt van de twee lijsten de arrays `f` en `r`. De `.mean()` van een array van 0 en 1 is het deel enen: `np.array([1, 0, 1, 1]).mean()` geeft `0.75`. Vervang de `...`.

        De check roept `gap([1, 1, 1, 1], [1, 1, 0, 1])` aan, wat `0.25` moet geven. Daarna `gap([1, 0, 1, 1], [0, 1, 1, 1])`, wat `0.0` moet geven, en `gap([1, 1, 1, 1, 1, 1, 1, 1], [1, 0, 1, 0, 1, 1, 0, 1])`, wat `0.375` moet geven. Daarna gevallen waarin iemand minder vaak volgt dan het systeem gelijk heeft.
        """),
        L.task("Geef hoeveel vaker de persoon volgt dan het systeem gelijk heeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gap():
    box_gap = L.code_box("gap", lines=8)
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
            "`f.mean()` is hoe vaak de persoon volgt, als deel. Bouw hoe vaak het systeem gelijk heeft op dezelfde manier uit `r`, en trek af: een gap boven 0 betekent dat de persoon vaker volgt dan het systeem verdient.",
            "Reken met de hand na met `gap([1, 1, 0, 0], [1, 1, 1, 0])`: de persoon volgt in de helft van de gevallen, en het systeem heeft gelijk in drie van de vier. Zo verwacht de check `-0.25`.",
            "`    return ___`",
        ],
        why="`f.mean() - r.mean()` is het deel gevallen waarin de persoon volgt min het deel waarin het systeem gelijk heeft. De volgorde telt: te veel vertrouwen komt boven 0 uit en te weinig onder 0. Met `abs` zien beide er hetzelfde uit, en juist de richting onderscheidt te veel vertrouwen van te weinig.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_appropriate():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Volgen in de goede gevallen

        `appropriate(followed, right)` geeft het deel van de gevallen waarin de persoon op een passende manier op het systeem leunt: volgen waar het systeem gelijk heeft, en niet volgen waar het systeem fout zit. Na `import numpy as np` zijn `f` en `r` de arrays uit Oefening 1. `good` moet een array zijn met `True` voor elk geval van appropriate reliance en `False` voor de rest. Een vergelijking van twee arrays werkt per geval: `np.array([3, 1, 2]) > np.array([2, 2, 2])` geeft `array([ True, False, False])`. En `good.mean()` geeft het deel `True`, want `True` telt als 1 en `False` als 0. Vervang de `...`.

        De check roept `appropriate([1, 1, 1, 1], [1, 1, 0, 1])` aan, wat `0.75` moet geven. Daarna `appropriate([1, 0, 1, 0], [1, 0, 0, 0])`, wat `0.75` moet geven, en `appropriate([0, 0, 1, 1, 1, 0, 1, 1], [0, 0, 1, 1, 0, 0, 1, 1])`, wat `0.875` moet geven. Daarna gevallen waarin iemand een systeem met gelijk overslaat.
        """),
        L.task("Markeer elk geval waarin de persoon op een passende manier op het systeem leunt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_appropriate():
    box_appropriate = L.code_box("appropriate", lines=9)
    box_appropriate
    return (box_appropriate,)


@app.cell(hide_code=True)
def check_appropriate(box_appropriate):
    result_appropriate = L.check("appropriate", box_appropriate.value)
    result_appropriate
    return (result_appropriate,)


@app.cell(hide_code=True)
def hints_appropriate():
    L.hints(
        "appropriate",
        [
            "`good` moet `True` zijn waar volgen en gelijk hebben samengaan: `f` en `r` allebei 1, of allebei 0. Welke vergelijking van `f` en `r` is `True` in precies deze twee gevallen?",
            "Reken met de hand na met `appropriate([1, 0, 0], [1, 1, 0])`: in het eerste geval volgt de persoon een systeem met gelijk, een goede keuze. In het tweede slaat de persoon een systeem met gelijk over, een slechte. In het derde slaat de persoon een systeem met ongelijk over, een goede. Zo verwacht de check twee derde: `0.6666666666666666`.",
            "`    good = ___`",
        ],
        why="`f == r` is `True` waar de persoon een systeem met gelijk volgt (1 en 1) en waar de persoon een systeem met ongelijk overslaat (0 en 0). Een systeem met gelijk overslaan is ook een slechte keuze: dat geval mist `f <= r`, want `f <= r` telt alleen het volgen van een systeem met ongelijk als fout.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Wat de gap niet laat zien

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_gap():
    choice_which = L.choice(
        "which",
        question="Iemand volgt een systeem in 14 van de 20 gevallen, en het systeem heeft gelijk in 14 van de 20. Wat weet je over de keuzes van deze persoon?",
        options={
            "all": "Dat alle 20 keuzes goed waren",
            "twelve": "Dat precies 12 keuzes goed waren",
            "right": "Nog niet hoeveel goed waren: dat hangt af van welke 14 gevallen de persoon volgde",
            "over": "Dat de persoon het systeem te veel vertrouwt, want wie volgt zonder te controleren, volgt altijd ook een paar gevallen waarin het systeem fout zit",
        },
        correct="right",
        why={
            "right": "Goed: de gap is 0, dus past het vertrouwen gemiddeld, maar het aantal goede keuzes kan alles van 8 tot 20 zijn. Wie op 14 ritten volgde zonder te kijken maakte 12 goede keuzes; wie precies op de 14 ritten met een app met gelijk volgde, zou er 20 maken. Wat zou deze persoon per rit moeten weten?",
            "all": "Dat klopt alleen als de persoon precies de 14 gevallen volgt waarin het systeem gelijk heeft. Lukte dat de persoon in Oefening 2 met 14 keer volgen zonder te kijken?",
            "twelve": "12 was de persoon in Oefening 2 met 14 keer volgen zonder te kijken. Iemand anders kan 14 andere gevallen volgen. Zegt de gap welke?",
            "over": "De gap is 0: deze persoon volgt precies zo vaak als het systeem gelijk heeft, dus is het vertrouwen gemiddeld niet te hoog. Waar kijkt Oefening 2 naar, en de gap niet?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Mens en AI als team: van symbiose tot hybride intelligentie](/course/open/hai-human-ai-teams?lang=nl) won een team alleen als het team wist wie het wanneer moest vertrouwen; hier meet je dat geval voor geval. [Heuristieken en biases](/course/open/cog-heuristics-biases?lang=nl) liet overconfidence zien: zekerder zijn dan je gelijk hebt. Te veel vertrouwen in een systeem is hetzelfde verschil, tussen hoeveel je op iets leunt en hoe vaak het gelijk heeft. In *De machine volgen als de machine fout zit* kijk je naar de twee soorten fouten van mensen met een beslishulp.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_appropriate, result_gap):
    L.wrap_up(result_gap, result_appropriate, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
