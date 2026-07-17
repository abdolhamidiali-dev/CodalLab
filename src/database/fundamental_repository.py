import sqlite3


class FundamentalRepository:
    """
    Repository Layer

    All database access for fundamental analysis
    must go through this class.
    """

    def __init__(self, database):

        self.database = database
        self.connection = database.connection

    # =====================================================
    # INSERT
    # =====================================================

    def insert_company(self, symbol, name=None):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            INSERT OR IGNORE INTO companies
            (
                symbol,
                name
            )
            VALUES
            (?, ?)
            """,
            (
                symbol,
                name,
            ),
        )

        self.connection.commit()

    # =====================================================
    # GET COMPANY
    # =====================================================

    def company(self, symbol):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM companies
            WHERE symbol = ?
            """,
            (symbol,),
        )

        return cursor.fetchone()

    # =====================================================
    # GET ALL
    # =====================================================

    def companies(self):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM companies
            ORDER BY symbol
            """
        )

        return cursor.fetchall()

    # =====================================================
    # EXISTS
    # =====================================================

    def exists(self, symbol):

        return self.company(symbol) is not None

    # =====================================================
    # DELETE
    # =====================================================

    def delete_company(self, symbol):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            DELETE
            FROM companies
            WHERE symbol = ?
            """,
            (symbol,),
        )

        self.connection.commit()