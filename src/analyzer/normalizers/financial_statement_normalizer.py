class FinancialStatementNormalizer:
    """
    Normalizes mapped financial statement data.

    Responsibility:
        Convert mapped sections into a
        standardized structure.

    This class performs NO calculations.
    """

    def __init__(self, mapped_data):

        self.mapped_data = mapped_data or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def normalize(self):

           return {
               "income": self.mapped_data.get(
                   "income",
                   self.mapped_data.get("income_statement")
              ),
               "balance": self.mapped_data.get(
                   "balance",
                   self.mapped_data.get("balance_sheet")
              ),
               "cashflow": self.mapped_data.get(
                   "cashflow",
                   self.mapped_data.get("cash_flow")
              ),
           }