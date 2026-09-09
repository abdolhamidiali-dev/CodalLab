class RatioEngine:
    """
    Financial ratio analysis engine.

    Responsibility:
        - Receive financial data
        - Calculate financial ratios
        - Provide a stable ratio analysis structure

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
    # DATA ACCESS
    # =====================================================

    def _get_value(self, key):

        if self.financial_data is None:
            return None

        # -------------------------------------------------
        # Dictionary input
        # -------------------------------------------------

        if isinstance(self.financial_data, dict):

            return self.financial_data.get(
                key,
                None
            )

        # -------------------------------------------------
        # FinancialData object
        # -------------------------------------------------

        return getattr(
            self.financial_data,
            key,
            None
        )

    # =====================================================
    # SECTION ACCESS
    # =====================================================

    def _get_section(self, section_name):

        if self.financial_data is None:
            return None

        # Dictionary
        if isinstance(self.financial_data, dict):

            section = self.financial_data.get(
                section_name
            )

            return section

        # FinancialData object
        return getattr(
            self.financial_data,
            section_name,
            None
        )

    def _section_value(self, section, key):

        if section is None:
            return None

        if isinstance(section, dict):

            return section.get(
                key,
                None
            )

        return getattr(
            section,
            key,
            None
        )

    # =====================================================
    # SAFE DIVISION
    # =====================================================

    def _divide(self, numerator, denominator):

        if numerator is None:
            return None

        if denominator is None:
            return None

        if denominator == 0:
            return None

        return numerator / denominator

    # =====================================================
    # RATIOS
    # =====================================================

    def _current_ratio(self):

        existing = self._get_value(
            "current_ratio"
        )

        if existing is not None:
            return existing

        balance = self._get_section(
            "balance"
        )

        if balance is None:
            balance = self._get_section(
                "balance_sheet"
            )

        current_assets = self._section_value(
            balance,
            "current_assets"
        )

        current_liabilities = self._section_value(
            balance,
            "current_liabilities"
        )

        return self._divide(
            current_assets,
            current_liabilities
        )

    def _quick_ratio(self):

        existing = self._get_value(
            "quick_ratio"
        )

        if existing is not None:
            return existing

        balance = self._get_section(
            "balance"
        )

        if balance is None:
            balance = self._get_section(
                "balance_sheet"
            )

        quick_assets = self._section_value(
            balance,
            "quick_assets"
        )

        current_liabilities = self._section_value(
            balance,
            "current_liabilities"
        )

        if quick_assets is not None:

            return self._divide(
                quick_assets,
                current_liabilities
            )

        # If quick assets are unavailable,
        # do not assume inventory = 0.
        return None

    def _debt_ratio(self):

        existing = self._get_value(
            "debt_ratio"
        )

        if existing is not None:
            return existing

        balance = self._get_section(
            "balance"
        )

        if balance is None:
            balance = self._get_section(
                "balance_sheet"
            )

        total_liabilities = self._section_value(
            balance,
            "total_liabilities"
        )

        total_assets = self._section_value(
            balance,
            "total_assets"
        )

        return self._divide(
            total_liabilities,
            total_assets
        )

    def _debt_to_equity(self):

        existing = self._get_value(
            "debt_to_equity"
        )

        if existing is not None:
            return existing

        balance = self._get_section(
            "balance"
        )

        if balance is None:
            balance = self._get_section(
                "balance_sheet"
            )

        total_liabilities = self._section_value(
            balance,
            "total_liabilities"
        )

        equity = self._section_value(
            balance,
            "equity"
        )

        return self._divide(
            total_liabilities,
            equity
        )

    def _gross_margin(self):

        existing = self._get_value(
            "gross_margin"
        )

        if existing is not None:
            return existing

        income = self._get_section(
            "income"
        )

        if income is None:
            income = self._get_section(
                "income_statement"
            )

        gross_profit = self._section_value(
            income,
            "gross_profit"
        )

        revenue = self._section_value(
            income,
            "revenue"
        )

        return self._divide(
            gross_profit,
            revenue
        )

    def _net_margin(self):

        existing = self._get_value(
            "net_margin"
        )

        if existing is not None:
            return existing

        income = self._get_section(
            "income"
        )

        if income is None:
            income = self._get_section(
                "income_statement"
            )

        net_profit = self._section_value(
            income,
            "net_profit"
        )

        revenue = self._section_value(
            income,
            "revenue"
        )

        return self._divide(
            net_profit,
            revenue
        )

    def _roe(self):

        existing = self._get_value(
            "roe"
        )

        if existing is not None:
            return existing

        income = self._get_section(
            "income"
        )

        if income is None:
            income = self._get_section(
                "income_statement"
            )

        balance = self._get_section(
            "balance"
        )

        if balance is None:
            balance = self._get_section(
                "balance_sheet"
            )

        net_profit = self._section_value(
            income,
            "net_profit"
        )

        equity = self._section_value(
            balance,
            "equity"
        )

        return self._divide(
            net_profit,
            equity
        )

    def _roa(self):

        existing = self._get_value(
            "roa"
        )

        if existing is not None:
            return existing

        income = self._get_section(
            "income"
        )

        if income is None:
            income = self._get_section(
                "income_statement"
            )

        balance = self._get_section(
            "balance"
        )

        if balance is None:
            balance = self._get_section(
                "balance_sheet"
            )

        net_profit = self._section_value(
            income,
            "net_profit"
        )

        total_assets = self._section_value(
            balance,
            "total_assets"
        )

        return self._divide(
            net_profit,
            total_assets
        )