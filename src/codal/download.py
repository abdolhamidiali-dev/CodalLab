import time
from pathlib import Path

import requests

from config.settings import HEADERS


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DOWNLOAD_FOLDER = PROJECT_ROOT / "downloads"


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
                stream=True,
            )

            response.raise_for_status()

            with filepath.open("wb") as file:

                for chunk in response.iter_content(8192):

                    if chunk:
                        file.write(chunk)

            print("فایل ذخیره شد:")
            print(filepath)

            return filepath

        except requests.exceptions.RequestException as error:

            print(f"Attempt {attempt} failed.")
            print(error)

            last_error = error

            if attempt < 3:
                time.sleep(2)

    raise last_error
