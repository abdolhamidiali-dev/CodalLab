from pathlib import Path

from reports.base_report_parser import BaseReportParser


class QuarterlyReportParser(BaseReportParser):
    """
    Parser for Codal quarterly Excel reports.

    Responsibility:
        Read Excel file and return pandas DataFrames.

    This parser performs NO analysis.
    """

    def __init__(self, excel_file: Path):

        super().__init__(excel_file)
