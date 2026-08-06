from analyzer.normalizers.financial_statement_normalizer import (
    FinancialStatementNormalizer,
)


def test_financial_statement_normalizer_pipeline():

    mapped = {
        "income": "income_table",
        "balance": "balance_table",
        "cashflow": "cashflow_table",
    }

    normalizer = FinancialStatementNormalizer(mapped)

    result = normalizer.normalize()

    assert result["income"] == "income_table"
    assert result["balance"] == "balance_table"
    assert result["cashflow"] == "cashflow_table"