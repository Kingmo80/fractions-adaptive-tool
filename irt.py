"""
irt.py

One-parameter logistic (1PL / Rasch) Item Response Theory model, used here
purely for ITEM SELECTION (not for the mastery update itself, which is
handled by bkt.py). This mirrors the Lab 2 proposal: BKT drives the
probability-based mastery estimate; IRT calibrates item difficulty against
that estimate to pick the most informative next problem.

1PL model:

    P(correct | theta, b) = 1 / (1 + e^(-(theta - b)))

where:
    theta = student ability (log-odds scale)
    b     = item difficulty (same log-odds scale)

Fisher information for the 1PL model is:

    I(theta) = P(theta,b) * (1 - P(theta,b))

which is maximized when P = 0.5, i.e. when theta = b. So the most
informative next item for a student is the item whose difficulty b is
closest to the student's current ability estimate theta.

Bridging BKT's P(L) (mastery probability, 0-1) to an IRT ability scale
(theta, unbounded) uses the logit transform:

    theta = ln( P(L) / (1 - P(L)) )

This is the standard log-odds transform and is exact, not an approximation.

Simplification note: a full IRT-based adaptive test would re-estimate theta
directly from response patterns via maximum likelihood across many items.
This prototype instead derives theta from the BKT posterior via the logit
transform above -- a simplified, single-parameter bridge between the two
models rather than an independent theta estimation procedure.
"""

import math


def probability_correct(theta: float, b: float) -> float:
    """1PL probability of a correct response given ability theta and
    item difficulty b."""
    return 1 / (1 + math.exp(-(theta - b)))


def mastery_to_theta(p_mastery: float) -> float:
    """Convert a BKT mastery probability P(L) in (0,1) to an IRT ability
    theta via the logit (log-odds) transform."""
    # Clamp to avoid log(0) / division by zero at the boundaries
    p = min(max(p_mastery, 1e-6), 1 - 1e-6)
    return math.log(p / (1 - p))


def select_next_item(theta: float, candidate_items: list) -> dict:
    """Given a student's ability estimate theta and a list of candidate
    items (each a dict with at least a 'b' difficulty key), return the
    item whose difficulty is closest to theta -- i.e. the item that
    maximizes 1PL Fisher information, since I(theta) is maximized at b=theta.
    """
    if not candidate_items:
        raise ValueError("candidate_items must be non-empty")
    return min(candidate_items, key=lambda item: abs(item["b"] - theta))
