from analyzer.normalizers.number_normalizer import (
    NumberNormalizer,
)


def test_number_normalizer():

    assert NumberNormalizer.parse("1,234") == 1234
    assert NumberNormalizer.parse("۸۹,۸۵۷,۰۰۰") == 89857000
    assert NumberNormalizer.parse("125.5") == 125.5
    assert NumberNormalizer.parse("") is None
    assert NumberNormalizer.parse(None) is None
    assert NumberNormalizer.parse("abc") is None