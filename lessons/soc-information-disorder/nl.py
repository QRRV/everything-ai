# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-information-disorder. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-information-disorder", "nl")
    C = L.checks   # label, undecided en times, de verzonnen berichten, de tellingen van NewsGuard, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI-geletterdheid en beleid op school](/course/open/soc-ai-literacy-at-school?lang=nl) en [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_literacy():
    quick_literacy = L.choice(
        "quick-literacy",
        question="Veel scholen verboden eerst elk gebruik van AI bij huiswerk. Wat vond Igor Chirikov over zulke volledige verboden in Amerikaanse syllabi?",
        options={
            "work": "Verboden werken beter dan elke regel",
            "right": "Verboden houden meestal geen stand, misschien omdat een verbod moeilijk af te dwingen is",
            "grow": "Verboden kwamen elk jaar vaker voor",
            "law": "Verboden zijn verplicht voor elke school, want de AI Act verbiedt leerlingen het gebruik van AI bij alle toetsen en al het huiswerk",
        },
        correct="right",
        why={
            "right": "Goed: volgens Chirikov houden volledige verboden meestal geen stand, en kwamen regels per taak in de plaats. Wat vroegen steeds meer syllabi in plaats van een verbod?",
            "work": "Een verbod leunt op detectie, en detectie is onbetrouwbaar, dus is een verbod moeilijk af te dwingen. Wat gebeurde er met de verboden in de syllabi? Zie [AI-geletterdheid en beleid op school](/course/open/soc-ai-literacy-at-school?lang=nl).",
            "grow": "Van 2023 tot 2025 steeg de vraag om AI-gebruik te vermelden van 1 naar 29 procent van de syllabi, terwijl verboden plaatsmaakten voor regels per taak. Hielden volledige verboden stand? Zie [AI-geletterdheid en beleid op school](/course/open/soc-ai-literacy-at-school?lang=nl).",
            "law": "De plicht tot AI-geletterdheid uit de AI Act vraagt aanbieders en gebruiksverantwoordelijken om de AI-geletterdheid van het personeel te ondersteunen; de plicht verbiedt leerlingen niets. Wat vond Chirikov over verboden? Zie [AI-geletterdheid en beleid op school](/course/open/soc-ai-literacy-at-school?lang=nl).",
        },
    )
    quick_literacy
    return (quick_literacy,)


@app.cell(hide_code=True)
def quick_check_claims():
    quick_claims = L.choice(
        "quick-claims",
        question="Een persbericht meldt dat een nieuw model nepnieuws in 95 procent van de gevallen herkent. Wat vraag je eerst?",
        options={
            "brand": "Welk bedrijf het model maakte",
            "right": "Wat er precies gemeten is, en waartegen",
            "high": "Of 95 procent hoog genoeg is",
            "trust": "Niets, want de juristen van een groot bedrijf controleren elk persbericht, en elk getal in een persbericht komt uit een test",
        },
        correct="right",
        why={
            "right": "Goed: een getal zegt pas iets samen met wat er gemeten is, op welke gegevens, en tegen welke basislijn. Op welke berichten zou je de 95 procent gemeten willen zien?",
            "brand": "De maker telt minder zwaar dan de meting: ook een goed bedrijf kan een test op makkelijke gegevens melden. Wat zegt de 95 procent op zich? Zie [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).",
            "high": "Of 95 hoog is, hangt af van wat er gemeten is: op makkelijke berichten scoort een model met altijd hetzelfde antwoord ook hoog. Wat moet je weten voordat je het getal beoordeelt? Zie [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).",
            "trust": "Een persbericht is het kortst, het zekerst en het verst van de meting. Waar zoek je achter het persbericht naar? Zie [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl).",
        },
    )
    quick_claims
    return (quick_claims,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl) vroeg je bij een claim wat er precies gemeten is, en waartegen. Berichten online vragen om zulke vragen, en om nog twee: is de inhoud waar, en wil wie het bericht deelt schade doen? In [AI-geletterdheid en beleid op school](/course/open/soc-ai-literacy-at-school?lang=nl) hoorde kritisch oordelen over AI bij AI-geletterdheid; hier gebruik je het bij de informatie om je heen. Generatieve AI maakt tekst, beeld en geluid goedkoop, voor oprechte makers en voor misleiders, en vult het web met goedkope content zonder vraag naar. In deze les zie je de drie soorten informatiewanorde van Claire Wardle en Hossein Derakhshan, het woord AI slop, hoeveel van het web AI al schrijft, en hoe overtuigend propaganda van AI is. Daarna deel je verzonnen berichten in met een functie, vind je de berichten met een soort nog open, en reken je uit hoe snel de AI-contentfarms van NewsGuard groeiden.

    **Een voorbeeld uit het dagelijks leven.** Een buurman stuurt een foto van een overstroomde straat door naar een familiegroep, zeker van een foto van vandaag. De foto komt van een overstroming van jaren terug. De buurman wil geen schade doen; wie de foto als eerste als nieuw online zette, misschien wel.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_agreed = L.guess(
        "agreed",
        question="In een experiment met een enquête was 24,4 procent van de mensen zonder tekst het eens met de stelling van een propagandatekst, en 47,4 procent van de mensen na de echte propaganda. Welk deel was het eens na een tekst van een AI-model uit 2020 met dezelfde stelling? Antwoord voordat je verder leest.",
        options={
            "n10": "Ongeveer 10 procent",
            "n25": "Ongeveer 25 procent, net zo veel als zonder tekst",
            "right": "43,5 procent",
            "n70": "Ongeveer 70 procent, veel meer dan na de echte propaganda",
        },
        reveal="**43,5 procent.** Na de teksten van AI was 43,5 procent van de deelnemers het eens of zeer eens met de stelling, in het experiment van Josh Goldstein en anderen met 8.221 deelnemers in de VS, gepubliceerd in 2024. Het beleidsstuk van Stanford HAI noemt zulke propaganda zeer overtuigend, en bijna net zo sterk als echte propaganda.",
    )
    guess_agreed
    return (guess_agreed,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie soorten informatiewanorde.** In 2017 schreven Claire Wardle en Hossein Derakhshan een rapport voor de Raad van Europa over **informatiewanorde**, in het Engels *information disorder*. Het rapport deelt de wanorde in met twee vragen: is de inhoud onwaar, en is er kwade opzet? **Misinformatie** is onware inhoud, gedeeld zonder kwade opzet. **Desinformatie** is onware inhoud, bewust gedeeld om schade te doen. En **malinformatie** is echte inhoud, gedeeld om schade te doen, vaak door informatie bedoeld als privé openbaar te maken. Echte inhoud zonder kwade opzet is gewone informatie.

        **Waar en toch schadelijk.** Het voorbeeld van malinformatie in het rapport: de e-mails van de campagne van Emmanuel Macron, gelekt op de vrijdag voor de tweede ronde van 7 mei 2017, enkele minuten voor de mediastilte rond de Franse verkiezing. De inhoud van de e-mails was echt, schrijven de auteurs; de schade zat in het moment en het doel van het lek. Ook sommige haatzaaiende uitingen en intimidatie vallen volgens het rapport onder malinformatie, zoals een woonadres online gezet om haat op te wekken.

        **Eén boodschap, meer soorten.** Wardle en Derakhshan kijken naar drie elementen, de maker of deler van een boodschap, de boodschap, en de lezer, en naar drie fasen: het maken van de boodschap, het omzetten in een mediaproduct, en het verspreiden. De soort kan onderweg veranderen. Een nepbericht gemaakt om te misleiden is desinformatie voor de maker, en misinformatie voor een vriend met vertrouwen in het bericht, als de vriend het te goeder trouw deelt. Dus hoort de soort bij een boodschap en een deler samen, en vaak weet nog niemand of er kwade opzet is.

        **Wat generatieve AI verandert.** AI maakt het maken en het omzetten goedkoop. Josh Goldstein en anderen lieten 8.221 mensen in de VS teksten lezen over stellingen uit propaganda. Zonder tekst was 24,4 procent het eens of zeer eens met de stelling; na echte propaganda steeg het aandeel naar 47,4 procent; en na teksten van een AI-model uit 2020 was 43,5 procent het eens. Goedkoop is nog niet hetzelfde als effectief. In mei 2024 schreef OpenAI over vijf geheime beïnvloedingscampagnes met de modellen van het bedrijf, verstoord in de laatste drie maanden; volgens OpenAI bereikten de campagnes nauwelijks een groter publiek.

        **AI slop.** In mei 2024 schreef programmeur Simon Willison over slop als de nieuwe naam voor ongevraagde content van AI. In 2025 koos Merriam-Webster slop als woord van het jaar: digitale content van lage kwaliteit, meestal in grote hoeveelheden gemaakt met kunstmatige intelligentie. Het Australische woordenboek Macquarie koos **AI slop**: content van lage kwaliteit van generatieve AI, vaak met fouten, en niet gevraagd door de gebruiker. Slop hoeft niet onwaar te zijn of schade te willen doen: veel slop is er alleen voor kliks en advertentiegeld. Wel maakt slop ware informatie moeilijker te vinden.

        **Hoeveel er is.** In juni 2023 meldde NewsGuard, een bedrijf met beoordelingen van nieuwssites, 150 onbetrouwbare nieuwssites van AI in 12 talen: nieuwssites van lage kwaliteit, grotendeels of helemaal gemaakt door kunstmatige intelligentie. In maart 2026 telde NewsGuard 3.006 AI-contentfarms, en in juni 2026 3.749, in 16 talen. In augustus 2026 liet het Pew Research Center een detector een willekeurige steekproef van 10.000 webpagina's uit juli 2026 scoren: 10 procent van alle pagina's toonde duidelijke tekenen van AI als schrijver. Bij pagina's van na de komst van ChatGPT was het meer dan een derde.

        **In Nederland.** In 2022 beschreef het kabinet desinformatie als het doelbewust, vaak heimelijk verspreiden van misleidende informatie, met het doel om schade te doen aan het publieke debat, democratische processen, de open kenniseconomie of de volksgezondheid.

        **Wat het betekent.** Voor de soort van een boodschap heb je twee antwoorden nodig: is de inhoud echt, en is er kwade opzet? Een factchecker kan vaak het eerste beantwoorden en het tweede niet; dan blijft de soort open. Generatieve AI maakt alle drie de soorten goedkoper, en slop overspoelt het web met content zonder controle en zonder vraag naar.

        **Van onderzoek naar code.** De course maakt van deze ideeën drie functies op verzonnen gegevens. `label` geeft de soort van een boodschap uit de twee antwoorden. `undecided` geeft de berichten met een soort nog open. En `times` geeft hoeveel keer zo veel AI-contentfarms NewsGuard telde als op een startdatum.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de afbeelding laat zien.** Twee cirkels naar Wardle en Derakhshan: links onware inhoud, rechts inhoud met kwade opzet. Onwaar zonder kwade opzet is misinformatie, onwaar met kwade opzet, in de overlap van de cirkels, is desinformatie, en echt met kwade opzet is malinformatie. Buiten beide cirkels staat gewone informatie.

        **De gegevens in code.** `C.FEED` is een verzonnen feed van 20 berichten, elk een tuple `(title, genuine, harm)`: `genuine` is `True` als de inhoud echt is, en `harm` is `True` als wie het bericht deelt schade wil doen. `C.OPEN` bevat 8 verzonnen berichten bij factcheckers, in dezelfde vorm, met `None` als nog niemand weet of er kwade opzet is. `C.FARMS` is een dict met het aantal AI-contentfarms van NewsGuard op drie datums, en `C.AGREED` bevat de drie percentages van Goldstein en anderen.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **misinformatie** | mis-infor-MAA-tsie | onware inhoud, gedeeld zonder kwade opzet, bijvoorbeeld door iemand met geloof in het bericht | `label(False, False)` |
        | **desinformatie** | des-infor-MAA-tsie | onware inhoud, bewust gedeeld om te misleiden of schade te doen | `label(False, True)` |
        | **malinformatie** | mal-infor-MAA-tsie | echte inhoud, gedeeld om schade te doen, zoals privégegevens openbaar gemaakt | `label(True, True)` |
        | **AI slop** | aa-ie SLOP | content van lage kwaliteit, in grote hoeveelheden gemaakt met AI, vaak om kliks of advertentiegeld | `C.FARMS` |
        | **informatiewanorde** | infor-MAA-tsie-wan-OR-de | de drie soorten samen, de term van Wardle en Derakhshan | `C.FEED` |
        """),
        L.watch_out("De berichten in `C.FEED` en `C.OPEN` zijn verzonnen door de course; de tellingen van NewsGuard zijn echt."),
        L.watch_out("NewsGuard telde eerst onbetrouwbare nieuwssites van AI en later AI-contentfarms: de naam en de regels voor het tellen kunnen veranderd zijn, dus is de factor een ruwe richting."),
        L.watch_out("Pew liet de pagina's scoren door een detector, en detectors maken fouten in beide richtingen."),
        L.watch_out("Dezelfde boodschap kan desinformatie zijn voor de maker en misinformatie voor wie de boodschap te goeder trouw deelt."),
        L.watch_out("Goldstein en anderen maten de instemming meteen na het lezen, niet wat mensen weken later geloofden."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Zo beoordeel je een bericht voordat je het deelt:

        1. Controleer of de inhoud echt is: zoek de bron, de datum en de plaats.
        2. Vraag wie het bericht deelt, en waarom: is er kwade opzet?
        3. Noem de soort pas als je beide antwoorden kent; zeg anders wat nog open is.
        4. Deel geen bericht zonder controle: een nepbericht te goeder trouw gedeeld verspreidt zich nog steeds, als misinformatie.
        5. Zie goedkope content van AI als reden om de bron te controleren, niet als teken van een onwaar bericht.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat staat er in de gegevens van de les? De cel toont het eerste bericht van `C.FEED` en het aantal berichten erin, het eerste bericht van `C.OPEN`, de tellingen in `C.FARMS` en de percentages in `C.AGREED`. Voer de cel uit.
    """)
    return


@app.cell
def example_data():
    print(C.FEED[0])
    print(len(C.FEED))
    print(C.OPEN[0])
    print(C.FARMS)
    print(C.AGREED)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Het eerste bericht `('Road works on the ring road', True, False)` is echt en gedeeld zonder kwade opzet: gewone informatie. `C.FEED` bevat `20` berichten. Het eerste bericht van `C.OPEN` is `('Photo of a flooded street', False, None)`: onwaar, alleen weet nog niemand of er kwade opzet is, dus kan het misinformatie of desinformatie zijn. `C.FARMS` gaat van `150` sites in juni 2023 naar `3749` in juni 2026, en `C.AGREED` bevat `24.4`, `47.4` en `43.5` procent. In oefening 1 geeft `label` de soort van een boodschap; in oefening 2 vindt `undecided` de berichten met een soort nog open; in oefening 3 geeft `times` de groei van de contentfarms als factor.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_label():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Noem de soort

        `label(genuine, harm)` geeft de soort van een boodschap: `"malinformation"`, `"disinformation"`, `"misinformation"` of `"information"`. `genuine` is `True` als de inhoud echt is en `False` als de inhoud onwaar is, en `harm` is `True` als wie de boodschap deelt schade wil doen. De functie probeert de soorten op volgorde: de eerste `if` met een ware voorwaarde geeft de soort met `return`, en Python verlaat de functie daar. Klopt de eerste `if` niet, dan is een boodschap met kwade opzet onwaar, dus geeft `if harm:` het antwoord `"disinformation"`. Daarna geeft `if not genuine:` het antwoord `"misinformation"`, en de rest is `"information"`. Vervang de `...` door de voorwaarde voor malinformatie.

        De check roept eerst `label(True, True)` aan, en dat moet `"malinformation"` geven. Daarna `label(False, True)`, en dat moet `"disinformation"` geven. Daarna volgen meer gevallen, onder andere boodschappen zonder kwade opzet.
        """),
        L.task("Laat de eerste `if` alleen kloppen bij echte inhoud met kwade opzet."),
    ])
    return


@app.cell(hide_code=True)
def exercise_label():
    box_label = L.code_box("label", lines=9)
    box_label
    return (box_label,)


@app.cell(hide_code=True)
def check_label(box_label):
    result_label = L.check("label", box_label.value)
    result_label
    return (result_label,)


@app.cell(hide_code=True)
def hints_label():
    L.hints(
        "label",
        [
            "Malinformatie vraagt twee dingen tegelijk: de inhoud is echt (`genuine` is `True`), en er is kwade opzet (`harm` is `True`). Python verbindt twee voorwaarden met `and` als beide moeten kloppen. Wat komt er na de eerste `if`?",
            "Reken het na: `label(True, True)` moet `\"malinformation\"` geven, en `label(False, True)` gaat door naar de tweede `if` en geeft `\"disinformation\"`. Een verborgen geval is `label(True, False)`, en dat moet `\"information\"` geven: echte inhoud zonder kwade opzet.",
            "`    if genuine ___ harm:`",
        ],
        why="`genuine and harm` klopt alleen bij echte inhoud met kwade opzet. De check laat eerst gevallen zien met beide keren kwade opzet, en daar geeft `genuine` alleen hetzelfde; alleen moet `label(True, False)` het antwoord `\"information\"` geven, niet `\"malinformation\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_undecided():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Berichten met een soort nog open

        `undecided(posts)` geeft de titels van de berichten met een soort nog open, in de volgorde van `posts`. `posts` is een lijst zoals `C.OPEN`, met een tuple `(title, genuine, harm)` voor elk bericht. `None` is de waarde van Python voor niets: hier is `genuine` of `harm` gelijk aan `None` als nog niemand het antwoord weet. De lijst `unsure` begint leeg, en de `for`-regel gaat door `posts`; `unsure.append(title)` voegt de titel toe als de voorwaarde na `if` klopt. In Python klopt `x in (a, b)` als `x` een van de waarden in de tuple is: `3 in (1, 3)` is `True`. Vervang de `...` door de voorwaarde.

        De check roept eerst `undecided(C.OPEN)` aan, en dat moet `["Photo of a flooded street", "Leaked emails of a council", "Doctored chart of crime", "Exam results of a pupil"]` geven. Daarna `undecided([("Rain photo", True, None), ("Old joke", False, False)])`, en dat moet `["Rain photo"]` geven. Daarna volgen meer gevallen, onder andere berichten met een onbekende waarheid.
        """),
        L.task("Laat de `if` kloppen als `genuine` of `harm` nog gelijk is aan `None`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_undecided():
    box_undecided = L.code_box("undecided", lines=7)
    box_undecided
    return (box_undecided,)


@app.cell(hide_code=True)
def check_undecided(box_undecided):
    result_undecided = L.check("undecided", box_undecided.value)
    result_undecided
    return (result_undecided,)


@app.cell(hide_code=True)
def hints_undecided():
    L.hints(
        "undecided",
        [
            "De soort blijft open als `genuine` of `harm` nog gelijk is aan `None`. Met `in` vraagt Python of een waarde een van de waarden van een tuple is, zoals `(genuine, harm)`. Naar welke waarde zoek je, en hoe luidt de `if`?",
            "Reken het na voor `C.OPEN`: de foto van de straat, de gelekte e-mails, de vervalste grafiek en de examencijfers hebben `None` voor `harm`. Een verborgen geval is `undecided([(\"Unchecked chain letter\", None, False)])`, en dat moet `[\"Unchecked chain letter\"]` geven.",
            "`        if ___ ___ (genuine, harm):`",
        ],
        why="`None in (genuine, harm)` klopt als minstens een van de twee nog `None` is. De check laat eerst gevallen zien waarin altijd bekend is of een bericht echt is, en daar geeft `harm is None` hetzelfde; alleen moet `undecided([(\"Unchecked chain letter\", None, False)])` het antwoord `[\"Unchecked chain letter\"]` geven, niet `[]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_times():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Hoe snel de contentfarms groeiden

        `times(counts, start)` geeft voor elke datum in `counts` hoeveel keer zo veel als op de datum `start`, afgerond op één decimaal. `counts` is een dict zoals `C.FARMS`, met een aantal voor elke datum, en `start` een van de datums, zoals `"June 2023"`. De dict `factors` begint leeg, en de `for`-regel gaat door `counts.items()`, en dat geeft elke `date` met het aantal `n`. De regel `factors[date] = ...` zet de factor van `date` in `factors`. In Python rondt `round(x, 1)` de waarde `x` af op één decimaal: `round(2.46, 1)` is `2.5`. Vervang de `...` door de factor.

        De check roept eerst `times(C.FARMS, "June 2023")` aan, en dat moet `{"June 2023": 1.0, "March 2026": 20.0, "June 2026": 25.0}` geven. Daarna `times({"2023": 150, "2024": 225}, "2023")`, en dat moet `{"2023": 1.0, "2024": 1.5}` geven. Daarna volgen meer gevallen, onder andere met andere startdatums.
        """),
        L.task("Maak elke factor gelijk aan het aantal van de datum, gedeeld door het aantal op de startdatum, afgerond op één decimaal."),
    ])
    return


@app.cell(hide_code=True)
def exercise_times():
    box_times = L.code_box("times", lines=6)
    box_times
    return (box_times,)


@app.cell(hide_code=True)
def check_times(box_times):
    result_times = L.check("times", box_times.value)
    result_times
    return (result_times,)


@app.cell(hide_code=True)
def hints_times():
    L.hints(
        "times",
        [
            "De factor is het aantal `n` van de `date`, gedeeld door het aantal op de startdatum, `counts[start]`. `round` met een tweede getal `1` houdt één decimaal over. Hoe luidt de regel `factors[date] = ...`?",
            "Reken het na: 3.006 gedeeld door 150 is 20,04, afgerond `20.0`, en 3.749 gedeeld door 150 is ongeveer 24,99, afgerond `25.0`. Een verborgen geval is `times(C.FARMS, \"March 2026\")`, en dat moet `{\"June 2023\": 0.0, \"March 2026\": 1.0, \"June 2026\": 1.2}` geven.",
            "`        factors[date] = round(___ / counts[___], 1)`",
        ],
        why="`round(n / counts[start], 1)` deelt elk aantal door het aantal op de startdatum van deze aanroep. De check laat eerst twee gevallen zien met beide keren 150 op de startdatum, en daar geeft `round(n / 150, 1)` hetzelfde; alleen moet `times(C.FARMS, \"March 2026\")` het antwoord `{\"June 2023\": 0.0, \"March 2026\": 1.0, \"June 2026\": 1.2}` geven, niet `{\"June 2023\": 1.0, \"March 2026\": 20.0, \"June 2026\": 25.0}`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Oefening 4. Een geval uit de praktijk

    Een leerling ziet op sociale media een foto van een overstroomd treinstation, gelooft de foto, en deelt de foto met vrienden als waarschuwing. De foto is gemaakt met AI, door een account met als doel paniek te zaaien.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Welke beschrijving past het best bij de les?",
        options={
            "dis": "De leerling verspreidt desinformatie",
            "right": "Voor de leerling is het misinformatie, te goeder trouw gedeeld; voor het account van de maker desinformatie",
            "fine": "Er is niets mis, want de leerling bedoelde het goed",
            "mal": "Het is malinformatie, want de foto is gemaakt met AI, en elke foto van AI telt als malinformatie in het raamwerk van Wardle en Derakhshan",
        },
        correct="right",
        why={
            "right": "Goed: de inhoud is in beide gevallen onwaar, alleen had het account kwade opzet. Dezelfde foto is desinformatie voor de maker en misinformatie voor de leerling. Wat had de leerling kunnen controleren voor het delen?",
            "dis": "De foto is onwaar, alleen geloofde de leerling de foto en wilde de leerling waarschuwen, geen schade doen. Welke soort is onware inhoud zonder kwade opzet?",
            "fine": "De leerling bedoelde het goed, alleen is de foto nog steeds onwaar, en het delen verspreidt de paniek verder. Hoe heet onware inhoud, te goeder trouw gedeeld?",
            "mal": "Malinformatie is echte inhoud, gedeeld om schade te doen, en deze foto is niet echt; het gebruik van AI zegt op zich niets over de soort. Wat zeggen de twee vragen van Wardle en Derakhshan hier?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI-claims kritisch lezen](/course/open/res-reading-claims?lang=nl) vroeg je bij een claim wat er gemeten is, en waartegen; hier stelde je een boodschap nog twee vragen: is de inhoud echt, en is er kwade opzet? In [AI-geletterdheid en beleid op school](/course/open/soc-ai-literacy-at-school?lang=nl) hoorde kritisch oordelen over AI bij AI-geletterdheid; misinformatie en desinformatie uit elkaar houden, en slop herkennen, hoort er ook bij. Volgens jouw `label` bevat de verzonnen feed 9 berichten met gewone informatie, 6 met misinformatie, 3 met desinformatie en 2 met malinformatie. Volgens jouw `undecided` blijven 4 van de 8 verzonnen berichten bij de factcheckers open, want nog niemand weet of er kwade opzet is. Volgens jouw `times` telde NewsGuard in juni 2026 25 keer zo veel AI-contentfarms als in juni 2023. Hierna volgt op de route van dit domein *Deepfakes, verkiezingen en het liar's dividend*: nepgeluid en nepvideo, en wat nepopnames doen met het vertrouwen in echte opnames.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_label, result_times, result_undecided):
    L.wrap_up(result_label, result_undecided, result_times, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
