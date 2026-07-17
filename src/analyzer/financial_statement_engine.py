from reports.financial_statement import FinancialStatementParser


class FinancialStatementEngine:
    """
    Base class for all financial statement analyzers.
    """

    def __init__(self, tables):

        self.parser = FinancialStatementParser(tables)

        parsed = self.parser.parse()

        self.tables = parsed["tables"]

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):
        raise NotImplementedError(
            "Subclasses must implement analyze()."
        )

    # =====================================================
    # HELPERS
    # =====================================================

    def table(self, index):
        return self.parser.table(index)

    def has_table(self, index):
        return self.parser.exists(index)

    def count(self):
        return self.parser.parse()["table_count"]
