from pathlib import Path

from analyzer.history_loader import HistoryLoader


class FinancialStatementLoader:
    """
    Loads the latest financial statement file
    for a company.

    Responsibility:
        - Find latest archived report
        - Return dataframe
        - No parsing
        - No analysis
    """

    def __init__(self):

        self.history_loader = HistoryLoader()

    def load_latest(
        self,
        symbol: str,
    ):

        latest = self.history_loader.latest_financial(
            symbol
        )

        if latest is None:
            return None

        return {
            "symbol": symbol,
            "report_type": latest["report_type"],
            "table": latest["table"],
            "file": latest.get("file"),
        }