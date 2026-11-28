# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-tpus-npus. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-tpus-npus", "nl")
    C = L.checks   # de getallen van de eerste TPU, de systolic array van de demo, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl) en [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_matmul():
    quick_matmul = L.choice(
        "quick-matmul",
        question="A heeft vorm (3, 4) en B heeft vorm (4, 2). Hoeveel vermenigvuldigingen kost A @ B?",
        options={
            "six": "6: één voor elk getal van de uitkomst",
            "right": "24: 4 voor elk van de 6 getallen van de uitkomst",
            "twelve": "12: één voor elk getal van A",
            "all": "96: elk getal van A keer elk getal van B, 12 keer 8",
        },
        correct="right",
        why={
            "right": "Elk van de 3 × 2 getallen van de uitkomst is een rij van A keer een kolom van B: 4 vermenigvuldigingen, opgeteld. In deze les doet een chip precies deze vermenigvuldig-optellingen, één per cel bij elke tik van de klok.",
            "six": "De uitkomst heeft 6 getallen, maar elk getal is een rij van A keer een kolom van B. Hoeveel vermenigvuldigingen kost één rij van 4 getallen keer één kolom van 4? Zie [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl).",
            "twelve": "Elk getal van A wordt één keer gebruikt voor elke kolom van B. Hoeveel kolommen heeft B, en hoeveel maakt dat samen? Zie [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl).",
            "all": "Een getal uit rij i van A ontmoet alleen de getallen van B in de bijpassende rij van B: de k van A[i, k] keer B[k, j]. Hoeveel paren zijn dat voor elk getal van de uitkomst? Zie [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl).",
        },
    )
    quick_matmul
    return (quick_matmul,)


@app.cell(hide_code=True)
def quick_check_int8():
    quick_int8 = L.choice(
        "quick-int8",
        question="Een model heeft 1 miljard weights. Hoeveel geheugen nemen de weights in INT8 in?",
        options={
            "four": "Ongeveer 4 GB: vier bytes voor elke weight",
            "eight": "Ongeveer 8 GB: 8 bits voor elke weight",
            "right": "Ongeveer 1 GB: één byte voor elke weight",
            "half": "Ongeveer 0,5 GB, want twee weights in INT8 delen één byte",
        },
        correct="right",
        why={
            "right": "INT8 bewaart elke weight als een geheel getal in 8 bits, één byte, keer één schaal per layer: 1 miljard bytes, een kwart van FP32. De chips van deze les rekenen zelf vaak in INT8.",
            "four": "Vier bytes per weight is FP32. Hoeveel bits krijgt elke weight in INT8, en hoeveel bytes zijn dat? Zie [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl).",
            "eight": "8 bits zijn geen 8 bytes: een byte bevat 8 bits. Hoeveel bytes neemt één weight van 8 bits in? Zie [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl).",
            "half": "Twee weights delen één byte in INT4, met 4 bits per weight. Hoeveel bits krijgt een weight in INT8? Zie [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl).",
        },
    )
    quick_int8
    return (quick_int8,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een neural network trainen en gebruiken is vooral matrixvermenigvuldiging, zoals in [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl). De GPU's van [GPU-generaties: van Volta tot Blackwell](/course/open/sys-gpu-generations?lang=nl) zijn gegroeid uit chips voor games, en gebouwd om veel soorten programma's te draaien. Google, Apple, Amazon en Microsoft ontwerpen daarnaast eigen chips die weinig meer doen dan matrices vermenigvuldigen, in de formaten van [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl). Je telefoon heeft zo'n chip, en je laptop misschien ook. Deze les maakt zo'n chip open: het rooster van cellen in het hart van de chip, hoe snel het rooster kan zijn, en waarom het zo weinig energie nodig heeft.

    **Een voorbeeld uit het dagelijks leven.** Een koksmes snijdt alles in de keuken. Een appelboor doet één ding, in één duw. Een keuken die elke dag duizend klokhuizen uitsteekt legt een appelboor naast het mes, en gooit het mes niet weg.
    """)
    return


@app.cell(hide_code=True)
def predict_faster():
    guess_faster = L.guess(
        "faster",
        question="In 2015 kregen de datacenters van Google de eerste chip die alleen voor neural networks gebouwd is, naast de K80-GPU's van NVIDIA. Hoe snel was de nieuwe chip vergeleken met de K80, op de neural networks die de gebruikers van Google antwoord gaven, denk je?",
        options={
            "same": "Ongeveer even snel: een GPU is al gebouwd voor matrices",
            "twice": "Ongeveer twee keer zo snel",
            "right": "15 tot 30 keer zo snel",
            "thousand": "Ongeveer 1.000 keer zo snel, want de chip doet niets anders dan matrixvermenigvuldigingen",
        },
        reveal="**15 tot 30 keer zo snel, en met 30 tot 80 keer zoveel bewerkingen per watt.** De chip is de TPU, en het idee hieronder laat zien waar het verschil vandaan komt: een rooster van 65.536 cellen die de getallen doorgeven aan de buren, zodat elk getal slechts één keer wordt opgehaald.",
    )
    guess_faster
    return (guess_faster,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een chip voor één taak.** Een CPU draait elk programma, de ene stap na de andere. Een GPU draait duizenden kleine stappen tegelijk. Een **accelerator** is een chip voor één soort werk: de chip doet dat werk sneller of met minder energie dan een CPU of een GPU. Een **ASIC** (application-specific integrated circuit) is een accelerator die tot op de transistor voor één taak is ontworpen: voor ander werk is een ASIC niet te herprogrammeren.

        **De TPU.** De **TPU** (tensor processing unit) is de ASIC die Google in 2015 in de eigen datacenters zette, voor de matrixvermenigvuldigingen van getrainde neural networks. In het hart van de chip ligt een rooster van 256 bij 256 = 65.536 vermenigvuldig-optellers. De cellen rekenen in INT8 op 700 MHz, met 28 MiB geheugen op de chip, bij ongeveer 40 watt als de chip bezig is. Latere TPU's trainen ook, in BF16, en Google koppelt duizenden TPU's aan elkaar tot één machine.

        **De NPU.** Een telefoon of laptop heeft een **NPU** (neural processing unit): een kleine accelerator naast de CPU en de GPU, om neural networks met weinig energie op het apparaat zelf te draaien. Apple heeft sinds de iPhone X van 2017 in elke iPhone een Neural Engine gezet. Sinds mei 2024 mag een Windows-laptop alleen Copilot+ pc heten met een NPU van minstens 40 **TOPS**: 40 × 10<sup>12</sup> bewerkingen per seconde, geteld in INT8. Ook de grote clouds ontwerpen eigen chips: Trainium bij Amazon, Maia bij Microsoft.

        **De systolic array.** In de TPU zit een **systolic array**, net als in veel accelerators sindsdien: een idee van H. T. Kung en Charles Leiserson uit 1978. Het is een rooster van cellen, en elke cel vermenigvuldigt twee getallen en telt het product op bij een totaal dat de cel bijhoudt. De getallen stromen in de maat van een klok door het rooster, zoals bloed bij elke slag van het hart beweegt: de systole. In de versie van deze les komen de getallen van A links binnen en schuiven bij elke tik één cel naar rechts; de getallen van B komen boven binnen en schuiven één cel omlaag. Rij i van A komt i tikken later binnen, en kolom j van B j tikken later, zodat A[i, k] en B[k, j] bij dezelfde tik in cel (i, j) samenkomen. Na 3n − 2 tikken bevat cel (i, j) van een array van n bij n de rij i van A keer de kolom j van B: het matrixproduct. In de eerste TPU blijven de weights in de cellen staan en stromen de totalen omlaag: een variant van hetzelfde idee.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Waarom het energie spaart.** Een getal ophalen kost veel meer dan ermee rekenen. Op een chip van 45 nm kost een vermenigvuldig-optelling van twee getallen van 16 bits ongeveer 0,8 picojoule, en één getal van 16 bits lezen uit DRAM ongeveer 640: 800 keer zoveel. Zonder hergebruik leest elke vermenigvuldig-optelling twee getallen. In een systolic array wordt elk getal één keer gelezen en van cel naar cel doorgegeven, dus wordt het getal onderweg n keer gebruikt. De array doet dezelfde n<sup>3</sup> vermenigvuldig-optellingen met n keer minder leeswerk.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **accelerator** | "ek-SEL-uh-ree-ter" | een chip voor één soort werk, sneller of zuiniger dan een CPU of een GPU | |
        | **ASIC** | "ee-sik" | application-specific integrated circuit: een chip voor één taak, niet te herprogrammeren voor een andere taak | |
        | **TPU** | "tee-pee-joe" | tensor processing unit: de ASIC van Google voor neural networks, met een systolic array in het hart | |
        | **NPU** | "en-pee-joe" | neural processing unit: een kleine accelerator voor neural networks in een telefoon of laptop | |
        | **systolic array** | "sis-TOL-ik uh-REE" | een rooster van cellen die vermenigvuldigen en optellen, waar de getallen per tik één cel doorschuiven | `acc = acc + ...` in elke cel |
        | **TOPS** | "tops" | 10<sup>12</sup> bewerkingen per seconde, meestal geteld in INT8 | `ops / 1e12` |
        """),
        L.watch_out("De piek telt elke cel bij elke tik als bezig. Echt werk houdt zelden elke cel bezig: een matrix is vaak kleiner dan het rooster, of de getallen zijn nog onderweg uit het geheugen. Een chip haalt dus slechts een deel van de piek."),
        L.watch_out("TOPS op een specificatieblad zijn meestal geteld in INT8 of INT4, en de FLOP/s van een GPU vaak in 16 bits. Kijk eerst of beide getallen hetzelfde formaat tellen, en vergelijk dan pas twee chips."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te zien wat een systolic array kan:

    1. Tel de cellen, rijen keer kolommen: elke cel doet bij elke tik één vermenigvuldig-optelling.
    2. Vermenigvuldig met 2 bewerkingen en met het aantal tikken per seconde: dat is de piek.
    3. Laat rij i van A en kolom j van B i en j tikken later binnenkomen, zodat bij elkaar horende getallen in de goede cel samenkomen.
    4. Tel het leeswerk: de array leest elk getal één keer, dus krimpt de energie van het lezen n keer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De cel vermenigvuldigt twee kleine matrices met `@`: het product dat een systolic array moet geven. Daarna telt de cel voor twee matrices van n bij n de vermenigvuldig-optellingen, de gelezen getallen zonder hergebruik, en de getallen die een systolic array leest, voor n = 2, 4 en 256. Voer de cel uit.
    """)
    return


@app.cell
def example_counts():
    import numpy as np

    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    print(A @ B)                                   # het product dat de array moet geven
    for n in (2, 4, 256):
        macs = n ** 3                              # vermenigvuldig-optellingen voor n bij n
        plain = 2 * macs                           # twee getallen per vermenigvuldig-optelling
        array = 2 * n ** 2                         # elk getal één keer gelezen en doorgegeven
        print(n, macs, plain, array, plain / array)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `A @ B` geeft `[[19, 22], [43, 50]]`: 19 is 1 · 5 + 2 · 7, rij 0 van A keer kolom 0 van B. Voor twee matrices van n bij n groeien de vermenigvuldig-optellingen als n<sup>3</sup>, en het lezen zonder hergebruik groeit mee, twee getallen per vermenigvuldig-optelling. De array leest alleen de 2 n<sup>2</sup> getallen van A en B. Het laatste getal is n zelf: een array van 256 bij 256 leest 256 keer minder getallen, 131.072 in plaats van 33.554.432.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_peak():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De piek van een array

        Een systolic array van `rows` bij `cols` cellen doet bij elke tik één vermenigvuldig-optelling per cel: 2 bewerkingen, een vermenigvuldiging en een optelling. De klok geeft `hertz` tikken per seconde. `peak_ops(rows, cols, hertz)` moet de bewerkingen per seconde van de hele array teruggeven als elke cel bezig is: de piek. Vervang de `...`. De check roept `peak_ops(256, 256, 700e6)` aan, voor de eerste TPU: dat moet `9.175e+13` geven, ongeveer 92 TOPS.
        """),
        L.task("Laat `peak_ops` de bewerkingen per seconde van alle cellen samen teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_peak():
    box_peak = L.code_box("peak", lines=3)
    box_peak
    return (box_peak,)


@app.cell(hide_code=True)
def check_peak(box_peak):
    result_peak = L.check("peak", box_peak.value)
    result_peak
    return (result_peak,)


@app.cell(hide_code=True)
def hints_peak():
    L.hints(
        "peak",
        [
            "`rows` keer `cols` is het aantal cellen, en elke cel doet 2 bewerkingen bij elk van de `hertz` tikken per seconde.",
            "256 × 256 = 65.536 cellen, keer 2 is 131.072 bewerkingen per tik, keer 700 miljoen tikken per seconde.",
            "`    return 2 * ___ * hertz`",
        ],
        why="`return 2 * rows * cols * hertz` geeft 91.750.400.000.000 voor de eerste TPU, ongeveer 92 TOPS. Een array van 128 bij 128 cellen op 1,25 GHz haalt 41 TOPS, net voorbij de 40 van een Copilot+ pc.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_systolic():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Een systolic array in NumPy

        `systolic(A, B)` krijgt twee vierkante NumPy-arrays `A` en `B` van `n` bij `n` getallen, met `n = len(A)`, en laat tik voor tik een systolic array van `n` bij `n` cellen lopen. `acc`, `a` en `b` zijn roosters gemaakt met `np.zeros((n, n))`, uit `import numpy as np`: `acc` houdt het totaal van elke cel bij, `a` het getal van A in elke cel, en `b` het getal van B. De loop `for t in range(3 * n - 2)` loopt door de tikken. Bij elke tik schuift elk getal in `a` één cel naar rechts en elk getal in `b` één cel omlaag, en de loop `for i in range(n)` zet de volgende getallen van rij `i` van A en kolom `i` van B aan de randen, `i` tikken later. Vervang de `...` zodat elke cel het product van de twee getallen optelt bij het eigen totaal. De check roept `systolic(np.array([[1, 2], [3, 4]]), np.array([[5, 6], [7, 8]]))` aan: dat moet `[[19, 22], [43, 50]]` geven.
        """),
        L.task("Laat elke cel het product van de getallen in `a` en `b` optellen bij het totaal in `acc`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_systolic():
    box_systolic = L.code_box("systolic", lines=20)
    box_systolic
    return (box_systolic,)


@app.cell(hide_code=True)
def check_systolic(box_systolic):
    result_systolic = L.check("systolic", box_systolic.value)
    result_systolic
    return (result_systolic,)


@app.cell(hide_code=True)
def hints_systolic():
    L.hints(
        "systolic",
        [
            "`acc` houdt de totalen bij, en `a` en `b` bevatten het getal van A en het getal van B in elke cel. In NumPy vermenigvuldigt `*` twee arrays van dezelfde vorm getal voor getal, en `+` telt twee arrays getal voor getal op.",
            "In het voorbeeld krijgt cel (0, 0) bij de eerste tik 1 en 5, als `t` 0 is: 0 + 1 · 5 = 5. Bij de tweede tik krijgt de cel 2 en 7: 5 + 2 · 7 = 19.",
            "`        acc = acc + ___`",
        ],
        why="`acc = acc + a * b` laat elke cel het product van de twee getallen optellen bij het eigen totaal, alle cellen in dezelfde tik. Een cel waar een getal nog 0 is telt 0 op, dus veranderen alleen de cellen waar twee echte getallen samenkomen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_energy():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Lezen kost meer dan rekenen

        In een tabel van Mark Horowitz (2014) kost op een chip van 45 nm een vermenigvuldig-optelling van twee getallen van 16 bits ongeveer 0,8 picojoule, pJ, 10<sup>−12</sup> joule, en één getal van 16 bits lezen uit DRAM ongeveer 640 pJ. `MAC_PJ` en `READ_PJ` bevatten deze twee kosten. `energy_pj(macs, reads)` krijgt een aantal vermenigvuldig-optellingen en een aantal keer lezen, en moet de energie in picojoule teruggeven. Vervang de `...` zodat de functie de energie van alle vermenigvuldig-optellingen optelt bij de energie van al het lezen. Twee matrices van 256 bij 256 kosten 256 ** 3 vermenigvuldig-optellingen, en een systolic array van 256 bij 256 leest elk getal één keer: 2 * 256 ** 2 keer lezen. De check roept `energy_pj(256 ** 3, 2 * 256 ** 2)` aan: dat moet `9.731e+07` geven.
        """),
        L.task("Laat `energy_pj` de energie van de vermenigvuldig-optellingen plus de energie van het lezen teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_energy():
    box_energy = L.code_box("energy", lines=7)
    box_energy
    return (box_energy,)


@app.cell(hide_code=True)
def check_energy(box_energy):
    result_energy = L.check("energy", box_energy.value)
    result_energy
    return (result_energy,)


@app.cell(hide_code=True)
def hints_energy():
    L.hints(
        "energy",
        [
            "Elk van de `macs` vermenigvuldig-optellingen kost `MAC_PJ`, en elk gelezen getal kost `READ_PJ`. Tel de twee energieën op.",
            "Voor de array: 16.777.216 × 0,8 = 13.421.772,8 pJ voor de vermenigvuldig-optellingen, en 131.072 × 640 = 83.886.080 pJ voor het lezen.",
            "`    return macs * MAC_PJ + ___`",
        ],
        why="`return macs * MAC_PJ + reads * READ_PJ` geeft 97.307.852,8 pJ voor de array, ongeveer 97 microjoule. Zonder hergebruik maken twee gelezen getallen per vermenigvuldig-optelling 33.554.432 keer lezen: 21.488.258.252,8 pJ, ongeveer 21 millijoule, 221 keer zoveel.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Een systolic array, tik voor tik

    Twee matrices van 4 bij 4, vermenigvuldigd in een systolic array van 4 bij 4 cellen:

    `A = [[1, 2, 0, 1], [0, 1, 3, 2], [2, 0, 1, 1], [1, 3, 0, 2]]` en `B = [[2, 0, 1, 1], [1, 1, 0, 2], [0, 2, 1, 0], [1, 0, 2, 1]]`

    Het grote getal in elke cel is het totaal. Een gekleurde cel is bezig: in kleine letters staat het paar dat de cel bij deze tik vermenigvuldigt. Links en boven staan de getallen die bij de volgende tik binnenkomen. Kies de tik.
    """)
    return


@app.cell(hide_code=True)
def demo_tick():
    L.explore("tick", "tik", lambda _v: C.frame(_v, L.lang), start=0, values=C.DEMO_TICKS, role="",
              task="Ga van tik 0 naar tik 10: wanneer zijn de meeste cellen tegelijk bezig, en hoeveel?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    De bezige cellen vormen een schuine golf, van linksboven naar rechtsonder. Bij tik 5 en 6 zijn 12 van de 16 cellen tegelijk bezig, en nooit alle 16: de array loopt vol en weer leeg. In 10 tikken hadden de cellen 160 vermenigvuldig-optellingen kunnen doen, en deden er 64: 40%. Een grote array blijft drukker bezig als de volgende matrices direct volgen, zodat de ene golf begint terwijl de andere eindigt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_flex():
    mo.md(r"""
    ### Oefening 4. Wat een TPU niet kan

    De eerste TPU deed 92 TOPS bij ongeveer 40 watt: vele malen meer bewerkingen per watt dan de GPU's en CPU's van toen.
    """)
    return


@app.cell(hide_code=True)
def choice_flex_cell():
    choice_flex = L.choice(
        "flex",
        question="Waarom kan een TPU de CPU en de GPU van een computer niet vervangen?",
        options={
            "right": "De TPU is gebouwd voor matrixvermenigvuldigingen en een paar stappen eromheen, en kan geen andere programma's draaien",
            "int8": "De TPU kan alleen in INT8 rekenen",
            "slow": "De klok van 700 MHz is te traag voor ander werk",
            "watts": "De TPU vraagt te veel stroom voor een computer, want de chip doet 92 biljoen bewerkingen per seconde en elke bewerking kost energie",
        },
        correct="right",
        why={
            "right": "De eerste TPU zit op een kaart in een server, net als een GPU, en krijgt de instructies van de CPU: weights lezen, matrices vermenigvuldigen, een activation function toepassen, uitkomsten terugschrijven. Een programma dat keuzes maakt, bestanden opent of een scherm tekent heeft een CPU nodig. Latere TPU's trainen ook, in BF16, en doen nog steeds alleen het matrixwerk van neural networks.",
            "int8": "De eerste TPU rekende in INT8, en latere TPU's ook in BF16. Zou een TPU in FP32 een browser kunnen draaien?",
            "slow": "700 MHz is traag naast een CPU van 3 GHz, en de TPU maakt dat goed met 65.536 cellen tegelijk. Wat zou een snellere klok de TPU nog steeds niet geven?",
            "watts": "De eerste TPU gebruikte ongeveer 40 watt als de chip bezig was, minder dan veel GPU's. Waarvoor heeft de TPU geen instructies?",
        },
    )
    choice_flex
    return (choice_flex,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** Een systolic array is de matrixvermenigvuldiging van [Een hele batch tegelijk: matrixvermenigvuldiging](/course/open/math-matrix-multiply?lang=nl), uitgevoerd als een golf van vermenigvuldig-optellingen door een rooster van cellen. De GPU's van [GPU-generaties: van Volta tot Blackwell](/course/open/sys-gpu-generations?lang=nl) doen hetzelfde werk met onderdelen die ook andere programma's kunnen draaien, en INT8 en BF16 uit [Hoeveel bits per getal: van FP32 tot INT4](/course/open/sys-bits-per-number?lang=nl) zijn de formaten waarin TPU's en NPU's rekenen. De volgende les is *Wie de chips maakt: de toeleveringsketen en de software eromheen*: de paar bedrijven die zulke chips kunnen maken, en de software die de chips bruikbaar maakt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_flex, result_energy, result_peak, result_systolic):
    L.wrap_up(result_peak, result_systolic, result_energy, choice_flex)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
