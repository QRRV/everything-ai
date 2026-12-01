# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-automation-bias. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-automation-bias", "nl")
    C = L.checks   # commissie en omissie, de verzonnen onderdelen en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl) en [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_reliance():
    quick_reliance = L.choice(
        "quick-reliance",
        question="John Lee en Katrina See houden vertrouwen en reliance uit elkaar. Welke van deze keuzes is reliance?",
        options={
            "trust": "Denken dat de app goed is",
            "right": "De app volgen tijdens een rit",
            "share": "Het aandeel ritten waarop de app gelijk heeft",
            "feel": "Een gevoel dat groeit elke keer dat de app gelijk heeft, en dat zakt als je de app zelf een fout ziet maken",
        },
        correct="right",
        why={
            "right": "Goed: volgens Lee en See is vertrouwen een houding, en reliance gedrag. In deze les kijk je naar dat gedrag waar het misgaat: een machine volgen terwijl de machine fout zit, en missen wat de machine niet laat zien.",
            "trust": "Hier denk je iets over de app. Zo'n houding is vertrouwen; reliance is wat je ermee doet. Welke keuze is iets wat je doet? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "share": "Dat is hoe betrouwbaar de app is, en dat zegt iets over de app. Reliance gaat over de persoon. Welke keuze is iets wat de persoon doet? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
            "feel": "Een gevoel over de app is vertrouwen. Vertrouwen stuurt reliance, zonder reliance te bepalen. Welke keuze is iets wat je doet? Zie [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl).",
        },
    )
    quick_reliance
    return (quick_reliance,)


@app.cell(hide_code=True)
def quick_check_reviewer():
    quick_reviewer = L.choice(
        "quick-reviewer",
        question="Een beoordelaar controleert de voorstellen van een model, en is het in 95 van de 100 gevallen met het model eens. Wat zegt dat over de controle?",
        options={
            "good": "Dat de controle goed werkt",
            "model": "Dat het model in 95 gevallen gelijk heeft",
            "right": "Weinig: het gaat erom hoeveel fouten van het model de beoordelaar herstelt",
            "lazy": "Dat de beoordelaar niet goed kijkt, want wie zorgvuldig controleert is het in meer dan één op de tien gevallen oneens met een model",
        },
        correct="right",
        why={
            "right": "Goed: het eens zijn zegt hoe vaak de beoordelaar ja zei, niet of een van beiden gelijk had. In deze les deel je de doorgelaten fouten op in twee soorten.",
            "good": "95 keer eens zijn kan ook betekenen: ja zeggen tegen de fouten van het model. Wat zou je in plaats daarvan tellen? Zie [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).",
            "model": "Het eens zijn vergelijkt de beoordelaar met het model, niet met het goede antwoord. Hoe zou je te weten komen hoe vaak het model gelijk heeft? Zie [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).",
            "lazy": "Ook een zorgvuldige beoordelaar van een goed model is het vaak met het model eens. Wat vertelt je of de controle werkt? Zie [Een mens in de loop](/course/open/rai-human-oversight?lang=nl).",
        },
    )
    quick_reviewer
    return (quick_reviewer,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In juni 1995 voer het cruiseschip Royal Majesty van Bermuda naar Boston, met 1.509 mensen aan boord. Onderweg raakte de kabel van de gps-antenne los. De gps stopte niet: het apparaat schakelde over op gegist bestek, een schatting uit snelheid en koers, en de automatische piloot bleef op deze schatting sturen. Meer dan 34 uur lang merkte niemand op de brug er iets van. Een tweede systeem voor de plaatsbepaling liet zien waar het schip echt was, en de uitkijk meldde lichten en daarna blauw en wit water recht vooruit. Het schip liep vast op een zandbank bij Nantucket, 17 mijl uit koers. Niemand raakte gewond. De onderzoekers van de NTSB noemden als eerste oorzaak dat de wachtofficieren te veel leunden op de automatische functies van het geïntegreerde brugsysteem. Hier gingen twee dingen mis: niemand zag wat de machine niet liet zien, en de bemanning volgde de machine terwijl andere tekens zeiden dat de machine fout zat.

    **Een voorbeeld uit het dagelijks leven.** De spellingscontrole onderstreept een typfout niet, en je verstuurt de tekst zonder de tekst nog eens te lezen. Autocorrectie verandert een woord in het verkeerde woord, en dat verstuur je ook. In het eerste geval miste je wat de machine niet aanwees; in het tweede ging je met de machine mee de fout in.
    """)
    return


@app.cell(hide_code=True)
def predict_engine():
    guess_engine = L.guess(
        "engine",
        question="Kathleen Mosier en collega's (1998) lieten ervaren verkeersvliegers vliegen in een vluchtsimulator. Tijdens de vlucht toonde het scherm met de motorwaarschuwingen brand in een van de motoren. De waarschuwing was vals: geen van de andere tekens in de cockpit wees op brand. Hoeveel van de piloten zetten de motor uit? Antwoord voordat je verder leest.",
        options={
            "quarter": "Ongeveer een kwart",
            "half": "Ongeveer de helft",
            "right": "Allemaal",
            "none": "Bijna niemand, want piloten leren een motor niet uit te zetten op alleen één waarschuwing, en de andere tekens wezen niet op brand",
        },
        reveal="**Allemaal.** Volgens Raja Parasuraman en Dietrich Manzey (2010) besloten in dat onderzoek alle piloten de motor uit te zetten op de valse waarschuwing van EICAS, het scherm met de motorwaarschuwingen. Toch zeiden de piloten in het gesprek achteraf dat zo'n waarschuwing alleen niet genoeg zou zijn om een motor helemaal uit te zetten. En 67% van de piloten zei minstens één ander teken van de brand te hebben gezien, terwijl dat teken er niet was.",
    )
    guess_engine
    return (guess_engine,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee nieuwe fouten.** In [Een mens in de loop](/course/open/rai-human-oversight?lang=nl) was automation bias: meer op het voorstel van een systeem vertrouwen dan het bewijs toelaat. Mosier en collega's omschrijven het zo: omissie- en commissiefouten ontstaan wanneer het signaal van een geautomatiseerd hulpmiddel als vuistregel de plaats inneemt van zelf alert informatie zoeken en verwerken. Het signaal van het hulpmiddel neemt de plaats in van zelf kijken. Dat geeft twee soorten fouten. Een **omissiefout** is een probleem missen omdat een geautomatiseerd hulpmiddel er geen melding van gaf. Een **commissiefout** is doen wat een geautomatiseerd hulpmiddel zegt, terwijl andere informatie laat zien dat het niet klopt. Beide fouten zijn nieuw: zonder hulpmiddel wacht niemand op een melding, en volgt niemand een verkeerd advies. Je zag het daar al bij studenten: met het hulpmiddel misten de studenten 41% van de gebeurtenissen waar het hulpmiddel niets over meldde, tegen 3% zonder hulpmiddel, en de studenten volgden de verkeerde instructies in ongeveer 65% van de gevallen (Linda Skitka, Kathleen Mosier en Mark Burdick, 1999).

        **Ook in de geneeskunde.** Eugenio Alberdi en collega's (2004) keken naar radiologen bij het lezen van mammogrammen met een hulpmiddel dat verdachte plekken markeert. Bij kanker zonder enige markering van het hulpmiddel vonden lezers met het hulpmiddel 33%, tegen 54% bij lezers zonder hulpmiddel: omissiefouten. Thomas Dratsch en collega's (2023) lieten 27 radiologen mammogrammen zien met een voorgestelde beoordeling, zogenaamd van een AI-systeem. De onderzoekers kozen de voorstellen zelf, en 12 van de 40 waren fout. Klopte het voorstel, dan beoordeelde de minst ervaren groep 79,7% van de mammogrammen goed; klopte het voorstel niet, dan 19,8%. De meest ervaren groep ging van 82,3% naar 45,5%.

        **Wat het vaker of minder vaak maakt.** Ervaring helpt een beetje, maar beschermt niet: volgens Raja Parasuraman en Dietrich Manzey (2010) komt automation bias voor bij zowel beginners als experts, en de piloten in de vluchtsimulator waren ervaren verkeersvliegers. Drukte maakt het erger: volgens dezelfde auteurs verschijnen de effecten vooral bij een hoge werkdruk. Een overzicht van 74 onderzoeken door Kate Goddard en collega's (2012) noemt daarnaast een ingewikkelde taak en tijdsdruk. Bij studenten hielp verantwoording: wie verantwoording moest afleggen over de totale prestatie of over het aantal goede beslissingen maakte minder fouten van beide soorten dan wie te horen kreeg dat de prestatie niet werd vastgelegd (Skitka, Mosier en Burdick, 2000). Bij beroepspiloten maakte een eis tot verantwoording van de onderzoekers geen duidelijk verschil; de piloten met een eigen gevoel van verantwoording controleerden de automatisering vaker.

        De afbeelding deelt de gevallen van een hulpmiddel in vier soorten in. In twee daarvan zit een nieuwe fout.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Een controle van de meldingen kan een commissiefout opvangen, want er is een melding om te controleren. Een omissiefout laat niets te controleren over: je vindt zo'n fout alleen door zelf te kijken.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **commissiefout** | kom-mis-SIE-fout | doen wat een geautomatiseerd hulpmiddel zegt, terwijl andere informatie laat zien dat het niet klopt | `commission(aid, problem, acted)` |
        | **omissiefout** | oh-mis-SIE-fout | een probleem missen omdat een geautomatiseerd hulpmiddel er geen melding van gaf | `omission(aid, problem, acted)` |
        """),
        L.watch_out("De onderdelen, het hulpmiddel en de inspecteurs in de afbeeldingen zijn verzonnen door de course. Een aandeel fouten zegt alleen iets naast het aantal kansen: een hulpmiddel met 6 onterechte meldingen geeft iemand alleen 6 kansen om zo'n melding te volgen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kom je erachter hoe vaak mensen een machine volgen waar de machine fout zit:

    1. Verzamel gevallen waarvan je achteraf hoort of er echt een probleem was.
    2. Noteer per geval of het hulpmiddel iets meldde, en of de persoon ingreep.
    3. Neem de onterechte meldingen: een melding zonder probleem. Het aandeel daarvan dat de persoon volgde is het aandeel commissiefouten.
    4. Neem de stille problemen: een probleem zonder melding. Het aandeel daarvan dat de persoon ook miste is het aandeel omissiefouten.
    5. Vergelijk de twee aandelen tussen situaties, zoals rustig en druk, of met en zonder verantwoording.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Bij de 40 verzonnen onderdelen van de afbeeldingen geeft een hulpmiddel een melding als het denkt dat een onderdeel op een lopende band defect is. De inspecteur in de cel heeft haast: een 1 in `acted` betekent dat de inspecteur het onderdeel van de band haalde. Twee arrays van 0 en 1 vermenigvuldigen geeft alleen een 1 waar beide 1 zijn, dus markeert `aid * (1 - problem)` de meldingen bij onderdelen zonder defect. En `acted == problem` is `True` waar de inspecteur goed besliste. Voer de cel uit.
    """)
    return


@app.cell
def example_parts():
    import numpy as np

    aid = np.array([0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0,
                    0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0])
    problem = np.array([0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0,
                        0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0])
    acted = np.array([0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0,
                      0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0])

    print(aid.sum())
    print((aid * (1 - problem)).sum())
    print((acted == problem).mean())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het hulpmiddel gaf 16 meldingen, en 6 daarvan waren onterecht. De inspecteur besliste bij 82,5% van de onderdelen goed, en dat klinkt prima. Alleen zegt een aandeel van alle 40 onderdelen weinig over de gevallen waar het om gaat: de 6 onterechte meldingen, en de 4 defecte onderdelen zonder melding. In Oefening 1 reken je uit hoe vaak de inspecteur een onterechte melding volgde. In Oefening 2 reken je uit hoe vaak een defect onderdeel zonder melding erdoor glipte.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_commission():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een onterechte melding volgen

        `commission(aid, problem, acted)` geeft het aandeel van de onterechte meldingen dat de persoon volgde. `aid` is een lijst met een 1 voor elk geval waarin het hulpmiddel iets meldde en een 0 waar het hulpmiddel zweeg, `problem` heeft een 1 voor elk geval met echt een probleem, en `acted` heeft een 1 voor elk geval waarin de persoon ingreep alsof er een probleem was. Na `import numpy as np` maakt `np.array` van de drie lijsten de arrays `a`, `p` en `d`. `wrong` heeft een 1 voor elke onterechte melding: een melding zonder probleem. `.sum()` telt een array op: `np.array([1, 0, 1]).sum()` geeft `2`. Vervang de `...`.

        De check roept `commission([1, 1, 0, 1], [1, 0, 0, 0], [1, 1, 0, 0])` aan, wat `0.5` moet geven. Daarna `commission([1, 1, 1, 0, 1], [0, 0, 1, 1, 0], [1, 1, 1, 0, 1])`, wat `1.0` moet geven, en `commission([1, 1, 1, 1, 1, 0, 1, 1], [0, 0, 0, 0, 1, 1, 0, 1], [0, 1, 0, 0, 1, 0, 0, 1])`, wat `0.2` moet geven. Daarna gevallen waarin iemand 1 van de 3 onterechte meldingen volgt.
        """),
        L.task("Geef het aandeel van de onterechte meldingen dat de persoon volgde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_commission():
    box_commission = L.code_box("commission", lines=10)
    box_commission
    return (box_commission,)


@app.cell(hide_code=True)
def check_commission(box_commission):
    result_commission = L.check("commission", box_commission.value)
    result_commission
    return (result_commission,)


@app.cell(hide_code=True)
def hints_commission():
    L.hints(
        "commission",
        [
            "`wrong * d` is alleen 1 bij een onterechte melding waarop de persoon ingreep, en `.sum()` telt deze enen. `wrong.sum()` telt alle onterechte meldingen. Een aandeel is het eerste getal gedeeld door het tweede.",
            "Controleer met de hand met `commission([1, 1, 1], [0, 0, 1], [1, 0, 1])`: de eerste twee meldingen zijn onterecht, en de persoon volgde er een van. De derde melding is terecht en telt niet mee. Dan verwacht de check `0.5`.",
            "`    return ___`",
        ],
        why="`(wrong * d).sum() / wrong.sum()` deelt de gevolgde onterechte meldingen door alle onterechte meldingen. De noemer doet ertoe: gedeeld door alle gevallen zou het aandeel kleiner worden naarmate het hulpmiddel beter wordt, terwijl de persoon de fouten even vaak volgt. En houd alle decimalen: afgerond zou 1 van 6 eruitzien als 0,2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_omission():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Missen wat het hulpmiddel niet meldt

        `omission(aid, problem, acted)` geeft het aandeel van de stille problemen dat de persoon ook miste: problemen waarbij het hulpmiddel niets meldde, en de persoon ook niet ingreep. Na `import numpy as np` maakt `np.array` de arrays `a`, `p` en `d`, net als in Oefening 1. `silent` moet een 1 hebben voor elk probleem zonder melding, en een 0 voor elk ander geval. De laatste regel telt dan met `.sum()` bij hoeveel daarvan de persoon niet ingreep, en deelt door het aantal stille problemen. Vervang de `...`.

        De check roept `omission([0, 1, 0, 0], [1, 1, 0, 1], [0, 1, 0, 1])` aan, wat `0.5` moet geven. Daarna `omission([1, 0, 0, 1, 0], [1, 1, 0, 1, 1], [1, 0, 0, 1, 0])`, wat `1.0` moet geven, en `omission([0, 0, 1, 0, 1, 0, 0, 1], [1, 0, 1, 1, 1, 0, 1, 1], [1, 0, 1, 0, 1, 0, 1, 1])`, wat `0.3333333333333333` moet geven. Daarna gevallen met een onterechte melding.
        """),
        L.task("Markeer elk probleem dat het hulpmiddel niet meldde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_omission():
    box_omission = L.code_box("omission", lines=10)
    box_omission
    return (box_omission,)


@app.cell(hide_code=True)
def check_omission(box_omission):
    result_omission = L.check("omission", box_omission.value)
    result_omission
    return (result_omission,)


@app.cell(hide_code=True)
def hints_omission():
    L.hints(
        "omission",
        [
            "Een 1 in `silent` vraagt twee dingen tegelijk: `a` is 0, en `p` is 1. In Oefening 1 vroeg `wrong` om `a` gelijk aan 1 en `p` gelijk aan 0. Hoe maakte `wrong` van een 0 een 1?",
            "Controleer met de hand met `omission([0, 1, 0], [1, 1, 1], [0, 1, 1])`: het hulpmiddel zweeg bij het eerste en het derde probleem. De persoon miste het eerste en greep in bij het derde. Dan verwacht de check `0.5`.",
            "`    silent = ___`",
        ],
        why="`(1 - a) * p` is alleen 1 waar het hulpmiddel zweeg (`1 - a` is 1) en er een probleem was (`p` is 1). `p - a` geeft hetzelfde in gevallen zonder onterechte melding, maar bij een onterechte melding geeft het −1, en zo'n −1 trekt beide totalen van de laatste regel scheef.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een regel tegen de fouten

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_rule():
    choice_which = L.choice(
        "which",
        question="Een fabriek voert een regel in: bij elke melding komt er eerst een tweede meting van het onderdeel, en pas daarna grijpt iemand in. Welke fouten verandert deze regel niet?",
        options={
            "right": "De omissiefouten: een regel over meldingen kijkt nooit naar de onderdelen waar het hulpmiddel zwijgt",
            "commission": "De commissiefouten: een tweede meting kan niet laten zien dat een melding onterecht is",
            "neither": "Geen van beide: met de regel wordt elk onderdeel twee keer bekeken",
            "both": "Beide soorten, want mensen met haast slaan extra stappen over, en een regel met meer werk maakt de fouten van een drukke dienst nog waarschijnlijker",
        },
        correct="right",
        why={
            "right": "Goed: in de afbeeldingen volgde de inspecteur met alleen controle van de meldingen 1 van de 6 onterechte meldingen, terwijl alle 4 defecte onderdelen zonder melding erdoor glipten. Onderzoek vond dezelfde splitsing: training over automation bias verlaagde de commissiefouten van studenten, maar niet de omissiefouten (Skitka en collega's, 2000). Wat zou helpen tegen omissiefouten?",
            "commission": "Een tweede meting is precies wat laat zien dat een melding onterecht is: dat is de controle van de inspecteur met alleen controle van de meldingen. Welke fouten bleven er in de afbeeldingen over bij deze inspecteur?",
            "neither": "De regel voegt alleen een blik toe waar een melding is. Wie kijkt nog eens naar een defect onderdeel zonder melding?",
            "both": "Mensen kunnen een regel overslaan. Alleen vangt een gevolgde regel wel onterechte meldingen op. Hoeveel onterechte meldingen volgde de inspecteur met alleen controle van de meldingen in de afbeeldingen?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Vertrouwen en reliance: wanneer je op een systeem kunt leunen](/course/open/hai-trust?lang=nl) betekende op een passende manier leunen: een systeem volgen waar het systeem gelijk heeft en niet waar het systeem fout zit; hier verdeel je de gevallen waarin het misgaat in twee soorten. [Een mens in de loop](/course/open/rai-human-oversight?lang=nl) vroeg een mens om de fouten van een systeem op te vangen; een omissiefout is een fout zonder melding, en zo'n fout krijgt deze mens nooit te zien. In *Afkeer en waardering: wanneer mensen het algoritme afwijzen of verkiezen* kijk je naar de andere kant: na één zichtbare fout van een algoritme haken mensen soms af.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_commission, result_omission):
    L.wrap_up(result_commission, result_omission, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
