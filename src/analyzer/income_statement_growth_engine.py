class IncomeStatementGrowthEngine:
    """
    Calculates growth rates between two normalized income statements.
    """

    @staticmethod
    def _growth(previous, current):
        if previous in (None, 0):
            return None
        if current is None:
            return None

        return (current - previous) / previous

    def analyze(self, previous_data: dict, current_data: dict) -> dict:
        return {
            "revenue_growth": self._growth(
                previous_data.get("revenue"),
                current_data.get("revenue"),
            ),
            "gross_profit_growth": self._growth(
                previous_data.get("gross_profit"),
                current_data.get("gross_profit"),
            ),
            "operating_profit_growth": self._growth(
                previous_data.get("operating_profit"),
                current_data.get("operating_profit"),
            ),
            "net_profit_growth": self._growth(
                previous_data.get("net_profit"),
                current_data.get("net_profit"),
            ),
        }