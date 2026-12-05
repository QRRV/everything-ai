# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Les gen-image-prompts. Route: course/route/lessen/generatief.yaml. Checks, de prompts en de beelden van de course: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai import imagegen
    from everything_ai.lesson import lesson

    L = lesson("gen-image-prompts", "nl")
    C = L.checks   # de prompts, de opgenomen beelden van de course en de tokenizer van de text encoder


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Instapcheck

    Twee korte vragen over [Goed vragen: rollen, voorbeelden en stappen](/course/open/start-prompt-basics?lang=nl) en [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl).
    """)
    return


@app.cell(hide_code=True)
def quick_check_seed():
    quick_seed = L.choice(
        "quick-seed",
        question="De course legde Qwen3 elke prompt voor, met acht seeds. Wat doet een seed?",
        options={
            "better": "Een seed maakt het antwoord beter",
            "right": "Een seed legt het toeval in de keuzes van het model vast, zodat je een run precies kunt herhalen",
            "model": "Een seed kiest welk van acht modellen antwoordt",
            "length": "Een seed bepaalt hoe lang het antwoord is",
        },
        correct="right",
        why={
            "right": "Een model kiest elk volgend woord met een beetje toeval; de seed legt dat toeval vast. Een beeldgenerator begint met willekeurige getallen, en ook daar bepaalt de seed welke.",
            "better": "Met dezelfde prompt gaven sommige seeds een goed antwoord en andere een fout: geluk, geen kwaliteit. Wat blijft gelijk als je dezelfde seed opnieuw gebruikt? Zie [Goed vragen: rollen, voorbeelden en stappen](/course/open/start-prompt-basics?lang=nl).",
            "model": "Alle acht antwoorden kwamen van hetzelfde model, Qwen3-0.6B. Waardoor verschilden de antwoorden? Zie [Goed vragen: rollen, voorbeelden en stappen](/course/open/start-prompt-basics?lang=nl).",
            "length": "De antwoorden van één manier waren seed na seed verschillend lang. Wat legt de seed vast? Zie [Goed vragen: rollen, voorbeelden en stappen](/course/open/start-prompt-basics?lang=nl).",
        },
    )
    quick_seed
    return (quick_seed,)


@app.cell(hide_code=True)
def quick_check_tokens():
    quick_tokens = L.choice(
        "quick-tokens",
        question="Met de tokenizer uit de les over tokens is *Tokenization is surprisingly important.* 6 tokens, en dezelfde zin in het Nederlands 15. Hoe komt dat?",
        options={
            "right": "De vocabulary is gemaakt uit tekst die bijna helemaal Engels was, en Nederlandse woorden vallen in meer subwords uiteen",
            "length": "Een token is altijd vier tekens, en Nederlandse woorden zijn langer",
            "translate": "De tokenizer voegt tokens toe om het Nederlands naar het Engels te vertalen",
        },
        correct="right",
        why={
            "right": "Een vocabulary bevat de stukjes die veel voorkwamen in de tekst: Engelse woorden heel, Nederlandse in stukjes. De text encoder van deze les heeft ook een vocabulary, gemaakt uit tekst die vooral Engels was.",
            "length": "Tokens hebben geen vaste lengte: een veelgebruikt Engels woord is één token, hoe lang ook. Waar kwam de vocabulary van deze tokenizer vandaan? Zie [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl).",
            "translate": "Een tokenizer knipt een tekst alleen in stukjes uit de vocabulary; vertalen doet een tokenizer niet. Welke stukjes staan in de vocabulary? Zie [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl).",
        },
    )
    quick_tokens
    return (quick_tokens,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Waarom

    Typ een zin, krijg een beeld: beeldgeneratoren maken met een paar woorden beelden voor posters, games, dia's en websites. Wat je typt bepaalt wat je krijgt. Toch leest een beeldgenerator een prompt anders dan een chatmodel. Opdrachten volgt het model niet; het maakt bij je woorden een beeld dat erbij past. Deze les laat zien welke woorden wat doen, met beelden die de course maakte met Stable Diffusion 1.5, een open beeldgenerator, en aan het eind maak je er zelf beelden mee, op je eigen computer.

    **Een voorbeeld uit het dagelijks leven.** Een bordje met *Denk niet aan een rode auto* laat je aan een rode auto denken. Om het bordje te lezen zie je de auto eerst voor je.
    """)
    return


@app.cell(hide_code=True)
def predict_boats():
    guess_boats = L.guess(
        "no-boats",
        question="De course vroeg Stable Diffusion 1.5 om *a harbor at dawn, no boats, oil painting*: een haven bij dageraad, geen boten, olieverf. Wat staat er op het beeld?",
        options={
            "none": "Een haven zonder boten",
            "right": "Een haven met boten",
            "nothing": "Geen haven: het model raakt in de war van *no*",
        },
        reveal="**Boten.** Het model leerde nooit wat *no* in een prompt betekent. Het leerde van beelden met de tekst die erbij stond, en in zo'n tekst noemt een woord bijna altijd iets wat op het beeld staat. Het woord *boats* brengt boten mee, en een *no* vooraan verandert weinig. De beelden hieronder laten de haven op drie manieren zien.",
    )
    guess_boats
    return (guess_boats,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## Het idee

        Een **text-to-image model** maakt een beeld bij een prompt. Stable Diffusion 1.5, uit 2022, leerde van honderden miljoenen beelden op het web, elk met de tekst die erbij stond. Het model heeft drie delen. Een **text encoder** maakt van de prompt 77 vectoren, één per token. Een denoiser begint met willekeurige getallen en haalt er in stappen ruis uit, en leest bij elke stap de vectoren. Een decoder maakt van het resultaat een beeld van 512 bij 512 pixels. De course voegt LCM-LoRA toe, een kleine aanpassing van de gewichten van de denoiser, waardoor een beeld 4 stappen kost in plaats van 25 tot 50. Hoe de stappen werken komt aan bod in de les *Van ruis naar een beeld, stap voor stap*; hier gaat het om wat je typt.

        **Een beschrijving, geen opdracht.** Een prompt voor een chatmodel zegt wat het model moet doen; een prompt voor een beeldgenerator zegt wat er op het beeld staat, zoals een bijschrift. Het **onderwerp** komt eerst: waar het beeld over gaat. Dan **prompt modifiers**, korte woordgroepen die het uiterlijk sturen: de stijl (*watercolor*, *oil painting*), het licht (*at sunset*, *in thick fog*) en het kader (*close-up*, *aerial view*). Tussen de delen staan een komma en een spatie. Elk woord trekt aan het beeld, en een model kent geen regel dat het onderwerp moet blijven.

        **Wat weg moet** staat in de **negative prompt**, een tweede prompt. Bij elke stap rekent het model twee keer uit hoe de ruis eruit moet: één keer voor de prompt en één keer voor de negative prompt. Dan stuurt het model weg van de tweede, zo ver als de *guidance* zegt: 2 in de instellingen van de course. Met een guidance van 1 doet de negative prompt niets.

        **De seed** bepaalt de willekeurige getallen waar het beeld mee begint, zoals de seed in [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl) de munten bepaalde. Dezelfde prompt met een andere seed geeft een ander beeld; dezelfde prompt, negative prompt en seed geven weer hetzelfde beeld, met hetzelfde model en dezelfde instellingen.

        **77 tokens.** De text encoder leest 77 tokens: een starttoken, 75 tokens van de prompt, en een eindtoken. Een kortere prompt wordt aangevuld met eindtokens; in een langere valt elk token na het 75e weg. De tokenizer van CLIP leerde de vocabulary uit tekst die vooral Engels was: *a lighthouse on a rocky coast, watercolor, at sunset* is 11 tokens, en dezelfde prompt in het Nederlands 23. De course schrijft de prompts in het Engels.

        ### Nieuwe woorden en tekens

        | Woord | Wat het betekent | Voorbeeld |
        |---|---|---|
        | **text-to-image model** | een generatief model dat een beeld maakt bij een prompt | Stable Diffusion 1.5 |
        | **prompt modifier** | een korte woordgroep die na het onderwerp komt en het uiterlijk stuurt: stijl, licht of kader | *watercolor*, *at sunset* |
        | **negative prompt** | een tweede prompt met wat er niet op het beeld moet; het model stuurt ervan weg | *boats* |
        """),
        L.watch_out("De pipeline van de course heeft geen veiligheidsfilter, en de oorspronkelijke pipeline van Stable Diffusion had er wel een: het model kan ook ongewenste beelden maken. De course koos de prompts van de opgenomen beelden zelf: voorwerpen, gebouwen en landschappen. De licentie van Stable Diffusion heet CreativeML OpenRAIL-M en noemt gebruik dat niet mag, zoals de wet overtreden, anderen schade doen of lastigvallen, en valse informatie verspreiden om iemand te schaden; dat geldt voor iedereen die het model gebruikt."),
        mo.md(r"""
        De slider bouwt een prompt deel voor deel op: het onderwerp, dan een stijl, licht en kader, elk met seed 0. Onder elk beeld staat de prompt, met het nieuwste deel vet, en het aantal tokens.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_prompt_cell():
    def _frame(i):
        return C.explore_frame(int(i), L.lang)

    explore_prompt = L.explore("prompt", "delen", _frame, start=1, low=1, high=len(C.STOPS), step=1, role="",
                               task="Voeg deel voor deel toe. Welk woord verandert het beeld het meest, en welk woord haalt iets weg?")
    explore_prompt
    return


@app.cell(hide_code=True)
def text_seeds():
    mo.vstack([
        mo.md(r"""
        Elk woord veranderde meer dan het eigen deel: *watercolor* verplaatste de vuurtoren, en *aerial view* haalde de vuurtoren weg. Kijk na elk woord dat je toevoegt naar het beeld. Nu andersom: de prompt van de derde stap blijft gelijk, en de seed verandert.
        """),
        mo.Html(C.seeds_figure(L.lang)),
        mo.md(r"""
        Vier seeds, vier beelden van dezelfde prompt: de vuurtoren is elke keer anders: op een klif, op een lage rots, hoog in het midden, en bij seed 3 is er linksboven nog slechts een halve toren over. Ook de lucht heeft andere kleuren. Een seed is niet beter of slechter; het is een andere trekking. Probeer er een paar, en houd het beeld dat je mooi vindt.

        Terug naar de haven van de gok. Drie beelden, alle drie met seed 0: zoals gevraagd, met *no boats* in de prompt, en met *boats* in de negative prompt.
        """),
        mo.Html(C.harbor_figure(L.lang)),
        mo.md(r"""
        Met *no boats* zijn de boten er nog steeds, met links een groot schip; met *boats* in de negative prompt zijn de boten weg, en de stad ook.

        En een lange prompt: het onderwerp met 27 modifiers die vaak aan prompts worden toegevoegd, zoals *highly detailed* en *masterpiece*, samen 84 tokens. Links staat het onderwerp achteraan, rechts vooraan.
        """),
        mo.Html(C.long_figure(L.lang)),
        mo.md(r"""
        Met het onderwerp achteraan begint de vuurtoren bij token 79, na de 75 tokens die het model leest: er staat geen vuurtoren op het beeld. Met het onderwerp vooraan leest het model de vuurtoren wel, en vallen *warm tones, calm sea, clear horizon* aan het eind weg.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recept

    Zo beschrijf je een beeld voor een beeldgenerator:

    1. Begin met het onderwerp: waar het beeld over gaat.
    2. Voeg een stijl toe, dan licht, dan kader, één tegelijk, en kijk na elk deel naar het beeld.
    3. Zet wat weg moet in de negative prompt, niet als *no …* in de prompt.
    4. Tel de tokens: er worden er hooguit 75 gelezen, en de belangrijkste woorden komen vooraan.
    5. Probeer een paar seeds, en houd het beeld dat je mooi vindt.
    6. Schrijf de prompt, de negative prompt en de seed op, om hetzelfde beeld opnieuw te kunnen maken.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Uitgewerkt voorbeeld

    Stap 4 van het recept voor de prompt van de derde stap. De course heeft de tokenizer van de text encoder van Stable Diffusion in `everything_ai.clip_tokenizer`, en telt tokens zonder het model te downloaden. `tokenizer()` geeft de tokenizer; `pieces` knipt een prompt in tokens, als tekst; `count` geeft het aantal; en `ids` geeft de 77 token IDs die de text encoder leest. De opmerkingen met `#` zeggen wat elke regel laat zien. Voer de cel uit.
    """)
    return


@app.cell
def example_tokens():
    from everything_ai.clip_tokenizer import tokenizer

    tok = tokenizer()
    prompt = "a lighthouse on a rocky coast, watercolor, at sunset"
    # pieces knipt de prompt in tokens; </w> markeert het eind van een woord
    print(tok.pieces(prompt))
    # count geeft hoeveel tokens de prompt heeft, zonder het start- en eindtoken
    print(tok.count(prompt))
    # ids geeft de 77 token IDs die de text encoder leest
    ids = tok.ids(prompt)
    print(len(ids), ids[:3], ids[-2:])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    De cel drukt de 11 tokens af, `['a</w>', 'lighthouse</w>', 'on</w>', 'a</w>', 'rocky</w>', 'coast</w>', ',</w>', 'watercolor</w>', ',</w>', 'at</w>', 'sunset</w>']`: negen woorden van elk één token, en twee komma's, ook elk een token. Dan `11`, en `77 [49406, 320, 13717] [49407, 49407]`: 77 IDs, te beginnen met 49406, het starttoken, dan 320 voor *a* en 13717 voor *lighthouse*, en aan het eind 49407, het eindtoken, op alle 65 plaatsen na de prompt. 11 van de 75: ruimte voor nog 64 tokens.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_build():
    mo.vstack([
        mo.md(r"""
        ## Zelf doen

        ### Oefening 1. Het onderwerp eerst

        `build_prompt(subject, modifiers)` krijgt een onderwerp en een lijst modifiers, en geeft de prompt terug: eerst het onderwerp, dan elke modifier, met een komma en een spatie ertussen. Bij snel typen blijven er wel eens spaties rond een deel staan, of blijft er een leeg deel over. Vervang de eerste `...` door code die elke `modifier` die niet leeg is aan `parts` toevoegt, zonder de spaties eromheen, en de tweede door de delen, samengevoegd met `", "`.

        De check roept `build_prompt("a lighthouse on a rocky coast", ["watercolor", "at sunset"])` aan, de derde stap van de slider. Dan de andere stappen, een haven met spaties rond de delen, en een waterkoker met een lege modifier en een met alleen spaties.
        """),
        L.task("Bouw een prompt uit een onderwerp en modifiers."),
    ])
    return


@app.cell(hide_code=True)
def exercise_build():
    box_build = L.code_box("build", lines=7)
    box_build
    return (box_build,)


@app.cell(hide_code=True)
def check_build(box_build):
    result_build = L.check("build", box_build.value)
    result_build
    return (result_build,)


@app.cell(hide_code=True)
def hints_build():
    L.hints(
        "build",
        [
            "`modifier.strip()` is de modifier zonder de spaties aan begin en eind; bij een modifier met alleen spaties is het `\"\"`, een lege tekst, en een lege tekst telt als `False` in een `if`.",
            "`parts.append(...)` voegt één item achteraan een lijst toe, en `\", \".join(...)` maakt van een lijst teksten één tekst, met `\", \"` ertussen.",
            "`        if modifier.strip():` dan `            parts.append(___)` en `    return \", \".join(___)`",
        ],
        why="`if modifier.strip():` slaat een lege modifier over, en ook een modifier met alleen spaties, en `parts.append(modifier.strip())` voegt de andere zonder spaties toe, na het onderwerp. `return \", \".join(parts)` maakt de prompt: `\"a lighthouse on a rocky coast, watercolor, at sunset\"`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_negative():
    mo.vstack([
        mo.md(r"""
        ### Oefening 2. Uit de prompt

        `split_negative(prompt)` krijgt een prompt waarin iemand *no …* schreef, en geeft twee teksten terug: de prompt zonder de delen met *no*, en de negative prompt met wat weg moet. De loop gaat langs de delen van de prompt, `part` voor `part`, gesplitst bij elke komma, elk zonder spaties eromheen. Vervang de `...`: een deel dat begint met `no ` (met een spatie) gaat naar `leave_out`, zonder de drie tekens `no `, en elk ander deel naar `keep`.

        De check roept `split_negative("a harbor at dawn, no boats, oil painting")` aan, de haven van de gok. Dan een keukentafel met twee delen met *no*, een vuurtoren aan de *north sea*, een bos zonder zulke delen, een casino bij nacht, en de haven, getypt met rare spaties.
        """),
        L.task("Verplaats de delen die met no beginnen naar een negative prompt."),
    ])
    return


@app.cell(hide_code=True)
def exercise_negative():
    box_negative = L.code_box("negative", lines=9)
    box_negative
    return (box_negative,)


@app.cell(hide_code=True)
def check_negative(box_negative):
    result_negative = L.check("negative", box_negative.value)
    result_negative
    return (result_negative,)


@app.cell(hide_code=True)
def hints_negative():
    L.hints(
        "negative",
        [
            "Stap 3 van het recept: een deel dat weg moet begint met *no* en een spatie, zoals *no boats*. Ook *north sea* begint met *no*, zonder de spatie.",
            "`text.startswith(...)` is `True` als een tekst begint met wat tussen de haakjes staat, en `text[n:]` is de tekst vanaf positie n: `\"no boats\"[1:]` is `\"o boats\"`. Een `if` met een `else` stuurt elk deel de ene of de andere kant op.",
            "`        if part.startswith(___):` dan `            leave_out.append(part[___:])` dan `        else:` en `            keep.append(part)`",
        ],
        why="`if part.startswith(\"no \"):` vindt *no boats*, en `leave_out.append(part[3:])` houdt *boats* over; `else: keep.append(part)` laat elk ander deel in de prompt. Voor de haven geeft dat `(\"a harbor at dawn, oil painting\", \"boats\")`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_fit():
    mo.vstack([
        mo.md(r"""
        ### Oefening 3. Binnen 75 tokens

        `fit(parts)` krijgt de delen van een prompt, het onderwerp eerst en de rest op volgorde van belang, en geeft de langste prompt van hele delen terug, een prompt die het model helemaal leest: het onderwerp, en dan deel voor deel, zolang de prompt binnen 75 tokens blijft. Bij het eerste deel dat niet past stopt de functie. `count`, van de tokenizer uit het uitgewerkte voorbeeld, telt de tokens van een tekst. Vervang de twee `...`: `longer` is `prompt` met een komma, een spatie en het volgende deel, `part`, erachter, en de test zegt dat `longer` meer dan 75 tokens heeft.

        De check roept `fit(C.LONG_PARTS)` aan: het onderwerp en de 27 modifiers van de lange prompt. Dan de prompt van de derde stap, het onderwerp alleen, de lange prompt met het onderwerp achteraan, `C.SUBJECT_LAST`, de lange prompt zonder *serene*, en een prompt met een lang deel bijna achteraan, `C.BIG_PART`.
        """),
        L.task("Houd een prompt binnen de 75 tokens die het model leest."),
    ])
    return


@app.cell(hide_code=True)
def exercise_fit():
    box_fit = L.code_box("fit", lines=13)
    box_fit
    return (box_fit,)


@app.cell(hide_code=True)
def check_fit(box_fit):
    result_fit = L.check("fit", box_fit.value)
    result_fit
    return (result_fit,)


@app.cell(hide_code=True)
def hints_fit():
    L.hints(
        "fit",
        [
            "Stap 4 van het recept: maak eerst de langere prompt, met dezelfde komma en spatie tussen de delen als in `build_prompt`, en tel dan de tokens.",
            "`count(longer)` geeft de tokens van de langere prompt. Zijn dat er meer dan 75, dan past het deel niet, en `break` beëindigt de loop.",
            "`        longer = prompt + ___ + part` en `        if count(___) > ___:`",
        ],
        why="`longer = prompt + \", \" + part` probeert het volgende deel, en `if count(longer) > 75: break` stopt bij het eerste deel dat niet past; anders houdt `prompt = longer` het deel. Voor `C.LONG_PARTS` geeft dat het onderwerp en de delen tot en met *serene*: 75 tokens.",
    )
    return


@app.cell(hide_code=True)
def text_seed_choice():
    mo.md(r"""
    ### Oefening 4. Hetzelfde beeld opnieuw
    """)
    return


@app.cell(hide_code=True)
def choice_seed_cell():
    choice_seed = L.choice(
        "seed",
        question="Een vriend maakte een beeld met de beeldgenerator van de course, en je wilt precies hetzelfde beeld op je eigen computer maken. Wat heb je van je vriend nodig?",
        options={
            "prompt": "De prompt",
            "seed": "De prompt en de seed",
            "right": "De prompt, de negative prompt en de seed",
            "never": "Niets helpt: een beeldgenerator maakt nooit twee keer hetzelfde beeld",
        },
        correct="right",
        why={
            "right": "De prompt en de negative prompt bepalen waar het model naartoe en vanaf stuurt, en de seed bepaalt de willekeurige getallen waar het model mee begint. Met hetzelfde model en dezelfde instellingen geeft de pipeline van de course dan hetzelfde beeld, zoals de opgenomen beelden laten zien; op een andere computer kunnen een paar pixels een tint verschillen.",
            "prompt": "Dezelfde prompt met een andere seed geeft een ander beeld, zoals de vier seeds lieten zien. Wat bepaalt het beeld nog meer?",
            "seed": "Bijna: de prompt en de seed bepalen veel. Maar ook een negative prompt verandert het beeld, zoals bij de haven. Wat ontbreekt er nog?",
            "never": "De willekeurige getallen komen uit de seed, en de seed kun je opnieuw gebruiken. Wat bepaalt het beeld, naast deze getallen?",
        },
    )
    choice_seed
    return (choice_seed,)


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Maak zelf een beeld

    Schrijf je eigen prompt, negative prompt en seed, en Stable Diffusion 1.5 maakt het beeld op je eigen computer; niets van wat je typt gaat de deur uit. Het ruwe beeld na elke stap komt van TAESD, een kleine decoder. In de run van de course kostte een beeld {C.seconds("nl")} seconden, op een processor met vier cores; het vraagt ongeveer 6 GB geheugen. Onder het vak zie je hoeveel tokens je prompt heeft. De eigen beelden van de course tonen geen mensen; het model kan mensen wel tekenen, met de fouten waar de les *Bias, kopieën en vervalsingen: wat beeldgeneratoren fout doen* over gaat.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label="Stable Diffusion 1.5 downloaden (2,3 GB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    imagegen.download_or_stop(get_button, {
        "ask": "*Stable Diffusion 1.5 staat nog niet op je computer. De knop downloadt het model één keer van Hugging Face, in vaste versies, 2,3 GB: `stable-diffusion-v1-5/stable-diffusion-v1-5` onder de licentie CreativeML OpenRAIL-M, LCM-LoRA (`latent-consistency/lcm-lora-sdv1-5`) onder openrail++, en TAESD (`madebyollin/taesd`) onder de MIT-licentie.*",
        "busy": "**Bezig met downloaden:** {done} van {total} MB …",
        "no_net": "*De download is niet gelukt: Hugging Face was niet bereikbaar, of de verbinding viel weg. Controleer je verbinding, en klik opnieuw.*",
        "not_pinned": "*De download is niet gelukt: het bestand dat binnenkwam is niet het vastgezette bestand van de course, en de course heeft het weggegooid. Klik opnieuw; gebeurt het weer, meld het dan op GitHub.*",
        "no_room": "*De download is niet gelukt: er is op je schijf geen ruimte voor 2,3 GB. Maak ruimte, en klik opnieuw.*",
        "failed": "*De download is niet gelukt ({why}). Klik opnieuw.*",
    })
    mo.md("*Stable Diffusion 1.5 is gedownload.*")
    return


@app.cell(hide_code=True)
def prompt_box_cell():
    prompt_box = mo.ui.text_area(value=C.SEED_PROMPT, label="Je prompt", rows=3, full_width=True)
    negative_box = mo.ui.text(value="", label="Negative prompt", full_width=True)
    seed_box = mo.ui.number(start=0, stop=1000000, value=0, label="Seed")
    make_button = mo.ui.run_button(label="Maak het beeld")
    mo.vstack([prompt_box, negative_box, seed_box, make_button])
    return make_button, negative_box, prompt_box, seed_box


@app.cell(hide_code=True)
def demo_picture(make_button, negative_box, prompt_box, seed_box):
    _n = C.count(prompt_box.value)
    _said = f"*Je prompt heeft {_n} tokens; het model leest er 75.*" if _n <= C.LIMIT else f"*Je prompt heeft {_n} tokens; het model leest er 75, en de laatste {_n - C.LIMIT} vallen weg.*"
    if not imagegen.downloaded():
        _out = mo.md(_said + "\n\n*Download eerst Stable Diffusion 1.5, met de knop hierboven.*")
    elif not make_button.value:
        _out = mo.md(_said + "\n\n*Druk op de knop om het beeld te maken.*")
    elif not prompt_box.value.strip():
        _out = mo.md("*Schrijf eerst een prompt in het vak.*")
    else:
        _words = {"title": "Je beeld", "loading": "Stable Diffusion 1.5 wordt geladen …",
                  "step": "Stap {step} van {steps}: het ruwe beeld van TAESD", "done": "Klaar in {seconds} seconden.",
                  "load": "Het laden van Stable Diffusion 1.5 stopt met een fout. Sluit andere programma's en druk opnieuw op de knop; gebeurt het weer, meld het dan op GitHub.",
                  "memory": "Het geheugen van je apparaat is vol. Sluit andere programma's, en druk opnieuw op de knop."}
        _out = mo.Html(imagegen.demo(prompt_box.value, negative_box.value, int(seed_box.value),
                                     lambda _html: mo.output.replace(mo.Html(_html)), _words, L.lang))
    _out
    return


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Afronding

    **Samenhang.** In [Goed vragen: rollen, voorbeelden en stappen](/course/open/start-prompt-basics?lang=nl) zei een prompt tegen een chatmodel wat het moest doen; voor een beeldgenerator beschrijft een prompt wat er op het beeld staat, en wat weg moet staat in de negative prompt. In [Iets nieuws uit wat het zag: cijfers samplen](/course/open/gen-new-digits?lang=nl) bepaalde de seed de munten; hier bepaalt de seed de willekeurige getallen waar een beeld mee begint. En de tokens van [Tokens: hoe echte LLM's tekst opknippen](/course/open/lm-tokens-outside?lang=nl) bepalen hoeveel van een prompt het model leest. De volgende les, *Van DALL-E tot FLUX: mijlpalen van beeldgeneratie*, laat zien waar Stable Diffusion staat tussen de beeldgeneratoren. Verderop in dit domein open je het model zelf: *Van ruis naar een beeld, stap voor stap* laat zien hoe een denoiser uit ruis een beeld maakt, *Binnen in Stable Diffusion: text encoder, denoiser en decoder* haalt de drie delen uit elkaar, en *Beelden en woorden in één ruimte: CLIP* laat zien hoe een text encoder leerde woorden bij beelden te passen.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_seed, result_build, result_fit, result_negative):
    L.wrap_up(result_build, result_negative, result_fit, choice_seed)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
