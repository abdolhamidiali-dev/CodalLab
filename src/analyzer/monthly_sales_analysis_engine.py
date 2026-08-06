from analyzer.normalizers.monthly_sales_normalizer import (
    MonthlySalesNormalizer,
)

from analyzer.monthly_sales_kpi_engine import (
    MonthlySalesKPIEngine,
)

from analyzer.monthly_sales_growth_engine import (
    MonthlySalesGrowthEngine,
)

from analyzer.monthly_sales_score_engine import (
    MonthlySalesScoreEngine,
)


class MonthlySalesAnalysisEngine:
    """
    Complete Monthly Sales Analysis Pipeline.
    """

    def __init__(self, table, previous_kpis=None):

        self.normalizer = MonthlySalesNormalizer(table)
        self.previous_kpis = previous_kpis or {}

    def analyze(self):

        products = self.normalizer.normalize()

        kpis = MonthlySalesKPIEngine(
            products
        ).calculate()

        growth = MonthlySalesGrowthEngine(
            kpis,
            self.previous_kpis,
        ).calculate()

        score = MonthlySalesScoreEngine(
            kpis,
            growth,
        ).calculate()

        return {
            "products": products,

            # Backward compatibility for existing tests/API
            "product_count": kpis["product_count"],
            "total_production": kpis["total_production"],
            "total_sales": kpis["total_sales"],
            "total_revenue": kpis["total_revenue"],

            # New analysis outputs
            "kpis": kpis,
            "growth": growth,
            "score": score,
        }