from analyzer.financial_statement_engine import FinancialStatementEngine
from analyzer.number_parser import NumberParser


class IncomeStatementEngine(FinancialStatementEngine):
    """
    Income Statement Analyzer
    """

    def analyze(self):

        if self.count() == 0:
            return {}

        df = self.table(0)

        if df is None:
            return {}

        metrics = {
            "revenue": None,
            "gross_profit": None,
            "operating_profit": None,
            "net_profit": None,
        }

        for _, row in df.iterrows():

            title = str(row.iloc[0]).strip()

            value = NumberParser.parse(row.iloc[-1])

            if value is None:
                continue

            if "درآمد" in title or "فروش" in title:
                if metrics["revenue"] is None:
                    metrics["revenue"] = value

            elif "سود ناخالص" in title:
                metrics["gross_profit"] = value

            elif "سود عملیاتی" in title:
                metrics["operating_profit"] = value

            elif "سود خالص" in title:
                metrics["net_profit"] = value

        return metrics