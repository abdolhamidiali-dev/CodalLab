from dataclasses import dataclass, field
from typing import Optional


# =====================================================
# INCOME STATEMENT
# =====================================================

@dataclass
class IncomeStatement:

    revenue: Optional[float] = None
    gross_profit: Optional[float] = None
    operating_profit: Optional[float] = None
    net_profit: Optional[float] = None


# =====================================================
# BALANCE SHEET
# =====================================================

@dataclass
class BalanceSheet:

    current_assets: Optional[float] = None
    non_current_assets: Optional[float] = None
    total_assets: Optional[float] = None

    current_liabilities: Optional[float] = None
    non_current_liabilities: Optional[float] = None
    total_liabilities: Optional[float] = None

    equity: Optional[float] = None


# =====================================================
# CASH FLOW
# =====================================================

@dataclass
class CashFlow:

    operating_cashflow: Optional[float] = None
    investing_cashflow: Optional[float] = None
    financing_cashflow: Optional[float] = None

    net_cashflow: Optional[float] = None


# =====================================================
# FINANCIAL DATA
# =====================================================

@dataclass
class FinancialData:

    income: IncomeStatement = field(default_factory=IncomeStatement)

    balance: BalanceSheet = field(default_factory=BalanceSheet)

    cashflow: CashFlow = field(default_factory=CashFlow)