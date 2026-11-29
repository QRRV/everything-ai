# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les soc-people-and-machines. Route: course/route/lessen/mens.yaml. Checks, de tabel met toepassingen van de course, de bank en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-people-and-machines", "nl")
    C = L.checks   # de tabel met toepassingen van de course, de bank en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl) en [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_groups():
    quick_groups = L.choice(
        "quick-groups",
        question="Een spraakherkenner heeft het goed bij 94% van alle testopnames. Sprekers met een sterk regionaal accent maken 5% van de opnames uit. Wat zegt de 94% over deze sprekers?",
        options={
            "same": "Dat ook deze sprekers ongeveer 94% halen, want de score gaat over iedereen in de test",
            "right": "Weinig: een groep van 5% verschuift het totaal nauwelijks, dus meet de groep apart",
            "lower": "Dat deze sprekers minder dan 94% halen, want accenten zijn altijd moeilijker",
            "none": "Niets: met een accent is een opname onbruikbaar voor een test",
        },
        correct="right",
        why={
            "right": "Een totaalscore telt elke groep mee naar de grootte van de groep: zelfs 60% voor de 5% zou het totaal minder dan twee punten omlaag halen. De AI Act uit deze les vraagt de makers van systemen die over mensen beslissen om de data na te gaan op mogelijke scheefheid.",
            "same": "De 94% is een gemiddelde over alle opnames, waarin elke groep meetelt naar het aantal opnames. Hoeveel kan een groep van 5% dat gemiddelde veranderen? Zie [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl).",
            "lower": "De 94% alleen kan dat niet zeggen: de groep kan hoger, gelijk of lager scoren. Hoe kom je erachter? Zie [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl).",
            "none": "Opnames met een accent zijn juist de opnames om op te testen. Wat verbergt de totaalscore over een kleine groep? Zie [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl).",
        },
    )
    quick_groups
    return (quick_groups,)


@app.cell(hide_code=True)
def quick_check_chess():
    quick_chess = L.choice(
        "quick-chess",
        question="Je minimax doorzocht boter-kaas-en-eieren tot het eind van elk potje. Waarom kan een schaakprogramma dat niet?",
        options={
            "three": "Minimax werkt alleen voor spellen met drie op een rij",
            "right": "Schaken heeft veel te veel posities: het programma kijkt een paar zetten vooruit en schat",
            "draw": "Schaken kent geen gelijkspel, dus geeft minimax geen waarde",
            "opponent": "Minimax moet van tevoren weten welke zet de tegenstander gaat doen, en bij schaken weet niemand dat",
        },
        correct="right",
        why={
            "right": "Boter-kaas-en-eieren kostte 549.946 aanroepen; schaken heeft meer posities dan een computer ooit kan bezoeken. Toch winnen programma's die vooruitkijken en schatten sinds 1997 van de wereldkampioen, terwijl een robot een tafel afruimen nog moeilijk vindt: over dat verschil gaat deze les.",
            "three": "Minimax werkt voor elk spel waarin twee spelers om de beurt een zet doen, met een waarde voor elk afgelopen spel. Wat is het probleem met schaken? Zie [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).",
            "draw": "Schaken kent wel gelijkspel, en minimax geeft een gelijkspel de waarde 0, net als bij boter-kaas-en-eieren. Wat maakt schaken te groot? Zie [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).",
            "opponent": "Minimax kent de zet van de tegenstander niet: minimax neemt om de beurt de beste zet voor elke speler. Wat maakt schaken te groot om zo te zoeken? Zie [Een spel winnen: minimax](/course/open/search-minimax?lang=nl).",
        },
    )
    quick_chess
    return (quick_chess,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Een spel winnen: minimax](/course/open/search-minimax?lang=nl) doorzocht je functie elk potje boter-kaas-en-eieren in een paar seconden, en schaakprogramma's winnen sinds 1997 van de wereldkampioen. Toch is een robot die na het eten de tafel afruimt in elk willekeurig huis in 2026 nog onderzoek. Voor een computer is vaak makkelijk wat voor mensen moeilijk is, en andersom; dat verschil kennen vertelt je waar AI sterk is en waar niet. En AI raakt mensen: in [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl) had een model het gemiddeld goed, maar fout bij een groep die in de data ontbrak. Dus maakte de EU een wet: de wet deelt toepassingen van AI in naar de schade voor mensen, en verbiedt een paar toepassingen helemaal. Deze les is een voorproefje van het domein *Mens en maatschappij*: de geschiedenis van AI, de geest, het recht en de maatschappij, met weinig code.

    **Een voorbeeld uit het dagelijks leven.** Een zakrekenmachine uit de jaren zeventig deelt 7.346.912 door 4.817 in een seconde; met pen en papier ben je er minuten mee bezig. Een kind van drie vindt een sok onder het bed en stopt de sok in de wasmand: dat doet geen rekenmachine ooit, en een robot in een huis dat de robot niet kent vindt het nog moeilijk.
    """)
    return


@app.cell(hide_code=True)
def predict_age():
    guess_age = L.guess(
        "age",
        question="De robotbouwer Hans Moravec vergeleek hoe lang de evolutie al werkt aan zien en bewegen, ongeveer een miljard jaar, met hoe lang mensen abstract denken, zoals rekenen. Hoe oud is abstract denken, volgens de schatting van Moravec?",
        options={
            "billion": "Ongeveer een miljard jaar: even oud als zien en bewegen",
            "million": "Ongeveer 10 miljoen jaar",
            "right": "Minder dan 100.000 jaar",
            "writing": "Ongeveer 5.000 jaar: even oud als het schrift",
        },
        reveal="**Minder dan 100.000 jaar.** Moravec schreef in *Mind Children* (1988) dat de delen van het brein voor waarnemen en bewegen een miljard jaar ervaring bevatten over hoe de wereld werkt en hoe je erin overleeft, en dat abstract denken een nieuw kunstje is, misschien minder dan 100.000 jaar oud. Een miljard jaar maakte zien, pakken en lopen zo goed dat we niet merken hoe moeilijk het is; rekenen en schaken zijn nieuw voor ons, en voelen moeilijk.",
    )
    guess_age
    return (guess_age,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **De paradox van Moravec.** In 1988 schreef Moravec dat het vrij makkelijk is om computers op het niveau van een volwassene te laten presteren bij intelligentietests of dammen, en moeilijk of onmogelijk om een computer de vaardigheden van een kind van één jaar te geven in waarnemen en bewegen. In 1994 zei de psycholoog Steven Pinker het korter: de moeilijke problemen zijn makkelijk en de makkelijke problemen zijn moeilijk. Dit is de **paradox van Moravec**. Moravec verklaarde de paradox met de evolutie, zoals in de gok: we doen zonder nadenken wat oud en goed afgesteld is, en merken alleen de moeite van wat nieuw voor ons is. Sindsdien leerden computers zien en teksten schrijven, wat buiten bereik leek; de paradox zie je nu vooral bij het lichaam. Voor een robot zijn was opvouwen en koffie zetten in een onbekend huis in 2026 nog moeilijk.

        **De AI Act.** AI-systemen beslissen over mensen: wie een lening krijgt, wie wordt uitgenodigd voor een sollicitatiegesprek, bij wie een aanvraag voor een uitkering wordt gecontroleerd. De EU maakte een wet voor deze systemen, de **AI Act**, Verordening (EU) 2024/1689. De wet trad op 1 augustus 2024 in werking, en de regels gaan stap voor stap gelden. De AI Act kijkt naar waarvoor een systeem wordt gebruikt, niet naar hoe het systeem werkt: hetzelfde soort model kan in de ene toepassing onschuldig zijn en in de andere verboden.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De risicopiramide.** De AI Act deelt toepassingen van AI in naar de schade voor mensen, in vier niveaus die meestal als piramide worden getekend: de **risicopiramide**. Bovenaan, het smalst, **onaanvaardbaar risico**: een korte lijst praktijken die verboden zijn. Daaronder **hoog risico**: toepassingen bij werving, krediet, onderwijs, uitkeringen, politie en rechtspraak. Zulke toepassingen moeten eerst aan strenge eisen voldoen: goede data, vastleggen hoe het systeem werkt, en mensen die het systeem controleren en kunnen stoppen. Dan **beperkt risico**: een chatbot moet mensen vertellen dat het gesprek met een AI is, en een deepfake moet zeggen dat de deepfake gemaakt is. Onderaan, het breedst, **minimaal risico**: spamfilters, routeplanners en de tegenstanders in een computerspel, waarvoor de AI Act geen plichten toevoegt.

        **Verboden praktijken.** Artikel 5 noemt wat sinds 2 februari 2025 niemand in de EU op de markt mag brengen of mag gebruiken, de **verboden AI-praktijken**: mensen manipuleren op een manier die aanzienlijke schade veroorzaakt; misbruik maken van iemands leeftijd, handicap of moeilijke sociale of economische situatie; social scoring, mensen een score geven voor gedrag en mensen met een lage score slechter behandelen; uit alleen een profiel voorspellen dat iemand een misdaad zal plegen; zonder doel gezichtsfoto's van internet of van camera's scrapen om een database voor gezichtsherkenning te bouwen; de emoties van mensen op het werk en in het onderwijs afleiden, behalve om medische of veiligheidsredenen; mensen op grond van gezicht of lichaam indelen naar ras, politieke mening, geloof of seksuele geaardheid; en mensen op afstand en direct herkennen in openbare ruimtes voor de politie, op een paar smalle uitzonderingen na, zoals het zoeken naar een vermist kind. Een wijziging van de wet in juli 2026 voegt er vanaf 2 december 2026 twee aan toe: AI die realistische seksuele beelden of video's van een echt persoon maakt zonder dat de persoon toestemming gaf, en AI die beelden van seksueel misbruik van kinderen maakt. Een bedrijf dat het verbod overtreedt kan een boete krijgen tot 35 miljoen euro of 7% van de omzet in een jaar: het hoogste van de twee.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **paradox van Moravec** | | wat moeilijk is voor mensen, zoals rekenen of schaken, is vaak makkelijk voor een computer, en wat een klein kind zonder nadenken doet, zoals zien en pakken, is moeilijk voor een machine | |
        | **AI Act** | | de Europese wet over AI, Verordening (EU) 2024/1689: regels per risiconiveau, van geen nieuwe plichten tot verboden | |
        | **risicopiramide** | | het gebruikelijke beeld van de AI Act: vier risiconiveaus, van verboden bovenaan, het smalst, tot minimaal onderaan, het breedst | `"unacceptable"`, `"high"`, `"limited"`, `"minimal"` |
        | **verboden AI-praktijk** | | een toepassing van AI die de AI Act helemaal verbiedt, genoemd in artikel 5 | |
        """),
        L.watch_out("Deze les is geen juridisch advies. Het niveau van een echt systeem hangt af van wat het systeem precies doet en voor wie: de tabel van de course geeft gewone gevallen. De AI Act verandert ook: de les volgt de tekst van 29 november 2026, dus lees de tekst die geldt op de dag dat je de tekst nodig hebt."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een toepassing van AI op de risicopiramide plaatsen:

    1. Zeg waarvoor het systeem wordt gebruikt: wat het systeem beslist, en over wie.
    2. Staat de toepassing op de lijst van verboden praktijken? Dan is de toepassing verboden.
    3. Valt de toepassing in een gebied met hoog risico, zoals werving, krediet, onderwijs of uitkeringen? Dan gelden strenge eisen.
    4. Praat het systeem met mensen, of maakt het systeem beelden, geluid of tekst die echt lijken? Dan moet het systeem dat zeggen.
    5. Anders heeft de toepassing minimaal risico, en geen nieuwe plichten.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel bewaart vier toepassingen met het niveau van elke toepassing in de dictionary `levels`, en de plicht van elk niveau in de dictionary `duties`. De loop zoekt het niveau van elke toepassing op, en dan de plicht van dat niveau. Voer de cel uit.
    """)
    return


@app.cell
def example_lookup():
    levels = {"spamfilter": "minimal", "chatbot": "limited", "cv's selecteren": "high",
              "social scoring": "unacceptable"}
    duties = {"minimal": "geen nieuwe plichten", "limited": "zeggen dat het een AI is",
              "high": "strenge eisen", "unacceptable": "verboden"}
    for use in levels:
        level = levels[use]
        print(use, "|", level, "|", duties[level])
    return duties, level, levels, use


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De cel print vier regels, van `spamfilter | minimal | geen nieuwe plichten` tot `social scoring | unacceptable | verboden`. De loop gaat langs de keys van `levels` in de volgorde van de dictionary, en elke regel kost twee keer opzoeken: het niveau van de toepassing, en de plicht van dat niveau. Een echte toets is moeilijker dan opzoeken: bij een cv-tool hangt het niveau af van wat de tool precies doet, en iemand moet de tekst van de AI Act lezen. De dictionary bevat alleen de uitkomst.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_counts():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tellen per niveau

        Een verzonnen bank houdt een lijst bij van de AI-systemen die de bank gebruikt of wil gaan gebruiken. `tier_counts(uses, tiers)` krijgt de lijst en een dictionary met het niveau van elke toepassing, en geeft de dictionary `counts` terug, met hoeveel toepassingen er op elk niveau zijn. `counts` begint op 0 voor elk van de vier niveaus, de loop gaat met `use` door de toepassingen, en `level` is het niveau van deze toepassing, opgezocht in `tiers`. Vervang de `...` door een regel die 1 optelt bij het aantal van `level`.

        De check roept `tier_counts(C.BANK, C.TIERS)` aan: de zeven toepassingen van de bank, en de tabel van de course met twaalf toepassingen. Daarna helemaal geen toepassingen, de chatbot twee keer, alleen social scoring, alle twaalf toepassingen van de tabel, en drie toepassingen met een eigen verzonnen tabel.
        """),
        mo.md(C.uses_table(L.lang)),
        L.task("Tel 1 op bij het aantal van het niveau van elke toepassing."),
    ])
    return


@app.cell(hide_code=True)
def exercise_counts():
    box_counts = L.code_box("counts", lines=7)
    box_counts
    return (box_counts,)


@app.cell(hide_code=True)
def check_counts(box_counts):
    result_counts = L.check("counts", box_counts.value)
    result_counts
    return (result_counts,)


@app.cell(hide_code=True)
def hints_counts():
    L.hints(
        "counts",
        [
            "Tellen met een dictionary, zoals in [Dictionaries](/course/open/py-dicts?lang=nl). `counts[level]` is het aantal tot nu toe op het niveau van deze toepassing, en de regel geeft `counts[level]` een nieuwe waarde: één meer.",
            "Bij de lijst van de bank komt de chatbot eerst: `level` is `\"limited\"`, en `counts[\"limited\"]` gaat van 0 naar 1. Rechts van de `=` komt het oude aantal, en iets erbij.",
            "`        counts[level] = ___`",
        ],
        why="`counts[level] = counts[level] + 1` leest het aantal van dit niveau, telt er 1 bij op, en zet het nieuwe aantal terug onder dezelfde key. Voor de bank: 1 keer `\"unacceptable\"`, de emoties van personeel; 2 keer `\"high\"`, kredietscores en cv's selecteren; 1 keer `\"limited\"`, de chatbot; en 3 keer `\"minimal\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fine():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De hoogste boete

        `max_fine(turnover)` krijgt de omzet van een bedrijf in een jaar, in euro, en geeft de hoogste boete terug voor een verboden praktijk: 35 miljoen euro, of 7% van de omzet als dat meer is. `fixed` is de 35 miljoen, `share` is 7% van de omzet, en `max(fixed, share)` houdt de hoogste van de twee. Vervang de `...` door 7% van `turnover`.

        De check roept `max_fine(2000000000)` aan: een bedrijf met een omzet van 2 miljard euro. Daarna een omzet van 100 miljoen, van 500 miljoen, van 0, van 10 miljard en van 600 miljard euro.
        """),
        L.task("Maak `share` 7% van `turnover`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fine():
    box_fine = L.code_box("fine", lines=5)
    box_fine
    return (box_fine,)


@app.cell(hide_code=True)
def check_fine(box_fine):
    result_fine = L.check("fine", box_fine.value)
    result_fine
    return (result_fine,)


@app.cell(hide_code=True)
def hints_fine():
    L.hints(
        "fine",
        [
            "7% is 7 honderdsten. `share` is dat deel van `turnover`: een getal keer `turnover`.",
            "1% van 2 miljard euro is 20 miljoen, dus is 7% gelijk aan 140 miljoen: meer dan de 35 miljoen, dus kan de boete voor dit bedrijf oplopen tot 140 miljoen.",
            "`    share = ___ * turnover`",
        ],
        why="`share = 0.07 * turnover` neemt 7 honderdsten van de omzet: 140 miljoen euro bij 2 miljard. Tot een omzet van 500 miljoen is 7% hoogstens 35 miljoen, en telt het vaste bedrag; daarboven telt het deel van de omzet.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_moravec():
    mo.md(r"""
    ### Oefening 3. Moeilijk voor wie?

    Acht taken. Zet elke taak in de kolom die erbij past: moeilijk voor mensen en makkelijk voor een computer, of makkelijk voor mensen en moeilijk voor een robot.
    """)
    return


@app.cell(hide_code=True)
def sort_moravec_cell():
    sort_moravec = L.sort("moravec")
    sort_moravec
    return (sort_moravec,)


@app.cell(hide_code=True)
def check_moravec(sort_moravec):
    result_moravec = L.check("moravec", sort_moravec)
    result_moravec
    return (result_moravec,)


@app.cell(hide_code=True)
def hints_moravec():
    L.hints(
        "moravec",
        [
            "De paradox van Moravec, en de gok: rekenen en spellen met regels zijn nieuw voor ons, dus moeilijk voor ons en makkelijk voor een computer. Wat elk kind leert is makkelijk voor ons: zien, pakken en bewegen.",
            "Vier taken gaan over getallen, regels en geheugen; vier over handen en ogen in een wereld die nooit twee keer hetzelfde is.",
            "Moeilijk voor mensen: staartdeling, schaken, \\_\\_\\_ en \\_\\_\\_. Makkelijk voor mensen: koffie, was, \\_\\_\\_ en \\_\\_\\_.",
        ],
        why="**Moeilijk voor mensen, makkelijk voor een computer:** de staartdeling, schaken, duizend nummers en elk potje boter-kaas-en-eieren: getallen, regels en geheugen, en een computer doet dat zonder één vergissing. **Makkelijk voor mensen, moeilijk voor een robot:** koffie in een vreemde keuken, de was, veters en de tafel afruimen: zien, pakken en bewegen tussen dingen die nooit twee keer hetzelfde zijn.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_banned():
    mo.md(r"""
    ### Oefening 4. Welke is verboden?

    Vier AI-systemen, elk in gebruik in de EU.
    """)
    return


@app.cell(hide_code=True)
def choice_banned_cell():
    choice_banned = L.choice(
        "banned",
        question="Welke van deze systemen mag sinds 2 februari 2025 niemand in de EU gebruiken?",
        options={
            "chatbot": "Een chatbot voor vragen over parkeervergunningen op de website van een gemeente, met de melding dat het een AI is",
            "cv": "Een systeem dat sollicitanten rangschikt op het cv",
            "right": "Een systeem dat de emoties van personeel in vergaderingen leest",
            "spam": "Een spamfilter voor de e-mail van al het personeel",
        },
        correct="right",
        why={
            "right": "Artikel 5 verbiedt systemen die de emoties van mensen op het werk en in het onderwijs afleiden, behalve om medische of veiligheidsredenen. Sollicitanten rangschikken mag, als toepassing met hoog risico en strenge eisen; de chatbot moet alleen zeggen dat het een AI is, en voor het spamfilter komen er geen plichten bij.",
            "chatbot": "Een chatbot mag: de chatbot moet mensen vertellen dat het gesprek met een AI is, en deze chatbot doet dat. Welke van de vier verbiedt artikel 5?",
            "cv": "Sollicitanten rangschikken heeft hoog risico: het mag, met strenge eisen voordat iemand het systeem gebruikt. Welke toepassing verbiedt de AI Act helemaal?",
            "spam": "Een spamfilter heeft minimaal risico: de AI Act voegt geen plichten toe. Welke van de vier staat op de lijst van verboden praktijken?",
        },
    )
    choice_banned
    return (choice_banned,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een spel winnen: minimax](/course/open/search-minimax?lang=nl) doorzocht je een spel tot het eind, werk dat makkelijk is voor een computer; in [Wie staat er in de data, en wie ontbreekt?](/course/open/rai-bias-in-data?lang=nl) zag je hoe een model een groep mensen schade kan doen. Deze les zette beide naast elkaar: de paradox van Moravec, over wat moeilijk is voor wie, en de AI Act, met toepassingen van AI ingedeeld naar de schade voor mensen en een korte lijst praktijken die helemaal verboden zijn. Het domein *Mens en maatschappij* gaat veel verder: de geschiedenis en filosofie van AI, hoe mensen denken en wat het brein AI leert, samenwerken met AI, en het recht, het bestuur van AI en de maatschappij. Met *Toon verdieping* aan komt nu *Spam of niet: naive Bayes*, waarin getelde woorden berichten in spam en ok indelen. In de volgende les, *Wat een paper, een preprint en peer review zijn*, ga je zelf onderzoek lezen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_banned, result_counts, result_fine, result_moravec):
    L.wrap_up(result_counts, result_fine, result_moravec, choice_banned)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
