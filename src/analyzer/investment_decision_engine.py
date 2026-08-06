class InvestmentDecisionEngine:
    """
    Converts composite investment score
    into final decision.

    Output:
        BUY
        HOLD
        WATCH
        AVOID
    """

    def __init__(
        self,
        composite_score=0,
        ratios=None,
        historical=None,
    ):

        self.composite_score = (
            composite_score or 0
        )

        self.ratios = (
            ratios or {}
        )

        self.historical = (
            historical or {}
        )


    # =====================================================
    # PUBLIC
    # =====================================================

    def decide(self):

        reasons = []


        # -------------------------
        # Score Evaluation
        # -------------------------

        score = self.composite_score


        if score >= 85:

            decision = "BUY"

            reasons.append(
                "Strong composite investment score"
            )


        elif score >= 70:

            decision = "HOLD"

            reasons.append(
                "Acceptable composite score"
            )


        elif score >= 50:

            decision = "WATCH"

            reasons.append(
                "Investment requires monitoring"
            )


        else:

            decision = "AVOID"

            reasons.append(
                "Weak investment profile"
            )


        # -------------------------
        # Additional Signals
        # -------------------------

        roe = self.ratios.get(
            "roe"
        )


        if roe is not None:

            if roe >= 0.20:

                reasons.append(
                    "Good ROE"
                )

            else:

                reasons.append(
                    "Low ROE"
                )


        trend = self.historical.get(
            "trend_score"
        )


        if trend is not None:

            if trend >= 80:

                reasons.append(
                    "Positive historical trend"
                )

            else:

                reasons.append(
                    "Weak historical trend"
                )


        return {

            "decision": decision,

            "confidence": score,

            "score": score,

            "reasons": reasons,

        }