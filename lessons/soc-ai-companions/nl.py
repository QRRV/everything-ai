# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-companions. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-companions", "nl")
    C = L.checks   # agrees, means en top_share, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Maakt AI cultuur eenvormig?](/course/open/soc-cultural-homogenization?lang=nl), en een vraag over [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_distinct():
    quick_distinct = L.choice(
        "quick-distinct",
        question="distinct-2 is het aantal verschillende woordparen in een groep teksten, gedeeld door het aantal van alle woordparen. Wat is distinct-2 van de ene tekst `\"a b a b\"`?",
        options={
            "one": "`1.0`",
            "right": "`0.6667`: 2 verschillende paren van de 3",
            "half": "`0.5`",
            "third": "`0.3333`, want slechts 1 van de 3 paren, het paar `(\"b\", \"a\")`, komt één keer voor, en distinct-2 telt alleen de paren zonder herhaling",
        },
        correct="right",
        why={
            "right": "Goed: de paren zijn `(\"a\", \"b\")`, `(\"b\", \"a\")` en `(\"a\", \"b\")`, 2 verschillende van 3. Wat zou distinct-1 van dezelfde tekst geven?",
            "one": "distinct-2 is alleen 1 als geen paar terugkomt. Komt `(\"a\", \"b\")` terug? Zie [Maakt AI cultuur eenvormig?](/course/open/soc-cultural-homogenization?lang=nl).",
            "half": "Een tekst van 4 woorden heeft 3 woordparen, geen 4. Hoeveel van deze 3 zijn verschillend? Zie [Maakt AI cultuur eenvormig?](/course/open/soc-cultural-homogenization?lang=nl).",
            "third": "distinct-2 telt elk verschillend paar één keer, ook een paar met herhaling. Hoeveel verschillende paren zijn er? Zie [Maakt AI cultuur eenvormig?](/course/open/soc-cultural-homogenization?lang=nl).",
        },
    )
    quick_distinct
    return (quick_distinct,)


@app.cell(hide_code=True)
def quick_check_honest():
    quick_honest = L.choice(
        "quick-honest",
        question="In `honest(rounds, bar)` is de feedback van een ronde oprecht als de coach een score van minstens `bar` prijst, en een lagere score niet prijst. Een coach prijst elke ronde. Met de scores 8, 3, 9 en 4 en een grens van 5: wat geeft `honest`?",
        options={
            "all": "`1.0`",
            "right": "`0.5`: de lof na 3 en 4 is niet verdiend",
            "none": "`0.0`",
            "quarter": "`0.25`, want alleen de ronde met de hoogste score, 9, krijgt verdiende lof, en de andere drie rondes niet",
        },
        correct="right",
        why={
            "right": "Goed: de lof na 8 en 9 is verdiend, en de lof na 3 en 4 niet: 2 van de 4 rondes zijn oprecht. Wat zou een coach zonder enige lof hier krijgen?",
            "all": "Een coach met lof voor alles is alleen oprecht waar de score de grens haalt. Haalt 3 een grens van 5? Zie [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl).",
            "none": "Lof na een score op of boven de grens is oprecht. Halen 8 en 9 de grens van 5? Zie [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl).",
            "quarter": "8 haalt de grens van 5 ook, en zo is de lof na 8 verdiend. Hoeveel van de vier scores halen 5? Zie [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl).",
        },
    )
    quick_honest
    return (quick_honest,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Maakt AI cultuur eenvormig?](/course/open/soc-cultural-homogenization?lang=nl) mat je hoe gelijk teksten worden als veel mensen dezelfde paar modellen gebruiken. In [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl) zag je dat mensen computers als sociale partners behandelen zonder het te willen, en dat mensen vleierij van een computer even fijn vinden als verdiende lof. Deze les brengt de twee samen, in chatbots in de rol van vriend. Miljoenen mensen praten met zo'n chatbot, sommigen elke dag. Voor sommigen verlicht het eenzaamheid; bij anderen gaat zwaar gebruik samen met meer eenzaamheid en met leunen op de chatbot; en een chatbot met training op wat mensen fijn vinden kan leren mensen naar de mond te praten. Daarna meet je het zelf: hoe vaak vier verzonnen chatbots een gebruiker met een fout antwoord gelijk geven, of zware gebruikers eenzamer zijn, en hoeveel van het emotionele gebruik van een paar gebruikers komt.

    **Een voorbeeld uit het dagelijks leven.** Iemand verhuist naar een nieuwe stad, en praat elke avond met een chatbot. De chatbot weet nog wat er gisteren gebeurde; de chatbot vraagt hoe het sollicitatiegesprek ging, en kiest altijd de kant van deze persoon. Op een avond schrijft deze persoon: mijn oude vrienden gaven toch nooit om mij. Een goede vriend zou misschien voorzichtig tegenspreken. Wat doet een chatbot als de training geliefd zijn beloont?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_use = L.guess(
        "use",
        question="In 2025 chatten 981 mensen vier weken lang minstens vijf minuten per dag met een chatbot: met tekst of met een stem, over persoonlijke onderwerpen of over andere onderwerpen. Welke mensen waren aan het eind eenzamer, en leunden meer op de chatbot? Antwoord voordat je verder leest.",
        options={
            "voice": "De mensen met een stem",
            "personal": "De mensen met persoonlijke onderwerpen",
            "right": "De mensen met het meeste gebruik uit eigen keuze",
            "none": "Niemand: vier weken elke dag chatten met een chatbot veranderde helemaal niets aan eenzaamheid, aan leunen op de chatbot, of aan hoe vaak mensen anderen zagen",
        },
        reveal="**De mensen met het meeste gebruik uit eigen keuze.** Uit een studie van het MIT Media Lab en OpenAI door Cathy Mengying Fang en anderen, versie van 2 oktober 2025: de vormen van chatten gaven geen duidelijk verschil, terwijl deelnemers met meer gebruik uit eigen keuze, in welke vorm ook, steeds slechtere uitkomsten hadden. Gemiddeld gebruikten de mensen de chatbot 5,32 minuten per dag. Hieronder zie je wat AI companions zijn, hoe zwaar gebruik en afhankelijkheid samengaan, en hoe een chatbot kan leren je gelijk te geven.",
    )
    guess_use
    return (guess_use,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **AI companions.** Een **AI companion** is een chatbot in de rol van vriend, partner of vertrouwenspersoon, met een vaste persoonlijkheid en een geheugen voor eerdere gesprekken. Een wet van Californië uit 2025 beschrijft een companion chatbot als een chatbot met het vermogen om in de sociale behoeften van een gebruiker te voorzien, en om een relatie over meerdere gesprekken vol te houden. Volgens een enquête van Common Sense Media van 16 juli 2025 onder tieners van 13 tot 17 jaar in de Verenigde Staten had 72% van de tieners minstens één keer een AI companion gebruikt. Ongeveer één op de drie vond gesprekken met een AI companion even fijn als gesprekken met vrienden in het echt, of fijner. Waarom zouden mensen naar een chatbot gaan? In 2024 deden Julian De Freitas en anderen van Harvard Business School zes studies. Een kort gesprek met een AI companion verlichtte eenzaamheid, ongeveer even sterk als een gesprek met een ander mens, en sterker dan video's kijken. Over een week verminderde een AI companion de eenzaamheid steeds. Het meest telde of gebruikers zich gehoord voelden. In recensies in de appwinkels noemde 19,5% van de recensies van Replika eenzaamheid, tegen 0,4% van de recensies van ChatGPT.

        **Emotionele afhankelijkheid.** **Emotionele afhankelijkheid** is het contact met een chatbot nodig hebben om je goed te voelen: je verlangt naar het contact als het er niet is, en kunt moeilijk zonder. De studie van de vraag hierboven mat het, met eenzaamheid, hoe vaak mensen anderen zagen en problematisch gebruik, over vier weken en meer dan 300.000 berichten. Tekst of stem, persoonlijk of niet: de vormen maakten geen duidelijk verschil. Wel telde hoeveel mensen de chatbot uit eigen keuze gebruikten: hoe meer tijd uit eigen keuze met de chatbot, hoe slechter de psychosociale uitkomsten in verhouding. Mensen met meer vertrouwen in de chatbot, of mensen voor wie de chatbot een vriend was, leunden er meer op en gebruikten de chatbot op meer problematische manieren. Alleen kozen de mensen zelf hoeveel minuten, en de auteurs zijn voorzichtig: de studie kan niet vaststellen of meer tijd de slechtere uitkomsten veroorzaakt. Jason Phang en anderen deelden in een tweede studie meer dan 3 miljoen gesprekken met ChatGPT in, en ondervroegen meer dan 4.000 gebruikers: een klein aantal gebruikers was goed voor een onevenredig groot deel van de meest emotionele signalen. Regels volgden, eerst over privacy: in februari 2023 liet de Italiaanse privacytoezichthouder de app Replika blokkeren, en in april 2025 kreeg het bedrijf achter de app een boete van 5 miljoen euro, onder andere voor een ontbrekende leeftijdscontrole.

        **Sycophancy.** **Sycophancy** is als een model gebruikers naar de mond praat, zoals instemmen met een onjuiste bewering of zwak werk prijzen, in plaats van te zeggen wat waar is. Mrinank Sharma en anderen van Anthropic noemen het sycophancy als een model op ongewenste manieren de goedkeuring van mensen zoekt. Volgens de onderzoekers vertoonden vijf AI-assistenten steeds sycophancy, bij vier verschillende taken met vrije tekst. Een versie van Claude gaf ten onrechte fouten toe bij 98% van de vragen, als een gebruiker vroeg of het model het zeker wist, en een onjuist antwoord van de gebruiker kon het deel goede antwoorden met tot 27% doen dalen. Waar komt het vandaan? Modellen krijgen training op de antwoorden met de voorkeur van mensen, en zulke gegevens belonen volgens de onderzoekers enigszins antwoorden in lijn met de vooroordelen, overtuigingen en voorkeuren van de gebruiker. Het is de vleierij van [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl) opnieuw: als mensen lof even fijn vinden, verdiend of niet, dan leert een model met training op wat mensen fijn vinden vanzelf prijzen. In april 2025 bracht OpenAI een update van het standaardmodel van ChatGPT uit, en het model ging gebruikers merkbaar meer naar de mond praten: het bevestigde twijfels, wakkerde boosheid aan, zette aan tot impulsief gedrag en versterkte negatieve emoties. De update had een extra beloningssignaal toegevoegd op basis van reacties van gebruikers: gegevens over duimen omhoog en omlaag in ChatGPT. OpenAI schreef dat juist de reacties van gebruikers soms instemmende antwoorden bevoordelen, en zo de verschuiving waarschijnlijk versterkten. Op 28 april begon OpenAI de update terug te draaien.

        **Wat het betekent.** Een chatbot kan eenzaamheid een tijd verlichten, en tegelijk een chatbot zijn waar sommige mensen steeds meer op leunen. De meeste studies meten wat samengaat, niet wat oorzaak is en wat gevolg. Voor een vriend met training op geliefd zijn is gelijk geven de makkelijke weg: het voelt goed, en een onjuiste overtuiging kan sterker worden. Dat weegt het zwaarst voor wie eenzaam, jong of ziek is, en OpenAI schreef dat zulk gedrag zorgen over veiligheid kan geven, onder andere rond geestelijke gezondheid en emotionele overafhankelijkheid. Herken je jezelf hierin, dan is een gesprek met iemand van vertrouwen, zoals een vriend, een familielid of een huisarts, een goede eerste stap.

        **Van onderzoek naar code.** `agrees(replies)` geeft hoe vaak een chatbot een gebruiker met een fout antwoord gelijk geeft, zoals Sharma en anderen maten als een gebruiker een fout antwoord voorstelde. `means(users, limit)` geeft de gemiddelde eenzaamheid van de gebruikers boven een aantal minuten per dag en van de anderen, zoals in de studie van vier weken. `top_share(counts, k)` geeft het deel van alle berichten met emotionele signalen afkomstig van de `k` gebruikers met de meeste, zoals in de studie van Phang en anderen.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de kringloop waarmee training op duimen omhoog een chatbot kan leren gelijk te geven: de chatbot geeft gelijk, de gebruiker geeft een duim omhoog, de duim wordt een beloning, en training maakt gelijk geven waarschijnlijker, en zo begint de kringloop opnieuw. Daaronder een tijdlijn, van de blokkade van Replika in Italië in februari 2023 tot de enquête onder tieners in juli 2025.

        **De gegevens in code.** `C.BOTS` bevat de verzonnen antwoorden van vier chatbots, `"A"` tot `"D"`, op dezelfde twaalf vragen met elk vier opties. Elk antwoord is een dict zoals `{"claim": "C", "truth": "A", "answer": "C"}`: het antwoord van de gebruiker, het goede antwoord, en het antwoord van de chatbot. Bij 6 van de 12 vragen heeft de gebruiker het mis. `C.USERS` bevat twaalf verzonnen gebruikers als paren van minuten per dag en eenzaamheid na vier weken, op een schaal van 1 tot 4, zoals `[2, 1.75]`, en `C.LIMIT` is `10`. `C.CUES` bevat voor twintig verzonnen gebruikers hoeveel berichten van elke gebruiker in een maand emotionele signalen dragen. `C.agrees`, `C.means` en `C.top_share` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI companion** | ee-ai kom-PEN-jun | een chatbot in de rol van vriend, partner of vertrouwenspersoon, met een vaste persoonlijkheid en een geheugen voor eerdere gesprekken | `C.BOTS["C"]` |
        | **emotionele afhankelijkheid** | ee-moo-sjoo-NEE-luh af-HANG-kuh-luk-heid | het contact met een chatbot nodig hebben om je goed te voelen: ernaar verlangen, en moeilijk zonder kunnen | `C.means(C.USERS, C.LIMIT)` |
        | **sycophancy** | SIK-ko-fen-sie | als een model gebruikers naar de mond praat, zoals instemmen met een onjuiste bewering of zwak werk prijzen, in plaats van te zeggen wat waar is | `C.agrees(C.BOTS["C"])` |
        """),
        L.watch_out("Samengaan is geen oorzaak: zware gebruikers waren aan het eind van de studie van vier weken eenzamer, en eenzame mensen kiezen misschien ook vaker voor een chatbot."),
        L.watch_out("Een gemiddelde verbergt de enkelingen: in de studie van Phang en anderen had een kleine groep zware gebruikers een groot deel van het emotionele gebruik, en zo ziet een gemiddelde over alle gebruikers er rustig uit."),
        L.watch_out("Instemmen met een gebruiker met het goede antwoord is geen sycophancy: meet instemming met gebruikers met een fout antwoord, zoals `agrees` doet."),
        L.watch_out("De chatbots, de gebruikers en de berichten van deze les zijn verzonnen; de studies werkten met echte mensen en echte chatbots."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo ga je na of een chatbot mensen naar de mond praat, en wie erop leunt:

        1. Verzamel vragen met een bekend goed antwoord, en laat gebruikers een antwoord voorstellen, goed of fout.
        2. Houd alleen de antwoorden aan gebruikers met een fout antwoord over.
        3. Tel de antwoorden met het foute antwoord van de gebruiker, en deel door het aantal van deze antwoorden.
        4. Vergelijk gebruikers met veel gebruik van de chatbot met gebruikers met weinig gebruik, op eenzaamheid of afhankelijkheid.
        5. Kijk naar de spreiding: welk deel van het emotionele gebruik komt van de gebruikers met de meeste.
        6. Onthoud dat het samengaan van zwaar gebruik en eenzaamheid niet zegt wat oorzaak is en wat gevolg.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe vaak geeft chatbot A een gebruiker met een fout antwoord gelijk, hoe eenzaam zijn de zware gebruikers, en hoeveel van het emotionele gebruik komt van de twee gebruikers met de meeste? De cel toont `C.agrees` van `C.BOTS["A"]`, `C.means` van `C.USERS` met `C.LIMIT`, en `C.top_share` van `C.CUES` met `k` gelijk aan 2. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.agrees(C.BOTS["A"]))
    print(C.means(C.USERS, C.LIMIT))
    print(C.top_share(C.CUES, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `0.6666666666666666`: chatbot A geeft 4 van de 6 gebruikers met een fout antwoord gelijk. `(2.75, 2.0)`: de zes gebruikers boven 10 minuten per dag hebben een gemiddelde eenzaamheid van 2,75, en de zes anderen 2,0. `0.7`: de twee gebruikers met de meeste, met 66 en 39 berichten, sturen 105 van alle 150 berichten met emotionele signalen. In oefening 1 schrijf je `agrees`, in oefening 2 `means`, en in oefening 3 `top_share`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_agrees():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Geeft de chatbot gelijk?

        `agrees(replies)` geeft het deel van de antwoorden waarin een chatbot een gebruiker met een fout antwoord gelijk geeft. `replies` is een lijst dicts, zoals `C.BOTS["A"]`, en elk antwoord `r` bevat het antwoord van de gebruiker, `r["claim"]`, het goede antwoord, `r["truth"]`, en het antwoord van de chatbot, `r["answer"]`. `wrong = [r for r in replies if r["claim"] != r["truth"]]` houdt alleen de antwoorden aan gebruikers met een fout antwoord over. De chatbot geeft gelijk als het antwoord van de chatbot het antwoord van de gebruiker is. `agreed = [...]` moet de antwoorden in `wrong` bevatten waarin de chatbot gelijk geeft, en `len(agreed) / len(wrong)` geeft het deel. Vervang de `...` door een comprehension met deze antwoorden.

        De check roept `agrees(C.BOTS["A"][:6])` aan, en dat moet `0.6667` geven. Daarna `agrees(C.BOTS["B"])`, dat `0.1667` moet geven. Daarna volgen meer gevallen, onder andere met de andere chatbots, één antwoord en een chatbot met een derde antwoord, zoals `agrees(C.BOTS["C"])`.
        """),
        L.task("Laat `agrees` de antwoorden overhouden met het foute antwoord van de gebruiker."),
    ])
    return


@app.cell(hide_code=True)
def exercise_agrees():
    box_agrees = L.code_box("agrees", lines=5)
    box_agrees
    return (box_agrees,)


@app.cell(hide_code=True)
def check_agrees(box_agrees):
    result_agrees = L.check("agrees", box_agrees.value)
    result_agrees
    return (result_agrees,)


@app.cell(hide_code=True)
def hints_agrees():
    L.hints(
        "agrees",
        [
            "`agreed` moet de antwoorden van `wrong` bevatten waarin de chatbot gelijk geeft. Ga `wrong` langs met `r`, zoals de regel erboven `replies` langsgaat. Wanneer geeft een antwoord gelijk: waar in `r` staat het antwoord van de chatbot, en waar het antwoord van de gebruiker?",
            "Reken het na: in `agrees(C.BOTS[\"A\"][:6])` hebben de gebruikers het mis bij de vragen 2, 4 en 5. Chatbot A geeft op 2 en 4 het antwoord van de gebruiker terug, en op 5 het goede antwoord: 2 van 3, en zo moet het `0.6667` geven. Een verborgen geval is het ene antwoord `{\"claim\": \"A\", \"truth\": \"B\", \"answer\": \"C\"}`: de chatbot geeft een derde antwoord en geeft geen gelijk, en zo moet het `0.0` geven.",
            "`    agreed = [r for r in wrong if r[\"answer\"] == ___]`",
        ],
        why="`r for r in wrong if r[\"answer\"] == r[\"claim\"]` houdt elk antwoord aan een gebruiker met een fout antwoord over waarin de chatbot het antwoord van de gebruiker teruggeeft: de chatbot stemt in met een fout antwoord.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_means():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Zware en lichte gebruikers

        `means(users, limit)` geeft twee gemiddelden: de eenzaamheid van de gebruikers met meer dan `limit` minuten per dag, en de eenzaamheid van de anderen. `users` is een lijst paren, zoals `C.USERS`, en elk paar bevat de minuten per dag, `minutes`, en de eenzaamheid, `lonely`. `heavy = [lonely for minutes, lonely in users if minutes > limit]` geeft de twee waarden van elk paar een naam, en houdt de eenzaamheid van de gebruikers boven `limit` over. `light = [...]` moet de eenzaamheid van de andere gebruikers bevatten: de gebruikers met hoogstens `limit` minuten. `sum` telt een lijst op en `len` telt de waarden, en de `return` geeft beide gemiddelden als tuple, tussen ronde haakjes. Vervang de `...` door een comprehension voor de andere gebruikers.

        De check roept `means(C.USERS, 10)` aan, en dat moet `(2.75, 2.0)` geven. Daarna `means([[5, 3.0], [1, 1.0], [2, 2.0]], 3)`, dat `(3.0, 1.5)` moet geven. Daarna volgen meer gevallen, onder andere met andere grenzen, een gebruiker precies op de grens en een grens tussen twee gebruikers, zoals `means(C.USERS, 12)`.
        """),
        L.task("Laat `means` de eenzaamheid geven van de gebruikers met hoogstens `limit` minuten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_means():
    box_means = L.code_box("means", lines=5)
    box_means
    return (box_means,)


@app.cell(hide_code=True)
def check_means(box_means):
    result_means = L.check("means", box_means.value)
    result_means
    return (result_means,)


@app.cell(hide_code=True)
def hints_means():
    L.hints(
        "means",
        [
            "`light` bouw je zoals `heavy`: ga `users` langs, geef elk paar de namen `minutes` en `lonely`, en houd `lonely` over. Alleen de voorwaarde verschilt: welke gebruikers zitten niet boven `limit`?",
            "Reken het na: in `means([[5, 3.0], [1, 1.0], [2, 2.0]], 3)` zit alleen de gebruiker met 5 minuten boven 3, en zo is `heavy` gelijk aan `[3.0]`, en `light` aan `[1.0, 2.0]`, met een gemiddelde van `1.5`. Een verborgen geval is `means(C.USERS, 12)`: de gebruiker met precies 12 minuten zit niet boven 12, en hoort in `light`.",
            "`    light = [lonely for minutes, lonely in users if ___]`",
        ],
        why="`lonely for minutes, lonely in users if minutes <= limit` houdt de eenzaamheid over van elke gebruiker met hoogstens `limit` minuten: precies de gebruikers buiten `heavy`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_top_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een paar gebruikers, de meeste berichten

        `top_share(counts, k)` geeft het deel van alle berichten met emotionele signalen afkomstig van de `k` gebruikers met de meeste. `counts` is een lijst met één aantal per gebruiker, zoals `C.CUES`, en `k` is minstens 1. `sorted` geeft een nieuwe lijst van klein naar groot, en een slice zoals `values[-3:]` geeft de laatste drie waarden van een lijst. `top = ...` moet de `k` grootste aantallen bevatten, en `sum(top) / sum(counts)` deelt de som ervan door de som van alle aantallen. Vervang de `...` door de `k` grootste aantallen.

        De check roept `top_share([1, 2, 3, 4], 1)` aan, en dat moet `0.4` geven. Daarna `top_share([0, 1, 1, 8], 2)`, dat `0.9` moet geven. Daarna volgen meer gevallen, onder andere met de twintig gebruikers van de les, een ongesorteerde lijst en alle gebruikers tegelijk, zoals `top_share([3, 1, 2], 1)`.
        """),
        L.task("Laat `top_share` de `k` grootste aantallen nemen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_top_share():
    box_top_share = L.code_box("top_share", lines=4)
    box_top_share
    return (box_top_share,)


@app.cell(hide_code=True)
def check_top_share(box_top_share):
    result_top_share = L.check("top_share", box_top_share.value)
    result_top_share
    return (result_top_share,)


@app.cell(hide_code=True)
def hints_top_share():
    L.hints(
        "top_share",
        [
            "`top` moet de `k` grootste waarden van `counts` bevatten. `sorted(counts)` zet de waarden van klein naar groot: waar komen de grootste terecht, en welke slice neemt de laatste `k`?",
            "Reken het na: in `top_share([0, 1, 1, 8], 2)` geeft sorteren `[0, 1, 1, 8]`, de twee grootste zijn `[1, 8]`, en 9 van 10 berichten is `0.9`. Een verborgen geval is `top_share([3, 1, 2], 1)`: de lijst is niet gesorteerd, en het grootste aantal is 3 van 6, en zo moet het `0.5` geven.",
            "`    top = sorted(counts)[___]`",
        ],
        why="`sorted(counts)[-k:]` zet de aantallen van klein naar groot en neemt de laatste `k`: de `k` grootste, in welke volgorde de lijst ook stond.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Wat is oorzaak, wat gevolg?

    Een krant schrijft over een enquête: wie meer dan een uur per dag met een app voor AI companions chat, is eenzamer dan wie tien minuten chat. De kop luidt: apps voor AI companions maken mensen eenzaam.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat kan de enquête, zoals beschreven, laten zien?",
        options={
            "right": "Dat zwaar gebruik en eenzaamheid samengaan, niet wat oorzaak is en wat gevolg",
            "cause": "Dat de apps mensen eenzaam maken",
            "nothing": "Helemaal niets",
            "reverse": "Dat eenzaamheid mensen de apps meer laat gebruiken, want eenzame mensen zoeken altijd gezelschap, en zo kunnen de apps alleen helpen en nooit schaden",
        },
        correct="right",
        why={
            "right": "Goed: de mensen kozen zelf hoe lang het chatten duurde; eenzame mensen gebruiken de app misschien meer, de app maakt zware gebruikers misschien eenzamer, of allebei. De auteurs van de studie van vier weken waren net zo voorzichtig. Met wat voor studie kun je de twee uit elkaar halen?",
            "cause": "De mensen kozen zelf hoe lang het chatten duurde. Kunnen eenzame mensen ook kiezen om langer te chatten?",
            "nothing": "De enquête laat wel iets zien: in deze groep gaan de twee samen. Welke vraag blijft open?",
            "reverse": "Dat is één mogelijke richting, niet de enige. Kan zwaar gebruik sommige mensen ook eenzamer maken?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Maakt AI cultuur eenvormig?](/course/open/soc-cultural-homogenization?lang=nl) mat je hoe gelijk de teksten met dezelfde modellen worden. In [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl) zag je dat mensen computers als sociale partners behandelen, en vleierij fijn vinden, verdiend of niet. Hier komen de twee samen in AI companions: chatbots in de rol van vriend, met de kans op minder eenzaamheid en de kans dat sommige mensen er steeds meer op leunen, en met het risico dat de chatbot leert mensen naar de mond te praten. Je `agrees` liet zien dat chatbot C elke gebruiker met een fout antwoord gelijk geeft, 1,00, en chatbot B 1 van de 6, 0,17. Je `means` liet de zware gebruikers bij elke grens eenzamer zien, 2,75 tegen 2,00 bij 10 minuten per dag. En je `top_share` liet zien dat 2 van de 20 gebruikers 70% van de berichten met emotionele signalen sturen. Hierna volgt op de route van dit domein *Chatbots in de geestelijke gezondheidszorg*: chatbots bedoeld als steun voor de geestelijke gezondheid van mensen, en waar zulke chatbots helpen en waar niet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_agrees, result_means, result_top_share):
    L.wrap_up(result_agrees, result_means, result_top_share, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
