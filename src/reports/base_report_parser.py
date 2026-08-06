from pathlib import Path

import pandas as pd


class BaseReportParser:
    """
    Base parser for Codal report files.

    Responsibility:
        Read external report files safely and return pandas objects.
    """

    def __init__(self, report_file: Path):

        self.report_file = Path(report_file)

    # =====================================================
    # FILE TYPE
    # =====================================================

    def _is_html(self):

        try:

            with open(self.report_file, "rb") as file:

                header = file.read(1024).lower()

            return (
                b"<html" in header
                or b"<!doctype html" in header
            )

        except Exception:

            return False

    # =====================================================
    # SHEETS
    # =====================================================

    def sheet_names(self):

        if self._is_html():

            try:

                tables = pd.read_html(
                    self.report_file,
                )

            except Exception:

                return []

            if not tables:

                return []

            return [
                f"Table {i + 1}"
                for i in range(len(tables))
            ]

        try:

            excel = pd.ExcelFile(
                self.report_file,
            )

            return excel.sheet_names

        except Exception:

            return []

    # =====================================================
    # READ
    # =====================================================

    def read_sheet(self, sheet_name):

        if self._is_html():

            try:

                tables = pd.read_html(
                    self.report_file,
                )

            except Exception:

                return None

            if not tables:

                return None

            try:

                index = int(
                    sheet_name.split()[-1]
                ) - 1

                if index < 0:

                    return None

                if index >= len(tables):

                    return None

                return tables[index]

            except Exception:

                return None

        try:

            return pd.read_excel(
                self.report_file,
                sheet_name=sheet_name,
            )

        except Exception:

            return None

    # =====================================================
    # READ ALL
    # =====================================================

    def read_all(self):

        result = {}

        sheets = self.sheet_names()

        if not sheets:

            return result

        for sheet in sheets:

            df = self.read_sheet(sheet)

            if df is None:

                continue

            result[sheet] = df

        return result