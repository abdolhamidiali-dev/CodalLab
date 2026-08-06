import pandas as pd


class IncomeStatementNormalizer:
    """
    Normalizes Income Statement data.
    """

    def __init__(self, table=None):

        self.table = table

    # =====================================================
    # PUBLIC
    # =====================================================

    def normalize(self):

        return {
            "revenue": (
                self._value("درآمدهای عملیاتی")
                or self._value("درآمد")
            ),
            "cost_of_revenue": (
                self._value("بهای تمام")
                or self._value("بهای")
            ),
            "gross_profit": self._value("سود ناخالص"),
            "operating_profit": self._value("سود عملیاتی"),
            "net_profit": self._value("سود خالص"),
            "eps": self._value("سود هر سهم"),
        }

    # =====================================================
    # HELPERS
    # =====================================================

    def _find(self, keyword):

        if self.table is None:
            return None

        if not isinstance(self.table, pd.DataFrame):
            return None

        for _, row in self.table.iterrows():

            text = " ".join(str(x) for x in row.values)

            if keyword in text:
                return row

        return None

    def _value(self, keyword):

        row = self._find(keyword)

        if row is None:
            return None

        for value in reversed(row.values):

            if pd.notna(value):

                text = str(value).replace(",", "").strip()

                try:
                    return float(text)
                except ValueError:
                    continue

        return None