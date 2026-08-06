from services.parser_factory import ParserFactory

from analyzer.monthly import analyze_monthly

from analyzer.financial_statement_analysis_engine import (
    FinancialStatementAnalysisEngine,
)

from analyzer.fundamental_engine import FundamentalEngine

from analyzer.fundamental_statement_engine import (
    FundamentalStatementEngine,
)

from dashboard.dashboard_engine import DashboardEngine


class AnalysisService:
    """
    Responsible for parsing reports and running analysis.
    """

    def analyze(
        self,
        report_path,
        report_type="monthly",
    ):

        print(">>> AnalysisService START")
        print(report_type)

        parser = ParserFactory.create(
            report_type,
            report_path,
        )

        tables = parser.read_all()

        print("=" * 60)
        print("TABLE KEYS")
        print("=" * 60)

        for key in tables.keys():
            print(repr(key))

        print("=" * 60)

        if not tables:
            return None

        first_sheet = next(iter(tables.values()))

        analysis_result = None

        statements = None

        # ==============================================
        # MONTHLY
        # ==============================================

        if report_type == "monthly":

            analysis_result = analyze_monthly(
                first_sheet
            )

            statements = FundamentalStatementEngine(
                income_data=analysis_result
            )

        # ==============================================
        # FINANCIAL STATEMENT
        # ==============================================

        elif report_type == "financial":

            sections = FinancialStatementAnalysisEngine(
                tables
            ).analyze()

            statements = FundamentalStatementEngine(
                sections=sections
            )

        fundamental = FundamentalEngine(
            statements=statements
        ).analyze()

        dashboard = DashboardEngine(
            fundamental
        ).build()

        return {
            "tables": tables,
            "dataframe": first_sheet,
            "analysis": analysis_result,
            "fundamental": fundamental,
            "dashboard": dashboard,
            "report_type": report_type,
        }