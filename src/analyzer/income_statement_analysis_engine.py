from analyzer.income_statement_normalizer import IncomeStatementNormalizer
from analyzer.income_statement_kpi_engine import IncomeStatementKPIEngine
from analyzer.income_statement_growth_engine import IncomeStatementGrowthEngine
from analyzer.income_statement_score_engine import IncomeStatementScoreEngine


class IncomeStatementAnalysisEngine:
    """
    End-to-end analysis pipeline for an income statement.

    Pipeline:
        Raw Data
            ↓
        Normalizer
            ↓
        KPI Engine
            ↓
        Growth Engine
            ↓
        Score Engine
    """

    def __init__(self):
        self.normalizer = IncomeStatementNormalizer()
        self.kpi_engine = IncomeStatementKPIEngine()
        self.growth_engine = IncomeStatementGrowthEngine()
        self.score_engine = IncomeStatementScoreEngine()

    def analyze(self, previous_raw_data: dict, current_raw_data: dict) -> dict:
        previous = self.normalizer.normalize(previous_raw_data)
        current = self.normalizer.normalize(current_raw_data)

        kpis = self.kpi_engine.analyze(current)
        growth = self.growth_engine.analyze(previous, current)
        score = self.score_engine.calculate(kpis, growth)

        return {
            "normalized": current,
            "kpis": kpis,
            "growth": growth,
            "score": score,
        }