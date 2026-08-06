import pandas as pd

from analyzer.normalizers.number_normalizer import (
    NumberNormalizer,
)


class MonthlySalesNormalizer:
    """
    Normalizes Codal monthly sales table.
    """

    def __init__(self, table=None):

        self.table = table

    # =====================================================
    # PUBLIC
    # =====================================================

    def normalize(self):

        products = []

        if self.table is None:
            return products

        if not isinstance(self.table, pd.DataFrame):
            return products

        columns = list(self.table.columns)

        production_col = self._find_column(columns, "تعداد تولید")
        sales_col = self._find_column(columns, "تعداد فروش")
        price_col = self._find_column(columns, "نرخ فروش")
        revenue_col = self._find_column(columns, "مبلغ فروش")

        for _, row in self.table.iterrows():

            if pd.isna(row.iloc[0]):
                continue

            product = str(row.iloc[0]).strip()

            # Skip section headers such as "فروش داخلی:"
            if (
                product == ""
                or product.endswith(":")
                or product.endswith("：")
            ):
                continue

            products.append(
                {
                    "product": product,
                    "unit": row.iloc[1],

                    "production": (
                        NumberNormalizer.parse(row[production_col])
                        if production_col is not None
                        else None
                    ),

                    "sales": (
                        NumberNormalizer.parse(row[sales_col])
                        if sales_col is not None
                        else None
                    ),

                    "price": (
                        NumberNormalizer.parse(row[price_col])
                        if price_col is not None
                        else None
                    ),

                    "revenue": (
                        NumberNormalizer.parse(row[revenue_col])
                        if revenue_col is not None
                        else None
                    ),

                    # Keep original row for downstream processing/tests
                    "raw": row,
                }
            )

        return products

    # =====================================================
    # HELPERS
    # =====================================================

    def _find_column(self, columns, keyword):

        for col in columns:

            if isinstance(col, tuple):
                text = " ".join(
                    str(x)
                    for x in col
                    if pd.notna(x)
                )
            else:
                text = str(col)

            if keyword in text:
                return col

        return None