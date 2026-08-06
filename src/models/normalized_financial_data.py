from dataclasses import dataclass, field
from typing import Any


@dataclass
class NormalizedFinancialData:
    """
    Standard normalized financial data.

    This object contains normalized values extracted
    from Codal financial statements.

    It contains NO business logic.
    It contains NO calculations.
    """

    income: dict[str, Any] = field(default_factory=dict)

    balance: dict[str, Any] = field(default_factory=dict)

    cashflow: dict[str, Any] = field(default_factory=dict)