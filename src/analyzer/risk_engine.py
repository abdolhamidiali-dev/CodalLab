class RiskEngine:
    """
    Calculates company risk score.

    Output:
        risk_score : 0-100
        grade
        warnings
    """


    def __init__(
        self,
        ratios=None,
        operational=None,
    ):

        self.ratios = ratios or {}

        self.operational = operational or {}



    def calculate(self):

        score = 100

        warnings = []


        # =====================================================
        # Debt Risk
        # =====================================================

        debt_ratio = self.ratios.get(
            "debt_ratio"
        )

        if debt_ratio is not None:

            if debt_ratio > 0.70:

                score -= 25

                warnings.append(
                    "High debt ratio"
                )

            elif debt_ratio > 0.50:

                score -= 10

                warnings.append(
                    "Moderate debt level"
                )



        # =====================================================
        # Liquidity Risk
        # =====================================================

        current_ratio = self.ratios.get(
            "current_ratio"
        )


        if current_ratio is not None:

            if current_ratio < 1:

                score -= 25

                warnings.append(
                    "Weak liquidity"
                )

            elif current_ratio < 1.5:

                score -= 10

                warnings.append(
                    "Average liquidity"
                )



        # =====================================================
        # Profitability Risk
        # =====================================================

        roe = self.ratios.get(
            "roe"
        )

        net_margin = self.ratios.get(
            "net_margin"
        )


        if roe is not None:

            if roe < 0.10:

                score -= 15

                warnings.append(
                    "Low ROE"
                )


        if net_margin is not None:

            if net_margin < 0.05:

                score -= 15

                warnings.append(
                    "Low profit margin"
                )



        # =====================================================
        # Operational Risk
        # =====================================================

        production_growth = self.operational.get(
            "production_growth"
        )

        if production_growth is not None:

            if production_growth < 0:

                score -= 10

                warnings.append(
                    "Production declining"
                )



        # =====================================================
        # Final
        # =====================================================

        score = max(
            score,
            0
        )


        if score >= 85:

            grade = "LOW"

        elif score >= 70:

            grade = "MEDIUM"

        elif score >= 50:

            grade = "HIGH"

        else:

            grade = "VERY HIGH"



        return {

            "risk_score": score,

            "grade": grade,

            "warnings": warnings,

        }