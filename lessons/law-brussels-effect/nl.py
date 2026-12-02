# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-brussels-effect. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-brussels-effect", "nl")
    C = L.checks   # extra, one_version en missing, de gebruikers van de vertaalapp, de kosten, de bedrijven A tot en met E, de regels en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_window():
    quick_window = L.choice(
        "quick-window",
        question="In de verzonnen technologie van de course zonder sandbox was er vanaf jaar 5 genoeg bekend. Waarom kon geen enkele wet de technologie op tijd veranderen?",
        options={
            "never": "Er was nooit genoeg bekend",
            "right": "In jaar 5 kostte een wijziging meer dan het budget",
            "sandbox": "De AI Act verbood regels zolang er geen sandbox was",
            "cheap": "Een wijziging werd elk jaar goedkoper, zodat de wetgever kon wachten zo lang als nodig was en de technologie daarna nog kon veranderen",
        },
        correct="right",
        why={
            "right": "Goed: in jaar 5, als er genoeg bekend is, kost een wijziging 7 miljoen euro, meer dan het budget van 5; in jaar 4 is er te weinig bekend. Hoe ver reikt een regel als de regel er eenmaal is?",
            "never": "Vanaf jaar 5 is 0,8 van het benodigde bewijs binnen, zodat er genoeg bekend is. Wat stond er toen in de weg? Zie [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl).",
            "sandbox": "De AI Act zet sandboxes op, en verbiedt geen regels zonder sandbox. Wat stond er in jaar 5 in de weg? Zie [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl).",
            "cheap": "Een wijziging werd duurder naarmate de technologie zich verspreidde, van 0,1 miljoen euro in jaar 0 tot 7 miljoen in jaar 5. Wat betekende dat in jaar 5? Zie [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl).",
        },
    )
    quick_window
    return (quick_window,)


@app.cell(hide_code=True)
def quick_check_precaution():
    quick_precaution = L.choice(
        "quick-precaution",
        question="Wat staat het voorzorgsbeginsel een wetgever toe?",
        options={
            "ban": "Elke nieuwe technologie verbieden",
            "wait": "Wachten tot de schade bewezen is",
            "right": "Ingrijpen voordat het bewijs over de schade compleet is",
            "sandbox": "Het bewijs overslaan door bedrijven de producten in een sandbox te laten testen, waar helemaal geen regels gelden",
        },
        correct="right",
        why={
            "right": "Goed: als een activiteit ernstige schade kan veroorzaken, is het ontbreken van volledige wetenschappelijke zekerheid geen reden om beschermende maatregelen uit te stellen. Kan een strenge regel van één plek mensen elders beschermen?",
            "ban": "Het beginsel vraagt om beschermende maatregelen waar ernstige schade kan komen, niet om een verbod op alles wat nieuw is. Wat staat het beginsel toe? Zie [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl).",
            "wait": "Wachten op bewijs is juist waar het beginsel tegen pleit. Wat staat het beginsel dan toe? Zie [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl).",
            "sandbox": "Een sandbox draait onder toezicht van een toezichthouder, met waarborgen, en het voorzorgsbeginsel gaat over ingrijpen op onvolledig bewijs. Wat staat het beginsel toe? Zie [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl).",
        },
    )
    quick_precaution
    return (quick_precaution,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    De EU maakt regels voor de eigen markt, en toch krijgen mensen in Brazilië, de VS of Japan vaak producten die de regels volgen. Soms is het voor een bedrijf dat overal verkoopt goedkoper om overal de strengste regels te volgen dan om voor elke markt een eigen versie te maken, en dan bereikt een regel uit Brussel mensen die nooit op de makers van de regel stemden. Voor AI telt dat dubbel: het bepaalt of de AI Act AI-systemen ver buiten de EU vormgeeft, en het laat zien hoe een wetgever op één plek kan sturen wat bedrijven over de hele wereld doen. Kun je uitrekenen wanneer één versie goedkoper is, dan zie je wanneer een strenge regel zich verspreidt en wanneer de regel bij de grens stopt.

    **Een voorbeeld uit het dagelijks leven.** Denk aan een bakker die brood verkoopt in twee dorpen; één dorp verbiedt een bepaalde toevoeging in brood. Voor twee soorten brood heb je twee recepten nodig, twee soorten etiketten en zorg dat de broden nooit door elkaar raken: één brood met de toevoeging en één zonder. Vaak is het eenvoudiger om voor beide dorpen één brood zonder de toevoeging te bakken. De klanten in het andere dorp krijgen dan brood volgens de regel van het strengere dorp, ook al vroeg het eigen dorp er nooit om.
    """)
    return


@app.cell(hide_code=True)
def predict_microsoft():
    guess_microsoft = L.guess(
        "microsoft",
        question="De AVG ging op 25 mei 2018 in de EU gelden. De wet geeft mensen rechten, zoals het recht om de gegevens van een bedrijf over jezelf in te zien, te verbeteren en te laten wissen. Een paar dagen eerder maakte Microsoft bekend wat het bedrijf met deze rechten zou doen. Wat? Antwoord voordat je verder leest.",
        options={
            "eu": "De rechten alleen geven aan gebruikers in de EU",
            "right": "De rechten wereldwijd geven aan alle particuliere klanten",
            "leave": "Stoppen met de verkoop van sommige producten in de EU",
            "court": "Naar de rechter stappen tegen de AVG, zodat gebruikers buiten de EU de oude regels zo lang mogelijk zouden houden",
        },
        reveal="**Wereldwijd.** Op 21 mei 2018 schreef Julie Brill, de privacyverantwoordelijke van Microsoft, dat Microsoft de rechten uit de kern van de AVG zou uitbreiden naar alle particuliere klanten, wereldwijd. Het gaat om het recht om te weten welke gegevens Microsoft over je verzamelt, om de gegevens te verbeteren, te wissen en zelfs mee te nemen naar een ander bedrijf. De AVG beschermt mensen in de EU; buiten de EU besloot Microsoft zelf om dezelfde rechten te geven. In Oefening 1 reken je uit wat zo'n keuze kost.",
    )
    guess_microsoft
    return (guess_microsoft,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Eén markt, regels voor de wereld.** In een artikel uit 2012 wees de rechtsgeleerde Anu Bradford op de eenzijdige macht van Europa om wereldwijde markten te reguleren. De EU maakt alleen regels voor de eigen markt, volgens een schatting van Eurostat 452 miljoen mensen op 1 januari 2026, en toch gaan de regels vaak gelden voor producten overal ter wereld. Bradford noemde dat verschijnsel het Brussels Effect. Het **Brussel-effect** is het verschijnsel dat Europese regels zich over de wereld verspreiden, omdat bedrijven het makkelijker vinden overal de regels van de strengste markt te volgen en andere landen de regels overnemen; een term van Anu Bradford. Een veel aangehaald voorbeeld is de AVG, de Europese wet over persoonsgegevens en privacy. In de verzonnen vertaalapp van de course wonen 40 van de 120 miljoen gebruikers in de EU, en het volgen van de EU-regels kost 0,2 euro per gebruiker per jaar. In Oefening 1 geeft `extra(users, per_user)` wat het volgen van de EU-regels de app buiten de EU kost.
        """),
        mo.md(r"""
        **Eén versie of twee.** Waarom zou een bedrijf EU-regels volgen waar niemand erom vraagt? Volgens Bradford gebeurt dat vooral als het gedrag of de productie van een bedrijf ondeelbaar is: als het juridisch of technisch niet kan, of economisch niet loont, om in verschillende markten verschillende normen aan te houden. Een bedrijf met één versie overal betaalt om ook in de andere markten de EU-regels te volgen; een bedrijf met twee versies betaalt om een tweede versie te bouwen en bij te houden, bij de app 20 miljoen euro per jaar. Kost één versie niet meer, dan houdt het bedrijf één versie, en zo wordt de EU-regel volgens Bradford een wereldwijde regel: het de facto Brussel-effect. Daarna kunnen bedrijven die de producten aanpasten bij de eigen regering aandringen op dezelfde regels, zodat ook bedrijven die alleen thuis verkopen de regels moeten volgen: het de jure Brussel-effect. Volgens de OECD is de Braziliaanse wet over persoonsgegevens grotendeels verenigbaar met de Europese normen van de AVG, en UNCTAD telt 137 van de 194 landen met een wet die gegevens en privacy beschermt, niet allemaal naar het voorbeeld van de AVG. In Oefening 2 geeft `one_version(extra, second)` de bedrijven waarvoor één versie niet meer kost dan een tweede versie.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Vijf voorwaarden.** Een grote markt is niet genoeg. Volgens Bradford zijn deze voorwaarden nodig om regels te stellen voor de wereldhandel: een grote eigen markt, veel capaciteit om te reguleren, en de neiging om strenge regels te handhaven bij inelastische doelen, zoals consumentenmarkten, en niet bij elastische doelen, zoals kapitaal. Een inelastisch doel kan niet aan de regels ontsnappen, zoals de kopers op een markt; geld kan naar een ander land, zodat een regel over geld zich minder makkelijk verspreidt. De vijfde voorwaarde is de ondeelbaarheid: de reden om één versie te houden. Het boek van Bradford uit 2020 behandelt de vijf voorwaarden één voor één. In de course betekent `True` dat een voorwaarde geldt, `False` dat de voorwaarde niet geldt, en `None` dat niemand het nog weet. In Oefening 3 geeft `missing(conditions)` de voorwaarden waarvan niet bekend is dat de voorwaarden gelden.
        """),
        mo.md(r"""
        **En de AI Act?** De AI Act reikt verder dan de eigen bedrijven van de EU: volgens artikel 2, lid 1, onder a, geldt de wet voor aanbieders die AI-systemen of AI-modellen voor algemene doeleinden in de EU op de markt brengen, ongeacht of de aanbieders in de EU of in een derde land gevestigd zijn. Het is open of de wet ook AI elders verandert. In 2022 schreven Charlotte Siegmann en Markus Anderljung voorzichtig dat zowel een de facto als een de jure Brussel-effect waarschijnlijk is voor delen van de Europese regels. Een bedrijf heeft wel een derde uitweg: de EU overslaan. In juli 2024 zei Meta een multimodaal Llama-model uit te brengen, alleen niet in de EU, vanwege de onvoorspelbare Europese regelgeving. Een markt van 452 miljoen mensen overslaan kost een bedrijf ook iets, en welke keuze wint verschilt per product.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **Brussel-effect** | BRUS-sul-uh-FEKT | het verschijnsel dat Europese regels zich over de wereld verspreiden, omdat bedrijven het makkelijker vinden overal de regels van de strengste markt te volgen en andere landen de regels overnemen; een term van Anu Bradford | `one_version(extra, second)` |
        """),
        L.watch_out("Het Brussel-effect is geen regel van de EU. De AVG en de AI Act gaan over wat in de EU verkocht of gebruikt wordt; bedrijven besluiten zelf om de regels elders ook te volgen, en andere landen besluiten zelf om de regels over te nemen. Ook een wet die op de AVG lijkt kan in de details verschillen; lees de tekst van elke wet."),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de teksten zoals de teksten er op 1 december 2026 bij stonden, met de AI Act zoals de wet op 27 juli 2026 luidde, na de wijzigingen van de Digital Omnibus over AI. De vertaalapp, de gebruikers en kosten, de bedrijven A tot en met E en de regels voor spaargeld en AI-modellen zijn verzonnen door de course; echte bedrijven wegen veel meer af dan twee kosten, zoals hoe zeker de regels zijn en hoeveel de producten per markt verschillen."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zie je of een strenge regel van één markt zich waarschijnlijk verspreidt via de producten van een bedrijf:

    1. Zoek uit wat het volgen van de strenge regel in de andere markten van het bedrijf zou kosten.
    2. Vergelijk dat met wat een tweede versie kost om te bouwen en bij te houden. Kost de regel overal volgen niet meer, dan houdt het bedrijf waarschijnlijk één versie, en verspreidt de regel zich.
    3. Kijk naar de andere voorwaarden van Bradford: een grote markt, de capaciteit om regels te maken en te handhaven, strenge regels, en doelen die niet weg kunnen. Een voorwaarde waarover nog niemand iets weet telt niet als een voorwaarde die geldt.
    4. Denk aan de derde uitweg: een bedrijf kan de strenge markt ook overslaan, zoals Meta in 2024 deed met een model.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.USERS` bevat de miljoenen gebruikers van de verzonnen vertaalapp in elke markt: de EU, de VS, Brazilië, India en Japan. `C.PER_USER` is wat het volgen van de EU-regels per gebruiker kost, in euro per jaar, en `C.SECOND` wat een tweede versie kost om te bouwen en bij te houden, in miljoen euro per jaar. Voer de cel uit.
    """)
    return


@app.cell
def example_users():
    print(C.USERS)
    print(C.PER_USER, C.SECOND)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Buiten de EU heeft de app 40 + 10 + 25 + 5 = 80 miljoen gebruikers. Bij 0,2 euro per gebruiker kost het volgen van de EU-regels daar 16 miljoen euro per jaar, minder dan de 20 miljoen van een tweede versie. Eén versie die overal de EU-regels volgt is goedkoper, en 80 miljoen mensen buiten de EU krijgen de EU-regels. Bij 0,3 euro per gebruiker zouden dezelfde regels buiten de EU 24 miljoen kosten, en zijn twee versies goedkoper. De twee kosten evenveel bij 20 gedeeld door 80: 0,25 euro per gebruiker. In Oefening 1 reken je de kosten buiten de EU uit, in Oefening 2 vind je de bedrijven die één versie houden, en in Oefening 3 controleer je de voorwaarden van Bradford.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_extra():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. De kosten buiten de EU

        `extra(users, per_user)` geeft wat het volgen van de EU-regels een bedrijf buiten de EU kost, in miljoen euro per jaar. `users` is een dictionary met de miljoenen gebruikers in elke markt, zoals `C.USERS`, en `per_user` is wat het volgen van de EU-regels per gebruiker kost, in euro per jaar, zoals `C.PER_USER`. De loop gaat met `for market in users:` langs de markten, en `users[market]` is het aantal gebruikers in één markt. `if market != "EU":` slaat de EU over, waar het bedrijf de regels toch moet volgen; `!=` betekent "is niet gelijk aan". `total = total + ...` telt de kosten in één markt op bij `total`, dat bij 0 begint. Miljoenen gebruikers maal euro per gebruiker geeft miljoenen euro. Vervang de `...` door de kosten in één markt.

        De check roept `extra({"EU": 4, "US": 3}, 1)` aan, en dat moet `3` geven. Daarna `extra({"EU": 2, "US": 1, "JP": 5}, 1)`, dat `6` moet geven, en `extra({"EU": 7}, 1)`, dat `0` moet geven. Daarna meer gevallen, met de vertaalapp en kosten per gebruiker van meer of minder dan 1 euro erbij.
        """),
        L.task("Tel op wat het volgen van de EU-regels in elke markt buiten de EU kost."),
    ])
    return


@app.cell(hide_code=True)
def exercise_extra():
    box_extra = L.code_box("extra", lines=7)
    box_extra
    return (box_extra,)


@app.cell(hide_code=True)
def check_extra(box_extra):
    result_extra = L.check("extra", box_extra.value)
    result_extra
    return (result_extra,)


@app.cell(hide_code=True)
def hints_extra():
    L.hints(
        "extra",
        [
            "`users[market]` is het aantal gebruikers in één markt, in miljoenen, en `per_user` wat het volgen van de EU-regels per gebruiker kost. `total` telt de kosten van elke markt buiten de EU op. Hoe krijg je wat alle gebruikers van één markt kosten?",
            "Controleer met de hand met `extra({\"EU\": 10, \"US\": 10}, 0.5)`: de EU wordt overgeslagen, en 10 miljoen gebruikers in de VS van 0,5 euro per gebruiker kosten 5 miljoen euro per jaar. De check verwacht dus `5.0`.",
            "`            total = total + ___ * ___[___]`",
        ],
        why="`per_user * users[market]` geeft wat de gebruikers van één markt samen kosten. De check laat eerst gevallen zien waarin een gebruiker 1 euro kost, zodat `users[market]` alleen pas bij de andere gevallen fout gaat, zoals bij de vertaalapp: daar kost een gebruiker 0,2 euro.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_one_version():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Eén versie of twee

        `one_version(extra, second)` geeft de bedrijven waarvoor één versie die overal de EU-regels volgt niet meer kost dan twee versies. `extra` is een dictionary met wat het volgen van de EU-regels elk bedrijf buiten de EU zou kosten, in miljoen euro per jaar, zoals `C.FIRMS`, en `second` is wat een tweede versie kost, zoals `C.SECOND`. De loop gaat met `for firm in extra:` langs de bedrijven, `extra[firm]` geeft de extra kosten van één bedrijf, en `firms.append(firm)` zet het bedrijf achteraan in de lijst `firms`. Een bedrijf houdt één versie als de extra kosten hooguit de kosten van een tweede versie zijn; bij gelijke kosten is één versie minder werk, en houdt het bedrijf één versie. `<=` betekent "hooguit". Vervang de `...` door deze voorwaarde.

        De check roept `one_version({"A": 5, "B": 30}, 20)` aan, en dat moet `["A"]` geven. Daarna `one_version({"A": 25, "B": 10, "C": 3}, 20)`, dat `["B", "C"]` moet geven, en `one_version({"A": 40}, 20)`, dat `[]` moet geven. Daarna meer gevallen, met de bedrijven A tot en met E van de course en extra kosten van precies `second` erbij.
        """),
        L.task("Houd een bedrijf over als één versie het bedrijf niet meer kost dan een tweede versie."),
    ])
    return


@app.cell(hide_code=True)
def exercise_one_version():
    box_one_version = L.code_box("one_version", lines=7)
    box_one_version
    return (box_one_version,)


@app.cell(hide_code=True)
def check_one_version(box_one_version):
    result_one_version = L.check("one_version", box_one_version.value)
    result_one_version
    return (result_one_version,)


@app.cell(hide_code=True)
def hints_one_version():
    L.hints(
        "one_version",
        [
            "`extra[firm]` is wat het volgen van de EU-regels buiten de EU één bedrijf zou kosten, en `second` wat een tweede versie kost. Welke van de twee mag hooguit de andere zijn, zodat één versie niet meer kost?",
            "Controleer met de hand met `one_version({\"X\": 20}, 20)`: één versie kost bedrijf X buiten de EU 20 miljoen euro per jaar, en een tweede versie kost ook 20 miljoen. Bij gelijke kosten houdt het bedrijf één versie. De check verwacht dus `[\"X\"]`.",
            "`        if ___[___] <= ___:`",
        ],
        why="`extra[firm] <= second` houdt een bedrijf over als één versie niet meer kost dan een tweede versie. De check laat eerst gevallen zien waarin de extra kosten nooit precies `second` zijn, zodat `<` pas bij de andere gevallen fout gaat, zoals bij bedrijf D van de course: de extra kosten van bedrijf D zijn precies 20 miljoen euro.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_missing():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. De voorwaarden van Bradford

        `missing(conditions)` geeft de voorwaarden van Bradford waarvan niet bekend is dat de voorwaarden gelden. `conditions` is een dictionary met de naam van elke voorwaarde en de waarde: `True` als de voorwaarde geldt, `False` als de voorwaarde niet geldt, en `None` als niemand het nog weet. De namen zijn `"market"` voor een grote markt, `"capacity"` voor de capaciteit om regels te maken en te handhaven, `"strict"` voor strenge regels, `"inelastic"` voor doelen die niet weg kunnen, en `"indivisible"` voor gedrag dat bedrijven in elke markt gelijk houden. De loop gaat met `for name in conditions:` langs de namen, `conditions[name]` is de waarde van één voorwaarde, en `names.append(name)` zet de naam achteraan in de lijst `names`. Een voorwaarde ontbreekt tenzij de waarde `True` is: ook een `None` telt als ontbrekend, want een voorwaarde die misschien niet geldt kan een regel niet over de wereld dragen. Vervang de `...` door een voorwaarde: de waarde van `name` is niet `True`.

        De check roept `missing({"market": True, "strict": False})` aan, en dat moet `["strict"]` geven. Daarna `missing({"market": True, "capacity": True})`, dat `[]` moet geven, en `missing({"strict": False, "inelastic": False, "market": True})`, dat `["strict", "inelastic"]` moet geven. Daarna meer gevallen, met de drie regels uit de afbeelding en waarden `None` erbij.
        """),
        L.task("Houd elke voorwaarde over met een andere waarde dan True."),
    ])
    return


@app.cell(hide_code=True)
def exercise_missing():
    box_missing = L.code_box("missing", lines=7)
    box_missing
    return (box_missing,)


@app.cell(hide_code=True)
def check_missing(box_missing):
    result_missing = L.check("missing", box_missing.value)
    result_missing
    return (result_missing,)


@app.cell(hide_code=True)
def hints_missing():
    L.hints(
        "missing",
        [
            "`conditions[name]` is `True`, `False` of `None` voor één voorwaarde, en `!=` betekent \"is niet gelijk aan\". Welke waarde betekent dat een voorwaarde geldt, en hoe houd je elke andere waarde over?",
            "Controleer met de hand met `missing({\"market\": None, \"strict\": False})`: niemand weet nog of de voorwaarde van de markt geldt, en de strenge regels gelden niet, zodat van geen van beide bekend is dat de voorwaarde geldt. De check verwacht dus `[\"market\", \"strict\"]`.",
            "`        if ___[___] != ___:`",
        ],
        why="`conditions[name] != True` houdt elke voorwaarde over waarvan niet bekend is dat de voorwaarde geldt, `False` en `None` allebei. De check laat eerst gevallen zien waarin elke waarde `True` of `False` is, zodat `conditions[name] == False` pas bij de andere gevallen fout gaat, zoals bij de verzonnen regel voor AI-modellen: daar weet niemand nog of bedrijven één versie houden.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_leave():
    mo.md(r"""
    ### Oefening 4. De EU overslaan

    Gebruik de afbeeldingen van je `extra`, `one_version` en `missing`.
    """)
    return


@app.cell(hide_code=True)
def choice_leave_cell():
    choice_leave = L.choice(
        "leave",
        question="In juli 2024 zei Meta een multimodaal Llama-model uit te brengen, alleen niet in de EU. Wat betekent deze keuze voor het Brussel-effect?",
        options={
            "spread": "De EU-regels verspreiden zich toch, via de gebruikers van het model elders",
            "right": "De EU-regels verspreiden zich niet via dit model",
            "law": "Meta overtreedt de Europese wet door het model buiten de EU te houden",
            "copy": "Andere landen moeten de EU-regels nu overnemen, omdat een model dat buiten de EU blijft overal elders moet veranderen",
        },
        correct="right",
        why={
            "right": "Goed: in plaats van één versie die overal de EU-regels volgt, koos Meta een derde uitweg en sloeg de EU over, zodat gebruikers elders het model krijgen zoals Meta het model elders aanbiedt. Welke voorwaarde van Bradford zet zo'n keuze op losse schroeven?",
            "spread": "Gebruikers buiten de EU krijgen het model zoals Meta het model elders aanbiedt, geen versie volgens de EU-regels. Wat verspreidt zich dan?",
            "law": "Geen enkele Europese wet verplicht een bedrijf om producten in de EU aan te bieden: een bedrijf mag wegblijven. Wat betekent wegblijven voor de regels?",
            "copy": "Niets dwingt andere landen om de EU-regels over te nemen: het de jure Brussel-effect is een keuze van elk land. Wat doet de keuze van Meta met de regels?",
        },
    )
    choice_leave
    return (choice_leave,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Te vroeg of te laat: het Collingridge-dilemma en sandboxes](/course/open/law-pacing-problem?lang=nl) zag je waarom de timing van een wet over een nieuwe technologie lastig is; hier zag je hoe ver een wet van één plek kan reiken. Met je `extra` kost het volgen van de EU-regels buiten de EU de vertaalapp 16 miljoen euro per jaar, minder dan de 20 miljoen van een tweede versie. Met je `one_version` houden bedrijf A, B en D één versie, zodat 160 van de 320 miljoen gebruikers buiten de EU de EU-regels krijgen. Met je `missing` ontbreekt er niets bij de privacyregels van de EU, en bij een verzonnen regel voor AI-modellen weet niemand nog of bedrijven één versie houden. In *Code is law: vier manieren om gedrag te sturen* zie je andere manieren dan de wet om te sturen wat mensen doen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_leave, result_extra, result_missing, result_one_version):
    L.wrap_up(result_extra, result_one_version, result_missing, choice_leave)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
