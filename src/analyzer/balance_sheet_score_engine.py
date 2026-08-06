class BalanceSheetScoreEngine:
    """
    Calculates a basic score from balance sheet KPIs and growth metrics.
    """

    def calculate(self, kpis: dict, growth: dict) -> dict:
        score = 0

        # Liquidity
        current_ratio = kpis.get("current_ratio")
        if current_ratio is not None and current_ratio >= 1.5:
            score += 30
        elif current_ratio is not None and current_ratio >= 1.0:
            score += 20

        # Leverage
        debt_ratio = kpis.get("debt_ratio")
        if debt_ratio is not None and debt_ratio <= 0.50:
            score += 25
        elif debt_ratio is not None and debt_ratio <= 0.70:
            score += 15

        # Capital strength
        equity_ratio = kpis.get("equity_ratio")
        if equity_ratio is not None and equity_ratio >= 0.50:
            score += 25
        elif equity_ratio is not None and equity_ratio >= 0.30:
            score += 15

        # Growth
        if (growth.get("total_assets_growth") or 0) > 0:
            score += 15

        if (growth.get("shareholders_equity_growth") or 0) > 0:
            score += 5

        return {
            "score": score,
            "max_score": 100,
        }