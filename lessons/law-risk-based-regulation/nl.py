# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-risk-based-regulation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-risk-based-regulation", "nl")
    C = L.checks   # expected_harm, risk_class en liability_cost, de toepassingen, grenzen en bedrijven, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl) en [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_soft():
    quick_soft = L.choice(
        "quick-soft",
        question="De praktijkcode voor AI-modellen voor algemene doeleinden is geschreven door onafhankelijke experts, met inbreng uit het veld. Met de code kan een bedrijf laten zien dat de AI Act nageleefd wordt. Welke vorm van regulering is dat?",
        options={
            "self": "Zelfregulering door de AI-bedrijven",
            "right": "Coregulering, met doelen uit de wet",
            "hard": "Hard law, alleen door de staat geschreven en gehandhaafd, met een boete voor elk bedrijf dat de code niet tekent",
            "court": "Een vonnis",
        },
        correct="right",
        why={
            "right": "Goed: de AI Act legt de doelen vast, en de code zegt hoe een bedrijf de doelen haalt. Werkt zo'n code voordat een systeem mensen bereikt, of na een schade?",
            "self": "Zelfregulering is als een sector zelf regels opstelt zonder dat een wet dat eist, en deze code hangt aan de AI Act. Welke vorm verbindt een wet en het veld? Zie [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl).",
            "hard": "De code tekenen is een keuze, en de experts achter de code zijn niet de staat. Welke vorm laat de details aan het veld over? Zie [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl).",
            "court": "Geen rechter schreef de code: experts deden dat, met inbreng uit het veld. Welke vorm verbindt een wet en het veld? Zie [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl).",
        },
    )
    quick_soft
    return (quick_soft,)


@app.cell(hide_code=True)
def quick_check_expected():
    quick_expected = L.choice(
        "quick-expected",
        question="Een weddenschap betaalt 10 euro uit met kans 0,5, en anders niets. Wat levert de weddenschap gemiddeld op?",
        options={
            "right": "5 euro, de helft van 10",
            "ten": "10 euro",
            "half": "0,5 euro",
            "luck": "Daar valt niets over te zeggen, want elke keer hangt de uitkomst af van geluk",
        },
        correct="right",
        why={
            "right": "Goed: 10 × 0,5 + 0 × 0,5 = 5, elke waarde keer de kans, opgeteld. Wat gebeurt er met het gemiddelde als de weddenschap 10 uitbetaalt bij één keer op de honderd?",
            "ten": "10 euro is wat de weddenschap uitbetaalt bij winst, en dat gebeurt de helft van de keren. Wat levert de weddenschap gemiddeld op? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "half": "0,5 is de kans, niet het bedrag. Wat is elke waarde keer de kans, opgeteld? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
            "luck": "Eén weddenschap hangt af van geluk, maar het gemiddelde over veel keren niet. Wat is elke waarde keer de kans, opgeteld? Zie [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl).",
        },
    )
    quick_expected
    return (quick_expected,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Een regel voor AI kan proberen een schade te voorkomen, of iemand na de schade laten betalen. Een wet kiest tussen de twee, per toepassing. De keuze bepaalt wat een maker moet doen voordat een systeem mensen bereikt, en wat er gebeurt als het misgaat. Strenge controles op elk systeem zouden onschuldige systemen, zoals een spamfilter, onder papierwerk begraven; helemaal geen controles zouden schadelijke systemen aan de rechter overlaten, als de schade al gedaan is. Deze les laat zien hoe een wet de twee kan afwegen: naar het risico van elke toepassing.

    **Een voorbeeld uit het dagelijks leven.** Je hebt een rijbewijs nodig om auto te mogen rijden: een examen voordat er schade is, want een auto kan doden. Een fiets vraagt geen rijbewijs; beschadig je er een geparkeerde auto mee, dan betaal je de schade achteraf. Hoe groter de schade die een voertuig kan doen, hoe meer de regels vragen voordat je vertrekt.
    """)
    return


@app.cell(hide_code=True)
def predict_matrix():
    guess_matrix = L.guess(
        "matrix",
        question="Een risicomatrix is een tabel die gevaren in een paar vakken indeelt, zoals klein, middel en groot, naar grove klassen van de kans en de ernst. Louis Anthony Cox (2008) vergeleek zulke tabellen met de exacte getallen. Neem twee willekeurige gevaren: hoe vaak kon een gangbare matrix goed en zonder twijfel zeggen welk van de twee het grootste risico is? Antwoord voordat je verder leest.",
        options={
            "most": "Bijna altijd",
            "half": "Ongeveer de helft van de keren",
            "right": "Minder dan 10% van de keren",
            "never": "Nooit, want een matrix toont vakken en woorden, en helemaal geen getallen",
        },
        reveal="**Minder dan 10% van de keren.** Volgens Cox kunnen gangbare risicomatrices slechts een klein deel van willekeurige paren gevaren goed en eenduidig vergelijken, bijvoorbeeld minder dan 10%. Een matrix zet heel verschillende risico's in hetzelfde vak. De plek van de randen tussen de vakken is een keuze: verschillende gebruikers kunnen dezelfde risico's in getallen tegengesteld beoordelen. In Oefening 2 zie je hetzelfde met grenzen: verschuif de grenzen, en toepassingen veranderen van klasse terwijl er aan de toepassingen niets verandert.",
    )
    guess_matrix
    return (guess_matrix,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Risico.** **Risico** is de kans dat iets schade veroorzaakt, gecombineerd met hoe ernstig de schade zou zijn; de AI Act definieert risico ook zo. Volgens artikel 3, lid 2, van de wet is risico de combinatie van de kans op schade en de ernst van de schade. De wet zegt niet hoe je de twee combineert. Een manier komt uit [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl): vermenigvuldig de ernst van elke schade met de kans, en tel de producten op. De uitkomst is de verwachte schade: de schade die een toepassing gemiddeld doet, elke keer dat de toepassing draait. In deze les is de kans de kans op een schade bij elk gebruik van een systeem. De ernst loopt van 1, een klein ongemak, tot 100, de ergste schade. Een zeldzame, heel ernstige schade kan net zo zwaar wegen als een veelvoorkomende kleine schade: 0,01 × 100 = 1, en 0,5 × 2 = 1 ook. In Oefening 1 telt `expected_harm(harms)` kans keer ernst op over de schades van één toepassing.
        """),
        mo.md(r"""
        **Reguleren naar risico.** Een **risicogebaseerde aanpak** is AI reguleren naar de schade die een toepassing kan veroorzaken; strenge regels voor toepassingen met een hoog risico, lichte of geen regels voor toepassingen met weinig risico, in plaats van dezelfde regels voor alle AI. Overweging 26 van de AI Act vraagt om een duidelijk omschreven risicogebaseerde aanpak, om tot een evenredig en doeltreffend geheel van bindende regels voor AI-systemen te komen. In de woorden van de course zegt de rest van de overweging dat de soort en de inhoud van de regels volgen uit hoe sterk en hoe breed de risico's zijn: een verbod voor sommige praktijken, eisen voor toepassingen met een hoog risico, en transparantieplichten voor andere. De wet rekent geen getal uit voor elk systeem: de wet somt soorten gebruik op, zoals werving en krediet, en een maker zoekt de toepassing op. De score in deze les laat alleen het idee achter de lijsten zien. Het opstellen van een lijst of het leggen van de grenzen is een keuze, en een andere keuze zet toepassingen in een andere klasse zonder dat er aan de toepassingen iets verandert. Cox vond hetzelfde bij risicomatrices: zulke tabellen kunnen dezelfde beoordeling geven aan risico's met heel verschillende getallen. In Oefening 2 zet `risk_class(score, limits)` een score in de bijbehorende klasse, met twee sets grenzen. De course koos de getallen en grenzen zo dat het spamfilter, de klantenchatbot, cv-selectie, kredietscores en sociale scoring uitkomen op de niveaus die de AI Act aan zulke toepassingen geeft.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Vooraf of achteraf.** Regels kunnen op twee momenten werken. Bij **regulering vooraf** (ex ante) gaat het om regels die werken voordat er schade is, zoals controles en goedkeuring voordat een product op de markt mag; de eisen van de AI Act voor toepassingen met een hoog risico werken zo. Bij **regulering achteraf** (ex post) gaat het om regels die werken nadat er schade is, zoals aansprakelijkheid voor de schade en boetes; deze regels schrikken alleen af als wie schade veroorzaakt verwacht te moeten betalen. Aansprakelijkheid is de wettelijke plicht om de schade te vergoeden als je de schade hebt veroorzaakt. Steven Shavell (1984) vroeg wanneer elk van de twee beter werkt, en noemde vier algemene factoren: verschillen in kennis over riskante activiteiten tussen de overheid en private partijen, de mogelijkheid dat partijen de schade niet volledig kunnen betalen, de kans dat partijen niet voor de rechter komen voor de schade, en de administratieve kosten. Kan een bedrijf de volledige schade niet betalen, of komt het bedrijf zelden voor de rechter, dan verwacht het bedrijf minder te betalen dan de schade die het bedrijf veroorzaakt, en dan schrikt aansprakelijkheid alleen te weinig af. Volgens Shavell zijn de keuzes in de praktijk grofweg verstandig: aansprakelijkheid voor de gewone risico's van ongelukken, regels vooraf voor activiteiten met grote risico's voor gezondheid of milieu.

        De EU gebruikt allebei bij AI. De AI Act werkt vooraf bij toepassingen met een hoog risico, en achteraf met boetes: een verbod overtreden kan een bedrijf tot 35 miljoen euro of 7% van de omzet in een jaar kosten, welk bedrag het hoogst is. En de nieuwe Europese richtlijn over aansprakelijkheid voor producten met een gebrek (2024/2853) geldt voor producten die op of na 9 december 2026 op de markt komen: een producent moet dan de schade door een product met een gebrek vergoeden zonder dat iemand schuld hoeft te bewijzen. Ook software telt: de definitie van een product omvat digitale productiebestanden en software. In Oefening 3 geeft `liability_cost(probability, damage, chance_sued, assets)` wat een bedrijf verwacht te betalen als alleen aansprakelijkheid werkt; `min` geeft het kleinste van twee getallen, en `max` het grootste.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **risico** | RIE-sie-koo | de kans dat iets schade veroorzaakt, gecombineerd met hoe ernstig de schade zou zijn; de AI Act definieert risico ook zo | `expected_harm(harms)` |
        | **risicogebaseerde aanpak** | RIE-sie-koo-ghuh-baa-zeer-duh AAN-pak | AI reguleren naar de schade die een toepassing kan veroorzaken; strenge regels voor toepassingen met een hoog risico, lichte of geen regels voor toepassingen met weinig risico, in plaats van dezelfde regels voor alle AI | `risk_class(score, limits)` |
        | **regulering vooraf** | ree-ghuu-LEE-ring voor-AF | regels die werken voordat er schade is, zoals controles en goedkeuring voordat een product op de markt mag; de eisen van de AI Act voor toepassingen met een hoog risico werken zo | `"high"` |
        | **regulering achteraf** | ree-ghuu-LEE-ring ach-tuh-RAF | regels die werken nadat er schade is, zoals aansprakelijkheid voor de schade en boetes; deze regels schrikken alleen af als wie schade veroorzaakt verwacht te moeten betalen | `liability_cost(probability, damage, chance_sued, assets)` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 1 december 2026 bij stonden, met de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. Zulke wetten veranderen: kijk naar de tekst die geldt op de dag dat je de tekst nodig hebt. De acht toepassingen, de schades, de twee sets grenzen en de drie bedrijven zijn verzonnen door de course, en de AI Act rekent geen score uit: de wet somt soorten gebruik op."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Om de regels voor een toepassing van AI af te wegen:

    1. Zet de mogelijke schades van de toepassing op een rij, elk met de kans en de ernst.
    2. Vermenigvuldig elke kans met de ernst, en tel de producten op: dat is de verwachte schade.
    3. Zoek de hoogste klasse waarvan de verwachte schade de laagste score haalt, en vraag wie de grenzen legde, en waarom daar.
    4. Vraag of aansprakelijkheid alleen de maker zou laten betalen: kan de maker de volledige schade betalen, en stappen de gedupeerden naar de rechter? Zo niet, dan doen regels vooraf wat aansprakelijkheid niet kan.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.LIMITS` is de lijst van grenzen van de course: elke klasse met de laagste verwachte schade waarmee een toepassing in de klasse komt, van de laagste klasse naar de hoogste. `C.USES` is een dict met de schades van acht toepassingen, en elke schade is een paar `(probability, severity)`. Voer de cel uit.
    """)
    return


@app.cell
def example_rules():
    for name, lowest in C.LIMITS:
        print(name, lowest)
    print(C.USES["customer chatbot"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De klantenchatbot (in de uitvoer customer chatbot) heeft twee schades: één met kans 0,05 en ernst 3, en een zeldzamere, ergere met kans 0,01 en ernst 10. De verwachte schade is 0,05 × 3 + 0,01 × 10 = 0,15 + 0,1 = 0,25. Dat haalt 0,2, de laagste score van beperkt (`"limited"`), maar niet 1, de laagste score van hoog (`"high"`), zodat de chatbot in beperkt valt. In Oefening 1 reken je de verwachte schade van elke toepassing uit, in Oefening 2 zet je elke toepassing in de bijbehorende klasse, en in Oefening 3 zie je wat aansprakelijkheid alleen een bedrijf laat betalen.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_harm():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De verwachte schade

        `expected_harm(harms)` geeft de verwachte schade van één toepassing. `harms` is een lijst van paren, één voor elke mogelijke schade van de toepassing: `(probability, severity)`, zoals `(0.05, 3)`. `for probability, severity in harms:` loopt de paren langs, zodat `probability` en `severity` de twee getallen van één schade zijn. `total` begint bij 0 en groeit met elke schade. Vervang de `...` door wat één schade bij `total` optelt.

        De check roept `expected_harm([(0.5, 10)])` aan, en dat moet `5` geven. Daarna `expected_harm([])`, dat `0` moet geven, en `expected_harm([(0.25, 8)])`, dat `2` moet geven. Daarna meer gevallen, met de acht toepassingen uit de afbeelding en toepassingen met twee schades erbij.
        """),
        L.task("Laat elke schade de kans keer de ernst toevoegen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_harm():
    box_harm = L.code_box("expected_harm", lines=6)
    box_harm
    return (box_harm,)


@app.cell(hide_code=True)
def check_harm(box_harm):
    result_harm = L.check("expected_harm", box_harm.value)
    result_harm
    return (result_harm,)


@app.cell(hide_code=True)
def hints_harm():
    L.hints(
        "expected_harm",
        [
            "`probability` en `severity` zijn de twee getallen van één schade, en `total` telt op wat elke schade toevoegt. Hoe weegt een verwachtingswaarde een waarde met de kans?",
            "Controleer met de hand met `expected_harm([(0.5, 2), (0.25, 4)])`: 0,5 × 2 = 1 en 0,25 × 4 = 1, samen 2. De check verwacht dus `2`.",
            "`        total = total + ___ * ___`",
        ],
        why="`probability * severity` weegt elke schade met de kans, zoals een verwachtingswaarde doet, en `total = total + ...` houdt de eerdere schades vast. De check laat eerst gevallen zien waarin elke toepassing één schade heeft, zodat een functie die alleen de laatste schade houdt pas bij de andere gevallen fout gaat, zoals bij de klantenchatbot met twee schades.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_class():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. De klasse van een score

        `risk_class(score, limits)` geeft de klasse van een score. `limits` is een lijst zoals `C.LIMITS`: paren `[name, lowest]`, van de laagste klasse naar de hoogste, waarbij een score vanaf `lowest` een toepassing in de klasse `name` zet. `found` begint als de naam van de eerste klasse, `limits[0][0]`. `for name, lowest in limits:` loopt de klassen langs, en als de voorwaarde geldt, houdt `found = name` de klasse vast. De klassen gaan van de laagste naar de hoogste, zodat de laatst bewaarde klasse de hoogste klasse is waarvan de score de laagste score haalt. Vervang de `...` door een voorwaarde: de score haalt de laagste score van de klasse.

        De check roept `risk_class(0.02, [["minimal", 0], ["limited", 0.2], ["high", 1], ["unacceptable", 20]])` aan, en dat moet `"minimal"` geven. Daarna `risk_class(3.2, [["minimal", 0], ["limited", 0.2], ["high", 1], ["unacceptable", 20]])`, dat `"high"` moet geven, en `risk_class(30, [["minimal", 0], ["limited", 0.2], ["high", 1], ["unacceptable", 20]])`, dat `"unacceptable"` moet geven. Daarna meer gevallen, met de acht toepassingen onder beide sets grenzen en scores precies op een grens erbij.
        """),
        L.task("Houd elke klasse waarvan de score de laagste score haalt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_class():
    box_class = L.code_box("risk_class", lines=7)
    box_class
    return (box_class,)


@app.cell(hide_code=True)
def check_class(box_class):
    result_class = L.check("risk_class", box_class.value)
    result_class
    return (result_class,)


@app.cell(hide_code=True)
def hints_class():
    L.hints(
        "risk_class",
        [
            "`score` is de verwachte schade van een toepassing, en `lowest` de laagste score van de klasse `name`. Een klasse telt als de score minstens de laagste score is: welke van de twee staat links?",
            "Controleer met de hand met `risk_class(1, [[\"minimal\", 0], [\"limited\", 0.2], [\"high\", 1], [\"unacceptable\", 20]])`: een score van precies 1 haalt de laagste score van high. De check verwacht dus `\"high\"`.",
            "`        if ___ >= ___:`",
        ],
        why="`score >= lowest` houdt een klasse zodra de score de laagste score haalt, ook als de score precies op de grens ligt. De check laat eerst gevallen zien waarin geen score precies op een grens ligt, zodat `score > lowest` pas bij de andere gevallen fout gaat, zoals bij een score van precies 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cost():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wat aansprakelijkheid een bedrijf laat betalen

        `liability_cost(probability, damage, chance_sued, assets)` geeft wat een bedrijf verwacht te betalen voor één keer gebruik van het systeem, als alleen aansprakelijkheid werkt. `probability` is de kans op de schade, `damage` de schade in euro, `chance_sued` de kans dat het bedrijf voor de schade voor de rechter komt, en `assets` wat het bedrijf bezit. Een rechter kan een bedrijf de schade laten betalen, en een bedrijf kan niet meer betalen dan het bedrijf bezit. `paid` is wat het bedrijf betaalt als het bedrijf voor de rechter komt, en de regel met `return` vermenigvuldigt `paid` met de twee kansen. Vervang de `...` door wat het bedrijf betaalt: de schade, maar nooit meer dan het bedrijf bezit.

        De check roept `liability_cost(0.5, 100, 1, 1000)` aan, en dat moet `50` geven. Daarna `liability_cost(0.5, 100, 0.5, 1000)`, dat `25` moet geven, en `liability_cost(0.25, 400, 0.5, 1000)`, dat `50` moet geven. Daarna meer gevallen, met de drie bedrijven uit de afbeelding en bedrijven die minder bezitten dan de schade erbij.
        """),
        L.task("Laat een bedrijf de schade betalen, maar nooit meer dan het bedrijf bezit."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cost():
    box_cost = L.code_box("liability_cost", lines=4)
    box_cost
    return (box_cost,)


@app.cell(hide_code=True)
def check_cost(box_cost):
    result_cost = L.check("liability_cost", box_cost.value)
    result_cost
    return (result_cost,)


@app.cell(hide_code=True)
def hints_cost():
    L.hints(
        "liability_cost",
        [
            "`paid` is wat het bedrijf betaalt als het bedrijf voor de rechter komt. `damage` is de schade in euro, en `assets` wat het bedrijf bezit: een rechter kan het bedrijf de schade laten betalen, maar niet meer dan het bedrijf bezit. Welke van `min` en `max` houdt het kleinste van twee getallen?",
            "Controleer met de hand met `liability_cost(0.5, 100, 1, 40)`: de schade is 100 euro, maar het bedrijf bezit 40 euro en betaalt 40, en 0,5 × 1 × 40 = 20. De check verwacht dus `20`.",
            "`    paid = ___(damage, assets)`",
        ],
        why="`min(damage, assets)` is de schade, tenzij het bedrijf minder bezit: dan alles wat het bedrijf bezit. De check laat eerst gevallen zien waarin elk bedrijf meer bezit dan de schade, zodat `paid = damage` pas bij de andere gevallen fout gaat, zoals bij de kleine start-up.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_regime():
    mo.md(r"""
    ### Oefening 4. Vooraf of achteraf?

    Gebruik de vier factoren van Shavell.
    """)
    return


@app.cell(hide_code=True)
def choice_regime_cell():
    choice_regime = L.choice(
        "regime",
        question="Een verzonnen betaalapp wordt een miljoen keer per dag gebruikt. Elke keer rekent de app met kans 0,01 de gebruiker 2 euro te veel. Weinig gebruikers stappen voor 2 euro naar de rechter. Welke regel past het best?",
        options={
            "liability": "Alleen aansprakelijkheid, zodat elke gebruiker kan procederen",
            "right": "Controles op de app voordat de app op de markt komt",
            "insurance": "Gebruikers zich laten verzekeren",
            "nothing": "Helemaal geen regels, want een schade van 2 euro is te klein om een wet over te maken",
        },
        correct="right",
        why={
            "right": "Goed: de schade loopt op tot 20.000 euro per dag, maar elke gebruiker raakt te weinig kwijt om naar de rechter te stappen, de kans die Shavell noemt dat partijen niet voor de rechter komen. Waar moet een controle voordat de app op de markt komt naar kijken?",
            "liability": "Aansprakelijkheid schrikt alleen af als het bedrijf verwacht te betalen. Hoeveel gebruikers stappen voor 2 euro naar de rechter, en wat verwacht het bedrijf dan te betalen?",
            "insurance": "Een verzekering betaalt de gebruikers terug, maar het bedrijf veroorzaakt nog steeds de schade en betaalt er niets voor. Welke regel laat het bedrijf de app veranderen?",
            "nothing": "Elke schade is klein, maar er zijn er 10.000 per dag, samen 20.000 euro. Wie betaalt de schade nu?",
        },
    )
    choice_regime
    return (choice_regime,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Hard law, soft law en wie de regels schrijft](/course/open/law-hard-and-soft-law?lang=nl) plaatste je een regel naar of de regel bindt en wie de regel schrijft; hier zag je wanneer een regel werkt, vooraf of achteraf, en hoe streng de regel per toepassing hoort te zijn. In [Verwachtingswaarde en variantie](/course/open/prob-expectation?lang=nl) woog je waarden met de kans; hier waren de waarden schades. Met je `expected_harm` lopen de acht toepassingen van 0,001 bij de tegenstander in een game tot 30 bij sociale scoring, een factor 30.000. Met je `risk_class` zijn 3 toepassingen minimaal, 1 beperkt, 3 hoog en 1 onaanvaardbaar, en met de lagere grenzen gaan 3 van de 8 een klasse omhoog. Met je `liability_cost` verwacht het grote bedrijf 90% te betalen van de schade die het bedrijf veroorzaakt, de kleine start-up 9%, en dun verspreide schade kost de maker 1%. In *CE-markering: hoe Europese productwetgeving werkt* zie je hoe de controles van de AI Act voordat een systeem op de markt komt in de praktijk werken.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_regime, result_class, result_cost, result_harm):
    L.wrap_up(result_harm, result_class, result_cost, choice_regime)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
