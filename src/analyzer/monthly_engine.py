import pandas as pd

from analyzer.column_mapper import ColumnMapper
from analyzer.number_parser import NumberParser
from analyzer.capacity_engine import CapacityEngine
from analyzer.trend_engine import TrendEngine
from analyzer.scoring_engine import ScoringEngine


class MonthlyEngine:
    """
    Monthly Fundamental Analysis Engine
    """

    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe.copy()
        self.column_map = ColumnMapper(self.df).build()

    # ==========================================================
    # PUBLIC
    # ==========================================================

    def analyze(self):

        metrics = self._calculate_metrics()

        trends = TrendEngine(
            self._get_product_rows(),
            self.column_map,
        ).analyze()

        metrics.update(trends)

        score = ScoringEngine(metrics).score()

        return {
            "summary": self._build_summary(),
            "metrics": metrics,
            "score": score,
        }

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def _build_summary(self):
        return {
            "rows": len(self.df),
            "columns": list(self.df.columns),
            "column_map": self.column_map,
            "product_rows": len(self._get_product_rows()),
        }

    # ==========================================================
    # PRODUCT FILTER
    # ==========================================================

    def _get_product_rows(self):

        df = self.df.copy()

        product_col = self.column_map.get("product_name")
        unit_col = self.column_map.get("unit")

        if product_col is None:
            return df.iloc[0:0]

        names = (
            df[product_col]
            .fillna("")
            .astype(str)
            .str.strip()
        )

        if unit_col is not None:
            units = (
                df[unit_col]
                .fillna("")
                .astype(str)
                .str.strip()
            )
        else:
            units = pd.Series("", index=df.index)

        invalid = {
            "",
            "nan",
            "ظپط±ظˆط´ ط¯ط§ط®ظ„غŒ:",
            "ظپط±ظˆط´ طµط§ط¯ط±ط§طھغŒ:",
            "ط¬ظ…ط¹",
            "ط¬ظ…ط¹ ع©ظ„",
            "ع©ظ„",
        }

        mask = (~names.isin(invalid)) & (units != "")

        return df[mask]

    # ==========================================================
    # HELPER
    # ==========================================================

    def _sum_column(self, rows, column):

        if column is None:
            return 0

        total = 0

        for _, row in rows.iterrows():

            value = NumberParser.parse(row[column])

            if value is not None:
                total += value

        return total

    # ==========================================================
    # METRICS
    # ==========================================================

    def _calculate_metrics(self):

        metrics = {
            "production_growth": None,
            "sales_growth": None,
            "revenue_growth": None,
            "inventory_change": None,
            "production_sales_ratio": None,
            "average_selling_price": None,
            "capacity_utilization": None,
        }

        products = self._get_product_rows()

        current_revenue = self._sum_column(
            products,
            self.column_map.get("current_ytd_revenue"),
        )

        previous_revenue = self._sum_column(
            products,
            self.column_map.get("previous_ytd_revenue"),
        )

        current_production = self._sum_column(
            products,
            self.column_map.get("current_ytd_production"),
        )

        previous_production = self._sum_column(
            products,
            self.column_map.get("previous_ytd_production"),
        )

        current_sales = self._sum_column(
            products,
            self.column_map.get("current_ytd_sales"),
        )

        previous_sales = self._sum_column(
            products,
            self.column_map.get("previous_ytd_sales"),
        )

        # --------------------------------------------------
        # Revenue Growth
        # --------------------------------------------------

        if previous_revenue > 0:
            metrics["revenue_growth"] = round(
                (current_revenue - previous_revenue)
                / previous_revenue
                * 100,
                2,
            )

        # --------------------------------------------------
        # Production / Sales Ratio
        # --------------------------------------------------

        if current_sales > 0:
            metrics["production_sales_ratio"] = round(
                current_production / current_sales,
                2,
            )

        # --------------------------------------------------
        # Production Growth
        # --------------------------------------------------

        if previous_production > 0:
            metrics["production_growth"] = round(
                (current_production - previous_production)
                / previous_production
                * 100,
                2,
            )

        # --------------------------------------------------
        # Sales Growth
        # --------------------------------------------------

        if previous_sales > 0:
            metrics["sales_growth"] = round(
                (current_sales - previous_sales)
                / previous_sales
                * 100,
                2,
            )

        # --------------------------------------------------
        # Inventory Change
        # --------------------------------------------------

        metrics["inventory_change"] = (
            current_production - current_sales
        )

        # --------------------------------------------------
        # Average Selling Price
        # --------------------------------------------------

        price_col = self.column_map.get("current_month_price")

        if price_col is not None:

            prices = []

            for _, row in products.iterrows():

                value = NumberParser.parse(row[price_col])

                if value is not None and value > 0:
                    prices.append(value)

            if prices:
                metrics["average_selling_price"] = round(
                    sum(prices) / len(prices),
                    2,
                )

        # --------------------------------------------------
        # Capacity Utilization
        # --------------------------------------------------

        capacity = CapacityEngine(
            production=current_production,
            nominal_capacity=None,
        )

        metrics["capacity_utilization"] = capacity.utilization()

        return metrics






