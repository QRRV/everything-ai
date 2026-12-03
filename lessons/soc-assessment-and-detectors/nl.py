# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-assessment-and-detectors. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-assessment-and-detectors", "nl")
    C = L.checks   # false_flags, innocent_share en flagged_by, de verzonnen essays, detectors en scholen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI als tutor: helpt het leren, of neemt het leren over?](/course/open/soc-ai-tutors?lang=nl) en [De regel van Bayes](/course/open/prob-bayes?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_tutors():
    quick_tutors = L.choice(
        "quick-tutors",
        question="In een proef op middelbare scholen oefenden leerlingen wiskunde met een gewone chatbot, en later maakten de leerlingen een toets zonder chatbot. Hoe ging de toets?",
        options={
            "right": "Slechter dan bij de controlegroep, terwijl de cijfers bij het oefenen gestegen waren",
            "better": "Beter dan bij de controlegroep",
            "same": "Geen verschil",
            "skip": "Beter dan ooit, want de chatbot had elke oefenopgave uitgelegd, en zo hadden de leerlingen het antwoord op elk soort opgave al gezien",
        },
        correct="right",
        why={
            "right": "Goed: met een gewone chatbot stegen de cijfers bij het oefenen met 48 procent en daalden de cijfers bij de toets zonder chatbot met 17 procent. Waarom wil een school dan weten wie het huiswerk schreef?",
            "better": "Dat was de hoop, maar bij de toets zonder chatbot scoorde de groep 17 procent lager dan de controlegroep. Wat gebeurde er bij het oefenen? Zie [AI als tutor: helpt het leren, of neemt het leren over?](/course/open/soc-ai-tutors?lang=nl).",
            "same": "De cijfers veranderden wel: omhoog bij het oefenen, en omlaag bij de toets zonder chatbot. Welke kant ging de toets op? Zie [AI als tutor: helpt het leren, of neemt het leren over?](/course/open/soc-ai-tutors?lang=nl).",
            "skip": "De chatbot deed het denkwerk bij het oefenen, en bij de toets zonder chatbot scoorde de groep 17 procent lager dan de controlegroep. Wat maten de cijfers bij het oefenen? Zie [AI als tutor: helpt het leren, of neemt het leren over?](/course/open/soc-ai-tutors?lang=nl).",
        },
    )
    quick_tutors
    return (quick_tutors,)


@app.cell(hide_code=True)
def quick_check_bayes():
    quick_bayes = L.choice(
        "quick-bayes",
        question="Een test voor een zeldzame ziekte klopt in 99 procent van de gevallen, bij zieke en gezonde mensen. Eén op de 10.000 mensen heeft de ziekte. Iemand test positief. Wat is het waarschijnlijkst?",
        options={
            "ill": "De persoon is ziek, want de test klopt in 99 procent van de gevallen",
            "right": "De persoon is gezond: met zo veel gezonde mensen zijn er veel meer onterechte positieve uitslagen dan zieken",
            "half": "Half om half",
            "certain": "De persoon is zeker ziek, want een test met 99 procent goede uitslagen zit bij een positieve uitslag bijna nooit fout, wie de test ook maakt",
        },
        correct="right",
        why={
            "right": "Goed: van 10.000 mensen is er ongeveer 1 ziek en positief, terwijl ongeveer 100 gezonde mensen ook positief testen, en zo is de kans op de ziekte ongeveer 1 procent. Wat gebeurt er als een detector veel onschuldige studenten en weinig fraudeurs bekijkt?",
            "ill": "De 99 procent is de kans op een positieve test voor iemand met de ziekte, niet de kans op de ziekte na een positieve test. Welke groep levert met zo weinig zieken de meeste positieve uitslagen? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "half": "Half om half laat weg hoe zeldzaam de ziekte is: op elke zieke testen ongeveer 100 gezonde mensen positief. Wat doet de prior? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
            "certain": "Een test met 99 procent goede uitslagen zit bij 1 op de 100 gezonde mensen fout, en op elke zieke zijn er 9.999 gezonde mensen. Welke groep levert de meeste positieve uitslagen? Zie [De regel van Bayes](/course/open/prob-bayes?lang=nl).",
        },
    )
    quick_bayes
    return (quick_bayes,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI als tutor: helpt het leren, of neemt het leren over?](/course/open/soc-ai-tutors?lang=nl) verhoogde een gewone chatbot de cijfers bij het oefenen en verlaagde de chatbot de cijfers bij de toets zonder chatbot. Scholen willen weten wie het werk deed: de student of een AI. Veel scholen grijpen naar AI-detectors: programma's met een score voor de kans dat AI een tekst schreef. Alleen kan een detector zich vergissen, en een onterechte melding kan een nul of een beschuldiging van fraude betekenen voor een student zonder enige schuld. In deze les zie je hoe vaak detectors tekst van mensen aanmerken, waarom detectors schrijvers met Engels als tweede taal veel vaker aanmerken, en waarom bij weinig fraudeurs zelfs een detector met weinig fouten veel onschuldige studenten beschuldigt: de basiskansen uit [De regel van Bayes](/course/open/prob-bayes?lang=nl). Je ziet ook online proctoring: software met een webcam houdt studenten in de gaten bij een toets thuis. Daarna tel je de onterechte meldingen van een verzonnen detector per groep. Je berekent het aandeel onschuldige studenten onder de aangemerkte studenten, en je telt de essays met minstens een aantal meldingen.

    **Een voorbeeld uit het dagelijks leven.** Een student schrijft zonder hulp een essay in het Engels, de tweede taal van de student. De docent haalt het essay door een detector, en de detector zegt 80 procent AI. De student schreef elk woord, en moet dat nu aantonen.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_toefl = L.guess(
        "toefl",
        question="Onderzoekers lieten 91 essays beoordelen door zeven AI-detectors. Studenten in China schreven de essays voor de TOEFL, een toets Engels als tweede taal. Hoeveel essays merkte minstens één detector aan als geschreven door AI? Antwoord voordat je verder leest.",
        options={
            "n5": "Ongeveer 5, want mensen schreven alle essays",
            "n20": "Ongeveer 20",
            "n45": "Ongeveer 45",
            "right": "89 van de 91",
        },
        reveal="**89 van de 91.** Minstens één detector merkte 89 van de 91 TOEFL-essays aan als gegenereerd door AI, 97,80 procent, en alle zeven detectors waren het eens over 18 essays, 19,78 procent. Mensen schreven elk van deze essays.",
    )
    guess_toefl
    return (guess_toefl,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een score, geen oordeel.** Een **AI-detector** voor tekst geeft een tekst een score voor de kans dat AI de tekst schreef, en merkt de tekst aan vanaf een drempel. Scholen gebruiken detectors om essays en huiswerk te controleren, vaak in de bestaande software tegen plagiaat: woorden van een ander inleveren als eigen werk.

        **Fouten in beide richtingen.** Een detector kan een tekst van een mens aanmerken, een false positive, en een tekst van AI missen. OpenAI bracht in januari 2023 een classifier voor tekst van AI uit. Volgens OpenAI herkende de classifier 26 procent van de tekst van AI, en merkte de classifier 9 procent van de tekst van mensen onterecht aan als AI. OpenAI waarschuwde dat de classifier geen hoofdrol mocht spelen bij beslissingen, en haalde de classifier in juli 2023 weg wegens de lage trefzekerheid. Turnitin, een bedrijf met software tegen plagiaat op veel scholen, meldde in 2023 een false positive rate van ongeveer 4 procent per zin, en raadde docenten aan een score te gebruiken om een gesprek te beginnen, niet om een conclusie te trekken. Debora Weber-Wulff en anderen testten in 2023 twaalf openbare tools en twee commerciële systemen, en vonden de beschikbare tools niet trefzeker en niet betrouwbaar. De meeste fouten gingen de andere kant op: tekst van AI ging door voor tekst van een mens. Tools werden nog veel slechter als iemand de tekst verhulde, bijvoorbeeld door de tekst te herschrijven.

        **Nadeel voor schrijvers van een tweede taal.** Weixin Liang en anderen lieten zeven populaire detectors los op 91 TOEFL-essays van mensen, van een Chinees onderwijsforum: essays voor een toets Engels als tweede taal. Ook beoordeelden de detectors 88 essays van Amerikaanse leerlingen uit het achtste leerjaar. Bij de Amerikaanse essays zaten de detectors er bijna nooit naast. Bij de TOEFL-essays merkten de detectors gemiddeld 61,22 procent aan als geschreven door AI; minstens één detector merkte 89 van de 91 aan, en alle zeven waren het eens over 18. Volgens de auteurs ligt de oorzaak in een beperkte variatie in taal en woordkeus: een detector ziet eenvoudige, voorspelbare woorden als een teken van AI. De false positive rate daalde van 61,22 naar 11,77 procent toen de onderzoekers ChatGPT de TOEFL-essays lieten herschrijven, met de vraag om de woordkeus van een moedertaalspreker na te bootsen. Met simpelere woorden in de Amerikaanse essays steeg het aandeel onterechte meldingen van gemiddeld 5,19 naar 56,65 procent. Bij essays van ChatGPT daalde de herkenning van 100 naar 13 procent, na een herschrijving in literaire taal. Een fraudeur glipt zo met één prompt langs de detector, terwijl een schrijver met eenvoudige woorden en zonder fraude een melding krijgt. Volgens de auteurs zelf zijn de steekproeven klein, en de auteurs waarschuwen tegen detectors in het onderwijs, vooral bij werk van schrijvers met Engels als tweede taal.

        **Weinig fraudeurs, veel valse meldingen.** Hier komt de regel van Bayes om de hoek kijken. Neem 1.000 studenten, en stel dat 50 van de studenten AI het essay laten schrijven. Een detector betrapt 90 procent van deze fraudeurs, 45 studenten, en merkt 1 procent van de 950 anderen onterecht aan, gemiddeld 9,5 studenten. Van de 54,5 aangemerkte studenten deden 9,5 niets fout: 17 procent. Bij een false positive rate van 4 procent is het 46 procent. Met de 26 en 9 procent van de classifier van OpenAI treft op een school met 1 fraudeur op de 100 zelfs 97 procent van de meldingen onschuldige studenten. Deze sommen zijn van de course zelf. Dit is de basiskans aan het werk: bij weinig fraudeurs geeft een kleine false positive rate, over alle onschuldige studenten, toch veel valse meldingen. En een aangemerkte student kan maar moeilijk aantonen dat de tekst echt eigen werk is.

        **Thuis in de gaten gehouden.** **Online proctoring** is toezicht op een tentamen thuis, via software met de webcam, de microfoon en het scherm van de student, vaak met AI voor het aanwijzen van verdacht gedrag, zoals een gezicht buiten beeld. Studenten laten zo software in huis meekijken, een kwestie van privacy, en de gezichtsdetectie kan bij sommige groepen vaker falen. Bij de VU in Amsterdam klaagde een student dat de toetssoftware Proctorio het gezicht van de student niet herkende, en de student vermoedde dat de donkere huidskleur de oorzaak was; pas met een extra lamp werkte de software. Het College voor de Rechten van de Mens onderzocht of de student in de coronatijd was gediscrimineerd door het algoritme van Proctorio. In oktober 2023 oordeelde het College dat er in dit geval geen discriminatie was: de universiteit liet zien dat de student niet vaker problemen had met inloggen dan andere studenten. Wel oordeelde het College dat de VU de klacht niet zorgvuldig genoeg had behandeld, en volgens NL Times vond het College het heel goed mogelijk dat Proctorio of vergelijkbare AI-software tot discriminatie kan leiden.

        **Wat dit betekent.** Een score van een detector is een gok, geen zekerheid. De score kan in beide richtingen fout zitten en zit bij sommige groepen vaker fout. Bij weinig fraudeurs treft een groot deel van de meldingen onschuldige studenten. Een zorgvuldige school gebruikt een score hooguit om een gesprek te beginnen, zoals Turnitin zelf aanraadt, en past liever de toets aan: schrijven op school, kladversies, een mondeling, een gesprek over het werk.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen data. `false_flags` geeft voor elke groep essays van mensen het percentage dat een detector aanmerkt vanaf een drempel. `innocent_share` geeft met de regel van Bayes het aandeel aangemerkte studenten zonder fraude. En `flagged_by` geeft het percentage essays dat minstens een aantal detectors aanmerkt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan de gemiddelde false positive rate van de zeven detectors van Liang en anderen: 61,22 procent op de TOEFL-essays, 5,19 procent op de Amerikaanse essays, 11,77 procent op de TOEFL-essays met rijkere woorden en 56,65 procent op de Amerikaanse essays met simpelere woorden. Daaronder de aangemerkte studenten van de 1.000 op drie verzonnen scholen, volgens de sommen van de course: donker voor betrapte fraudeurs, licht voor onschuldig aangemerkte studenten.

        **De data in code.** `C.SCORES` is een dict met twee verzonnen groepen van 20 essays, allemaal door mensen geschreven: `"non-native"`, van schrijvers met Engels als tweede taal, en `"native"`, van moedertaalsprekers. Elk essay heeft een AI-score van 0 tot 100 van één verzonnen detector. De detector zegt AI vanaf `C.THRESHOLD`: de score `50`. `C.RESULTS` is een lijst van 50 verzonnen essays van schrijvers met Engels als tweede taal, elk een lijst van 7 waarden, één voor elke verzonnen detector: `True` als deze detector het essay aanmerkt. `C.SETTINGS` bevat drie verzonnen scholen, elk als `(cheat_rate, catch_rate, false_rate)`.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-detector** | ee-ie-die-TEK-tor | een programma met een score voor de kans dat AI een tekst schreef, en een melding vanaf een drempel | `false_flags` |
        | **false positive rate** | fols POZ-zie-tiv reet | het aandeel teksten van mensen dat een detector onterecht aanmerkt als AI | `false_rate` |
        | **basiskans** | BAA-sis-kans | hoe vaak iets voorkomt zonder enige test, hier het aandeel studenten met fraude; in het Engels *base rate* | `cheat_rate` |
        | **online proctoring** | ON-lain PROK-tuh-ring | toezicht op een tentamen thuis via software met de webcam, de microfoon en het scherm van de student | |
        | **plagiaat** | plaa-gie-AAT | woorden of ideeën van een ander inleveren als eigen werk | |
        """),
        L.watch_out("De essays, de scores, de detectors en de scholen zijn verzonnen door de course: deze getallen tonen de ideeën van de bronnen, geen metingen. De verzonnen uitkomsten geven ongeveer de 97,80, 19,78 en 61,22 procent van Liang en anderen."),
        L.watch_out("Liang en anderen testten 91 TOEFL-essays en 88 Amerikaanse essays, kleine steekproeven volgens de auteurs zelf, en detectors veranderen per versie. Het patroon telt meer dan de percentages tot achter de komma."),
        L.watch_out("Een score van een detector is een gok over een tekst: de score stelt geen fraude vast."),
        L.watch_out("De 17, 46 en 97 procent zijn sommen van de course met verzonnen basiskansen. Op een echte school weet niemand hoeveel studenten fraude plegen, en juist dat getal bepaalt hoeveel meldingen fout zijn."),
        L.watch_out("Eenvoudige woorden zijn geen teken van AI: veel schrijvers van een tweede taal schrijven zo."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Om een AI-detector te beoordelen, of een beslissing op basis van een detector:

        1. Vraag hoe vaak de detector teksten van mensen aanmerkt, en bij welke groepen, niet alleen hoe vaak de detector AI betrapt.
        2. Schat hoeveel studenten fraude plegen: de basiskans.
        3. Bereken met de regel van Bayes hoeveel aangemerkte studenten niets fout deden.
        4. Gebruik een melding hooguit om een gesprek te beginnen, nooit als vonnis.
        5. Kies liever toetsen met het leren zelf in beeld: schrijven op school, kladversies, een mondeling.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in de data van de les? De cel gaat door de groepen in `C.SCORES` en laat de eerste score van elke groep zien, met het aantal essays erin. Daarna laat de cel `C.THRESHOLD` zien, het aantal essays in `C.RESULTS` met het eerste essay, en de zorgvuldige school uit `C.SETTINGS`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    for name, scores in C.SCORES.items():
        print(name, scores[0], len(scores))

    print(C.THRESHOLD)
    print(len(C.RESULTS), C.RESULTS[0])
    print(C.SETTINGS["careful"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Elke groep heeft `20` essays. Het eerste essay van de groep `"non-native"` scoort `72`, boven de drempel van `50`; het eerste van de groep `"native"` scoort `12`. `C.RESULTS` bevat `50` essays, en vier van de zeven detectors merken het eerste essay aan: `[True, True, True, True, False, False, False]`. De zorgvuldige school is `(0.05, 0.9, 0.01)`: 5 op de 100 studenten plegen fraude, de detector betrapt 90 procent van deze fraudeurs, en de detector merkt 1 procent van de anderen aan. In oefening 1 telt `false_flags` de onterechte meldingen van elke groep; in oefening 2 berekent `innocent_share` hoeveel aangemerkte studenten onschuldig zijn; in oefening 3 telt `flagged_by` de essays met minstens een aantal meldingen.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_false_flags():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Onterechte meldingen per groep

        `false_flags(groups, threshold)` geeft voor elke groep essays het percentage dat de detector aanmerkt als geschreven door AI, afgerond op een geheel getal. Mensen schreven elk essay in deze groepen: elke melding is een false positive. `groups` is een dict zoals `C.SCORES`, met een lijst AI-scores voor elke groep, en `threshold` is de score vanaf waar de detector AI zegt. `rates` begint als een lege dict. De buitenste `for`-regel gaat door `groups.items()`: `name` is een groep, en `scores` de lijst van de groep. Voor elke groep begint `flagged` bij `0`, en de binnenste `for`-regel gaat door `scores`: als de voorwaarde na `if` klopt voor een `score`, telt `flagged += 1` deze score mee. De laatste regel maakt van de telling een percentage met `round` en `len`. Vervang de `...` door de voorwaarde.

        De check roept eerst `false_flags(C.SCORES, 50)` aan, en dat moet `{"non-native": 60, "native": 5}` geven. Daarna `false_flags({"essays": [30, 50, 70, 90]}, 50)`, en dat moet `{"essays": 75}` geven. Daarna volgen meer gevallen, onder andere met andere drempels.
        """),
        L.task("Laat de `if` een score tellen vanaf `threshold`: gelijk aan `threshold` of hoger."),
    ])
    return


@app.cell(hide_code=True)
def exercise_false_flags():
    box_false_flags = L.code_box("false_flags", lines=10)
    box_false_flags
    return (box_false_flags,)


@app.cell(hide_code=True)
def check_false_flags(box_false_flags):
    result_false_flags = L.check("false_flags", box_false_flags.value)
    result_false_flags
    return (result_false_flags,)


@app.cell(hide_code=True)
def hints_false_flags():
    L.hints(
        "false_flags",
        [
            "De voorwaarde hoort waar te zijn als `score` minstens gelijk is aan `threshold`. Python vergelijkt twee getallen met `<`, `>`, `<=` en `>=`. Welke daarvan klopt ook als de twee getallen gelijk zijn?",
            "Reken het na voor `C.SCORES[\"non-native\"]`: 12 van de 20 scores zijn `50` of meer, waarvan één precies `50`, en 12 van de 20 is `60` procent. Een verborgen geval is `false_flags({\"b\": [10, 20]}, 15)`, en dat moet `{\"b\": 50}` geven.",
            "`            if score ___ threshold:`",
        ],
        why="`score >= threshold` telt elke score vanaf de drempel van deze aanroep. De check laat eerst gevallen met een drempel van 50 zien, en daar geeft `score >= 50` hetzelfde; alleen moet `false_flags(C.SCORES, 80)` het antwoord `{\"non-native\": 25, \"native\": 0}` geven, niet `{\"non-native\": 60, \"native\": 5}`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_innocent_share():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Onschuldig onder de aangemerkten

        `innocent_share(cheat_rate, catch_rate, false_rate)` geeft van alle studenten met een melding van de detector het percentage zonder fraude, afgerond op een geheel getal. `cheat_rate` is het aandeel studenten met fraude, zoals `0.05` voor 5 op de 100; `catch_rate` is het aandeel fraudeurs dat de detector aanmerkt; en `false_rate` is de false positive rate van de detector: het aandeel onschuldige studenten dat de detector toch aanmerkt. `caught` is het aandeel van alle studenten met fraude en een melding, en `innocent` het aandeel van alle studenten zonder fraude en toch met een melding. De laatste regel maakt van `share` een percentage met `round`. Vervang de `...` door het aandeel onschuldige studenten onder de aangemerkte studenten.

        De check roept eerst `innocent_share(0.05, 0.9, 0.01)` aan, en dat moet `17` geven. Daarna `innocent_share(0.05, 0.9, 0.04)`, en dat moet `46` geven. Daarna volgen meer gevallen, onder andere met een ander aandeel fraudeurs.
        """),
        L.task("Maak van `share` de aangemerkte studenten zonder fraude, gedeeld door alle aangemerkte studenten."),
    ])
    return


@app.cell(hide_code=True)
def exercise_innocent_share():
    box_innocent_share = L.code_box("innocent_share", lines=6)
    box_innocent_share
    return (box_innocent_share,)


@app.cell(hide_code=True)
def check_innocent_share(box_innocent_share):
    result_innocent_share = L.check("innocent_share", box_innocent_share.value)
    result_innocent_share
    return (result_innocent_share,)


@app.cell(hide_code=True)
def hints_innocent_share():
    L.hints(
        "innocent_share",
        [
            "`share` hoort het deel van alle aangemerkte studenten zonder fraude te bevatten. Alle aangemerkte studenten samen zijn `innocent` en `caught`. Wat deel je door wat?",
            "Reken het na voor het eerste geval: `caught` is `0.05 * 0.9`, en dat is `0.045`, en `innocent` is `0.95 * 0.01`, en dat is `0.0095`. Samen is dat `0.0545`, en `0.0095 / 0.0545` is ongeveer `0.17`, en zo `17`. Een verborgen geval is `innocent_share(0.01, 0.26, 0.09)`, en dat moet `97` geven.",
            "`    share = innocent ___ (innocent ___ caught)`",
        ],
        why="`innocent / (innocent + caught)` deelt de onschuldige aangemerkte studenten door alle aangemerkte studenten. De check laat eerst gevallen zien met beide keren `0.045` voor `caught`, en daar geeft `innocent / (innocent + 0.045)` hetzelfde; alleen moet `innocent_share(0.5, 0.9, 0.01)` het antwoord `1` geven, niet `10`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_flagged_by():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoeveel detectors het eens zijn

        `flagged_by(results, needed)` geeft het percentage essays met een melding van minstens `needed` detectors, afgerond op een geheel getal. `results` is een lijst zoals `C.RESULTS`: voor elk essay een lijst `flags` met `True` voor elke detector met een melding, en `False` voor elke detector zonder melding. `hits` begint bij `0`, en de `for`-regel gaat door `results`: als de voorwaarde na `if` klopt voor `flags`, telt `hits += 1` het essay mee. De laatste regel maakt van de telling een percentage met `round` en `len`. De methode `count` van een lijst telt hoe vaak een waarde in de lijst staat: `[True, False, True].count(True)` is `2`. Vervang de `...` door de voorwaarde: minstens `needed` waarden in `flags` zijn `True`.

        De check roept eerst `flagged_by(C.RESULTS, 1)` aan, en dat moet `98` geven. Daarna `flagged_by(C.RESULTS, 7)`, en dat moet `20` geven. Daarna volgen meer gevallen, onder andere met minder detectors.
        """),
        L.task("Laat de `if` een essay tellen als minstens `needed` van de waarden `True` zijn."),
    ])
    return


@app.cell(hide_code=True)
def exercise_flagged_by():
    box_flagged_by = L.code_box("flagged_by", lines=7)
    box_flagged_by
    return (box_flagged_by,)


@app.cell(hide_code=True)
def check_flagged_by(box_flagged_by):
    result_flagged_by = L.check("flagged_by", box_flagged_by.value)
    result_flagged_by
    return (result_flagged_by,)


@app.cell(hide_code=True)
def hints_flagged_by():
    L.hints(
        "flagged_by",
        [
            "De voorwaarde hoort waar te zijn als minstens `needed` van de waarden in `flags` gelijk zijn aan `True`. De methode `count` van een lijst telt hoe vaak een waarde erin staat, en `>=` vraagt of een getal minstens even groot is als een ander getal. Hoe combineer je deze twee?",
            "Reken het na voor het eerste essay van `C.RESULTS`, `[True, True, True, True, False, False, False]`: vier detectors merken het essay aan, en het essay telt mee als `needed` gelijk is aan `4` of kleiner. Een verborgen geval is `flagged_by([[True, False], [False, False]], 1)`, en dat moet `50` geven.",
            "`        if flags.count(___) >= ___:`",
        ],
        why="`flags.count(True) >= needed` telt elk essay met minstens `needed` meldingen, bij elk aantal detectors. De check laat eerst lijsten van 7 detectors zien, en daar geeft `7 - flags.count(False) >= needed` hetzelfde; alleen moet `flagged_by([[True, False], [False, False]], 1)` het antwoord `50` geven, niet `100`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een verzonnen universiteit koopt een AI-detector en wil elk essay met een score boven 50 een nul geven. Bij een proef met de essays van vorig jaar merkt de detector 3 van de 100 essays aan.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welk plan past het best bij de les?",
        options={
            "zero": "Geef elk aangemerkt essay een nul, want de detector heeft meestal gelijk",
            "right": "Gebruik een score alleen om een gesprek te beginnen, en beoordeel het werk met kladversies of een mondeling",
            "higher": "Verhoog de drempel naar 90 en houd de nullen",
            "all": "Haal elk essay door zeven detectors en geef een nul zodra één detector het essay aanmerkt, zodat geen enkele fraudeur door de mazen van het net glipt",
        },
        correct="right",
        why={
            "right": "Goed: een score is een gok, fout in beide richtingen en vaker fout bij sommige schrijvers, en een gesprek over het werk of een mondeling laat zien wat de student kan. Waarom bepaalt de basiskans hoeveel meldingen fout zijn?",
            "zero": "Meestal gelijk is niet genoeg: bij weinig fraudeurs komen veel aangemerkte essays van onschuldige studenten, en schrijvers van een tweede taal krijgen veel vaker een melding. Wat moet je weten om te zeggen hoeveel meldingen fout zijn?",
            "higher": "Een hogere drempel merkt minder onschuldige studenten aan, maar nog altijd een paar, en elke nul rust nog op een gok. Wat kan de universiteit gebruiken in plaats van een nul?",
            "all": "Met zeven detectors en één melding als genoeg krijgt bijna elk essay een melding: minstens één van zeven detectors merkte 89 van de 91 TOEFL-essays van mensen aan. Wat betekent dat voor de onschuldige studenten?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI als tutor: helpt het leren, of neemt het leren over?](/course/open/soc-ai-tutors?lang=nl) was hulp bij het werk iets anders dan leren, en scholen willen weten wie het werk deed; hier zag je waarom een detector dat niet kan beslissen. Volgens jouw `false_flags` merkt de verzonnen detector 60 procent van de essays van schrijvers met Engels als tweede taal aan en 5 procent van de essays van moedertaalsprekers, terwijl mensen alle essays schreven. Volgens jouw `innocent_share` zijn op de zorgvuldige school 17 van elke 100 aangemerkte studenten onschuldig, 46 bij 4 procent onterechte meldingen, en 97 met de cijfers van de teruggetrokken classifier van OpenAI: de basiskansen uit [De regel van Bayes](/course/open/prob-bayes?lang=nl) aan het werk. Volgens jouw `flagged_by` merkt minstens één van zeven verzonnen detectors 98 procent van de essays aan, dicht bij de 97,80 procent van Liang en anderen. Hierna volgt op de route van dit domein *AI-geletterdheid en beleid op school*: wat studenten over AI horen te leren, en hoe een school regels voor AI opstelt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_false_flags, result_flagged_by, result_innocent_share):
    L.wrap_up(result_false_flags, result_innocent_share, result_flagged_by, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
