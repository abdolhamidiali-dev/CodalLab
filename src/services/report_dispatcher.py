class ReportDispatcher:
    """
    Dispatch reports to the appropriate analysis engine.
    """

    def dispatch(self, report_type: str, dataframe):

        report_type = (report_type or "").lower()

        if report_type == "monthly":
            from analyzer.monthly_engine import MonthlyEngine
            return MonthlyEngine(dataframe).analyze()

        if report_type == "quarterly":
            from analyzer.quarterly_engine import QuarterlyEngine
            return QuarterlyEngine(dataframe).analyze()

        if report_type == "balance":
            from analyzer.balance_sheet_engine import BalanceSheetEngine
            return BalanceSheetEngine(dataframe).analyze()

        if report_type == "cashflow":
            from analyzer.cashflow_engine import CashFlowEngine
            return CashFlowEngine(dataframe).analyze()

        if report_type == "income":
            from analyzer.income_statement_engine import IncomeStatementEngine
            return IncomeStatementEngine(dataframe).analyze()

        raise ValueError(
            f"Unsupported report type: {report_type}"
        )
