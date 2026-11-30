# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les cog-prospect-theory. Route: course/route/lessen/mens.yaml. Checks, de functies van de course en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-prospect-theory", "nl")
    C = L.checks   # de value en present van de course, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) en [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_expectation():
    quick_expectation = L.choice(
        "quick-expectation",
        question="Een weddenschap levert 100 op met kans 0,5 en kost 100 met kans 0,5. Wat is de verwachtingswaarde?",
        options={
            "fifty": "50",
            "right": "0: winnen en kwijtraken heffen elkaar op",
            "hundred": "100",
            "rounds": "Dat hangt af van hoe vaak je de weddenschap speelt, want een verwachtingswaarde bestaat alleen bij veel rondes",
        },
        correct="right",
        why={
            "right": "Goed: 0,5 × 100 + 0,5 × (−100) = 0. In deze les zie je dat de meeste mensen deze weddenschap toch weigeren.",
            "fifty": "50 is de helft van alleen de winst. Wat voegt het kwijtraken toe, met de kans 0,5? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "hundred": "100 is wat de weddenschap oplevert als het goed gaat. Wat doet de verwachtingswaarde met de uitkomst als het slecht gaat? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "rounds": "De verwachtingswaarde hoort bij één weddenschap: elke uitkomst maal de kans erop, opgeteld. Wat geeft dat hier? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
        },
    )
    quick_expectation
    return (quick_expectation,)


@app.cell(hide_code=True)
def quick_check_power():
    quick_power = L.choice(
        "quick-power",
        question="Wat geeft `100 ** 0.5` in Python?",
        options={
            "fifty": "`50.0`",
            "hundred": "`100.0`",
            "right": "`10.0`, de wortel van 100",
            "error": "Een foutmelding, want Python rekent alleen machten uit met een geheel getal als exponent",
        },
        correct="right",
        why={
            "right": "Goed: een macht 0,5 is de wortel. In deze les laat een macht 0,88 elk extra stukje winst iets minder zwaar tellen.",
            "fifty": "Dat is 100 maal 0,5. Wat doet `**` met de exponent? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "hundred": "Een macht 1 laat 100 zoals het is, en 0,5 is kleiner dan 1. Welk getal maal zichzelf geeft 100? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "error": "Een exponent mag elk getal zijn, ook 0,5. Welk getal maal zichzelf geeft 100? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
        },
    )
    quick_power
    return (quick_power,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel keuzes wegen een kans op meer af tegen een kans op minder: een verzekering, een baan, een investering, een behandeling met bijwerkingen. De verwachtingswaarde zegt hoe een volledig rationele kiezer de opties zou wegen, en mensen kiezen vaak anders, op een manier die te meten en te voorspellen is. Zo'n beschrijving is nodig voor een systeem dat menselijke keuzes voorspelt of daarover adviseert. Language models zijn getraind op tekst van mensen en laten een deel van dezelfde patronen zien. In deze les leer je prospect theory kennen, de extra zwaarte van kwijtraken en de sterke korting op latere beloningen. Met Python schrijf je de value function van prospect theory, en hyperbolic discounting, waardoor keuzes omslaan.

    **Een voorbeeld uit het dagelijks leven.** Een briefje van 20 euro op straat kwijtraken voelt erger dan er een vinden fijn voelt, al is het bedrag hetzelfde.
    """)
    return


@app.cell(hide_code=True)
def predict_bet():
    guess_bet = L.guess(
        "bet",
        question="Een munt wordt opgegooid. Munt: je raakt 100 kwijt. Kop: je wint een bedrag dat vooraf vastligt. Hoeveel moet kop opleveren voordat de meeste mensen deze weddenschap aannemen? Antwoord voordat je erover nadenkt.",
        options={
            "little": "Iets meer dan 100",
            "right": "Ongeveer 200",
            "thousand": "Ongeveer 1.000",
            "any": "Alles boven 100, want dan heeft de weddenschap een positieve verwachtingswaarde, en zulke weddenschappen nemen mensen aan",
        },
        reveal="**Ongeveer 200.** Amos Tversky en Daniel Kahneman vonden dat bij gelijke kansen op winnen en kwijtraken een weddenschap pas aanvaardbaar is als de winst minstens twee keer zo groot is als wat je kwijt kunt raken. Boven 100 is de verwachtingswaarde positief, en toch zeggen de meeste mensen nee.",
    )
    guess_bet
    return (guess_bet,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Erop vooruit en erop achteruit.** In 1979 beschreven de psychologen Daniel Kahneman en Amos Tversky hoe mensen kiezen tussen riskante opties, of prospects. Het uitgangspunt van de twee: waarde zit in veranderingen in welvaart of welzijn, niet in wat iemand uiteindelijk heeft. Mensen beoordelen een uitkomst als erop vooruitgaan of erop achteruitgaan ten opzichte van een referentiepunt, meestal wat iemand nu heeft. Twee vragen uit de publicatie laten dat zien. In probleem 11 kozen 70 mensen met 1.000 cadeau tussen 50% kans op nog eens 1.000 en zeker 500: 84% nam de zekere 500. In probleem 12 kozen 68 mensen met 2.000 cadeau tussen 50% kans om 1.000 kwijt te raken en zeker 500 kwijtraken: 69% koos de gok. Beide vragen eindigen in dezelfde bedragen, zeker 1.500 of 1.000 en 2.000 met gelijke kansen, en toch kiezen de meeste mensen precies andersom.

        **Kwijtraken weegt zwaarder.** Kahneman en Tversky schreven dat bij veranderingen in welzijn kwijtraken groter lijkt dan winnen, en dat de meeste mensen een weddenschap met gelijke kans op x winnen en x kwijtraken duidelijk onaantrekkelijk vinden. In 1992 maten Tversky en Kahneman het bij 25 gevorderde studenten: de mediaan van de exponent van de value function was 0,88, bij winnen en bij kwijtraken, en de mediaan van λ was 2,25, een duidelijke loss aversion. Een winst x is dan `x ** 0.88` waard, en kwijtraken telt 2,25 keer zo zwaar; zo'n extra zwaarte van kwijtraken heet **loss aversion**. Een winst van 100 is dan ongeveer 57,54 waard en 100 kwijtraken ongeveer −129,47, dus is een weddenschap met gelijke kans op 100 winnen of 100 kwijtraken, met verwachtingswaarde 0, ongeveer −35,96 waard. De hele beschrijving heet **prospect theory**. De publicatie uit 1979 vat de value function samen: meestal concaaf bij winst, meestal convex bij kwijtraken, en steiler bij kwijtraken dan bij winst.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Zekerheid.** In probleem 1 kozen 72 mensen tussen zeker 2.400 en een gok met 2.500 bij 33%, 2.400 bij 66% en niets bij 1%: 82% nam de zekere 2.400. In probleem 2 was de keuze 2.500 bij 33% tegen 2.400 bij 34%: 83% nam de 2.500. Probleem 2 is probleem 1 met bij beide opties 66% kans op 2.400 weggehaald. Expected utility, de theorie van hoe een volledig rationeel mens kiest, zegt dan dat de keuze gelijk hoort te blijven. Het voorbeeld komt van de Franse econoom Maurice Allais uit 1953, en Kahneman en Tversky verklaren het met het zekerheidseffect (certainty effect): mensen laten zekere uitkomsten zwaarder wegen dan uitkomsten met alleen een kans.

        **Onbekende kansen.** In 1961 beschreef Daniel Ellsberg weddenschappen op een vaas met 90 ballen: 30 zijn rood, en de andere 60 zijn geel of een derde kleur, in een onbekende verhouding. Veel mensen wedden liever op rood, met een bekende kans van 1 op 3, dan op geel, waarvan de kans alles tussen 0 en 2 op 3 kan zijn. Volgens Ellsberg komt zulk gedrag voor in situaties met veel ambiguïteit.

        **Wat je bezit.** Bezit verschuift het referentiepunt ook. Daniel Kahneman, Jack Knetsch en Richard Thaler deden in 1990 een experiment met 77 studenten (experiment 6). Een deel kreeg een mok en noemde een verkoopprijs; kiezers gaven aan vanaf welk bedrag geld beter was dan de mok, en kopers wat de mok mocht kosten. De medianen waren 7,12 dollar voor verkopers, 3,12 voor kiezers en 2,87 voor kopers. Thaler gaf in 1980 de naam endowment effect aan de extra waarde van een ding zodra iemand het bezit. De auteurs zien het als een vorm van loss aversion: voor de verkoper voelt de mok afstaan als iets kwijtraken.

        **Nu of later.** Een latere beloning is nu minder waard. Bij exponentieel discounten daalt de waarde met elke tijdstap met een vaste fractie. Volgens Mazur (1987) beschrijft een eenvoudige hyperbolische functie goed hoeveel mensen en dieren een uitgestelde beloning waard vinden: waarde = bedrag / (1 + k × wachttijd). De waarde daalt snel over korte wachttijden en langzaam over lange: dat is **hyperbolic discounting**. Daardoor slaan keuzes om: met een verzonnen k van 0,375 per dag wint 100 vandaag van 110 morgen, maar wint 110 over 31 dagen van 100 over 30 dagen. Amanda Calvert, Leonard Green en Joel Myerson (2011) schrijven dat zo'n functie een omslag van voorkeur voorspelt, en dat mensen en andere dieren precies zo'n omslag laten zien.

        **Language models.** In 2024 maten Jingru Jia en collega's de keuzes bij risico van de language models ChatGPT-4.0-Turbo, Claude-3-Opus en Gemini-1.0-pro. Volgens de onderzoekers tonen LLM's in het algemeen dezelfde patronen als mensen, zoals risicoaversie en loss aversion, met een neiging om kleine kansen te zwaar te laten wegen. Ook verschillen de modellen onderling flink in hoe sterk dat gedrag naar voren komt.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **prospect theory** | PROS-pekt THIE-rie | de beschrijving van Kahneman en Tversky van hoe mensen kiezen bij risico: een uitkomst telt als erop vooruitgaan of erop achteruitgaan ten opzichte van een referentiepunt, en iets kwijtraken weegt ongeveer twee keer zo zwaar als iets even groots winnen | — |
        | **loss aversion** | LOS e-VUR-sjun | de neiging om iets kwijtraken zwaarder te laten wegen dan iets even groots winnen; in prospect theory de factor waarmee kwijtraken zwaarder telt, ongeveer 2,25 in de schatting van Tversky en Kahneman (1992) | — |
        | **hyperbolic discounting** | hai-per-BOL-ik dis-KAUN-ting | een beloning die later komt minder waard vinden, met een factor die over korte wachttijden snel daalt en over lange langzaam, als bedrag / (1 + k × wachttijd); daardoor kiezen mensen de kleinere, eerdere beloning als beide dichtbij zijn, en de grotere, latere als beide ver weg zijn | — |
        """),
        L.watch_out("Discounting is geen korting op een prijs. Hier betekent het dat een latere beloning nu minder waard is, dus kan 110 volgende maand voor iemand minder waard zijn dan 100 vandaag."),
        L.watch_out("De value function van prospect theory zegt wat erop vooruitgaan of erop achteruitgaan voor iemand waard is. Reinforcement learning, een later domein van deze course, heeft ook een value function, met een andere betekenis: de beloning waarop een agent kan rekenen vanaf de plek waar de agent nu is."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo voorspel je een keuze met prospect theory:

    1. Kies het referentiepunt: wat iemand nu heeft, of verwacht te hebben.
    2. Schrijf elke uitkomst als erop vooruitgaan of erop achteruitgaan ten opzichte van dat punt.
    3. Geef een winst x de waarde `x ** 0.88`, en x kwijtraken de waarde `-2.25 * x ** 0.88`.
    4. Vermenigvuldig elke waarde met de kans erop en tel alles op, zoals bij een verwachtingswaarde.
    5. Vergelijk de totalen van de opties; deel een bedrag dat later komt eerst door 1 + k × wachttijd.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 en 4 van het recept voor een weddenschap met gelijke kans op 100 winnen of 100 kwijtraken: de winst is 100, en wat je kwijt kunt raken ook. De laatste regel is de verwachtingswaarde, om te vergelijken. Voer de cel uit.
    """)
    return


@app.cell
def example_bet():
    gain = 100 ** 0.88
    loss = -2.25 * 100 ** 0.88
    print(round(gain, 2))
    print(round(loss, 2))
    print(round(0.5 * gain + 0.5 * loss, 2))
    print(0.5 * 100 + 0.5 * -100)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De winst is `57.54` waard, het kwijtraken `-129.47`, en de weddenschap samen `-35.96`, terwijl de verwachtingswaarde `0.0` is: prospect theory voorspelt dat de weddenschap geweigerd wordt. In Oefening 1 schrijf je de waarde van elk bedrag, winst of kwijtraken, als functie.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_value():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De value function

        `value(x)` geeft de waarde terug van erop vooruitgaan of erop achteruitgaan met `x`, volgens prospect theory. `ALPHA` is de exponent 0,88 en `LAMBDA` de loss aversion 2,25 van Tversky en Kahneman. Bij winst geeft de `if` al `x ** ALPHA` terug. Vervang de `...` door de waarde bij kwijtraken; daar is `x` zelf negatief.

        De check roept `value(100)` aan, wat ongeveer `57.54` moet geven, en `value(-100)`, wat ongeveer `-129.47` moet geven. Daarna andere bedragen. De afbeelding toont je value function van −200 tot 200, en wat de functie zegt over een weddenschap met gelijke kans op 100 winnen of 100 kwijtraken.
        """),
        L.task("Geef de waarde bij kwijtraken terug: negatief, en LAMBDA keer zo zwaar."),
    ])
    return


@app.cell(hide_code=True)
def exercise_value():
    box_value = L.code_box("value", lines=9)
    box_value
    return (box_value,)


@app.cell(hide_code=True)
def check_value(box_value):
    result_value = L.check("value", box_value.value)
    result_value
    return (result_value,)


@app.cell(hide_code=True)
def hints_value():
    L.hints(
        "value",
        [
            "Bij kwijtraken is `x` negatief, en in Python geeft een negatief getal tot de macht `ALPHA` geen gewoon getal. Welk positief getal is de grootte van wat je kwijtraakt? Neem daarvan de macht `ALPHA`, vermenigvuldig met `LAMBDA`, en maak de uitkomst negatief.",
            "Reken de tweede aanroep na: de grootte is 100, `100 ** 0.88` is ongeveer 57,54, en 2,25 keer dat is ongeveer 129,47; als kwijtraken is dat −129,47.",
            "`    return ___`",
        ],
        why="`-LAMBDA * (-x) ** ALPHA` neemt de macht van de grootte van wat je kwijtraakt, `-x`, een positief getal, maakt het `LAMBDA` keer zo zwaar en zet er een minteken voor.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_present():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Nu of later

        `present(amount, days)` geeft terug wat een bedrag `amount` na `days` dagen wachten nu waard is, met hyperbolic discounting. `K` is de verzonnen snelheid van 0,375 per dag. Vervang de `...` door de formule uit het idee, met `K` voor k en `days` voor de wachttijd.

        De check roept `present(100, 0)` aan, wat `100.0` moet geven, `present(110, 1)`, wat `80.0` moet geven, en `present(100, 8)`, wat `25.0` moet geven. Daarna andere bedragen en wachttijden. De afbeelding toont voor 100 na een wachttijd of 110 een dag later welke van de twee je `present` kiest.
        """),
        L.task("Geef terug wat het bedrag nu waard is."),
    ])
    return


@app.cell(hide_code=True)
def exercise_present():
    box_present = L.code_box("present", lines=6)
    box_present
    return (box_present,)


@app.cell(hide_code=True)
def check_present(box_present):
    result_present = L.check("present", box_present.value)
    result_present
    return (result_present,)


@app.cell(hide_code=True)
def hints_present():
    L.hints(
        "present",
        [
            "In de formule uit het idee is de waarde het bedrag gedeeld door 1 plus k maal de wachttijd. Hier is k `K`, de wachttijd `days` en het bedrag `amount`. Let op de haakjes: Python deelt eerst en telt pas daarna op.",
            "Reken de tweede aanroep na: 110 gedeeld door (1 + 0,375 × 1) is 80.",
            "`    return ___`",
        ],
        why="`amount / (1 + K * days)` deelt het bedrag door 1 plus `K` maal de wachttijd: na 0 dagen blijft het bedrag gelijk, en hoe langer het wachten, hoe minder het nu waard is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_keep():
    mo.md(r"""
    ### Oefening 3. Houden wat je kocht

    Gebruik de ideeën uit deze les bij een keuze in een winkel.
    """)
    return


@app.cell(hide_code=True)
def choice_keep_cell():
    choice_keep = L.choice(
        "keep",
        question="Bij een winkel mag een klant een product binnen 30 dagen terugbrengen en krijgt dan het geld terug. Minder klanten brengen het product terug dan de winkel verwachtte, ook klanten met twijfel bij het kopen. Welk idee uit deze les past het best?",
        options={
            "later": "Hyperbolic discounting: het geld komt pas later terug",
            "right": "Loss aversion: zodra het product van de klant is, voelt teruggeven als kwijtraken",
            "certain": "Het zekerheidseffect: een zeker product wint van onzeker geld terug",
            "average": "Verwachtingswaarde: gemiddeld vindt elke klant het product meer waard dan de prijs, dus heeft niemand een reden om het terug te brengen",
        },
        correct="right",
        why={
            "right": "Goed: dit is het endowment effect. Bezit verschuift het referentiepunt, dus telt teruggeven als kwijtraken, en kwijtraken weegt ongeveer twee keer zo zwaar. Om dezelfde reden vroegen de verkopers van de mokken meer dan twee keer wat de kopers boden.",
            "later": "Het geld komt binnen een paar dagen terug, en het product gaat net zo snel weg. Wat verandert er voor een klant zodra het product van de klant is?",
            "certain": "Het product en het geld terug zijn hier allebei zeker; niets hangt van toeval af. Wat verandert er voor een klant zodra het product van de klant is?",
            "average": "De twijfelaars vonden het product niet meer waard dan de prijs en hielden het toch. Welk idee maakt teruggeven wat je bezit erger dan het nooit kopen?",
        },
    )
    choice_keep
    return (choice_keep,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Snel en langzaam: System 1 en System 2](/course/open/cog-two-systems?lang=nl) kwam het eerste antwoord ongecontroleerd door; de extra zwaarte van kwijtraken werkt net zo, snel en zonder te rekenen. [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) gaf de regel van een volledig rationele kiezer, en prospect theory laat zien waar mensen daarvan afwijken. Met [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl) schreef je de macht 0,88 waardoor elk extra stukje winst iets minder zwaar telt. In *Snel en zuinig: eenvoudige heuristieken die werken* zie je eenvoudige vuistregels die het grootste deel van de informatie weglaten en toch goed kiezen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_keep, result_present, result_value):
    L.wrap_up(result_value, result_present, choice_keep)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
