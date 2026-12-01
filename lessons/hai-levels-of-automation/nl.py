# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-levels-of-automation. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-levels-of-automation", "nl")
    C = L.checks   # consent en veto, de verzonnen voorstellen om een betaling te blokkeren, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_gulf():
    quick_gulf = L.choice(
        "quick-gulf",
        question="Een AI-assistent maakt van een lange tekst een nette tabel met getallen. De gebruiker kan niet zien of de getallen in de tabel kloppen. Voor welke gulf staat de gebruiker?",
        options={
            "execution": "De gulf of execution, want de gebruiker weet niet hoe je de assistent om een betere tabel vraagt",
            "right": "De gulf of evaluation: uitzoeken wat het systeem deed",
            "model": "Het conceptuele model, gekozen door de ontwerper",
            "image": "Het systeembeeld",
        },
        correct="right",
        why={
            "right": "Goed: de tabel staat er, en toch is aan het antwoord zelf moeilijk te zien of de tabel klopt. In deze les gaat het om wat er gebeurt als niemand op tijd controleert: wie handelt, de mens of het systeem?",
            "execution": "De gebruiker kreeg de tabel: het systeem iets laten doen lukte wel. Wat is hier moeilijk: het systeem laten handelen, of zien wat het systeem deed? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "model": "Het conceptuele model is de uitleg in het hoofd van de ontwerper, geen afstand voor de gebruiker om te overbruggen. Welke gulf gaat over zien wat het systeem deed? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "image": "Het systeembeeld is wat de gebruiker van het systeem ziet, zoals de tabel zelf. Welke gulf ligt tussen dat beeld en weten of de getallen kloppen? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
        },
    )
    quick_gulf
    return (quick_gulf,)


@app.cell(hide_code=True)
def quick_check_game():
    quick_game = L.choice(
        "quick-game",
        question="In het spel van Bansal en collega's heeft een AI gelijk bij 80% van de objecten. Een goed antwoord overnemen levert 4 cent op, en een fout antwoord overnemen kost 16 cent. Wat verdient een speler die elk antwoord overneemt, per object?",
        options={
            "reward": "3,2 cent, 80% van 4 cent",
            "right": "0 cent: de foute antwoorden kosten wat de goede opleveren",
            "loss": "−3,2 cent",
            "all": "4 cent, want elk overgenomen antwoord levert in het spel 4 cent op, wat de AI ook zei",
        },
        correct="right",
        why={
            "right": "Goed: 0,8 × 4 − 0,2 × 16 = 0. Elk antwoord overnemen lijkt op een systeem op niveau 7 in deze les: het systeem handelt elke keer, en een mens kijkt pas achteraf. Wat zou er veranderen als een mens eerst keek?",
            "reward": "3,2 cent verdient een speler die alleen de goede antwoorden overneemt. Wat kosten de 20% foute antwoorden? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "loss": "Dat zou de uitkomst zijn als de AI vaker fout zat dan goed. Wat geven 80% van 4 cent en 20% van 16 cent samen? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
            "all": "Een fout antwoord overnemen kost 16 cent. Wat geven de goede en de foute antwoorden samen, per object? Zie [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl).",
        },
    )
    quick_game
    return (quick_game,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    AI-systemen doen steeds meer zelf: mail sorteren, betalingen aanmerken, code schrijven en stappen uitvoeren voor een agent. Bij elk van deze systemen beslist iemand hoeveel het systeem zelf doet, en waar een mens erbij komt. Te weinig hulp laat mensen zitten met werk dat mensen niet bijhouden; te veel neemt de controle weg op plekken waar mensen de controle nodig hebben. Ben Shneiderman (2020) noemt het MCAS-systeem van de Boeing 737 MAX, na twee crashes van het vliegtuig, als voorbeeld van te veel automatisering. In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) keek je naar wat mensen denken over hoe een systeem werkt. Hier gaat het om hoe het werk verdeeld is tussen het systeem en de mens, en waarom één getal deze verdeling niet goed beschrijft.

    **Een voorbeeld uit het dagelijks leven.** Je stapt in een lift en drukt op 5. De lift doet de rest zelf: deuren sluiten, de snelheid kiezen en onderweg stoppen waar nodig. Toch houd je de controle waar het ertoe doet: je kunt de deuren openhouden, een andere verdieping kiezen of op de alarmknop drukken. Volgens Shneiderman maakt een goed ontworpen bediening van een lift veel automatisering mogelijk, met passende controle door de mens. De lift doet veel zelf, en toch heb je de controle: twee dingen die één schaal van handmatig tot automatisch niet tegelijk kan laten zien.
    """)
    return


@app.cell(hide_code=True)
def predict_tower():
    guess_tower = L.guess(
        "tower",
        question="Thomas Sheridan, een van de twee auteurs van een bekende schaal met tien niveaus van automatisering, schreef in 2014 over de hulpmiddelen van luchtverkeersleiders: de mensen die vliegtuigen door het luchtruim leiden. Welke niveaus zag Sheridan opkomen in de hulpmiddelen die luchtverkeersleiders helpen beslissen? Antwoord voordat je verder leest.",
        options={
            "high": "Niveaus 7 tot 9: hulpmiddelen die zelf handelen, en de verkeersleider achteraf inlichten of alleen als de verkeersleider erom vraagt",
            "veto": "Niveau 6: hulpmiddelen die handelen, tenzij de verkeersleider op tijd bezwaar maakt",
            "right": "Niveaus 2 tot 5: hulpmiddelen die opties bieden of er één voorstellen, en hooguit handelen na akkoord",
            "none": "Geen: verkeersleiders beslissen nog alles zonder hulp",
        },
        reveal="**Niveaus 2 tot 5.** Hulpmiddelen voor besluiten op de niveaus 2 tot 5 kwamen wel op, schreef Sheridan: hulpmiddelen die opties bieden, de opties beperken of er één voorstellen, en hooguit handelen als de verkeersleider akkoord geeft. Sheridan schreef ook dat het geen keuze tussen twee dingen is. De vraag is niet of je automatiseert, maar hoe ver: volgens Sheridan wijst veel onderzoek erop dat een niveau ergens tussen volledige automatisering en volledige controle door de mens het beste is.",
    )
    guess_tower
    return (guess_tower,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Tien niveaus.** Thomas Sheridan en William Verplank (1978) stelden een schaal op van tien niveaus voor hoeveel van een taak een computer doet. Raja Parasuraman, Thomas Sheridan en Christopher Wickens (2000) geven de schaal zo. Op niveau 1 biedt de computer geen enkele hulp: de mens neemt alle besluiten en doet alles zelf. Op niveau 4 stelt de computer één mogelijkheid voor; op niveau 5 voert de computer het voorstel uit als de mens akkoord geeft; op niveau 6 krijgt de mens een beperkte tijd om het voorstel tegen te houden, en daarna voert de computer het voorstel uit; en op niveau 7 voert de computer het voorstel meteen uit, en meldt het daarna altijd aan de mens. Op niveau 10 beslist de computer alles en handelt de computer zelf, zonder op de mens te letten. Tussen 5 en 6 zit een grote stap: op niveau 5 gebeurt er niets tot een mens ja zegt; op niveau 6 gebeurt alles, tenzij een mens op tijd nee zegt. Dat is een **automatiseringsniveau**: hoeveel van een taak een systeem zelf doet, op een schaal van volledig handmatig, via voorstellen die een mens goedkeurt, tot volledig autonoom handelen.

        **Vier fasen.** Parasuraman, Sheridan en Wickens delen een taak op in vier fasen: informatie verzamelen, de informatie analyseren, een besluit of handeling kiezen, en het besluit uitvoeren. Een systeem kan in elke fase op een ander niveau zitten. Neem een systeem dat betalingen op fraude controleert: het systeem leest elke betaling zelf en geeft elke betaling een score, en zit in de eerste twee fasen hoog, terwijl het systeem in de derde fase alleen een blokkade voorstelt en op een mens wacht. Eén getal voor het hele systeem verbergt dat verschil. Juist de fase met de duurste fouten kan zo het laagste niveau krijgen.

        **Supervisory control.** Hoe meer systemen zelf doen, hoe meer het werk van een mens verschuift van doen naar meekijken. Thomas Sheridan (1992) beschreef supervisory control zo: een of meer mensen programmeren af en toe een computer en krijgen voortdurend informatie van de computer, terwijl de computer zelf een regelkring sluit. Een automatische piloot is een voorbeeld: de piloot stelt de koers en de hoogte in, de automatische piloot vliegt het vliegtuig, en de piloot kijkt mee en neemt het over als dat nodig is. Dat is **supervisory control**: een manier van werken waarbij een computer een taak stap voor stap zelf uitvoert, terwijl een mens af en toe de doelen bepaalt, meekijkt wat de computer doet en ingrijpt waar dat nodig is. Een mens kan alleen ingrijpen bij wat de mens ziet: op niveau 6 gaat een voorstel dat niemand op tijd bekijkt gewoon door.

        **Twee assen.** Ben Shneiderman (2020) noemt de schaal van Sheridan en Verplank veel geciteerd, maar beperkend voor het denken, omdat de schaal suggereert dat meer automatisering ten koste moet gaan van controle door de mens. Sheridan schreef in 2000 zelf dat de beschrijvingen van de niveaus verrassend genoeg serieuzer genomen waren dan verwacht. Shneiderman tekent in plaats daarvan twee assen: hoeveel de computer automatiseert, en hoeveel controle mensen houden. Sommige systemen hebben veel automatisering nodig met weinig controle door de mens, omdat er snel gehandeld moet worden: het afgaan van een airbag, antiblokkeerremmen, pacemakers. Andere laten de controle bij mensen, zoals fietsen, piano spelen en bakken. Klokken en muizenvallen hebben van allebei weinig. En sommige hebben van allebei veel, zoals een digitale camera die zelf scherpstelt en het licht regelt, terwijl de persoon met de camera de foto kiest. Het nieuwe doel volgens Shneiderman: veel controle door de mens én veel automatisering. Dat is **human-centered AI**: een ontwerpaanpak voor AI-systemen met als doel veel automatisering en veel controle door de mens tegelijk: het systeem doet veel van het werk, en mensen kunnen zien wat het systeem doet, het systeem sturen en ingrijpen.

        De afbeelding laat de tien niveaus, de twee assen en de vier fasen zien.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Bij de tien niveaus doet het systeem meer naar boven toe. Bij de twee assen is rechtsboven het doel: veel automatisering, en mensen die nog steeds de controle hebben. Bij de vier fasen heeft hetzelfde systeem in elke fase een ander niveau.

        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **automatiseringsniveau** | oo-too-maa-tie-SEE-rings-nie-voo | hoeveel van een taak een systeem zelf doet, op een schaal van volledig handmatig, via voorstellen die een mens goedkeurt, tot volledig autonoom handelen | `consent`, `veto` |
        | **supervisory control** | soe-pur-VAI-zuh-rie kun-TROOL | een manier van werken waarbij een computer een taak stap voor stap zelf uitvoert, terwijl een mens af en toe de doelen bepaalt, meekijkt wat de computer doet en ingrijpt waar dat nodig is | `seen` |
        | **human-centered AI** | JOE-mun-SEN-turd ee-AI | een ontwerpaanpak voor AI-systemen met als doel veel automatisering en veel controle door de mens tegelijk: het systeem doet veel van het werk, en mensen kunnen zien wat het systeem doet, het systeem sturen en ingrijpen | — |
        """),
        L.watch_out("De course heeft de 20 betalingen, de voorstellen van het AI-systeem en welke voorstellen de analist bekijkt verzonnen. De analist in de oefeningen beoordeelt elk voorstel goed; in *De machine volgen als de machine fout zit* namen mensen ook foute voorstellen over."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kies je hoeveel een systeem zelf doet:

    1. Deel de taak op in fasen: informatie verzamelen, de informatie analyseren, een besluit kiezen en het besluit uitvoeren.
    2. Vraag per fase wat een fout kost, en hoe snel een besluit moet vallen.
    3. Vraag hoeveel aandacht mensen hebben: op niveau 5 gebeurt niet wat niemand goedkeurt; op niveau 6 gebeurt wel wat niemand tegenhoudt.
    4. Kies per fase een niveau, en geef mensen controle waar het ertoe doet: laat mensen zien wat het systeem doet, en laat mensen het systeem sturen, terugdraaien en stoppen.
    5. Tel per niveau de uitkomsten, zoals in de oefeningen: wat er gemist wordt, en wat er fout gaat.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Op niveau 7 voert het systeem elk voorstel uit en licht het systeem de analist achteraf in. Neem vijf voorstellen om een betaling te blokkeren: `right` heeft een 1 waar de betaling fraude is, en `seen` een 1 waar de analist het voorstel op tijd bekijkt. `1 - right` heeft een 1 voor elke betaling die in orde is. Voer de cel uit.
    """)
    return


@app.cell
def example_level_seven():
    import numpy as np

    right = np.array([1, 1, 0, 1, 0])
    seen = np.array([1, 0, 1, 1, 0])
    print((1 - right).sum())
    print(len(seen) - seen.sum())
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Op niveau 7 worden beide betalingen die in orde zijn geblokkeerd: 2. De analist hoort er pas achteraf van, en kan de blokkades dan opheffen. De analist bekijkt 3 van de 5 voorstellen op tijd, en 2 blijven ongezien. In Oefening 1 reken je uit wat er op niveau 5 wordt geblokkeerd, waar niets gebeurt zonder akkoord. In Oefening 2 doe je hetzelfde voor niveau 6, waar alles gebeurt tenzij de analist op tijd bezwaar maakt.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_consent():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Niveau 5: alleen blokkeren met akkoord

        `consent(right, seen)` geeft welke betalingen op niveau 5 worden geblokkeerd. `right` heeft een 1 voor elk voorstel dat klopt, een betaling die fraude is, en een 0 voor een betaling die in orde is; `seen` heeft een 1 voor elk voorstel dat de analist op tijd bekijkt, en een 0 voor de andere. De analist keurt elk voorstel goed dat klopt en wijst elk fout voorstel af, en doet dat alleen bij de voorstellen die de analist bekijkt. Na `import numpy as np` maakt `np.array` er de arrays `r` en `s` van. Je functie geeft een 1 voor elke betaling die wordt geblokkeerd, en een 0 voor de andere. Vervang de `...`.

        De check roept `consent([1, 1, 0, 1], [1, 1, 1, 1])` aan, wat `[1, 1, 0, 1]` moet geven: de analist bekijkt alle vier en wijst het derde voorstel af. Daarna `consent([1, 0, 1, 0], [1, 0, 1, 1])`, wat `[1, 0, 1, 0]` moet geven, en `consent([1, 1, 0, 1, 0], [1, 1, 0, 1, 1])`, wat `[1, 1, 0, 1, 0]` moet geven. Daarna gevallen met voorstellen die niemand bekijkt.
        """),
        L.task("Geef een 1 voor elke betaling die op niveau 5 wordt geblokkeerd."),
    ])
    return


@app.cell(hide_code=True)
def exercise_consent():
    box_consent = L.code_box("consent", lines=8)
    box_consent
    return (box_consent,)


@app.cell(hide_code=True)
def check_consent(box_consent):
    result_consent = L.check("consent", box_consent.value)
    result_consent
    return (result_consent,)


@app.cell(hide_code=True)
def hints_consent():
    L.hints(
        "consent",
        [
            "`r` heeft een 1 waar het voorstel klopt, en `s` een 1 waar de analist het voorstel op tijd bekijkt. Op niveau 5 wordt een betaling alleen geblokkeerd als allebei het geval is. Met welke berekening krijg je uit twee getallen van elk 1 of 0 alleen een 1 als allebei 1 zijn?",
            "Controleer met de hand met `consent([1, 0, 1], [1, 1, 0])`: het eerste voorstel klopt en de analist bekijkt het voorstel, en geeft akkoord; het tweede wordt bekeken maar is fout, en de analist wijst het af; het derde bekijkt niemand, en zonder akkoord gebeurt er niets. De check verwacht hier `[1, 0, 0]`.",
            "`    return ___`",
        ],
        why="`r * s` is alleen 1 waar allebei 1 zijn: het voorstel klopt, en de analist bekijkt het voorstel op tijd. `np.minimum(r, s)` en `r & s` geven hetzelfde. Alleen `r` blokkeert ook de goede voorstellen die niemand bekijkt, en op niveau 5 gaan deze betalingen door, want niemand gaf akkoord.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_veto():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Niveau 6: blokkeren, tenzij iemand bezwaar maakt

        `veto(right, seen)` geeft welke betalingen op niveau 6 worden geblokkeerd, met dezelfde `right` en `seen`. Het systeem blokkeert elke betaling die het systeem aanmerkt, tenzij de analist het voorstel op tijd bekijkt en fout vindt. Na `import numpy as np` maakt `np.array` er de arrays `r` en `s` van. Vervang de `...`.

        De check roept `veto([1, 1, 0, 1], [1, 1, 1, 1])` aan, wat `[1, 1, 0, 1]` moet geven, net als op niveau 5, want de analist bekijkt alle vier. Daarna `veto([1, 0, 1, 0], [1, 0, 1, 1])`, wat `[1, 1, 1, 0]` moet geven: niemand bekijkt het tweede voorstel, en de betaling wordt geblokkeerd, hoewel het voorstel fout is. Daarna `veto([0, 1, 0], [0, 1, 0])`, wat `[1, 1, 1]` moet geven. Daarna meer gevallen met voorstellen die niemand bekijkt.
        """),
        L.task("Geef een 1 voor elke betaling die op niveau 6 wordt geblokkeerd."),
    ])
    return


@app.cell(hide_code=True)
def exercise_veto():
    box_veto = L.code_box("veto", lines=8)
    box_veto
    return (box_veto,)


@app.cell(hide_code=True)
def check_veto(box_veto):
    result_veto = L.check("veto", box_veto.value)
    result_veto
    return (result_veto,)


@app.cell(hide_code=True)
def hints_veto():
    L.hints(
        "veto",
        [
            "`1 - r` heeft een 1 waar het voorstel fout is, en `s` een 1 waar de analist het voorstel op tijd bekijkt. Een veto vraagt allebei. Wat gebeurt er op niveau 6 met elk voorstel zonder veto, en hoe maak je van een 1 voor elk veto een 0 voor dezelfde betaling?",
            "Controleer met de hand met `veto([1, 0, 0], [0, 1, 0])`: het eerste voorstel bekijkt niemand, en de betaling wordt geblokkeerd; het tweede bekijkt de analist en vindt het fout, en de analist houdt het voorstel tegen; het derde bekijkt niemand, en ook deze betaling wordt geblokkeerd, hoewel het voorstel fout is. De check verwacht hier `[1, 0, 1]`.",
            "`    return ___`",
        ],
        why="`1 - s * (1 - r)` geeft een 0 waar de analist een voorstel bekijkt en fout vindt, en een 1 bij elk ander voorstel. `np.maximum(r, 1 - s)` geeft hetzelfde: geblokkeerd als het voorstel klopt, of als niemand het voorstel bekijkt. `r + 1 - s` telt de twee op, en geeft een 2 bij een goed voorstel dat niemand bekijkt.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Oefening 3. Een niveau voor de bank

    Gebruik wat de afbeeldingen van Oefening 1 en 2 lieten zien.
    """)
    return


@app.cell(hide_code=True)
def choice_which_first():
    choice_which = L.choice(
        "which",
        question="Een bank wil het systeem tegen fraude gaan gebruiken. Een fraude laten doorgaan kost de bank veel meer dan de betaling van een klant een uur blokkeren, en de analisten kunnen alleen een deel van de voorstellen op tijd bekijken. Welk ontwerp past het best?",
        options={
            "consent": "Niveau 5, want zonder akkoord van een mens mag er niets geblokkeerd worden",
            "all": "Niveau 10, want het systeem heeft gelijk bij 80% van de aangemerkte betalingen",
            "right": "Niveau 6, met de redenen op het scherm, en een makkelijke manier om een blokkade op te heffen",
            "manual": "Niveau 1: de analisten controleren elke betaling zelf, want een systeem hoort niet over geld te beslissen",
        },
        correct="right",
        why={
            "right": "Goed: in de afbeelding van Oefening 2 liet niveau 6 geen fraude door en blokkeerde het 2 betalingen die in orde zijn; met de redenen op het scherm en een snelle weg terug houden de analisten en de klanten controle over deze 2 blokkades. Dat is veel automatisering en veel controle door de mens tegelijk. In welke van de vier fasen zou je nog een mens houden?",
            "consent": "In de afbeelding van Oefening 1 liet niveau 5 6 fraudes door: de analisten bekeken de voorstellen niet op tijd, en zonder akkoord gebeurt er niets. Welke fout maakt niveau 5 als er weinig tijd is om te kijken?",
            "all": "Op niveau 10 negeert het systeem de analisten. In de afbeelding blokkeerde niveau 7 al 4 betalingen die in orde zijn, en niveau 10 zou niemand iets melden. Wie merkt de foute blokkades dan op?",
            "manual": "De analisten kunnen niet eens elk voorstel op tijd bekijken, en er zijn veel meer betalingen dan voorstellen. Wat mist de bank zonder de eerste twee fasen van het systeem: informatie verzamelen en de informatie analyseren?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Wat gebruikers denken dat het systeem doet: mentale modellen](/course/open/hai-mental-models?lang=nl) keek je naar wat mensen denken over hoe een systeem werkt. Hier keek je naar hoe het werk verdeeld is: een automatiseringsniveau zegt hoeveel een systeem zelf doet, van geen hulp tot handelen zonder op mensen te letten. Niveau 5 en 6 verschillen alleen in wat er gebeurt met een voorstel dat niemand bekijkt: op niveau 5 gebeurt het niet, en op niveau 6 wel. Eén schaal is niet genoeg: een systeem kan in elk van de vier fasen een ander niveau hebben, en de twee assen van Shneiderman laten zien dat veel automatisering en veel controle door de mens samen kunnen gaan, zoals in een lift. In *De machine volgen als de machine fout zit* namen mensen foute voorstellen over; op niveau 6 gaat een fout voorstel ook zonder zo'n vergissing door, zodra niemand kijkt. In *De ironieën van automatisering* kijk je wat er gebeurt met de mensen die meekijken terwijl het systeem het werk doet.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_consent, result_veto):
    L.wrap_up(result_consent, result_veto, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
