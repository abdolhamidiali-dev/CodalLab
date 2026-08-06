from ranking.ranking_engine import RankingEngine


def test_ranking_engine_structure():

    engine = RankingEngine()

    result = engine.rank()

    assert isinstance(result, dict)

    assert "company" in result
    assert "rank" in result
    assert "score" in result


def test_ranking_engine_placeholders():

    engine = RankingEngine()

    result = engine.rank()

    assert result["company"] is None
    assert result["rank"] is None
    assert result["score"] is None