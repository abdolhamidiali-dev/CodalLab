class FundamentalScoringEngine:
    """
    Calculates overall fundamental score from financial analysis outputs.
    """

    def analyze(
        self,
        income_statement: dict,
        balance_sheet: dict,
        cash_flow: dict,
        ratios: dict,
    ) -> dict:
        scores = []

        self._add_score(scores, income_statement)
        self._add_score(scores, balance_sheet)
        self._add_score(scores, cash_flow)

        ratio_score = self._ratio_score(ratios)

        if ratio_score is not None:
            scores.append(ratio_score)

        if not scores:
            return {
                "score": 0,
                "grade": "F",
            }

        final_score = round(sum(scores) / len(scores))

        return {
            "score": final_score,
            "grade": self._grade(final_score),
            "components": scores,
        }

    def _add_score(self, scores, data):

        if not data:
            return

        score = data.get("score")

        if score is not None:
            scores.append(score)

    def _ratio_score(self, ratios):

        if not ratios:
            return None

        score = 0
        count = 0

        for value in ratios.values():

            if value is None:
                continue

            count += 1

            if value > 0:
                score += 100

        if count == 0:
            return None

        return score / count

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