from reports.base_report_parser import BaseReportParser


def test_monthly_report_tables_exist():

    parser = BaseReportParser(
        "./downloads/fesabzevar.xlsx"
    )

    tables = parser.read_all()

    assert "Table 1" in tables
    assert "Table 2" in tables
    assert "Table 3" in tables
    assert "Table 4" in tables
    assert "Table 5" in tables

    assert len(tables["Table 1"]) > 0