"""
bkt.py

Bayesian Knowledge Tracing (BKT), following the standard four-parameter
formulation from Corbett & Anderson (1994).

State variable:
    P(L_n)  = probability the student has mastered the skill BEFORE
              attempt n (the "prior" going into that attempt)

Fixed parameters (per skill), estimated in this prototype rather than
pilot-calibrated, since pilot data collection has not yet occurred
(per Lab 2 risk mitigation: synthetic values stand in for calibration data):
    P(T) = P_transit  = probability of learning the skill on this attempt,
                         given it was not already mastered
    P(S) = P_slip     = probability of an incorrect answer despite mastery
    P(G) = P_guess    = probability of a correct answer despite non-mastery

Update rule (Bayes' theorem applied twice per attempt):

  Step 1 - conditioning on the observed evidence (correct/incorrect):

    P(L_n | correct)   = P(L_n) * (1 - P(S))
                          -----------------------------------------------
                          P(L_n)*(1-P(S)) + (1-P(L_n))*P(G)

    P(L_n | incorrect) = P(L_n) * P(S)
                          -----------------------------------------------
                          P(L_n)*P(S) + (1-P(L_n))*(1-P(G))

  Step 2 - applying the learning transition to get the prior for attempt n+1:

    P(L_{n+1}) = P(L_n | evidence) + (1 - P(L_n | evidence)) * P(T)

This is the exact Corbett & Anderson (1994) update equation; no simplification
has been made to this formula itself. What IS simplified relative to a
production system: parameters are fixed constants per skill (not
per-item), and are not empirically calibrated from pilot data
(that calibration step is deferred, per the Lab 2 build plan, to the
Week 4 pilot milestone).
"""


class BayesianKnowledgeTracer:
    def __init__(self, p_init=0.30, p_transit=0.25, p_slip=0.10, p_guess=0.20,
                 mastery_threshold=0.95):
        self.p_l = p_init                 # current P(L_n), the running posterior/prior
        self.p_transit = p_transit
        self.p_slip = p_slip
        self.p_guess = p_guess
        self.mastery_threshold = mastery_threshold
        self.history = [p_init]           # trace of P(L) after each update, for verification/plots

    def update(self, correct: bool) -> float:
        """Apply one Bayesian update given whether the student's answer was
        correct. Returns the new P(L_{n+1})."""
        p_l = self.p_l
        s = self.p_slip
        g = self.p_guess
        t = self.p_transit

        if correct:
            numerator = p_l * (1 - s)
            denominator = p_l * (1 - s) + (1 - p_l) * g
        else:
            numerator = p_l * s
            denominator = p_l * s + (1 - p_l) * (1 - g)

        p_l_given_evidence = numerator / denominator

        # Learning transition
        new_p_l = p_l_given_evidence + (1 - p_l_given_evidence) * t

        self.p_l = new_p_l
        self.history.append(new_p_l)
        return new_p_l

    def has_mastered(self) -> bool:
        return self.p_l >= self.mastery_threshold
