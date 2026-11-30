# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les phil-brooks. Route: course/route/lessen/mens.yaml. Checks, de tuin en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-brooks", "nl")
    C = L.checks   # de maairobot van de course, de tuin, de niveaus en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Eén vraag over [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl), en één over [Keuzes maken: if en else](/course/open/py-if?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_expert():
    quick_expert = L.choice(
        "quick-expert",
        question="In de 16 rijsituaties van de course sloeg de regel van de beginner in 9 af en de expert in geen enkele. Wat deed de expert dat de regel niet deed?",
        options={
            "faster": "Sneller schakelen, met dezelfde regel",
            "right": "De onthouden rit terughalen met de beste overeenkomst met de hele situatie: snelheid, weg en lading",
            "model": "De versnelling uitrekenen met een model van de motor",
            "rules": "Meer regels volgen, één voor elke weg en elke lading, zodat het regelboek alle 16 situaties van de course dekte",
        },
        correct="right",
        why={
            "right": "Goed: `matches` telde de eigenschappen die een onthouden rit deelt met de situatie, en de expert nam de versnelling van de beste overeenkomst. Brooks ging een stap verder: robots die helemaal geen beschrijving van de wereld bewaren.",
            "faster": "De regel van de beginner las alleen de snelheid, hoe snel er ook geschakeld werd. Waar keek de expert naar? Zie [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).",
            "model": "De beginner en de expert in de course hadden allebei geen model van de motor. Wat onthield de expert? Zie [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).",
            "rules": "Meer regels blijven regels op een lijst; de expert van de course vergeleek hele onthouden ritten. Wat telde `matches`? Zie [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl).",
        },
    )
    quick_expert
    return (quick_expert,)


@app.cell(hide_code=True)
def quick_check_if():
    quick_if = L.choice(
        "quick-if",
        question="`ahead = \"long\"`. Daarna print `if ahead == \"blocked\":` de tekst `turn`, en de bijbehorende `else:` print `forward`. Wat print Python?",
        options={
            "turn": "`turn`, want `ahead` heeft een waarde",
            "right": "`forward`: `ahead == \"blocked\"` is `False`, dus wordt het `else`-deel uitgevoerd",
            "both": "Allebei, eerst `turn` en dan `forward`, want Python voert van boven naar beneden elke regel uit",
            "error": "Een fout: `==` vergelijkt alleen getallen",
        },
        correct="right",
        why={
            "right": "Goed: `==` geeft alleen `True` als de twee teksten gelijk zijn, en `\"long\"` is niet `\"blocked\"`. Je `avoid` in oefening 1 maakt dezelfde soort vergelijking, met `return` in plaats van `print`.",
            "turn": "Het `if`-deel wordt alleen uitgevoerd als de voorwaarde `True` is. Is `\"long\" == \"blocked\"` `True`? Zie [Keuzes maken: if en else](/course/open/py-if?lang=nl).",
            "both": "Van een `if` en de bijbehorende `else` wordt precies één deel uitgevoerd. Welk deel, als de voorwaarde `False` is? Zie [Keuzes maken: if en else](/course/open/py-if?lang=nl).",
            "error": "`==` vergelijkt ook teksten: `\"a\" == \"a\"` is `True`. Wat geeft `==` voor `\"long\"` en `\"blocked\"`? Zie [Keuzes maken: if en else](/course/open/py-if?lang=nl).",
        },
    )
    quick_if
    return (quick_if,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De gebruikelijke manier om een robot te bouwen was het probleem in plakken te snijden: de wereld waarnemen, er een model van bouwen, plannen en dan handelen. In 1986 sneed Rodney Brooks van het MIT het andersom: niveaus van eenvoudig gedrag. Elk niveau gaat rechtstreeks van de sensoren naar de motoren, zonder model van de wereld in het midden. In deze les bouw je een maairobot uit twee van zulke niveaus, en zie je hoeveel van een tuin de robot maait zonder kaart.

    **Een voorbeeld uit het dagelijks leven.** Je tekent geen kaart als je door een donkere kamer loopt. Je steekt een hand uit en draait zodra je hand een muur raakt. De muur laat zelf zien waar de muur staat.
    """)
    return


@app.cell(hide_code=True)
def predict_edge():
    guess_edge = L.guess(
        "edge",
        question="De robot van de course maait een tuin van 45 cellen met gras rond een klein bloemperk, vanaf de hoek linksboven. Met alleen niveau 0, dat vooruit rijdt en naar rechts draait als de cel vooruit geblokkeerd is: hoeveel cellen maait de robot in 60 stappen?",
        options={
            "all": "Alle 45, want 60 stappen zijn ruim genoeg om elke cel één keer te passeren",
            "right": "24: de cellen langs de rand, rond en rond",
            "row": "8: één rij, en dan stopt de robot bij de rand",
            "bed": "Ongeveer 30: het bloemperk stuurt de robot af en toe naar binnen",
        },
        reveal="**24: de cellen langs de rand, rond en rond.** De robot rijdt naar het oosten langs de bovenste rij en draait naar rechts bij de rand. Bij elke hoek draait de robot opnieuw naar rechts. Het bloemperk ligt niet aan de rand, dus komt niveau 0 het bloemperk nooit tegen. Na één rondje rijdt de robot weer over dezelfde 24 cellen.",
    )
    guess_edge
    return (guess_edge,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee manieren om het probleem te snijden.** In een paper uit 1986 schreef Brooks dat de gebruikelijke aanpak het probleem opdeelt in een reeks functionele eenheden. De plakken waren waarnemen, sensorgegevens omzetten in een model van de wereld, plannen, het plan uitvoeren en de motoren aansturen. Brooks koos anders en deelde het probleem op in gedragingen die elk een taak volbrengen. Elk gedrag is een niveau van bekwaamheid: van 0, contact met voorwerpen vermijden, of de voorwerpen nu bewegen of stilstaan, en 1, doelloos rondzwerven zonder ergens tegenaan te botsen, tot 2, op weg gaan naar bereikbare plekken in de verte.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Subsumption.** Elk niveau werkt zelfstandig, van de sensoren naar de motoren. Een hoger niveau kan het overnemen van een lager niveau: volgens Brooks is dat het mechanisme waarmee hogere niveaus de rol van lagere niveaus overnemen. Het signaal van het hogere niveau onderdrukt de gewone invoer en levert een vervanging. De lagere niveaus stoppen nooit: niveaus die goed getest zijn blijven werken als er hogere niveaus bij komen. In 1991 schreef Brooks dat de niveaus samengevoegd worden met mechanismen die suppression en inhibition heten, en dat de naam subsumption architecture van suppression komt.

        **Intelligentie zonder representatie.** Het paper uit 1991 kwam in september 1987 binnen bij het tijdschrift. Brooks betoogde daarin dat expliciete representaties en modellen van de wereld bij intelligentie op een eenvoudig niveau gewoon in de weg zitten: het werkt beter om de wereld als het eigen model te gebruiken. De robot Allen had een onderste niveau dat de robot ervan weerhield ergens tegenaan te botsen, en een volgend niveau dat de robot liet rondzwerven als de robot niet bezig was met ontwijken. Brooks noemde zulke robots Creatures, en legde de lat zo: een Creature moet passend en op tijd reageren op veranderingen in een omgeving in beweging. De aanpak die Brooks rond 1990 bepleitte heet nouvelle AI. In een gelijkenis in hetzelfde paper krijgen onderzoekers die in de jaren 1890 aan vliegmachines werkten een paar uur in de passagierscabine van een Boeing 747. Thuis kopiëren de onderzoekers de stoelen en de ramen en missen wat het vliegtuig in de lucht houdt. Brooks gebruikte de gelijkenis om te betogen dat AI-onderzoek naar de verkeerde dingen keek.

        **Dreyfus over Brooks.** Hubert Dreyfus gaf in maart 1986 een lezing in het AI Lab van het MIT, in het jaar dat Brooks het paper over niveaus publiceerde. Terugkijkend noemde Dreyfus de aanpak van Brooks in 2007 een belangrijke vooruitgang. Maar de robots reageren volgens Dreyfus alleen op vaste eigenschappen van de omgeving, en niet op context of op betekenis die verandert. Daarmee omzeilen de robots volgens Dreyfus het frame problem in plaats van het op te lossen.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **subsumption architecture** | sub-SUMP-sjun AR-kie-tek-tsjer | het ontwerp van Rodney Brooks voor behavior-based robotics: eenvoudige gedragingen liggen in niveaus boven elkaar, en een hoger niveau kan het overnemen van een lager, zoals 'verkennen' dat 'rondzwerven' opzij zet | `subsume(proposals)` |
        | **nouvelle AI** | noe-VEL aa-IE | de aanpak die Rodney Brooks rond 1990 bepleitte; bouw robots die rechtstreeks in de echte wereld handelen vanuit eenvoudige gedragingen, zonder een centrale beschrijving van de wereld in symbolen | — |
        """),
        L.watch_out("Niveau 1 van de course, `mow`, is geen niveau van Brooks: het is een eigen voorbeeld van de course. Het niveau draait naar lang gras, en het gemaaide gras laat zien waar de robot geweest is, dus is de tuin het enige geheugen van de robot."),
        L.watch_out("Werken zonder kaart heeft een prijs. Met een vierkant bloemperk van 4 cellen in het midden maaien dezelfde twee niveaus 42 van de 44 cellen, en de robot komt nooit terug voor de laatste 2. In de eigen lijst van Brooks staan een kaart van de omgeving maken en routes plannen pas op niveau 3: een kaart kan later komen, boven op de niveaus eronder."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recept

        Bouw een robot uit niveaus van gedrag:

        1. Schrijf eerst het onderste niveau: een functie van wat de sensoren zien naar een handeling, zodat de robot rondrijdt zonder ergens tegenaan te botsen.
        2. Geef elk hoger niveau een eigen functie. Zo'n functie zegt niets, `""`, als het niveau geen reden heeft om te handelen.
        3. Zet de voorstellen in een lijst van het onderste niveau naar het hoogste; het hoogste niveau dat iets zegt neemt het over.
        4. Handel, en kijk dan opnieuw: de robot bewaart geen kaart, want de wereld laat zien wat er veranderd is.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.avoid` is niveau 0 van de course en `C.mow` niveau 1; `C.subsume` kiest de handeling. Een meting van de sensoren is een dictionary met `"ahead"`, `"left"` en `"right"`. De cel laat beide niveaus los op twee metingen en print de voorstellen en de handeling die wint. Voer de cel uit.
    """)
    return


@app.cell
def example_levels():
    first = {"ahead": "cut", "left": "long", "right": "blocked"}
    print([C.avoid(first), C.mow(first)], C.subsume([C.avoid(first), C.mow(first)]))
    second = {"ahead": "long", "left": "long", "right": "cut"}
    print([C.avoid(second), C.mow(second)], C.subsume([C.avoid(second), C.mow(second)]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        Bij de eerste meting is de cel vooruit al gemaaid en staat er links lang gras: niveau 0 stelt `"forward"` voor, niveau 1 stelt `"left"` voor, en niveau 1 neemt het over. Bij de tweede staat er lang gras in de cel vooruit, dus zegt niveau 1 niets, `""`, en rijdt niveau 0 door. In oefening 1 schrijf je niveau 0; in oefening 2 de regel waarmee een hoger niveau het overneemt.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_avoid():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Niveau 0: niet botsen

        `avoid(sensors)` is niveau 0 van de robot van de course. `sensors` is een dictionary met wat de drie sensoren zien: `sensors["ahead"]`, `sensors["left"]` en `sensors["right"]`, elk `"blocked"` (de rand van de tuin of het bloemperk), `"long"` of `"cut"`. De `if` geeft `"turn"` terug, een kwartslag naar rechts; anders rijdt `return "forward"` één cel door. Vervang de `...` door de voorwaarde om te draaien: de cel vooruit is geblokkeerd.

        De check roept `avoid({"ahead": "blocked", "left": "long", "right": "cut"})` aan, wat `"turn"` moet geven, en `avoid({"ahead": "long", "left": "blocked", "right": "blocked"})`, wat `"forward"` moet geven. Daarna andere metingen. De afbeelding toont de tuin na 60 stappen met je `avoid` als enige niveau.
        """),
        L.task("Draai als de cel vooruit geblokkeerd is, en rijd anders door."),
    ])
    return


@app.cell(hide_code=True)
def exercise_avoid():
    box_avoid = L.code_box("avoid", lines=5)
    box_avoid
    return (box_avoid,)


@app.cell(hide_code=True)
def check_avoid(box_avoid):
    result_avoid = L.check("avoid", box_avoid.value)
    result_avoid
    return (result_avoid,)


@app.cell(hide_code=True)
def hints_avoid():
    L.hints(
        "avoid",
        [
            "`sensors[\"ahead\"]` is wat de sensor vooruit ziet, en `\"blocked\"` betekent dat de robot er niet heen kan. Welke vergelijking na `if` vertelt dat de cel vooruit geblokkeerd is?",
            "Werk het eerste geval met de hand uit: vooruit is `\"blocked\"`, links `\"long\"` en rechts `\"cut\"`. Welke van de drie sensoren beslist of de robot draait?",
            "`    if ___:`",
        ],
        why="`sensors[\"ahead\"] == \"blocked\"` laat de robot draaien bij de rand en bij het bloemperk. Zonder andere niveaus blijft niveau 0 aan de rand van de tuin: niveau 0 maait 24 van de 45 cellen, rond en rond, en botst nergens tegenaan.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_subsume():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een hoger niveau neemt het over

        `subsume(proposals)` voegt de niveaus samen. `proposals` is een lijst met één voorstel van elk niveau, van het onderste naar het hoogste: een handeling zoals `"turn"`, of `""` als het niveau niets te zeggen heeft. `action` begint als `""`. De `for` gaat door elk `proposal`, en `action = proposal` laat het voorstel het overnemen. `return action` geeft de handeling. Vervang de `...` door de voorwaarde om het over te nemen: het niveau zegt iets.

        De check roept `subsume(["forward", ""])` aan, wat `"forward"` moet geven, en `subsume(["turn", "left"])`, wat `"left"` moet geven. Daarna andere lijsten, ook met drie niveaus of geen enkel niveau. De afbeelding toont de tuin na 60 stappen met `avoid` en `mow` van de course, samengevoegd door je `subsume`.
        """),
        L.task("Laat elk niveau dat iets zegt het overnemen van de niveaus eronder."),
    ])
    return


@app.cell(hide_code=True)
def exercise_subsume():
    box_subsume = L.code_box("subsume", lines=7)
    box_subsume
    return (box_subsume,)


@app.cell(hide_code=True)
def check_subsume(box_subsume):
    result_subsume = L.check("subsume", box_subsume.value)
    result_subsume
    return (result_subsume,)


@app.cell(hide_code=True)
def hints_subsume():
    L.hints(
        "subsume",
        [
            "`proposal` is wat één niveau voorstelt, en `\"\"` betekent dat het niveau niets zegt. Welke vergelijking na `if` vertelt dat een niveau iets zegt?",
            "Werk het tweede geval met de hand uit: `\"turn\"` komt eerst en `\"left\"` als laatste, en geen van beide is `\"\"`. Welke moet aan het eind in `action` staan?",
            "`        if ___:`",
        ],
        why="`proposal != \"\"` laat elk niveau dat iets zegt het overnemen, dus wint het hoogste. Met niveau 1 erbovenop heeft de robot na 53 stappen alle 45 cellen gemaaid, en een kaart was nooit nodig: het gemaaide gras laat zien waar de robot geweest is.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_critique():
    mo.md(r"""
    ### Oefening 3. Wat de robot niet ziet

    Je maairobot maait de hele tuin zonder kaart. Dreyfus zei iets over wat zulke robots nog missen.
    """)
    return


@app.cell(hide_code=True)
def choice_critique_cell():
    choice_critique = L.choice(
        "critique",
        question="Volgens Dreyfus reageren de robots van Brooks alleen op vaste eigenschappen van de omgeving. Wat betekent dat voor je maairobot?",
        options={
            "map": "De robot heeft een kaart van de tuin nodig om te weten waar de robot geweest is",
            "right": "De robot reageert alleen op drie vaste metingen, `\"blocked\"`, `\"long\"` of `\"cut\"`, en merkt niet wanneer iets anders belangrijk wordt",
            "plan": "De robot plant elke draai vooraf, zoals de gebruikelijke aanpak",
            "luck": "De robot kan zonder model van de tuin niet echt werken, dus waren de 45 gemaaide cellen geluk dat een andere tuin snel zou laten zien, want gedrag zonder enige representatie is onmogelijk",
        },
        correct="right",
        why={
            "right": "Goed. Volgens Dreyfus reageren de robots niet op context of op betekenis die verandert: een maairobot die alleen `\"blocked\"`, `\"long\"` en `\"cut\"` ziet merkt het niet als er iets nieuws opduikt dat ertoe doet. Dreyfus concludeerde dat zulke robots het frame problem omzeilen in plaats van het op te lossen.",
            "map": "Je maairobot heeft geen kaart: het gemaaide gras laat zien waar de robot geweest is, de wereld als het eigen model. Wat kunnen de sensoren niet vertellen?",
            "plan": "Je maairobot plant niets: bij elke stap reageren de niveaus op wat de sensoren zien. Wat leggen deze drie metingen niet vast?",
            "luck": "De robot maaide elke keer alle 45 cellen, en Dreyfus noemde de aanpak van Brooks een belangrijke vooruitgang. Wat mist de aanpak volgens Dreyfus nog?",
        },
    )
    choice_critique
    return (choice_critique,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat computers niet kunnen: Dreyfus en embodied cognition](/course/open/phil-dreyfus-and-embodiment?lang=nl) reageerde een expert op de hele situatie in plaats van regels te volgen. Brooks bouwde robots die rechtstreeks op de wereld reageren, zonder model van de wereld in het midden, en Dreyfus begroette deze robots als een vooruitgang die nog steeds context mist. Elk van je niveaus is een paar `if`-regels, zoals in [Keuzes maken: if en else](/course/open/py-if?lang=nl), en samen maaien de niveaus een tuin zonder kaart. In *Begrijpen language models iets? Papegaaien en octopussen* gaat de vraag over programma's met alleen tekst om van te leren.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_critique, result_avoid, result_subsume):
    L.wrap_up(result_avoid, result_subsume, choice_critique)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
