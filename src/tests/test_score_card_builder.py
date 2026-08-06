from dashboard.score_card_builder import ScoreCardBuilder


def test_score_card_builder():

    builder = ScoreCardBuilder()

    analysis = {
        "score": {
            "score": 91,
            "grade": "A+",
        }
    }

    card = builder.build(
        analysis
    )

    assert card["title"] == "امتیاز بنیادی"

    assert card["value"] == 91

    assert card["subtitle"] == "A+"

    assert card["color"] == "success"