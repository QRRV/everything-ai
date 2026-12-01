# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-bci. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-bci", "nl")
    C = L.checks   # average and bits, the made-up pieces of EEG and speller, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl) en [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_eeg():
    quick_eeg = L.choice(
        "quick-eeg",
        question="EEG meet de elektrische activiteit van het brein met elektroden op de hoofdhuid. Waar is EEG goed in?",
        options={
            "right": "Zeggen wanneer het brein reageert, tot op de milliseconde",
            "where": "Zeggen waar in het brein iets gebeurt, tot op de millimeter",
            "blood": "Het bloed volgen, dat pas later komt",
            "deep": "Losse neuronen diep in het brein meten, één voor één, zonder de schedel te openen",
        },
        correct="right",
        why={
            "right": "Goed: EEG zegt scherp wanneer iets gebeurt en vaag waar. Een P300-speller heeft juist dat nodig: een reactie ongeveer 300 ms na een flits.",
            "where": "EEG kijkt vanaf de hoofdhuid naar het brein, door de schedel heen, dus is EEG vaag over waar. Waar is EEG scherp in? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "blood": "Het bloed volgen doet fMRI, seconden na de activiteit. Wat vangt EEG op? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
            "deep": "Elektroden op de hoofdhuid vangen de activiteit van heel veel neuronen tegelijk op, niet van één cel. Waar zijn deze elektroden goed in? Zie [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl).",
        },
    )
    quick_eeg
    return (quick_eeg,)


@app.cell(hide_code=True)
def quick_check_log():
    quick_log = L.choice(
        "quick-log",
        question="Wat geeft `np.log2(8)`?",
        options={
            "half": "`4.0`, de helft van 8",
            "natural": "Ongeveer `2.08`, de natuurlijke logaritme van 8",
            "right": "`3.0`, want 2 tot de macht 3 is 8",
            "power": "`256.0`, want log2 verheft 2 tot de macht van het getal dat je erin stopt",
        },
        correct="right",
        why={
            "right": "Goed: `np.log2` vraagt welke macht van 2 het getal geeft. In deze les telt de macht het aantal bits: een keuze uit 8 opties draagt 3 bits.",
            "half": "Halveren is delen door 2, geen logaritme. Welke macht van 2 geeft 8? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "natural": "Ongeveer 2,08 is `np.log(8)`, de logaritme met grondtal e. Welk grondtal gebruikt `np.log2`? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
            "power": "Dat is `2 ** 8`, het omgekeerde. Welke macht van 2 geeft 8? Zie [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl).",
        },
    )
    quick_log
    return (quick_log,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Sommige mensen denken helder, maar kunnen niet meer bewegen of praten, bijvoorbeeld laat in de ziekte ALS. Een brain-computer interface laat het brein zelf een bericht sturen: een letter op een scherm, een cursor, een woord. Om dat te doen moet het systeem een heel klein signaal in veel ruis vinden, en moet het zeggen hoe snel het werkt, zodat je de ene interface met de andere kunt vergelijken. In deze les neem je in Python het gemiddelde van stukken EEG vol ruis tot er een reactie verschijnt, en tel je hoeveel bits per minuut een speller doorgeeft.

    **Een voorbeeld uit het dagelijks leven.** In een lawaaiig café zegt iemand aan je tafel één keer je naam, en misschien mis je de naam. Herhaalt deze persoon je naam een paar keer, dan vang je de naam wel op: je naam blijft elke keer hetzelfde, terwijl het lawaai eromheen verandert. Wat doet herhalen met de ruis?
    """)
    return


@app.cell(hide_code=True)
def predict_noise():
    guess_noise = L.guess(
        "noise",
        question="Na één flits zwaait de ruis in een verzonnen stuk EEG ongeveer 10 microvolt op en neer. Je neemt het gemiddelde van de stukken na 64 flitsen. Hoe groot is de ruis in het gemiddelde? Antwoord voordat je verder leest.",
        options={
            "same": "Nog steeds ongeveer 10 microvolt: ruis gaat niet weg",
            "half": "Ongeveer 5 microvolt, de helft",
            "right": "Ongeveer 1,25 microvolt: 8 keer kleiner, de wortel uit 64",
            "all": "Ongeveer 0,16 microvolt, 64 keer kleiner, want elke extra flits deelt de ruis nog eens door hetzelfde getal",
        },
        reveal="**Ongeveer 1,25 microvolt.** Het gemiddelde nemen maakt de ruis kleiner met de wortel uit het aantal stukken, dus geven 64 stukken 8 keer minder ruis, niet 64 keer. De reactie op de flits is elke keer hetzelfde, dus blijft de reactie staan. In oefening 1 zie je de reactie uit de ruis opkomen.",
    )
    guess_noise
    return (guess_noise,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Een bericht zonder spieren.** Jonathan Wolpaw en anderen beschreven in 2002 in een overzicht wat een BCI is: een communicatiesysteem waarin de berichten of opdrachten van iemand aan de buitenwereld niet via de gewone uitgangen van het brein gaan, de zenuwen en de spieren. Dat is een **brain-computer interface**, of BCI: een systeem dat hersenactiviteit meet en omzet in opdrachten voor een computer of apparaat, zoals een cursor bewegen, letters typen of een armprothese besturen. Het idee is ouder dan dat overzicht: in 1973 publiceerde Jacques Vidal al *Toward Direct Brain-Computer Communication*.

        **De P300.** In 1965 vonden Sutton en anderen een golf in het EEG: een positieve golf, ongeveer 300 milliseconden na de prikkel op het hoogst. Het overzicht uit 2002 beschrijft wanneer de golf komt: zeldzame of opvallende prikkels, om te horen, te zien of te voelen, tussen veel gewone prikkels, geven in het EEG boven de wandkwab meestal een positieve uitschieter rond 300 ms. P staat voor positief, 300 voor de milliseconden.

        **Te klein om te zien.** Na één flits valt de P300 weg in het EEG op de achtergrond, dat minstens tien keer groter is. De oplossing is de flits te herhalen en het gemiddelde te nemen van de stukken EEG erna, want de P300 komt elke keer op dezelfde manier terug en de ruis niet. Volgens een studie over het middelen van EEG wordt de verhouding tussen signaal en ruis in het ideale geval beter met de wortel uit het aantal stukken in het gemiddelde, als het ERP elke keer hetzelfde is. Een ERP is de reactie van het brein op één gebeurtenis, zoals een flits; de letters komen van de Engelse naam. Zo halveren 4 flitsen de ruis, en maken 64 flitsen de ruis 8 keer kleiner. De stukken EEG in oefening 1 zijn verzonnen, met een P300 van 8 microvolt en minder ruis dan in een echt EEG.

        **De P300-speller.** In 1988 maakten Lawrence Farwell en Emanuel Donchin hier een manier van typen van: *Talking off the top of your head*. Er verschijnt een rooster met letters op een scherm, en de computer vindt de gekozen letter door de rijen en kolommen van het rooster steeds opnieuw te laten oplichten. Een later overzicht beschrijft het rooster als een matrix van zes rijen en zes kolommen. Lichten de rijen of kolommen met de gekozen letter op, dan volgt een P300, en de computer zoekt juist deze P300. Dat is een **P300-speller**: een brain-computer interface voor typen waarbij de rijen en kolommen van een rooster met letters om de beurt oplichten en de P300 na de flitsen van één letter verraadt op welke letter iemand let. Volgens Farwell en Donchin konden proefpersonen zo 12,0 bits doorgeven, of 2,3 letters, per minuut.

        **Twee andere signalen.** Knippert een licht met een vaste frequentie, dan gaat het EEG boven de visuele schors met dezelfde frequentie op en neer. Geef elk doel op een scherm een eigen frequentie, en de frequentie in het EEG laat zien naar welk doel iemand kijkt: dat heet SSVEP, van steady-state visually evoked potential. En een hand bewegen, of het bewegen alleen inbeelden, verandert een ritme van de motorische schors: zulke gebieden laten vaak EEG-activiteit van 8 tot 12 Hz zien, en dat ritme, het mu-ritme, zakt aan de andere kant van het hoofd. Een studie naar het inbeelden van bewegingen vond deze daling bij alle proefpersonen, voor de rechter- en de linkerhand, steeds duidelijk het sterkst aan de andere kant. Deze daling heet ERD, een Engelse afkorting; contralateraal betekent aan de andere kant. Zo kan een BCI links van rechts onderscheiden.

        **Hoe snel?** Wolpaw en anderen tellen de bits in één keuze als B = log2 N + P log2 P + (1 − P) log2[(1 − P)/(N − 1)]. Volgens een later stuk van dezelfde groep is N het aantal mogelijke doelen en P de kans dat het doel wordt geraakt. Een perfecte keuze draagt log2 N bits; fouten halen er wat vanaf. Delen door de duur van één keuze in minuten geeft dan de bits per minuut. Dat is de **information transfer rate**: hoe snel een brain-computer interface informatie doorgeeft, in bits per minuut: de bits van één keuze, uit het aantal opties en het deel van de keuzes dat goed uitvalt, maal het aantal keuzes per minuut. Het overzicht uit 2002 noemt de grens van toen: de beste BCI's haalden hoogstens 10 tot 25 bits per minuut.

        **Binnen de schedel.** Elektroden in of op het brein vangen veel meer op dan elektroden op de hoofdhuid, maar vragen een operatie. In 2023 beschreven Francis Willett en anderen een BCI voor spraak, met kleine roosters van elektroden in de schors van een deelnemer met ALS, voor wie verstaanbaar praten niet meer lukte. De poging tot praten werd omgezet in 62 woorden per minuut, 3,4 keer zo snel als het oude record, en dat komt al in de buurt van een gewoon gesprek, met 160 woorden per minuut.

        De afbeelding laat een speller en twee stukken EEG op dezelfde schaal zien:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Links: het rooster van een P300-speller, met de derde rij opgelicht; de omcirkelde letter P is de letter waar iemand op let. Rechts: het EEG na één flits van een rij met P gaat wild op en neer, en het gemiddelde na 64 flitsen is rustig, met een kleine bult bij 300 milliseconden, de P300.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **brain-computer interface** | BREEN-kom-PJOE-ter IN-ter-fees | een systeem dat hersenactiviteit meet en omzet in opdrachten voor een computer of apparaat, zoals een cursor bewegen, letters typen of een armprothese besturen | `C.idea_picture(L.lang)` |
        | **P300-speller** | pee-drie-HON-derd-SPEL-ler | een brain-computer interface voor typen waarbij de rijen en kolommen van een rooster met letters om de beurt oplichten en de P300 na de flitsen van één letter verraadt op welke letter iemand let | `average(trials)` |
        | **information transfer rate** | in-fer-MEE-sjun TRANS-fur REET | hoe snel een brain-computer interface informatie doorgeeft, in bits per minuut: de bits van één keuze, uit het aantal opties en het deel van de keuzes dat goed uitvalt, maal het aantal keuzes per minuut | `bits(n, p)` |
        """),
        L.watch_out("Een BCI leest een paar signalen, geen gedachten. Een P300-speller vindt welke flits een reactie kreeg, en verder niets."),
        L.watch_out("De stukken EEG en de speller in oefening 1 en 2 zijn verzonnen, met minder ruis dan een echt EEG; een echte speller heeft meer flitsen nodig en moet het signaal zorgvuldig schoonmaken."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een P300-speller, voor één letter:

    1. Laat de rijen en de kolommen van het rooster een voor een oplichten, een paar rondes lang, en knip het stuk EEG na elke flits uit.
    2. Neem het gemiddelde van de stukken van elke rij en van elke kolom: de ruis krimpt, en de P300 blijft.
    3. Kies de rij en de kolom met de grootste bult rond 300 ms na de flits: de letter op het kruispunt van deze rij en kolom is de keuze.
    4. Tel de bits van één keuze uit het aantal opties en het deel dat goed uitvalt, en deel door de tijd voor één keuze.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 4 voor perfecte keuzes: `np.log2` geeft de bits in een keuze uit 2, 4 en 36 opties. Voer de cel uit.
    """)
    return


@app.cell
def example_bits():
    import numpy as np

    for n in [2, 4, 36]:
        print(n, np.log2(n))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Een keuze uit 2 opties draagt 1 bit, uit 4 opties 2 bits, en uit de 36 letters van een speller ongeveer 5,17 bits. Kiest een speller elke 10 seconden een letter, zonder fouten, dan geeft de speller 6 keer 5,17 bits per minuut door, ongeveer 31,0. In oefening 1 schrijf je stap 2, het gemiddelde. In oefening 2 voeg je toe wat fouten kosten, en laat de afbeelding zien hoeveel rondes flitsen de meeste bits per minuut geven.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_average():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het gemiddelde van de flitsen

        `average(trials)` krijgt `trials`, de stukken EEG na een aantal flitsen: één rij per flits, en één kolom per moment na de flits. `import numpy as np` laadt NumPy, en de regel `trials = np.array(trials)` maakt van `trials` een array. De laatste regel hoort het gemiddelde van elke kolom terug te geven: één getal per moment, over alle flitsen. Vervang de `...`.

        De check roept `average([[1, 3], [5, 7]])` aan, twee flitsen van elk twee momenten, wat `[3.0, 5.0]` moet geven. Daarna `average([[4, -2, 0], [0, 2, 6]])`, wat `[2.0, 0.0, 3.0]` moet geven, en `average([[5, 1], [-5, 1]])`, wat `[0.0, 1.0]` moet geven. Daarna meer flitsen, en één losse flits.
        """),
        L.task("Neem het gemiddelde van de stukken EEG."),
    ])
    return


@app.cell(hide_code=True)
def exercise_average():
    box_average = L.code_box("average", lines=7)
    box_average
    return (box_average,)


@app.cell(hide_code=True)
def check_average(box_average):
    result_average = L.check("average", box_average.value)
    result_average
    return (result_average,)


@app.cell(hide_code=True)
def hints_average():
    L.hints(
        "average",
        [
            "`trials` is een array met één rij per flits en één kolom per moment. `.mean` neemt een gemiddelde, en `axis` zegt in welke richting: de ene richting gaat langs de rijen omlaag en geeft één getal per kolom, de andere gaat langs elke rij en geeft één getal per rij.",
            "Reken het na met `average([[1, 3], [5, 7]])`: het eerste moment heeft 1 en 5, met als gemiddelde 3; het tweede heeft 3 en 7, met als gemiddelde 5. Dus verwacht de check `[3.0, 5.0]`.",
            "`    return ___`",
        ],
        why="`trials.mean(axis=0)` gaat langs de rijen omlaag: voor elk moment het gemiddelde over alle flitsen. De P300 is na elke flits van de gekozen rij hetzelfde, dus blijft de P300 staan, terwijl plus en min in de ruis elkaar opheffen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_bits():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Bits per keuze

        `bits(n, p)` geeft de bits in één keuze uit `n` opties, als een deel `p` van de keuzes goed uitvalt. Net als in oefening 1 begint de code met `import numpy as np`. Bij `p == 1` is elke keuze goed, en geeft de functie `np.log2(n)`. Anders telt de laatste regel drie stukken van de formule op: `np.log2(n)`, `p * np.log2(p)` en `miss`, het stuk voor de missers. De regel `miss = ...` hoort dat stuk te geven: het deel dat fout gaat, `1 - p`, maal de log2 van wat elk van de `n - 1` foute opties van dat deel krijgt. Vervang de `...`.

        De check roept `bits(2, 0.5)` aan, twee opties en de helft van de keren goed, wat niet beter is dan gokken, dus moet het `0.0` geven. Daarna `bits(2, 0.75)`, wat ongeveer `0.1887` moet geven, en `bits(2, 0.9)`, ongeveer `0.531`. Daarna andere aantallen opties, zoals de 36 letters van een speller.
        """),
        L.task("Tel de bits van één keuze."),
    ])
    return


@app.cell(hide_code=True)
def exercise_bits():
    box_bits = L.code_box("bits", lines=9)
    box_bits
    return (box_bits,)


@app.cell(hide_code=True)
def check_bits(box_bits):
    result_bits = L.check("bits", box_bits.value)
    result_bits
    return (result_bits,)


@app.cell(hide_code=True)
def hints_bits():
    L.hints(
        "bits",
        [
            "`p` is het deel van de keuzes dat goed uitvalt, dus gaat `1 - p` fout, en de missers verdelen zich gelijk over de `n - 1` foute opties: elke foute optie krijgt een deel `(1 - p) / (n - 1)`. `np.log2` geeft de logaritme met grondtal 2. `miss` is het deel dat fout gaat, maal de log2 van het deel dat elke foute optie krijgt.",
            "Reken het na met `bits(2, 0.75)`: een kwart gaat fout, helemaal naar de ene foute optie, en de log2 van 0,25 is -2, dus voegen de missers 0,25 maal -2 toe, en dat is -0,5. Tel daar 1 bit voor twee opties bij op, en 0,75 maal de log2 van 0,75, ongeveer -0,31: de check verwacht ongeveer `0.1887`.",
            "`    miss = ___`",
        ],
        why="`(1 - p) * np.log2((1 - p) / (n - 1))` is het deel van de missers maal de log2 van wat elke foute optie krijgt. Deze term is nooit groter dan 0, dus halen fouten altijd bits weg. Zitten de goede keuzes op kansniveau, één op de `n`, dan blijft er niets over.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Veel opties of snelle keuzes

    Gebruik wat je weet over de information transfer rate.
    """)
    return


@app.cell(hide_code=True)
def choice_which_faster():
    choice_which = L.choice(
        "which",
        question="Speller A kiest uit 36 letters, heeft 80% van de keren gelijk en doet 10 seconden over een letter. Schakelaar B antwoordt alleen ja of nee, maar heeft altijd gelijk en doet 2 seconden over een antwoord. Welke geeft meer bits per minuut door?",
        options={
            "many": "A, want 36 opties dragen meer bits dan 2",
            "right": "B: 30 bits per minuut, tegen ongeveer 20,5 voor A",
            "same": "Allebei evenveel, want de fouten van A en de paar opties van B heffen elkaar helemaal op als je de formule uitrekent",
            "none": "Geen van beide: een BCI geeft geen bits door",
        },
        correct="right",
        why={
            "right": "Goed: A draagt ongeveer 3,42 bits per letter, 6 keer per minuut, samen ongeveer 20,5; B draagt 1 bit, 30 keer per minuut. Snel en zeker kan winnen van veel opties. Welke zou je kiezen voor iemand die snel moe wordt?",
            "many": "Elke letter van A draagt inderdaad meer bits, ongeveer 3,42, maar A maakt 6 keuzes per minuut, en B maakt er 30. Wat krijg je als je vermenigvuldigt?",
            "same": "Reken het uit: A geeft ongeveer 3,42 bits, 6 keer per minuut, en B geeft 1 bit, 30 keer per minuut. Is dat hetzelfde?",
            "none": "Een BCI met goede keuzes geeft informatie door, en de formule telt deze informatie in bits. Hoeveel bits per minuut geven A en B?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Neuronen, synapsen en hersengebieden](/course/open/neuro-neurons?lang=nl) vuurden neuronen spikes; het EEG vangt de activiteit van heel veel neuronen tegelijk op, en dat maakt het EEG zo vol ruis. In [Een geest meten: reactietijden en hersenscans](/course/open/cog-experiments?lang=nl) zag je dat EEG scherp zegt wanneer iets gebeurt: juist wat een P300-speller nodig heeft. In [Exponenten en logaritmen](/course/open/math-exp-log?lang=nl) leerde je `np.log2` kennen, dat hier bits telt. In [Willekeurige getallen en seeds](/course/open/np-random?lang=nl) gaf een generator met een vaste seed elke keer dezelfde getallen, en zo maakte de course de stukken EEG van deze les. In *Neuro-ethiek en neurorechten* vraag je wie zulke hersendata mag opnemen, bewaren en ontcijferen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_average, result_bits):
    L.wrap_up(result_average, result_bits, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
