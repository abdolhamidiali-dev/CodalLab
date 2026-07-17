from services.company_service import CompanyService
from models.company import Company


service = CompanyService()

company = Company(
    symbol="TEST_SERVICE",
    name="Service Test Company",
    industry="Software",
)

service.save(company)

loaded = service.get("TEST_SERVICE")

print("Symbol   :", loaded.symbol)
print("Name     :", loaded.name)
print("Industry :", loaded.industry)

print()

print("All Companies:")

for company in service.all():
    print("-", company.symbol)