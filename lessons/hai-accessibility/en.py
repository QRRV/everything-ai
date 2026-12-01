# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson hai-accessibility. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("hai-accessibility", "en")
    C = L.checks   # contrast and luminance, the made-up bus app with its six color pairs, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_rounds():
    quick_rounds = L.choice(
        "quick-rounds",
        question="By the model of Nielsen and Landauer, five test users find about 85% of the problems of a design. A team can pay for 15 test users. What did Nielsen advise?",
        options={
            "all": "One test with all 15 users",
            "right": "Three tests of five users, with fixes in between",
            "one": "One test with five users",
            "none": "No test users, since a SUS questionnaire after the launch finds the same problems",
        },
        correct="right",
        why={
            "right": "Right: each round fixes what five users found, and the next five test the new design. But five users who all see, hear and move without trouble miss whole groups of problems. Who should be among them?",
            "all": "Fifteen users at once keep finding the same problems. What did Nielsen advise for a budget of 15? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
            "one": "One test of five finds most problems, but not the ones that the fixes bring. What did Nielsen advise for a budget of 15? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
            "none": "The SUS gives a score, not the problems behind it, and a launch comes late to find them. What did Nielsen advise for a budget of 15? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
        },
    )
    quick_rounds
    return (quick_rounds,)


@app.cell(hide_code=True)
def quick_check_oz():
    quick_oz = L.choice(
        "quick-oz",
        question="A made-up team tests a voice assistant that does not exist yet: a hidden person answers, while the testers think that a computer does. What is this test called?",
        options={
            "persona": "A persona",
            "right": "A Wizard of Oz test",
            "sus": "The SUS",
            "scale": "A test of the System Usability Scale, since the testers fill in ten statements afterwards",
        },
        correct="right",
        why={
            "right": "Right: Kelley ran such a test in 1984, and the testers hear afterwards what really happened. Voice assistants are just where some people get shut out. Whose speech should such a test include?",
            "persona": "A persona is a made-up user who keeps a team focused, not a test. What is a test with a hidden person called? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
            "sus": "The SUS is a questionnaire of ten statements, given after a test. What is a test with a hidden person called? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
            "scale": "The testers may fill in the SUS afterwards, but the test itself has another name. What is a test with a hidden person called? See [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en).",
        },
    )
    quick_oz
    return (quick_oz,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A system is built for its users, but its makers easily picture users like themselves: people who see the screen well, hear the sound, hold a mouse steady and read without trouble. The World Health Organization writes: "An estimated 1.3 billion people experience significant disability." And: "This represents 16% of the world's population, or 1 in 6 of us." Many more people meet a limitation for a while: a broken arm, a phone in bright sun, a loud train, eyes that grow older. In [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en), you tested a design with five users. If all five see, hear and move without trouble, the test misses the problems of everyone who does not. This lesson is about designing for them, about AI that helps them, and about one rule that you can compute: the contrast between text and its background.

    **An everyday example.** A ramp at the entrance of a building is there for people in a wheelchair. Yet it helps someone with a stroller, a suitcase on wheels or a delivery cart just as well. Captions under a video work the same way: made for people who cannot hear the sound, and read by everyone on a quiet train without headphones.
    """)
    return


@app.cell(hide_code=True)
def predict_contrast():
    guess_contrast = L.guess(
        "low-contrast",
        question="Each year, WebAIM tests the home pages of the top 1,000,000 websites for accessibility problems. In February 2026, on which share of these home pages did it find text with too little contrast? Answer before you read on.",
        options={
            "few": "About 10%",
            "third": "About 35%",
            "right": "About 84%",
            "all": "All of them, since nearly every home page has some light gray text",
        },
        reveal="**83.9%.** Text with too little contrast was the most common failure of all, ahead of images without a text alternative, on 53.1% of the home pages. WebAIM writes: \"On average, each home page had 34 distinct instances of low-contrast text, up 15% from 2025.\" And: \"95.9% of home pages had detected WCAG 2 failures\". Contrast is a failure that a program can find, since it is a computation, and in this lesson, you write that computation.",
    )
    guess_contrast
    return (guess_contrast,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Accessible design.** **Accessibility** is how well people with a disability or another limitation can use a product or service; AI can help, as with automatic captions, but can also shut people out, as with speech systems that fail on unusual speech. A design is accessible when people can use it in more than one way: they can read the text, or hear it read aloud; they can hear the sound of a video, or read it; they can use a mouse, or only the keyboard, or their voice.
        """),
        mo.md(r"""
        **AI as an aid.** Several aids that people with a disability use run on AI. In 2009, YouTube wrote: "Creating captions for your videos on YouTube becomes much easier today, thanks to automatic speech recognition (ASR) technology." A caption here is the text of what is said in a video, shown with the picture, for people who cannot hear it. Careful: in AI on images, a caption is something else, a sentence that describes a picture. YouTube added: "The technology works best for videos with good sound quality and clear spoken English." For people who see little or nothing, apps describe what a phone camera sees, and read text aloud. Microsoft wrote in 2019 about its app Seeing AI, out since 2017: "Seeing AI helps users read printed text in books, restaurant menus, street signs and handwritten notes." In 2023, the app Be My Eyes added an AI "Virtual Volunteer, which will answer any question about that image". And: "If and when the tool is unable to answer a question, it will automatically offer users the option to be connected via the app to a sighted volunteer for assistance".
        """),
        mo.md(r"""
        **Where AI shuts people out.** An aid helps only when it works for the person who needs it. In 2019, Google Research wrote about Project Euphonia: "However, ASR systems are most often trained from 'typical' speech, which means that underrepresented groups, such as those with speech impairments or heavy accents, don't experience the same degree of utility." In ALS, a disease of the nerves that move the muscles, slurred speech is the first symptom for about 25% of people, and voice control can then fail them, "effectively barring access to ASR reliant technologies." Descriptions can be wrong as well. Gonzalez and others (2024) let 16 blind and low-vision people use an AI app that describes photos, for two weeks. The descriptions got 2.76 out of 5 for satisfaction and 2.43 out of 4 for trust, "showing that descriptions still need significant improvements to deliver satisfying and trustworthy experiences." So test an aid with the people who use it.
        """),
        mo.md(r"""
        **Rules you can test.** Good intentions are hard to check, so the W3C, which writes standards for the web, wrote rules. **WCAG** is short for the Web Content Accessibility Guidelines of the W3C: testable rules that make web content usable for people with a disability, each at a level, such as AA or the stricter AAA. WCAG 2.0 dates from 11 December 2008, and WCAG 2.2 from 5 October 2023. Laws point to these rules. In the EU, the European Accessibility Act of 2019 sets accessibility requirements for products and services: "The act is applicable as of 28 June 2025." In the Netherlands, a decree of 2018 asked government bodies to make their websites and apps accessible by the European standard EN 301 549, which includes the WCAG 2.0 guidelines. This is not legal advice, and laws change: look up what holds today.
        """),
        mo.md(r"""
        **Contrast.** One rule of WCAG is about how well text stands out from its background. Success Criterion 1.4.3, at level AA: "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1", and "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1". Large-scale text is text "with at least 18 point or 14 point bold". Level AAA asks "a contrast ratio of at least 7:1". Why 4.5? "The contrast ratio of 4.5:1 was chosen for level AA because it compensated for the loss in contrast sensitivity usually experienced by users with vision loss equivalent to approximately 20/40 vision." And "20/40 is commonly reported as typical visual acuity of elders at roughly age 80."
        """),
        mo.md(r"""
        **Computing contrast.** The **contrast ratio** is a number from 1 to 21 for how much a text color and its background differ in lightness: the relative luminance of the lighter color plus 0.05, divided by the relative luminance of the darker color plus 0.05. In the words of WCAG: "(L1 + 0.05) / (L2 + 0.05), where" "L1 is the relative luminance of the lighter of the colors, and" "L2 is the relative luminance of the darker of the colors." The relative luminance is "the relative brightness of any point in a colorspace, normalized to 0 for darkest black and 1 for lightest white". A screen mixes each color from red, green and blue, each from 0 to 255, but these steps are not equal steps of light. So WCAG divides each channel by 255 and makes it linear, an amount of light from 0 to 1, and weighs the three as the eye sees them: "L = 0.2126 * R + 0.7152 * G + 0.0722 * B". Green counts almost ten times as much as blue. The line is sharp: "(e.g., 4.499:1 would not meet the 4.5:1 threshold)". In Exercise 1, `contrast(l1, l2)` computes the contrast ratio, and in Exercise 2, `luminance(rgb)` computes the relative luminance.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        The same rule asks more of small text than of large text, and level AAA asks more than level AA.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **accessibility** | ak-ses-uh-BIL-uh-tee | how well people with a disability or another limitation can use a product or service; AI can help, as with automatic captions, but can also shut people out, as with speech systems that fail on unusual speech | — |
        | **WCAG** | WUH-kag | the Web Content Accessibility Guidelines of the W3C: testable rules that make web content usable for people with a disability, each at a level, such as AA or the stricter AAA | `luminance(rgb)` |
        | **contrast ratio** | KON-trast RAY-shee-oh | a number from 1 to 21 for how much a text color and its background differ in lightness: the relative luminance of the lighter color plus 0.05, divided by the relative luminance of the darker color plus 0.05 | `contrast(l1, l2)` |
        """),
        L.watch_out("The bus app with its six color pairs, the grays of the worked example and the museum of Exercise 3 are made up by the course. The studies, the rules of WCAG and their numbers are real, such as 4.5 to 1 for normal text, and the 83.9% of home pages with low-contrast text in 2026."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check whether text stands out enough from its background:

    1. Write both colors as red, green and blue, each from 0 to 255.
    2. Divide each channel by 255, and make it linear: up to 0.04045, divide it by 12.92, and above that, compute `((c + 0.055) / 1.055) ** 2.4`.
    3. Weigh the three channels, 0.2126 for red, 0.7152 for green and 0.0722 for blue, and add them up: this gives the relative luminance, from 0 to 1.
    4. Add 0.05 to both luminances, and divide the lighter one by the darker one.
    5. Compare with 4.5 for normal text and 3 for large text, without rounding.

    A good contrast ratio does not make a system accessible on its own: test it with the people who will use it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Which gray is the lightest that still reaches 4.5 to 1 on white? A gray has the same red, green and blue, and the three weights add up to 1, so the relative luminance of a gray is the linear value of one channel. White has a relative luminance of 1. The `for` loop tries four grays: `c` is the channel from 0 to 1, made linear by the formula for values above 0.04045, and `ratio` is the contrast ratio with white. `round(ratio, 2)` rounds it to two decimals. Run the cell.
    """)
    return


@app.cell
def example_grays():
    for gray in [117, 118, 119, 120]:
        c = gray / 255
        c = ((c + 0.055) / 1.055) ** 2.4
        ratio = (1 + 0.05) / (c + 0.05)
        print(gray, round(ratio, 2))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    Gray 117 and gray 118 pass on white, with 4.61 and 4.54, and gray 119 fails, with 4.48: one step out of 255 decides. The time of the next bus in the made-up bus app is in gray 119. In Exercise 1, you write the contrast ratio for any two luminances, and in Exercise 2, the relative luminance of any color.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_contrast():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. The contrast ratio

        `contrast(l1, l2)` gives the contrast ratio of two colors with relative luminances `l1` and `l2`, in either order: text can be darker or lighter than its background. `max(l1, l2)` gives the larger of the two, so `lighter` is the luminance of the lighter color, and `min(l1, l2)` gives the smaller one, so `darker` is the luminance of the darker color. Replace the `...` with the contrast ratio of WCAG.

        The check calls `contrast(0.45, 0.05)`, which should give `5.0`. Then `contrast(0.7, 0.2)`, which should give `3.0`, and `contrast(1.0, 0.0)`, which should give `21.0`. Then more cases, with the six color pairs of the picture among them.
        """),
        L.task("Give the ratio of WCAG: the lighter luminance against the darker one, each with 0.05 added."),
    ])
    return


@app.cell(hide_code=True)
def exercise_contrast():
    box_contrast = L.code_box("contrast", lines=5)
    box_contrast
    return (box_contrast,)


@app.cell(hide_code=True)
def check_contrast(box_contrast):
    result_contrast = L.check("contrast", box_contrast.value)
    result_contrast
    return (result_contrast,)


@app.cell(hide_code=True)
def hints_contrast():
    L.hints(
        "contrast",
        [
            "`lighter` and `darker` hold the two luminances, the lighter one first, and `return` gives the result back. WCAG adds 0.05 to each luminance before it divides, and brackets make Python add before it divides.",
            "Check by hand with `contrast(0.0, 1.0)`: the lighter luminance is `1.0` and the darker one `0.0`, and 1.05 divided by 0.05 is 21. So the check expects `21.0`.",
            "`    return ___`",
        ],
        why="`(lighter + 0.05) / (darker + 0.05)` gives 1 for two equal colors and 21 for black on white. Without the brackets, `(lighter + 0.05) / darker + 0.05` divides by `darker` alone, and `lighter / darker` divides by zero for black. With `l1` and `l2` in place of `lighter` and `darker`, dark text on a light background gets a ratio below 1.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_luminance():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. The relative luminance

        `luminance(rgb)` gives the relative luminance of a color `rgb`: a list of its red, green and blue, each from 0 to 255. `weights` holds the weights of red, green and blue, and `total` starts at 0. `for i in range(3):` goes through the three channels: `c` is channel `i` from 0 to 1, and the `if` and the `else` make it linear, by the formula of the recipe. Replace the `...` with what channel `i` adds to `total`.

        The check calls `luminance([255, 0, 0])`, which should give `0.2126`. Then `luminance([0, 255, 0])`, which should give `0.7152`, and `luminance([255, 255, 0])`, which should give `0.9278`. Then more cases, with the six colors of the picture and some grays among them.
        """),
        L.task("Add each channel, made linear, times the weight of that channel."),
    ])
    return


@app.cell(hide_code=True)
def exercise_luminance():
    box_luminance = L.code_box("luminance", lines=12)
    box_luminance
    return (box_luminance,)


@app.cell(hide_code=True)
def check_luminance(box_luminance):
    result_luminance = L.check("luminance", box_luminance.value)
    result_luminance
    return (result_luminance,)


@app.cell(hide_code=True)
def hints_luminance():
    L.hints(
        "luminance",
        [
            "`c` is channel `i`, made linear, and `weights[i]` is the weight of that channel: 0.2126 for red, 0.7152 for green and 0.0722 for blue. `total = total + ...` adds what comes after the `+` to `total`.",
            "Check by hand with `luminance([0, 0, 255])`: red and green add 0, and blue becomes `1.0` and adds the weight of blue. So the check expects `0.0722`.",
            "`        total = total + ___`",
        ],
        why="`weights[i] * c` adds each channel by how light it looks to the eye: green counts almost ten times as much as blue. `weights[i] * rgb[i] / 255` skips the linear step, and gives the same only for channels of 0 and 255: the gray of the time of the next bus then gets 0.467 instead of 0.184.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_which():
    mo.md(r"""
    ### Exercise 3. Photos without a description

    Use what you read about AI as an aid.
    """)
    return


@app.cell(hide_code=True)
def choice_which_photos():
    choice_which = L.choice(
        "which",
        question="A made-up museum wants its website to work for blind visitors, who use a program that reads the page aloud. Its 4,000 photos have no text that describes them. What fits what you read?",
        options={
            "right": "Let AI draft the descriptions, and let people check them",
            "trust": "Let AI describe every photo, and publish all of it unchecked",
            "skip": "Leave the photos without a description",
            "remove": "Remove the photos, since blind visitors get nothing out of a photo anyway",
        },
        correct="right",
        why={
            "right": "Right: AI makes 4,000 descriptions doable, and people catch its mistakes, which matters: the 16 users in the study of Gonzalez and others gave AI descriptions 2.43 out of 4 for trust. Be My AI likewise offers a sighted volunteer when it cannot answer. Who would you ask to test the descriptions?",
            "trust": "AI descriptions still make mistakes: blind and low-vision users gave them 2.76 out of 5 for satisfaction. Who should check them before they go online?",
            "skip": "Then a blind visitor learns nothing about the photos, and WebAIM found images without a text alternative on 53.1% of home pages. What could make 4,000 descriptions doable?",
            "remove": "The photos tell sighted visitors something that a good description can tell blind visitors as well. What could make 4,000 descriptions doable?",
        },
    )
    choice_which
    return (choice_which,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Designing with users: personas, Wizard of Oz and usability tests](/course/open/hai-user-centred-design?lang=en), you tested a design with five users. Here, you looked at the users such a test easily misses, at AI that helps them and fails them, and at one rule of WCAG that you can compute. By your `luminance` and `contrast`, three of the six color pairs of the made-up bus app pass and three fail: the hint in the search box with 2.85, the warning of a delay with 1.51, and the time of the next bus with 4.48. In *Why we treat machines as people*, you look at why people talk to computers as if they were people.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_which, result_contrast, result_luminance):
    L.wrap_up(result_contrast, result_luminance, choice_which)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
