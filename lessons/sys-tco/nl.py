# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-tco. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-tco", "nl")
    C = L.checks   # de server van de les, de cloudprijzen, de demo en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Wat compute kost in de cloud](/course/open/sys-cloud-costs?lang=nl) en [De energie van je eigen run meten](/course/open/sys-measure-energy?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_reserved():
    quick_reserved = L.choice(
        "quick-reserved",
        question="Een reserved instance kost 2,40 dollar per uur in plaats van 4,00 bij on demand, 40% minder, maar je betaalt elk uur van het jaar, gebruikt of niet. Vanaf welk deel van de uren loont reserved?",
        options={
            "discount": "40%: even groot als de korting",
            "right": "60%: on demand kost dan 0,6 × 4,00 = 2,40 per uur van het jaar",
            "always": "100%: alleen als de instance elk uur draait",
            "fifth": "20%: elk gebruikt uur bespaart 1,60 dollar, dus betaalt een vijfde van de uren het hele jaar al terug",
        },
        correct="right",
        why={
            "right": "Bij gebruik in 60% van de uren kost on demand 0,6 × 4,00 = 2,40 dollar per uur van het jaar: evenveel als reserved. Bij meer gebruik is reserved goedkoper. Deze les stelt dezelfde vraag over een gekochte GPU.",
            "discount": "Bij 40% van de uren kost on demand 0,4 × 4,00 = 1,60 dollar per uur van het jaar. Is dat meer of minder dan 2,40? Zie [Wat compute kost in de cloud](/course/open/sys-cloud-costs?lang=nl).",
            "always": "Bij 100% bespaart reserved 40% van elk uur. Waar begint de besparing? Zie [Wat compute kost in de cloud](/course/open/sys-cloud-costs?lang=nl).",
            "fifth": "Ook de uren zonder gebruik kosten elk 2,40 dollar. Wat kost on demand per uur van het jaar bij 20%? Zie [Wat compute kost in de cloud](/course/open/sys-cloud-costs?lang=nl).",
        },
    )
    quick_reserved
    return (quick_reserved,)


@app.cell(hide_code=True)
def quick_check_kwh():
    quick_kwh = L.choice(
        "quick-kwh",
        question="Een server trekt een hele dag 8 kW. Hoeveel kilowattuur gebruikt de server?",
        options={
            "same": "8 kWh: kilowatt en kilowattuur zijn hetzelfde",
            "seconds": "691.200 kWh: 8 kW keer de 86.400 seconden van een dag",
            "right": "192 kWh: 8 kilowatt in elk van de 24 uur van de dag",
            "spread": "0,33 kWh: 8 gedeeld door 24 uur, want het vermogen wordt over de dag verdeeld",
        },
        correct="right",
        why={
            "right": "Kilowattuur is kilowatt keer uren: 8 × 24 = 192 kWh. Deze les rekent een jaar daarvan om naar dollars.",
            "same": "Een kilowatt is vermogen, een kilowattuur is energie: vermogen gedurende een tijd. Hoeveel uur trekt de server 8 kW? Zie [De energie van je eigen run meten](/course/open/sys-measure-energy?lang=nl).",
            "seconds": "Watt keer seconden geeft joule. Welke tijdseenheid hoort bij kilowattuur? Zie [De energie van je eigen run meten](/course/open/sys-measure-energy?lang=nl).",
            "spread": "De server trekt in elk uur 8 kW, niet 8 kW in totaal. Vermenigvuldig je met het aantal uren, of deel je erdoor? Zie [De energie van je eigen run meten](/course/open/sys-measure-energy?lang=nl).",
        },
    )
    quick_kwh
    return (quick_kwh,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Vroeg of laat vraagt een team dat veel traint zich af: blijven we GPU's huren, of kopen we eigen GPU's? De prijs van een GPU is maar het begin van het antwoord. Een GPU trekt stroom en moet gekoeld worden. Verder vraagt een GPU een plek in een datacenter en mensen om de boel draaiende te houden, en na een paar jaar doen nieuwere GPU's hetzelfde werk sneller. Deze les telt dat allemaal op en verdeelt het over de uren waarin de GPU echt rekent, zodat je het naast een cloudprijs kunt leggen.

    **Een voorbeeld uit het dagelijks leven.** Een auto kost meer dan de aankoopprijs: brandstof, verzekering, reparaties en de waarde die elk jaar wegzakt. Gebruik je de auto een paar keer per jaar, dan betaal je veel per rit, en was een taxi goedkoper geweest; rijd je elke dag, dan betaal je weinig per rit.
    """)
    return


@app.cell(hide_code=True)
def predict_busy():
    guess_busy = L.guess(
        "busy",
        question="Over vijf jaar kost de server van deze les 1,38 dollar per GPU-uur als de GPU's in elk uur rekenen. Wat kost één uur rekenen als de GPU's maar in 30% van de uren rekenen, denk je?",
        options={
            "same": "Ongeveer 1,38 dollar: de kosten blijven gelijk",
            "more": "Ongeveer 1,79 dollar: 30% meer",
            "right": "Ongeveer 4,59 dollar: meer dan drie keer zoveel",
            "less": "Ongeveer 0,41 dollar: 30% van 1,38, want de GPU's rekenen maar in 30% van de uren",
        },
        reveal="**Ongeveer 4,59 dollar**: dezelfde kosten, over minder uren rekenen, dus 1,38 gedeeld door 0,3. Dat is meer dan een GPU on demand huren voor de verzonnen 4,00 dollar van [Wat compute kost in de cloud](/course/open/sys-cloud-costs?lang=nl). Ook een wachtende GPU kost geld.",
    )
    guess_busy
    return (guess_busy,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Meer dan de prijs.** Na de aankoop blijft een gekochte GPU geld kosten: de stroom voor de GPU en voor de koeling eromheen, de plek in een datacenter, een onderhoudscontract met de maker, en de mensen die de boel draaiende houden. De **total cost of ownership** (TCO) is alles samen, over de jaren dat je de GPU gebruikt. De server van deze les is verzonnen, maar heeft een realistische omvang: 8 GPU's voor 240.000 dollar. De server trekt gemiddeld 8 kW, in een datacenter met een PUE van 1,5, tegen 0,10 dollar per kWh: 8 × 1,5 × 8.760 uur × 0,10 = 10.512 dollar aan stroom en koeling per jaar. Onderhoud kost 12.000 dollar per jaar, de ruimte 6.000 en een deel van het personeel 20.000. Over 5 jaar komt dat op 482.560 dollar, en de prijs is slechts de helft daarvan.

        **De prijs afschrijven.** **Afschrijving** verdeelt de prijs van een machine over de jaren dat een bedrijf de machine denkt te gebruiken. Lineaire afschrijving schrijft elk jaar hetzelfde deel af: 240.000 dollar over 5 jaar is 48.000 per jaar, en de **boekwaarde**, de prijs min wat er al is afgeschreven, zakt van 240.000 naar 0. De grote bedrijven kiezen dat aantal jaren zelf, en passen het aan: Microsoft ging in juli 2022 van 4 naar 6 jaar voor de servers, en Alphabet in 2023 van 4 naar 6 jaar. In januari 2025 nam Meta 5,5 jaar voor de meeste servers, en ging Amazon voor een deel van de servers terug van 6 naar 5 jaar, met een verwijzing naar het snelle tempo van AI. Vaak is een GPU al verouderd voordat de GPU kapotgaat: NVIDIA brengt ongeveer elke twee jaar een nieuwe generatie GPU's voor datacenters uit, en een nieuwere GPU doet hetzelfde werk in minder tijd.

        **Bezette uren.** De **GPU utilization** is het deel van de uren waarin een GPU echt rekent. Een GPU wacht soms op data, op een reparatie of op het volgende project, en kost ook dan elk uur geld. Verdeel het totaal dus over de bezette uren: één bezet GPU-uur kost het totaal gedeeld door het aantal GPU's × het aantal jaren × 8.760 uur × de utilization. De server hierboven kost 1,38 dollar per GPU-uur als de GPU's elk uur rekenen, 2,30 bij 60%, en 4,59 bij 30%. Grote trainingen doen veel moeite om de GPU's bezig te houden: de training van Llama 3 bij Meta (op maximaal 16.384 H100-GPU's) had 466 onderbrekingen in 54 dagen, en besteedde toch meer dan 90% van de tijd aan nuttige training.

        **Kopen of huren?** Leg één bezet GPU-uur naast de cloud. Neem de verzonnen prijzen van [Wat compute kost in de cloud](/course/open/sys-cloud-costs?lang=nl): 4,00 dollar per GPU-uur on demand, 2,40 reserved en 1,20 op spot. De eigen server is dan goedkoper dan on demand vanaf 35% utilization, goedkoper dan reserved vanaf 58%, en nooit goedkoper dan spot; spot-GPU's kan de cloud wel op elk moment terugnemen. Ook cloudprijzen bewegen: op 1 juni 2025 verlaagde AWS de prijs van de H100-machines (P5) on demand met 44%.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **total cost of ownership** (TCO) | "tootel kost of oonersjip" | alles wat een machine kost over de jaren van gebruik: prijs, stroom en koeling, ruimte, onderhoud en personeel | `total_cost` |
        | **afschrijving** | "AF-schrij-ving" | de prijs van een machine verdelen over de jaren dat je de machine denkt te gebruiken | `book_values` |
        | **boekwaarde** | "BOEK-waar-de" | de prijs min wat er tot nu toe is afgeschreven | `value` |
        | **GPU utilization** | "djie-pie-joe joetielaizeesjun" | het deel van de uren waarin een GPU echt rekent | `utilization` |
        """),
        L.watch_out("De GPU-Util van `nvidia-smi` (het programma bij de driver van NVIDIA) is een ander getal: het deel van de tijd waarin er werk op de GPU liep, hoe klein dat stuk werk ook was (NVML, de bibliotheek achter `nvidia-smi`). Een GPU op 100% kan daar nog steeds slechts een klein deel van de cores gebruiken."),
        L.watch_out("Alle prijzen van de server in deze les zijn verzonnen, en echte prijzen veranderen per maand. Vraag bij elke TCO wat er meetelt: het netwerk, de opslag en de tijd van de programmeurs ontbreken vaak, ook aan de kant van de cloud."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo vind je wat een gekochte GPU echt kost:

    1. Zet de kosten van één jaar op een rij: stroom en koeling (kilowatt × PUE × 8.760 uur × de prijs van een kWh), onderhoud, ruimte en personeel.
    2. Kies het aantal jaren: tot de GPU verouderd is, niet alleen tot de GPU kapotgaat.
    3. Total cost of ownership: de prijs één keer, plus de kosten per jaar keer het aantal jaren.
    4. Schat de GPU utilization: het deel van de uren waarin de GPU's echt gaan rekenen.
    5. Deel het totaal door de bezette GPU-uren, en leg de uitkomst naast de cloudprijzen van een GPU-uur.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De server van deze les, stap voor stap: één jaar stroom en koeling, de lopende kosten van een jaar, het totaal over 5 jaar, en wat één GPU-uur kost als de GPU's elk uur rekenen en als de GPU's in 60% van de uren rekenen. Voer de cel uit.
    """)
    return


@app.cell
def example_tco():
    # 1. de server van deze les: 8 GPU's, verzonnen prijzen
    price = 240000          # dollar, één keer
    kw = 8                  # wat de server gemiddeld trekt
    pue = 1.5               # het datacenter eromheen
    per_kwh = 0.10          # dollar per kilowattuur
    support = 12000         # dollar per jaar
    space = 6000
    staff = 20000

    # 2. één jaar stroom en koeling: kW keer PUE keer de uren van een jaar keer de prijs
    power = kw * pue * 8760 * per_kwh
    running = power + support + space + staff
    print("stroom en koeling per jaar:", round(power), "dollar")
    print("lopende kosten per jaar:", round(running), "dollar")

    # 3. vijf jaar: de prijs één keer, de lopende kosten vijf keer
    total = price + 5 * running
    print("totale kosten over 5 jaar:", round(total), "dollar")

    # 4. verdeeld over de GPU-uren: alle uren, en het deel waarin de GPU's echt rekenen
    all_hours = 8 * 5 * 8760
    utilization = 0.6
    print("per GPU-uur, elk uur bezet:", round(total / all_hours, 2), "dollar")
    print("GPU utilization:", utilization)
    print("per bezet GPU-uur:", round(total / (all_hours * utilization), 2), "dollar")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Stroom en koeling kosten 10.512 dollar per jaar, de lopende kosten samen 48.512, en over 5 jaar kost de server 482.560 dollar. Verdeeld over elk uur van de 8 GPU's is dat 1,38 dollar per GPU-uur; bij 60% GPU utilization 2,30 dollar, iets minder dan de 2,40 van reserved. Verander `0.6` in `0.3` en voer de cel opnieuw uit: de 4,59 dollar van de gok.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_total():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De total cost of ownership

        `total_cost(price, yearly, years)` moet de total cost of ownership van een machine teruggeven: de prijs `price` één keer, plus elke post uit de dict `yearly` voor elk van de `years` jaren. `total` begint bij `price`, en de loop gaat langs de namen van de posten als `name`. Vervang de `...` zodat `total` groeit met wat elke post over alle jaren kost. De check roept `total_cost(240000, YEARLY, 5)` aan, met `YEARLY = {"power": 10512, "support": 12000, "space": 6000, "staff": 20000}`: de server van deze les. Dat moet `482560` geven.
        """),
        L.task("Laat `total_cost` de prijs plus de kosten per jaar over alle jaren teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_total():
    box_total = L.code_box("total", lines=6)
    box_total
    return (box_total,)


@app.cell(hide_code=True)
def check_total(box_total):
    result_total = L.check("total", box_total.value)
    result_total
    return (result_total,)


@app.cell(hide_code=True)
def hints_total():
    L.hints(
        "total",
        [
            "Tel voor elke `name` bij `total` op wat elke post over alle jaren kost: het bedrag in de dict voor één jaar, keer `years`.",
            "Een machine van 1.000 dollar met twee posten van 10 en 5 dollar per jaar, over 4 jaar: 1.000 + 10 × 4 + 5 × 4 = 1.060 dollar.",
            "`        total = total + ___ * years`",
        ],
        why="`total = total + yearly[name] * years` telt elke post voor elk jaar bij de prijs op. De server kost over 5 jaar 482.560 dollar: 240.000 voor de prijs en 242.560 om de server te laten draaien.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_busy():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De prijs van een bezet GPU-uur

        `per_busy_hour(total, gpus, years, utilization)` moet teruggeven wat één bezet GPU-uur kost: `total` is de total cost of ownership in dollar, `gpus` het aantal GPU's, `years` het aantal jaren van gebruik, en `utilization` de GPU utilization als deel van 1, zoals `0.6`. Een jaar heeft 8.760 uur. Vervang de `...` zodat `busy` het aantal GPU-uren is waarin de GPU's echt rekenen; de laatste regel deelt het totaal erdoor. De check roept `per_busy_hour(482560, 8, 5, 0.6)` aan. Dat moet ongeveer `2.295` geven.
        """),
        L.task("Laat `per_busy_hour` de prijs van één bezet GPU-uur teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_busy():
    box_busy = L.code_box("busy", lines=5)
    box_busy
    return (box_busy,)


@app.cell(hide_code=True)
def check_busy(box_busy):
    result_busy = L.check("busy", box_busy.value)
    result_busy
    return (result_busy,)


@app.cell(hide_code=True)
def hints_busy():
    L.hints(
        "busy",
        [
            "`busy` is `gpus` GPU's, voor alle uren van alle jaren, keer het deel `utilization` waarin de GPU's rekenen.",
            "2 GPU's gedurende 1 jaar zijn 2 × 8.760 = 17.520 GPU-uren; bij 50% zijn er 8.760 bezet. Een totaal van 17.520 dollar kost dan 2 dollar per bezet GPU-uur.",
            "`    busy = gpus * ___ * utilization`",
        ],
        why="`busy = gpus * years * 8760 * utilization` telt de GPU-uren waarin de GPU's rekenen. Bij 60% wordt de 482.560 dollar van de server verdeeld over 210.240 bezette GPU-uren: 2,30 dollar per uur.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_book():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Afschrijving, jaar voor jaar

        `book_values(price, years)` moet een lijst teruggeven met de boekwaarde aan het eind van elk jaar, bij lineaire afschrijving: elk jaar wordt hetzelfde deel van de prijs `price` afgeschreven, tot er na `years` jaar niets over is. `values` begint leeg, `value` begint bij `price`, en de loop loopt één keer voor elk jaar `year` in `range(years)`. Vervang de `...` zodat `value` de boekwaarde aan het eind van dat jaar wordt; `values.append(value)` zet de boekwaarde in de lijst. De check roept `book_values(240000, 5)` aan. Dat moet `[192000.0, 144000.0, 96000.0, 48000.0, 0.0]` geven.
        """),
        L.task("Laat `book_values` de boekwaarde aan het eind van elk jaar teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_book():
    box_book = L.code_box("book", lines=8)
    box_book
    return (box_book,)


@app.cell(hide_code=True)
def check_book(box_book):
    result_book = L.check("book", box_book.value)
    result_book
    return (result_book,)


@app.cell(hide_code=True)
def hints_book():
    L.hints(
        "book",
        [
            "Elk jaar gaat er hetzelfde bedrag af van `value`: de prijs, gelijk verdeeld over de jaren.",
            "Een machine van 900 dollar over 3 jaar zakt elk jaar 300 dollar: de boekwaarden zijn 600, 300 en 0.",
            "`        value = value - ___`",
        ],
        why="`value = value - price / years` schrijft elk jaar hetzelfde deel van de prijs af. Over 5 jaar zakt de server elk jaar 48.000 dollar; over 6 jaar 40.000.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Over hoeveel jaar?

    De server van deze les bij 60% GPU utilization, 1 tot 8 jaar in gebruik. De balk is één bezet GPU-uur, opgedeeld in waar het geld heen gaat: de prijs, verdeeld over de jaren, dan stroom en koeling, onderhoud, ruimte en personeel. De dunne lijnen zijn de verzonnen cloudprijzen van een GPU-uur.
    """)
    return


@app.cell(hide_code=True)
def demo_years():
    L.explore("years", "jaren in gebruik", lambda _v: C.frame(_v, L.lang), start=5, values=C.DEMO_VALUES, role="",
              task="Ga van 1 naar 8 jaar: vanaf hoeveel jaar kost de eigen server minder dan on demand huren, en vanaf hoeveel jaar minder dan reserved?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Over 2 jaar kost een bezet GPU-uur 4,01 dollar: iets meer dan on demand huren. Vanaf 5 jaar kost een bezet GPU-uur minder dan de 2,40 van reserved, omdat de prijs over meer uren wordt verdeeld; de lopende kosten blijven 1,15 dollar per bezet GPU-uur, hoe lang de server ook meegaat. Is een GPU na twee jaar verouderd, dan heeft de GPU zich nauwelijks terugverdiend; zo groot is het belang van het aantal jaren van de afschrijving.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_util():
    mo.md(r"""
    ### Oefening 4. Wat 100% betekent

    Je training draait, en `nvidia-smi` toont 100% onder GPU-Util voor je GPU.
    """)
    return


@app.cell(hide_code=True)
def choice_util_cell():
    choice_util = L.choice(
        "util",
        question="Wat vertelt deze 100% je?",
        options={
            "cores": "Dat alle cores van de GPU de hele tijd rekenen, dus kan je code de GPU niet sneller laten werken",
            "power": "Dat de GPU het hoogste toegestane vermogen trekt, zoals 700 W bij een H100",
            "right": "Dat er in elke meetperiode werk op de GPU liep, hoeveel van de GPU dat werk ook gebruikte",
            "pays": "Dat de server zich sneller terugverdient, want de GPU utilization is 100%",
        },
        correct="right",
        why={
            "right": "NVML telt het deel van de tijd waarin er werk op de GPU liep, niet hoeveel van de GPU het werk bezighield. Een training op 100% kan daar de meeste cores nog stil laten staan; de volgende les laat zien waar de tijd heen gaat.",
            "cores": "NVML telt tijd waarin er werk liep, geen werkende cores. Kan een GPU de hele meetperiode met één klein stuk werk bezig zijn?",
            "power": "Het vermogen is een aparte meting van NVML. Trekt werk op een paar cores evenveel vermogen als werk op alle cores?",
            "pays": "De GPU utilization van deze les telt de uren over de jaren waarin de GPU nuttig werk doet. Zegt één moment van een training hoe bezet de GPU over vijf jaar is?",
        },
    )
    choice_util
    return (choice_util,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** [Wat compute kost in de cloud](/course/open/sys-cloud-costs?lang=nl) gaf de prijzen van een gehuurde GPU, en [De energie van je eigen run meten](/course/open/sys-measure-energy?lang=nl) de energie van een run. Deze les zet alles wat een GPU kost op één rekening: de prijs, afgeschreven over de jaren, stroom en koeling, ruimte, onderhoud en personeel, verdeeld over de uren waarin de GPU echt rekent. De volgende les is *Waar de tijd heen gaat: een profiler*: hoe je ontdekt wat je GPU doet in de uren die je betaalt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_util, result_book, result_busy, result_total):
    L.wrap_up(result_total, result_busy, result_book, choice_util)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
