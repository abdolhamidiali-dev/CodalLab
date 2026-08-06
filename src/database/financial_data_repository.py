import sqlite3
from pathlib import Path
import json


class FinancialDataRepository:
    """
    Repository for storing and retrieving
    normalized financial data.

    SQLite based implementation.

    Responsibility:
        - Save financial data
        - Load financial data
        - No financial calculation
    """

    def __init__(self):

        db_folder = Path("database")

        db_folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.db_path = (
            db_folder / "codallab.db"
        )

        self._create_table()

    # =====================================================
    # DATABASE
    # =====================================================

    def _connection(self):

        return sqlite3.connect(
            self.db_path
        )

    def _create_table(self):

        connection = self._connection()

        cursor = connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS financial_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT UNIQUE,
                data TEXT
            )
            """
        )

        connection.commit()

        connection.close()

    # =====================================================
    # SAVE
    # =====================================================

    def save(
        self,
        symbol: str,
        financial_data: dict,
    ):

        connection = self._connection()

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT OR REPLACE INTO financial_data
            (symbol, data)
            VALUES (?, ?)
            """,
            (
                symbol,
                json.dumps(
                    financial_data
                ),
            ),
        )

        connection.commit()

        connection.close()

        return True

    # =====================================================
    # LOAD
    # =====================================================

    def get(
        self,
        symbol: str,
    ):

        connection = self._connection()

        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT data
            FROM financial_data
            WHERE symbol = ?
            """,
            (symbol,),
        )

        row = cursor.fetchone()

        connection.close()

        if row is None:
            return None

        return json.loads(
            row[0]
        )

    # =====================================================
    # EXISTS
    # =====================================================

    def exists(
        self,
        symbol: str,
    ):

        return self.get(symbol) is not None