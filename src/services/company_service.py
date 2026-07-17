from database.company_repository import CompanyRepository
from models.company import Company


class CompanyService:
    """
    Service responsible for company operations.
    """

    def __init__(self):

        self.repository = CompanyRepository()

    # =====================================================
    # CREATE / UPDATE
    # =====================================================

    def save(self, company: Company):

        self.repository.insert(company)

    # =====================================================
    # GET
    # =====================================================

    def get(self, symbol: str):

        return self.repository.get(symbol)

    # =====================================================
    # LIST
    # =====================================================

    def all(self):

        return self.repository.all()