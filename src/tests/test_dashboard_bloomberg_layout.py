from dashboard.dashboard_formatter import DashboardFormatter


def test_dashboard_bloomberg_layout():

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

    expected_sections = [
        "header",
        "score_card",
        "profitability",
        "risk",
        "historical",
        "decision",
    ]

    for section in expected_sections:
        assert section in dashboard