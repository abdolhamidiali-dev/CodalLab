from dataclasses import dataclass

from models.report import Report


@dataclass
class MonthlyReport(Report):
    """
    Monthly Codal report entity.

    Extends the base Report entity and represents
    a monthly operational report.
    """

    pass