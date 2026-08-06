from analyzer.cashflow_engine import CashFlowEngine


def test_cashflow_engine_structure():

    engine = CashFlowEngine()

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "operating_cashflow" in result
    assert "investing_cashflow" in result
    assert "financing_cashflow" in result
    assert "free_cashflow" in result


def test_cashflow_engine_placeholders():

    engine = CashFlowEngine()

    result = engine.analyze()

    assert result["operating_cashflow"] is None
    assert result["investing_cashflow"] is None
    assert result["financing_cashflow"] is None
    assert result["free_cashflow"] is None