class CashFlowScoreEngine:
    """
    Calculates a basic score from cash flow KPIs and growth metrics.
    """

    def calculate(self, kpis: dict, growth: dict) -> dict:
        score = 0

        # Operating cash flow quality
        operating_ratio = kpis.get("operating_cash_flow_ratio")
        if operating_ratio is not None and operating_ratio >= 1.0:
            score += 40

        # Investing cash flow
        investing_ratio = kpis.get("investing_cash_flow_ratio")
        if investing_ratio is not None and investing_ratio < 0:
            score += 20

        # Financing cash flow
        financing_ratio = kpis.get("financing_cash_flow_ratio")
        if financing_ratio is not None and financing_ratio <= 0.30:
            score += 20

        # Growth
        if (growth.get("operating_cash_flow_growth") or 0) > 0:
            score += 10

        if (growth.get("net_cash_flow_growth") or 0) > 0:
            score += 10

        return {
            "score": score,
            "max_score": 100,
        }