from dashboard.score_card_builder import ScoreCardBuilder


class DashboardLayout:
    """
    Dashboard Layout Builder

    This class only arranges dashboard sections.

    No calculations.
    No rendering.
    """

    def __init__(self):

        self.score_builder = ScoreCardBuilder()

    def build(self, analysis):

        return {

            "top_cards": [

                self.score_builder.build(
                    analysis
                ),

            ],

            "left_panel": {

                "profitability": analysis.get(
                    "profitability",
                    {},
                ),

                "risk": analysis.get(
                    "risk",
                    {},
                ),

            },

            "center_panel": {

                "historical": analysis.get(
                    "historical",
                    {},
                ),

            },

            "right_panel": {

                "decision": analysis.get(
                    "decision",
                    {},
                ),

            },

        }