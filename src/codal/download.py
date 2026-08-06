import time
from pathlib import Path

import requests

from config.settings import HEADERS


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DOWNLOAD_FOLDER = PROJECT_ROOT / "downloads"


# =====================================================
# VALIDATION
# =====================================================

def _is_html(content: bytes) -> bool:

    header = content[:512].lower()

    return (
        b"<html" in header
        or b"<!doctype html" in header
    )


def _is_xlsx(content: bytes) -> bool:
    """
    XLSX files are ZIP archives.
    ZIP signature = PK
    """

    return content.startswith(b"PK")


# =====================================================
# DOWNLOAD
# =====================================================

def download_excel(url, filename):

    DOWNLOAD_FOLDER.mkdir(
        parents=True,
        exist_ok=True,
    )

    filepath = DOWNLOAD_FOLDER / filename

    session = requests.Session()
    session.headers.update(HEADERS)

    last_error = None

    for attempt in range(1, 4):

        try:

            print(f"Downloading... Attempt {attempt}")

            response = session.get(
                url,
                timeout=(10, 60),
                allow_redirects=True,
            )

            response.raise_for_status()

            content = response.content

            # ---------------------------------
            # HTML instead of Excel
            # ---------------------------------

            if _is_html(content):

                raise ValueError(
                    "Server returned HTML instead of Excel."
                )

            # ---------------------------------
            # Invalid XLSX
            # ---------------------------------

            if not _is_xlsx(content):

                raise ValueError(
                    "Downloaded file is not a valid XLSX."
                )

            with filepath.open("wb") as file:

                file.write(content)

            print("فایل ذخیره شد:")
            print(filepath)

            return filepath

        except Exception as error:

            print(f"Attempt {attempt} failed.")
            print(error)

            last_error = error

            if attempt < 3:

                time.sleep(
                    2 ** attempt
                )

    raise last_error