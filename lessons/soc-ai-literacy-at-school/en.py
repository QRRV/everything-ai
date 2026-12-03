# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson soc-ai-literacy-at-school. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("soc-ai-literacy-at-school", "en")
    C = L.checks   # breaks, share and thin_ideas, the made-up school, syllabi and AI week, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Tests, plagiarism and AI detectors](/course/open/soc-assessment-and-detectors?lang=en) and [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_detectors():
    quick_detectors = L.choice(
        "quick-detectors",
        question="A school runs every essay through an AI detector that wrongly flags 1 in 100 essays written by people. Only a few students cheat. What follows?",
        options={
            "few": "Only 1 in 100 flags is wrong",
            "right": "Many of the flagged students may be innocent, since honest students far outnumber cheaters",
            "proof": "A flag proves that the student cheated",
            "talk": "Nothing goes wrong, since the detector catches nearly every cheater, and the few false flags can always be sorted out later in a short talk with each student",
        },
        correct="right",
        why={
            "right": "Right: 1 in 100 of many honest students can be as many as the few cheaters who are caught, or more. So can a school enforce a ban on AI with a detector?",
            "few": "The 1 in 100 is the share of honest essays that get flagged, not the share of flags that are wrong. With few cheaters, which group gives most of the flags? See [Tests, plagiarism and AI detectors](/course/open/soc-assessment-and-detectors?lang=en).",
            "proof": "A detector score is a guess about a text, and it is wrong both ways. How many of the flagged students could be innocent? See [Tests, plagiarism and AI detectors](/course/open/soc-assessment-and-detectors?lang=en).",
            "talk": "With few cheaters, a large share of the flags can hit innocent students, and a flagged student has no easy way to show that the text is the student's own. What does the base rate do here? See [Tests, plagiarism and AI detectors](/course/open/soc-assessment-and-detectors?lang=en).",
        },
    )
    quick_detectors
    return (quick_detectors,)


@app.cell(hide_code=True)
def quick_check_duty():
    quick_duty = L.choice(
        "quick-duty",
        question="A school lets its teachers plan lessons with a chatbot. What does Article 4 of the AI Act ask of the school, since the Digital Omnibus of July 2026?",
        options={
            "cert": "A certificate for each teacher",
            "right": "To take measures to support the AI literacy of its staff, without a fixed level or a certificate",
            "pupils": "An AI exam for each pupil",
            "nothing": "Nothing at all, since a school is a public body, and the AI Act only applies to the companies that build AI systems and put them on the market",
        },
        correct="right",
        why={
            "right": "Right: the school is a deployer, so Article 4 concerns its staff; it asks for measures, not for a level or a certificate. Who decides what the pupils learn about AI?",
            "cert": "The Commission is clear that a certificate is not needed: an internal record of trainings is enough. What does the article ask since the Omnibus? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
            "pupils": "Article 4 concerns the staff of providers and deployers and the others who use AI systems on their behalf, not the pupils. Whose AI literacy does it ask the school to support? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
            "nothing": "A deployer is whoever uses an AI system under its own authority in its work, a school included. What does Article 4 ask of a deployer? See [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en).",
        },
    )
    quick_duty
    return (quick_duty,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Tests, plagiarism and AI detectors](/course/open/soc-assessment-and-detectors?lang=en), you saw that detectors cannot tell reliably who wrote a text. So a school cannot simply ban AI and catch whoever uses it. What then? Pupils need to learn what AI is, what it can and cannot do, and how to use it well: AI literacy. And schools need clear rules: when AI is fine, for which tasks, and when a pupil must say so. In [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en), you saw the duty of Article 4 for the staff of an organization; in this lesson, you see what frameworks say pupils should learn: the five big ideas of AI4K12, the competencies of Long and Magerko and the frameworks of UNESCO. You also see how schools and universities went from banning AI to rules per task, and how fast those rules change. Then you count the uses of AI that break a made-up school policy, follow a kind of rule in made-up syllabi year by year, and find the big ideas that a made-up AI week leaves thin.

    **An everyday example.** A pupil may use AI to check spelling in one class, must say so when AI helped with code in another, and may not use it at all for an essay in a third. Three classes, three rules, one pupil.
    """)
    return


@app.cell(hide_code=True)
def predict_first():
    guess_cite = L.guess(
        "cite",
        question="In early 2023, about 1 in 100 US course syllabi asked students to say when they used AI. What share of the syllabi asked it by the end of 2025? Answer before you read on.",
        options={
            "n3": "About 3 percent",
            "n10": "About 10 percent",
            "right": "29 percent",
            "n70": "About 70 percent, nearly all of them",
        },
        reveal="**29 percent.** Asking students to attribute their AI use \"was cited in only 1 per cent of syllabi in early 2023\", and \"By the end of 2025, this figure was 29 per cent\", in a study of 31,692 syllabi by Igor Chirikov, as Times Higher Education reported.",
    )
    guess_cite
    return (guess_cite,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **What AI literacy is.** Duri Long and Brian Magerko reviewed 150 documents in 2020 and described AI literacy as "a set of competencies that enables individuals to critically evaluate AI technologies", to "communicate and collaborate effectively with AI", and to "use AI as a tool online, at home, and in the workplace". They list 17 competencies, grouped by five questions: "What is AI?", "What can AI do?", "How does AI work?", "How should AI be used?" and "How do people perceive AI?" One competency reads: "Understand that data cannot be taken at face-value and requires interpretation." The authors call their list "the start of a conversation".

        **Five big ideas.** In 2018, AAAI, an association of AI researchers, and CSTA, an association of computer science teachers, launched AI4K12, a working group on what pupils from kindergarten to the last year of high school should learn about AI. Its poster names five big ideas. Perception: "Computers perceive the world using sensors." Representation and reasoning: "Agents maintain representations of the world and use them for reasoning." Learning: "Computers can learn from data." Natural interaction: "Intelligent agents require many kinds of knowledge to collaborate and interact naturally with humans." And societal impact: "AI can impact society in both positive and negative ways." A school can check that each idea gets its lessons.

        **The frameworks of UNESCO.** In 2024, UNESCO published a framework for students "outlining 12 competencies across four dimensions": "Human-centred mindset", "Ethics of AI", "AI techniques and applications" and "AI system design", each at three levels, understand, apply and create. It warns that "Education, as a public sector, cannot be reduced to a testing ground for the passive adoption of AI." And it says that "students are expected to move beyond the misconception that AI is a solution to everything." A second framework, for teachers, "outlines 15 competencies across five dimensions", from a human-centered mindset and ethics to AI pedagogy, at the levels acquire, deepen and create, as INEE sums it up.

        **In the Netherlands.** In May 2025, SLO, the Dutch institute for the curriculum, delivered a concept of core goals for digital literacy for special schools, made for the ministry of education. One of its six goals is about AI: pupils explore what AI systems can do, and discuss whether AI can really think like a person. The ministry decides when schools must meet the new goals. Apart from what pupils learn, a school that uses AI systems in its work is a deployer, so Article 4 of the AI Act concerns its staff.

        **Rules for AI.** An **AI use policy** says when students may use AI, for which tasks, and whether they must say so. Shortly after ChatGPT came out, late in 2022, the public schools of New York City blocked it, for fear of cheating. In May 2023, chancellor David Banks lifted the ban: "The knee-jerk fear and risk overlooked the potential of generative AI to support students and teachers". Universities moved as well. Ping Xiao and others looked at the 500 best universities of a world ranking in 2023: "Less than one-third of the universities included in the study had implemented ChatGPT policies." Of those, about 67 percent embraced the chatbot, "more than twice the number of universities that banned it." Most of the universities with a ban in tests let teachers deviate from it. In 2024, Nora McDonald and others found that 63 percent of 116 US research universities encourage the use of generative AI.

        **From bans to rules per task.** Igor Chirikov read 31,692 US course syllabi from 2021 to 2025, as Times Higher Education reported in February 2026. A request to attribute AI use "was cited in only 1 per cent of syllabi in early 2023", and "By the end of 2025, this figure was 29 per cent". Academic integrity, the main concern about AI in 63 percent of the course materials in spring 2023, was so in 49 percent by autumn 2025. The rules differ by task: "When policies mention drafting or revising, 79 per cent of policies ban the use of AI", against 65 percent for reasoning and problem-solving, 20 percent for coding and 17 percent for editing. In the words of Chirikov: "Outright bans tend not to persist, possibly because they are hard to enforce." A ban also leans on detection, and detection is unreliable.

        **What it means.** AI literacy at school has two sides: what pupils learn about AI, from the five big ideas to ethics, and the rules for using it, which schools set per task and change often. A pupil who switches classes may meet other rules, so each course needs a clear policy, which says when to disclose AI use, and how.

        **From research to code.** The course turns these ideas into three functions on made-up data. `breaks` counts the uses of AI that break the policy of a school. `share` gives the percentage of the syllabi of one year with one kind of rule. And `thin_ideas` gives the big ideas that an AI week covers in fewer than a number of lessons.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** Above, from the study of Chirikov: where a policy names a task, the share of the policies that bans AI for it, 79 percent for drafting or revising, 65 for reasoning and problem-solving, 20 for coding and 17 for editing. Below, the share of the syllabi that ask students to attribute their AI use: 1 percent in early 2023, and 29 percent at the end of 2025.

        **The data in code.** `C.POLICY` is the AI use policy of a made-up school: a dict with a rule for each task, `"banned"`, `"disclose"` or `"allowed"`, such as `C.POLICY["coding"]`, which is `"disclose"`. `C.USES` is a list of 20 made-up uses of AI in one class, each a tuple `(task, disclosed)`, with `True` when the pupil said that AI helped. `C.SYLLABI` is a list of 60 made-up syllabi of a made-up university, 20 a year from 2023 to 2025, each a tuple `(year, kind)` with the kind `"ban"`, `"cite"` or `"none"`. `C.BIG_IDEAS` is the list of the five big ideas, and `C.WEEK` holds the 8 lessons of a made-up AI week, each a tuple `(title, idea)`.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **AI literacy** | AY-eye LIT-er-uh-see | the competencies to judge AI critically, to work with it, and to use it as a tool | `C.BIG_IDEAS` |
        | **AI use policy** | AY-eye YOOS POL-uh-see | the rules of a school, a course or a teacher for when students may use AI, for which tasks, and whether they must say so | `C.POLICY` |
        | **Five Big Ideas in AI** | FYV BIG eye-DEE-uhz in AY-eye | the five ideas of AI4K12 that pupils should learn: perception, representation and reasoning, learning, natural interaction and societal impact | `C.BIG_IDEAS` |
        | **disclosure** | dis-KLOH-zhur | saying that AI helped with a piece of work, and how | `disclosed` |
        | **competency framework** | KOM-puh-tun-see FRAYM-wurk | a list of what learners should know and be able to do, ordered in dimensions and levels | |
        """),
        L.watch_out("The school, its policy, the uses of its pupils, the syllabi and the AI week are made up by the course: they show the ideas of the sources, not their measurements."),
        L.watch_out("The figures of Chirikov come from a working paper on US syllabi, as a newspaper reported them, and the 79, 65, 20 and 17 percent count only the policies that mention the task."),
        L.watch_out("Rules on AI change fast: a policy from last year may no longer hold. Check the rule of each course."),
        L.watch_out("The Dutch core goal on AI is a concept, for special schools, and the ministry decides when the new goals apply."),
        L.watch_out("Article 4 of the AI Act concerns the staff of a school that uses AI systems, not what its pupils learn."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.vstack([
        mo.md(r"""
        ### Recipe

        To set or judge the rules on AI of a school or a course:

        1. Decide per task whether AI is banned, allowed with disclosure, or allowed.
        2. Say how students disclose their use of AI, and what happens when they do not.
        3. Do not count on a detector to enforce a ban.
        4. Teach what AI is with a framework such as the five big ideas, and check that each idea gets its lessons.
        5. Look at the rules again each year, since the tools and the practice change.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in the data of the lesson? The cell shows `C.POLICY`, the number of uses in `C.USES` with the first of them, the number of syllabi in `C.SYLLABI` with the first of them, the second big idea in `C.BIG_IDEAS`, and the number of lessons in `C.WEEK` with the first of them. Run the cell.
    """)
    return


@app.cell
def example_data():
    print(C.POLICY)
    print(len(C.USES), C.USES[0])
    print(len(C.SYLLABI), C.SYLLABI[0])
    print(C.BIG_IDEAS[1])
    print(len(C.WEEK), C.WEEK[0])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The policy bans AI for `'drafting'` and `'reasoning'`, asks pupils to disclose it for `'coding'` and `'research'`, and allows it for `'editing'`. `C.USES` holds `20` uses; the first, `('editing', False)`, is AI for editing without saying so, which the policy allows. `C.SYLLABI` holds `60` syllabi, and the first is `(2023, 'ban')`. The second big idea is `representation and reasoning`, and `C.WEEK` has `8` lessons, from `('Sort fruit by photo', 'perception')` on. In Exercise 1, `breaks` counts the uses that break the policy; in Exercise 2, `share` gives the percentage of the syllabi of a year with one kind of rule; in Exercise 3, `thin_ideas` finds the big ideas with too few lessons.
        """),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_breaks():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Uses that break the rules

        `breaks(policy, uses)` gives the number of uses of AI that break the policy. `policy` is a dict like `C.POLICY`, with a rule for each task, and `uses` a list like `C.USES`, with a tuple `(task, disclosed)` for each use. A use breaks the policy when its task is `"banned"`, or when its task is `"disclose"` and the pupil did not disclose it; with `"allowed"`, every use is fine. `count` starts at `0`, and the loop goes through `uses`: `rule` is the rule of `task` in `policy`. When the condition after `if` holds, `count += 1` counts the use. In Python, `a and b` holds when both hold, `a or b` when at least one holds, and `not disclosed` when `disclosed` is `False`. Replace the `...` with the condition.

        The check calls `breaks(C.POLICY, C.USES)`, which should give `7`. Then `breaks({"drafting": "banned", "editing": "allowed"}, [("drafting", False), ("editing", False)])`, which should give `1`. Then more cases, with pupils who disclosed a banned task among them.
        """),
        L.task("Make the `if` hold for a banned task, and for a task to disclose that the pupil did not disclose."),
    ])
    return


@app.cell(hide_code=True)
def exercise_breaks():
    box_breaks = L.code_box("breaks", lines=8)
    box_breaks
    return (box_breaks,)


@app.cell(hide_code=True)
def check_breaks(box_breaks):
    result_breaks = L.check("breaks", box_breaks.value)
    result_breaks
    return (result_breaks,)


@app.cell(hide_code=True)
def hints_breaks():
    L.hints(
        "breaks",
        [
            "The condition has two parts: `rule` is `\"banned\"`, or `rule` is `\"disclose\"` while `disclosed` is `False`. Python joins two conditions with `or` when one is enough, and with `and` when both must hold; `not disclosed` holds when `disclosed` is `False`. Parentheses keep the second part together. How do you put the parts together?",
            "Check by hand for `C.USES`: the 2 uses for `\"drafting\"` and the 1 for `\"reasoning\"` are banned, and 4 uses for `\"coding\"` and `\"research\"` were not disclosed: 7 in all. A hidden case is `breaks(C.POLICY, [(\"drafting\", True), (\"reasoning\", True)])`, which should give `2`.",
            "`        if rule == \"banned\" ___ (rule == \"disclose\" ___ not disclosed):`",
        ],
        why="`rule == \"banned\" or (rule == \"disclose\" and not disclosed)` counts a banned task always, and a task to disclose only without a disclosure. The check first shows cases where no pupil disclosed a banned task, so `rule != \"allowed\" and not disclosed` gives the same there; but `breaks(C.POLICY, [(\"drafting\", True), (\"reasoning\", True)])` should give `2`, not `0`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_share():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. A kind of rule, year by year

        `share(syllabi, year, kind)` gives the percentage of the syllabi of `year` with the rule `kind`, rounded to a whole number. `syllabi` is a list like `C.SYLLABI`, with a tuple for each syllabus. `total` and `hits` start at `0`, and the loop goes through `syllabi`: `y` is the year of a syllabus, and `rule` its kind of rule. When `y` is `year`, `total += 1` counts the syllabus, and when the condition after the second `if` holds as well, `hits += 1` counts it as a hit. The last line turns the count into a percentage with `round`. Replace the `...` with the condition.

        The check calls `share(C.SYLLABI, 2023, "cite")`, which should give `5`. Then `share(C.SYLLABI, 2025, "cite")`, which should give `30`. Then more cases, with other kinds among them.
        """),
        L.task("Make the second `if` hold when the rule of the syllabus is `kind`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_share():
    box_share = L.code_box("share", lines=10)
    box_share
    return (box_share,)


@app.cell(hide_code=True)
def check_share(box_share):
    result_share = L.check("share", box_share.value)
    result_share
    return (result_share,)


@app.cell(hide_code=True)
def hints_share():
    L.hints(
        "share",
        [
            "The condition should be true when `rule` is the same as `kind`. Python asks whether two values are equal with `==`. What goes on each side?",
            "Check by hand for 2023: of its 20 syllabi, 1 has the rule `\"cite\"`, and 1 of 20 is `5` percent. A hidden case is `share(C.SYLLABI, 2024, \"ban\")`, which should give `35`.",
            "`            if rule ___ ___:`",
        ],
        why="`rule == kind` compares the rule of each syllabus with the kind of this call. The check first shows two cases that both look for `\"cite\"`, so `rule == \"cite\"` gives the same there; but `share(C.SYLLABI, 2024, \"ban\")` should give `35`, not `20`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_thin_ideas():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Big ideas with too few lessons

        `thin_ideas(lessons, ideas, least)` gives the ideas, in the order of `ideas`, that fewer than `least` lessons cover. `lessons` is a list like `C.WEEK`, with a tuple `(title, idea)` for each lesson, `ideas` a list like `C.BIG_IDEAS`, and `least` a number. The first loop puts the idea of each lesson in the list `covered`. The second loop goes through `ideas`, and when the condition after `if` holds for an `idea`, `thin.append(idea)` adds it to the list `thin`. The method `count` of a list counts how often a value is in it, as in [Tests, plagiarism and AI detectors](/course/open/soc-assessment-and-detectors?lang=en). Replace the `...` with the condition.

        The check calls `thin_ideas(C.WEEK, C.BIG_IDEAS, 2)`, which should give `["representation and reasoning", "natural interaction"]`. Then `thin_ideas([("Maps", "representation and reasoning"), ("Maps again", "representation and reasoning")], ["learning", "representation and reasoning"], 2)`, which should give `["learning"]`. Then more cases, with other values of `least` among them.
        """),
        L.task("Make the `if` hold when fewer than `least` lessons in `covered` have the idea."),
    ])
    return


@app.cell(hide_code=True)
def exercise_thin_ideas():
    box_thin_ideas = L.code_box("thin_ideas", lines=10)
    box_thin_ideas
    return (box_thin_ideas,)


@app.cell(hide_code=True)
def check_thin_ideas(box_thin_ideas):
    result_thin_ideas = L.check("thin_ideas", box_thin_ideas.value)
    result_thin_ideas
    return (result_thin_ideas,)


@app.cell(hide_code=True)
def hints_thin_ideas():
    L.hints(
        "thin_ideas",
        [
            "The condition should be true when the idea is in `covered` fewer than `least` times. `covered.count(idea)` counts the lessons of the `idea`, and `<` asks whether one number is smaller than another. How do you put the two together?",
            "Check by hand for `C.WEEK`: `\"representation and reasoning\"` has no lesson and `\"natural interaction\"` one, both fewer than `2`; `\"perception\"` and `\"societal impact\"` have 2 each, and `\"learning\"` 3. A hidden case is `thin_ideas(C.WEEK, C.BIG_IDEAS, 1)`, which should give `[\"representation and reasoning\"]`.",
            "`        if covered.count(idea) ___ ___:`",
        ],
        why="`covered.count(idea) < least` keeps each idea with fewer lessons than the `least` of this call. The check first shows cases where `least` is `2` both times, so `covered.count(idea) < 2` gives the same there; but `thin_ideas(C.WEEK, C.BIG_IDEAS, 1)` should give `[\"representation and reasoning\"]`, not `[\"representation and reasoning\", \"natural interaction\"]`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_recall():
    mo.md(r"""
    ### Exercise 4. A case from practice

    A made-up secondary school bans all AI for homework and plans to enforce the ban with an AI detector. Its pupils get no lessons about AI.
    """)
    return


@app.cell(hide_code=True)
def choice_recall_cell():
    choice_recall = L.choice(
        "recall",
        question="Which plan fits the lesson best?",
        options={
            "keep": "Keep the ban and the detector, since a clear ban works best",
            "right": "Set rules per task, with disclosure where AI is allowed, and teach pupils what AI is and how to use it well",
            "free": "Drop all rules and let pupils use AI as they like",
            "cert": "Keep the ban, and have every pupil and teacher pass a test for a certificate, since the AI Act asks a school to prove the AI literacy of everyone in it",
        },
        correct="right",
        why={
            "right": "Right: bans tend not to persist and are hard to enforce, a detector flags innocent pupils, and lessons on AI help pupils judge it themselves. Why do rules per task fit better than one rule for everything?",
            "keep": "Bans tend not to persist, possibly because they are hard to enforce, and a detector flags innocent pupils, writers of a second language most of all. What could the school set instead of one ban?",
            "free": "Without rules, nobody knows when AI is fine and when it takes over the learning. What do schools that drop a ban often set in its place?",
            "cert": "Article 4 concerns the staff of a provider or deployer, asks for no certificate, and says nothing about pupils. What would help the pupils more?",
        },
    )
    choice_recall
    return (choice_recall,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Tests, plagiarism and AI detectors](/course/open/soc-assessment-and-detectors?lang=en), a detector could not settle who wrote a text; here, you saw what schools do instead: they teach AI literacy and set rules per task. In [The duty of AI literacy](/course/open/gov-ai-literacy-duty?lang=en), Article 4 asked organizations to support the AI literacy of their staff; a school is one of them, and its pupils need lessons of their own. By your `breaks`, 7 of the 20 made-up uses break the made-up policy, 3 on a banned task and 4 without the disclosure the rule asks for. By your `share`, the made-up syllabi that ask students to say how they used AI rise from 5 to 30 percent, in the direction of the 1 and 29 percent of Chirikov. By your `thin_ideas`, the made-up AI week has no lesson on representation and reasoning, and one on natural interaction. Next on the route of this domain comes *Information disorder: mis-, dis- and malinformation, and slop*: false and harmful information, and how generative AI makes more of it.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_recall, result_breaks, result_share, result_thin_ideas):
    L.wrap_up(result_breaks, result_share, result_thin_ideas, choice_recall)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
