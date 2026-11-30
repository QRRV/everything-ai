# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-lovelace-objection. Route: course/route/lessen/mens.yaml. Checks, de tekst van het model en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-lovelace-objection", "nl")
    C = L.checks   # de tekst van het model, de toneelstukken en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl), en een over [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_lovelace_test():
    quick_lovelace_test = L.choice(
        "quick-lovelace",
        question="De Lovelacetest uit 2001 is genoemd naar Ada Lovelace. Wat vraagt deze test van een machine?",
        options={
            "fool": "Een beoordelaar foppen in een chat van vijf minuten",
            "right": "Iets maken wat de makers niet kunnen verklaren",
            "see": "Zien en handelen in de wereld, naast chatten",
            "captcha": "Een website laten zien dat de machine een computer is en geen mens",
        },
        correct="right",
        why={
            "right": "De Lovelacetest van Selmer Bringsjord, Paul Bello en David Ferrucci vraagt een machine om iets wat de makers niet kunnen verklaren. De test maakt van het bezwaar uit deze les een proef: volgens Lovelace brengt een machine niets voort.",
            "fool": "Dat is het spel van Turing zelf, het imitatiespel. Wat vroeg de test die naar Lovelace is genoemd? Zie [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl).",
            "see": "Dat is de Totale Turingtest van Stevan Harnad. Wat vroeg de test die naar Lovelace is genoemd? Zie [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl).",
            "captcha": "Een CAPTCHA vraagt het omgekeerde: of jij een mens bent. Wat vroeg de test die naar Lovelace is genoemd? Zie [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl).",
        },
    )
    quick_lovelace_test
    return (quick_lovelace_test,)


@app.cell(hide_code=True)
def quick_check_sampling():
    quick_sampling = L.choice(
        "quick-sampling",
        question="Het bigram-model trekt het volgende teken met `rng.choice(len(chars), p=P[i])`, waarbij rij `i` van `P` de kansen na het laatste teken bevat. Welke tekens kan het model als volgende schrijven?",
        options={
            "any": "Elk van de 65 tekens, allemaal even waarschijnlijk",
            "most": "Alleen het waarschijnlijkste teken van de rij",
            "new": "Vooral tekens die er nooit op volgden, zodat de tekst nieuw wordt",
            "right": "Alleen tekens die er ergens in de toneelstukken op volgden",
        },
        correct="right",
        why={
            "right": "Volgde een teken in de toneelstukken nooit op het laatste teken, dan heeft het teken een telling van 0, dus een kans van 0, en `rng.choice` trekt het nooit. Dus komt elk paar tekens dat het model schrijft uit de toneelstukken: in deze les bekijk je wat dat betekent voor langere stukjes.",
            "any": "`p=P[i]` geeft elk teken de kans uit de rij: sommige tekens zijn waarschijnlijk, veel hebben kans 0. Welke tekens kan het model dan trekken? Zie [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).",
            "most": "Dat is greedy decoding, met `np.argmax(P[i])`; `rng.choice` trekt met de kansen van de rij. Welke tekens hebben een kans boven 0? Zie [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).",
            "new": "Kwam een paar in de toneelstukken nooit voor, dan heeft het paar een telling van 0, en dus een kans van 0. Kan `rng.choice` zo'n paar trekken? Zie [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl).",
        },
    )
    quick_sampling
    return (quick_sampling,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een language model schrijft tekst die niemand eerder schreef. Maakt het model dan iets nieuws, of husselt het alleen wat het meekreeg? Ada Lovelace schreef in 1843 al over deze vraag, naar aanleiding van het ontwerp van Charles Babbage voor een rekenmachine, en Alan Turing gaf in 1950 antwoord. In deze les stel je het bigram-model uit je project op de proef: je telt hoeveel van wat het model schrijft nieuw is.

    **Een voorbeeld uit het dagelijks leven.** In een caleidoscoop zitten een handvol gekleurde glasscherfjes en twee of drie spiegels, verder niets. Draai eraan, en je ziet een patroon dat je hoogstwaarschijnlijk nooit eerder zag. Alles in het patroon stopte de maker erin, en toch heeft niemand juist dit patroon bedacht.
    """)
    return


@app.cell(hide_code=True)
def predict_pieces():
    guess_pieces = L.guess(
        "pieces",
        question="Met seed 1843 schreef het bigram-model van de course 80 tekens. Elk paar tekens daarin komt uit de toneelstukken. Hoeveel van de 73 stukjes van 8 tekens staan ergens in de toneelstukken?",
        options={
            "all": "Alle 73, want elk paar tekens erin komt uit de toneelstukken",
            "half": "Ongeveer de helft, net als bij een munt",
            "right": "Geen van de 73: elk stukje van 8 tekens is nieuw",
            "few": "De meeste, op een paar verzonnen namen na",
        },
        reveal="**Geen van de 73: elk stukje van 8 tekens is nieuw.** De paren zijn allemaal oud, en de losse tekens ook, maar van de 78 stukjes van 3 tekens zijn er al 9 nieuw, en vanaf 8 tekens is elk stukje nieuw. Het model plakt oude paren aan elkaar tot nieuwe reeksen.",
    )
    guess_pieces
    return (guess_pieces,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Het bezwaar van Lovelace.** In 1843 vertaalde Ada Lovelace een stuk van Luigi Menabrea over de Analytical Engine van Charles Babbage uit het Frans in het Engels, met eigen aantekeningen erbij, ondertekend met A. A. L. In Note A schreef Lovelace dat de machine ingewikkelde muziek van elke lengte zou kunnen componeren, mits de verhoudingen tussen tonen zich in de taal van de machine lieten uitdrukken. In Note G waarschuwde Lovelace voor overdreven ideeën over de machine: de Analytical Engine maakt geen enkele aanspraak op het *bedenken* van iets; de machine kan alles doen waarvan wij weten hoe we het moeten opdragen. De nadruk op het woord is van Lovelace zelf.

        **Het antwoord van Turing.** In 1950 gaf Turing het bezwaar een eigen paragraaf in "Computing Machinery and Intelligence", onder de naam "Lady Lovelace's Objection". Turing antwoordde eerst met een oud gezegde op de variant dat een machine nooit iets echt nieuws kan doen: er is niets nieuws onder de zon. Een betere variant vond Turing in de bewering dat een machine ons nooit kan verrassen, en daar antwoordde Turing rechtstreeks op: machines verrassen mij heel vaak. Verrassingen komen volgens Turing doordat niemand alle gevolgen uitwerkt van wat bekend is. Het is een denkfout om aan te nemen dat alle gevolgen van een feit meteen opkomen zodra iemand het feit hoort.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Oude paren, nieuwe woorden.** Het bigram-model uit [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl) kan alleen doen wat de tabel opdraagt: na elk teken trekt het model het volgende met de kansen uit de tabel, en een paar zonder voorbeeld in de toneelstukken heeft kans 0. Dus is elk paar dat het model schrijft oud. Toch schreef het model met seed 1843 Yorckeit, een woord dat in geen van de toneelstukken staat. De grootte van de stukjes bepaalt of een tekst nieuw is: de paren zijn oud, de woorden en de regels nieuw.

        **Nieuw, verrassend, waardevol.** Is nieuw genoeg? De onderzoeker Margaret Boden omschrijft creativiteit als het vermogen om te komen met ideeën of werken met drie eigenschappen: nieuw, verrassend en waardevol. Boden onderscheidt twee soorten nieuw: een idee is P-creatief als het nieuw is voor wie het bedenkt, en H-creatief als niemand het voor zover bekend ooit eerder had. Eén manier om er te komen is volgens Boden ongewone combinaties maken van bekende ideeën. Het bigram-model maakt zulke combinaties van paren tekens, maar zonder enig idee van welke combinaties waardevol zijn.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **bezwaar van Lovelace** | be-ZWAAR van LUV-lees | het bezwaar dat een machine alleen kan doen wat wij opdragen, en daardoor nooit iets echt nieuws kan maken; het bezwaar gaat terug op Ada Lovelace (1843), en Turing ging er in 1950 op in | `C.new_share(C.SAMPLE, C.plays(), 8)` |
        """),
        L.watch_out("Turing vatte het bezwaar later samen als: de machine kan alleen doen wat wij opdragen. In een voetnoot voegde Turing eraan toe dat in de eigen woorden van Lovelace het woord 'alleen' niet voorkomt. Lovelace schreef wat de machine kan, niet dat de machine niets anders kan."),
        L.watch_out("Verrassing is in deze les het gewone woord: iets wat je niet verwachtte. De informatietheorie gebruikt hetzelfde woord voor een getal, min de log van een kans; dat is een ander idee."),
        L.watch_out("De tekst van de toneelstukken in de course is ongeveer 1,1 MB en bevat niet alles van Shakespeare. Een woord kan nieuw zijn voor deze tekst en toch voorkomen in een toneelstuk buiten het bestand."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Controleer hoe nieuw een tekst is:

    1. Kies een lengte `n` voor de stukjes.
    2. Neem elk stukje van `n` tekens uit de tekst, één vanaf elke plaats.
    3. Tel de stukjes die nergens in de trainingstekst staan.
    4. Deel door het aantal stukjes: het aandeel nieuwe stukjes. Doe hetzelfde bij meerdere lengtes, en voor de woorden van de tekst.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.SAMPLE` bevat de 80 tekens die het bigram-model van de course vanaf `T` schreef met seed 1843, en `C.plays()` geeft de tekst van de toneelstukken waarvan het model leerde. Met twee strings vertelt `in` of de eerste ergens in de tweede voorkomt. Voer de cel uit.
    """)
    return


@app.cell
def example_york():
    print(C.SAMPLE)
    _plays = C.plays()
    print("York" in _plays, "Yorck" in _plays, "Yorckeit" in _plays)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    York staat in de toneelstukken, Yorck en Yorckeit niet, terwijl elk paar daarin er wel in staat: Yo, or, rc, ck, ke, ei en it. In Oefening 1 tel je dit voor elk stukje van een tekst; in Oefening 2 doe je het voor de woorden.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_new_share():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoe nieuw zijn de stukjes?

        `new_share(text, training, n)` geeft het aandeel van de stukjes van `n` tekens uit `text` dat nergens in `training` staat. `new` en `total` beginnen bij 0; de `for`-loop gaat langs elke plaats `i` waar nog een stukje van `n` tekens past, `range(len(text) - n + 1)`. `piece not in training` is `True` als `piece` nergens in `training` voorkomt. Aan het eind is `new / total` het aandeel. Vervang de `...` door het stukje van `n` tekens uit `text` dat bij `i` begint.

        De check roept `new_share("chats", "the cat sat", 2)` aan, wat `0.75` moet geven: van `ch`, `ha`, `at` en `ts` staat alleen `at` in `the cat sat`. En `new_share("chats", "the cat sat", 1)`, wat `0.0` moet geven. Daarna andere teksten. De afbeelding toont je aandeel voor de 80 tekens van het model, vergeleken met de toneelstukken, bij stukjes van 1 tot en met 10 tekens.
        """),
        L.task("Neem het stukje van `n` tekens dat bij `i` begint."),
    ])
    return


@app.cell(hide_code=True)
def exercise_new_share():
    box_new_share = L.code_box("new_share", lines=10)
    box_new_share
    return (box_new_share,)


@app.cell(hide_code=True)
def check_new_share(box_new_share):
    result_new_share = L.check("new_share", box_new_share.value)
    result_new_share
    return (result_new_share,)


@app.cell(hide_code=True)
def hints_new_share():
    L.hints(
        "new_share",
        [
            "`piece` hoort `n` tekens van `text` te bevatten, vanaf plaats `i`. Een slice `text[a:b]` geeft de tekens vanaf plaats `a` tot, maar zonder, `b`. Welke `a` en welke `b` geven `n` tekens vanaf `i`?",
            "Reken een klein geval uit: in `chats` is het stukje van 2 tekens op plaats 1 gelijk aan `ha`. Welke slice van `chats` geeft deze 2 tekens?",
            "`        piece = ___`",
        ],
        why="`text[i:i + n]` neemt de `n` tekens vanaf `i`. Van de 80 tekens van het model is geen enkel stukje van 1 of 2 tekens nieuw, 9 van de 78 stukjes van 3 tekens wel, en vanaf 8 tekens elk stukje: de paren zijn oud, de langere stukjes nieuw.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_new_words():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke woorden zijn nieuw?

        `new_words(words, known)` krijgt `words`, een lijst woorden, en `known`, een verzameling woorden, zoals elk woord uit de toneelstukken. `new` begint als een lege lijst; de `for`-loop gaat met `word` door `words`, en `new.append(word)` voegt een woord toe aan `new`. Vervang de `...` door de voorwaarde voor een nieuw woord.

        De check roept `new_words(["the", "cat", "zorp", "sat"], {"cat", "on", "sat", "the"})` aan, wat `["zorp"]` moet geven, en `new_words(["blim", "the", "blim"], {"the"})`, wat `["blim", "blim"]` moet geven: komt een nieuw woord twee keer langs, dan telt het woord twee keer. Daarna andere woorden. De afbeelding toont de 15 woorden van de tekst van het model, uit `C.words(C.SAMPLE)`, met de woorden die je functie nieuw noemt, vergeleken met de woorden van de toneelstukken.
        """),
        L.task("Bewaar de woorden die niet in de verzameling bekende woorden staan."),
    ])
    return


@app.cell(hide_code=True)
def exercise_new_words():
    box_new_words = L.code_box("new_words", lines=7)
    box_new_words
    return (box_new_words,)


@app.cell(hide_code=True)
def check_new_words(box_new_words):
    result_new_words = L.check("new_words", box_new_words.value)
    result_new_words
    return (result_new_words,)


@app.cell(hide_code=True)
def hints_new_words():
    L.hints(
        "new_words",
        [
            "`word` is een woord uit `words`, en `known` bevat de woorden die niet nieuw zijn. `in` vertelt of een waarde in een verzameling zit, en `not in` geeft het omgekeerde. Welke van de twee schrijf je na `if`, en tussen welke twee namen?",
            "Reken `new_words([\"blim\", \"the\", \"blim\"], {\"the\"})` uit: welke van de drie woorden ontbreken in `{\"the\"}`? Houd elk ervan over, ook de tweede `blim`.",
            "`        if ___:`",
        ],
        why="`word not in known` bewaart de woorden die de toneelstukken nooit gebruiken. Van de 15 woorden van de tekst van het model zijn er 8 nieuw: somel, hi, pon, yorckeit, phase, leild, hororshthurstr en orisonor.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_creative():
    mo.md(r"""
    ### Oefening 3. Is nieuw genoeg?

    Je functies laten zien dat het model nieuwe woorden schrijft: woorden die niemand eerder schreef. Een andere vraag is of dat creatief is.
    """)
    return


@app.cell(hide_code=True)
def choice_creative_cell():
    choice_creative = L.choice(
        "creative",
        question="Met seed 1843 schreef het model 8 woorden die nergens in de toneelstukken staan, zoals yorckeit. Is dat creatief, volgens de omschrijving van Margaret Boden?",
        options={
            "right": "Niet vanzelf: de woorden zijn nieuw, maar creatief vraagt ook om verrassend en waardevol",
            "copy": "Nee: de woorden komen uit de toneelstukken, dus is er niets nieuw aan",
            "yes": "Ja: alles wat niemand eerder schreef, is per definitie creatief",
            "disobey": "Nee: volgens de omschrijving van Boden zelf kan alleen een machine creatief zijn als de machine niet naar de makers luistert",
        },
        correct="right",
        why={
            "right": "Boden noemt iets creatief als het nieuw, verrassend en waardevol is. De woorden zijn nieuw voor de toneelstukken, en misschien verrassend, maar zonder betekenis, dus zijn de woorden nauwelijks waardevol. Het bigram-model combineert bekende paren tot onbekende woorden, zonder enig idee van welke woorden het bewaren waard zijn.",
            "copy": "Je `new_words` vond 8 woorden die in geen van de toneelstukken staan, terwijl elk paar tekens erin er wel in staat. Is een woord nieuw als de paren oud zijn?",
            "yes": "Boden noemt drie dingen die een creatief idee heeft. Is nieuw het enige?",
            "disobey": "De omschrijving van Boden zegt niets over gehoorzamen of niet. Welke drie dingen vraagt de omschrijving van een creatief idee?",
        },
    )
    choice_creative
    return (choice_creative,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Voorbij het imitatiespel: Blockhead, CAPTCHA's en de Lovelacetest](/course/open/phil-turing-test-variants?lang=nl) leerde je de Lovelacetest kennen, een proef op basis van dit bezwaar; in deze les las je het bezwaar zelf en het antwoord van Turing. Met het bigram-model uit [Sampling: laat het model schrijven](/course/open/lm-sampling?lang=nl) zag je dat een machine die alleen doet wat de tabel opdraagt, toch nieuwe woorden schrijft: woorden die niemand eerder schreef. In *Hoe krijgen symbolen betekenis? Symbol grounding* bekijk je de volgende vraag: wat de woorden van een machine voor de machine zelf betekenen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_creative, result_new_share, result_new_words):
    L.wrap_up(result_new_share, result_new_words, choice_creative)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
