"""
skill_graph.py

Represents the fraction addition/subtraction domain (target standard: 5.NF.A.1,
applied here as 6th-grade remediation) as a directed acyclic graph of skills.
Each node is a skill a student must master before moving to skills that
depend on it. This is a simplified graph: 5 skills, linear-with-one-branch
structure, sufficient to demonstrate the sequencing logic without building
out the full 40-60 item domain model from the Lab 2 timeline.
"""

class SkillGraph:
    def __init__(self):
        # Each skill: id -> {"name": str, "prereqs": [skill_id, ...]}
        self.skills = {
            "S1_like_denominators": {
                "name": "Add/subtract fractions with LIKE denominators",
                "prereqs": [],
            },
            "S2_find_common_denom": {
                "name": "Find a common denominator for two unlike fractions",
                "prereqs": ["S1_like_denominators"],
            },
            "S3_add_unlike": {
                "name": "Add fractions with unlike denominators",
                "prereqs": ["S2_find_common_denom"],
            },
            "S4_subtract_unlike": {
                "name": "Subtract fractions with unlike denominators",
                "prereqs": ["S2_find_common_denom"],
            },
            "S5_simplify_result": {
                "name": "Simplify the resulting fraction to lowest terms",
                "prereqs": ["S3_add_unlike", "S4_subtract_unlike"],
            },
        }

    def prereqs_met(self, skill_id, mastered_set):
        """Return True if all prerequisites for skill_id are in mastered_set."""
        return all(p in mastered_set for p in self.skills[skill_id]["prereqs"])

    def next_available_skills(self, mastered_set):
        """Return skills whose prerequisites are satisfied but that are not
        yet mastered themselves."""
        return [
            sid for sid in self.skills
            if sid not in mastered_set and self.prereqs_met(sid, mastered_set)
        ]
