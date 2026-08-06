class FundamentalReportEngine:
    """
    Creates final fundamental analysis report.

    Responsibility:
        - Format analysis output
        - Prepare readable report structure

    No financial calculation here.
    """

    def generate(
        self,
        analysis_result: dict,
    ) -> dict:

        ratios = analysis_result.get(
            "ratios",
            {},
        )

        score = analysis_result.get(
            "score",
            {},
        )

        financial = analysis_result.get(
            "financial",
            None,
        )

        profitability = {
            "roe": ratios.get("roe"),
            "roa": ratios.get("roa"),
            "gross_margin": ratios.get("gross_margin"),
            "net_margin": ratios.get("net_margin"),
        }

        liquidity = {
            "current_ratio": ratios.get("current_ratio"),
            "quick_ratio": ratios.get("quick_ratio"),
        }

        solvency = {
            "debt_ratio": ratios.get("debt_ratio"),
            "debt_to_equity": ratios.get("debt_to_equity"),
        }

        score_card = {
            "score": score.get(
                "score",
                0,
            ),
            "grade": score.get(
                "grade",
            ),
        }

        return {

            "header": {
                "company": None,
                "industry": None,
            },

            "score_card": score_card,

            "profitability": profitability,

            "liquidity": liquidity,

            "solvency": solvency,

            "ratios": ratios,

            "financial_ratios": ratios,

            "components": score.get(
                "components",
                [],
            ),

            "financial": financial,

        }