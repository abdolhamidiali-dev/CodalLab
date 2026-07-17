from analyzer.monthly_engine import MonthlyEngine
from analyzer.report_engine import ReportEngine


def analyze_monthly(monthly_df):

    engine = MonthlyEngine(monthly_df)

    result = engine.analyze()

    summary = result["summary"]
    metrics = result["metrics"]

    report = ReportEngine(
        summary=summary,
        metrics=metrics,
    )

    report.print()

    return result