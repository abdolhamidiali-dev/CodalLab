from analyzer.financial_statement_analysis_engine import (
    FinancialStatementAnalysisEngine,
)

from analyzer.fundamental_statement_engine import (
    FundamentalStatementEngine,
)

from analyzer.fundamental_engine import (
    FundamentalEngine,
)


def test_financial_statement_full_pipeline():

    tables = [
        "income statement",
        "balance sheet",
        "cash flow",
    ]

    analysis = FinancialStatementAnalysisEngine(
        tables
    ).analyze()

    statements = FundamentalStatementEngine(
        sections=analysis
    )

    fundamental = FundamentalEngine(
        statements=statements
    )

    result = fundamental.analyze()

    assert "financial_statements" in result

    assert (
        result["financial_statements"]
        ["income_statement"]
        is not None
    )

    assert (
        result["financial_statements"]
        ["balance_sheet"]
        is not None
    )

    assert (
        result["financial_statements"]
        ["cash_flow"]
        is not None
    )