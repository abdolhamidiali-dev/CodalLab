class DashboardLabels:
    """
    Persian labels for CodalLab Dashboard.

    UI only.
    """

    LABELS = {

        "company": "نام شرکت",

        "industry": "صنعت",

        "fundamental_score": "امتیاز بنیادی",

        "grade": "رتبه",

        "roe": "بازده حقوق صاحبان سهام",

        "roa": "بازده دارایی",

        "gross_margin": "حاشیه سود ناخالص",

        "net_margin": "حاشیه سود خالص",

        "risk": "ریسک",

        "historical": "روند تاریخی",

        "decision": "تصمیم",

        "buy": "خرید",

        "hold": "نگهداری",

        "sell": "فروش",
    }

    @classmethod
    def get(cls, key):

        return cls.LABELS.get(key, key)