from database.history_database import HistoryDatabase
from models.report import Report


class HistoryRepository:
    """
    Repository for monthly historical reports.
    """

    def __init__(self):

        self.database = HistoryDatabase()

    # =====================================================
    # INSERT
    # =====================================================

    def insert(self, report: Report):

        if report.report_type != "monthly":
            return False

        cursor = self.database.cursor()

        cursor.execute(
            """
            INSERT OR REPLACE INTO report_history
            (
                symbol,
                period,
                report_type,
                publish_date,
                excel_file,
                excel_url,
                archived
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                report.symbol,
                report.period,
                report.report_type,
                report.publish_date,
                str(report.excel_file),
                report.excel_url,
                int(report.archived),
            ),
        )

        self.database.commit()

        return True

    # =====================================================
    # LOAD COMPANY
    # =====================================================

    def load_company(self, symbol: str):

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT *
            FROM report_history
            WHERE symbol = ?
              AND report_type = 'monthly'
            ORDER BY period ASC
            """,
            (symbol,),
        )

        return cursor.fetchall()

    # =====================================================
    # DELETE NON-MONTHLY REPORTS
    # =====================================================

    def delete_non_monthly(self):

        cursor = self.database.cursor()

        cursor.execute(
            """
            DELETE FROM report_history
            WHERE report_type IS NULL
               OR report_type != 'monthly'
            """
        )

        deleted = cursor.rowcount

        self.database.commit()

        return deleted

    # =====================================================
    # ALL
    # =====================================================

    def all(self):

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT *
            FROM report_history
            WHERE report_type = 'monthly'
            ORDER BY symbol, period
            """
        )

        return cursor.fetchall()
