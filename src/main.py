from analyzer.history_loader import HistoryLoader
from analyzer.historical_engine import HistoricalEngine
from analyzer.report_engine import ReportEngine

from services.report_dispatcher import ReportDispatcher
from services.history_service import HistoryService


def main():

    print("=" * 50)
    print("CodalLab v1.3")
    print("=" * 50)

    symbol = "فسبزوار"

    # =====================================================
    # Download & Archive Multiple Periods
    # =====================================================

    history_service = HistoryService()

    archived = history_service.download_all_reports(
    	symbol,
    	count=3,
      )
    print(f"Archived {archived} reports for {symbol}")

    # =====================================================
    # Get Latest Report from History
    # =====================================================

    loader = HistoryLoader()

    latest = loader.latest(symbol)

    if latest is None:
        print("No reports found in history.")
        return

    print(f"Latest Period : {latest['period']}")

    # =====================================================
    # Read Report
    # =====================================================

    dataframe = latest["table"]

    # =====================================================
    # Dispatch
    # =====================================================

    dispatcher = ReportDispatcher()

    result = dispatcher.dispatch(
    	latest["report_type"],
    	dataframe,
      )

    # =====================================================
    # Historical Analysis
    # =====================================================

    reports = loader.load_company(symbol)

    historical = HistoricalEngine(reports).analyze()

    # =====================================================
    # Final Report
    # =====================================================

    ReportEngine(
        summary=result["summary"],
        metrics=result["metrics"],
        score=result["score"],
        historical=historical,
    ).print()


if __name__ == "__main__":
    main()