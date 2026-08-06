from analyzer.fundamental_analysis_engine import (
    FundamentalAnalysisEngine,
)

from analyzer.fundamental_report_formatter import (
    FundamentalReportFormatter,
)


class FundamentalAnalysisPipeline:
    """
    Main pipeline entry point for CodalLab
    fundamental analysis.

    Flow:

        Analysis Engines
              |
              v
        FundamentalAnalysisEngine
              |
              v
        FundamentalReportFormatter
              |
              v
        Final Report
    """

    def __init__(self):

        self.analysis_engine = (
            FundamentalAnalysisEngine()
        )

        self.report_formatter = (
            FundamentalReportFormatter()
        )

    def run(
        self,
        income_statement,
        balance_sheet,
        cash_flow,
        scores,
    ):

        analysis_result = (
            self.analysis_engine.analyze(
                income_statement,
                balance_sheet,
                cash_flow,
                scores,
            )
        )

        return self.report_formatter.format(
            analysis_result
        )