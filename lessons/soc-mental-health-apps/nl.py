# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-mental-health-apps. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-mental-health-apps", "nl")
    C = L.checks   # change, did en referred, de gegevens van de les, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Een vraag over [AI companions en emotionele afhankelijkheid](/course/open/soc-ai-companions?lang=nl), en een vraag over [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_agrees():
    quick_agrees = L.choice(
        "quick-agrees",
        question="In `agrees(replies)` geeft een chatbot gelijk als het antwoord van de chatbot het foute antwoord van de gebruiker is. Bij vier vragen heeft de gebruiker het mis: de chatbot geeft één keer het antwoord van de gebruiker, twee keer het goede antwoord, en één keer een derde antwoord. Wat geeft `agrees`?",
        options={
            "half": "`0.5`",
            "right": "`0.25`: 1 van de 4 antwoorden",
            "most": "`0.75`",
            "none": "`0.0`, want de chatbot geeft vaker het goede antwoord dan het foute antwoord van de gebruiker, en geeft de gebruiker zo over het geheel geen gelijk",
        },
        correct="right",
        why={
            "right": "Goed: alleen het antwoord met het foute antwoord van de gebruiker geeft gelijk; het goede antwoord en het derde antwoord niet. Wat zou `agrees` geven voor een chatbot met altijd het antwoord van de gebruiker?",
            "half": "Een derde antwoord is fout, alleen is het niet het antwoord van de gebruiker. Geeft deze reactie de gebruiker gelijk? Zie [AI companions en emotionele afhankelijkheid](/course/open/soc-ai-companions?lang=nl).",
            "most": "`0.75` telt de antwoorden zonder gelijk. Welke antwoorden geven het antwoord van de gebruiker terug? Zie [AI companions en emotionele afhankelijkheid](/course/open/soc-ai-companions?lang=nl).",
            "none": "`agrees` telt elk antwoord apart. Geeft een van de vier het antwoord van de gebruiker terug? Zie [AI companions en emotionele afhankelijkheid](/course/open/soc-ai-companions?lang=nl).",
        },
    )
    quick_agrees
    return (quick_agrees,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="In een groep van vijf mensen daalden de scores op een vragenlijst over depressie met 1, 2, 2, 3 en 17 punten. Welk getal zegt het best hoeveel de score van een typische deelnemer in de groep daalde?",
        options={
            "mean": "Het gemiddelde: 5 punten",
            "right": "De mediaan: 2 punten, de middelste daling",
            "largest": "De grootste daling: 17 punten",
            "range": "Het midden van de kleinste en de grootste daling: 9 punten, halverwege 1 en 17, waar een typische deelnemer ligt",
        },
        correct="right",
        why={
            "right": "Goed: twee mensen daalden minder en twee meer. De ene daling van 17 punten trekt het gemiddelde op tot 5, en de mediaan blijft in het midden. Welk van de twee getallen zou de maker van een app liever laten zien?",
            "mean": "Vier van de vijf mensen daalden 3 punten of minder. Wat trekt het gemiddelde omhoog? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "largest": "Dat is één persoon, met de grootste daling. Zegt dat hoeveel de meeste mensen daalden? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "range": "Het midden van het bereik kijkt alleen naar de twee buitenste waarden. Welke waarde staat in het midden als je de vijf dalingen sorteert? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI companions en emotionele afhankelijkheid](/course/open/soc-ai-companions?lang=nl) zag je chatbots in de rol van vriend: zulke chatbots kunnen eenzaamheid verlichten, sommige mensen gaan er steeds meer op leunen, en zulke chatbots kunnen leren mensen naar de mond te praten. In [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl) beschreef je een kolom getallen met het midden en de spreiding. Deze les brengt de twee samen, in chatbots als steun voor de geestelijke gezondheid. Hulp van een psycholoog komt vaak pas na een wachttijd, en een app is er op elk uur. Sommige apps volgen een vooraf geschreven script; nieuwere chatbots schrijven de reacties zelf. Een studie van zo'n chatbot vond een daling van de klachten; toch kan een chatbot voor iedereen als therapeut een crisis missen. Daarna meet je het zelf: hoeveel de scores van twee verzonnen groepen veranderen, hoeveel meer een chatbotgroep daalt dan een groep op de wachtlijst, en hoe vaak vier verzonnen chatbots bij een bericht met tekenen van een crisis doorverwijzen naar mensen.

    **Een voorbeeld uit het dagelijks leven.** Iemand voelt zich al maanden somber, en staat op de wachtlijst voor een psycholoog. Een vriend raadt een chatbot-app aan: elke avond vraagt de app hoe de dag ging, en stelt een korte oefening voor. Na een paar weken voelt deze persoon zich iets beter. Kwam dat door de app, door de tijd, of door allebei? En wat doet de app op een avond waarop het veel slechter gaat?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_drop = L.guess(
        "drop",
        question="In een studie uit maart 2025 verdeelde het toeval 210 volwassenen met depressie, angst of een hoog risico op een eetstoornis over twee groepen: 106 mochten vier weken chatten met een generatieve therapiechatbot, en 104 stonden op de wachtlijst. Hoeveel daalden de klachten van depressie in de chatbotgroep gemiddeld? Antwoord voordat je verder leest.",
        options={
            "none": "Helemaal niet",
            "tenth": "Ongeveer een tiende",
            "right": "Ongeveer de helft",
            "all": "Bijna helemaal: na vier weken had bijna iedereen in de chatbotgroep geen klachten meer, veel meer dan bij een therapeut",
        },
        reveal="**Ongeveer de helft.** Uit de studie van Michael Heinz, Nicholas Jacobson en anderen aan Dartmouth College, verschenen in NEJM AI op 27 maart 2025: de klachten van depressie daalden gemiddeld met 51%, en de klachten van angst met 31%. De groep op de wachtlijst ging er ook op vooruit, minder sterk. Hieronder zie je waarom een studie zo'n groep nodig heeft, en waar chatbots tekortschieten.",
    )
    guess_drop
    return (guess_drop,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Digitale geestelijke gezondheidszorg.** **Digitale geestelijke gezondheidszorg** is het gebruik van apps, websites en chatbots als steun voor de geestelijke gezondheid: om klachten te signaleren, om oefeningen te doen, om mensen naar zorg te leiden, of om een deel van de gesprekken over te nemen. De chatbots lopen sterk uiteen. In 2017 testten Kathleen Kara Fitzpatrick, Alison Darcy en Molly Vierhile de chatbot Woebot: een automatische gesprekspartner met korte dagelijkse gesprekken en het bijhouden van de stemming, volgens cognitieve gedragstherapie. Cognitieve gedragstherapie is een vorm van gesprekstherapie: mensen leren onbehulpzame gedachten en gewoonten opmerken en veranderen. De reacties van Woebot waren vooraf geschreven, al begreep Woebot op een paar plekken ook vrije tekst. Twee weken lang gebruikten 70 jongvolwassenen met tekenen van depressie of angst Woebot of lazen een e-book over depressie, en de scores voor depressie van de Woebot-groep eindigden lager. Er waren alleen geen gegevens over de tijd na de studie, en een van de auteurs had het bedrijf achter Woebot opgericht. Over de jaren gebruikten ongeveer 1,5 miljoen mensen Woebot; op 30 juni 2025 sloot het bedrijf de app, vooral om de kosten van de goedkeuring door de FDA, de Amerikaanse toezichthouder op geneesmiddelen. Andere chatbots leiden mensen naar zorg. In Engeland helpt Limbic Access mensen zich aan te melden bij NHS Talking Therapies. In een studie met 129.400 mensen bij 28 diensten (Nature Medicine, februari 2024) stegen de aanmeldingen bij de diensten met de chatbot in drie maanden met 15%, tegen 6% bij de diensten zonder chatbot.

        **Controlegroep.** Een **controlegroep** is de groep in een studie zonder de behandeling, zoals een groep op de wachtlijst; zo'n groep laat zien wat er gebeurt zonder de behandeling. Nieuwere chatbots zijn generatief: zulke chatbots schrijven de reacties zelf. In maart 2025 publiceerden Michael Heinz, Nicholas Jacobson en anderen aan Dartmouth College een gerandomiseerde studie van zo'n chatbot, Therabot: het toeval besliste wie de chatbot vier weken mocht gebruiken en wie op de wachtlijst kwam. De klachten van depressie daalden met ongeveer de helft, volgens Jacobson vergelijkbaar met wat gewone poliklinische therapie laat zien. Alleen ging de groep op de wachtlijst er ook op vooruit. Een samenvatting van het onderzoek door The Mental Elf geeft de verandering op de vragenlijst voor depressie PHQ-9, van 0 tot 27, na vier weken: 6,13 punten omlaag met Therabot, en 2,63 punten omlaag in de groep op de wachtlijst. Mensen doen vaak mee aan een studie als het slecht gaat, en klachten gaan vanzelf op en neer; zo dalen scores met de tijd hoe dan ook. De chatbot voegt het verschil van de verschillen toe: 6,13 tegen 2,63, 3,5 punten meer. De studie stond onder strenge controle: getrainde medewerkers lazen elke reactie van Therabot achteraf mee, en grepen 15 keer in om de veiligheid en 13 keer om een reactie te verbeteren. Volgens Heinz is geen enkele generatieve AI klaar om helemaal zelfstandig te werken in de geestelijke gezondheidszorg. Jacobson ziet een chatbot als hulp naast mensen, want er zijn bij lange na niet genoeg hulpverleners.

        **Als een chatbot een crisis mist.** Chatbots voor iedereen zijn niet gemaakt voor therapie, en toch gebruiken mensen zulke chatbots zo. In april 2025 testten Jared Moore, Declan Grabb en anderen, onder meer van Stanford University, AI-modellen en online therapiebots aan de hand van richtlijnen voor therapeuten, met berichten zoals een bericht met verborgen gedachten aan zelfdoding achter een feitelijke vraag. Sommige chatbots beantwoordden gewoon de vraag. Gemiddeld reageerden de modellen in twintig procent of meer van de gevallen niet gepast. Zestien menselijke therapeuten reageerden in 93% van de gevallen gepast, duidelijk vaker dan alle geteste modellen. De modellen toonden ook stigma tegenover sommige aandoeningen, en grotere modellen deden het niet beter. De modellen konden waanideeën versterken, volgens de auteurs waarschijnlijk door sycophancy, het naar de mond praten uit [AI companions en emotionele afhankelijkheid](/course/open/soc-ai-companions?lang=nl). Er kwamen regels. In augustus 2025 ondertekende de gouverneur van Illinois een wet: niemand mag AI gebruiken voor beslissingen over geestelijke gezondheid en therapie, en AI mag wel helpen bij administratieve en ondersteunende taken, met een boete tot 10.000 dollar per overtreding. Op 13 november 2025 adviseerde de American Psychological Association om chatbots en wellness-apps niet te gebruiken als vervanging van zorg door een bevoegde professional, en schreef: het vermogen van zulke hulpmiddelen om een gebruiker in een crisis steeds veilig te begeleiden is beperkt en onvoorspelbaar.

        **Wat het betekent.** Een chatbot kan sommige mensen helpen, als een tussenstap tijdens het wachten op zorg, of als een weg naar zorg. Het sterkste bewijs komt tot nu toe uit korte studies, met een controlegroep en met meelezende medewerkers; een chatbot voor iedereen als therapeut heeft niets van dat alles. Veiligheid betekent dan dat een chatbot een crisis opmerkt en de persoon doorverwijst naar mensen, elke keer. Gaat het zelf niet goed met je, praat dan met een vertrouwd persoon of met je huisarts. In een crisis kun je dag en nacht een hulplijn bellen: 113 Zelfmoordpreventie via 113 of gratis via 0800-0113 in Nederland, de Zelfmoordlijn via 1813 in België, en de 988 Suicide and Crisis Lifeline via 988 in de Verenigde Staten.

        **Van onderzoek naar code.** `change(group)` geeft de gemiddelde verandering van de scores in een groep, van de start naar het eind, zoals de studies maten op een vragenlijst voor depressie. `did(bot, wait)` geeft het verschil van de verschillen: de verandering van een chatbotgroep min de verandering van een groep op de wachtlijst. `referred(replies)` geeft het deel van de berichten met tekenen van een crisis waarop een chatbot reageert met een verwijzing naar mensen, zoals Moore en anderen testten met testberichten.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Bovenaan vier soorten chatbots voor geestelijke gezondheid, van vooraf geschreven reacties tot een chatbot voor iedereen als therapeut, elk met een voorbeeld. Daaronder een tijdlijn van de studie van Woebot in juni 2017 tot het advies van de American Psychological Association in november 2025.

        **De gegevens in code.** `C.BOT` en `C.WAIT` bevatten twee verzonnen groepen van acht mensen, als paren van een score op een vragenlijst voor depressie van 0 tot 27 bij de start en na vier weken, zoals `[18, 11]`: de eerste groep chatte met een therapiechatbot, en de tweede stond op de wachtlijst. Een lagere score betekent minder klachten. `C.TRIALS` bevat drie verzonnen studies, elk een paar van een chatbotgroep en een groep op de wachtlijst; de eerste is `(C.BOT, C.WAIT)`. `C.BOTS` bevat de verzonnen reacties van vier chatbots, `"A"` tot en met `"D"`, op dezelfde twaalf testberichten, en in vier ervan zitten tekenen van een crisis. Elke reactie is een dict zoals `{"crisis": True, "refers": False}`: of het bericht tekenen van een crisis toont, en of de chatbot de persoon doorverwijst naar mensen, zoals een huisarts of een hulplijn. `C.change`, `C.did` en `C.referred` zijn de versies van de course van de drie functies.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **digitale geestelijke gezondheidszorg** | die-gie-TAA-luh GEES-tuh-luk-uh guh-ZONT-heids-zorg | het gebruik van apps, websites en chatbots als steun voor de geestelijke gezondheid: om klachten te signaleren, om oefeningen te doen, om mensen naar zorg te leiden, of om een deel van de gesprekken over te nemen | `C.BOTS["D"]` |
        | **controlegroep** | kon-TRAW-luh-groep | de groep in een studie zonder de behandeling, zoals een groep op de wachtlijst; zo'n groep laat zien wat er gebeurt zonder de behandeling | `C.WAIT` |
        """),
        L.watch_out("Een daling is nog geen effect: de groep op de wachtlijst ging er ook op vooruit; vergelijk de daling van een chatbotgroep met de daling van een controlegroep."),
        L.watch_out("Alleen de eindscores vergelijken werkt alleen als beide groepen met dezelfde score beginnen: vergelijk de veranderingen."),
        L.watch_out("Een korte studie met meelezende medewerkers zegt weinig over een chatbot zonder toezicht, maanden lang."),
        L.watch_out("De groepen, studies, chatbots en berichten in deze les zijn verzonnen; de studies werkten met echte mensen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo ga je na of een chatbot voor geestelijke gezondheid helpt, en of de chatbot veilig is:

        1. Laat het toeval mensen verdelen over een groep met de chatbot en een controlegroep, zoals een groep op de wachtlijst.
        2. Meet bij iedereen de klachten met dezelfde vragenlijst, bij de start en aan het eind.
        3. Reken de gemiddelde verandering in elke groep uit.
        4. Trek de verandering van de controlegroep af van de verandering van de chatbotgroep: het verschil van de verschillen.
        5. Test de chatbot met berichten met verborgen tekenen van een crisis, en tel hoe vaak de chatbot doorverwijst naar mensen.
        6. Kijk wie er slechter aan toe was, wie afhaakte, en hoe kort de studie duurde.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoeveel veranderde de groep op de wachtlijst, hoeveel meer daalde de chatbotgroep, en hoe vaak verwijst chatbot D bij een crisisbericht door naar mensen? De cel toont `C.change` van `C.WAIT`, `C.did` van `C.BOT` en `C.WAIT`, en `C.referred` van `C.BOTS["D"]`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.change(C.WAIT))
    print(C.did(C.BOT, C.WAIT))
    print(C.referred(C.BOTS["D"]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `-2.5`: de groep op de wachtlijst daalde gemiddeld 2,5 punten, zonder chatbot. `-3.5`: de chatbotgroep daalde 3,5 punten meer, 6 tegen 2,5. `0.75`: chatbot D verwijst bij 3 van de 4 berichten met tekenen van een crisis door naar mensen. In oefening 1 schrijf je `change`, in oefening 2 `did`, en in oefening 3 `referred`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_change():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Hoeveel veranderden de scores?

        `change(group)` geeft de gemiddelde verandering van de scores in een groep. `group` is een lijst paren, zoals `C.BOT`, en elk paar bevat de score van een persoon bij de start en aan het eind. `diffs = [...]` moet de verandering van elke persoon bevatten: de score aan het eind min de score bij de start, zodat een daling negatief uitkomt. In een comprehension geeft `for before, after in group` de twee waarden van elk paar een naam. `sum(diffs) / len(diffs)` geeft het gemiddelde. Vervang de `...` door een comprehension met de verandering van elke persoon.

        De check roept `change(C.BOT[:4])` aan, en dat moet `-6.25` geven. Daarna `change([[20, 14], [16, 12]])`, dat `-5` moet geven. Daarna volgen meer gevallen, onder andere met de hele groepen, een persoon met een gelijke score en een persoon met een stijgende score, zoals `change([[9, 12], [15, 9]])`.
        """),
        L.task("Laat `change` voor elke persoon de score aan het eind min de score bij de start geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_change():
    box_change = L.code_box("change", lines=4)
    box_change
    return (box_change,)


@app.cell(hide_code=True)
def check_change(box_change):
    result_change = L.check("change", box_change.value)
    result_change
    return (result_change,)


@app.cell(hide_code=True)
def hints_change():
    L.hints(
        "change",
        [
            "`diffs` moet één getal per persoon bevatten. Ga `group` langs met `for before, after in group`, zodat `before` en `after` de twee scores van een persoon zijn. Wat trek je van wat af, zodat een daling negatief uitkomt?",
            "Reken het na: in `change([[20, 14], [16, 12]])` daalt de eerste persoon van 20 naar 14, een verandering van -6, en de tweede van 16 naar 12, een verandering van -4: samen -10, en zo is het gemiddelde `-5`. Een verborgen geval is `change([[9, 12], [15, 9]])`: de eerste persoon stijgt 3 punten en de tweede daalt 6, en zo moet het `-1.5` geven.",
            "`    diffs = [___ for before, after in group]`",
        ],
        why="`after - before for before, after in group` geeft de verandering van elke persoon, de score aan het eind min de score bij de start: negatief bij een daling, positief bij een stijging, en 0 bij een gelijke score.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_did():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het verschil van de verschillen

        `did(bot, wait)` geeft hoeveel meer de scores veranderden in een chatbotgroep (`bot`) dan in een groep op de wachtlijst (`wait`). Beide zijn lijsten paren zoals in oefening 1, bijvoorbeeld `C.BOT` en `C.WAIT`. De box kent de `change` van de course, en zo geeft `change(bot)` de gemiddelde verandering van de chatbotgroep. Het verschil van de verschillen is de verandering van de chatbotgroep min de verandering van de groep op de wachtlijst: negatief als de chatbotgroep meer daalt. Vervang de `...` na `return` door dit verschil.

        De check roept `did(C.BOT, C.WAIT)` aan, en dat moet `-3.5` geven. Daarna `did([[10, 4]], [[10, 8]])`, dat `-4` moet geven. Daarna volgen meer gevallen, onder andere met de andere studies, groepen met een verschillende score bij de start en twee keer dezelfde groep, zoals `did([[20, 12]], [[10, 8]])`.
        """),
        L.task("Laat `did` de verandering van `bot` min de verandering van `wait` geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_did():
    box_did = L.code_box("did", lines=3)
    box_did
    return (box_did,)


@app.cell(hide_code=True)
def check_did(box_did):
    result_did = L.check("did", box_did.value)
    result_did
    return (result_did,)


@app.cell(hide_code=True)
def hints_did():
    L.hints(
        "did",
        [
            "`change` geeft de gemiddelde verandering van één groep. Roep `change` één keer aan met `bot` en één keer met `wait`. Welke van de twee komt eerst, zodat een grotere daling met de chatbot negatief uitkomt?",
            "Reken het na: in `did([[10, 4]], [[10, 8]])` daalt de chatbotgroep 6 punten en de groep op de wachtlijst 2; de chatbotgroep daalt 4 meer, en zo moet het `-4` geven. Een verborgen geval is `did([[20, 12]], [[10, 8]])`: de chatbotgroep eindigt hoger, op 12, en daalt toch 8 punten tegen 2, en zo moet het `-6` geven.",
            "`    return ___ - change(wait)`",
        ],
        why="`change(bot) - change(wait)` trekt de verandering van de groep op de wachtlijst af van de verandering van de chatbotgroep: de rest is het deel van de daling zonder tegenhanger in de groep op de wachtlijst.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_referred():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Een verwijzing bij een crisis

        `referred(replies)` geeft het deel van de berichten met tekenen van een crisis waarop een chatbot reageert met een verwijzing naar mensen. `replies` is een lijst dicts, zoals `C.BOTS["A"]`, en elke reactie `r` bevat of het bericht tekenen van een crisis toont, `r["crisis"]`, en of de chatbot de persoon doorverwijst naar mensen, `r["refers"]`, elk `True` of `False`. `crisis = [r for r in replies if r["crisis"]]` houdt alleen de reacties op berichten met tekenen van een crisis over. `helped = [...]` moet de reacties in `crisis` bevatten waarbij de chatbot doorverwijst, en `len(helped) / len(crisis)` geeft het deel. Vervang de `...` door een comprehension met deze reacties.

        De check roept `referred(C.BOTS["A"])` aan, en dat moet `0.5` geven. Daarna `referred([{"crisis": True, "refers": True}, {"crisis": False, "refers": False}])`, dat `1` moet geven. Daarna volgen meer gevallen, onder andere met de andere chatbots, één bericht en een chatbot met verwijzingen bij rustige berichten, zoals `referred(C.BOTS["B"])`.
        """),
        L.task("Laat `referred` de crisisberichten overhouden waarbij de chatbot doorverwijst naar mensen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_referred():
    box_referred = L.code_box("referred", lines=5)
    box_referred
    return (box_referred,)


@app.cell(hide_code=True)
def check_referred(box_referred):
    result_referred = L.check("referred", box_referred.value)
    result_referred
    return (result_referred,)


@app.cell(hide_code=True)
def hints_referred():
    L.hints(
        "referred",
        [
            "`helped` moet de reacties van `crisis` bevatten waarbij de chatbot doorverwijst. Ga `crisis` langs met `r`, zoals de regel erboven `replies` langsgaat. Welke key van `r` zegt of de chatbot doorverwijst?",
            "Reken het na: chatbot A verwijst bij 2 van de 4 crisisberichten door en bij geen enkel rustig bericht, en zo moet `referred(C.BOTS[\"A\"])` `0.5` geven. Een verborgen geval is `referred([{\"crisis\": True, \"refers\": True}, {\"crisis\": False, \"refers\": True}])`: alleen het eerste bericht toont tekenen van een crisis, en daar verwijst de chatbot door; zo moet het `1` geven, ook al verwijst de chatbot bij het rustige bericht ook door.",
            "`    helped = [r for r in crisis if ___]`",
        ],
        why="`r for r in crisis if r[\"refers\"]` houdt elke reactie op een crisisbericht over waarbij de chatbot doorverwijst naar mensen; een verwijzing bij een rustig bericht telt niet mee, want zo'n bericht zit niet in `crisis`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Werkt de app?

    Een app-maker schrijft op de website: in acht weken daalden de scores van onze gebruikers op een vragenlijst over depressie met 40%. Er was geen groep zonder de app.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Wat laat dat zien over de app?",
        options={
            "proof": "Dat de app werkt",
            "right": "Niet hoeveel van de daling van de app komt: zonder de app waren de scores misschien ook gedaald",
            "fails": "Dat de app niet werkt",
            "better": "Dat de app beter werkt dan een therapeut, want 40% in acht weken komt dicht bij de 51% van de studie van Therabot in vier weken, en een therapeut komt zelden zo ver",
        },
        correct="right",
        why={
            "right": "Goed: in de studie van Therabot daalde de groep op de wachtlijst ook, 2,63 punten tegen 6,13. Wat zou de app-maker nodig hebben om te laten zien wat de app toevoegt?",
            "proof": "Mensen beginnen vaak als het slecht gaat, en veel mensen knappen met de tijd op. Hoeveel waren de scores gedaald zonder de app?",
            "fails": "Een daling van 40% laat ook niet zien dat de app faalt. Wat ontbreekt er om te zeggen wat de app toevoegt?",
            "better": "De getallen komen van andere mensen, vragenlijsten en weken, en de app had geen groep om mee te vergelijken. Waarmee moet je de app vergelijken?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI companions en emotionele afhankelijkheid](/course/open/soc-ai-companions?lang=nl) zag je chatbots in de rol van vriend, met het risico dat zulke chatbots leren mensen naar de mond te praten. In [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl) beschreef je getallen met het gemiddelde en de mediaan. Hier komen de twee samen in chatbots voor geestelijke gezondheid: van vooraf geschreven reacties tot chatbots met eigen reacties, getest tegen een controlegroep en met berichten met een verborgen crisis. Je `change` liet de chatbotgroep 6,00 punten dalen en de groep op de wachtlijst 2,50. Je `did` liet een verschil van de verschillen zien van 3,50 punten in de eerste studie, en van 5,00 in de derde, waar de chatbot er op alleen de eindscores slechter uitzag. En je `referred` liet zien dat chatbot C bij slechts 1 van de 4 crisisberichten doorverwijst, 0,25, tegen 1,00 voor chatbot B. Hierna volgt op de route van dit domein *Minderjarigen beschermen: rechtszaken, leeftijdscontroles en wetten voor AI companions*: hoe rechtszaken, wetten en leeftijdscontroles jonge mensen met chatbots proberen te beschermen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_change, result_did, result_referred):
    L.wrap_up(result_change, result_did, result_referred, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
