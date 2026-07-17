class ScoringEngine:
    """
    Converts raw metrics into a fundamental score (0-100).
    """

    def __init__(self, metrics: dict):

        self.metrics = metrics or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def score(self):

        total = 0
        maximum = 0

        total += self._revenue_growth()
        maximum += 20

        total += self._sales_growth()
        maximum += 20

        total += self._production_growth()
        maximum += 20

        total += self._inventory()
        maximum += 20

        total += self._price_growth()
        maximum += 20

        final_score = round(total / maximum * 100)

        return {
            "score": final_score,
            "grade": self._grade(final_score),
        }

    # =====================================================
    # REVENUE
    # =====================================================

    def _revenue_growth(self):

        value = self.metrics.get("revenue_growth")

        return self._score_growth(value)

    # =====================================================
    # SALES
    # =====================================================

    def _sales_growth(self):

        value = self.metrics.get("sales_growth")

        return self._score_growth(value)

    # =====================================================
    # PRODUCTION
    # =====================================================

    def _production_growth(self):

        value = self.metrics.get("production_growth")

        return self._score_growth(value)

    # =====================================================
    # INVENTORY
    # =====================================================

    def _inventory(self):

        value = self.metrics.get("inventory_ratio")

        if value is None:
            return 10

        if value < 0:
            return 20

        if value < 10:
            return 15

        if value < 20:
            return 10

        return 5

    # =====================================================
    # PRICE
    # =====================================================

    def _price_growth(self):

        value = self.metrics.get("price_growth")

        return self._score_growth(value)

    # =====================================================
    # SHARED
    # =====================================================

    def _score_growth(self, value):

        if value is None:
            return 10

        if value >= 50:
            return 20

        if value >= 30:
            return 18

        if value >= 20:
            return 16

        if value >= 10:
            return 14

        if value >= 0:
            return 12

        if value >= -10:
            return 8

        if value >= -20:
            return 5

        return 2

    # =====================================================
    # GRADE
    # =====================================================

    def _grade(self, score):

        if score >= 90:
            return "A+"

        if score >= 80:
            return "A"

        if score >= 70:
            return "B"

        if score >= 60:
            return "C"

        if score >= 50:
            return "D"

        return "F"
