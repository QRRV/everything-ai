# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-fiction-and-policy. Route: course/route/lessen/mens.yaml. Checks, the survey, Speedy and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-fiction-and-policy", "nl")
    C = L.checks   # de enquête, het model van Speedy, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_type():
    quick_type = L.choice(
        "quick-type",
        question="In de lijst van 15 verhalen uit de les is \"Frankenstein\" (1818) het oudste verhaal van een type. Welk type?",
        options={
            "helper": "De helper, in dienst van de makers",
            "right": "De rebel: keert zich tegen de makers",
            "companion": "De metgezel",
            "outgrows": "De geest die ons ontgroeit, want het schepsel groeit voorbij wat Victor Frankenstein kan begrijpen of beheersen",
        },
        correct="right",
        why={
            "right": "Het schepsel keert zich tegen de maker: een rebel, de oudste in de lijst. In deze les leer je de naam die Isaac Asimov gaf aan de angst achter zulke verhalen.",
            "helper": "Het schepsel dient Victor Frankenstein niet. Wat doet het schepsel met de maker? Zie [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl).",
            "companion": "In de lijst van de les beginnen de metgezellen in 1999. Wat doet het schepsel met de maker? Zie [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl).",
            "outgrows": "In de lijst van de les begint de geest die ons ontgroeit in 1956. Wat doet het schepsel met de maker? Zie [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl).",
        },
    )
    quick_type
    return (quick_type,)


@app.cell(hide_code=True)
def quick_check_compare():
    quick_compare = L.choice(
        "quick-compare",
        question='Met `years = {"R.U.R.": 1920, "Portal": 2007}`, wat is `years["Portal"] < years["R.U.R."]`?',
        options={
            "true": "`True`",
            "right": "`False`, want 2007 is groter dan 1920",
            "titles": '`True`, want de titel "Portal" komt in het alfabet eerder dan "R.U.R."',
            "error": "Een fout, want `<` vergelijkt alleen getallen die je zelf typt",
        },
        correct="right",
        why={
            "right": '`years["Portal"]` is 2007 en `years["R.U.R."]` is 1920, en `2007 < 1920` is `False`. In deze les vergelijk je op dezelfde manier twee getallen uit twee dictionaries.',
            "true": 'Zoek eerst beide waarden op: welke jaren geven `years["Portal"]` en `years["R.U.R."]`? Zie [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl).',
            "titles": "Vierkante haken zoeken de waarden op, dus vergelijkt `<` twee jaren, geen twee titels. Wat is kleiner, 2007 of 1920? Zie [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl).",
            "error": "`<` vergelijkt twee getallen, ook als de getallen uit een dictionary komen. Wat is kleiner, 2007 of 1920? Zie [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl).",
        },
    )
    quick_compare
    return (quick_compare,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Discussiëren mensen over AI, dan praten verhalen mee. Een politicus waarschuwt voor moordrobots, een krant drukt een beeld uit een film af, een bedrijf belooft een helper die nooit moe wordt. Verhalen bepalen mee waar mensen op hopen en waar mensen bang voor zijn bij AI, en daarmee wat mensen van beleid vragen: de regels die overheden en organisaties maken. In deze les ontmoet je de wetten voor robots van Isaac Asimov, de angst waar Asimov een naam aan gaf, en een enquête over wat 1078 mensen voelden bij acht verhalen over AI; en je maakt van een verhaal van Asimov een klein model in Python.

    **Een voorbeeld uit het dagelijks leven.** Vraag mensen wat er mis kan gaan met AI, en velen antwoorden met een film: machines die de wereld overnemen. Vraag wat er vandaag misgaat met AI, en de antwoorden zijn kleiner en dichterbij: een chatbot die een bron verzint, of een systeem dat een sollicitatie afwijst zonder reden.
    """)
    return


@app.cell(hide_code=True)
def predict_concern():
    guess_concern = L.guess(
        "concern",
        question="In 2019 vroeg een enquête 1078 mensen in het Verenigd Koninkrijk naar acht korte verhalen over wat AI zou kunnen brengen: vier over hoop, zoals een leven zonder zwaar werk, en vier over angst, zoals machines die tegen ons in opstand komen. Bij hoeveel van de acht waren meer mensen bezorgd dan enthousiast?",
        options={
            "two": "2",
            "four": "4: de vier verhalen over angst",
            "right": "6 van de 8",
            "all": "Alle 8, want mensen vrezen elke nieuwe technologie meer dan dat mensen ernaar uitkijken",
        },
        reveal="**6 van de 8.** Alleen twee soorten hoop maakten meer mensen enthousiast dan bezorgd: een leven zonder zwaar werk, met 29% enthousiast en 13% bezorgd, en een veel langer leven, met 25% en 21%. 45% was bezorgd over de opstand, het verhaal van \"The Terminator\", en 7% enthousiast. Zelfs twee soorten hoop maakten meer mensen bezorgd dan enthousiast. In deze les zoek je deze verhalen met een functie.",
    )
    guess_concern
    return (guess_concern,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie wetten voor robots.** In 1942 publiceerde het tijdschrift "Astounding Science Fiction" het verhaal "Runaround" van Isaac Asimov. Daarin schreef Asimov drie wetten voor robots op. De latere robotverhalen van Asimov houden zich aan deze wetten, de drie wetten van de robotica. In vertaling:

        1. "Een robot mag een mens geen letsel toebrengen, of door niets te doen toelaten dat een mens schade oploopt."
        2. "Een robot moet de bevelen van mensen gehoorzamen, behalve als zulke bevelen ingaan tegen de Eerste Wet."
        3. "Een robot moet het eigen bestaan beschermen, zolang deze bescherming niet ingaat tegen de Eerste of de Tweede Wet."

        **Een cirkel op Mercurius.** In "Runaround" moet de robot Speedy selenium halen uit een poel op Mercurius, 17 mijl verderop. Boven de poel hangt een gas dat het ijzeren lichaam van Speedy aantast, dus duwt de derde wet de robot terug. Het bevel werd terloops gegeven, dus trekt de tweede wet maar zwak; en Speedy is een dure robot, dus werd de derde wet sterker gemaakt. Speedy cirkelt rond de poel, op de plek waar trekken en duwen even sterk zijn. Powell, een van de twee mannen op Mercurius, doorbreekt de cirkel door zelf het gevaar in te lopen: de eerste wet wint van de andere twee, en Speedy draagt Powell terug naar een veilige plek.

        De course maakt van de cirkel een eigen klein model, want Asimov noemt geen getallen. De drang om het terloopse bevel te gehoorzamen is 2, en de drang om zichzelf te beschermen is 7 gedeeld door de afstand tot de poel, dus groeit deze drang als Speedy dichterbij komt:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Elke wet doet precies wat er staat, en toch belandt de robot ergens waar niemand op hoopte. Dat doen de robotverhalen van Asimov steeds weer: het zijn gedachte-experimenten, verhalen die één ding aan de wereld veranderen en volgen waar het heen leidt. Hier is dat ene ding een robot die zich aan vaste regels houdt.

        **Een angst met een naam.** Asimov noemde de angst dat een gemaakt wezen zich tegen de maker keert het **Frankensteincomplex**, naar het schepsel in "Frankenstein". In een essay uit 1964 beschreef Asimov een vaste verhaallijn uit de sciencefiction, in vertaling: "robots werden gemaakt en vernietigden de maker". De robots van Asimov houden zich aan de wetten, deels als antwoord op deze verhaallijn. Films bleven erop terugkomen: in "The Terminator" (1984) keert een computer voor defensie zich tegen de mensen die het systeem bouwden.

        **Verhalen in het debat.** In december 2018 publiceerde de Royal Society, de nationale academie van wetenschappen van het Verenigd Koninkrijk, werk over verhalen over AI. Volgens de Royal Society laten westerse verhalen vooral "hyperagressieve figuren zoals de Terminator" zien, en tonen Japanse verhalen AI vaker "als vriend of gereedschap"; zulke verhalen kunnen "grote gevolgen hebben voor onderzoek, financiering en regelgeving" (in vertaling). In 2019 deelden Stephen Cave en Kanta Dihal de verhalen over AI in naar vier soorten hoop, elk met de angst waar de hoop in kan omslaan:

        | Hoop | Wat AI brengt | Angst | Wat er misgaat |
        |---|---|---|---|
        | onsterfelijkheid (`immortality`) | een veel langer leven | onmenselijkheid (`inhumanity`) | mensen raken het menselijke kwijt |
        | gemak (`ease`) | een leven zonder zwaar werk | overbodigheid (`obsolescence`) | mensen zijn niet meer nodig |
        | genot (`gratification`) | elke wens vervuld | vervreemding (`alienation`) | mensen blijven alleen achter met machines |
        | macht (`dominance`) | macht over anderen | opstand (`uprising`) | de machines keren zich tegen ons |

        De twee schreven dat het beeld dat mensen van AI hebben "kan beïnvloeden hoe AI ontwikkeld, ingezet en gereguleerd wordt" (in vertaling). Hetzelfde jaar vroegen de twee samen met Kate Coughlan aan 1078 mensen in het Verenigd Koninkrijk naar deze acht verhalen: hoe bekend elk verhaal was, hoe waarschijnlijk het verhaal leek, en of het verhaal enthousiasme of zorgen opriep. De opstand was bekend: 44% kende het verhaal uit de media of uit een gesprek.

        **Wat verhalen goed zagen.** In november 1909 publiceerde E. M. Forster "The Machine Stops": mensen wonen alleen in kamers onder de grond, praten met elkaar via iets wat lijkt op videobellen en chatberichten, en zijn voor alles afhankelijk van een enorme Machine, tot de Machine stopt. Meer dan een eeuw later hoort videobellen bij het gewone leven. Toch is een verhaal geen voorspelling: een verhaal kiest één verandering en volgt de verandering tot het eind. Sommige verhalen kwamen uit, zoals de schermen van Forster; veel verhalen kwamen niet uit, en de metalen robots uit films, met een eigen wil, lijken weinig op de AI van nu: vooral software die leert van data.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **Frankensteincomplex** | FRANK-en-stain-kom-PLEKS | de naam die Asimov gaf aan de angst dat een gemaakt wezen zich tegen de maker keert, zoals het schepsel in "Frankenstein" | `C.CONCERNED["uprising"]` |
        """),
        L.watch_out("In deze les is beleid (in het Engels *policy*) het geheel van regels dat een overheid of een organisatie maakt, zoals een wet over AI. In andere lessen heeft *policy* ook een technische betekenis, voor de manier waarop een programma dat leert kiest wat het doet."),
        L.watch_out("De enquête vroeg mensen in het Verenigd Koninkrijk, in 2019, naar korte verhalen van de onderzoekers. De uitkomst zegt wat deze mensen toen voelden, niet wat iedereen van AI vindt; en mensen met een score daartussen, niet enthousiast en niet bezorgd, tellen in geen van beide getallen mee."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Hoop en angst vergelijken in een enquête:

    1. Zet het percentage mensen dat enthousiast was over elk verhaal in een dictionary, en het percentage dat bezorgd was in een tweede, met dezelfde keys.
    2. Loop met een `for`-regel langs de keys.
    3. Zoek beide getallen van een key op, en vergelijk de getallen met `>`.
    4. Voeg elke key waarvoor de vergelijking `True` is toe aan een lijst, met `append`.
    5. Lees de uitkomst als wat deze mensen toen zeiden: niet als wat AI gaat doen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.EXCITED` is een dictionary met elk van de acht verhalen van de enquête als key, zoals `"uprising"`, en het percentage mensen dat enthousiast was als waarde; `C.CONCERNED` heeft het percentage dat bezorgd was, en `C.HOPES` noemt de vier soorten hoop. De cel laat beide getallen van elke hoop zien, en daarna het aantal verhalen en het percentage mensen dat bezorgd was over de opstand. Voer de cel uit.
    """)
    return


@app.cell
def example_survey():
    for _name in C.HOPES:
        print(_name, C.EXCITED[_name], C.CONCERNED[_name])
    print(len(C.CONCERNED), C.CONCERNED["uprising"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Gemak (29 tegen 13) en onsterfelijkheid (25 tegen 21) maakten meer mensen enthousiast dan bezorgd. Bij genot (11 tegen 30) en macht (17 tegen 34) was het andersom, hoewel het soorten hoop zijn. In Oefening 1 zoek je elk verhaal dat meer mensen bezorgd dan enthousiast maakte; in Oefening 2 schrijf je één stap van het model van Speedy.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_concern():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Meer zorgen dan enthousiasme

        `more_concern(excited, concerned)` krijgt twee dictionaries met dezelfde keys: `excited` heeft het percentage mensen dat enthousiast was over elk verhaal, en `concerned` het percentage dat bezorgd was. De `for`-regel loopt langs elke `name`, en `names.append(name)` voegt het verhaal toe aan de lijst `names` als meer mensen bezorgd dan enthousiast waren. Vervang de `...` door deze vergelijking.

        De check roept `more_concern({"ease": 29, "uprising": 7, "immortality": 25, "dominance": 17}, {"ease": 13, "uprising": 45, "immortality": 21, "dominance": 34})` aan, en dat moet `["uprising", "dominance"]` geven. Daarna andere dictionaries, met lege dictionaries erbij. De afbeelding laat je functie los op alle acht verhalen van de enquête.
        """),
        L.task("Zoek de verhalen die meer mensen bezorgd dan enthousiast maakten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_concern():
    box_concern = L.code_box("more_concern", lines=7)
    box_concern
    return (box_concern,)


@app.cell(hide_code=True)
def check_concern(box_concern):
    result_concern = L.check("more_concern", box_concern.value)
    result_concern
    return (result_concern,)


@app.cell(hide_code=True)
def hints_concern():
    L.hints(
        "more_concern",
        [
            "`concerned[name]` is het percentage mensen dat bezorgd was over het verhaal `name`, en `excited[name]` het percentage dat enthousiast was. Het verhaal komt in `names` als het eerste getal het grootste is.",
            "Vergelijk twee getallen met `>`: `45 > 7` is `True`, want 45 is groter dan 7.",
            "`        if ___:`",
        ],
        why="`concerned[name] > excited[name]` is `True` als meer mensen bezorgd dan enthousiast waren over het verhaal. In de enquête geldt dat voor 6 van de 8 verhalen: de vier soorten angst, en twee soorten hoop, genot en macht.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_step():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De cirkel van Speedy

        In het eigen model van de course voor "Runaround" krijgt `step(distance, obey)` de afstand `distance` van Speedy tot de poel, in mijl, en `obey`, de drang om het bevel te gehoorzamen: de tweede wet. `protect = 7 / distance` is de drang om zichzelf te beschermen: de derde wet. Deze drang is klein ver van de poel, en groter dichtbij. Is de drang om te gehoorzamen de sterkste, dan stapt Speedy een mijl dichterbij; anders een mijl terug. Vervang de `...` door deze test.

        De check roept `step(17, 2)` aan, en dat moet `16` geven: op 17 mijl van de poel wint het terloopse bevel, 2, van de drang om zichzelf te beschermen, 7 / 17, ongeveer 0,41. Daarna andere afstanden en bevelen. De afbeelding laat jouw Speedy 24 stappen lopen, vanaf 17 mijl van de poel, met het terloopse bevel.
        """),
        L.task("Schrijf één stap van de wandeling van Speedy."),
    ])
    return


@app.cell(hide_code=True)
def exercise_step():
    box_step = L.code_box("step", lines=6)
    box_step
    return (box_step,)


@app.cell(hide_code=True)
def check_step(box_step):
    result_step = L.check("step", box_step.value)
    result_step
    return (result_step,)


@app.cell(hide_code=True)
def hints_step():
    L.hints(
        "step",
        [
            "`obey` is de drang om te gehoorzamen, en `protect` de drang om zichzelf te beschermen op deze afstand `distance`. Speedy stapt dichterbij als de eerste drang groter is.",
            "Vergelijk de twee drangen met `>`: op 17 mijl van de poel is `2 > 7 / 17` gelijk aan `True`, dus stapt Speedy dichterbij.",
            "`    if ___:`",
        ],
        why="`obey > protect` stuurt Speedy dichterbij zolang het bevel de sterkste drang is. Met het terloopse bevel van 2 loopt Speedy van 17 mijl naar 3, en daarna heen en weer tussen 3 en 4 mijl, rond 3,5 mijl, waar de twee drangen gelijk zijn: een cirkel, net als in het verhaal.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_thought():
    mo.md(r"""
    ### Oefening 3. Een verhaal in het debat

    Terug naar het debat, en de films daarin.
    """)
    return


@app.cell(hide_code=True)
def choice_thought_cell():
    choice_thought = L.choice(
        "thought",
        question="In een debat over een wet over AI wijst iemand naar \"The Terminator\". Hoe lees je zo'n verhaal volgens deze les?",
        options={
            "forecast": "Als een voorspelling van wat AI gaat doen",
            "right": "Als een gedachte-experiment: het verhaal laat één mogelijke afloop zien, en het debat heeft nog steeds bewijs over echte systemen nodig",
            "ignore": "Als iets om weg te laten, want een verzonnen verhaal zegt niets",
            "fear": "Als bewijs dat mensen bang zijn voor AI, dus moet de wet alles doen wat deze angst het meest wegneemt, wat het bewijs over echte systemen ook zegt",
        },
        correct="right",
        why={
            "right": "Een verhaal verandert één ding en volgt waar het heen leidt. Zo kan een verhaal een risico laten zien dat het nakijken waard is, maar het zegt iets over het verhaal, niet over de systemen waar een wet over gaat.",
            "forecast": "Een verhaal is geen meting van wat AI gaat doen. Wat kan een verhaal laten zien, als het geen voorspelling is?",
            "ignore": "Een verhaal kan een risico laten zien dat het nakijken waard is, zoals de wetten van Asimov lieten zien hoe vaste regels misgaan. Hoe kan een debat een verhaal gebruiken zonder het als voorspelling te nemen?",
            "fear": "Angsten verdienen aandacht, en toch heeft een wet ook bewijs over echte systemen nodig. Hoe kan een verhaal helpen zonder de plaats van het bewijs in te nemen?",
        },
    )
    choice_thought
    return (choice_thought,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Gemaakte wezens in verhalen: van golems tot robots op het scherm](/course/open/hist-artificial-beings?lang=nl) sorteerde je verhalen over gemaakte wezens op type; hier zag je hoe zulke verhalen in het debat over AI terechtkomen: de wetten van Asimov als gedachte-experiment over regels, het Frankensteincomplex als angst met een naam, en een enquête over hoop en angst. Twee dictionaries met dezelfde keys gaven elk verhaal twee getallen om te vergelijken. In *Drie stromingen: symbolen, statistiek en netwerken* laat je de verhalen achter voor de scholen in AI die elk inzetten op één weg naar intelligentie.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_thought, result_concern, result_step):
    L.wrap_up(result_concern, result_step, choice_thought)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
