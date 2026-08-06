class CompositeScoreEngine:
    """
    Combines different analysis layers
    into a final investment score.

    Components:

        Financial Strength : 40%
        Operational Momentum: 30%
        Historical Trend   : 20%
        Risk Control       : 10%

    Output:
        total_score
        grade
        components
    """

    def __init__(
        self,
        financial_score=0,
        operational_score=0,
        trend_score=0,
        risk_score=0,
    ):

        self.financial_score = financial_score or 0
        self.operational_score = operational_score or 0
        self.trend_score = trend_score or 0
        self.risk_score = risk_score or 0


    # =====================================================
    # PUBLIC
    # =====================================================

    def calculate(self):

        total = (

            self.financial_score * 0.40

            +

            self.operational_score * 0.30

            +

            self.trend_score * 0.20

            +

            self.risk_score * 0.10

        )


        total = round(total)


        return {

            "total_score": total,

            "grade": self._grade(total),

            "components": {

                "financial": self.financial_score,

                "operational": self.operational_score,

                "trend": self.trend_score,

                "risk": self.risk_score,

            },
        }


    # =====================================================
    # GRADE
    # =====================================================

    def _grade(self, score):

        if score >= 90:
            return "A+"

        if score >= 80:
            return "A"

        if score >= 70:
            return "B"

        if score >= 60:
            return "C"

        if score >= 50:
            return "D"

        return "F"