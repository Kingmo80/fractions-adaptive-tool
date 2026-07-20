# Mathematical Implementation Writeup

## 1. Bayesian Knowledge Tracing

**Formula (Corbett & Anderson, 1994):**

P(L_n | correct) = [P(L_n) * (1 - P(S))] / [P(L_n) * (1 - P(S)) + (1 - P(L_n)) * P(G)]

P(L_n | incorrect) = [P(L_n) * P(S)] / [P(L_n) * P(S) + (1 - P(L_n)) * (1 - P(G))]

P(L_n+1) = P(L_n | evidence) + (1 - P(L_n | evidence)) * P(T)

**Implementation:** `src/bkt.py`, class `BayesianKnowledgeTracer`, method `update()`.
This is a direct, unsimplified implementation of the formula above. The one
simplification relative to a production system is that P(T), P(S), P(G) are
fixed constants per skill rather than values empirically calibrated from
pilot response data (that calibration is deferred to the pilot milestone).

## 2. Item Response Theory (1PL)

**Formula:**

P(correct | theta, b) = 1 / (1 + e^-(theta - b))

**Implementation:** `src/irt.py`, function `probability_correct()`.

Item selection uses the fact that 1PL Fisher information I(theta) =
P(theta,b)(1-P(theta,b)) is maximized when theta = b, so the most
informative next item is the one whose difficulty is closest to the
student's ability estimate. Implemented in `select_next_item()`.

**Bridge between BKT and IRT:** the proposal states IRT calibrates item
difficulty "in conjunction with each student's own estimated ability
level." Ability (theta) is derived from the BKT mastery probability P(L)
via the logit transform theta = ln(P(L)/(1-P(L))), implemented in
`mastery_to_theta()`. This is a simplification: a full IRT system would
estimate theta independently via maximum-likelihood estimation across
response patterns, rather than deriving it from a separate BKT posterior.

## 3. Skill Graph

Implemented in `src/skill_graph.py` as a dictionary-based directed acyclic
graph: each skill lists its prerequisite skill IDs, and
`next_available_skills()` returns skills whose prerequisites are all in the
student's mastered set. This is a simplified 5-node graph (Lab 2 named the
full domain as fraction arithmetic broadly); it demonstrates the
sequencing logic without yet encoding the full 40-60 item domain model.
