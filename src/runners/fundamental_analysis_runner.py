from controllers.financial_analysis_controller import (
    FinancialAnalysisController,
)


class FundamentalAnalysisRunner:
    """
    Entry point for running fundamental analysis.

    Flow:

        Runner
          |
          v
        Controller
          |
          v
        Service
          |
          v
        Fundamental Report
    """

    def __init__(self):

        self.controller = (
            FinancialAnalysisController()
        )

    def run(
        self,
        symbol: str,
        scores: dict,
    ):

        return self.controller.analyze(
            symbol,
            scores,
        )