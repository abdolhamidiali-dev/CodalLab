from database.database import Database
from models.report import Report
from pathlib import Path


class ReportRepository:
    """
    Repository for Report entity.
    """

    def __init__(self):

        self.database = Database()

        self._create_table()

    # =====================================================
    # TABLE
    # =====================================================

    def _create_table(self):

        cursor = self.database.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS reports
            (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                symbol TEXT,

                title TEXT,

                report_code TEXT,

                letter_code TEXT,

                publish_date TEXT,

                period TEXT,

                excel_url TEXT,

                excel_file TEXT,

                report_type TEXT,

                company_name TEXT,

                tracking_no TEXT,

                archived INTEGER
            )
            """
        )

        self.database.commit()

    # =====================================================
    # INSERT
    # =====================================================

    def insert(self, report: Report):

        cursor = self.database.cursor()

        cursor.execute(
            """
            INSERT INTO reports
            (
                symbol,
                title,
                report_code,
                letter_code,
                publish_date,
                period,
                excel_url,
                excel_file,
                report_type,
                company_name,
                tracking_no,
                archived
            )
            VALUES
            (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            (
                report.symbol,
                report.title,
                report.report_code,
                report.letter_code,
                report.publish_date,
                report.period,
                report.excel_url,
                str(report.excel_file),
                report.report_type,
                report.company_name,
                report.tracking_no,
                int(report.archived),
            ),
        )

        self.database.commit()

    # =====================================================
    # GET
    # =====================================================

    def get(self, symbol: str):

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT *
            FROM reports
            WHERE symbol = ?
            ORDER BY id DESC
            LIMIT 1
            """,
            (symbol,),
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return Report(
            symbol=row["symbol"],
            title=row["title"],
            report_code=row["report_code"],
            letter_code=row["letter_code"],
            publish_date=row["publish_date"],
            period=row["period"],
            excel_url=row["excel_url"],
            excel_file=Path(row["excel_file"]),
            report_type=row["report_type"],
            company_name=row["company_name"],
            tracking_no=row["tracking_no"],
            archived=bool(row["archived"]),
        )

    # =====================================================
    # ALL
    # =====================================================

    def all(self):

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT *
            FROM reports
            ORDER BY id DESC
            """
        )

        rows = cursor.fetchall()

        return [
            Report(
                symbol=row["symbol"],
                title=row["title"],
                report_code=row["report_code"],
                letter_code=row["letter_code"],
                publish_date=row["publish_date"],
                period=row["period"],
                excel_url=row["excel_url"],
                excel_file=Path(row["excel_file"]),
                report_type=row["report_type"],
                company_name=row["company_name"],
                tracking_no=row["tracking_no"],
                archived=bool(row["archived"]),
            )
            for row in rows
        ]
