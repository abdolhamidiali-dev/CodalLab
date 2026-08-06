from copy import deepcopy


class CashFlowNormalizer:
    """
    Normalizes raw cash flow statement data.

    Expected normalized keys:

    operating_cash_flow
    investing_cash_flow
    financing_cash_flow
    net_cash_flow
    """

    FIELD_MAP = {
        "operating_cash_flow": [
            "operating_cash_flow",
            "cash_flow_from_operations",
        ],
        "investing_cash_flow": [
            "investing_cash_flow",
            "cash_flow_from_investing",
        ],
        "financing_cash_flow": [
            "financing_cash_flow",
            "cash_flow_from_financing",
        ],
        "net_cash_flow": [
            "net_cash_flow",
            "net_change_in_cash",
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