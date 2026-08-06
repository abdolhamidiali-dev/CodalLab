from dashboard.dashboard_schema import DashboardSchema


class DashboardBuilder:
    """
    Builds dashboard using the standard schema.

    No calculations.
    No formatting.
    """

    def build(self, analysis):

        dashboard = DashboardSchema.create()

        dashboard["header"] = analysis.get(
            "summary",
            {},
        )

        dashboard["score_card"] = analysis.get(
            "score",
            {},
        )

        dashboard["profitability"] = analysis.get(
            "ratios",
            {},
        )

        dashboard["risk"] = analysis.get(
            "risk",
            {},
        )

        dashboard["historical"] = analysis.get(
            "historical",
            {},
        )

        dashboard["decision"] = analysis.get(
            "decision",
            {},
        )

        return dashboard