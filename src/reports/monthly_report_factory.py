from models.monthly_report import MonthlyReport


class MonthlyReportFactory:
    """
    Factory responsible for creating MonthlyReport entities.

    Responsibility:
        Convert parsed metadata into a MonthlyReport object.

    This factory performs NO business logic.
    """

    @staticmethod
    def create(metadata: dict) -> MonthlyReport:

        return MonthlyReport(
            symbol=metadata["symbol"],
            title=metadata["title"],
            report_code=metadata["report_code"],
            letter_code=metadata["letter_code"],
            publish_date=metadata["publish_date"],
            period=metadata["period"],
            excel_url=metadata["excel_url"],
            excel_file=metadata["excel_file"],
            report_type=metadata.get("report_type", "Monthly"),
            company_name=metadata.get("company_name"),
            tracking_no=metadata.get("tracking_no"),
            archived=metadata.get("archived", False),
        )