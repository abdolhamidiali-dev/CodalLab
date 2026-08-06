from analyzer.income_statement_engine import IncomeStatementEngine
from analyzer.balance_sheet_engine import BalanceSheetEngine
from analyzer.cashflow_engine import CashFlowEngine


class FundamentalStatementEngine:
    """
    Connects financial statement engines.

    Responsibility:
        Combine:
        - Income Statement
        - Balance Sheet
        - Cash Flow

    This engine does not calculate scores.
    """

    def __init__(
        self,
        income_data=None,
        balance_data=None,
        cashflow_data=None,
        sections=None,
    ):

        if sections:

            income_data = sections.get("income")

            balance_data = sections.get("balance")

            cashflow_data = sections.get("cashflow")

        self.income_engine = IncomeStatementEngine(
            income_data
        )

        self.balance_engine = BalanceSheetEngine(
            balance_data
        )

        self.cashflow_engine = CashFlowEngine(
            cashflow_data
        )

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        return {
            "income_statement":
                self.income_engine.analyze(),

            "balance_sheet":
                self.balance_engine.analyze(),

            "cash_flow":
                self.cashflow_engine.analyze(),
        }