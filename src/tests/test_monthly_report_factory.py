from pathlib import Path

from reports.monthly_report_factory import MonthlyReportFactory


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

print("Symbol       :", report.symbol)
print("Title        :", report.title)
print("Report Code  :", report.report_code)
print("Letter Code  :", report.letter_code)
print("Period       :", report.period)
print("Report Type  :", report.report_type)
print("Company      :", report.company_name)
print("Tracking No  :", report.tracking_no)
print("Archived     :", report.archived)