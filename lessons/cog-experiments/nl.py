# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les cog-experiments. Route: course/route/lessen/mens.yaml. Checks, de functies van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-experiments", "nl")
    C = L.checks   # rotation_times en best_speed van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Drie niveaus van verklaring: Marr](/course/open/cog-marr-levels?lang=nl), en een over [Een lijn passen met de hand](/course/open/ml-fit-by-hand?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_marr():
    quick_marr = L.choice(
        "quick-marr",
        question="Een psycholoog wil weten welke stappen een geest zet om twee vormen te vergelijken. Op welk niveau van Marr ligt deze vraag?",
        options={
            "theory": "Op het computationele niveau",
            "right": "Op het algoritmische niveau, van representatie en stappen",
            "hardware": "Op het implementatieniveau",
            "none": "Op geen enkel niveau, want de stappen van een geest zie je alleen in een machine die iemand gebouwd heeft en kan openmaken",
        },
        correct="right",
        why={
            "right": "Goed: welke stappen, in welke representatie, is het middelste niveau. In deze les zie je hoe een stopwatch een aanwijzing geeft over deze stappen.",
            "theory": "Het computationele niveau vraagt wat er berekend wordt en waarom, niet welke stappen. Welk niveau vraagt naar het hoe? Zie [Drie niveaus van verklaring: Marr](/course/open/cog-marr-levels?lang=nl).",
            "hardware": "Het implementatieniveau vraagt waarin de stappen draaien, zoals neuronen. Welk niveau vraagt naar de stappen zelf? Zie [Drie niveaus van verklaring: Marr](/course/open/cog-marr-levels?lang=nl).",
            "none": "De niveaus van Marr gelden voor elk systeem dat informatie verwerkt, ook voor een geest. Welk niveau vraagt naar de stappen? Zie [Drie niveaus van verklaring: Marr](/course/open/cog-marr-levels?lang=nl).",
        },
    )
    quick_marr
    return (quick_marr,)


@app.cell(hide_code=True)
def quick_check_fit():
    quick_fit = L.choice(
        "quick-fit",
        question="Je past een lijn met de hand en probeert vijf waarden voor één parameter. Welke waarde houd je?",
        options={
            "first": "De waarde waarmee je begon",
            "largest": "De grootste",
            "right": "De waarde met de laagste loss",
            "highest": "De waarde met de hoogste loss, want een hoge loss laat zien dat de lijn het meest uit de voorbeelden heeft gehaald",
        },
        correct="right",
        why={
            "right": "Goed: de laagste loss geeft de lijn die het best bij de voorbeelden past. In deze les pas je een lijn door reactietijden.",
            "first": "Het beginpunt doet er niet toe; het gaat erom hoe goed de lijn past. Welk getal zegt je dat? Zie [Een lijn passen met de hand](/course/open/ml-fit-by-hand?lang=nl).",
            "largest": "Een grotere waarde is geen betere; de lijn kan doorschieten. Welk getal zegt je hoe goed de lijn past? Zie [Een lijn passen met de hand](/course/open/ml-fit-by-hand?lang=nl).",
            "highest": "Een hoge loss betekent dat de lijn ver van de voorbeelden ligt. Welke loss zoek je? Zie [Een lijn passen met de hand](/course/open/ml-fit-by-hand?lang=nl).",
        },
    )
    quick_fit
    return (quick_fit,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Niemand kan in een geest kijken en een gedachte zien. Toch weten psychologen veel over de stappen van een geest, met weinig meer dan een stopwatch: de duur van een taak zegt iets over hoeveel werk de taak vraagt. Hersenscans voegen toe waar en wanneer het brein actief is. AI-onderzoek leent beide manieren van kijken: het meet van buitenaf wat een model doet, en het kijkt naar binnen terwijl het model werkt. In deze les leer je een klassiek experiment kennen, van Shepard en Metzler, met tekeningen die je in je hoofd draait, pas je een lijn door reactietijden, en vergelijk je EEG, MEG en fMRI.

    **Een voorbeeld uit het dagelijks leven.** Houd een plattegrond ondersteboven, en voordat je weet of je links of rechts moet, draai je de kaart, of je draait de kaart in je hoofd. Van de tweede manier zie je niets. Een stopwatch merkt het toch.
    """)
    return


@app.cell(hide_code=True)
def predict_line():
    guess_line = L.guess(
        "line",
        question="Shepard en Metzler lieten mensen twee tekeningen zien van een voorwerp van blokjes, het tweede gedraaid over een hoek van 0 tot 180 graden, en maten hoe lang het duurde om \"hetzelfde\" te zeggen. Hoe verandert deze tijd met de hoek?",
        options={
            "flat": "De tijd blijft gelijk: hetzelfde voorwerp zie je meteen",
            "right": "De tijd groeit in een rechte lijn met de hoek",
            "jump": "De tijd is kort tot 90 graden, en springt dan omhoog",
            "back": "De tijd groeit eerst en zakt weer richting 180 graden, want een helemaal omgedraaid voorwerp herken je makkelijker dan een half gedraaid voorwerp",
        },
        reveal="**De tijd groeit in een rechte lijn.** Volgens Shepard en Metzler is de reactietijd een opvallend lineaire functie van het verschil in hoek tussen de twee voorwerpen: van ongeveer 1 seconde bij 0 graden tot 4 à 6 seconden bij 180 graden.",
    )
    guess_line
    return (guess_line,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Gedrag als venster.** Een gedachte kun je niet zien. Een psycholoog kan wel gedrag meten: wat mensen antwoorden, hoe vaak het antwoord fout is, en hoe lang het duurt. Dat laatste getal heet de **reactietijd**: de tijd vanaf het moment dat iets getoond wordt tot het antwoord. Een taak met meer stappen in de geest hoort langer te duren, en zo geven reactietijden een aanwijzing over het algoritme van een geest: het middelste van de drie niveaus van Marr.

        **Mentale rotatie.** In 1971 publiceerden Roger Shepard en Jacqueline Metzler een experiment in het tijdschrift Science. Acht volwassen proefpersonen zagen elk 1.600 paren perspectieftekeningen van voorwerpen, elk gemaakt van tien blokjes, vlak tegen elkaar vastgezet tot een stevige arm met precies drie rechte hoeken. In de helft van de paren toonde de tweede tekening hetzelfde voorwerp in een andere stand: gedraaid over een van tien hoeken van 0 tot 180 graden; in de andere helft een ander voorwerp: een spiegelbeeld, ook gedraaid. De proefpersonen trokken aan een hendel rechts zodra het voorwerp hetzelfde was, en aan een hendel links bij een ander voorwerp. Gemiddeld was slechts 3,2 procent van de antwoorden fout. De uitkomst: de reactietijd groeide in een opvallend rechte lijn met het verschil in hoek. Ongeveer 1 seconde bij 0 graden, en 4 tot 6 seconden bij 180 graden, afhankelijk van de persoon. Een draai in de diepte duurde niet langer dan een draai in het platte vlak van de tekening. En alle proefpersonen zeiden dat het ene voorwerp eerst in gedachten naar de stand van het andere moest draaien, voor het vergelijken lukte. Dat is **mentale rotatie**. De Stanford Encyclopedia of Philosophy zegt het zo: het was alsof de proefpersonen het beeld in het hoofd met een vaste snelheid draaiden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Een lijn door de tijden.** Een rechte lijn heeft twee getallen: waar de lijn begint, en hoe steil de lijn stijgt. Hier is het begin de tijd bij 0 graden: beide tekeningen zien, vergelijken en aan de hendel trekken. De stijging is het draaien. Bij een snelheid van 60 graden per seconde kost elke graad een zestigste seconde, en de tijd is dan het begin plus de hoek gedeeld door de snelheid. Shepard en Metzler schatten de gemiddelde snelheid op ongeveer 60 graden per seconde. Welk begin en welke snelheid passen het best bij één persoon? Dat is een lijn passen met de hand: waarden proberen, en de waarde met de laagste loss houden.

        **Wat de lijn niet bewijst.** De lijn past bij het beeld van een plaatje dat met een vaste snelheid draait, en bewijst het niet. Just en Carpenter stelden dat de rechte lijn niet uit een draaiend beeld vanbinnen komt, en wel uit meer oogbewegingen. Beide verklaringen voorspellen dezelfde rechte lijn, en met alleen reactietijden kun je geen keuze maken. Psychologen kijken ook naar het brein zelf, op het implementatieniveau, om dichterbij te komen.

        **Kijken naar het brein.** In 1924 nam Hans Berger de elektrische activiteit van menselijke hersenen op, en in 1929 publiceerde Berger de methode, onder de titel "Über das Elektrenkephalogramm des Menschen": het **EEG**, dat de activiteit meet met elektroden op de hoofdhuid. EEG volgt veranderingen binnen milliseconden, en zegt weinig over de plek waar de veranderingen vandaan komen: het aantal elektroden begrenst hoe scherp een EEG plaatsen onderscheidt. MEG meet de zwakke magnetische velden van de activiteit in het brein: enkele tientallen tot honderden femtotesla, terwijl het magnetische veld van de aarde zelf ongeveer 50 microtesla is. De scanner staat dus in een magnetisch afgeschermde kamer. Net als EEG, en anders dan fMRI, is MEG sterk in het volgen van de tijd. **fMRI** volgt het bloed: een MRI-scanner meet het BOLD-signaal, dat afhangt van de zuurstof in het bloed. fMRI is scherp over waar, vaak op de schaal van een millimeter, en laat: het signaal verandert pas ongeveer 2 tot 3 seconden na het begin van de activiteit, en bereikt het hoogste punt na 4 tot 6 seconden. EEG en MEG zijn scherp over wanneer en vaag over waar, en bij fMRI is het andersom: elke methode ruilt het een in voor het ander.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **reactietijd** | ree-AK-sie-tait | de tijd vanaf het moment dat iets getoond wordt tot het antwoord, zoals een druk op een toets; in de psychologie een aanwijzing voor hoeveel werk een taak in de geest kost | `times` |
        | **mentale rotatie** | men-TAA-le roo-TAA-tsie | een afbeelding van een voorwerp in je hoofd draaien; in het experiment van Shepard en Metzler (1971) groeide de tijd om te zien dat twee tekeningen hetzelfde voorwerp tonen in een rechte lijn met de hoek tussen de twee | `rotation_times` |
        | **EEG** | ee-ee-GEE | het meten van de elektrische activiteit van het brein met elektroden op de hoofdhuid; snel genoeg om veranderingen binnen milliseconden te volgen, maar vaag over de plek in het brein waar de veranderingen vandaan komen | — |
        | **fMRI** | ef-em-er-IE | met een MRI-scanner meten waar het brein actief is door de zuurstof in het bloed te volgen; precies over waar, vaak tot op een millimeter, maar traag over wanneer, omdat het signaal pas seconden na de activiteit stijgt | — |
        """),
        L.watch_out("Een reactietijd meet de hele weg van zien tot antwoorden. Pas het verschil tussen twee situaties wijst naar de stap daartussen, zoals bij twee hoeken."),
        L.watch_out("Een hersenscan laat zien waar of wanneer de activiteit verandert, niet wat de activiteit betekent. De stap van het algoritme bij de activiteit moet iemand nog verklaren en toetsen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo leer je uit reactietijden iets over de stappen van een geest:

    1. Kies een taak waarin het aantal stappen hoort te groeien met iets wat je kunt instellen, zoals de hoek.
    2. Meet bij elke instelling veel antwoorden, en neem het gemiddelde.
    3. Pas een lijn door de gemiddelden, het begin plus de hoek gedeeld door de snelheid, met de laagste loss.
    4. Lees de lijn: het begin is de tijd voor alles behalve het draaien, en de snelheid zegt hoe snel het draaien gaat.
    5. Vraag je af welke andere verklaring dezelfde lijn voorspelt, en welke meting de twee uit elkaar kan houden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 4 van het recept voor één persoon die 1,0 seconde nodig heeft bij 0 graden en 4,0 seconden bij 180 graden: het verschil is het draaien, en 180 graden gedeeld door de draaitijd geeft de snelheid. Met deze snelheid voorspelt de laatste regel de tijd bij 90 graden. Voer de cel uit.
    """)
    return


@app.cell
def example_speed():
    time_0 = 1.0
    time_180 = 4.0
    turning = time_180 - time_0
    speed = 180 / turning
    print(turning)
    print(speed)
    print(time_0 + 90 / speed)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `3.0`, `60.0` en `2.5`, in Python met een punt: drie seconden draaien voor 180 graden is 60 graden per seconde, en bij 90 graden, halverwege, voorspelt de lijn halverwege tussen 1 en 4 seconden. Bij 6 seconden voor 180 graden draait iemand met 180 / 5 = 36 graden per seconde. In Oefening 1 schrijf je de lijn voor alle hoeken tegelijk.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rotation():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De lijn van een geest

        `rotation_times(angles, start, speed)` geeft voor elke hoek in de lijst `angles` de reactietijd terug zoals de lijn de tijd voorspelt. `start` is de tijd bij 0 graden in seconden, en `speed` de snelheid van het draaien in graden per seconde. De lijst `times` begint leeg, de `for`-loop gaat langs elke `angle`, en `times.append(...)` voegt de tijd voor deze hoek toe; `return times` geeft de lijst terug. Vervang de `...` door de tijd voor één `angle`: het begin, plus de tijd die het draaien kost.

        De check roept `rotation_times([0, 60, 120, 180], 1, 60)` aan, en dat moet `[1.0, 2.0, 3.0, 4.0]` geven, en `rotation_times([0, 90, 180], 0.5, 60)`, en dat moet `[0.5, 2.0, 3.5]` geven. Daarna andere hoeken, beginwaarden en snelheden. De afbeelding tekent je lijn voor een begin van 1 seconde en een snelheid van 50 graden per seconde over de reactietijden van één verzonnen persoon.
        """),
        L.task("Geef voor elke hoek het begin plus de tijd die het draaien kost."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rotation():
    box_rotation = L.code_box("rotation", lines=6)
    box_rotation
    return (box_rotation,)


@app.cell(hide_code=True)
def check_rotation(box_rotation):
    result_rotation = L.check("rotation", box_rotation.value)
    result_rotation
    return (result_rotation,)


@app.cell(hide_code=True)
def hints_rotation():
    L.hints(
        "rotation",
        [
            "`times.append` voegt voor elke `angle` één tijd toe. Deze tijd is `start`, plus het draaien: een `angle` in graden kost `angle` gedeeld door `speed` seconden. Hoe schrijf je deze som in Python?",
            "Reken het na voor 120 graden met een begin van 1 en een snelheid van 60: het draaien kost 120 / 60 = 2 seconden, en met het begin erbij geeft dat `3.0`.",
            "`        times.append(___)`",
        ],
        why="`start + angle / speed` is de lijn van de les: de tijd zonder draaien, plus de graden gedeeld door de graden per seconde. Python deelt eerst en telt dan op, en haakjes zijn niet nodig.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_speed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De snelheid die het best past

        `best_speed(speeds, angles, times, start)` probeert elke snelheid in de lijst `speeds` en geeft de snelheid terug waarvan de lijn het dichtst bij de reactietijden `times` ligt, bij de hoeken `angles` en een vaste `start`: een lijn passen met de hand, waarbij Python het proberen doet. `import numpy as np` haalt `numpy` binnen als `np`, en de eerste twee regels in de functie maken arrays van `angles` en `times` met `np.array`. De lijst `losses` begint leeg, en de `for`-loop gaat langs elke `speed`. `residuals` bevat per hoek hoe ver de gemeten tijd van de lijn ligt; `losses.append((residuals ** 2).mean())` voegt de mean squared error van deze snelheid toe. Na de loop wordt `losses` een array, en `speeds[losses.argmin()]` geeft de snelheid met de laagste loss terug. Vervang de `...` door de residuen: de tijden min de lijn bij deze snelheid.

        De check roept `best_speed` aan met de snelheden 30, 40, 50, 60, 70 en 80, de tien hoeken en tijden van de verzonnen persoon uit Oefening 1, en een begin van 1: dat moet `50` geven. Een tweede aanroep met drie hoeken moet `60` geven. Daarna andere mensen met een ander begin. De afbeelding laat de loss van elke snelheid zien, en tekent de lijn bij de snelheid uit je functie, met de residuen.
        """),
        L.task("Maak residuals de tijden min de lijn bij deze snelheid."),
    ])
    return


@app.cell(hide_code=True)
def exercise_speed():
    box_speed = L.code_box("speed", lines=13)
    box_speed
    return (box_speed,)


@app.cell(hide_code=True)
def check_speed(box_speed):
    result_speed = L.check("speed", box_speed.value)
    result_speed
    return (result_speed,)


@app.cell(hide_code=True)
def hints_speed():
    L.hints(
        "speed",
        [
            "`residuals` is de gemeten `times` min wat de lijn voorspelt. De lijn bij deze `speed` is `start` plus `angles` gedeeld door `speed`; omdat `angles` en `times` arrays zijn, rekent numpy dat voor alle hoeken tegelijk uit. Wat trek je van wat af?",
            "Reken het na voor de hoek 180, een gemeten tijd van 4,5 seconden, een begin van 1 en een snelheid van 50: de lijn geeft 1 + 180 / 50 = 4,6, en het residu is 4,5 − 4,6 = −0,1.",
            "`        residuals = ___`",
        ],
        why="`times - (start + angles / speed)` is het residu van alle hoeken tegelijk: wat gemeten is, min wat de lijn voorspelt. De haakjes doen ertoe: zonder haakjes tel je de hoeken bij het residu op, in plaats van de hoeken af te trekken.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_method():
    mo.md(r"""
    ### Oefening 3. Wanneer, of waar?

    Elke manier van meten is scherp over één ding. Welke past bij deze vraag?
    """)
    return


@app.cell(hide_code=True)
def choice_method_cell():
    choice_method = L.choice(
        "method",
        question="Een onderzoeker wil tot op een honderdste seconde weten op welk moment het brein op een afbeelding begint te reageren. Welke meting past?",
        options={
            "fmri": "fMRI, want fMRI laat het brein het scherpst zien",
            "rt": "Een reactietijd, ook gemeten in milliseconden",
            "right": "EEG of MEG: beide volgen veranderingen binnen milliseconden",
            "any": "Elk van de drie, want elke hersenscan meet dezelfde activiteit van dezelfde neuronen op hetzelfde moment, alleen met andere machines",
        },
        correct="right",
        why={
            "right": "Goed: EEG en MEG meten de elektrische activiteit van het brein, en de magnetische velden daarvan, binnen milliseconden. fMRI zou zeggen waar, en het signaal komt seconden later.",
            "fmri": "fMRI is scherp over waar, en het signaal stijgt pas 2 tot 3 seconden na de activiteit. Welke meting is scherp over wanneer?",
            "rt": "Een reactietijd meet wanneer het antwoord komt, met alles tussen de afbeelding en de hendel erin. Welke meting kijkt binnen milliseconden naar het brein zelf?",
            "any": "EEG en MEG meten de elektrische activiteit en de magnetische velden van het brein zelf; fMRI volgt het bloed, en dat komt seconden later. Welke meting is scherp over wanneer?",
        },
    )
    choice_method
    return (choice_method,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Drie niveaus van verklaring: Marr](/course/open/cog-marr-levels?lang=nl) leerde je drie niveaus van verklaren; hier gaven reactietijden een aanwijzing over het middelste niveau, de stappen van een geest, en keken hersenscans naar het onderste niveau. Met [Een lijn passen met de hand](/course/open/ml-fit-by-hand?lang=nl) paste je een lijn door huizenprijzen; hier pasten je `rotation_times` en `best_speed` een lijn door reactietijden, en de snelheid zegt hoe snel één persoon een afbeelding in het hoofd draait. In *Heuristieken en biases* zie je wat zulke experimenten vonden over hoe mensen oordelen en beslissen: vuistregels die meestal werken, en op voorspelbare manieren misgaan.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_method, result_rotation, result_speed):
    L.wrap_up(result_rotation, result_speed, choice_method)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
