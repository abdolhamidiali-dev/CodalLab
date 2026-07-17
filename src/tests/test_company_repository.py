from database.company_repository import CompanyRepository
from models.company import Company


repository = CompanyRepository()

company = Company(
    symbol="TEST",
    name="Test Company",
    industry="Testing",
)

repository.insert(company)

loaded = repository.get("TEST")

print("Symbol   :", loaded.symbol)
print("Name     :", loaded.name)
print("Industry :", loaded.industry)