from reports.base_report_parser import BaseReportParser
from analyzer.monthly_sales_analysis_engine import (
    MonthlySalesAnalysisEngine,
)


def test_monthly_sales_kpi_engine():

    parser = BaseReportParser(
        "./src/downloads/fesabzevar.xlsx"
    )

    tables = parser.read_all()

    engine = MonthlySalesAnalysisEngine(
        tables["Table 1"]
    )

    result = engine.analyze()

    assert result["product_count"] > 0
    assert result["total_production"] > 0
    assert result["total_sales"] > 0
    assert result["total_revenue"] > 0

    average_price = (
        result["total_revenue"] / result["total_sales"]
    )

    assert average_price > 0