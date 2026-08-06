from datetime import datetime

from database.database import Database


class AnalysisResultRepository:
    """
    Stores and retrieves company analysis results.
    """

    def __init__(self):

        self.db = Database()

        self.create_table()

    # =====================================================

    def create_table(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS analysis_results (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                symbol TEXT NOT NULL,

                total_score REAL,

                grade TEXT,

                decision TEXT,

                risk_score REAL,

                trend_score REAL,

                operational_score REAL,

                financial_score REAL,

                created_at TEXT
            )
            """
        )

        self.db.commit()

    # =====================================================

    def save(self, result):

        cursor = self.db.cursor()

        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute(
            """
            SELECT id
            FROM analysis_results
            WHERE symbol = ?
            AND DATE(created_at) = ?
            """,
            (
                result["symbol"],
                today,
            ),
        )

        existing = cursor.fetchone()

        if existing:

            cursor.execute(
                """
                UPDATE analysis_results

                SET

                    total_score = ?,
                    grade = ?,
                    decision = ?,
                    risk_score = ?,
                    trend_score = ?,
                    operational_score = ?,
                    financial_score = ?,
                    created_at = ?

                WHERE id = ?
                """,
                (
                    result["total_score"],
                    result["grade"],
                    result["decision"],
                    result["risk_score"],
                    result["trend_score"],
                    result["operational_score"],
                    result["financial_score"],
                    datetime.now(),
                    existing["id"],
                ),
            )

        else:

            cursor.execute(
                """
                INSERT INTO analysis_results (

                    symbol,
                    total_score,
                    grade,
                    decision,
                    risk_score,
                    trend_score,
                    operational_score,
                    financial_score,
                    created_at

                )

                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    result["symbol"],
                    result["total_score"],
                    result["grade"],
                    result["decision"],
                    result["risk_score"],
                    result["trend_score"],
                    result["operational_score"],
                    result["financial_score"],
                    datetime.now(),
                ),
            )

        self.db.commit()

    # =====================================================

    def get_all(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT ar.*

            FROM analysis_results ar

            INNER JOIN (

                SELECT
                    symbol,
                    MAX(created_at) AS latest_created_at

                FROM analysis_results

                GROUP BY symbol

            ) latest

            ON ar.symbol = latest.symbol

            AND ar.created_at = latest.latest_created_at

            ORDER BY ar.total_score DESC
            """
        )

        rows = cursor.fetchall()

        return [
            dict(row)
            for row in rows
        ]

    # =====================================================

    def delete_all(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            DELETE FROM analysis_results
            """
        )

        self.db.commit()