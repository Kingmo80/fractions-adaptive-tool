"""
item_bank.py

Generates a small synthetic item bank tagged with skill id and 1PL
difficulty (b). This stands in for the pilot-calibrated 40-60 item bank
planned for Week 2 of the Lab 2 build plan; pilot testing has not yet
occurred, so difficulty values here are reasonable, hand-assigned
placeholders (per the Lab 2 proposal's own risk mitigation: synthetic
data in place of the calibration phase), not empirically fit parameters.
"""

ITEM_BANK = [
    # S1: like denominators
    {"id": "i1", "skill": "S1_like_denominators", "prompt": "1/5 + 2/5", "b": -1.5},
    {"id": "i2", "skill": "S1_like_denominators", "prompt": "4/7 - 1/7", "b": -1.2},
    {"id": "i3", "skill": "S1_like_denominators", "prompt": "3/8 + 2/8", "b": -1.0},

    # S2: find common denominator
    {"id": "i4", "skill": "S2_find_common_denom", "prompt": "LCD of 1/4 and 1/6", "b": -0.4},
    {"id": "i5", "skill": "S2_find_common_denom", "prompt": "LCD of 2/3 and 1/5", "b": -0.1},
    {"id": "i6", "skill": "S2_find_common_denom", "prompt": "LCD of 3/8 and 5/12", "b": 0.2},

    # S3: add unlike denominators
    {"id": "i7", "skill": "S3_add_unlike", "prompt": "1/3 + 1/4", "b": 0.3},
    {"id": "i8", "skill": "S3_add_unlike", "prompt": "2/5 + 1/3", "b": 0.6},
    {"id": "i9", "skill": "S3_add_unlike", "prompt": "3/8 + 5/12", "b": 0.9},

    # S4: subtract unlike denominators
    {"id": "i10", "skill": "S4_subtract_unlike", "prompt": "2/3 - 1/4", "b": 0.5},
    {"id": "i11", "skill": "S4_subtract_unlike", "prompt": "5/6 - 2/5", "b": 0.8},
    {"id": "i12", "skill": "S4_subtract_unlike", "prompt": "7/8 - 3/5", "b": 1.1},

    # S5: simplify result
    {"id": "i13", "skill": "S5_simplify_result", "prompt": "Simplify 6/8", "b": -0.2},
    {"id": "i14", "skill": "S5_simplify_result", "prompt": "Simplify 9/12", "b": 0.1},
    {"id": "i15", "skill": "S5_simplify_result", "prompt": "Simplify 10/15", "b": 0.3},
]


def items_for_skill(skill_id):
    return [item for item in ITEM_BANK if item["skill"] == skill_id]
