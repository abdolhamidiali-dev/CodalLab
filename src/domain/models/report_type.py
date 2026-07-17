from enum import Enum
from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime

class ReportPeriod(Enum):
    MONTHLY = 'monthly'
    QUARTERLY = 'quarterly'
    SEMI_ANNUAL = 'semi_annual'
    ANNUAL = 'annual'

class ReportCategory(Enum):
    FINANCIAL_STATEMENT = 'financial_statement'
    PERFORMANCE = 'performance'
    OTHER = 'other'

@dataclass
class ReportType:
    code: str
    name: str
    category: ReportCategory
    period: ReportPeriod
    description: Optional[str] = None

    def __str__(self):
        return f'{self.name} ({self.code})'

REPORT_TYPES = {
    'monthly_income': ReportType(
        code='monthly_income',
        name='گزارش عملکرد ماهانه - صورت سود و زیان',
        category=ReportCategory.PERFORMANCE,
        period=ReportPeriod.MONTHLY
    ),
    'monthly_balance': ReportType(
        code='monthly_balance',
        name='گزارش عملکرد ماهانه - ترازنامه',
        category=ReportCategory.PERFORMANCE,
        period=ReportPeriod.MONTHLY
    ),
    'quarterly_financial': ReportType(
        code='quarterly_financial',
        name='گزارش فصلی - صورت‌های مالی',
        category=ReportCategory.FINANCIAL_STATEMENT,
        period=ReportPeriod.QUARTERLY
    ),
    'annual_financial': ReportType(
        code='annual_financial',
        name='گزارش سالانه - صورت‌های مالی',
        category=ReportCategory.FINANCIAL_STATEMENT,
        period=ReportPeriod.ANNUAL
    ),
    'semi_annual_financial': ReportType(
        code='semi_annual_financial',
        name='گزارش 6 ماهه - صورت‌های مالی',
        category=ReportCategory.FINANCIAL_STATEMENT,
        period=ReportPeriod.SEMI_ANNUAL
    ),
}
