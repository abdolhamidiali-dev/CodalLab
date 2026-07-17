import sqlite3
from pathlib import Path


class HistoryDatabase:
    """
    SQLite connection used for historical report storage.
    Uses the same database file as main Database.
    """

    def __init__(self):

        project_root = Path(__file__).resolve().parents[2]

        db_folder = project_root / "database"

        db_folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        db_path = db_folder / "codallab.db"

        self.connection = sqlite3.connect(db_path)

        self.connection.row_factory = sqlite3.Row

        print(f"History Database Path : {db_path.resolve()}")

        self._create_table()

    # =====================================================
    # TABLE
    # =====================================================

    def _create_table(self):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS report_history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                symbol TEXT NOT NULL,

                period TEXT NOT NULL,

                report_type TEXT NOT NULL,

                publish_date TEXT,

                excel_file TEXT,

                excel_url TEXT,

                archived INTEGER DEFAULT 0,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                UNIQUE(symbol, period, report_type)
            )
            """
        )

        self.connection.commit()

    # =====================================================
    # CONNECTION
    # =====================================================

    def cursor(self):
        return self.connection.cursor()

    def commit(self):
        self.connection.commit()

    def close(self):
        self.connection.close()
