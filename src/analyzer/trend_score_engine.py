class TrendScoreEngine:
    """
    Converts historical trends into a trend score (0-100).
    """

    def __init__(self, trend: dict):

        self.trend = trend or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def score(self):

        total = 0
        maximum = 0

        total += self._trend_points(
            self.trend.get("revenue_trend")
        )
        maximum += 25

        total += self._trend_points(
            self.trend.get("sales_trend")
        )
        maximum += 25

        total += self._trend_points(
            self.trend.get("production_trend")
        )
        maximum += 25

        total += self._trend_points(
            self.trend.get("price_trend")
        )
        maximum += 25

        final_score = round(total / maximum * 100)

        return {
            "trend_score": final_score,
            "trend_grade": self._grade(final_score),
        }

    # =====================================================
    # HELPERS
    # =====================================================

    def _trend_points(self, value):

        if value == "UP":
            return 25

        if value == "FLAT":
            return 15

        if value == "DOWN":
            return 5

        return 10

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