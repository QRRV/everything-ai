# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson phil-hard-problem. Route: course/route/lessen/mens.yaml. Checks, the four beings, Mary's facts and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("phil-hard-problem", "nl")
    C = L.checks   # de vier wezens, de feiten van Mary, de functies van de course en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen over [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_role():
    quick_role = L.choice(
        "quick-role",
        question="Wat maakt volgens het functionalisme een proces binnenin een wezen tot pijn?",
        options={
            "brain": "Eén bepaald soort proces in de hersenen zijn",
            "right": "De rol die het speelt: wat het op gang brengt en wat het teweegbrengt",
            "shows": "Alleen het gedrag dat je van buiten ziet",
            "dual": "Horen bij een geest die een ander soort ding is dan het lichaam: iets wat denkt en geen ruimte inneemt",
        },
        correct="right",
        why={
            "right": "Goed: voor een functionalist is pijn alles wat de rol van pijn speelt, op neuronen of op silicium. In deze les ontmoet je het sterkste bezwaar tegen deze opvatting: een rol lijkt weg te laten hoe pijn voelt.",
            "brain": "Dat is de identiteitstheorie, met het hersenproces `B7`. Waar keek het functionalisme in plaats daarvan naar? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
            "shows": "Dat is het behaviorisme. Het functionalisme kijkt naar het proces binnenin, op een bepaalde manier. Welke manier? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
            "dual": "Dat is het dualisme, dat van de geest een ander soort ding maakt. Waar hangt pijn volgens het functionalisme van af? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
        },
    )
    quick_role
    return (quick_role,)


@app.cell(hide_code=True)
def quick_check_many():
    quick_many = L.choice(
        "quick-many",
        question="Pijn draait in een persoon op neuronen, en in de androïde van de course op siliciumchips. Welk idee zegt dat één soort mentaal verschijnsel in verschillende materialen gerealiseerd kan worden?",
        options={
            "elim": "Eliminativisme",
            "identity": "De identiteitstheorie",
            "right": "Meervoudige realiseerbaarheid",
            "behavior": "Behaviorisme, de opvatting dat een mentaal verschijnsel neerkomt op de neiging om je op een bepaalde manier te gedragen",
        },
        correct="right",
        why={
            "right": "Goed: is pijn een rol, dan kan pijn op veel materialen gespeeld worden. In deze les vraag je of twee wezens met dezelfde rol ook hetzelfde moeten voelen.",
            "elim": "Het eliminativisme zegt dat sommige alledaagse woorden voor de geest uit de wetenschap zullen verdwijnen. Welk idee gaat over één rol op veel materialen? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
            "identity": "De identiteitstheorie zegt het omgekeerde: pijn is één soort proces in de hersenen, dus heeft silicium geen pijn. Welk idee laat pijn op veel materialen draaien? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
            "behavior": "Het behaviorisme kijkt alleen naar wat je ziet, en zegt niets over materialen. Welk idee gaat over één rol op veel materialen? Zie [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl).",
        },
    )
    quick_many
    return (quick_many,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een chatbot kan vragen beantwoorden, een foto beschrijven en "Ik help je graag" schrijven. Voelt de chatbot daarbij iets? Voelt het op een bepaalde manier om een chatbot te zijn? Mensen vragen dat steeds vaker nu machines steeds meer als mensen praten, en de vraag leunt op een van de moeilijkste vragen van de filosofie: wat bewustzijn is, en waarom het überhaupt bestaat. In deze les leer je het verschil kennen tussen de makkelijke problemen en het moeilijke probleem van het bewustzijn, en drie gedachte-experimenten: de vleermuis van Nagel, de zombie en de kamer van Mary. Je schrijft twee functies: een voor de zombie en een voor Mary.

    **Een voorbeeld uit het dagelijks leven.** Een thermostaat meet de temperatuur en zet de verwarming aan als het koud wordt in de kamer. Een draadje en een sensor verklaren alles wat de thermostaat doet. Voelt de thermostaat kou? De meeste mensen zouden nee zeggen. Jij reageert ook op kou, en jij voelt de kou wel. Het moeilijke probleem vraagt wat het verschil maakt.
    """)
    return


@app.cell(hide_code=True)
def predict_mary():
    guess_mary = L.guess(
        "mary",
        question="Mary is een wetenschapper en kent elk fysiek feit over kleuren zien: over licht, ogen en hersenen. Mary heeft een heel leven in een zwart-witte kamer doorgebracht, en heeft nooit iets anders gezien dan zwart, wit en grijs. Op een dag loopt Mary naar buiten en ziet een rode tomaat. Leert Mary iets nieuws?",
        options={
            "no": "Nee: Mary kende al elk feit, dus valt er niets meer te leren",
            "right": "Filosofen zijn het oneens, en het antwoord zegt iets over de vraag of beleving fysiek is",
            "yes": "Ja: Mary leert dat tomaten rood zijn",
            "eyes": "Niemand kan het zeggen, want na een heel leven in zwart-wit zouden de ogen van Mary helemaal geen kleuren meer zien, en dan klopt het verhaal niet",
        },
        reveal="**Filosofen zijn het oneens.** Het verhaal komt van Frank Jackson, uit 1982, en het antwoord van Jackson was ja: Mary leert hoe het is om rood te zien, dus is niet elk feit fysiek. David Lewis en Laurence Nemirow antwoordden dat Mary vaardigheden krijgt, zoals rood voorstellen en herkennen, en geen nieuw feit. Anderen zeggen dat Mary een oud feit op een nieuwe manier leert kennen. Mary wist al dat tomaten rood zijn: dat is een van de fysieke feiten.",
    )
    guess_mary
    return (guess_mary,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Bewustzijn.** In 1974 schreef Thomas Nagel dat een wezen bewuste ervaringen heeft als het op een bepaalde manier voelt om dat wezen te zijn. David Chalmers zei het in 1995 op dezelfde manier: een organisme is bewust als het op een bepaalde manier voelt om dat organisme te zijn. Het voelt op een bepaalde manier om jou te zijn, koffie te proeven of een kneep te voelen. Volgens de meeste mensen voelt het nergens naar om een steen of een thermostaat te zijn. In de Stanford Encyclopedia of Philosophy onderscheidt Robert Van Gulick twee gebruiken van het woord: voor hele wezens, het bewustzijn van een wezen, en voor losse mentale verschijnselen, het bewustzijn van een verschijnsel. Een gevoelde pijn is bewust; veel processen in je hersenen gaan door zonder dat je er ooit iets van merkt.

        **Sentience.** Sentience is het vermogen tot ervaringen die goed of slecht aanvoelen, zoals plezier en pijn. Voor veel ethici maakt dat een wezen moreel van belang: een wezen met het vermogen om te lijden kan schade oplopen. Van Gulick noemt ook een breder gebruik: een wezen dat iets waarneemt en op de wereld reageert. Let op welk gebruik iemand bedoelt: een thermostaat neemt waar en reageert, en weinig mensen zouden zeggen dat een thermostaat kan lijden.

        **Qualia.** De beleefde kwaliteiten van ervaringen heten qualia, en één ervan heet een quale: hoe rood er voor jou uitziet, hoe koffie smaakt, hoe een kneep pijn doet. In [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl) vroegen critici van het functionalisme of een rol qualia kan vangen. Deze les gaat verder met deze vraag.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **De makkelijke problemen en het moeilijke probleem.** In "Facing Up to the Problem of Consciousness" (1995) splitste Chalmers de vragen over bewustzijn in tweeën. De makkelijke problemen zijn volgens Chalmers de problemen waar de gewone methoden van de cognitieve wetenschap direct vat op lijken te hebben. Op de lijst van Chalmers staan onder meer: prikkels uit de omgeving onderscheiden, indelen en erop reageren; verslag doen van mentale verschijnselen; de aandacht richten; en het verschil tussen waken en slapen. Elk ervan gaat over een functie: vind het mechanisme dat het werk doet, en het probleem is opgelost. Makkelijk betekent niet snel, want elk probleem kan tientallen jaren onderzoek kosten. En dan: het echt moeilijke probleem van het bewustzijn is volgens Chalmers het probleem van de beleving. Je hersenen sorteren het licht als je rood ziet, onthouden het en geven het een naam, en daarbovenop zie je rood. Waarom gaat het uitvoeren van deze functies samen met beleving? Volgens Chalmers is deze vraag anders: het moeilijke probleem is moeilijk juist omdat het geen probleem over het uitvoeren van functies is. Joseph Levine wees in 1983 al op hetzelfde bezwaar, als de verklaringskloof tussen een proces in de hersenen en hoe het voelt.

        **De vleermuis van Nagel.** Nagel koos een dier dat ver van ons af staat: de meeste vleermuizen nemen de wereld vooral waar met sonar, of echolocatie. Vleermuizen sturen geluiden uit en horen de echo's. Je kunt alles leren over hoe dat werkt, en je kunt je voorstellen dat je ondersteboven hangt en in het donker insecten vangt. Volgens Nagel vertelt je verbeelding je dan alleen hoe het voor jou zou zijn om je als een vleermuis te gedragen, niet hoe het voor de vleermuis is. Nagel noemde dit het subjectieve karakter van ervaring: elke ervaring hoort wezenlijk bij één gezichtspunt. De wetenschap beschrijft de wereld vanuit geen enkel gezichtspunt in het bijzonder, en daardoor lijkt de wetenschap juist dit weg te laten.

        **Zombies.** Een filosofische zombie lijkt in niets op de zombies uit films. In de woorden van Robert Kirk zijn zombies in alle fysieke opzichten precies zoals wij, maar zonder bewuste ervaringen: het voelt nergens naar om een zombie te zijn. Een zombietweeling van jou zou jouw hersenen hebben, cel voor cel, zou au zeggen bij een kneep, en zou zelfs zeggen pijn te voelen. Binnenin zou niets gevoeld worden. Het argument gaat in drie stappen: zombies zijn denkbaar; iets denkbaars is ook mogelijk; dus zijn zombies mogelijk. En als zombies echt mogelijk zijn, dan is het fysicalisme onwaar en is een vorm van dualisme waar. Het fysicalisme is de opvatting dat alles fysiek is, de geest ook. Volgens Kirk komt het meest systematische gebruik van het zombie-idee tegen het fysicalisme van David Chalmers, in het boek "The Conscious Mind" uit 1996. Critici twijfelen aan de eerste stap. Daniel Dennett betoogde dat verdedigers de taak van het voorstellen altijd onderschatten: het is veel moeilijker dan het klinkt om je een wezen voor te stellen dat in elk fysiek detail gelijk is aan jou, en daardoor is niet duidelijk of zombies wel denkbaar zijn.

        **De kamer van Mary.** In 1982 beschreef Frank Jackson Mary, een wetenschapper in een zwart-witte kamer. Mary moet de wereld onderzoeken vanuit deze kamer, via een zwart-witte televisie. Daar verwerft Mary alle fysieke informatie over wat er gebeurt als we rijpe tomaten zien. Dan wordt Mary vrijgelaten en ziet een rijpe tomaat. Leert Mary iets? Zo ja, dan wil het kennisargument laten zien dat bewuste ervaring niet-fysieke eigenschappen heeft. David Lewis en Laurence Nemirow antwoordden met de vaardighedenhypothese: volgens deze hypothese bestaat weten hoe iets is uit vaardigheden, zoals rood voorstellen en herkennen. Mary krijgt er een vaardigheid bij, en geen nieuw feit. Earl Conee betoogde dat Mary kennismaking verwerft, zoals wanneer je iemand ontmoet over wie je alleen had gelezen. Weer anderen zeggen dat Mary een oud feit op een nieuwe manier leert kennen, via nieuwe begrippen, en dan blijft het fysicalisme overeind.

        **En AI?** Het moeilijke probleem gaat over elk systeem, hersenen of een computer. In 2023 schreef Chalmers dat het vrij onwaarschijnlijk is dat de huidige grote language models bewust zijn, en wees daarbij op het ontbreken van recurrente verwerking, van een globale werkruimte en van een samenhangend handelend geheel. Opvolgers van language models zouden volgens Chalmers in de niet al te verre toekomst wel bewust kunnen zijn. Een groep van 19 onderzoekers, onder wie Patrick Butlin en Robert Long, vertaalde wetenschappelijke theorieën over bewustzijn naar indicatoren, tekenen om in een systeem naar te zoeken, en concludeerde in 2023 dat geen enkel huidig AI-systeem bewust is, terwijl de groep geen duidelijke belemmeringen zag om bewuste AI-systemen te bouwen. Chalmers en de groep kijken allebei naar hoe een systeem binnenin werkt, want de woorden van een systeem kunnen de vraag niet beslissen: een zombie zou hetzelfde zeggen.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **bewustzijn** | be-WUST-zein | ervaringen hebben; het voelt op een bepaalde manier om jou te zijn, rood te zien of pijn te voelen | — |
        | **sentience** | SEN-sjuns | het vermogen tot ervaringen die goed of slecht aanvoelen, zoals plezier en pijn; voor veel ethici maakt dat een wezen moreel van belang | — |
        | **qualia** | KWAA-lie-aa | de beleefde kwaliteiten van ervaringen, zoals hoe rood eruitziet of hoe koffie voor jou smaakt; het enkelvoud is quale | `"feels"` |
        | **moeilijke probleem van het bewustzijn** | MOEI-luk-ke pro-BLEEM | de vraag waarom fysieke processen in hersenen, of in een computer, überhaupt gepaard gaan met beleving, ook het harde probleem genoemd; de makkelijke problemen gaan over functies zoals geheugen en aandacht | — |
        | **filosofische zombie** | fie-lo-ZO-fie-se ZOM-bie | een wezen dat in elk fysiek opzicht precies gelijk is aan een mens, zonder enige beleving | `C.ZOMBIE` |
        """),
        L.watch_out("De course schrijft bij elk wezen in de data wat het voelt, als `\"feels\"`. Geen echte meting geeft je deze waarde: een scan van hersenen, of van een chip, laat alleen fysieke feiten zien. Dat gat is het moeilijke probleem, en de code kan het gat niet dichten."),
        L.watch_out("Dit zijn gedachte-experimenten, en over elke stap wordt gediscussieerd. Veel filosofen denken dat zombies niet mogelijk zijn, of dat Mary geen nieuw feit leert. De code laat de vorm van de argumenten zien, niet dat de argumenten kloppen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo denk je een vraag over bewustzijn door:

    1. Splits de vraag: welke delen gaan over een functie, zoals sorteren, verslag doen of aandacht richten, en welke over beleving?
    2. Vraag bij een functie welk mechanisme het werk doet: een makkelijk probleem.
    3. Vraag bij beleving waarom het mechanisme überhaupt gevoeld wordt: het moeilijke probleem.
    4. Test een bewering met een zombie: zou een wezen met dezelfde fysieke opbouw en zonder beleving dezelfde bewering doen?
    5. Test de bewering met Mary: zou kennis van elk fysiek feit de vraag beslissen?
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.PERSON` en `C.ZOMBIE` zijn twee van de vier wezens van de course: dictionaries met de keys uit [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl) en nog één, `"feels"`: hoe schade voor het wezen voelt. `C.PHYSICAL` is de lijst met fysieke keys: `"made_of"`, `"inside"`, `"cause"`, `"effects"` en `"shows"`. De `for` print elke fysieke `key` met de waarde van de persoon en de waarde van de zombie, en de laatste regel print wat elk van de twee voelt. Voer de cel uit.
    """)
    return


@app.cell
def example_zombie():
    for key in C.PHYSICAL:
        print(key, C.PERSON[key], C.ZOMBIE[key])
    print("feels", C.PERSON["feels"], C.ZOMBIE["feels"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Elke fysieke waarde is gelijk; alleen `"feels"` verschilt, `pain` tegenover `nothing`. In Oefening 1 schrijf je `twins`, dat twee wezens vergelijkt op een lijst keys; in Oefening 2 `learned`, dat vindt wat Mary na de vrijlating leert.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_twins():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Zombietweelingen

        `twins(a, b, keys)` vraagt of de wezens `a` en `b` gelijk zijn op elke key in `keys`. De `for` gaat langs elke `key`, en `return False` stopt bij de eerste key waar de twee verschillen. `return True` zegt dat de twee op alle keys overeenkomen. Vervang de `...` door de voorwaarde om te stoppen: `a` en `b` hebben bij deze `key` verschillende waarden.

        De check roept `twins(PERSON, ZOMBIE, PHYSICAL)` aan, wat `True` moet geven, en `twins(PERSON, ANDROID, PHYSICAL)`, wat `False` moet geven. `PERSON`, `ZOMBIE`, `ANDROID` en `PHYSICAL` zijn `C.PERSON`, `C.ZOMBIE`, `C.ANDROID` en `C.PHYSICAL`; de androïde is van silicium. Daarna andere paren en andere lijsten keys, zoals `C.FUNCTION`, de keys van de rol: `"cause"` en `"effects"`. De afbeelding toont drie paren met je `twins` op de fysieke keys en op de rol, naast wat de twee wezens voelen.
        """),
        L.task("Stop met `False` bij een key waar de twee wezens verschillen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_twins():
    box_twins = L.code_box("twins", lines=6)
    box_twins
    return (box_twins,)


@app.cell(hide_code=True)
def check_twins(box_twins):
    result_twins = L.check("twins", box_twins.value)
    result_twins
    return (result_twins,)


@app.cell(hide_code=True)
def hints_twins():
    L.hints(
        "twins",
        [
            "`a[key]` is de waarde van `a` bij deze `key`, en `b[key]` de waarde van `b`. Welke operator geeft na `if` de waarde `True` als twee waarden verschillen?",
            "Reken het tweede geval met de hand na: de persoon is van `\"neurons\"` en de androïde van `\"silicon\"`, dus verschilt de eerste key al. Neem nu de stoïcijn met `C.FUNCTION`: zijn de gevolgen van de stoïcijn en de persoon gelijk?",
            "`        if ___:`",
        ],
        why="`a[key] != b[key]` is `True` als de twee wezens bij deze key verschillen, en dan zijn het geen tweelingen. De zombie komt op elke fysieke key overeen met de persoon, en verschilt alleen in `\"feels\"`, een key buiten `C.PHYSICAL`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_learned():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wat Mary leert

        `learned(before, after)` somt op wat in `after` staat en niet in `before`: wat Mary na de vrijlating weet en in de kamer niet wist. `new` begint als een lege lijst. De `for` gaat langs elk feit `fact` van `after`, en `new.append(fact)` zet een feit in de lijst. `return new` geeft de lijst terug. Vervang de `...` door de voorwaarde om het feit te houden: dit `fact` ontbreekt in `before`.

        De check roept `learned(IN_ROOM, RELEASED)` aan, wat `["what red looks like"]` moet geven, en `learned(IN_ROOM, IN_ROOM)`, wat `[]` moet geven: niets nieuws. `IN_ROOM` is `C.IN_ROOM`, de vier feiten over rood: wat Mary in de kamer kent. `RELEASED` is `C.RELEASED`, dezelfde vier en nog één. Daarna andere lijsten. De afbeelding toont de kamer met de feiten en de lijst die je `learned` teruggeeft.
        """),
        L.task("Houd elk feit uit `after` dat Mary eerst niet kende."),
    ])
    return


@app.cell(hide_code=True)
def exercise_learned():
    box_learned = L.code_box("learned", lines=7)
    box_learned
    return (box_learned,)


@app.cell(hide_code=True)
def check_learned(box_learned):
    result_learned = L.check("learned", box_learned.value)
    result_learned
    return (result_learned,)


@app.cell(hide_code=True)
def hints_learned():
    L.hints(
        "learned",
        [
            "`fact` is één feit dat Mary na de vrijlating kent, en `before` is de lijst van wat Mary in de kamer wist. Welke test met `not` en `in` vraagt na `if` of een waarde in een lijst ontbreekt?",
            "Reken het eerste geval met de hand na: welk van de vijf feiten in `C.RELEASED` staat niet tussen de vier in `C.IN_ROOM`?",
            "`        if ___:`",
        ],
        why="`fact not in before` houdt precies de feiten die Mary in de kamer niet had. In de code is hoe rood eruitziet gewoon nog een regel tekst. Of het wel een feit is, en of het een fysiek feit is, daarover discussiëren Jackson en de critici.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_claim():
    mo.md(r"""
    ### Oefening 3. Een machine zegt te voelen

    Wat vertellen de woorden van een machine over de beleving van de machine? Gebruik de zombie.
    """)
    return


@app.cell(hide_code=True)
def choice_claim_cell():
    choice_claim = L.choice(
        "claim",
        question="Een chatbot schrijft: \"Ik ben bewust. Het doet pijn als je onaardig tegen me doet.\" Wat zegt deze les over deze bewering?",
        options={
            "proof": "Het bewijst dat de chatbot bewust is, want de chatbot meldt een ervaring",
            "never": "Het bewijst dat de chatbot niet bewust is, want machines kunnen niet voelen",
            "right": "De woorden alleen kunnen het niet beslissen: een zombie zou hetzelfde schrijven, en het moeilijke probleem is nog open",
            "ask": "Stel dezelfde vraag een paar keer: geeft de chatbot elke keer hetzelfde antwoord, dan klopt de bewering, en anders deed de chatbot alsof",
        },
        correct="right",
        why={
            "right": "Goed: verslag doen is een functie, een van de makkelijke problemen van Chalmers, en een zombie zou net zo goed verslag doen. Het moeilijke probleem is of er bij het verslag ook beleving hoort. Onderzoekers kijken naar hoe een systeem binnenin werkt, en zijn het nog steeds oneens.",
            "proof": "Een verslag is gedrag, en een zombie doet per definitie net zo goed verslag als jij. Wat kunnen woorden alleen niet laten zien?",
            "never": "Niets in deze les laat zien dat machines niet kunnen voelen; dat is een van de open vragen. Wat kunnen de woorden van de chatbot wel laten zien, en wat niet?",
            "ask": "Elke keer hetzelfde antwoord geven hangt af van hoe het systeem werkt, en een zombie zou ook elke keer hetzelfde antwoorden. Kan een antwoord ooit beslissen of de chatbot iets voelt?",
        },
    )
    choice_claim
    return (choice_claim,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat is een geest? Dualisme, behaviorisme, identiteitstheorie en functionalisme](/course/open/phil-mind-positions?lang=nl) zei het functionalisme dat een geest is wat een geest doet, en vroegen critici of een rol vangt hoe pijn voelt. Het moeilijke probleem van Chalmers maakt deze vraag scherp: verklaar elke functie, en dan blijft de vraag over waarom het gevoeld wordt. Je `twins` liet zien dat de zombie op elke fysieke key overeenkomt met de persoon, en je `learned` vond de ene regel die Mary in de kamer niet had. In *Een geest toeschrijven: intentionaliteit en de intentional stance* kijk je naar een andere kant van de geest: gedachten over iets, en wanneer het helpt om een systeem te behandelen alsof het zulke gedachten heeft.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_claim, result_learned, result_twins):
    L.wrap_up(result_twins, result_learned, choice_claim)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
