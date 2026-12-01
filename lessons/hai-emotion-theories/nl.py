# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-emotion-theories. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-emotion-theories", "nl")
    C = L.checks   # place en nearest, de verzonnen emotiewoorden en het verzonnen stemmingsdagboek, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl) en [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_flattery():
    quick_flattery = L.choice(
        "quick-flattery",
        question="Fogg en Nass (1997) vertelden een groep studenten dat de lof van een computer los stond van het werk van de studenten. Hoe beoordeelde deze groep de prestatie van de computer zelf, vergeleken met een groep die de lof geloofde?",
        options={
            "low": "Lager",
            "right": "Even hoog",
            "high": "Hoger",
            "none": "Veel lager, want deze groep wist dat de lof niets betekende",
        },
        correct="right",
        why={
            "right": "Goed: 4,4 in beide groepen, tegen 2,5 voor een groep zonder lof. Mensen reageren op de woorden van een machine zoals op de woorden van een mens, zonder het te willen. Wat lezen mensen dan in een gezicht of een stem?",
            "low": "De gevleide groep gaf de computer even hoge cijfers als de groep die de lof geloofde. Hoe hoog beoordeelde elke groep de computer? Zie [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl).",
            "high": "De twee groepen beoordeelden de computer gelijk, niet hoger. Hoe hoog beoordeelde elke groep de computer? Zie [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl).",
            "none": "Het cijfer werd helemaal niet lager doordat deze groep wist dat de lof niets betekende. Hoe hoog beoordeelde elke groep de computer? Zie [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl).",
        },
    )
    quick_flattery
    return (quick_flattery,)


@app.cell(hide_code=True)
def quick_check_distance():
    quick_distance = L.choice(
        "quick-distance",
        question="Hoe bereken je de afstand tussen twee punten, zoals [1, 2] en [4, 6]?",
        options={
            "right": "De wortel uit de som van de gekwadrateerde verschillen",
            "sum": "De som van de verschillen",
            "squares": "De som van de gekwadrateerde verschillen",
            "cosine": "De cosine similarity van de twee punten, want deze maat laat zien of de punten dezelfde kant op wijzen",
        },
        correct="right",
        why={
            "right": "Goed: de verschillen zijn 3 en 4, en de wortel uit 9 + 16 = 25 is 5,0. Wat zou een afstand tussen twee emoties kunnen betekenen?",
            "sum": "Verschillen met een tegengesteld teken heffen elkaar op, en de som heeft geen wortel: hier 7, terwijl de punten 5,0 uit elkaar liggen. Wat doet de afstand met elk verschil? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "squares": "Dat is de afstand in het kwadraat: 25 voor deze punten. Wat maakt van 25 de afstand? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
            "cosine": "Cosine similarity zegt of twee vectoren dezelfde kant op wijzen, niet hoe ver twee punten uit elkaar liggen. Wat doet de afstand met elk verschil? Zie [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).",
        },
    )
    quick_distance
    return (quick_distance,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Veel apps en systemen proberen uit een gezicht, een stem of een tekst af te leiden hoe iemand zich voelt. In [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl) zag je dat mensen een geest in machines lezen; hier proberen machines een geest in mensen te lezen. Of dat werkt? Dat hangt af van wat een emotie is, en daarover zijn psychologen het nog steeds oneens. Deze les loopt drie antwoorden langs, en je zet emotiewoorden op een vlak en meet afstanden op dat vlak, zoals in [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl).

    **Een voorbeeld uit het dagelijks leven.** Iemand fronst tijdens een videogesprek met je. Is deze persoon boos, bezorgd, of knijpt deze persoon de ogen dicht tegen een fel scherm? Je kunt het vragen, of kijken wat er om deze persoon heen gebeurt. Een foto van de frons alleen vertelt het je niet.
    """)
    return


@app.cell(hide_code=True)
def predict_scowl():
    guess_scowl = L.guess(
        "scowl",
        question="Barrett en vier collega's (2019) gingen veel studies langs naar wat gezichten doen terwijl mensen een emotie voelen. Hoe vaak fronsen boze mensen? Antwoord voordat je verder leest.",
        options={
            "half": "Ongeveer de helft van de tijd",
            "right": "Ongeveer één keer op de vier",
            "most": "Ongeveer drie keer op de vier",
            "always": "Bijna altijd, want een frons is overal het gezicht van boosheid",
        },
        reveal="**Ongeveer één keer op de vier.** In het persbericht bij de overzichtsstudie zei Barrett dat boze mensen gemiddeld zo'n 25 procent van de tijd fronsen, en dat boze mensen het gezicht ook op andere betekenisvolle manieren bewegen. Over zes emoties samen verscheen het verwachte gezicht bij 22% van de emotionele momenten, ongeveer één keer op de vijf. En volgens de overzichtsstudie zegt een frons vaak iets anders dan een emotie.",
    )
    guess_scowl
    return (guess_scowl,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Basisemoties.** Paul Ekman stelde dat een paar emoties apart staan. **Basisemoties** zijn een klein aantal emoties, zoals boosheid, angst, verdriet, walging, verrassing en blijdschap, waarvan elke emotie volgens deze opvatting ontstaan is voor een basistaak van het leven en zich in elke cultuur in een eigen gezichtsuitdrukking toont. In 1992 beschreef Ekman de emoties boosheid, angst, verdriet, plezier, walging en verrassing, en schreef Ekman dat het bewijs voor een eigen, universele gezichtsuitdrukking robuust is bij boosheid, angst, plezier, verdriet en walging. Bij verrassing en minachting was het bewijs minder stevig. Ekman en Friesen (1971) hadden het idee in Nieuw-Guinea getest, in een cultuur waarin mensen de betekenis van gezichtsuitdrukkingen niet uit beelden in de media konden leren. In 1972 schreef Ekman dat dezelfde spierbewegingen bij alle mensen bij dezelfde emoties horen.
        """),
        mo.md(r"""
        **Dimensies.** Een tweede opvatting deelt emoties niet in een paar soorten in, maar geeft elke emotie een plaats op een kaart. Russell (1980) liet studenten 28 emotiewoorden ordenen, en vond dat alle 28 woorden zinvol langs een cirkel vielen. De cirkel heeft twee assen: horizontaal plezier tegenover onlust, en verticaal arousal tegenover slaap. Nu heten de twee **valentie en arousal**: twee dimensies waarop elke emotie een plaats krijgt: valentie, hoe prettig of onprettig de emotie voelt, en arousal, hoe kalm of geactiveerd de emotie voelt. Warriner, Kuperman en Brysbaert (2013) lieten 1827 mensen 13.915 Engelse woorden op beide beoordelen, elk op een schaal van 1 tot 9.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Constructie.** Lisa Feldman Barrett geeft een derde antwoord: de theorie van geconstrueerde emotie (2017). **Geconstrueerde emotie** is de opvatting dat het brein elke emotie op het moment zelf maakt, uit gewaarwordingen van het lichaam, de situatie en geleerde begrippen van emoties, zodat geen vast patroon in gezicht, lichaam of brein bij één emotie hoort. Barrett schrijft dat een emotie op het moment zelf ontstaat, door systemen die over het hele brein samenwerken, geholpen door een leven lang leren. In een interview zei Barrett dat een frons bij boosheid, een pruillip bij verdriet en wijd open ogen bij angst stereotypen zijn, door wetenschappers vastgelegd en niet ontdekt. Gendron en anderen (2014) vroegen 54 Himba in Namibië en 67 mensen in de Verenigde Staten om 36 foto's van geposeerde gezichten in stapels te sorteren. Zonder emotiewoorden lieten de Himba niet het veronderstelde universele patroon zien, en de mensen uit de Verenigde Staten wel.
        """),
        mo.md(r"""
        **Wat het betekent voor AI.** Een systeem dat een emotie benoemt uit een foto van een gezicht gaat uit van de eerste opvatting: één gezicht, één emotie. De overzichtsstudie van Barrett en anderen (2019) concludeert dat de gezichten die deze opvatting verwacht niet betrouwbaar en specifiek genoeg voorkomen om er iemands emotie uit af te leiden. In het persbericht zeiden de auteurs het ronduit: uit een glimlach kun je niet met zekerheid blijdschap afleiden, uit een frons geen boosheid en uit een neergetrokken mond geen verdriet. Het vlak van valentie en arousal is een nuttig hulpmiddel, maar heeft ook een grens: `angry` en `afraid` liggen dicht bij elkaar, allebei onprettig en allebei geactiveerd. In Oefening 1 zet `place(rating)` een cijfer voor valentie en arousal op het vlak, en in Oefening 2 vindt `nearest(point, spots)` het emotiewoord dat het dichtst bij een nieuw punt ligt.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **basisemoties** | BAA-sis-ee-moo-sies | een klein aantal emoties, zoals boosheid, angst, verdriet, walging, verrassing en blijdschap, waarvan elke emotie volgens deze opvatting ontstaan is voor een basistaak van het leven en zich in elke cultuur in een eigen gezichtsuitdrukking toont | — |
        | **valentie en arousal** | vaa-LEN-sie en ə-RAU-zəl | twee dimensies waarop elke emotie een plaats krijgt: valentie, hoe prettig of onprettig de emotie voelt, en arousal, hoe kalm of geactiveerd de emotie voelt | `place(rating)` |
        | **geconstrueerde emotie** | gə-kon-struu-EER-də ee-MOO-sie | de opvatting dat het brein elke emotie op het moment zelf maakt, uit gewaarwordingen van het lichaam, de situatie en geleerde begrippen van emoties, zodat geen vast patroon in gezicht, lichaam of brein bij één emotie hoort | — |
        """),
        L.watch_out("De cijfers van de zeven emotiewoorden, het stemmingsdagboek met vijf dagen, de drie woorden van het uitgewerkte voorbeeld en de app van Oefening 3 zijn verzonnen door de course. De studies en de getallen daaruit zijn echt, zoals de 28 woorden van Russell, en de 54 Himba en 67 mensen in de Verenigde Staten van Gendron en anderen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zet je emoties op een vlak en geef je een nieuw punt een naam:

    1. Laat mensen elk woord, of het eigen gevoel, beoordelen op twee schalen van 1 tot 9: hoe onprettig of prettig, en hoe kalm of geactiveerd.
    2. Verplaats elk cijfer naar het vlak van -1 tot 1, zodat 5, het midden, op 0 komt, en 1 en 9 op de randen komen.
    3. Bereken voor een nieuw punt de afstand tot elk woord, en neem het woord met de kleinste afstand.
    4. Onthoud wat het vlak weglaat: de situatie. Twee getallen onderscheiden boosheid niet van angst.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Drie verzonnen emotiewoorden, elk met een valentie en een arousal van 1 tot 9. De `for`-loop gaat door de lijst, en haalt elke rij uit elkaar in `word`, `valence` en `arousal`. `valence - 5` zegt hoe ver het cijfer boven of onder het midden van de schaal ligt. Voer de cel uit.
    """)
    return


@app.cell
def example_middle():
    ratings = [["excited", 8, 8], ["calm", 7, 2], ["sad", 2, 3]]
    for word, valence, arousal in ratings:
        print(word, valence - 5, arousal - 5)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Het woord `excited` ligt op beide schalen 3 boven het midden: prettig en geactiveerd. Het woord `calm` ligt voor valentie 2 boven het midden en voor arousal 3 eronder, en `sad` ligt op beide schalen onder het midden. De getallen lopen nu van -4 tot 4, met 0 in het midden. In Oefening 1 maak je er punten van op het vlak van -1 tot 1, en in Oefening 2 zoek je het dichtstbijzijnde woord bij een nieuw punt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_place():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Op het vlak

        `place(rating)` geeft het punt op het vlak bij een cijfer. `rating` is een lijst van twee getallen van 1 tot 9: eerst de valentie, dan de arousal. De functie haalt de twee uit elkaar in `valence` en `arousal`. Vervang de `...` door een lijst van twee getallen: `valence` en `arousal`, elk verplaatst naar het vlak van -1 tot 1, zodat 1 een -1 wordt, 5 een 0 en 9 een 1.

        De check roept `place([9, 9])` aan, en dat moet `[1.0, 1.0]` geven. Daarna `place([5, 5])`, dat `[0.0, 0.0]` moet geven, en `place([3, 3])`, dat `[-0.5, -0.5]` moet geven. Daarna meer gevallen, met de zeven woorden uit de afbeelding erbij.
        """),
        L.task("Verplaats beide cijfers van de schaal van 1 tot 9 naar het vlak van -1 tot 1, de valentie eerst."),
    ])
    return


@app.cell(hide_code=True)
def exercise_place():
    box_place = L.code_box("place", lines=5)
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
            "`valence` en `arousal` lopen elk van 1 tot 9: een bereik van 8, met 5 in het midden. Het vlak loopt van -1 tot 1: een bereik van 2, met 0 in het midden. `return` geeft de lijst met beide getallen terug.",
            "Controleer met de hand met `place([7, 1])`: 7 ligt 2 boven het midden, de helft van de weg naar 9, en 1 ligt onderaan de schaal. De check verwacht dus `[0.5, -1.0]`.",
            "`    return ___`",
        ],
        why="`[(valence - 5) / 4, (arousal - 5) / 4]` trekt het midden af, zodat 5 op 0 komt, en deelt door 4, zodat 9 op 1 komt en 1 op -1. De volgorde telt: de valentie komt eerst. De gevallen die de check als eerste laat zien hebben twee gelijke getallen, en een lijst met de arousal vooraan valt pas op bij de andere gevallen.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_nearest():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Het dichtstbijzijnde woord

        `nearest(point, spots)` geeft het emotiewoord waarvan het punt het dichtst bij een nieuw punt ligt. `point` is een lijst `[x, y]` op het vlak, en `spots` is een lijst van woorden, elk een lijst van het woord en het punt van het woord: `[word, x, y]`. De functie begint met een lege `best` en met `best_d` op 99, meer dan elke afstand op het vlak. Voor elk `word` berekent de functie de afstand `d`, en houdt het woord als `d` kleiner is dan `best_d`. Vervang de `...` door de afstand tussen `point` en het punt `x`, `y` van het woord.

        De check roept `nearest([0.5, 0.25], [["excited", 0.75, 0.75], ["happy", 0.75, 0.25]])` aan, en dat moet `"happy"` geven. Daarna `nearest([-0.5, 0.5], [["sad", -0.75, -0.5], ["angry", -0.75, 0.75], ["calm", 0.5, -0.75]])`, dat `"angry"` moet geven, en `nearest([0.25, -0.5], [["sad", -0.75, -0.5], ["calm", 0.5, -0.75]])`, dat `"calm"` moet geven. Daarna meer gevallen, met de vijf dagen van het stemmingsdagboek uit de afbeelding erbij.
        """),
        L.task("Bereken de lengte van de rechte lijn van point naar het punt x, y van het woord."),
    ])
    return


@app.cell(hide_code=True)
def exercise_nearest():
    box_nearest = L.code_box("nearest", lines=10)
    box_nearest
    return (box_nearest,)


@app.cell(hide_code=True)
def check_nearest(box_nearest):
    result_nearest = L.check("nearest", box_nearest.value)
    result_nearest
    return (result_nearest,)


@app.cell(hide_code=True)
def hints_nearest():
    L.hints(
        "nearest",
        [
            "`point[0]` en `point[1]` zijn de twee getallen van het nieuwe punt, en `x` en `y` de twee getallen van het woord. `d` is de afstand tussen de twee punten, zoals in de loop van de oefening over afstand, en `** 0.5` neemt een wortel.",
            "Controleer met de hand met `nearest([0.0, 0.0], [[\"calm\", 0.3, -0.4], [\"tired\", 0.0, -0.6]])`: `calm` ligt 0,5 weg, want 0,09 + 0,16 = 0,25, en de wortel daaruit is 0,5, en `tired` ligt 0,6 weg. De check verwacht dus `\"calm\"`.",
            "`        d = ___`",
        ],
        why="`((point[0] - x) ** 2 + (point[1] - y) ** 2) ** 0.5` is de lengte van de rechte lijn tussen de twee punten. Zonder `** 0.5` kiezen de kwadraten alleen hetzelfde woord, want een kleinere afstand heeft altijd een kleiner kwadraat. Met `abs(point[0] - x) + abs(point[1] - y)` tel je de twee verschillen zonder kwadraten op: zo meet je langs de assen, en je krijgt een ander woord bij `nearest([0.0, 0.0], [[\"happy\", 0.5, 0.5], [\"calm\", 0.8, 0.0]])`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een gezicht in een app

    Gebruik wat je over de drie opvattingen las.
    """)
    return


@app.cell(hide_code=True)
def choice_which_view():
    choice_which = L.choice(
        "which",
        question="Een verzonnen app bekijkt een foto van iemand die fronst, en zegt: \"boos, 92%\". In werkelijkheid kneep deze persoon de ogen dicht tegen de zon. Welke opvatting uit deze les waarschuwt het duidelijkst dat een app zich zo kan vergissen?",
        options={
            "basic": "Basisemoties, want boosheid heeft een eigen gezicht",
            "right": "Geconstrueerde emotie",
            "plane": "Valentie en arousal, want een frons geeft een punt op het vlak",
            "none": "Geen van de drie, want een app met 92% heeft bijna altijd gelijk over een gezicht",
        },
        correct="right",
        why={
            "right": "Goed: volgens Barrett maakt het brein een emotie uit het lichaam, de situatie en geleerde begrippen, en een frons alleen zegt niet wat iemand voelt. In de overzichtsstudie fronsten boze mensen in ongeveer een kwart van de gevallen. Wat zou de app naast de foto nodig hebben?",
            "basic": "De app gaat juist uit van deze opvatting: één gezicht, één emotie. Welke opvatting zegt dat een frons alleen niet vertelt wat iemand voelt?",
            "plane": "Het vlak plaatst gevoelens op valentie en arousal, maar zegt niets over gevoelens aflezen uit een foto. Welke opvatting zegt dat een frons alleen niet vertelt wat iemand voelt?",
            "none": "Een percentage zegt hoe zeker de app is, niet hoe vaak de app gelijk heeft, en boze mensen fronsten in ongeveer een kwart van de gevallen. Welke opvatting zegt dat een frons alleen niet vertelt wat iemand voelt?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Waarom we machines als mensen behandelen](/course/open/hai-anthropomorphism?lang=nl) lazen mensen een geest in een machine. Hier zag je drie antwoorden op de vraag wat een emotie is: een paar basisemoties, elk met een eigen gezicht (Ekman), een plaats op het vlak van valentie en arousal (Russell), en iets wat het brein maakt uit het lichaam en de situatie (Barrett). Met je `place` liggen de zeven verzonnen woorden op het vlak van -1 tot 1, en met je `nearest` krijgt het verzonnen dagboek op donderdag `afraid` en op vrijdag `angry`, twee woorden op slechts een kwart van elkaar. In [Lengte, afstand en cosine similarity](/course/open/math-norms-cosine?lang=nl) mat je afstanden tussen vectoren; hier geeft een afstand een gevoel een naam. In *Emotie herkennen in tekst en lichaam* kijk je naar systemen die emotie proberen te lezen uit een tekst, een stem of een hartslag.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_nearest, result_place):
    L.wrap_up(result_place, result_nearest, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
