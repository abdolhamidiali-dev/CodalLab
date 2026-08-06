from analyzer.company_analyzer import CompanyAnalyzer
from analyzer.report_engine import ReportEngine

from services.financial_analysis_service import (
    FinancialAnalysisService,
)

from services.history_service import (
    HistoryService,
)

from analyzer.history_loader import (
    HistoryLoader,
)

from services.report_dispatcher import (
    ReportDispatcher,
)

from services.ranking_service import (
    RankingService,
)

from database.analysis_result_repository import (
    AnalysisResultRepository,
)


def main():

    print("=" * 50)
    print("CodalLab v1.3")
    print("=" * 50)


    symbols = [
        "فسبزوار",
        "فولاد",
        "شپنا",
    ]


    financial_service = FinancialAnalysisService()

    history_service = HistoryService()

    history_loader = HistoryLoader()

    dispatcher = ReportDispatcher()


    analyzer = CompanyAnalyzer(

        financial_service=financial_service,

        history_service=history_service,

        history_loader=history_loader,

        dispatcher=dispatcher,

    )


    selected_result = None


    for symbol in symbols:

        print()
        print(
            f"Analyzing : {symbol}"
        )


        raw_financial_data = {

            "income_statement": {
                "revenue": 0,
                "gross_profit": 0,
                "operating_profit": 0,
                "net_profit": 0,
            },


            "balance_sheet": {

                "current_assets": 0,
                "non_current_assets": 0,
                "total_assets": 0,

                "current_liabilities": 0,
                "non_current_liabilities": 0,
                "total_liabilities": 0,

                "equity": 0,
            },


            "cash_flow": {

                "operating_cashflow": 0,
                "investing_cashflow": 0,
                "financing_cashflow": 0,

                "net_cashflow": 0,
            },

        }


        result = analyzer.analyze(

            symbol,

            raw_financial_data,

        )


        if symbol == "فسبزوار":

            selected_result = result



    print()

    print("COMPANY RANKING")

    print("-" * 50)


    ranking_service = RankingService(

        AnalysisResultRepository()

    )


    ranking = ranking_service.rank_companies()


    for row in ranking:

        print(row)



    if selected_result is None:

        return



    print()

    print("ANALYSIS COMPLETED")


    print()

    print("RISK ANALYSIS")

    print("-" * 50)

    print(
        selected_result["risk"]
    )


    print()

    print(
        "COMPOSITE INVESTMENT SCORE"
    )

    print("-" * 50)

    print(
        selected_result["composite"]
    )


    print()

    print(
        selected_result["decision"]
    )


    monthly = selected_result["monthly"]


    ReportEngine(

        summary=monthly["summary"],

        metrics=monthly["metrics"],

        score=monthly["score"],

        historical=selected_result["historical"],

        decision=selected_result["decision"],

    ).print()



if __name__ == "__main__":

    main()