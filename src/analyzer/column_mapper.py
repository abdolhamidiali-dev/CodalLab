class ColumnMapper:
    """
    Maps dynamic Codal monthly report columns into logical names.
    """

    def __init__(self, dataframe):
        self.df = dataframe
        self.columns = list(dataframe.columns)

    # ---------------------------------------------------------
    # Public
    # ---------------------------------------------------------

    def build(self):

        return {

            "product_name": self.find(
                level0="شرح",
                level1="نام محصول"
            ),

            "unit": self.find(
                level0="شرح",
                level1="واحد"
            ),

            # ----------------------------
            # Current Month
            # ----------------------------

            "current_month_production": self.find_contains(
                "دوره یک ماهه",
                "تعداد تولید"
            ),

            "current_month_sales": self.find_contains(
                "دوره یک ماهه",
                "تعداد فروش"
            ),

            "current_month_price": self.find_contains(
                "دوره یک ماهه",
                "نرخ فروش"
            ),

            "current_month_revenue": self.find_contains(
                "دوره یک ماهه",
                "مبلغ فروش"
            ),

            # ----------------------------
            # Current YTD
            # ----------------------------

            "current_ytd_production": self.find_latest_ytd(
                "تعداد تولید"
            ),

            "current_ytd_sales": self.find_latest_ytd(
                "تعداد فروش"
            ),

            "current_ytd_price": self.find_latest_ytd(
                "نرخ فروش"
            ),

            "current_ytd_revenue": self.find_latest_ytd(
                "مبلغ فروش"
            ),

            # ----------------------------
            # Previous YTD
            # ----------------------------

            "previous_ytd_production": self.find_previous_ytd(
                "تعداد تولید"
            ),

            "previous_ytd_sales": self.find_previous_ytd(
                "تعداد فروش"
            ),

            "previous_ytd_revenue": self.find_previous_ytd(
                "مبلغ فروش"
            )

        }

    # ---------------------------------------------------------
    # Exact Match
    # ---------------------------------------------------------

    def find(self, level0, level1):

        for col in self.columns:

            if col[0] == level0 and col[1] == level1:
                return col

        return None

    # ---------------------------------------------------------
    # Contains
    # ---------------------------------------------------------

    def find_contains(self, text0, text1):

        for col in self.columns:

            if text0 in str(col[0]) and text1 in str(col[1]):
                return col

        return None

    # ---------------------------------------------------------
    # Current YTD
    # ---------------------------------------------------------

    def find_latest_ytd(self, field):

        candidates = []

        for col in self.columns:

            if (
                "از ابتدای سال مالی" in str(col[0])
                and "اصلاح" not in str(col[0])
                and "۱۴۰۴" not in str(col[0])
                and field in str(col[1])
            ):
                candidates.append(col)

        return candidates[-1] if candidates else None

    # ---------------------------------------------------------
    # Previous YTD
    # ---------------------------------------------------------

    def find_previous_ytd(self, field):

        for col in self.columns:

            if (
                "۱۴۰۴" in str(col[0])
                and field in str(col[1])
            ):
                return col

        return None