class MonthlySalesKPIEngine:
    """
    Calculates KPI values from normalized products.
    """

    def __init__(self, products):

        self.products = products or []

    # =====================================================
    # PUBLIC
    # =====================================================

    def calculate(self):

        return {
            "product_count": len(self.products),
            "total_production": self._sum("production"),
            "total_sales": self._sum("sales"),
            "total_revenue": self._sum("revenue"),
            "average_price": self._average_price(),
        }

    # =====================================================
    # HELPERS
    # =====================================================

    def _sum(self, key):

        total = 0

        for product in self.products:

            value = product.get(key)

            if value is None:
                continue

            try:
                if value != value:      # NaN
                    continue
            except Exception:
                continue

            total += value

        return total

    def _average_price(self):

        sales = self._sum("sales")

        if sales == 0:
            return 0

        return self._sum("revenue") / sales