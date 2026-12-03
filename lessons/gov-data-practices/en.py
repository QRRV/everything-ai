# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gov-data-practices. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("gov-data-practices", "en")
    C = L.checks   # overdue, misuses and affected, the datasets, uses and models of the city, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en) and [Where does this data come from?](/course/open/data-provenance?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_shadow():
    quick_shadow = L.choice(
        "quick-shadow",
        question="What is shadow AI?",
        options={
            "banned": "AI tools that an organization has banned",
            "right": "AI tools that teams use without the organization knowing about them or approving them",
            "abroad": "AI models that run on servers abroad",
            "all": "Every AI tool in an organization, approved or not, as long as it runs in the cloud and handles the data of customers, staff or suppliers",
        },
        correct="right",
        why={
            "right": "Right: like CVSorter in HR, a tool in use that the inventory missed. Every tool in use also takes in data: does the organization know which data, and for how long it keeps it?",
            "banned": "A banned tool is one the organization knows about. Which tools does an inventory miss? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "abroad": "Where a model runs is another question. Which tools does an inventory miss? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
            "all": "That would hold the approved tools too. Which tools does an inventory miss? See [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en).",
        },
    )
    quick_shadow
    return (quick_shadow,)


@app.cell(hide_code=True)
def quick_check_missing():
    quick_missing = L.choice(
        "quick-missing",
        question="With `FIELDS = [\"source\", \"collected\", \"license\", \"consent\", \"limits\"]`, what did `missing_fields({\"source\": \"a survey\", \"license\": \"\"})` give?",
        options={
            "empty": "`[\"license\"]`: the one field that is there but empty",
            "right": "`[\"collected\", \"license\", \"consent\", \"limits\"]`",
            "absent": "`[\"collected\", \"consent\", \"limits\"]`: the fields that are not in the datasheet at all, since an empty license is still there",
            "none": "`[]`",
        },
        correct="right",
        why={
            "right": "Right: three fields are not there at all, and the license is there but empty. A datasheet covers one dataset; how does an organization keep track of all its datasets at once?",
            "empty": "The empty license counts, and so do the fields that are not there at all. Which fields of `FIELDS` does the datasheet lack? See [Where does this data come from?](/course/open/data-provenance?lang=en).",
            "absent": "An empty field counts as missing as well. Which fields of `FIELDS` does the datasheet lack? See [Where does this data come from?](/course/open/data-provenance?lang=en).",
            "none": "Only the source is filled in. Which fields of `FIELDS` does the datasheet lack? See [Where does this data come from?](/course/open/data-provenance?lang=en).",
        },
    )
    quick_missing
    return (quick_missing,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Data piles up. One team records calls to improve its service, a second team finds the recordings handy for training a model, and years later nobody knows where a dataset came from, what it was collected for, or which models learned from it. Then a resident asks the organization to delete their data, or a regulator asks how a model was trained, and nobody can answer. In [Where does this data come from?](/course/open/data-provenance?lang=en), a datasheet described one dataset; in [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an inventory listed the AI tools of an organization. In this lesson, you keep an inventory of the datasets themselves, find the data that is kept too long, check each use against the purposes of its data, and follow deleted data into the models trained on it.

    **An everyday example.** A fridge with a label on each box, saying what is in it and the day it went in, makes it easy to throw out what is past its date. Without labels, everything stays until it smells, and nobody knows which meals were cooked with the old milk.
    """)
    return


@app.cell(hide_code=True)
def predict_alexa():
    guess_alexa = L.guess(
        "alexa",
        question="In 2023, the US Federal Trade Commission (FTC) and the Department of Justice charged Amazon over the voice recordings of children on its voice assistant Alexa. How long did Amazon keep those recordings by default? Answer before you read on.",
        options={
            "right": "Forever",
            "month": "30 days",
            "months": "18 months",
            "year": "One year, after which they were deleted automatically, unless a parent asked to keep them",
        },
        reveal="**Forever.** According to the FTC, \"Amazon programmed Alexa to keep kids' recordings forever\", and those recordings \"gave Amazon a valuable data set for training the Alexa algorithm\". When parents asked for deletion, Amazon deleted files in some databases and kept them in others. In July 2023, Amazon agreed to pay a civil penalty of 25 million US dollars, and the order makes it delete child profiles that have not been used for 18 months, and \"make disclosures to consumers relating to its retention and deletion practices\". Samuel Levine of the FTC: \"COPPA does not allow companies to keep children's data forever for any reason, and certainly not to train their algorithms.\" In Exercise 1, you find the datasets that a made-up city keeps too long.",
    )
    guess_alexa
    return (guess_alexa,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **A data inventory.** A data inventory is a list of the datasets an organization holds, with for each one where it comes from, under which terms it was collected, whether it holds personal data, who may use it, for which purposes, and how long it may be kept. It is the datasheet of [Where does this data come from?](/course/open/data-provenance?lang=en) for all datasets at once, with the uses next to it. The GDPR, the European law on personal data, asks for something close to it: under Article 30, an organization keeps a record of its processing activities, with among other things the purposes, the kinds of personal data, the recipients and, "where possible, the envisaged time limits for erasure of the different categories of data". Organizations with fewer than 250 employees are exempt, unless their processing is likely to be risky, is not occasional, or covers sensitive data.

        **Three principles.** Article 5 of the GDPR sets principles for all personal data. Purpose limitation: data is "collected for specified, explicit and legitimate purposes" and "not further processed in a manner that is incompatible with those purposes". Data minimization: data is "adequate, relevant and limited to what is necessary". Storage limitation: data is kept "for no longer than is necessary". Recital 39 adds: "time limits should be established by the controller for erasure or for a periodic review." Such a time limit is a retention period: how long an organization keeps a dataset before it deletes it, or checks whether it still needs it. Article 5(2) asks the organization to "be able to demonstrate compliance", and without an inventory, it cannot.

        **Data for AI.** For high-risk AI systems, Article 10 of the AI Act adds: "Training, validation and testing data sets shall be subject to data governance and management practices". Those practices cover, among other things, how the data was collected, where it comes from and, for personal data, "the original purpose of the data collection". After the Digital Omnibus, these rules apply to the high-risk systems of Annex III from 2 December 2027. A model learns from its data, and what it learned stays in its weights after the data itself is deleted: a dataset that has to go can take models with it.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **What the picture shows.** The picture is the made-up data inventory of CityVoice, the voice assistant for the service desk of a city, on day 900 since the project started. Each bar runs from the day a dataset was collected to the end of its retention period. Three datasets are kept too long: the calls, 800 days old with a retention period of 365 days, the chat logs and the test voices. The street names come from the open address register of the city and hold no personal data, so the city may keep them for ten years. A retention period belongs to a dataset, not to an organization: chat logs that only serve quality checks need less time than complaints that may end up in court.

        **The inventory in code.** `C.DATASETS` is a dict with a dict for each dataset, by name. Each of those has the keys `"source"` (where the data comes from), `"personal"` (`True` when it holds personal data), `"collected"` (the day it was collected), `"keep"` (the retention period, in days), `"teams"` (a set of the teams that may use it) and `"purposes"` (a set of its purposes). `C.TODAY` is `900`. `C.USES` is a list of tuples, each with a team, the name of a dataset and a purpose, such as `("voice team", "calls", "training")`. `C.MODELS` is a dict with, for each model, the set of datasets it was trained on. All of it is made up by the course, and day numbers stand in for dates.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **data inventory** | DAY-tuh IN-vun-tor-ee | a list of the datasets of an organization, with for each one its source, its terms, its personal data, who may use it, for what, and for how long | `C.DATASETS` |
        | **retention period** | rih-TEN-shun PEER-ee-ud | how long an organization keeps a dataset before it deletes it, or checks whether it still needs it | `C.DATASETS["calls"]["keep"]` |
        | `x not in s` | | `True` when `x` is not in `s`, the opposite of `x in s` | `"training" not in {"quality"}` gives `True` |
        | `a or b` | | `True` when at least one of `a` and `b` is `True` | `False or True` gives `True` |
        """),
        L.watch_out("This lesson is not legal advice. The GDPR and the AI Act are summarized here as the course read them on 3 December 2026; the dates of the AI Act may still move."),
        L.watch_out("The exception in Article 30 for organizations with fewer than 250 employees is narrow: it does not hold for processing that is likely to be risky, is not occasional, or covers sensitive data. The principles of Article 5 hold for every organization."),
        L.watch_out("Deleting a dataset does not delete what a model learned from it. Record which models were trained on which data, so that you know what to train again, or to delete, when data has to go."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To keep the data of an organization in order:

    1. List every dataset: where it comes from, under which terms, and whether it holds personal data.
    2. Write down the purposes of each dataset and the teams that may use it, and collect no more than those purposes need.
    3. Set a retention period for each dataset, and delete or review the dataset when the period ends.
    4. Check each use against the teams and the purposes of its dataset.
    5. Record which models were trained on which datasets, so that a deletion reaches the models as well.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    What is in `C.DATASETS`, and how old is each dataset? The cell shows what the inventory says about the calls, the age and the retention period of each dataset on day 900, the fourth use in `C.USES` taken apart into three names, and whether its purpose is among the purposes of its dataset. Run the cell.
    """)
    return


@app.cell
def example_inventory():
    calls = C.DATASETS["calls"]
    print(calls["source"], calls["personal"], calls["collected"], calls["keep"])
    print(sorted(calls["purposes"]))
    for name, entry in C.DATASETS.items():
        print(name, C.TODAY - entry["collected"], entry["keep"])
    team, name, purpose = C.USES[3]
    print(team, "|", name, "|", purpose)
    print(purpose in C.DATASETS[name]["purposes"])
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    The calls come from recorded calls to the service desk, hold personal data (`True`), were collected on day 100 and may be kept for 365 days, for `['quality', 'training']`. On day 900, the calls are 800 days old, the chat logs 200 and the test voices 100: each of the three is older than its retention period, while the transcripts (500 of 730 days), the complaints (400 of 1825) and the street names (900 of 3650) are within theirs. `team, name, purpose = C.USES[3]` takes the fourth use apart into three names: the service desk uses the chat logs for training. The last line gives `False`: the chat logs were collected for quality, not for training. In Exercise 1, `overdue` finds the datasets kept too long; in Exercise 2, `misuses` finds the uses that a dataset does not allow; in Exercise 3, `affected` finds the models trained on deleted data.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_overdue():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. Kept too long

        `overdue(datasets, today)` gives the names of the datasets in `datasets` that are kept longer than their retention periods on day `today`. `datasets` is a dict like `C.DATASETS`, and `today` the number of a day. `found` starts as an empty list, and the loop goes through `datasets.items()`, with the name of each dataset in `name` and its dict in `entry`; when the condition after `if` holds, `found.append(name)` adds the name. The age of a dataset is `today` minus the day it was collected. Replace the `...` with a condition: the age of the dataset, `today` minus `entry["collected"]`, is more than `entry["keep"]`.

        The check calls `overdue(C.DATASETS, 900)`, which should give `["calls", "chat logs", "test voices"]`. Then `overdue({"forms": {"collected": 0, "keep": 30}, "photos": {"collected": 50, "keep": 365}}, 100)`, which should give `["forms"]`. Then more cases, with day 1200, a dataset exactly as old as its retention period, and an empty dict among them.
        """),
        L.task("Make the condition hold when the age of the dataset is more than its retention period."),
    ])
    return


@app.cell(hide_code=True)
def exercise_overdue():
    box_overdue = L.code_box("overdue", lines=7)
    box_overdue
    return (box_overdue,)


@app.cell(hide_code=True)
def check_overdue(box_overdue):
    result_overdue = L.check("overdue", box_overdue.value)
    result_overdue
    return (result_overdue,)


@app.cell(hide_code=True)
def hints_overdue():
    L.hints(
        "overdue",
        [
            "`today - entry[\"collected\"]` is the age of a dataset in days, and `entry[\"keep\"]` its retention period. Which comparison asks whether the age is more than the retention period?",
            "Check by hand with `overdue(C.DATASETS, 900)`: the calls were collected on day 100, so on day 900 they are 800 days old, more than their 365 days. The transcripts are 500 days old, within 730, and the chat logs 200, more than 90. The complaints (400 of 1825) and the street names (900 of 3650) are within their periods, and the test voices are 100 days old, more than 30. So the check expects `[\"calls\", \"chat logs\", \"test voices\"]`.",
            "`        if today - entry[\"collected\"] ___ entry[\"keep\"]:`",
        ],
        why="`today - entry[\"collected\"] > entry[\"keep\"]` keeps the datasets that are older than their retention periods. The check first shows cases in which no dataset is exactly as old as its retention period, so a function with `>=` only goes wrong in the other cases, such as `overdue({\"forms\": {\"collected\": 10, \"keep\": 90}}, 100)`, where the forms are on the last day of their 90 days.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_misuses():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Used for something else

        `misuses(uses, datasets)` gives the uses in `uses` that a dataset does not allow: by a team that is not among the teams of the dataset, or for a purpose that is not among its purposes. `uses` is a list like `C.USES`, and `datasets` a dict like `C.DATASETS`. The loop goes through `uses`, with each tuple taken apart into `team`, `name` and `purpose`; `entry = datasets[name]` is the dict of the dataset, and when the condition holds, `found.append((team, name, purpose))` adds the use to `found`. Replace the `...` with a condition: `team` is not in `entry["teams"]`, or `purpose` is not in `entry["purposes"]`.

        The check calls `misuses(C.USES, C.DATASETS)`, which should give `[("service desk", "chat logs", "training"), ("voice team", "test voices", "training")]`. Then `misuses([("ads", "photos", "marketing"), ("ads", "photos", "research")], {"photos": {"teams": {"ads"}, "purposes": {"marketing"}}})`, which should give `[("ads", "photos", "research")]`. Then more cases, with teams that may not use a dataset, an empty list, and uses that break both rules among them.
        """),
        L.task("Make the condition hold when the team or the purpose is missing from the dataset."),
    ])
    return


@app.cell(hide_code=True)
def exercise_misuses():
    box_misuses = L.code_box("misuses", lines=8)
    box_misuses
    return (box_misuses,)


@app.cell(hide_code=True)
def check_misuses(box_misuses):
    result_misuses = L.check("misuses", box_misuses.value)
    result_misuses
    return (result_misuses,)


@app.cell(hide_code=True)
def hints_misuses():
    L.hints(
        "misuses",
        [
            "`team not in entry[\"teams\"]` asks whether the team is missing from the teams of the dataset, and `purpose not in entry[\"purposes\"]` whether the purpose is missing from its purposes. Which word joins the two, so that one breach is enough?",
            "Check by hand with `misuses(C.USES, C.DATASETS)`: every team in `C.USES` may use its dataset. The service desk uses the chat logs for training, while the chat logs are for quality only, and the voice team uses the test voices for training, while they are for testing only. The other seven uses are allowed. So the check expects `[(\"service desk\", \"chat logs\", \"training\"), (\"voice team\", \"test voices\", \"training\")]`.",
            "`        if team not in entry[\"teams\"] ___ purpose not in entry[\"purposes\"]:`",
        ],
        why="`team not in entry[\"teams\"] or purpose not in entry[\"purposes\"]` holds as soon as one of the two rules is broken. The check first shows cases in which every team may use its dataset, so a function that only checks the purposes goes wrong only in the other cases, such as `misuses([(\"marketing\", \"calls\", \"quality\"), (\"voice team\", \"chat logs\", \"quality\")], C.DATASETS)`, where two teams use data they may not use.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_affected():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. What goes with the data

        When the city deletes a dataset, the models trained on it still carry what they learned from it. `affected(models, removed)` gives the names of the models in `models` that were trained on at least one dataset in `removed`. `models` is a dict like `C.MODELS`, and `removed` a set of names of datasets. `found` starts as an empty `set()`, and the loop goes through `models.items()`, with the name of each model in `model` and its set of datasets in `data`; when the condition holds, `found.add(model)` adds the model. `data & removed` is the set of the datasets in both sets. Replace the `...` with a condition: `data` and `removed` have at least one dataset in common.

        The check calls `affected(C.MODELS, {"calls"})`, which should give `{"CityVoice 1", "CityVoice 2"}`. Then `affected(C.MODELS, {"test voices"})`, which should give `{"voice check"}`. Then more cases, with two removed datasets, an empty set, and the street names among them.
        """),
        L.task("Make the condition hold when the model was trained on at least one removed dataset."),
    ])
    return


@app.cell(hide_code=True)
def exercise_affected():
    box_affected = L.code_box("affected", lines=7)
    box_affected
    return (box_affected,)


@app.cell(hide_code=True)
def check_affected(box_affected):
    result_affected = L.check("affected", box_affected.value)
    result_affected
    return (result_affected,)


@app.cell(hide_code=True)
def hints_affected():
    L.hints(
        "affected",
        [
            "`data & removed` is the set of the removed datasets that the model was trained on, and `len` gives how many there are. Which comparison of that number says that the model was trained on at least one of them?",
            "Check by hand with `affected(C.MODELS, {\"calls\"})`: CityVoice 1 and CityVoice 2 were trained on the calls, the router on the chat logs and the street names, the summarizer on the complaints and the transcripts, and the voice check on the test voices. So the check expects `{\"CityVoice 1\", \"CityVoice 2\"}`.",
            "`        if len(data & removed) ___:`",
        ],
        why="`len(data & removed) > 0` holds for each model that shares at least one dataset with `removed`. The check first shows cases in which one dataset is removed, so a function with `== 1` only goes wrong in the other cases, such as `affected(C.MODELS, {\"calls\", \"transcripts\"})`, where CityVoice 2 was trained on both.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_everalbum():
    mo.md(r"""
    ### Exercise 4. A case from practice

    In May 2021, the FTC settled a case with Everalbum, the maker of a photo app. Everalbum had switched on face recognition for most of its users without asking them, and it had kept the photos and videos of users who deactivated their accounts, against its own promises.
    """)
    return


@app.cell(hide_code=True)
def choice_everalbum_cell():
    choice_everalbum = L.choice(
        "everalbum",
        question="Besides those photos and videos, what did the order make Everalbum delete?",
        options={
            "fine": "Nothing else: Everalbum paid a fine instead",
            "right": "The models and algorithms it had developed with the photos and videos of its users",
            "app": "The whole app, from every app store",
            "all": "Every photo and video of every user, of the users who still used the app as well, together with every backup made since the app started",
        },
        correct="right",
        why={
            "right": "Right: the order requires Everalbum to delete \"the models and algorithms it developed by using the photos and videos uploaded by its users\". Deleting the photos alone would have left what the models learned from them. Not legal advice. Which models would your `affected` give if the photos were a dataset of the city?",
            "fine": "The order went further than money. If data was kept against a promise, what about the things built with it?",
            "app": "The app could stay. What had Everalbum built with the photos it should not have kept?",
            "all": "The order was about the photos of the users who deactivated their accounts, and what was built with them. What had Everalbum built with those photos?",
        },
    )
    choice_everalbum
    return (choice_everalbum,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Governing AI in an organization: roles, policies and three lines](/course/open/gov-ai-in-organizations?lang=en), an inventory of AI tools showed what an organization uses; here, an inventory of datasets showed what it holds, for what, and until when. In [Where does this data come from?](/course/open/data-provenance?lang=en), a datasheet described one dataset; the inventory adds who may use each dataset, and for how long. By your `overdue`, three datasets in the made-up inventory of CityVoice are kept too long on day 900: the calls, the chat logs and the test voices. By your `misuses`, two uses break purpose limitation: the service desk trains on chat logs, and the voice team trains on test voices. By your `affected`, deleting the three overdue datasets reaches four of the five models, which have to be trained again or deleted. The cases of the FTC against Amazon and Everalbum show the same chain in practice. Next on the route of this domain comes *Safety culture: organizations that rarely fail*: rules and inventories work best where people report problems without fear.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_everalbum, result_affected, result_misuses, result_overdue):
    L.wrap_up(result_overdue, result_misuses, result_affected, choice_everalbum)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
