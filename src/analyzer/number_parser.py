import math
import pandas as pd


class NumberParser:
    """
    Converts Persian/Arabic formatted numbers into Python numbers.

    Examples
    --------
    "۲۸۰,۴۵۹" -> 280459
    "18,250" -> 18250
    "-" -> None
    "" -> None
    NaN -> None
    """

    _translation = str.maketrans(
        "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩",
        "01234567890123456789"
    )

    @classmethod
    def parse(cls, value):

        # None
        if value is None:
            return None

        # pandas NaN
        if pd.isna(value):
            return None

        # already numeric
        if isinstance(value, (int, float)):

            if isinstance(value, float) and math.isnan(value):
                return None

            return value

        # convert to string
        text = str(value).strip()

        if text in ("", "-", "—", "nan", "None"):
            return None

        # Persian digits -> English
        text = text.translate(cls._translation)

        # remove thousand separator
        text = text.replace(",", "")

        try:

            if "." in text:
                return float(text)

            return int(text)

        except Exception:

            return None