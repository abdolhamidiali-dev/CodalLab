from pathlib import Path

from models.report import Report
from services.report_service import ReportService


service = ReportService()


report = Report(
    symbol="TEST_SERVICE",
    title="Service Test Report",
    report_code="N-30",
    letter_code="ظ†-غ³غ°",
    publish_date="1405/03/31",
    period="1405-03",
    excel_url="https://example.com/report.xlsx",
    excel_file=Path("downloads/report.xlsx"),
    report_type="Monthly",
    company_name="Test Company",
    tracking_no="987654",
    archived=False,
)


service.save(report)


loaded = service.get("TEST_SERVICE")


print("Symbol       :", loaded.symbol)
print("Title        :", loaded.title)
print("Report Code  :", loaded.report_code)
print("Letter Code  :", loaded.letter_code)
print("Period       :", loaded.period)


print()

print("Reports:")


for row in service.all():
    print("-", row.symbol, row.period)
