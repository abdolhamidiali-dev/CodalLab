from reports.base_report_parser import BaseReportParser

from analyzer.monthly_sales_analysis_engine import (
    MonthlySalesAnalysisEngine,
)


def test_monthly_sales_pipeline():

    parser = BaseReportParser(
        "./src/downloads/fesabzevar.xlsx"
    )

    tables = parser.read_all()

    engine = MonthlySalesAnalysisEngine(
        tables["Table 1"]
    )

    result = engine.analyze()

    assert "products" in result
    assert "kpis" in result
    assert "growth" in result
    assert "score" in result

    assert result["kpis"]["product_count"] > 0