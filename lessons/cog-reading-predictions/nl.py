# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-reading-predictions. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-reading-predictions", "nl")
    C = L.checks   # the made-up bigram counts, the sentences, surprisals and stumble, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl) en [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_expect():
    quick_expect = L.choice(
        "quick-expect",
        question="Bij verwachtingsschending kijken baby's langer naar een scherm dat door de plek van een verborgen doos draait dan naar een scherm dat bij de doos stopt. Wat suggereert de langere blik?",
        options={
            "bored": "Dat de baby's zich verveelden bij de gebeurtenis",
            "right": "Dat de gebeurtenis inging tegen wat de baby's verwachtten",
            "likes": "Dat de baby's de gebeurtenis leuker vonden",
            "words": "Dat de baby's begrepen hoe het scherm werkt, want een langere blik laat zien wat een baby denkt",
        },
        correct="right",
        why={
            "right": "Goed: een langere blik suggereert dat de baby's iets anders verwachtten. In deze les zie je dat ook lezers langer blijven hangen bij iets onverwachts: bij een woord.",
            "bored": "Verveelde baby's kijken korter: de studies lieten het scherm eerst zien tot elke baby er korter naar keek. Wat suggereert een langere blik dan? Zie [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl).",
            "likes": "De methode vraagt niet wat baby's leuk vinden: de methode vergelijkt een mogelijke en een onmogelijke gebeurtenis. Wat maakt de onmogelijke anders voor een baby? Zie [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl).",
            "words": "Een langere blik laat zien dat een gebeurtenis voor de baby anders is, niet wat de baby erover denkt. Wat suggereert de blik dan? Zie [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl).",
        },
    )
    quick_expect
    return (quick_expect,)


@app.cell(hide_code=True)
def quick_check_nll():
    quick_nll = L.choice(
        "quick-nll",
        question="Een language model gaf de twee paren van een korte tekst de kansen 0,5 en 0,125. Wat is de gemiddelde negative log-likelihood van de tekst?",
        options={
            "mean_p": "0,3125, het gemiddelde van de kansen",
            "right": "Ongeveer 1,39, het gemiddelde van de verrassingen 0,69 en 2,08",
            "sum": "Ongeveer 2,77, de som van de verrassingen",
            "logs": "Ongeveer −1,39, het gemiddelde van de logs zelf, zonder het minteken voor elke log",
        },
        correct="right",
        why={
            "right": "Goed: min de log van 0,5 is ongeveer 0,69, van 0,125 ongeveer 2,08, en het gemiddelde is ongeveer 1,39. In deze les krijgt de verrassing van één woord een eigen naam.",
            "mean_p": "De NLL middelt niet de kansen: de NLL middelt de verrassingen, min de logs van de kansen. Hoe groot zijn de verrassingen? Zie [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).",
            "sum": "Dat is de totale verrassing van de twee paren. Waardoor deelt het gemiddelde dat totaal? Zie [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).",
            "logs": "De log van een kans onder 1 is negatief, dus zet de verrassing er een minteken voor. Wat is dan het gemiddelde van de verrassingen? Zie [Hoe goed is een language model?](/course/open/lm-nll?lang=nl).",
        },
    )
    quick_nll
    return (quick_nll,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Tijdens het lezen raad je steeds het volgende woord, meestal zonder het te merken. Een woord dat je niet zag aankomen kost je een moment, en psychologen kunnen dat moment meten met een eye tracker. De onderzoekers meten hoe onverwacht een woord is met een language model: hetzelfde soort model dat tekst schrijft, nu gebruikt als model van een lezer. In deze les leer je surprisal kennen, een maat voor hoe onverwacht een woord is, en garden-path sentences, waarin een lezer het verkeerde pad op gaat. Met Python bereken je de surprisal van elk woord van een zin met een klein bigram-model, en vind je het woord waarbij het model verwacht dat een lezer hapert.

    **Een voorbeeld uit het dagelijks leven.** Zegt iemand "Mag ik een kopje", dan hoor je koffie of thee al voordat het woord komt. "Een kopje grind" laat je even stilstaan.
    """)
    return


@app.cell(hide_code=True)
def predict_horse():
    guess_horse = L.guess(
        "horse",
        question="Lees deze zin één keer, in je gewone tempo: \"The horse raced past the barn fell.\" Bij welk woord haperen de meeste lezers? Antwoord voordat je erover nadenkt.",
        options={
            "horse": "Bij horse",
            "raced": "Bij raced",
            "right": "Bij fell",
            "nowhere": "Nergens: lezers zien fell aan voor een tikfout en lezen zonder pauze door",
        },
        reveal="**Bij fell.** Volgens de Engelstalige Wikipedia moeten lezers bij fell de zin opnieuw ontleden. De zin klopt: fell is wat het paard deed, het paard dat langs de schuur werd gereden.",
    )
    guess_horse
    return (guess_horse,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Surprisal.** In [Hoe goed is een language model?](/course/open/lm-nll?lang=nl) was de verrassing van een uitkomst min de log van de kans op de uitkomst. De psycholinguïstiek gebruikt dezelfde maat voor een woord in de context, met een eigen naam: de **surprisal** van een woord is min de log van de kans op het woord na de voorgaande woorden. Cory Shain en collega's (2024) noemen surprisal de negatieve log van de kans, ook bekend als Shannon-informatie. Met de natuurlijke log meet je surprisal in nats, zoals Shain en collega's doen. Een woord met een kans van 0,1 heeft een surprisal van ongeveer 2,3 nats, een woord met een kans van 0,01 ongeveer 4,6, en een woord met een kans van 0,001 ongeveer 6,9: per factor 10 kleinere kans groeit de surprisal met dezelfde 2,3.

        **Surprisal en leestijd.** Nathaniel Smith en Roger Levy (2013) vergeleken hoe voorspelbaar woorden zijn met hoe lang mensen over de woorden doen. De eye-trackingdata van Smith en Levy bevatten de oogbewegingen van 10 moedertaalsprekers, elk met 51.502 woorden Britse krantentekst; in een tweede dataset lazen 35 studenten van de UCSD teksten woord voor woord, met een druk op een toets voor elk volgend woord. De kans op elk woord schatten Smith en Levy met een trigram-model, dat naar de twee voorgaande woorden kijkt. De leestijd bleek logaritmisch af te hangen van de kans, over zes ordes van grootte in voorspelbaarheid. Een logaritmisch effect van de kans is een rechte lijn in surprisal: Shain en collega's noemen het een lineair effect van surprisal. Shain en collega's testten het verband op zes grote openbare Engelstalige datasets met samen meer dan 2,2 miljoen metingen, en concludeerden dat de resultaten een logaritmisch effect van de voorspelbaarheid van een woord op de verwerkingsmoeite steunen.

        **Garden-path sentences.** Een **garden-path sentence** zet de lezer op een verkeerd spoor. Volgens de Engelstalige Wikipedia wordt de lezer naar een ontleding gelokt met een doodlopend einde of een duidelijk onbedoelde betekenis. De zin uit de gok wordt toegeschreven aan Thomas Bever (1970). Lezers nemen raced eerst als het hoofdwerkwoord in de verleden tijd: het paard racete langs de schuur, en daarmee lijkt de zin af. Dan heeft fell geen plek meer, en moet de lezer opnieuw beginnen. In de tweede lezing is "the horse raced past the barn" het paard dat langs de schuur werd gereden, en is fell wat het paard deed:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        In "The old man the boat." lezen lezers old meestal als bijvoeglijk naamwoord; komt er geen werkwoord voor de oude man, dan moeten lezers de zin opnieuw ontleden. De zin betekent: de ouden bemannen de boot; man is hier een werkwoord. Het herstel is te zien aan de ogen. De Engelstalige Wikipedia noemt Meseguer, Carreiras en Clifton (2002): bij het herstel van een milde garden-path sentence zijn veel oogbewegingen te zien. En de eerste lezing laat een spoor na: de oorspronkelijke verkeerde lezing blijft bestaan, ook na de nieuwe ontleding.

        **Een bigram-model als lezer.** Een bigram-model voorspelt elk woord uit alleen het vorige woord, zoals het model van [Hoe goed is een language model?](/course/open/lm-nll?lang=nl) deed met tekens. De `COUNTS` van de les zijn verzonnen: voor elk woord hoe vaak elk volgend woord na het woord kwam in een kleine verzonnen tekst, 20 keer voor elk woord, met `"."` als einde van een zin. Na `barn` kwam in de tekst 16 keer `"."`, 3 keer `and` en 1 keer `fell`. De kans op fell na barn is 1 op 20, met een surprisal van ongeveer 3,0 nats: de grootste van de zin. In "the old man the boat ." is het bigram-model het meest verrast bij de tweede `the`: in de verzonnen tekst kwam `the` slechts 2 van de 20 keer na man, een surprisal van ongeveer 2,3. De plek van de grootste surprisal valt hier samen met de plek waar de zin misgaat; dat komt door de eigen tellingen van de les. Een bigram-model kijkt één woord terug; Smith en Levy schrijven over het eigen trigram-model dat het model vooral op de lokale context steunt om de voorspelbaarheid te schatten.

        **In AI.** Shain en collega's schatten de kansen met verschillende modellen: van een n-gram-model dat het volgende woord voorspelt uit een tabel met tellingen van woordreeksen in een tekstcorpus, zoals in deze les, tot drie voorgetrainde language models op basis van de transformer-architectuur. Het best presterende language model was volgens Shain en collega's GPT-2(-small). Language models zijn zo een gereedschap van de psycholinguïstiek: de modellen geven de kansen waaruit de surprisal wordt berekend, woord voor woord.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **surprisal** | ser-PRAI-zel | min de log van de kans op een woord na de voorgaande woorden: hoe onverwacht het woord in de context is; een woord met een hogere surprisal kost meer leestijd | `-math.log(p)` |
        | **garden-path sentence** | GAAR-den-paath SEN-tens | een zin die de lezer halverwege op een verkeerd spoor zet, zoals "The old man the boat"; zulke zinnen laten zien dat mensen de opbouw van een zin al tijdens het lezen voorspellen | — |
        """),
        L.watch_out("Surprisal hoort bij een model, niet bij een woord alleen. Een bigram-model ziet alleen het vorige woord, dus is fell na barn voor het model alleen zeldzaam: het model ziet niet dat \"the horse raced past the barn\" geen plek laat voor fell. Een model met meer van de zin in beeld geeft dezelfde woorden andere surprisals."),
        L.watch_out("Kwam een woord in de tellingen nooit na het vorige woord, dan is de kans 0, en min de log van 0 is oneindig: `math.log(0)` stopt met een foutmelding. Elk paar woorden in de zinnen van deze les staat in `COUNTS`, dus gebeurt dat hier niet."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te vinden waar een bigram-model verwacht dat een lezer hapert:

    1. Neem de zin als lijst woorden, met "." als laatste woord.
    2. Zoek voor elk woord na het eerste de tellingen op van de woorden na het vorige woord.
    3. Deel de telling van dit woord door het totaal van de tellingen: de kans op het woord.
    4. Neem min de log van de kans: de surprisal van het woord, in nats.
    5. Het woord met de grootste surprisal is de plek waar het model het meest verrast is; zijn twee surprisals even groot, neem dan de eerste.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 en 4 voor twee woorden na barn, met de tellingen van de verzonnen tekst uitgeschreven in `after_barn`. `values()` geeft de tellingen van een dict, `sum` telt de tellingen op, en `math.log` is de natuurlijke log. Voer de cel uit.
    """)
    return


@app.cell
def example_barn():
    import math
    after_barn = {".": 16, "and": 3, "fell": 1}
    total = sum(after_barn.values())
    p_fell = after_barn["fell"] / total
    p_end = after_barn["."] / total
    print(total, p_fell, p_end)
    print(-math.log(p_fell), -math.log(p_end))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `total` is `20`: in de verzonnen tekst kwam er 20 keer een woord na barn. Het woord fell kwam één keer, een kans van `0.05`, en het einde van de zin 16 keer, `0.8`. De surprisals zijn ongeveer `3.0` en `0.22` nats: na barn verwacht het bigram-model het einde van de zin, en fell verrast het model. In Oefening 1 bereken je de surprisal van elk woord van een zin in een functie; in Oefening 2 vind je het woord met de grootste surprisal.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_surprisals():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Surprisal, woord voor woord

        `surprisals(words, counts)` krijgt een zin als lijst woorden en de bigram-tellingen, en geeft een lijst terug met de surprisal van elk woord na het eerste. De loop `for i in range(1, len(words))` gaat langs de woorden vanaf het tweede. `after` bevat de tellingen van de woorden na het vorige woord, `counts[words[i - 1]]`, en `total` de som van de tellingen, met `sum` en `values`. De surprisal `-math.log(p)` gaat met `append` in `out`; `import math` maakt `math.log` beschikbaar. Vervang de `...` door de kans `p` op `words[i]`.

        De check roept `surprisals(["the", "barn", "fell"], {"the": {"barn": 10, "dog": 10}, "barn": {"fell": 5, ".": 15}})` aan, wat `[0.6931471805599453, 1.3862943611198906]` moet geven. Daarna de twee zinnen van de afbeelding, "the horse raced past the barn fell ." en "the old man the boat .", met `COUNTS` van de les, en andere zinnen, waaronder zinnen van één woord en van geen enkel woord, en tellingen met een ander totaal dan 20.
        """),
        L.task("Schrijf de kans op het woord op plaats i."),
    ])
    return


@app.cell(hide_code=True)
def exercise_surprisals():
    box_surprisals = L.code_box("surprisals", lines=12)
    box_surprisals
    return (box_surprisals,)


@app.cell(hide_code=True)
def check_surprisals(box_surprisals):
    result_surprisals = L.check("surprisals", box_surprisals.value)
    result_surprisals
    return (result_surprisals,)


@app.cell(hide_code=True)
def hints_surprisals():
    L.hints(
        "surprisals",
        [
            "Voor het woord op plaats `i` bevat `after` hoe vaak elk woord na het vorige woord kwam, en `total` is de som van de tellingen. De kans `p` op `words[i]` is de eigen telling van het woord, als deel van `total`.",
            "Controleer met de hand met het eerste geval: na `the` kwam `barn` 10 van de 20 keer, een kans van 0,5, en min de log daarvan is ongeveer 0,69. Hoe zoek je de telling van één woord op in een dict?",
            "`        p = ___`",
        ],
        why="`after[words[i]] / total` is de telling van `words[i]` na het vorige woord, als deel van alle woorden na dat woord: de kans op `words[i]` volgens het bigram-model.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_stumble():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Waar hapert een lezer?

        `stumble(words, counts)` geeft het woord van een zin met de grootste surprisal. `surprisals` is gegeven: de versie van de course van je functie uit Oefening 1, en `s` bevat de lijst met surprisals. `best` is de plaats in `s` van de grootste surprisal tot nu toe, en de loop `for i in range(len(s))` gaat langs elke plaats van `s`. De surprisal op plaats `i` van `s` hoort bij `words[i + 1]`, want het eerste woord heeft geen surprisal. Zijn twee surprisals even groot, dan houdt `best` de eerste. Vervang de `...` door de voorwaarde waaronder plaats `i` de nieuwe `best` wordt.

        De check roept `stumble` aan op "the horse raced past the barn fell .", wat `"fell"` moet geven, op "the horse raced past the barn .", wat `"barn"` moet geven, en op "the old man the boat .", wat `"the"` moet geven, elk met `COUNTS` van de les. Daarna andere zinnen, waaronder een zin met twee woorden met dezelfde grootste surprisal. De afbeelding laat je functie los op vier zinnen.
        """),
        L.task("Schrijf de voorwaarde waaronder plaats i de nieuwe best wordt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_stumble():
    box_stumble = L.code_box("stumble", lines=8)
    box_stumble
    return (box_stumble,)


@app.cell(hide_code=True)
def check_stumble(box_stumble):
    result_stumble = L.check("stumble", box_stumble.value)
    result_stumble
    return (result_stumble,)


@app.cell(hide_code=True)
def hints_stumble():
    L.hints(
        "stumble",
        [
            "`s` bevat de surprisals, `i` is de plaats waar de loop nu naar kijkt, en `best` de plaats van de grootste surprisal tot nu toe. Vergelijk de surprisals op de twee plaatsen, niet de plaatsen zelf; `>` is waar als het linkergetal groter is.",
            "Controleer met de hand met \"the horse raced past the barn fell .\": de surprisals zijn ongeveer 1,6; 1,2; 0,8; 0,1; 1,9; 3,0 en 0,8, dus moet `best` eindigen op plaats 5, de 3,0 van fell. Wanneer moet `best` blijven staan?",
            "`        if ___:`",
        ],
        why="`s[i] > s[best]` zet `best` alleen op een plaats met een grotere surprisal; bij een even grote blijft `best` bij de eerste.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_steps():
    mo.md(r"""
    ### Oefening 3. Drie zeldzame woorden

    Gebruik het verband tussen surprisal en leestijd.
    """)
    return


@app.cell(hide_code=True)
def choice_steps_cell():
    choice_steps = L.choice(
        "steps",
        question="Drie woorden hebben in de context de kansen 0,1, 0,01 en 0,001. Groeit de leestijd lineair met surprisal, hoe verhouden de leestijden zich dan?",
        options={
            "rare": "De laatste twee duren ongeveer even lang: beide zijn zeldzaam",
            "right": "Elk woord kost telkens dezelfde extra tijd meer dan het vorige",
            "hundred": "Het laatste duurt 100 keer zo lang als het eerste",
            "same": "Alle drie duren ongeveer even lang, want lezers vertragen alleen bij een volkomen onverwacht woord",
        },
        correct="right",
        why={
            "right": "Goed: de surprisals zijn ongeveer 2,3, 4,6 en 6,9 nats, telkens 2,3 meer, dus kost elk woord dezelfde extra tijd. Wat zou een woord met een kans van 0,0001 erbij doen?",
            "rare": "De surprisals zijn ongeveer 4,6 en 6,9 nats: even ver uit elkaar als 2,3 en 4,6. Volgt de leestijd de kans of de surprisal?",
            "hundred": "Een 100 keer zo kleine kans geeft geen 100 keer zo grote surprisal: min de log groeit met ongeveer 2,3 per factor 10. Hoe verhouden 2,3, 4,6 en 6,9 zich?",
            "same": "Smith en Levy vonden het effect over zes ordes van grootte in voorspelbaarheid, niet alleen bij de zeldzaamste woorden. Wat zijn de surprisals van de drie woorden?",
        },
    )
    choice_steps
    return (choice_steps,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Leren als een kind: core knowledge, Piaget en Vygotski](/course/open/cog-child-development?lang=nl) keken baby's langer naar iets onverwachts; lezers blijven langer hangen bij een onverwacht woord, en surprisal meet hoe onverwacht het woord is. Surprisal is de verrassing uit [Hoe goed is een language model?](/course/open/lm-nll?lang=nl), voor één woord in de context. In *Taal in het brein: Broca, Wernicke en het taalnetwerk* zie je welke delen van het brein dit werk doen, en wat er gebeurt als een van de delen beschadigd raakt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_steps, result_stumble, result_surprisals):
    L.wrap_up(result_surprisals, result_stumble, choice_steps)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
