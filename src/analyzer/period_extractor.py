import re


class PeriodExtractor:
    """
    Extracts fiscal period from Codal report title.

    Example:

    گزارش فعالیت ماهانه دوره ۱ ماهه منتهی به ۱۴۰۵/۰۳/۳۱

    -> 1405-03
    """

    @staticmethod
    def extract(title: str):

        if not title:
            return None

        title = str(title)

        pattern = r"(\d{4})/(\d{2})/\d{2}"

        match = re.search(pattern, title)

        if match is None:
            return None

        year = match.group(1)
        month = match.group(2)

        return f"{year}-{month}"