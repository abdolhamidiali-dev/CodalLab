import sqlite3
from pathlib import Path


class Database:
    """
    Main SQLite database connection.
    """

    def __init__(self):

        # ---------------------------------------------
        # Project Root
        # ---------------------------------------------

        project_root = Path(__file__).resolve().parents[2]

        db_folder = project_root / "database"

        db_folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        db_path = db_folder / "codallab.db"

        print(f"Database Path : {db_path}")

        self.connection = sqlite3.connect(db_path)

        self.connection.row_factory = sqlite3.Row

    # =====================================================

    def cursor(self):

        return self.connection.cursor()

    # =====================================================

    def commit(self):

        self.connection.commit()

    # =====================================================

    def close(self):

        self.connection.close()