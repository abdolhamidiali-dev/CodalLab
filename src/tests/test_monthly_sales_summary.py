from reports.base_report_parser import BaseReportParser
from analyzer.normalizers.monthly_sales_normalizer import (
    MonthlySalesNormalizer,
)


def test_monthly_sales_summary():

    parser = BaseReportParser(
        "./src/downloads/fesabzevar.xlsx"
    )

    tables = parser.read_all()

    normalizer = MonthlySalesNormalizer(
        tables["Table 1"]
    )

    products = normalizer.normalize()

    assert len(products) > 0

    first = products[0]

    assert "product" in first
    assert "production" in first
    assert "sales" in first
    assert "price" in first
    assert "revenue" in first