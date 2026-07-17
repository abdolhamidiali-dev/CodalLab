from database.database_initializer import DatabaseInitializer


class ReportStorage:
    """
    Stores Report models in the database.
    """

    def __init__(self):

        initializer = DatabaseInitializer()

        initializer.initialize()

        self.repository = initializer.report_repository

    # =====================================================

    def save(self, report):

        self.repository.insert(report)