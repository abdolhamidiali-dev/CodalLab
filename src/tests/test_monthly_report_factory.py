from pathlib import Path

from reports.monthly_report_factory import MonthlyReportFactory
from models.monthly_report import MonthlyReport


def test_monthly_report_factory_create():

    metadata = {
        "symbol": "TEST",
        "title": "Monthly Report",
        "report_code": "N-30",
        "letter_code": "ن-۳۰",
        "publish_date": "1405/03/31",
        "period": "1405-03",
        "excel_url": "https://example.com/report.xlsx",
        "excel_file": Path("downloads/report.xlsx"),
        "report_type": "Monthly",
        "company_name": "Test Company",
        "tracking_no": "123456",
        "archived": False,
    }

    report = MonthlyReportFactory.create(metadata)

    assert isinstance(report, MonthlyReport)

    assert report.symbol == "TEST"

    assert report.title == "Monthly Report"

    assert report.report_code == "N-30"

    assert report.report_type == "Monthly"

    assert report.company_name == "Test Company"

    assert report.archived is False