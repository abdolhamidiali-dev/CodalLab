from reports.base_report_parser import BaseReportParser
from analyzer.normalizers.monthly_sales_normalizer import (
    MonthlySalesNormalizer,
)


def test_monthly_sales_extract_values():

    parser = BaseReportParser(
        "./src/downloads/fesabzevar.xlsx"
    )

    tables = parser.read_all()

    normalizer = MonthlySalesNormalizer(
        tables["Table 1"]
    )

    products = normalizer.normalize()

    iron = products[2]

    assert iron["production"] is not None
    assert iron["sales"] is not None
    assert iron["price"] is not None
    assert iron["revenue"] is not None