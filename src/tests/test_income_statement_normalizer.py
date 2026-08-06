import pandas as pd

from analyzer.normalizers.income_statement_normalizer import (
    IncomeStatementNormalizer,
)


def test_income_statement_normalizer_structure():

    normalizer = IncomeStatementNormalizer()

    result = normalizer.normalize()

    assert isinstance(result, dict)

    assert "revenue" in result
    assert "net_profit" in result
    assert "eps" in result


def test_income_statement_normalizer_real_dataframe():

    df = pd.DataFrame(
        {
            "شرح": [
                "درآمدهای عملیاتی",
                "بهای تمام شده",
                "سود ناخالص",
                "سود عملیاتی",
                "سود خالص",
            ],
            "مبلغ": [
                1000,
                700,
                300,
                200,
                150,
            ],
        }
    )

    normalizer = IncomeStatementNormalizer(df)

    result = normalizer.normalize()

    assert result["revenue"] == 1000
    assert result["cost_of_revenue"] == 700
    assert result["gross_profit"] == 300
    assert result["operating_profit"] == 200
    assert result["net_profit"] == 150