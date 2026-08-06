from dashboard.dashboard_formatter import DashboardFormatter


def test_dashboard_layout():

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
            "roa": 0.18,
            "gross_margin": 0.31,
            "net_margin": 0.17,
        },
        "risk": {},
        "historical": {},
        "decision": {},
    }

    dashboard = formatter.format(analysis)

    assert "header" in dashboard
    assert "score_card" in dashboard
    assert "profitability" in dashboard
    assert "risk" in dashboard
    assert "historical" in dashboard
    assert "decision" in dashboard

    profitability = dashboard["profitability"]

    assert profitability["roe"] == 0.25
    assert profitability["roa"] == 0.18
    assert profitability["gross_margin"] == 0.31
    assert profitability["net_margin"] == 0.17