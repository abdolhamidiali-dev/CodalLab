from reports.base_report_parser import BaseReportParser

from analyzer.normalizers.monthly_sales_normalizer import (
    MonthlySalesNormalizer,
)


def test_monthly_sales_normalizer_real_data():

    parser = BaseReportParser(
        "./src/downloads/fesabzevar.xlsx"
    )

    tables = parser.read_all()

    table = tables["Table 1"]

    normalizer = MonthlySalesNormalizer(
        table
    )

    result = normalizer.normalize()

    assert isinstance(result, list)

    assert len(result) > 0

    assert "product" in result[0]

    assert "unit" in result[0]

    assert "raw" in result[0]