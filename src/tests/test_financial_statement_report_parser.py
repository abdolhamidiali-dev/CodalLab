from reports.financial_statement_report_parser import (
    FinancialStatementReportParser,
)


def test_financial_statement_report_parser_structure(tmp_path):

    file = tmp_path / "test.xlsx"

    file.write_bytes(b"")

    parser = FinancialStatementReportParser(file)

    assert hasattr(parser, "parse")


def test_financial_statement_report_parser_inheritance(tmp_path):

    file = tmp_path / "test.xlsx"

    file.write_bytes(b"")

    parser = FinancialStatementReportParser(file)

    assert isinstance(
        parser,
        FinancialStatementReportParser,
    )