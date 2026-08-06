class CashFlowEngine:
    """
    Cash Flow Analysis Engine
    """

    def __init__(self, dataframe=None):

        self.df = dataframe

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        return {
            "operating_cashflow": self.operating_cashflow(),
            "investing_cashflow": self.investing_cashflow(),
            "financing_cashflow": self.financing_cashflow(),
            "free_cashflow": self.free_cashflow(),
        }

    # =====================================================
    # BASIC ACCESS
    # =====================================================

    def _value(self, key):

        if self.df is None:
            return None

        if isinstance(self.df, dict):

            return self.df.get(key)

        return None

    # =====================================================
    # METRICS
    # =====================================================

    def operating_cashflow(self):

        return self._value("operating_cashflow")

    def investing_cashflow(self):

        return self._value("investing_cashflow")

    def financing_cashflow(self):

        return self._value("financing_cashflow")

    def free_cashflow(self):

        return self._value("free_cashflow")