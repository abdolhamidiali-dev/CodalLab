class BalanceSheetKPIEngine:
    """
    Calculates basic KPIs from normalized balance sheet data.
    """

    @staticmethod
    def _safe_divide(numerator, denominator):
        if numerator is None or denominator in (None, 0):
            return None
        return numerator / denominator

    def analyze(self, normalized_data: dict) -> dict:
        current_assets = normalized_data.get("current_assets")
        current_liabilities = normalized_data.get("current_liabilities")
        total_assets = normalized_data.get("total_assets")
        total_liabilities = normalized_data.get("total_liabilities")
        shareholders_equity = normalized_data.get("shareholders_equity")
        cash = normalized_data.get("cash")

        return {
            "cash": cash,
            "current_assets": current_assets,
            "current_liabilities": current_liabilities,
            "total_assets": total_assets,
            "total_liabilities": total_liabilities,
            "shareholders_equity": shareholders_equity,
            "current_ratio": self._safe_divide(
                current_assets,
                current_liabilities,
            ),
            "debt_ratio": self._safe_divide(
                total_liabilities,
                total_assets,
            ),
            "equity_ratio": self._safe_divide(
                shareholders_equity,
                total_assets,
            ),
        }