"""
test_verification.py

Verification suite for Lab 3, Item 5. Each test states:
  - the input
  - the expected output, hand-worked from the formula in bkt.py / irt.py
  - the actual output from running the code
  - an assertion that they match within floating-point tolerance

Run with:  python3 -m pytest tests/test_verification.py -v
       or:  python3 tests/test_verification.py
"""

import sys
import os
import math

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bkt import BayesianKnowledgeTracer
from irt import probability_correct, mastery_to_theta, select_next_item

TOL = 1e-4


# ---------------------------------------------------------------------------
# BKT Test 1: single CORRECT answer, starting from p_init = 0.30
#
# Hand-worked:
#   P(L|correct) = 0.30*0.90 / (0.30*0.90 + 0.70*0.20)
#                = 0.27 / (0.27 + 0.14) = 0.27 / 0.41 = 0.658537
#   P(L_new)     = 0.658537 + (1 - 0.658537)*0.25
#                = 0.658537 + 0.341463*0.25
#                = 0.658537 + 0.085366 = 0.743902
# ---------------------------------------------------------------------------
def test_bkt_single_correct():
    tracer = BayesianKnowledgeTracer(p_init=0.30, p_transit=0.25, p_slip=0.10, p_guess=0.20)
    expected = 0.743902
    actual = tracer.update(correct=True)
    print(f"[BKT-1] input=P(L)=0.30,correct=True | expected={expected:.6f} | actual={actual:.6f}")
    assert math.isclose(actual, expected, abs_tol=TOL)


# ---------------------------------------------------------------------------
# BKT Test 2: single INCORRECT answer, starting from p_init = 0.30
#
# Hand-worked:
#   P(L|incorrect) = 0.30*0.10 / (0.30*0.10 + 0.70*0.80)
#                   = 0.03 / (0.03 + 0.56) = 0.03 / 0.59 = 0.050847
#   P(L_new)        = 0.050847 + (1 - 0.050847)*0.25
#                   = 0.050847 + 0.949153*0.25
#                   = 0.050847 + 0.237288 = 0.288136
# ---------------------------------------------------------------------------
def test_bkt_single_incorrect():
    tracer = BayesianKnowledgeTracer(p_init=0.30, p_transit=0.25, p_slip=0.10, p_guess=0.20)
    expected = 0.288136
    actual = tracer.update(correct=False)
    print(f"[BKT-2] input=P(L)=0.30,correct=False | expected={expected:.6f} | actual={actual:.6f}")
    assert math.isclose(actual, expected, abs_tol=TOL)


# ---------------------------------------------------------------------------
# BKT Test 3: two CONSECUTIVE correct answers (chained update / mastery approach)
#
# Hand-worked (continuing from Test 1's result of 0.743902 as the new prior):
#   P(L|correct) = 0.743902*0.90 / (0.743902*0.90 + 0.256098*0.20)
#                = 0.669512 / (0.669512 + 0.051220) = 0.669512/0.720732 = 0.928921
#   P(L_new)     = 0.928921 + (1 - 0.928921)*0.25
#                = 0.928921 + 0.071079*0.25
#                = 0.928921 + 0.017770 = 0.946691
#   (Not yet at the 0.95 mastery threshold after 2 correct answers -- a 3rd
#    correct answer is needed, which matches the simulate.py output.)
# ---------------------------------------------------------------------------
def test_bkt_two_consecutive_correct():
    tracer = BayesianKnowledgeTracer(p_init=0.30, p_transit=0.25, p_slip=0.10, p_guess=0.20)
    tracer.update(correct=True)   # first correct answer
    expected = 0.946691
    actual = tracer.update(correct=True)  # second correct answer
    print(f"[BKT-3] input=two consecutive correct from P(L)=0.30 | expected={expected:.6f} | actual={actual:.6f}")
    assert math.isclose(actual, expected, abs_tol=TOL)
    assert actual < 0.95, "Sanity check: should not yet have crossed mastery threshold"


# ---------------------------------------------------------------------------
# IRT Test 4: 1PL probability at theta = b (should be exactly 0.5)
#
# Hand-worked: P = 1 / (1 + e^0) = 1/2 = 0.5 exactly, for any theta=b.
# ---------------------------------------------------------------------------
def test_irt_equal_ability_difficulty():
    expected = 0.5
    actual = probability_correct(theta=1.0, b=1.0)
    print(f"[IRT-4] input=theta=1.0,b=1.0 | expected={expected} | actual={actual}")
    assert math.isclose(actual, expected, abs_tol=TOL)


# ---------------------------------------------------------------------------
# IRT Test 5: 1PL probability with theta > b (student more able than item difficulty)
#
# Hand-worked: theta=2, b=0 -> P = 1/(1+e^-2) = 1/(1+0.135335) = 1/1.135335 = 0.880797
# ---------------------------------------------------------------------------
def test_irt_ability_exceeds_difficulty():
    expected = 0.880797
    actual = probability_correct(theta=2.0, b=0.0)
    print(f"[IRT-5] input=theta=2.0,b=0.0 | expected={expected:.6f} | actual={actual:.6f}")
    assert math.isclose(actual, expected, abs_tol=TOL)


# ---------------------------------------------------------------------------
# IRT Test 6: logit transform of P(L)=0.70 to theta
#
# Hand-worked: theta = ln(0.70/0.30) = ln(2.333333) = 0.847298
# ---------------------------------------------------------------------------
def test_mastery_to_theta():
    expected = 0.847298
    actual = mastery_to_theta(0.70)
    print(f"[IRT-6] input=P(L)=0.70 | expected theta={expected:.6f} | actual theta={actual:.6f}")
    assert math.isclose(actual, expected, abs_tol=TOL)


# ---------------------------------------------------------------------------
# IRT Test 7: item selection picks the closest-difficulty item (max information)
#
# Input: theta = 0.85, candidate items with b in [-1.0, -0.4, 0.3, 0.9, 1.5]
# Hand-worked: |b-theta| = [1.85, 1.25, 0.55, 0.05, 0.65] -> minimum is b=0.9
# Expected: item with b=0.9 is selected.
# ---------------------------------------------------------------------------
def test_item_selection():
    candidates = [
        {"id": "a", "b": -1.0}, {"id": "b", "b": -0.4}, {"id": "c", "b": 0.3},
        {"id": "d", "b": 0.9}, {"id": "e", "b": 1.5},
    ]
    expected_id = "d"
    actual = select_next_item(theta=0.85, candidate_items=candidates)
    print(f"[IRT-7] input=theta=0.85,candidates b=[-1.0,-0.4,0.3,0.9,1.5] | expected id={expected_id} | actual id={actual['id']}")
    assert actual["id"] == expected_id


if __name__ == "__main__":
    tests = [
        test_bkt_single_correct,
        test_bkt_single_incorrect,
        test_bkt_two_consecutive_correct,
        test_irt_equal_ability_difficulty,
        test_irt_ability_exceeds_difficulty,
        test_mastery_to_theta,
        test_item_selection,
    ]
    passed = 0
    for t in tests:
        t()
        passed += 1
    print(f"\n{passed}/{len(tests)} verification tests passed.")
