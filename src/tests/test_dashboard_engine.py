from dashboard.dashboard_engine import DashboardEngine


def test_dashboard_build():

    analysis = {
        "summary": {
            "company": "فسبزوار",
        },

        "score": {
            "score": 81,
        },

        "ratios": {
            "roe": 0.28,
            "roa": 0.17,
            "gross_margin": 0.42,
            "net_margin": 0.19,
            "current_ratio": 1.75,
            "quick_ratio": 1.21,
        },

        "risk": {
            "grade": "MEDIUM",
        },

        "historical": {
            "trend": "UP",
        },

        "decision": {
            "decision": "HOLD",
        },
    }

    dashboard = DashboardEngine(
        analysis
    ).build()

    assert dashboard["عنوان"] == "داشبورد تحلیل بنیادی CodalLab"

    assert "اطلاعات شرکت" in dashboard

    assert "امتیاز" in dashboard

    assert "سودآوری" in dashboard

    assert "نقدشوندگی" in dashboard

    assert "ریسک" in dashboard

    assert "تصمیم" in dashboard