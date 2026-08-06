from reports.financial_statement import FinancialStatementParser


def test_financial_statement_parser():

    tables = [
        "income statement",
        "balance sheet",
        "cash flow",
    ]

    parser = FinancialStatementParser(tables)

    result = parser.parse()

    assert isinstance(result, dict)

    assert result["table_count"] == 3

    assert result["tables"] == tables


def test_financial_statement_table_access():

    tables = [
        "table1",
        "table2",
    ]

    parser = FinancialStatementParser(tables)

    assert parser.table(0) == "table1"

    assert parser.table(1) == "table2"

    assert parser.table(5) is None


def test_financial_statement_exists():

    tables = [
        "table1",
    ]

    parser = FinancialStatementParser(tables)

    assert parser.exists(0)

    assert not parser.exists(2)