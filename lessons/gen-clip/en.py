# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
# Lesson gen-clip. Route: course/route/lessen/generatief.yaml. Checks, the course's recorded run and the pictures: checks.py.

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")

with app.setup(hide_code=True):
    import marimo as mo
    from everything_ai.lesson import lesson, pins_or_stop

    L = lesson("gen-clip", "en")
    C = L.checks   # the course's recorded run of CLIP on Fashion-MNIST, and the pictures


@app.cell(hide_code=True)
def header():
    L.header()
    return


@app.cell(hide_code=True)
def text_quick_check():
    mo.md(r"""
    ### Quick check

    Two short questions about [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en) and [Many classes: softmax](/course/open/ml-softmax?lang=en).
    """)
    return


@app.cell(hide_code=True)
def quick_check_cosine():
    quick_cosine = L.choice(
        "quick-cosine",
        question="Two vectors both have length 1. What is their cosine similarity?",
        options={
            "right": "Their dot product",
            "difference": "The length of their difference",
            "one": "Always 1, since both have length 1",
            "mean": "The sum of all their numbers, divided by how many numbers each vector has",
        },
        correct="right",
        why={
            "right": "The cosine similarity is the dot product divided by both lengths, and with lengths of 1 there is nothing left to divide. CLIP scales every vector to length 1 for exactly this reason.",
            "difference": "The length of the difference is the distance between the two, which grows when they differ. What do you divide the dot product by? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "one": "The length says nothing about the direction: two vectors of length 1 can point the same way, at right angles, or opposite ways. What measures the angle? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
            "mean": "That is an average of numbers, and leaves the second vector out of it. How does the cosine similarity combine two vectors? See [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en).",
        },
    )
    quick_cosine
    return (quick_cosine,)


@app.cell(hide_code=True)
def quick_check_softmax():
    quick_softmax = L.choice(
        "quick-softmax",
        question="Softmax turns the scores (2, 1, 0) into probabilities. What happens if you first multiply the scores by 10?",
        options={
            "right": "The highest score gets almost all of the probability",
            "same": "Nothing: softmax gives the same probabilities",
            "closer": "The probabilities come closer together",
            "ten": "Every probability becomes 10 times as large, so that they add up to 10 instead of 1",
        },
        correct="right",
        why={
            "right": "Softmax looks at the differences between the scores: times 10 they grow from 1 to 10, and e to the power 10 is about 22,000. CLIP multiplies its similarities by 100 for this reason.",
            "same": "Softmax does not change when you add the same number to every score, but multiplying changes the differences. What does that do to the probabilities? See [Many classes: softmax](/course/open/ml-softmax?lang=en).",
            "closer": "That happens when you divide the scores. What happens to the differences between them when you multiply? See [Many classes: softmax](/course/open/ml-softmax?lang=en).",
            "ten": "Softmax divides by the sum of all its powers of e, so its probabilities always add up to 1. What changes instead? See [Many classes: softmax](/course/open/ml-softmax?lang=en).",
        },
    )
    quick_softmax
    return (quick_softmax,)


@app.cell(hide_code=True)
def text_why():
    mo.md(r"""
    ## Why this matters

    A classifier learns a fixed list of classes from pictures with labels. To add a class, you need new pictures with that label, and new training. CLIP learned from 400 million pictures with the text that stood beside them on the web, and puts pictures and texts in one space of 512 numbers. Then any text can be a class: compare a picture with *a photo of a bag* and with *a photo of a coat*, and the closer text wins. The same space finds the pictures that fit a text, scores how well a made picture fits its prompt, and gave Stable Diffusion 1.5 its text encoder. In this lesson you compare pictures and texts with cosine similarity, sort 1,000 pictures of clothes into classes CLIP was never trained on, and search them with your own words.

    **An everyday example.** Someone who never worked in a shoe shop can still find a sandal with thin straps on its shelves, without a list of what the shop sells: from a life of seeing things and hearing them named, the words and the look of things go together. CLIP learned that link from pictures with their captions.
    """)
    return


@app.cell(hide_code=True)
def predict_accuracy():
    _plain, _inverted = C.result("plain", "photo")["right"], C.result("inverted", "photo")["right"]
    guess_accuracy = L.guess(
        "accuracy",
        question="CLIP was never trained on Fashion-MNIST or its ten classes. With the ten texts *a photo of a T-shirt* to *a photo of an ankle boot*, how many of the 1,000 test pictures does it sort right?",
        options={
            "right": "About 8 in 10",
            "chance": "About 1 in 10, as by guessing",
            "half": "About half of them",
            "all": "Nearly all 1,000, since it saw billions of pictures of clothes",
        },
        reveal=f"**About 8 in 10.** In the course's run CLIP sorted {_plain} of the 1,000 right ({C.percent(_plain / 1000, 'en')}) as Fashion-MNIST has them, light clothes on dark, and {_inverted} ({C.percent(_inverted / 1000, 'en')}) with the pictures inverted, dark clothes on white, as in a web shop. A deep MLP trained on 6,000 of these pictures, as in the course's project on Fashion-MNIST, reads about 85% right. CLIP did it without one example to train on.",
    )
    guess_accuracy
    return (guess_accuracy,)


@app.cell(hide_code=True)
def text_idea():
    mo.vstack([
        mo.md(r"""
        ## The idea

        **Two encoders.** **CLIP** (Alec Radford and colleagues at OpenAI, 2021) has an **image encoder** and a text encoder. The image encoder of the course's CLIP is a **Vision Transformer**, a transformer that reads a picture as a row of squares: it cuts a picture of 224 by 224 pixels into 7 by 7 squares of 32 by 32 pixels, turns each square into a token, and lets a transformer of 12 blocks look at all of them. The text encoder is a transformer for text: it reads the tokens of a text, each token looking only at itself and the tokens before it, and what it holds at the end token becomes the text's vector. Each encoder ends in 512 numbers, scaled to length 1, so that the dot product of a picture's vector and a text's vector is their cosine similarity.
        """),
        mo.Html(C.encoders_html("en")),
        mo.md(r"""
        **Learning from pairs.** CLIP learned from 400 million pictures with the text beside them on the web: a caption, an alt text, a title. Each step of training takes a batch of pairs, 32,768 in the CLIP paper, and computes the similarity of every picture with every caption: a table of 32,768 by 32,768. For each picture its own caption is the right class among all the captions of the batch, and for each caption its own picture: a cross-entropy over every row and over every column. This is **contrastive learning**: pairs that belong together are pulled close, all other pairs pushed apart. Before the softmax the similarities are multiplied by a scale the model learns as well, which stops at 100. The course's CLIP is OpenCLIP's ViT-B/32 of LAION, an open copy trained on LAION-2B, two billion pairs from the web, with batches of 79,000 pairs. It sorts 66.6% of the test pictures of ImageNet into the right one of its 1,000 classes, without ever being trained on ImageNet.
        """),
        mo.Html(C.batch_html("en")),
        mo.md(r"""
        **Zero-shot classification.** Write a text for each class, such as *a photo of a bag*, and compare a picture with every text: the class of the most similar text wins, and softmax over the similarities times 100 gives the probabilities. This is **zero-shot classification**: sorting into classes the model was never trained on, from their names alone. Comparing one text with many pictures, the other way round, is a search: the pictures with the highest similarity fit the text best.

        ### New words and symbols

        | Word | What it means | Example |
        |---|---|---|
        | **CLIP** | a model with an image encoder and a text encoder, trained on pictures with their captions, so that a picture and its caption get similar vectors | OpenCLIP's ViT-B/32, 151 million parameters |
        | **image encoder** | the part of a model for pictures and text that turns a picture into a vector | a Vision Transformer of 88 million parameters |
        | **zero-shot classification** | sorting inputs into classes the model was never trained on, from their names or a description alone | *a photo of a bag* for the class bag |
        | **contrastive learning** | learning by pulling pairs that belong together close and pushing the other pairs apart | CLIP's batches of 32,768 pairs |
        | **Vision Transformer** | a transformer that reads a picture as a row of squares, each square a token | ViT-B/32: squares of 32 by 32 pixels |
        | caption | the text that goes with a picture | *a shoe with a high heel* |
        | scale | the number CLIP multiplies a cosine similarity by before softmax | 100 |
        | `x.norm(dim=1, keepdim=True)` | the length of every row of `x`, as a column, so that `x / x.norm(dim=1, keepdim=True)` scales every row to length 1 | 5 for the row (3, 4) |
        | `a @ b.T` | the dot product of every row of `a` with every row of `b`: a table with a row for each row of `a` | `pictures @ texts.T` |
        | `torch.softmax(x, dim=1)` | the softmax of every row of `x`: each row adds up to 1 | `torch.softmax(100 * sims, dim=1)` |
        | `torch.topk(x, k)` | the `k` largest numbers of `x`, the largest first, in `.values`, and their places in `.indices` | `torch.topk(scores, 5).indices` |

        The slider goes through the course's run: the 1,000 test pictures of Fashion-MNIST, with three kinds of text for the ten classes, and the pictures as they are or inverted. Each table counts, for every true class (a row), how often CLIP chose each class (a column): the right ones lie on the diagonal.
        """),
    ])
    return


@app.cell(hide_code=True)
def explore_texts_cell():
    def _frame(stop):
        return C.explore_frame(stop, L.lang)

    explore_texts = L.explore("texts", "texts and pictures", _frame, start=2, values=[1, 2, 3, 4, 5, 6], role="",
                              task="Go from stop 1 to 6. Which helps more: other words around the name, or inverted pictures? And which classes does CLIP keep mixing up?")
    explore_texts
    return


@app.cell(hide_code=True)
def text_after_explore():
    mo.md(r"""
    The words around the name matter. *a photo of a* sorts 4 points more right than the name alone, and *a low resolution gray photo of a*, which says what these pictures are, 4 more for the pictures as they are. In the CLIP paper the text *A photo of a {label}.* raised the score on ImageNet by 1.3 points, and averaging the vectors of 80 such texts for each class by 3.5 more. The pictures matter as well: inverted, dark clothes on white, CLIP sorts 7 to 9 points more right with the name alone or *a photo of a*, and the best of the six is *a photo of a* with the inverted pictures. The mistakes are mostly among the tops: T-shirt, shirt, pullover and coat look alike at 28 by 28 pixels. In the best of the six, trousers, bags and sandals are nearly always right.
    """)
    return


@app.cell(hide_code=True)
def text_recipe():
    mo.md(r"""
    ### Recipe

    To sort pictures, or to search them, with CLIP:

    1. Turn each picture into a vector with the image encoder, and each text with the text encoder.
    2. Scale every vector to length 1.
    3. Multiply: `pictures @ texts.T` is the table of cosine similarities, with a row for each picture and a column for each text.
    4. To sort: take the softmax of each row times 100, and the class with the highest probability.
    5. To search: take the column of one text, and the pictures with the highest numbers in it.
    """)
    return


@app.cell(hide_code=True)
def text_worked_example():
    mo.md(r"""
    ### Worked example

    One picture and two texts. `C.picture_vector(245)` gives the vector the image encoder made of picture 245 of the test pictures, a small bag, and `C.text_vector` the vector the text encoder made of a text, both before scaling. The cell prints the length of each, scales all three to length 1, and prints the two cosine similarities. `torch.stack` puts the two similarities into one tensor, and the last line gives their softmax times 100. Run the cell.
    """)
    return


@app.cell
def example_vectors():
    import torch

    picture = C.picture_vector(245)                  # picture 245, a small bag
    bag = C.text_vector("a photo of a bag")          # two texts
    boot = C.text_vector("a photo of an ankle boot")
    print(picture.shape, picture.norm(), bag.norm(), boot.norm())
    picture, bag, boot = picture / picture.norm(), bag / bag.norm(), boot / boot.norm()
    print(picture @ bag, picture @ boot)
    print(torch.softmax(100 * torch.stack([picture @ bag, picture @ boot]), dim=0))
    return


@app.cell(hide_code=True)
def text_after_example():
    mo.vstack([
        mo.md(r"""
        The picture's vector has a length of about 10.9, the two texts' about 9.5: not 1 yet. After scaling, the picture is 0.240 similar to *a photo of a bag* and 0.190 to *a photo of an ankle boot*. That is close, and it is how CLIP's similarities are: of the 1,000 pictures with the ten texts *a photo of a …*, all 10,000 lie between 0 and 0.3. Times 100 the difference of 0.05 becomes 5, and softmax gives the bag 99.3%. Without the scale it would be 51.2% against 48.8%. And all ten classes, with the similarities themselves and times 100:
        """),
        mo.Html(C.scale_html("en")),
    ])
    return


@app.cell(hide_code=True)
def text_exercise_similarities():
    mo.vstack([
        mo.md(r"""
        ## Your turn

        ### Exercise 1. A table of similarities

        `similarities(pictures, texts)` gets the vectors of `pictures`, one row each, and of `texts`, one row each, as the encoders made them, of any length. It should give back the table of cosine similarities: a row for each picture, a column for each text. The first line scales every row of `pictures` to length 1, with `pictures.norm(dim=1, keepdim=True)`. Replace the two `...`: scale `texts` the same way, and give back the table.

        The check calls `similarities(C.SMALL_PICTURES, C.SMALL_TEXTS)`: two pictures of two numbers, (3, 4) and (1, 0), and three texts, (1, 0), (0, 2) and (1, 1). Then four more, among them the batch of *The idea*, `similarities(C.BATCH_PICTURES, C.BATCH_CAPTIONS)`, with 512 numbers in each vector.
        """),
        L.task("Compute the cosine similarity of every picture with every text."),
    ])
    return


@app.cell(hide_code=True)
def exercise_similarities():
    box_similarities = L.code_box("similarities", lines=4)
    box_similarities
    return (box_similarities,)


@app.cell(hide_code=True)
def check_similarities(box_similarities):
    result_similarities = L.check("similarities", box_similarities.value)
    result_similarities
    return (result_similarities,)


@app.cell(hide_code=True)
def hints_similarities():
    L.hints(
        "similarities",
        [
            "A row of length 1 is the row divided by its own length. The first line does that for every picture at once; `texts` needs the same line.",
            "After scaling, the dot product of a picture's row and a text's row is their cosine similarity. `@` with a transposed tensor, `.T`, gives every row of one with every row of the other.",
            "`    texts = texts / texts.norm(dim=1, keepdim=True)` and `    return pictures @ ___`",
        ],
        why="`texts / texts.norm(dim=1, keepdim=True)` scales every text to length 1, and `pictures @ texts.T` gives a table with a row for each picture: for the small example (0.6, 0.8, 0.99) and (1.0, 0.0, 0.71). Without `keepdim=True` the lengths form a row instead of a column, and the division goes wrong, or stops with an error.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_zero_shot():
    mo.vstack([
        mo.md(r"""
        ### Exercise 2. Probabilities for the classes

        `zero_shot(sims, scale)` gets a table `sims` of cosine similarities, a row for each picture and a column for each class, and the number `scale`. It should give back the probabilities of the classes for each picture: the softmax of each row of the table times `scale`, so that each row adds up to 1. `import torch` is there already. Replace the `...` with the probabilities, with `torch.softmax(x, dim=1)`.

        The check calls `zero_shot(C.SIMS, 100)`: two pictures and three classes, with the similarities (0.24, 0.19, 0.18) and (0.20, 0.21, 0.23). Then four more, among them `zero_shot(C.FASHION_SIMS, 100)`: the similarities of the 1,000 pictures with the texts *a photo of a …*.
        """),
        L.task("Turn the similarities into probabilities with softmax and the scale."),
    ])
    return


@app.cell(hide_code=True)
def exercise_zero_shot():
    box_zero_shot = L.code_box("zero_shot", lines=5)
    box_zero_shot
    return (box_zero_shot,)


@app.cell(hide_code=True)
def check_zero_shot(box_zero_shot):
    result_zero_shot = L.check("zero_shot", box_zero_shot.value)
    result_zero_shot
    return (result_zero_shot,)


@app.cell(hide_code=True)
def hints_zero_shot():
    L.hints(
        "zero_shot",
        [
            "Each picture's row should become probabilities that add up to 1. Which way does the softmax have to run: along a row, or down a column?",
            "First multiply the whole table by `scale`, then take the softmax over `dim=1`, the classes of each picture.",
            "`    return torch.softmax(___ * sims, dim=1)`",
        ],
        why="`torch.softmax(scale * sims, dim=1)` gives (0.991, 0.007, 0.002) and (0.042, 0.114, 0.844) for the check's two pictures: times 100, a difference of 0.05 between two similarities becomes 5, and e to the power 5 is about 150.",
    )
    return


@app.cell(hide_code=True)
def text_exercise_search():
    mo.vstack([
        mo.md(r"""
        ### Exercise 3. Search with a text

        `search(text, pictures, k)` gets the vector of one `text`, of length 1, and the vectors of `pictures`, one row each, of length 1. It should give back the numbers of the `k` pictures that fit the text best, the best first. Replace the two `...`: `scores`, the cosine similarity of every picture with the text, and the places of the `k` highest scores, with `torch.topk(x, k)` and its `.indices`. `import torch` is there already.

        The check calls `search(C.TEXT, C.POINTS, 2)`: the text (0.6, 0.8) and four pictures of two numbers, (1, 0), (0, 1), (0.6, 0.8) and (−1, 0). Then five more, among them `search(C.HEEL, C.PICTURES, 5)`: the text *a shoe with a high heel* over the 1,000 pictures.
        """),
        L.task("Find the pictures that fit a text best, the best first."),
    ])
    return


@app.cell(hide_code=True)
def exercise_search():
    box_search = L.code_box("search", lines=6)
    box_search
    return (box_search,)


@app.cell(hide_code=True)
def check_search(box_search):
    result_search = L.check("search", box_search.value)
    result_search
    return (result_search,)


@app.cell(hide_code=True)
def hints_search():
    L.hints(
        "search",
        [
            "All vectors have length 1, so a picture's score is its dot product with the text. `pictures @ text` gives one number for each row of `pictures`.",
            "`torch.topk(scores, k)` gives the `k` highest scores in `.values` and their places, the numbers of the pictures, in `.indices`, the highest first.",
            "`    scores = pictures @ text` and `    return torch.topk(scores, k).___`",
        ],
        why="`pictures @ text` gives the scores (0.6, 0.8, 1.0, −0.6) for the check's four pictures, and `torch.topk(scores, 2).indices` gives `tensor([2, 1])`: picture 2 points the same way as the text, picture 1 almost.",
    )
    return


@app.cell(hide_code=True)
def text_try():
    mo.md(rf"""
    ### Search and sort with your own words

    Once CLIP is downloaded, the cells below run its text encoder on your computer, on your own words: in the course's run a text took about {C.number(C.per_picture("text"), "en")} thousandths of a second. The vectors of the 1,000 pictures come from the course's run, so the image encoder does not need to run. Your `search` finds the pictures for a text, and your `similarities` and `zero_shot` sort the 1,000 pictures with ten texts of your own; until they pass their checks, the course's functions take their place. CLIP learned from English text, so write in English.
    """)
    return


@app.cell(hide_code=True)
def download_cell():
    get_button = mo.ui.run_button(label=f"Download CLIP ({C.number(605, 'en')} MB)")
    return (get_button,)


@app.cell(hide_code=True)
def demo_download(get_button):
    pins_or_stop(get_button, {
        "ask": "*CLIP is not on your computer yet. The button downloads it once, 605 MB, from Hugging Face, at a fixed version: OpenCLIP's ViT-B/32 of LAION (`laion/CLIP-ViT-B-32-laion2B-s34B-b79K`), under the MIT license. The exercises do not need it.*",
        "busy": "**Downloading** {done} of {total} MB …",
        "no_net": "*The download did not work: Hugging Face could not be reached, or the connection broke off. Check your connection, and click again.*",
        "not_pinned": "*The download did not work: the file that came in is not the course's pinned file, so the course threw it away. Click again; if it happens again, report it on GitHub.*",
        "no_room": "*The download did not work: your disk has no room for 605 MB. Make room, and click again.*",
        "failed": "*The download did not work ({why}). Click again.*",
    }, [C.FILE])
    mo.md("*CLIP is downloaded.*")
    return


@app.cell(hide_code=True)
def controls_cell():
    query_box = mo.ui.text(value="a dress with long sleeves", label="Your text", full_width=True)
    search_button = mo.ui.run_button(label="Search the 1,000 pictures")
    classes_box = mo.ui.text_area(value=C.class_lines(), label="Your ten texts, one per class, in this order", rows=10, full_width=True)
    classes_button = mo.ui.run_button(label="Sort the 1,000 pictures with my texts")
    mo.vstack([query_box, search_button, classes_box, classes_button])
    return classes_box, classes_button, query_box, search_button


@app.cell(hide_code=True)
def demo_search_cell(box_search, query_box, result_search, search_button):
    if C.model() is None:
        _out = mo.md("*Download CLIP first, with the button above.*")
    elif not search_button.value:
        _out = mo.md("*Press the button to search with your text.*")
    else:
        _mine = result_search.state == "correct"
        _search = C.learner_function(box_search.value, "search") if _mine else C.search
        _out = mo.Html(C.demo_search(query_box.value, _search, _mine, L.lang))
    _out
    return


@app.cell(hide_code=True)
def demo_classes_cell(box_similarities, box_zero_shot, classes_box, classes_button, result_similarities, result_zero_shot):
    if C.model() is None:
        _out = mo.md("*Download CLIP first, with the button above.*")
    elif not classes_button.value:
        _out = mo.md("*Press the button to sort the pictures with your ten texts.*")
    else:
        _mine = {"similarities": result_similarities.state == "correct", "zero_shot": result_zero_shot.state == "correct"}
        _sims = C.learner_function(box_similarities.value, "similarities") if _mine["similarities"] else C.similarities
        _zero = C.learner_function(box_zero_shot.value, "zero_shot") if _mine["zero_shot"] else C.zero_shot
        _out = mo.Html(C.demo_classes(classes_box.value, _sims, _zero, _mine, L.lang))
    _out
    return


@app.cell(hide_code=True)
def text_open_clip():
    mo.md(r"""
    ### The same in OpenCLIP

    In OpenCLIP, LAION's package for CLIP models, the same model takes a few lines. You do not need to run it, since OpenCLIP is not part of the course:

    ```python
    import open_clip
    import torch
    from PIL import Image

    model, _, preprocess = open_clip.create_model_and_transforms(
        "ViT-B-32", pretrained="laion2b_s34b_b79k")
    tokenizer = open_clip.get_tokenizer("ViT-B-32")
    image = preprocess(Image.open("bag.png")).unsqueeze(0)
    text = tokenizer(["a photo of a bag", "a photo of an ankle boot"])
    with torch.no_grad():
        image_features = model.encode_image(image, normalize=True)
        text_features = model.encode_text(text, normalize=True)
        probs = (100 * image_features @ text_features.T).softmax(dim=-1)
    ```

    `create_model_and_transforms` downloads the same file as the course, and gives `preprocess`, which makes a picture 224 by 224 pixels and scales its colors. With `normalize=True` both encoders give vectors of length 1, so the last line is your `similarities` and your `zero_shot` in one. The course's own code, in `everything_ai.clip`, writes the model out in PyTorch with OpenCLIP's name for every layer, so the downloaded file fits without changes; its vectors are those of Hugging Face's Transformers to within a millionth.

    ### Exercise 4. Dark on white
    """)
    return


@app.cell(hide_code=True)
def choice_dark_cell():
    choice_dark = L.choice(
        "dark",
        question="With the pictures inverted, dark clothes on white, CLIP sorted 853 of the 1,000 right instead of 765. What explains that best?",
        options={
            "right": "Clothes on the web are mostly shown on white",
            "information": "Inverted pictures hold more information",
            "trained": "CLIP was trained on inverted Fashion-MNIST",
            "dark": "The image encoder only sees dark pixels, so light clothes on a dark ground hardly reach it",
        },
        correct="right",
        why={
            "right": "Web shops show their clothes on white, and CLIP learned from such pictures with their captions. Zero-shot classification works best on pictures that look like the ones the model learned from.",
            "information": "Inverting swaps light and dark, and every pixel keeps what it says. What did the pictures CLIP learned from look like?",
            "trained": "CLIP was never trained on Fashion-MNIST: that is what zero-shot means here. Where would it have seen many pictures of clothes on white?",
            "dark": "The image encoder reads every pixel, light or dark, through the same convolution of 32 by 32. What differs between the two forms for a model that learned from the web?",
        },
    )
    choice_dark
    return (choice_dark,)


@app.cell(hide_code=True)
def text_connections():
    mo.md(r"""
    ## Wrap-up

    **How this connects.** The text encoder of [Inside Stable Diffusion: text encoder, denoiser and decoder](/course/open/gen-latent-diffusion?lang=en) comes from a CLIP: Stable Diffusion 1.5 reads its prompts with the text encoder of OpenAI's CLIP ViT-L/14, trained on pictures with their captions as in this lesson. The similarity of a picture and a text is the cosine similarity of [Length, distance and cosine similarity](/course/open/math-norms-cosine?lang=en), and the probabilities of the classes are the softmax of [Many classes: softmax](/course/open/ml-softmax?lang=en), with the similarities times 100 as scores. Next in this domain, *Project: let CLIP pick the best picture* gives your image generator a judge: it makes a few pictures with different seeds, and CLIP keeps the one that fits the prompt best.
    """)
    return


@app.cell(hide_code=True)
def wrap_up(choice_dark, result_search, result_similarities, result_zero_shot):
    L.wrap_up(result_similarities, result_zero_shot, result_search, choice_dark)
    return


@app.cell(hide_code=True)
def footer():
    L.footer()
    return


if __name__ == "__main__":
    app.run()
