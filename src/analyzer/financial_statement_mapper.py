import pandas as pd


class FinancialStatementMapper:
    """
    Maps CODAL financial statement tables into analysis sections.

    Supports:
        - Simple test input
        - Real CODAL Excel tables
    """

    def __init__(self, tables):

        self.tables = tables or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def map(self):

        # -------------------------------------------------
        # SIMPLE INPUT SUPPORT (tests)
        # -------------------------------------------------

        if isinstance(self.tables, list):

            if all(isinstance(item, str) for item in self.tables):

                return {
                    "income": self.tables[0] if len(self.tables) > 0 else None,
                    "balance": self.tables[1] if len(self.tables) > 1 else None,
                    "cashflow": self.tables[2] if len(self.tables) > 2 else None,
                }

        # -------------------------------------------------
        # REAL CODAL DATA
        # -------------------------------------------------

        return {
            "sales": self._find_table(
                [
                    "مبلغ فروش",
                    "جمع فروش داخلی",
                    "فروش داخلی",
                    "فروش صادراتی",
                ]
            ),

            "materials": self._find_table(
                [
                    "مواد اولیه",
                    "مواد اولیه داخلی",
                    "جمع مواد اولیه",
                ]
            ),

            "energy": self._find_table(
                [
                    "نوع انرژی",
                    "برق",
                    "گاز",
                    "آب",
                ]
            ),

            "currency": self._find_table(
                [
                    "منابع ارزی",
                    "نوع ارز",
                    "فروش صادراتی",
                ]
            ),

            "notes": self._find_table(
                [
                    "کادر توضیحات",
                    "توضیحات",
                ]
            ),

            # compatibility with financial statement pipeline
            "income": self._map_income(),

            "balance": self._map_balance(),

            "cashflow": self._map_cashflow(),
        }

    # =====================================================
    # FINANCIAL STATEMENTS
    # =====================================================

    def _map_income(self):

        return {
            "table": self._find_table(
                [
                    "درآمدهای عملیاتی",
                    "درآمدهاي عملياتي",
                    "سود(زیان) ناخالص",
                    "سود(زيان) ناخالص",
                ]
            )
        }

    def _map_balance(self):

        return {
            "table": self._find_table(
                [
                    "دارایی‌ها",
                    "دارايي‌ها",
                    "دارایی های جاری",
                    "دارايي هاي جاري",
                    "حقوق مالکانه",
                    "حقوق صاحبان سهام",
                ]
            )
        }

    def _map_cashflow(self):

        return {
            "table": self._find_table(
                [
                    "جریان‌های نقدی",
                    "جريان هاي نقدي",
                    "جریان های نقدی",
                    "نقد حاصل از عملیات",
                    "نقد حاصل از عمليات",
                ]
            )
        }

    # =====================================================
    # HELPERS
    # =====================================================

    def _find_table(self, keywords):

        tables = (
            self.tables.values()
            if isinstance(self.tables, dict)
            else self.tables
        )

        for table in tables:

            if not isinstance(table, pd.DataFrame):
                continue

            text = " ".join(
                str(v)
                for v in table.astype(str).values.flatten()
            )

            for keyword in keywords:

                if keyword in text:

                    print("FOUND TABLE :", keyword)

                    return table

        print("NOT FOUND :", keywords)

        return None