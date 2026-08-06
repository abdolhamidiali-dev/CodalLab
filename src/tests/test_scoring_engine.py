from analyzer.scoring_engine import ScoringEngine


def test_scoring_engine_output_structure():

    metrics = {
        "revenue_growth": 30,
        "sales_growth": 20,
        "production_growth": 10,
        "inventory_ratio": 5,
        "price_growth": 15,
    }

    engine = ScoringEngine(metrics)

    result = engine.score()

    assert isinstance(result, dict)

    assert "score" in result
    assert "grade" in result

    assert 0 <= result["score"] <= 100


def test_scoring_engine_grade():

    metrics = {
        "revenue_growth": 50,
        "sales_growth": 50,
        "production_growth": 50,
        "inventory_ratio": -1,
        "price_growth": 50,
    }

    engine = ScoringEngine(metrics)

    result = engine.score()

    assert result["score"] == 100
    assert result["grade"] == "A+"