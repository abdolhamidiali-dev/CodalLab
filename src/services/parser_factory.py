from reports.monthly_report_parser import MonthlyReportParser
from reports.quarterly_report_parser import QuarterlyReportParser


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

        raise ValueError(
            f"Unsupported parser type: {report_type}"
        )