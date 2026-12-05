# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-denoising. Route: course/route/lessen/generatief.yaml. Checks, het netwerk, de opgenomen run en de afbeeldingen: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-denoising", "nl")
    C = L.checks   # de spiraal, de 50 ruisniveaus, het netwerk, de opgenomen run en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Eén getal voor hoe ver je ernaast zit: de loss](/course/open/ml-mse-loss?lang=nl) en [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_mse():
    quick_mse = L.choice(
        "quick-mse",
        question="Een netwerk gokt (1, 0) voor een punt met als goede antwoord (0, 0). Wat is de mean squared error over de twee getallen?",
        options={
            "right": "0,5",
            "sum": "1, de som van de gekwadrateerde verschillen",
            "root": "0,71, de wortel van het gemiddelde van de kwadraten",
            "late": "0,25, het kwadraat van het gemiddelde verschil",
        },
        correct="right",
        why={
            "right": "De verschillen zijn 1 en 0, de kwadraten 1 en 0, en het gemiddelde is 0,5. In deze les gokt het netwerk de ruis in een punt, en de loss is deze mean squared error tussen de gok en de echte ruis.",
            "sum": "De som van de kwadraten is 1, en de mean squared error deelt door het aantal getallen. Wat is het gemiddelde van 1 en 0? Zie [Eén getal voor hoe ver je ernaast zit: de loss](/course/open/ml-mse-loss?lang=nl).",
            "root": "De wortel van het gemiddelde is een andere maat. De mean squared error stopt bij het gemiddelde van de kwadraten: wat is dat voor 1 en 0? Zie [Eén getal voor hoe ver je ernaast zit: de loss](/course/open/ml-mse-loss?lang=nl).",
            "late": "Dat is het gemiddelde van de verschillen, achteraf gekwadrateerd. De mean squared error kwadrateert eerst elk verschil: wat is het gemiddelde van 1² en 0²? Zie [Eén getal voor hoe ver je ernaast zit: de loss](/course/open/ml-mse-loss?lang=nl).",
        },
    )
    quick_mse
    return (quick_mse,)


@app.cell(hide_code=True)
def quick_check_generative():
    quick_generative = L.choice(
        "quick-generative",
        question="Een cijfer getrokken door een generatief model ligt ver van elk trainingscijfer. Wat zegt dat?",
        options={
            "right": "Dat het cijfer nieuw is, niet dat het op een cijfer lijkt",
            "good": "Dat het een goed cijfer is, omdat het geen van de trainingscijfers kopieert",
            "bad": "Dat het model faalde, omdat een goed cijfer dicht bij een trainingscijfer ligt",
        },
        correct="right",
        why={
            "right": "Ver van elk trainingscijfer betekent nieuw, maar ruis ligt ook ver van alle trainingscijfers. Deze les begint bij zulke ruis en maakt van de ruis stap voor stap punten zoals de trainingspunten.",
            "good": "Ver van elk trainingscijfer liggen is niet genoeg: wat ligt er nog meer ver van alle trainingscijfers? Zie [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl).",
            "bad": "Een getrokken cijfer dicht bij een trainingscijfer kan een kopie zijn. Ver weg liggen zegt dat het cijfer nieuw is: zegt het meer? Zie [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl).",
        },
    )
    quick_generative
    return (quick_generative,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Een beeld beschrijven: prompts voor een beeldgenerator](/course/open/gen-image-prompts?lang=nl) begon Stable Diffusion met willekeurige getallen en haalde er in stappen ruis uit, tot er een beeld over was. Stable Diffusion is een diffusion model, net als beeldgeneratoren zoals Imagen en videogeneratoren zoals Sora. Het idee komt uit de natuurkunde: in 2015 leenden Jascha Sohl-Dickstein en collega's het idee van de manier waarop een gas zich verspreidt, en in 2020 lieten Jonathan Ho, Ajay Jain en Pieter Abbeel zien dat het scherpe beelden maakt. In 2021 lieten Prafulla Dhariwal en Alex Nichol zien dat diffusion models de GAN's van [Vervalser tegen detective: een GAN](/course/open/gen-gan?lang=nl) verslaan op beelden. Deze les bouwt een diffusion model in PyTorch op punten in een spiraal: je schrijft hoe ruis erdoor gemengd wordt, de loss van het netwerk dat de ruis gokt, en de weg terug vanuit pure ruis.

    **Een voorbeeld uit het dagelijks leven.** Een druppel inkt in een glas water verspreidt zich tot het hele glas egaal grijs is. Dat verspreiden heet diffusie, en daar komt de naam van het model vandaan. Achteruit afgespeeld zou het grijze water weer samentrekken tot een druppel. Water doet dat nooit; een netwerk kan het wel leren met ruis, met telkens een kleine stap.
    """)
    return


@app.cell(hide_code=True)
def predict_cloud():
    guess_cloud = L.guess(
        "cloud",
        question="Neem de punten van een spiraal: krimp de punten bij elk van 50 niveaus een beetje, en meng er steeds wat meer ruis uit `torch.randn` door. Waar komen de punten na alle 50 niveaus terecht?",
        options={
            "right": "In een ronde wolk rond het midden, voor elk punt dezelfde",
            "far": "Ver buiten de spiraal, bij elk niveau verder weg",
            "blur": "Nog op de spiraal, alleen vager",
        },
        reveal="**In een ronde wolk rond het midden.** Bij niveau 49 is nog 0,0045 van het schone punt over: het punt is gekrompen tot 0,067 van zichzelf, en de rest is ruis met een spreiding van ongeveer 1, net als wat `torch.randn` geeft. Elk punt van de spiraal komt in dezelfde wolk terecht, en de ruis is vergeten waar elk punt vandaan kwam. Zo kan de weg terug beginnen bij `torch.randn`, zonder een punt van de spiraal.",
    )
    guess_cloud
    return (guess_cloud,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Ruis, niveau voor niveau.** Een **diffusion model** maakt nieuwe voorbeelden door ruis ongedaan te maken. Het trainen begint met schone voorbeelden en mengt er ruis door op 50 niveaus, van niveau 0, een beetje ruis, tot niveau 49, bijna alleen ruis. Bij niveau t is een deel `A_BAR[t]` van het schone voorbeeld over: 0,999 bij niveau 0, 0,25 bij niveau 25 en 0,0045 bij niveau 49. Een schoon voorbeeld x₀ met ruis ε uit `torch.randn` wordt, met a voor `A_BAR[t]`:
        """),
        L.formula(r"x_t = \sqrt{a}\, x_0 + \sqrt{1 - a}\, \varepsilon"),
        mo.md(r"""
        De wortels houden de spreiding gelijk: punten met een spreiding van 1 en ruis met een spreiding van 1 geven punten met ruis met weer een spreiding van 1, bij elk niveau. Hier is een handgeschreven 8 uit de trainingscijfers bij zes van de 50 niveaus, met onder elk beeld het deel dat over is:
        """),
        mo.Html(C.strip_svg("nl")),
        mo.md(r"""
        **De ruis leren zien.** Het netwerk van deze les krijgt een punt met ruis (x, y) en het niveau t, en gokt de ruis erin: 3 getallen erin, x, y en t/50, drie hidden layers van 128 neuronen met ReLU, en 2 getallen eruit. Elke trainingsstap neemt 256 punten van de spiraal, een willekeurig niveau voor elk punt, en nieuwe ruis, en de loss is de mean squared error van [Eén getal voor hoe ver je ernaast zit: de loss](/course/open/ml-mse-loss?lang=nl) tussen de gok en de echte ruis:
        """),
        L.formula(r"[[loss:\mathcal{L}]] = \frac{1}{n} \sum \big( [[pred:\hat{\varepsilon}]] - \varepsilon \big)^2"),
        mo.md(r"""
        Ruis uit een voorbeeld halen en houden wat het voorbeeld laat zien heet **denoising**. Met een gok van de ruis kan een netwerk ook denoisen: haal de gegokte ruis uit het punt met ruis, en wat overblijft is een gok van het schone punt.

        **De weg terug.** Iets nieuws maken begint bij 200 punten pure ruis uit `torch.randn`, alsof de punten op niveau 49 liggen. Het netwerk gokt bij elk niveau t, van 49 terug naar 0, de ruis in de punten. Maak de formule ongedaan met de gok, en je krijgt een gok van de schone punten; meng daarna dezelfde gegokte ruis er weer door, één niveau lager. Bij niveau 0 is de gok van de schone punten het resultaat. Met veel ruis is de gok van de schone punten ruw, en elke stap gaat slechts een deel van de weg; de volgende gok, met minder ruis, is beter. Deze weg terug trekt geen nieuwe ruis, en dezelfde pure ruis geeft altijd dezelfde punten: het is de sampler van DDIM, van Jiaming Song, Chenlin Meng en Stefano Ermon (2020). De sampler van Ho en collega's mengt bij elke stap een beetje nieuwe ruis erdoor.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **diffusion model** | een generatief model dat leert ruis ongedaan te maken: bij het trainen gaat er ruis door voorbeelden op veel niveaus, en voor iets nieuws begint het model bij pure ruis en haalt het bij elke stap een beetje weg | Stable Diffusion; het model van deze les, op punten in een spiraal |
        | **denoising** | de ruis uit een voorbeeld halen en houden wat het voorbeeld laat zien | de gegokte ruis uit een punt met ruis gehaald |
        | niveau t | hoeveel ruis erdoor gemengd is, van 0, een beetje, tot 49, bijna alleen ruis | `t = 25` |
        | `A_BAR[t]` | het deel van het schone voorbeeld dat bij niveau t over is | `A_BAR[25]` is 0,2477 |
        | ε (epsilon), `noise` | de ruis om erdoor te mengen: getallen uit `torch.randn` | `noise = torch.randn(256, 2)` |
        | `torch.sqrt(a)` | de wortel van elk getal van een tensor | `torch.sqrt(torch.tensor(0.64))` is `tensor(0.8000)` |
        | `torch.full((n,), t)` | een tensor met `n` keer het getal `t` | `torch.full((3,), 49)` is `tensor([49, 49, 49])` |
        | `A_BAR[t].unsqueeze(1)` | voor een tensor `t` met een niveau per punt: een kolom met het deel van elk punt, zodat elk deel beide getallen van het punt vermenigvuldigt | `A_BAR[torch.tensor([0, 49])].unsqueeze(1)` heeft de vorm (2, 1) |

        De slider loopt de weg terug af met het netwerk dat de course 4.000 stappen trainde, elke keer vanuit dezelfde 200 punten pure ruis. De dunne lijn is de spiraal van de trainingspunten.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_way_cell():
    def _frame(n):
        return C.explore_frame("way", int(n), L.lang)

    explore_way = L.explore("way", "stappen terug", _frame, start=0, values=C.WAY, role="",
                            task="Ga van pure ruis naar het eind van de weg terug. Na hoeveel van de 50 stappen zie je de spiraal voor het eerst?")
    explore_way
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    Het grootste deel van de weg blijven de punten een wolk en trekt de wolk langzaam samen; de spiraal verschijnt pas aan het eind: een ruwe ring na 44 van de 50 stappen, de spiraal zelf na 47. Bij de hoge niveaus mengt elke stap slechts een beetje van de gok erdoor; de laatste paar niveaus halen de meeste ruis weg. Aan het begin ligt 15% van de 200 punten binnen 0,1 van de spiraal, toevallig, en aan het eind 88%.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Een diffusion model trainen en er iets nieuws mee maken:

    1. Leg de niveaus vast: 50 niveaus, en `A_BAR`, het deel van het schone voorbeeld dat bij elk niveau over is.
    2. Maak voorbeelden met ruis: `torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise`, met een willekeurig niveau voor elk voorbeeld en nieuwe ruis uit `torch.randn`.
    3. Train een netwerk dat een voorbeeld met ruis en het niveau krijgt en de ruis gokt; de loss is de mean squared error tussen de gok en de ruis.
    4. Begin voor iets nieuws bij pure ruis en ga van niveau 49 terug naar 0: gok de ruis, reken daarmee het schone voorbeeld uit, en meng de gegokte ruis er weer door, één niveau lager.
    5. Kijk naar wat eruit komt, niet alleen naar de loss: de loss verandert nauwelijks terwijl de samples nog beter worden.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 2 van het recept voor één punt, en de weg terug met de echte ruis. `C.a_bar()` geeft `A_BAR`, de delen van de 50 niveaus. Het punt (0, −1,56) ligt op de spiraal, recht onder het midden. Voor vier niveaus mengt de cel dezelfde ruis erdoor, (0,8, 0,6), en maakt daarna de formule ongedaan met dezelfde ruis. Voer de cel uit.
    """)
    return


@app.cell
def example_noise():
    import torch

    A_BAR = C.a_bar()
    x0 = torch.tensor([[0.0, -1.56]])   # een punt van de spiraal
    noise = torch.tensor([[0.8, 0.6]])
    for t in [0, 10, 25, 49]:
        a = A_BAR[t]
        x = torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise
        # de formule ongedaan gemaakt, met de echte ruis
        back = (x - torch.sqrt(1 - a) * noise) / torch.sqrt(a)
        print(t, round(float(a), 4), x, back)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Bij niveau 0 is het punt nauwelijks verschoven: 0,999 ervan is over. Bij niveau 10 is het deel 0,7883: het punt krimpt tot 0,89 van zichzelf en krijgt 0,46 van de ruis, en komt uit op (0,37, −1,11). Bij niveau 25 is een kwart over, en bij niveau 49 is het punt bijna alleen ruis: (0,80, 0,49), dicht bij (0,8, 0,6). Bij elk niveau geeft `back` weer (0, −1,56): met de echte ruis kan de formule precies ongedaan gemaakt worden. Het netwerk kent de echte ruis niet, alleen een gok, en in Oefening 3 maak je de formule ongedaan met de gok.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_noisy():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Ruis erdoor mengen

        `noisy(x0, noise, a)` krijgt schone punten `x0`, ruis met dezelfde vorm `noise`, en `a`, het deel van de schone punten dat over is, en geeft de punten met ruis. Vervang de `...` achter `return` door de formule uit *Het idee*.

        De check roept `noisy(C.X0, C.NOISE, C.A)` aan: drie punten, (1, 0), (0, −2) en (1,5, 1,5), de ruis erbij, en `a` = 0,64. Daarna nog drie: met `a` = 1, met een eigen deel voor elk punt, en met `a` = 0.
        """),
        L.task("Meng ruis door schone punten, op een niveau."),
    ])
    return


@app.cell(hide_code=True)
def exercise_noisy():
    box_noisy = L.code_box("noisy", lines=5)
    box_noisy
    return (box_noisy,)


@app.cell(hide_code=True)
def check_noisy(box_noisy):
    result_noisy = L.check("noisy", box_noisy.value)
    result_noisy
    return (result_noisy,)


@app.cell(hide_code=True)
def hints_noisy():
    L.hints(
        "noisy",
        [
            "Stap 2 van het recept: de schone punten houden een deel, en de ruis vult de rest aan. Met `a` = 1 hoort er niets te veranderen, en met `a` = 0 hoort alleen de ruis over te blijven.",
            "De formule vermenigvuldigt `x0` met de wortel van `a`, en `noise` met de wortel van `1 - a`. `torch.sqrt` neemt de wortel van een tensor.",
            "`    return torch.sqrt(___) * x0 + torch.sqrt(___) * noise`",
        ],
        why="`torch.sqrt(a) * x0 + torch.sqrt(1 - a) * noise` houdt 0,8 van elk punt en voegt 0,6 van de ruis toe als `a` 0,64 is: (1, 0) wordt (1,1, −0,6). Met de wortels blijft de spreiding bij elk niveau gelijk, en bij niveau 49 lijken de punten op wat `torch.randn` geeft.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_loss():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De loss van de denoiser

        `denoise_loss(net, x0, t, noise)` krijgt een netwerk `net`, een batch schone punten `x0`, een niveau voor elk punt `t`, en ruis voor elk punt `noise`, en geeft de loss van één trainingsstap. In de eerste regel zoekt `a = A_BAR[t].unsqueeze(1)` het deel van elk punt op. Vervang de eerste `...`, achter `x =`, door de punten met ruis, gemaakt met `noisy` uit Oefening 1; daarna laat `guess = net(x, t)` het netwerk de ruis gokken. Vervang de tweede `...`, achter `return`, door de mean squared error tussen `guess` en `noise`. Het vak kent `T`, `A_BAR` en de `noisy` van de course.

        De check roept `denoise_loss(C.NET, C.POINTS, C.LEVELS, C.NOISES)` aan: een ongetraind netwerk, vier punten van de spiraal bij de niveaus 0, 10, 25 en 49, en de ruis erbij. Daarna nog twee batches.
        """),
        L.task("Schrijf de loss van een netwerk dat de ruis gokt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_loss():
    box_loss = L.code_box("loss", lines=8)
    box_loss
    return (box_loss,)


@app.cell(hide_code=True)
def check_loss(box_loss):
    result_loss = L.check("loss", box_loss.value)
    result_loss
    return (result_loss,)


@app.cell(hide_code=True)
def hints_loss():
    L.hints(
        "loss",
        [
            "Stap 2 en 3 van het recept: eerst de punten met ruis, met het deel `a` van elk punt, dan de gok van het netwerk, dan hoe ver de gok van de ruis af zit.",
            "`noisy(x0, noise, a)` maakt de punten met ruis. De mean squared error kwadrateert elk verschil en neemt het gemiddelde: `.mean()` van een tensor geeft het gemiddelde van alle getallen erin.",
            "`    x = noisy(x0, noise, ___)` en `    return ((guess - ___) ** 2).mean()`",
        ],
        why="`noisy(x0, noise, a)` geeft elk punt de ruis van het eigen niveau, en `((guess - noise) ** 2).mean()` is de mean squared error over alle punten en beide getallen: 1,2081 voor het ongetrainde netwerk van de check.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_sample():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De weg terug

        `sample(net, x)` krijgt een getraind netwerk `net` en punten pure ruis `x`, en gaat terug van niveau 49 naar niveau 0: `for t in range(T - 1, -1, -1)` loopt de niveaus af van 49 terug naar 0. Bij elk niveau is `a = A_BAR[t]`, en gokt het netwerk de ruis in `x`: `torch.full((len(x),), t)` geeft het netwerk het niveau één keer voor elk punt, want `len(x)` is het aantal punten. Vervang de eerste `...`, achter `clean =`, door de gok van de schone punten: de formule van `noisy` ongedaan gemaakt, met `guess` als ruis. Vervang de tweede `...` door het deel van het niveau één lager, waar de stap eindigt. Bij niveau 0 houdt de functie `clean`.

        De check roept `sample(C.EARLY_NET, C.START)` aan: het netwerk van de course na de eerste 300 stappen, en 5 punten pure ruis. Daarna 8 andere punten, en één los punt.
        """),
        L.task("Ga terug van pure ruis naar de spiraal, niveau voor niveau."),
    ])
    return


@app.cell(hide_code=True)
def exercise_sample():
    box_sample = L.code_box("sample", lines=12)
    box_sample
    return (box_sample,)


@app.cell(hide_code=True)
def check_sample(box_sample):
    result_sample = L.check("sample", box_sample.value)
    result_sample
    return (result_sample,)


@app.cell(hide_code=True)
def hints_sample():
    L.hints(
        "sample",
        [
            "Stap 4 van het recept: reken met `guess` de schone punten uit, en meng `guess` er weer door, één niveau lager.",
            "`noisy` gaf `x = torch.sqrt(a) * clean + torch.sqrt(1 - a) * guess`. Los dat op naar `clean`: haal het deel met de ruis eraf, en deel daarna. Eén niveau lager dan `t` is `t - 1`.",
            "`        clean = (x - torch.sqrt(1 - a) * ___) / torch.sqrt(___)` en `            x = noisy(clean, guess, A_BAR[___])`",
        ],
        why="`(x - torch.sqrt(1 - a) * guess) / torch.sqrt(a)` maakt `noisy` ongedaan met de gegokte ruis, en `noisy(clean, guess, A_BAR[t - 1])` mengt de ruis er weer door, één niveau lager: 49 keer, en bij niveau 0 blijft alleen `clean` over. Zo eindigt 88% van de 200 punten van de slider binnen 0,1 van de spiraal, met het netwerk dat de course 4.000 stappen trainde.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    Druk op de knop: het netwerk van de course traint 4.000 stappen met je `denoise_loss`, op dezelfde batches als de run van de slider. De grafiek meet de loss elke 50 stappen, op dezelfde 2.000 punten met ruis, en ernaast zie je wat het netwerk op dat moment maakt van dezelfde 200 punten pure ruis.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    train_button = mo.ui.run_button(label="Train mijn denoiser 4.000 stappen")
    train_button
    return (train_button,)


@app.cell(hide_code=True)
def demo_train(box_loss, result_loss, train_button):
    if not train_button.value:
        _out = mo.md("*Druk op de knop om het netwerk te trainen met je `denoise_loss`.*")
    else:
        _mine = result_loss.state == "correct"
        _fn = C.learner_loss(box_loss.value) if _mine else C.denoise_loss
        _live = L.live(C.demo_labels(L.lang), C.STEPS, role="loss", low=C.DEMO_LOW, high=C.DEMO_HIGH, window=3,
                       key=C.demo_key(L.lang))
        _now = {}
        _live.watch(lambda: C.now_picture(_now["net"], _now["run"]["done"], L.lang))
        _live.line("**Trainen** …")
        _r = C.demo_run(_fn, _live, L.lang, now=_now)
        if _r == "error":
            _out = _live.stopped("*Je `denoise_loss` gaf een fout tijdens de run. Haalt je functie de check nog?*")
        elif _r == "slow":
            _out = _live.stopped("*De run duurde langer dan twee minuten. Doet je `denoise_loss` meer werk dan nodig?*")
        else:
            _end = C.final(_r)
            _who = "je `denoise_loss`" if _mine else "de `denoise_loss` van de course, want jouw functie haalt de check nog niet"
            _out = mo.vstack([
                L.explore("rewind", "stappen", lambda _v: C.rewind_frame(_r, _live, int(_v), L.lang), start=C.STEPS,
                          values=C.REWIND, role="",
                          task="Ga terug naar 0, en daarna weer vooruit: wanneer verschijnt de spiraal voor het eerst, en hoeveel verandert de loss daarna nog?"),
                mo.md(f"Run met {_who}. Na 4.000 stappen ligt {C.percent(_end['on'], 'nl')} van de 200 punten binnen 0,1 van de spiraal, en is de loss {C.number(_end['loss'], 'nl', 2)}."),
            ])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    De loss daalt snel in de eerste 50 stappen, van 1,02 naar 0,39, en verandert daarna nauwelijks: 0,34 na 1.000 stappen en 0,31 na 4.000. De punten vertellen iets anders: na 1.000 stappen ligt 48% op de spiraal, en na 4.000 stappen 88%. De loss kan niet naar 0, want bij de laagste niveaus is er zo weinig ruis dat de ruis nauwelijks te onderscheiden is van de kleine spreiding van de punten rond de spiraal. Bij het trainen van een diffusion model kijk je naar de samples, en niet alleen naar de loss.
    """)
    return


@app.cell(hide_code=True)
def text_few():
    mo.md(r"""
    ### Oefening 4. Minder stappen

    Elke stap van de weg terug laat het netwerk één keer rekenen, en het netwerk van Stable Diffusion is veel groter dan dit netwerk. Stable Diffusion neemt meestal 25 tot 50 stappen, en met LCM-LoRA had de course 4 stappen nodig. De slider maakt punten met het netwerk dat de course trainde, in 1 tot 50 stappen, met de niveaus gelijk verdeeld van 49 tot 0.
    """)
    return


@app.cell(hide_code=True)
def explore_few_cell():
    def _frame(n):
        return C.explore_frame("few", int(n), L.lang)

    explore_few = L.explore("few", "stappen", _frame, start=1, values=C.FEW, role="",
                            task="Ga van 1 stap naar 50. Met hoe weinig stappen komen de meeste punten op de spiraal, en waar komen de punten terecht met 1 stap?")
    explore_few
    return


@app.cell(hide_code=True)
def text_after_few():
    mo.md(r"""
    Met 10 stappen komt 74% van de punten op de spiraal, en met 25 stappen 86%, bijna net zoveel als met 50. Met 1 stap lukt dat slechts bij 10%: in één keer van pure ruis naar de gok van het netwerk voor de schone punten, en de punten komen in een kluit binnen de spiraal.
    """)
    return


@app.cell(hide_code=True)
def choice_one_step_cell():
    choice_one_step = L.choice(
        "one-step",
        question="In één stap vanuit pure ruis komt de gok van het netwerk voor de schone punten in een kluit binnen de spiraal, terwijl hetzelfde netwerk in 50 stappen 88% van de punten op de spiraal zet. Waarom?",
        options={
            "right": "Vanuit pure ruis kan het netwerk slechts het gemiddelde gokken van alle punten onder de ruis",
            "levels": "Het netwerk leerde alleen de niveaus met weinig ruis, want de training liet de hoge niveaus weg",
            "small": "De mean squared error straft grote gokken af, en het netwerk houdt de gokken klein",
            "size": "Een netwerk met drie hidden layers van 128 neuronen is te klein om in één keer te onthouden waar de spiraal loopt",
        },
        correct="right",
        why={
            "right": "Bij niveau 49 is bijna niets van het schone punt over, en een punt met ruis zegt nauwelijks iets over waar het op de spiraal vandaan kwam. De gok met de kleinste gekwadrateerde fout is dan het gemiddelde van alle punten waar het punt vandaan kan komen, en dat gemiddelde ligt binnen de spiraal. Elke stap van de weg terug gaat slechts een deel van de weg naar de gok, en met minder ruis is de volgende gok scherper.",
            "levels": "Elke trainingsstap trekt voor elk punt een niveau van 0 tot 49, en ook de hoge niveaus zijn getraind. Wat kan een gok vanuit pure ruis weten over waar een punt vandaan kwam?",
            "small": "De loss straft elke gok ver van de ruis af, groot of klein: bij niveau 49 gokt het netwerk de ruis goed, met een loss van 0,007. Wat kan het netwerk daar zeggen over het schone punt?",
            "size": "Hetzelfde netwerk zet in 50 stappen 88% van de punten op de spiraal: het netwerk weet waar de spiraal loopt. Wat kan een gok vanuit pure ruis weten over waar een punt vandaan kwam?",
        },
    )
    choice_one_step
    return (choice_one_step,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De mean squared error van [Eén getal voor hoe ver je ernaast zit: de loss](/course/open/ml-mse-loss?lang=nl) trainde hier een netwerk om ruis te gokken, een kleine stapel layers met ReLU zoals in [Project: een MLP dat handgeschreven cijfers leest](/course/open/torch-mlp-digits?lang=nl). Net als de generator van [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl) trekt een diffusion model nieuwe voorbeelden, alleen begint een diffusion model bij pure ruis en haalt het de ruis niveau voor niveau weg. En net als in [Loss curves lezen](/course/open/torch-loss-curves?lang=nl) vertelt de curve alleen niet het hele verhaal: de loss veranderde nauwelijks terwijl de punten steeds beter werden. Hierna komt *Binnen in Stable Diffusion: text encoder, denoiser en decoder*, met een diffusion model voor beelden: dezelfde weg terug, in een klein beeld van getallen, gestuurd door een prompt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_one_step, result_loss, result_noisy, result_sample):
    L.wrap_up(result_noisy, result_loss, result_sample, choice_one_step)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
