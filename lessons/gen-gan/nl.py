# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-gan. Route: course/route/lessen/generatief.yaml. Checks, de GAN, de opgenomen runs en de plaatjes: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gen-gan", "nl")
    C = L.checks   # de acht plekken, de twee netwerken, de opgenomen runs en de plaatjes


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Kansen scoren met de log: log loss](/course/open/ml-log-loss?lang=nl) en [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_log_loss():
    quick_log_loss = L.choice(
        "quick-log-loss",
        question="Een model geeft kans 0,9 dat een voorbeeld label 1 heeft, en het label is 0. Wat is de log loss van dat ene voorbeeld?",
        options={
            "right": "−log(0,1), ongeveer 2,3",
            "near": "−log(0,9), ongeveer 0,1",
            "plain": "0,9, de kans zelf",
            "zero": "0, want het model gaf een antwoord",
        },
        correct="right",
        why={
            "right": "Bij label 0 gaf het model 1 − 0,9 = 0,1 aan wat er echt gebeurde, en log loss is de verrassing daarvan: −log(0,1), ongeveer 2,3. In deze les is de loss van de discriminator voor een vervalsing precies dit: een vervalsing heeft label 0.",
            "near": "−log(0,9) is de loss bij label 1. Hier is het label 0: welke kans gaf het model daaraan? Zie [Kansen scoren met de log: log loss](/course/open/ml-log-loss?lang=nl).",
            "plain": "Log loss neemt −log van een kans: welke kans gaf het model aan wat er echt gebeurde? Zie [Kansen scoren met de log: log loss](/course/open/ml-log-loss?lang=nl).",
            "zero": "Log loss is alleen 0 als het model kans 1 gaf aan wat er echt gebeurde. Zie [Kansen scoren met de log: log loss](/course/open/ml-log-loss?lang=nl).",
        },
    )
    quick_log_loss
    return (quick_log_loss,)


@app.cell(hide_code=True)
def quick_check_generative():
    quick_generative = L.choice(
        "quick-generative",
        question="Wat doet een generatief model als het van de voorbeelden geleerd heeft?",
        options={
            "right": "Het trekt nieuwe voorbeelden, verspreid zoals de voorbeelden waarvan het leerde",
            "label": "Het geeft elk nieuw voorbeeld het label van het trainingsvoorbeeld dat er het meest op lijkt",
            "copy": "Het geeft de vaakst geziene trainingsvoorbeelden terug, in een nieuwe volgorde",
        },
        correct="right",
        why={
            "right": "Een generatief model leert hoe de voorbeelden verspreid zijn en trekt daaruit nieuwe, zoals nieuwe cijfers uit 50 groepen. De GAN van deze les trekt nieuwe punten, en leert op een andere manier waar de punten horen.",
            "label": "Een label geven doet een classifier. Wat maakte de generator van cijfers? Zie [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl).",
            "copy": "Een kopie wil een generatief model juist vermijden: het dichtstbijzijnde trainingsvoorbeeld liet zien of een getrokken cijfer nieuw was. Zie [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl).",
        },
    )
    quick_generative
    return (quick_generative,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De scherpste gegenereerde beelden kwamen tot ongeveer 2021 van generative adversarial networks, of GAN's; daarna namen diffusion models het over, het onderwerp van de volgende les. In 2019 maakte StyleGAN foto's van gezichten van niet-bestaande mensen, nauwelijks van echte foto's te onderscheiden. De truc van een GAN: een netwerk leert wat er echt uitziet van een tweede netwerk, dat tegelijk leert, in plaats van een vaste score. De truc leeft voort: de autoencoder van Stable Diffusion zet het kleine latente beeld om in pixels en is getraind met een discriminator ernaast. Deze les bouwt een GAN in PyTorch op punten in een ring, en laat zien waarom GAN's bekendstaan als lastig te trainen.

    **Een voorbeeld uit het dagelijks leven.** Een vervalser maakt bankbiljetten, en een kassamedewerker controleert de biljetten. De vervalser leert van elk onderschept biljet wat het verraadde, en de kassamedewerker leert van elk biljet dat erdoor glipt beter te kijken. In de paper uit 2014 over GAN's vergelijken Ian Goodfellow en collega's de twee netwerken op dezelfde manier met vervalsers en de politie.
    """)
    return


@app.cell(hide_code=True)
def predict_tell():
    guess_tell = L.guess(
        "tell",
        question="Stel dat de generator zo goed wordt dat de vervalsingen precies zo over de ring verspreid zijn als de echte punten. Wat kan de discriminator dan het best zeggen bij elk punt?",
        options={
            "right": "0,5 bij elk punt",
            "sure": "1 bij de echte punten en 0 bij de vervalsingen",
            "zero": "0 bij elk punt: elk punt kan nep zijn",
        },
        reveal="**0,5 bij elk punt.** Een vervalsing en een echt punt op dezelfde plek zien er hetzelfde uit, en de discriminator kan niet beter dan een munt: 0,5 bij elk punt. De loss is dan −log 0,5 voor de echte punten plus −log(1 − 0,5) voor de vervalsingen: 2 log 2, ongeveer 1,39. In een werkende GAN blijft de loss van de discriminator dicht bij dat getal terwijl de vervalsingen beter worden: geen van beide netwerken wint.",
    )
    guess_tell
    return (guess_tell,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee netwerken, één spel.** Een **generative adversarial network**, of GAN, heeft twee netwerken. De **generator** maakt van willekeurige getallen een nepvoorbeeld: hier gaan 2 getallen uit `torch.randn` erin, en komt er een punt (x, y) uit. De **discriminator** krijgt een punt en geeft één getal; `torch.sigmoid` van dat getal is de kans dat het punt echt is. Beide zijn kleine netwerken zoals in [Layers als modules: nn.Linear](/course/open/torch-nn-module?lang=nl), met twee hidden layers van 32 neuronen en ReLU. De echte punten liggen rond acht plekken in een ring, op een afstand van 2 van het midden.
        """),
        mo.Html(C.game_picture("nl")),
        mo.md(r"""
        **Om de beurt.** Elke stap neemt een batch van 128 echte punten en 128 willekeurige getallen, en de generator maakt er 128 vervalsingen van. Eerst zet de discriminator een stap: de loss is de log loss van [Kansen scoren met de log: log loss](/course/open/ml-log-loss?lang=nl), met label 1 voor de echte punten en label 0 voor de vervalsingen. Daarna zet de generator een stap met dezelfde vervalsingen, beoordeeld door de discriminator zoals het netwerk na de eigen stap is: de loss is de log loss van de vervalsingen met label 1, het antwoord dat de generator wil. Met `p_real` en `p_fake` voor wat de discriminator zegt, en een gemiddelde over de n punten van een batch:
        """),
        L.formula(r"[[loss:\mathcal{L}_D]] = -\frac{1}{n} \sum \log [[pred:p_{\text{real}}]] - \frac{1}{n} \sum \log (1 - [[pred:p_{\text{fake}}]]) \qquad [[loss:\mathcal{L}_G]] = -\frac{1}{n} \sum \log [[pred:p_{\text{fake}}]]"),
        mo.md(r"""
        Zo leert de generator alleen via de discriminator waar de echte punten liggen: zelf krijgt de generator nooit een echt punt.

        **De weg terug doorknippen.** In de beurt van de discriminator hoort alleen de discriminator te leren. Maar `fake` onthoudt dat de generator het punt maakte, en `backward` zou doorgaan tot in de weights van de generator. `fake.detach()` geeft dezelfde getallen zonder de weg terug. In de beurt van de generator is de weg terug juist nodig: de gradient gaat van de loss door de discriminator tot in de generator, en alleen de optimizer van de generator zet een stap.

        **Geen winnaar.** Zijn de vervalsingen verspreid zoals de echte punten, dan kan de discriminator niet beter dan 0,5 bij elk punt, en is de loss 2 log 2, ongeveer 1,39. De losses van een GAN dalen niet tot 0 zoals in [Loss curves lezen](/course/open/torch-loss-curves?lang=nl): de losses gaan op en neer terwijl de twee netwerken elkaar achternazitten.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **generative adversarial network** (GAN) | een generatief model van twee netwerken, tegen elkaar in getraind: een generator maakt vervalsingen, en een discriminator onderscheidt vervalsingen van echte voorbeelden | de GAN van deze les, op acht plekken in een ring |
        | **generator** | het netwerk van een GAN dat van willekeurige getallen een nepvoorbeeld maakt | `G(z)`: 2 willekeurige getallen erin, een punt eruit |
        | **discriminator** | het netwerk van een GAN dat de kans geeft dat een voorbeeld echt is | `torch.sigmoid(D(points))` |
        | `torch.randn(n, 2)` | een tensor van `n` rijen met 2 willekeurige getallen rond 0, de meeste tussen −2 en 2 | `z = torch.randn(128, 2)` |
        | `torch.sigmoid(x)` | de sigmoid van elk getal van een tensor: tussen 0 en 1 | `torch.sigmoid(torch.tensor([0.0]))` is `tensor([0.5000])` |
        | `torch.log(p)` | de log van elk getal van een tensor | `torch.log(p_real)` |
        | `fake.detach()` | dezelfde getallen, zonder de weg terug naar wat de getallen maakte: `backward` stopt daar | `D(fake.detach())` |
        | `torch.optim.Adam(params, lr=0.005, betas=(0.5, 0.999))` | een optimizer zoals SGD, maar met een eigen stapgrootte voor elke weight; [Adam](/course/open/opt-adam?lang=nl) legt uit hoe | de optimizer van beide netwerken hier |

        De slider speelt de run van de course met deze GAN af, 1.000 stappen van de code uit Oefening 3. Je ziet 200 vervalsingen, altijd uit dezelfde willekeurige getallen, de echte punten als open rondjes, en als grijze achtergrond wat de discriminator zegt: donkerder waar het netwerk echt zegt.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_ring_cell():
    def _frame(n):
        return C.explore_frame("adam", int(n), L.lang)

    explore_ring = L.explore("ring", "stappen", _frame, start=0, values=C.RING_STOPS, role="",
                             task="Ga van 0 naar 1.000 stappen. Waar zegt de discriminator bij elke stop echt, en waar liggen de vervalsingen bij de volgende stop?")
    explore_ring
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    De vervalsingen gaan naar waar de discriminator echt zegt, en al snel zegt de discriminator daar nep: de donkere achtergrond schuift weg van de vervalsingen, en de vervalsingen volgen. Na 500 stappen gaan de vervalsingen de ring rond, door de plekken en ertussen; na 1.000 stappen liggen de meeste op een plek, want tussen de plekken blijft de discriminator nep zeggen.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo train je een GAN:

    1. Maak een generator, met willekeurige getallen erin en een voorbeeld eruit, en een discriminator, met een voorbeeld erin en één getal eruit. Geef elk netwerk een eigen optimizer.
    2. Neem voor elke stap een batch echte voorbeelden en een batch willekeurige getallen, en maak de vervalsingen: `fake = G(z)`.
    3. De beurt van de discriminator: `torch.sigmoid` van de uitvoer voor de echte voorbeelden en voor `fake.detach()`, log loss met label 1 voor de echte en label 0 voor de vervalsingen, en dan `zero_grad`, `backward` en `step` van de optimizer van de discriminator.
    4. De beurt van de generator: opnieuw `torch.sigmoid(D(fake))`, met de discriminator zoals het netwerk nu is, log loss met label 1, en dan `zero_grad`, `backward` en `step` van de optimizer van de generator.
    5. Kijk naar de vervalsingen, niet alleen naar de losses: een loss van de discriminator rond 2 log 2 betekent geen onderscheid, en vervalsingen op slechts een paar plaatsen betekenen dat de generator een paar plekken vond waar de discriminator in trapt.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 1 en 2 van het recept, en het eerste oordeel van de discriminator. `C.nets()` maakt de generator `G` en de discriminator `D` van de course, zonder training, en `C.real_points(4)` trekt 4 echte punten. Voer de cel uit.
    """)
    return


@app.cell
def example_gan():
    import torch

    G, D = C.nets()
    torch.manual_seed(0)
    real = C.real_points(4)
    z = torch.randn(4, 2)
    fake = G(z)
    print(real)
    print(fake)
    print(fake.detach())
    # wat de discriminator zegt: de kans dat elk punt echt is
    p_real = torch.sigmoid(D(real))
    p_fake = torch.sigmoid(D(fake))
    print(p_real)
    print(p_fake)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De 4 echte punten liggen bij de plekken, op een afstand van ongeveer 2 van het midden. De 4 vervalsingen van de ongetrainde generator liggen dicht bij elkaar rond (−0,15, 0), midden in de ring. `grad_fn=<AddmmBackward0>` achter de vervalsingen zegt dat de weg terug naar de generator er nog is; `fake.detach()` print dezelfde getallen zonder de weg terug. De ongetrainde discriminator zegt tussen 0,46 en 0,48 bij alle 8 punten: het netwerk kan de punten nog niet onderscheiden. De loss voor deze punten ligt dicht bij 2 log 2; in Oefening 1 schrijf je de functie om de loss uit te rekenen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_dloss():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De loss van de discriminator

        `d_loss(p_real, p_fake)` krijgt de kansen die de discriminator geeft aan een batch echte punten en aan een batch vervalsingen, als tensors, en geeft de loss van de discriminator als één getal. Vervang de eerste `...`, na `loss_real =`, door de log loss van de echte punten, met label 1, als gemiddelde, en de tweede, na `loss_fake =`, door de log loss van de vervalsingen, met label 0, als gemiddelde.

        De check roept `d_loss(C.P_REAL, C.P_FAKE)` aan: wat een discriminator zegt bij vier echte punten, 0,9, 0,6, 0,8 en 0,7, en bij vier vervalsingen, 0,2, 0,5, 0,1 en 0,4. Daarna drie verzonnen paren, één met 0,5 voor beide.
        """),
        L.task("Schrijf de loss van de discriminator van een GAN."),
    ])
    return


@app.cell(hide_code=True)
def exercise_dloss():
    box_dloss = L.code_box("dloss", lines=7)
    box_dloss
    return (box_dloss,)


@app.cell(hide_code=True)
def check_dloss(box_dloss):
    result_dloss = L.check("dloss", box_dloss.value)
    result_dloss
    return (result_dloss,)


@app.cell(hide_code=True)
def hints_dloss():
    L.hints(
        "dloss",
        [
            "Stap 3 van het recept: log loss is −log van de kans op het goede antwoord, als gemiddelde. Bij een echt punt is het goede antwoord echt, label 1; bij een vervalsing is het nep, label 0.",
            "`torch.log(p_real)` geeft de log van elke kans, en `.mean()` het gemiddelde. Bij een vervalsing is de kans op het goede antwoord niet wat de discriminator zegt: de kans is 1 min dat.",
            "`    loss_real = -torch.log(___).mean()` en `    loss_fake = -torch.log(1 - ___).mean()`",
        ],
        why="`-torch.log(p_real).mean()` is klein als de discriminator bijna 1 zegt bij de echte punten, en `-torch.log(1 - p_fake).mean()` is klein als het netwerk bijna 0 zegt bij de vervalsingen: hier 0,2990 en 0,3831, samen 0,6821.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gloss():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De loss van de generator

        `g_loss(p_fake)` krijgt de kansen die de discriminator geeft aan een batch vervalsingen, en geeft de loss van de generator: de log loss van de vervalsingen alsof de vervalsingen label 1 hadden, het antwoord dat de generator wil. Vervang de `...` na `loss =`.

        De check roept `g_loss(C.P_FAKE)` aan, de vier vervalsingen van Oefening 1. Daarna drie verzonnen tensors.
        """),
        L.task("Schrijf de loss van de generator van een GAN."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gloss():
    box_gloss = L.code_box("gloss", lines=6)
    box_gloss
    return (box_gloss,)


@app.cell(hide_code=True)
def check_gloss(box_gloss):
    result_gloss = L.check("gloss", box_gloss.value)
    result_gloss
    return (result_gloss,)


@app.cell(hide_code=True)
def hints_gloss():
    L.hints(
        "gloss",
        [
            "Stap 4 van het recept: de generator wil dat de discriminator echt zegt bij de vervalsingen. De loss is de log loss van de vervalsingen met label 1.",
            "Bij label 1 is log loss −log van de kans zelf, als gemiddelde: net als bij de echte punten in Oefening 1.",
            "`    loss = -torch.log(___).mean()`",
        ],
        why="`-torch.log(p_fake).mean()` is groot als de discriminator bijna 0 zegt bij de vervalsingen, en daalt naarmate de vervalsingen het netwerk misleiden: 1,3804 voor de vier vervalsingen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_train():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Om de beurt

        `train(G, D, reals, zs)` traint een GAN: voor elke batch echte punten `real` en willekeurige getallen `z` een stap van de discriminator en daarna een stap van de generator, zoals de twee regels met commentaar aangeven. `zip(reals, zs)` geeft de batches in paren, steeds één uit elke lijst. De functie geeft de losses van elke stap terug, als paren. Het vak gebruikt de `d_loss` en `g_loss` van de course, met dezelfde uitkomst als jouw functies. Vervang de eerste `...`, in de beurt van de discriminator, door de vervalsingen zonder de weg terug naar de generator, en de tweede, in de beurt van de generator, door de vervalsingen met de weg terug.

        De check roept `train(G, D, reals, zs)` aan met de netwerken van het uitgewerkte voorbeeld en de eerste 500 batches van 128 punten van de course: de run van de slider tot stap 500. Daarna twee korte runs met andere netwerken en batches.
        """),
        L.task("Train een generator en een discriminator om de beurt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_train():
    box_train = L.code_box("train", lines=24)
    box_train
    return (box_train,)


@app.cell(hide_code=True)
def check_train(box_train):
    result_train = L.check("train", box_train.value)
    result_train
    return (result_train,)


@app.cell(hide_code=True)
def hints_train():
    L.hints(
        "train",
        [
            "Stap 3 en 4 van het recept: in de beurt van de discriminator hoort `backward` te stoppen voor de generator; in de beurt van de generator hoort `backward` door de discriminator tot in de generator te gaan.",
            "Welke methode uit *Nieuwe woorden en tekens* geeft dezelfde getallen zonder de weg terug? De beurt van de generator heeft `fake` nodig zoals het is.",
            "`        p_fake = torch.sigmoid(D(fake.___()))` en `        p_fake = torch.sigmoid(D(___))`",
        ],
        why="`D(fake.detach())` laat de discriminator leren zonder de generator aan te raken, en bewaart de weg terug voor de beurt van de generator; `D(fake)` stuurt daarna de gradient door de discriminator tot in de generator. Na 500 stappen gaan de vervalsingen de ring rond.",
    )
    return


@app.cell(hide_code=True)
def text_demo():
    mo.md(r"""
    Druk op de knop: je `train` laat de GAN van deze les 1.000 stappen lopen, de run van de slider. De grafiek meet beide losses elke 10 stappen, op de 200 echte punten en 200 vervalsingen van het plaatje ernaast.
    """)
    return


@app.cell(hide_code=True)
def demo_controls():
    train_button = mo.ui.run_button(label="Train mijn GAN 1.000 stappen")
    train_button
    return (train_button,)


@app.cell(hide_code=True)
def demo_train(box_train, result_train, train_button):
    if not train_button.value:
        _out = mo.md("*Druk op de knop om je `train` de GAN te laten trainen.*")
    else:
        _mine = result_train.state == "correct"
        _fn = C.learner_train(box_train.value) if _mine else C.train
        _live = L.live(C.demo_labels(L.lang), C.STEPS, role="loss", low=C.DEMO_LOW, high=C.DEMO_HIGH, window=3,
                       key=C.demo_key(L.lang))
        _now = {}
        _live.watch(lambda: C.now_picture(_now["G"], _now["D"], _now["run"]["done"], L.lang))
        _live.line("**Bezig met trainen** …")
        _r = C.demo_run(_fn, _live, L.lang, now=_now)
        if _r == "error":
            _out = _live.stopped("*Je `train` gaf een fout tijdens de run. Haalt je functie de check nog?*")
        elif _r == "slow":
            _out = _live.stopped("*De run duurde langer dan twee minuten. Doet je `train` meer werk dan nodig?*")
        else:
            _end = C.final(_r)
            _who = "je `train`" if _mine else "de `train` van de course, want jouw functie haalt de check nog niet"
            _out = mo.vstack([
                L.explore("rewind", "stappen", lambda _v: C.rewind_frame(_r, _live, int(_v), L.lang), start=C.STEPS,
                          values=C.REWIND, role="",
                          task="Ga terug naar 0, en dan weer vooruit: bij welke stap bereiken de vervalsingen voor het eerst een plek, en zie je dat in de grafiek?"),
                mo.md(f"Run met {_who}. Na 1.000 stappen hebben {_end['spots']} van de 8 plekken minstens 5 vervalsingen, en {C.percent(_end['on'], 'nl')} van de vervalsingen ligt binnen 0,4 van een plek."),
            ])
    _out
    return


@app.cell(hide_code=True)
def text_after_demo():
    mo.md(r"""
    De grafiek laat nauwelijks zien hoe goed de vervalsingen zijn. De loss van de discriminator blijft meestal tussen 1,0 en 1,4, dicht bij 2 log 2, terwijl de vervalsingen van een wolk in het midden naar alle acht plekken gaan. Geen van beide netwerken wint, en zo hoort het: de loss van een GAN is geen score van de vervalsingen, en bij het trainen van GAN's kijken mensen naar wat de generator maakt.
    """)
    return


@app.cell(hide_code=True)
def text_collapse():
    mo.md(r"""
    ### Oefening 4. Als de vervalsingen samenkruipen

    GAN's staan erom bekend dat het vaak misgaat. De slider toont dezelfde GAN, met dezelfde netwerken en dezelfde batches, 2.000 stappen getraind met gewone SGD, `torch.optim.SGD` met een learning rate van 0,1, in plaats van Adam. Metz en collega's (2016) gebruikten een ring van acht plekken zoals deze om te laten zien hoe een GAN van plek naar plek kan springen.
    """)
    return


@app.cell(hide_code=True)
def explore_collapse_cell():
    def _frame(n):
        return C.explore_frame("sgd", int(n), L.lang)

    explore_collapse = L.explore("collapse-run", "stappen", _frame, start=0, values=C.COLLAPSE_STOPS, role="",
                                 task="Ga van 0 naar 2.000 stappen. Hoeveel plekken hebben vervalsingen bij elke stop, en waar zegt de discriminator echt?")
    explore_collapse
    return


@app.cell(hide_code=True)
def text_after_collapse():
    mo.md(r"""
    Met SGD vindt de generator een paar plekken waar de discriminator in trapt en zet alle vervalsingen daar neer. Dan zegt de discriminator nep op deze plekken en echt op de lege, en de vervalsingen trekken samen verder: de vervalsingen springen de ring rond en blijven niet verspreid. Dit heet **mode collapse**: een GAN maakt slechts een paar soorten uitvoer, en een GAN voor foto's van gezichten maakt dan steeds dezelfde paar gezichten. Alleen de optimizer verschilt van de run met Adam: GAN's zijn gevoelig, en een kleine verandering in de optimizer of de learning rate kan beslissen of een GAN werkt.
    """)
    return


@app.cell(hide_code=True)
def choice_collapse_cell():
    choice_collapse = L.choice(
        "collapse",
        question="Met gewone SGD kruipen de vervalsingen samen op een paar plekken, al is de generator hetzelfde netwerk als het netwerk dat met Adam alle acht plekken bedekt. Waarom duwt niets in de training de generator om de vervalsingen te verspreiden?",
        options={
            "right": "De loss vraagt alleen of elke vervalsing de discriminator misleidt, niet of de vervalsingen samen elke plek bedekken",
            "small": "Een netwerk met 32 neuronen per layer kan slechts drie plekken tegelijk leren",
            "few": "De lege plekken hebben te weinig echte punten om de discriminator op te laten vallen",
            "won": "De discriminator heeft gewonnen: het netwerk onderscheidt elke vervalsing van een echt punt, en de generator krijgt helemaal geen gradient meer",
        },
        correct="right",
        why={
            "right": "De loss van de generator is een gemiddelde over de vervalsingen, en elke vervalsing hoeft alleen de discriminator van nu te misleiden. Een paar plekken waar dat lukt is genoeg; niets in de loss telt de lege plekken. Oplossingen voor GAN's voegen juist dat toe, zoals een discriminator met zicht op een hele batch vervalsingen tegelijk.",
            "small": "Met Adam bedekt hetzelfde netwerk, met 32 neuronen per layer, alle acht plekken. Wat vraagt de loss van de generator van elke vervalsing?",
            "few": "Elke plek heeft een achtste van de echte punten, en de discriminator merkt de lege plekken wel op: het netwerk zegt daar echt. Wat vraagt de loss van de generator van elke vervalsing?",
            "won": "De loss van de discriminator blijft ruim boven 0, en de vervalsingen blijven bewegen: de generator krijgt nog steeds een gradient. Wat vraagt de loss van de generator van elke vervalsing?",
        },
    )
    choice_collapse
    return (choice_collapse,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** De log loss van [Kansen scoren met de log: log loss](/course/open/ml-log-loss?lang=nl) werd hier de score van twee netwerken, één per beurt, en de loss curve van [Loss curves lezen](/course/open/torch-loss-curves?lang=nl) bleek weinig te zeggen over een GAN. Net als de generator van [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl) trekt een GAN nieuwe voorbeelden. Alleen leert een GAN waar de voorbeelden horen van een tweede netwerk, in plaats van door te tellen. [Adam](/course/open/opt-adam?lang=nl) legt de optimizer uit waarmee deze GAN stabiel bleef. Hierna komt *Van ruis naar een beeld, stap voor stap*, met een diffusion model op punten in een spiraal: een generator zonder discriminator, getraind om ruis weg te halen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_collapse, result_dloss, result_gloss, result_train):
    L.wrap_up(result_dloss, result_gloss, result_train, choice_collapse)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
