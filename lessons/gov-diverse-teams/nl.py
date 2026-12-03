# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-diverse-teams. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-diverse-teams", "nl")
    C = L.checks   # shares, short en leads, de teams, de inwoners en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) en [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_conflicts():
    quick_conflicts = L.choice(
        "quick-conflicts",
        question="Wat gaf `conflicts(C.ROLES)` voor de verzonnen organisatie?",
        options={
            "audit": "`{\"internal audit\"}`: het team in de derde lijn",
            "right": "`{\"AI policy team\"}`: als enige team in de derde lijn met nog een andere lijn",
            "empty": "`set()`",
            "all": "`{\"AI policy team\", \"data science\"}`: elk team met werk in meer dan één lijn, welke lijnen het ook zijn",
        },
        correct="right",
        why={
            "right": "Goed: het AI policy team werkt in de tweede en de derde lijn, en zou zo werk controleren met een eigen aandeel erin. De rollen zijn nu verdeeld, maar wie zijn de mensen in deze rollen?",
            "audit": "Internal audit werkt alleen in de derde lijn, en blijft zo onafhankelijk. Welk team mengt de derde lijn met een andere lijn? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "empty": "Eén team mengt de derde lijn wel met een andere lijn. Welk team? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
            "all": "Data science werkt in twee lijnen, maar het zijn allebei rollen van het management, en dat mag in het model. Welk team werkt in de derde lijn en in een andere lijn? Zie [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl).",
        },
    )
    quick_conflicts
    return (quick_conflicts,)


@app.cell(hide_code=True)
def quick_check_size():
    quick_size = L.choice(
        "quick-size",
        question="`df` is de tabel met pinguïns. Wat geeft `df.groupby(\"island\").size()`?",
        options={
            "mean": "Het gemiddelde van elke kolom, per eiland",
            "right": "Per eiland het aantal rijen: hoeveel pinguïns van de tabel op het eiland zijn gevonden",
            "count": "Het getal 3: het aantal eilanden",
            "values": "Per eiland en per kolom het aantal ingevulde waarden, dus krijgt een kolom met gaten een lager aantal",
        },
        correct="right",
        why={
            "right": "Goed: `.size()` telt de rijen in elke groep. Hoe maak je van het aantal van elke groep een aandeel van de hele tabel?",
            "mean": "Dat doet `.mean()`. Welke methode telt de rijen van elke groep? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "count": "`.size()` geeft één getal voor elke groep, niet het aantal groepen. Hoeveel getallen geeft `.size()`? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
            "values": "Dat doet `.count()`. Wat telt `.size()`? Zie [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl).",
        },
    )
    quick_size
    return (quick_size,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) zeiden rollen en lijnen wie wat doet. Maar wie zijn de mensen in deze rollen? Een team ziet de problemen waar de eigen leden zelf tegenaan lopen, en kan de andere missen. In april 2019 telde een rapport van het AI Now Institute slechts 18% vrouwen onder de auteurs op de belangrijkste AI-conferenties. Volgens het rapport zijn het gebrek aan diversiteit in het AI-vak en de bias in AI-systemen twee kanten van hetzelfde probleem, met één aanpak voor allebei. In deze les vergelijk je het aandeel van elke groep in een team met de mensen waarvoor het team bouwt, vind je de ontbrekende groepen, en kijk je wie beslist. De groupby uit [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) doet het telwerk.

    **Een voorbeeld uit het dagelijks leven.** Een groep architecten zonder moeite met trappen tekent misschien een ingang met alleen treden. Iemand in een rolstoel ziet de ontbrekende hellingbaan meteen. Niemand in het eerste team wilde iemand buitensluiten; het probleem kwam gewoon nooit ter sprake.
    """)
    return


@app.cell(hide_code=True)
def predict_hires():
    guess_hires = L.guess(
        "hires",
        question="In augustus 2026 publiceerde LinkedIn cijfers over nieuwe aanstellingen in de VS. Welk aandeel van de nieuwe aanstellingen voor AI-functies in 2025 ging volgens jou naar vrouwen? Antwoord voordat je verder leest.",
        options={
            "right": "Ongeveer een kwart: 26%",
            "tenth": "Ongeveer 10%",
            "half": "Ongeveer de helft",
            "most": "Meer dan de helft: AI-functies zijn zo nieuw dat de oude verschillen van de techsector er niet in doorwerken",
        },
        reveal="**Ongeveer een kwart.** Volgens de cijfers van LinkedIn voor de VS ging in 2025 74% van de nieuwe aanstellingen voor AI-functies naar mannen en 26% naar vrouwen. In de andere beroepen was ongeveer de helft van de nieuwe aanstellingen een vrouw. Bij de functies van member of technical staff ging in 2025 82% van de nieuwe aanstellingen naar mannen; dit zijn de mensen achter de modellen. De data-annotators labelen data voor de modellen, voor een veel lager loon, en waren ongeveer half man en half vrouw. In Oefening 3 zie je wie beslist in een verzonnen team.",
    )
    guess_hires
    return (guess_hires,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Wie AI bouwt.** In april 2019 publiceerde het AI Now Institute het rapport Discriminating Systems. Volgens het rapport was 15% van de AI-onderzoekers bij Facebook een vrouw, en 10% bij Google. Zwarte werknemers waren goed voor slechts 2,5% van het personeel van Google, en voor 4% bij Facebook en bij Microsoft. Het rapport voegde eraan toe dat het diversiteitsprobleem niet alleen over vrouwen gaat. Nieuwere cijfers wijzen dezelfde kant op. In het AI Index Report 2024 van Stanford was 22,1% van de nieuwe gepromoveerden in de informatica in Noord-Amerika in 2022 een vrouw. Volgens de cijfers van LinkedIn kregen vrouwen in 2025 26% van de nieuwe aanstellingen voor AI-functies in de VS, en het verschil was het grootst bij de functies achter de modellen. Volgens Sarah Steinberg van LinkedIn doen vrouwen mee in de AI-economie, maar niet in de functies met de meeste kans op vooruitgang op lange termijn, op leiding en op beslissingsmacht. Elk van deze cijfers gaat over een paar bedrijven, één regio of de gebruikers van één platform, niet over de hele wereld.

        **Teamdiversiteit.** Teamdiversiteit is de mate waarin de mensen van een team verschillen, in demografie, vakgebied, ervaring, expertise en achtergrond. Het AI Risk Management Framework van het Amerikaanse National Institute of Standards and Technology (NIST), versie `1.0` van 26 januari 2023, heeft een categorie GOVERN 3: processen voor diversiteit, gelijkwaardigheid, inclusie en toegankelijkheid van het personeel krijgen voorrang bij het in kaart brengen, meten en beheren van de risico's van AI. De eerste stap, `GOVERN 3.1`, vraagt om beslissingen over deze risico's met de inbreng van een divers team, met als voorbeelden diversiteit in demografie, vakgebied, ervaring, expertise en achtergrond. `MAP 1.2` vraagt om teams uit meerdere vakgebieden, met voorrang voor samenwerking over de grenzen van een vakgebied heen. Diversiteit gaat over wie mensen zijn, en net zo goed over wat mensen weten: een team met alleen software-engineers mist misschien wat een jurist, een ontwerper of een verpleegkundige zou zien.

        **Wat regels vragen.** In de EU moedigt artikel 95 van de AI Act vrijwillige gedragscodes aan. Zo'n code kan gaan over inclusieve en diverse ontwikkelteams, en over de inspraak van de mensen voor wie een systeem gevolgen heeft; overweging 165 noemt diversiteit van de ontwikkelteams, met een evenwicht tussen mannen en vrouwen. Een gedragscode is vrijwillig: de AI Act maakt geen enkel team bij wet divers. In de VS vroeg America's AI Action Plan van 23 juli 2025 aan NIST om het kader te herzien, en om de verwijzingen naar desinformatie, naar diversiteit, gelijkwaardigheid en inclusie, en naar klimaatverandering eruit te halen. Volgens NIST krijgt het kader een update, en is een herziene versie in de maak. Bij de controle van de course op 3 december 2026 was versie `1.0`, met GOVERN 3, nog steeds het gepubliceerde kader. Hetzelfde idee, een team met meer zicht op een probleem, treft zo op verschillende plekken een verschillende politiek.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Wat de cijfers zeggen, en wat niet.** De afbeelding vergelijkt het verzonnen team van twaalf achter CityVoice, een spraakassistent voor de balie van een stad, met de volwassen inwoners van deze stad. Drie dingen vallen op. Ten eerste is niemand in het team 65 of ouder, tegen een kwart van de inwoners: verstaat CityVoice oudere stemmen slecht, dan merkt misschien niemand in het team het op, tot het systeem in gebruik is. `groupby` noemt alleen de groepen met minstens één persoon, dus blijft zo'n gat onzichtbaar, tot je door de groepen van de bevolking loopt. Ten tweede is één persoon in een team van twaalf ongeveer 8 procentpunt: een klein team kan geen afspiegeling van een stad zijn, en één non-binair teamlid geeft een aandeel van 0,08 tegen 0,01 in de stad. Ten derde zegt een telling niets over wie beslist, of over wie gehoord wordt: drie van de twaalf zijn leidinggevende.

        **Het team in code.** `C.TEAM` is een tabel met een rij voor elk van de twaalf mensen in het team van CityVoice, en vier kolommen: `"gender"`, `"age"` (een leeftijdsgroep, zoals `"30-49"`), `"field"` (zoals `"software"`) en `"role"` (`"lead"` of `"member"`). `C.POPULATION` is een dict met voor `"gender"` en voor `"age"` een dict met het aandeel van elke groep onder de inwoners, zoals `{"woman": 0.5, "man": 0.49, "nonbinary": 0.01}`. `C.SHARES` bevat de aandelen van `C.TEAM` per kolom als dicts, berekend door de course. `C.OTHER` is een tweede team van acht, met twee adviseurs naast de leidinggevenden en de gewone teamleden; de check gebruikt dit team. Alles is verzonnen door de course.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **teamdiversiteit** | TEEM-die-ver-sie-teit | de mate waarin de mensen van een team verschillen, in demografie, vakgebied, ervaring, expertise en achtergrond | `C.TEAM` |
        | `d.get(key, default)` | | de waarde onder `key` in de dict `d`, of `default` als `d` deze key niet heeft; een Series heeft ook `.get` | `{"a": 0.5}.get("b", 0)` geeft `0` |
        """),
        L.watch_out("Deze les is geen juridisch advies. Artikel 95 van de AI Act en het kader van NIST vragen om diverse teams, zonder plicht, zoals de course de teksten op 3 december 2026 las; NIST werkte toen aan een herziening van het kader."),
        L.watch_out("Gegevens over het gender, de leeftijd, de afkomst of een beperking van de mensen in een team zijn persoonsgegevens, en een deel daarvan is gevoelig volgens de AVG, zoals gegevens over etnische afkomst of gezondheid. Vragen naar zulke gegevens vraagt zorg, en mensen moeten vrij zijn om niet te antwoorden; een telling heeft dan ook een groep voor deze mensen nodig."),
        L.watch_out("Ook een team als afspiegeling van de bevolking vervangt de mensen voor wie een systeem bedoeld is niet: test met deze mensen, en stel deze mensen vragen. Artikel 95 noemt naast diverse teams de inspraak van de mensen voor wie een systeem gevolgen heeft."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo kijk je naar de diversiteit van een team achter een AI-systeem:

    1. Bepaal voor wie het systeem is, en zoek het aandeel van elke groep onder deze mensen op.
    2. Tel de mensen van het team per groep, en deel door de grootte van het team. Geef mensen zonder antwoord een eigen groep.
    3. Loop door de groepen van de bevolking, niet door de groepen van het team: een groep zonder iemand in het team heeft een aandeel van 0.
    4. Kijk ook wie beslist: tel de leidinggevenden per groep.
    5. Pak een gat aan als het telt: met nieuwe mensen, met andere vakgebieden, of met tests en gesprekken met de mensen voor wie het systeem is.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Wat zit er in `C.TEAM` en `C.POPULATION`, en wat doet `.get`? De cel laat de eerste drie rijen van `C.TEAM` zien en het aantal rijen, het aantal mensen per vakgebied, de aandelen van de leeftijdsgroepen onder de inwoners, en wat `.get` geeft voor een key in een dict en voor een key zonder plek in de dict. Voer de cel uit.
    """)
    return


@app.cell
def example_team():
    print(C.TEAM.head(3))
    print(len(C.TEAM))
    print(C.TEAM.groupby("field").size())
    print(C.POPULATION["age"])
    scores = {"a": 1}
    print(scores.get("a", 0), scores.get("b", 0))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De eerste drie rijen zijn mannen, twee van 30 tot 49 en één van 50 tot 64, en alle drie zijn leidinggevende; `len(C.TEAM)` geeft `12`. Zes van de twaalf werken in software, vier in data en twee in design: niemand in het team werkt in het recht, of aan de balie waarvoor CityVoice bedoeld is. Onder de inwoners hebben de leeftijdsgroepen de aandelen `{'under 30': 0.18, '30-49': 0.32, '50-64': 0.25, '65+': 0.25}`. `scores.get("a", 0)` geeft `1`, de waarde onder `"a"`, en `scores.get("b", 0)` geeft `0`, want `scores` heeft geen key `"b"`. In Oefening 1 geeft `shares` het aandeel van elke groep in een team; in Oefening 2 geeft `short` de groepen met in het team een kleiner aandeel dan onder de inwoners; in Oefening 3 telt `leads` de leidinggevenden per groep.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Aandelen per groep

        `shares(team, column)` geeft het aandeel van `team` in elke groep van de kolom `column`: het aantal van elke groep, gedeeld door het aantal mensen in het team. `team` is een tabel zoals `C.TEAM`, en `column` de naam van een kolom, zoals `"gender"`. Vervang de `...` door het aantal van elke groep in `column`, gedeeld door het aantal rijen van `team`. De check laat aandelen zien, afgerond op twee decimalen.

        De check roept `shares(C.TEAM, "gender")` aan, en dat moet `{"man": 0.67, "nonbinary": 0.08, "woman": 0.25}` geven. Daarna `shares(C.TEAM, "age")`, dat `{"30-49": 0.42, "50-64": 0.17, "under 30": 0.42}` moet geven. Daarna volgen meer gevallen, onder andere met het team van acht in `C.OTHER`, de kolom `"role"` en de eerste vier rijen van `C.TEAM`.
        """),
        L.task("Geef het aantal van elke groep terug, gedeeld door het aantal rijen van `team`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_shares():
    box_shares = L.code_box("shares", lines=3)
    box_shares
    return (box_shares,)


@app.cell(hide_code=True)
def check_shares(box_shares):
    result_shares = L.check("shares", box_shares.value)
    result_shares
    return (result_shares,)


@app.cell(hide_code=True)
def hints_shares():
    L.hints(
        "shares",
        [
            "`team.groupby(column).size()` telt de rijen van elke groep, en `len` van een tabel geeft het aantal rijen. Welke van de twee deel je door de andere?",
            "Controleer met de hand met `shares(C.TEAM, \"gender\")`: het team heeft 8 mannen, 3 vrouwen en 1 non-binair persoon, samen 12 mensen. 8 / 12 is ongeveer 0,67, 3 / 12 is 0,25, en 1 / 12 is ongeveer 0,08. De check verwacht dus `{\"man\": 0.67, \"nonbinary\": 0.08, \"woman\": 0.25}`.",
            "`    return team.groupby(column).size() / ___`",
        ],
        why="`team.groupby(column).size() / len(team)` deelt het aantal van elke groep door de grootte van het team. De check laat eerst gevallen zien waarin het team twaalf mensen heeft, zodat een functie met een deling door 12 pas bij de andere gevallen fout gaat, zoals bij `shares(C.OTHER, \"gender\")`, met acht mensen in het team.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_short():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Wie het team mist

        `short(share, population)` geeft de groepen van `population` met in het team een kleiner aandeel dan in de bevolking. `share` is een dict met het aandeel van elke groep in het team, zoals `C.SHARES["age"]`, en `population` een dict met het aandeel van elke groep in de bevolking, zoals `C.POPULATION["age"]`. `found` begint als een lege lijst, en de `for` loopt door de groepen van `population`, met telkens één `group`; bij een kloppende voorwaarde na `if` voegt `found.append(group)` de groep toe. Een groep zonder iemand in het team ontbreekt in `share`: het aandeel van deze groep is 0. Vervang de `...` door een voorwaarde: het aandeel van `group` in `share`, of 0 als `share` de groep niet heeft, is kleiner dan `population[group]`.

        De check roept `short(C.SHARES["gender"], C.POPULATION["gender"])` aan, en dat moet `["woman"]` geven. Daarna `short({"data": 0.25, "software": 0.75}, {"data": 0.5, "software": 0.5})`, dat `["data"]` moet geven. Daarna volgen meer gevallen, onder andere met de leeftijdsgroepen van `C.TEAM`, een groep zonder iemand in het team en een lege dict.
        """),
        L.task("Laat de voorwaarde kloppen als het aandeel van `group` in het team, of 0, kleiner is dan in `population`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_short():
    box_short = L.code_box("short", lines=7)
    box_short
    return (box_short,)


@app.cell(hide_code=True)
def check_short(box_short):
    result_short = L.check("short", box_short.value)
    result_short
    return (result_short,)


@app.cell(hide_code=True)
def hints_short():
    L.hints(
        "short",
        [
            "`.get` op `share` geeft het aandeel van `group`, of de meegegeven standaardwaarde als niemand in het team bij de groep hoort. Welke standaardwaarde staat voor niemand, en welke vergelijking vraagt of dat aandeel kleiner is dan `population[group]`?",
            "Controleer met de hand met `short(C.SHARES[\"age\"], C.POPULATION[\"age\"])`: onder 30 heeft 0,42 in het team tegen 0,18, en 30-49 heeft 0,42 tegen 0,32, dus heeft geen van beide een tekort. 50-64 heeft 0,17 tegen 0,25, en 65+ ontbreekt in `share` en telt als 0 tegen 0,25: allebei een tekort. De check verwacht dus `[\"50-64\", \"65+\"]`.",
            "`        if share.get(group, ___) < population[group]:`",
        ],
        why="`share.get(group, 0) < population[group]` neemt 0 voor een groep zonder plek in `share`. De check laat eerst gevallen zien waarin elke groep van de bevolking in het team zit, zodat een functie met alleen de groepen uit `share` pas bij de andere gevallen fout gaat, zoals bij `short(C.SHARES[\"age\"], C.POPULATION[\"age\"])`, met niemand van 65 of ouder in het team.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_leads():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Wie beslist

        `leads(team, column)` telt de leidinggevenden van `team` per groep van de kolom `column`. `team` is een tabel zoals `C.TEAM`, en `column` de naam van een kolom, zoals `"gender"`. `deciders` hoort de rijen van `team` met `"lead"` als `"role"` te bevatten: een voorwaarde op een kolom tussen de vierkante haken van `team[...]` houdt de rijen over waar de voorwaarde klopt. De laatste regel telt met `deciders.groupby(column).size()` de rijen van `deciders` per groep. Vervang de `...` door de voorwaarde: de kolom `"role"` van `team` is `"lead"`.

        De check roept `leads(C.TEAM, "gender")` aan, en dat moet `{"man": 3}` geven. Daarna `leads(C.TEAM, "age")`, dat `{"30-49": 2, "50-64": 1}` moet geven. Daarna volgen meer gevallen, onder andere met de adviseurs van `C.OTHER`, een team zonder leidinggevenden en de kolom `"field"`.
        """),
        L.task("Houd de rijen van `team` met `\"lead\"` als `\"role\"` over."),
    ])
    return


@app.cell(hide_code=True)
def exercise_leads():
    box_leads = L.code_box("leads", lines=4)
    box_leads
    return (box_leads,)


@app.cell(hide_code=True)
def check_leads(box_leads):
    result_leads = L.check("leads", box_leads.value)
    result_leads
    return (result_leads,)


@app.cell(hide_code=True)
def hints_leads():
    L.hints(
        "leads",
        [
            "`team[\"role\"]` is de kolom met de rol van elke persoon, en `deciders` houdt de rijen van `team` over waar de voorwaarde klopt. Welke vergelijking vraagt of een waarde gelijk is aan `\"lead\"`?",
            "Controleer met de hand met `leads(C.TEAM, \"gender\")`: de eerste drie rijen van `C.TEAM` zijn de leidinggevenden, en alle drie zijn man; de negen gewone teamleden tellen niet mee. De check verwacht dus `{\"man\": 3}`.",
            "`    deciders = team[team[\"role\"] ___ \"lead\"]`",
        ],
        why="`team[\"role\"] == \"lead\"` houdt alleen de leidinggevenden over. De check laat eerst gevallen zien waarin iedereen leidinggevende of gewoon teamlid is, zodat een functie met `team[\"role\"] != \"member\"` pas bij de andere gevallen fout gaat, zoals bij `leads(C.OTHER, \"gender\")`, met de twee adviseurs als leidinggevende geteld.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_duty():
    mo.md(r"""
    ### Oefening 4. Plicht of keuze

    De AI Act legt plichten op aan de aanbieders van AI-systemen, van de verboden tot de regels voor systemen met een hoog risico. Artikel 95 gaat over gedragscodes.
    """)
    return


@app.cell(hide_code=True)
def choice_duty_cell():
    choice_duty = L.choice(
        "duty",
        question="Verplicht de AI Act bedrijven om AI te bouwen met diverse ontwikkelteams?",
        options={
            "report": "Ja: elke aanbieder van een AI-systeem met een hoog risico moet de samenstelling van het team melden bij een nationale toezichthouder",
            "right": "Nee: de AI Act moedigt vrijwillige gedragscodes aan, en zo'n code kan over diverse teams gaan",
            "match": "Ja: elk team moet een afspiegeling zijn van de bevolking van de EU",
            "silent": "Nee: de AI Act zegt niets over de mensen achter AI",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 95 kunnen gedragscodes voor de vrijwillige toepassing van eisen gaan over inclusieve en diverse ontwikkelteams en over de inspraak van de mensen voor wie een systeem gevolgen heeft. Geen juridisch advies. Waarom laat een wetgever dit misschien aan vrijwillige codes over?",
            "report": "Zo'n plicht staat niet in de AI Act. Waar in de AI Act komen diverse teams voor, en hoe bindend is dat deel?",
            "match": "Geen wet verplicht een team tot een afspiegeling van een bevolking. Waar in de AI Act komen diverse teams voor, en hoe bindend is dat deel?",
            "silent": "De AI Act noemt diverse teams wel, in artikel 95 en in overweging 165, als onderwerp voor vrijwillige gedragscodes. Wat vraagt een vrijwillige code, en wat laat zo'n code open?",
        },
    )
    choice_duty
    return (choice_duty,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [AI besturen in een organisatie: rollen, beleid en drie lijnen](/course/open/gov-ai-in-organizations?lang=nl) zeiden rollen en lijnen wie wat doet; hier keek je naar de mensen in deze rollen. De groupby uit [Eén getal per groep: groupby](/course/open/data-groupby?lang=nl) deed het telwerk, en de waarschuwing van toen geldt hier ook: een aandeel op basis van één persoon zegt weinig. Volgens je `shares` is twee derde van het verzonnen team van CityVoice man en een kwart vrouw, tegen ongeveer half om half onder de inwoners. Volgens je `short` zijn vrouwen in het team ondervertegenwoordigd, en de inwoners van 50 tot 64 en van 65 of ouder ook; niemand in het team is 65 of ouder, tegen een kwart van de inwoners. Volgens je `leads` zijn alle drie de leidinggevenden mannen tussen 30 en 64. Zulke cijfers bewijzen niet dat CityVoice de oudere inwoners in de steek laat, maar volgens deze cijfers weet je waar je moet kijken, en wie je iets moet vragen. Hierna volgt op de route van dit domein *Verantwoord met data werken in een organisatie*: wat een organisatie weet over de eigen data telt net zo zwaar als wie ermee bouwt.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_duty, result_leads, result_shares, result_short):
    L.wrap_up(result_shares, result_short, result_leads, choice_duty)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
