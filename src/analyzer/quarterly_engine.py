import pandas as pd


class QuarterlyEngine:
    """
    Quarterly Fundamental Analysis Engine

    Version 1:
        - Analyze quarterly report structure
        - Detect financial statement sections
        - No financial calculations yet
    """

    def __init__(self, dataframe: pd.DataFrame):

        self.df = dataframe.copy()

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        summary = self._build_summary()

        metrics = {
            "financial_statement_detected": self._detect_statement_type(),
        }

        return {
            "summary": summary,
            "metrics": metrics,
            "score": {},
        }

    # =====================================================
    # SUMMARY
    # =====================================================

    def _build_summary(self):

        return {
            "rows": len(self.df),
            "columns": list(self.df.columns),
            "detected_sections": self._find_sections(),
        }

    # =====================================================
    # DETECT SECTIONS
    # =====================================================

    def _find_sections(self):

        sections = []

        text = " ".join(
            self.df.astype(str)
            .fillna("")
            .values
            .flatten()
        )

        checks = {
            "balance_sheet": [
                "دارایی",
                "بدهی",
                "حقوق صاحبان سهام",
            ],
            "income_statement": [
                "درآمد",
                "فروش",
                "سود",
            ],
            "cash_flow": [
                "جریان وجوه نقد",
                "وجه نقد",
            ],
        }

        for name, keywords in checks.items():

            for keyword in keywords:

                if keyword in text:

                    sections.append(name)
                    break

        return list(set(sections))

    # =====================================================
    # TYPE DETECTION
    # =====================================================

    def _detect_statement_type(self):

        sections = self._find_sections()

        if not sections:
            return "unknown"

        if len(sections) >= 2:
            return "financial_statement"

        return sections[0]