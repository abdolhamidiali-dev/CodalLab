from analyzer.financial_statement_mapper import (
    FinancialStatementMapper,
)


def test_financial_statement_mapper_structure():

    mapper = FinancialStatementMapper(
        [
            "income statement",
            "balance sheet",
            "cash flow",
        ]
    )

    result = mapper.map()

    assert isinstance(result, dict)

    assert "income" in result

    assert "balance" in result

    assert "cashflow" in result


def test_financial_statement_mapper_detection():

    mapper = FinancialStatementMapper(
        [
            "income statement",
            "balance sheet",
            "cash flow",
        ]
    )

    result = mapper.map()

    assert result["income"] == "income statement"

    assert result["balance"] == "balance sheet"

    assert result["cashflow"] == "cash flow"