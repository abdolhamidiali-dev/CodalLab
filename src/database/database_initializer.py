from database.database import Database

from database.company_repository import CompanyRepository
from database.report_repository import ReportRepository


class DatabaseInitializer:
    """
    Initializes database and repositories.
    """

    def __init__(self):

        self.db = Database()

        self.company_repository = CompanyRepository(self.db)

        self.report_repository = ReportRepository(self.db)

    # =====================================================

    def initialize(self):

        self.company_repository.create_table()

        self.report_repository.create_table()

        return self