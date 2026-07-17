from codal.search import search_symbol

from database.report_repository import ReportRepository
from models.report import Report


class ReportService:
    """
    Central service responsible for:

    - downloading reports
    - saving reports
    - loading reports
    """

    def __init__(self):

        self.repository = ReportRepository()

    # =====================================================
    # DOWNLOAD
    # =====================================================

    def download(self, symbol: str):

        return search_symbol(symbol)

    # =====================================================
    # SAVE
    # =====================================================

    def save(self, report: Report):

        if report is None:
            return

        self.repository.insert(report)

    # =====================================================
    # GET
    # =====================================================

    def get(self, symbol: str):

        return self.repository.get(symbol)

    # =====================================================
    # ALL
    # =====================================================

    def all(self):

        return self.repository.all()
