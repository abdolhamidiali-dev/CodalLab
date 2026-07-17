class ReportEngine:
    """
    Builds the final fundamental report.
    Presentation layer only: no calculations are performed here.
    """

    def __init__(
        self,
        summary: dict,
        metrics: dict,
        score: dict,
        historical: dict | None = None,
        decision: dict | None = None,
    ):
        self.summary = summary or {}
        self.metrics = metrics or {}
        self.score = score or {}
        self.historical = historical
        self.decision = decision

    # =====================================================
    # PUBLIC
    # =====================================================

    def print(self):
        print()
        print("=" * 50)
        print("CODALLAB FUNDAMENTAL REPORT")
        print("=" * 50)

        self._print_summary()
        self._print_metrics()
        self._print_score()
        self._print_assessment()
        self._print_ai_summary()

        if self.historical:
            self._print_historical()

        if self.decision:
            self._print_decision()

    # =====================================================
    # SUMMARY
    # =====================================================

    def _print_summary(self):
        print()
        print("SUMMARY")
        print("-" * 50)
        print(f"Rows                 : {self.summary.get('rows', '-')}")
        print(f"Product Rows         : {self.summary.get('product_rows', '-')}")

    # =====================================================
    # METRICS
    # =====================================================

    def _print_metrics(self):
        print()
        print("METRICS")
        print("-" * 50)

        for key, value in self.metrics.items():
            title = key.replace("_", " ").title()

            if value is None:
                value = "-"
            elif isinstance(value, float):
                value = f"{value:,.2f}"
            elif isinstance(value, int):
                value = f"{value:,}"

            print(f"{title:<30} : {value}")

    # =====================================================
    # SCORE
    # =====================================================

    def _print_score(self):
        print()
        print("SCORE")
        print("-" * 50)
        print(f"Fundamental Score    : {self.score.get('score', '-')}/100")
        print(f"Grade                : {self.score.get('grade', '-')}")

    # =====================================================
    # ASSESSMENT
    # =====================================================

    def _print_assessment(self):
        print()
        print("ASSESSMENT")
        print("-" * 50)

        revenue = self.metrics.get("revenue_growth")
        sales = self.metrics.get("sales_growth")
        production = self.metrics.get("production_growth")
        inventory = self.metrics.get("inventory_change")
        ratio = self.metrics.get("production_sales_ratio")
        price = self.metrics.get("price_growth")

        if revenue is not None:
            print("✓ Strong revenue growth." if revenue > 30 else
                  "• Revenue is growing." if revenue > 0 else
                  "⚠ Revenue is declining.")

        if sales is not None:
            print("✓ Sales volume is improving." if sales > 0 else
                  "⚠ Sales volume is decreasing.")

        if production is not None:
            print("✓ Production is increasing." if production > 0 else
                  "⚠ Production is decreasing.")

        if inventory is not None:
            print("✓ Inventory has decreased." if inventory < 0 else
                  "⚠ Inventory has increased.")

        if ratio is not None:
            print(f"• Production / Sales Ratio : {ratio}")

        if price is not None:
            print(f"• Price Growth             : {price}%")

    # =====================================================
    # AI SUMMARY
    # =====================================================

    def _print_ai_summary(self):
        print()
        print("=" * 50)
        print("AI FUNDAMENTAL SUMMARY")
        print("=" * 50)

        score = self.score.get("score", 0)

        if score >= 80:
            conclusion = "Company fundamentals are strong."
        elif score >= 60:
            conclusion = "Company fundamentals are acceptable but should be monitored."
        elif score >= 40:
            conclusion = "Company fundamentals are mixed and require caution."
        else:
            conclusion = "Company fundamentals are weak. High caution is recommended."

        print(conclusion)

    def _print_historical(self):
        print()
        print("HISTORICAL ANALYSIS")
        print("-" * 50)
        for k, v in self.historical.items():
            print(f"{k.replace('_',' ').title():<30} : {v}")

    def _print_decision(self):
        print()
        print("DECISION")
        print("-" * 50)
        for k, v in self.decision.items():
            print(f"{k.replace('_',' ').title():<30} : {v}")
