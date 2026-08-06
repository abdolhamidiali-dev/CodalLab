class RankingEngine:
    """
    Company Ranking Engine

    Responsible for ranking companies based on
    fundamental analysis results.

    Future Versions:
        - Score Ranking
        - Industry Ranking
        - Peer Comparison
        - Multi Factor Ranking
        - Investment Ranking
    """

    def __init__(self, data=None):

        self.data = data or {}

    # =====================================================
    # PUBLIC
    # =====================================================

    def rank(self):

        return {
            "company": self.company(),
            "rank": self.rank_value(),
            "score": self.score(),
        }

    # =====================================================
    # PLACEHOLDERS
    # =====================================================

    def company(self):

        return None

    def rank_value(self):

        return None

    def score(self):

        return None