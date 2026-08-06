from services.financial_analysis_service import (
    FinancialAnalysisService,
)


class FinancialAnalysisController:
    """
    Presentation layer controller.

    Responsibility:
        - Receive analysis request
        - Call service layer
        - Return report

    No financial calculation here.
    """

    def __init__(self):

        self.service = (
            FinancialAnalysisService()
        )

    def analyze(
        self,
        symbol: str,
        scores: dict,
    ):

        return self.service.analyze(
            symbol,
            scores,
        )