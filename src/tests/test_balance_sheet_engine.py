from analyzer.balance_sheet_engine import BalanceSheetEngine


def test_balance_sheet_engine_structure():

    engine = BalanceSheetEngine()

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "total_assets" in result
    assert "total_liabilities" in result
    assert "total_equity" in result

    assert "current_ratio" in result
    assert "debt_ratio" in result
    assert "debt_to_equity" in result


def test_balance_sheet_engine_placeholders():

    engine = BalanceSheetEngine()

    result = engine.analyze()

    assert result["total_assets"] is None
    assert result["total_liabilities"] is None
    assert result["total_equity"] is None