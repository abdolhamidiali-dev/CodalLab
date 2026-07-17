from database.database import Database
from models.company import Company


class CompanyRepository:
    """
    Repository responsible for company persistence.
    """

    def __init__(self):

        self.db = Database()

        self._create_table()

    # =====================================================
    # TABLE
    # =====================================================

    def _create_table(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS companies (

                symbol TEXT PRIMARY KEY,

                name TEXT,

                industry TEXT,

                market TEXT,

                board TEXT,

                fiscal_year_end TEXT,

                isin TEXT,

                status TEXT

            )
            """
        )

        self.db.commit()

    # =====================================================
    # INSERT
    # =====================================================

    def insert(self, company: Company):

        cursor = self.db.cursor()

        cursor.execute(
            """
            INSERT OR REPLACE INTO companies (

                symbol,
                name,
                industry,
                market,
                board,
                fiscal_year_end,
                isin,
                status

            )

            VALUES (

                ?,?,?,?,?,?,?,?

            )
            """,
            (
                company.symbol,
                company.name,
                company.industry,
                company.market,
                company.board,
                company.fiscal_year_end,
                company.isin,
                company.status,
            ),
        )

        self.db.commit()

    # =====================================================
    # GET
    # =====================================================

    def get(self, symbol: str):

        cursor = self.db.cursor()

        cursor.execute(

            "SELECT * FROM companies WHERE symbol=?",

            (symbol,),
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return Company(

            symbol=row["symbol"],
            name=row["name"],
            industry=row["industry"],
            market=row["market"],
            board=row["board"],
            fiscal_year_end=row["fiscal_year_end"],
            isin=row["isin"],
            status=row["status"],
        )

    # =====================================================
    # ALL
    # =====================================================

    def all(self):

        cursor = self.db.cursor()

        cursor.execute(

            "SELECT * FROM companies ORDER BY symbol"

        )

        rows = cursor.fetchall()

        return [

            Company(

                symbol=row["symbol"],
                name=row["name"],
                industry=row["industry"],
                market=row["market"],
                board=row["board"],
                fiscal_year_end=row["fiscal_year_end"],
                isin=row["isin"],
                status=row["status"],

            )

            for row in rows

        ]