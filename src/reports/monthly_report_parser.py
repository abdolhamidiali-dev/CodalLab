from pathlib import Path

from reports.base_report_parser import BaseReportParser


class MonthlyReportParser(BaseReportParser):
    """
    Parser for Codal monthly Excel reports.

    Responsibility:
        Read Excel file and return pandas DataFrames.

    This parser performs NO analysis.
    """

    def __init__(self, excel_file: Path):

        super().__init__(excel_file)