from pathlib import Path
import pandas as pd

file = Path(r".\downloads\شپنا_1513235.xlsx")

print("=" * 60)
print(file)
print("=" * 60)

print("Exists:", file.exists())

if file.exists():
    print("Size:", file.stat().st_size)

print()

# Excel Test
try:
    excel = pd.ExcelFile(file)

    print("EXCEL FILE")

    print("Sheets:")

    for sheet in excel.sheet_names:
        print("-", sheet)

except Exception as e:

    print("Excel Error:")

    print(e)

print()

# HTML Test
try:

    tables = pd.read_html(file)

    print("HTML FILE")

    print("Tables:", len(tables))

except Exception as e:

    print("HTML Error:")

    print(e)