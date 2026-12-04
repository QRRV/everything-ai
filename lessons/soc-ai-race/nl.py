# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-race. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-race", "nl")
    C = L.checks   # best, stable en value, de spellen en bomen van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) en [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hhi():
    quick_hhi = L.choice(
        "quick-hhi",
        question="Een markt heeft drie bedrijven, met aandelen van 60%, 30% en 10%. Wat is de Herfindahl-index van deze markt?",
        options={
            "sum": "100",
            "right": "4.600",
            "top": "3.600",
            "monopoly": "10.000",
        },
        correct="right",
        why={
            "right": "Goed: 60 × 60 + 30 × 30 + 10 × 10 = 3.600 + 900 + 100 = 4.600, ver boven 1.800, en de markt is sterk geconcentreerd. Wat gebeurt er als een paar bedrijven, of een paar landen, het grootste deel van de macht hebben en tegen elkaar racen?",
            "sum": "100 is de som van de aandelen, altijd 100%. Wat krijg je als je elk aandeel eerst kwadrateert? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
            "top": "3.600 is alleen het kwadraat van het grootste aandeel. Wat voegen de andere twee bedrijven toe? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
            "monopoly": "10.000 is de index van een markt met één bedrijf, 100 × 100. Wat geven drie bedrijven met 60%, 30% en 10%? Zie [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl).",
        },
    )
    quick_hhi
    return (quick_hhi,)


@app.cell(hide_code=True)
def quick_check_minimax():
    quick_minimax = L.choice(
        "quick-minimax",
        question="X zet eerst en kiest a of b. Na a kiest O tussen een afgelopen spel met waarde +1 en een met waarde −1. Na b kiest O tussen 0 en +1. Wat is de waarde van de positie bovenaan?",
        options={
            "plus": "+1: X kiest a, met een winst erin",
            "right": "0: X kiest b, waar het beste voor O een gelijkspel is",
            "minus": "−1: O wint, wat X ook doet",
            "half": "0,5: het gemiddelde van de waarden onder de top, want O kan elk antwoord kiezen",
        },
        correct="right",
        why={
            "right": "Goed: na a neemt O −1, en na b neemt O 0; X kiest b, en de top is 0 waard. Minimax gaat ervan uit dat wat de ene speler wint, de andere speler kwijtraakt: is een race tussen twee landen ook zo?",
            "plus": "Na a is O aan zet, en O neemt de kleinste waarde, −1. Wat krijgt X na b? Zie [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).",
            "minus": "Na b is 0 de kleinste waarde voor O, een gelijkspel. Welke zet kiest X? Zie [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).",
            "half": "Minimax neemt geen gemiddelde: O neemt de kleinste waarde onder elke positie, en X de grootste. Wat is de waarde na a, en na b? Zie [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).",
        },
    )
    quick_minimax
    return (quick_minimax,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) zag je dat alleen een paar bedrijven de compute, data en talent hebben voor de grootste modellen, en in [Een spel winnen: minimax](/course/open/search-minimax?lang=nl) rekende je uit wat een positie waard is als elke speler het tegenovergestelde wil van de andere speler. Overheden spreken nu van een AI-race tussen zulke bedrijven en landen. In juli 2025 gaf het Witte Huis het eigen plan de naam *Winning the AI Race: America's AI Action Plan*, met de belofte dat winst in de AI-race een nieuwe gouden eeuw van menselijke bloei brengt. In 2017 stelde de regering van China zich het doel om van China in 2030 het belangrijkste centrum voor AI-innovatie ter wereld te maken. Wat betekent het om dit een race te noemen, en wat doet het woord met de deelnemers? In deze les bekijk je de race tussen de VS en China, het moment in januari 2025 waarop een Chinees lab snel dichterbij kwam, en twee voorstellen waarin de race tot het einde doorgaat: een Manhattanproject voor AGI, en afschrikking door sabotage. Daarna schrijf je een race als spel in code.

    **Een voorbeeld uit het dagelijks leven.** Twee winkels in één straat blijven allebei steeds later open, zodat geen klant naar de andere winkel gaat. Bij sluiten om zes uur hielden beide winkels de eigen klanten en de eigen avonden. Toch sluit geen van beide als eerste, want de andere winkel kan de klanten overnemen. Elke winkel doet wat voor zichzelf het beste is, en beide winkels eindigen slechter. In deze les schrijf je dit patroon als spel.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_nvidia = L.guess(
        "nvidia",
        question="In januari 2025 bracht het Chinese lab DeepSeek het model R1 uit. Op 27 januari daalden de aandelen van chipmaker Nvidia. Hoeveel beurswaarde raakte Nvidia op deze dag kwijt? Antwoord voordat je verder leest.",
        options={
            "small": "Ongeveer 5,9 miljard dollar",
            "mid": "Ongeveer 59 miljard dollar",
            "right": "Ongeveer 589 miljard dollar",
            "all": "Ongeveer 5.890 miljard dollar, meer dan het hele bedrijf waard was",
        },
        reveal="**Ongeveer 589 miljard dollar.** De aandelen van Nvidia sloten bijna 17% onder de openingskoers, en volgens Forbes was het de grootste daling van beurswaarde op één dag van enig bedrijf in de geschiedenis. De val kwam nadat DeepSeek meldde een sterk model voor een klein bedrag getraind te hebben. Wat dit bedrag omvat, lees je hieronder.",
    )
    guess_nvidia
    return (guess_nvidia,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een race tussen staten.** Hieronder staat de stand van december 2026. Volgens de AI Index van Stanford University leiden de VS bij de grootste modellen, en haalt China in. Het rapport van april 2025 telt voor 2024 40 opvallende AI-modellen van instellingen in de VS, tegen 15 uit China en drie uit Europa. Het verschil in kwaliteit kromp snel: eind 2023 scoorde het beste Amerikaanse model 17,5 procentpunt hoger dan het beste Chinese model op de kennistest MMLU, en 31,6 punt op de programmeertest HumanEval; eind 2024 waren de verschillen 0,3 en 3,7 punt. In 2024 was de private investering in AI 109,1 miljard dollar in de VS, bijna 12 keer de 9,3 miljard in China. Op een ander vlak gaat China voorop: volgens het rapport leidt China nog steeds in publicaties en patenten over AI. Volgens de AI Index van 2026 brachten Amerikaanse organisaties in 2025 50 opvallende modellen uit, en volgens IEEE Spectrum begint China de achterstand in te lopen. Europa loopt met drie zulke modellen in 2024 ver achter op allebei.

        Beide regeringen stelden doelen. De Staatsraad van China publiceerde in juli 2017 het *New Generation Artificial Intelligence Development Plan*: in 2030 moet de AI van China wereldwijd vooroplopen, en China het belangrijkste centrum voor AI-innovatie ter wereld zijn, met een kernindustrie van AI ter waarde van meer dan 1 biljoen yuan. In juli 2025 antwoordden de VS met een actieplan van meer dan 90 federale maatregelen in drie pijlers: innovatie, infrastructuur, en internationale diplomatie en veiligheid. Om de AI-race te winnen moeten de VS volgens David Sacks, de adviseur voor AI van het Witte Huis, vooroplopen in innovatie, infrastructuur en mondiale partnerschappen.

        **Het DeepSeek-moment.** In december 2024 beschreef het Chinese lab DeepSeek het model DeepSeek-V3. Volgens DeepSeek kostte de volledige training slechts 2.788.000 H800-GPU-uren. Tegen een huurprijs van 2 dollar per GPU-uur komt dat op 5.576.000 dollar, een klein bedrag naast wat de grootste Amerikaanse labs uitgeven. DeepSeek zegt zelf wat het bedrag weglaat: het telt alleen de officiële trainingsrun, zonder de kosten van eerder onderzoek en van experimenten met architecturen, algoritmen of data. In januari 2025 bracht DeepSeek het model R1 uit, gebouwd om stap voor stap te redeneren, en de gok hierboven liet zien wat er met de aandelen van Nvidia gebeurde. Investeerder Marc Andreessen noemde R1 op 26 januari 2025 het Sputnik-moment van AI. Sputnik was de satelliet waarmee de Sovjet-Unie in 1957 de VS voor was in de ruimte.

        **De racemetafoor.** Een race heeft een finish en één winnaar, en wat de ene loper wint, raakt de rest kwijt. In zo'n nulsomspel is elke winst van een rivaal een nadeel voor jou: het soort spel waar minimax mee werkt. Zo ver doorgetrokken leidt de metafoor tot grote projecten. In november 2024 zette de USCC, een commissie voor de economische banden en de veiligheid tussen de VS en China, en een adviesorgaan van het Amerikaanse Congres, een voorstel bovenaan het jaarrapport: het Congres moet een programma naar het voorbeeld van het Manhattanproject opzetten en betalen, gericht op een race naar AGI. Matt Chessen en Craig Martell noemen dit voorbeeld in april 2025 bij RAND een strategische fout: het Manhattanproject was geheim, geleid door het leger, en gericht op één toepassing, een atoombom. Geheime en centrale ontwikkeling van AGI legt volgens deze twee auteurs de macht bij weinigen, en het Apollo-programma, open en civiel, is een beter voorbeeld.

        Een race brengt ook iets mee wat geen loper wil. Elke kant vreest dat de andere kant er eerder is, en bezuinigt misschien op veiligheid om bij te blijven: een *race to the bottom*. Hendrycks, Schmidt en Wang schrijven in het paper hieronder dat een race om de macht via AI alle staten in gevaar brengt. En niet elke keuze in AI is een nulsomspel. Op 16 november 2024 werden Joe Biden en Xi Jinping het bij een ontmoeting in Lima over één punt eens: volgens het Witte Huis bevestigden de twee leiders dat mensen de controle moeten houden over het besluit om kernwapens in te zetten. Rivalen in een race kunnen toch een belang delen.

        **Afschrikking door sabotage.** In maart 2025 stelden Dan Hendrycks, Eric Schmidt en Alexandr Wang in het paper *Superintelligence Strategy* een ander antwoord voor. De naam is **Mutual Assured AI Malfunction**, kort MAIM: een stelsel van afschrikking naar het voorbeeld van nucleaire *mutual assured destruction* (MAD), waarin rivalen elke agressieve gooi van een staat naar eenzijdige macht via AI beantwoorden met preventieve sabotage. Onder *mutual assured destruction* moest een kernmacht met een eerste aanval rekenen op de eigen vernietiging. Onder MAIM moet een staat met een gooi naar de macht via AI erop rekenen dat rivalen het project uitschakelen, met middelen van heimelijke cyberaanvallen tot mogelijke aanvallen op datacenters. De auteurs zien MAIM als de situatie van nu, niet als een plan voor later: volgens de auteurs beschrijft MAIM nu al het strategische beeld van de AI-grootmachten. De strategie heeft nog twee delen, non-proliferatie en concurrentiekracht, en voor een stabiele MAIM stellen de auteurs duidelijke stappen van escalatie voor, AI-datacenters ver van steden, en inzicht in datacenters.

        Critici twijfelen of het werkt. Iskander Rehman, Karl Mueller en Michael Mazarr schreven in maart 2025 bij RAND dat staten waarschijnlijk niet duidelijk zien wanneer het moment gekomen is om de tegenstander te saboteren. Deze drie auteurs wijzen op een verschil met het nucleaire tijdperk: MAD moest het gebruik van wapens tegenhouden, niet de ontwikkeling. En training verspreid over veel plekken en landen heeft misschien geen enkele plek nodig waar een rivaal op kan richten. Een vage en moeilijk uit te voeren dreiging kan de race gevaarlijker maken in plaats van veiliger: volgens de drie auteurs dreigt een wankel evenwicht van AI-terreur, met de vinger aan de trekker.

        **Wat het betekent.** De racemetafoor maakt van een wedstrijd een spel met één winnaar. Speltheorie kijkt beter: de wiskunde van keuzes met invloed op elkaar. Schrijf op wat elke uitkomst voor elke kant waard is. Voor elke keuze van de rivaal heeft een kant een beste antwoord: de keuze met de hoogste waarde voor deze kant. Een paar keuzes is stabiel als elke keuze het beste antwoord is op de andere keuze, zodat geen van beide kanten iets wint door in je eentje te wisselen. In het racespel van deze les is snel het beste antwoord op beide keuzes van de rivaal: beide kanten gaan snel en krijgen elk 1, terwijl twee keer voorzichtig elk 3 zou geven, een *race to the bottom* in vier getallen. Met meer vertrouwen en minder te winnen bij een overwinning wordt twee keer voorzichtig ook stabiel. MAIM werkt van de andere kant: een sprint met sabotage erna is minder waard dan wachten, en minimax zegt te wachten.

        **Van onderzoek naar code.** De course schrijft de race als spel, met bedachte getallen. `C.RACE[mine][theirs]` is de waarde van de uitkomst voor de kant met keuze `mine`, als de rivaal `theirs` koos. `best(payoff, theirs)` geeft het beste antwoord op de keuze `theirs` van de rivaal in een spel `payoff`. `stable(payoff, a, b)` zegt of de keuzes `a` en `b` beste antwoorden op elkaar zijn. En `value(tree, us)` geeft net als minimax de waarde van een spelboom als `C.MAIM` voor de staat bovenaan.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Twee spellen als rooster. Elke rij is jouw keuze, elke kolom de keuze van de rivaal, en elk vak geeft de waarde van de uitkomst voor jou en daarna voor de rivaal. Een vet, onderstreept getal is een beste antwoord, en een omlijst vak is stabiel. In `C.RACE` is snel het beste antwoord in beide kolommen, en zo is alleen twee keer snel omlijst, met elk 1, terwijl twee keer voorzichtig elk 3 zou geven. In `C.TRUST` zijn twee keer voorzichtig en twee keer snel allebei omlijst. Daaronder de boom van `C.MAIM`: na een sprint neemt de rivaal met sabotage de kleinste waarde, −3, en zo is een sprint −3 waard, en wacht de staat, voor 0. De dikke lijnen zijn de zetten van minimax.

        **De gegevens in code.** `C.RACE` is `{"careful": {"careful": 3, "fast": 0}, "fast": {"careful": 5, "fast": 1}}`, en `C.TRUST` is `{"careful": {"careful": 5, "fast": 0}, "fast": {"careful": 3, "fast": 1}}`. `C.MAIM` is `{"wait": 0, "sprint": {"accept": 5, "sabotage": -3}}`: een getal is een afgelopen spel, en een dictionary koppelt elke zet aan de boom na de zet. `C.NO_MAIM` is dezelfde boom zonder sabotage, en `C.SPREAD` de boom waarin de staat na een sabotage de training kan verspreiden. `C.TIE` en `C.THREE` zijn nog twee spellen voor de check. `C.best`, `C.stable` en `C.value` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-race** | AA-IE-rees | de wedloop tussen landen, vooral de VS en China, en tussen bedrijven, om als eerste de krachtigste AI te bouwen | |
        | **Mutual Assured AI Malfunction** | MJOE-tsjoe-wel e-SJOERD EE-AAI mel-FUNK-sjun | een idee van afschrikking uit 2025: een staat met een gooi naar de macht via AI moet rekenen op sabotage van het project door rivalen, en zo waagt geen staat de gooi; kort MAIM | `C.value(C.MAIM, True)` |
        """),
        L.watch_out("Aantallen opvallende modellen en verschillen op tests zijn momentopnames: de AI Index kiest welke modellen meetellen, en de verschillen veranderen met elk nieuw model. Deze les geeft de stand van december 2026."),
        L.watch_out("De 5.576.000 dollar van DeepSeek-V3 is de huurprijs van de laatste trainingsrun, niet alles wat DeepSeek uitgaf: onderzoek, eerdere runs, chips en mensen zitten er niet in."),
        L.watch_out("De spellen en bomen in deze les zijn van de course zelf, met bedachte getallen. Deze spellen laten zien hoe de redenering gaat, niet wat staten of labs gaan doen."),
        L.watch_out("MAIM is de analyse van drie auteurs, niet het uitgesproken beleid van een staat, en critici twijfelen of MAIM de vrede bewaart."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo weeg je een bewering over de AI-race:

        1. Vraag wie er racet: staten, bedrijven, of allebei.
        2. Vraag wat als winnen telt, en of er wel een finish is.
        3. Schrijf de keuzes als spel: wat is elke uitkomst waard voor elke kant?
        4. Zoek het beste antwoord van elke kant op elke keuze van de andere kant, en de paren waar geen van beide kanten wil wisselen.
        5. Vraag of het spel een nulsomspel is, of dat beide kanten samen slechter, of beter, uit kunnen komen.
        6. Geef elk getal een datum en een bron, want de race verandert snel.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Waarom zouden beide kanten snel gaan? De cel toont wat twee keer voorzichtig en twee keer snel waard zijn in `C.RACE`. Daarna het beste antwoord op een voorzichtige rivaal, en op een snelle rivaal. Daarna wat `C.MAIM` en `C.NO_MAIM` waard zijn voor de staat bovenaan. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.RACE["careful"]["careful"], C.RACE["fast"]["fast"])
    print(C.best(C.RACE, "careful"), C.best(C.RACE, "fast"))
    print(C.value(C.MAIM, True), C.value(C.NO_MAIM, True))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `3 1`: twee keer voorzichtig is voor elke kant 3 waard, twee keer snel slechts 1. Toch `fast fast`: snel is het beste antwoord, of de rivaal nu voorzichtig blijft of niet, en zo gaan beide kanten snel. `0 5`: met sabotage doet de staat het best door te wachten; zonder sabotage is een sprint 5 waard. In oefening 1 schrijf je `best`, in oefening 2 `stable`, en in oefening 3 `value`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_best():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het beste antwoord

        `best(payoff, theirs)` geeft de keuze met de hoogste waarde voor jou als de rivaal `theirs` kiest. `payoff` is een spel als `C.RACE`: `payoff[mine][theirs]` is de waarde van jouw keuze `mine` als de rivaal `theirs` kiest. `choice` begint bij `"careful"`, en `for mine in payoff:` gaat in volgorde door jouw keuzes. Is `mine` meer waard dan de `choice` tot nu toe, dan wordt `mine` de nieuwe `choice`; bij een gelijke waarde blijft de eerste staan. `return choice` geeft de keuze terug. Vervang de `...` door een voorwaarde: waar als `mine` meer waard is dan `choice`, tegen `theirs`.

        De check roept `best(C.RACE, "careful")` aan, en dat moet `"fast"` geven. Daarna `best(C.TRUST, "careful")`, dat `"careful"` moet geven. Daarna volgen meer gevallen, onder andere met `C.THREE`, een spel met drie keuzes, en `C.TIE`, een spel met gelijke waarden.
        """),
        L.task("Laat `best` de keuze met de hoogste waarde tegen `theirs` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_best():
    box_best = L.code_box("best", lines=7)
    box_best
    return (box_best,)


@app.cell(hide_code=True)
def check_best(box_best):
    result_best = L.check("best", box_best.value)
    result_best
    return (result_best,)


@app.cell(hide_code=True)
def hints_best():
    L.hints(
        "best",
        [
            "`payoff[mine][theirs]` is de waarde van jouw keuze `mine` tegen `theirs`, en `payoff[choice][theirs]` de waarde van de beste keuze tot nu toe. `>` is alleen waar als de linkerkant groter is. Wanneer moet `mine` de plaats van `choice` innemen?",
            "Reken het na: bij `best(C.RACE, \"careful\")` begint `choice` bij `\"careful\"`, met waarde 3; daarna is `\"fast\"` 5 waard, meer dan 3, en neemt `\"fast\"` het over. Een verborgen geval is `best(C.TIE, \"careful\")`: beide keuzes zijn 2 waard, `\"careful\"` blijft staan, en dat moet `\"careful\"` geven.",
            "`        if payoff[mine][theirs] > payoff[___][theirs]:`",
        ],
        why="`payoff[mine][theirs] > payoff[choice][theirs]` is waar als jouw keuze `mine` tegen de keuze van de rivaal meer waard is dan de beste keuze tot nu toe, en zo eindigt `choice` als de keuze met de hoogste waarde; bij een gelijke stand blijft de eerste staan, want `>` is niet waar voor twee gelijke getallen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stable():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Waar niemand wil wisselen

        `stable(payoff, a, b)` zegt of een paar keuzes stabiel is: jij kiest `a`, de rivaal kiest `b`, en beide kanten spelen hetzelfde spel `payoff`, elk vanaf de eigen kant. Het paar is stabiel als `a` het beste antwoord is op `b`, en `b` het beste antwoord op `a`, zodat geen van beide kanten iets wint door in je eentje te wisselen. Het vak bevat de `best` van de course. Vervang de `...` door een voorwaarde: `True` als beide keuzes beste antwoorden op elkaar zijn.

        De check roept `stable(C.RACE, "fast", "fast")` aan, en dat moet `True` geven. Daarna `stable(C.RACE, "careful", "fast")`, dat `False` moet geven. Daarna volgen meer gevallen, onder andere twee keer voorzichtig in `C.TRUST`.
        """),
        L.task("Laat `stable` zeggen of `a` en `b` beste antwoorden op elkaar zijn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stable():
    box_stable = L.code_box("stable", lines=3)
    box_stable
    return (box_stable,)


@app.cell(hide_code=True)
def check_stable(box_stable):
    result_stable = L.check("stable", box_stable.value)
    result_stable
    return (result_stable,)


@app.cell(hide_code=True)
def hints_stable():
    L.hints(
        "stable",
        [
            "`best(payoff, b)` is het beste antwoord op `b`, en `best(payoff, a)` het beste antwoord op `a`. `==` kijkt of twee waarden gelijk zijn, en `and` is alleen waar als beide kanten ervan waar zijn. Welke twee checks moeten allebei kloppen?",
            "Reken het na: bij `stable(C.RACE, \"careful\", \"fast\")` is het beste antwoord op `\"fast\"` gelijk aan `\"fast\"`, niet aan `\"careful\"`, en het paar is niet stabiel. Een verborgen geval is `stable(C.TRUST, \"careful\", \"careful\")`: aan beide kanten is het beste antwoord op `\"careful\"` gelijk aan `\"careful\"`, en dat moet `True` geven.",
            "`    return best(payoff, b) == a ___ best(payoff, a) == b`",
        ],
        why="`best(payoff, b) == a and best(payoff, a) == b` is alleen waar als `a` het beste antwoord is op `b` en `b` het beste antwoord op `a`, zodat geen van beide kanten iets wint door in je eentje te wisselen, en het paar stabiel is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_value():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Sprinten of wachten?

        `value(tree, us)` geeft net als minimax de waarde van een spelboom voor de staat bovenaan. `tree` is een getal, de waarde van een afgelopen spel, of een dictionary met voor elke zet de boom na de zet, zoals `C.MAIM`. `us` is `True` als de staat aan zet is, en `False` als de rivaal aan zet is. `type(tree) != dict` is waar als `tree` geen dictionary is: dan is het spel afgelopen, en geeft de functie de waarde terug. Anders gaat `for move in tree:` door de zetten, en voegt `values.append(...)` de waarde van de boom na elke zet toe aan de lijst `values`; na een zet is de andere kant aan zet. De staat neemt `max(values)`, en de rivaal `min(values)`. Vervang de `...` door de waarde van de boom na `move`.

        De check roept `value(C.MAIM, True)` aan, en dat moet `0` geven. Daarna `value(C.NO_MAIM, True)`, dat `5` moet geven. Daarna volgen meer gevallen, onder andere met `C.SPREAD` en een boom waarin de rivaal begint.
        """),
        L.task("Laat `value` de waarde van de boom na elke zet geven, met de andere kant aan zet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_value():
    box_value = L.code_box("value", lines=10)
    box_value
    return (box_value,)


@app.cell(hide_code=True)
def check_value(box_value):
    result_value = L.check("value", box_value.value)
    result_value
    return (result_value,)


@app.cell(hide_code=True)
def hints_value():
    L.hints(
        "value",
        [
            "`tree[move]` is de boom na `move`, en een aanroep als `value(x, y)` rekent de waarde van een kleinere boom uit, zoals minimax zichzelf aanroept. `us` zegt of de staat aan zet is, en `not us` maakt van `True` `False` en omgekeerd. `values.append(x)` voegt `x` toe aan de lijst. Wat komt er in de aanroep?",
            "Reken het na: bij `value(C.MAIM, True)` is na `\"sprint\"` de rivaal aan zet, en de rivaal neemt de kleinste van 5 en −3, en dat is −3. De staat neemt dan de grootste van 0 en −3, en dat is 0. Een verborgen geval is `value(C.SPREAD, True)`: na een sabotage zet de staat opnieuw en neemt 2, en dat moet `2` geven.",
            "`        values.append(value(tree[___], ___ us))`",
        ],
        why="`value(tree[move], not us)` geeft de waarde van de boom na `move`, met de andere kant aan zet, en zo zetten de staat en de rivaal om de beurt, de boom af tot de afgelopen spellen, net als bij minimax.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Welk idee is dit?

    Twee staten bouwen allebei datacenters voor zeer grote AI-modellen. Elke staat laat de andere staat weten: bij een gooi naar een AI met macht over ons schakelen wij de datacenters van jullie uit, eerst met cyberaanvallen. Tot nu toe deed geen van beide staten de gooi.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Hoe heet dit?",
        options={
            "manhattan": "Een Manhattanproject voor AGI",
            "right": "Mutual Assured AI Malfunction: afschrikking door de dreiging met sabotage",
            "bottom": "Een race to the bottom: elke staat schrapt veiligheidsmaatregelen om de andere staat bij te houden, wat het risico ook is",
            "treaty": "Een verdrag over een grens aan de grootte van modellen",
        },
        correct="right",
        why={
            "right": "Goed: elke staat dreigt een gooi naar de macht te saboteren, en zolang beide staten de dreiging geloven, doet geen van beide de gooi. Wat gebeurt er als een staat niet kan zien of de andere staat over de grens is gegaan?",
            "manhattan": "Een Manhattanproject is één groot project om als eerste bij AGI te komen, en hier houden beide staten zich in. Hoe heet het tegenhouden van een rivaal met de dreiging van sabotage?",
            "bottom": "In een race to the bottom bezuinigen beide kanten om bij te blijven, en hier houden beide staten zich in onder een dreiging. Hoe heet deze dreiging?",
            "treaty": "Niets hier beperkt de grootte van modellen: elke staat zegt alleen wat de staat gaat doen. Hoe heet afschrikking door de dreiging met sabotage?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wie heeft de macht? Compute, data, talent en datamacht](/course/open/soc-concentration?lang=nl) mat je hoe weinig bedrijven de macht in AI hebben; hier racen zulke bedrijven en landen tegen elkaar. In [Een spel winnen: minimax](/course/open/search-minimax?lang=nl) schreef je minimax voor een spel waarin wat de ene speler wint, de andere speler kwijtraakt; hier gebruikte jouw `value` minimax voor een boom van afschrikking, en lieten jouw `best` en `stable` een spel zien zonder nulsom: in `C.RACE` gaan beide kanten snel en krijgen elk 1, terwijl twee keer voorzichtig elk 3 zou geven. Met sabotage op tafel is een sprint minder waard dan wachten. Hierna volgt op de route van dit domein *De computer van een ander: de cloud*: compute huren bij een aanbieder, en waarom het uitmaakt in welk land het datacenter staat en welke wet geldt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_best, result_stable, result_value):
    L.wrap_up(result_best, result_stable, result_value, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
