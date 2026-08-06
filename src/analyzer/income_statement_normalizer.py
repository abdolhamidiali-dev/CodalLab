from copy import deepcopy


class IncomeStatementNormalizer:
    """
    Normalizes raw income statement data into a consistent structure.

    Expected normalized keys:

    revenue
    cost_of_revenue
    gross_profit
    operating_profit
    net_profit
    """

    FIELD_MAP = {
        "revenue": [
            "revenue",
            "sales",
            "operating_revenue",
        ],
        "cost_of_revenue": [
            "cost_of_revenue",
            "cost",
            "cost_of_sales",
        ],
        "gross_profit": [
            "gross_profit",
        ],
        "operating_profit": [
            "operating_profit",
            "operating_income",
        ],
        "net_profit": [
            "net_profit",
            "profit",
            "net_income",
        ],
    }

    def normalize(self, raw_data: dict) -> dict:
        """
        Convert raw statement into normalized dictionary.
        """

        raw_data = deepcopy(raw_data)

        normalized = {}

        for target_key, aliases in self.FIELD_MAP.items():
            value = None

            for alias in aliases:
                if alias in raw_data:
                    value = raw_data[alias]
                    break

            normalized[target_key] = value

        return normalized