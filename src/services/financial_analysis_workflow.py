from analyzer.financial_statement_pipeline import (
    FinancialStatementPipeline,
)

from services.financial_statement_repository_bridge import (
    FinancialStatementRepositoryBridge,
)

from analyzer.financial_statement_finder import (
    FinancialStatementFinder,
)

from analyzer.financial_statement_loader import (
    FinancialStatementLoader,
)

from reports.base_report_parser import (
    BaseReportParser,
)

from analyzer.financial_statement_mapper import (
    FinancialStatementMapper,
)


class FinancialAnalysisWorkflow:
    """
    Complete financial statement preparation workflow.
    """

    def __init__(self):

        self.pipeline = FinancialStatementPipeline()

        self.bridge = (
            FinancialStatementRepositoryBridge()
        )

        self.finder = FinancialStatementFinder()

        self.loader = FinancialStatementLoader()

    def execute(
        self,
        symbol: str,
        raw_statements: dict,
    ):

        print()
        print("=" * 60)
        print("ENTERED FinancialAnalysisWorkflow.execute")
        print("SYMBOL :", symbol)
        print("=" * 60)
        print()

        report = self.finder.find_latest(symbol)

        print("REPORT :", report)

        if report is None:

            print("NO FINANCIAL REPORT FOUND")
            print("USING RAW STATEMENTS")

            normalized = self.pipeline.run(
                raw_statements
            )

        else:

            print("FINANCIAL REPORT FOUND")

            loaded = self.loader.load_latest(symbol)

            print("LOADED :", loaded)

            if (
                loaded is None
                or loaded.get("file") is None
            ):

                print("NO FILE -> USING RAW STATEMENTS")

                normalized = self.pipeline.run(
                    raw_statements
                )

            else:

                print("FILE :", loaded["file"])

                parser = BaseReportParser(
                    loaded["file"]
                )

                tables = parser.read_all()

                print()
                print("=" * 60)
                print("PARSER TABLES")
                print("=" * 60)
                print(type(tables))
                print("COUNT :", len(tables))

                for name in tables:
                    print(name)

                print("=" * 60)
                print()

                mapped = FinancialStatementMapper(
                    tables
                ).map()

                normalized = self.pipeline.run(
                    mapped
                )

        repository_data = {

            "income_statement": {
                "normalized": normalized.income,
            },

            "balance_sheet": {
                "normalized": normalized.balance,
            },

            "cash_flow": {
                "normalized": normalized.cashflow,
            },

        }

        print()
        print("=" * 60)
        print("WORKFLOW REPOSITORY DATA")
        print("=" * 60)
        print(repository_data)
        print("=" * 60)
        print()

        self.bridge.save(
            symbol,
            repository_data,
        )

        return repository_data