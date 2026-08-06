class IncomeStatementScoreEngine:
    """
    Calculates a simple score from income statement KPIs and growth metrics.
    """

    def calculate(self, kpis: dict, growth: dict) -> dict:
        score = 0

        # Profitability
        if (kpis.get("gross_margin") or 0) > 0.30:
            score += 25

        if (kpis.get("operating_margin") or 0) > 0.15:
            score += 25

        if (kpis.get("net_margin") or 0) > 0.10:
            score += 25

        # Growth
        if (growth.get("revenue_growth") or 0) > 0:
            score += 10

        if (growth.get("net_profit_growth") or 0) > 0:
            score += 15

        return {
            "score": score,
            "max_score": 100,
        }