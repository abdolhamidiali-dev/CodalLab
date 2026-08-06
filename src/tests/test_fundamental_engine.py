from analyzer.fundamental_engine import FundamentalEngine
from analyzer.fundamental_statement_engine import (
    FundamentalStatementEngine,
)


def test_fundamental_engine_structure():

    engine = FundamentalEngine()

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "financial_statements" in result

    assert "ratios" in result

    assert "score" in result

    assert "valuation" in result


def test_fundamental_engine_data_access():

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

    engine = FundamentalEngine(
        statements=statements
    )

    result = engine.analyze()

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