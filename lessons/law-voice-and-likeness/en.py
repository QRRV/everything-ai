# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-voice-and-likeness. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-voice-and-likeness", "en")
    C = L.checks   # rule, cover and gaps, the works, the places and the six clones, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en) and [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_author():
    quick_author = L.choice(
        "quick-author",
        question="In the view of the US Copyright Office, who is the author of an image that an AI generated from a single prompt?",
        options={
            "prompter": "The person who wrote the prompt",
            "company": "The company that made the AI",
            "right": "Nobody: a prompt alone is not human authorship",
            "machine": "The AI itself, since the image came from its own choices, as Stephen Thaler argued for the Creativity Machine",
        },
        correct="right",
        why={
            "right": "Right: what an AI generates from a prompt alone has no human author, so nobody owns a copyright in it. And a voice or a face, which nobody made as a work: what protects it?",
            "prompter": "In the view of the Office, prompts work more like suggestions than orders, however detailed they are. Who is the author, then? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
            "company": "The company built the tool, and copyright asks for a person who made the work. Who made this image? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
            "machine": "In Thaler v. Perlmutter, the D.C. Circuit held that the Copyright Act asks for a human author. Who, then? See [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en).",
        },
    )
    quick_author
    return (quick_author,)


@app.cell(hide_code=True)
def quick_check_label():
    quick_label = L.choice(
        "quick-label",
        question="A company in the EU publishes an ad with a deepfake of a well-known singer, made with an AI system. What does Article 50 of the AI Act ask of the company?",
        options={
            "consent": "To get the singer's consent first",
            "right": "To disclose that the content was generated or manipulated",
            "nothing": "Nothing: only the provider of the AI system has duties",
            "office": "To register the ad with the AI Office before it is shown, together with the prompts that were used to make it",
        },
        correct="right",
        why={
            "right": "Right: under Article 50(4), whoever deploys an AI system to make a deepfake discloses that the content was generated or manipulated. Does that label give the company the right to use the singer's face and voice?",
            "consent": "Consent is a question for other rules, the rules of this lesson; Article 50 asks for something else. What? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "nothing": "Paragraph 4 of Article 50 is a duty of the deployer, here the company that uses the AI system. What does it ask? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
            "office": "Article 50 asks for no registration of content. What does it ask of whoever publishes a deepfake? See [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en).",
        },
    )
    quick_label
    return (quick_label,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en), you saw that copyright protects what a person makes. An AI can now make a copy of a person as well: a voice that says words its owner never said, or a face in a video of something that never happened. In [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en), such a deepfake got a label. Whether the person in it can stop it is a question for other rules. In this lesson, you sort what a clone uses into works, which copyright protects, and a face or a voice, which personality rights protect, place by place, and you find the clones that fall between the rules.

    **An everyday example.** Whoever takes a photo of you owns the photo, and yet in many countries may not use it in an ad without asking you: the photo is the photographer's work, and the face in it is yours.
    """)
    return


@app.cell(hide_code=True)
def predict_lovo():
    guess_lovo = L.guess(
        "lovo",
        question="In 2024, two voice actors, Paul Lehrman and Linnea Sage, sued Lovo, a company that sells AI voices: two of its voices, the actors said, were clones of their own voices. In July 2025, a federal court in New York ruled on which of their claims could go on. Which ones? Answer before you read on.",
        options={
            "copyright": "The claims that copyright protects their voices",
            "trademark": "The claims under trademark law, since buyers would think that the actors had approved the voices that Lovo sold",
            "right": "The claims under New York's law on using a person's voice",
            "none": "None: a voice that an AI makes is a new voice",
        },
        reveal="**The claims under New York's law.** On 10 July 2025, Judge J. Paul Oetken of the federal court for the Southern District of New York dismissed the federal trademark and copyright claims, for the most part: copyright protects recordings, not a voice as such. The claims under sections 50 and 51 of the New York Civil Rights Law, which protect a person's voice, could go on, as could the claims under New York's consumer protection law. The ruling decided which claims may go on, not who wins them.",
    )
    guess_lovo
    return (guess_lovo,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Works and persons.** Copyright protects works, such as a recording, a photo or a film, and it belongs to whoever made the work: the maker of the recording, or the photographer. That is often not the person who can be heard or seen in it. A voice or a face is not a work, since nobody made it the way a writer makes a text. In Midler v. Ford, in 1988, a US court of appeals put it plainly: "A voice is not copyrightable." Ford had a license for the song *Do You Want To Dance*. When the singer Bette Midler declined to sing in an ad, the agency Young & Rubicam hired a former backup singer of Midler's to sound as much as possible like Midler's record. The court held that deliberately imitating a well-known voice to sell a product can be unlawful under the law of California, since "A voice is as distinctive and personal as a face." For AI, the same split holds: a clone that copies a recording can infringe the copyright in the recording, and a clone that only sounds or looks like a person can break the rules that protect the person. The picture shows those rules, as of 2 December 2026.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Personality rights.** Rules that protect a person's own name, face and voice are called personality rights; in the US, the right of publicity. They differ from place to place. In the Netherlands, the portrait right of articles 19 to 21 of the Auteurswet protects a portrait: an image in which a person can be recognized. A portrait that nobody commissioned may not be published when the person has a reasonable interest against it, and for a deepfake of a face, such an interest is easy to assume. The portrait right covers a face, not a voice, as the explanatory memorandum of a Dutch bill points out. In New York, sections 50 and 51 of the Civil Rights Law protect the name, portrait, picture and voice of a living person against use for advertising or trade without written consent, and in Lehrman v. Lovo the court held that "claims for misappropriation of a voice, like the ones here, may be properly asserted under Sections 50 and 51". Tennessee added the voice to its law with the ELVIS Act, the Ensuring Likeness Voice and Image Security Act, signed on 21 March 2024 and in force since 1 July 2024. It even holds liable whoever knowingly makes available a tool "the primary purpose or function of which is to produce a particular, identifiable individual's photograph, voice or likeness" without permission.
        """),
        mo.md(r"""
        **New rules for clones.** Now that an AI can clone a voice or a face, lawmakers are adding rules of their own. In Denmark, the culture minister, Zenia Stampe, put bill L 49 before the Folketing on 8 October 2026, after a political agreement of 26 June 2025. A new section of the Danish copyright act would forbid making realistic, digitally generated imitations of a person's appearance, voice or movements available to the public without consent, with exceptions for caricature, satire, parody and criticism; whoever makes the imitation available has to prove the consent. It is planned to apply from 1 January 2027, if the Folketing passes it. In the Netherlands, a member of the Tweede Kamer, Dral (VVD), drafted a bill for a neighboring right against deepfakes of persons, for the face and the voice, lasting 70 years after death. A public consultation ran from 30 October to 31 December 2025, and on 17 March 2026 the government wrote that the bill had not been submitted to the Tweede Kamer. In the US, the NO FAKES Act of 2026 would create a federal right in a digital replica of a person's voice and visual likeness, with a procedure for taking replicas down; the Senate Judiciary Committee approved it in June 2026, and as of August 2026 it had not passed the Senate.
        """),
        mo.md(r"""
        **A label is not consent.** In [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en), you saw that Article 50 of the AI Act asks whoever publishes a deepfake to disclose that it was generated or manipulated, from 2 August 2026. That duty tells viewers what they see. It gives nobody the right to use a person's face or voice: a clone with a label can still break the rules that protect the person, and a clone made with the person's consent can still need a label.
        """),
        mo.md(r"""
        **Clones in Python.** `C.WORKS` lists the kinds of works of the course: `"recording"`, `"photo"` and `"film"`. `C.PERSONAL` is a dictionary from a place to the list of what personality rights protect there, as the course simplifies them: `"NL"`, the Netherlands, has `["face"]`, and `"NY"`, New York, and `"TN"`, Tennessee, each have `["face", "voice"]`. `C.CLONES` holds six clones made up by the course; the app is modeled on Lehrman v. Lovo. Each clone is a dictionary with `"name"`, `"place"`, where the clone is published, and `"uses"`, the list of what it takes from a work or a person, such as `"film"`, `"face"` or `"voice"`. A thing gets the rule `"copyright"` when it is a work, `"personality"` when the place protects it, and `"none"` otherwise, as with a style; a clone with a thing that gets `"none"` has a gap.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **personality rights** | pur-suh-NAL-ih-tee RITES | rights that protect a person's own name, face and voice, such as the Dutch portrait right and the right of publicity in the US; they differ from place to place | `"personality"` |
        | **voice clone** | VOYS klohn | a copy of a person's voice that an AI makes from recordings, and that can say words the person never said | `"voice"` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026: the Danish bill, the Dutch draft and the NO FAKES Act can still change or fail, and the case of Lovo has no final judgment."),
        L.watch_out("The course's rules are simpler than the law. A real case weighs whether the person can be recognized, what the clone is used for, consent, and exceptions such as satire. Where none of the three rules fits, other rules can still help, such as the GDPR, since a voice that identifies a person is personal data."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To work out which rules protect a person against a clone, as the course simplifies it:

    1. List what the clone uses: works, such as a recording, a photo or a film, and parts of a person, such as a face or a voice.
    2. A work leads to copyright, which belongs to whoever made the work, not always to the person in it.
    3. A face or a voice leads to the personality rights of the place where the clone is published: does that place protect it?
    4. What fits neither rule is a gap; look for new laws, such as those of Denmark and Tennessee, and for other rules, such as privacy law.
    5. With the person's consent, these rules do not stand in the way; a label under Article 50 of the AI Act tells viewers what they see, and is not consent.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.CLONES[4]` is the clip: a deepfake in the Netherlands, made from a TV film, with a person's face and voice. The cell shows the works of the course, what personality rights protect in NL and in TN, the clip itself, and the things of the clip that are works. Run the cell.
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
    `C.WORKS` holds `'recording'`, `'photo'` and `'film'`. `C.PERSONAL["NL"]` is `['face']`, and `C.PERSONAL["TN"]` is `['face', 'voice']`: Tennessee protects a voice, and the Dutch portrait right does not. The clip, `{'name': 'clip', 'place': 'NL', 'uses': ['film', 'face', 'voice']}`, uses three things, and only `'film'` is a work: the copyright in the film belongs to whoever made it, the face falls under the Dutch portrait right, and the voice under neither. In Exercise 1, `rule` gives the rule for one thing in one place; in Exercise 2, `cover` gives the rule for each thing that a clone uses; in Exercise 3, `gaps` gives the clones with a thing that no rule covers.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_rule():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Which rule covers this thing?

        `rule(place, thing)` gives the rule that covers the thing `thing` in the place `place`, as the course simplifies it: `"copyright"` for a work, `"personality"` for something that the personality rights of the place protect, and `"none"` otherwise. In the box, `WORKS` is given, the course's list of works, and `PERSONAL` is given, its dictionary of what each place protects: they are the same as `C.WORKS` and `C.PERSONAL`. The function returns `"copyright"` when `thing` is in `WORKS`. Replace the `...` with a condition that is `True` when the list of `place` in `PERSONAL` holds `thing`.

        The check calls `rule("NL", "film")`, which should give `"copyright"`. Then `rule("NL", "face")`, which should give `"personality"`. Then `rule("NL", "voice")`, which should give `"none"`. Then more cases, with a voice in TN, a face in NY, and a style, among them.
        """),
        L.task("Make `rule` give `\"personality\"` only when the personality rights of `place` protect `thing`."),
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
            "`PERSONAL` is a dictionary from a place to a list. How do you look up the list of `place` in it, and which word asks whether `thing` is in that list?",
            "Check by hand with `rule(\"NL\", \"face\")`: a face is not a work, and `PERSONAL[\"NL\"]` holds `[\"face\"]`. So the check expects `\"personality\"`.",
            "`    if thing ___ PERSONAL[___]:`",
        ],
        why="`thing in PERSONAL[place]` looks up the list of the place and asks whether the thing is in it. In the cases that the check shows first, all in NL, using the Dutch list everywhere gives the same, so it only shows up as wrong in the other cases, such as `rule(\"TN\", \"voice\")`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_cover():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which rules cover a clone?

        `cover(clone)` gives, for each thing that the clone `clone` uses, the rule that covers it in the place of the clone, in the order of `clone["uses"]`. `rule` is given: it is the course's solution of Exercise 1. The function starts with an empty list `found`, goes through each `thing` of `clone["uses"]`, and adds a rule to `found` with `found.append`. Replace the `...` with what `rule` gives for `thing` in the place of `clone`.

        The check calls `cover(C.CLONES[4])`, which should give `["copyright", "personality", "none"]`. Then `cover(C.CLONES[2])`, which should give `["personality"]`. Then more cases, with the clones in NY and TN, the song in NL, and a clone that uses nothing, among them.
        """),
        L.task("Make `cover` give, for each thing of `clone[\"uses\"]`, what `rule` gives in the place of the clone."),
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
            "`rule` takes a place and a thing, in that order. The place of the clone is in `clone` under the key `\"place\"`, and the loop gives you each `thing`: how do you call `rule` with both, so that `found` gets its answer?",
            "Check by hand with `C.CLONES[2]`, the poster in NL: it uses only `\"face\"`, and `rule(\"NL\", \"face\")` gives `\"personality\"`. So the check expects `[\"personality\"]`.",
            "`        found.append(___(clone[___], thing))`",
        ],
        why="`rule(clone[\"place\"], thing)` asks for the rule of each thing in the place of the clone. In the cases that the check shows first, both clones are in NL, so `rule(\"NL\", thing)` only shows up as wrong in the other cases, such as `cover(C.CLONES[0])`, the app in NY.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_gaps():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Which clones fall between the rules?

        `gaps(clones)` gives the names of the clones of the list `clones` that use at least one thing that no rule covers, in the order of `clones`. `cover` is given, the course's solution of Exercise 2, and `rule` is given as well. Replace the `...` with a list comprehension that keeps the name of each clone for which `cover` gives `"none"` at least once.

        The check calls `gaps(C.CLONES)`, which should give `["podcast", "clip"]`. Then `gaps(C.CLONES[:3])`, which should give `[]`. Then more cases, with the song in NL, an ad in TN that copies only a style, and an empty list, among them.
        """),
        L.task("Make `gaps` give the names of the clones for which `cover` gives `\"none\"` at least once, in order."),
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
            "A comprehension can go through each `clone` of `clones` and keep something with an `if`. `cover(clone)` gives a list of rules: how do you ask whether `\"none\"` is in it, and which key of `clone` holds the name?",
            "Check by hand with `C.CLONES[:3]`: the app, the song and the poster each get a rule for everything they use. So the check expects `[]`.",
            "`    return [clone[___] for clone in ___ if ___ in cover(clone)]`",
        ],
        why="`[clone[\"name\"] for clone in clones if \"none\" in cover(clone)]` keeps the name of each clone that uses something without a rule, in order. In the cases that the check shows first, every gap is a voice in NL, so a list of the clones in NL with a voice only shows up as wrong in the other cases, such as `gaps([{\"name\": \"ad\", \"place\": \"TN\", \"uses\": [\"style\"]}])`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A song with a cloned voice

    A company in Tennessee releases a song with a voice clone.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A company in Tennessee releases a new song in which an AI clone of a well-known singer's voice sings, without asking the singer. The song is labeled \"made with AI\", and no existing recording of the singer is in it. Which rule from this lesson protects the singer?",
        options={
            "right": "The ELVIS Act: Tennessee protects a voice, and a label is not consent",
            "copyright": "Copyright in the voice, which belongs to the singer",
            "none": "None: the song says that it was made with AI",
            "recordings": "Copyright in the singer's old recordings, since every clone is a copy of the recordings that its AI learned from",
        },
        correct="right",
        why={
            "right": "Right: since the ELVIS Act, the law of Tennessee protects a voice, and a label tells listeners what they hear without giving the singer's consent. Would the same song be covered in the Netherlands?",
            "copyright": "A voice is not a work, as the court said in Midler v. Ford. Which rule protects a person's voice in Tennessee?",
            "none": "A label tells people what they hear; it does not replace consent. What does Tennessee protect?",
            "recordings": "No existing recording is in the song, and whether training on recordings breaks copyright is a question of its own. What does the song take from the singer?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Who owns what an AI makes?](/course/open/law-ai-output-copyright?lang=en), copyright asked for a human author; here, a voice or a face turned out not to be a work at all, so other rules protect it. In [Telling people: transparency duties for chatbots and deepfakes](/course/open/law-ai-act-transparency?lang=en), a deepfake got a label; here, a label turned out not to be consent. By your `rule`, a work gets copyright everywhere, and a voice gets personality rights in NY and TN, but not in NL. By your `cover`, the clip in NL gets `"copyright"` for the film, `"personality"` for the face and `"none"` for the voice. By your `gaps`, the podcast and the clip fall between the rules: the gap that the Danish bill and the Dutch draft aim to close, and that Tennessee closed for the voice with the ELVIS Act in 2024. In *Licenses for models and data: open weights, RAIL and open source AI*, you see what a license lets you do with a model and its data.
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
