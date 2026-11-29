# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hist-cybernetics. Route: course/route/lessen/mens.yaml. Checks, the heaters and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-cybernetics", "nl")
    C = L.checks   # de kachels met de temperaturen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl) en [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rule():
    quick_rule = L.choice(
        "quick-rule",
        question="Een winkel zegt: ‘Als je met je pas betaalt, typ je je pincode.’ In hoeveel van de vier rijen van de waarheidstabel is deze regel onwaar?",
        options={
            "none": "In geen enkele",
            "right": "In één: pas en geen pincode",
            "two": "In twee: in elke rij zonder pincode",
            "three": "In drie: in elke rij waarin iets onwaar is, zodat de regel meestal onwaar is",
        },
        correct="right",
        why={
            "right": "Alleen met de pas betalen zonder pincode breekt de regel. Deze les gaat over machines die een verschil zien tussen wat zou moeten en wat er is, en dat verschil bijsturen.",
            "none": "Iemand breekt de regel wel: wie betaalt met de pas en typt niets? Zie [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl).",
            "two": "Contant betalen zonder pincode breekt niets: de regel zegt niets over contant. Welke rij blijft er over? Zie [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl).",
            "three": "‘Als p, dan q’ is alleen gebroken als p waar is en q onwaar. Hoeveel rijen zijn dat? Zie [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl).",
        },
    )
    quick_rule
    return (quick_rule,)


@app.cell(hide_code=True)
def quick_check_while():
    quick_while = L.choice(
        "quick-while",
        question="Wat laat dit programma zien?\n\n```python\nn = 1\nwhile n < 20:\n    n = n * 3\nprint(n)\n```",
        options={
            "nine": "`9`, de laatste waarde onder 20",
            "right": "`27`, de eerste waarde die niet onder 20 ligt",
            "all": "`3`, `9` en `27`, elk op een regel",
            "never": "Niets: de loop gaat eindeloos door, omdat `n` blijft groeien",
        },
        correct="right",
        why={
            "right": "`n` wordt 3, 9 en 27; bij 27 is de voorwaarde `n < 20` `False`, dus stopt de loop, en `print` laat 27 zien. In deze les stuurt zo'n loop een kachel tot de kamer warm genoeg is.",
            "nine": "Bij 9 is de voorwaarde `n < 20` nog `True`, dus gaat de loop nog een ronde. Wat is `n` na deze ronde? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "all": "`print(n)` staat niet ingesprongen, dus draait de regel één keer, na de loop. Wat is `n` dan? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
            "never": "De loop kijkt voor elke ronde naar `n < 20`, en `n` groeit voorbij 20. Wanneer wordt de voorwaarde `False`? Zie [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl).",
        },
    )
    quick_while
    return (quick_while,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een thermostaat houdt een kamer warm zonder iets van kamers te weten: het apparaat meet de temperatuur, vergelijkt de meting met de ingestelde temperatuur, en zet de kachel aan of uit. Zo stuur je ook een fiets, en zo houdt je lichaam zich op 37 graden. In de jaren veertig zagen wetenschappers dit ene idee in machines, dieren en mensen, en noemden de studie ervan cybernetica. Het idee kwam vlak voordat er AI was, en kwam tientallen jaren later terug in AI: een neural network dat leert door te meten hoe ver het antwoord van het goede antwoord af ligt, en een agent die leert van wat de wereld terugstuurt. In deze les volg je deze lijn van de stoommachine tot de eerste robots, en simuleer je een kachel die zichzelf bijstuurt.

    **Een voorbeeld uit het dagelijks leven.** Onder de douche draai je aan de kraan, wacht je even, en voel je dat het water te koud is. Je draait de kraan een flink stuk verder: te heet. Je draait flink terug: weer te koud. Wat moet je doen om niet steeds tussen te heet en te koud heen en weer te gaan?
    """)
    return


@app.cell(hide_code=True)
def predict_swing():
    guess_swing = L.guess(
        "swing",
        question="Een kachel meet de kamer bij elke stap en voegt 1,5 keer het gat tot het doel toe: een kamer van 15 graden met een doel van 20 wordt 1,5 × 5 = 7,5 graden warmer. Wat gebeurt er met de temperatuur?",
        options={
            "stop": "De temperatuur bereikt 20 in één stap, en blijft daar",
            "slow": "Elke stap stijgt de temperatuur een beetje, en komt nooit boven 20",
            "right": "De temperatuur schiet voorbij 20, zakt eronder, en zwaait elke keer dichterbij",
            "grows": "De temperatuur zwaait voorbij 20 en terug, elke keer verder, tot de kamer veel te heet en veel te koud wordt",
        },
        reveal="**De temperatuur schiet voorbij 20, en zwaait elke keer dichterbij.** Van 15 naar 22,5, dan 18,75, 20,625 en 19,6875: elke keer half zo ver van 20, aan de andere kant. Met een correctie van meer dan twee keer het gat zou elke zwaai groter worden dan de vorige. Precies dat beschreven drie wetenschappers in 1943, met als vergelijking een hand die steeds verder heen en weer gaat terwijl iemand een glas water naar de mond brengt.",
    )
    guess_swing
    return (guess_swing,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Sturen door te meten.** Een machine kan een vaste lijst stappen volgen, of kan kijken wat er gebeurt en zichzelf bijsturen. Voor het tweede is **feedback** nodig, in het Nederlands ook terugkoppeling: informatie over het resultaat van wat een systeem deed, teruggestuurd naar het systeem, zodat het systeem kan bijsturen. Een thermostaat meet de temperatuur, vergelijkt de meting met het doel, en zet de kachel aan als de kamer te koud is. In de negentiende eeuw hadden stoommachines een centrifugaalregulateur: twee zware ballen die met de machine meedraaien, naar buiten vliegen als de machine te snel loopt, en de stoomklep een beetje dichtdraaien. In 1868 publiceerde de Schotse natuurkundige James Clerk Maxwell een studie over zulke regulateurs, met de wiskunde van wanneer een regulateur tot rust komt en wanneer de ballen blijven zwaaien.

        **Negatieve feedback.** De regulateur en de thermostaat werken tegen het gat in: te snel betekent minder stoom, te koud betekent meer warmte. Dat is **negatieve feedback**: elke correctie maakt het gat tot het doel kleiner. Voegt een kachel bij elke stap een deel van het gat toe, dan sluit de kachel elke keer hetzelfde deel; dat deel is de **gain** van de kachel, de versterking. Met een gain van 0,5 en een gat van 5 graden wordt het gat eerst 2,5, daarna 1,25 en daarna 0,625. Het tegenovergestelde is **positieve feedback**: wat terugkomt maakt de verandering groter, zoals bij een sneeuwbal die een helling afrolt, sneeuw oppikt en groter wordt, zodat de bal nog meer sneeuw oppikt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Te sterk bijsturen.** In de Tweede Wereldoorlog werkte de Amerikaanse wiskundige Norbert Wiener met de ingenieur Julian Bigelow aan het richten van kanonnen op vliegtuigen: het kanon moet het richten bijsturen met wat het meet. Met de arts Arturo Rosenblueth publiceerden de twee in 1943 *Behavior, Purpose and Teleology*. Het stuk zegt dat al het doelgerichte gedrag negatieve feedback nodig heeft. Het beschrijft ook wat er gebeurt bij een te sterke correctie: het systeem schiet voorbij het doel, stuurt te ver terug, en de zwaaien groeien tot het doel gemist wordt. De drie vergeleken dat met patiënten met schade aan de kleine hersenen, het deel van de hersenen dat helpt bij het sturen van bewegingen: als zo'n patiënt een glas water naar de mond brengt, zwaait de hand steeds verder heen en weer, en gaat het water over de rand. De **overshoot** is hoe ver een systeem hoogstens voorbij het doel schiet.

        **Een wetenschap van het sturen.** In 1948 publiceerde Wiener het boek *Cybernetics: Or Control and Communication in the Animal and the Machine*. De naam komt van het Griekse *kybernetes*, de stuurman van een schip; in 1834 had de Franse natuurkundige André-Marie Ampère het woord al gebruikt voor de wetenschap van het besturen van een land. **Cybernetica** is de studie van besturing en communicatie in levende wezens en machines door feedback. Van 1946 tot 1953 brachten de Macy-conferenties, een reeks bijeenkomsten, wiskundigen, ingenieurs, biologen en psychologen bij elkaar rond dit idee.

        **Machines die zich gedragen.** In 1948 en 1949 bouwde de neurowetenschapper William Grey Walter in Bristol twee robotschildpadden, Elmer en Elsie. Elke schildpad had twee radiobuizen als brein, door Walter vergeleken met twee neuronen, een lichtcel die ronddraaide om rond te kijken, en een aanraaksensor in het schild. Een schildpad reed naar een lamp toe, maar ging achteruit bij een te felle lamp; bij een botsing reed de schildpad achteruit en draaide; en als de batterij bijna leeg was, vond de schildpad de weg terug naar het hok om op te laden. Niemand had een plan voor de route geschreven: de route ontstond uit feedback met de wereld eromheen.

        **En toen AI.** In 1955 zocht de jonge wiskundige John McCarthy een naam voor een bijeenkomst in de zomer, en koos *artificial intelligence*. Veel later vertelde McCarthy in een interview over het mijden van Wiener: McCarthy dacht dat Wiener de nieuwe ideeën niet zou waarderen. AI ging eerst een andere kant op, met regels en symbolen. Toch bleven de ideeën van de cybernetica: in de regeltechniek, van thermostaten tot automatische piloten, in neural networks die leren door te meten hoe ver het antwoord van het goede antwoord af ligt en dan een beetje bij te sturen, en in reinforcement learning, waarin een agent leert van wat er uit de wereld terugkomt.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **feedback** | FIED-bek | informatie over het resultaat van wat een systeem deed, teruggestuurd zodat het systeem kan bijsturen | |
        | **negatieve feedback** | | feedback die tegen het gat tot het doel in werkt, zodat elke correctie het gat kleiner maakt | |
        | **positieve feedback** | | feedback die met de verandering mee werkt, zodat de verandering groter wordt | |
        | **gain** | geen | hoe sterk een systeem bijstuurt: het deel van het gat dat het systeem in één stap sluit | `gain` |
        | **overshoot** | OO-ver-sjoet | hoe ver een systeem hoogstens voorbij het doel schiet | |
        | **cybernetica** | sie-ber-NEE-tie-ka | de studie van besturing en communicatie in levende wezens en machines door feedback | |
        """),
        L.watch_out("In gewone taal is positieve feedback een compliment en negatieve feedback kritiek. In de cybernetica zeggen de woorden welke kant de correctie op werkt: negatieve feedback brengt een systeem tot rust, positieve feedback laat het systeem op hol slaan."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Feedback simuleren in Python:

    1. Bewaar de stand van het systeem in een naam, zoals `now` voor de temperatuur.
    2. Meet het gat tussen het doel en de stand.
    3. Stuur bij: verander de stand met een hoeveelheid die afhangt van het gat.
    4. Herhaal met `while` tot de stand dicht genoeg bij het doel is, met een grens aan het aantal rondes, voor het geval het doel nooit bereikt wordt.
    5. Tel of bewaar de rondes, en kijk hoe het systeem zich gedraagt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel simuleert een ouderwetse thermostaat die de kachel alleen aan of uit kan zetten. De kamer begint op 15 graden, het doel is 20. In elke minuut voegt de kachel 1,5 graad toe als de kamer onder het doel zit; anders staat de kachel uit, en koelt de kamer 1 graad af. De `while`-loop draait tien minuten, en laat de minuut en de temperatuur zien. Voer de cel uit.
    """)
    return


@app.cell
def example_heater():
    now = 15
    goal = 20
    minute = 0
    while minute < 10:
        if now < goal:
            now = now + 1.5
        else:
            now = now - 1
        minute = minute + 1
        print(minute, now)
    return goal, minute, now


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De kachel blijft aan tot de kamer na vier minuten op 21 graden staat; dan koelt de kamer af naar 20 en 19, gaat de kachel weer aan, en vanaf dan blijft de temperatuur tussen 19 en 21 heen en weer gaan. Zo klikt een ouderwetse thermostaat de hele dag aan en uit. Ook dit is negatieve feedback, met een correctie van steeds dezelfde grootte, hoe groot het gat ook is. In Oefening 1 hangt de correctie af van het gat.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_steps():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een kachel die zichzelf bijstuurt

        `steps_to_goal(now, goal, gain)` simuleert een kachel met negatieve feedback. Bij elke ronde van de `while`-loop telt de functie `gain` keer het gat `goal - now` op bij de temperatuur `now`, en telt de ronde mee in `steps`. De loop stopt als de kamer hoogstens 0,5 graad onder het doel zit, of na 100 stappen, voor het geval de kamer er nooit komt. Vervang de `...` door de correctie.

        De check roept `steps_to_goal(15, 20, 0.5)` aan: van 15 naar 20 graden, met elke stap de helft van het gat dicht. Daarna nog vier kachels, waaronder één met een `gain` van 0: zo'n kachel verwarmt nooit.
        """),
        L.task("Tel de correctie op bij `now`: `gain` keer het gat tot het doel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_steps():
    box_steps = L.code_box("steps", lines=7)
    box_steps
    return (box_steps,)


@app.cell(hide_code=True)
def check_steps(box_steps):
    result_steps = L.check("steps", box_steps.value)
    result_steps
    return (result_steps,)


@app.cell(hide_code=True)
def hints_steps():
    L.hints(
        "steps",
        [
            "De correctie is `gain` keer het gat, en het gat is hoe ver `now` onder `goal` zit: het ene getal min het andere. De nieuwe `now` is de oude `now` plus de correctie.",
            "Met een `gain` van 0,5 en de kamer op 15 graden is het gat 5 graden, en voegt de kachel 2,5 graad toe. Python vermenigvuldigt voordat het aftrekt, dus zet het gat tussen haakjes.",
            "`        now = now + gain * ___`",
        ],
        why="`now = now + gain * (goal - now)` telt het deel `gain` van het gat op. Het gat krimpt dan bij elke stap met hetzelfde deel: 5 graden, dan 2,5, 1,25, 0,625 en 0,3125, dus vier stappen met een `gain` van 0,5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_over():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoe ver voorbij het doel

        `overshoot(temps, goal)` krijgt een lijst temperaturen `temps` en het doel `goal`, en geeft de overshoot terug: hoe ver de temperatuur hoogstens voorbij het doel komt. `most` begint op 0, de overshoot van een kachel die nooit voorbij het doel komt. De `for`-loop loopt langs elke temperatuur `t`. Komt `t` verder voorbij het doel dan de overshoot tot nu toe, dan wordt `most` gelijk aan `t - goal`. Vervang de `...` door deze test.

        De check roept `overshoot(C.RINGING, 20)` aan: tien temperaturen van een kachel met een `gain` van 1,5 vanaf 15 graden, beginnend met `[15, 22.5, 18.75, 20.625]`. Daarna `C.CALM`, met een `gain` van 0,5, `C.SPILLING`, met een `gain` van 2,2, en een paar korte lijsten van de check zelf.
        """),
        L.task("Test of temperatuur `t` verder voorbij het doel komt dan `most`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_over():
    box_over = L.code_box("over", lines=7)
    box_over
    return (box_over,)


@app.cell(hide_code=True)
def check_over(box_over):
    result_over = L.check("over", box_over.value)
    result_over
    return (result_over,)


@app.cell(hide_code=True)
def hints_over():
    L.hints(
        "over",
        [
            "`t` zit `t - goal` graden boven het doel. De test vraagt of deze afstand groter is dan de overshoot tot nu toe.",
            "De overshoot tot nu toe staat in `most`, en de vergelijking voor groter dan is `>`. Bij `C.RINGING` zit de tweede temperatuur 2,5 graad boven het doel (22,5 graden), en dat is meer dan 0.",
            "`        if t - goal ___:`",
        ],
        why="`if t - goal > most:` is waar als temperatuur `t` verder voorbij het doel komt dan alle eerdere temperaturen. `most` wordt dan gelijk aan deze afstand, dus staat na de loop de grootste afstand in `most`, en 0 als geen enkele temperatuur voorbij het doel kwam.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_squeal():
    mo.md(r"""
    ### Oefening 3. Een microfoon die rondzingt

    Feedback zonder doel.
    """)
    return


@app.cell(hide_code=True)
def choice_squeal_cell():
    choice_squeal = L.choice(
        "squeal",
        question="Een microfoon staat vlak bij de luidspreker waar het eigen geluid uit komt. Een zacht geluid uit de luidspreker gaat de microfoon in en komt weer uit de luidspreker, elke ronde harder, tot het gaat piepen: rondzingen. Wat is dit?",
        options={
            "negative": "Negatieve feedback: wat terugkomt maakt het geluid zachter",
            "right": "Positieve feedback: wat terugkomt maakt de verandering groter",
            "none": "Geen feedback, omdat niets hier een doel heeft",
            "slow": "Een kachel met een kleine gain, omdat het een paar rondes duurt voordat het piepen hard genoeg is om te horen",
        },
        correct="right",
        why={
            "right": "Elke ronde telt het geluid dat terugkomt op bij het geluid, dus groeit de verandering: positieve feedback. Zet de microfoon verder weg of het volume lager, dan wordt elke ronde zwakker, en stopt het piepen.",
            "negative": "Negatieve feedback maakt het gat elke ronde kleiner, zoals een thermostaat. Wordt het piepen zachter of harder?",
            "none": "Niets hier heeft een doel, toch komt het geluid terug in de microfoon. Maakt wat terugkomt het geluid groter of kleiner?",
            "slow": "Een kachel met een kleine gain sluit het gat langzaam, toch krimpt het gat. Krimpt het piepen?",
        },
    )
    choice_squeal
    return (choice_squeal,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Denkende machines voordat er computers waren: van syllogisme tot beslissingsprobleem](/course/open/hist-before-computers?lang=nl) volgden machines regels, stap voor stap. De cybernetica voegde een tweede idee toe: meet het resultaat, vergelijk het met het doel, en stuur bij. Je `while`-loops uit [Herhalen tot er iets gebeurt: while](/course/open/py-while?lang=nl) deden in deze les precies dat: een kachel die het doel bereikt, en kachels die voorbij het doel schieten als de correctie te sterk is. In de volgende les, *De gouden jaren: LISP, microwerelden en SHRDLU*, volg je de weg die AI na 1956 eerst insloeg: programma's die redeneren met symbolen en regels.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_squeal, result_over, result_steps):
    L.wrap_up(result_steps, result_over, choice_squeal)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
