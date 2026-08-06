from analyzer.cash_flow_normalizer import CashFlowNormalizer
from analyzer.cash_flow_kpi_engine import CashFlowKPIEngine
from analyzer.cash_flow_growth_engine import CashFlowGrowthEngine
from analyzer.cash_flow_score_engine import CashFlowScoreEngine


class CashFlowAnalysisEngine:
    """
    End-to-end analysis pipeline for a cash flow statement.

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
        self.normalizer = CashFlowNormalizer()
        self.kpi_engine = CashFlowKPIEngine()
        self.growth_engine = CashFlowGrowthEngine()
        self.score_engine = CashFlowScoreEngine()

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