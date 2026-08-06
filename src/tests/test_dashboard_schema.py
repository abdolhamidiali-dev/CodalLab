from dashboard.dashboard_schema import DashboardSchema


def test_dashboard_schema():

    dashboard = DashboardSchema.create()

    assert isinstance(
        dashboard,
        dict,
    )

    assert "header" in dashboard

    assert "score_card" in dashboard

    assert "profitability" in dashboard

    assert "liquidity" in dashboard

    assert "solvency" in dashboard

    assert "growth" in dashboard

    assert "valuation" in dashboard

    assert "risk" in dashboard

    assert "historical" in dashboard

    assert "decision" in dashboard

    assert "charts" in dashboard

    assert "alerts" in dashboard

    assert "footer" in dashboard