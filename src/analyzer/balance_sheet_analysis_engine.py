from analyzer.balance_sheet_normalizer import BalanceSheetNormalizer
from analyzer.balance_sheet_kpi_engine import BalanceSheetKPIEngine
from analyzer.balance_sheet_growth_engine import BalanceSheetGrowthEngine
from analyzer.balance_sheet_score_engine import BalanceSheetScoreEngine


class BalanceSheetAnalysisEngine:
    """
    End-to-end analysis pipeline for a balance sheet.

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
        self.normalizer = BalanceSheetNormalizer()
        self.kpi_engine = BalanceSheetKPIEngine()
        self.growth_engine = BalanceSheetGrowthEngine()
        self.score_engine = BalanceSheetScoreEngine()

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