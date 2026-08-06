from reports.base_report_parser import BaseReportParser
from analyzer.financial_statement_mapper import FinancialStatementMapper


def test_codal_real_data_mapping():

    file_path = "src/downloads/fesabzevar.xlsx"

    parser = BaseReportParser(
        file_path
    )

    tables = parser.read_all()

    mapper = FinancialStatementMapper(
        tables
    )

    result = mapper.map()

    assert result["sales"] is not None

    assert result["materials"] is not None

    assert result["energy"] is not None

    assert result["currency"] is not None

    assert result["notes"] is not None