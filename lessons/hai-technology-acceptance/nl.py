# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-technology-acceptance. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-technology-acceptance", "nl")
    C = L.checks   # scores en fit, de verzonnen vragenlijst van acht mensen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl) en [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_calibrated():
    quick_calibrated = L.choice(
        "quick-calibrated",
        question="Een automobilist volgt een navigatie-app op 14 van de 20 ritten, en de app heeft op 14 van de 20 ritten gelijk. Wat zegt dat?",
        options={
            "every": "Dat de automobilist op elke rit op een passende manier op de app leunt",
            "right": "Dat het vertrouwen gemiddeld past, nog niet dat het per rit past",
            "much": "Dat de automobilist de app te veel vertrouwt",
            "little": "Dat de automobilist de app te weinig vertrouwt, want met goed vertrouwen volgt een automobilist de app op alle 20 ritten",
        },
        correct="right",
        why={
            "right": "Goed: de app even vaak volgen als de app gelijk heeft is calibrated trust op het gemiddelde. Appropriate reliance vraagt meer: de app volgen op de ritten waarop de app gelijk heeft, en niet op de andere. In deze les kijk je naar wat er nog eerder komt: of mensen een systeem überhaupt gaan gebruiken.",
            "every": "Uit 14 keer volgen en 14 keer gelijk blijkt niet op welke ritten de automobilist de app volgde: dat kunnen ook ritten zijn waarop de app fout zit. Wat zegt de overeenkomst van 14 en 14? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "much": "Te veel vertrouwen zou blijken uit de app vaker volgen dan de app gelijk heeft, en hier zijn beide 14 van de 20. Wat zegt de overeenkomst? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "little": "Op alle 20 ritten volgen betekent de app ook volgen op de 6 ritten waarop de app fout zit. Wat zegt de app even vaak volgen als de app gelijk heeft? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
        },
    )
    quick_calibrated
    return (quick_calibrated,)


@app.cell(hide_code=True)
def quick_check_rows():
    quick_rows = L.choice(
        "quick-rows",
        question="`X` heeft een rij voor elk van 5 mensen en een kolom voor elk van 2 scores, en `w` heeft 2 weights. Wat geeft `X @ w + b`?",
        options={
            "two": "2 getallen, één per score",
            "right": "5 getallen, een voorspelling per persoon",
            "one": "1 getal voor de hele groep",
            "table": "Een tabel met 5 rijen en 2 kolommen: elke score keer de eigen weight, plus b",
        },
        correct="right",
        why={
            "right": "Goed: elke rij van `X` keer de weights, plus `b`, geeft één voorspelling voor de rij. In Oefening 2 zijn de rijen mensen, en de kolommen de scores van elke persoon op een vragenlijst.",
            "two": "`X @ w` neemt elke rij van `X` met de weights; de scores zijn de kolommen, en binnen elke rij worden de producten opgeteld. Hoeveel rijen heeft `X`? Zie [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl).",
            "one": "`@` telt op binnen elke rij, niet over de hele groep. Hoeveel rijen heeft `X`? Zie [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl).",
            "table": "Elke score gaat keer de eigen weight binnen `@`, en `@` telt daarna de producten van elke rij op. Wat blijft er per rij over? Zie [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl).",
        },
    )
    quick_rows
    return (quick_rows,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een systeem kan in tests goed werken en toch ongebruikt blijven. Mensen moeten een AI-systeem eerst gaan gebruiken voordat iemand kan zeggen of het systeem een ziekenhuis, een school of een bedrijf helpt, en of mensen dat doen is een vraag over de mensen. Lisa Cornelissen en collega's (2022) vroegen 67 medische professionals in Nederland naar zorgpaden met AI, met een vragenlijst op basis van een model uit deze les. De sterkste voorspeller van acceptatie was wat de onderzoekers de verwachte medische prestatie noemen: of de AI zou helpen bij het medische werk zelf, met een weight van 0,465 in een lineaire regressie. Samen verklaarden de antwoorden 75,4% van de verschillen in acceptatie tussen de professionals. Rui Zheng en collega's (2025) vroegen 247 clinici naar een systeem dat met AI helpt bij de diagnose. De verwachte prestatie en het risico in de ogen van de clinici voorspelden of de clinici het systeem wilden gebruiken; het ervaren gebruiksgemak had, tegen de verwachting van de onderzoekers in, geen significant effect op de intentie om het systeem te gebruiken. In [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl) gebruikten mensen een systeem al, en ging het om de vraag wanneer je het systeem volgt; hier gaat het om de vraag of mensen een systeem überhaupt gaan gebruiken.

    **Een voorbeeld uit het dagelijks leven.** Je sportclub begint met een nieuwe app om een baan te boeken. De app ziet er onhandig uit en kost een paar pogingen, maar laat in één oogopslag de vrije banen zien en scheelt je elke week een telefoontje, en je blijft de app gebruiken. Een app voor het plannen van maaltijden op je telefoon is soepel en mooi, maar bespaart je geen tijd ten opzichte van het lijstje op de koelkast, en na een week open je de app niet meer. Het gemak was niet de reden om de eerste app te blijven gebruiken.
    """)
    return


@app.cell(hide_code=True)
def predict_weight():
    guess_weight = L.guess(
        "weight",
        question="Fred Davis (1989) vroeg 112 mensen bij IBM Canada naar het nut en het gebruiksgemak van twee systemen, een e-mailsysteem en een programma om bestanden te bewerken, en naar hoeveel de mensen de systemen gebruikten. Daarna voorspelde Davis het gebruik uit beide antwoorden tegelijk, met een lineaire regressie. Nut kreeg een weight van 0,57. Welke weight kreeg gebruiksgemak? Antwoord voordat je verder leest.",
        options={
            "same": "Ook ongeveer 0,57",
            "more": "Ongeveer 1,1, twee keer zo veel",
            "right": "Ongeveer 0,07, dicht bij 0",
            "negative": "Onder 0, want mensen verwachten dat een makkelijk systeem te simpel is om nuttig te zijn",
        },
        reveal="**Ongeveer 0,07.** In beide onderzoeken hing nut volgens Davis duidelijk sterker samen met gebruik dan gebruiksgemak; in een tweede onderzoek, met 40 studenten die elk een uur met twee grafische programma's werkten, waren de weights 0,75 en 0,17. Zonder nut in het model ging gebruiksgemak wel samen met gebruik, maar met nut erbij bleef er weinig van over. Davis las dit als een keten: gebruiksgemak maakt een systeem nuttiger, en nut leidt tot gebruik. En volgens Davis maakt geen enkel gebruiksgemak een systeem zonder nuttige functie goed.",
    )
    guess_weight
    return (guess_weight,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee overtuigingen.** Davis noemde twee overtuigingen. Ervaren nut is hoe sterk iemand gelooft dat een systeem het werk zou verbeteren. Ervaren gebruiksgemak is hoe sterk iemand gelooft dat het systeem gebruiken geen moeite zou kosten. Davis mat elke overtuiging met zes stellingen, zoals de stelling dat CHART-MASTER het werk sneller zou maken en de stelling dat CHART-MASTER makkelijk te gebruiken zou zijn, elk met zeven stappen van waarschijnlijk tot onwaarschijnlijk. Nut woog het zwaarst: volgens Davis nemen gebruikers vaak wat ongemak voor lief bij een systeem met hard nodige functies. Dat is het **technology acceptance model**, kort TAM: een model dat verklaart of mensen een technologie gaan gebruiken uit twee overtuigingen: hoe nuttig mensen de technologie vinden en hoe makkelijk in het gebruik.

        **Vier dingen.** Daarna volgden veel modellen. Viswanath Venkatesh, Michael Morris, Gordon Davis en Fred Davis (2003) vergeleken er acht, waaronder TAM, bij 215 mensen in vier organisaties, elk drie keer bevraagd in zes maanden. De acht modellen verklaarden tussen 17% en 53% van de verschillen in hoe graag mensen een systeem wilden gebruiken. Een model uit de onderdelen van de acht verklaarde 69%, en 70% in twee andere organisaties. De vier dingen van dat model zijn prestatieverwachting, hoe sterk iemand gelooft dat het systeem helpt om het werk beter te doen; inspanningsverwachting, hoe makkelijk het gebruik van het systeem lijkt; sociale invloed, hoe sterk iemand gelooft dat belangrijke mensen in de omgeving het gebruik van het systeem verwachten; en faciliterende omstandigheden, of er hulp en de juiste middelen zijn. De eerste drie werken op de intentie om een systeem te gebruiken. Faciliterende omstandigheden werken op het gebruik zelf: hulp in de buurt maakt een systeem niet aantrekkelijker, maar maakt het wel makkelijker om het systeem te blijven gebruiken. De sterkte van elk verband hangt af van gender, leeftijd, ervaring en of het gebruik vrijwillig is. Dat is **UTAUT**: een model dat het technology acceptance model combineert met zeven andere modellen; het voorspelt of mensen een technologie gebruiken uit de verwachte opbrengst, de verwachte moeite, wat belangrijke anderen vinden en de beschikbare hulp.

        **Gemeten met stellingen.** Rensis Likert (1932) liet mensen op stellingen reageren met één van vijf antwoorden, van sterk goedkeuren tot sterk afkeuren, en gaf de antwoorden de getallen 1 tot en met 5. Davis en Venkatesh gebruikten zeven stappen. Eén stelling op zichzelf heet een Likert-item. De score van een persoon op één overtuiging is het gemiddelde, of de som, van de antwoorden op alle stellingen over deze overtuiging, zodat één stelling met een andere lezing minder zwaar weegt. Dat is een **Likert-schaal**: een reeks stellingen met dezelfde stappen voor elk antwoord, bijvoorbeeld van 1, helemaal oneens, tot 7, helemaal eens, met het gemiddelde of de som van de antwoorden als score.

        **Wat het niet zegt.** Izak Benbasat en Henri Barki (2007) waarschuwden dat alle aandacht voor TAM een schijn van vooruitgang in kennis had gewekt, terwijl er weinig onderzoek ging naar wat een systeem nu eigenlijk nuttig maakt. TAM zegt dat nut telt, niet wat een systeem nuttig maakt voor deze mensen. En een vragenlijst meet wat mensen zeggen: Davis noemde deze grens zelf ook, want het gebruik in het onderzoek bij IBM was wat mensen zelf opgaven. Voor AI-systemen voegt later onderzoek vertrouwen en risico toe, zoals Zheng en collega's deden.

        De afbeelding laat beide modellen zien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In het technology acceptance model is de pijl van nut naar gebruik dik en de pijl van gebruiksgemak dun: in het onderzoek bij IBM werkte gebruiksgemak vooral via nut. In UTAUT slaan faciliterende omstandigheden de intentie over en wijzen direct naar gebruik.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **technology acceptance model** | tek-NOL-uh-jee ak-SEP-tunss MOD-ul | een model dat verklaart of mensen een technologie gaan gebruiken uit twee overtuigingen: hoe nuttig mensen de technologie vinden en hoe makkelijk in het gebruik | `fit(X, y, lr, steps)` |
        | **UTAUT** | uu-tee-aa-uu-tee | een model dat het technology acceptance model combineert met zeven andere modellen; het voorspelt of mensen een technologie gebruiken uit de verwachte opbrengst, de verwachte moeite, wat belangrijke anderen vinden en de beschikbare hulp | — |
        | **Likert-schaal** | LIK-ert-schaal | een reeks stellingen met dezelfde stappen voor elk antwoord, bijvoorbeeld van 1, helemaal oneens, tot 7, helemaal eens, met het gemiddelde of de som van de antwoorden als score | `scores(answers)` |
        """),
        L.watch_out("De acht mensen in de afbeeldingen, met de antwoorden en de intenties, zijn verzonnen door de course. Een weight uit een vragenlijst laat zien wat samengaat met wat bij de mensen met een antwoord; een weight bewijst niet dat een betere score meer gebruik veroorzaakt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om uit te zoeken of mensen een systeem gaan gebruiken, en wat mensen tegenhoudt:

    1. Schrijf een paar stellingen voor elke overtuiging om te meten, zoals hoe nuttig het systeem is en hoe makkelijk in het gebruik, allemaal met dezelfde stappen, zoals 1 tot 7.
    2. Vraag het de mensen voor wie het systeem bedoeld is, en geef elke persoon een score per overtuiging: het gemiddelde van de antwoorden op de stellingen over deze overtuiging.
    3. Vraag ook met stellingen hoe graag elke persoon het systeem wil gebruiken, en meet later, als het kan, hoeveel de persoon het systeem echt gebruikt.
    4. Train een lineaire regressie van de scores naar de intentie, en vergelijk de weights: alle scores staan op dezelfde stappen.
    5. Werk eerst aan de overtuiging met de grootste weight, vaak het nut, en onthoud dat een vragenlijst meet wat mensen zeggen, niet wat mensen doen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De weights uit het onderzoek bij IBM zijn 0,57 voor nut en 0,07 voor gebruiksgemak. Daarmee kun je twee systemen vergelijken voor dezelfde persoon. Het eerste systeem is nuttig maar moeilijk in het gebruik: een score van 6 voor nut en 3 voor gebruiksgemak. Het tweede is makkelijk in het gebruik maar weinig nuttig: 3 en 6. `X @ w` geeft een voorspelling voor elke rij van `X`. De `b` blijft weg: `b` telt bij beide rijen hetzelfde getal op en valt weg in het verschil. Voer de cel uit.
    """)
    return


@app.cell
def example_systems():
    import numpy as np

    w = np.array([0.57, 0.07])
    X = np.array([[6, 3], [3, 6]])
    print(X @ w)
    print(round(X[0] @ w - X[1] @ w, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het nuttige maar moeilijke systeem krijgt een voorspelling van 1,5 stap hoger, hoewel de twee systemen dezelfde twee scores hebben, alleen omgewisseld. Een stap meer nut telt ongeveer acht keer zo zwaar als een stap meer gebruiksgemak: 0,57 tegen 0,07. In Oefening 1 scoor je een vragenlijst, met één score per persoon. In Oefening 2 vind je de weights zelf, uit de scores van acht verzonnen mensen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_scores():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén score per persoon

        `scores(answers)` geeft de score van elke persoon op een Likert-schaal: het gemiddelde van de antwoorden van de persoon. `answers` heeft een rij voor elke persoon en een kolom voor elke stelling, met antwoorden van 1 tot 7. Na `import numpy as np` maakt `np.array` er de array `a` van. Vervang de `...`.

        De check roept `scores([[7, 6, 6, 5], [2, 3, 1, 2]])` aan, wat `[6.0, 2.0]` moet geven. Daarna `scores([[4, 4, 5, 5], [7, 7, 7, 7], [1, 2, 2, 1]])`, wat `[4.5, 7.0, 1.5]` moet geven, en `scores([[3, 5, 4, 6]])`, wat `[4.5]` moet geven. Daarna vragenlijsten met meer stellingen.
        """),
        L.task("Geef het gemiddelde van de antwoorden in elke rij."),
    ])
    return


@app.cell(hide_code=True)
def exercise_scores():
    box_scores = L.code_box("scores", lines=7)
    box_scores
    return (box_scores,)


@app.cell(hide_code=True)
def check_scores(box_scores):
    result_scores = L.check("scores", box_scores.value)
    result_scores
    return (result_scores,)


@app.cell(hide_code=True)
def hints_scores():
    L.hints(
        "scores",
        [
            "`a` heeft een rij voor elke persoon. `a.mean()` neemt het gemiddelde van alle getallen tegelijk. Met `axis` werkt `mean` in één richting: `axis=0` gaat langs elke kolom omlaag en geeft een gemiddelde per stelling. Welke `axis` geeft één getal per rij?",
            "Controleer met de hand met `scores([[1, 3], [5, 7], [2, 2]])`: de eerste persoon antwoordde 1 en 3, gemiddeld 2; de tweede 5 en 7, gemiddeld 6; de derde 2 en 2. De check verwacht hier `[2.0, 6.0, 2.0]`.",
            "`    return ___`",
        ],
        why="`a.mean(axis=1)` neemt het gemiddelde langs elke rij, en zo krijgt elke persoon één getal, op dezelfde stappen als de antwoorden. `a.mean(axis=0)` geeft een gemiddelde per stelling, en dat helpt om een stelling met een andere lezing bij veel mensen te vinden, maar het is geen score per persoon. `a.sum(axis=1) / 4` werkt alleen bij precies vier stellingen; delen door het aantal kolommen, `a.shape[1]`, werkt bij elk aantal.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fit():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke overtuiging weegt het zwaarst?

        `fit(X, y, lr, steps)` vindt met gradient descent de weights waarmee de scores voorspellen hoe graag mensen een systeem willen gebruiken, net als in [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl). `X` heeft een rij voor elke persoon en een kolom voor elke score, zoals nut en gebruiksgemak; `y` heeft de intentie van elke persoon. Na `import numpy as np` maakt `np.array` van beide arrays. `w = np.zeros(X.shape[1])` geeft een weight van 0 voor elke kolom, en `b` begint op 0. De `for`-loop zet `steps` stappen, geteld door `step` met `range`. In elke stap moet `r` de residuen bevatten: de intenties min de voorspellingen van het model, voor iedereen tegelijk. Uit `r` komen de hellingen `grad_w` en `grad_b`, met `len(y)` en `r.mean()`, en elke stap schuift `w` en `b` een stukje bergaf, met de learning rate `lr`. Vervang de `...`.

        De check roept `fit([[2], [0], [-2]], [1, 0, -1], 0.1, 100)` aan, wat `([0.5], 0.0)` moet geven: de weights in `w`, en dan `b`. Daarna `fit([[1, 1], [-1, 0], [0, -1]], [2, -1, -1], 0.1, 500)`, wat `([1.0, 1.0], 0.0)` moet geven, en `fit([[2, 1], [-2, -1], [0, 1], [0, -1]], [2, -2, 0, 0], 0.1, 500)`, wat `([1.0, 0.0], 0.0)` moet geven: daar volgt de intentie de eerste score, en voegt de tweede score niets toe. Deze scores en intenties zijn gemeten vanaf het midden van de schaal, en zo betekent 0 niet eens en niet oneens. Daarna scores op de stappen van 1 tot 7 zelf.
        """),
        L.task("Geef de residuen: de intenties min de voorspellingen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fit():
    box_fit = L.code_box("fit", lines=16)
    box_fit
    return (box_fit,)


@app.cell(hide_code=True)
def check_fit(box_fit):
    result_fit = L.check("fit", box_fit.value)
    result_fit
    return (result_fit,)


@app.cell(hide_code=True)
def hints_fit():
    L.hints(
        "fit",
        [
            "De voorspellingen van het model voor alle mensen tegelijk zijn `X @ w + b`. Een residu is wat er van een intentie in `y` overblijft als de voorspelling eraf gaat, en `r` bevat de residuen van alle mensen. In welke volgorde gaan de twee?",
            "Controleer met de hand met één stap: `fit([[2], [0], [-2]], [1, 0, -1], 0.1, 1)`. Met `w` en `b` op 0 is elke voorspelling 0, en zo zijn de residuen de intenties zelf: 1, 0 en −1. Dan is `grad_w` gelijk aan −2 × (1 × 2 + 0 × 0 + (−1) × (−2)) / 3, en dat is −8/3, en één stap maakt `w` gelijk aan 0,1 × 8/3. De check verwacht hier `([0.2667], 0.0)`.",
            "`        r = ___`",
        ],
        why="`y - (X @ w + b)` haalt de voorspelling van het model van elke intentie af, en zo is `r` boven 0 waar het model minder voorspelt dan de intentie, en met de hellingen in de code gaat elke stap dan bergaf. `y - X @ w` laat `b` weg: bij scores gemeten vanaf het midden van de schaal is de beste `b` gelijk aan 0 en blijft `b` in elke stap 0, en dan geeft het hetzelfde, maar bij scores van 1 tot 7 moeten de weights de ontbrekende `b` goedmaken.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Waar werk je eerst aan?

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien, en de vraag aan het begin.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="Een team bouwde een AI-tool voor artsen: de tool schrijft conceptbrieven. Op een vragenlijst met zeven stappen geven de artsen de tool gemiddeld 6,1 voor gebruiksgemak en 2,8 voor nut, en weinig artsen gebruiken de tool. Waar moet het team eerst aan werken?",
        options={
            "easier": "De tool nog makkelijker maken, met minder klikken",
            "boss": "Een bericht van het hoofd van de afdeling dat iedereen de tool moet gebruiken",
            "right": "Wat de tool doet voor het werk van de artsen, zodat de tool tijd bespaart",
            "help": "Een helpdesk en een cursus, want met hulp in de buurt blijven artsen een tool gebruiken, ook een tool met een moeilijk gebruik",
        },
        correct="right",
        why={
            "right": "Goed: bij IBM en in de afbeelding van Oefening 2 droeg het nut de weight, en voegde gebruiksgemak weinig toe zodra het nut in het model zat. Een gemiddelde van 2,8 voor nut is waar deze tool tekortschiet. Wat zou de tool tijd laten besparen voor de artsen?",
            "easier": "Met een gemiddelde van 6,1 is de tool al makkelijk in het gebruik. In de afbeelding van Oefening 2: welke weight kreeg gebruiksgemak zodra het nut ook in het model zat?",
            "boss": "Een opdracht kan mensen een tool laten openen, maar maakt de tool niet nuttiger, en de score van 2,8 voor nut verandert niet. Welke van de twee scores schiet hier tekort?",
            "help": "In UTAUT werkt hulp in de buurt op gebruik. Alleen is de tool al makkelijk in het gebruik, met een gemiddelde van 6,1, en hulp bij het gebruik maakt de tool niet nuttiger. Welke van de twee scores schiet tekort?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl) gebruikten mensen een systeem al, en ging het om de vraag wanneer je het systeem volgt. Acceptatie komt eerder: of mensen een systeem überhaupt gaan gebruiken. Het technology acceptance model en UTAUT zeggen dat de verwachte opbrengst het zwaarst weegt. Je mat overtuigingen zoals deze onderzoeken doen, met een Likert-schaal, en vond de weights met de gradient descent van [Lineaire regressie met veel features](/course/open/ml-linear-regression-numpy?lang=nl). Een vragenlijst laat zien wat mensen van een systeem verwachten. In *Wat gebruikers denken dat het systeem doet: mentale modellen* kijk je naar wat mensen denken over hoe een systeem werkt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_fit, result_scores):
    L.wrap_up(result_scores, result_fit, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
