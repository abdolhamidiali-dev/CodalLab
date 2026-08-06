import traceback

import pandas as pd

from database.history_repository import HistoryRepository
from services.parser_factory import ParserFactory


class HistoryLoader:
    """
    Loads archived reports from database.
    """

    def __init__(self):

        self.repository = HistoryRepository()

    # =====================================================
    # LOAD COMPANY
    # =====================================================

    def load_company(
        self,
        symbol,
        report_type=None,
    ):

        reports = self.repository.load_company(symbol)

        history = []

        for report in reports:

            try:

                if report_type:

                    if report["report_type"] != report_type:
                        continue

                parser = ParserFactory.create(
                    report["report_type"],
                    report["excel_file"],
                )

                tables = parser.read_all()

                if not tables:
                    continue

                first_table = next(
                    iter(tables.values())
                )

                history.append(
                    {
                        "period": report["period"],
                        "report_type": report["report_type"],
                        "table": first_table,
                        "file": report["excel_file"],
                    }
                )

            except Exception as e:

                print("=" * 60)
                print("LOAD ERROR")
                print("=" * 60)

                print(f"Symbol      : {symbol}")
                print(f"Report Type : {report.get('report_type')}")
                print(f"Period      : {report.get('period')}")
                print(f"File        : {report.get('excel_file')}")

                print()
                print("Exception:")
                print(repr(e))
                print()

                traceback.print_exc()

                print("=" * 60)

        return history

    # =====================================================
    # LATEST MONTHLY
    # =====================================================

    def latest(
        self,
        symbol,
    ):

        history = self.load_company(
            symbol,
            report_type="monthly",
        )

        if not history:
            return None

        return history[-1]

    # =====================================================
    # LATEST FINANCIAL
    # =====================================================

    def latest_financial(
        self,
        symbol,
    ):

        history = self.load_company(symbol)

        print()
        print("=" * 60)
        print("LATEST FINANCIAL DEBUG")
        print("=" * 60)
        print("COUNT :", len(history))

        for report in history:

            print(
                report["report_type"],
                "|",
                report["file"],
            )

        print("=" * 60)

        if not history:
            return None

        financial_types = {
            "quarterly",
            "financial_statement",
            "income",
            "balance",
            "cashflow",
        }

        financial_reports = [
            report
            for report in history
            if report["report_type"] in financial_types
        ]

        print("FINANCIAL REPORTS :", len(financial_reports))

        if financial_reports:
            print("LAST :", financial_reports[-1])

        print("=" * 60)
        print()

        if not financial_reports:
            return None

        return financial_reports[-1]

    # =====================================================
    # PERIODS
    # =====================================================

    def periods(
        self,
        symbol,
    ):

        return [
            x["period"]
            for x in self.load_company(symbol)
        ]

    # =====================================================
    # COUNT
    # =====================================================

    def count(
        self,
        symbol,
    ):

        return len(
            self.load_company(symbol)
        )

    # =====================================================
    # MERGE
    # =====================================================

    def merge(
        self,
        symbol,
    ):

        history = self.load_company(symbol)

        frames = []

        for item in history:

            df = item["table"].copy()

            df["period"] = item["period"]

            frames.append(df)

        if not frames:

            return pd.DataFrame()

        return pd.concat(
            frames,
            ignore_index=True,
        )