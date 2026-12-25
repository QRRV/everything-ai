# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-llm-brain. Route: course/route/lessen/robotica.yaml. Checks, de gesimuleerde keuken, de standen van de schuif en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-llm-brain", "nl")
    C = L.checks   # de skills bij de gemorste drank, de gesimuleerde keuken, de standen van de schuif, de functies van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Zien, lezen, doen: vision-language-action models](/course/open/rob-vla?lang=nl) en [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_vla():
    quick_vla = L.choice(
        "quick-vla",
        question="Een vision-language-action model krijgt een camerabeeld en de opdracht *leg de appel in de schaal*. Wat geeft het model?",
        options={
            "right": "De volgende actions van de robot, als tokens",
            "words": "Een beschrijving in woorden van wat de camera ziet",
            "person": "Een plan in woorden, voor een mens om stap voor stap uit te voeren",
        },
        correct="right",
        why={
            "right": "Een VLA schrijft de getallen van elke action als tokens, het ene na het andere, en de robot zet de tokens weer om in bewegingen. In deze les kan zo'n model één van de skills zijn waaruit een planner kiest.",
            "words": "Een VLA is verder getraind op demonstraties van robots: wat geeft het model in plaats van tekst? Zie [Zien, lezen, doen: vision-language-action models](/course/open/rob-vla?lang=nl).",
            "person": "De naam bevat ook action: wie voert de uitkomst van het model uit? Zie [Zien, lezen, doen: vision-language-action models](/course/open/rob-vla?lang=nl).",
        },
    )
    quick_vla
    return (quick_vla,)


@app.cell(hide_code=True)
def quick_check_agent():
    quick_agent = L.choice(
        "quick-agent",
        question="In een agent loop schrijft het language model een tool call. Wie voert de tool uit?",
        options={
            "right": "Jouw programma, dat het resultaat teruggeeft",
            "model": "Het model zelf, binnen het eigen netwerk",
            "itself": "De tool start vanzelf zodra het model de naam van de tool schrijft",
        },
        correct="right",
        why={
            "right": "Het model schrijft alleen tekst. Jouw programma leest de tool call, voert de tool uit en voegt het resultaat toe als bericht, en het model kiest opnieuw. Een robot met een planner werkt net zo: de skills zijn de tools.",
            "model": "Een language model geeft tokens, en verder niets: kan het code uitvoeren? Zie [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl).",
            "itself": "Een tool call is een stuk tekst in het antwoord van het model: wie of wat leest de tool call? Zie [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl).",
        },
    )
    quick_agent
    return (quick_agent,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een language model weet veel over keukens: vraag wat te doen aan gemorste drank, en het model zegt: pak een spons en veeg de vloer schoon. Maar het kan niet bewegen, het ziet deze keuken niet, en het weet niet wat deze robot kan. Toen de makers van SayCan een language model om hulp vroegen bij gemorste drank, stelde er één voor om het met een stofzuiger te proberen, in een keuken zonder stofzuiger. In deze les plant een language model met de skills van een robot: na elke stap kijkt de robot of de stap gelukt is, en bij een mislukte stap probeert de robot het opnieuw.

    **Een voorbeeld uit het dagelijks leven.** In de keuken van een restaurant roept de chef-kok wat er gemaakt moet worden, en elke kok kan een paar gerechten maken. De chef plant met de koks van vandaag, en bekijkt elk bord voor het naar de gasten gaat: een bord met een fout gaat terug.
    """)
    return


@app.cell(hide_code=True)
def predict_plan():
    guess_plan = L.guess(
        "whole-plan",
        question="Een robot voert een plan van 10 stappen uit. Elke stap lukt 8 van de 10 keer. Hoe vaak lukt het hele plan?",
        options={
            "right": "Ongeveer 1 van de 10 keer",
            "eight": "Ongeveer 8 van de 10 keer, net als elke stap",
            "half": "Ongeveer 5 van de 10 keer, want de meeste stappen lukken en een paar niet",
        },
        reveal="**Ongeveer 1 van de 10 keer.** Het plan lukt alleen als alle 10 stappen lukken: 0,8 × 0,8 × … tien keer is 0,8¹⁰ = 0,11. Hoe meer stappen kunnen mislukken, hoe vaker een lang plan mislukt. Een robot moet zien wanneer een stap mislukt is, en de stap opnieuw proberen.",
    )
    guess_plan
    return (guess_plan,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een planner met skills.** Een **robot skill** is een kort gedrag dat de robot geleerd heeft en op commando uitvoert, met een naam in woorden: `"go to the drawer"`, `"pick up the sponge"`, `"wipe the spill"`. Een skill kan een policy uit demonstraties zijn, of een vision-language-action model. Het language model beweegt de robot niet: het is de planner. Het krijgt de opdracht en de namen van de skills, en kiest stap voor stap de volgende skill. SayCan, van Google en Everyday Robots uit 2022, liet het language model elke skill een score geven: hoe nuttig is deze skill als volgende stap? Een tweede model schat hoe waarschijnlijk de skill hier lukt, op basis van wat de camera ziet; dat model is getraind op de robot. SayCan vermenigvuldigt de twee scores en voert de skill met het hoogste product uit.
        """),
        mo.Html(C.useful_html(L.lang)),
        mo.md(r"""
        **Is het gelukt?** Een skill kan mislukken: de spons glipt uit de grijper, de la klemt. Bij **succesdetectie** kijkt de robot na een stap of de stap gelukt is. Hier hoort bij elke stap een lijst feiten, zoals `"holding sponge"`. Na de stap kijkt de robot of elk feit in de scène staat: de feiten van wat de robot nu ziet. Inner Monologue, ook van Google uit 2022, gaf de uitkomst als tekst terug aan de planner, samen met een beschrijving van wat de camera zag. De planner kon de stap dan opnieuw proberen, of een andere kiezen.
        """),
        mo.Html(C.loop_html(L.lang)),
        mo.md(r"""
        **Het plan als programma.** Een language model kan ook het hele plan in één keer schrijven, als programma. ProgPrompt, uit 2022, gaf het model een prompt in de vorm van Python: de skills als functies om te importeren, de objecten in de kamer als lijst, en een paar voorbeeldprogramma's. De plannen van ProgPrompt kijken met `assert` of een stap kan, en voegen een stap toe als het niet kan. Voor `grab(salmon)` kijkt het plan of de robot dicht bij de zalm is, en anders roept het plan eerst `find(salmon)` aan. Code as Policies, uit hetzelfde jaar, liet een model dat code schrijft direct functies aanroepen zoals `get_obj_pos` en `put_first_on_second`.

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **robot skill** | een kort gedrag dat een robot geleerd heeft en op commando uitvoert, met een naam in woorden | `"pick up the sponge"` |
        | **planner** | het deel dat de volgende stap kiest; hier een language model | `pick_skill(skills, useful, can_do)` |
        | **scène** | hier: wat de robot weet van de kamer, als lijst feiten | `scene` |
        | **succesdetectie** | na een stap nagaan of de stap gelukt is, uit wat de robot ziet | `missing(expected, scene)` |
        | **poging** | één keer een stap proberen; een mislukte stap kan opnieuw | `tries` |
        """),
        L.watch_out("Opnieuw proberen helpt als een mislukking toeval is, zoals een uitglijder. Het helpt niet als een skill hier niet kan lukken: in een keuken zonder spons mislukken tien pogingen voor `\"pick up the sponge\"` alle tien. De planner moet dan een andere stap kiezen, of een mens om hulp vragen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om een language model voor een robot te laten plannen:

    1. Geef de robot skills met namen in woorden, en geef de planner de namen van de skills samen met de opdracht.
    2. Vermenigvuldig voor elke skill hoe nuttig de planner de skill vindt met hoe waarschijnlijk de robot de skill hier kan uitvoeren.
    3. Voer de skill met het hoogste product uit.
    4. Zoek na de stap welke feiten van de stap in de scène ontbreken.
    5. Ontbreekt er een feit, probeer de stap dan opnieuw, tot een vast aantal pogingen; mislukt de stap dan nog, vertel het de planner, en de planner kiest een andere stap.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 5 van het recept, en wat het oplevert. Stel dat één poging van een stap 8 van de 10 keer lukt. Met `tries` pogingen mislukt een stap alleen als elke poging mislukt: de kans dat de stap lukt is 1 − 0,2 tot de macht `tries`. Een plan van 10 stappen lukt alleen als elke stap lukt. De cel rekent beide kansen uit voor 1, 2 en 3 pogingen. Voer de cel uit.
    """)
    return


@app.cell
def example_tries():
    _works = 0.8                  # the chance one try of a step works
    for _tries in [1, 2, 3]:
        _step = 1 - (1 - _works) ** _tries
        print(_tries, round(_step, 3), round(_step ** 10, 3))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Met 1 poging lukt een plan van 10 stappen ongeveer 1 van de 10 keer; met 2 pogingen 2 van de 3 keer; met 3 pogingen 92 van de 100 keer. Elke poging is een volledige uitvoering van een skill en kost tijd, en een robot kan alleen opnieuw proberen als de robot ziet dat een stap mislukt is: dat is het werk van succesdetectie.

    Hieronder zet de schuif het aantal pogingen per stap, van 1 tot 6. De gestreepte lijn is de kans dat een plan lukt met 1 poging, voor plannen van 1 tot 20 stappen; de doorgetrokken lijn is dezelfde kans met de pogingen van de schuif.
    """)
    return


@app.cell(hide_code=True)
def explore_tries_cell():
    explore_tries = L.explore("tries", "Pogingen per stap", lambda _v: C.tries_frame(_v, L.lang),
                              start=C.START_TRIES, values=list(C.TRIES), role="",
                              task="Zoek het kleinste aantal pogingen per stap waarmee een plan van 20 stappen minstens 9 van de 10 keer lukt.")
    explore_tries
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Met 3 pogingen lukt een plan van 20 stappen 85 van de 100 keer; met 4 pogingen 97 keer. Elke extra poging vermenigvuldigt de kans dat een stap mislukt met 0,2. In 120 tests in een echte kantoorkeuken maakte SayCan 31% van de taken af en Inner Monologue 60%. Inner Monologue hoorde na elke stap of de stap gelukt was, en wat de camera zag.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_pick_skill():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De skill van SayCan

        `pick_skill(skills, useful, can_do)` krijgt de namen van de skills, `skills`, hoe nuttig de planner elke skill vindt, `useful`, en hoe waarschijnlijk de robot elke skill hier kan uitvoeren, `can_do`. De functie moet de naam geven van de skill met het hoogste product. `for i in range(len(skills))` gaat de skills langs, met `i` als plek in de lijst, en `best` onthoudt de plek van de beste skill tot nu toe, met 0 als begin: bij een gelijke stand blijft de eerste skill staan. Vervang de twee keer `...`: de score van skill `i`, en de naam van de beste skill. De check roept `pick_skill(SKILLS, USEFUL, CAN_DO)` aan, de gemorste drank van de figuur, en probeert vijf andere lijsten skills. De afbeelding tekent je keuze tussen de vier skills bij de gemorste drank.
        """),
        L.task("Vul de twee keer `...` in, zodat `pick_skill` de skill met het hoogste product geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_pick_skill():
    box_pick_skill = L.code_box("pick_skill", lines=8)
    box_pick_skill
    return (box_pick_skill,)


@app.cell(hide_code=True)
def check_pick_skill(box_pick_skill):
    result_pick_skill = L.check("pick_skill", box_pick_skill.value)
    result_pick_skill
    return (result_pick_skill,)


@app.cell(hide_code=True)
def hints_pick_skill():
    L.hints(
        "pick_skill",
        [
            "Stap 2 van het recept. De regel vergelijkt een score met de score van `best`: hoe ontstaat zo'n score?",
            "De score van skill `i` is `useful[i] * can_do[i]`. Aan het eind is `best` een plek in de lijst, en de robot heeft een naam nodig.",
            "`if useful[i] * can_do[i] > useful[best] * can_do[best]:`, en aan het eind `return ___[best]`",
        ],
        why="`useful[i] * can_do[i]` ligt dicht bij 0 voor een skill buiten het bereik van de robot, hoe nuttig de planner de skill ook vindt, en `skills[best]` geeft de naam. Bij de gemorste drank wint `find a sponge` met 0,225.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat ontbreekt

        `missing(expected, scene)` krijgt `expected`, de feiten om waar te maken bij een stap, en `scene`, wat de robot nu ziet, als lijst feiten. De functie moet geven welke feiten van `expected` ontbreken in `scene`, in dezelfde volgorde: succesdetectie. Een lege lijst betekent dat de stap gelukt is. `gaps` begint leeg, en de `for`-regel gaat elk `fact` van `expected` langs; `gaps.append` voegt een feit achteraan toe. Vervang de twee keer `...`: de test voor een ontbrekend feit, en wat er in `gaps` komt. `EXPECT` bevat de feiten van elke stap, en `AFTER` is de scène na een mislukte poging om de plas op te nemen. De check roept `missing(EXPECT["wipe the spill"], AFTER)` aan en probeert vijf andere lijsten feiten. De afbeelding tekent wat je functie vindt na elke poging van een plan in de keuken.
        """),
        L.task("Vul de twee keer `...` in, zodat `missing` de ontbrekende feiten van `expected` geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=8)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "Stap 4 van het recept. Met `in` test Python of een waarde in een lijst staat. Welk woord draait de test om?",
            "`fact not in scene` is waar voor een feit buiten de scène. Dat feit gaat naar `gaps`.",
            "`if fact not in scene:`, met daaronder `gaps.append(___)`",
        ],
        why="`fact not in scene` vindt elk feit van de stap dat ontbreekt, en `gaps.append(fact)` bewaart de ontbrekende feiten op volgorde. Na de poging houdt de robot de spons vast, en toch is de vloer nog niet droog.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_try_step():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Opnieuw proberen

        `try_step(step, do, tries)` krijgt de naam van een stap, `step`, de robot `do`, en het grootste aantal pogingen voor de stap, `tries`. `do(step)` voert de skill uit op de robot en geeft de scène erna. De functie moet geven hoeveel pogingen de stap kostte, of 0 als geen enkele poging lukte. `for attempt in range(1, tries + 1)` telt de pogingen vanaf 1, en `missing` is van de course zelf, net als in oefening 2, met de feiten van elke stap in `EXPECT`. Vervang de twee keer `...`: de `scene` na één poging, en wat de functie teruggeeft als er niets ontbreekt. De gesimuleerde robot `slips_once` staat bij de open la, en de grijper glipt weg bij de eerste keer dat de robot de spons pakt. De check roept `try_step("pick up the sponge", slips_once, 3)` aan en probeert zes andere robots en stappen. De afbeelding tekent een plan van vijf stappen in de keuken, met jouw functie.
        """),
        L.task("Vul de twee keer `...` in, zodat `try_step` geeft hoeveel pogingen de stap kostte."),
    ])
    return


@app.cell(hide_code=True)
def exercise_try_step():
    box_try_step = L.code_box("try_step", lines=8)
    box_try_step
    return (box_try_step,)


@app.cell(hide_code=True)
def check_try_step(box_try_step):
    result_try_step = L.check("try_step", box_try_step.value)
    result_try_step
    return (result_try_step,)


@app.cell(hide_code=True)
def hints_try_step():
    L.hints(
        "try_step",
        [
            "Stap 5 van het recept. Hoe laat je de robot `do` de stap `step` uitvoeren? En welke naam zegt de hoeveelste poging dit is?",
            "`do(step)` voert de skill uit en geeft de scène erna. `attempt` telt de pogingen: 1, 2, 3.",
            "`scene = do(step)`, en als er niets ontbreekt `return ___`",
        ],
        why="`do(step)` geeft de scène na elke poging, en `return attempt` zegt hoeveel pogingen de stap kostte. De spons glipt bij de eerste poging weg en blijft bij de tweede in de grijper: 2.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_no_check():
    mo.md(r"""
    ### Oefening 4. Geen succesdetectie
    """)
    return


@app.cell(hide_code=True)
def choice_no_check_cell():
    choice_no_check = L.choice(
        "no-check",
        question="Een robot voert het plan `go to the drawer`, `pick up the sponge`, `go to the spill`, `wipe the spill` uit, zonder succesdetectie. Bij stap 2 glipt de spons uit de grijper. Wat gebeurt er?",
        options={
            "right": "De robot veegt de plas met een lege grijper",
            "again": "De robot ziet de lege grijper en pakt de spons opnieuw, en het plan lukt alsnog",
            "stop": "De robot stopt bij stap 2, want stap 2 is mislukt",
        },
        correct="right",
        why={
            "right": "Zonder succesdetectie voert de robot elke stap van het plan uit, wat er ook gebeurt: de robot gaat naar de plas, veegt met niets in de grijper, en meldt het plan als klaar. Alleen een robot met een blik op de scène na elke stap ziet dat er iets ontbreekt; zo'n robot probeert het opnieuw of vertelt het de planner. Inner Monologue voegde dat toe aan SayCan.",
            "again": "Waardoor zou de robot na stap 2 naar de grijper kijken?",
            "stop": "Om te stoppen moet de robot weten dat de stap mislukt is: wat vertelt de robot dat?",
        },
    )
    choice_no_check
    return (choice_no_check,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In april 2022 zetten Google en Everyday Robots SayCan online: een language model gaf de skills van een robot een score, en een tweede model schatte of elke skill hier kon lukken. De robot had 551 skills en werd getest op 101 opdrachten. De versie van augustus 2022 gebruikte PaLM, een language model van 540 miljard parameters: 84% van de plannen was goed en 74% werd uitgevoerd, in een keuken gebouwd voor de tests. Zonder de scores van de robot was 67% van de plannen goed. In juli 2022 gaf Inner Monologue de planner terugkoppeling in woorden: of een stap gelukt was, wat de camera zag, en wat een mens zei. In september 2022 kwamen Code as Policies, met plannen geschreven als code, en ProgPrompt: in 70 taken van een gesimuleerd huis maakte ProgPrompt 40% van de taken af, en een eerdere methode zonder de vorm van een programma geen enkele. In maart 2023 stopte Google beelden rechtstreeks in een language model: PaLM-E, met 562 miljard parameters, krijgt beelden als vectoren, net als tokens, en plant daarmee stappen voor een robot. In juli 2023 liet VoxPoser een language model code schrijven om 3D-kaarten te bouwen van waar de grijper heen moet en wat de grijper moet vermijden, voor een planner van bewegingen, zonder extra training. En in september 2025 beschreef Google DeepMind een nieuwe versie van Gemini Robotics-ER als het brein op hoog niveau van een robot: het model maakt plannen van veel stappen, roept tools aan, en geeft een vision-language-action model, Gemini Robotics, voor elke stap een opdracht in woorden.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Een skill voor de planner kan een vision-language-action model zijn, zoals in [Zien, lezen, doen: vision-language-action models](/course/open/rob-vla?lang=nl): de planner zegt wat, de skill zegt hoe. Een plan uitvoeren is de agent loop van [Wat een agent is: een model, tools en een loop](/course/open/agent-idea?lang=nl): de skills zijn de tools, en succesdetectie geeft het resultaat terug. Het domein *Robotica en embodied AI* bouwt hierop verder: in de volgende les, *Eerst bedenken, dan doen: world models voor robots*, voorspelt een robot wat de actions gaan doen, en probeert de robot de actions eerst in gedachten uit.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_no_check, result_missing, result_pick_skill, result_try_step):
    L.wrap_up(result_pick_skill, result_missing, result_try_step, choice_no_check)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
