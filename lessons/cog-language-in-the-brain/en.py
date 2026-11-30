# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson cog-language-in-the-brain. Route: course/route/lessen/mens.yaml. Checks, the course's functions and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson

    L = lesson("cog-language-in-the-brain", "en")
    C = L.checks   # the made-up patients, single and double, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two questions about [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_surprisal():
    quick_surprisal = L.choice(
        "quick-surprisal",
        question="A bigram model gives a word the probability 0.05 after the word before it. What is the surprisal of the word, in nats?",
        options={
            "p": "0.05, the probability itself",
            "right": "About 3.0, minus the natural log of 0.05",
            "twenty": "20, one divided by the probability",
            "neg": "About −3.0, the natural log of 0.05 itself, without a minus sign in front of it",
        },
        correct="right",
        why={
            "right": "Right: minus the natural log of 0.05 is about 3.0 nats, the surprisal of fell after barn. In this lesson, you see that language models that predict words well also fit the language areas of the brain well.",
            "p": "Surprisal is not the probability itself: it is minus its log, so a rarer word gets a larger surprisal. What is minus the log of 0.05? See [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en).",
            "twenty": "One divided by the probability grows as a word gets rarer, but surprisal takes the log of the probability. What is minus the log of 0.05? See [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en).",
            "neg": "The log of a probability below 1 is negative, so surprisal puts a minus sign in front. What is the surprisal, then? See [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en).",
        },
    )
    quick_surprisal
    return (quick_surprisal,)


@app.cell(hide_code=True)
def quick_check_garden():
    quick_garden = L.choice(
        "quick-garden",
        question="In \"The horse raced past the barn fell.\", why do most readers stumble at fell?",
        options={
            "rare": "Because fell is a rare word in English",
            "right": "Because they read raced as the main verb, so fell has no place left",
            "memory": "Because the sentence is too long to hold in memory",
            "wrong": "Because the sentence is not correct English, and readers notice the mistake only at its last word",
        },
        correct="right",
        why={
            "right": "Right: readers take raced as what the horse did, and then fell has no place; they start over and read the horse that was raced past the barn. In this lesson, you see which parts of the brain do this work, and what happens when one of them is damaged.",
            "rare": "Fell is an ordinary word; what surprises readers is where it comes. What did readers expect after the horse raced past the barn? See [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en).",
            "memory": "The sentence has seven words; the trouble is the reading that readers chose at raced. Which reading was it? See [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en).",
            "wrong": "The sentence is correct: the horse that was raced past the barn, fell. Why does fell surprise readers, then? See [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en).",
        },
    )
    quick_garden
    return (quick_garden,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    Language feels like one thing: you speak, you understand and you read with the same words. Damage to the brain tells another story. Some patients lose their speech and still understand; others speak fluently and understand little. From such patients, Paul Broca and Carl Wernicke drew an early map of language in the brain, and brain scans have since redrawn it. Language models make the question new: if a model predicts words the way the brain's language areas do, is it a model of language, or of thinking as well? In this lesson, you meet aphasia, the double dissociation, a strong kind of evidence from patients, and the language network. With Python, you check the made-up scores of five patients for single and double dissociations.

    **An everyday example.** In a language you learned at school, you often understand more than you can say: the question at the counter is clear, and your answer will not come. Understanding and speaking are not one and the same skill.
    """)
    return


@app.cell(hide_code=True)
def predict_leborgne():
    guess_leborgne = L.guess(
        "leborgne",
        question="Leborgne, a patient of Paul Broca, could produce almost no words: asked a question, Leborgne could only say the syllable \"tan\", again and again. Could Leborgne understand what others said? Answer before you read on.",
        options={
            "none": "No: whoever cannot speak cannot understand either",
            "words": "Only single words, never a whole sentence",
            "right": "Mostly yes: understanding stayed, speaking was gone",
            "same": "No: speaking and understanding use the same part of the brain, so damage takes both",
        },
        reveal="**Mostly, yes.** In the words of the English Wikipedia: \"Broca's patients could no longer speak but could understand language\". The description of this aphasia today says the same: \"comprehension generally remains intact\".",
    )
    guess_leborgne
    return (guess_leborgne,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Aphasia.** Damage to the brain can take away part of language and leave the rest. An **aphasia** is such a disorder of language: in speaking, in understanding, or in both. Two kinds of patients gave an early map of language in the brain.

        **Broca's patients.** In the words of the English Wikipedia: "Language processing has been linked to Broca's area since Pierre Paul Broca reported impairments in two patients." The first, Leborgne, was "almost completely unable to produce any words or phrases"; after Leborgne's death, a lesion was found on the surface of the left frontal lobe. The second, Lelong, had a lesion in the lateral frontal lobe. Today, this kind of aphasia is called expressive aphasia, or Broca's aphasia: "A person with expressive aphasia will exhibit effortful speech." "Speech generally includes important content words but leaves out function words", "although comprehension generally remains intact". It "is caused by acquired damage to the frontal regions of the brain, such as Broca's area."

        **Wernicke's patients.** In 1874, Carl Wernicke published "Der Aphasische Symptomencomplex", about another aphasia: "fluent but disordered speech, impaired understanding of speech, and impaired silent reading". Today, it is called receptive aphasia, or Wernicke's aphasia. "Patients with Wernicke's aphasia often have fluent speech", "but the content may lack meaning or include incorrect or made-up words", and they "can show severe language comprehension deficits". It "is most commonly caused by a lesion in the posterior superior temporal gyrus": at the back of the upper part of the temporal lobe, where Wernicke's area lies. In Wernicke's view, "the location of damage determined which aphasia a patient developed."

        **Single and double dissociation.** A patient in whom "a lesion to brain structure A disrupts function X but not function Y" shows a single dissociation. On its own, a single dissociation "provides limited and potentially misleading information": perhaps X is merely the harder task, which any damage harms first. A **double dissociation** adds a patient with the reverse pattern: Y impaired, X intact. "X is harder" cannot explain both patients. Hans-Lukas Teuber introduced the term in 1955. Broca's and Wernicke's patients together are the classic example: "Broca's patients could no longer speak but could understand language", while "Wernicke's patients could no longer understand language but could produce jumbled speech". With made-up scores of two patients, a double dissociation looks like two lines that cross:
        """),
        mo.Html(C.idea_picture(L.lang)),
        mo.md(r"""
        Patient A is like Broca's patients, patient B like Wernicke's patients. Their scores, out of 100, are made up for this lesson, and a score below 70 counts as impaired.

        **More than two areas.** The English Wikipedia adds that "the neurophysiology of language is now known to be more complicated than described by Broca or Wernicke". In 2007, Dronkers and colleagues looked again at the preserved brains of Leborgne and Lelong, with MRI: "other areas besides Broca's area may also have contributed to the patients' reduced productive speech." And: "Lesions to Broca's area alone do not result in Broca's aphasia, nor do Broca's aphasic patients necessarily have lesions in Broca's area."

        **The language network.** With fMRI, which you met in *Measuring a mind: reaction times and brain scans*, you can see language at work in the brain of anyone, not only of patients. Evelina Fedorenko, Michael Behr and Nancy Kanwisher (2011) found the language areas of each participant, 48 in all, and then tested tasks without language in those same areas: arithmetic, working memory, cognitive control and music. "We find little or no response in language regions to these nonlinguistic functions." In particular, "most of the key cortical regions engaged in high-level linguistic processing are not engaged by mental arithmetic". Patients point the same way: "The neuropsychological literature features striking dissociations between deficits in linguistic and nonlinguistic abilities". In a 2024 review, Fedorenko, Ivanova and Regev "describe the 'core' language network, which includes left-hemisphere frontal and temporal areas". This **language network** responds to language whether you read or hear it, speak or write it, and language needs it: in their words, the network is "independent of input and output modalities, causally important for language and language-selective". Knowing and reasoning lean on other systems, which "are sometimes engaged during language use but are not language-selective". The made-up patients of the exercises follow that pattern: C has speaking and understanding impaired and arithmetic intact, and D has arithmetic impaired and understanding intact.

        **In AI.** If the language network does one job, which job is it? Schrimpf and colleagues (2021) compared 43 language models with recordings of the brain while people took in sentences, and with reading times. In their words: "Models that perform better at predicting the next word in a sequence also better predict brain measurements", and the link held for predicting the next word "(but not other language tasks)". The model that fit best, GPT2-xl, came "close to 100% of the noise ceiling" on two datasets: about as close as the noise in the measurements allows. That makes language models useful models of the language network. In the brain, knowledge and reasoning lie outside that network, so in the lesson's reading, a good model of the language network need not be a model of thinking.

        ### New words and symbols

        | Word | Say it | What it means | In code |
        |---|---|---|---|
        | **aphasia** | uh-FAY-zhuh | a disorder of language after damage to the brain: in speaking, in understanding, or in both | — |
        | **double dissociation** | DUB-ul dis-soh-see-AY-shun | evidence that two abilities rest on different parts of the brain: damage to one part harms ability X but not Y, and damage to another part harms Y but not X | `double(PATIENTS, "speak", "understand")` |
        | **language network** | LANG-gwij NET-wurk | a set of areas in the left frontal and temporal lobes that responds to language, whether read or heard, spoken or written, and much less to tasks without language, such as arithmetic | — |
        """),
        L.watch_out("A double dissociation shows that two abilities do not rest on exactly the same parts of the brain. It does not show where each ability sits, nor that a part of the brain does nothing else: the MRI of Broca's own patients showed more damage than Broca's area alone."),
        L.watch_out("A model that fits brain measurements well is not built like a brain because of it. The fit says that the model's activity can predict the brain's, sentence by sentence; it does not say that the brain computes the same way."),
    ])
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To test whether two abilities, x and y, are doubly dissociated in a group of patients:

    1. For each patient, call an ability impaired when its score is below the cutoff.
    2. A patient with x impaired and y not shows a single dissociation, one way.
    3. Look for a patient with the reverse pattern: y impaired and x not.
    4. When the group has both, x and y are doubly dissociated. When it has only one way, x may merely be the harder task.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    Steps 1 and 2 for patients A and B of the picture, with their made-up scores written out. `<` gives `True` when the number on its left is smaller. Run the cell.
    """)
    return


@app.cell
def example_patients():
    CUTOFF = 70
    a = {"speak": 22, "understand": 88, "math": 90}
    b = {"speak": 84, "understand": 30, "math": 86}
    print(a["speak"] < CUTOFF, a["understand"] < CUTOFF)
    print(b["speak"] < CUTOFF, b["understand"] < CUTOFF)
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.md(r"""
    A has speaking impaired and understanding not: `True False`. B shows the reverse: `False True`. Each patient alone is a single dissociation; together, they are a double dissociation of speaking and understanding. In Exercise 1, you write the test for one patient as a function; in Exercise 2, you look for both ways in a group of patients.
    """)
    return


@app.cell(hide_code=True)
def text_exercise_single():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. One patient, one way

        `single(scores, x, y)` gets the scores of one patient, a dict such as `{"speak": 22, "understand": 88, "math": 90}`, and the names of two abilities, `x` and `y`. It gives back `True` when the patient shows a single dissociation: `x` impaired and `y` not. `hurt_x` is `True` when the score for `x` is below `CUTOFF`, which is 70, and `hurt_y` is the same for `y`. `PATIENTS` holds the made-up scores of the five patients A to E. Replace the `...` with what `single` gives back.

        The check calls `single(PATIENTS["A"], "speak", "understand")`, which should give `True`: patient A of the picture. Then patients C and E with the same two abilities, which should both give `False`, and other patients and pairs, among them scores right at the cutoff.
        """),
        L.task("Write when one patient has x impaired and y not."),
    ])
    return


@app.cell(hide_code=True)
def exercise_single():
    box_single = L.code_box("single", lines=5)
    box_single
    return (box_single,)


@app.cell(hide_code=True)
def check_single(box_single):
    result_single = L.check("single", box_single.value)
    result_single
    return (result_single,)


@app.cell(hide_code=True)
def hints_single():
    L.hints(
        "single",
        [
            "`hurt_x` is `True` when ability `x` is impaired, and `hurt_y` is `True` when ability `y` is impaired. A single dissociation needs `hurt_x` to be `True` and `hurt_y` to be `False`; `and` joins two conditions that must both hold, and `not` turns `True` into `False`.",
            "Check by hand with patient A: speaking 22 is below 70, so `hurt_x` is `True`; understanding 88 is not, so `hurt_y` is `False`, and the answer should be `True`. For patient C, both are `True`: what should the answer be then?",
            "`    return ___`",
        ],
        why="`hurt_x and not hurt_y` is `True` only when `x` is impaired and `y` is not: one patient, one way.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_double():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Both ways

        `double(patients, x, y)` gets a dict of patients, such as `PATIENTS`, and two abilities, and gives back `True` when the group shows a double dissociation: at least one patient with `x` impaired and `y` not, and at least one with `y` impaired and `x` not. `single` is given: the course's version of your function of Exercise 1. The loop `for scores in patients.values()` goes through the scores of each patient. `one_way` starts as `False` and becomes `True` at a patient with the first pattern; `other_way` starts as `False` too and should become `True` at a patient with the reverse pattern. Replace the `...` with the condition for the reverse pattern.

        The check calls `double(PATIENTS, "speak", "understand")`, which should give `True`, `double({"A": PATIENTS["A"], "E": PATIENTS["E"]}, "speak", "understand")`, which should give `False`, and `double(PATIENTS, "understand", "math")`, which should give `True`. Then other groups and pairs, among them a group without patients. The picture runs your function on every pair of abilities.
        """),
        L.task("Write the condition for a patient with y impaired and x not."),
    ])
    return


@app.cell(hide_code=True)
def exercise_double():
    box_double = L.code_box("double", lines=10)
    box_double
    return (box_double,)


@app.cell(hide_code=True)
def check_double(box_double):
    result_double = L.check("double", box_double.value)
    result_double
    return (result_double,)


@app.cell(hide_code=True)
def hints_double():
    L.hints(
        "double",
        [
            "`single` with `scores`, `x` and `y` is `True` for a patient with `x` impaired and `y` not. For the reverse pattern, `y` should be impaired and `x` not: the two abilities change places.",
            "Check by hand with `PATIENTS`, speaking and understanding: A has speaking impaired and understanding not, so `one_way` becomes `True`; B has understanding impaired and speaking not. Which call of `single` gives `True` for B?",
            "`        if ___:`",
        ],
        why="`single(scores, y, x)` asks the question of Exercise 1 with the abilities swapped: is `y` impaired and `x` not?",
    )
    return


@app.cell(hide_code=True)
def text_exercise_predict():
    mo.md(r"""
    ### Exercise 3. Which models fit the brain?

    Use what Schrimpf and colleagues found.
    """)
    return


@app.cell(hide_code=True)
def choice_predict_cell():
    choice_predict = L.choice(
        "predict",
        question="Schrimpf and colleagues (2021) compared 43 language models with recordings of the brain while people took in sentences. Which models fit the brain measurements best?",
        options={
            "tasks": "The models that do best on other language tasks",
            "right": "The models that are better at predicting the next word",
            "same": "All of them about equally well, whatever they are good at",
            "none": "None of them: brain measurements are too noisy for any model to fit, so the study found no link",
        },
        correct="right",
        why={
            "right": "Right: in their words, \"Models that perform better at predicting the next word in a sequence also better predict brain measurements\". That is the task behind surprisal: guessing the next word. Does a good fit mean that the brain works like the model?",
            "tasks": "Schrimpf and colleagues found the link with predicting the next word \"(but not other language tasks)\". Which task did the models that fit best share?",
            "same": "The models differed a lot, and how well each one fit the brain went with how well it did one task. Which task was it?",
            "none": "The best model, GPT2-xl, came \"close to 100% of the noise ceiling\" on two datasets: about as close as the noise allows. Which models fit best?",
        },
    )
    choice_predict
    return (choice_predict,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** In [Reading is predicting: surprisal and garden paths](/course/open/cog-reading-predictions?lang=en), a language model measured how unexpected each word is; here, models that predict the next word better also fit the language network better. In *Born or learned? Universal grammar, the stimulus and Sapir–Whorf*, you ask where language comes from: from the genes, or from the words a child hears, and whether your language shapes how you think.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_predict, result_double, result_single):
    L.wrap_up(result_single, result_double, choice_predict)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
