from analyzer.fundamental_statement_engine import (
    FundamentalStatementEngine,
)


class FundamentalEngine:
    """
    Fundamental Analysis Aggregator Engine

    Combines:
    - Financial Statements
    - Ratios
    - Scoring
    - Valuation
    """

    def __init__(
        self,
        statements=None,
        ratios=None,
        score=None,
        valuation=None,
    ):

        self.statements = statements
        self.ratios = ratios
        self.score = score
        self.valuation = valuation

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        statement_result = None

        if self.statements:

            statement_result = (
                self.statements.analyze()
            )

        return {
            "financial_statements":
                statement_result,

            "ratios":
                self.ratios,

            "score":
                self.score,

            "valuation":
                self.valuation,
        }