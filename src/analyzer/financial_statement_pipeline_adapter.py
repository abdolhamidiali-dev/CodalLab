from analyzer.fundamental_analysis_pipeline import (
    FundamentalAnalysisPipeline,
)

from models.financial_data import (
    FinancialData,
)


class FinancialStatementPipelineAdapter:
    """
    Converts FinancialData
    into pipeline input.
    """

    def __init__(self):

        self.pipeline = FundamentalAnalysisPipeline()

    def run(
        self,
        financial: FinancialData,
        scores: dict,
    ):

        income_statement = {
            "normalized": financial.income,
        }

        balance_sheet = {
            "normalized": financial.balance,
        }

        cash_flow = {
            "normalized": financial.cashflow,
        }

        return self.pipeline.run(
            income_statement,
            balance_sheet,
            cash_flow,
            scores,
        )