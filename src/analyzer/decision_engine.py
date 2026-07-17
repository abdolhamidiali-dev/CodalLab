from analyzer.scoring_engine import ScoringEngine


class DecisionEngine:
    """
    Converts a fundamental score into
    an investment decision.
    """

    def __init__(self, metrics: dict):
        self.metrics = metrics or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        score = ScoringEngine(
            self.metrics
        ).calculate()

        decision = self._decision(score)

        rating = self._rating(score)

        return {
            "score": score,
            "decision": decision,
            "rating": rating,
        }

    # =====================================================
    # DECISION
    # =====================================================

    def _decision(self, score):

        if score >= 85:
            return "STRONG BUY"

        if score >= 70:
            return "BUY"

        if score >= 55:
            return "ACCUMULATE"

        if score >= 40:
            return "HOLD"

        if score >= 25:
            return "WATCH"

        return "AVOID"

    # =====================================================
    # RATING
    # =====================================================

    def _rating(self, score):

        if score >= 85:
            return "A+"

        if score >= 75:
            return "A"

        if score >= 65:
            return "B+"

        if score >= 55:
            return "B"

        if score >= 45:
            return "C+"

        if score >= 35:
            return "C"

        if score >= 25:
            return "D"

        return "F"