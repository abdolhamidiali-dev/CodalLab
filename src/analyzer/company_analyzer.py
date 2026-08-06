from analyzer.risk_engine import RiskEngine
from analyzer.composite_score_engine import CompositeScoreEngine
from analyzer.investment_decision_engine import InvestmentDecisionEngine
from analyzer.historical_engine import HistoricalEngine

from database.analysis_result_repository import (
    AnalysisResultRepository,
)

from database.history_repository import (
    HistoryRepository,
)


class CompanyAnalyzer:

    def __init__(
        self,
        financial_service,
        history_service,
        history_loader,
        dispatcher,
    ):

        self.financial_service = financial_service
        self.history_service = history_service
        self.history_loader = history_loader
        self.dispatcher = dispatcher

        self.result_repository = AnalysisResultRepository()
        self.history_repository = HistoryRepository()


    def _extract_ratios(
        self,
        fundamental_result,
    ):

        return {
            **fundamental_result.get(
                "profitability",
                {},
            ),
            **fundamental_result.get(
                "liquidity",
                {},
            ),
            **fundamental_result.get(
                "solvency",
                {},
            ),
        }


    def _extract_financial_score(
        self,
        fundamental_result,
    ):

        return (
            fundamental_result
            .get(
                "score_card",
                {},
            )
            .get(
                "score",
                0,
            )
        )


    def analyze(
        self,
        symbol,
        raw_financial_data,
    ):

        print(f"START ANALYSIS : {symbol}")


        # ===============================
        # Financial
        # ===============================

        self.financial_service.prepare(
            symbol,
            raw_financial_data,
        )

        fundamental_result = self.financial_service.analyze(
            symbol,
            {
                "income_statement": {
                    "score": 100,
                },
                "balance_sheet": {
                    "score": 70,
                },
                "cash_flow": {
                    "score": 100,
                },
            },
        )


        print()
        print("=" * 60)
        print("COMPANY ANALYZER FUNDAMENTAL RESULT")
        print("=" * 60)
        print(type(fundamental_result))
        print(fundamental_result)
        print("=" * 60)
        print()


        ratios = self._extract_ratios(
            fundamental_result
        )

        financial_score = self._extract_financial_score(
            fundamental_result
        )


        # ===============================
        # Download History
        # ===============================

        existing_reports = (
            self.history_repository.load_company(symbol)
        )

        if not existing_reports:

            self.history_service.download_all_reports(
                symbol,
                count=3,
            )


        # ===============================
        # Latest Monthly
        # ===============================

        latest = self.history_loader.latest(symbol)

        if latest is None:

            print(f"NO REPORT : {symbol}")

            return {
                "symbol": symbol,
                "status": "NO_REPORT",
            }


        dataframe = latest["table"]

        monthly_result = self.dispatcher.dispatch(
            latest["report_type"],
            dataframe,
        )


        print("MONTHLY RESULT DEBUG")
        # print(monthly_result)


        # ===============================
        # Monthly Score
        # ===============================

        operational_score = 0

        if isinstance(monthly_result, dict):

            if "score" in monthly_result:

                if isinstance(
                    monthly_result["score"],
                    dict,
                ):

                    operational_score = (
                        monthly_result["score"]
                        .get(
                            "score",
                            0,
                        )
                    )

                else:

                    operational_score = (
                        monthly_result["score"]
                    )

            elif "fundamental_score" in monthly_result:

                operational_score = (
                    monthly_result["fundamental_score"]
                )


        # ===============================
        # Historical
        # ===============================

        reports = (
            self.history_loader.load_company(symbol)
        )

        historical = (
            HistoricalEngine(
                reports
            ).analyze()
        )

        trend_score = historical.get(
            "trend_score",
            0,
        )


        # ===============================
        # Risk
        # ===============================

        risk_result = RiskEngine(
            ratios=ratios,
            operational=monthly_result.get(
                "metrics",
                {},
            ),
        ).calculate()


        # ===============================
        # Composite
        # ===============================

        composite_result = CompositeScoreEngine(

            financial_score=financial_score,

            operational_score=operational_score,

            trend_score=trend_score,

            risk_score=risk_result[
                "risk_score"
            ],

        ).calculate()


        # ===============================
        # Decision
        # ===============================

        decision = InvestmentDecisionEngine(

            composite_score=
            composite_result[
                "total_score"
            ],

            ratios=ratios,

            historical=historical,

        ).decide()


        # ===============================
        # Save
        # ===============================

        self.result_repository.save(

            {
                "symbol": symbol,

                "total_score":
                composite_result[
                    "total_score"
                ],

                "grade":
                composite_result[
                    "grade"
                ],

                "decision":
                decision[
                    "decision"
                ],

                "risk_score":
                risk_result[
                    "risk_score"
                ],

                "trend_score":
                trend_score,

                "operational_score":
                operational_score,

                "financial_score":
                financial_score,

            }

        )


        print(f"SAVED : {symbol}")


        return {

            "symbol": symbol,

            "fundamental":
            fundamental_result,

            "monthly":
            monthly_result,

            "historical":
            historical,

            "risk":
            risk_result,

            "composite":
            composite_result,

            "decision":
            decision,

        }