from codal.search import search_symbol_page

from database.history_repository import HistoryRepository


class HistoryService:
    """
    Download reports and archive them.

    Smart Download:
    - Skip reports already archived.
    - Download only new reports.
    """

    def __init__(self):

        self.history_repository = HistoryRepository()


    # =====================================================
    # ARCHIVE
    # =====================================================

    def archive_report(self, report):

        if report is None:
            return False

        self.history_repository.insert(
            report
        )

        return True


    # =====================================================
    # DOWNLOAD TYPE
    # =====================================================

    def download_reports(
        self,
        symbol,
        count=3,
        report_type="monthly",
    ):

        archived = 0


        for page in range(1, count + 1):

            report = search_symbol_page(
                symbol=symbol,
                page=page,
                required_report_type=report_type,
            )


            if report is None:
                continue


            if self.history_repository.exists(
                symbol=report.symbol,
                period=report.period,
                report_type=report.report_type,
            ):

                print(
                    f"Already archived : "
                    f"{report.symbol} "
                    f"{report.period} "
                    f"{report.report_type}"
                )

                continue


            if self.archive_report(report):

                archived += 1


        return archived


    # =====================================================
    # DOWNLOAD ALL
    # =====================================================

    def download_all_reports(
        self,
        symbol,
        count=3,
    ):

        monthly = self.download_reports(
            symbol,
            count,
            "monthly",
        )


        quarterly = self.download_reports(
            symbol,
            count,
            "quarterly",
        )


        return monthly + quarterly