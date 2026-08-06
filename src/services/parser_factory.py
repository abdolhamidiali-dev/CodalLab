from reports.monthly_report_parser import MonthlyReportParser
from reports.quarterly_report_parser import QuarterlyReportParser
from reports.financial_statement_report_parser import (
    FinancialStatementReportParser,
)


class ParserFactory:
    """
    Factory responsible for creating report parsers.
    """

    @staticmethod
    def create(report_type, file_path):

        report_type = (report_type or "").lower()

        if report_type == "monthly":
            return MonthlyReportParser(file_path)

        if report_type == "quarterly":
            return QuarterlyReportParser(file_path)

        if report_type in (
            "financial",
            "financial_statement",
        ):
            return FinancialStatementReportParser(file_path)

        raise ValueError(
            f"Unsupported parser type: {report_type}"
        )