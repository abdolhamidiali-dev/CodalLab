from dashboard.dashboard_formatter import DashboardFormatter


def test_dashboard_formatter():

    formatter = DashboardFormatter()

    analysis = {
        "summary": {
            "company": "فسبزوار",
            "industry": "فولاد",
        },
        "score": {
            "score": 81,
            "grade": "A",
        },
        "ratios": {
            "roe": 0.25,
        },
        "risk": {},
        "historical": {},
        "decision": {},
    }

    dashboard = formatter.format(
        analysis
    )

    assert isinstance(
        dashboard,
        dict,
    )

    assert "header" in dashboard

    assert "score_card" in dashboard

    assert "profitability" in dashboard

    assert "risk" in dashboard

    assert "historical" in dashboard

    assert "decision" in dashboard

    assert isinstance(
        dashboard["profitability"],
        dict,
    )