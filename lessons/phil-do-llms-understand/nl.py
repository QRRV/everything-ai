# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-do-llms-understand. Route: course/route/lessen/mens.yaml. Checks, de octopus en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-do-llms-understand", "nl")
    C = L.checks   # de octopus van de course, de afgeluisterde gesprekjes en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Eén vraag over [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl), en één over [Een language model voorspelt het volgende token](/course/open/lm-what-is-a-language-model?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_grounding():
    quick_grounding = L.choice(
        "quick-grounding",
        question="In het woordenboek van de course met 15 woorden was elk woord omschreven met andere woorden. Waardoor kon je alle 15 woorden uit de omschrijvingen leren?",
        options={
            "nothing": "Door niets anders: de omschrijvingen volgen was genoeg",
            "right": "Door vijf geziene woorden, één in elk rondje van omschrijvingen",
            "all": "Door alle 15 woorden te zien",
            "longer": "Door langere omschrijvingen, met meer woorden in elke omschrijving, zodat elke tocht door het woordenboek eindigt bij een woord dat zichzelf uitlegt",
        },
        correct="right",
        why={
            "right": "Goed: vijf geziene woorden, één in elk van de vijf rondjes, waren genoeg voor alle 15. Een language model dat alleen van tekst leert heeft helemaal geen geziene woorden: elk token zit alleen vast aan andere tokens.",
            "nothing": "Elke tocht langs de omschrijvingen ging rond, van het ene woord naar het volgende. Wat moest er van buiten het woordenboek komen? Zie [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl).",
            "all": "Veel minder geziene woorden waren genoeg, zodra de omschrijvingen de rest deden. Hoeveel, en waar in het woordenboek? Zie [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl).",
            "longer": "Langere omschrijvingen blijven woorden die met woorden omschreven zijn, en de tochten gaan nog steeds rond. Wat doorbrak de rondjes? Zie [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl).",
        },
    )
    quick_grounding
    return (quick_grounding,)


@app.cell(hide_code=True)
def quick_check_lm():
    quick_lm = L.choice(
        "quick-lm",
        question="Wat geeft een language model terug voor de tekst tot nu toe?",
        options={
            "one": "Alleen het ene token dat volgt",
            "meaning": "Wat de tekst betekent, als een lijst feiten over de wereld",
            "right": "Een kans voor elk mogelijk volgend token, en samen tellen de kansen op tot 1",
            "copy": "De rest van de tekst, woord voor woord gekopieerd uit de trainingsdata, want een language model bewaart elke tekst uit de training en zoekt de tekst daarin op",
        },
        correct="right",
        why={
            "right": "Goed: P(volgend token | tekst tot nu toe), geleerd uit alleen tekst. In de woorden van Bender en Koller is dat vorm: niets in de trainingsdata koppelt de tokens aan waar de tokens over gaan.",
            "one": "Een language model geeft meer dan één token: een getal voor elk mogelijk volgend token. Hoeveel zijn al deze getallen samen? Zie [Een language model voorspelt het volgende token](/course/open/lm-what-is-a-language-model?lang=nl).",
            "meaning": "Het model van de course telde welk teken na de laatste drie tekens kwam; er kwamen geen feiten aan te pas. Wat gaf het model terug? Zie [Een language model voorspelt het volgende token](/course/open/lm-what-is-a-language-model?lang=nl).",
            "copy": "Het model van de course gaf een kans voor elk volgend teken, ook na teksten die het model nooit zag. Wat geeft een language model terug? Zie [Een language model voorspelt het volgende token](/course/open/lm-what-is-a-language-model?lang=nl).",
        },
    )
    quick_lm
    return (quick_lm,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Language models schrijven vloeiende tekst: een language model beantwoordt vragen, vat teksten samen en voert gesprekken. Begrijpt een model dan ook wat het schrijft? In 2020 en 2021 betoogden Emily Bender, taalkundige aan de University of Washington, en collega's van niet, met twee beelden die bleven hangen: een octopus en een stochastische papegaai. Anderen wijzen op wat modellen kunnen. In deze les bouw je een kleine octopus. De octopus beantwoordt nieuwe berichten met antwoorden die de octopus ooit afluisterde, en je zoekt uit waar dat werkt en waar het misgaat.

    **Een voorbeeld uit het dagelijks leven.** Je kunt de antwoorden van het examen van vorig jaar uit je hoofd leren. Gebruiken de vragen van dit jaar dezelfde woorden, dan scoor je. Vraagt een vraag met dezelfde woorden iets nieuws, dan klinkt je antwoord nog steeds goed, en is het fout.
    """)
    return


@app.cell(hide_code=True)
def predict_bear():
    guess_bear = L.guess(
        "bear",
        question="O heeft zes gesprekjes tussen A en B afgeluisterd. In één schreef A `i built a new hut` en antwoordde B `Cool idea, great job!`. O beantwoordt een nieuw bericht met het antwoord van B op het afgeluisterde bericht dat de meeste woorden met het nieuwe bericht deelt. A schrijft `help a bear is coming what do i do`. Wat antwoordt O?",
        options={
            "silent": "Niets, want O heeft het woord `bear` nooit afgeluisterd",
            "help": "Advies over de beer, want O voorspelt wat B zou zeggen",
            "right": "`Cool idea, great job!`: het bericht over de hut deelt twee woorden, `a` en `i`",
            "fish": "`Here too, a good day to fish.`, het antwoord van B over de kalme zee, want dat bericht deelt `is` en komt in wat O afluisterde eerder dan het bericht over de hut",
        },
        reveal="**`Cool idea, great job!`** Het bericht over de beer deelt twee woorden met `i built a new hut`: `a` en `i`. Elk ander afgeluisterd bericht deelt één woord of geen enkel woord. O juicht bij een beer, omdat de kleine woorden overeenkomen; waar de woorden over gaan speelt geen rol.",
    )
    guess_bear
    return (guess_bear,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Vorm en betekenis.** In 2020 trokken Emily Bender en Alexander Koller een grens tussen twee dingen. Vorm is volgens Bender en Koller elke waarneembare verschijning van taal: tekens op een bladzijde, klanken, de bytes van een tekst. Betekenis is de relatie tussen de vorm en iets buiten de taal. Een language model leert van alleen vorm, en volgens Bender en Koller heeft een systeem dat alleen op vorm getraind is bij voorbaat geen manier om betekenis te leren.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De octopustest.** Bender en Koller maakten het punt met een verhaal. A en B spreken allebei vloeiend Engels, zijn gestrand op twee onbewoonde eilanden, en praten met elkaar via een kabel onder water. O is een superintelligente octopus in de diepzee. O kan de eilanden niet bezoeken of zien. O tapt de kabel af, luistert lang mee en leert heel goed te voorspellen hoe B zal reageren. Dan knipt O de kabel door en geeft O antwoord aan A alsof O B is. Bij praatjes werkt dat: volgens Bender en Koller is het genoeg dat de tekst op zichzelf samenhangt. Dan bouwt A een katapult van touw en kokosnoten en vraagt om advies. O weet niet waar woorden als touw en kokosnoot naar verwijzen, en antwoordt "Cool idea, great job!" A is tevreden. Volgens Bender en Koller komt dat alleen doordat A al het werk doet om betekenis aan het antwoord van O te geven. Ten slotte komt er een boze beer op A af, en A vraagt om hulp: op dat moment zou O volgens Bender en Koller zakken voor de Turingtest. De conclusie van Bender en Koller: met alleen vorm als trainingsdata leerde O geen betekenis.

        **Stochastische papegaaien.** In maart 2021 publiceerden Bender, Timnit Gebru en twee medeauteurs een paper over de gevaren van stochastische papegaaien, met de vraag of language models te groot kunnen worden. Een language model is volgens het paper een systeem dat lukraak reeksen taalvormen aan elkaar naait, uit de enorme trainingsdata, op grond van kansen over hoe de vormen samengaan, maar zonder enige verwijzing naar betekenis: een stochastische papegaai. Tekst van een language model is volgens het paper niet verankerd in een bedoeling om iets te zeggen, in een model van de wereld of in een model van wat de lezer denkt. Het paper waarschuwde ook voor de kosten en risico's van steeds grotere modellen: energie en geld, trainingsdata die te groot zijn om te documenteren, en de vooroordelen in deze data.

        **Wat modellen kunnen.** Anderen wijzen op wat modellen kunnen. In 2023 beschreven Melanie Mitchell en David Krakauer de tweedeling: het ene kamp vindt dat deze netwerken taal echt begrijpen en in het algemeen kunnen redeneren; het andere kamp vindt dat modellen niets kunnen begrijpen, omdat modellen geen ervaring en geen mentale modellen van de wereld hebben. Een enquête uit 2022 vroeg onderzoekers in **natural language processing**, het vakgebied dat programma's voor menselijke taal bouwt, of een model dat alleen op tekst getraind is natuurlijke taal in een niet-triviale zin zou kunnen begrijpen. Van de 480 onderzoekers die antwoordden was 51% het eens en 49% het oneens. Mitchell en Krakauer opperen dat modellen misschien op een andere manier begrijpen dan mensen, en dat de uitdaging voor de toekomst is om nieuwe wetenschappelijke methoden te ontwikkelen. Zulke methoden moeten laten zien hoe begrijpen in detail werkt.

        **Wat de woorden betekenen.** Veel van het debat draait om wat het woord "begrijpen" betekent: weten waar woorden over gaan, of er het goede mee doen. Hetzelfde geldt voor andere woorden voor de geest, zoals uitleggen en vrij kiezen. Legt een model uit als het een reden geeft? Kiest een programma dat een van een paar antwoorden pakt? Je octopus pakt een antwoord. Is dat kiezen? Dat is een vraag van dezelfde soort.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **stochastische papegaai** | sto-GAS-tie-se pa-pe-GAAI | een kritische benaming voor een language model, uit een paper van Bender, Gebru en anderen (2021); een systeem dat woorden aan elkaar rijgt op basis van kansen, zonder enig begrip van wat de woorden betekenen | — |
        | **octopustest** | OK-to-pus-test | het gedachte-experiment van Bender en Koller uit 2020: een octopus luistert alleen de berichten tussen twee mensen af, leert te antwoorden als een van beiden, en faalt zodra de berichten gaan over iets in de wereld waar de octopus mee moet omgaan | `reply(message, log)` |
        """),
        L.watch_out("De octopus van de course is veel eenvoudiger dan de octopus van Bender en Koller: de octopus van de course telt alleen gedeelde woorden, zodat de fouten makkelijk te zien zijn. De test van Bender en Koller gaat over de beste octopus die je kunt bedenken, een octopus die B bijna perfect voorspelt. Zelfs zo'n octopus leert volgens Bender en Koller geen betekenis uit alleen vorm."),
        L.watch_out("Stochastische papegaai is een standpunt in een debat, geen neutrale beschrijving. Anderen vinden dat modellen intern een structuur leren, en dat deze structuur neerkomt op enig begrip. Vragen die je kunt testen, zoals wat een model doet met een probleem dat het model nooit zag, komen later in de course terug."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Antwoord zoals de octopus:

    1. Bewaar elk afgeluisterd bericht met het antwoord dat erop volgde.
    2. Tel bij een nieuw bericht voor elk afgeluisterd bericht hoeveel woorden van het nieuwe bericht erin voorkomen.
    3. Antwoord met het antwoord op het afgeluisterde bericht met de meeste gedeelde woorden; zonder enig gedeeld woord zeg je niets.
    4. Vraag je dan af waar het antwoord over gaat: het past bij de woorden, maar O zag nooit het touw, de kokosnoten of de beer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.LOG` bevat de zes gesprekjes die O afluisterde. Elk gesprekje is een dictionary met `"heard"`, het bericht van A als lijst woorden, en `"reply"`, het antwoord van B. A en B schrijven Engels, net als in het verhaal van Bender en Koller. `C.overlap(message, heard)` telt de woorden van `message` die in `heard` voorkomen, en `C.reply(message, log)` antwoordt. De cel print voor het bericht `what did you eat` van A elk afgeluisterd bericht met het aantal gedeelde woorden, en daarna het antwoord van O. Voer de cel uit.
    """)
    return


@app.cell
def example_octopus():
    message = ["what", "did", "you", "eat"]
    for entry in C.LOG:
        print(entry["heard"], C.overlap(message, entry["heard"]))
    print(C.reply(message, C.LOG))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het tweede afgeluisterde bericht deelt 4 woorden, meer dan elk ander bericht, dus antwoordt O `Fish and two coconuts.`, precies zoals B deed. In oefening 1 schrijf je `overlap`; in oefening 2 `reply`: de hele truc van de octopus.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_overlap():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Tel de gedeelde woorden

        `overlap(message, heard)` telt hoeveel woorden van `message` in `heard` voorkomen; allebei zijn het lijsten woorden. `shared` begint bij 0. De `for` gaat langs elk `word` van `message`, en `shared = shared + 1` telt er één bij. `return shared` geeft het aantal. Vervang de `...` door de voorwaarde om te tellen: het woord komt voor in `heard`.

        De check roept `overlap(["what", "did", "you", "eat"], ["what", "did", "you", "eat", "today"])` aan, wat `4` moet geven, en `overlap(["help", "a", "bear", "is", "coming"], ["the", "sea", "is", "calm", "today"])`, wat `1` moet geven. Daarna andere lijsten, met lege lijsten en woorden die twee keer voorkomen. De afbeelding toont voor het bericht van A over de beer hoeveel woorden je `overlap` in elk afgeluisterd bericht vindt.
        """),
        L.task("Tel de woorden van `message` die in `heard` voorkomen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overlap():
    box_overlap = L.code_box("overlap", lines=7)
    box_overlap
    return (box_overlap,)


@app.cell(hide_code=True)
def check_overlap(box_overlap):
    result_overlap = L.check("overlap", box_overlap.value)
    result_overlap
    return (result_overlap,)


@app.cell(hide_code=True)
def hints_overlap():
    L.hints(
        "overlap",
        [
            "`word` is één woord van `message`, en `heard` is de lijst woorden van een afgeluisterd bericht. Welke test met `in` na `if` vraagt of een waarde een van de items van een lijst is?",
            "Werk het tweede geval met de hand uit: welke van de woorden `help`, `a`, `bear`, `is` en `coming` komen voor in het afgeluisterde bericht `the sea is calm today`?",
            "`        if ___:`",
        ],
        why="`word in heard` is `True` als het woord een van de afgeluisterde woorden is. Bij het bericht over de beer krijgt het bericht over de hut 2: `a` en `i`. Kleine woorden tellen even zwaar als `bear`, want O weet niet welke woorden ertoe doen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_reply():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Antwoord als B

        `reply(message, log)` is de octopus. `log` is een lijst afgeluisterde gesprekjes, elk een dictionary met `entry["heard"]` en `entry["reply"]`. `best` begint als `""`, niets te zeggen, en `most` bij 0. De `for` gaat langs elk `entry`, en `shared` is wat de `overlap` van de course voor dat gesprekje telt. De `if` laat dit gesprekje het overnemen: `most = shared` en `best = entry["reply"]`. `return best` geeft het antwoord van O. Vervang de `...` door de voorwaarde om het over te nemen: dit gesprekje deelt meer woorden dan het beste tot nu toe.

        De check roept `reply(["good", "day"], LOG)` aan, wat `"Fine, the sun is warm here."` moet geven, en `reply(["i", "built", "a", "catapult", "from", "rope", "and", "coconuts", "how", "do", "i", "aim", "it"], LOG)`, wat `"Cool idea, great job!"` moet geven. `LOG` is de lijst met de zes gesprekjes van de course, `C.LOG` in het uitgewerkte voorbeeld. Daarna andere berichten en andere gesprekken. De afbeelding toont de vijf berichten van A nadat O de kabel doorknipte, met de antwoorden van je octopus.
        """),
        L.task("Antwoord met het antwoord van B op het eerste afgeluisterde bericht dat de meeste woorden deelt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_reply():
    box_reply = L.code_box("reply", lines=10)
    box_reply
    return (box_reply,)


@app.cell(hide_code=True)
def check_reply(box_reply):
    result_reply = L.check("reply", box_reply.value)
    result_reply
    return (result_reply,)


@app.cell(hide_code=True)
def hints_reply():
    L.hints(
        "reply",
        [
            "`shared` is het aantal woorden dat dit gesprekje met `message` deelt, en `most` is het grootste aantal tot nu toe. Welke vergelijking na `if` zegt dat dit gesprekje het beste tot nu toe verslaat?",
            "Werk het eerste geval met de hand uit: `good day` deelt 1 woord met het eerste gesprekje, `good morning how are you`, en 1 met het laatste, `good night`. O moet het eerste houden. Moet een gelijkspel het overnemen?",
            "`        if ___:`",
        ],
        why="`shared > most` laat een gesprekje het alleen overnemen als het meer woorden deelt dan elk eerder gesprekje, dus houdt een gelijkspel het eerste. Op de katapult antwoordt O `Cool idea, great job!`, want het bericht over de hut deelt 4 woorden: `i`, `built`, `a` en nog een keer `i`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_debate():
    mo.md(r"""
    ### Oefening 3. Wie heeft gelijk?

    Je octopus faalt bij de beer, zoals Bender en Koller van O voorspelden. De O van Bender en Koller is veel slimmer dan de jouwe, en leert volgens Bender en Koller toch geen betekenis. Anderen zijn het daar niet mee eens.
    """)
    return


@app.cell(hide_code=True)
def choice_debate_cell():
    choice_debate = L.choice(
        "debate",
        question="In een enquête uit 2022 onder onderzoekers in natural language processing was 51% het ermee eens dat een model dat alleen op tekst getraind is natuurlijke taal in een niet-triviale zin zou kunnen begrijpen, en 49% niet. Wat laat dat zien?",
        options={
            "most": "Dat onderzoekers het erover eens zijn dat language models begrijpen",
            "settled": "Dat de vraag beslist is, want 480 onderzoekers antwoordden",
            "right": "Dat het vakgebied ongeveer in tweeën gedeeld is: de vraag is nog open",
            "vote": "Dat modellen begrijpen, want meer dan de helft van de onderzoekers zei dat, en een meerderheid van experts beslist wat een woord als begrijpen betekent",
        },
        correct="right",
        why={
            "right": "Goed: ongeveer de helft (51%) was het eens en de andere helft (49%) oneens, schrijven Mitchell en Krakauer. Het debat draait om wat begrijpen betekent, en om nieuwe manieren om in modellen te kijken.",
            "most": "51% was het eens en 49% oneens: bijna evenveel tegen als voor. Is dat eensgezind?",
            "settled": "Veel antwoorden beslissen een vraag niet als de antwoorden bijna gelijk verdeeld zijn. Wat zeggen 51% en 49%?",
            "vote": "Een enquête laat zien wat onderzoekers denken, niet wat waar is, en hier zijn de onderzoekers bijna gelijk verdeeld. Wat zegt de verdeling over de vraag?",
        },
    )
    choice_debate
    return (choice_debate,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Hoe krijgen symbolen betekenis? Symbol grounding](/course/open/phil-symbol-grounding?lang=nl) gingen woorden die alleen met andere woorden omschreven waren in rondjes, tot een paar woorden vastzaten aan wat gezien was. Een language model leert, zoals in [Een language model voorspelt het volgende token](/course/open/lm-what-is-a-language-model?lang=nl), uit alleen tekst welk token volgt. De octopus van Bender en Koller leert ook uit alleen vorm, en je `reply` liet zien waar dat misgaat: op het moment dat de woorden moeten aansluiten op touw, kokosnoten of een beer. In *Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme* wordt de vraag breder: van begrijpen naar de geest zelf.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_debate, result_overlap, result_reply):
    L.wrap_up(result_overlap, result_reply, choice_debate)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
