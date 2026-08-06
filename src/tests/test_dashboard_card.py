from dashboard.dashboard_card import DashboardCard


def test_dashboard_card():

    card = DashboardCard(
        title="امتیاز بنیادی",
        value=92,
        subtitle="عالی",
        color="success",
    )

    data = card.to_dict()

    assert data["title"] == "امتیاز بنیادی"

    assert data["value"] == 92

    assert data["subtitle"] == "عالی"

    assert data["color"] == "success"