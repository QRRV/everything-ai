# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-surveillance. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-surveillance", "en")
    C = L.checks   # failings, false_matches and creep, the data of the lesson, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [AI in targeting and the laws of war](/course/open/soc-targeting-and-law?lang=en) and [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_checked():
    quick_checked = L.choice(
        "quick-checked",
        question="A system makes 600 marks in a day, and one person checks them for 8 hours, at 60 seconds for a careful check of one mark. What does `checked(600, 1, 8, 60)` give?",
        options={
            "true": "`600`",
            "right": "`480`: one person has time for 480 careful checks",
            "rest": "`120`",
            "large": "`600`, as `checked` gives the number of marks of the system, and one person who works a full day of 8 hours can look at each of them",
        },
        correct="right",
        why={
            "right": "Right: one person in 8 hours has 28,800 seconds, enough for 480 checks of 60 seconds, so 120 of the 600 marks get none. What would `checked(600, 2, 8, 60)` give?",
            "true": "`600` is every mark. Does one person have the time to check each of them with care? See [AI in targeting and the laws of war](/course/open/soc-targeting-and-law?lang=en).",
            "rest": "`120` is the number of marks that get no careful check. Which marks does `checked` count? See [AI in targeting and the laws of war](/course/open/soc-targeting-and-law?lang=en).",
            "large": "`checked` gives the smaller of the marks and the checks that fit in the time. How many checks of 60 seconds fit in 8 hours? See [AI in targeting and the laws of war](/course/open/soc-targeting-and-law?lang=en).",
        },
    )
    quick_checked
    return (quick_checked,)


@app.cell(hide_code=True)
def quick_check_verdict():
    quick_verdict = L.choice(
        "quick-verdict",
        question="The police search the recordings of last week with face recognition, to find a person on a list. What does `verdict(use)` give for this use, with `\"kind\"` `\"identify\"`, `\"who\"` `\"police\"`, `\"realtime\"` `False` and `\"public\"` `True`?",
        options={
            "joint": "`\"forbidden\"`",
            "none": "`\"allowed\"`",
            "right": "`\"high\"`: identification afterward is high-risk",
            "large": "`\"forbidden\"`, as point (h) of Article 5 forbids the police to identify people with face recognition in a publicly accessible space, live or afterward",
        },
        correct="right",
        why={
            "right": "Right: the ban of point (h) is about live identification, so a search afterward on recordings falls outside it, and Annex III makes it high-risk. What would `verdict` give if the search were live, for a list of shoplifters?",
            "joint": "`\"forbidden\"` is for live identification in a public space outside the three exceptions. Is a search on the recordings of last week live? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
            "none": "Annex III lists remote biometric identification as high-risk. Is a search afterward still remote biometric identification? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
            "large": "Point (h) forbids only real-time identification, and a search afterward falls outside it. Where does the AI Act put it then? See [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en).",
        },
    )
    quick_verdict
    return (quick_verdict,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [AI in targeting and the laws of war](/course/open/soc-targeting-and-law?lang=en), you saw that a system that marks many objects needs people with the time to check each mark. In [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en), you saw which uses of face recognition and other biometrics the AI Act forbids. This lesson stays with cameras in streets and stations, in peacetime. A camera with face recognition can find a wanted person in a crowd of thousands, and the same camera looks at everyone else in that crowd. What did a court say about the police using it, what happens when data collected for one purpose gets another use, and what does being watched do to people who did nothing wrong? Then you work it out yourself: what the court found lacking, how many false matches a camera gives that scans many faces, and how far a made-up camera system drifted from its purpose.

    **An everyday example.** A shop puts a camera at its door to count how many people come in. A year later, the manager uses the same recordings to check when each employee arrives and leaves. Nobody asked the employees. Is it still the same system?
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_faces = L.guess(
        "scan",
        question="From May 2017 to April 2019, South Wales Police in the United Kingdom used live face recognition at about 50 large public events, with watchlists of 400 to 800 people. About how many faces did its cameras scan in 2017 and 2018, by the estimate of the Court of Appeal? Answer before you read on.",
        options={
            "few": "About 800",
            "tenth": "About 5,000",
            "right": "About 500,000",
            "none": "About 50,000, as the cameras only kept the faces of the people who came near the police vans, about a thousand at each of the 50 events",
        },
        reveal="**About 500,000.** The court wrote that \"around 500,000 faces may have been scanned\", and that the \"overwhelming majority\" of those people were not suspected of any wrongdoing. To find the few hundred people on a watchlist, the cameras look at everyone who walks past. Below, you see what the court found, and what such cameras can do to everyone else.",
    )
    guess_faces
    return (guess_faces,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Cameras that recognize faces.** Surveillance is watching people, or what they do, in a planned way and over time. Face recognition finds out who someone is from a face, by comparing it with faces that are stored. With live face recognition in a public space, cameras scan the face of everyone who walks past and compare each face with a watchlist: a list of people the police look for. In the system of South Wales Police, a police officer looks at the two pictures after each alert and decides whether to act. The data of anyone with no match "is automatically deleted without any human observation at all", in the words of the Court of Appeal of England and Wales, which called that feature crucial.

        **A court case.** South Wales Police used its system "on about 50 occasions between May 2017 and April 2019 at a variety of large public events.", with watchlists of 400 to 800 people. Those lists held people wanted on warrants and suspects, but also "persons simply of possible interest to SWP for intelligence purposes". Edward Bridges was near the cameras in Cardiff on 21 December 2017 and on 27 March 2018, and took the police to court. On 11 August 2020, the Court of Appeal found the use unlawful on three grounds. First, the "who question" and the "where question": the rules did not make clear who could be put on a watchlist, nor where the cameras could be used, so "too much discretion is currently left to individual police officers", against the right to private life in Article 8 of the European Convention on Human Rights. Second, the data protection impact assessment, the assessment of the risks to people's rights that data protection law asks for before such processing, was deficient, as it started from the view that Article 8 was not touched. Third, the public sector equality duty, which asks public bodies in Britain to pay due regard to the need to prevent discrimination: the police never checked that the software "does not have an unacceptable bias on grounds of race or sex". The maker would not share the details, but that "does not enable a public authority to discharge its own, non-delegable, duty". The court did not find the use out of proportion: "The benefits were potentially great, and the impact on Mr Bridges was minor".

        **One among many.** At the final of the UEFA Champions League in Cardiff in June 2017, about 170,000 people came to the city. The face recognition of South Wales Police gave 2,470 alerts there, and 2,297 of them were false positives; 173 were right, about 13 false alerts for each right one. The police blamed images of poor quality from other agencies, such as UEFA and Interpol, and said that "no individual has been arrested where a false positive alert has led to an intervention". The reason is the base rate, as in Bayes' rule: in a crowd of many thousands, few people are on the watchlist, so even a small share of false matches among all the others gives many false alerts. Each false alert can mean that officers stop a person who did nothing wrong.

        **Function creep.** **Function creep** is when a system or data collected for one purpose is gradually used for other purposes. Singapore started TraceTogether in March 2020, an app and a token to trace contacts during the COVID-19 pandemic; "More than 80 percent of the city-state's 5.7 million residents" took part. In June 2020, the minister in charge, Vivian Balakrishnan, said that the app and its data were "purely for contact-tracing". In January 2021, the government confirmed that "data could actually be accessed by the police for criminal investigations", and the police had asked for it once, "for a murder that occurred in May 2020." In February 2021, a new law limited that use to seven kinds of serious crime, such as murder and terrorism. The watchlists of South Wales Police show the same drift on a small scale: from people wanted on warrants to people of possible interest. The GDPR has a rule against function creep, purpose limitation: personal data collected for one purpose may not be used later in a way that does not fit that purpose.

        **Feeling watched.** A **chilling effect** is when people hold back from lawful behavior, such as protesting or looking up information, because they know or suspect that they are watched. In a paper of 2016, Jonathon Penney looked at 48 articles of the English Wikipedia on topics from a list of terrorism keywords of the US Department of Homeland Security, from January 2012 to August 2014. On 6 June 2013, newspapers began to report on surveillance of the internet by the National Security Agency of the United States. On average, the articles had 2,775,709 views a month until June 2013, and 2,249,095 after: about a fifth fewer. Penney found "a statistically significant immediate decline in traffic for these Wikipedia articles after June 2013", while a comparison group of 25 articles on domestic security showed "little impact, or evidence of chill". Penney names the limits too: "this keyword list is non-random", and the results concern mostly the English-speaking world.

        **What the AI Act says.** In its reasons for the ban on live remote biometric identification by the police, the AI Act names the same risks: such use "is particularly intrusive to the rights and freedoms of the concerned persons", as "it may affect the private life of a large part of the population, evoke a feeling of constant surveillance" and can "indirectly dissuade the exercise of the freedom of assembly and other fundamental rights." It adds that "Technical inaccuracies" of these systems "can lead to biased results and entail discriminatory effects." Since 2 February 2025, live identification by the police in publicly accessible spaces is forbidden in the EU, apart from three exceptions with prior permission, as you saw in [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en). The United Kingdom is not in the EU, and the AI Act does not bind it.

        **What it means.** When a city or the police want face recognition in public spaces, five questions help: who can be put on the watchlist, and where may the cameras be used, by clear rules; what happens to the data of everyone who is not on the list; was the system tested for bias by race and sex, in the place where it is used; what else could the cameras and the data be used for later, and what stops that; and what does it do to the people who walk past and did nothing wrong?

        **From law to code.** `failings(who, where, assessed, tested)` gives the list of what the court in the case of Bridges found lacking: `"Article 8"` when a clear rule on the watchlist or on the places is missing, `"DPIA"` when the impact assessment did not deal with the risks to people's rights, and `"equality duty"` when nobody tested the software for bias. `false_matches(faces, listed, rate)` gives how many false matches a camera gives among the faces of people who are not on the watchlist. `creep(purpose, uses)` gives the share of the uses of a system that are not its purpose.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** At the top, the three failings that the Court of Appeal found in 2020. In the middle, the alerts of Cardiff in June 2017 as a bar: 173 right and 2,297 false. At the bottom, the views a month of the 48 Wikipedia articles of the study of Penney, until June 2013 and after.

        **The data in code.** `C.DEPLOYMENTS` holds six made-up deployments, each as a list of `who`, `where`, `assessed` and `tested`, such as `[False, False, False, False]`, what the court found. `C.CROWDS` holds five made-up events, each as a list of the faces a camera scans, how many of them belong to people on the watchlist, and the false match rate, such as `[500000, 400, 0.0001]`. `C.YEARS` holds the uses of a made-up camera system at a station in four years, such as `[2022, ["crowds", "crowds", "crowds", "theft"]]`, and `C.PURPOSE` is its purpose, `"crowds"`: counting crowds. `C.VIEWS` holds the views a month of the study of Penney, `(2775709, 2249095)`. `C.failings`, `C.false_matches` and `C.creep` are the course's versions of the three functions.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **function creep** | FUNK-shun KREEP | when a system or data collected for one purpose is gradually used for other purposes | `C.creep` |
        | **chilling effect** | CHIL-ing ih-FEKT | when people hold back from lawful behavior, such as protesting or looking up information, because they know or suspect that they are watched | `C.VIEWS` |
        """),
        L.watch_out("This lesson is not legal advice. It gives the court case and the rules in short, as they stood on 4 December 2026, and leaves out much of what lawyers weigh."),
        L.watch_out("A face that is deleted at once was still scanned: quick deletion limits the harm, and the camera still looked at everyone."),
        L.watch_out("A small false match rate says little by itself: in a crowd where hardly anyone is on the watchlist, it still gives many false alerts."),
        L.watch_out("A drop in views fits a chilling effect, but does not prove one by itself: the comparison group helps to rule out that people simply visited Wikipedia less."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To judge a plan for face recognition in a public space:

        1. Find out what the system does: does it look for people on a list, live or afterward, and who acts on an alert?
        2. Ask who can be put on the watchlist and where the cameras may be used, and whether clear rules say so.
        3. Ask what happens to the data of everyone who is not on the list, and how fast it is deleted.
        4. Count how many faces it scans and how many false matches that gives, and ask whether it was tested for bias.
        5. Ask what else the cameras and the data could be used for later, and what rule stops it.
        6. Ask what the cameras do to the people who walk past, such as people on their way to a protest.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Which failings does a deployment have with no clear rules, no assessment and no test, as the court found for South Wales Police? How many false matches does a camera give that scans 500,000 faces, 400 of them of people on the watchlist, at a made-up false match rate of 1 in 1,000? And what share of the uses of the made-up camera system was not its purpose in 2024? The cell shows `C.failings` of four times `False`, `C.false_matches(500000, 400, 0.001)`, rounded to one decimal, and `C.creep` of the purpose and the uses of 2024. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.failings(False, False, False, False))
    print(round(C.false_matches(500000, 400, 0.001), 1))
    print(C.creep(C.PURPOSE, C.YEARS[-1][1]))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        `['Article 8', 'DPIA', 'equality duty']`: all three failings, the three grounds on which the court allowed the appeal. `499.6`: of the 499,600 faces of people who are not on the watchlist, one in a thousand gives a false match, so about 500 false alerts, more than all the 400 faces the cameras looked for. `0.75`: in 2024, three of the four uses of the made-up system were not counting crowds. In Exercise 1, you write `failings`; in Exercise 2, `false_matches`; and in Exercise 3, `creep`.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_failings():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. What did the court find?

        `failings(who, where, assessed, tested)` gives the list of what the Court of Appeal found lacking in the case of Bridges. `who` is `True` when clear rules say who can be put on the watchlist, `where` is `True` when clear rules say where the cameras may be used, `assessed` is `True` when the impact assessment dealt with the risks to people's rights, and `tested` is `True` when the police checked, directly or through an independent test, whether the software has a bias by race or sex. The court found too much discretion when one of the two rules is missing, so `"Article 8"` goes in the list unless `who` holds and `where` holds too. `found.append` adds a failing to the end of the list. Replace the `...` with the test that holds when both rules are clear: `and` holds when both of its sides hold.

        The check calls `failings(False, False, False, False)`, which should give `["Article 8", "DPIA", "equality duty"]`. Then `failings(True, True, True, True)`, which should give `[]`. Then more deployments, with one rule missing such as `failings(True, False, True, True)` among them.
        """),
        L.task("Make the test inside `not (...)` hold only when the rule on `who` is clear, and the rule on `where` too."),
    ])
    return


@app.cell(hide_code=True)
def exercise_failings():
    box_failings = L.code_box("failings", lines=10)
    box_failings
    return (box_failings,)


@app.cell(hide_code=True)
def check_failings(box_failings):
    result_failings = L.check("failings", box_failings.value)
    result_failings
    return (result_failings,)


@app.cell(hide_code=True)
def hints_failings():
    L.hints(
        "failings",
        [
            "`\"Article 8\"` belongs in the list when the rules on `who` and on `where` are not both clear. The test inside `not (...)` should hold only when `who` holds, and `where` as well. Which word joins two tests that must both hold?",
            "Check by hand: `failings(False, False, False, False)` has no clear rules, no assessment and no test, so it should give all three failings. A hidden case is `failings(True, False, True, True)`: the rule on the watchlist is clear, but nothing says where the cameras may stand, so it should give `[\"Article 8\"]`.",
            "`    if not (who and ___):`",
        ],
        why="`who and where` holds only when both rules are clear; when one of them is missing, too much is left to the officers, and `\"Article 8\"` goes in the list.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_false_matches():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. How many false matches?

        `false_matches(faces, listed, rate)` gives how many false matches a camera gives on average. `faces` is how many faces it scans, `listed` how many of those faces belong to people on the watchlist, and `rate` the false match rate: the share of the faces of other people that the system matches by mistake with someone on the list. `others` is the number of faces of people who are not on the watchlist. Replace the `...` with the number of false matches: of the `others`, a share `rate` gives one.

        The check calls `false_matches(100000, 0, 0.001)`, which should give `100`. Then `false_matches(500000, 400, 0.0001)`, which should give `49.96`. Then more events, with a small crowd such as `false_matches(1000, 1, 0.0005)` among them.
        """),
        L.task("Make the function give the number of faces of people not on the watchlist that the system matches by mistake."),
    ])
    return


@app.cell(hide_code=True)
def exercise_false_matches():
    box_false_matches = L.code_box("false_matches", lines=4)
    box_false_matches
    return (box_false_matches,)


@app.cell(hide_code=True)
def check_false_matches(box_false_matches):
    result_false_matches = L.check("false_matches", box_false_matches.value)
    result_false_matches
    return (result_false_matches,)


@app.cell(hide_code=True)
def hints_false_matches():
    L.hints(
        "false_matches",
        [
            "Only the faces of people who are not on the watchlist can give a false match: that is `others`. The system matches a share `rate` of them by mistake. How do you get a share of a number in Python?",
            "Check by hand: in `false_matches(100000, 0, 0.001)`, nobody on the watchlist walks past, so all 100,000 faces are others, and one in a thousand gives a false match: `100`. A hidden case is `false_matches(1000, 1, 0.0005)`: 999 others times 0.0005 gives `0.4995`.",
            "`    return others * ___`",
        ],
        why="`others * rate` is the share `rate` of the faces of people who are not on the watchlist: the false matches.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_creep():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. How far did it drift?

        `creep(purpose, uses)` gives the share of the uses of a system that are not its purpose. `purpose` is what the system was set up for, such as `"crowds"`, and `uses` is a list with one word for each time the system was used, such as `["crowds", "theft"]`. `other` should be the list of the uses that differ from the purpose: `[use for use in uses if ...]` keeps each `use` of `uses` for which the test after `if` holds. The last line divides `len(other)` by `len(uses)`. Replace the `...` with the test after `if`: `!=` holds when two values differ.

        The check calls `creep("crowds", ["crowds", "theft"])`, which should give `0.5`. Then `creep("crowds", ["crowds", "crowds", "crowds", "fines"])`, which should give `0.25`. Then more systems, with a purpose that is not the first use such as `creep("crowds", ["theft", "crowds", "crowds"])` among them.
        """),
        L.task("Make `other` hold only the uses that differ from `purpose`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_creep():
    box_creep = L.code_box("creep", lines=4)
    box_creep
    return (box_creep,)


@app.cell(hide_code=True)
def check_creep(box_creep):
    result_creep = L.check("creep", box_creep.value)
    result_creep
    return (result_creep,)


@app.cell(hide_code=True)
def hints_creep():
    L.hints(
        "creep",
        [
            "`other` should keep each `use` of `uses` that is not the `purpose`. `!=` holds when two values differ: which two values do you compare?",
            "Check by hand: in `creep(\"crowds\", [\"crowds\", \"theft\"])`, one of the two uses is not counting crowds, so it should give `0.5`. A hidden case is `creep(\"crowds\", [\"theft\", \"crowds\", \"crowds\"])`: one of three, so about `0.3333`.",
            "`    other = [use for use in uses if use != ___]`",
        ],
        why="`use != purpose` keeps the uses that differ from what the system was set up for: the function creep.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_verify():
    mo.md(r"""
    ### Exercise 4. Before the cameras go up

    In a country outside the EU, a city wants live face recognition on the cameras of its main station, to find people on a watchlist of the police. The supplier says the system is accurate, and that each face without a match is deleted at once.
    """)
    return


@app.cell(hide_code=True)
def choice_verify_cell():
    choice_verify = L.choice(
        "verify",
        question="What should the city ask before it agrees?",
        options={
            "tests": "How accurate the system was in the tests of the supplier",
            "right": "Who can be put on the watchlist and where the cameras may be used, by clear rules; whether the system was tested for bias by race and sex; and what stops the cameras and the data from being used for other purposes later",
            "approve": "Nothing: each face without a match is deleted at once, so the people who walk past are not affected",
            "tool": "Nothing more, as a system that deletes each face without a match at once keeps no data on the people who walk past, so it cannot touch their private life, their freedom to gather or protest, or any other right they have, wherever it is used and whoever is on its list",
        },
        correct="right",
        why={
            "right": "Right: clear rules on the watchlist and the places, and a test for bias, are what the Court of Appeal missed in the case of Bridges, and the last question guards against function creep. How could the city show its answers to the people who pass the station?",
            "tests": "Tests of the supplier say how the system did there, and not with the faces and the crowds at this station. How many false matches does a small rate give among tens of thousands of travelers a day?",
            "approve": "Deleting each face without a match limits the harm, and still every face was scanned. What can cameras that watch everyone do to people on their way to a protest?",
            "tool": "The Court of Appeal found the use by South Wales Police unlawful, while its system deleted each face without a match at once. What did the court find lacking?",
        },
    )
    choice_verify
    return (choice_verify,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [AI in targeting and the laws of war](/course/open/soc-targeting-and-law?lang=en), you saw that a system that marks many objects needs people with the time to check each mark. In [Faces and bodies in the AI Act: biometrics](/course/open/law-ai-act-biometrics?lang=en), you saw which uses of biometrics the AI Act forbids. Here, you saw what face recognition in public spaces does to everyone who walks past: a court found its use by the police unlawful, systems drift from their purpose, and people who feel watched hold back. Your `failings` showed that the deployment the court judged lacks all three, and that only one of the six deployments in the picture lacks none. Your `false_matches` showed that a camera that scans 500,000 faces gives about 50 false matches at a rate of 1 in 10,000, and about 500 at 1 in 1,000. And your `creep` showed how the made-up camera system drifted from counting crowds: from none of its uses in 2021 to three of four in 2024. Next on the route of this domain comes *Predictive policing*: systems that forecast where crime will happen or who will commit it, and how such a forecast can be checked.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_verify, result_creep, result_failings, result_false_matches):
    L.wrap_up(result_failings, result_false_matches, result_creep, choice_verify)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
