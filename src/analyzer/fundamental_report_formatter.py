from dashboard.dashboard_formatter import DashboardFormatter


class FundamentalReportFormatter:
    """
    Converts analysis results into the dashboard model.

    No calculations are performed here.
    """

    def __init__(self):

        self.dashboard = DashboardFormatter()

    def format(self, analysis_result):

        return self.dashboard.format(
            analysis_result
        )