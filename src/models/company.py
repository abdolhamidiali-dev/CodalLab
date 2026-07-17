from dataclasses import dataclass
from typing import Optional


@dataclass
class Company:
    """
    Company Entity

    Represents a listed company in the Iranian
    capital market.
    """

    symbol: str

    name: Optional[str] = None

    industry: Optional[str] = None

    market: Optional[str] = None

    board: Optional[str] = None

    fiscal_year_end: Optional[str] = None

    isin: Optional[str] = None

    status: Optional[str] = None