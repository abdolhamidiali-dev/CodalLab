from reports.monthly_report_parser import MonthlyReportParser

from analyzer.monthly import analyze_monthly


class AnalysisService:
    """
    Responsible for parsing reports and running analysis.
    """

    def analyze(self, report_path):

        parser = MonthlyReportParser(report_path)

        tables = parser.read_all()

        if not tables:
            return None

        first_sheet = next(iter(tables.values()))

        analyze_monthly(first_sheet)

        return {
            "tables": tables,
            "monthly_df": first_sheet,
        }
