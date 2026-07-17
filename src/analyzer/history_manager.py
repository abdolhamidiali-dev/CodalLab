from pathlib import Path


class HistoryManager:
    """
    Manages archived monthly reports.
    """

    def __init__(self, root="history"):

        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    # =====================================================

    def company_folder(self, symbol):

        folder = self.root / symbol

        folder.mkdir(parents=True, exist_ok=True)

        return folder

    # =====================================================

    def report_path(self, symbol, period):

        folder = self.company_folder(symbol)

        return folder / f"{period}.xlsx"

    # =====================================================

    def exists(self, symbol, period):

        return self.report_path(symbol, period).exists()

    # =====================================================

    def list_reports(self, symbol):

        folder = self.company_folder(symbol)

        files = sorted(folder.glob("*.xlsx"))

        return files

    # =====================================================

    def count(self, symbol):

        return len(self.list_reports(symbol))