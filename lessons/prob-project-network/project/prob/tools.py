# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Tools for your Bayesian network, from the Everything AI course (lesson prob-project-network).
Hulpmiddelen voor je Bayesian network, van de Everything AI-course (les prob-project-network)."""


def situations(names):
    """Every situation of yes-no nodes: a list of dictionaries from each name to True or False, 2 ** len(names) in all."""
    out = [{}]
    for name in names:
        longer = []
        for situation in out:
            for value in (True, False):
                new = dict(situation)
                new[name] = value
                longer.append(new)
        out = longer
    return out


def fits(situation, evidence):
    """Whether a situation agrees with everything in evidence, a dictionary from some of the names to True or False."""
    for name in evidence:
        if situation[name] != evidence[name]:
            return False
    return True


def row(situation, parents):
    """The row of a table for this situation: the values of the parents, in order, as a tuple."""
    return tuple(situation[parent] for parent in parents)
