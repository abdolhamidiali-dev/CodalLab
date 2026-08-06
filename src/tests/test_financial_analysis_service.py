from services.financial_analysis_service import (
    FinancialAnalysisService,
)


def test_financial_analysis_service_flow():

    service = FinancialAnalysisService()

    raw_statements = {
        "income_statement": {
            "revenue": 1000,
            "gross_profit": 400,
            "operating_profit": 200,
            "net_profit": 150,
        },
        "balance_sheet": {
            "current_assets": 500,
            "total_assets": 1000,
            "total_liabilities": 400,
            "equity": 600,
        },
        "cash_flow": {
            "operating_cashflow": 200,
            "net_cashflow": 100,
        },
    }

    prepared = service.prepare(
        "TEST_FINANCIAL_SERVICE",
        raw_statements,
    )

    assert "income_statement" in prepared
    assert "balance_sheet" in prepared
    assert "cash_flow" in prepared

    result = service.analyze(
        "TEST_FINANCIAL_SERVICE",
        {
            "income_statement": {
                "score": 100,
            },
            "balance_sheet": {
                "score": 100,
            },
            "cash_flow": {
                "score": 100,
            },
        },
    )

    assert isinstance(result, dict)