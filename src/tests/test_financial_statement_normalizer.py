from analyzer.normalizers.financial_statement_normalizer import (
    FinancialStatementNormalizer,
)


def test_financial_statement_normalizer_structure():

    normalizer = FinancialStatementNormalizer({})

    result = normalizer.normalize()

    assert isinstance(result, dict)


def test_financial_statement_normalizer_passthrough():

    data = {
        "income": "income_table",
        "balance": "balance_table",
        "cashflow": "cashflow_table",
    }

    normalizer = FinancialStatementNormalizer(data)

    result = normalizer.normalize()

    assert result["income"] == "income_table"
    assert result["balance"] == "balance_table"
    assert result["cashflow"] == "cashflow_table"