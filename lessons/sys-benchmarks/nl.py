# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-benchmarks. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-benchmarks", "nl")
    C = L.checks   # de resultaten van MLPerf, de top tien van de TOP500, de demo, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [GPU-generaties: van Volta tot Blackwell](/course/open/sys-gpu-generations?lang=nl) en [Een abstract, een figuur en een resultatentabel lezen](/course/open/res-figure-and-table?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_flops():
    quick_flops = L.choice(
        "quick-flops",
        question="De V100 uit 2017 doet 125 biljoen FLOP/s met 16-bit getallen, de B200 uit 2024 doet 2.250 biljoen. Hoeveel keer zoveel is dat?",
        options={
            "diff": "2.125 keer: 2.250 min 125",
            "right": "18 keer: 2.250 gedeeld door 125",
            "double": "Ongeveer 2 keer, want elke generatie verdubbelt het aantal",
            "bytes": "Ongeveer 281 keer, de FLOPs per gelezen byte",
        },
        correct="right",
        why={
            "right": "2.250 / 125 = 18. Deze les leest lijsten met hele systemen, niet alleen chips.",
            "diff": "2.125 biljoen is hoeveel meer, een verschil. Hoe vaak past 125 in 2.250? Zie [GPU-generaties: van Volta tot Blackwell](/course/open/sys-gpu-generations?lang=nl).",
            "double": "Van de V100 naar de B200 zijn het drie generaties, en elke generatie gaf meer dan twee keer zoveel. Wat is 2.250 gedeeld door 125? Zie [GPU-generaties: van Volta tot Blackwell](/course/open/sys-gpu-generations?lang=nl).",
            "bytes": "281 is het aantal FLOPs van de B200 in de tijd om één byte uit het geheugen te lezen. Welke twee getallen vergelijkt de vraag? Zie [GPU-generaties: van Volta tot Blackwell](/course/open/sys-gpu-generations?lang=nl).",
        },
    )
    quick_flops
    return (quick_flops,)


@app.cell(hide_code=True)
def quick_check_table():
    quick_table = L.choice(
        "quick-table",
        question="Een resultatentabel zet de 89,5 van Model Y vet als beste score. Y is alleen op de makkelijke helft van de test set gemeten, de andere modellen op de hele test set. Wat doe je?",
        options={
            "right": "Laat Y weg, en vergelijk alleen de rijen met een meting op de hele test set",
            "bold": "Vertrouw op het vet: de auteurs kennen de eigen tabel het best",
            "halve": "Halveer de score van Y, want Y zag de helft van de test set",
            "mean": "Neem het gemiddelde van alle vier de scores, zodat geen rij door geluk wint en de tabel één getal wordt",
        },
        correct="right",
        why={
            "right": "Een tabel vergelijkt rijen met dezelfde meetomstandigheden. Deze les doet hetzelfde met lijsten van computers.",
            "bold": "Vet laat zien wat de auteurs willen laten zien. Zijn alle rijen op dezelfde manier gemeten? Zie [Een abstract, een figuur en een resultatentabel lezen](/course/open/res-figure-and-table?lang=nl).",
            "halve": "Een score op de makkelijke helft is niet twee keer een score op de hele set. Welke rijen zijn op dezelfde manier gemeten? Zie [Een abstract, een figuur en een resultatentabel lezen](/course/open/res-figure-and-table?lang=nl).",
            "mean": "Een gemiddelde mengt de makkelijkere test van Y door het getal van elk model. Welke rijen kun je zonder aanpassing vergelijken? Zie [Een abstract, een figuur en een resultatentabel lezen](/course/open/res-figure-and-table?lang=nl).",
        },
    )
    quick_table
    return (quick_table,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Elke chipmaker noemt de nieuwste chip de snelste, en elk lab zegt de grootste computer te hebben. Zulke claims zijn alleen te vergelijken met een gedeelde test: hetzelfde model getraind tot dezelfde kwaliteit, of dezelfde berekening op elke computer. Deze les leest de drie meest aangehaalde lijsten: MLPerf voor het trainen van modellen, de TOP500 voor supercomputers, en de Green500 voor energie. Elke lijst zegt iets wat klopt, en elke lijst laat iets weg.

    **Een voorbeeld uit het dagelijks leven.** Het brandstofverbruik van een nieuwe auto wordt gemeten op een vaste testrit, zodat twee auto's te vergelijken zijn. Je eigen ritten kunnen meer verbruiken, en een auto zonder test heeft helemaal geen getal. De lijsten in deze les werken net zo.
    """)
    return


@app.cell(hide_code=True)
def predict_speed():
    guess_speed = L.guess(
        "speed",
        question="NVIDIA trainde DeepSeek-V3 (een language model met 671 miljard parameters) in 8,03 minuten tot de kwaliteit van MLPerf, op 1.024 GPU's. Hoeveel keer zo snel ging het op tien keer zoveel GPU's, 10.240, denk je?",
        options={
            "slow": "Ongeveer 1,5 keer",
            "right": "Ongeveer 6 keer",
            "ten": "10 keer",
            "more": "Ongeveer 15 keer: een groter systeem krijgt ook een sneller netwerk",
        },
        reveal="**Ongeveer 6 keer**: 1,38 minuten, 5,8 keer zo snel, in ronde v6.1 van MLPerf van november 2026 (MLCommons en NVIDIA). Tien keer zoveel GPU's maakten de run niet tien keer zo snel: een deel van het werk is niet over meer GPU's te verdelen, en de GPU's wachten op elkaar. Dus deelt deze les door de grootte van een systeem voordat de les resultaten vergelijkt.",
    )
    guess_speed
    return (guess_speed,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **MLPerf.** **MLPerf** is een verzameling benchmarks van MLCommons, een groep van chipmakers, andere bedrijven en universiteiten. In MLPerf Training traint een systeem een vast model, zoals Llama 3.1 8B, tot een vaste kwaliteit, en het resultaat is het aantal minuten dat het duurde: minder is beter. Twee keer per jaar komt er een nieuwe ronde; ronde v6.1 van november 2026 had 250 resultaten op 153 systemen. In de **closed division** traint iedereen hetzelfde model op dezelfde manier, zodat de resultaten te vergelijken zijn; de open division staat veranderingen toe. Elk resultaat noemt het aantal GPU's, van 8 tot meer dan 10.000, en alleen wie zelf resultaten instuurt staat erin.

        **TOP500.** Sinds 1993 zet de **TOP500** twee keer per jaar (in juni en november) de 500 snelste supercomputers op een rij. Elk systeem doet dezelfde test, **HPL**: een enorm stelsel vergelijkingen oplossen met 64-bit getallen. De lijst rangschikt de systemen op Rmax: het aantal FLOP/s dat een systeem op HPL haalt. Een PFLOP/s is 1.000 biljoen FLOP/s. Sinds juni 2026 staat LineShine (in het National Supercomputing Center in Shenzhen, China) bovenaan, met 2.198 PFLOP/s op processoren zonder GPU's. De lijst geeft ook het vermogen van elk systeem tijdens de test, in kW, als de eigenaar dat meldt.

        **Green500.** De **Green500** neemt de systemen van de TOP500 met gemeld vermogen, en zet deze systemen op volgorde van FLOP/s per watt, geschreven als GFLOP/s per watt: miljarden FLOP/s voor elke watt. Een systeem met minder vermogen voor hetzelfde werk klimt. In november 2026 stond KAIROS bovenaan, met 73,28 GFLOP/s per watt; op de TOP500 staat KAIROS op plek 472.

        **Deel door de grootte.** Een groter systeem is eerder klaar, dus is het snelste resultaat vaak gewoon het grootste. Deel door de grootte voordat je twee resultaten vergelijkt: GPU's keer minuten geeft de GPU-uren van een run, en FLOP/s gedeeld door watt geeft het werk per watt.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **MLPerf** | "em-el-perf" | een verzameling benchmarks: hoe lang systemen over het trainen of draaien van vaste modellen tot een vaste kwaliteit doen | `minutes` |
        | **closed division** | "kloozd di-vi-zjun" | het deel van MLPerf waarin iedereen hetzelfde model op dezelfde manier traint | |
        | **TOP500** | "top vijfhonderd" | de 500 snelste supercomputers, twee keer per jaar op een rij gezet naar het aantal FLOP/s op HPL | `rmax` |
        | **HPL** | "haa-pee-el" | de test van de TOP500: een enorm stelsel vergelijkingen, opgelost met 64-bit getallen | |
        | **Green500** | "grien vijfhonderd" | de systemen van de TOP500 met gemeld vermogen, op volgorde van FLOP/s per watt | `per_watt` |
        """),
        L.watch_out("Een lijst laat alleen zien wie meedeed. Veel grote computers voor AI draaien nooit HPL en sturen geen resultaten naar MLPerf, dus kunnen de eigenaren er alles over beweren."),
        L.watch_out("Vergelijk resultaten van MLPerf binnen één ronde: tussen rondes veranderen de benchmarks en de software."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo lees je een lijst met resultaten:

    1. Lees wat de test meet: welk model of welke berekening, welke kwaliteit, welke getallen, en of minder of meer beter is.
    2. Vergelijk alleen rijen uit dezelfde lijst: dezelfde ronde en benchmark, en bij MLPerf de closed division.
    3. Deel door de grootte: GPU's keer minuten geeft GPU-uren, en FLOP/s gedeeld door watt geeft FLOP/s per watt.
    4. Vraag wat de lijst weglaat: de systemen zonder deelname, andere getallen dan 64-bit, en de prijs.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    NVIDIA stuurde in ronde v6.1 drie resultaten in voor DeepSeek-V3: 31,40 minuten op 256 GPU's, 8,03 minuten op 1.024 en 1,38 minuten op 10.240. In het ideale geval maken vier keer zoveel GPU's de run vier keer zo snel. De cel vergelijkt elk resultaat met het resultaat op 256 GPU's: hoeveel keer zoveel GPU's, hoeveel keer zo snel, en welk deel van het ideaal dat is. Voer de cel uit.
    """)
    return


@app.cell
def example_scaling():
    runs = [(256, 31.40), (1024, 8.03), (10240, 1.38)]   # GPU's, minuten
    base_gpus, base_minutes = runs[0]
    for gpus, minutes in runs:
        times_gpus = gpus / base_gpus
        times_faster = base_minutes / minutes
        share = 100 * times_faster / times_gpus
        print(gpus, "GPU's:", times_gpus, "keer de GPU's,",
              round(times_faster, 2), "keer zo snel,", round(share), "% van het ideaal")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Van 256 naar 1.024 GPU's werd de run 3,91 keer zo snel met 4 keer zoveel GPU's: 98% van het ideaal. Met 10.240 GPU's (40 keer zoveel als 256) werd de run 22,75 keer zo snel: 57%. Boven een bepaalde grootte wachten de GPU's een groter deel van de tijd op elkaar, en doet elke GPU minder van het werk. De eerste plek in minuten ging naar het grootste systeem, en dat systeem gebruikte de meeste GPU-tijd.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_hours():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De GPU-uren van een resultaat

        Een resultaat in MLPerf geeft het aantal GPU's en het aantal minuten van de run. `gpu_hours(gpus, minutes)` moet de GPU-uren van de run teruggeven: elk van de `gpus` GPU's telt elke minuut mee, en 60 minuten zijn een uur. Vervang de `...` zodat `hours` de GPU-uren krijgt. De check roept `gpu_hours(128, 14.073931)` aan: het resultaat van Crusoe voor Llama 3.1 8B op 128 MI355X-GPU's in ronde v6.1. Dat moet ongeveer `30.02` geven.
        """),
        L.task("Laat `gpu_hours` de GPU-uren van een run teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_hours():
    box_hours = L.code_box("hours", lines=4)
    box_hours
    return (box_hours,)


@app.cell(hide_code=True)
def check_hours(box_hours):
    result_hours = L.check("hours", box_hours.value)
    result_hours
    return (result_hours,)


@app.cell(hide_code=True)
def hints_hours():
    L.hints(
        "hours",
        [
            "Vermenigvuldig `gpus` met het aantal minuten voor de GPU-minuten, en geef `hours` de GPU-uren. Een uur is langer dan een minuut, dus zijn het er minder.",
            "De 8 GPU's van Crusoe gedurende 78,3 minuten: 8 × 78,3 = 626,7 GPU-minuten, en dat is ongeveer 10,4 GPU-uren.",
            "`    hours = gpus * ___`",
        ],
        why="`hours = gpus * minutes / 60` telt elke minuut van elke GPU, in uren. De 128 GPU's van Crusoe: 30,02 GPU-uren voor 14,1 minuten; de 8 GPU's van AMD: 9,73 GPU-uren voor 72,9 minuten.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_watt():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. FLOP/s per watt

        De lijst `TOP10` van de check bevat de tien snelste systemen van de TOP500 van november 2026, in de volgorde van de lijst. Elk systeem is een dict met `"name"`, `"rmax"` (de Rmax in PFLOP/s) en `"power"` (het aantal kW tijdens de test), zoals de TOP500 deze getallen geeft; de lijst begint met `{"name": "LineShine", "rmax": 2198.4, "power": 42220}`. Eagle (een systeem van Microsoft) meldde geen vermogen, dus is de `"power"` van Eagle `0`. `per_watt(systems)` moet een dict teruggeven met het aantal GFLOP/s per watt van elk systeem met gemeld vermogen, onder de naam van het systeem; `result` begint leeg. Een PFLOP/s is een miljoen GFLOP/s, en een kW is 1.000 watt. Vervang de `...`: zet voor elke `s` in `systems` met een `s["power"]` boven 0 het aantal GFLOP/s per watt in `result` onder `s["name"]`. De check roept `per_watt(TOP10)` aan: LineShine moet ongeveer `52.07` krijgen, net als op de Green500.
        """),
        L.task("Laat `per_watt` elk systeem met gemeld vermogen het aantal GFLOP/s per watt geven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_watt():
    box_watt = L.code_box("watt", lines=6)
    box_watt
    return (box_watt,)


@app.cell(hide_code=True)
def check_watt(box_watt):
    result_watt = L.check("watt", box_watt.value)
    result_watt
    return (result_watt,)


@app.cell(hide_code=True)
def hints_watt():
    L.hints(
        "watt",
        [
            "Eerst een `if`: alleen de systemen `s` met een vermogen boven 0 mogen door. Daaronder één regel met een getal in `result` onder `s[\"name\"]`: de Rmax gedeeld door het vermogen, omgerekend van PFLOP/s per kW naar GFLOP/s per watt.",
            "LineShine: 2.198,4 PFLOP/s op 42.220 kW is 0,05207 PFLOP/s per kW. Een PFLOP/s is een miljoen GFLOP/s en een kW duizend watt: 0,05207 × 1.000.000 / 1.000 = 52,07.",
            "`            result[s[\"name\"]] = ___`",
        ],
        why="`if s[\"power\"] > 0:` met daaronder `result[s[\"name\"]] = 1000 * s[\"rmax\"] / s[\"power\"]` geeft elk systeem met gemeld vermogen het aantal GFLOP/s per watt. Negen van de tien krijgen een getal; Eagle valt weg, net als op de Green500.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_rank():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De plek op de Green500

        De dict `PER_WATT` van de check is wat `per_watt(TOP10)` geeft: de namen van de negen systemen met gemeld vermogen, elk met het aantal GFLOP/s per watt. `green_rank(efficiency, name)` moet de plek van `name` teruggeven als deze systemen op volgorde staan van GFLOP/s per watt, het meeste eerst: 1 plus het aantal systemen met meer GFLOP/s per watt. `rank` begint bij 1, en de loop gaat langs elke naam `other` in `efficiency`. Vervang de `...` door een test: waar als `other` meer per watt doet dan `name`. De check roept `green_rank(PER_WATT, "LineShine")` aan: eerste op de TOP500, maar dat moet `7` geven.
        """),
        L.task("Laat `green_rank` de systemen met meer GFLOP/s per watt tellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rank():
    box_rank = L.code_box("rank", lines=7)
    box_rank
    return (box_rank,)


@app.cell(hide_code=True)
def check_rank(box_rank):
    result_rank = L.check("rank", box_rank.value)
    result_rank
    return (result_rank,)


@app.cell(hide_code=True)
def hints_rank():
    L.hints(
        "rank",
        [
            "`efficiency[name]` is het getal van `name`; het getal van het systeem in de loop vind je op dezelfde manier. De test is waar als dat getal hoger is.",
            "LineShine doet 52,07. HPC7 (65,43), JUPITER Booster (63,32), Alps (61,05), El Capitan (60,94), HPC6 (56,48) en Frontier (54,98) doen meer: zes systemen, dus plek 7.",
            "`        if ___ > efficiency[name]:`",
        ],
        why="`if efficiency[other] > efficiency[name]:` telt de systemen met meer GFLOP/s per watt. Met `>` telt een systeem zichzelf niet mee, en twee systemen met hetzelfde getal delen een plek.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Dezelfde run op meer GPU's

    Crusoe stuurde resultaten in voor Llama 3.1 8B op 8, 16 en 128 MI355X-GPU's: de stippen. De kromme is een eenvoudig model door de stippen: 548 minuten gedeeld door het aantal GPU's, plus 9,8 minuten waar meer GPU's niets aan veranderen. Op de lijn van streepjes zouden twee keer zoveel GPU's de helft van de tijd nodig hebben; het paarse gat toont hoeveel tijd de extra GPU's niet winnen. Onder de grafiek staan de GPU-uren, naast de GPU-uren van 8 GPU's.
    """)
    return


@app.cell(hide_code=True)
def demo_gpus():
    L.explore("gpus", "GPU's", lambda _v: C.frame(_v, L.lang), start=8, values=C.DEMO_VALUES, role="",
              task="Ga van 8 naar 1.024 GPU's: vanaf hoeveel GPU's gebruikt de run meer dan twee keer de GPU-uren van 8 GPU's?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Bij 128 GPU's gebruikt de run 30,0 GPU-uren, bijna drie keer de 10,4 van 8 GPU's: dat heeft Crusoe gemeten. Met 1.024 GPU's zou de run volgens het model ongeveer 10,3 minuten duren, slechts 7,6 keer zo snel als met 8 GPU's, voor 176 GPU-uren. Dus kan een resultaat met veel GPU's eerste zijn in minuten en toch een dure manier om dit model te trainen: lees de minuten voor de snelheid, en de GPU-uren voor het werk.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_hpl():
    mo.md(r"""
    ### Oefening 4. Wat een eerste plek zegt

    LineShine staat sinds juni 2026 bovenaan de TOP500, met processoren zonder GPU's: 2.198 PFLOP/s op HPL, met 64-bit getallen. Een lab wil een language model trainen en leest de lijst.
    """)
    return


@app.cell(hide_code=True)
def choice_hpl_cell():
    choice_hpl = L.choice(
        "hpl",
        question="Wat zegt de eerste plek van LineShine tegen het lab?",
        options={
            "fastest": "Dat LineShine het model het snelst traint, want LineShine is eerste",
            "right": "Weinig: HPL telt FLOP/s met 64-bit getallen, en trainen gebruikt 16-bit getallen of minder bits",
            "nothing": "Helemaal niets: geen echt programma lijkt op de test HPL",
            "energy": "Dat LineShine ook het meest per watt doet, want de snelste systemen zijn altijd het zuinigst met energie",
        },
        correct="right",
        why={
            "right": "HPL meet rekenwerk met 64-bit getallen, zoals wetenschappelijke simulaties nodig hebben. Trainen gebeurt met 16-bit getallen of minder bits, en daarbij doet een GPU vele keren zoveel FLOP/s als met 64-bit getallen. Voor trainen is MLPerf de lijst om te lezen, want MLPerf traint echte modellen.",
            "fastest": "Eerste op HPL betekent de meeste 64-bit FLOP/s op één test. Welke getallen gebruikt trainen?",
            "nothing": "HPL is een echte berekening, en wetenschappelijke programma's doen vergelijkbaar werk met 64-bit getallen. Wat laat HPL weg voor trainen?",
            "energy": "Kijk naar je plaatje bij Oefening 3. Waar staat LineShine per watt?",
        },
    )
    choice_hpl
    return (choice_hpl,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [GPU-generaties: van Volta tot Blackwell](/course/open/sys-gpu-generations?lang=nl) vergeleek chips op de datasheets; MLPerf, de TOP500 en de Green500 vergelijken hele systemen op een vaste test. Net als in [Een abstract, een figuur en een resultatentabel lezen](/course/open/res-figure-and-table?lang=nl) zijn alleen rijen met dezelfde meetomstandigheden te vergelijken, en je deelt eerst door de grootte: GPU-uren bij MLPerf, FLOP/s per watt bij de TOP500. De volgende les is *Hoeveel energie kost één antwoord?*: van de energie van een hele run naar de energie van één antwoord van een model.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_hpl, result_hours, result_rank, result_watt):
    L.wrap_up(result_hours, result_watt, result_rank, choice_hpl)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
