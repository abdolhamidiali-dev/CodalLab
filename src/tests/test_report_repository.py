from pathlib import Path

from database.report_repository import ReportRepository
from models.report import Report


repository = ReportRepository()

report = Report(
    symbol="TEST_REPORT",
    title="Monthly Activity Report",
    report_code="N-30",
    letter_code="ظ†-غ³غ°",
    publish_date="1405/03/31",
    period="1405-03",
    excel_url="https://example.com/report.xlsx",
    excel_file=Path("downloads/report.xlsx"),
    report_type="Monthly",
    company_name="Test Company",
    tracking_no="123456",
    archived=False,
)

repository.insert(report)

loaded = repository.get("TEST_REPORT")

print("Symbol       :", loaded.symbol)
print("Title        :", loaded.title)
print("Report Code  :", loaded.report_code)
print("Letter Code  :", loaded.letter_code)
print("Period       :", loaded.period)

print()

print("Reports in Database:")

for row in repository.all():
    print("-", row.symbol, row.period)