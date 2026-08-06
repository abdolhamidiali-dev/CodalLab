from analyzer.monthly_sales_kpi_engine import (
    MonthlySalesKPIEngine,
)


def test_monthly_sales_kpi_engine():

    products = [
        {
            "production": 100,
            "sales": 80,
            "revenue": 8000,
        },
        {
            "production": 200,
            "sales": 150,
            "revenue": 18000,
        },
    ]

    result = MonthlySalesKPIEngine(
        products
    ).calculate()

    assert result["product_count"] == 2
    assert result["total_production"] == 300
    assert result["total_sales"] == 230
    assert result["total_revenue"] == 26000
    assert result["average_price"] > 0