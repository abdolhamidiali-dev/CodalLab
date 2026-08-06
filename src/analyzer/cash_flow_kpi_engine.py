class CashFlowKPIEngine:
    """
    Calculates basic KPIs from normalized cash flow data.
    """

    @staticmethod
    def _safe_divide(numerator, denominator):
        if numerator is None or denominator in (None, 0):
            return None
        return numerator / denominator

    def analyze(self, normalized_data: dict) -> dict:
        operating_cash_flow = normalized_data.get("operating_cash_flow")
        investing_cash_flow = normalized_data.get("investing_cash_flow")
        financing_cash_flow = normalized_data.get("financing_cash_flow")
        net_cash_flow = normalized_data.get("net_cash_flow")

        return {
            "operating_cash_flow": operating_cash_flow,
            "investing_cash_flow": investing_cash_flow,
            "financing_cash_flow": financing_cash_flow,
            "net_cash_flow": net_cash_flow,
            "operating_cash_flow_ratio": self._safe_divide(
                operating_cash_flow,
                net_cash_flow,
            ),
            "investing_cash_flow_ratio": self._safe_divide(
                investing_cash_flow,
                net_cash_flow,
            ),
            "financing_cash_flow_ratio": self._safe_divide(
                financing_cash_flow,
                net_cash_flow,
            ),
        }