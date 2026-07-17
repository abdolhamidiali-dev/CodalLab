class IncomeStatementEngine:
    """
    Income Statement Analysis Engine

    This engine analyzes the company's income statement and
    calculates profitability metrics.

    Future Versions:
        - Gross Margin
        - Operating Margin
        - Net Margin
        - EPS Growth
        - Operating Profit Growth
        - Net Profit Growth
        - Quarterly Comparison
        - Yearly Comparison
    """

    def __init__(self, dataframe=None):

        self.df = dataframe

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        return {
            "gross_profit": self.gross_profit(),
            "operating_profit": self.operating_profit(),
            "net_profit": self.net_profit(),
            "gross_margin": self.gross_margin(),
            "operating_margin": self.operating_margin(),
            "net_margin": self.net_margin(),
        }

    # =====================================================
    # PLACEHOLDERS
    # =====================================================

    def gross_profit(self):
        return None

    def operating_profit(self):
        return None

    def net_profit(self):
        return None

    def gross_margin(self):
        return None

    def operating_margin(self):
        return None

    def net_margin(self):
        return None