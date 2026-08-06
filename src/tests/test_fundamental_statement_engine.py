from analyzer.fundamental_statement_engine import (
    FundamentalStatementEngine,
)


def test_fundamental_statement_engine_structure():

    engine = FundamentalStatementEngine()

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "income_statement" in result

    assert "balance_sheet" in result

    assert "cash_flow" in result


def test_fundamental_statement_engine_data_access():

    engine = FundamentalStatementEngine(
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

    result = engine.analyze()

    assert (
        result["income_statement"]["net_profit"]
        == 100
    )

    assert (
        result["balance_sheet"]["total_assets"]
        == 500
    )

    assert (
        result["cash_flow"]["free_cashflow"]
        == 50
    )