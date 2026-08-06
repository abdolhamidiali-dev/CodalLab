from analyzer.ratio_engine import RatioEngine


def test_ratio_engine_structure():

    engine = RatioEngine()

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "current_ratio" in result
    assert "quick_ratio" in result
    assert "debt_ratio" in result
    assert "debt_to_equity" in result

    assert "gross_margin" in result
    assert "net_margin" in result
    assert "roe" in result
    assert "roa" in result


def test_ratio_engine_placeholders():

    engine = RatioEngine()

    result = engine.analyze()

    assert result["current_ratio"] is None
    assert result["quick_ratio"] is None
    assert result["debt_ratio"] is None
    assert result["debt_to_equity"] is None

    assert result["gross_margin"] is None
    assert result["net_margin"] is None
    assert result["roe"] is None
    assert result["roa"] is None