from codal.search import search_symbol_page

from services.report_service import ReportService


class HistoryService:
    """
    Download reports and archive them.
    """

    def __init__(self):

        self.report_service = ReportService()


    # =====================================================
    # ARCHIVE
    # =====================================================

    def archive_report(self, report):

        if report is None:
            return False

        self.report_service.save(report)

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

        total = 0


        monthly = self.download_reports(
            symbol,
            count,
            "monthly"
        )


        quarterly = self.download_reports(
            symbol,
            count,
            "quarterly"
        )


        total = monthly + quarterly


        return total