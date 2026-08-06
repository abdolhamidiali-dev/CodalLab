from dashboard.dashboard_builder import DashboardBuilder


def test_dashboard_builder():

    builder = DashboardBuilder()

    analysis = {
        "summary": {"company": "فسبزوار"},
        "score": {"score": 81},
        "ratios": {"roe": 0.25},
        "risk": {},
        "historical": {},
        "decision": {},
    }

    dashboard = builder.build(
        analysis
    )

    assert dashboard["header"]["company"] == "فسبزوار"

    assert dashboard["score_card"]["score"] == 81

    assert dashboard["profitability"]["roe"] == 0.25