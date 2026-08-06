class FinancialStatementParser:
    """
    Parser for financial statement report tables.

    Responsibility:
        Manage access to parsed financial statement tables.

    This parser performs NO analysis.
    """

    def __init__(self, tables):

        self.tables = tables or []

    # =====================================================
    # PUBLIC
    # =====================================================

    def parse(self):

        return {
            "tables": self.tables,
            "table_count": len(self.tables),
        }

    # =====================================================
    # ACCESS
    # =====================================================

    def table(self, index):

        if index < 0:
            return None

        if index >= len(self.tables):
            return None

        return self.tables[index]

    # =====================================================
    # EXISTS
    # =====================================================

    def exists(self, index):

        return self.table(index) is not None