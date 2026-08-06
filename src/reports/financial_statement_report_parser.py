from pathlib import Path

from reports.base_report_parser import BaseReportParser


class FinancialStatementReportParser(BaseReportParser):
    """
    Parser for Codal financial statement reports.

    Responsibility:
        Read financial statement files and return tables.

    This parser performs NO analysis.
    """

    def __init__(self, excel_file: Path):

        super().__init__(excel_file)

    # =====================================================
    # PUBLIC
    # =====================================================

    def parse(self):

        return self.read_all()