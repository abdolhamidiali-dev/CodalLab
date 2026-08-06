from dashboard.dashboard_schema import DashboardSchema


class DashboardFormatter:
    """
    Converts analysis results into dashboard structure.

    No calculations.
    """

    def format(self, analysis):

        dashboard = DashboardSchema.create()

        # ==========================================
        # Header
        # ==========================================

        dashboard["header"] = {
            "company": analysis.get(
                "summary",
                {},
            ).get(
                "company"
            ),
            "industry": analysis.get(
                "summary",
                {},
            ).get(
                "industry"
            ),
        }

        # ==========================================
        # Score Card
        # ==========================================

        dashboard["score_card"] = analysis.get(
            "score",
            {},
        )

        # ==========================================
        # Profitability
        # ==========================================

        dashboard["profitability"] = {
            "roe": analysis.get(
                "ratios",
                {},
            ).get(
                "roe"
            ),
            "roa": analysis.get(
                "ratios",
                {},
            ).get(
                "roa"
            ),
            "gross_margin": analysis.get(
                "ratios",
                {},
            ).get(
                "gross_margin"
            ),
            "net_margin": analysis.get(
                "ratios",
                {},
            ).get(
                "net_margin"
            ),
        }

        # ==========================================
        # Liquidity
        # ==========================================

        dashboard["liquidity"] = {
            "current_ratio": analysis.get(
                "ratios",
                {},
            ).get(
                "current_ratio"
            ),
            "quick_ratio": analysis.get(
                "ratios",
                {},
            ).get(
                "quick_ratio"
            ),
        }

        # ==========================================
        # Solvency
        # ==========================================

        dashboard["solvency"] = {
            "debt_ratio": analysis.get(
                "ratios",
                {},
            ).get(
                "debt_ratio"
            ),
            "debt_to_equity": analysis.get(
                "ratios",
                {},
            ).get(
                "debt_to_equity"
            ),
        }

        # ==========================================
        # Growth
        # ==========================================

        dashboard["growth"] = analysis.get(
            "growth",
            {},
        )

        # ==========================================
        # Valuation
        # ==========================================

        dashboard["valuation"] = analysis.get(
            "valuation",
            {},
        )

        # ==========================================
        # Risk
        # ==========================================

        dashboard["risk"] = analysis.get(
            "risk",
            {},
        )

        # ==========================================
        # Historical
        # ==========================================

        dashboard["historical"] = analysis.get(
            "historical",
            {},
        )

        # ==========================================
        # Decision
        # ==========================================

        dashboard["decision"] = analysis.get(
            "decision",
            {},
        )

        return dashboard