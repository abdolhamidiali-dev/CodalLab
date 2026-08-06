from dashboard.dashboard_formatter import DashboardFormatter


def test_dashboard_sections():

    formatter = DashboardFormatter()

    dashboard = formatter.format(
        {
            "summary": {},
            "score": {},
            "ratios": {},
            "risk": {},
            "historical": {},
            "decision": {},
        }
    )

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