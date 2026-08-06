from reports.base_report_parser import BaseReportParser
from analyzer.monthly_sales_analysis_engine import (
    MonthlySalesAnalysisEngine,
)


def test_monthly_sales_summary_engine():

    parser = BaseReportParser(
        "./src/downloads/fesabzevar.xlsx"
    )

    tables = parser.read_all()

    engine = MonthlySalesAnalysisEngine(
        tables["Table 1"]
    )

    result = engine.analyze()

    products = result["products"]

    assert result["product_count"] > 0

    assert any(
        p["revenue"] is not None
        for p in products
    )