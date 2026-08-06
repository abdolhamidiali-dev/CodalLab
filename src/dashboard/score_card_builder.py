from dashboard.dashboard_card import DashboardCard
from dashboard.dashboard_labels import DashboardLabels


class ScoreCardBuilder:
    """
    Builds the main Fundamental Score card.
    """

    def build(self, analysis):

        score = analysis.get(
            "score",
            {},
        )

        card = DashboardCard(
            title=DashboardLabels.get(
                "fundamental_score"
            ),
            value=score.get(
                "score"
            ),
            subtitle=score.get(
                "grade"
            ),
            color="success",
        )

        return card.to_dict()