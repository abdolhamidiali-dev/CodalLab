from pathlib import Path

import pandas as pd

from reports.base_report_parser import BaseReportParser


def test_read_excel_sheet(tmp_path):

    file_path = tmp_path / "test_report.xlsx"

    data = {
        "A": [1, 2],
        "B": [3, 4],
    }

    dataframe = pd.DataFrame(data)

    dataframe.to_excel(
        file_path,
        index=False,
    )

    parser = BaseReportParser(file_path)

    sheets = parser.sheet_names()

    assert len(sheets) == 1

    result = parser.read_sheet(sheets[0])

    assert list(result.columns) == ["A", "B"]

    assert len(result) == 2


def test_read_all_excel_sheets(tmp_path):

    file_path = tmp_path / "multi_sheet.xlsx"

    with pd.ExcelWriter(file_path) as writer:

        pd.DataFrame(
            {"A": [1]}
        ).to_excel(
            writer,
            sheet_name="Sheet1",
            index=False,
        )

        pd.DataFrame(
            {"B": [2]}
        ).to_excel(
            writer,
            sheet_name="Sheet2",
            index=False,
        )

    parser = BaseReportParser(file_path)

    result = parser.read_all()

    assert "Sheet1" in result

    assert "Sheet2" in result

    assert len(result["Sheet1"]) == 1

    assert len(result["Sheet2"]) == 1