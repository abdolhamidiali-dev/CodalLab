from analyzer.number_parser import NumberParser


class CapacityEngine:
    """
    Capacity Analysis Engine

    نسخه اول:
    فعلاً درصد استفاده از ظرفیت را فقط در صورتی محاسبه می‌کند
    که ظرفیت اسمی شرکت در اختیارش قرار گیرد.
    """

    def __init__(self, production, nominal_capacity=None):

        self.production = NumberParser.parse(production)
        self.nominal_capacity = NumberParser.parse(nominal_capacity)

    # --------------------------------------------------
    # Capacity Utilization
    # --------------------------------------------------

    def utilization(self):

        if self.production is None:
            return None

        if self.nominal_capacity is None:
            return None

        if self.nominal_capacity <= 0:
            return None

        return round(
            (self.production / self.nominal_capacity) * 100,
            2,
        )

    # --------------------------------------------------
    # Idle Capacity
    # --------------------------------------------------

    def idle_capacity(self):

        if self.production is None:
            return None

        if self.nominal_capacity is None:
            return None

        return self.nominal_capacity - self.production

    # --------------------------------------------------
    # Status
    # --------------------------------------------------

    def status(self):

        utilization = self.utilization()

        if utilization is None:
            return "UNKNOWN"

        if utilization >= 90:
            return "FULL"

        if utilization >= 70:
            return "GOOD"

        if utilization >= 50:
            return "NORMAL"

        return "LOW"