from dashboard.dashboard_theme import DashboardTheme


def test_dashboard_theme():

    assert DashboardTheme.color("background") == "#111827"

    assert DashboardTheme.color("success") == "#16A34A"

    assert DashboardTheme.font("title") == "Vazirmatn"

    assert DashboardTheme.font("number") == "IRANSansX"