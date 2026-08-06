from analyzer.valuation_engine import ValuationEngine


def test_valuation_engine_structure():

    engine = ValuationEngine()

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "fair_value" in result
    assert "pe_value" in result
    assert "ev_ebitda_value" in result
    assert "margin_of_safety" in result


def test_valuation_engine_placeholders():

    engine = ValuationEngine()

    result = engine.analyze()

    assert result["fair_value"] is None
    assert result["pe_value"] is None
    assert result["ev_ebitda_value"] is None
    assert result["margin_of_safety"] is None