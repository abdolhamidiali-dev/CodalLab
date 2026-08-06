class CashFlowGrowthEngine:
    """
    Calculates growth rates between two normalized cash flow statements.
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
            "operating_cash_flow_growth": self._growth(
                previous_data.get("operating_cash_flow"),
                current_data.get("operating_cash_flow"),
            ),
            "investing_cash_flow_growth": self._growth(
                previous_data.get("investing_cash_flow"),
                current_data.get("investing_cash_flow"),
            ),
            "financing_cash_flow_growth": self._growth(
                previous_data.get("financing_cash_flow"),
                current_data.get("financing_cash_flow"),
            ),
            "net_cash_flow_growth": self._growth(
                previous_data.get("net_cash_flow"),
                current_data.get("net_cash_flow"),
            ),
        }