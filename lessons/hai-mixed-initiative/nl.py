# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-mixed-initiative. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-mixed-initiative", "nl")
    C = L.checks   # expected en mode, de verzonnen keuzes, mensen en e-mails, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl) en [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_place():
    quick_place = L.choice(
        "quick-place",
        question="Een systeem remt een auto af in een halve seconde. Een mens heeft 3 seconden nodig om deze beslissing te beoordelen, en 1,5 seconde om de beslissing op te merken en te stoppen. Waar kan de mens staan?",
        options={
            "in": "In de loop, als de mens opschiet",
            "on": "On the loop, want de mens kan de auto in de gaten houden",
            "right": "Buiten de loop, en dan zijn andere waarborgen nodig",
            "wait": "In de loop, want het systeem kan altijd wachten tot de mens goedkeuring geeft",
        },
        correct="right",
        why={
            "right": "Goed: een halve seconde laat geen tijd om te beoordelen of te stoppen, en de mens staat dus buiten de loop; grenzen die vooraf vastliggen moeten het werk doen. In deze les nemen de mens en het systeem allebei het initiatief: wanneer moet een systeem zelf handelen, en wanneer eerst vragen?",
            "in": "Opschieten maakt geen tijd: 3 seconden om te beoordelen passen niet in een halve seconde. Is er tijd om de beslissing te stoppen? Zie [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl).",
            "on": "Meekijken is niet genoeg: een mens die meekijkt moet de beslissing opmerken en stoppen voordat de beslissing gevolgen heeft. Passen 1,5 seconde in een halve seconde? Zie [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl).",
            "wait": "Een noodstop kan niet wachten: de beslissing heeft na een halve seconde gevolgen. Welke plaats past bij een beslissing zonder tijd voor een mens? Zie [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl).",
        },
    )
    quick_place
    return (quick_place,)


@app.cell(hide_code=True)
def quick_check_expect():
    quick_expect = L.choice(
        "quick-expect",
        question="Een lot wint 10 euro met een kans van 0,2, en anders niets. Wat is de verwachtingswaarde van het lot?",
        options={
            "ten": "10 euro",
            "right": "2 euro, want 0,2 × 10 + 0,8 × 0 = 2",
            "half": "5 euro, halverwege tussen niets en 10 euro, de twee uitkomsten",
            "small": "0,2 euro",
        },
        correct="right",
        why={
            "right": "Goed: elke uitkomst telt mee met de eigen kans, en samen geven de uitkomsten 2 euro. In deze les weegt een systeem de keuzes op dezelfde manier, met de kans dat je hulp wilt. Hoe zeker moet een systeem zijn voordat het systeem handelt?",
            "ten": "10 euro krijg je als het lot wint, en dat gebeurt met een kans van 0,2. Wat levert het lot gemiddeld op? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "half": "Het midden telt beide uitkomsten even zwaar, terwijl winnen een kans van 0,2 heeft. Hoeveel telt elke uitkomst mee? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "small": "0,2 is de kans om te winnen, niet het geld. Waarmee vermenigvuldig je de kans? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
        },
    )
    quick_expect
    return (quick_expect,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een assistent in je mailprogramma leest "Dinsdag om 3 uur afspreken?" en zou de afspraak in je agenda kunnen zetten. Moet de assistent dat zelf doen, het je eerst vragen, of stil blijven? Handelt een assistent te vaak, dan staat je agenda vol afspraken die je nooit wilde. Vraagt een assistent alles, dan stoort de assistent je de hele dag, en een assistent die nooit iets doet heeft geen nut. In [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl) koos je voor elk soort beslissing waar een mens staat. Hier kunnen de mens en het systeem allebei een handeling beginnen, en kiest het systeem per geval of het handelt, vraagt of wacht. Dat doet het systeem met een verwachtingswaarde, zoals in [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).

    **Een voorbeeld uit het dagelijks leven.** Een nieuwe collega aan de balie neemt een telefoontje voor je aan. Is het bericht duidelijk voor jou, dan legt de collega het briefje op je bureau. Kan het voor jou zijn, dan vraagt de collega het je eerst. Is het zeker voor iemand anders, dan stoort de collega je niet. Een goede collega leert welke berichten je wilt hebben, en je kunt zeggen: "Leg deze voortaan gewoon op mijn bureau."
    """)
    return


@app.cell(hide_code=True)
def predict_ask():
    guess_ask = L.guess(
        "ask",
        question="Een assistent is voor 60% zeker dat je een afspraak wilt uit een e-mail. Een afspraak die je niet wilde is de slechtste uitkomst, en een vraag die je niet nodig had is een kleine last. Wat moet de assistent doen? Antwoord voordat je verder leest.",
        options={
            "act": "Zet de afspraak in de agenda, want 60% is meer dan de helft",
            "nothing": "Niets doen, want 40% twijfel is te veel",
            "right": "Het je eerst vragen, en op je antwoord wachten",
            "tell": "Zet de afspraak, en vertel het je achteraf",
        },
        reveal="**Het je eerst vragen.** Met de waarden van deze les is vragen gemiddeld 0,72 waard, niets doen 0,64, en handelen 0,6. Meer dan de helft is niet genoeg om te handelen als een verkeerde handeling veel meer kost dan een vraag. Bij twijfel is een vraag het meest waard.",
    )
    guess_ask
    return (guess_ask,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Allebei beginnen.** In veel programma's begint alleen de mens een handeling: je klikt, en het programma voert de handeling uit. Ook een systeem dat zelf handelt begint handelingen, zoals een assistent die je agenda invult. **Mixed-initiative interaction** is interactie waarin zowel de mens als het AI-systeem het initiatief kan nemen, bijvoorbeeld door een vraag te stellen of de volgende stap voor te stellen, afhankelijk van wie op dat moment het meest weet. Eric Horvitz (1999) schreef principes op voor interfaces waarin slimme diensten en gebruikers vaak efficiënt samenwerken aan de doelen van de gebruiker. Drie ervan zijn: rekening houden met onzekerheid over de doelen van de gebruiker, een dialoog gebruiken om de belangrijkste onzekerheden op te lossen, en de assistent snel laten oproepen en stoppen. De mens kan de assistent dus op elk moment oproepen, en stoppen.
        """),
        mo.md(r"""
        **Een assistent voor de agenda.** Horvitz beschrijft LookOut, een assistent bovenop Microsoft Outlook. LookOut helpt bij het bekijken van de agenda en het maken van afspraken. LookOut leest een e-mail en schat p, de kans dat je naar aanleiding van de e-mail een afspraak wilt maken, met een model dat op ongeveer 1000 berichten getraind is. Afhankelijk van deze kans, en van wat handelen naar verwachting kost en oplevert, doet LookOut niets, vraagt LookOut het je, of handelt LookOut.
        """),
        mo.md(r"""
        **Handelen, vragen of niets doen.** Elke keuze is iets waard als je de afspraak wilt, en iets anders als je de afspraak niet wilt. In deze les liggen de waarden op een schaal van 0 tot 1, zoals in het paper van Horvitz. Handelen is 1 waard als je de afspraak wilt, en 0 als je de afspraak niet wilt. Vragen is 0,8 en 0,6 waard, want een vraag kost een beetje tijd. Niets doen is 0,4 en 1 waard. Net als in [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) weegt de verwachtingswaarde van een keuze elke waarde met de eigen kans: p keer de eerste waarde, plus 1 − p keer de tweede. De assistent neemt de keuze met de hoogste verwachtingswaarde. Volgens Horvitz kost een vraag die je niet nodig had meestal minder dan een handeling die je niet wilde, en bij twijfel wint vragen dus.
        """),
        mo.md(r"""
        **Drempels.** De keuze slaat om waar twee keuzes dezelfde verwachtingswaarde hebben. Horvitz noemt zo'n drempel p*: bij deze kans zijn de verwachtingswaarden van handelen en niet handelen gelijk. Met de waarden van deze les zijn niets doen en vragen gelijk bij p = 0,5, en vragen en handelen bij p = 0,75. Een assistent die nooit vraagt zou vanaf p = 0,625 handelen. Ook de timing telt: een handeling die te vroeg komt, voordat de gebruiker er klaar voor is, kan afleiden.
        """),
        mo.md(r"""
        **Adjustable autonomy.** Paul Scerri, David Pynadath en Milind Tambe (2002) bestudeerden assistenten met de naam Friday. Een Friday kon een vergadering verplaatsen als de eigen mens te laat was, en maaltijden bestellen, en de assistenten waren meer dan zes maanden in gebruik. Een Friday kon zelf beslissen, of de beslissing aan de eigen mens geven: met AA hoeft een systeem niet alle beslissingen zelf te nemen. AA staat voor **adjustable autonomy**, een opzet waarin kan veranderen hoeveel een AI-systeem zelf mag doen, ingesteld door de mens of door de situatie, zoals een systeem dat een beslissing aan een mens overlaat en weer zelf beslist als er geen antwoord komt. Een beslissing uit handen geven heeft een eigen risico: een gebruiker geeft soms geen antwoord. Zelf beslissen kan ook misgaan: één Friday stelde een vergadering bijna vijftig keer uit, telkens met 5 minuten.
        """),
        mo.md(r"""
        **De mens stelt de drempels in.** In een assistent zoals LookOut kan adjustable autonomy zo eenvoudig zijn als twee getallen die de mens instelt: vanaf welke p de assistent mag vragen, en vanaf welke p de assistent zelf mag handelen. Een voorzichtige mens kiest hoge drempels, en krijgt meer vragen en minder verrassingen; een gedurfde mens kiest lage drempels. Horvitz noemt ook blijven leren door te kijken: de assistent kan de schatting van p verbeteren door te zien welke voorstellen de mens aanneemt.

        De afbeelding laat de drie keuzes langs p zien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Onder 0,5 blijft de assistent stil; van 0,5 tot 0,75 vraagt de assistent eerst; vanaf 0,75 zet de assistent de afspraak zelf. De mens kan beide drempels verschuiven.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **mixed-initiative interaction** | mikst-ie-NIE-sjuh-tif in-tur-EK-sjun | interactie waarin zowel de mens als het AI-systeem het initiatief kan nemen, bijvoorbeeld door een vraag te stellen of de volgende stap voor te stellen, afhankelijk van wie op dat moment het meest weet | `"ask"` |
        | **adjustable autonomy** | uh-DZJUS-tuh-bul oo-TON-uh-mie | een opzet waarin kan veranderen hoeveel een AI-systeem zelf mag doen, ingesteld door de mens of door de situatie, zoals een systeem dat een beslissing aan een mens overlaat en weer zelf beslist als er geen antwoord komt | `act_from` |
        """),
        L.watch_out("De waarden van 0 tot 1, de drempels van de drie mensen en de 20 e-mails in de oefeningen zijn verzonnen door de course; Horvitz geeft geen getallen voor de drempels. Echte waarden verschillen per mens, en per e-mail."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo laat je een systeem kiezen tussen handelen, vragen en niets doen:

    1. Schat p, de kans dat de mens hulp wil, uit wat het systeem ziet.
    2. Geef elke keuze een waarde van 0 tot 1, voor als de mens hulp wil en voor als de mens geen hulp wil.
    3. Bereken de verwachtingswaarde van elke keuze: p keer de eerste waarde, plus 1 − p keer de tweede.
    4. Neem de keuze met de hoogste verwachtingswaarde; de drempels liggen waar twee keuzes gelijk zijn.
    5. Laat de mens de drempels verschuiven, en laat het systeem leren van wat de mens aanneemt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De assistent is voor 60% zeker dat je de afspraak wilt: `p = 0.6`. Elke regel berekent de verwachtingswaarde van één keuze, met de twee waarden uit Het idee: handelen, vragen en niets doen. Voer de cel uit.
    """)
    return


@app.cell
def example_ask():
    p = 0.6
    print(p * 1.0 + (1 - p) * 0.0)
    print(p * 0.8 + (1 - p) * 0.6)
    print(p * 0.4 + (1 - p) * 1.0)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Vragen wint met 0,72, boven niets doen met 0,64 en handelen met 0,6, hoewel de assistent voor meer dan de helft zeker is. In Oefening 1 maak je van deze regels een functie voor elke keuze: wat moet de functie geven als `p` 0 of 1 is? In Oefening 2 stelt de mens de drempels in.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_expected():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De verwachtingswaarde van een keuze

        `expected(p, wanted, unwanted)` geeft de verwachtingswaarde van één keuze van de assistent. `p` is de kans dat de mens hulp wil, `wanted` de waarde van de keuze als de mens hulp wil, en `unwanted` de waarde als de mens geen hulp wil. Vervang de `...`.

        De check roept `expected(0.5, 1.0, 0.0)` aan, en dat moet `0.5` geven: handelen, als de assistent voor de helft zeker is. Daarna `expected(0.5, 0.8, 0.6)`, dat `0.7` moet geven, en `expected(0.5, 0.4, 1.0)`, dat `0.7` moet geven. Daarna meer gevallen, met andere waarden van `p`.
        """),
        L.task("Geef de verwachtingswaarde van één keuze, uit de twee waarden en de kans `p`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_expected():
    box_expected = L.code_box("expected", lines=3)
    box_expected
    return (box_expected,)


@app.cell(hide_code=True)
def check_expected(box_expected):
    result_expected = L.check("expected", box_expected.value)
    result_expected
    return (result_expected,)


@app.cell(hide_code=True)
def hints_expected():
    L.hints(
        "expected",
        [
            "`p` is de kans dat de mens hulp wil, en `1 - p` is de kans dat de mens geen hulp wil. Welke waarde hoort bij welke kans, `wanted` of `unwanted`, en hoe combineer je de twee producten?",
            "Controleer met de hand met `expected(0.25, 0.4, 1.0)`: 0,25 × 0,4 + 0,75 × 1,0 = 0,1 + 0,75 = 0,85. De check verwacht dus `0.85`.",
            "`    return ___`",
        ],
        why="`p * wanted + (1 - p) * unwanted` weegt elke waarde met de eigen kans en telt de twee op. `unwanted + p * (wanted - unwanted)` geeft hetzelfde. Het gewone gemiddelde `(wanted + unwanted) / 2` klopt alleen als `p` 0,5 is, zoals in de eerste gevallen van de check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_mode():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De mens stelt de drempels in

        `mode(p, ask_from, act_from)` geeft wat de assistent met een e-mail doet: `"act"`, `"ask"` of `"nothing"`. `p` is de kans dat de mens hulp wil, en de mens stelt de twee drempels in: `ask_from`, vanaf welke `p` de assistent mag vragen, en `act_from`, vanaf welke `p` de assistent zelf mag handelen. Een `p` van precies een drempel telt mee: de assistent mag handelen vanaf `act_from`. De tweede `if` geeft `"ask"`. Vervang de `...` in de eerste `if`.

        De check roept `mode(0.9, 0.5, 0.75)` aan, en dat moet `"act"` geven: met de drempels uit Het idee is 0,9 zeker genoeg om te handelen. Daarna `mode(0.6, 0.5, 0.75)`, dat `"ask"` moet geven, en `mode(0.3, 0.5, 0.75)`, dat `"nothing"` moet geven. Daarna de drempels van andere mensen, en meer gevallen.
        """),
        L.task("Geef de test of `p` groot genoeg is om de assistent zelf te laten handelen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_mode():
    box_mode = L.code_box("mode", lines=7)
    box_mode
    return (box_mode,)


@app.cell(hide_code=True)
def check_mode(box_mode):
    result_mode = L.check("mode", box_mode.value)
    result_mode
    return (result_mode,)


@app.cell(hide_code=True)
def hints_mode():
    L.hints(
        "mode",
        [
            "`p` is hoe zeker de assistent is, en `act_from` de drempel die deze mens voor handelen heeft ingesteld. Welke vergelijking van de twee is `True` als de assistent mag handelen, een `p` van precies `act_from` meegeteld?",
            "Controleer met de hand met `mode(0.9, 0.4, 0.95)`: deze voorzichtige mens laat de assistent pas vanaf 0,95 handelen, en 0,9 ligt daaronder, maar boven 0,4. De check verwacht dus `\"ask\"`.",
            "`    if ___:`",
        ],
        why="`p >= act_from` is `True` als de assistent minstens zo zeker is als deze mens voor handelen vraagt. `act_from <= p` geeft hetzelfde. Met `>` vraagt de assistent bij een `p` van precies `act_from`; met `0.75` in plaats van `act_from` negeert de assistent de instelling van de mens.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een plan voor een agenda-assistent

    Gebruik wat je over Friday las, en wat de afbeelding van Oefening 2 liet zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="Een agenda-assistent vraagt de eigen mens om toestemming voordat de assistent een vergadering verplaatst, maar vaak antwoordt de mens niet op tijd. Welk plan past het best?",
        options={
            "wait": "Blijf op een antwoord wachten, want alleen de mens mag over de vergaderingen van de mens beslissen",
            "delay": "Schuif de vergadering telkens 5 minuten op, tot de mens antwoordt",
            "right": "Wacht een vaste tijd, beslis daarna zelf over kleine wijzigingen, en blijf vragen over grote",
            "alone": "Stop met vragen, en beslis voortaan alles zelf",
        },
        correct="right",
        why={
            "right": "Goed: de assistent geeft de beslissing aan de mens, en neemt de beslissing terug als er geen antwoord komt, alleen voor wat de assistent veilig kan beslissen. Dat is adjustable autonomy, ingesteld door de situatie. Welke wijzigingen zou jij groot noemen?",
            "wait": "Zonder antwoord komt de vergadering steeds dichterbij, en de anderen wachten ook: een gebruiker geeft soms geen antwoord. Wat moet er gebeuren als de tijd op is?",
            "delay": "Eén Friday deed dit, en stelde een vergadering bijna vijftig keer uit, telkens met 5 minuten. Wat zagen de anderen bij deze vergadering?",
            "alone": "Alleen beslissen kan flink misgaan: één Friday zegde ten onrechte een vergadering met de directeur van de afdeling af. Welke beslissingen zou jij nooit alleen aan de assistent overlaten?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [In, on of out of the loop](/course/open/hai-in-the-loop?lang=nl) koos je per soort beslissing hoe dicht de mens erbij staat. In [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) woog je uitkomsten met de eigen kansen. Hier konden de mens en het systeem allebei het initiatief nemen, en woog het systeem handelen, vragen en niets doen af op de verwachtingswaarde. In Oefening 1 had vragen de hoogste verwachtingswaarde van p = 0,5 tot 0,75; in Oefening 2 kreeg de voorzichtige mens 9 vragen bij 20 e-mails, en de gedurfde mens 8 handelingen. Met adjustable autonomy stellen de mens of de situatie in hoeveel het systeem alleen mag doen. In *Richtlijnen voor AI-producten: PAIR en HAX* kijk je naar wat goede AI-producten doen, zoals duidelijk maken wat het systeem kan, en het makkelijk maken om het systeem te corrigeren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_expected, result_mode):
    L.wrap_up(result_expected, result_mode, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
