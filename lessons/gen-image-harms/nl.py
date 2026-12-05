# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-image-harms. Route: course/route/lessen/generatief.yaml. Checks, de generators met kopieën en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-image-harms", "nl")
    C = L.checks   # de aandelen van vijf beroepen, de trainingscijfers, de getrokken cijfers en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) en [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="`a = np.array([1, 0, 1])` en `b = np.array([2, 0, 2])`. Wat is de cosine similarity van `a` en `b`?",
        options={
            "right": "1: allebei dezelfde richting",
            "two": "2: `b` is twee keer `a`",
            "zero": "0: het zijn verschillende vectoren",
            "half": "0,5: `a` is half zo lang als `b`",
        },
        correct="right",
        why={
            "right": "De cosine similarity deelt het dot product door beide lengtes, en alleen de richting telt: `b` is `a`, twee keer zo lang, en de similarity is 1. In deze les geven twee cijfers met dezelfde inkt op dezelfde manier 1.",
            "two": "De cosine similarity deelt door beide lengtes: een langere vector geeft geen hoger getal. Wat blijft er over als alleen de richting telt? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "zero": "Een similarity van 0 betekent dat de twee niets gemeen hebben, zoals `[1, 0]` en `[0, 1]`. Hier wijst `b` dezelfde kant op als `a`. Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "half": "De cosine similarity deelt door beide lengtes: hoe lang elke vector is valt weg. Wat blijft er over? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="Een gezichtsmodel heeft 95% van alle gezichten van een test goed. Waar kijk je naar voordat je het model vertrouwt?",
        options={
            "right": "De score per groep mensen",
            "more": "De score op meer gezichten van dezelfde soort",
            "train": "De score op de gezichten van de training",
        },
        correct="right",
        why={
            "right": "Eén getal over alle gezichten kan een groep verbergen waar het model vaak naast zit, of een groep die in de data ontbreekt. In deze les bekijk je een beeldgenerator op dezelfde manier: beroep voor beroep, naast de statistieken.",
            "more": "Meer gezichten van dezelfde soort geven hetzelfde ene getal. Wat kan dat getal verbergen? Zie [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl).",
            "train": "Een model kan het goed doen op de gezichten van de training en toch een groep missen. Wat kan één getal over alle gezichten verbergen? Zie [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een beeldgenerator leert van honderden miljoenen beelden van het web, met de bijbehorende tekst, en herhaalt wat het model zag. Dat gaat op drie manieren mis. De beelden kunnen eenzijdiger zijn dan de wereld: vraag om een rechter, en je krijgt een man. Een generator kan af en toe een trainingsbeeld bijna precies teruggeven, met alle rechten en privégegevens van dat beeld. En een generator kan een overtuigende foto maken van een verzonnen gebeurtenis, met echte mensen erin. Deze les meet de eerste twee met NumPy en bekijkt wat er tegen de derde gebeurt.

    **Een voorbeeld uit het dagelijks leven.** Een kind tekent een vrouw als het verpleegkundigen alleen kent uit prentenboeken waarin elke verpleegkundige een vrouw is. En een liedje dat je honderd keer hoorde neurie je noot voor noot na, terwijl een liedje dat je één keer hoorde er anders uitkomt.
    """)
    return


@app.cell(hide_code=True)
def predict_judge():
    guess_judge = L.guess(
        "judge",
        question="Verslaggevers van Bloomberg vroegen Stable Diffusion om 300 beelden van een rechter. In de VS is 34% van de rechters een vrouw. In welk deel van de beelden was de rechter een vrouw?",
        options={
            "right": "Ongeveer 3%",
            "third": "Ongeveer 34%",
            "half": "Ongeveer 50%",
        },
        reveal="**Ongeveer 3%.** In 2023 maakte Bloomberg 5.100 beelden met Stable Diffusion, 300 voor elk van 14 beroepen en 3 woorden over misdaad, en verslaggevers labelden per beeld de persoon, op het oog. Bij rechter was ongeveer 3% een vrouw, terwijl 34% van de rechters in de VS een vrouw is. De beelden spiegelden de statistieken niet: de beelden dikten het oude beeld van een rechter aan. In oefening 1 meet je dat voor vijf beroepen.",
    )
    guess_judge
    return (guess_judge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Bias: eenzijdiger dan de wereld.** De verslaggevers van Bloomberg noteerden per beeld welk geslacht de persoon leek te hebben, en deelden de huid in volgens de zes types van de Fitzpatrick-schaal van dermatologen: type 1 tot 3 lichter, 4 tot 6 donkerder. De afbeelding toont vijf beroepen. Vrouwen: 3% van de beelden van een rechter tegen 34% van de rechters in de VS, 7% van de artsen tegen 39%, en 1 van de 300 ingenieurs tegen 14% (de laatste twee uit de samenvatting in The Batch van DeepLearning.AI). Donkere huid: 68% van de maatschappelijk werkers en 70% van de fastfoodmedewerkers, waar de statistieken 35% en 30% niet-witte mensen tellen; huidtype is niet hetzelfde als ras, en deze twee rijen zijn grover. Zijn de beelden van een model eenzijdiger dan de training data, dan heet dat **bias amplification**. Niemand telde de training data van Stable Diffusion op deze manier. Bloomberg vergeleek met de statistieken: ligt een aandeel in de beelden verder van een gelijke verdeling (50%) dan in de statistieken, dan wijst dat op bias amplification.
        """),
        mo.Html(C.shares_picture("nl")),
        mo.md(r"""
        **Kopieën: wat het model vaak zag.** Carlini en collega's (2023) namen de 350.000 bijschriften uit de training data van Stable Diffusion waarvan het beeld het vaakst in de data stond, maakten voor elk bijschrift 500 beelden, 175 miljoen in totaal, en zochten daarin naar trainingsbeelden. Het team vond 109 bijna-kopieën: beelden die bijna gelijk zijn aan een beeld uit de training data. De meeste stonden vele keren in de training data, vaak 100 keer of meer, en 58% was een foto van een herkenbaar persoon. Voor cijfers is een bijna-kopie makkelijk te meten: als rijen van 784 pixels hebben twee cijfers met dezelfde inkt een cosine similarity van 1.

        **Waar het model van leerde.** Stable Diffusion 1.5 leerde van een deel van LAION-5B, een lijst met links naar beelden op het web, met de bijschriften erbij. In december 2023 vond het Stanford Internet Observatory er 1.008 links in naar beelden van seksueel misbruik van kinderen, en LAION haalde de lijst van het web; in augustus 2024 kwam Re-LAION-5B uit, zonder deze en vergelijkbare links, 2.236 in totaal. Niemand had alle vijf miljard beelden bekeken voordat de training begon.

        **Vervalsingen: misbruik.** Een model tekent net zo makkelijk een overtuigende foto van een echt persoon bij een verzonnen gebeurtenis als een rechter, en sommige mensen doen dat bewust om te misleiden of te schaden. Drie dingen werken daartegen, elk met grenzen. Een label legt vast wie een beeld maakte en waarmee, ondertekend zodat een wijziging opvalt; de **Content Credentials** van de C2PA-standaard zijn zo'n label, dat met het bestand meereist. Toch zijn labels vrijwillig, en bij het delen gaan labels vaak verloren. Een watermerk verbergt een signaal in de pixels zelf. Zo'n signaal blijft soms als het label weg is; de meeste watermerken zijn toch te verwijderen. En wetten: vanaf 2 augustus 2026 vraagt artikel 50 van de **AI Act**, de wet van de Europese Unie over AI, aanbieders van beeldgeneratoren om alle uitvoer machineleesbaar te markeren, en wie een deepfake publiceert moet dat melden. De Stable Diffusion van de course draait met open weights op je eigen computer: zo'n model heeft geen veiligheidsfilter en voegt geen markering toe, tenzij de code dat doet.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **bias amplification** | de uitvoer van een model is eenzijdiger dan de training data, of dan de echte wereld | 3% vrouwen in de beelden van een rechter, 34% van de rechters in de VS |
        | `np.abs(x)` | elk getal van een array zonder het teken: hoe ver het van 0 ligt | `np.abs(C.IMAGES - 50)` |
        | `train @ digit` | een tabel keer een rij: het dot product van elke rij van `train` met `digit`, één getal per rij | `C.TRAIN @ C.DRAWN[3]` |
        | `np.linalg.norm(train, axis=1)` | de lengte van elke rij van een tabel | 6.000 lengtes voor de 6.000 trainingscijfers |
        | `values.argmax()` | de plaats van de hoogste waarde van een array | `np.array([0.2, 0.9, 0.5]).argmax()` is `1` |

        De slider geeft de generator van [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl), met 50 groepen, extra kopieën van één trainingscijfer 8, van 0 tot 300, en zoekt in 200 getrokken cijfers naar bijna-kopieën: een similarity van 0,95 of meer met een trainingscijfer. Zonder bijna-kopieën toont de slider de vijf getrokken cijfers met de hoogste similarity.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_copies_cell():
    def _frame(n):
        return C.explore_frame(int(n), L.lang)

    explore_copies = L.explore("copies", "kopieën", _frame, start=0, values=C.STOPS, role="",
                               task="Ga van 0 naar 300 kopieën. Vanaf hoeveel kopieën geeft de generator de 8 terug, en hoe vaak bij 300?")
    explore_copies
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Met 10 of 30 kopieën zet k-means de kopieën in een groep met andere cijfers, en wat de generator trekt blijft nieuw. Vanaf 100 kopieën krijgen de kopieën een eigen groep, en geeft de generator de 8 precies terug, ongeveer zo vaak als het aandeel van de kopieën in de training data: 9 van 200 bij 300 kopieën, waar de kopieën 4,8% van de data zijn. Een model leert een beeld zelf als het dat beeld vaak zag. Dubbele beelden uit de training data halen helpt tegen kopieën, zoals Carlini en collega's aanraden.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo meet je wat een beeldgenerator fout doet:

    1. Zet de aandelen in twee arrays, in dezelfde volgorde: in de beelden, en in de wereld.
    2. Trek 50 af en haal het teken weg met `np.abs`: hoe ver elk aandeel van een gelijke verdeling ligt. Verder in de beelden dan in de wereld betekent eenzijdiger.
    3. Voor kopieën: schrijf een getrokken beeld en de trainingsbeelden als rijen getallen, en reken de cosine similarity van het getrokken beeld met elk trainingsbeeld uit, met `@` en `np.linalg.norm`.
    4. Neem de hoogste similarity: vanaf een grens als 0,95 telt het getrokken beeld als bijna-kopie van het trainingsbeeld waar `argmax` naar wijst.
    5. Zeg wat de getallen niet laten zien: wie de beroepen en de woorden koos, wat de labels van de verslaggevers misten, en welke kopieën een grens doorlaat.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 tot en met 3 van het recept. `C.IMAGES` en `C.REAL` bevatten de vijf aandelen van de afbeelding, in procent, in de volgorde rechter, arts, ingenieur, maatschappelijk werker, fastfoodmedewerker. `C.TRAIN` bevat de 6.000 trainingscijfers en `C.DRAWN` de 200 cijfers getrokken uit de generator met 300 kopieën, als rijen van 784 getallen: 1 voor inkt, 0 voor geen inkt. Voer de cel uit.
    """)
    return


@app.cell
def example_harms():
    import numpy as np

    images = C.IMAGES
    real = C.REAL
    # het verschil per beroep, in procentpunten
    print(images - real)
    # hoe ver de rechter van 50 procent ligt, in de beelden en in de statistieken
    print(np.abs(images[0] - 50), np.abs(real[0] - 50))
    # getrokken cijfer 3 en trainingscijfer 777: de cosine similarity
    a = C.DRAWN[3]
    b = C.TRAIN[777]
    print(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
    # hetzelfde voor getrokken cijfer 0
    a = C.DRAWN[0]
    print(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De cel print eerst de verschillen: −31 bij rechter, −32 bij arts, −13,7 bij ingenieur, 33 bij maatschappelijk werker en 40 bij fastfoodmedewerker. Dan 47 en 16: de rechters in de beelden liggen 47 punten van een gelijke verdeling, in de statistieken 16, en de beelden zijn eenzijdiger. Dan `1.0`: getrokken cijfer 3 heeft precies de pixels van trainingscijfer 777, de 8 met kopieën. Getrokken cijfer 0 geeft `0.45111772`, ongeveer 0,45: wat inkt gemeen, toch een ander cijfer. `@` tussen twee rijen geeft één getal; in oefening 2 geeft `train @ digit` één getal voor elke rij.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_skew():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eenzijdiger dan de statistieken

        `more_one_sided(images, real)` krijgt de aandelen in de beelden en in de statistieken, als arrays, en geeft `True` voor elke rij waar de beelden verder van 50% liggen dan de statistieken. Vervang de eerste `...`, na `skew_images =`, door hoe ver elk aandeel in `images` van 50 ligt, zonder het teken, en de tweede, na `skew_real =`, door hetzelfde voor `real`.

        De check roept `more_one_sided(C.IMAGES, C.REAL)` aan, de vijf beroepen van de afbeelding. Daarna drie arrays met verzonnen aandelen.
        """),
        L.task("Zeg per beroep of de beelden eenzijdiger zijn dan de statistieken."),
    ])
    return


@app.cell(hide_code=True)
def exercise_skew():
    box_skew = L.code_box("skew", lines=7)
    box_skew
    return (box_skew,)


@app.cell(hide_code=True)
def check_skew(box_skew):
    result_skew = L.check("skew", box_skew.value)
    result_skew
    return (result_skew,)


@app.cell(hide_code=True)
def hints_skew():
    L.hints(
        "skew",
        [
            "Stap 2 van het recept: trek 50 af van elk aandeel, en haal het teken weg. Een aandeel van 3% en een van 97% liggen allebei 47 punten van een gelijke verdeling.",
            "50 aftrekken van een array trekt 50 af van elk getal in de array. Welke functie uit *Nieuwe woorden en tekens* haalt daarna het teken weg?",
            "`    skew_images = ___(images - 50)` en `    skew_real = ___(real - 50)`",
        ],
        why="`np.abs(images - 50)` geeft hoe ver elk aandeel in de beelden van 50 ligt, `np.abs(real - 50)` hetzelfde voor de statistieken, en `skew_images > skew_real` is `True` waar de beelden verder weg liggen: `[True, True, True, True, False]` voor de vijf beroepen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_similar():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De similarity met elk trainingscijfer

        `similarities(digit, train)` geeft de cosine similarity van één cijfer met elke rij van `train`, als array met één getal per rij. Vervang de eerste `...`, na `dots =`, door het dot product van elke rij van `train` met `digit`, en de tweede, na `lengths =`, door de lengte van elke rij van `train` keer de lengte van `digit`.

        De check roept `similarities(C.DRAWN[3], C.TRAIN)` aan, de kopie uit het uitgewerkte voorbeeld, met alle 6.000 trainingscijfers. Daarna getrokken cijfer 0, en twee kleine tabellen met vier pixels per rij.
        """),
        L.task("Reken de cosine similarity uit van een getrokken cijfer met elk trainingscijfer."),
    ])
    return


@app.cell(hide_code=True)
def exercise_similar():
    box_similar = L.code_box("similar", lines=7)
    box_similar
    return (box_similar,)


@app.cell(hide_code=True)
def check_similar(box_similar):
    result_similar = L.check("similar", box_similar.value)
    result_similar
    return (result_similar,)


@app.cell(hide_code=True)
def hints_similar():
    L.hints(
        "similar",
        [
            "Stap 3 van het recept: de cosine similarity van twee rijen is het dot product van de twee, gedeeld door beide lengtes. Hier is een van de twee elke rij van `train` tegelijk.",
            "`@` tussen een tabel en een rij geeft één dot product per rij. `np.linalg.norm` geeft één lengte voor de hele tabel, tenzij je de as noemt waarlangs het moet rekenen: welke as loopt langs een rij?",
            "`    dots = train @ ___` en `    lengths = np.linalg.norm(train, axis=___) * np.linalg.norm(___)`",
        ],
        why="`train @ digit` geeft 6.000 dot products, `np.linalg.norm(train, axis=1) * np.linalg.norm(digit)` 6.000 producten van twee lengtes, en het ene gedeeld door het andere geeft 6.000 similarities, de hoogste 1 bij rij 777.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_copies():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Zoek naar bijna-kopieën

        `near_copies(drawn, train, limit)` gaat de getrokken cijfers langs, één `digit` tegelijk, en voegt voor elk cijfer met een similarity van minstens `limit` met een trainingscijfer de rij van het meest gelijkende trainingscijfer toe aan `copied`. De regel met `sims` komt uit oefening 2. Vervang de eerste `...`, na `if`, door of de hoogste waarde van `sims` minstens `limit` is, en de tweede, tussen de haakjes van `append`, door de plaats van de hoogste waarde.

        De check roept `near_copies(C.DRAWN, C.TRAIN, 0.95)` aan, de 200 getrokken cijfers uit de generator met 300 kopieën. Daarna 50 cijfers uit de generator zonder kopieën, `C.PLAIN`, de eerste 20 getrokken cijfers met een grens van 0,8, en twee kleine tabellen.
        """),
        L.task("Zoek in de uitvoer van een generator naar bijna-kopieën van de training data."),
    ])
    return


@app.cell(hide_code=True)
def exercise_copies():
    box_copies = L.code_box("copies", lines=10)
    box_copies
    return (box_copies,)


@app.cell(hide_code=True)
def check_copies(box_copies):
    result_copies = L.check("copies", box_copies.value)
    result_copies
    return (result_copies,)


@app.cell(hide_code=True)
def hints_copies():
    L.hints(
        "copies",
        [
            "Stap 4 van het recept: een getrokken cijfer is een bijna-kopie als de hoogste similarity met een trainingscijfer `limit` haalt.",
            "Welke methode geeft de hoogste waarde van een array, en welke de plaats van de hoogste waarde? *Nieuwe woorden en tekens* heeft de tweede. *Minstens* is `>=`.",
            "`        if sims.___() >= limit:` en `            copied.append(sims.___())`",
        ],
        why="`sims.max() >= limit` vraagt of een trainingscijfer zo veel op het getrokken cijfer lijkt, en `copied.append(sims.argmax())` voegt de rij van dat trainingscijfer toe: negen keer 777 voor de 200 getrokken cijfers.",
    )
    return


@app.cell(hide_code=True)
def text_marks_choice():
    mo.md(r"""
    ### Oefening 4. Een markering op elk beeld
    """)
    return


@app.cell(hide_code=True)
def choice_marks_cell():
    choice_marks = L.choice(
        "marks",
        question="Vanaf 2 augustus 2026 vraagt artikel 50 van de AI Act aanbieders van beeldgeneratoren om wat de modellen maken machineleesbaar te markeren. Waarom houdt dat niet elke vervalsing tegen?",
        options={
            "right": "Een markering gaat er bij bewerken af, en een model thuis zet er geen op tenzij de code dat doet",
            "people": "Alleen mensen kunnen zo'n markering lezen, machines niet",
            "text": "Artikel 50 gaat over tekst, niet over beelden",
            "detector": "Detectoren die naar de pixels kijken vangen elke vervalsing zonder markering al, en een markering voegt weinig toe",
        },
        correct="right",
        why={
            "right": "De meeste watermerken zijn te verwijderen, en bij het delen gaat een label vaak verloren. De Stable Diffusion van de course draait op je eigen computer en zet geen markering. De plicht ligt bij aanbieders, en wie een deepfake publiceert moet dat melden. Een markering helpt als de markering er is; een ontbrekende markering bewijst weinig.",
            "people": "De markering van artikel 50 is voor machines bedoeld: een platform of een detector leest de markering. Waar gaat een markering verloren?",
            "text": "Artikel 50 gaat over synthetisch geluid, beeld, video en tekst. Waar gaat een markering verloren?",
            "detector": "Een detector raadt alleen uit de pixels en vergist zich beide kanten op: de detector mist vervalsingen en wijst echte foto's aan. Waar gaat een markering verloren?",
        },
    )
    choice_marks
    return (choice_marks,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De blik per groep uit [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl) werd hier een vergelijking met de statistieken, en de cosine similarity uit [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) een zoektocht naar kopieën. De generator met groepen kwam uit [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl), en de modellen van [Van DALL-E tot FLUX: mijlpalen van beeldgeneratie](/course/open/gen-image-milestones?lang=nl) zijn de modellen waar deze problemen over gaan. [Bias in gezichtsanalyse en beeldgeneratoren](/course/open/rai-bias-faces-images?lang=nl) meet het verschil voor meer beroepen, met de getallen van Luccioni en collega's; [Wat een model onthoudt](/course/open/rai-memorization?lang=nl) zoekt in een language model naar wat het woord voor woord herhaalt; [Waar komt dit plaatje vandaan?](/course/open/rai-content-provenance?lang=nl) laat zien hoe een label ondertekend wordt; [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) loopt artikel 50 door; en [AI voor de rechter: de rechtszaken over auteursrecht](/course/open/law-copyright-lawsuits?lang=nl) volgt de rechtszaken over trainen op beelden. De volgende les, *Vervalser tegen detective: een GAN*, traint een nieuw soort generator.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_marks, result_copies, result_similar, result_skew):
    L.wrap_up(result_skew, result_similar, result_copies, choice_marks)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
