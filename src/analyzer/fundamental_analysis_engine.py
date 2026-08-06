from analyzer.ratio_engine import RatioEngine
from analyzer.fundamental_scoring_engine import (
    FundamentalScoringEngine,
)
from analyzer.fundamental_report_engine import (
    FundamentalReportEngine,
)

from models.financial_data import (
    FinancialData,
)


class FundamentalAnalysisEngine:
    """
    Main orchestrator for fundamental analysis.
    """

    def __init__(self):

        self.scoring_engine = (
            FundamentalScoringEngine()
        )

        self.report_engine = (
            FundamentalReportEngine()
        )

    def analyze(
        self,
        income_statement,
        balance_sheet,
        cash_flow,
        scores,
    ):

        print("DEBUG INCOME:", income_statement)
        print("DEBUG BALANCE:", balance_sheet)
        print("DEBUG CASHFLOW:", cash_flow)

        financial = FinancialData()

        financial.income.__dict__.update(
            income_statement.get(
                "normalized",
                {},
            )
        )

        financial.balance.__dict__.update(
            balance_sheet.get(
                "normalized",
                {},
            )
        )

        financial.cashflow.__dict__.update(
            cash_flow.get(
                "normalized",
                {},
            )
        )

        print("DEBUG FINANCIAL:", financial)

        ratio_engine = RatioEngine(
            financial
        )

        ratios = ratio_engine.analyze()

        score = self.scoring_engine.analyze(
            scores.get("income_statement"),
            scores.get("balance_sheet"),
            scores.get("cash_flow"),
            ratios,
        )

        analysis_result = {
            "financial": financial,
            "ratios": ratios,
            "score": score,
        }

        return self.report_engine.generate(
            analysis_result
        )