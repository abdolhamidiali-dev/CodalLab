from dashboard.dashboard_labels import DashboardLabels


def test_dashboard_labels():

    assert DashboardLabels.get("company") == "نام شرکت"

    assert DashboardLabels.get("roe") == "بازده حقوق صاحبان سهام"

    assert DashboardLabels.get("hold") == "نگهداری"

    assert DashboardLabels.get("unknown") == "unknown"