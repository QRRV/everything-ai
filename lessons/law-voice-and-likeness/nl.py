# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-voice-and-likeness. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-voice-and-likeness", "nl")
    C = L.checks   # rule, cover en gaps, de werken, de plaatsen en de zes klonen, en de afbeeldingen


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee vragen, over [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) en [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_author():
    quick_author = L.choice(
        "quick-author",
        question="Wie is volgens het Amerikaanse Copyright Office de auteur van een beeld dat een AI uit één prompt genereerde?",
        options={
            "prompter": "Wie de prompt schreef",
            "company": "Het bedrijf dat de AI maakte",
            "right": "Niemand: alleen een prompt is geen menselijk auteurschap",
            "machine": "De AI zelf, omdat het beeld uit eigen keuzes van de AI kwam, zoals Stephen Thaler betoogde over de Creativity Machine",
        },
        correct="right",
        why={
            "right": "Goed: wat een AI uit alleen een prompt genereert, heeft geen menselijke auteur, en niemand heeft er auteursrecht op. En een stem of een gezicht, dat niemand als werk maakte: wat beschermt dat?",
            "prompter": "Volgens het Office werken prompts meer als suggesties dan als opdrachten, hoe gedetailleerd ook. Wie is dan de auteur? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
            "company": "Het bedrijf bouwde het hulpmiddel, en het auteursrecht vraagt om een mens die het werk maakte. Wie maakte dit beeld? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
            "machine": "In Thaler tegen Perlmutter oordeelde het D.C. Circuit dat de Copyright Act om een menselijke auteur vraagt. Wie dan wel? Zie [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl).",
        },
    )
    quick_author
    return (quick_author,)


@app.cell(hide_code=True)
def quick_check_label():
    quick_label = L.choice(
        "quick-label",
        question="Een bedrijf in de EU publiceert een reclame met een deepfake van een bekende zanger, gemaakt met een AI-systeem. Wat vraagt artikel 50 van de AI-verordening van het bedrijf?",
        options={
            "consent": "Eerst toestemming van de zanger vragen",
            "right": "Bekendmaken dat de inhoud gegenereerd of gemanipuleerd is",
            "nothing": "Niets: alleen de aanbieder van het AI-systeem heeft plichten",
            "office": "De reclame vooraf registreren bij het AI-bureau, samen met de prompts waarmee de reclame gemaakt is",
        },
        correct="right",
        why={
            "right": "Goed: volgens artikel 50, lid 4, maakt wie een AI-systeem voor een deepfake inzet bekend dat de inhoud gegenereerd of gemanipuleerd is. Geeft het label het bedrijf het recht om het gezicht en de stem van de zanger te gebruiken?",
            "consent": "Toestemming is een vraag voor andere regels, de regels van deze les; artikel 50 vraagt iets anders. Wat? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "nothing": "Lid 4 van artikel 50 is een plicht van de gebruiksverantwoordelijke, hier het bedrijf dat het AI-systeem gebruikt. Wat vraagt het lid? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
            "office": "Artikel 50 vraagt niet om een registratie van inhoud. Wat vraagt het artikel van wie een deepfake publiceert? Zie [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl).",
        },
    )
    quick_label
    return (quick_label,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    In [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) zag je dat het auteursrecht beschermt wat een mens maakt. Een AI kan nu ook een kopie van een mens maken: een stem met woorden die de eigenaar nooit zei, of een gezicht in een video van iets wat nooit gebeurde. In [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) kreeg zo'n deepfake een label. Een vraag voor andere regels is of de persoon in de deepfake de kloon kan tegenhouden. In deze les deel je wat een kloon gebruikt in twee soorten: werken, beschermd door het auteursrecht, en een gezicht of een stem, beschermd door persoonlijkheidsrechten, per plaats verschillend. Daarna zoek je de klonen die tussen de regels vallen.

    **Een voorbeeld uit het dagelijks leven.** Een fotograaf is eigenaar van een foto van jou, en mag de foto in veel landen toch niet zonder te vragen in een reclame gebruiken: de foto is het werk van de fotograaf, en het gezicht op de foto is van jou.
    """)
    return


@app.cell(hide_code=True)
def predict_lovo():
    guess_lovo = L.guess(
        "lovo",
        question="In 2024 klaagden twee stemacteurs, Paul Lehrman en Linnea Sage, het bedrijf Lovo aan, dat AI-stemmen verkoopt: volgens de acteurs waren twee stemmen van Lovo klonen van de stemmen van Lehrman en Sage. In juli 2025 besliste een federale rechtbank in New York welke claims door mochten. Welke? Antwoord voordat je verder leest.",
        options={
            "copyright": "De claims dat het auteursrecht de stemmen beschermt",
            "trademark": "De claims volgens het merkenrecht, omdat kopers zouden denken dat de acteurs de stemmen van Lovo hadden goedgekeurd",
            "right": "De claims volgens de wet van New York over het gebruik van iemands stem",
            "none": "Geen enkele: een stem die een AI maakt is een nieuwe stem",
        },
        reveal="**De claims volgens de wet van New York.** Op 10 juli 2025 wees rechter J. Paul Oetken van de federale rechtbank voor het zuidelijke district van New York de federale claims op grond van merkenrecht en auteursrecht grotendeels af: het auteursrecht beschermt opnames, niet een stem als zodanig. De claims op grond van de artikelen 50 en 51 van de New York Civil Rights Law mochten door: deze wet beschermt de stem van een persoon. Ook de claims op grond van het consumentenrecht van New York mochten door. De beslissing ging over welke claims door mogen, niet over wie wint.",
    )
    guess_lovo
    return (guess_lovo,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        **Werken en personen.** Het auteursrecht beschermt werken, zoals een opname, een foto of een film, en het recht is van wie het werk maakte: de maker van de opname, of de fotograaf. Vaak is dat niet de persoon die je hoort of ziet. Een stem of een gezicht is geen werk, want niemand maakte een stem zoals een schrijver een tekst maakt. In Midler tegen Ford zei een Amerikaans hof van beroep het in 1988 duidelijk: een stem valt niet onder het auteursrecht. Ford had een licentie op het lied *Do You Want To Dance*. Toen de artiest Bette Midler weigerde om in een reclame te zingen, nam het reclamebureau Young & Rubicam een vroegere achtergrondzanger van Midler in dienst, om zo veel mogelijk als de plaat van Midler te klinken. Het hof oordeelde dat het bewust nadoen van een bekende stem om een product te verkopen onrechtmatig kan zijn volgens het recht van Californië, omdat een stem net zo eigen en persoonlijk is als een gezicht. Voor AI geldt dezelfde splitsing: een kloon die een opname kopieert, kan inbreuk maken op het auteursrecht op de opname, en een kloon die alleen klinkt of eruitziet als een persoon, kan in strijd zijn met de regels ter bescherming van de persoon. De afbeelding toont de regels, stand op 2 december 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Persoonlijkheidsrechten.** Persoonlijkheidsrechten zijn regels voor de eigen naam, het eigen gezicht en de eigen stem van een persoon; in de VS heet zo'n recht het publiciteitsrecht. De regels verschillen per plaats. In Nederland beschermt het portretrecht van de artikelen 19 tot en met 21 van de Auteurswet een portret: een afbeelding waarop iemand te herkennen is. Een portret zonder opdracht mag niet openbaar gemaakt worden als de geportretteerde een redelijk belang heeft om de openbaarmaking tegen te houden, en bij een deepfake van een gezicht is zo'n belang snel aangenomen. Het portretrecht dekt een gezicht, geen stem, zoals de memorie van toelichting bij een Nederlands wetsvoorstel opmerkt. In New York beschermen de artikelen 50 en 51 van de Civil Rights Law de naam, het portret, de afbeelding en de stem van een levend persoon tegen gebruik in reclame of handel zonder schriftelijke toestemming, en in Lehrman tegen Lovo oordeelde de rechter dat claims over het onrechtmatig gebruik van een stem, zoals in deze zaak, op de artikelen 50 en 51 gebaseerd kunnen worden. Tennessee voegde de stem aan de wet toe met de ELVIS Act, de Ensuring Likeness Voice and Image Security Act, ondertekend op 21 maart 2024 en van kracht sinds 1 juli 2024. De wet maakt zelfs aansprakelijk wie bewust een hulpmiddel beschikbaar stelt dat vooral bedoeld is om de foto, de stem of het uiterlijk van een herkenbaar persoon na te maken, zonder toestemming.
        """),
        mo.md(r"""
        **Nieuwe regels voor klonen.** Nu een AI een stem of een gezicht kan klonen, maken wetgevers eigen regels. In Denemarken diende de minister van Cultuur, Zenia Stampe, op 8 oktober 2026 wetsvoorstel L 49 in bij het Folketing, na een politiek akkoord van 26 juni 2025. Een nieuw artikel in de Deense auteurswet zou verbieden om realistische, digitaal gemaakte nabootsingen van het uiterlijk, de stem of de bewegingen van een persoon zonder toestemming openbaar te maken, met uitzonderingen voor karikatuur, satire, parodie en kritiek; wie de nabootsing openbaar maakt, moet de toestemming bewijzen. Het plan is dat de wet vanaf 1 januari 2027 geldt, als het Folketing het voorstel aanneemt. In Nederland schreef Tweede Kamerlid Dral (VVD) een wetsvoorstel voor een naburig recht tegen deepfakes van personen, voor het gezicht en de stem, tot 70 jaar na de dood. Een internetconsultatie liep van 30 oktober tot 31 december 2025, en op 17 maart 2026 schreef het kabinet dat het voorstel nog niet bij de Tweede Kamer was ingediend. In de VS zou de NO FAKES Act van 2026 een federaal recht geven op een digitale replica van de stem en het uiterlijk van een persoon, met een procedure om replica's te laten verwijderen; de Justitiecommissie van de Senaat keurde de wet in juni 2026 goed, en in augustus 2026 had de Senaat de wet nog niet aangenomen.
        """),
        mo.md(r"""
        **Een label is geen toestemming.** In [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) zag je dat artikel 50 van de AI-verordening vanaf 2 augustus 2026 vraagt dat wie een deepfake publiceert, bekendmaakt dat de inhoud gegenereerd of gemanipuleerd is. De plicht vertelt kijkers wat er te zien is. Het label geeft niemand het recht om het gezicht of de stem van een persoon te gebruiken: een kloon met een label kan nog steeds in strijd zijn met de regels ter bescherming van de persoon, en een kloon met toestemming van de persoon kan nog steeds een label nodig hebben.
        """),
        mo.md(r"""
        **Klonen in Python.** `C.WORKS` noemt de soorten werken van de course: `"recording"` (een opname), `"photo"` (een foto) en `"film"`. `C.PERSONAL` is een dictionary van een plaats naar de lijst met wat persoonlijkheidsrechten daar beschermen, zoals de course het vereenvoudigt: `"NL"`, Nederland, heeft `["face"]` (een gezicht), en `"NY"`, New York, en `"TN"`, Tennessee, hebben elk `["face", "voice"]` (een gezicht en een stem). `C.CLONES` bevat zes klonen, bedacht door de course; de app is gebaseerd op Lehrman tegen Lovo. Elke kloon is een dictionary met `"name"`, `"place"`, de plaats waar de kloon verschijnt, en `"uses"`, de lijst met wat de kloon van een werk of een persoon gebruikt, zoals `"film"`, `"face"` of `"voice"`. Een ding krijgt de regel `"copyright"` als het ding een werk is, `"personality"` als de plaats het ding beschermt, en anders `"none"`, zoals een stijl; een kloon met een ding met `"none"` heeft een gat.
        """),
        mo.md(r"""
        ### Nieuwe woorden en tekens

        | Woord | Uitspraak | Betekenis | In code |
        |---|---|---|---|
        | **persoonlijkheidsrechten** | per-SOON-luk-heids-rech-tuh | rechten op de eigen naam, het eigen gezicht en de eigen stem van een persoon, zoals het Nederlandse portretrecht en het Amerikaanse publiciteitsrecht; de rechten verschillen per plaats | `"personality"` |
        | **voice clone** | VOYS klohn | een door een AI gemaakte kopie van iemands stem, uit opnames, waarmee de AI nieuwe zinnen met de stem van de persoon uitspreekt | `"voice"` |
        """),
        L.watch_out("Deze les is geen juridisch advies. De les volgt de bronnen met de stand van 2 december 2026: het Deense wetsvoorstel, het Nederlandse concept en de NO FAKES Act kunnen nog veranderen of sneuvelen, en in de zaak tegen Lovo is er nog geen einduitspraak."),
        L.watch_out("De regels van de course zijn eenvoudiger dan het recht. Een echte zaak weegt of de persoon te herkennen is, waarvoor de kloon gebruikt wordt, toestemming, en uitzonderingen zoals satire. Andere regels kunnen nog helpen waar geen van de drie regels past, zoals de AVG: een stem die iemand herkenbaar maakt, is een persoonsgegeven."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo zoek je uit welke regels iemand beschermen tegen een kloon, zoals de course het vereenvoudigt:

    1. Zet op een rij wat de kloon gebruikt: werken, zoals een opname, een foto of een film, en delen van een persoon, zoals een gezicht of een stem.
    2. Een werk leidt naar het auteursrecht, en dat recht is van wie het werk maakte, niet altijd van wie erin te zien of te horen is.
    3. Een gezicht of een stem leidt naar de persoonlijkheidsrechten van de plaats waar de kloon verschijnt: beschermt de plaats het gezicht of de stem?
    4. Een gat is wat onder geen van beide regels valt; zoek dan naar nieuwe wetten, zoals in Denemarken en Tennessee, en naar andere regels, zoals het privacyrecht.
    5. Met toestemming van de persoon staan deze regels niet in de weg; een label volgens artikel 50 van de AI-verordening vertelt kijkers wat er te zien is, en is geen toestemming.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    `C.CLONES[4]` is de clip: een deepfake in Nederland, gemaakt van een tv-film, met het gezicht en de stem van een persoon. De cel laat de werken van de course zien, wat persoonlijkheidsrechten beschermen in NL en in TN, de clip zelf, en welke dingen van de clip werken zijn. Voer de cel uit.
    """)
    return


@app.cell
def example_clip():
    print(C.WORKS)
    print(C.PERSONAL["NL"], C.PERSONAL["TN"])
    print(C.CLONES[4])
    print([thing for thing in C.CLONES[4]["uses"] if thing in C.WORKS])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.WORKS` bevat `'recording'`, `'photo'` en `'film'`. `C.PERSONAL["NL"]` is `['face']`, en `C.PERSONAL["TN"]` is `['face', 'voice']`: Tennessee beschermt een stem, en het Nederlandse portretrecht niet. De clip `{'name': 'clip', 'place': 'NL', 'uses': ['film', 'face', 'voice']}` gebruikt drie dingen, en alleen `'film'` is een werk: het auteursrecht op de film is van wie de film maakte, het gezicht valt onder het Nederlandse portretrecht, en de stem onder geen van beide. In Oefening 1 geeft `rule` de regel voor één ding op één plaats; in Oefening 2 geeft `cover` de regel voor elk ding dat een kloon gebruikt; in Oefening 3 geeft `gaps` de klonen met een ding zonder regel.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rule():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Welke regel dekt dit ding?

        `rule(place, thing)` geeft de regel die het ding `thing` dekt op de plaats `place`, zoals de course het vereenvoudigt: `"copyright"` voor een werk, `"personality"` voor iets wat de persoonlijkheidsrechten van de plaats beschermen, en anders `"none"`. In het vak geldt: `WORKS` is gegeven, de lijst met werken van de course, en `PERSONAL` is gegeven, de dictionary met wat elke plaats beschermt; beide zijn gelijk aan `C.WORKS` en `C.PERSONAL`. De functie geeft `"copyright"` terug als `thing` in `WORKS` staat. Vervang de `...` door een voorwaarde die `True` is als de lijst van `place` in `PERSONAL` het ding `thing` bevat.

        De check roept `rule("NL", "film")` aan, en dat moet `"copyright"` geven. Daarna `rule("NL", "face")`, en dat moet `"personality"` geven. Daarna `rule("NL", "voice")`, en dat moet `"none"` geven. Daarna meer gevallen, onder andere met een stem in TN, een gezicht in NY en een stijl.
        """),
        L.task("Laat `rule` alleen `\"personality\"` geven als de persoonlijkheidsrechten van `place` het ding `thing` beschermen."),
    ])
    return


@app.cell(hide_code=True)
def exercise_rule():
    box_rule = L.code_box("rule", lines=7)
    box_rule
    return (box_rule,)


@app.cell(hide_code=True)
def check_rule(box_rule):
    result_rule = L.check("rule", box_rule.value)
    result_rule
    return (result_rule,)


@app.cell(hide_code=True)
def hints_rule():
    L.hints(
        "rule",
        [
            "`PERSONAL` is een dictionary van een plaats naar een lijst. Hoe zoek je daarin de lijst van `place` op, en met welk woord vraag je of `thing` in de lijst staat?",
            "Controleer met de hand met `rule(\"NL\", \"face\")`: een gezicht is geen werk, en `PERSONAL[\"NL\"]` bevat `[\"face\"]`. De check verwacht dus `\"personality\"`.",
            "`    if thing ___ PERSONAL[___]:`",
        ],
        why="`thing in PERSONAL[place]` zoekt de lijst van de plaats op en vraagt of het ding erin staat. De check laat eerst gevallen zien waarin elke plaats NL is, zodat een functie met overal de Nederlandse lijst pas bij de andere gevallen fout gaat, zoals bij `rule(\"TN\", \"voice\")`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cover():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Welke regels dekken een kloon?

        `cover(clone)` geeft voor elk ding dat de kloon `clone` gebruikt de regel die het ding dekt op de plaats van de kloon, in de volgorde van `clone["uses"]`. `rule` is gegeven: het is de oplossing van de course voor Oefening 1. De functie begint met een lege lijst `found` en loopt elk `thing` van `clone["uses"]` door; voor elk ding voegt de functie met `found.append` een regel toe aan `found`. Vervang de `...` door wat `rule` geeft voor `thing` op de plaats van `clone`.

        De check roept `cover(C.CLONES[4])` aan, en dat moet `["copyright", "personality", "none"]` geven. Daarna `cover(C.CLONES[2])`, en dat moet `["personality"]` geven. Daarna meer gevallen, onder andere met de klonen in NY en TN, het lied in NL en een kloon die niets gebruikt.
        """),
        L.task("Laat `cover` voor elk ding van `clone[\"uses\"]` geven wat `rule` geeft op de plaats van de kloon."),
    ])
    return


@app.cell(hide_code=True)
def exercise_cover():
    box_cover = L.code_box("cover", lines=6)
    box_cover
    return (box_cover,)


@app.cell(hide_code=True)
def check_cover(box_cover):
    result_cover = L.check("cover", box_cover.value)
    result_cover
    return (result_cover,)


@app.cell(hide_code=True)
def hints_cover():
    L.hints(
        "cover",
        [
            "`rule` krijgt eerst een plaats en dan een ding. De plaats van de kloon staat in `clone` onder de key `\"place\"`, en de `for` geeft je elk `thing`: hoe roep je `rule` aan met beide, zodat `found` het antwoord krijgt?",
            "Controleer met de hand met `C.CLONES[2]`, de poster in NL: de poster gebruikt alleen `\"face\"`, en `rule(\"NL\", \"face\")` geeft `\"personality\"`. De check verwacht dus `[\"personality\"]`.",
            "`        found.append(___(clone[___], thing))`",
        ],
        why="`rule(clone[\"place\"], thing)` vraagt de regel van elk ding op de plaats van de kloon. De check laat eerst gevallen zien waarin beide klonen in NL staan, zodat `rule(\"NL\", thing)` pas bij de andere gevallen fout gaat, zoals bij `cover(C.CLONES[0])`, de app in NY.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gaps():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Welke klonen vallen tussen de regels?

        `gaps(clones)` geeft de namen van de klonen van de lijst `clones` met minstens één ding dat geen enkele regel dekt, in de volgorde van `clones`. `cover` is gegeven, de oplossing van de course voor Oefening 2, en `rule` is gegeven. Vervang de `...` door een list comprehension die de naam overhoudt van elke kloon waarvoor `cover` minstens één keer `"none"` geeft.

        De check roept `gaps(C.CLONES)` aan, en dat moet `["podcast", "clip"]` geven. Daarna `gaps(C.CLONES[:3])`, en dat moet `[]` geven. Daarna meer gevallen, onder andere met het lied in NL, een reclame in TN met alleen een gekopieerde stijl, en een lege lijst.
        """),
        L.task("Laat `gaps` de namen geven van de klonen waarvoor `cover` minstens één keer `\"none\"` geeft, op volgorde."),
    ])
    return


@app.cell(hide_code=True)
def exercise_gaps():
    box_gaps = L.code_box("gaps", lines=3)
    box_gaps
    return (box_gaps,)


@app.cell(hide_code=True)
def check_gaps(box_gaps):
    result_gaps = L.check("gaps", box_gaps.value)
    result_gaps
    return (result_gaps,)


@app.cell(hide_code=True)
def hints_gaps():
    L.hints(
        "gaps",
        [
            "Een comprehension kan elke `clone` van `clones` doorlopen en met een `if` iets overhouden. `cover(clone)` geeft een lijst met regels: hoe vraag je of `\"none\"` erin staat, en onder welke key van `clone` staat de naam?",
            "Controleer met de hand met `C.CLONES[:3]`: de app, het lied en de poster krijgen elk een regel voor alles wat erin zit. De check verwacht dus `[]`.",
            "`    return [clone[___] for clone in ___ if ___ in cover(clone)]`",
        ],
        why="`[clone[\"name\"] for clone in clones if \"none\" in cover(clone)]` houdt op volgorde de naam over van elke kloon die iets zonder regel gebruikt. De check laat eerst gevallen zien waarin elk gat een stem in NL is, zodat een lijst met de klonen in NL met een stem pas bij de andere gevallen fout gaat, zoals bij `gaps([{\"name\": \"ad\", \"place\": \"TN\", \"uses\": [\"style\"]}])`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Oefening 4. Een lied met een gekloonde stem

    Een bedrijf in Tennessee brengt een lied uit met een voice clone.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="Een bedrijf in Tennessee brengt een nieuw lied uit waarin een AI-kloon van de stem van een bekende zanger zingt, zonder de zanger iets te vragen. Het lied heeft het label \"gemaakt met AI\", en er zit geen bestaande opname van de zanger in. Welke regel uit deze les beschermt de zanger?",
        options={
            "right": "De ELVIS Act: Tennessee beschermt een stem, en een label is geen toestemming",
            "copyright": "Auteursrecht op de stem, en dat recht is van de zanger",
            "none": "Geen enkele: het lied zegt dat het met AI gemaakt is",
            "recordings": "Auteursrecht op de oude opnames van de zanger, omdat elke kloon een kopie is van de opnames waarvan de AI leerde",
        },
        correct="right",
        why={
            "right": "Goed: sinds de ELVIS Act beschermt het recht van Tennessee een stem, en een label vertelt luisteraars wat er te horen is zonder de toestemming van de zanger te geven. Valt hetzelfde lied in Nederland ook onder een regel?",
            "copyright": "Een stem is geen werk, zoals het hof in Midler tegen Ford zei. Welke regel beschermt de stem van een persoon in Tennessee?",
            "none": "Een label vertelt mensen wat er te horen is, en vervangt geen toestemming. Wat beschermt Tennessee?",
            "recordings": "Er zit geen bestaande opname in het lied, en of trainen op opnames het auteursrecht schendt, is een vraag op zich. Wat neemt het lied van de zanger?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Van wie is wat een AI maakt?](/course/open/law-ai-output-copyright?lang=nl) vroeg het auteursrecht om een menselijke auteur; hier bleek een stem of een gezicht helemaal geen werk te zijn, en beschermen andere regels de stem en het gezicht. In [Mensen informeren: transparantieverplichtingen voor chatbots en deepfakes](/course/open/law-ai-act-transparency?lang=nl) kreeg een deepfake een label; hier bleek een label geen toestemming te zijn. Met je `rule` krijgt een werk overal auteursrecht, en een stem persoonlijkheidsrechten in NY en TN, maar niet in NL. Met je `cover` krijgt de clip in NL `"copyright"` voor de film, `"personality"` voor het gezicht en `"none"` voor de stem. Met je `gaps` vallen de podcast en de clip tussen de regels: het gat dat het Deense wetsvoorstel en het Nederlandse concept willen dichten, en dat Tennessee voor de stem dichtte met de ELVIS Act in 2024. In *Licenties voor modellen en data: open weights, RAIL en open source AI* zie je wat een licentie je laat doen met een model en de data.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_cover, result_gaps, result_rule):
    L.wrap_up(result_rule, result_cover, result_gaps, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
