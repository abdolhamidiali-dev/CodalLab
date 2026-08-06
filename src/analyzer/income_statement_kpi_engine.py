class IncomeStatementKPIEngine:
    """
    Calculates basic KPIs from normalized income statement data.
    """

    @staticmethod
    def _safe_margin(numerator, denominator):
        if denominator in (None, 0):
            return None
        if numerator is None:
            return None
        return numerator / denominator

    def analyze(self, normalized_data: dict) -> dict:
        revenue = normalized_data.get("revenue")
        gross_profit = normalized_data.get("gross_profit")
        operating_profit = normalized_data.get("operating_profit")
        net_profit = normalized_data.get("net_profit")

        return {
            "revenue": revenue,
            "gross_profit": gross_profit,
            "operating_profit": operating_profit,
            "net_profit": net_profit,
            "gross_margin": self._safe_margin(gross_profit, revenue),
            "operating_margin": self._safe_margin(operating_profit, revenue),
            "net_margin": self._safe_margin(net_profit, revenue),
        }