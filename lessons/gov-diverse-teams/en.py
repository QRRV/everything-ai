# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-diverse-teams. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-diverse-teams", "en")
    C = L.checks   # shares, short and leads, the teams, the residents, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en) and [One number per group: groupby](/course/open/data-groupby?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_conflicts():
    quick_conflicts = L.choice(
        "quick-conflicts",
        question="What did `conflicts(C.ROLES)` give for the made-up organization?",
        options={
            "audit": "`{\"internal audit\"}`: the team that works in the third line",
            "right": "`{\"AI policy team\"}`: the only team in the third line with another line next to it",
            "empty": "`set()`",
            "all": "`{\"AI policy team\", \"data science\"}`: every team that works in more than one line, whatever the lines are",
        },
        correct="right",
        why={
            "right": "Right: the AI policy team works in the second and the third line, so it would audit work it helps to shape. The roles are sorted now, but who are the people in them?",
            "audit": "Internal audit works in the third line alone, so its independence holds. Which team mixes the third line with another line? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "empty": "One team does mix the third line with another line. Which one? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "all": "Data science works in two lines, but both are roles of management, and the model allows that. Which team works in the third line and in another line? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_conflicts
    return (quick_conflicts,)


@app.cell(hide_code=True)
def quick_check_size():
    quick_size = L.choice(
        "quick-size",
        question="`df` is the table of penguins. What does `df.groupby(\"island\").size()` give?",
        options={
            "mean": "The mean of every column, for each island",
            "right": "For each island, the number of rows: how many penguins of the table were found there",
            "count": "The number 3: how many islands there are",
            "values": "For each island and each column, the number of values that are not missing, so a column with gaps gets a lower count",
        },
        correct="right",
        why={
            "right": "Right: `.size()` counts the rows in each group. How would you turn the count of each group into a share of the whole table?",
            "mean": "That would take `.mean()`. Which method counts the rows of each group? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "count": "`.size()` gives one number for each group, not the number of groups. How many numbers does it give? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
            "values": "That is what `.count()` does. What does `.size()` count? See [One number per group: groupby](/course/open/data-groupby?lang=en).",
        },
    )
    quick_size
    return (quick_size,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), roles and lines said who does what. But who are the people in those roles? A team notices the problems that its own members run into, and can miss the others. In April 2019, a report of the AI Now Institute found that "only 18% of authors at leading AI conferences are women", and it tied the lack of diversity in the AI field to the bias in AI systems: "These are two manifestations of the same problem, and they must be addressed together." In this lesson, you compare the share of each group in a team with the people it builds for, find the groups the team misses, and look at who decides. The groupby of [One number per group: groupby](/course/open/data-groupby?lang=en) does the counting.

    **An everyday example.** Architects who all climb stairs with ease may draw an entrance with steps only. Someone who uses a wheelchair sees the missing ramp at once. Nobody in the first team meant to keep anyone out; the problem just never came up in the room.
    """)
    return


@app.cell(hide_code=True)
def predict_hires():
    guess_hires = L.guess(
        "hires",
        question="In August 2026, LinkedIn published data on new hires in the US. What share of the new hires for AI roles in 2025 do you think went to women? Answer before you read on.",
        options={
            "right": "About a quarter: 26%",
            "tenth": "About 10%",
            "half": "About half",
            "most": "More than half: AI roles are so new that the old gaps of the tech sector did not carry over to them",
        },
        reveal="**About a quarter.** In the LinkedIn data for the US, \"Men landed 74%, and women 26%, of the new hires for AI roles in 2025.\" In the other occupations, women were about half of the new hires. In the roles of member of technical staff, which build the models, \"82% of new hires to these roles went to men in 2025.\" The data annotators, who label data for the models at a much lower pay, were about half men and half women. In Exercise 3, you see who decides in a made-up team.",
    )
    guess_hires
    return (guess_hires,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Who builds AI.** In April 2019, the AI Now Institute published Discriminating Systems: Gender, Race, and Power in AI. It counted that "women comprise only 15% of AI research staff at Facebook and 10% at Google.", and that Black workers made up only 2.5% of the workforce of Google, and 4% at Facebook and at Microsoft. The report added: "The diversity problem is not just about women." Newer numbers point the same way. In the AI Index Report 2024 of Stanford, 22.1% of the new PhD graduates in computer science in North America in 2022 were women. In the LinkedIn data, women got 26% of the new US hires for AI roles in 2025, and the gap was widest in the roles that build the models. In the words of Sarah Steinberg of LinkedIn, women take part in the AI economy, "but not in the roles most likely to drive long-term economic mobility, leadership, and decision-making power." Each of these numbers covers a few companies, one region or the users of one platform, not the whole world.

        **Team diversity.** Team diversity is how much the people of a team differ, in demographics, disciplines, experience, expertise and backgrounds. The AI Risk Management Framework of the US National Institute of Standards and Technology (NIST), version 1.0 of 26 January 2023, has a category GOVERN 3: "Workforce diversity, equity, inclusion, and accessibility processes are prioritized" when an organization maps, measures and manages the risks of AI. Its first step, `GOVERN 3.1`, reads: "Decision-making related to mapping, measuring, and managing AI risks throughout the lifecycle is informed by a diverse team", with as examples "(e.g., diversity of demographics, disciplines, experience, expertise, and backgrounds)." `MAP 1.2` asks for teams from several disciplines: "Opportunities for interdisciplinary collaboration are prioritized." Diversity is about who people are, and just as much about what they know: a team of software engineers alone can miss what a lawyer, a designer or a nurse would see.

        **What rules ask.** In the EU, Article 95 of the AI Act encourages voluntary codes of conduct. Such a code can cover "inclusive and diverse development teams", and the participation of the people a system affects; recital 165 names the "diversity of the development teams, including gender balance." A code of conduct is voluntary: the AI Act makes no team diverse by law. In the US, America's AI Action Plan of 23 July 2025 asked NIST to revise the framework, and to take out its references to misinformation, to diversity, equity and inclusion, and to climate change. NIST writes: "The AI RMF 1.0 is being updated. A revised version is in progress." When the course checked on 3 December 2026, version 1.0, with GOVERN 3, was still the published framework. The same idea, a team that sees more of a problem, meets different politics in different places.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the numbers say, and what they leave out.** The picture compares the made-up team of twelve that builds CityVoice, a voice assistant for the service desk of a city, with the adult residents of that city. Three things stand out. First, nobody in the team is 65 or older, while a quarter of the residents are: if CityVoice misunderstands older voices, nobody in the team may notice before it is in use. `groupby` lists only the groups that occur, so such a gap stays out of sight until you go through the groups of the population. Second, in a team of twelve, one person is about 8 percentage points: a small team cannot mirror a city, and one nonbinary member makes a share of 0.08 against 0.01 in the city. Third, a count says nothing about who decides, or about who is heard: three of the twelve are leads.

        **The team in code.** `C.TEAM` is a table with one row for each of the twelve people in the team of CityVoice, and four columns: `"gender"`, `"age"` (an age group, such as `"30-49"`), `"field"` (such as `"software"`) and `"role"` (`"lead"` or `"member"`). `C.POPULATION` is a dict with, for `"gender"` and for `"age"`, a dict with the share of each group among the residents, such as `{"woman": 0.5, "man": 0.49, "nonbinary": 0.01}`. `C.SHARES` holds the shares of `C.TEAM` per column as dicts, worked out by the course. `C.OTHER` is a second team of eight, with two advisors besides its leads and members; the check uses it. All of it is made up by the course.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **team diversity** | TEEM dy-VUR-sih-tee | how much the people of a team differ, in demographics, disciplines, experience, expertise and backgrounds | `C.TEAM` |
        | `d.get(key, default)` | | the value under `key` in the dict `d`, or `default` when `d` has no such key; a Series has `.get` as well | `{"a": 0.5}.get("b", 0)` gives `0` |
        """),
        L.watch_out("This lesson is not legal advice. Article 95 of the AI Act and the NIST framework ask for diverse teams without making them a duty, as the course read them on 3 December 2026; NIST was revising its framework at the time."),
        L.watch_out("Data on the gender, the age, the origin or a disability of the people in a team is personal data, and some of it is sensitive under the GDPR, such as data on ethnic origin or health. Asking for it takes care, and people must be free not to answer; a count then needs a group for them as well."),
        L.watch_out("A team that matches the population does not replace the people a system is for: test with them, and ask them. Article 95 names the participation of the people a system affects next to diverse teams."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To look at the diversity of a team that builds an AI system:

    1. Decide whom the system is for, and find the share of each group among those people.
    2. Count the people of the team per group, and divide by the size of the team. Give people who prefer not to say a group of their own.
    3. Go through the groups of the population, not those of the team: a group that nobody in the team belongs to has a share of 0.
    4. Look at who decides: count the leads per group as well.
    5. Act on a gap that matters: with new people, with other disciplines, or with tests and conversations with the people the system is for.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in `C.TEAM` and `C.POPULATION`, and what does `.get` do? The cell shows the first three rows of `C.TEAM` and how many rows it has, the count of each field, the shares of the age groups among the residents, and what `.get` gives for a key that a dict has and for one it does not have. Run the cell.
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
    The first three rows are men, two of 30 to 49 and one of 50 to 64, and all three are leads; `len(C.TEAM)` gives `12`. Six of the twelve work in software, four in data and two in design: nobody in the team works in law, or at the service desk that CityVoice is for. Among the residents, the age groups have the shares `{'under 30': 0.18, '30-49': 0.32, '50-64': 0.25, '65+': 0.25}`. `scores.get("a", 0)` gives `1`, the value under `"a"`, and `scores.get("b", 0)` gives `0`, since `scores` has no key `"b"`. In Exercise 1, `shares` gives the share of each group in a team; in Exercise 2, `short` gives the groups whose share in the team is lower than among the residents; in Exercise 3, `leads` counts the leads per group.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_shares():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Shares per group

        `shares(team, column)` gives the share of `team` in each group of the column `column`: the count of each group, divided by the number of people in the team. `team` is a table like `C.TEAM`, and `column` the name of a column, such as `"gender"`. Replace the `...` with the count of each group in `column`, divided by the number of rows of `team`. The check shows shares rounded to two decimals.

        The check calls `shares(C.TEAM, "gender")`, which should give `{"man": 0.67, "nonbinary": 0.08, "woman": 0.25}`. Then `shares(C.TEAM, "age")`, which should give `{"30-49": 0.42, "50-64": 0.17, "under 30": 0.42}`. Then more cases, with the team of eight in `C.OTHER`, the column `"role"`, and the first four rows of `C.TEAM` among them.
        """),
        L.task("Give back the count of each group, divided by the number of rows of `team`."),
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
            "`team.groupby(column).size()` counts the rows of each group, and `len` of a table gives its number of rows. Which of the two do you divide by the other?",
            "Check by hand with `shares(C.TEAM, \"gender\")`: the team has 8 men, 3 women and 1 nonbinary person, 12 people in all. 8 / 12 is about 0.67, 3 / 12 is 0.25, and 1 / 12 is about 0.08. So the check expects `{\"man\": 0.67, \"nonbinary\": 0.08, \"woman\": 0.25}`.",
            "`    return team.groupby(column).size() / ___`",
        ],
        why="`team.groupby(column).size() / len(team)` divides the count of each group by the size of the team. The check first shows cases in which the team has twelve people, so a function that divides by 12 only goes wrong in the other cases, such as `shares(C.OTHER, \"gender\")`, where the team has eight people.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_short():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Groups the team misses

        `short(share, population)` gives the groups of `population` whose share in the team is lower than in the population. `share` is a dict with the share of each group in the team, like `C.SHARES["age"]`, and `population` a dict with the share of each group in the population, like `C.POPULATION["age"]`. `found` starts as an empty list, and the loop goes through the groups of `population`, one `group` at a time; when the condition after `if` holds, `found.append(group)` adds the group. A group that nobody in the team belongs to is missing from `share`: its share is 0. Replace the `...` with a condition: the share of `group` in `share`, or 0 when `share` does not have it, is lower than `population[group]`.

        The check calls `short(C.SHARES["gender"], C.POPULATION["gender"])`, which should give `["woman"]`. Then `short({"data": 0.25, "software": 0.75}, {"data": 0.5, "software": 0.5})`, which should give `["data"]`. Then more cases, with the age groups of `C.TEAM`, a group that nobody in the team belongs to, and an empty dict among them.
        """),
        L.task("Make the condition hold when the share of `group` in the team, or 0, is lower than in `population`."),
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
            "`.get` on `share` gives the share of `group`, or the default you give it when nobody in the team belongs to the group. Which default stands for nobody, and which comparison asks whether that share is lower than `population[group]`?",
            "Check by hand with `short(C.SHARES[\"age\"], C.POPULATION[\"age\"])`: under 30 has 0.42 in the team against 0.18, and 30-49 has 0.42 against 0.32, so neither is short. 50-64 has 0.17 against 0.25, and 65+ is missing from `share`, so 0 against 0.25: both are short. So the check expects `[\"50-64\", \"65+\"]`.",
            "`        if share.get(group, ___) < population[group]:`",
        ],
        why="`share.get(group, 0) < population[group]` takes 0 for a group that is missing from `share`. The check first shows cases in which every group of the population is in the team, so a function that skips the groups missing from `share` only goes wrong in the other cases, such as `short(C.SHARES[\"age\"], C.POPULATION[\"age\"])`, where nobody in the team is 65 or older.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_leads():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Who decides

        `leads(team, column)` counts the leads of `team` per group of the column `column`. `team` is a table like `C.TEAM`, and `column` the name of a column, such as `"gender"`. `deciders` should hold the rows of `team` whose `"role"` is `"lead"`: a condition on a column between the square brackets of `team[...]` keeps the rows where it holds. The last line counts the rows of `deciders` per group with `deciders.groupby(column).size()`. Replace the `...` with the condition: the column `"role"` of `team` is `"lead"`.

        The check calls `leads(C.TEAM, "gender")`, which should give `{"man": 3}`. Then `leads(C.TEAM, "age")`, which should give `{"30-49": 2, "50-64": 1}`. Then more cases, with the advisors of `C.OTHER`, a team without leads, and the column `"field"` among them.
        """),
        L.task("Keep the rows of `team` whose `\"role\"` is `\"lead\"`."),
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
            "`team[\"role\"]` is the column with the role of each person, and `deciders` keeps the rows of `team` where the condition holds. Which comparison asks whether a value is the same as `\"lead\"`?",
            "Check by hand with `leads(C.TEAM, \"gender\")`: the first three rows of `C.TEAM` are the leads, and all three are men; the nine members do not count. So the check expects `{\"man\": 3}`.",
            "`    deciders = team[team[\"role\"] ___ \"lead\"]`",
        ],
        why="`team[\"role\"] == \"lead\"` keeps only the leads. The check first shows cases in which everyone is a lead or a member, so a function with `team[\"role\"] != \"member\"` only goes wrong in the other cases, such as `leads(C.OTHER, \"gender\")`, where the two advisors would count as leads.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_duty():
    mo.md(r"""
    ### Exercise 4. A duty or a choice

    The AI Act sets duties for the providers of AI systems, from the bans to the rules for high-risk systems. Article 95 is about codes of conduct.
    """)
    return


@app.cell(hide_code=True)
def choice_duty_cell():
    choice_duty = L.choice(
        "duty",
        question="Does the AI Act require companies to build AI with diverse development teams?",
        options={
            "report": "Yes: every provider of a high-risk AI system has to report the makeup of its team to a national authority",
            "right": "No: it encourages voluntary codes of conduct, which can cover diverse teams",
            "match": "Yes: each team has to match the population of the EU",
            "silent": "No: the AI Act says nothing about the people who build AI",
        },
        correct="right",
        why={
            "right": "Right: under Article 95, codes of conduct for the voluntary application of requirements can cover \"inclusive and diverse development teams\" and the participation of the people a system affects. Not legal advice. Why might a lawmaker leave this to voluntary codes?",
            "report": "The AI Act has no such duty. Where in the AI Act do diverse teams come up, and how binding is that part?",
            "match": "No law makes a team match a population. Where in the AI Act do diverse teams come up, and how binding is that part?",
            "silent": "The AI Act does mention them, in Article 95 and in recital 165, but as something for voluntary codes of conduct. What does a voluntary code ask, and what does it leave open?",
        },
    )
    choice_duty
    return (choice_duty,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), roles and lines said who does what; here, you looked at the people who fill those roles. [One number per group: groupby](/course/open/data-groupby?lang=en) did the counting, and its warning holds here too: a share that rests on one person says little. By your `shares`, two thirds of the made-up team of CityVoice are men and a quarter are women, against about half and half among the residents. By your `short`, women are short in the team, and so are the residents of 50 to 64 and of 65 or older; nobody in the team is 65 or older, while a quarter of the residents are. By your `leads`, all three leads are men between 30 and 64. Numbers like these do not prove that CityVoice will fail its older residents, but they show where to look, and whom to ask. Next on the route of this domain comes *Responsible data practices in an organization*: what an organization knows about its data matters as much as who builds with it.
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
