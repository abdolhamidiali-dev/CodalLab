from pathlib import Path
import sys


# اضافه کردن پوشه src به مسیر Import
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from reports.monthly_report_parser import MonthlyReportParser


excel_file = Path(__file__).resolve().parents[1] / "downloads" / "fesabzevar.xlsx"

parser = MonthlyReportParser(excel_file)

print("Sheets:")

for sheet in parser.sheet_names():
    print("-", sheet)

print()

print("Reading first sheet...")

first_sheet = parser.sheet_names()[0]

df = parser.read_sheet(first_sheet)

print(df.head())