from analyzer.monthly_sales_growth_engine import (
    MonthlySalesGrowthEngine,
)


def test_monthly_sales_growth_engine():

    current = {
        "total_production": 120,
        "total_sales": 100,
        "total_revenue": 1500,
        "average_price": 15,
    }

    previous = {
        "total_production": 100,
        "total_sales": 80,
        "total_revenue": 1200,
        "average_price": 12,
    }

    result = MonthlySalesGrowthEngine(
        current,
        previous,
    ).calculate()

    assert result["production_growth"] == 20
    assert result["sales_growth"] == 25
    assert result["revenue_growth"] == 25
    assert result["price_growth"] == 25