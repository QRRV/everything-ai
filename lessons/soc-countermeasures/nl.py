# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-countermeasures. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-countermeasures", "nl")
    C = L.checks   # side_share, bridged en saved, de verzonnen beoordelingen en reposts, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_astroturfing():
    quick_astroturfing = L.choice(
        "quick-astroturfing",
        question="Franziska Keller en anderen bestudeerden de 702 accounts van een geheime campagne tijdens de verkiezing van 2012 in Zuid-Korea. Waardoor viel de campagne door de mand?",
        options={
            "profile": "De profielfoto's van de accounts",
            "bots": "Bijna alle accounts waren bots, met elke paar seconden een post",
            "right": "De sporen van coördinatie, zoals dezelfde tweet van twee accounts binnen één minuut",
            "ads": "De advertenties: elke advertentie op Twitter noemde de inlichtingendienst als koper, met het bestede bedrag, en iedereen kon de campagne opzoeken",
        },
        correct="right",
        why={
            "right": "Goed: elk account apart zag er gewoon uit, en het netwerk verraadde zichzelf. Wat helpt mensen bij het lezen van de posts van zo'n campagne?",
            "profile": "Het onderzoek keek naar wat de accounts samen deden, niet naar elk profiel apart. Welke sporen liet het netwerk achter? Zie [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl).",
            "bots": "Slechts 94 van de 702 accounts zouden als sterk geautomatiseerd zijn aangemerkt; mensen bedienden de meeste accounts. Waardoor viel het netwerk op? Zie [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl).",
            "ads": "De campagne verborg wie erachter zat; de accounts deden zich voor als gewone burgers. Waardoor viel het netwerk op? Zie [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl).",
        },
    )
    quick_astroturfing
    return (quick_astroturfing,)


@app.cell(hide_code=True)
def quick_check_nunique():
    quick_nunique = L.choice(
        "quick-nunique",
        question="`posts` is een tabel met posts, met de kolommen `account` en `text`. Wat geeft `posts.groupby(\"text\")[\"account\"].nunique()`?",
        options={
            "rows": "Het aantal rijen van de tabel",
            "right": "Voor elke tekst het aantal verschillende accounts dat de tekst postte",
            "posts": "Voor elke tekst het aantal posts, waarbij een account met twee posts van de tekst twee keer telt",
            "names": "Voor elke tekst de namen van de accounts met een post van de tekst, van A tot Z en elke naam één keer, zoals een ledenlijst de namen zou tonen",
        },
        correct="right",
        why={
            "right": "Goed: `.nunique()` telt elk account één keer per tekst. Hoe reken je per note uit welk aandeel van de beoordelaars van één kant de note nuttig vond?",
            "rows": "`len(posts)` geeft het aantal rijen; `groupby(\"text\")` verdeelt de posts eerst per tekst. Hoeveel getallen krijg je dan? Zie [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl).",
            "posts": "Posts per tekst tellen doet `.count()`; `.nunique()` telt elk account één keer. Wat geeft dat per tekst? Zie [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl).",
            "names": "`.nunique()` geeft een getal per groep, geen namen. Welk getal? Zie [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl).",
        },
    )
    quick_nunique
    return (quick_nunique,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl) deden campagnes met veel accounts alsof er steun was, en vond een test de teksten met posts van veel accounts binnen een paar minuten. Een campagne vinden is één ding; wat helpt de mensen die de posts tegenkomen? In deze les zie je drie geteste antwoorden: mensen vooraf waarschuwen voor een truc, notes van lezers onder een post, en gesprekken met een large language model. Daarna schrijf je de regel achter zulke notes: een note verschijnt alleen als beoordelaars met meestal tegengestelde meningen de note allebei nuttig vinden.

    **Een voorbeeld uit het dagelijks leven.** Iemand vertelt je voor de feestdagen dat oplichters bellen en zich voordoen als je bank, en dat oplichters je altijd opjagen. Bij zo'n telefoontje herken je de truc meteen, ook al zei niemand wat de beller zou zeggen.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_notes = L.guess(
        "notes",
        question="Onderzoekers volgden 40.000 posts op X met een voorgestelde note van lezers. Na het verschijnen van een note onder een post daalden de reposts gemiddeld met 46%. Met hoeveel daalden de reposts over het hele leven van een post? Antwoord voordat je verder leest.",
        options={
            "n46": "Ook met ongeveer 46%",
            "n30": "Met ongeveer 30%",
            "right": "Met ongeveer 12%",
            "n0": "Helemaal niet",
        },
        reveal="**Met ongeveer 12%.** In het onderzoek van Isaac Slaughter en anderen daalden over het hele leven van een post de reposts met 12%, de likes met 13%, de antwoorden met 7% en de weergaven met 6%. De meeste reposts kwamen voordat de note verscheen, en notes na ongeveer 48 uur hadden bijna geen effect. Een note helpt, alleen voor wat erna komt.",
    )
    guess_notes
    return (guess_notes,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vooraf en achteraf.** Op een onjuiste bewering kun je reageren nadat mensen de bewering tegenkwamen, met een factcheck of een correctie: dat heet debunking. Of je waarschuwt mensen vooraf. Beide zijn getest, in het lab en op echte platforms.

        **Prebunking.** **Prebunking** waarschuwt mensen voor een manipulatietechniek voordat mensen de techniek tegenkomen, zoals een vaccin het lichaam een zwakke vorm van een virus laat zien. Het leert de truc, niet de feiten van één bewering. Jon Roozenbeek, Sander van der Linden en anderen maakten filmpjes van 90 seconden over technieken zoals het aanwijzen van een zondebok en opzettelijke onsamenhangendheid. Zes eerste experimenten hadden samen 6.464 deelnemers. Daarna liet Google Jigsaw in een veldtest ongeveer 5,4 miljoen Amerikaanse gebruikers van YouTube een filmpje zien; in totaal beantwoordden 22.632 gebruikers een vraag. Kijkers herkenden de technieken gemiddeld 5% beter: een klein effect per persoon, en goedkoop voor miljoenen mensen.

        **Debunking met AI.** Thomas Costello, Gordon Pennycook en David Rand lieten een large language model persoonlijke gesprekken met bewijs voeren met meer dan 2.000 mensen die in een complottheorie geloofden. Het model ging in op de redenen van elke persoon. De gesprekken duurden gemiddeld 8,4 minuten en verlaagden het geloof in een gekozen complottheorie met ongeveer 20%, en het effect hield minstens twee maanden aan.

        **Community notes.** **Community notes** zijn korte notes van lezers onder een post, voor extra context, zoals de echte datum van een foto. Andere lezers beoordelen of een note nuttig is, en een note verschijnt alleen als beoordelaars met meestal tegengestelde meningen de note nuttig vinden. X noemt het systeem Community Notes; het begon als Birdwatch. In januari 2025 kondigde Meta aan te stoppen met het factcheckprogramma met onafhankelijke partijen, te beginnen in de Verenigde Staten, en ook over te stappen op community notes.

        **Bridging.** Een **bridging-algoritme** toont of rangschikt inhoud naar de steun van groepen met meestal tegengestelde meningen, niet naar het totale aantal stemmen. Volgens de documentatie van Community Notes vindt matrix factorization de notes met steun van mensen die het normaal oneens zijn. Een note moet nuttig zijn volgens beoordelaars met verschillende standpunten, en notes met een score van 0,40 of meer krijgen de status Helpful. Niemand geeft een partij op: het model leert voor elke beoordelaar een standpunt uit eerdere beoordelingen. Stefan Wojcik en anderen vonden dat mensen met verschillende politieke standpunten zulke notes nuttig vonden.

        **Op tijd?** Een note werkt zodra de note zichtbaar is. Thomas Renault en anderen vonden dat een note de retweets van een post daarna met 49,1% verminderde, en dat de kans op verwijdering van een tweet door de maker met 80% steeg. Alleen kwam een note laat: gemiddeld na ongeveer 15,5 uur (de mediaan was 14,3 uur), en op dat moment waren de meeste retweets al gebeurd. Over het hele leven van de posts kwam het neer op 16,34% minder retweets in totaal.

        **Meerderheid of bridging.** Waarom toon je een note niet gewoon als de meeste beoordelaars de note nuttig vinden? Omdat de grootste kant dan alleen beslist. De course vereenvoudigt de regel: elke beoordelaar heeft een kant, Blue of Red, en een note verschijnt als minstens een bepaald aandeel van de beoordelaars van elke kant de note nuttig vindt. Met 8 beoordelaars van Blue en 4 van Red krijgt een note met alle steun van Blue en geen steun van Red nog steeds twee derde van alle beoordelingen.

        **Wat het betekent.** Elk middel helpt een beetje, en geen enkel middel is op zichzelf genoeg. Prebunking bereikt veel mensen, met een klein effect per persoon. Notes krijgen vertrouwen van beide kanten, alleen verschijnt er geen note bij een bewering waar de kanten het nooit over eens worden, en een late note voorkomt weinig. En een model kan mensen een complottheorie uit het hoofd praten, en net zo goed een complottheorie aanpraten.

        **Van onderzoek naar code.** De course maakt hier drie functies van. `side_share` geeft voor elke note in een tabel met beoordelingen het aandeel beoordelaars van één kant dat de note nuttig vond. `bridged` geeft de notes met een kleinste aandeel van minstens een grens. En `saved` geeft hoeveel reposts een note voorkomt, bij het uur waarop de note verschijnt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Elke verzonnen note staat op het aandeel nuttige beoordelingen bij de 8 beoordelaars van Blue, naar rechts, en bij de 4 beoordelaars van Red, naar boven. Bridging toont de notes in het kader, waar beide aandelen minstens 60% zijn: de foto en de peiling. Een meerderheid van alle 12 beoordelingen toont de vijf notes rechts van de gestippelde lijn, ook de ingekorte uitspraak en de note over de partij, met een afwijzing van Red. Geen van beide regels toont de note over satire, met alle steun van Red en weinig steun van Blue.

        **De gegevens in code.** `C.RATINGS` is een tabel met 72 verzonnen beoordelingen, met de kolommen `rater`, `side`, `note` en `helpful`: wie beoordeelde, van welke kant, welke note, en `1` voor nuttig of `0` voor niet nuttig. Elk van de 12 beoordelaars beoordeelt elk van de 6 notes. `C.LATE` bevat 7 extra beoordelingen, waarbij niet elke beoordelaar elke note beoordeelt. `C.BLUE` en `C.RED` zijn dicts met het aandeel van elke note bij Blue en bij Red, en `C.LEVEL` is `0.6`. `C.REPOSTS` is een Series met het uur van elk van 40 verzonnen reposts van een onjuiste post, zoals de reposts zonder note zouden komen; `C.DROP` is `0.46` en `C.NOTE_HOUR` is `15`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **prebunking** | PRIE-bun-king | mensen vooraf waarschuwen voor een manipulatietechniek of een onjuiste bewering, zodat mensen er beter tegen bestand zijn | |
        | **community notes** | kə-MJOE-ni-tie NOOTS | korte notes van lezers onder een post, voor context, zichtbaar als beoordelaars met meestal tegengestelde meningen de notes nuttig vinden | `side_share(ratings, side)` |
        | **bridging-algoritme** | BRID-zjing-al-goo-RIT-mə | een regel die inhoud toont of rangschikt naar de steun van groepen met meestal tegengestelde meningen, niet naar het totaal aan stemmen | `bridged(blue, red, level)` |
        | **min** | MIN | de kleinste van de waarden die je meegeeft | `min(a, b)` |
        """),
        L.watch_out("De notes, de beoordelingen in `C.RATINGS` en `C.LATE`, de kanten Blue en Red, de grens van 60% en de reposts in `C.REPOSTS` zijn verzonnen door de course. Het echte algoritme leert voor elke beoordelaar een standpunt uit eerdere beoordelingen en geeft elke note een score; de course geeft elke beoordelaar een kant."),
        L.watch_out("De daling van 46% is een gemiddelde over veel posts in één onderzoek; de course past de daling toe op de reposts na de note, als vereenvoudiging."),
        L.watch_out("Een regel met instemming van beide kanten kan de meest verdeelde beweringen zonder note laten: zonder overeenstemming tussen de kanten verschijnt er geen note."),
        L.watch_out("Het model van Costello en anderen verlaagde in een experiment het geloof in complottheorieën; een model kan zich ook vergissen, en hetzelfde overtuigingsvermogen kan onwaarheden verspreiden."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo reageer je op een onjuiste bewering die zich verspreidt, of een bewering die je verwacht, zoals een nepfoto vlak voor een verkiezing:

        1. Vooraf: waarschuw mensen voor de truc met een kort, verzonnen voorbeeld, voordat de echte bewering komt.
        2. Achteraf: voeg snel context toe; een note of correctie na de eerste uren mist het meeste delen.
        3. Vraag beoordelaars van verschillende kanten, en toon een note alleen als beide kanten de note nuttig vinden.
        4. Ga met bewijs in op de redenen van mensen, zoals in de gesprekken met een model.
        5. Meet wat er veranderde: het delen voor en na, niet alleen of mensen de note goed vonden.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de gegevens van de les? De cel toont de eerste vier rijen van `C.RATINGS`, het aantal beoordelingen en het aantal verschillende beoordelaars, het aandeel nuttige beoordelingen van elke note bij alle beoordelaars, en dan `C.LEVEL`, het aantal reposts, `C.DROP` en `C.NOTE_HOUR`. Het gemiddelde van een kolom met `1` en `0` is het aandeel `1`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.RATINGS.head(4))
    print(len(C.RATINGS), C.RATINGS["rater"].nunique())
    print(C.RATINGS.groupby("note")["helpful"].mean())
    print(C.LEVEL, len(C.REPOSTS), C.DROP, C.NOTE_HOUR)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        De eerste rijen tonen vier beoordelaars van Blue, `b1` tot en met `b4`: alle vier vonden de note over de foto nuttig. De tabel heeft `72` beoordelingen van `12` verschillende beoordelaars. Bij alle beoordelaars krijgt de foto een aandeel van `0.916667`, krijgen vier notes twee derde, en krijgt de note over satire `0.583333`: een meerderheidsregel met een grens van `0.6` zou vijf notes tonen. In oefening 1 splitst `side_share` deze aandelen per kant; in oefening 2 vraagt `bridged` om beide kanten; in oefening 3 rekent `saved` uit hoeveel reposts een note voorkomt.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_side_share():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén kant tegelijk

        `side_share(ratings, side)` geeft voor elke note het aandeel beoordelaars van één kant dat de note nuttig vond. `ratings` is een tabel zoals `C.RATINGS`, en `side` is `"Blue"` of `"Red"`. De regel na `return` groepeert de rijen van `mine` per note met `groupby` en neemt de `.mean()` van `helpful`: met `1` voor nuttig en `0` voor niet nuttig is het gemiddelde het aandeel. Vervang de `...` na `mine =` door de rijen van `ratings` met `side` in de kolom `side`.

        De check roept `side_share(C.RATINGS, "Blue")` aan, en dat moet per note `{"Per year, not per month": 0.75, "Photo is from 2019": 0.875, "Poll asked 40 people": 0.625, "Quote is cut short": 0.875, "This party always lies": 1.0, "Video is satire": 0.375}` geven. Daarna `side_share(C.RATINGS, "Red")`, dat `{"Per year, not per month": 0.5, "Photo is from 2019": 1.0, "Poll asked 40 people": 0.75, "Quote is cut short": 0.25, "This party always lies": 0.0, "Video is satire": 1.0}` moet geven. Daarna volgen meer gevallen, onder andere met beoordelingen waarbij niet elke beoordelaar elke note beoordeelt.
        """),
        L.task("Laat `mine` de rijen van `ratings` bevatten met als kant `side`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_side_share():
    box_side_share = L.code_box("side_share", lines=4)
    box_side_share
    return (box_side_share,)


@app.cell(hide_code=True)
def check_side_share(box_side_share):
    result_side_share = L.check("side_share", box_side_share.value)
    result_side_share
    return (result_side_share,)


@app.cell(hide_code=True)
def hints_side_share():
    L.hints(
        "side_share",
        [
            "Een voorwaarde tussen vierkante haken houdt de rijen van een tabel over waar de voorwaarde geldt: `ratings[...]`. Welke voorwaarde geldt voor de rijen met `side` in de kolom `\"side\"`? De rijen gaan naar `mine`.",
            "Reken het na: in `C.RATINGS` vonden 7 van de 8 beoordelaars van Blue de note over de foto nuttig, een aandeel van `0.875`. Een verborgen geval is `side_share(C.LATE, \"Red\")`, waar geen beoordelaar van Red de note over de betaalde advertentie beoordeelde: dat moet `{\"Map is old\": 1.0}` geven, zonder deze note.",
            "`    mine = ratings[ratings[___] == ___]`",
        ],
        why="`ratings[ratings[\"side\"] == side]` houdt de rijen van één kant over; de `.mean()` van `helpful` in elke groep notes is dan het aandeel van deze beoordelaars dat de note nuttig vond.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bridged():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Beide kanten

        `bridged(blue, red, level)` geeft de lijst met notes die beide kanten nuttig genoeg vinden: het aandeel bij Blue en het aandeel bij Red zijn elk minstens `level`. `blue` en `red` zijn dicts zoals `C.BLUE` en `C.RED`. De lijst `shown` begint leeg; de loop gaat langs elke `note` van `blue`, en `shown.append(note)` voegt een note toe aan `shown`. In Python geeft `min(a, b)` het kleinste van twee getallen, en vraagt `>=` of de linkerkant minstens de rechterkant is. Vervang de `...` na `if` door de voorwaarde.

        De check roept `bridged(C.BLUE, C.RED, 0.6)` aan, en dat moet `["Photo is from 2019", "Poll asked 40 people"]` geven. Daarna `bridged(C.BLUE, C.RED, 0.8)`, dat `["Photo is from 2019"]` moet geven. Daarna volgen meer gevallen, onder andere met andere grenzen.
        """),
        L.task("Laat de `if` gelden als het kleinste van de twee aandelen minstens `level` is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bridged():
    box_bridged = L.code_box("bridged", lines=7)
    box_bridged
    return (box_bridged,)


@app.cell(hide_code=True)
def check_bridged(box_bridged):
    result_bridged = L.check("bridged", box_bridged.value)
    result_bridged
    return (result_bridged,)


@app.cell(hide_code=True)
def hints_bridged():
    L.hints(
        "bridged",
        [
            "Het aandeel van een note bij Blue is `blue[note]`, en bij Red `red[note]`. Beide halen `level` als het kleinste van de twee `level` haalt: `min` geeft het kleinste, en `>=` vraagt of dat minstens `level` is. Hoe luidt de `if`?",
            "Reken het na voor `C.BLUE` en `C.RED`: de note over de ingekorte uitspraak heeft `0.875` bij Blue en `0.25` bij Red, en zo is het kleinste aandeel `0.25`, onder `0.6`. Een verborgen geval is `bridged(C.BLUE, C.RED, 0.5)`, waar de note over per jaar bij Red precies `0.5` heeft: deze note moet verschijnen.",
            "`        if ___(blue[note], red[note]) ___ level:`",
        ],
        why="`min(blue[note], red[note]) >= level` toont een note alleen als beide aandelen de grens halen, ook bij een aandeel van precies `level`. De check toont eerst gevallen zonder aandeel precies op de grens, en daar geeft `min(blue[note], red[note]) > level` hetzelfde; alleen moet `bridged(C.BLUE, C.RED, 0.5)` `[\"Per year, not per month\", \"Photo is from 2019\", \"Poll asked 40 people\"]` geven, niet `[\"Photo is from 2019\", \"Poll asked 40 people\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_saved():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een note op tijd

        `saved(times, hour, drop)` geeft hoeveel reposts een note voorkomt als de note `hour` uur na de post verschijnt. `times` is een Series zoals `C.REPOSTS`, met het uur van elke repost zoals de repost zonder note zou komen, en `drop` is het deel van de latere reposts dat een note tegenhoudt, zoals `C.DROP`. Een note houdt de reposts van eerder niet meer tegen. De regel na `return` telt de reposts in `later` met `len` en vermenigvuldigt het aantal met `drop`. Vervang de `...` na `later =` door de reposts vanaf `hour`: net als bij de rijen van een tabel houdt een voorwaarde tussen vierkante haken de waarden van een Series over waar de voorwaarde geldt.

        De check roept `saved(C.REPOSTS, 15, 0.46)` aan, en dat moet `1.38` geven. Daarna `saved(C.REPOSTS, 7, 0.46)`, dat `3.22` moet geven. Daarna volgen meer gevallen, onder andere met andere uren.
        """),
        L.task("Laat `later` de reposts vanaf `hour` bevatten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_saved():
    box_saved = L.code_box("saved", lines=4)
    box_saved
    return (box_saved,)


@app.cell(hide_code=True)
def check_saved(box_saved):
    result_saved = L.check("saved", box_saved.value)
    result_saved
    return (result_saved,)


@app.cell(hide_code=True)
def hints_saved():
    L.hints(
        "saved",
        [
            "Een voorwaarde tussen vierkante haken houdt de waarden over waar de voorwaarde geldt, net als bij de rijen van een tabel: `times[...]`. Welke voorwaarde geldt voor een repost in `times` vanaf `hour`? De reposts gaan naar `later`.",
            "Reken het na: in `C.REPOSTS` komen drie reposts op uur 15 of later, op 17, 19 en 26, en zo voorkomt een note op uur 15 drie keer 0,46, samen 1,38 reposts. Een verborgen geval is `saved(C.REPOSTS, 2, 0.46)`, met zes reposts in uur 2 zelf: dat moet `11.5` geven.",
            "`    later = times[times ___ hour]`",
        ],
        why="`times[times >= hour]` houdt de reposts vanaf `hour` over, ook de reposts in dat uur zelf. De check toont eerst gevallen zonder repost in het uur van de note, en daar geeft `times[times > hour]` hetzelfde; alleen moet `saved(C.REPOSTS, 2, 0.46)` `11.5` geven, niet `8.74`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    In de weken voor een verkiezing toont een videoplatform miljoenen mensen een korte animatie. Met een verzonnen voorbeeld laat de animatie zien hoe een valse keuze tussen slechts twee opties kijkers misleidt. Later krijgen kijkers de vraag om de truc in een kop te herkennen.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke beschrijving past het best bij de les?",
        options={
            "debunk": "Debunking, want de video corrigeert een onjuiste bewering",
            "right": "Prebunking: mensen vooraf waarschuwen voor een manipulatietechniek, nog voor de eerste ontmoeting",
            "note": "Een community note, want veel mensen zien de video",
            "ban": "Censuur, want het platform bepaalt wat mensen zien, haalt de kop met de truc weg, en blokkeert de accounts achter de kop voordat iemand een oordeel kan geven",
        },
        correct="right",
        why={
            "right": "Goed: de video leert de truc met een verzonnen voorbeeld, voordat mensen de truc in een echte kop tegenkomen, zoals in het onderzoek op YouTube. Waarom hoeft de video niet te weten welke onjuiste bewering er straks komt?",
            "debunk": "Debunking reageert op een bewering nadat mensen de bewering tegenkwamen; hier komt de video eerst, met een verzonnen voorbeeld. Hoe heet mensen vooraf waarschuwen?",
            "note": "Een community note staat onder één echte post, geschreven en beoordeeld door lezers; hier toont het platform een video over een truc. Hoe heet dat?",
            "ban": "Hier verdwijnt niets: mensen zien een korte video en beslissen zelf. Hoe noemde de les mensen vooraf waarschuwen voor een techniek?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Bots, astroturfing en microtargeting](/course/open/soc-influence-operations?lang=nl) vond een test de teksten met posts van veel accounts binnen een paar minuten; hier zag je wat mensen helpt bij zulke posts, en groepeerde je beoordelingen per note zoals je posts per tekst groepeerde. Volgens jouw `side_share` krijgt de note over de partij alle steun van Blue en niets van Red, en krijgt de note over de foto steun van beide kanten. Volgens jouw `bridged` toont een grens van 60% twee notes, over de foto en over de peiling, waar een meerderheid van alle beoordelaars er vijf zou tonen. En volgens jouw `saved` voorkomt een note meteen 18,4 van de 40 reposts, en een note na 15 uur slechts 1,38: een note moet snel komen. Hierna volgt op de route van dit domein *Filterbubbels en polarisatie*: of een feed met meer van wat je aanklikt je blik vernauwt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_bridged, result_saved, result_side_share):
    L.wrap_up(result_side_share, result_bridged, result_saved, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
