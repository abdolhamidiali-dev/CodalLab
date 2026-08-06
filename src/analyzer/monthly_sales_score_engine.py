class MonthlySalesScoreEngine:
    """
    Scores monthly sales performance.
    """

    def __init__(self, kpis, growth):

        self.kpis = kpis or {}
        self.growth = growth or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def calculate(self):

        score = 0

        if (self.growth.get("revenue_growth") or 0) > 0:
            score += 30

        if (self.growth.get("sales_growth") or 0) > 0:
            score += 25

        if (self.growth.get("production_growth") or 0) > 0:
            score += 20

        if (self.growth.get("price_growth") or 0) > 0:
            score += 25

        return {
            "score": score,
            "grade": self._grade(score),
        }

    # =====================================================
    # HELPERS
    # =====================================================

    def _grade(self, score):

        if score >= 80:
            return "A"

        if score >= 60:
            return "B"

        if score >= 40:
            return "C"

        return "D"