# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-forgetting-curve. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-forgetting-curve", "nl")
    C = L.checks   # the course's savings and recall, Ebbinghaus's savings, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl) en [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_memory():
    quick_memory = L.choice(
        "quick-memory",
        question="Welk geheugen bewaart de gebeurtenissen die je zelf hebt meegemaakt, zoals je laatste verjaardag?",
        options={
            "working": "Het werkgeheugen",
            "right": "Het episodisch geheugen",
            "semantic": "Het semantisch geheugen, voor feiten en betekenissen",
            "priming": "Priming, omdat een zelf meegemaakte gebeurtenis zonder dat je het merkt sneller terugkomt",
        },
        correct="right",
        why={
            "right": "Goed: het episodisch geheugen bewaart gebeurtenissen met wanneer en waar. In deze les zie je hoe snel het geleerde vervaagt, en wat helpt om het geleerde vast te houden.",
            "working": "Het werkgeheugen houdt een paar chunks vast zolang je ermee werkt, geen gebeurtenissen van vorig jaar. Welk geheugen bewaart gebeurtenissen met wanneer en waar? Zie [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl).",
            "semantic": "Het semantisch geheugen bewaart feiten en betekenissen, los van het moment van leren. Welk geheugen bewaart gebeurtenissen met wanneer en waar? Zie [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl).",
            "priming": "Priming werkt zonder dat je het merkt, voor woorden en voorwerpen. Welk geheugen bewaart de gebeurtenissen die je zelf hebt meegemaakt? Zie [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl).",
        },
    )
    quick_memory
    return (quick_memory,)


@app.cell(hide_code=True)
def quick_check_log():
    quick_log = L.choice(
        "quick-log",
        question="Wat geeft `np.log2(8)`?",
        options={
            "half": "`4.0`",
            "right": "`3.0`, omdat 2 × 2 × 2 gelijk is aan 8",
            "square": "`64.0`",
            "natural": "`2.079…`, de log met grondtal e, omdat een log altijd grondtal e gebruikt",
        },
        correct="right",
        why={
            "right": "Goed: `np.log2` vraagt welke macht van 2 het getal 8 geeft, en dat is 3. In deze les is het aantal keer halveren zo'n exponent.",
            "half": "`4.0` is 8 gedeeld door 2. Hoe vaak vermenigvuldig je 2 met zichzelf om 8 te krijgen? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "square": "`64.0` is 8 keer 8. Welke exponent van 2 geeft 8? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "natural": "`np.log` gebruikt grondtal e, en `np.log2` grondtal 2. Welke exponent van 2 geeft 8? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
        },
    )
    quick_log
    return (quick_log,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Je leert voor een tentamen, en een maand later is veel weg. Sinds 1885 meten onderzoekers hoe snel het geheugen vervaagt, en wat dat afremt. Apps voor het leren van talen gebruiken zulke metingen om te bepalen wanneer je een woord weer ziet, en LLM's laten een patroon zien dat psychologen kennen van lijsten met woorden: het midden wordt het vaakst gemist. In deze les leer je de vergeetcurve kennen, het seriepositie-effect, en twee manieren om langer te onthouden: je studie spreiden en jezelf overhoren. Met Python bereken je besparingen zoals Ebbinghaus deed, en de kans om een woord terug te halen in een model van Duolingo.

    **Een voorbeeld uit het dagelijks leven.** De avond voor een toets lees je je aantekeningen drie keer. De volgende ochtend ken je de stof; een maand later is er weinig van over.
    """)
    return


@app.cell(hide_code=True)
def predict_tests():
    guess_tests = L.guess(
        "tests",
        question="In 2006 gaven Henry Roediger en Jeffrey Karpicke 180 deelnemers een korte tekst in vier rondes. Eén groep las de tekst vier keer (SSSS), één groep las de tekst drie keer en schreef daarna op wat de groep nog wist (SSST), en één groep las de tekst één keer en schreef daarna drie keer op wat de groep nog wist (STTT). Welke groep wist een week later het meest? Antwoord voordat je erover nadenkt.",
        options={
            "ssss": "SSSS, vier keer lezen",
            "ssst": "SSST",
            "right": "STTT, één keer lezen en drie keer ophalen",
            "same": "Alle drie ongeveer even goed, omdat alle drie de groepen dezelfde tekst lazen",
        },
        reveal="**STTT.** Een week later haalde de STTT-groep 61% van de tekst terug, de SSST-groep 56% en de SSSS-groep 40%. Na 5 minuten was de volgorde omgekeerd: SSSS 83%, SSST 78% en STTT 71%. De SSSS-groep verwachtte de tekst een week later beter te kennen dan de STTT-groep: 4,8 tegen 4,0, op een schaal van 1 (niet zo goed) tot 7 (heel goed). Volgens de auteurs is toetsen een krachtig middel om het leren te verbeteren, niet alleen om het leren te meten.",
    )
    guess_tests
    return (guess_tests,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Leren en opnieuw leren.** Hermann Ebbinghaus leerde lijsten met onzinlettergrepen, gemaakt van medeklinkers en klinkers. De enige proefpersoon was Ebbinghaus zelf, en de proeven hebben volgens Ebbinghaus in de eerste plaats betekenis voor één persoon. Een lijst gold als geleerd als Ebbinghaus de reeks bij de eerste poging kon opzeggen, zonder aarzelen, in een vast tempo en met het besef dat alles klopte. Na een wachttijd leerde Ebbinghaus dezelfde lijst opnieuw, en de tweede keer leren kost merkbaar minder tijd of merkbaar minder herhalingen dan de eerste keer. De bespaarde tijd laat zien wat het geheugen vasthield. Jaap Murre en Joeri Dros (2015) omschrijven de besparing als het deel van de tijd dat de tweede keer leren bespaart, dankzij de eerste keer. Kost een lijst 25 minuten om te leren en 20 minuten om opnieuw te leren, dan is 5 van de 25 minuten bespaard: een besparing van 0,2, of 20%. Duurt opnieuw leren even lang als de eerste keer, dan is de besparing 0.

        **De curve.** Murre en Dros geven de besparingen van Ebbinghaus: 0,582 na 20 minuten, 0,442 na 1 uur, 0,358 na 9 uur, 0,337 na 1 dag, 0,278 na 2 dagen, 0,254 na 6 dagen en 0,211 na 31 dagen. De besparing daalt snel in het eerste uur en daarna steeds langzamer: deze vorm heet de **vergeetcurve**. In 1885 beschreef Ebbinghaus de curve met een formule, met de tijd `t` in minuten en de logaritme met grondtal 10; in Python `1.84 / (np.log10(t) ** 1.25 + 1.84)`. In 2015 deden Murre en Dros het experiment opnieuw: één proefpersoon besteedde 70 uur aan het leren en opnieuw leren van lijsten, en de uitkomsten lijken op de oorspronkelijke gegevens van Ebbinghaus. Beide reeksen liggen na een dag hoog: volgens Murre en Dros lijkt de besparing na 1 dag (of 2 dagen) hoger dan verwacht.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Eerst en laatst.** Welke woorden van een lijst haal je terug? Volgens de Engelstalige Wikipedia-pagina is het **seriepositie-effect** de neiging om de eerste en laatste items van een reeks het best terug te halen, en de middelste items het slechtst. Volgens de pagina beginnen mensen vaak met het eind van de lijst, en halen de laatste items het best terug: het *recency effect*. Van de eerdere items worden de eerste paar vaker teruggehaald dan de middelste: het *primacy effect*. Een mogelijke reden: de eerste items komen het best in het langetermijngeheugen terecht, en de laatste items zitten bij het terughalen nog in het werkgeheugen. Rekenopgaven tussendoor kunnen het recency effect wegnemen, als de opgaven langer duren dan 15 tot 30 seconden (Bjork en Whitten, 1974).

        LLM's laten een vergelijkbare curve zien. In *Lost in the Middle: How Language Models Use Long Contexts* (2024) zetten Nelson Liu en collega's de informatie met het antwoord op een vraag op verschillende plaatsen in een lange prompt. De prestaties waren vaak het hoogst met de relevante informatie aan het begin of het eind, en werden veel slechter als een model informatie uit het midden van een lange context nodig had. De auteurs leggen zelf het verband: de U-vormige curve uit het onderzoek hangt samen met een verschijnsel uit de psychologie, het seriepositie-effect. In de eigen lezing van de les lijkt de vorm, terwijl de oorzaken kunnen verschillen: een model herhaalt niets in stilte, en niets in de prompt vervaagt met de tijd.

        **Spreiden.** Volgens de Engelstalige Wikipedia-pagina werkt leren beter als je de studiemomenten spreidt: het **spreidingseffect**. Nicholas Cepeda en collega's (2006) brachten het onderzoek bij elkaar: 839 metingen van gespreid oefenen, in 317 experimenten uit 184 publicaties. Volgens de Wikipedia-pagina deden deelnemers met gespreid oefenen het in 259 van de 271 gevallen beter dan deelnemers met geconcentreerd oefenen. Hoe groot moet het gat zijn? In 2008 leerden Cepeda en collega's meer dan 1.350 mensen een reeks feiten. Na een gat van maximaal 3,5 maand kregen de deelnemers een herhaling, en tot een jaar later een eindtoets. Het beste gat groeide met de tijd tot de toets: ongeveer 20 tot 40% van de wachttijd bij een toets na een week, en ongeveer 5 tot 10% bij een toets na een jaar.

        **Jezelf overhoren.** Iets uit je geheugen ophalen laat het langer hangen dan het opnieuw lezen: het **testeffect**. Het eerste experiment van Roediger en Karpicke (2006) had 120 deelnemers. Een week later haalde de groep met een toets 56% van de stof terug, en de groep met opnieuw studeren 42%. Volgens de auteurs heeft toetsen een krachtig effect op het onthouden op lange termijn.

        **Een vergeetcurve in een app.** Burr Settles en Brendan Meeder (2016) bouwden een model voor Duolingo: half-life regression (HLR), voor het herhalen van woorden met tussenpozen. Volgens de auteurs staat het model van Ebbinghaus, ook bekend als de vergeetcurve, centraal in de theorie van het geheugen. In het model is de kans om een woord `days` dagen na de laatste oefening terug te halen 2 tot de macht min `days` gedeeld door `half_life`, de halfwaardetijd van het woord voor deze leerling. Na één halfwaardetijd is de kans 0,5; na twee 0,25. Het model schat de halfwaardetijd uit hoe vaak een leerling een woord zag en goed of fout had. De gegevens: 12,9 miljoen registraties van lessen en oefensessies, per leerling en woord. In een test met gebruikers verhoogde HLR de dagelijkse betrokkenheid van de leerlingen van Duolingo met 12%.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **vergeetcurve** | ver-GEET-kur-ve | een grafiek van hoeveel er van het geleerde over is naarmate er meer tijd sinds het leren voorbij is: eerst daalt de lijn snel, daarna steeds langzamer | `savings(first, second)` |
        | **seriepositie-effect** | SEE-rie-poo-zie-sie-ef-fekt | de bevinding dat mensen de eerste en de laatste items van een lijst het best onthouden, en de items in het midden het slechtst | — |
        | **spreidingseffect** | SPREI-dings-ef-fekt | de bevinding dat je iets langer onthoudt als je het leren over meerdere sessies met tijd ertussen spreidt, dan als je even lang in één sessie leert | — |
        | **testeffect** | TEST-ef-fekt | de bevinding dat je iets langer onthoudt als je het uit je geheugen ophaalt, zoals bij een toets, dan als je het even lang opnieuw bestudeert | — |
        """),
        L.watch_out("Een besparing is niet het deel van een lijst dat je nog kent. Na 31 dagen was de besparing van Ebbinghaus 0,211: opnieuw leren kostte 21% minder tijd dan de eerste keer. De besparing zegt niet hoeveel lettergrepen er nog waren."),
        L.watch_out("In AI betekent *catastrophic forgetting* iets anders: een netwerk dat op een nieuwe taak wordt getraind en de vaardigheid op eerdere taken kwijtraakt. De vergeetcurve gaat over mensen, en over tijd."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een vergeetcurve meten met besparingen, zoals Ebbinghaus deed:

    1. Leer een lijst tot je de lijst één keer foutloos kunt opzeggen, en noteer hoe lang dat duurde.
    2. Wacht een vaste tijd, zoals 20 minuten, een dag of een maand.
    3. Leer dezelfde lijst opnieuw, tot hetzelfde niveau, en noteer de tijd weer.
    4. Deel de bespaarde tijd door de tijd van de eerste keer leren: dat is de besparing.
    5. Herhaal met nieuwe lijsten voor andere wachttijden, en zet de besparing uit tegen de wachttijd, op een as in factoren van tien.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 4 van het recept voor het punt van Ebbinghaus na 20 minuten, en de formule van 1885 bij drie wachttijden. De tijden van 1000 en 418 seconden zijn verzonnen voor deze les, zo gekozen dat de besparing gelijk is aan de besparing van Ebbinghaus. `np.log10` geeft de logaritme met grondtal 10, en `**` verheft de logaritme tot de macht 1,25. Voer de cel uit.
    """)
    return


@app.cell
def example_savings():
    import numpy as np

    learn = 1000
    relearn = 418
    print(learn - relearn, (learn - relearn) / learn)
    for minutes in [19, 1440, 44640]:
        curve = 1.84 / (np.log10(minutes) ** 1.25 + 1.84)
        print(minutes, round(curve, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Van de `1000` seconden zijn er `582` bespaard: een besparing van `0.582`, de waarde van Ebbinghaus na 20 minuten. De formule geeft `0.575` na 19 minuten, `0.304` na een dag, `1440` minuten, en `0.212` na 31 dagen, `44640` minuten; Ebbinghaus mat 0,337 na een dag en 0,211 na 31 dagen. In Oefening 1 schrijf je de besparing als functie.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_savings():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Besparing

        `savings(first, second)` krijgt de tijd van de eerste keer leren, `first`, en de tijd van het opnieuw leren, `second`, in dezelfde eenheid, en geeft de besparing terug: het deel van de eerste leertijd dat opnieuw leren bespaarde. `saved` is de bespaarde tijd. Vervang de `...` door de besparing.

        De check roept `savings(25, 20)` aan, wat `0.2` moet geven, `savings(1000, 418)`, wat `0.582` moet geven, en `savings(900, 900)`, wat `0.0` moet geven. Daarna andere tijden, waaronder een geval waarin opnieuw leren langer duurt dan de eerste keer. De afbeelding laat je functie los op een eerste keer leren van 1000 seconden en de zeven verzonnen tijden voor opnieuw leren, en zet elke uitkomst bij de bijbehorende wachttijd.
        """),
        L.task("Schrijf de besparing."),
    ])
    return


@app.cell(hide_code=True)
def exercise_savings():
    box_savings = L.code_box("savings", lines=4)
    box_savings
    return (box_savings,)


@app.cell(hide_code=True)
def check_savings(box_savings):
    result_savings = L.check("savings", box_savings.value)
    result_savings
    return (result_savings,)


@app.cell(hide_code=True)
def hints_savings():
    L.hints(
        "savings",
        [
            "Een besparing is een deel: de bespaarde tijd, gedeeld door de tijd waarvan de besparing een deel is. Schrijf de deling met `saved` en `first`.",
            "Reken na met `savings(25, 20)`: `saved` is 5, en 5 van de 25 minuten is 0,2. Welke tijd staat onder de streep?",
            "`    return ___`",
        ],
        why="`saved / first` is de bespaarde tijd als deel van de eerste leertijd: 0 als opnieuw leren even lang duurt, 1 als de lijst meteen nog bekend is, en onder 0 als opnieuw leren langer duurt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De kans om terug te halen

        `recall(days, half_life)` geeft de kans om een woord `days` dagen na de laatste oefening terug te halen, in het model van Settles en Meeder: de kans halveert met elke `half_life` dagen. `halvings` is het aantal halfwaardetijden dat voorbij is. Vervang de `...` door de kans na `halvings` keer halveren, met `**`.

        De check roept `recall(0, 5)` aan, wat `1.0` moet geven, `recall(7, 7)`, wat `0.5` moet geven, en `recall(10, 5)`, wat `0.25` moet geven. Daarna andere dagen en halfwaardetijden, soms geen heel aantal halfwaardetijden. De afbeelding laat je functie los op het eigen schema van de les: herhalingen op dag 0, 1, 3, 7 en 15, met een halfwaardetijd van eerst 1 dag, en na elke herhaling twee keer zo lang.
        """),
        L.task("Schrijf de kans na het halveren."),
    ])
    return


@app.cell(hide_code=True)
def exercise_recall():
    box_recall = L.code_box("recall", lines=4)
    box_recall
    return (box_recall,)


@app.cell(hide_code=True)
def check_recall(box_recall):
    result_recall = L.check("recall", box_recall.value)
    result_recall
    return (result_recall,)


@app.cell(hide_code=True)
def hints_recall():
    L.hints(
        "recall",
        [
            "Eén keer halveren is vermenigvuldigen met 0,5; vaker halveren is een macht van 0,5, of een macht van 2 met een minteken. `**` verheft een getal tot een macht, en `halvings` telt hoe vaak je halveert.",
            "Reken na met `recall(10, 5)`: `halvings` is 2, en 1 twee keer gehalveerd is 0,25. Bij `recall(0, 5)` is `halvings` 0, en elk getal tot de macht 0 is 1. Welke macht van 2 is 0,25?",
            "`    return ___`",
        ],
        why="`2 ** -halvings` is 1 gedeeld door 2 tot de macht `halvings`: 1 vlak na het oefenen, 0,5 na één halfwaardetijd, 0,25 na twee, en waarden daartussen voor delen van een halfwaardetijd. `0.5 ** halvings` geeft hetzelfde.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_middle():
    mo.md(r"""
    ### Oefening 3. Eerst, midden en laatst

    Gebruik het seriepositie-effect voor een LLM.
    """)
    return


@app.cell(hide_code=True)
def choice_middle_cell():
    choice_middle = L.choice(
        "middle",
        question="Liu en collega's zetten de informatie met het antwoord op een vraag op verschillende plaatsen in een lange prompt. Waar gebruikten de modellen de informatie het slechtst?",
        options={
            "start": "Aan het begin van de prompt",
            "right": "In het midden",
            "end": "Aan het eind van de prompt",
            "nowhere": "Nergens in het bijzonder, omdat een model de hele prompt tegelijk leest",
        },
        correct="right",
        why={
            "right": "Goed: de prestaties werden veel slechter als een model informatie uit het midden van een lange context nodig had. Welke woorden van een lijst halen mensen het slechtst terug?",
            "start": "Aan het begin waren de prestaties vaak het hoogst, net als bij de eerste items van een lijst. Waar in de prompt zakten de prestaties in?",
            "end": "Aan het eind waren de prestaties vaak het hoogst, net als bij de laatste items van een lijst. Waar in de prompt zakten de prestaties in?",
            "nowhere": "De plaats maakte veel uit, met een U-vormige curve. Waar ligt de bodem van een U?",
        },
    )
    choice_middle
    return (choice_middle,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Geheugensystemen: van een moment tot een leven lang](/course/open/cog-memory-systems?lang=nl) waren werkgeheugen en langetermijngeheugen opslagen; hier laat het seriepositie-effect beide aan het werk zien in één lijst, en laat de vergeetcurve zien hoe het langetermijngeheugen vervaagt. Met [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl) gebruikte je logaritmen en machten; hier laat een as in factoren van tien een maand in één afbeelding zien, en geeft een macht van 2 de kans om terug te halen. In *Begrippen indelen: prototypes en exemplaren* zie je hoe mensen dingen in soorten indelen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_middle, result_recall, result_savings):
    L.wrap_up(result_savings, result_recall, choice_middle)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
