from analyzer.financial_statement_analysis_engine import (
    FinancialStatementAnalysisEngine,
)


def test_financial_statement_analysis_engine_structure():

    engine = FinancialStatementAnalysisEngine(
        [
            "income statement",
            "balance sheet",
            "cash flow",
        ]
    )

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "income" in result

    assert "balance" in result

    assert "cashflow" in result


def test_financial_statement_analysis_engine_mapping():

    engine = FinancialStatementAnalysisEngine(
        [
            "income statement",
            "balance sheet",
            "cash flow",
        ]
    )

    result = engine.analyze()

    assert result["income"] == "income statement"

    assert result["balance"] == "balance sheet"

    assert result["cashflow"] == "cash flow"