from analyzer.income_statement_engine import IncomeStatementEngine


def test_income_statement_engine_structure():

    engine = IncomeStatementEngine()

    result = engine.analyze()

    assert isinstance(result, dict)

    assert "gross_profit" in result
    assert "operating_profit" in result
    assert "net_profit" in result

    assert "gross_margin" in result
    assert "operating_margin" in result
    assert "net_margin" in result


def test_income_statement_engine_placeholders():

    engine = IncomeStatementEngine()

    result = engine.analyze()

    assert result["gross_profit"] is None
    assert result["operating_profit"] is None
    assert result["net_profit"] is None