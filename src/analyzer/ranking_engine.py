class RankingEngine:
    """
    Creates a ranked list of analyzed companies.

    Ranking is primarily based on total_score
    in descending order.
    """

    def __init__(self, companies):

        self.companies = companies or []

    def rank(self):

        # =====================================
        # Remove invalid records
        # =====================================

        valid_companies = [

            company

            for company in self.companies

            if company.get("symbol")
        ]

        # =====================================
        # Sort by score (descending)
        # If scores are equal,
        # sort alphabetically by symbol.
        # =====================================

        ranked = sorted(

            valid_companies,

            key=lambda company: (

                -company.get(
                    "total_score",
                    0,
                ),

                company.get(
                    "symbol",
                    "",
                ),

            ),

        )

        # =====================================
        # Build ranking result
        # =====================================

        result = []

        for index, company in enumerate(

            ranked,

            start=1,

        ):

            result.append(

                {

                    "rank": index,

                    "symbol": company.get(
                        "symbol"
                    ),

                    "score": round(

                        company.get(
                            "total_score",
                            0,
                        ),

                        2,

                    ),

                    "grade": company.get(
                        "grade",
                        "",
                    ),

                    "decision": company.get(
                        "decision",
                        "",
                    ),

                }

            )

        return result