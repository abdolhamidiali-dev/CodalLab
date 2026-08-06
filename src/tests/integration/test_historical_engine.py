from pathlib import Path

from analyzer.historical_engine import HistoricalEngine
from reports.monthly_report_parser import MonthlyReportParser


FIXTURE = (
    Path(__file__).parent.parent
    / "fixtures"
    / "monthly"
    / "monthly_fesabzevar_n30.xlsx"
)


def test_historical_engine_analyze():

    parser = MonthlyReportParser(FIXTURE)

    tables = parser.read_all()

    assert tables

    dataframe = next(iter(tables.values()))

    history = [
        {"table": dataframe},
        {"table": dataframe},
        {"table": dataframe},
    ]

    engine = HistoricalEngine(history)

    result = engine.analyze()

    assert isinstance(result, dict)

    assert result["months"] == 3

    assert "revenue_trend" in result
    assert "production_trend" in result
    assert "sales_trend" in result
    assert "price_trend" in result

    assert "average_revenue_growth" in result
    assert "average_production_growth" in result
    assert "average_sales_growth" in result
    assert "average_selling_price" in result

    assert "trend_score" in result