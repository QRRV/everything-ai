# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson law-tdm-exceptions. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("law-tdm-exceptions", "en")
    C = L.checks   # allowed, blocked and may_mine, the robots.txt, the crawlers, the pages, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions, about [Fair use in the US, and output that copies](/course/open/law-fair-use?lang=en) and [Using code from modules](/course/open/py-imports?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_kadrey():
    quick_kadrey = L.choice(
        "quick-kadrey",
        question="In Kadrey v. Meta, Judge Vince Chhabria found on 25 June 2025 that training Llama on books was fair use. Which factor did the judge call the most important?",
        options={
            "bought": "Whether Meta bought the books",
            "right": "The effect of the use on the market for the books",
            "amount": "How much of each book was used",
            "nature": "Whether the books were novels or nonfiction, since the law protects creative works more than works of facts",
        },
        correct="right",
        why={
            "right": "Right: the judge wrote that Judge Alsup was \"blowing off the most important factor in the fair use analysis\", the effect on the market, and the authors brought no evidence of harm to it. How does the EU decide about training?",
            "bought": "Meta downloaded the books from shadow libraries, and still won on training. Which factor did the judge weigh most? See [Fair use in the US, and output that copies](/course/open/law-fair-use?lang=en).",
            "amount": "Meta trained on whole books, and the judge still found fair use. Which factor did the judge call the most important? See [Fair use in the US, and output that copies](/course/open/law-fair-use?lang=en).",
            "nature": "The nature of the work is the second factor, and the judge put another one first. Which one? See [Fair use in the US, and output that copies](/course/open/law-fair-use?lang=en).",
        },
    )
    quick_kadrey
    return (quick_kadrey,)


@app.cell(hide_code=True)
def quick_check_import():
    quick_import = L.choice(
        "quick-import",
        question="What does this program show?\n\n```python\nfrom math import sqrt\nprint(sqrt(16) + 1)\n```",
        options={
            "five": "5",
            "error": "An error: `sqrt` needs `math.` in front of it, even after `from math import sqrt`",
            "seventeen": "17.0: the 1 is added before the root",
            "right": "5.0",
        },
        correct="right",
        why={
            "right": "Right: `from math import sqrt` brings in the name `sqrt` itself, and `sqrt(16)` gives the float `4.0`, so the sum is `5.0`. In this lesson, `import urllib.robotparser` brings in a module that lives in a package: how do you reach a name in it?",
            "five": "`sqrt` gives a float, even for 16. What does `4.0 + 1` give? See [Using code from modules](/course/open/py-imports?lang=en).",
            "error": "After `from math import sqrt`, the name `sqrt` works on its own; only after `import math` does it need `math.` in front. What does `sqrt(16) + 1` give? See [Using code from modules](/course/open/py-imports?lang=en).",
            "seventeen": "Python works out `sqrt(16)` first, and adds 1 after. What does `4.0 + 1` give? See [Using code from modules](/course/open/py-imports?lang=en).",
        },
    )
    quick_import
    return (quick_import,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    In [Fair use in the US, and output that copies](/course/open/law-fair-use?lang=en), two US judges weighed four factors to decide whether training on books was fair use. EU law works another way: it has two exceptions for text and data mining, written in 2019, and rightholders can opt out of one of them, for content online in a machine-readable way, such as rules in robots.txt, the file in which a website tells crawlers what they may fetch. Since 2 August 2025, the AI Act asks the providers of general-purpose AI models to respect those opt-outs. In this lesson, you read a robots.txt with Python, as a crawler does, list the crawlers that a page shuts out, and write the rule that says when the exceptions allow mining.

    **An everyday example.** A sign on a front door that asks for no flyers does not lock the letterbox: anyone can still push a flyer through. But whoever does so knows that the owner said no, and a sign that names only one company leaves the others free to deliver.
    """)
    return


@app.cell(hide_code=True)
def predict_crisis():
    guess_crisis = L.guess(
        "crisis",
        question="Researchers checked the robots.txt files and terms of service of 14,000 web domains. C4 is a large collection of web text used to train language models. In one year, from 2023 to 2024, how many of the most actively maintained, critical sources of C4 became fully restricted? Answer before you read on.",
        options={
            "few": "Under 1%",
            "five": "About 5%",
            "right": "28% or more",
            "all": "Almost all of them, since every news site in the collection shut out every AI crawler that year",
        },
        reveal="**28% or more.** In *Consent in Crisis: The Rapid Decline of the AI Data Commons* (2024), Shayne Longpre and colleagues found that in a single year, new restrictions made about 5% of all tokens in C4, and 28% or more of its most actively maintained, critical sources, fully restricted. Through terms of service, 45% of C4 was restricted. A robots.txt only works when a crawler reads and follows it, and an opt-out in robots.txt names crawlers one by one.",
    )
    guess_crisis
    return (guess_crisis,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two exceptions.** Text and data mining is the automatic analysis of large amounts of text and data to find patterns. The EU's copyright directive of 2019, Directive (EU) 2019/790, has two exceptions for it. Article 3 is for research organizations and cultural heritage institutions, such as universities, libraries and archives: they may mine works that they have lawful access to, for scientific research, and an opt-out cannot take that away, nor can a contract. Article 4 is for everyone else, companies included: anyone with lawful access may mine, unless the rightholder reserved the right in an appropriate manner, for content online in a machine-readable way; the copies may be kept as long as the mining needs them. Lawful access means that you may read the work, for free on the web or through a subscription, and not through a pirated copy. The Netherlands put both exceptions into its Auteurswet, as article 15n and article 15o, by an act of 16 December 2020. The picture shows the two exceptions, the ways to opt out, and what the AI Act asks.
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        **Training and answers.** Is training a model text and data mining? On 3 November 2026, Advocate General Szpunar advised the Court of Justice of the EU, in Like Company v. Google, a case from a Hungarian court about Gemini, that copies made to train a language model are, as a rule, covered by article 4 when its conditions are met. Answers that a chatbot builds by retrieving articles are another matter: the exception does not cover them. An opinion of an Advocate General does not bind the Court, and the sources that the course read report no judgment yet. In Kneschke v. LAION, the Higher Regional Court of Hamburg held on 10 December 2025 that a reservation of rights in natural language was not machine-readable enough for that download. The KVAN, a Dutch association for archives, wrote in April 2026 that the rulings so far come from lower courts, without broad agreement.
        """),
        mo.md(r"""
        **Opting out with robots.txt.** A robots.txt sits at the root of a website, at `/robots.txt`, and holds groups of rules. Each group starts with `User-agent:` lines that name crawlers, and its `Disallow:` and `Allow:` lines give the start of the paths that those crawlers may not, or may, fetch. RFC 9309, the standard of September 2022, says that a crawler follows the group that names it, and the group `*` only when no group names it; within a group, the most specific rule, the longest path that fits, wins. The standard says too: "These rules are not a form of access authorization." A crawler that ignores the file can still fetch the pages. So an opt-out names crawlers one by one: GPTBot collects data for the training of OpenAI, CCBot crawls for Common Crawl, ClaudeBot collects data for the training of Anthropic, and Googlebot crawls for Google Search. Google-Extended is a name without a crawler of its own: a site that shuts it out stays in Google Search, but tells Google not to train Gemini on its pages. As the KVAN puts it, an opt-out for ChatGPT is not an opt-out for Anthropic. Besides robots.txt, TDMRep, a protocol of a W3C community group, reserves the mining of single files.
        """),
        mo.md(r"""
        **The AI Act.** Since 2 August 2025, article 53 of the AI Act asks the providers of general-purpose AI models for "a policy to comply with Union law on copyright and related rights", which finds and respects opt-outs "including through state-of-the-art technologies", and for a public summary of the content used for training, on a template of the AI Office. For data from the web, that summary names the crawlers, the period of collection and the top 10% of the domains. The AI Office can enforce these duties from 2 August 2026. In the Code of Practice of 10 July 2025, the providers who sign it commit to crawlers that read and follow robots.txt as RFC 9309 describes it, not to get around paywalls, and to leave out websites that courts or authorities found to infringe copyright again and again. From 1 December 2025 to 23 January 2026, the European Commission asked which other opt-out protocols should count.
        """),
        mo.md(r"""
        **robots.txt in Python.** `import urllib.robotparser` brings in the module `robotparser` from the package `urllib`, which comes with Python. `urllib.robotparser.RobotFileParser()` makes a parser. Its method `.parse(lines)` reads a robots.txt as a list of lines, and `text.splitlines()` cuts a text into that list. Then `.can_fetch(name, path)` gives `True` when the crawler with that name may fetch the page at that path, and `False` when it may not. `C.ROBOTS` is the robots.txt of a news site made up by the course, `C.AGENTS` holds five real crawler names, and `C.PAGES` four pages of the site.
        """),
        mo.md(r"""
        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **robots.txt** | ROH-bots dot T-X-T | a text file on a website that tells crawlers which pages they may visit; following it is a convention, not a technical barrier | `allowed(robots, agent, page)` |
        """),
        L.watch_out("This lesson is not legal advice. It follows the sources as they stood on 2 December 2026. The opinion of an Advocate General does not bind the Court of Justice, and the rulings so far come from lower courts. For the AI Act, the course read its text on a site not run by the EU, and the pages of the European Commission."),
        L.watch_out("A robots.txt asks; it does not lock. A crawler that ignores it can still fetch the pages, and an opt-out in robots.txt covers only the crawlers that it names, or all of them with the group `*`. The exceptions cover the copies made to mine, not what a model gives back later."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To check whether you may mine a website in the EU, as the course simplifies it:

    1. Do you have lawful access, for free on the web or through a subscription, and not through a pirated copy or a paywall you got around?
    2. Are you a research organization or a cultural heritage institution that mines for scientific research? Then article 3 allows it, opt-out or not.
    3. If not, did the rightholder opt out? Read the robots.txt for the name of your crawler, and look for other machine-readable signals, such as TDMRep.
    4. Keep the copies only as long as the mining needs them.
    5. Are you a provider of a general-purpose AI model? Then the AI Act asks for a copyright policy that respects opt-outs, and a public summary of the training content.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    `C.ROBOTS` is the robots.txt of the news site. The cell brings in the module, makes a parser and lets it read `C.ROBOTS`, shows the first three lines and the number of lines, asks whether CCBot and ClaudeBot may fetch /news/today, and shows the five crawlers. Run the cell.
    """)
    return


@app.cell
def example_tdm():
    import urllib.robotparser

    _parser = urllib.robotparser.RobotFileParser()
    _parser.parse(C.ROBOTS.splitlines())
    print(C.ROBOTS.splitlines()[:3], len(C.ROBOTS.splitlines()))
    print(_parser.can_fetch("CCBot", "/news/today"))
    print(_parser.can_fetch("ClaudeBot", "/news/today"))
    print(C.AGENTS)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    `C.ROBOTS.splitlines()` gives a list of `11` lines, starting with a comment, which the parser skips, and `User-agent: GPTBot`. `_parser.can_fetch("CCBot", "/news/today")` gives `False`: the first group names CCBot and holds `Disallow: /`, and `/` is the start of every path. `_parser.can_fetch("ClaudeBot", "/news/today")` gives `True`: no group names ClaudeBot, so it follows the group `*`, which only closes /account/. In Exercise 1, `allowed` asks the parser about any crawler and page; in Exercise 2, `blocked` lists the crawlers that a page shuts out; in Exercise 3, `may_mine` says when the exceptions allow mining.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_allowed():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. May this crawler fetch the page?

        `allowed(robots, agent, page)` says whether the crawler `agent` may fetch the page `page` by the robots.txt `robots`. The first line, `import urllib.robotparser`, brings in the module. In the function, `parser = urllib.robotparser.RobotFileParser()` makes a parser, and `parser.parse(robots.splitlines())` lets it read `robots` as a list of lines. Replace the `...` with the answer of `parser` for this crawler and this page.

        The check calls `allowed(C.ROBOTS, "GPTBot", "/news/today")`, which should give `False`. Then `allowed(C.ROBOTS, "Googlebot", "/news/today")`, which should give `True`. Then more cases, with /account/login, the pages of Google-Extended, an empty robots.txt, and a robots.txt without a group `*`, among them.
        """),
        L.task("Make `allowed` give what `parser` says about whether `agent` may fetch `page`."),
    ])
    return


@app.cell(hide_code=True)
def exercise_allowed():
    box_allowed = L.code_box("allowed", lines=7)
    box_allowed
    return (box_allowed,)


@app.cell(hide_code=True)
def check_allowed(box_allowed):
    result_allowed = L.check("allowed", box_allowed.value)
    result_allowed
    return (result_allowed,)


@app.cell(hide_code=True)
def hints_allowed():
    L.hints(
        "allowed",
        [
            "`parser` has read the robots.txt already. Its method `can_fetch` takes the name of a crawler and a page, in that order, and gives `True` or `False`: which two names of your function do you pass to it, `agent` and `page`?",
            "Check by hand with `C.ROBOTS`: the first group names GPTBot and holds `Disallow: /`, so GPTBot may fetch no page of the site, /news/today included. So the check expects `False`.",
            "`    return parser.can_fetch(___, ___)`",
        ],
        why="`parser.can_fetch(agent, page)` asks the parser whether the crawler `agent` may fetch the page `page`, by the groups and rules that it read. In the cases that the check shows first, the crawler is GPTBot, which may fetch no page at all, or Googlebot on a page that the group `*` leaves open, so asking about the home page instead only shows up as wrong in the other cases, such as `allowed(C.ROBOTS, \"ClaudeBot\", \"/account/login\")`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_blocked():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Which crawlers must stay out?

        `blocked(robots, agents, page)` gives the crawlers of the list `agents` that may not fetch the page `page` by the robots.txt `robots`, in the order of `agents`. `allowed` is given: it is the course's solution of Exercise 1. Replace the `...` with a list comprehension that keeps each crawler that `allowed` says no to.

        The check calls `blocked(C.ROBOTS, ["GPTBot", "Googlebot"], "/news/today")`, which should give `["GPTBot"]`. Then `blocked(C.ROBOTS, ["Googlebot", "Google-Extended"], "/news/today")`, which should give `["Google-Extended"]`. Then more cases, with all five crawlers of `C.AGENTS` on each page, a robots.txt that allows everything, and an empty list, among them.
        """),
        L.task("Make `blocked` give the crawlers of `agents` that may not fetch `page`, in order."),
    ])
    return


@app.cell(hide_code=True)
def exercise_blocked():
    box_blocked = L.code_box("blocked", lines=3)
    box_blocked
    return (box_blocked,)


@app.cell(hide_code=True)
def check_blocked(box_blocked):
    result_blocked = L.check("blocked", box_blocked.value)
    result_blocked
    return (result_blocked,)


@app.cell(hide_code=True)
def hints_blocked():
    L.hints(
        "blocked",
        [
            "A comprehension can go through each `agent` of `agents` and keep it with an `if`. `allowed(robots, agent, page)` is `True` when the crawler may fetch the page: which word do you put in front of it, so that the comprehension keeps the crawlers that may not?",
            "Check by hand with `[\"GPTBot\", \"Googlebot\"]` on /news/today: GPTBot may fetch no page, and Googlebot follows the group `*`, which only closes /account/. So the check expects `[\"GPTBot\"]`.",
            "`    return [agent for agent in ___ if ___ allowed(robots, agent, ___)]`",
        ],
        why="`[agent for agent in agents if not allowed(robots, agent, page)]` keeps each crawler of `agents`, in order, that may not fetch `page`. In the cases that the check shows first, one crawler of each list is blocked, so a loop that gives back the first blocked crawler right away only shows up as wrong in the other cases, such as `blocked(C.ROBOTS, C.AGENTS, \"/news/today\")`, with three blocked crawlers.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_may_mine():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. May they mine?

        `may_mine(who, lawful, opted_out)` says whether the EU's exceptions allow the mining, as the course simplifies them. `who` is `"research"` for a research organization or cultural heritage institution that mines for scientific research, and `"company"` for anyone else. `lawful` is `True` when the miner has lawful access to the works, and `opted_out` is `True` when the rightholder opted out in a machine-readable way. Replace the `...` with a condition: lawful access, and then research, or no opt-out.

        The check calls `may_mine("company", True, False)`, which should give `True`. Then `may_mine("company", True, True)`, which should give `False`. Then more cases, with research with and without lawful access, and with and without an opt-out, among them.
        """),
        L.task("Make `may_mine` give `True` only with lawful access, and then for research, or without an opt-out."),
    ])
    return


@app.cell(hide_code=True)
def exercise_may_mine():
    box_may_mine = L.code_box("may_mine", lines=3)
    box_may_mine
    return (box_may_mine,)


@app.cell(hide_code=True)
def check_may_mine(box_may_mine):
    result_may_mine = L.check("may_mine", box_may_mine.value)
    result_may_mine
    return (result_may_mine,)


@app.cell(hide_code=True)
def hints_may_mine():
    L.hints(
        "may_mine",
        [
            "Both articles ask for lawful access, so `lawful` has to be `True` in every case. After that, research may mine with or without an opt-out, and a company only when `opted_out` is `False`: how do you join `lawful`, `who` and `opted_out` with `and`, `or` and `not`?",
            "Check by hand with `may_mine(\"company\", True, True)`: the company has lawful access, but the rightholder opted out, and a company is not a research organization. So the check expects `False`.",
            "`    return ___ and (who == ___ or not ___)`",
        ],
        why="`lawful and (who == \"research\" or not opted_out)` is `False` without lawful access, and with it, `True` for research and for anyone without an opt-out. In the cases that the check shows first, a company with lawful access mines, so letting research mine without lawful access only shows up as wrong in the other cases, such as `may_mine(\"research\", False, False)`.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_basis():
    mo.md(r"""
    ### Exercise 4. A university and a closed site

    A university wants to study the language of Dutch news.
    """)
    return


@app.cell(hide_code=True)
def choice_basis_cell():
    choice_basis = L.choice(
        "basis",
        question="A Dutch university wants to mine the articles of a news site for a study of political language. It pays for a subscription, and the robots.txt of the site shuts out every crawler. Under the EU's exceptions for text and data mining, does that opt-out stop the university?",
        options={
            "right": "No: for scientific research with lawful access, an opt-out does not count",
            "binds": "Yes: an opt-out in robots.txt binds every miner",
            "subscription": "Yes: a subscription gives the right to read, not to mine",
            "fairuse": "No, since research is fair use, and fair use decides for every site that a US company hosts, wherever its readers live",
        },
        correct="right",
        why={
            "right": "Right: under article 3, research organizations may mine works that they have lawful access to, for scientific research, and an opt-out cannot take that away. What would change for a company that mines the same site to train a model it sells?",
            "binds": "An opt-out binds miners under article 4, not research organizations under article 3. Which article covers a university that mines for a study?",
            "subscription": "A subscription is lawful access, and lawful access is what both articles ask for. What does article 3 say about an opt-out?",
            "fairuse": "Fair use is a doctrine of US law, and a Dutch university that mines in the EU falls under the EU's exceptions. Which article covers research?",
        },
    )
    choice_basis
    return (choice_basis,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Fair use in the US, and output that copies](/course/open/law-fair-use?lang=en), two US judges weighed four factors; the EU instead has two exceptions for text and data mining, and an opt-out for everyone but research. In [Using code from modules](/course/open/py-imports?lang=en), `import` brought in `math` and `random`; here, `import urllib.robotparser` brought in a parser for robots.txt that comes with Python. By your `allowed`, GPTBot and CCBot may fetch no page of the news site, while ClaudeBot follows the group `*`, since the site names it nowhere. By your `blocked`, three of the five crawlers have to stay out of /news/today. By your `may_mine`, research with lawful access may mine whatever the opt-out says, and a company only without one. Since 2 August 2025, the AI Act asks the providers of general-purpose AI models to respect those opt-outs, and to publish a summary of what they trained on. In *Who owns what an AI makes?*, you see who owns what comes out of a model.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_basis, result_allowed, result_blocked, result_may_mine):
    L.wrap_up(result_allowed, result_blocked, result_may_mine, choice_basis)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
