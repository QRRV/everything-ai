# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson neuro-inspired-ai. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("neuro-inspired-ai", "nl")
    C = L.checks   # remember and learn, the made-up agent and its visits, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Het eerste logische neuron en hebbiaans leren](/course/open/neuro-first-neurons?lang=nl) en [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_unit():
    quick_unit = L.choice(
        "quick-unit",
        question="Een neuron van McCulloch en Pitts heeft twee prikkelende inputs, a en b, geen remmende input, en de grens 1. Wanneer vuurt het neuron?",
        options={
            "both": "Alleen als a en b allebei aanstaan",
            "right": "Als minstens een van a en b aanstaat",
            "never": "Nooit, want een neuron van McCulloch en Pitts heeft een remmende input nodig voordat het überhaupt kan vuren",
            "learn": "Zodra het neuron de juiste weights uit voorbeelden heeft geleerd",
        },
        correct="right",
        why={
            "right": "Goed: met de grens 1 is één input genoeg, dus is het neuron een OF. In deze les is dat neuron het eerste van de ideeën die AI van het brein leende.",
            "both": "Beide inputs zijn nodig bij de grens 2. Hoeveel inputs vraagt de grens 1? Zie [Het eerste logische neuron en hebbiaans leren](/course/open/neuro-first-neurons?lang=nl).",
            "never": "Een remmende input kan het neuron alleen tegenhouden; de prikkelende inputs laten het neuron vuren. Hoeveel moeten er hier aanstaan? Zie [Het eerste logische neuron en hebbiaans leren](/course/open/neuro-first-neurons?lang=nl).",
            "learn": "Het neuron uit 1943 leert niet: de grens ligt vast. Wat vraagt de grens 1? Zie [Het eerste logische neuron en hebbiaans leren](/course/open/neuro-first-neurons?lang=nl).",
        },
    )
    quick_unit
    return (quick_unit,)


@app.cell(hide_code=True)
def quick_check_edge():
    quick_edge = L.choice(
        "quick-edge",
        question="Hubel en Wiesel maten losse cellen in de visuele schors van katten, terwijl een spleet licht onder verschillende hoeken scheen. Waar reageerde een eenvoudige cel het sterkst op?",
        options={
            "right": "Op een rand onder één hoek, op één plek",
            "any": "Op elk licht, waar het ook viel",
            "object": "Op een heel object, zoals een bal, in elke positie, op elke grootte en onder elke hoek, want daar dient zien voor",
            "color": "Op de kleur van het licht, niet de vorm",
        },
        correct="right",
        why={
            "right": "Goed: een eenvoudige cel reageert op een rand onder één hoek, in één klein vlak. In deze les zie je hoe zulke cellen de filters van convolutional networks werden.",
            "any": "Een eenvoudige cel is kieskeurig: licht onder de verkeerde hoek, of buiten het kleine vlak, doet weinig. Waar reageert de cel op? Zie [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl).",
            "object": "Hele objecten komen veel later langs de ventrale stroom; een eenvoudige cel in V1 ziet alleen een klein vlak. Wat in dat vlak? Zie [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl).",
            "color": "De spleet licht hield steeds dezelfde kleur, en alleen de hoek veranderde. Waar reageerde de cel dan op? Zie [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl).",
        },
    )
    quick_edge
    return (quick_edge,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel ideeën in AI kwamen niet alleen uit de wiskunde, maar ook uit het brein: het neuron als eenheid, de filters van convolutional networks, een geheugen dat oude ervaringen opnieuw afspeelt, en attention. De herkomst van een idee laat zien waar het idee voor bedoeld was, en waar de kopie afwijkt van het brein. En het lenen gaat nu ook de andere kant op: netwerken zijn modellen van het brein geworden. In deze les bouw je één geleend idee in Python: een geheugen dat de nieuwste ervaringen houdt, en leren waarbij oude ervaringen willekeurig uit dat geheugen terugkomen, zoals de hippocampus tijdens de slaap de dag opnieuw afspeelt.

    **Een voorbeeld uit het dagelijks leven.** Een pianist leert elke week een nieuw stuk. Speelt de pianist alleen het nieuwe stuk, dan vervagen de oude stukken langzaam. Komen er tussen de nieuwe stukken door een paar oude stukken terug, in willekeurige volgorde, dan blijven de oude stukken hangen. Wat bepaalt welk oud stuk terugkomt?
    """)
    return


@app.cell(hide_code=True)
def predict_order():
    guess_order = L.guess(
        "order",
        question="Een verzonnen agent bezoekt 40 keer plek A, met elke keer 10, en daarna 40 keer plek B, met elke keer 30. Na elk bezoek schuift de agent de schatting een tiende van de weg op, richting wat het bezoek opleverde. Waar eindigt de schatting? Antwoord voordat je verder leest.",
        options={
            "average": "Op 20, het gemiddelde van alle 80 bezoeken",
            "first": "Dicht bij 10, want plek A kwam eerst",
            "right": "Dicht bij 30: de bezoeken aan plek B duwen weg wat de agent bij plek A leerde",
            "grow": "Ver boven 30, want elk bezoek telt bij de schatting op en er zijn 80 bezoeken, dus blijft de schatting de hele tijd stijgen",
        },
        reveal="**Dicht bij 30: 29,7.** Elk bezoek schuift de schatting een tiende van de weg op, dus is er na 40 bezoeken aan plek B bijna niets meer over van plek A. Leert een systeem alleen van de nieuwste ervaringen, dan vergeet het systeem de oudere ervaringen zodra de ervaringen in reeksen komen. Replay mengt oude ervaringen er weer tussen: in Oefening 2 zie je de schatting eindigen dicht bij 20.",
    )
    guess_order
    return (guess_order,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Twee voordelen.** In 2017 schreven Demis Hassabis, Dharshan Kumaran, Christopher Summerfield en Matthew Botvinick, van DeepMind, een overzicht in het tijdschrift Neuron: *Neuroscience-Inspired Artificial Intelligence*. Vrij vertaald: goed kijken naar biologische intelligentie levert AI twee voordelen op. Ten eerste is de neurowetenschap een rijke bron van inspiratie voor nieuwe soorten algoritmen en architecturen. Ten tweede kan de neurowetenschap bestaande AI-technieken bevestigen. Het overzicht gaat over **neuroscience-inspired AI**: AI gebouwd op ideeën uit de werking van het brein, zoals het neuron, de cellen van de visuele schors, replay tijdens de slaap en aandacht. De afbeelding hieronder laat vier van deze ideeën zien.

        **Van het neuron.** In 1943 maakten McCulloch en Pitts van een neuron een eenheid van logica, en in 1958 presenteerde Frank Rosenblatt het perceptron: een neuron dat zelf de weights vindt, uit voorbeelden. Elke eenheid in een neural network draagt dat idee nog steeds in zich, al is de eenheid veel eenvoudiger dan een echte cel.

        **Van de visuele schors.** Hubel en Wiesel vonden in de visuele schors cellen die reageren op een rand onder één hoek, op één plek. Volgens de Engelstalige Wikipedia was het neocognitron geïnspireerd op het model dat Hubel en Wiesel in 1959 voorstelden. Kunihiko Fukushima publiceerde dat netwerk in 1980, met layers van kleine filters, en het netwerk was de inspiratie voor convolutional neural networks. Het overzicht zegt over deze netwerken dat de stappen erin direct geïnspireerd waren op metingen aan losse cellen in de visuele schors van zoogdieren.

        **Van de slaap.** In 1994 maten Matthew Wilson en Bruce McNaughton cellen in de hippocampus van ratten, cellen die op één plek vuren. Vuurden cellen samen terwijl de rat op een bepaalde plek in de omgeving was, dan vuurden deze cellen in de slaap daarna vaker opnieuw samen. Het brein lijkt de dag opnieuw af te spelen. Een theorie van twee geheugensystemen legt uit waarom: de hippocampus leert nieuwe dingen snel, en de neocortex leert langzaam, van wat de hippocampus opnieuw afspeelt. Het overzicht spreekt van complementary learning systems in de hippocampus en de neocortex, waarbij de informatie in de slaap of in rustige momenten geleidelijk naar de neocortex verhuist.

        **Experience replay.** In een computer is het idee ouder dan deze meting: volgens een latere studie bracht Lin experience replay in 1992 voor het eerst in. Het idee werd beroemd in 2015 met DQN, een netwerk dat 49 Atari-spellen leerde spelen vanaf de pixels, beschreven in *Human-level control through deep reinforcement learning* in Nature. Het team gebruikte, in eigen woorden, een biologisch geïnspireerd mechanisme met de naam experience replay: een geheugen van de 1 miljoen nieuwste frames, waaruit de update willekeurig en gelijkmatig kiest, omdat willekeurige keuzes de samenhang tussen opeenvolgende ervaringen doorbreken. Dat heet **experience replay**: eerdere ervaringen bewaren in een geheugen, de replay buffer, en leren van willekeurig gekozen ervaringen daaruit, zodat een lerend systeem niet alleen leert van de nieuwste ervaringen, want opeenvolgende ervaringen lijken sterk op elkaar. Het overzicht noemt de replay buffer van DQN een heel primitieve hippocampus. Zonder replay ging DQN volgens de blog van Google Research sterk achteruit. In Oefening 1 bouw je zo'n geheugen; in Oefening 2 zie je wat replay met leren doet.

        **Van aandacht.** Mensen nemen een heel tafereel niet in één keer op. Volgens het overzicht verwerkt het zien niet alle input tegelijk: visuele aandacht springt doelgericht tussen plekken en objecten, en zulke mechanismen van aandacht zijn een bron van inspiratie voor AI geweest. Latere lessen bouwen attention in netwerken in.

        **De andere kant op.** Een blog van dezelfde auteurs spreekt van een positieve kringloop: AI-onderzoekers gebruiken ideeën uit de neurowetenschap om nieuwe technologie te bouwen, en de uitwisseling hoort volgens de auteurs geen eenrichtingsverkeer te zijn. In 2014 trainden Daniel Yamins, James DiCarlo en anderen een netwerk om objecten op foto's te herkennen, zonder enige data uit hersenen. In Oefening 3 zeg je wat de bovenste layer van dat netwerk bleek te doen.

        De afbeelding laat de vier leningen zien, van het brein bovenaan naar AI onderaan:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Van links naar rechts: een neuron wordt een eenheid met inputs en een output; een eenvoudige cel voor een rechtopstaande rand wordt een filter van getallen, -1, 0 en 1 in elke rij; replay in de slaap, een pad van plekken dat opnieuw doorlopen wordt, wordt een replay buffer met ervaringen, waarvan er één gekozen is; en aandacht, een cirkel om één stip tussen andere stippen, wordt een reeks weights over inputs, met één veel grotere weight.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **neuroscience-inspired AI** | njoe-roo-SAI-uns in-SPAIRD ee-AI | AI gebouwd op ideeën uit de werking van het brein, zoals het neuron, de cellen van de visuele schors, replay tijdens de slaap en aandacht | `C.idea_picture(L.lang)` |
        | **experience replay** | ik-SPIE-rie-uns RIE-plee | eerdere ervaringen bewaren in een geheugen, de replay buffer, en leren van willekeurig gekozen ervaringen daaruit, zodat een lerend systeem niet alleen leert van de nieuwste ervaringen, want opeenvolgende ervaringen lijken sterk op elkaar | `remember(memory, experience, size)` |
        """),
        L.watch_out("Geïnspireerd is niet gekopieerd. Een replay buffer trekt losse ervaringen willekeurig, terwijl de hippocampus hele paden opnieuw afspeelt, op volgorde en veel sneller dan in het echt."),
        L.watch_out("De agent, de twee plekken en de bezoeken in Oefening 2 zijn verzonnen, en met één willekeurige trekking per bezoek blijft de lijn met replay wiebelen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Experience replay, bij elke nieuwe ervaring:

    1. Zet de nieuwe ervaring achteraan in het geheugen, na de oudere.
    2. Bevat het geheugen meer dan `size` ervaringen, haal dan de oudste weg.
    3. Leer van een willekeurig gekozen ervaring uit het geheugen, niet alleen van de nieuwste.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 3 voor een geheugen van vijf ervaringen, genummerd 1 tot en met 5: vier willekeurige trekkingen, met een vaste seed, zodat je elke keer dezelfde trekkingen krijgt. Voer de cel uit.
    """)
    return


@app.cell
def example_replay():
    import random

    random.seed(1)
    memory = [1, 2, 3, 4, 5]
    for night in range(4):
        print(random.choice(memory))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De trekkingen zijn 2, 5, 1 en 3: oude en nieuwe ervaringen door elkaar, zonder vaste volgorde, en met een andere seed krijg je andere. In Oefening 1 schrijf je stap 1 en 2: een geheugen dat de nieuwste ervaringen houdt. In Oefening 2 schrijf je de leerstap, en de afbeelding vergelijkt leren op volgorde met leren met replay.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_remember():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Een geheugen voor ervaringen

        `remember(memory, experience, size)` krijgt `memory`, een lijst met de ervaringen tot nu toe, de oudste eerst, een nieuwe `experience`, en `size`, hoeveel ervaringen erin passen. De eerste regel `memory = memory + [experience]` zet de nieuwe ervaring achteraan. De tweede regel hoort de nieuwste ervaringen terug te geven, hoogstens `size` stuks: een slice van `memory`. Vervang de `...`.

        De check roept `remember([1, 2, 3], 4, 3)` aan, wat `[2, 3, 4]` moet geven: het geheugen was vol, dus gaat de oudste ervaring eruit. Daarna `remember([5, 6], 7, 2)`, wat `[6, 7]` moet geven, en `remember([8], 9, 1)`, wat `[9]` moet geven. Daarna andere geheugens, ook geheugens met nog plek.
        """),
        L.task("Houd de nieuwste ervaringen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_remember():
    box_remember = L.code_box("remember", lines=4)
    box_remember
    return (box_remember,)


@app.cell(hide_code=True)
def check_remember(box_remember):
    result_remember = L.check("remember", box_remember.value)
    result_remember
    return (result_remember,)


@app.cell(hide_code=True)
def hints_remember():
    L.hints(
        "remember",
        [
            "`memory` is een lijst met de oudste ervaring eerst en de nieuwste als laatste, en `size` een geheel getal. Een slice met een dubbele punt houdt een stuk van een lijst, en een negatieve plek telt vanaf het eind: `[5, 6, 7, 8][-2:]` geeft `[7, 8]`, de laatste twee.",
            "Reken na met `remember([1, 2, 3], 4, 3)`: na de eerste regel is het geheugen `[1, 2, 3, 4]`, en de laatste drie ervaringen daarvan zijn `[2, 3, 4]`.",
            "`    return ___`",
        ],
        why="`memory[-size:]` houdt de laatste `size` ervaringen, de nieuwste, en als de lijst korter is dan `size`, houdt de slice alles. Zo loopt het geheugen eerst vol, en pas daarna duwt elke nieuwe ervaring de oudste eruit.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_learn():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Leren met replay

        `learn(estimate, values, rate)` laat een schatting leren van een lijst waarden, één voor één. `estimate` is de schatting aan het begin, en `rate` het deel van de weg dat de schatting bij elke waarde opschuift. De regel `for value in values` gaat de waarden langs, en de regel `estimate = estimate + ...` hoort de schatting een deel `rate` van de weg op te schuiven, van `estimate` richting `value`: `rate` keer het verschil tussen de twee. Vervang de `...`.

        De check roept `learn(0, [10, 10], 0.5)` aan, wat `7.5` moet geven: halverwege van 0 naar 10 is 5, en halverwege van 5 naar 10 is 7,5. Daarna `learn(10, [30], 0.25)`, wat `15.0` moet geven, en `learn(0, [10, 30], 0.5)`, wat `17.5` moet geven. Daarna andere schattingen, waarden en rates, ook met waarden onder de schatting.
        """),
        L.task("Schrijf de leerstap."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learn():
    box_learn = L.code_box("learn", lines=5)
    box_learn
    return (box_learn,)


@app.cell(hide_code=True)
def check_learn(box_learn):
    result_learn = L.check("learn", box_learn.value)
    result_learn
    return (result_learn,)


@app.cell(hide_code=True)
def hints_learn():
    L.hints(
        "learn",
        [
            "`estimate` is de schatting tot nu toe, `value` één waarde uit `values`, en `rate` het deel van de weg om op te schuiven. Het verschil `value - estimate` is hoe ver de waarde van de schatting af ligt: positief als de waarde hoger is, negatief als de waarde lager is. `*` vermenigvuldigt, en de haakjes laten Python eerst aftrekken.",
            "Reken na met `learn(10, [30], 0.25)`: de waarde ligt 20 boven de schatting, een kwart van 20 is 5, dus verwacht de check `15.0`.",
            "`        estimate = estimate + ___`",
        ],
        why="`rate * (value - estimate)` schuift de schatting bij elke waarde een deel `rate` van de weg op: omhoog als de waarde hoger is, omlaag als de waarde lager is. De nieuwste waarden tellen het zwaarst, dus volgt de schatting op volgorde de laatste bezoeken, en replay mengt de oudere er weer tussen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. De andere kant op

    Gebruik wat je weet over zien en netwerken.
    """)
    return


@app.cell(hide_code=True)
def choice_which_found():
    choice_which = L.choice(
        "which",
        question="Yamins en anderen trainden een netwerk om objecten op foto's te herkennen, zonder enige data uit hersenen. Daarna vergeleken de onderzoekers de bovenste layer met cellen ver langs de ventrale stroom van apen, in een gebied met de naam IT. Wat vonden de onderzoekers?",
        options={
            "copy": "Het netwerk had tijdens het trainen de bedrading van de schors overgenomen",
            "right": "De bovenste layer voorspelde goed hoe deze cellen op dezelfde foto's reageren",
            "data": "Het netwerk kwam pas overeen met de cellen nadat het netwerk ook nog weken was getraind op metingen aan deze cellen",
            "nothing": "Niets: een netwerk en een brein verschillen te veel",
        },
        correct="right",
        why={
            "right": "Goed: in de woorden van de onderzoekers voorspelt de bovenste output-layer de spikes in IT heel goed. Zo werd een netwerk vol ideeën uit het brein zelf een model van het brein. Welke andere lening zou je op deze manier testen?",
            "copy": "Het netwerk zag nooit de bedrading van een brein, alleen foto's en de namen van de objecten erop. Wat kon de bovenste layer toch gemeen hebben met de cellen?",
            "data": "Het punt van de studie is juist dat het netwerk helemaal geen data uit hersenen zag. Wat deed de bovenste layer toch?",
            "nothing": "De onderzoekers vonden het omgekeerde: de bovenste layer en de cellen hadden veel gemeen. Wat kon de bovenste layer voorspellen?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Het eerste logische neuron en hebbiaans leren](/course/open/neuro-first-neurons?lang=nl) bouwde je het neuron van McCulloch en Pitts, het eerste idee in de lijst van leningen. In [Van oog tot object: hoe zien werkt](/course/open/cog-vision?lang=nl) reageerden eenvoudige cellen op een rand onder één hoek, op één plek: de cellen die convolutional networks als voorbeeld namen. In *Het brein lezen: brain-computer interfaces* draai je het om: in plaats van machines te bouwen zoals een brein, gebruik je machines om te lezen wat een brein doet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_learn, result_remember):
    L.wrap_up(result_remember, result_learn, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
