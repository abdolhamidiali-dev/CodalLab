from analyzer.history_loader import HistoryLoader


class FinancialStatementFinder:
    """
    Finds the latest financial statement report.
    """

    def __init__(self):

        self.history_loader = HistoryLoader()

    def find_latest(
        self,
        symbol: str,
    ):

        report = self.history_loader.latest_financial(
            symbol
        )

        print()
        print("=" * 60)
        print("LATEST FINANCIAL REPORT")
        print("=" * 60)
        print(report)
        print("=" * 60)
        print()

        return report