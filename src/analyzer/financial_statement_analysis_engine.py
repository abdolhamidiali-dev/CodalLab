from analyzer.financial_statement_mapper import (
    FinancialStatementMapper,
)

from analyzer.normalizers.financial_statement_normalizer import (
    FinancialStatementNormalizer,
)


class FinancialStatementAnalysisEngine:
    """
    Prepares financial statement sections.

    Responsibility:
        - Map financial tables
        - Normalize analysis input sections

    This engine does NO financial calculation.
    """

    def __init__(self, tables):

        self.mapper = FinancialStatementMapper(
            tables
        )

    # =====================================================
    # PUBLIC
    # =====================================================

    def analyze(self):

        mapped_data = self.mapper.map()

        normalizer = FinancialStatementNormalizer(
            mapped_data
        )

        return normalizer.normalize()