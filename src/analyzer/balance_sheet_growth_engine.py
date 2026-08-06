class BalanceSheetGrowthEngine:
    """
    Calculates growth rates between two normalized balance sheets.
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
            "cash_growth": self._growth(
                previous_data.get("cash"),
                current_data.get("cash"),
            ),
            "current_assets_growth": self._growth(
                previous_data.get("current_assets"),
                current_data.get("current_assets"),
            ),
            "total_assets_growth": self._growth(
                previous_data.get("total_assets"),
                current_data.get("total_assets"),
            ),
            "total_liabilities_growth": self._growth(
                previous_data.get("total_liabilities"),
                current_data.get("total_liabilities"),
            ),
            "shareholders_equity_growth": self._growth(
                previous_data.get("shareholders_equity"),
                current_data.get("shareholders_equity"),
            ),
        }