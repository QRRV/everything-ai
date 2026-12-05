# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Pictures as PNG files, from the course (gen-project-generator): a picture is an array of height by width by 3
numbers from 0 to 255, the way Pipeline.make gives it. PNG keeps every number as it is."""
import numpy as np
from PIL import Image


def save_png(pixels, path):
    """Save a picture as a PNG file at `path`, such as "pictures/lighthouse.png"."""
    Image.fromarray(np.asarray(pixels, dtype=np.uint8)).save(path)


def read_png(path):
    """The picture of a PNG file, as an array of height by width by 3 numbers from 0 to 255."""
    with Image.open(path) as picture:
        return np.array(picture.convert("RGB"))
