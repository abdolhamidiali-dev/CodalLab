from dataclasses import dataclass, field


@dataclass
class FundamentalProfile:
    """
    Central domain model for fundamental analysis.

    Every engine gradually fills this object.
    """

    # =====================================================
    # Company
    # =====================================================

    symbol: str = ""
    company_name: str = ""
    industry: str = ""

    # =====================================================
    # Monthly
    # =====================================================

    monthly_metrics: dict = field(default_factory=dict)

    # =====================================================
    # Quarterly
    # =====================================================

    quarterly_metrics: dict = field(default_factory=dict)

    # =====================================================
    # Yearly
    # =====================================================

    yearly_metrics: dict = field(default_factory=dict)

    # =====================================================
    # Financial Statements
    # =====================================================

    income_statement: dict = field(default_factory=dict)

    balance_sheet: dict = field(default_factory=dict)

    cashflow_statement: dict = field(default_factory=dict)

    # =====================================================
    # Ratios
    # =====================================================

    ratios: dict = field(default_factory=dict)

    # =====================================================
    # Forecast
    # =====================================================

    forecasts: dict = field(default_factory=dict)

    # =====================================================
    # Valuation
    # =====================================================

    valuation: dict = field(default_factory=dict)

    # =====================================================
    # Risk
    # =====================================================

    risks: dict = field(default_factory=dict)

    # =====================================================
    # Historical
    # =====================================================

    historical: dict = field(default_factory=dict)

    # =====================================================
    # Decision
    # =====================================================

    score: float = 0.0
    decision: str = "UNKNOWN"

    # =====================================================
    # Metadata
    # =====================================================

    metadata: dict = field(default_factory=dict)