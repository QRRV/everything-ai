# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Tools for a simulated world, from the Everything AI course (lesson causal-project-effect). sim is short for
simulation.
Hulpmiddelen voor een gesimuleerde wereld, van de Everything AI-course (les causal-project-effect). sim is kort voor
simulatie."""
import numpy as np


def order(parents):
    """The names of a network in an order in which every node comes after all of its parents."""
    out = []
    while len(out) < len(parents):
        ready = [node for node in parents if node not in out and all(parent in out for parent in parents[node])]
        if not ready:
            raise ValueError("the arrows go round in a circle")
        out = out + ready
    return out


def numbers(names, n, seed):
    """n dictionaries, one for each person, from every name to a random number between 0 and 1."""
    rng = np.random.default_rng(seed)
    return [dict(zip(names, row)) for row in rng.random((n, len(names))).tolist()]


def simulate(network, draw, n, seed):
    """n people drawn from the network, each with draw(network, numbers) and random numbers of their own."""
    return [draw(network, person) for person in numbers(list(network["parents"]), n, seed)]


def gap(people, cause, effect):
    """The raw comparison: the share of people with effect True among those with cause True, minus the same share
    among those with cause False. nan when one of the two groups is empty."""
    yes = [person[effect] for person in people if person[cause]]
    no = [person[effect] for person in people if not person[cause]]
    if not yes or not no:
        return float("nan")
    return sum(yes) / len(yes) - sum(no) / len(no)
