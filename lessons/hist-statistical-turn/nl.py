# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les hist-statistical-turn. Route: course/route/lessen/mens.yaml. Checks, de zinnen en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hist-statistical-turn", "nl")
    C = L.checks   # de voorbeeldzinnen, de regel en de teller van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl) en [Een bigram-model door te tellen](/course/open/lm-bigram-counts?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_networks():
    quick_networks = L.choice(
        "quick-networks",
        question="In de jaren tachtig zetten de connectionisten iets anders in de plaats van met de hand geschreven regels. Wat?",
        options={
            "right": "Netwerken van eenvoudige eenheden, met weights geleerd uit voorbeelden",
            "logic": "Regels in logica, stap voor stap bewezen door de computer",
            "bigger": "Langere lijsten met regels, van meer experts",
            "brain": "Kopieën van echte hersenen, neuron voor neuron, gekweekt in een lab en uitgelezen door een computer",
        },
        correct="right",
        why={
            "right": "Dat is het connectionisme: kennis in de weights tussen eenvoudige eenheden, en leren door deze weights bij te stellen. In deze les verlaat AI de regels langs een tweede weg: tellen in data.",
            "logic": "Regels in logica hoorden bij de expertsystemen, en daar keerden de connectionisten zich juist van af. Waar bewaarde een netwerk de kennis? Zie [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl).",
            "bigger": "Meer regels maakten het knelpunt erger, want elke regel kwam nog steeds van een mens. Waar bewaarde een netwerk de kennis dan wel? Zie [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl).",
            "brain": "De connectionisten bouwden modellen met eenvoudige eenheden op computers; niemand kweekte hersenen. Wat leerden de netwerken, en waarvan? Zie [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl).",
        },
    )
    quick_networks
    return (quick_networks,)


@app.cell(hide_code=True)
def quick_check_bigram():
    quick_bigram = L.choice(
        "quick-bigram",
        question="In een tekst van 1000 letters komt de letter `q` 50 keer voor een andere letter, en in 30 van de 50 gevallen is de volgende letter een `u`. Welke kans geeft een bigram-model door te tellen aan `u` na `q`?",
        options={
            "count": "30",
            "flip": "50 / 30 ≈ 1,67",
            "right": "30 / 50 = 0,6",
            "all": "30 / 1000 = 0,03",
        },
        correct="right",
        why={
            "right": "De telling van het paar, gedeeld door de telling van alle paren die met `q` beginnen. In deze les tel je paren van woorden in plaats van letters.",
            "count": "30 is hoe vaak het paar langskwam, nog geen kans. Waardoor deel je, zodat alle kansen na `q` samen 1 zijn? Zie [Een bigram-model door te tellen](/course/open/lm-bigram-counts?lang=nl).",
            "flip": "Een kans is nooit groter dan 1. Welke telling komt boven de streep: het paar `qu`, of alle paren die met `q` beginnen? Zie [Een bigram-model door te tellen](/course/open/lm-bigram-counts?lang=nl).",
            "all": "Zo deel je door elke letter van de tekst, niet door de paren die met `q` beginnen. Welke letters kunnen direct na een `q` komen? Zie [Een bigram-model door te tellen](/course/open/lm-bigram-counts?lang=nl).",
        },
    )
    quick_bigram
    return (quick_bigram,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Niemand schreef de regels van een language model: het leerde uit een enorme hoeveelheid tekst welke woorden bij elkaar horen. Deze manier van AI bouwen is jonger dan je zou denken. Tot eind jaren tachtig draaide de meeste AI op met de hand geschreven regels. Toen begonnen systemen die in data telden de regels te verslaan, eerst bij spraak en bij vertalen, en deze systemen werden beter zodra er meer data kwam. In deze les los je één kleine taak op twee manieren op, met een regel en door te tellen, en zie je welke van de twee beter wordt als je voorbeelden toevoegt.

    **Een voorbeeld uit het dagelijks leven.** `then` of `than`? Na `taller` is het `than`, en na `and` is het `then`: makkelijke regels. Toch eindigt `see you later then` op `then`, en krijgt `later than usual` juist `than`. Iemand met veel Engels achter de kiezen weet het gewoon. Kan een computer het op dezelfde manier leren, door te lezen in plaats van uit regels?
    """)
    return


@app.cell(hide_code=True)
def predict_data():
    guess_data = L.guess(
        "more-data",
        question="In 2001 trainden Michele Banko en Eric Brill vier verschillende methoden om te kiezen tussen woorden die mensen door elkaar halen, zoals `then` en `than`. Elke methode kreeg steeds meer voorbeeldtekst, tot een miljard woorden toe. Wat zagen de twee onderzoekers?",
        options={
            "stop": "Elke methode werd na ongeveer tien miljoen woorden niet meer beter",
            "right": "Elke methode bleef beter worden, en meer tekst hielp meer dan een betere methode",
            "complex": "Alleen de ingewikkeldste methode bleef beter worden; de andere bleven op hetzelfde niveau",
            "worse": "De eenvoudigste methode werd slechter met meer tekst, omdat de methode zoveel voorbeelden niet uit elkaar kon houden, en de andere haalden de achterstand in",
        },
        reveal="**Elke methode bleef beter worden.** Bij een miljard woorden was geen van de curves afgevlakt, en meer tekst hielp meer dan overstappen op een andere methode. In oefening 2 zie je hetzelfde in het klein: je teller maakt minder fouten met elk voorbeeld erbij, en de regel van oefening 1 blijft gelijk.",
    )
    guess_data
    return (guess_data,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Regels lopen vast.** In *Expertsystemen en de bloeitijd van de jaren tachtig* kwamen de regels één voor één uit de hoofden van experts, en elk nieuw geval vroeg om een nieuwe regel. Taal maakte het nog moeilijker: bijna elke regel van de grammatica heeft uitzonderingen, en de uitzonderingen hebben weer eigen uitzonderingen.

        **Spraak tellen bij IBM.** Van 1972 tot 1993 leidde Frederick Jelinek de groep voor spraakherkenning bij IBM. De groep vroeg taalkundigen niet om regels, en behandelde het herkennen van spraak als een kwestie van kansen: welke woorden passen bij de klanken, en welke woorden volgen waarschijnlijk op elkaar? Deze kansen kwamen uit het tellen in veel tekst, ongeveer zoals jij paren van letters telde in [Een bigram-model door te tellen](/course/open/lm-bigram-counts?lang=nl). In 1984 had de groep Tangora gebouwd, een systeem dat gedicteerde woorden uittypte. Een uitspraak uit de jaren tachtig wordt vaak aan Jelinek toegeschreven: met elke taalkundige minder in de groep ging de spraakherkenner beter werken (de precieze woorden verschillen).

        **Vertalen uit paren van zinnen (1990).** Canada publiceert de debatten van het parlement, de Hansards, in het Engels en in het Frans, zin voor zin. In 1990 beschreven Peter Brown en zeven collega's bij IBM hoe een computer uit zulke paren van zinnen kan leren vertalen: tel welke woorden in de twee talen samengaan, zonder regels van de grammatica. Vanaf 2006 werkte de vertaaldienst van Google op dezelfde manier, met statistiek uit teksten in twee talen, tot de overstap naar neural networks in 2016.

        **Spamfilters tellen woorden.** In 1998 filterden Mehran Sahami en drie collega's ongewenste e-mail door te tellen hoe vaak elk woord voorkomt in spam en in gewone mail. In 2002 maakte Paul Graham het idee beroemd met een essay over spam: op de eigen mail van Graham liet het filter minder dan 5 op de 1000 spamberichten door, en zag het filter geen enkel gewoon bericht voor spam aan.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Meer data, betere systemen.** Een statistisch systeem wordt beter door meer data, niet door meer regels. Banko en Brill lieten het in 2001 zien, en in 2009 vatten drie onderzoekers bij Google, Alon Halevy, Peter Norvig en Fernando Pereira, het samen in één zin: *simple models and a lot of data trump more elaborate models based on less data*, eenvoudige modellen met veel data winnen van ingewikkeldere modellen met minder data. Deze verandering heet de **statistische wending**: vanaf eind jaren tachtig stapte AI over van met de hand geschreven regels op kansen uit data. Daarmee was het toneel klaar voor wat volgde: de netwerken van [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl) werden de beste manier om van al deze data te leren.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **statistische wending** | sta-TIS-tie-se WEN-ding | de omslag, vanaf eind jaren tachtig, van AI op basis van met de hand geschreven regels naar AI die kansen uit data leert | |
        | `(a, b) in counts` | | `True` als de dict `counts` het paar `(a, b)` als key heeft | `("and", "then") in counts` |
        """),
        L.watch_out("Tellen verving de regels, niet de mensen. Mensen kozen nog steeds de voorbeeldtekst, wat er geteld werd, en hoe de antwoorden beoordeeld werden."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Kiezen tussen `then` en `than` door te tellen:

    1. Verzamel voorbeeldzinnen waarin mensen de twee woorden goed gebruikten.
    2. Schrijf bij elk gat het woord voor het gat op, en het woord in het gat: een paar zoals `("taller", "than")`.
    3. Tel elk paar in een dict.
    4. Zoek bij een nieuw gat het woord voor het gat op: kwam `than` daarna vaker dan `then`? Kies dat woord.
    5. Tel de fouten op nieuwe zinnen, zinnen die niet bij de voorbeelden zaten. Voeg voorbeelden toe, en tel opnieuw.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel telt de paren van zeven gaten: bij elk gat het woord voor het gat en het woord in het gat. De cel telt op dezelfde manier als jij paren van letters telde in [Een bigram-model door te tellen](/course/open/lm-bigram-counts?lang=nl), en zoekt daarna één paar op. Voer de cel uit.
    """)
    return


@app.cell
def example_pairs():
    _pairs = [("taller", "than"), ("and", "then"), ("more", "than"), ("and", "then"),
              ("later", "then"), ("later", "than"), ("later", "then")]
    _counts = {}
    for _pair in _pairs:
        if _pair in _counts:
            _counts[_pair] = _counts[_pair] + 1
        else:
            _counts[_pair] = 1
    print(_counts)
    print(_counts[("later", "then")])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elk paar is een key van de dict, en de waarde is hoe vaak het paar langskwam: `later` kwam twee keer voor `then` en één keer voor `than`. Bij `see you later ___` kiest een teller met deze voorbeelden het woord `then`. Niemand vertelde de teller iets over `later`: de teller telde alleen. In oefening 1 schrijf je de regel, in oefening 2 de teller.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rule():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een regel met de hand

        `rule(before)` krijgt het woord voor het gat, en geeft `"than"` of `"then"` terug. De eerste twee `if`-regels geven `"than"` na `more` en na `less`. Vervang de `...` door de laatste twee letters van `before`, zodat de derde `if` `"than"` geeft na elk woord dat op `er` eindigt, zoals `taller` en `bigger`. Elk ander woord krijgt `"then"`.

        De check roept `rule("taller")` aan, en dat moet `"than"` geven, en `rule("and")`, en dat moet `"then"` geven. Daarna andere woorden.
        """),
        L.task("Schrijf de laatste twee letters van `before`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rule():
    box_rule = L.code_box("rule", lines=9)
    box_rule
    return (box_rule,)


@app.cell(hide_code=True)
def check_rule(box_rule):
    result_rule = L.check("rule", box_rule.value)
    result_rule
    return (result_rule,)


@app.cell(hide_code=True)
def hints_rule():
    L.hints(
        "rule",
        [
            "`before` is een string, en een slice van een string geeft een deel van de letters. De slice die je nodig hebt geeft de laatste twee, hoe lang het woord ook is.",
            "Een slice kan vanaf het eind tellen: met een negatief getal voor de dubbele punt en niets erna begint de slice zoveel letters van het eind af, en gaat de slice door tot het eind.",
            "`    if ___ == \"er\":`",
        ],
        why="`if before[-2:] == \"er\":` neemt de laatste twee letters van het woord: `\"er\"` bij `taller`, `\"ss\"` bij `less`. Het werkt voor een woord van elke lengte, en één regel dekt elk woord dat op `er` eindigt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_guess():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Tellen in plaats van regels

        `guess(before, counts)` kiest door te tellen. `counts` is een dict zoals in het uitgewerkte voorbeeld: bij elk paar van een woord en `then` of `than` hoe vaak het paar in de voorbeelden langskwam. `then_count` begint bij 0, en wordt hoe vaak `then` na `before` kwam; `than_count` doet hetzelfde voor `than`. Kwam een paar nooit langs, dan blijft de telling 0. Vervang de `...` door een test die waar is als `than` vaker na `before` kwam dan `then`. Zijn de twee tellingen gelijk, zoals bij een woord dat de teller nooit zag, dan geeft de functie `"then"` terug.

        De check roept `guess` aan met `"taller"`, `"and"`, `"later"` en `"purple"`, elke keer met de tellingen `{("taller", "than"): 2, ("and", "then"): 3, ("later", "then"): 2, ("later", "than"): 1}`. Dat moet `"than"`, `"then"`, `"then"` en `"then"` geven, want `purple` kwam nooit langs. Daarna andere tellingen.
        """),
        L.task("Schrijf de test die `\"than\"` kiest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_guess():
    box_guess = L.code_box("guess", lines=11)
    box_guess
    return (box_guess,)


@app.cell(hide_code=True)
def check_guess(box_guess):
    result_guess = L.check("guess", box_guess.value)
    result_guess
    return (result_guess,)


@app.cell(hide_code=True)
def hints_guess():
    L.hints(
        "guess",
        [
            "`than_count` is hoe vaak `than` in de voorbeelden na `before` kwam, en `then_count` hoe vaak `then` kwam. De functie moet alleen `\"than\"` teruggeven als `than` vaker kwam.",
            "Zijn beide tellingen 0, zoals bij een woord dat de teller nooit zag, dan moet de test onwaar zijn, zodat de functie doorgaat naar `return \"then\"`. Welke vergelijking van twee getallen is onwaar als de getallen gelijk zijn?",
            "`    if ___:`",
        ],
        why="`if than_count > then_count:` kiest het woord dat vaker na `before` kwam. Bij gelijke tellingen geeft de functie `\"then\"`, zoals bij een woord dat de teller nooit zag. De teller weet niets van `er`, en leert toch `taller than` uit de voorbeelden, en ook `later then`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_data():
    mo.md(r"""
    ### Oefening 3. Volg de data

    Een zin uit 2009.
    """)
    return


@app.cell(hide_code=True)
def choice_data_cell():
    choice_data = L.choice(
        "data",
        question="In 2009 schreven drie onderzoekers bij Google: *simple models and a lot of data trump more elaborate models based on less data*. Wat betekent dat voor een teller zoals de jouwe?",
        options={
            "rules": "Voeg een regel toe voor elk woord dat de teller fout heeft, zoals `later`",
            "right": "Geef de teller meer voorbeeldzinnen voordat je de methode slimmer maakt",
            "clever": "Maak de methode slimmer, want meer zinnen helpen na een tijdje niet meer",
            "less": "Geef de teller minder voorbeeldzinnen, zodat elke zin zwaarder telt, en laat de methode de rest zelf invullen",
        },
        correct="right",
        why={
            "right": "Meer voorbeelden brachten je teller voorbij de regel, van 7 fouten naar 1. Een slimmere methode kan nog steeds helpen, zoals bij `later`, waar het woord na het gat ertoe doet, en toch komen de data eerst.",
            "rules": "Dat is de oude weg: een nieuwe regel voor elk geval, met de hand geschreven. Wat maakte je teller beter in oefening 2?",
            "clever": "In het onderzoek van Banko en Brill bleef meer tekst helpen, tot een miljard woorden toe. Wat hielp je teller meer?",
            "less": "Met minder voorbeelden maakte je teller meer fouten, niet minder: de teller had minder woorden gezien. Wat zet de zin op de eerste plaats?",
        },
    )
    choice_data
    return (choice_data,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een bigram-model door te tellen](/course/open/lm-bigram-counts?lang=nl) telde je paren van letters om de volgende letter te voorspellen; in deze les kiezen paren van woorden tussen `then` en `than`, en hetzelfde soort tellen droeg vanaf eind jaren tachtig spraakherkenning, vertalen en spamfilters. In [Neural networks komen terug: Hopfield, PDP en de prijzen tientallen jaren later](/course/open/hist-connectionist-revival?lang=nl) zat de kennis in geleerde weights; hier zit de kennis in tellingen, en allebei komen uit data in plaats van uit regels met de hand. In de volgende les, *Hype, winters en bubbels*, bekijk je de golven van hoop en teleurstelling in deze hele geschiedenis.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_data, result_guess, result_rule):
    L.wrap_up(result_rule, result_guess, choice_data)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
