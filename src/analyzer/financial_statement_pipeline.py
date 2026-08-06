from analyzer.financial_statement_collector import (
    FinancialStatementCollector,
)

from analyzer.financial_statement_normalizer import (
    FinancialStatementNormalizer,
)


class FinancialStatementPipeline:
    """
    Financial statement preparation pipeline.

    Flow:

        Raw Tables
            |
            v
        Collector
            |
            v
        Normalizer
            |
            v
        Normalized Statements
    """

    def __init__(self):

        self.collector = (
            FinancialStatementCollector()
        )

        self.normalizer = (
            FinancialStatementNormalizer()
        )

    def run(
        self,
        tables: dict,
    ):

        collected = self.collector.collect(
            tables
        )

        normalized = self.normalizer.normalize(
            collected
        )

        return normalized