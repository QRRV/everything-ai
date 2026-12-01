# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-mental-models. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-mental-models", "nl")
    C = L.checks   # error_rate en earnings, de verzonnen objecten, gebruikers en het spel, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_score():
    quick_score = L.choice(
        "quick-score",
        question="Iemand beoordeelt vier stellingen over hoe nuttig een systeem is, op zeven stappen, met 6, 5, 7 en 6. Wat is de score van deze persoon voor nut, op dezelfde stappen als de antwoorden?",
        options={
            "high": "7, want het hoogste antwoord laat zien hoe nuttig deze persoon het systeem in het beste geval vindt",
            "right": "6, het gemiddelde van de vier antwoorden",
            "low": "5, het laagste antwoord",
            "middle": "4, het midden van de zeven stappen",
        },
        correct="right",
        why={
            "right": "Goed: het gemiddelde van 6, 5, 7 en 6 is 24 / 4 = 6, op dezelfde stappen als de antwoorden. Zo weegt één stelling minder zwaar als iemand de stelling anders leest. In deze les gaat het niet om wat een systeem volgens mensen oplevert, maar om wat het systeem volgens mensen doet.",
            "high": "Het hoogste antwoord leunt op één stelling; een schaalscore gebruikt alle vier, zodat één anders gelezen stelling minder zwaar weegt. Wat geven de vier samen? Zie [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl).",
            "low": "Het laagste antwoord leunt op één stelling. Wat krijg je als je alle vier samen neemt, op dezelfde stappen? Zie [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl).",
            "middle": "4 is het midden van de stappen, wat deze persoon ook antwoordde. Wat geven de antwoorden van deze persoon samen? Zie [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl).",
        },
    )
    quick_score
    return (quick_score,)


@app.cell(hide_code=True)
def quick_check_conditions():
    quick_conditions = L.choice(
        "quick-conditions",
        question="In UTAUT werken de verwachte opbrengst, de verwachte inspanning en wat belangrijke anderen vinden op de intentie om een systeem te gebruiken. Waar werken faciliterende omstandigheden, zoals een helpdesk, op?",
        options={
            "right": "Op het gebruik zelf, niet op de intentie",
            "useful": "Op hoe nuttig mensen het systeem vinden",
            "intention": "Op de intentie om het te gebruiken",
            "easy": "Op hoe makkelijk het systeem te gebruiken is, want met hulp in de buurt kost elke handeling minder moeite",
        },
        correct="right",
        why={
            "right": "Goed: met hulp in de buurt willen mensen een systeem niet liever gebruiken, maar wel makkelijker blijven gebruiken. Een helpdesk legt uit hoe een systeem werkt; in deze les kijk je naar wat mensen daarover denken als er niemand is om het aan te vragen.",
            "useful": "Een helpdesk verandert niet wat een systeem voor het werk doet. Waar wijzen faciliterende omstandigheden naartoe in de afbeelding van UTAUT? Zie [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl).",
            "intention": "De opbrengst, de inspanning en wat anderen vinden werken op de intentie; faciliterende omstandigheden slaan de intentie over. Waar wijzen faciliterende omstandigheden wel naartoe? Zie [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl).",
            "easy": "Gebruiksgemak is de verwachte inspanning, een van de drie dingen met een pijl naar de intentie. Waar wijzen faciliterende omstandigheden naartoe? Zie [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl).",
        },
    )
    quick_conditions
    return (quick_conditions,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Doet een systeem iets onverwachts, dan zoekt een gebruiker de verklaring in een eigen beeld van hoe het systeem werkt. Motahhare Eslami en collega's (2015) spraken met 40 gebruikers van Facebook over de News Feed. Een algoritme kiest daar welk deel van de berichten van vrienden je te zien krijgt. Meer dan de helft, 62,5%, wist niet eens dat er zo'n algoritme bestond. Als berichten van vrienden ontbraken, dachten deelnemers vaak dat de vrienden zelf hadden gekozen om de berichten weg te laten, niet dat een algoritme had gekozen. Een fout beeld van het systeem leidde tot foute conclusies over mensen. Todd Kulesza en collega's (2012) lieten 62 mensen vijf dagen lang een systeem gebruiken dat muziek aanbeveelt, en gaven de helft van de deelnemers een tutorial over hoe het systeem nummers kiest. Bij de deelnemers met het meest verbeterde mentale model deed het systeem significant vaker wat de deelnemers wilden. In [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl) mat je wat een systeem volgens mensen voor het werk doet. Hier gaat het om hoe het systeem volgens mensen werkt, en wat dat beeld doet met de manier waarop mensen het systeem gebruiken.

    **Een voorbeeld uit het dagelijks leven.** Je komt thuis in een koud huis en zet de thermostaat hoog, op 28 graden, zodat het huis sneller warm wordt. Een thermostaat met alleen aan en uit schakelt de verwarming aan en uit, en de verwarming werkt op elke stand even hard: het huis wordt niet sneller warm, de verwarming blijft alleen langer aan. Willett Kempton (1986) noemde het idee erachter de kraantheorie: de thermostaat als een kraan, waarbij een hogere stand meer warmte doorlaat. In een onderzoek in Wales zei 62% van de bewoners van 38 huizen dat een koud huis sneller opwarmt met de thermostaat helemaal open, en Kempton schatte dat 25 tot 50% van de mensen in de Verenigde Staten minstens een deel van de kraantheorie gebruikt. Toch voorspelt de kraantheorie ook iets wat klopt: op een hogere stand verbruik je meer brandstof dan op een lagere. Een mentaal model kan fout zijn en toch nuttig.
    """)
    return


@app.cell(hide_code=True)
def predict_metaphor():
    guess_metaphor = L.guess(
        "metaphor",
        question="Pranav Khadpe en collega's (2020) lieten 140 mensen een reis plannen met een chatbot. Achter de chatbot typten mensen de antwoorden, zonder te weten wat de gebruiker over de chatbot te horen had gekregen. Alleen de omschrijving verschilde: de chatbot was gemodelleerd naar een getrainde, professionele reisassistent, een sluwe reisdirecteur, een peuter of een onervaren tiener. Daarna beoordeelde elke deelnemer op vijf stappen de intentie om de chatbot te gebruiken. Welke omschrijvingen kregen de hoogste intentie? Antwoord voordat je verder leest.",
        options={
            "professional": "De getrainde professional en de reisdirecteur, want mensen leunen meer op een bekwame helper",
            "same": "Allemaal ongeveer gelijk, want de chatbot deed overal hetzelfde",
            "right": "De peuter en de tiener, de omschrijvingen die weinig beloven",
            "warm": "De getrainde professional en de peuter, de twee warme omschrijvingen",
        },
        reveal="**De peuter en de tiener.** Met een omschrijving van weinig bekwaamheid was de intentie om de chatbot te gebruiken 4,25 op vijf stappen, met een omschrijving van veel bekwaamheid 3,42. De chatbot deed in beide gevallen hetzelfde. Het onderzoek wijst naar wat mensen vooraf verwachtten: van een getrainde professional valt een reis boeken zoals elke helper tegen, en van een peuter valt hetzelfde mee. Bekwaamheid uitstralen kan volgens de auteurs nieuwe gebruikers trekken, maar zulke gebruikers haken misschien af, tenzij de chatbot snel overstapt op een metafoor met minder bekwaamheid. Een derde onderzoek liet mensen alleen de omschrijving zien, en daar trokken de bekwame omschrijvingen juist het meest.",
    )
    guess_metaphor
    return (guess_metaphor,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een model in je hoofd.** Donald Norman (1983) keek hoe mensen met rekenmachines en andere apparaten werkten, en schreef dat mensen interne, mentale modellen vormen van zichzelf en van de dingen waarmee mensen omgaan. Zulke modellen hoeven technisch niet te kloppen, en doen dat meestal ook niet, maar moeten wel werken. Mentale modellen zijn onvolledig, en vergelijkbare apparaten raken door elkaar: één gebruiker van een rekenmachine drukte voor elke nieuwe som altijd een paar keer op de wisknop. Norman (2013) noemt mentale modellen de conceptuele modellen in het hoofd van mensen: hoe mensen denken dat dingen werken. Dat is een **mentaal model**: de uitleg die iemand in het hoofd heeft van hoe een systeem werkt, gebouwd uit wat iemand van het systeem heeft gezien; zo'n uitleg laat iemand voorspellen wat het systeem gaat doen, en is vaak onvolledig of op sommige punten fout.

        **Twee gulfs.** Edwin Hutchins, James Hollan en Donald Norman (1985) beschreven twee gulfs tussen wat iemand wil en het systeem: de gulf of execution en de gulf of evaluation. Bij de eerste zoekt iemand uit hoe je het systeem iets laat doen; bij de tweede zoekt iemand uit wat het systeem deed, en of dat was wat diegene wilde. Volgens de auteurs overbrug je de gulf of execution door de opdrachten en mogelijkheden van het systeem te laten aansluiten bij de gedachten en doelen van de gebruiker. Bij een AI-systeem kunnen beide gulfs breed zijn: een prompt is een gok naar de woorden waarmee het systeem het werk doet, en uit een antwoord dat goed leest blijkt niet of het antwoord klopt. Dat is de **gulf of execution**: de afstand tussen wat iemand wil doen en de mogelijkheden die een systeem biedt; hoe groter de afstand, hoe moeilijker het is om uit te zoeken hoe je het systeem iets laat doen.

        **Drie modellen.** Een conceptueel model is volgens Norman (2013) een uitleg, meestal sterk vereenvoudigd, van hoe iets werkt. De ontwerper heeft er een in gedachten, en de gebruiker bouwt een mentaal model, maar ontwerper en gebruiker spreken elkaar nooit. Ontwerpers kunnen niet rechtstreeks met gebruikers praten, en daardoor rust de hele communicatie op het systeembeeld: het systeem zelf, met het scherm en de uitleg erbij. Een ontwerper kiest vaak een metafoor. De Xerox Star uit 1981 opende met een bureaublad: een vergelijking met echte kantoren, zodat het systeem makkelijk te leren was. Bestanden, mappen en icoontjes op een scherm helpen mensen nog steeds aan een beeld van documenten in een computer, terwijl er in de computer helemaal geen mappen zitten. Veel AI-assistenten gebruiken een andere metafoor: een gesprekspartner die antwoordt. Elke metafoor wekt verwachtingen: een bureaublad raakt geen document kwijt, en een gesprekspartner begrijpt wat je bedoelt. Dat is een **conceptueel model**: een vereenvoudigde uitleg van hoe een systeem werkt, gekozen door een ontwerper en zichtbaar via het systeem, vaak met een metafoor, zoals een bureaublad met mappen.

        **Een mentaal model van een AI.** Bij een AI-systeem is het nuttigste deel van een mentaal model vaak niet hoe het systeem van binnen werkt, maar waar het systeem fout zit. Gagan Bansal en collega's (2019) bouwden een spel waarin mensen objecten labelen samen met een AI met de naam Marvin; Marvin heeft bij 80% van de objecten gelijk. Een goed antwoord overnemen levert 4 cent op, een fout antwoord overnemen kost 16 cent, en het werk zelf doen levert niets op. Elk antwoord overnemen levert dan 0,8 × 4 − 0,2 × 16 = 0 cent per object op: alle winst komt uit weten wanneer je het werk zelf doet. Volgens het onderzoek vormen mensen makkelijker zo'n mentaal model als de grens tussen goed en fout simpel en vast is: als de AI fout zit bij een groep objecten die mensen herkennen, zoals holle vierkanten. Hoe meer eigenschappen er nodig waren om te beschrijven waar de AI fout zit, hoe minder de teams verdienden.

        De afbeelding laat de gulfs en de drie modellen zien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Bij de gulfs gaat één pijl van wat je wilt naar het systeem, en komt er één terug. Bij de drie modellen ontmoeten ontwerper en gebruiker elkaar nooit: wat de gebruiker van het model van de ontwerper weet, komt via het systeembeeld.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **mentaal model** | men-TAAL mo-DEL | de uitleg die iemand in het hoofd heeft van hoe een systeem werkt, gebouwd uit wat iemand van het systeem heeft gezien; zo'n uitleg laat iemand voorspellen wat het systeem gaat doen, en is vaak onvolledig of op sommige punten fout | `trust` |
        | **gulf of execution** | GULF of ek-se-KJOE-sjun | de afstand tussen wat iemand wil doen en de mogelijkheden die een systeem biedt; hoe groter de afstand, hoe moeilijker het is om uit te zoeken hoe je het systeem iets laat doen | — |
        | **conceptueel model** | kon-sep-tuu-WEL mo-DEL | een vereenvoudigde uitleg van hoe een systeem werkt, gekozen door een ontwerper en zichtbaar via het systeem, vaak met een metafoor, zoals een bureaublad met mappen | — |
        """),
        L.watch_out("De 20 objecten, de antwoorden van de AI en de vier gebruikers in de afbeeldingen zijn verzonnen door de course. In het spel zit de AI fout bij een groep die een gebruiker in één oogopslag ziet; bij een echt AI-systeem zijn de plekken waar het systeem fout zit vaak veel moeilijker te beschrijven."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo help je mensen aan een mentaal model dat werkt met een AI-systeem:

    1. Zoek uit waar het systeem fout zit, en hoe vaak, bijvoorbeeld per soort invoer.
    2. Beschrijf deze plekken in eigenschappen die een gebruiker kan zien, zoals het soort vraag of het soort afbeelding, zo eenvoudig als de fouten toelaten.
    3. Kies een conceptueel model en een omschrijving die belooft wat het systeem doet, en niet meer: een te mooie metafoor eindigt in teleurstelling.
    4. Laat het zien via het systeembeeld: op het scherm, in voorbeelden en bij het eerste gebruik, want niet iedereen leest de uitleg.
    5. Meet wat de keuzes van gebruikers opleveren of kosten, niet alleen hoe vaak gebruikers een antwoord overnemen.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    In het spel van Bansal en collega's verdient een speler die elk antwoord overneemt niets. Neem vijf objecten, waarbij de AI gelijk heeft bij de eerste vier en fout zit bij de laatste. Alle vijf overnemen levert vier keer 4 cent op en kost één keer 16 cent. `right[:4]` neemt alleen de eerste vier objecten. Voer de cel uit.
    """)
    return


@app.cell
def example_game():
    import numpy as np

    right = np.array([1, 1, 1, 1, 0])
    print(4 * right.sum() - 16 * (5 - right.sum()))
    print(4 * right[:4].sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Alle vijf overnemen geeft 0 cent: de vier goede antwoorden leveren 16 cent op, en het ene foute antwoord kost weer 16 cent. Weet een speler dat de AI bij het laatste object fout zit, dan doet de speler dat object zelf en verdient 16 cent, zonder zelf beter te zijn in de taak. In Oefening 1 zoek je uit waar een AI fout zit, per soort object. In Oefening 2 reken je uit wat vier gebruikers met vier verschillende mentale modellen verdienen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_error_rate():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Waar zit de AI fout?

        `error_rate(right, where)` geeft hoe vaak de AI fout zit bij de objecten van een groep. `right` heeft een 1 voor elk object waar de AI gelijk heeft en een 0 waar de AI fout zit; `where` heeft `True` voor elk object in de groep, zoals de holle vierkanten, en `False` voor de andere. Na `import numpy as np` maakt `np.array` er de arrays `r` en `w` van. Een array van `True` en `False` tussen vierkante haken houdt de waarden waar de array `True` is: `np.array([5, 6, 7])[np.array([True, False, True])]` geeft `array([5, 7])`. Vervang de `...`.

        De check roept `error_rate([1, 1, 0, 1], [True, True, True, True])` aan, wat `0.25` moet geven. Daarna `error_rate([1, 1, 0, 1], [True, True, False, True])`, wat `0.0` moet geven, want de AI zit alleen buiten de groep fout, en `error_rate([1, 0, 1, 1, 0], [True, True, True, True, True])`, wat `0.4` moet geven. Daarna groepen met een deel van de objecten.
        """),
        L.task("Geef het deel foute antwoorden bij de objecten van de groep."),
    ])
    return


@app.cell(hide_code=True)
def exercise_error_rate():
    box_error_rate = L.code_box("error_rate", lines=8)
    box_error_rate
    return (box_error_rate,)


@app.cell(hide_code=True)
def check_error_rate(box_error_rate):
    result_error_rate = L.check("error_rate", box_error_rate.value)
    result_error_rate
    return (result_error_rate,)


@app.cell(hide_code=True)
def hints_error_rate():
    L.hints(
        "error_rate",
        [
            "`r` heeft een 1 waar de AI gelijk heeft, en `r[w]` houdt de waarden van de objecten in de groep. De `mean` van enen en nullen is het deel enen. Welk deel wil je hebben, en hoe krijg je dat uit het deel enen?",
            "Controleer met de hand met `error_rate([0, 1, 1, 1], [True, True, True, False])`: de groep is de eerste drie objecten, met een 0, een 1 en een 1, en de AI zit bij 1 van de 3 fout. De check verwacht hier `0.3333`.",
            "`    return ___`",
        ],
        why="`1 - r[w].mean()` neemt het deel enen in de groep, hoe vaak de AI daar gelijk heeft, en haalt dat van 1 af. `(1 - r[w]).mean()` geeft hetzelfde: eerst een 1 voor elk fout antwoord, en dan het gemiddelde. `(1 - r[w]).sum() / len(r)` deelt door alle objecten in plaats van door de objecten in de groep, en geeft alleen het goede deel als de groep elk object bevat, of als de AI er geen fouten maakt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_earnings():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat een mentaal model oplevert

        `earnings(trust, right, reward, penalty)` geeft wat een gebruiker per object verdient in het spel. `trust` heeft een 1 voor elk object waar de gebruiker het antwoord van de AI overneemt, en een 0 waar de gebruiker het werk zelf doet; `right` heeft een 1 waar de AI gelijk heeft en een 0 waar de AI fout zit. Na `import numpy as np` maakt `np.array` er de arrays `t` en `r` van. `cents` moet voor elk object bevatten wat het antwoord overnemen zou opleveren: de `reward` waar de AI gelijk heeft, en min de `penalty` waar de AI fout zit. Daarna houdt `cents * t` dat alleen waar de gebruiker het antwoord overneemt, en geeft `.mean()` het gemiddelde per object, met 0 voor het werk dat de gebruiker zelf doet. Vervang de `...`.

        De check roept `earnings([1, 1, 1, 1, 1], [1, 1, 1, 1, 0], 4, 16)` aan, wat `0.0` moet geven: de speler van het uitgewerkte voorbeeld. Daarna `earnings([1, 1, 1, 1, 0], [1, 1, 1, 1, 0], 4, 16)`, wat `3.2` moet geven, en `earnings([1, 0, 1, 1], [0, 0, 1, 1], 4, 16)`, wat `-2.0` moet geven. Daarna andere beloningen en straffen.
        """),
        L.task("Geef wat elk object zou opleveren als de gebruiker het antwoord overneemt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_earnings():
    box_earnings = L.code_box("earnings", lines=9)
    box_earnings
    return (box_earnings,)


@app.cell(hide_code=True)
def check_earnings(box_earnings):
    result_earnings = L.check("earnings", box_earnings.value)
    result_earnings
    return (result_earnings,)


@app.cell(hide_code=True)
def hints_earnings():
    L.hints(
        "earnings",
        [
            "`r` is 1 waar de AI gelijk heeft en 0 waar de AI fout zit, en `1 - r` is 1 waar de AI fout zit. `reward * r` geeft de `reward` voor elk goed antwoord en 0 voor de andere. Wat geeft de `penalty` voor elk fout antwoord, en hoe komen de twee samen in `cents`?",
            "Controleer met de hand met `earnings([1, 1, 0], [1, 0, 0], 4, 16)`: de gebruiker neemt de eerste twee objecten over. Het eerste antwoord is goed en levert 4 cent op, het tweede is fout en kost 16 cent, en het derde object doet de gebruiker zelf. Dat is −12 cent over 3 objecten. De check verwacht hier `-4.0`.",
            "`    cents = ___`",
        ],
        why="`reward * r - penalty * (1 - r)` geeft de `reward` waar `r` 1 is en min de `penalty` waar `r` 0 is, en `cents * t` houdt dat alleen voor de objecten die de gebruiker overneemt. `(reward + penalty) * r - penalty` geeft hetzelfde: de `reward` bij een goed antwoord, en min de `penalty` bij een fout antwoord. `4 * r - 16 * (1 - r)` geeft in dit spel hetzelfde, maar niet met een andere beloning of straf.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een model voor een nieuw systeem

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien, en de vraag aan het begin.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="Een ziekenhuis start een chatbot voor vragen van medewerkers over de regels van het ziekenhuis. In tests heeft de chatbot bij de meeste vragen gelijk, maar zit de chatbot vaak fout bij vragen over regels die de afgelopen maand zijn veranderd. Wat helpt de medewerkers het meest om goed met de chatbot te werken?",
        options={
            "expert": "De chatbot presenteren als een expert die elke regel van het ziekenhuis kent",
            "score": "Een score op het scherm van hoe vaak de chatbot in het algemeen gelijk heeft",
            "right": "Op het scherm zeggen dat antwoorden over recente wijzigingen een controle nodig hebben",
            "wait": "Niets: medewerkers bouwen na een paar weken gebruik zelf een mentaal model op, en een melding op het scherm zit alleen in de weg",
        },
        correct="right",
        why={
            "right": "Goed: in het spel kwam de winst uit weten waar de AI fout zit, en de holle vierkanten waren makkelijk te herkennen. Recente wijzigingen zijn ook zo'n groep: aan de vraag zien medewerkers of de vraag over een recente wijziging gaat. Wat zouden de medewerkers met zulke antwoorden doen?",
            "expert": "Een belofte van deskundigheid wekt verwachtingen die de chatbot niet waarmaakt, net als bij de getrainde professional in de vraag aan het begin, en zegt niets over waar de chatbot fout zit. Wat helpt de medewerkers te weten wanneer een controle nodig is?",
            "score": "Een score voor het hele systeem is als de balk voor alle 20 objecten in Oefening 1: 0,2 fout in totaal, terwijl het bij de holle vierkanten 0,75 was. Wat vertelt de score de medewerkers niet?",
            "wait": "Mentale modellen groeien met gebruik, maar in het spel vonden mensen het moeilijk als de fouten moeilijk te beschrijven waren, en elk overgenomen fout antwoord kost meer dan een controle. Wat kan het systeembeeld de medewerkers vanaf het begin vertellen?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Gaan mensen het gebruiken? Technology acceptance](/course/open/hai-technology-acceptance?lang=nl) mat je wat een systeem volgens mensen voor het werk doet. Een mentaal model is wat mensen denken over hoe het systeem werkt, en het bepaalt wat mensen doen: wat mensen vragen, controleren en overnemen. Een ontwerper vormt dat model alleen via het systeembeeld, vaak met een metafoor, en een metafoor met te veel beloftes eindigt in teleurstelling. Bij een AI-systeem is het nuttigste mentale model een kaart van waar het systeem fout zit: in het spel verdiende een AI met 80% goede antwoorden niets zonder zo'n kaart. Net als in *Vertrouwen en reliance: wanneer je op een systeem kunt leunen* telt het om de goede antwoorden over te nemen en de foute niet. In *Niveaus van automatisering, en waarom één as niet genoeg is* kijk je hoeveel een systeem zelf hoort te doen, en hoeveel er voor de mens overblijft.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_earnings, result_error_rate):
    L.wrap_up(result_error_rate, result_earnings, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
