from pathlib import Path

from analyzer.monthly_engine import MonthlyEngine
from reports.monthly_report_parser import MonthlyReportParser


FIXTURE = (
    Path(__file__).parent.parent
    / "fixtures"
    / "monthly"
    / "monthly_fesabzevar_n30.xlsx"
)


def test_monthly_engine_analyze():

    parser = MonthlyReportParser(FIXTURE)

    tables = parser.read_all()

    assert tables

    dataframe = next(iter(tables.values()))

    engine = MonthlyEngine(dataframe)

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "summary" in result
    assert "metrics" in result
    assert "score" in result

    assert isinstance(result["summary"], dict)
    assert isinstance(result["metrics"], dict)
    assert isinstance(result["score"], dict)

    assert result["summary"]["rows"] > 0