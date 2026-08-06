class MonthlySalesGrowthEngine:
    """
    Calculates growth metrics from KPI values.
    """

    def __init__(self, current, previous):

        self.current = current or {}
        self.previous = previous or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def calculate(self):

        return {
            "production_growth": self._growth(
                self.current.get("total_production"),
                self.previous.get("total_production"),
            ),
            "sales_growth": self._growth(
                self.current.get("total_sales"),
                self.previous.get("total_sales"),
            ),
            "revenue_growth": self._growth(
                self.current.get("total_revenue"),
                self.previous.get("total_revenue"),
            ),
            "price_growth": self._growth(
                self.current.get("average_price"),
                self.previous.get("average_price"),
            ),
        }

    # =====================================================
    # HELPERS
    # =====================================================

    def _growth(self, current, previous):

        if current is None or previous is None:
            return None

        if previous == 0:
            return None

        return ((current - previous) / previous) * 100