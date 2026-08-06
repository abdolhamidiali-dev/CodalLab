from models.normalized_financial_data import (
    NormalizedFinancialData,
)


class FinancialStatementNormalizer:
    """
    Normalizes financial statements.

    Produces a NormalizedFinancialData object.
    """

    def normalize(
        self,
        statements: dict,
    ) -> NormalizedFinancialData:


        income = statements.get(
            "income_statement",
            {},
        )

        balance = statements.get(
            "balance_sheet",
            {},
        )

        cashflow = statements.get(
            "cash_flow",
            {},
        )


        print(
            "NORMALIZER INCOME INPUT:",
            income
        )

        print(
            "NORMALIZER BALANCE INPUT:",
            balance
        )

        print(
            "NORMALIZER CASHFLOW INPUT:",
            cashflow
        )


        return NormalizedFinancialData(

            income=self._normalize_income(
                income
            ),

            balance=self._normalize_balance(
                balance
            ),

            cashflow=self._normalize_cashflow(
                cashflow
            ),
        )


    def _normalize_income(
        self,
        data: dict,
    ):

        return {

            "revenue":
                data.get(
                    "revenue"
                ),

            "gross_profit":
                data.get(
                    "gross_profit"
                ),

            "operating_profit":
                data.get(
                    "operating_profit"
                ),

            "net_profit":
                data.get(
                    "net_profit"
                ),
        }


    def _normalize_balance(
        self,
        data: dict,
    ):

        return {

            "current_assets":
                data.get(
                    "current_assets"
                ),

            "non_current_assets":
                data.get(
                    "non_current_assets"
                ),

            "total_assets":
                data.get(
                    "total_assets"
                ),

            "current_liabilities":
                data.get(
                    "current_liabilities"
                ),

            "non_current_liabilities":
                data.get(
                    "non_current_liabilities"
                ),

            "total_liabilities":
                data.get(
                    "total_liabilities"
                ),

            "equity":
                data.get(
                    "equity"
                ),
        }


    def _normalize_cashflow(
        self,
        data: dict,
    ):

        return {

            "operating_cashflow":
                data.get(
                    "operating_cashflow"
                ),

            "investing_cashflow":
                data.get(
                    "investing_cashflow"
                ),

            "financing_cashflow":
                data.get(
                    "financing_cashflow"
                ),

            "net_cashflow":
                data.get(
                    "net_cashflow"
                ),
        }