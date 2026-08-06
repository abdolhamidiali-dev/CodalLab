class BalanceSheetEngine:
    """
    Balance Sheet Analysis Engine
    """

    def __init__(self, dataframe=None):

        self.df = dataframe

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        return {
            "total_assets": self.total_assets(),
            "total_liabilities": self.total_liabilities(),
            "total_equity": self.total_equity(),
            "current_ratio": self.current_ratio(),
            "debt_ratio": self.debt_ratio(),
            "debt_to_equity": self.debt_to_equity(),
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

    def total_assets(self):

        return self._value("total_assets")

    def total_liabilities(self):

        return self._value("total_liabilities")

    def total_equity(self):

        return self._value("total_equity")

    def current_ratio(self):

        return self._value("current_ratio")

    def debt_ratio(self):

        return self._value("debt_ratio")

    def debt_to_equity(self):

        return self._value("debt_to_equity")