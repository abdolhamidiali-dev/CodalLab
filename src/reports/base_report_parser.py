from pathlib import Path

import pandas as pd


class BaseReportParser:
    """
    Base parser for Codal report files.

    Responsibility:
        Read external report files and return pandas objects.

    This parser performs NO analysis.
    """

    def __init__(self, report_file: Path):

        self.report_file = Path(report_file)

    # =====================================================
    # FILE TYPE
    # =====================================================

    def _is_html(self):

        with open(self.report_file, "rb") as file:

            header = file.read(512).lower()

        return b"<html" in header

    # =====================================================
    # SHEETS
    # =====================================================

    def sheet_names(self):

        if self._is_html():

            tables = pd.read_html(self.report_file)

            return [f"Table {i + 1}" for i in range(len(tables))]

        excel = pd.ExcelFile(self.report_file)

        return excel.sheet_names

    # =====================================================
    # READ
    # =====================================================

    def read_sheet(self, sheet_name: str):

        if self._is_html():

            tables = pd.read_html(self.report_file)

            index = int(sheet_name.split()[-1]) - 1

            return tables[index]

        return pd.read_excel(
            self.report_file,
            sheet_name=sheet_name,
        )

    # =====================================================
    # READ ALL
    # =====================================================

    def read_all(self):

        result = {}

        for sheet in self.sheet_names():

            result[sheet] = self.read_sheet(sheet)

        return result