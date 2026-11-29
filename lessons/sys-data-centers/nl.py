# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson sys-data-centers. Route: course/route/lessen/systemen.yaml. Checks, the demo and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("sys-data-centers", "nl")
    C = L.checks   # de runs, het verzonnen jaar en de locaties, de demo, en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_hours():
    quick_hours = L.choice(
        "quick-hours",
        question="Een run gebruikt 256 GPU's gedurende 10 dagen. Hoeveel GPU-uren is dat?",
        options={
            "days": "2.560: 256 GPU's keer 10 dagen",
            "hours": "6.144: 256 GPU's keer 24 uur",
            "right": "61.440: 256 × 10 dagen × 24 uur",
            "minutes": "3.686.400: 256 × 10 × 24 × 60, omdat een GPU-uur minuten telt",
        },
        correct="right",
        why={
            "right": "256 × 10 × 24 = 61.440 GPU-uren. Deze les maakt van GPU-uren de energie die een run kost.",
            "days": "Een dag heeft 24 uur, en elke GPU telt elk uur mee. Hoeveel uur zijn 10 dagen? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "hours": "Dat is één dag van 256 GPU's. Hoeveel dagen duurt de run? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "minutes": "Een GPU-uur is één GPU die één uur wordt gebruikt, dus valt er niets in minuten te tellen. Wat is 256 × 10 × 24? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
        },
    )
    quick_hours
    return (quick_hours,)


@app.cell(hide_code=True)
def quick_check_more():
    quick_more = L.choice(
        "quick-more",
        question="Een run duurt 30 dagen op 1.000 GPU's. Het lab zet de run over naar 3.000 GPU's van dezelfde soort. Wat gebeurt er met de GPU-uren?",
        options={
            "right": "Het aantal blijft ongeveer gelijk, en de run duurt ongeveer 10 dagen",
            "triple": "Het aantal verdrievoudigt, want er draaien drie keer zoveel GPU's",
            "third": "Het aantal zakt naar een derde, en de rekening ook",
            "ninth": "Het aantal zakt naar een negende: drie keer zoveel GPU's, elk een derde zo lang aan het werk",
        },
        correct="right",
        why={
            "right": "3.000 GPU's gedurende 10 dagen gebruiken 720.000 GPU-uren, net zoveel als 1.000 GPU's gedurende 30 dagen. De energie in deze les volgt ook de GPU-uren.",
            "triple": "Drie keer zoveel GPU's zijn eerder klaar met het werk. Hoeveel dagen duurt de run dan? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "third": "Elke GPU draait nu een derde zo lang, maar er zijn drie keer zoveel GPU's. Wat is 3.000 × 10 × 24? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
            "ninth": "De run duurt een derde zo lang, en drie keer zoveel GPU's tellen elk uur ervan mee. Wat geven de twee samen? Zie [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl).",
        },
    )
    quick_more
    return (quick_more,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De GPU-uren uit [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) kosten geld, en ook energie. Een groot model wordt getraind in een gebouw met tienduizenden GPU's, en deze GPU's hebben stroom nodig, koeling, en voor de koeling vaak water. Een lab dat een groter cluster wil moet eerst een locatie vinden met genoeg stroom uit het net, en een gemeente bij een nieuw datacenter wil weten hoeveel van het water naar het datacenter gaat. Deze les rekent uit wat een run vraagt van het stroomnet en van de waterleiding, met twee getallen die elk datacenter meldt.

    **Een voorbeeld uit het dagelijks leven.** Een laptop op je schoot wordt warm als de laptop werkt, en de ventilator gaat harder draaien. Alle energie die de laptop uit het stopcontact haalt eindigt als warmte in de kamer. Een datacenter is een gebouw vol computers die de hele dag stroom in warmte omzetten, en de warmte naar buiten krijgen kost ook energie.
    """)
    return


@app.cell(hide_code=True)
def predict_share():
    guess_share = L.guess(
        "share",
        question="Welk deel van alle stroom in de wereld ging in 2024 naar datacenters, denk je?",
        options={
            "tiny": "Ongeveer 0,1%",
            "right": "Ongeveer 1,5%",
            "tenth": "Ongeveer 10%",
            "quarter": "Ongeveer 25%: een kwart van alle stroom, het meeste voor AI",
        },
        reveal="**Ongeveer 1,5%**: rond 415 TWh, volgens het rapport Energy and AI van het IEA, het Internationaal Energieagentschap, uit 2025. Een terawattuur (TWh) is een miljard kilowattuur. Het IEA verwacht dat datacenters in 2030 ongeveer 945 TWh gebruiken, meer dan twee keer zoveel, met AI als grootste oorzaak. Het idee hieronder laat zien waar deze energie heen gaat binnen één gebouw.",
    )
    guess_share
    return (guess_share,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Watt en kilowattuur.** Een watt (W) zegt hoe snel iets energie gebruikt: een H100-GPU gebruikt tot 700 W als de GPU hard werkt. Energie is vermogen keer tijd, zoals GPU-uren GPU's keer uren zijn. Een **kilowattuur** (kWh) is 1.000 watt gedurende één uur: één H100 van 700 W gebruikt in één uur 0,7 kWh. Een megawattuur (MWh) is 1.000 kWh.

        **Het datacenter.** Een **datacenter** is een gebouw vol servers, met de stroom, koeling en netwerken om de servers te laten draaien. Een server voor AI bevat meerdere GPU's: een DGX H100 bevat er 8 en gebruikt tot 10,2 kW, ongeveer 1,3 kW per GPU, omdat de CPU's, het geheugen en het netwerk van de server ook stroom gebruiken. Elke watt die de servers gebruiken eindigt als warmte. Ventilatoren, pompen en koelmachines brengen deze warmte het gebouw uit, en de transformatoren en batterijen die de stroom binnenbrengen raken onderweg een deel kwijt.

        **PUE.** **PUE** (power usage effectiveness) deelt alle energie die een datacenter uit het net haalt door de energie die bij de computers aankomt. Een PUE van 1,0 zou betekenen dat er niets naar koeling en omzetting gaat; bij 1,5 komt er op elke kWh in de computers een halve kWh bovenop. In de enquête van het Uptime Institute uit 2025 hadden datacenters gemiddeld een PUE van 1,54. Google meldde 1,09 voor de eigen datacenters in 2025, en Microsoft 1,17 voor juli 2024 tot juni 2025. De 0,09 kWh van Google bovenop elke kWh is ongeveer 83% minder dan de 0,54 van het gemiddelde.

        **WUE.** Veel datacenters koelen met water: in een koeltoren verdampt water, en het water neemt warmte mee. **WUE** (water usage effectiveness) telt het aantal liter water dat een datacenter gebruikt per kWh in de computers. The Green Grid, een groep bedrijven uit de sector, voerde het getal in 2011 in. Microsoft meldde 0,30 liter per kWh voor juli 2023 tot juni 2024, tegen 0,49 in 2021. Koelen met lucht of met een gesloten circuit met vloeistof bespaart water maar kost meer energie: de nieuwste ontwerpen van Microsoft gebruiken geen water voor koeling, wat per datacenter meer dan 125 miljoen liter per jaar bespaart, en de PUE gaat er een beetje door omhoog.

        **Wat een run vraagt.** Met deze getallen worden de GPU-uren van een run de energie van de computers, de energie uit het net en het water op de locatie.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord of teken | Uitspraak | Wat het betekent | In code |
        |---|---|---|---|
        | **watt** (W) | "wat" | hoe snel iets energie gebruikt | `watts` |
        | **kilowattuur** (kWh) | "kie-loo-wat-uur" | de energie van 1.000 watt gedurende één uur | `kwh` |
        | **datacenter** | "daa-taa-sen-ter" | een gebouw vol servers, met de stroom, koeling en netwerken om de servers te laten draaien | |
        | **PUE** | "pee uu ee" | alle energie die een datacenter uit het net haalt, gedeeld door de energie die de computers gebruiken | `pue` |
        | **WUE** | "wee uu ee" | het aantal liter water dat een datacenter gebruikt per kWh in de computers | `wue` |
        """),
        L.watch_out("PUE telt de energie naast de computers, niet wat de computers met de eigen energie doen. Een zaal vol servers zonder werk kan een mooie PUE hebben."),
        L.watch_out("WUE telt alleen het water op de locatie. De centrales die de stroom maken gebruiken ook water, vaak meer."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo reken je uit wat een run vraagt van het stroomnet en van de waterleiding:

    1. Vermenigvuldig de GPU-uren met het aantal watt van één GPU, en deel door 1.000: de kWh van de computers.
    2. Vermenigvuldig dat met de PUE: de kWh uit het net.
    3. Vermenigvuldig de kWh van de computers, niet de kWh uit het net, met de WUE: het aantal liter water op de locatie.
    4. Tel voor de PUE van een heel jaar eerst de energie van alle maanden op, en deel één keer.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De training van GPT-3 gebruikte ongeveer 1.287.000 kWh in de computers, volgens David Patterson en anderen in 2021. De cel neemt de PUE en de WUE die Pengfei Li en anderen in 2023 gebruikten voor een gemiddeld datacenter in de Verenigde Staten, en rekent de energie uit het net en het water op de locatie uit. Voer de cel uit.
    """)
    return


@app.cell
def example_gpt3():
    it_energy = 1287000          # kWh in de computers
    pue = 1.17                   # een gemiddeld datacenter in de Verenigde Staten
    wue = 0.55                   # liter water per kWh in de computers
    grid_energy = it_energy * pue
    print("uit het net:", round(grid_energy), "kWh")
    print("voor koeling en omzetting:", round(grid_energy - it_energy), "kWh")
    print("water op de locatie:", round(it_energy * wue), "liter")
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De run haalde 1.505.790 kWh uit het net, en 218.790 kWh daarvan ging naar koeling en omzetting. Op de locatie werd 707.850 liter water verbruikt: de 700.000 liter die Li en anderen meldden. Li en anderen telden ook het water van de centrales die de stroom maakten, en kwamen in totaal op 5,4 miljoen liter.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_energy():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Van GPU-uren naar kilowatturen

        `it_kwh(gpu_hours, watts)` moet de energie van de GPU's van een run teruggeven in kWh: `gpu_hours` GPU-uren, met elke GPU op `watts` watt. GPU-uren keer watt geeft wattuur, en 1.000 wattuur is één kWh. Vervang de `...` zodat `kwh` deze energie krijgt. De check roept `it_kwh(30840000, 700)` aan: de 30.840.000 GPU-uren van Llama 3.1 405B op H100-GPU's, met de 700 W die Meta per GPU telt. Dat moet `21588000` geven: ongeveer 21,6 miljoen kWh.
        """),
        L.task("Laat `it_kwh` de kWh van alle GPU-uren teruggeven."),
    ])
    return


@app.cell(hide_code=True)
def exercise_energy():
    box_energy = L.code_box("energy", lines=4)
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
            "Vermenigvuldig `gpu_hours` met `watts` voor de watturen, en geef `kwh` de kilowatturen. Een kilowattuur is meer energie dan een wattuur, dus zijn er minder kilowatturen.",
            "Eén GPU van 700 W gedurende één uur: 1 × 700 = 700 wattuur, en dat is 0,7 kWh.",
            "`    kwh = gpu_hours * ___`",
        ],
        why="`kwh = gpu_hours * watts / 1000` maakt van GPU-uren en watt kilowatturen. Llama 3.1 405B: 21.588.000 kWh in de GPU's alleen; de rest van elke server, de koeling en de omzetting van stroom komen erbij.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_year():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De PUE van een jaar

        Een verzonnen datacenter gaat in januari open en raakt gedurende het jaar vol. In de eerste maanden draait de koeling voor een gebouw dat bijna leeg is, dus is de PUE hoog. De lijst `YEAR` van de check bevat een dict voor elke maand, met `"it"`, de kWh van de computers in de maand, en `"pue"`, de PUE van de maand; de lijst begint met `{"it": 100000, "pue": 2.0}` en `{"it": 200000, "pue": 1.8}`. `yearly_pue(months)` moet de PUE van het hele jaar teruggeven: alle kWh uit het net gedeeld door alle kWh in de computers. Voor elke `month` in `months` telt de functie `it` op met `it = it + month["it"]`. Vervang de `...` door de regel die `grid` op dezelfde manier optelt: de kWh die de maand uit het net haalt. De check roept `yearly_pue(YEAR)` aan: dat moet ongeveer `1.313` geven, en niet het gemiddelde van de twaalf PUE's, ongeveer `1.429`.
        """),
        L.task("Laat `grid` per maand de kWh uit het net optellen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_year():
    box_year = L.code_box("year", lines=8)
    box_year
    return (box_year,)


@app.cell(hide_code=True)
def check_year(box_year):
    result_year = L.check("year", box_year.value)
    result_year
    return (result_year,)


@app.cell(hide_code=True)
def hints_year():
    L.hints(
        "year",
        [
            "De PUE van een maand is de kWh uit het net gedeeld door de kWh in de computers. Draai dat om: de kWh uit het net is de kWh in de computers keer de PUE. Tel dat op bij `grid`, zoals `month` bij `it` optelt.",
            "Januari: 100.000 kWh in de computers bij een PUE van 2,0 haalt 200.000 kWh uit het net. Februari: 200.000 × 1,8 = 360.000.",
            "`        grid = grid + ___`",
        ],
        why="`grid = grid + month[\"it\"] * month[\"pue\"]` telt de energie uit het net op, en `grid / it` deelt één keer aan het eind. Het verzonnen jaar: 10.240.000 kWh voor 7.800.000 kWh in de computers, ongeveer 1,313.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_site():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Waar train je?

        Een lab wil de training van GPT-3 opnieuw draaien, 1.287.000 kWh in de computers, en kan kiezen uit vier verzonnen locaties in de lijst `SITES` van de check. Elke locatie is een dict met `"name"`, `"pue"` en `"wue"`: locatie A koelt met koeltorens, B met koelmachines die werken als een koelkast, C met buitenlucht en een beetje water op warme dagen, en D met een gesloten circuit met vloeistof. Het waterbedrijf staat voor de run hoogstens `max_liters` liter toe. `pick_site(kwh, sites, max_liters)` moet de naam teruggeven van de locatie die de minste kWh uit het net haalt, van de locaties waarvan het water binnen `max_liters` blijft, en `None` als geen enkele locatie past. Voor elke `site` rekent de functie `grid` en `water` uit. `best` bevat de naam van de beste locatie tot nu toe en begint als `None`, de waarde van Python voor niets; `best_grid` bevat de kWh die deze locatie uit het net haalt. Vervang de `...` door de test die een locatie de plaats van `best` laat innemen: het water blijft binnen de grens, en er is nog geen locatie gekozen of `grid` is lager dan `best_grid`. De check roept `pick_site(1287000, SITES, 500000)` aan: dat moet `"C"` geven.
        """),
        L.task("Laat `pick_site` binnen de grens voor water de locatie kiezen met de minste energie uit het net."),
    ])
    return


@app.cell(hide_code=True)
def exercise_site():
    box_site = L.code_box("site", lines=11)
    box_site
    return (box_site,)


@app.cell(hide_code=True)
def check_site(box_site):
    result_site = L.check("site", box_site.value)
    result_site
    return (result_site,)


@app.cell(hide_code=True)
def hints_site():
    L.hints(
        "site",
        [
            "Er moeten twee dingen gelden: `water` blijft binnen `max_liters`, en de locatie verslaat `best`. De locatie verslaat `best` als er nog geen locatie gekozen is, wat `best is None` vraagt, of als `grid` lager is dan `best_grid`. Zet haakjes om dat tweede deel, zodat de `or` erbinnen blijft.",
            "Locatie A haalt 1.415.700 kWh uit het net maar gebruikt 2.316.600 liter, dus valt A af. Van B, C en D haalt C het minst uit het net.",
            "`        if water <= max_liters and ___:`",
        ],
        why="`if water <= max_liters and (best is None or grid < best_grid):` houdt de locatie met de minste energie van de locaties die passen. Zonder de haakjes koppelt Python eerst de `and`, en kan een locatie met te veel water winnen op `grid`.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    ### Dezelfde run bij een andere PUE

    De run van Llama 3.1 405B gebruikte 21.588.000 kWh in de GPU's, het antwoord van Oefening 1. De balk toont wat de run uit het net haalt bij de PUE die je kiest: het grijze deel voor de GPU's blijft gelijk, en het paarse deel voor koeling en omzetting groeit. De schaal eronder markeert Google, Microsoft en het gemiddelde van de enquête.
    """)
    return


@app.cell(hide_code=True)
def demo_pue():
    L.explore("pue", "PUE", lambda _v: C.frame(_v, L.lang), start=1.0, values=C.DEMO_VALUES, role="",
              task="Ga van 1,0 naar 2,0: bij welke PUE gaat een derde van de energie naast de GPU's?")
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    Bij de 1,09 van Google haalt de run ongeveer 23,5 miljoen kWh uit het net; bij het gemiddelde van 1,54 ongeveer 33,2 miljoen, bijna 10 miljoen kWh meer voor hetzelfde model. Bij een PUE van 1,5 gaat een derde van alle energie naast de GPU's. En de 700 W van de GPU's is het minste dat de run gebruikte: de rest van elke server komt erbij, nog voordat de PUE iets telt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_cooling():
    mo.md(r"""
    ### Oefening 4. Water of energie

    Een datacenter in een droge streek koelt met koeltorens, waarin water verdampt. De gemeente vraagt het datacenter om geen water meer te gebruiken, en het datacenter stapt over op een gesloten circuit met vloeistof, met ventilatoren en koelmachines, zonder water voor koeling.
    """)
    return


@app.cell(hide_code=True)
def choice_cooling_cell():
    choice_cooling = L.choice(
        "cooling",
        question="Wat gebeurt er met de PUE en de WUE?",
        options={
            "both-down": "Allebei omlaag: minder water betekent ook minder werk",
            "right": "De WUE zakt naar ongeveer 0, en de PUE gaat een beetje omhoog",
            "same": "Geen van beide verandert: PUE en WUE tellen alleen de computers",
            "both-up": "Allebei omhoog, want ventilatoren en koelmachines hebben water nodig en ook meer stroom dan de koeltorens",
        },
        correct="right",
        why={
            "right": "Verdampend water voert warmte af voor heel weinig energie. Ventilatoren en koelmachines doen hetzelfde werk met stroom, dus gaat er wat meer energie naast de computers: de PUE gaat omhoog. Microsoft zegt hetzelfde over de eigen ontwerpen zonder water. Water besparen kost energie, en energie besparen kan water kosten.",
            "both-down": "Verdampend water voert warmte goedkoop af. Wat neemt dat werk over in een gesloten circuit, en waarop draait het?",
            "same": "PUE deelt alle energie door de energie van de computers, en WUE deelt het water door de energie van de computers. Welk deel van het gebouw tellen beide naast de computers?",
            "both-up": "Een gesloten circuit houdt de vloeistof binnen en laat niets verdampen. Welk van de twee getallen telt water?",
        },
    )
    choice_cooling
    return (choice_cooling,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De GPU-uren uit [Waarom trainen miljoenen kost](/course/open/sys-why-training-costs-millions?lang=nl) worden kilowatturen met het aantal watt van één GPU. De PUE maakt er de energie uit het net van, en de WUE het water op de locatie; voor een heel jaar wordt de energie eerst opgeteld en dan pas gedeeld. De volgende les is *MLPerf en de TOP500 lezen*: hoe de lijsten die chips en computers rangschikken worden gemaakt, en wat deze lijsten wel en niet zeggen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_cooling, result_energy, result_site, result_year):
    L.wrap_up(result_energy, result_year, result_site, choice_cooling)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
