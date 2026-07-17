import pandas as pd

from database.history_repository import HistoryRepository
from services.parser_factory import ParserFactory


class HistoryLoader:
    """
    Loads archived reports from the database.
    """

    def __init__(self):

        self.repository = HistoryRepository()

    # =====================================================
    # LOAD COMPANY
    # =====================================================

    def load_company(self, symbol):

        reports = self.repository.load_company(symbol)

        history = []

        for report in reports:

            try:

                parser = ParserFactory.create(
    		report["report_type"],
    		report["excel_file"],
		)

                tables = parser.read_all()

                if not tables:
                    continue

                first_table = next(iter(tables.values()))

                history.append(
    		       {
        		"period": report["period"],
        		"report_type": report["report_type"],
        		"table": first_table,
    		         }
		)
            except Exception as e:

                print(f"Cannot load {report['excel_file']}")
                print(e)

        return history

    # =====================================================
    # LATEST
    # =====================================================

    def latest(self, symbol):

        history = self.load_company(symbol)

        if not history:
            return None

        return history[-1]

    # =====================================================
    # PERIODS
    # =====================================================

    def periods(self, symbol):

        return [
            item["period"]
            for item in self.load_company(symbol)
        ]

    # =====================================================
    # COUNT
    # =====================================================

    def count(self, symbol):

        return len(self.load_company(symbol))

    # =====================================================
    # MERGE
    # =====================================================

    def merge(self, symbol):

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


