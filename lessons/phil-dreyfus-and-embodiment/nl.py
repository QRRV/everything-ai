# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-dreyfus-and-embodiment. Route: course/route/lessen/mens.yaml. Checks, de ritten en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-dreyfus-and-embodiment", "nl")
    C = L.checks   # het regelboek van de course, de 16 situaties, de onthouden ritten en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Het frame problem](/course/open/phil-frame-problem?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_frame():
    quick_frame = L.choice(
        "quick-frame",
        question="In de blokkenwereld van de course kopieerde `apply` elk feit dat een handeling niet veranderde. Om welk probleem kwam deze ene regel heen, in een nette wereld?",
        options={
            "grounding": "Het symbol grounding problem: wat de symbolen van de wereld betekenen",
            "right": "Het smalle frame problem: een frame axiom voor elke handeling en elk feit dat de handeling met rust laat",
            "count": "Tellen hoeveel handelingen een wereld van 3 blokken heeft",
            "wide": "Ook het bredere frame problem, want een robot die elk onveranderd feit kopieert weet ook welke gevolgen van het plan ertoe doen",
        },
        correct="right",
        why={
            "right": "In een nette wereld waarin elke handeling zegt wat er verandert, bewaart één regel de rest: de standaardaanname die Shanahan de common sense law of inertia noemt. Deze les gaat over het probleem dat Dreyfus achter het bredere frame problem zag: weten wat relevant is.",
            "grounding": "Symbol grounding vraagt waar de betekenis van symbolen vandaan komt; `apply` ging over wat een handeling niet verandert. Welke regels verving de ene regel? Zie [Het frame problem](/course/open/phil-frame-problem?lang=nl).",
            "count": "`C.actions(3)` telde de handelingen; `apply` rekende de stand na één handeling uit. Wat bewaarde `apply`? Zie [Het frame problem](/course/open/phil-frame-problem?lang=nl).",
            "wide": "R2D1 wist wat de eigen handelingen veranderden, en zat toch buiten de kamer gevolgen te sorteren in relevante en irrelevante. Welk probleem liet de ene regel open? Zie [Het frame problem](/course/open/phil-frame-problem?lang=nl).",
        },
    )
    quick_frame
    return (quick_frame,)


@app.cell(hide_code=True)
def quick_check_keys():
    quick_keys = L.choice(
        "quick-keys",
        question="`apply` ging door een dictionary met `for fact in state:`. Waar gaat `for threshold in rules:` doorheen, met `rules = {10: 2, 20: 3, 30: 4}`?",
        options={
            "values": "`2`, `3` en `4`: de waarden",
            "right": "`10`, `20` en `30`: de keys, in de geschreven volgorde",
            "pairs": "De paren `(10, 2)`, `(20, 3)` en `(30, 4)`",
            "sorted": "De keys, maar gesorteerd van groot naar klein, want een dictionary bewaart de keys in een eigen volgorde en niet in de geschreven volgorde",
        },
        correct="right",
        why={
            "right": "Een `for` over een dictionary gaat door de keys, in de volgorde waarin de keys erin gezet zijn, zoals `for fact in state:` in de blokkenwereld. `rules[threshold]` geeft dan de waarde bij elke key: hier een versnelling.",
            "values": "`for fact in state:` gaf de namen van de feiten, zoals `\"C on\"`, en niet de waarden. Wat zijn de namen in `rules`? Zie [Het frame problem](/course/open/phil-frame-problem?lang=nl).",
            "pairs": "In `apply` was `fact` één naam, en `state[fact]` gaf de waarde. Welke helft van elk paar geeft de `for`? Zie [Het frame problem](/course/open/phil-frame-problem?lang=nl).",
            "sorted": "`for fact in state:` ging door de feiten van `C.START` in de geschreven volgorde: `\"A on\"` eerst. Welke volgorde houdt `rules`? Zie [Het frame problem](/course/open/phil-frame-problem?lang=nl).",
        },
    )
    quick_keys
    return (quick_keys,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Symbolische AI wedde erop dat denken neerkomt op regels volgen met symbolen. De filosoof Hubert Dreyfus betoogde in 1972 dat de expertise van mensen zo niet werkt: een expert zoekt geen regel op, maar reageert op de hele situatie, met een lichaam, in een wereld. Filosofen van embodied en situated cognition zeggen iets vergelijkbaars. In deze les schrijf je de regel van een beginner en het geheugen van een expert voor hele situaties, en zie je waar de regel misgaat.

    **Een voorbeeld uit het dagelijks leven.** Je controleert niet elk voorwerp in een kamer waar je werkt om te weten wat ertoe doet. Het grootste deel van de kamer negeer je gewoon. Wordt het te warm, dan valt je oog op het raam. Dreyfus gebruikte zulke voorbeelden: wat relevant is laat zich zien in de situatie, zonder een regel die het opsomt.
    """)
    return


@app.cell(hide_code=True)
def predict_stalls():
    guess_stalls = L.guess(
        "stalls",
        question="Het regelboek van de course schakelt naar de tweede versnelling bij snelheid 10, de derde bij 20 en de vierde bij 30, welke weg het ook is. De wereld van de course heeft 16 situaties: vier snelheden, op een vlakke weg of een heuvel, met een lichte of een zware lading. Op een heuvel of met een zware lading is de versnelling die werkt lager. In hoeveel situaties kiest de regel een te hoge versnelling, zodat de auto afslaat?",
        options={
            "zero": "0: een regel van een instructeur werkt altijd",
            "right": "9: elke snelheid vanaf 10, op een heuvel of met een zware lading",
            "all": "16: elke situatie, want een regel die alleen de snelheidsmeter leest zit op elke weg en bij elke lading fout",
            "three": "3: één voor elke rij met een heuvel of een zware lading",
        },
        reveal="**9: elke snelheid vanaf 10, op een heuvel of met een zware lading.** De regel geeft in alle vier de rijen dezelfde versnellingen: 1, 2, 3 en 4. Op een vlakke weg met een lichte lading werken alle vier; in de andere drie rijen is de versnelling die werkt lager vanaf snelheid 10, dus slaat de auto in elke rij 3 keer af.",
    )
    guess_stalls
    return (guess_stalls,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wat computers niet kunnen.** Hubert Dreyfus gaf in de jaren 60 filosofie aan het MIT, en studenten van het AI Lab kwamen naar de colleges over Heidegger. In 1963 werd Dreyfus gevraagd het werk van Allen Newell en Herbert Simon te beoordelen, en zag dat AI-onderzoekers hard bezig waren de rationalistische filosofie om te zetten in een onderzoeksprogramma: denken als rekenen met regels en symbolen. Er volgde in 1965 een paper voor de RAND Corporation, en in 1972 het boek "What Computers Can't Do". In het boek schreef Dreyfus dat de betekenisvolle dingen waartussen we leven geen opgeslagen model in ons hoofd zijn. Het zijn de dingen van de wereld zelf.

        **Wat relevant is.** In 2007 schreef Dreyfus terugkijkend dat het echte probleem niet was om miljoenen feiten op te slaan, maar om te weten welke feiten in een situatie relevant zijn. Dat is het bredere probleem uit [Het frame problem](/course/open/phil-frame-problem?lang=nl), en volgens Dreyfus is het frame problem nog steeds niet opgelost. Programma's uit de jaren 60 en het begin van de jaren 70 kwamen eromheen met microwerelden, waarin de paar eigenschappen die ertoe konden doen van tevoren vastlagen.

        **Beginner en expert.** Hubert Dreyfus en Stuart Dreyfus beschreven vijf stadia van vaardigheid in het boek "Mind Over Machine" (1986): beginner, gevorderde beginner, competent, bekwaam en expert. Een beginner leert regels over eigenschappen die geen context nodig hebben, zoals schakelen naar de tweede versnelling als de naald van de snelheidsmeter op 10 staat, en volgt deze regels net als een computer die een programma volgt. Maar een auto slaat af als je op een heuvel of met een zware lading te vroeg schakelt. Een gevorderde beginner leert van voorbeelden: schakel op als de motor klinkt alsof de motor jaagt, en terug als de motor klinkt alsof de motor zwoegt. Een expert volgt helemaal geen regels meer: wat er moet gebeuren, gebeurt gewoon. Een expert in schaken kan volgens een schatting die Dreyfus en Dreyfus aanhalen ongeveer 100.000 soorten posities onderscheiden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Embodied en situated cognition.** Filosofen en cognitiewetenschappers gingen verder met het lichaam. In de Stanford Encyclopedia of Philosophy schrijven Robert Wilson en Lucia Foglia dat cognitie embodied is als de cognitie sterk afhangt van eigenschappen van het lichaam: als delen van het lichaam buiten het brein een grote rol spelen in het denken. Een voorbeeld van Wilson en Foglia: we maken gebaren als we met elkaar praten, en gebaren helpen niet alleen bij het communiceren maar ook bij het verwerken van taal zelf. "The Embodied Mind" (1991), van Francisco Varela, Evan Thompson en Eleanor Rosch, bouwde voort op de filosoof Maurice Merleau-Ponty. Wilson en Foglia zien embodied cognition als een vorm van situated cognition: denken dat afhangt van de wereld rond wie denkt, zoals een briefje op de deur dat een deel van het onthouden doet. Het klaslokaal van Dreyfus is ook situated: als het te warm wordt, vragen de ramen erom opengezet te worden.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **embodied cognition** | em-BOD-ied kog-NI-sjun | de opvatting dat denken afhangt van een lichaam dat in de wereld handelt, en niet alleen van een brein dat symbolen verwerkt; verwante opvattingen leggen de nadruk op de situatie (situated cognition) of de interactie (enactive cognition) | — |
        | **situated cognition** | SIT-sjoe-ee-tid kog-NI-sjun | de opvatting dat denken afhangt van de situatie waarin iemand denkt en de dingen daarin, zoals gereedschap, briefjes en andere mensen, en niet alleen van wat er in een hoofd gebeurt | — |
        """),
        L.watch_out("De expert van de course vergelijkt nog steeds een lijst eigenschappen: snelheid, weg en lading. Volgens Dreyfus schiet het daar tekort: het geluid van een motor laat zich niet goed vangen in een lijst eigenschappen, en wat een expert ziet is helemaal geen lijst."),
        L.watch_out("Dreyfus richtte de kritiek op symbolische AI: programma's opgebouwd uit regels en symbolen, door John Haugeland Good Old Fashioned AI genoemd, of GOFAI."),
        L.watch_out("Embodied cognitive science is niet één theorie: de Stanford Encyclopedia noemt het een losse familie van onderzoeksprogramma's, en hoeveel het lichaam uitmaakt voor het denken is nog onderwerp van discussie."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Vergelijk een regel met een geheugen van hele situaties:

    1. Schrijf de regel van de beginner: één eigenschap die geen context nodig heeft, zoals de snelheid, en een drempel voor elke handeling.
    2. Pas de regel toe in elke situatie en markeer waar de regel misgaat.
    3. Beschrijf elke onthouden situatie met alle eigenschappen, en de handeling die daar werkte.
    4. Neem voor een nieuwe situatie de handeling van de onthouden situatie die in de meeste eigenschappen overeenkomt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.RULES` is het regelboek van de course: vanaf een snelheid een versnelling. `C.SITUATIONS` bevat de 16 situaties van de afbeeldingen, en `C.MEMORY` de onthouden ritten van de expert, één voor elke situatie, met de versnelling die werkte. Voer de cel uit.
    """)
    return


@app.cell
def example_drive():
    print(C.RULES)
    print(C.SITUATIONS[14])
    print(C.MEMORY[14])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Situatie 14 is snelheid 20 op een heuvel met een zware lading. Het regelboek geeft vanaf 20 de derde versnelling, en de onthouden rit zegt dat de eerste versnelling daar werkte. In oefening 1 schrijf je de regel; in oefening 2 hoe goed een onthouden rit bij een situatie past.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_novice():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De regel van de beginner

        `novice(speed, rules)` geeft de versnelling die het regelboek `rules` bij een snelheid kiest. `rules` is een dictionary van een snelheid naar een versnelling: `{10: 2, 20: 3, 30: 4}` betekent de tweede versnelling vanaf 10, de derde vanaf 20 en de vierde vanaf 30. `gear` begint bij 1. De `for` gaat op volgorde door elke `threshold` in `rules`, en `gear = rules[threshold]` zet de versnelling van deze regel. Aan het eind geeft `return gear` de versnelling. Vervang de `...` door de voorwaarde voor een regel: de snelheid heeft de drempel bereikt.

        De check roept `novice(10, {10: 2})` aan, wat `2` moet geven: de regel van Dreyfus, de tweede versnelling als de naald op 10 staat. En `novice(25, {10: 2, 20: 3, 30: 4})`, wat `3` moet geven. Daarna andere snelheden en regelboeken. De afbeelding toont je versnellingen in de 16 situaties van de course.
        """),
        L.task("Schakel naar de versnelling van elke regel waarvan de snelheid de drempel bereikt heeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_novice():
    box_novice = L.code_box("novice", lines=7)
    box_novice
    return (box_novice,)


@app.cell(hide_code=True)
def check_novice(box_novice):
    result_novice = L.check("novice", box_novice.value)
    result_novice
    return (result_novice,)


@app.cell(hide_code=True)
def hints_novice():
    L.hints(
        "novice",
        [
            "`speed` is de snelheid van de auto en `threshold` de snelheid van één regel. Welke vergelijking van `speed` en `threshold` vertelt dat de snelheid de drempel bereikt heeft, zodat de `if` de regel de versnelling laat zetten?",
            "Werk het tweede geval met de hand uit: bij snelheid 25 zijn de regels voor 10 en 20 bereikt en de regel voor 30 nog niet. Welke versnelling zet de laatste bereikte regel?",
            "`        if ___:`",
        ],
        why="`speed >= threshold` klopt voor elke regel waarvan de snelheid de drempel bereikt heeft, en de laatste zet de versnelling. De regel leest alleen de snelheidsmeter: in de afbeelding geeft de regel op een heuvel met een zware lading dezelfde versnellingen als op een vlakke weg, en slaat de auto af in 9 van de 16 situaties.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_matches():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Herken een hele situatie

        `matches(case, situation)` telt de eigenschappen waarin een onthouden rit `case` overeenkomt met een nieuwe `situation`. Allebei zijn het dictionaries met een snelheid, een weg en een lading; een onthouden rit bevat ook de versnelling die werkte, en de telling laat deze weg, want de `for` gaat alleen door de eigenschappen van `situation`. `count` begint bij 0. Voor elke `feature` in `situation` telt `count = count + 1` er een bij op, en `return count` geeft het totaal. Vervang de `...` door de voorwaarde voor een overeenkomst: `case` en `situation` hebben dezelfde waarde voor `feature`.

        De check roept `matches({"speed": 15, "road": "hill", "load": "light"}, {"speed": 15, "road": "flat", "load": "light"})` aan, wat `2` moet geven, en `matches({"speed": 25, "road": "flat", "load": "heavy", "gear": 2}, {"speed": 35, "road": "hill", "load": "heavy"})`, wat `1` moet geven. Daarna andere ritten. De afbeelding toont de versnelling die de expert van de course zich herinnert met je `matches`: de versnelling van de onthouden rit die het best bij elke situatie past.
        """),
        L.task("Tel een eigenschap als de rit en de situatie erin overeenkomen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_matches():
    box_matches = L.code_box("matches", lines=7)
    box_matches
    return (box_matches,)


@app.cell(hide_code=True)
def check_matches(box_matches):
    result_matches = L.check("matches", box_matches.value)
    result_matches
    return (result_matches,)


@app.cell(hide_code=True)
def hints_matches():
    L.hints(
        "matches",
        [
            "`case[feature]` is de waarde van `feature` in de onthouden rit, en `situation[feature]` de waarde in de nieuwe situatie. Welke vergelijking na `if` vertelt dat de twee overeenkomen?",
            "Werk het eerste geval met de hand uit: de snelheden zijn allebei 15, de wegen verschillen, en de ladingen zijn allebei licht. In hoeveel eigenschappen komen de twee overeen?",
            "`        if ___:`",
        ],
        why="`case[feature] == situation[feature]` telt de eigenschappen waarin de twee overeenkomen. Hiermee herinnert de expert van de course zich de rit die bij de hele situatie past, snelheid, weg en lading, en de versnelling werkt in alle 16 situaties, waar de auto met de regel van oefening 1 in 9 afslaat.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_body():
    mo.md(r"""
    ### Oefening 3. Wat een lijst weglaat

    Je expert werkt nog steeds met een lijst eigenschappen. Dreyfus en de filosofen van embodied en situated cognition zeggen iets over wat zo'n lijst weglaat.
    """)
    return


@app.cell(hide_code=True)
def choice_body_cell():
    choice_body = L.choice(
        "body",
        question="Wat liet symbolische AI volgens Dreyfus en volgens embodied en situated cognition weg?",
        options={
            "rules": "Meer en betere regels: een expert volgt dezelfde regels als een beginner, alleen sneller",
            "right": "Dat denken afhangt van een lichaam dat in een situatie handelt, en niet alleen van symbolen en regels in een hoofd",
            "facts": "Genoeg opgeslagen feiten: een paar miljoen feiten over voorwerpen zouden een programma laten begrijpen",
            "list": "Niets, want een lijst eigenschappen die lang genoeg is beschrijft elke situatie, dus voegt een lichaam niets toe wat een programma niet kan opslaan",
        },
        correct="right",
        why={
            "right": "Dat is het gedeelde antwoord. Volgens Dreyfus reageert een expert op de situatie in plaats van regels te volgen, en volgens embodied cognition hangt denken af van eigenschappen van het lichaam. Situated cognition voegt de wereld rond wie denkt toe, zoals de ramen die volgens Dreyfus erom vragen opengezet te worden als het te warm wordt in een kamer.",
            "rules": "De expert van Dreyfus volgt geen snellere regels: wat er moet gebeuren, gebeurt gewoon. Waarop reageert de expert?",
            "facts": "Dat was de hoop van Minsky: een paar miljoen feiten over voorwerpen. Dreyfus antwoordde dat het probleem was om te weten welke feiten relevant zijn. Wat maakt iets relevant?",
            "list": "Het geluid van een motor laat zich volgens Dreyfus niet goed vangen in een lijst eigenschappen. Wat heeft een lichaam in een situatie dat een lijst mist?",
        },
    )
    choice_body
    return (choice_body,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Het frame problem](/course/open/phil-frame-problem?lang=nl) had een programma een regel nodig voor alles wat een handeling met rust laat; Dreyfus zag het bredere frame problem, weten wat relevant is, als een teken dat intelligentie helemaal niet bestaat uit regels volgen. Je beginner leest één eigenschap en slaat af; je expert herkent hele situaties en slaat niet af, al werkt de expert nog steeds met een lijst. In *Intelligentie zonder representatie: Brooks en nouvelle AI* ontmoet je robots zonder model van de wereld: robots die direct op de sensoren reageren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_body, result_matches, result_novice):
    L.wrap_up(result_novice, result_matches, choice_body)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
