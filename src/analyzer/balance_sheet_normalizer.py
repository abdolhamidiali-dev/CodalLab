from copy import deepcopy


class BalanceSheetNormalizer:
    """
    Normalizes raw balance sheet data into a consistent structure.

    Expected normalized keys:

    cash
    current_assets
    total_assets
    current_liabilities
    total_liabilities
    shareholders_equity
    """

    FIELD_MAP = {
        "cash": [
            "cash",
            "cash_and_cash_equivalents",
        ],
        "current_assets": [
            "current_assets",
        ],
        "total_assets": [
            "total_assets",
            "assets",
        ],
        "current_liabilities": [
            "current_liabilities",
        ],
        "total_liabilities": [
            "total_liabilities",
            "liabilities",
        ],
        "shareholders_equity": [
            "shareholders_equity",
            "equity",
        ],
    }

    def normalize(self, raw_data: dict) -> dict:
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