class FinancialStatementCollector:
    """
    Collects financial statement data.

    Responsibility:
        - Receive parsed financial tables
        - Prepare structured statement sections
        - No financial calculation
    """

    def collect(
        self,
        tables: dict,
    ) -> dict:

        print()
        print("=" * 60)
        print("FINANCIAL STATEMENT COLLECTOR")
        print("=" * 60)
        print("INPUT TYPE :", type(tables))
        print("INPUT DATA :", tables)
        print("=" * 60)

        if tables is None:
            tables = {}

        income = tables.get(
            "income_statement",
            {}
        )

        balance = tables.get(
            "balance_sheet",
            {}
        )

        cashflow = tables.get(
            "cash_flow",
            {}
        )

        result = {
            "income_statement": income,
            "balance_sheet": balance,
            "cash_flow": cashflow,
        }

        print("OUTPUT DATA :", result)
        print("=" * 60)
        print()

        return result