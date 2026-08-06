class DashboardEngine:
    """
    Creates a dashboard model for UI rendering.

    No calculations.
    No formatting.
    """

    def __init__(self, analysis):

        self.analysis = analysis or {}

    # =====================================================

    def build(self):

        return {
            "عنوان": "داشبورد تحلیل بنیادی CodalLab",

            "اطلاعات شرکت": self._header(),

            "امتیاز": self._score_card(),

            "سودآوری": self._profitability(),

            "نقدشوندگی": self._liquidity(),

            "توان مالی": self._solvency(),

            "ریسک": self.analysis.get(
                "risk",
                {},
            ),

            "تاریخچه": self.analysis.get(
                "historical",
                {},
            ),

            "تصمیم": self.analysis.get(
                "decision",
                {},
            ),
        }

    # -------------------------------------------------

    def _header(self):

        summary = self.analysis.get(
            "summary",
            {},
        )

        return {
            "company": summary.get("company"),
            "industry": summary.get("industry"),
        }

    # -------------------------------------------------

    def _score_card(self):

        return self.analysis.get(
            "score",
            {},
        )

    # -------------------------------------------------

    def _profitability(self):

        ratios = self.analysis.get(
            "ratios",
            {},
        )

        return {
            "roe": ratios.get("roe"),
            "roa": ratios.get("roa"),
            "gross_margin": ratios.get("gross_margin"),
            "net_margin": ratios.get("net_margin"),
        }

    # -------------------------------------------------

    def _liquidity(self):

        ratios = self.analysis.get(
            "ratios",
            {},
        )

        return {
            "current_ratio": ratios.get("current_ratio"),
            "quick_ratio": ratios.get("quick_ratio"),
        }

    # -------------------------------------------------

    def _solvency(self):

        ratios = self.analysis.get(
            "ratios",
            {},
        )

        return {
            "debt_ratio": ratios.get("debt_ratio"),
            "debt_to_equity": ratios.get("debt_to_equity"),
        }