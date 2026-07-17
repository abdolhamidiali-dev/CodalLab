from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class Report:
    """
    Base Codal report entity.
    """

    symbol: str

    title: str

    report_code: str

    letter_code: str

    publish_date: str

    period: str

    excel_url: str

    excel_file: Path

    report_type: Optional[str] = None

    company_name: Optional[str] = None

    tracking_no: Optional[str] = None

    archived: bool = False