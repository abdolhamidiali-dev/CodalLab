from database.financial_data_repository import (
    FinancialDataRepository,
)

from analyzer.fundamental_analysis_pipeline import (
    FundamentalAnalysisPipeline,
)

from services.financial_analysis_workflow import (
    FinancialAnalysisWorkflow,
)


class FinancialAnalysisService:
    """
    Application service for financial analysis.
    """

    def __init__(self):

        self.repository = FinancialDataRepository()

        self.workflow = FinancialAnalysisWorkflow()

        self.pipeline = FundamentalAnalysisPipeline()

    def prepare(
        self,
        symbol: str,
        raw_statements: dict,
    ):

        return self.workflow.execute(
            symbol,
            raw_statements,
        )

    def analyze(
        self,
        symbol: str,
        scores: dict,
    ):

        financial_data = self.repository.get(symbol)

        if financial_data is None:
            return {
                "error": "Financial data not found",
            }

        result = self.pipeline.run(
            financial_data.get(
                "income_statement",
                {},
            ),
            financial_data.get(
                "balance_sheet",
                {},
            ),
            financial_data.get(
                "cash_flow",
                {},
            ),
            scores,
        )

        print()
        print("=" * 60)
        print("FUNDAMENTAL RESULT DEBUG")
        print("=" * 60)
        print(type(result))
        print(result)
        print("=" * 60)
        print()

        return result