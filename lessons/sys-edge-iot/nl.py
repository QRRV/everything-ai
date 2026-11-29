# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les sys-edge-iot. Route: course/route/lessen/systemen.yaml. Checks, de demo en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-edge-iot", "nl")
    C = L.checks   # de verzonnen sensor en plekken, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Batch, online, streaming of op het apparaat](/course/open/sys-deployment-patterns?lang=nl) en [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_pattern():
    quick_pattern = L.choice(
        "quick-pattern",
        question="Een fietsdeelbedrijf rekent elke nacht uit hoeveel fietsen elk station de volgende dag nodig heeft, en slaat de getallen op. Welke manier om een model in gebruik te nemen is dit?",
        options={
            "online": "Online inference: een voorspelling op het moment dat er een verzoek komt",
            "right": "Batch inference: voorspellingen die vooraf gemaakt en opgeslagen worden",
            "stream": "Streaming inference: een voorspelling na elke verhuring, uit een telling in een tijdvenster",
            "device": "Op het apparaat: het model draait op de telefoon van elke gebruiker",
        },
        correct="right",
        why={
            "right": "De voorspellingen worden vooraf gemaakt voor elk station, één keer per nacht, en opgeslagen tot iemand de getallen nodig heeft. In deze les komt het apparaat terug als één van drie plekken waar een model kan draaien.",
            "online": "Online inference wacht op een verzoek en beantwoordt het meteen. Wanneer worden deze getallen gemaakt? Zie [Batch, online, streaming of op het apparaat](/course/open/sys-deployment-patterns?lang=nl).",
            "stream": "Streaming inference maakt een voorspelling na elke gebeurtenis, zonder op de nacht te wachten. Wanneer worden deze getallen gemaakt? Zie [Batch, online, streaming of op het apparaat](/course/open/sys-deployment-patterns?lang=nl).",
            "device": "Hier draait het model op de computers van het bedrijf, niet op de telefoons van de gebruikers. Wanneer maakt het model de voorspellingen? Zie [Batch, online, streaming of op het apparaat](/course/open/sys-deployment-patterns?lang=nl).",
        },
    )
    quick_pattern
    return (quick_pattern,)


@app.cell(hide_code=True)
def quick_check_batch():
    quick_batch = L.choice(
        "quick-batch",
        question="Een GPU bedient één gebruiker tegelijk. Voortaan bedient de GPU 16 gebruikers tegelijk in een batch. Wat gebeurt er met de kosten per token, en met elk antwoord?",
        options={
            "right": "De kosten per token dalen, en elk antwoord komt iets later",
            "both": "Allebei beter: goedkopere tokens en snellere antwoorden",
            "rises": "De kosten per token stijgen, want de GPU doet 16 keer zoveel werk",
            "same": "Er verandert niets: één gebruiker hield de GPU al bezig, dus voegt een batch alleen een rij toe",
        },
        correct="right",
        why={
            "right": "Eén stap leest de weights één keer en geeft elke gebruiker in de batch een token, dus delen 16 gebruikers het GPU-uur; elke stap duurt iets langer. Aan de edge kost een antwoord in deze les niets per keer, maar zijn geheugen en energie schaars.",
            "both": "Een batch maakt elke stap iets langer. Wat gebeurt er met het wachten op elk antwoord? Zie [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).",
            "rises": "De GPU leest de weights één keer voor de hele batch. Hoeveel tokens geeft één stap dan? Zie [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).",
            "same": "Met één gebruiker staat de GPU het grootste deel van de tijd stil. Wat doet een batch met de stilstand? Zie [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl).",
        },
    )
    quick_batch
    return (quick_batch,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een waterschap heeft 40 pompen in gemalen ver buiten de stad. Een sensor op elke pomp meet 1.000 keer per seconde de trillingen: een versleten lager is daarin dagen te zien voordat de pomp kapotgaat. Waar moet het model draaien dat dit opmerkt? Elke meting naar de cloud sturen kost veel data over een mobiele verbinding, en een sensor op een batterij gebruikt de meeste energie voor de radio. Draait het model op de sensor zelf, dan gaat alleen het antwoord weg; wel heeft de sensor heel weinig geheugen. Deze les weegt de drie plekken af waar een model kan draaien, en rekent uit wanneer het versturen van de metingen meer kost dan alleen het antwoord versturen.

    **Een voorbeeld uit het dagelijks leven.** Een slimme speaker luistert de hele dag naar het wekwoord, de naam waarop het apparaat reageert. Dat kleine model draait op de speaker zelf: pas na het wekwoord stuurt de speaker wat volgt naar de cloud, waar een groot model de vraag uitzoekt. De rest van het geluid van de dag blijft in de kamer, en de speaker verstuurt een paar seconden per dag in plaats van 24 uur.
    """)
    return


@app.cell(hide_code=True)
def predict_battery():
    guess_battery = L.guess(
        "battery",
        question="Een sensor op een batterij meet een pomp 1.000 keer per seconde. De sensor kan elke meting versturen, of een klein model draaien en alleen het antwoord versturen, 1 byte per seconde. Hoeveel langer gaat de batterij mee met het model, denk je?",
        options={
            "same": "Ongeveer even lang: versturen kost weinig energie naast het meten",
            "twice": "Ongeveer twee keer zo lang",
            "ten": "Ongeveer 10 keer zo lang",
            "right": "Ongeveer 75 keer zo lang",
        },
        reveal="**Ongeveer 75 keer zo lang**: alle 172,8 MB van een dag versturen kost de radio van de verzonnen sensor 1.728 J per dag, en de batterij van 20.000 J gaat 11,4 dagen mee. Het model kost 2 J per dag, en de antwoorden 0,86 J: de batterij gaat 874,7 dagen mee, zo'n 2,4 jaar. Je rekent beide getallen uit in oefening 1 en 2.",
    )
    guess_battery
    return (guess_battery,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Drie plekken.** Het **internet of things** is de naam voor alledaagse apparaten met sensoren en een netwerkverbinding: meters, thermostaten, machines, camera's boven een productielijn. De data van deze apparaten kan op drie plekken verwerkt worden. Op het apparaat zelf. Op een **edge gateway**: een kleine computer in de buurt van de apparaten, zoals een kastje in het gemaal waar de sensoren over een korte radioverbinding naartoe sturen. Of in de cloud: grote computers ver weg, gehuurd via internet. Data verwerken dicht bij de plek waar de data ontstaat, op het apparaat of op de gateway, heet **edge computing**. Ook een model op de eigen telefoon of laptop van de gebruiker is edge computing: het laatste patroon uit [Batch, online, streaming of op het apparaat](/course/open/sys-deployment-patterns?lang=nl), dat on-device AI heet.

        Het plaatje toont de verzonnen sensor van deze les, op de pomp. Met het model in de cloud reist elke meting naar de gateway en verder naar de cloud; met het model op de sensor gaan alleen de antwoorden mee.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Data.** Een sensor maakt per seconde zoveel bytes als het aantal metingen per seconde keer de bytes van elke meting, en een dag heeft 86.400 seconden. Een megabyte (MB) is 1.000.000 bytes:
        """),
        L.formula(r"\text{MB per dag} = \frac{\text{metingen per seconde} \times \text{bytes per meting} \times 86.400}{1.000.000}"),
        mo.md(r"""
        De sensor van de pomp: 1.000 × 2 × 86.400 bytes, 172,8 MB per dag. Het antwoord van het model is 1 byte per seconde: 0,0864 MB per dag.

        **Energie.** Energie tel je in joules (J). De batterij van de verzonnen sensor bevat 20.000 J, ongeveer zoveel als twee oplaadbare AA-batterijen. De radio heeft 10 J nodig voor elke verstuurde MB; meten en wakker blijven kost 20 J per dag, en het model van de pomp draaien kost 2 J per dag. De batterij gaat mee:
        """),
        L.formula(r"\text{batterijdagen} = \frac{\text{joules in de batterij}}{\text{joules per dag}}"),
        mo.md(r"""
        **Waar het model draait.** Een model kan alleen draaien waar het in het geheugen past, en is alleen nuttig waar het antwoord op tijd komt: heen en terug naar de plek, plus het rekenwerk. Kies de dichtstbijzijnde plek waar beide kloppen, want dan reist de data het minst:

        | Plek | Geheugen voor een model | Heen en terug | Rekenwerk per MB model | Wat het gebouw uit gaat |
        |---|---|---|---|---|
        | sensor | 0,25 MB | niets | 100 ms | alleen de antwoorden |
        | edge gateway | 4.000 MB | 5 ms | 1 ms | alleen de antwoorden |
        | cloud | 80.000 MB | 80 ms | 0,05 ms | elke meting |

        Een model van 20 MB is te groot voor de sensor; op de gateway antwoordt het model in 5 + 20 × 1 = 25 ms, in de cloud in 80 + 20 × 0,05 = 81 ms.

        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **edge computing** | "EDZJ kom-PJOE-ting" | data verwerken dicht bij de plek waar de data ontstaat, op het apparaat zelf of op een gateway in de buurt, in plaats van alles naar de cloud te sturen | `"sensor"`, `"gateway"` |
        | **internet of things** | "IN-ter-net of THINGS" | alledaagse apparaten met sensoren en een netwerkverbinding, zoals meters, thermostaten en machines | `raw_megabytes(1000, 2)` |
        | **edge gateway** | "EDZJ GEET-wee" | een kleine computer in de buurt van de apparaten, waar de data samenkomt en waar een model op kan draaien voordat er iets naar de cloud gaat | `"gateway"` |
        """),
        L.watch_out("De sensor, de batterij en de drie plekken zijn verzonnen, met getallen van een realistische grootte. Een echte radio, batterij en netwerk verschillen per apparaat: zoek de getallen van je eigen apparaten op voordat je kiest."),
        L.watch_out("Een model op een apparaat is lastig bij te werken: een nieuwe versie moet elk apparaat bereiken, en een apparaat zonder netwerk houdt de oude. In de cloud is een nieuwe versie in één keer bij alle gebruikers."),
        L.watch_out("Gaan alleen de antwoorden weg, dan zijn de metingen verdwenen: wie later een beter model wil trainen, heeft geen data. Veel systemen bewaren een beetje, zoals één minuut per uur, of de momenten waarop het model twijfelde."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om te kiezen waar een model draait, en te zien wat dat kost:

    1. Reken uit hoeveel data de sensor per dag maakt: de metingen per seconde, keer de bytes van elke meting, keer 86.400 seconden, in MB.
    2. Reken uit hoe lang de batterij meegaat als de sensor alles verstuurt: de joules in de batterij, gedeeld door de joules van een dag, van de radio en van de rest.
    3. Doe hetzelfde als de sensor alleen de antwoorden van het model verstuurt, met de energie van het model bij de rest opgeteld.
    4. Kijk voor elke plek, van het apparaat tot de cloud: past het model in het geheugen, en komt het antwoord op tijd, heen en terug plus het rekenwerk?
    5. Neem de dichtstbijzijnde plek waar beide kloppen; is er geen, maak het model dan kleiner of geef het antwoord meer tijd. Weeg ook mee wat het gebouw uit gaat.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Een thermometer meet één keer per seconde, 2 bytes per meting, en verstuurt elke meting. Hoeveel maakt de thermometer op een dag, en hoe lang gaat de batterij van de verzonnen sensor mee? En passen modellen van 0,1 MB en 20 MB in de 0,25 MB van de sensor? `round(x, 1)` rondt een getal af op 1 decimaal. Voer de cel uit.
    """)
    return


@app.cell
def example_thermometer():
    seconds_per_day = 24 * 60 * 60                  # 86.400 seconden in een dag
    megabytes = 1 * 2 * seconds_per_day / 1000000   # 1 meting per seconde, 2 bytes per meting
    print("thermometer:", megabytes, "MB per dag")
    print("batterijdagen, alles versturen:", round(20000 / (megabytes * 10 + 20), 1))
    for model_mb in [0.1, 20]:
        print(model_mb, "MB past op de sensor:", model_mb <= 0.25)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De thermometer maakt maar 0,1728 MB per dag: alles versturen kost de radio 1,7 J per dag, en de batterij gaat 920,5 dagen mee, langer dan de 874,7 dagen van de sensor van de pomp met het model. Bij een sensor die zo weinig meet levert een model niets op. Een model van 0,1 MB past in de 0,25 MB van de sensor; een model van 20 MB past niet, en moet op de gateway of in de cloud draaien.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_raw():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Megabytes per dag

        `raw_megabytes(samples_per_second, bytes_per_sample)` krijgt hoeveel metingen een sensor per seconde maakt, en hoeveel bytes elke meting inneemt. De functie moet teruggeven hoeveel MB de sensor op een dag maakt. `bytes_per_second = samples_per_second * bytes_per_sample` zijn de bytes van één seconde, en `seconds_per_day` de seconden van een dag, `24 * 60 * 60`. Vervang de `...` zodat de functie de MB van een dag teruggeeft; een MB is 1.000.000 bytes. De check roept `raw_megabytes(1000, 2)` aan, de sensor van de pomp, wat `172.8` moet geven, en probeert andere sensoren.
        """),
        L.task("Geef terug hoeveel MB de sensor op een dag maakt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_raw():
    box_raw = L.code_box("raw", lines=5)
    box_raw
    return (box_raw,)


@app.cell(hide_code=True)
def check_raw(box_raw):
    result_raw = L.check("raw", box_raw.value)
    result_raw
    return (result_raw,)


@app.cell(hide_code=True)
def hints_raw():
    L.hints(
        "raw",
        [
            "Stap 1 van het recept: de bytes van een dag zijn de bytes van één seconde keer de seconden van een dag. `bytes_per_second` en `seconds_per_day` staan klaar; delen door 1000000 maakt van bytes MB.",
            "Maakt een sensor 50 bytes per seconde, dan maakt de sensor 50 × 86.400 = 4.320.000 bytes per dag: 4,32 MB.",
            "`    return ___ / 1000000`",
        ],
        why="`return bytes_per_second * seconds_per_day / 1000000`. De sensor van de pomp maakt 2.000 bytes per seconde, 172.800.000 bytes per dag: 172,8 MB.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_battery():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Batterijdagen

        `battery_days(battery_j, mb_per_day, j_per_mb, other_j_per_day)` krijgt de joules in de batterij, de MB die de sensor per dag verstuurt, de joules van de radio voor één MB, en de joules van al het andere op een dag. De functie moet teruggeven hoeveel dagen de batterij meegaat. `radio_j = mb_per_day * j_per_mb` zijn de joules van de radio op een dag. Vervang de `...` zodat de functie de batterij deelt door alle joules van een dag. De check roept `battery_days(20000, 172.8, 10, 20)` aan, de pompsensor die alles verstuurt, wat `11.4416476` moet geven, en probeert de sensor die alleen de antwoorden verstuurt.
        """),
        L.task("Deel de batterij door alle joules van een dag."),
    ])
    return


@app.cell(hide_code=True)
def exercise_battery():
    box_battery = L.code_box("battery", lines=4)
    box_battery
    return (box_battery,)


@app.cell(hide_code=True)
def check_battery(box_battery):
    result_battery = L.check("battery", box_battery.value)
    result_battery
    return (result_battery,)


@app.cell(hide_code=True)
def hints_battery():
    L.hints(
        "battery",
        [
            "Stap 2 van het recept: een dag kost de joules van de radio, `radio_j`, plus de joules van al het andere, `other_j_per_day`. De batterij `battery_j` gaat zoveel dagen mee als dat totaal erin past. Python deelt eerst en telt pas daarna op, dus moet het totaal tussen haakjes.",
            "Een batterij van 1.000 J, met 5 J per dag voor de radio en 5 J voor de rest: 10 J per dag, dus 100 dagen.",
            "`    return battery_j / ___`",
        ],
        why="`return battery_j / (radio_j + other_j_per_day)`. Alles versturen kost 172,8 × 10 = 1.728 J per dag, plus 20: de 20.000 J gaan 11,4 dagen mee. Alleen de antwoorden versturen kost 0,864 J per dag, plus 22 met het model: 874,7 dagen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De dichtstbijzijnde plek

        `closest_place(model_mb, deadline_ms, names, memory_mb, answer_ms)` krijgt de grootte van een model in MB, hoeveel ms het antwoord mag duren, en drie lijsten, van de dichtstbijzijnde plek tot de verste: de namen van de plekken, het geheugen van elke plek in MB, en de ms van een antwoord op elke plek, heen en terug plus het rekenwerk. De functie moet de naam teruggeven van de dichtstbijzijnde plek waar het model past en het antwoord op tijd komt, of `"nowhere"`. De loop `for k in range(len(names))` gaat van de dichtstbijzijnde plek naar de verste, en `return names[k]` stopt bij de eerste plek die voldoet. Vervang de `...` door de test van plek `k`. De check roept `closest_place(40, 5000, ["sensor", "gateway", "cloud"], [0.25, 4000, 80000], [4000, 45, 82])` aan, wat `"gateway"` moet geven, en probeert andere modellen en plekken.
        """),
        L.task("Maak de test waar als het model past en het antwoord op tijd komt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=6)
    box_place
    return (box_place,)


@app.cell(hide_code=True)
def check_place(box_place):
    result_place = L.check("place", box_place.value)
    result_place
    return (result_place,)


@app.cell(hide_code=True)
def hints_place():
    L.hints(
        "place",
        [
            "Stap 4 en 5 van het recept: plek `k` voldoet als het model in het geheugen past, `model_mb <= memory_mb[k]`, en het antwoord, `answer_ms[k]`, hoogstens `deadline_ms` duurt. Beide moeten kloppen, en `and` is alleen waar als beide waar zijn.",
            "Een model van 20 MB dat binnen 50 ms moet antwoorden: de sensor heeft 0,25 MB, te weinig; de gateway heeft 4.000 MB en antwoordt in 25 ms, dus voldoet de gateway, en is de cloud niet nodig.",
            "`        if model_mb <= memory_mb[k] and ___:`",
        ],
        why="`if model_mb <= memory_mb[k] and answer_ms[k] <= deadline_ms:`. Het model van 40 MB past niet in de 0,25 MB van de sensor; de gateway heeft ruimte, en antwoordt in 45 ms, ruim binnen 5.000 ms.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Waar het model draait

    De demo zet een sensor net als op de pomp, met 2 bytes per meting, in een gebouw met een edge gateway, en de cloud daarbuiten. Voor elke plek toont de demo of het model past, hoe lang een antwoord duurt, hoeveel dagen de batterij van de sensor meegaat, hoeveel MB per dag naar internet gaat, en of de metingen het gebouw uit gaan. Het kader geeft de dichtstbijzijnde plek waar het model past en op tijd antwoordt, zoals in oefening 3. Draait het model op de gateway of in de cloud, dan verstuurt de sensor elke meting over de radio. Een streepje betekent dat het model daar niet past.
    """)
    return


@app.cell(hide_code=True)
def demo_form():
    demo_rate = mo.ui.slider(steps=[1, 10, 100, 1000, 16000], value=1000, label="Metingen per seconde", show_value=True)
    demo_model = mo.ui.slider(steps=[0.1, 0.2, 1, 20, 500, 16000], value=0.1, label="Model in MB", show_value=True)
    demo_deadline = mo.ui.slider(steps=[10, 50, 200, 1000, 5000], value=1000, label="Antwoord binnen ms", show_value=True)
    mo.vstack([
        demo_rate,
        demo_model,
        demo_deadline,
        L.task("Begin bij de pomp: 1.000 metingen per seconde, een model van 0,1 MB, en een antwoord binnen 1.000 ms. Maak het model daarna 20 MB: waar draait het model nu, en wat gebeurt er met de batterij? Vraag om een antwoord binnen 10 ms. Probeer een model van 16.000 MB, en 1 meting per seconde."),
    ])
    return demo_deadline, demo_model, demo_rate


@app.cell(hide_code=True)
def demo_picture(demo_deadline, demo_model, demo_rate):
    mo.Html(C.demo_picture(demo_rate.value, demo_model.value, demo_deadline.value, L.lang))
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Met de 1.000 metingen per seconde van de pomp en een model van 0,1 MB draait het model op de sensor zelf: de batterij gaat 875 dagen mee, en er gaat 0,09 MB per dag naar internet. Met een model van 20 MB is de sensor te klein, en antwoordt de gateway in 25 ms: alleen antwoorden gaan het gebouw uit, en toch gaat de batterij nu 11,4 dagen mee, want de sensor stuurt nu elke meting naar de gateway. Vraag je om een antwoord binnen 10 ms, dan voldoet geen enkele plek. Een model van 16.000 MB past alleen in de cloud, de cloud antwoordt in 880 ms, en dan gaat er 172,8 MB per dag het gebouw uit. Bij 1 meting per seconde gaat de batterij langer mee zonder model op de sensor: 920 dagen tegen 875. Met het model op de gateway maakt een microfoon met 16.000 metingen per seconde de batterij in 0,72 dagen leeg.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_where():
    mo.md(r"""
    ### Oefening 4. Waar het model van de thermostaat draait

    Een thermostaat moet leren wanneer er gestookt moet worden. Het model heeft 30 MB nodig; de thermostaat heeft 0,5 MB geheugen, en een slimme centrale in hetzelfde huis verzamelt de data van de thermostaat en de meters, en heeft 2.000 MB. De bewoners willen niet dat de data het huis uit gaat, en de internetverbinding valt soms weg.
    """)
    return


@app.cell(hide_code=True)
def choice_where_cell():
    choice_where = L.choice(
        "where",
        question="Waar moet het model draaien?",
        options={
            "cloud": "In de cloud: het meeste geheugen, en altijd het nieuwste model",
            "device": "Op de thermostaat: de data blijft het dichtst bij de plek waar de data ontstaat",
            "right": "Op de slimme centrale: het model past, en de data blijft in huis",
            "none": "Nergens: een model in een huis werkt niet zonder een GPU of de cloud erachter, want het rekenwerk is te zwaar",
        },
        correct="right",
        why={
            "right": "De slimme centrale is de edge gateway van het huis: het model van 30 MB past in de 2.000 MB, de data blijft in huis, en de verwarming blijft werken als internet wegvalt.",
            "cloud": "De cloud heeft ruimte. Wel zou de data het huis uit gaan, en de verwarming zou stoppen als internet wegvalt. Welke plek heeft ruimte voor het model en houdt de data in huis?",
            "device": "0,5 MB is te weinig voor een model van 30 MB. Welke plek in de buurt heeft er ruimte voor?",
            "none": "Een model van 30 MB draait op een kleine computer, zonder GPU. Welke plek in het huis heeft er ruimte voor?",
        },
    )
    choice_where
    return (choice_where,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Batch, online, streaming of op het apparaat](/course/open/sys-deployment-patterns?lang=nl) noemde het apparaat als één van vier manieren om een model in gebruik te nemen; deze les woog het apparaat af tegen de gateway en de cloud. [Snel of goedkoop: de latency en de kosten van een antwoord](/course/open/sys-latency-and-cost?lang=nl) telde de kosten van een antwoord op een GPU in de cloud; aan de edge kost een antwoord niets per keer, maar zijn geheugen en energie schaars. De volgende les is *Eén bestand voor elke runtime: ONNX*: hoe een model dat in PyTorch getraind is op een gateway of een telefoon komt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_where, result_battery, result_place, result_raw):
    L.wrap_up(result_raw, result_battery, result_place, choice_where)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
