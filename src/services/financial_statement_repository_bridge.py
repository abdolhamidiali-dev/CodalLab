from database.financial_data_repository import (
    FinancialDataRepository,
)


class FinancialStatementRepositoryBridge:
    """
    Connects normalized financial statements
    to FinancialDataRepository.

    Responsibility:
        - Save prepared financial data
        - No financial calculation
    """

    def __init__(self):

        self.repository = (
            FinancialDataRepository()
        )

    def save(
        self,
        symbol: str,
        statements: dict,
    ):

        data = {
            "income_statement": statements.get(
                "income_statement",
                {},
            ),
            "balance_sheet": statements.get(
                "balance_sheet",
                {},
            ),
            "cash_flow": statements.get(
                "cash_flow",
                {},
            ),
        }

        return self.repository.save(
            symbol,
            data,
        )

    def get(
        self,
        symbol: str,
    ):

        return self.repository.get(
            symbol
        )