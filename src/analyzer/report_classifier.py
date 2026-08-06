"""
Determines the logical type of a Codal report.

    This class is intentionally independent from
    Downloader, Parser and History modules.
"""

from enum import Enum


class ReportClassifier:
    """Classifies Codal reports into logical types."""

    class Type(Enum):
        MONTHLY = "monthly"
        QUARTERLY = "quarterly"
        FINANCIAL_STATEMENT = "financial_statement"
        INCOME = "income"
        BALANCE = "balance"
        CASHFLOW = "cashflow"
        NOTES = "notes"
        UNKNOWN = "unknown"

    MONTHLY = Type.MONTHLY
    QUARTERLY = Type.QUARTERLY
    FINANCIAL_STATEMENT = Type.FINANCIAL_STATEMENT
    INCOME = Type.INCOME
    BALANCE = Type.BALANCE
    CASHFLOW = Type.CASHFLOW
    NOTES = Type.NOTES
    UNKNOWN = Type.UNKNOWN

    def classify(self, letter_code: str, title: str) -> Type:
        """
        Classify a report based on its letter code and title.

        Args:
            letter_code: The letter code of the report.
            title: The title of the report.

        Returns:
            The classified report type.
        """
        # =====================================
        # Monthly Activity Report
        # =====================================

        if letter_code == "ن-۳۰":
            return self.MONTHLY

        # =====================================
        # Income Statement
        # =====================================

        if (
            "صورت سود و زیان" in title
            or "سود و زیان" in title
        ):
            return self.INCOME

        # =====================================
        # Balance Sheet
        # =====================================

        if (
            "ترازنامه" in title
            or "صورت وضعیت مالی" in title
        ):
            return self.BALANCE

        # =====================================
        # Cash Flow Statement
        # =====================================

        if (
            "جریان وجوه نقد" in title
        ):
            return self.CASHFLOW

        # =====================================
        # Quarterly / Interim Financial Statements
        # =====================================

        if (
            "صورت‌های مالی" in title
            or "صورت‌های مالی" in title
            or "میاندوره" in title
            or "میان دوره" in title
        ):
            return self.QUARTERLY

        # =====================================
        # Notes and Explanations
        # =====================================

        if (
            "یادداشت" in title
            or "توضیحات" in title
        ):
            return self.NOTES

        # =====================================
        # Financial Statement (fallback)
        # =====================================

        if (
            "صورت" in title
            or "گزارش" in title
        ):
            return self.FINANCIAL_STATEMENT

        return self.UNKNOWN
