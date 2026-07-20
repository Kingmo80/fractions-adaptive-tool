# Adaptive Tool for Fractions Instruction (Middle School)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Kingmo80/fractions-adaptive-tool/blob/main/notebook/adaptive_fractions_prototype.ipynb)

**Repository:** https://github.com/Kingmo80/fractions-adaptive-tool
**Course:** Math 5389-115, Mathematical Foundations of AI for Mathematics Education
**Author:** Zack Moyambo
**Instructor:** Dr. Mienie Roberts

## What this is

A prototype adaptive learning engine for addition/subtraction of fractions
with unlike denominators (target standard: 5.NF.A.1, applied as 6th-grade
remediation). The tool combines three mathematical foundations:

1. **Bayesian Knowledge Tracing (BKT)** — updates a probabilistic estimate
   of a student's mastery of a skill after every response, following
   Corbett & Anderson (1994).
2. **1-Parameter Logistic IRT (1PL / Rasch model)** — selects the next
   practice item by matching item difficulty to the student's current
   ability estimate, maximizing the statistical information gained from
   each attempt.
3. **Skill Graph** — sequences five fraction-arithmetic skills as a
   prerequisite DAG, gating access to later skills until earlier ones
   are mastered.

## Status

Working core-loop prototype. Pilot testing with real students has **not**
yet occurred (planned for the pilot milestone); the current run uses a
simulated student and a hand-assigned (not empirically calibrated) item
bank, per the risk mitigation described in the Lab 2 proposal.

## Repository structure

```
src/
  skill_graph.py   - skill prerequisite graph
  bkt.py           - Bayesian Knowledge Tracing engine
  irt.py           - 1PL IRT item-selection logic
  item_bank.py     - synthetic item bank (15 items, 5 skills)
  simulate.py       - runs the full adaptive loop end-to-end
tests/
  test_verification.py - hand-worked math verification (7 test cases)
```

## Running it

```bash
cd src
python3 simulate.py            # run one simulated adaptive session

cd ..
python3 tests/test_verification.py   # run math verification suite
# or: python3 -m pytest tests/test_verification.py -v
```

## Mathematical foundations → code map

See `docs/math_writeup.md` for the full mapping of each formula named in
the Lab 2 proposal to the specific function that implements it, and the
Lab 3 report for verification results and the current build plan status.

## References

Corbett, A. T., & Anderson, J. R. (1994). Knowledge tracing: Modeling the
acquisition of procedural knowledge. *User Modeling and User-Adapted
Interaction, 4*(4), 253–278. https://doi.org/10.1007/BF01099821
