# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-user-centred-design. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-user-centred-design", "nl")
    C = L.checks   # sus en testers_needed, de verzonnen testers van een bibliotheekchatbot, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Een gesprek ontwerpen: beurten, herstel en fallback](/course/open/hai-conversation-design?lang=nl) en [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_fallback():
    quick_fallback = L.choice(
        "quick-fallback",
        question="Een verzonnen chatbot van een winkel begreep een klant twee keer niet. Wat doet een goede fallbackstrategie nu?",
        options={
            "right": "Overdragen aan een mens, of een andere weg aanbieden",
            "repeat": "Dezelfde vraag opnieuw stellen",
            "guess": "Het meest waarschijnlijke antwoord gokken",
            "end": "De chat zonder een woord beëindigen, want een derde poging irriteert de klant alleen nog meer",
        },
        correct="right",
        why={
            "right": "Goed: een fallback neemt het over als herstel steeds mislukt, zodat niemand vast blijft zitten. Maar alleen gebruikers kunnen laten zien of zo'n ontwerp werkt. Wie moet het proberen voordat het live gaat?",
            "repeat": "Dezelfde vraag na twee missers werkt zelden. Wat nam het over toen herstel steeds mislukte? Zie [Een gesprek ontwerpen: beurten, herstel en fallback](/course/open/hai-conversation-design?lang=nl).",
            "guess": "Een gok na twee missers kan het verkeerde boeken. Wat nam het over toen herstel steeds mislukte? Zie [Een gesprek ontwerpen: beurten, herstel en fallback](/course/open/hai-conversation-design?lang=nl).",
            "end": "Na het einde van de chat zit de klant vast. Waar hadden mensen het meeste vertrouwen in nadat het herstel mislukt was? Zie [Een gesprek ontwerpen: beurten, herstel en fallback](/course/open/hai-conversation-design?lang=nl).",
        },
    )
    quick_fallback
    return (quick_fallback,)


@app.cell(hide_code=True)
def quick_check_median():
    quick_median = L.choice(
        "quick-median",
        question="Vijf testers geven een systeem de scores 80; 22,5; 95; 67,5 en 50. Wat is de mediaan?",
        options={
            "mean": "63",
            "right": "67,5",
            "low": "22,5",
            "middle": "95, want dat staat in het midden van de lijst",
        },
        correct="right",
        why={
            "right": "Goed: gesorteerd zijn de scores 22,5; 50; 67,5; 80 en 95, en 67,5 is de middelste. In deze les bereken je zulke scores zelf, uit de antwoorden van testers. Waarom trekt één heel lage score het gemiddelde verder omlaag dan de mediaan?",
            "mean": "63 is het gemiddelde: de som gedeeld door vijf. Wat is de middelste waarde als je de scores sorteert? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "low": "22,5 is de laagste score. Wat is de middelste waarde als je de scores sorteert? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
            "middle": "De lijst zoals gegeven is niet gesorteerd: 95 staat daar toevallig in het midden. Wat is de middelste waarde als je de scores sorteert? Zie [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl).",
        },
    )
    quick_median
    return (quick_median,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De makers van een systeem kennen het systeem te goed. De makers weten welke woorden het systeem begrijpt, waar elke knop zit, en wat het betekent als het systeem niets zegt. Gebruikers weten dat allemaal niet: gebruikers komen met eigen doelen, woorden en situaties. Zo kan een ontwerp dat de makers helder lijkt bijna iedereen anders in de war brengen. In [Een gesprek ontwerpen: beurten, herstel en fallback](/course/open/hai-conversation-design?lang=nl) schreef je de paden van een gesprek uit. Alleen de mensen die met het systeem praten kunnen laten zien of de paden werken. Deze les gaat over ontwerpen samen met gebruikers: vanaf het begin, en ronde na ronde.

    **Een voorbeeld uit het dagelijks leven.** Je legt iemand de weg naar je huis uit: links bij de bakker, dan de derde straat rechts. Je kent de weg zo goed dat je vergeet dat de bakker twee jaar geleden dichtging. Pas als de bezoeker verdwaald belt, zie je wat je uitleg wegliet.
    """)
    return


@app.cell(hide_code=True)
def predict_five():
    guess_five = L.guess(
        "five",
        question="Nielsen en Landauer bekeken 11 studies waarin mensen ontwerpen testten. Gemiddeld vond één testgebruiker 31% van de problemen van een ontwerp. Welk deel van de problemen vinden vijf testgebruikers samen? Antwoord voordat je verder leest.",
        options={
            "half": "Ongeveer 50%",
            "most": "Ongeveer 65%",
            "right": "Ongeveer 85%",
            "all": "Allemaal, want vijf keer 31% is meer dan 100%",
        },
        reveal="**Ongeveer 85%.** Elke nieuwe gebruiker vindt vooral problemen die de anderen al vonden. Nielsen (2000) schrijft dat je met elke extra gebruiker minder leert, omdat je steeds dezelfde dingen ziet. Volgens het model van Nielsen en Landauer (1993) vinden vijf gebruikers 84,4% van de problemen, en Nielsen rondt dat af: als een eerste studie met vijf deelnemers 85% van de problemen vond, wil je de problemen oplossen in een nieuw ontwerp.",
    )
    guess_five
    return (guess_five,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Ontwerpen met gebruikers.** In 1985 beschreven Gould en Lewis drie principes om een bruikbaar systeem te ontwerpen: vroeg en steeds letten op de gebruikers, meten hoe mensen het systeem echt gebruiken, en iteratief ontwerpen, waarbij het systeem steeds opnieuw wordt aangepast en getest, eerst gesimuleerd, dan als prototype en ten slotte echt. De norm ISO 9241-210 beschrijft nu dezelfde aanpak, met zes principes, zoals: gebruikers zijn betrokken bij het hele ontwerp en de hele ontwikkeling, en het proces is iteratief. **Human-centered design** is een systeem ontwerpen rond de mensen die het gaan gebruiken, door de situatie van de gebruikers te bestuderen, de gebruikers vroeg te betrekken en het ontwerp in rondes te testen en te verbeteren.
        """),
        mo.md(r"""
        **Persona's.** Een team kan geen honderden gebruikers tegelijk voor ogen houden, en "de gebruiker" wordt makkelijk iemand zoals het team zelf. Alan Cooper beschreef persona's in een boek uit 1999: persona's zijn geen echte mensen, maar staan het hele ontwerpproces door voor echte mensen, als bedachte archetypes van echte gebruikers. Een **persona** is een verzonnen maar concrete gebruiker, met een naam, een doel en een situatie, gebouwd op onderzoek met echte gebruikers, zodat een ontwerpteam dezelfde mensen voor ogen houdt. Volgens Pruitt en Grudin (2003) ligt de grootste waarde van persona's in een gedeelde basis voor communicatie. Maar Pruitt en Grudin beschrijven ook mislukte persona's: duidelijk door een commissie bedacht, zonder data, of zonder duidelijk verband met de data. Een scenario is een kort verhaal van een persona die het systeem gebruikt voor één doel, stap voor stap.
        """),
        mo.md(r"""
        **Wizard of Oz.** Hoe test je een AI-systeem dat nog niet bestaat? In 1984 beschreef Kelley, van IBM, een methode voor een programma dat getypt Engels zou begrijpen: een experimentele simulatie, het OZ-paradigma, waarin deelnemers de indruk krijgen dat een programma Engels even goed begrijpt als een ander mens. Achter het scherm zat een mens: de onderzoeker onderschepte ongemerkt de berichten tussen deelnemer en programma, en gaf zelf antwoorden en nieuwe invoer waar nodig. Uit wat 15 mensen typten bouwde Kelley het programma voor taalverwerking, tot de onderzoeker uit de communicatie verdwenen was. Een **Wizard of Oz**-test is een test van een systeem dat nog niet bestaat, waarin een verborgen mens het systeem speelt terwijl de testgebruiker denkt dat een computer antwoordt, en de test achteraf aan de testgebruiker wordt uitgelegd. Dahlbäck, Jönsson en Ahrenberg (1993) noemen de verborgen mens de wizard, en vragen om een nagesprek achteraf, waarin je uitlegt wat je deed en waarom dat nodig was.
        """),
        mo.md(r"""
        **Testen met vijf gebruikers.** **Usability testing** is echte gebruikers observeren bij het uitvoeren van taken met een systeem, om te ontdekken waar gebruikers vastlopen, fouten maken of het systeem verkeerd begrijpen. Nielsen en Landauer (1993) telden de gevonden problemen in 11 studies. Eén gebruiker vond er gemiddeld 31% van, en volgens Nielsen (2000) is 31% de typische waarde, gemiddeld over veel projecten. Met een kans van 31% per probleem per gebruiker vinden n gebruikers samen het deel 1 min 0,69 tot de macht n: vijf gebruikers vinden ongeveer 85%. Na de vijfde gebruiker verspil je volgens Nielsen je tijd: je ziet steeds dezelfde dingen, en leert weinig nieuws. Om alle problemen te vinden heb je minstens 15 gebruikers nodig. Nielsen raadt aan om het budget te besteden aan 3 studies met elk 5 gebruikers. Los op wat de eerste vijf vonden, en test het nieuwe ontwerp met vijf anderen. Vijf is een regel voor één groep gebruikers: bij een website met een paar heel verschillende groepen gebruikers test je meer gebruikers.
        """),
        mo.md(r"""
        **Een score voor bruikbaarheid.** Na een test vragen veel teams elke gebruiker om een korte vragenlijst in te vullen. Brooke bouwde er een bij Digital Equipment in het Verenigd Koninkrijk, en stelde de vragenlijst in 1986 vrij beschikbaar voor collega's. Uit een verzameling van 50 mogelijke stellingen hield het team er 10 over: de helft positief, zoals "Ik vond het systeem makkelijk te gebruiken.", en de helft negatief, zoals "Ik vond het systeem onnodig ingewikkeld." Brooke wisselde positieve en negatieve stellingen af, om antwoorden uit gewoonte te vermijden. De **System Usability Scale** is een vragenlijst van tien stellingen over hoe makkelijk een systeem te gebruiken is, elk beantwoord van 1, helemaal oneens, tot 5, helemaal eens, en samen goed voor één score van 0 tot 100. De oneven stellingen zijn positief: daar telt het antwoord min 1. De even stellingen zijn negatief: daar telt 5 min het antwoord. De som keer 2,5 geeft de score. Maar een SUS-score is geen percentage, ook al ligt de score tussen 0 en 100. Sauro (2013) vond in de scores van 500 producten een gemiddelde van 68, en zag dat 11% van de onderzoekers de SUS verkeerd uitrekende: de onderzoekers vergaten de even stellingen om te draaien. Bangor, Kortum en Miller (2009) vonden een gemiddelde van 69,5 in 3463 vragenlijsten.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        De vier stappen gaan rond: na elke test leert het team iets nieuws over de gebruikers, en in de volgende ronde wordt het ontwerp beter.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **human-centered design** | HJOE-mən-SEN-tərd-die-ZAIN | een systeem ontwerpen rond de mensen die het gaan gebruiken, door de situatie van de gebruikers te bestuderen, de gebruikers vroeg te betrekken en het ontwerp in rondes te testen en te verbeteren | — |
        | **persona** | pər-SOO-na | een verzonnen maar concrete gebruiker, met een naam, een doel en een situatie, gebouwd op onderzoek met echte gebruikers, zodat een ontwerpteam dezelfde mensen voor ogen houdt | — |
        | **Wizard of Oz** | WIZ-ərd-əv-OZ | een test van een systeem dat nog niet bestaat, waarin een verborgen mens het systeem speelt terwijl de testgebruiker denkt dat een computer antwoordt, en de test achteraf aan de testgebruiker wordt uitgelegd | — |
        | **usability testing** | joe-zə-BIL-ə-tie-TES-ting | echte gebruikers observeren bij het uitvoeren van taken met een systeem, om te ontdekken waar gebruikers vastlopen, fouten maken of het systeem verkeerd begrijpen | `testers_needed(rate, goal)` |
        | **System Usability Scale** | SIS-təm-joe-zə-BIL-ə-tie-SKEEL | een vragenlijst van tien stellingen over hoe makkelijk een systeem te gebruiken is, elk beantwoord van 1, helemaal oneens, tot 5, helemaal eens, en samen goed voor één score van 0 tot 100 | `sus(answers)` |
        """),
        L.watch_out("De bibliotheekchatbot met de zes testers en de antwoorden, de regel voor een overgeslagen stelling, het uitgewerkte voorbeeld en het team van Oefening 3 zijn verzonnen door de course. De studies en de getallen daaruit zijn echt, zoals de 31% per gebruiker over 11 studies, en het gemiddelde van 68 over 500 producten."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een systeem samen met de gebruikers te ontwerpen:

    1. Zoek uit wie het systeem gaat gebruiken, en in welke situatie: praat met gebruikers, en vat de gebruikers samen in een paar persona's, elk met een doel.
    2. Schrijf scenario's: korte verhalen van een persona die met het systeem een doel bereikt.
    3. Test vroeg met een prototype; laat bij een AI-systeem dat nog niet bestaat een verborgen mens het systeem spelen, en vertel het de testers achteraf.
    4. Laat ongeveer vijf gebruikers echte taken doen, kijk waar gebruikers vastlopen, en laat elke gebruiker de SUS invullen.
    5. Los op wat je zag, en test het nieuwe ontwerp met vijf andere gebruikers: ronde na ronde.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Hoeveel vinden de eerste vijf gebruikers? Volgens het model van Nielsen en Landauer vinden `n` gebruikers het deel `1 - (1 - rate) ** n` van de problemen, met `rate` het deel dat één gebruiker vindt. De `while`-loop rekent het uit voor 1 tot 5 gebruikers, met `rate = 0.31`, en `round(share, 3)` rondt het deel af op drie decimalen. Voer de cel uit.
    """)
    return


@app.cell
def example_curve():
    rate = 0.31
    n = 1
    while n <= 5:
        share = 1 - (1 - rate) ** n
        print(n, round(share, 3))
        n = n + 1
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste gebruiker vindt 31% van de problemen, de tweede nog ongeveer 21% extra, en de vijfde ongeveer 7%: elke nieuwe gebruiker vindt vooral problemen die de anderen al vonden. Vijf gebruikers vinden 84,4%, en Nielsen rondt dat af op 85%. In Oefening 1 bereken je de SUS-score van één tester. In Oefening 2 draai je deze loop om: hoeveel gebruikers kost een doel?
    """)
    return


@app.cell(hide_code=True)
def text_exercise_sus():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De SUS-score van één tester

        Na een test beantwoordt elke tester de tien stellingen van de SUS, van 1, helemaal oneens, tot 5, helemaal eens. `sus(answers)` geeft de score van één tester, en `answers` bevat de tien antwoorden, in de volgorde van de stellingen. `for i in range(10):` gaat de antwoorden langs, en `answer` is het antwoord op stelling `i + 1`: Python telt vanaf 0, en `i in [0, 2, 4, 6, 8]` kiest de oneven stellingen 1, 3, 5, 7 en 9. De verzonnen app slaat een overgeslagen stelling op als 0, en de code maakt er 3 van, het midden van de schaal. Een oneven stelling telt `answer - 1` op bij `total`, en `return total * 2.5` geeft de score van 0 tot 100. Vervang de `...` door wat een even stelling optelt.

        De check roept `sus([4, 2, 4, 1, 5, 2, 4, 2, 4, 1])` aan, en dat moet `82.5` geven. Daarna `sus([5, 1, 5, 1, 5, 1, 5, 1, 5, 1])`, dat `100.0` moet geven, en `sus([2, 4, 3, 4, 2, 5, 3, 3, 2, 4])`, dat `30.0` moet geven. Daarna meer gevallen, met de zes verzonnen testers van de afbeelding erbij.
        """),
        L.task("Tel op wat een even stelling bijdraagt: 4 bij een 1, aflopend tot 0 bij een 5."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sus():
    box_sus = L.code_box("sus", lines=12)
    box_sus
    return (box_sus,)


@app.cell(hide_code=True)
def check_sus(box_sus):
    result_sus = L.check("sus", box_sus.value)
    result_sus
    return (result_sus,)


@app.cell(hide_code=True)
def hints_sus():
    L.hints(
        "sus",
        [
            "`answer` is het antwoord op deze stelling, nadat een overgeslagen stelling 3 werd. Een even stelling is negatief: een 1, helemaal oneens, is goed nieuws en telt 4 op, en een 5 telt 0 op. `total = total + ...` telt wat na de `+` staat op bij `total`.",
            "Controleer met de hand met `sus([1, 5, 1, 5, 1, 5, 1, 5, 1, 5])`: elke oneven stelling krijgt een 1 en telt 0 op, en elke even stelling krijgt een 5 en telt ook 0 op. De check verwacht dus `0.0`.",
            "`            total = total + ___`",
        ],
        why="`5 - answer` geeft 4 bij een 1 en 0 bij een 5: een even stelling zegt iets slechts over het systeem, en oneens zijn telt in het voordeel van het systeem. `5 - answers[i]` mist de 3 van een overgeslagen stelling, en de score van tester e stijgt dan van 70 naar 77,5.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_testers_needed():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Hoeveel testgebruikers?

        `testers_needed(rate, goal)` geeft hoeveel testgebruikers minstens het deel `goal` van de problemen van een ontwerp vinden, als één gebruiker het deel `rate` vindt. `n` telt de gebruikers, en `share` is het deel dat `n` gebruikers vinden, met de formule van het uitgewerkte voorbeeld. De `while`-loop voegt steeds één gebruiker toe en rekent `share` opnieuw uit, zolang de test waar is. Vervang de `...` door de test.

        De check roept `testers_needed(0.31, 0.6)` aan, en dat moet `3` geven. Daarna `testers_needed(0.12, 0.5)`, dat `6` moet geven, en `testers_needed(0.58, 0.95)`, dat `4` moet geven. Daarna meer gevallen, met de zes doelen van de afbeelding erbij.
        """),
        L.task("Voeg gebruikers toe zolang de gebruikers minder vinden dan het doel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_testers_needed():
    box_testers_needed = L.code_box("testers_needed", lines=8)
    box_testers_needed
    return (box_testers_needed,)


@app.cell(hide_code=True)
def check_testers_needed(box_testers_needed):
    result_testers_needed = L.check("testers_needed", box_testers_needed.value)
    result_testers_needed
    return (result_testers_needed,)


@app.cell(hide_code=True)
def hints_testers_needed():
    L.hints(
        "testers_needed",
        [
            "`share` is het deel van de problemen dat de gebruikers tot nu toe vinden, en `goal` het deel dat je wilt. `<` vraagt of de linkerkant kleiner is dan de rechterkant.",
            "Controleer met de hand met `testers_needed(0.5, 0.75)`: één gebruiker vindt `0.5`, en twee gebruikers vinden `1 - (1 - 0.5) ** 2`, dat is `0.75`, precies het doel. De check verwacht dus `2`.",
            "`    while ___:`",
        ],
        why="`share < goal` houdt de loop gaande tot de gebruikers minstens het doel vinden. Met `share <= goal` voegt de loop één gebruiker te veel toe als een aantal gebruikers precies het doel vindt, zoals bij `testers_needed(0.5, 0.75)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een spraakassistent die nog niet bestaat

    Gebruik wat je las over de Wizard of Oz.
    """)
    return


@app.cell(hide_code=True)
def choice_which_oz():
    choice_which = L.choice(
        "which",
        question="Een verzonnen team wil een spraakassistent bouwen voor een bibliotheek, voor vragen over openingstijden en leningen. De spraakherkenning kost nog een jaar werk. Wat kan het team nu doen om te leren hoe mensen tegen de assistent gaan praten?",
        options={
            "survey": "Een vragenlijst over spraakassistenten versturen",
            "right": "Een verborgen mens de assistent laten spelen, en het de testers achteraf vertellen",
            "guess": "Het team laten raden wat mensen zullen zeggen",
            "wait": "Wachten tot de assistent werkt, want een test zonder het echte systeem zegt niets over hoe mensen het gaan gebruiken",
        },
        correct="right",
        why={
            "right": "Goed: dit is een Wizard of Oz-test, zoals Kelley er in 1984 een deed voor een programma dat getypt Engels zou begrijpen. Het team hoort hoe mensen echt tegen de assistent praten, voordat de spraakherkenning bestaat. Waarom moeten de testers achteraf horen dat er een mens antwoordde?",
            "survey": "Een vragenlijst vertelt wat mensen van spraakassistenten vinden, niet wat mensen zeggen tijdens het gebruik. Hoe kan het team nu echte vragen horen?",
            "guess": "Het team kent de eigen plannen te goed, en mist met raden wat gebruikers echt zeggen. Wie moet er met de assistent praten?",
            "wait": "Kelley bouwde een programma voor taalverwerking uit wat mensen typten tegen een verborgen mens, voordat het programma het alleen kon. Wat kan het team nu al leren?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Een gesprek ontwerpen: beurten, herstel en fallback](/course/open/hai-conversation-design?lang=nl) schreef je de paden van een gesprek uit, en in [Data beschrijven: gemiddelde, mediaan en spreiding](/course/open/stats-describe?lang=nl) vatte je een kolom getallen samen. Hier testte je een ontwerp met mensen, en vatte je samen wat de mensen zeiden. Met je `sus` kregen de zes verzonnen testers een gemiddelde score van 64,2 en een mediaan van 68,75, en 3 testers scoorden hoger dan het gemiddelde van 68. Met je `testers_needed` kost 80% van de problemen 5 gebruikers, en 99% kost er 13. In *AI als hulpmiddel: toegankelijkheid* ontwerp je voor gebruikers die anders zien, horen of bewegen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_sus, result_testers_needed):
    L.wrap_up(result_sus, result_testers_needed, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
