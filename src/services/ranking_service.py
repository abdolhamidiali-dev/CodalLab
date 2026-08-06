from analyzer.ranking_engine import RankingEngine


class RankingService:
    """
    Service layer for ranking analyzed companies.

    Reads existing analysis results
    and creates market ranking.
    """


    def __init__(
        self,
        result_repository,
    ):

        self.result_repository = result_repository



    def rank_companies(self):

        # =====================================
        # Load stored analysis results
        # =====================================

        companies = (
            self.result_repository.get_all()
        )


        if not companies:

            return []



        # =====================================
        # Prepare ranking data
        # =====================================

        ranking_data = []


        for company in companies:

            ranking_data.append(
                {
                    "symbol":
                    company.get(
                        "symbol"
                    ),

                    "total_score":
                    company.get(
                        "total_score",
                        0,
                    ),

                    "grade":
                    company.get(
                        "grade",
                        "",
                    ),

                    "decision":
                    company.get(
                        "decision",
                        "",
                    ),
                }
            )



        # =====================================
        # Ranking Engine
        # =====================================

        return RankingEngine(
            ranking_data
        ).rank()