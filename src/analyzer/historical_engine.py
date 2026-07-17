import pandas as pd

from analyzer.monthly_engine import MonthlyEngine
from analyzer.trend_score_engine import TrendScoreEngine


class HistoricalEngine:
    """
    Analyzes multiple monthly reports and detects trends.
    """

    def __init__(self, history):

        self.history = history or []

    # =====================================================

    def analyze(self):

        months = len(self.history)

        revenue = []
        production = []
        sales = []
        prices = []
        sales_to_production = []

        for item in self.history:

            table = item.get("table")

            if table is None:
                continue

            engine = MonthlyEngine(table)

            metrics = engine.analyze()["metrics"]

            revenue.append(metrics.get("revenue_growth"))
            production.append(metrics.get("production_growth"))
            sales.append(metrics.get("sales_growth"))
            prices.append(metrics.get("average_selling_price"))
            sales_to_production.append(
                metrics.get("sales_to_production_percent")
            )

        result = {

            "months": months,

            "revenue_trend": self._trend(revenue),
            "production_trend": self._trend(production),
            "sales_trend": self._trend(sales),
            "price_trend": self._trend(prices),

            "average_revenue_growth": self._average(revenue),
            "average_production_growth": self._average(production),
            "average_sales_growth": self._average(sales),
            "average_selling_price": self._average(prices),
            "average_sales_to_production": self._average(
                sales_to_production
            ),

            "best_revenue_growth": self._maximum(revenue),
            "worst_revenue_growth": self._minimum(revenue),

            "best_sales_growth": self._maximum(sales),
            "worst_sales_growth": self._minimum(sales),

            "best_production_growth": self._maximum(production),
            "worst_production_growth": self._minimum(production),

            "best_price": self._maximum(prices),
            "worst_price": self._minimum(prices),
        }

        trend_score = TrendScoreEngine(result).score()

        result.update(trend_score)

        return result

    # =====================================================

    def _clean(self, values):

        return [v for v in values if v is not None]

    # =====================================================

    def _average(self, values):

        values = self._clean(values)

        if not values:
            return None

        return round(sum(values) / len(values), 2)

    # =====================================================

    def _maximum(self, values):

        values = self._clean(values)

        if not values:
            return None

        return max(values)

    # =====================================================

    def _minimum(self, values):

        values = self._clean(values)

        if not values:
            return None

        return min(values)

    # =====================================================

    def _trend(self, values):

        values = self._clean(values)

        if len(values) < 2:
            return "UNKNOWN"

        first = values[0]
        last = values[-1]

        if last > first:
            return "UP"

        if last < first:
            return "DOWN"

        return "SIDEWAYS"