"""
simulate.py

Runs the core adaptive loop end-to-end for one synthetic student, to
demonstrate the three mathematical foundations working together:

  1. Skill graph determines which skill is currently eligible.
  2. IRT (1PL) selects the most informative next item for that skill,
     given the student's current ability estimate (derived from BKT).
  3. BKT updates the posterior mastery probability given correctness,
     and decides whether to advance the student to the next skill.

Student responses are simulated (correct with probability = the item's
1PL probability given a fixed "true ability" for this synthetic student),
since real pilot data collection (Lab 2, Week 4) has not yet occurred.
"""

import random
from skill_graph import SkillGraph
from bkt import BayesianKnowledgeTracer
from irt import probability_correct, mastery_to_theta, select_next_item
from item_bank import items_for_skill

random.seed(7)  # reproducible synthetic run


def simulate_student(true_ability=0.2, max_attempts_per_skill=12):
    graph = SkillGraph()
    mastered = set()
    log = []

    while len(mastered) < len(graph.skills):
        available = graph.next_available_skills(mastered)
        if not available:
            break
        skill_id = available[0]

        tracer = BayesianKnowledgeTracer()
        attempts = 0

        while not tracer.has_mastered() and attempts < max_attempts_per_skill:
            theta_est = mastery_to_theta(tracer.p_l)
            candidates = items_for_skill(skill_id)
            item = select_next_item(theta_est, candidates)

            # Simulate the student's response using their *true* ability
            # against this item's difficulty (ground truth the tracer
            # doesn't get to see directly -- it only sees correct/incorrect).
            p_true = probability_correct(true_ability, item["b"])
            correct = random.random() < p_true

            new_p_l = tracer.update(correct)
            attempts += 1

            log.append({
                "skill": skill_id,
                "attempt": attempts,
                "item": item["id"],
                "item_b": item["b"],
                "theta_est_before": round(theta_est, 3),
                "correct": correct,
                "p_mastery_after": round(new_p_l, 4),
            })

        if tracer.has_mastered():
            mastered.add(skill_id)
            log.append({"event": f"MASTERED {skill_id} after {attempts} attempts"})
        else:
            log.append({"event": f"STALLED on {skill_id} after {attempts} attempts "
                                  f"(p_mastery={tracer.p_l:.3f}) -- routed to worked example"})
            break  # prototype stops here; production tool would provide a worked example and retry

    return log, mastered


if __name__ == "__main__":
    log, mastered = simulate_student()
    for entry in log:
        print(entry)
    print("\nSkills mastered this session:", mastered)
