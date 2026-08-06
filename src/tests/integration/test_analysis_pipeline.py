from analyzer.fundamental_engine import FundamentalEngine
from analyzer.fundamental_statement_engine import (
    FundamentalStatementEngine,
)


def test_analysis_pipeline_fundamental_flow():

    statements = FundamentalStatementEngine(
        income_data={
            "net_profit": 100
        },
        balance_data={
            "total_assets": 500
        },
        cashflow_data={
            "free_cashflow": 50
        },
    )

    fundamental = FundamentalEngine(
        statements=statements
    )

    result = fundamental.analyze()

    assert "financial_statements" in result

    assert (
        result["financial_statements"]
        ["income_statement"]["net_profit"]
        == 100
    )

    assert (
        result["financial_statements"]
        ["balance_sheet"]["total_assets"]
        == 500
    )

    assert (
        result["financial_statements"]
        ["cash_flow"]["free_cashflow"]
        == 50
    )