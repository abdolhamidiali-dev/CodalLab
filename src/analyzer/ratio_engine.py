class RatioEngine:
    """
    Financial ratio analysis engine.

    Responsibility:
        - Receive financial data
        - Provide ratio analysis structure

    Supports:
        - dictionary input
        - FinancialData object input
    """

    def __init__(self, financial_data=None):

        self.financial_data = financial_data

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        return {
            "current_ratio": self._current_ratio(),
            "quick_ratio": self._quick_ratio(),
            "debt_ratio": self._debt_ratio(),
            "debt_to_equity": self._debt_to_equity(),
            "gross_margin": self._gross_margin(),
            "net_margin": self._net_margin(),
            "roe": self._roe(),
            "roa": self._roa(),
        }

    # =====================================================
    # HELPERS
    # =====================================================

    def _get_value(self, key):

        if self.financial_data is None:
            return None

        # dictionary support
        if isinstance(self.financial_data, dict):
            return self.financial_data.get(
                key,
                None
            )

        # object attribute support
        return getattr(
            self.financial_data,
            key,
            None
        )

    # =====================================================
    # RATIOS
    # =====================================================

    def _current_ratio(self):

        return self._get_value(
            "current_ratio"
        )

    def _quick_ratio(self):

        return self._get_value(
            "quick_ratio"
        )

    def _debt_ratio(self):

        return self._get_value(
            "debt_ratio"
        )

    def _debt_to_equity(self):

        return self._get_value(
            "debt_to_equity"
        )

    def _gross_margin(self):

        return self._get_value(
            "gross_margin"
        )

    def _net_margin(self):

        return self._get_value(
            "net_margin"
        )

    def _roe(self):

        return self._get_value(
            "roe"
        )

    def _roa(self):

        return self._get_value(
            "roa"
        )