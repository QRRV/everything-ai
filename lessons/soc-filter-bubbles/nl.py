# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-filter-bubbles. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-filter-bubbles", "nl")
    C = L.checks   # next_share, shown en effect, de verzonnen gebruiker, feeds en scores, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Prebunking, community notes en debunking met AI](/course/open/soc-countermeasures?lang=nl) en [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_bridging():
    quick_bridging = L.choice(
        "quick-bridging",
        question="Met de vereenvoudigde regel van community notes verschijnt een note als minstens 60% van de beoordelaars van elke kant de note nuttig vindt. Alle beoordelaars van Blue vinden een note nuttig, en geen enkele beoordelaar van Red; Blue heeft twee keer zoveel beoordelaars als Red. Verschijnt de note?",
        options={
            "average": "Ja, het gemiddelde is 50%",
            "majority": "Ja, twee derde van alle beoordelaars vindt de note nuttig",
            "right": "Nee, het aandeel bij Red, 0%, ligt onder 60%",
            "late": "Pas na ongeveer 15 uur: een note wacht op de beoordelingen van beide kanten en verschijnt zodra genoeg beoordelaars van Red een oordeel gaven, welk oordeel ook",
        },
        correct="right",
        why={
            "right": "Goed: de regel vraagt elke kant apart, en de grootste kant beslist niet alleen. En wat bepaalt welke posts mensen überhaupt te zien krijgen?",
            "average": "De regel neemt geen gemiddelde van de twee kanten: elke kant moet zelf de grens halen. Wat is het aandeel bij Red? Zie [Prebunking, community notes en debunking met AI](/course/open/soc-countermeasures?lang=nl).",
            "majority": "Een meerderheid van alle beoordelaars zou de note tonen, alleen vraagt de regel elke kant apart, en Red geeft 0%. Is dat minstens 60%? Zie [Prebunking, community notes en debunking met AI](/course/open/soc-countermeasures?lang=nl).",
            "late": "De regel kijkt naar het aandeel nuttige beoordelingen, niet naar een wachttijd. Welk aandeel krijgt de note bij Red? Zie [Prebunking, community notes en debunking met AI](/course/open/soc-countermeasures?lang=nl).",
        },
    )
    quick_bridging
    return (quick_bridging,)


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="`rng = np.random.default_rng(7)`, daarna `a = rng.random(size=3)` en daarna `b = rng.random(size=3)`. Wat klopt er voor `a` en `b`?",
        options={
            "same": "Gelijk, want beide komen van seed 7",
            "ints": "Elk drie hele getallen",
            "right": "Verschillend, want de RNG gaat door; een nieuwe RNG met seed 7 zou weer `a` geven",
            "runs": "Beide veranderen bij elke keer dat je de cel uitvoert: willekeurige getallen zijn bij elke run nieuw, tenzij je vlak voor elke regel opnieuw `default_rng` aanroept",
        },
        correct="right",
        why={
            "right": "Goed: een RNG gaat door, en een nieuwe RNG met dezelfde seed begint opnieuw. Hoe geef je elke dag van een verzonnen feed eigen willekeurige posts, voor iedereen te herhalen?",
            "same": "Beide komen van één RNG, en een RNG gaat door: bij elke vraag geeft de RNG de volgende getallen. Wat betekent dat voor `b`? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "ints": "`rng.random(size=3)` geeft drie floats vanaf 0 tot 1, zonder 1 zelf. En hoe verhouden `a` en `b` zich? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
            "runs": "Met seed 7 geeft elke run van de cel dezelfde `a` en dezelfde `b`. Hoe verhoudt `b` zich tot `a`? Zie [Willekeurige getallen en seeds](/course/open/np-random?lang=nl).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Prebunking, community notes en debunking met AI](/course/open/soc-countermeasures?lang=nl) hielpen notes en waarschuwingen de mensen bij valse posts. Maar wat bepaalt welke posts mensen überhaupt zien? De meeste feeds rangschikken posts met een recommender system, en zo'n systeem toont meer van wat je eerder aanklikte. Veel mensen vrezen dat iedereen zo in een bubbel van de eigen kant belandt, en dat de kanten uit elkaar drijven. In deze les zie je wat onderzoek vond: een simulatie laat zien hoe zo'n kringloop een feed vernauwt, en grote experimenten in 2020 veranderden de feeds van echte gebruikers. Met een random number generator, zoals in [Willekeurige getallen en seeds](/course/open/np-random?lang=nl), maak je een willekeurige feed voor elke dag van de kringloop.

    **Een voorbeeld uit het dagelijks leven.** Een muziekapp speelt een nummer dat je mooi vindt, dus luister je meer van zulke nummers, en daarna speelt de app nog meer van hetzelfde. Na een paar weken klinkt je afspeellijst steeds hetzelfde, terwijl je daar nooit om vroeg.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_feed = L.guess(
        "feed",
        question="In 2020 haalden onderzoekers drie maanden lang een derde van de posts van gelijkgestemde bronnen uit de Facebook-feeds van meer dan 23.000 mensen. Wat gebeurde er met hoe gepolariseerd deze mensen waren? Antwoord voordat je verder leest.",
        options={
            "half": "Ongeveer de helft minder",
            "third": "Ongeveer een derde minder",
            "right": "Geen meetbare verandering",
            "up": "Meer polarisatie: mensen zochten de eigen kant elders op en vonden daar extremere bronnen",
        },
        reveal="**Geen meetbare verandering.** In één onderzoek kregen meer dan 23.000 mensen een derde minder posts van gelijkgestemde bronnen. De veranderingen verschoven wat mensen zagen, alleen hadden de veranderingen geen wezenlijk effect op politieke polarisatie. Neil Malhotra, een van de onderzoekers, zei het zo: opvattingen zitten heel vast.",
    )
    guess_feed
    return (guess_feed,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Filterbubbel.** Een **filterbubbel** ontstaat als een feed vooral laat zien wat past bij wat je al leuk vond, zodat je minder andere standpunten ziet. Eli Pariser, een internetactivist, schreef erover in het boek *The Filter Bubble* (2011). De zorg is dat iedereen in een eigen bubbel belandt, zonder het te merken.

        **De kringloop.** Een recommender system rangschikt posts naar wat jij, en mensen zoals jij, eerder aanklikten. Klik je vaker op posts van je eigen kant, dan toont de volgende feed er meer van, en klik je er nog vaker op: een feedback loop, waarin wat een systeem toont de data verandert waar het systeem van leert. Allison Chaney, Brandon Stewart en Barbara Engelhardt wezen erop dat zulke systemen leren van gebruikers die al aanbevelingen zagen, en dat zo een schadelijke feedback loop ontstaat. Een simulatie is een computermodel dat je stap voor stap laat lopen, om te zien wat er uit de regels volgt; niemand doet alsof. Met simulaties lieten de onderzoekers zien dat gebruikers zo meer op elkaar gingen lijken, terwijl de gebruikers er niets mee opschoten.

        **Polarisatie.** **Polarisatie** betekent dat groepen uit elkaar drijven: de standpunten schuiven naar de randen, of de groepen krijgen een grotere hekel aan de andere kant. Het tweede heet affectieve polarisatie: hoeveel warmer mensen zich voelen bij de eigen kant dan bij de andere kant. Veel mensen vrezen dat filterbubbels polarisatie aanjagen: zie je alleen de eigen kant, dan gaat de andere kant er vreemd uitzien.

        **Wat mensen zelf kiezen.** De rangschikking is niet het enige filter. In een onderzoek van Eytan Bakshy en anderen (2015) naar 10 miljoen Facebook-gebruikers veranderde de rangschikking van de feed het aandeel nieuws van de andere kant met slechts één procentpunt. De eigen keuzes van de gebruikers verlaagden dat aandeel met vier procentpunten: de eigen klikken vernauwden het nieuws meer dan de rangschikking.

        **De experimenten van 2020.** Tijdens de verkiezing van 2020 in de Verenigde Staten werkten onderzoekers samen met Meta, het bedrijf achter Facebook en Instagram, en deden drie experimenten met deelnemers die toestemming gaven. Eerst vonden de onderzoekers een sterke scheiding naar politieke kleur in het politieke nieuws op Facebook en Instagram: de mediane Facebook-gebruiker kreeg 50,4% van alle inhoud van politiek gelijkgestemde bronnen, tegen 14,7% van bronnen van de andere kant. Daarna veranderden de onderzoekers drie maanden lang de feeds van vrijwilligers. Een chronologische feed met de nieuwste posts bovenaan liet meer zien van gematigde vrienden en van bronnen met een gemengd publiek. Zonder reshares daalde de politieke inhoud in de feeds met bijna 20%, en de inhoud van onbetrouwbare bronnen met 30,6%. Een derde experiment haalde een derde van de posts van gelijkgestemde bronnen weg. Toch had geen van deze flinke veranderingen een meetbaar effect op politieke polarisatie, ook niet op affectieve polarisatie of op extreme standpunten.

        **Wat het betekent.** Een feed met meer van wat je aanklikt kan je blik vernauwen, en een simulatie laat zien hoe snel een kringloop dat doet. Alleen veranderden drie maanden met een andere feed in de experimenten van 2020 wat mensen zagen, niet wat mensen dachten. Veel van wat mensen zien komt voort uit wie mensen volgen en wat mensen zelf aanklikken, en opvattingen groeien over jaren. Neil Malhotra, een van de onderzoekers, noemde de rol van sociale media bij polarisatie mogelijk overschat. Dat betekent niet dat feeds nooit uitmaken: de experimenten duurden drie maanden, vielen in één verkiezing in één land, en veranderden één platform tegelijk.

        **Van onderzoek naar code.** De course maakt hier drie functies van. `next_share` geeft het aandeel posts van de eigen kant in de feed van morgen, uit het aandeel van vandaag en hoe vaak de gebruiker op elke kant klikt. `shown` maakt de willekeurige feed van één dag met een random number generator en telt de posts van de eigen kant. En `effect` geeft het verschil tussen de gemiddelde score van een groep met een veranderde feed en de gemiddelde score van een controlegroep: de mensen met de gewone feed.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Elke rij is de feed van een verzonnen gebruiker op één dag, 20 posts: een gevuld vierkantje voor een post van de eigen kant, een leeg vierkantje voor een post van de andere kant. Op dag 0 komt de helft van de posts van de eigen kant. De gebruiker klikt 60% van de posts van de eigen kant aan en 40% van de rest, en elke dag toont de feed het aandeel van de kliks van de vorige dag: 69% op dag 2, 92% op dag 6 en 99% op dag 12. De gebruiker vroeg hier nooit om: een kleine voorkeur, elke dag teruggevoerd, vult de feed.

        **De gegevens in code.** `C.START` is `0.5`, het aandeel van de eigen kant op dag 0, en `C.LIKE_A` en `C.LIKE_B` zijn `0.6` en `0.4`: de kansen dat de gebruiker een post van de eigen kant aanklikt en een post van de andere kant. `C.SHARES` bevat het aandeel van de eigen kant op elk van de 13 dagen van dag 0 tot en met dag 12, zoals de course het uitrekent. `C.POSTS` is `50`, de posts van één feed, en `C.COUNTS` bevat de posts van de eigen kant in een willekeurige feed van elke dag, gemaakt met de seed `C.SEED` plus de dag; `C.SEED` is `2020`. `C.CONTROL` bevat de verzonnen scores van 20 mensen met de gewone feed: hoeveel warmer deze mensen zich voelen bij de eigen kant dan bij de andere kant, van 0 tot 100. `C.CHRONO`, `C.NO_RESHARES` en `C.FEWER` bevatten de scores van 20 mensen in elk van de drie verzonnen experimenten, en de dict `C.EXPERIMENTS` bevat alle drie op naam.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **filterbubbel** | FIL-tər-bu-bəl | de situatie waarin een feed vooral laat zien wat past bij wat je al leuk vond, zodat je minder andere standpunten ziet | `next_share(share, like_a, like_b)` |
        | **polarisatie** | poo-laa-rie-ZAA-tsie | groepen die uit elkaar drijven in standpunten, of een steeds grotere hekel aan elkaar krijgen | `effect(treated, control)` |
        | **np.mean** | EN-PEE MIEN | het gemiddelde van de getallen in een lijst of een array | `print(np.mean([1, 2, 6]))` toont `3.0` |
        """),
        L.watch_out("De gebruiker, de kliks van 60% en 40%, de feeds, de seeds en de scores in `C.CONTROL`, `C.CHRONO`, `C.NO_RESHARES` en `C.FEWER` zijn verzonnen door de course. De echte experimenten maten polarisatie met enquêtes, op eigen schalen."),
        L.watch_out("De kringloop van `next_share` is een vereenvoudiging: een echt recommender system weegt veel signalen mee, en echte mensen klikken niet altijd hetzelfde aan. Een simulatie laat zien wat er uit de regels volgt, niet wat echte mensen doen."),
        L.watch_out("De experimenten van 2020 duurden ongeveer drie maanden, tijdens één verkiezing in de Verenigde Staten, en veranderden één platform tegelijk; de experimenten zeggen weinig over jaren met feeds, of over andere landen."),
        L.watch_out("Weinig effect op polarisatie is niet hetzelfde als helemaal geen effect: zonder reshares daalde de inhoud van onbetrouwbare bronnen met 30,6%. Een feed kan veranderen wat mensen zien, ook als de standpunten gelijk blijven."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om de bewering te toetsen dat een feed polarisatie aanjaagt:

        1. Benoem de kringloop: wat het systeem toont, wat mensen aanklikken, en wat het systeem daarvan leert.
        2. Simuleer de kringloop met verzonnen getallen, om te zien wat alleen de regels al doen.
        3. Kijk wat mensen zelf kiezen, zoals wie mensen volgen en wat mensen aanklikken.
        4. Verander de feed voor een willekeurige groep, houd de gewone feed voor een controlegroep, en vergelijk de twee.
        5. Vergelijk het effect met hoeveel mensen sowieso verschillen, en meet lang genoeg.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoe zien de verzonnen gebruiker en de verzonnen scores eruit? De cel print het aandeel van de eigen kant op elke dag van `C.SHARES`, afgerond op twee cijfers. Daarna maakt de cel de willekeurige feed van dag 0 met de seed `C.SEED`, toont de eerste 8 van de `C.POSTS` trekkingen, en vergelijkt deze 8 met `C.START`. Tot slot het eerste getal van `C.COUNTS`, en het gemiddelde, de laagste en de hoogste score van `C.CONTROL`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    import numpy as np

    print([round(s, 2) for s in C.SHARES])
    _rng = np.random.default_rng(C.SEED)
    _draws = _rng.random(size=C.POSTS)
    print(_draws[:8].round(2))
    print(_draws[:8] < C.START)
    print(C.COUNTS[0], np.mean(C.CONTROL), min(C.CONTROL), max(C.CONTROL))
    return (np,)


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Het aandeel groeit van `0.5` op dag 0 naar `0.99` op dag 12: de kringloop van de afbeelding. Van de eerste 8 trekkingen liggen er 2 onder `0.5`, dus komen 2 van de eerste 8 posts van dag 0 van de eigen kant; van alle 50 zijn dat er `18`. De 20 mensen van de controlegroep hebben een gemiddelde score van `40.0`, van `3` tot `65`: mensen verschillen flink. In oefening 1 rekent `next_share` één dag van de kringloop uit; in oefening 2 telt `shown` de posts van de eigen kant in een willekeurige feed; in oefening 3 vergelijkt `effect` een groep met een veranderde feed met de controlegroep.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_next_share():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Eén dag van de kringloop

        `next_share(share, like_a, like_b)` geeft het aandeel posts van de eigen kant in de feed van morgen. `share` is het aandeel van vandaag, `like_a` de kans dat de gebruiker een post van de eigen kant aanklikt, en `like_b` de kans voor een post van de andere kant. In de startcode is `a` het deel van alle posts met een klik en van de eigen kant, en `b` het deel met een klik en van de andere kant. De feed van morgen toont het aandeel van alle kliks met de eigen kant als bestemming. Vervang de `...` na `return` door dat aandeel.

        De check roept `next_share(0.5, 0.6, 0.4)` aan, en dat moet `0.6` geven. Daarna `next_share(0.6, 0.6, 0.4)`, dat `0.6923` moet geven. Daarna volgen meer gevallen, onder andere met een aandeel van `0.0` en van `1.0`.
        """),
        L.task("Laat `next_share` het aandeel van alle kliks op de eigen kant geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_next_share():
    box_next_share = L.code_box("next_share", lines=5)
    box_next_share
    return (box_next_share,)


@app.cell(hide_code=True)
def check_next_share(box_next_share):
    result_next_share = L.check("next_share", box_next_share.value)
    result_next_share
    return (result_next_share,)


@app.cell(hide_code=True)
def hints_next_share():
    L.hints(
        "next_share",
        [
            "Van alle posts kreeg een deel `a` een klik en kwam van de eigen kant, en een deel `b` kreeg een klik en kwam van de andere kant. Het aandeel van morgen is het aantal kliks van de eigen kant, gedeeld door alle kliks. Welke som geeft alle kliks?",
            "Reken het na: met `share` op `0.5` is `a` gelijk aan `0.5 * 0.6`, dus `0.3`, en `b` aan `0.5 * 0.4`, dus `0.2`; alle kliks samen zijn `0.5`, en `0.3` gedeeld door `0.5` is `0.6`. Een verborgen geval is `next_share(0.25, 0.6, 0.4)`: dat moet `0.3333` geven.",
            "`    return a / (___)`",
        ],
        why="`a / (a + b)` deelt de kliks van de eigen kant door alle kliks, en geeft zo het aandeel van de kliks op de eigen kant; de feed van morgen toont dat aandeel.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_shown():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een willekeurige feed

        `shown(seed, share, n)` maakt een willekeurige feed van `n` posts voor één dag, en telt de posts van de eigen kant. De startcode begint met `import numpy as np`. `rng = np.random.default_rng(seed)` maakt een random number generator met de seed van de dag, en `draws = rng.random(size=n)` geeft `n` floats vanaf 0 tot 1, zonder 1 zelf: één per post. Een post komt van de eigen kant als de trekking onder `share` ligt; met `share` op `0.6` geldt dat voor ongeveer 60% van de posts. Een vergelijking op een array geeft `True` of `False` voor elk getal, en `.sum()` van zo'n array telt de waarden `True`, want `True` telt als 1. Vervang de `...` na `return` door het aantal posts van de eigen kant.

        De check roept `shown(2020, 0.5, 50)` aan, en dat moet `18` geven. Daarna `shown(2021, 0.6, 50)`, dat `31` moet geven. Daarna volgen meer gevallen, onder andere met een aandeel van `0.0` en van `1.0`.
        """),
        L.task("Laat `shown` de posts tellen met een trekking onder `share`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shown():
    box_shown = L.code_box("shown", lines=8)
    box_shown
    return (box_shown,)


@app.cell(hide_code=True)
def check_shown(box_shown):
    result_shown = L.check("shown", box_shown.value)
    result_shown
    return (result_shown,)


@app.cell(hide_code=True)
def hints_shown():
    L.hints(
        "shown",
        [
            "`draws` bevat één float per post. Een vergelijking van `draws` met `share` geeft `True` voor elke post met een trekking onder `share`, en `.sum()` telt de waarden `True`. Welke vergelijking is het, en waar komen de haakjes?",
            "Reken het na: in het uitgewerkte voorbeeld liggen 2 van de eerste 8 trekkingen van seed `2020` onder `0.5`. Een verborgen geval is `shown(7, 1.0, 20)`, waar elke trekking onder `1.0` ligt: dat moet `20` geven.",
            "`    return (draws ___ share).sum()`",
        ],
        why="`(draws < share).sum()` vergelijkt elke trekking met `share` en telt de posts met een trekking daaronder: de posts van de eigen kant in deze willekeurige feed.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_effect():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Het effect van een veranderde feed

        `effect(treated, control)` geeft het effect van een veranderde feed: de gemiddelde score van de groep met de veranderde feed, `treated`, min de gemiddelde score van de controlegroep, `control`, met de gewone feed. Beide zijn lijsten met scores, zoals `C.CHRONO` en `C.CONTROL`. De startcode begint met `import numpy as np`, en `np.mean` geeft het gemiddelde van de getallen in een lijst of een array, zoals `.mean()` dat doet bij een array. Een negatief effect betekent minder polarisatie dan in de controlegroep. Vervang de `...` na `return` door het effect.

        De check roept `effect(C.CHRONO, C.CONTROL)` aan, en dat moet `-0.6` geven. Daarna `effect(C.FEWER, C.CONTROL)`, dat `-0.2` moet geven. Daarna volgen meer gevallen, onder andere met groepen van een andere grootte.
        """),
        L.task("Laat `effect` de gemiddelde score van `treated` min de gemiddelde score van `control` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_effect():
    box_effect = L.code_box("effect", lines=6)
    box_effect
    return (box_effect,)


@app.cell(hide_code=True)
def check_effect(box_effect):
    result_effect = L.check("effect", box_effect.value)
    result_effect
    return (result_effect,)


@app.cell(hide_code=True)
def hints_effect():
    L.hints(
        "effect",
        [
            "`np.mean` geeft het gemiddelde van een lijst, hoe lang de lijst ook is. Neem het gemiddelde van `treated` en het gemiddelde van `control`. Welke van de twee komt na het minteken, zodat een lagere score dan in de controlegroep een negatief effect geeft?",
            "Reken het na: het gemiddelde van `C.CHRONO` is `39.4` en het gemiddelde van `C.CONTROL` is `40.0`, dus is het effect `39.4 - 40.0`, en dat is `-0.6`. Een verborgen geval is `effect([50, 60], [40])`, met twee mensen tegen één: dat moet `15.0` geven.",
            "`    return np.mean(___) - np.mean(___)`",
        ],
        why="`np.mean(treated) - np.mean(control)` neemt de gemiddelde score van elke groep, hoe groot de groep ook is, en trekt het gemiddelde van de controlegroep eraf. De check toont eerst gevallen met 20 mensen per groep, en daar geeft `sum(treated) / 20 - sum(control) / 20` hetzelfde; alleen moet `effect([50, 60], [40])` `15.0` geven, niet `3.5`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een video-app laat een nieuwe gebruiker één video over een dieet zien. De gebruiker kijkt de video helemaal af, en de app toont meer video's van hetzelfde soort. Na een maand gaat bijna elke video in de feed over diëten, terwijl de gebruiker daar nooit naar zocht.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke omschrijving past het best bij de les?",
        options={
            "polar": "Polarisatie: de gebruiker heeft nu een hekel aan mensen met andere standpunten",
            "right": "Een filterbubbel: een feed met meer van wat iemand aanklikte vernauwt wat iemand ziet",
            "bots": "Een beïnvloedingsoperatie: nepaccounts plaatsten de video's",
            "debunk": "Debunking: de app weerlegt een valse bewering over diëten nadat de gebruiker de bewering zag, met onder elke video een note die beoordelaars van beide kanten nuttig vonden",
        },
        correct="right",
        why={
            "right": "Goed: elke bekeken video liet de feed meer van hetzelfde tonen, tot andere onderwerpen bijna verdwenen waren, zoals in de kringloop van `next_share`. Wat kan de app veranderen om andere onderwerpen in de feed te houden?",
            "polar": "Polarisatie gaat over groepen die uit elkaar drijven in standpunten; hier vernauwt de feed van één gebruiker tot één onderwerp. Hoe noemde de les dat?",
            "bots": "Niets wijst hier op nepaccounts achter de video's; de app kiest de video's op basis van wat de gebruiker bekeek. Hoe noemde de les een feed met zo'n vernauwing?",
            "debunk": "Niemand weerlegt hier een bewering: de app toont alleen meer van wat bekeken werd. Hoe heet een feed met steeds meer van wat iemand aanklikte?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Prebunking, community notes en debunking met AI](/course/open/soc-countermeasures?lang=nl) hielpen notes zodra een valse post mensen bereikte; hier keek je naar wat bepaalt welke posts mensen überhaupt zien. In [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) maakte een seed willekeurige getallen herhaalbaar; hier maakte een seed per dag een willekeurige feed, voor iedereen te herhalen. Volgens jouw `next_share` krijgt een gebruiker met kliks op 60% van de posts van de eigen kant en 40% van de rest vanaf dag 6 een feed met meer dan 90% van de eigen kant. Volgens jouw `shown` wijkt één willekeurige dag af van het gemiddelde, met 18 posts van de eigen kant op dag 0 bij een gemiddelde van 25. En volgens jouw `effect` verschoven de drie verzonnen experimenten de gemiddelde score met minder dan één punt, zoals de echte experimenten van 2020 weinig effect op polarisatie vonden. Hierna volgt op de route van dit domein *Wie heeft de macht? Rekenkracht, data, talent en datamacht*: waarom zo weinig bedrijven de grootste modellen bouwen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_effect, result_next_share, result_shown):
    L.wrap_up(result_next_share, result_shown, result_effect, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
