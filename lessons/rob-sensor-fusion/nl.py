# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les rob-sensor-fusion. Route: course/route/lessen/robotica.yaml. Checks, de sensoren, de rondes van de slider en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("rob-sensor-fusion", "nl")
    C = L.checks   # de sonar en de infraroodsensor, de sensoren van de auto, de rondes van de slider, fuse en fuse_all van de course


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) en [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_variance():
    quick_variance = L.choice(
        "quick-variance",
        question="Een sensor meet de helft van de tijd 1,9 m en de andere helft 2,1 m. Wat is de variantie van de metingen?",
        options={
            "right": "0,01 m²",
            "spread": "0,1 m², want elke meting ligt 0,1 m van het gemiddelde van 2,0 m",
            "zero": "0 m²",
        },
        correct="right",
        why={
            "right": "Het gemiddelde is 2,0 m, en elke meting ligt er 0,1 m vandaan. De variantie is de gekwadrateerde afstand tot het gemiddelde, gewogen met de kans: 0,1² × 0,5 + 0,1² × 0,5 = 0,01 m². De standaardafwijking is de wortel daarvan: 0,1 m.",
            "spread": "0,1 m is hoe ver elke meting van het gemiddelde ligt: wat doe je met deze afstand voordat je weegt met de kans? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "zero": "Een variantie van 0 betekent dat elke meting hetzelfde is: zijn 1,9 m en 2,1 m hetzelfde? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
        },
    )
    quick_variance
    return (quick_variance,)


@app.cell(hide_code=True)
def quick_check_fog():
    quick_fog = L.choice(
        "quick-fog",
        question="Een robotauto rijdt een dichte mist in. Welke sensor meet nog de afstand tot de voorligger?",
        options={
            "right": "De radar",
            "lidar": "De lidar, want een laser is sterk genoeg om door mist heen te schijnen",
            "camera": "De camera",
        },
        correct="right",
        why={
            "right": "Radiogolven gaan door mist, regen en donker heen. Het licht van een lidar en van een camera wordt verstrooid door de druppels van de mist.",
            "lidar": "Een lidar zendt licht uit en meet hoe lang de weerkaatsing duurt: wat doen de druppels van de mist met licht? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
            "camera": "Een camera ziet wat je ogen zien: hoe ver kijk je in dichte mist? Zie [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl).",
        },
    )
    quick_fog
    return (quick_fog,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) gaf elke sensor metingen met ruis, en in [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) mat de variantie hoe ver waarden uiteenliggen. Een robot vertrouwt bijna nooit op één sensor. Een robotstofzuiger heeft wielencoders en een gyroscoop, een telefoon combineert GPS met de versnellingsmeter en de gyroscoop, en een zelfrijdende auto kijkt tegelijk met camera's, lidar en radar. Elke sensor zit er op een eigen manier naast, en samen weten de sensoren meer dan elk apart, als je de metingen goed combineert. In deze les zie je waarom het gewone gemiddelde slechter kan uitpakken dan de beste sensor alleen, weeg je twee metingen naar hoeveel je elke meting vertrouwt, doe je hetzelfde voor elk aantal sensoren met NumPy, en kies je welke sensor van een auto je in welke situatie vertrouwt.

    **Een voorbeeld uit het dagelijks leven.** Twee mensen schatten hoe lang een kamer is. De een heeft de kamer afgestapt en zegt 6,2 m, de ander keek even rond en zegt 5 m. Je neemt niet het gemiddelde van 5,6 m: je vertrouwt wie de kamer afstapte, en blijft dicht bij 6,2 m.
    """)
    return


@app.cell(hide_code=True)
def predict_two():
    guess_two = L.guess(
        "two",
        question="Twee sensoren meten dezelfde afstand. Elke sensor zit er zo'n 10 cm naast (de standaardafwijking), en de fouten zijn onafhankelijk. Je neemt het gewone gemiddelde van de twee metingen. Hoe ver zit dat gemiddelde er ongeveer naast?",
        options={
            "right": "Zo'n 7 cm",
            "half": "5 cm: twee sensoren halveren de fout, en het gemiddelde is twee keer zo goed",
            "same": "10 cm, niet beter dan één sensor",
        },
        reveal="**Zo'n 7 cm.** Elke sensor heeft een variantie van 10² = 100 cm². Het gemiddelde telt de twee metingen op en deelt door 2, en bij onafhankelijke fouten geeft dat de variantie (100 + 100) / 4 = 50 cm². De standaardafwijking is √50 ≈ 7,1 cm. Een tweede sensor helpt, minder dan je misschien verwacht: om de fout te halveren heb je vier sensoren nodig.",
    )
    guess_two
    return (guess_two,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Geen sensor meet exact. Een sonar zendt een klik uit en meet hoe lang de echo duurt, en een zacht gordijn of een hoek verstrooit de echo. Een infraroodsensor meet afstand uit de hoek van het weerkaatste licht, scherper, en fel zonlicht verstoort de meting. Elke meting is de echte waarde plus een fout, en de variantie van de sensor zegt hoe groot de fout meestal is. De metingen van meerdere sensoren combineren tot één schatting, beter dan elke sensor apart: dat heet **sensor fusion**.

        Het gewone gemiddelde geeft elke sensor evenveel inspraak. Voor twee even goede sensoren werkt dat; bij een slechte en een goede sensor trekt de slechte even hard als de goede. Beter is **inverse-variance weighting**: elke meting krijgt het gewicht 1 / de variantie van de sensor, en een sensor met weinig spreiding telt zwaar. De schatting is het gewogen gemiddelde, en de variantie van de schatting is 1 / de som van de gewichten. Voor twee metingen z1 en z2, met de varianties var1 en var2:

        ```
        w1 = 1 / var1        w2 = 1 / var2
        estimate = (w1 · z1 + w2 · z2) / (w1 + w2)
        variance = 1 / (w1 + w2)
        ```

        Hieronder meet een sonar 2,30 m met een variantie van 0,04 m², een standaardafwijking van 0,2 m, en een infraroodsensor 2,05 m met een variantie van 0,01 m², een standaardafwijking van 0,1 m. Elke meting staat er als klokvorm: hoe smaller de klok, hoe zekerder de sensor.
        """),
        mo.Html(C.fusion_html(L.lang)),
        mo.md(r"""
        De gecombineerde klok is smaller dan allebei: de variantie 1 / (w1 + w2) is altijd kleiner dan de kleinste van de twee varianties. Elke extra sensor telt het eigen gewicht op bij de som en maakt de schatting weer wat zekerder. Een zelfrijdende auto combineert verschillende soorten sensoren, omdat elke sensor in een andere situatie faalt:

        | Sensor | Goed in | Faalt als |
        |---|---|---|
        | camera | kleuren, verkeerslichten, borden, strepen op de weg | het donker is, de zon er recht in schijnt, of een afstand geraden moet worden |
        | lidar | afstand en vorm op een paar centimeter, dag en nacht | het dicht mist, hard regent, of de lidar op glas schijnt |
        | radar | kijkt door mist en regen heen, meet snelheid meteen | het beeld grof is, en kleine dingen moeilijk uit elkaar te houden zijn |
        | GPS | waar op aarde de auto is, zonder weg te drijven | het een paar meter springt, en in tunnels en tussen hoge gebouwen wegvalt |
        | wielencoders en IMU | rustig, veel metingen per seconde | kleine fouten optellen, en de positie wegdrijft |

        ### Nieuwe woorden en tekens

        | Woord of teken | Wat het betekent | In code |
        |---|---|---|
        | **sensor fusion** | de metingen van meerdere sensoren combineren tot één schatting, beter dan elke sensor apart | `fuse` |
        | **inverse-variance weighting** | elke meting het gewicht 1 / de variantie geven en het gewogen gemiddelde nemen; het resultaat heeft de variantie 1 / de som van de gewichten | `w1 = 1 / var1` |
        """),
        L.watch_out("Fusie helpt alleen als de fouten van de sensoren onafhankelijk zijn. Twee camera's met dezelfde lage zon in de lens vallen tegelijk uit, en het gemiddelde ziet dan ook niets. Een auto combineert de camera's met lidar en radar: elk van de drie faalt in andere situaties."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om metingen van dezelfde grootheid te combineren:

    1. Zoek de variantie van elke sensor op: in de datasheet, of uit veel metingen van een bekende afstand.
    2. Geef elke meting het gewicht 1 / de variantie.
    3. De schatting is de som van gewicht keer meting, gedeeld door de som van de gewichten.
    4. De variantie van de schatting is 1 / de som van de gewichten; de wortel daarvan is de standaardafwijking.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    De sonar en de infraroodsensor van het plaatje: 2,30 m met een variantie van 0,04, en 2,05 m met een variantie van 0,01. De cel doet stap 2, 3 en 4 van het recept, en rondt de schatting af op drie decimalen en de variantie op vier. Voer de cel uit.
    """)
    return


@app.cell
def example_fusion():
    _sonar = 2.30
    _sonar_var = 0.04
    _ir = 2.05
    _ir_var = 0.01

    _w_sonar = 1 / _sonar_var
    _w_ir = 1 / _ir_var
    print(_w_sonar, _w_ir)

    _estimate = (_w_sonar * _sonar + _w_ir * _ir) / (_w_sonar + _w_ir)
    print(round(_estimate, 3), round(1 / (_w_sonar + _w_ir), 4))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De infraroodsensor telt vier keer zo zwaar als de sonar: 100 tegen 25. De schatting van 2,1 m ligt vier keer dichter bij de infraroodmeting dan bij de sonarmeting: 0,05 m van 2,05 m, en 0,2 m van 2,30 m. Het gewone gemiddelde zou zo'n 2,18 m geven. De variantie 0,008 betekent een standaardafwijking van √0,008 ≈ 0,089 m, kleiner dan de 0,1 m van de infraroodsensor alleen.

    Waarom precies 1 / de variantie? Met het plaatje hieronder probeer je andere gewichten. Beide sensoren meten dertig keer een muur op 2 m: de open stippen zijn de sonar, de dichte stippen de infraroodsensor. In elke ronde combineert de blauwe lijn de twee metingen: het gewicht op de slider voor de sonar, de rest voor de infraroodsensor. Daaronder staat hoeveel de combinatie rond 2 m spreidt, bij elk gewicht. Beweeg de slider.
    """)
    return


@app.cell(hide_code=True)
def explore_weight_cell():
    explore_weight = L.explore("weight", "gewicht van de sonar", lambda w: C.weight_frame(w, L.lang), start=0.5,
                               values=list(C.WEIGHTS), role="",
                               task="Zoek het gewicht voor de sonar waarbij de schatting het minst spreidt.")
    explore_weight
    return


@app.cell(hide_code=True)
def text_after_play():
    mo.md(r"""
    Bij 0 telt alleen de infraroodsensor, en spreidt de schatting 0,1 m. Bij het gewone gemiddelde van 0,5 spreidt de schatting 0,112 m: slechter dan de infraroodsensor alleen. Bij 1 telt alleen de sonar: 0,2 m. De spreiding is het kleinst bij 0,2, met 0,089 m, en 0,2 is precies het aandeel van de sonar bij inverse-variance weighting: 25 / (25 + 100). Geen ander gewogen gemiddelde van de twee metingen spreidt minder.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_fuse():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Twee sensoren, één schatting

        `fuse(z1, var1, z2, var2)` krijgt twee metingen `z1` en `z2` van dezelfde afstand, met de varianties `var1` en `var2` van de sensoren, en moet de gecombineerde schatting en de variantie daarvan geven. De gewichten `w1` en `w2` staan er al. Vul de twee keer `...` in: `estimate`, het gewogen gemiddelde van de twee metingen, en `variance`, de variantie van de schatting. De functie geeft allebei terug met `return estimate, variance`. De check roept `fuse(2.30, 0.04, 2.05, 0.01)` aan, de sonar en de infraroodsensor, en probeert vijf andere paren, waaronder twee even goede sensoren en twee metingen met dezelfde uitkomst. Het plaatje tekent beide metingen en je schatting als klokvormen.
        """),
        L.task("Vul de twee keer `...` in, zodat `fuse` de gecombineerde schatting en de variantie daarvan geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fuse():
    box_fuse = L.code_box("fuse", lines=8)
    box_fuse
    return (box_fuse,)


@app.cell(hide_code=True)
def check_fuse(box_fuse):
    result_fuse = L.check("fuse", box_fuse.value)
    result_fuse
    return (result_fuse,)


@app.cell(hide_code=True)
def hints_fuse():
    L.hints(
        "fuse",
        [
            "Stap 3 en 4 van het recept. Waardoor deel je na het optellen van gewicht keer meting?",
            "`estimate` is `w1 * z1 + w2 * z2`, gedeeld door de som van de gewichten. `variance` is 1 gedeeld door dezelfde som.",
            "`estimate = (w1 * z1 + w2 * z2) / (w1 + w2)` en `variance = ___ / (w1 + w2)`",
        ],
        why="`(w1 * z1 + w2 * z2) / (w1 + w2)` is het gewogen gemiddelde: elke meting telt mee met het eigen gewicht, en door te delen door de som van de gewichten tellen de aandelen op tot 1. `1 / (w1 + w2)` is de variantie van dat gemiddelde, kleiner dan `var1` en kleiner dan `var2`. Voor de sonar en de infraroodsensor is dat 2,1 m met een variantie van 0,008.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_all():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Elk aantal sensoren

        Een zelfrijdende auto meet de afstand tot de voorligger met drie sensoren tegelijk. `CAR_READINGS` bevat de metingen van de camera, de radar en de lidar: 41,0 m, 39,0 m en 40,2 m. `CAR_VARIANCES` bevat de varianties: 4,0 voor de camera, 0,25 voor de radar en 0,04 voor de lidar. `fuse_all(readings, variances)` krijgt twee NumPy-arrays zoals deze, één meting en één variantie per sensor, en moet de gecombineerde schatting en de variantie daarvan geven. Vul de drie keer `...` in: `weights`, één gewicht per sensor, en dan `estimate` en `variance`. Bij arrays deelt `1 / variances` elk element tegelijk, en telt `np.sum` alle elementen van een array op. De check roept `fuse_all(CAR_READINGS, CAR_VARIANCES)` aan, en probeert vier andere sets, waaronder dezelfde auto in dichte mist, waar de lidar even slecht ziet als de camera, en één enkele sensor. Het plaatje tekent elke meting met een lijn van één standaardafwijking naar elke kant, en je schatting eronder.
        """),
        L.task("Vul de drie keer `...` in, zodat `fuse_all` de gecombineerde schatting van alle sensoren en de variantie daarvan geeft."),
    ])
    return


@app.cell(hide_code=True)
def exercise_all():
    box_all = L.code_box("all", lines=10)
    box_all
    return (box_all,)


@app.cell(hide_code=True)
def check_all(box_all):
    result_all = L.check("all", box_all.value)
    result_all
    return (result_all,)


@app.cell(hide_code=True)
def hints_all():
    L.hints(
        "all",
        [
            "Het recept van oefening 1, voor een hele array tegelijk. Wat is het gewicht van elke sensor, en hoe tel je gewicht keer meting op over alle sensoren?",
            "`weights` is `1 / variances`. `weights * readings` vermenigvuldigt element voor element; `np.sum` daarvan, gedeeld door `np.sum(weights)`, is de schatting. De variantie is 1 gedeeld door de som van de gewichten.",
            "`weights = 1 / variances`, `estimate = np.sum(weights * readings) / np.sum(weights)` en `variance = 1 / ___`",
        ],
        why="`1 / variances` geeft elke sensor het gewicht: 0,25 voor de camera, 4 voor de radar en 25 voor de lidar. `np.sum(weights * readings) / np.sum(weights)` is het gewogen gemiddelde, 40,04 m, dicht bij de lidar, en `1 / np.sum(weights)` is de variantie daarvan, 0,034: een standaardafwijking van 0,18 m, kleiner dan de 0,2 m van de lidar. In mist zakt het gewicht van de lidar naar 0,25. De radar beslist dan, en de schatting wordt 39,18 m.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_trust():
    mo.md(r"""
    ### Oefening 3. Welke sensor vertrouw je

    Een zelfrijdende auto heeft een camera, een lidar en een radar. Geef bij elke situatie aan welke sensor de auto daar het meest moet vertrouwen. Vraag je bij elke situatie af: is er kleur nodig, een precieze afstand in het donker, of een blik door slecht weer heen?
    """)
    return


@app.cell(hide_code=True)
def exercise_trust():
    sort_trust = L.sort("trust")
    sort_trust
    return (sort_trust,)


@app.cell(hide_code=True)
def check_trust(sort_trust):
    result_trust = L.check("trust", sort_trust)
    result_trust
    return (result_trust,)


@app.cell(hide_code=True)
def hints_trust():
    L.hints(
        "trust",
        [
            "Vraag bij elke situatie wat het antwoord is: een kleur of een bord, een afstand of vorm op een paar centimeter, of iets achter mist en regen?",
            "Alleen de camera ziet kleur en verf. De lidar heeft eigen licht en meet op een paar centimeter, ook 's nachts. Radiogolven gaan door mist en regen heen, en een radar meet snelheid meteen.",
            "De camera krijgt het verkeerslicht, het verkeersbord en de pijl op de weg; de radar krijgt de auto in mist, de remmende auto en de ___. Wat blijft er over voor de lidar?",
        ],
        why="**Camera:** het verkeerslicht, het verkeersbord, de pijl op de weg. **Lidar:** de stoeprand 's nachts, de geparkeerde fiets, de lage tak. **Radar:** de auto in mist, de remmende auto, de hoosbui. De camera heeft licht nodig en ziet kleur, de lidar meet afstand en vorm in het donker, en de radar kijkt door weer heen en meet snelheid uit de echo.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_drift():
    mo.md(r"""
    ### Oefening 4. Springen en wegdrijven
    """)
    return


@app.cell(hide_code=True)
def choice_drift_cell():
    choice_drift = L.choice(
        "drift",
        question="Een bezorgrobot rijdt door een park met GPS en wielencoders. GPS springt een paar meter rond de echte plek; de wielencoders zijn rustig, en kleine fouten van de encoders tellen op. Waarom gebruikt de robot allebei?",
        options={
            "right": "GPS houdt de wielen bij de echte plek, en de wielen strijken de sprongen van GPS glad",
            "wheels": "De wielen alleen volstaan: een encoder telt elke tick, en na een uur klopt de positie nog steeds",
            "gps": "GPS alleen volstaat buiten",
        },
        correct="right",
        why={
            "right": "GPS drijft niet weg: gemiddeld blijft GPS rond de echte plek. De wielencoders springen niet: van moment tot moment zeggen de encoders goed hoe ver de robot reed. Samen geven de twee een rustige schatting op de goede plek. Verderop in dit domein doet een filter dit op elk moment terwijl de robot rijdt.",
            "wheels": "Elke tick telt, maar slipt een wiel nooit, en is de maat van het wiel precies bekend? Wat worden kleine fouten na een uur?",
            "gps": "GPS springt van seconde tot seconde een paar meter: kan een robot daarmee op een smal pad blijven, en wat gebeurt er onder bomen?",
        },
    )
    choice_drift
    return (choice_drift,)


@app.cell(hide_code=True)
def text_history():
    mo.md(r"""
    ### Waar dit idee vandaan komt

    In 1960 publiceerde Rudolf Kálmán een methode om een veranderende grootheid te schatten uit metingen met ruis: het Kalman-filter. Elke nieuwe meting wordt gecombineerd met de schatting tot dan toe, gewogen met de varianties: het idee van deze les, op elk moment opnieuw. Het team van Stanley Schmidt bij NASA Ames paste het filter aan voor de navigatie van de Apollo-ruimteschepen, met bemanningen naar de maan vanaf 1968. Tegenwoordig combineert een telefoon GPS met de versnellingsmeter en de gyroscoop, en combineert een zelfrijdende auto camera, lidar en radar, vele keren per seconde.
    """)
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat een robot voelt en ziet: sensoren en sensordata](/course/open/rob-sensors?lang=nl) had elke sensor ruis, en in [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) mat de variantie hoeveel. In deze les werd de variantie een gewicht: vertrouw elke sensor naar verhouding van 1 / de variantie, en de fusie verslaat elke sensor apart. Het domein *Robotica en embodied AI* bouwt hierop verder: een robot combineert de wielencoders met een gyroscoop om te weten waar de robot is, en een filter combineert de metingen op elk moment opnieuw terwijl de robot rijdt. Daarna komt *Verandering in kleine stappen: differentiaalvergelijkingen*, over hoe een bewegende robot bij elke kleine tijdstap een beetje verandert.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_drift, result_all, result_fuse, result_trust):
    L.wrap_up(result_fuse, result_all, result_trust, choice_drift)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
