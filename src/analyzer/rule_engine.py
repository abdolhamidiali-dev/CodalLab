class RuleEngine:
    """
    Rule Engine

    تمامی قوانین تحلیل بنیادی در این کلاس قرار می‌گیرند.
    DecisionEngine فقط این قوانین را اجرا می‌کند.
    """

    def __init__(self, metrics):

        self.metrics = metrics
        self.score = 50
        self.reasons = []

    # -------------------------------------------------
    # PUBLIC
    # -------------------------------------------------

    def run(self):

        self._revenue_rule()
        self._production_rule()
        self._sales_rule()
        self._inventory_rule()

        self.score = max(0, min(self.score, 100))

        return {
            "score": self.score,
            "reasons": self.reasons,
        }

    # -------------------------------------------------
    # Revenue
    # -------------------------------------------------

    def _revenue_rule(self):

        value = self.metrics.get("revenue_growth")

        if value is None:
            return

        if value >= 50:
            self.score += 15
            self.reasons.append("Excellent revenue growth")

        elif value >= 20:
            self.score += 10
            self.reasons.append("Good revenue growth")

        elif value < 0:
            self.score -= 15
            self.reasons.append("Negative revenue growth")

    # -------------------------------------------------
    # Production
    # -------------------------------------------------

    def _production_rule(self):

        value = self.metrics.get("production_growth")

        if value is None:
            return

        if value >= 15:
            self.score += 10
            self.reasons.append("Strong production growth")

        elif value >= 0:
            self.score += 5
            self.reasons.append("Positive production growth")

        else:
            self.score -= 10
            self.reasons.append("Production declined")

    # -------------------------------------------------
    # Sales
    # -------------------------------------------------

    def _sales_rule(self):

        value = self.metrics.get("sales_growth")

        if value is None:
            return

        if value >= 15:
            self.score += 10
            self.reasons.append("Strong sales growth")

        elif value >= 0:
            self.score += 5
            self.reasons.append("Positive sales growth")

        else:
            self.score -= 10
            self.reasons.append("Sales declined")

    # -------------------------------------------------
    # Inventory
    # -------------------------------------------------

    def _inventory_rule(self):

        value = self.metrics.get("inventory_change")

        if value is None:
            return

        if value < 0:
            self.score += 5
            self.reasons.append("Inventory decreased")

        else:
            self.score -= 5
            self.reasons.append("Inventory increased")