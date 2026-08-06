from analyzer.monthly_sales_score_engine import (
    MonthlySalesScoreEngine,
)


def test_monthly_sales_score_engine():

    kpis = {
        "total_revenue": 1000,
    }

    growth = {
        "production_growth": 20,
        "sales_growth": 25,
        "revenue_growth": 30,
        "price_growth": 10,
    }

    result = MonthlySalesScoreEngine(
        kpis,
        growth,
    ).calculate()

    assert result["score"] == 100
    assert result["grade"] == "A"