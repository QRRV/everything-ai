# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-human-rights-frameworks. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-human-rights-frameworks", "nl")
    C = L.checks   # justified, covered en trigger, de zes maatregelen, de zeven activiteiten en de zes volgordes, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_profiling():
    quick_profiling = L.choice(
        "quick-profiling",
        question="Wat moet een zeer groot onlineplatform volgens artikel 38 van de DSA bieden bij elk recommender system?",
        options={
            "time": "Een feed met de nieuwste berichten bovenaan",
            "consent": "Toestemming bij elke aanbeveling",
            "right": "Minstens één optie zonder profilering",
            "search": "Niets meer dan een klein platform: artikel 38 gaat alleen over zoekmachines",
        },
        correct="right",
        why={
            "right": "Goed: artikel 38 vraagt bij elk recommender system om minstens één optie zonder profilering, en profilering werkt met persoonsgegevens. Welke oudere rechten beschermen persoonsgegevens?",
            "time": "De DSA schrijft geen feed op tijd voor: de wet vraagt om één soort optie. Welke? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
            "consent": "Artikel 38 vraagt niet om toestemming bij elke aanbeveling. Om welke optie vraagt het artikel? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
            "search": "Artikel 38 geldt voor zeer grote onlineplatforms en voor zeer grote onlinezoekmachines. Wat vraagt het artikel van beide? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
        },
    )
    quick_profiling
    return (quick_profiling,)


@app.cell(hide_code=True)
def quick_check_not_in():
    quick_not_in = L.choice(
        "quick-not-in",
        question="Wat laat dit programma zien?\n\n```python\nsent = [\"early warning\"]\nhours = 80\nprint(\"notification\" not in sent and hours > 72)\n```",
        options={
            "empty": "`False`, omdat `sent` niet leeg is",
            "right": "`True`, omdat beide delen `True` zijn",
            "error": "Een foutmelding",
            "not": "`False`, omdat `not` de hele regel omdraait, ook `hours > 72`",
        },
        correct="right",
        why={
            "right": "Goed: `\"notification\" not in sent` is `True`, want alleen de vroegtijdige waarschuwing is verstuurd, en `80 > 72` is `True`. In deze les heeft een maatregel een wet, een legitiem doel en noodzaak nodig: hoeveel delen verbindt `and` dan?",
            "empty": "`not in` vraagt of één waarde in de lijst ontbreekt, niet of de lijst leeg is. Staat `\"notification\"` in `sent`? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
            "error": "`not in` werkt op een lijst en geeft `True` of `False`, zonder foutmelding. Welke waarde geeft het hier? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
            "not": "`not in` hoort alleen bij `\"notification\"` en `sent`, en `and` verbindt de rest. Wat geeft elk deel? Zie [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl).",
        },
    )
    quick_not_in
    return (quick_not_in,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl) gaven vier EU-wetten plichten aan platforms, bedrijven en makers. Onder deze wetten liggen oudere rechten, en deze rechten binden de staten zelf. Op 5 februari 2020 oordeelde de rechtbank in Den Haag dat de wet achter SyRI, een Nederlands systeem dat gegevens van veel overheidsinstanties koppelde om fraude op te sporen, in strijd was met artikel 8 van het Europees Verdrag voor de Rechten van de Mens: het recht op respect voor het privéleven. Dat verdrag komt uit 1950, toen AI nog niet bestond, en rechters passen het verdrag nog altijd toe op AI. In deze les controleer je of een inmenging in het privéleven voldoet aan de drie voorwaarden van artikel 8, of het nieuwe AI-verdrag van de Raad van Europa een activiteit dekt, en welke ratificatie dat verdrag in werking brengt.

    **Een voorbeeld uit het dagelijks leven.** Een winkel mag bij de uitgang alleen onder voorwaarden in je tas kijken: een regel bij de deur, een goede reden, zoals diefstal, en niet meer dan nodig is voor de reden, een blik in de tas en geen doorzoeking van je jas. Ook een staat moet aan zulke voorwaarden voldoen als de staat mensen met AI in de gaten houdt.
    """)
    return


@app.cell(hide_code=True)
def predict_glukhin():
    guess_glukhin = L.guess(
        "glukhin",
        question="Nikolay Glukhin hield een eenmansdemonstratie in de metro van Moskou, met een levensgroot kartonnen figuur van een demonstrant. De politie vond foto's ervan online en gebruikte gezichtsherkenning op de foto's en op de camera's van de metro; daarna arresteerde de politie Glukhin in een trein. In oktober 2019 bevestigde de rechtbank van de stad Moskou een boete van 20.000 roebel, ongeveer 283 euro. Wat besliste het Europees Hof voor de Rechten van de Mens op 4 juli 2023? Antwoord voordat je verder leest.",
        options={
            "fine": "Dat de boete terecht was, omdat de demonstratie Russische regels brak",
            "late": "Niets: Rusland was in 2022 geen partij meer bij het verdrag, dus kon het Hof geen oordeel geven",
            "speech": "Dat alleen de vrijheid van meningsuiting geschonden was",
            "right": "Dat Rusland het recht op privéleven en de vrijheid van meningsuiting schond",
        },
        reveal="**Dat Rusland het recht op privéleven en de vrijheid van meningsuiting schond.** Op 4 juli 2023 stelde het Hof een schending vast van artikel 8 en van artikel 10, de vrijheid van meningsuiting. Volgens het Hof was het verwerken van de persoonsgegevens van Glukhin tijdens een vreedzame demonstratie, zonder enig gevaar voor de openbare orde of veiligheid, bijzonder ingrijpend. Rusland was sinds 16 september 2022 geen partij meer bij het verdrag; de feiten kwamen eerder, dus kon het Hof nog oordelen.",
    )
    guess_glukhin
    return (guess_glukhin,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Rechten met plichten voor staten.** De EU-wetten tot nu toe geven vooral plichten aan bedrijven en producten. Mensenrechtenverdragen geven plichten aan staten: een staat moet de rechten zelf respecteren, en de rechten met wetten beschermen. In Europa tellen voor AI vier bronnen van rechten. Drie komen van de Raad van Europa, een organisatie van 46 staten los van de EU: het Europees Verdrag voor de Rechten van de Mens (EVRM), Verdrag 108 over persoonsgegevens, en sinds 2024 het AI-verdrag. De vierde is het eigen Handvest van de grondrechten van de EU. De afbeelding laat zien wat elke bron beschermt, stand op 2 december 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Het EVRM en artikel 8.** Het EVRM is op 4 november 1950 in Rome ondertekend. Volgens artikel 1 verzekeren de Hoge Verdragsluitende Partijen de rechten van het verdrag aan iedereen binnen de eigen rechtsmacht: een staat is de rechten verschuldigd aan iedereen op het grondgebied, burger of niet. Artikel 8, lid 1, geeft iedereen recht op respect voor het privéleven en het familieleven, de woning en de briefwisseling. Artikel 8, lid 2, zegt wanneer een staat toch mag ingrijpen: een overheid mag zich niet mengen in de uitoefening van dit recht, behalve als de inmenging bij de wet is voorzien en in een democratische samenleving nodig is, voor een doel uit een lijst: de nationale veiligheid, de openbare veiligheid, het economisch welzijn van het land, het voorkomen van wanordelijkheden en strafbare feiten, de bescherming van de gezondheid of de goede zeden, en de bescherming van de rechten en vrijheden van anderen. Een inmenging vraagt dus om drie dingen: een wet, een doel uit de lijst, en noodzaak. Zo toetste de rechtbank in Den Haag ook SyRI. Volgens artikel 34 kan elke persoon met de klacht slachtoffer te zijn van een schending zich wenden tot het Europees Hof voor de Rechten van de Mens, onder de voorwaarden van het verdrag.
        """),
        mo.md(r"""
        **Verdrag 108 en 108+.** Verdrag 108 van de Raad van Europa, van 28 januari 1981, beschermt mensen bij de geautomatiseerde verwerking van persoonsgegevens. Verdrag 108+, de herziening van 2018, bevat nieuwe bepalingen over biometrische gegevens, algoritmische transparantie en sterker toezicht, en ook staten buiten de Raad van Europa kunnen meedoen. Op 15 mei 2026 ratificeerde de Republiek Moldavië het protocol voor de herziening.
        """),
        mo.md(r"""
        **Het Handvest van de EU.** Het Handvest van de grondrechten van de EU is van 7 december 2000, en volgens het Bureau van de EU voor de grondrechten (FRA) werd het Handvest juridisch bindend met de inwerkingtreding van het Verdrag van Lissabon op 1 december 2009. Het Handvest telt 54 artikelen. Artikel 7 gaat over respect voor het privéleven en het familieleven. Artikel 8 geeft iedereen recht op bescherming van de eigen persoonsgegevens: de gegevens moeten op een behoorlijke manier worden verwerkt, voor bepaalde doelen, en met toestemming van de betrokkene of op een andere gerechtvaardigde grondslag uit de wet; iedereen mag de gegevens inzien en laten rechtzetten; en een onafhankelijke autoriteit ziet toe op deze regels. Het Handvest richt zich tot de organen van de EU, en tot de lidstaten alleen als de lidstaten het recht van de Unie uitvoeren. Over de rechten uit het EVRM schrijft de Commissie: als het Handvest rechten uit dat verdrag bevat, zijn de inhoud en de reikwijdte hetzelfde. Een beperking van een recht moet bij wet zijn gesteld, en mag volgens het evenredigheidsbeginsel alleen als de beperking nodig is.
        """),
        mo.md(r"""
        **Het AI-verdrag.** Het Comité van Ministers van de Raad van Europa nam het AI-verdrag op 17 mei 2024 aan. De 46 lidstaten, de EU en 11 staten buiten de Raad van Europa onderhandelden erover, en de Raad van Europa noemt het verdrag het eerste internationale juridisch bindende verdrag over AI. Op 5 september 2024 ging het verdrag in Vilnius open voor ondertekening, en Andorra, Georgië, IJsland, Noorwegen, de Republiek Moldavië, San Marino, het Verenigd Koninkrijk, Israël, de Verenigde Staten en de EU ondertekenden het verdrag; later volgden meer staten, zoals Noord-Macedonië op 8 mei 2026.
        """),
        mo.md(r"""
        **Waar het verdrag voor geldt, en wanneer het begint.** Het verdrag geldt voor activiteiten in de levenscyclus van AI-systemen door overheden, of door privépartijen namens een overheid. Voor de andere privépartijen legt elke staat in een verklaring vast hoe de staat met de risico's omgaat: door de beginselen en verplichtingen van hoofdstuk II tot en met VI van het verdrag toe te passen, of met andere maatregelen. Het verdrag dekt privépartijen dus niet vanzelf, zoals Babická en Giacomin van de Internationale Commissie van Juristen op 5 november 2024 schreven; van de eerste tien ondertekenaars had alleen Noorwegen verklaard de hoofdstukken toe te passen op privépartijen. Een staat hoeft het verdrag niet toe te passen op de bescherming van de eigen nationale veiligheid, op defensie, en op onderzoek en ontwikkeling van AI dat nog niet beschikbaar is voor gebruik. Het verdrag treedt in werking op de eerste dag van de maand na drie maanden vanaf de datum waarop vijf ondertekenaars, waarvan minstens drie lidstaten van de Raad van Europa, het verdrag hebben geratificeerd. Het Europees Parlement stemde op 11 maart 2026 in met de sluiting, en de EU ratificeerde het verdrag op 15 mei 2026, in Chișinău. Op 2 december 2026 meldt geen bron van de course dat het verdrag in werking is.
        """),
        mo.md(r"""
        **De rechten in Python.** `C.AIMS` bevat de zes doelen van artikel 8, lid 2, ingekort: `"national security"`, `"public safety"`, `"economic well-being"`, `"prevention of crime"`, `"health or morals"` en `"rights of others"`. `C.MEASURES` bevat zes maatregelen van een staat, bedacht door de course, elk een dictionary met `"name"`, `"law"`, `True` als een wet in de maatregel voorziet, `"aim"`, en `"necessary"`, `True` als de maatregel in een democratische samenleving nodig is. `C.EXCLUDED` is `["national security", "national defense", "research"]`, de terreinen waarop een staat het AI-verdrag niet hoeft toe te passen. `C.ACTIVITIES` bevat zeven activiteiten met AI, bedacht door de course, elk met `"name"`, `"actor"` en `"field"`; de handelende partij is `"public authority"`, een overheid, `"contractor"`, een opdrachtnemer namens een overheid, of `"private"`, een privépartij. `C.MEMBER` zegt van elke bedachte partij of de partij een lidstaat van de Raad van Europa is: `C.MEMBER["union"]` is `False`, net als bij de EU, en `C.MEMBER["alba"]` is `True`. `C.RUNS` bevat zes bedachte volgordes van ratificaties, elk een lijst met partijen.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **AI-verdrag van de Raad van Europa** | aa-IE-ver-drag van de RAAT van eu-ROO-pa | het verdrag van de Raad van Europa uit 2024 over AI en mensenrechten, democratie en de rechtsstaat, voor overheden en voor wie namens een overheid handelt; in werking zodra vijf ondertekenaars, waarvan drie lidstaten, het verdrag hebben geratificeerd | `trigger(ratifications)` |
        | **EVRM** | ee-vee-er-EM | het Europees Verdrag voor de Rechten van de Mens uit 1950, het mensenrechtenverdrag van de Raad van Europa; artikel 8 beschermt het privéleven, en staat een inmenging alleen toe bij wet, voor een doel uit een lijst, en als de inmenging nodig is | `justified(measure)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen zoals de bronnen er op 2 december 2026 bij stonden: ondertekeningen, ratificaties en verklaringen veranderen, en rechters lezen elk recht veel preciezer dan een paar zinnen kunnen. Zoek de huidige tekst op voordat je erop vertrouwt."),
        L.watch_out("De checks van de course zijn eenvoudiger dan het recht. Een rechter weegt de noodzaak per geval, de doelen van artikel 8 zijn langer dan de woorden in `C.AIMS`, en het AI-verdrag laat elke staat kiezen hoe de staat met privépartijen en met nationale veiligheid omgaat."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit welke rechten gelden als AI het privéleven van mensen raakt, zoals de course het vereenvoudigt:

    1. Vraag wie handelt: een overheid, een privépartij namens een overheid, of een bedrijf voor zichzelf.
    2. Toets bij een staat artikel 8 van het EVRM: een wet voorziet in de inmenging, de inmenging dient een doel uit de lijst, en de inmenging is nodig in een democratische samenleving.
    3. Toets ook het Handvest als een lidstaat EU-recht toepast: artikel 7 voor het privéleven, en artikel 8 voor persoonsgegevens, met toestemming of een andere gerechtvaardigde grondslag uit de wet.
    4. Toets Verdrag 108+ bij een systeem met persoonsgegevens; ook staten buiten de Raad van Europa kunnen aan dat verdrag meedoen.
    5. Kijk of het AI-verdrag de activiteit dekt, en of het verdrag in werking is: vijf ratificaties, waarvan drie door lidstaten.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel laat zien: de doelen van artikel 8, lid 2, camera, de eerste maatregel, de terreinen waarop het AI-verdrag niet hoeft te gelden naast triage, de derde activiteit, en de eerste volgorde van ratificaties, met of de union en alba lidstaten zijn. Voer de cel uit.
    """)
    return


@app.cell
def example_rights():
    print(C.AIMS)
    print(C.MEASURES[0])
    print(C.EXCLUDED, C.ACTIVITIES[2])
    print(C.RUNS[0], C.MEMBER["union"], C.MEMBER["alba"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Camera, `{'name': 'camera', 'law': True, 'aim': 'public safety', 'necessary': True}`, heeft een wet, een doel uit de lijst en noodzaak: een gerechtvaardigde inmenging. Triage, `{'name': 'triage', 'actor': 'contractor', 'field': 'health'}`, draait bij een opdrachtnemer namens een overheid, in de zorg, en de zorg staat niet in `['national security', 'national defense', 'research']`: het verdrag dekt triage, met of zonder verklaring. In de eerste volgorde `['union', 'alba', 'isle', 'brio', 'cora', 'dune']` telt de union als ratificatie en niet als lidstaat, `False`, en alba als allebei, `True`. In Oefening 1 zegt `justified` of een maatregel aan de drie voorwaarden voldoet; in Oefening 2 zegt `covered` of het AI-verdrag een activiteit dekt; in Oefening 3 geeft `trigger` de partij waarvan de ratificatie het verdrag in werking brengt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_justified():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Is de inmenging gerechtvaardigd?

        `justified(measure)` zegt of de maatregel `measure` van een staat voldoet aan de voorwaarden van artikel 8, lid 2, van het EVRM, zoals de course de voorwaarden vereenvoudigt: een wet voorziet in de maatregel, de maatregel dient een doel uit de lijst, en de maatregel is nodig in een democratische samenleving. In het vak is `AIMS` gegeven, met dezelfde waarde als `C.AIMS`. De functie berekent eerst `legitimate`, en `legitimate` is `True` als het doel van `measure` in `AIMS` staat. Vervang de `...` door een voorwaarde die `True` is als `measure` een wet heeft, `legitimate` `True` is, en `measure` nodig is.

        De check roept `justified(C.MEASURES[0])` aan, en dat moet `True` geven. Daarna `justified(C.MEASURES[1])`, en dat moet `False` geven. Daarna `justified(C.MEASURES[2])`, en dat moet `False` geven. Daarna volgen meer gevallen, onder andere met score, tracker, faces en een maatregel waarvoor niets klopt.
        """),
        L.task("Laat `justified` alleen `True` geven als de maatregel een wet, een legitiem doel en noodzaak heeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_justified():
    box_justified = L.code_box("justified", lines=4)
    box_justified
    return (box_justified,)


@app.cell(hide_code=True)
def check_justified(box_justified):
    result_justified = L.check("justified", box_justified.value)
    result_justified
    return (result_justified,)


@app.cell(hide_code=True)
def hints_justified():
    L.hints(
        "justified",
        [
            "`measure` bewaart onder `\"law\"` of een wet in de maatregel voorziet, en onder `\"necessary\"` of de maatregel nodig is, allebei `True` of `False`, en `legitimate` bevat het antwoord over het doel. Welk woord verbindt voorwaarden als alle voorwaarden moeten kloppen?",
            "Controleer met de hand met `justified(C.MEASURES[1])`: scan dient het voorkomen van misdaad, een doel uit de lijst, en is nodig, en toch voorziet geen wet in scan. De check verwacht dus `False`.",
            "`    return measure[___] and ___ and measure[___]`",
        ],
        why="`measure[\"law\"] and legitimate and measure[\"necessary\"]` is alleen `True` als alle drie de voorwaarden kloppen. In de gevallen die de check als eerste laat zien is elke maatregel met een wet en een legitiem doel ook nodig, dus valt het weglaten van de noodzaak pas op in de andere gevallen, zoals `justified(C.MEASURES[3])`, score.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_covered():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Dekt het AI-verdrag deze activiteit?

        `covered(activity, declared)` zegt of de beginselen en verplichtingen van het AI-verdrag gelden voor de activiteit `activity`, in een staat waarin `declared` `True` is als de staat heeft verklaard de beginselen en verplichtingen toe te passen op privépartijen, zoals de course artikel 3 vereenvoudigt. In het vak is `EXCLUDED` gegeven, met dezelfde waarde als `C.EXCLUDED`. De functie geeft `False` als het terrein van `activity` in `EXCLUDED` staat. Vervang de `...` door een voorwaarde die `True` is als de handelende partij van `activity` geen privépartij is, of als `declared` `True` is.

        De check roept `covered(C.ACTIVITIES[0], False)` aan, en dat moet `True` geven. Daarna `covered(C.ACTIVITIES[1], False)`, en dat moet `False` geven. Daarna `covered(C.ACTIVITIES[1], True)`, en dat moet `True` geven. Daarna volgen meer gevallen, onder andere met triage, border, drone, lab en loans.
        """),
        L.task("Laat `covered` `True` geven bij een overheid of een opdrachtnemer, en bij een privépartij in een staat met een verklaring."),
    ])
    return


@app.cell(hide_code=True)
def exercise_covered():
    box_covered = L.code_box("covered", lines=5)
    box_covered
    return (box_covered,)


@app.cell(hide_code=True)
def check_covered(box_covered):
    result_covered = L.check("covered", box_covered.value)
    result_covered
    return (result_covered,)


@app.cell(hide_code=True)
def hints_covered():
    L.hints(
        "covered",
        [
            "`activity` bewaart onder `\"actor\"` wie handelt, en `declared` zegt of de staat heeft verklaard dat het verdrag voor privépartijen geldt. Welk teken vraagt of twee waarden verschillen, en welk woord verbindt twee voorwaarden als één van de twee genoeg is?",
            "Controleer met de hand met `covered(C.ACTIVITIES[1], True)`: bij hiring handelt een privébedrijf, op het terrein van werk, en werk staat niet in `EXCLUDED`, en de staat heeft het verklaard. De check verwacht dus `True`.",
            "`    return activity[___] != ___ ___ declared`",
        ],
        why="`activity[\"actor\"] != \"private\" or declared` is `True` bij een overheid, bij een opdrachtnemer namens een overheid, en bij een privépartij in een staat met een verklaring. In de gevallen die de check als eerste laat zien komt geen opdrachtnemer voor, dus valt alleen vragen naar een overheid pas op in de andere gevallen, zoals `covered(C.ACTIVITIES[2], False)`, triage.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_trigger():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke ratificatie brengt het verdrag in werking?

        `trigger(ratifications)` geeft de partij waarvan de ratificatie het AI-verdrag in werking brengt, zoals de course het vereenvoudigt: de eerste partij waarbij vijf partijen hebben geratificeerd, waarvan minstens drie lidstaten van de Raad van Europa. Gebeurt dat nooit, dan geeft de functie `None`. In het vak is `MEMBER` gegeven, met dezelfde waarde als `C.MEMBER`. De functie loopt in volgorde door elke `party` van `ratifications` en telt de ratificaties tot dan toe in `total`, en de lidstaten daarvan in `members`; `MEMBER[party]` is `True` bij een lidstaat. Vervang de `...` door een voorwaarde die `True` is als `total` minstens 5 is en `members` minstens 3.

        De check roept `trigger(C.RUNS[0])` aan, en dat moet `"cora"` geven. Daarna `trigger(C.RUNS[1])`, en dat moet `None` geven. Daarna `trigger(C.RUNS[2])`, en dat moet `"elm"` geven. Daarna volgen meer gevallen, onder andere met volgordes waarin de vijfde ratificatie niet genoeg is, en een lege lijst.
        """),
        L.task("Laat `trigger` de eerste partij geven met minstens 5 ratificaties en minstens 3 lidstaten, of `None`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_trigger():
    box_trigger = L.code_box("trigger", lines=11)
    box_trigger
    return (box_trigger,)


@app.cell(hide_code=True)
def check_trigger(box_trigger):
    result_trigger = L.check("trigger", box_trigger.value)
    result_trigger
    return (result_trigger,)


@app.cell(hide_code=True)
def hints_trigger():
    L.hints(
        "trigger",
        [
            "`total` telt de ratificaties tot dan toe, en `members` de lidstaten daarvan. Welk teken vraagt of een getal minstens even groot is als een ander getal, en welk woord verbindt twee voorwaarden als beide moeten kloppen?",
            "Controleer met de hand met `trigger(C.RUNS[1])`: de union, alba en brio maken drie ratificaties, twee daarvan door lidstaten, en daar eindigt de lijst. De check verwacht dus `None`.",
            "`        if ___ >= 5 ___ members >= ___:`",
        ],
        why="`total >= 5 and members >= 3` stopt bij de eerste partij waarbij beide aantallen hoog genoeg zijn. In de gevallen die de check als eerste laat zien brengt de vijfde ratificatie drie lidstaten mee of komt de vijfde ratificatie nooit, dus valt alleen de ratificaties tellen pas op in de andere gevallen, zoals `trigger(C.RUNS[3])`, waar de vijfde ratificatie, elm, slechts twee lidstaten meebrengt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een fraudecontrole met een model

    Een gemeente koos een huishouden voor een fraudecontrole, en het huishouden vraagt wat de rechten zijn.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een gemeente kiest huishoudens voor een fraudecontrole met een model dat gegevens over waterverbruik, schulden en adressen combineert. Geen wet zegt welke gegevens het model mag gebruiken, en niemand buiten de gemeente mag zien hoe het model kiest. Een gekozen huishouden vraagt wat het EVRM biedt. Wat antwoord je?",
        options={
            "right": "Het huishouden kan naar de rechter met artikel 8 van het EVRM, net als bij SyRI in 2020",
            "old": "Niets: het EVRM komt uit 1950 en kent geen AI",
            "treaty": "Alleen een klacht volgens het AI-verdrag, dat sinds 2024 in werking is",
            "gdpr": "Nog niets: mensenrechten binden alleen de EU zelf, dus moet het huishouden eerst wachten op een uitspraak volgens de AVG",
        },
        correct="right",
        why={
            "right": "Goed: de controle is een inmenging in het privéleven door een overheid, en zonder wet over de werking faalt de controle op de eerste voorwaarde van artikel 8, lid 2. Naar welke twee voorwaarden kijkt een rechter daarna?",
            "old": "Artikel 8 beschermt het privéleven, welke techniek ook: de rechtbank in Den Haag paste het artikel in 2020 toe op SyRI. Welke voorwaarden stelt artikel 8, lid 2?",
            "treaty": "Het AI-verdrag is in 2024 ondertekend, en op 2 december 2026 meldt geen bron van de course dat het verdrag in werking is. Welk ouder verdrag beschermt het privéleven al?",
            "gdpr": "Het EVRM bindt de staten van de Raad van Europa, en een huishouden kan zich bij de rechter op het EVRM beroepen. Welk artikel beschermt het privéleven?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [De digitale regels van de EU: DSA, DMA, dataverordening en cyberweerbaarheidsverordening](/course/open/law-eu-digital-rulebook?lang=nl) gaven vier EU-wetten plichten aan platforms, bedrijven en makers; hier binden de rechten onder deze wetten de staten, en de EU zelf. Met je `justified` voldoen camera en tracker aan de drie voorwaarden van artikel 8, lid 2: scan mist een wet, profile een legitiem doel, en score en faces de noodzaak. Met je `covered` geldt het AI-verdrag voor benefits en triage in elke staat, voor hiring en loans alleen met een verklaring, en voor border, drone en lab nooit. Met je `trigger` brengen cora, elm, fjord en gale het verdrag in werking, en komen de tweede en de laatste volgorde er nooit. In *Dark patterns, nudges en manipulatie* zie je hoe een ontwerp een keuze kan sturen, en wanneer sturen manipulatie wordt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_covered, result_justified, result_trigger):
    L.wrap_up(result_justified, result_covered, result_trigger, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
