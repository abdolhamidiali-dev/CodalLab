from analyzer.number_parser import NumberParser


class TrendEngine:
    """
    Calculates advanced trend metrics for monthly reports.
    """

    def __init__(self, products, column_map):
        self.products = products
        self.column_map = column_map

    # ==========================================================
    # PUBLIC
    # ==========================================================

    def analyze(self):

        return {
            "price_growth": self.price_growth(),
            "production_sales_ratio": self.production_sales_ratio(),
            "inventory_ratio": self.inventory_ratio(),
            "sales_to_production_percent": self.sales_to_production_percent(),
        }

    # ==========================================================
    # HELPER
    # ==========================================================

    def _sum(self, column):

        if column is None:
            return 0

        total = 0

        for _, row in self.products.iterrows():

            value = NumberParser.parse(row[column])

            if value is not None:
                total += value

        return total

    # ==========================================================
    # PRICE GROWTH
    # ==========================================================

    def price_growth(self):

        current_col = self.column_map.get("current_ytd_price")
        previous_col = self.column_map.get("previous_ytd_price")

        if current_col is None or previous_col is None:
            return None

        current = self._sum(current_col)
        previous = self._sum(previous_col)

        if previous == 0:
            return None

        return round(
            (current - previous) / previous * 100,
            2,
        )

    # ==========================================================
    # PRODUCTION / SALES RATIO
    # ==========================================================

    def production_sales_ratio(self):

        prod_col = self.column_map.get("current_ytd_production")
        sale_col = self.column_map.get("current_ytd_sales")

        if prod_col is None or sale_col is None:
            return None

        production = self._sum(prod_col)
        sales = self._sum(sale_col)

        if sales == 0:
            return None

        return round(
            production / sales,
            2,
        )

    # ==========================================================
    # INVENTORY RATIO
    # ==========================================================

    def inventory_ratio(self):

        prod_col = self.column_map.get("current_ytd_production")
        sale_col = self.column_map.get("current_ytd_sales")

        if prod_col is None or sale_col is None:
            return None

        production = self._sum(prod_col)
        sales = self._sum(sale_col)

        if production == 0:
            return None

        inventory = production - sales

        return round(
            inventory / production * 100,
            2,
        )

    # ==========================================================
    # SALES TO PRODUCTION %
    # ==========================================================

    def sales_to_production_percent(self):

        prod_col = self.column_map.get("current_ytd_production")
        sale_col = self.column_map.get("current_ytd_sales")

        if prod_col is None or sale_col is None:
            return None

        production = self._sum(prod_col)
        sales = self._sum(sale_col)

        if production == 0:
            return None

        return round(
            sales / production * 100,
            2,
        )