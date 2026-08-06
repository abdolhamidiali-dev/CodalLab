class NumberNormalizer:
    """
    Converts Codal numeric strings to Python numbers.
    """

    @staticmethod
    def parse(value):

        if value is None:
            return None

        text = str(value).strip()

        if text == "":
            return None

        text = (
            text.replace(",", "")
                .replace("٬", "")
                .replace(" ", "")
        )

        try:
            return int(text)
        except ValueError:
            try:
                return float(text)
            except ValueError:
                return None