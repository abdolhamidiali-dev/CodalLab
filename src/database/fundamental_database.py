from pathlib import Path
import sqlite3


class FundamentalDatabase:
    """
    SQLite storage for CodalLab.
    """

    def __init__(self, database="fundamental.db"):

        db_path = Path("database")

        db_path.mkdir(exist_ok=True)

        self.db_file = db_path / database

        self.connection = sqlite3.connect(self.db_file)

        self.cursor = self.connection.cursor()

        self._create_tables()

    # =====================================================
    # TABLES
    # =====================================================

    def _create_tables(self):

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS monthly_reports(

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                symbol TEXT,

                period TEXT,

                revenue_growth REAL,

                production_growth REAL,

                sales_growth REAL,

                inventory_change REAL,

                average_price REAL,

                score REAL,

                decision TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        self.connection.commit()

    # =====================================================
    # INSERT
    # =====================================================

    def insert_report(

        self,

        symbol,

        period,

        metrics,

        decision,

    ):

        self.cursor.execute(

            """
            INSERT INTO monthly_reports(

                symbol,
                period,
                revenue_growth,
                production_growth,
                sales_growth,
                inventory_change,
                average_price,
                score,
                decision

            )

            VALUES(?,?,?,?,?,?,?,?,?)
            """,

            (

                symbol,

                period,

                metrics.get("revenue_growth"),

                metrics.get("production_growth"),

                metrics.get("sales_growth"),

                metrics.get("inventory_change"),

                metrics.get("average_selling_price"),

                decision.get("score"),

                decision.get("decision"),

            ),

        )

        self.connection.commit()

    # =====================================================
    # LOAD
    # =====================================================

    def load_reports(self, symbol):

        self.cursor.execute(

            """
            SELECT
                period,
                revenue_growth,
                production_growth,
                sales_growth,
                inventory_change,
                average_price,
                score,
                decision

            FROM monthly_reports

            WHERE symbol=?

            ORDER BY period
            """,

            (symbol,),

        )

        return self.cursor.fetchall()

    # =====================================================
    # CLOSE
    # =====================================================

    def close(self):

        self.connection.close()