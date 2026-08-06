class IncomeStatementEngine:
    """
    Income Statement Analysis Engine

    Responsible for calculating
    profitability metrics from
    normalized income statement data.
    """

    def __init__(self, data=None):

        self.data = data or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        revenue = self.revenue()

        gross_profit = self.gross_profit()

        operating_profit = self.operating_profit()

        net_profit = self.net_profit()

        return {

            "revenue": revenue,

            "gross_profit": gross_profit,

            "operating_profit": operating_profit,

            "net_profit": net_profit,

            "gross_margin": self._margin(
                gross_profit,
                revenue,
            ),

            "operating_margin": self._margin(
                operating_profit,
                revenue,
            ),

            "net_margin": self._margin(
                net_profit,
                revenue,
            ),

        }

    # =====================================================
    # BASIC ACCESS
    # =====================================================

    def _value(self, key):

        if not isinstance(
            self.data,
            dict,
        ):
            return None

        return self.data.get(key)

    # =====================================================
    # SAFE CALCULATION
    # =====================================================

    def _margin(
        self,
        numerator,
        revenue,
    ):

        if numerator is None:
            return None

        if revenue in (
            None,
            0,
        ):
            return None

        return round(
            (numerator / revenue) * 100,
            2,
        )

    # =====================================================
    # VALUES
    # =====================================================

    def revenue(self):

        return self._value(
            "revenue"
        )

    def gross_profit(self):

        return self._value(
            "gross_profit"
        )

    def operating_profit(self):

        return self._value(
            "operating_profit"
        )

    def net_profit(self):

        return self._value(
            "net_profit"
        )