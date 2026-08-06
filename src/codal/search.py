from pathlib import Path
import time

import requests

from analyzer.report_classifier import ReportClassifier
from codal.download import download_excel

from config.settings import BASE_URL
from config.settings import HEADERS
from config.settings import TIMEOUT

from models.report import Report


classifier = ReportClassifier()


def _build_report(item: dict, symbol: str) -> Report:

    excel_file = download_excel(
        item["ExcelUrl"],
        f"{symbol}_{item.get('TracingNo') or 'unknown'}.xlsx",
    )

    publish_date = item["PublishDateTime"]

    period = publish_date[:7].replace("/", "-")

    report_type = classifier.classify(
        item.get("LetterCode", ""),
        item.get("Title", ""),
    )

    return Report(
        symbol=symbol,
        title=item["Title"],
        report_code=item["LetterCode"],
        letter_code=item["LetterCode"],
        publish_date=publish_date,
        period=period,
        excel_url=item["ExcelUrl"],
        excel_file=Path(excel_file),
        report_type=report_type,
        company_name=item.get("CompanyName"),
        tracking_no=str(item.get("TracingNo", "")),
        archived=False,
    )


def search_symbol(symbol):

    return search_symbol_page(symbol, page=1)


def search_symbol_page(
    symbol: str,
    page: int = 1,
    required_report_type: str = None,
):

    params = {
        "Symbol": symbol,
        "PageNumber": page,
        "search": "true",
    }

    response = None

    for attempt in range(1, 4):

        try:

            response = requests.get(
                BASE_URL,
                params=params,
                headers=HEADERS,
                timeout=TIMEOUT,
            )

            print("=" * 50)
            print(f"Page: {page}  Status: {response.status_code}")
            print("=" * 50)

            if response.status_code == 429:

                if attempt < 3:

                    wait = 2 ** attempt

                    print(
                        f"Rate limit reached. Retry after {wait} seconds..."
                    )

                    time.sleep(wait)

                    continue

                print("خطا در دریافت اطلاعات")

                return None

            response.raise_for_status()

            break

        except requests.exceptions.RequestException as error:

            if attempt == 3:

                print(error)

                return None

            wait = 2 ** attempt

            print(
                f"Request failed. Retry after {wait} seconds..."
            )

            time.sleep(wait)

    data = response.json()

    letters = data.get("Letters", [])

    if not letters:

        print("گزارشی پیدا نشد.")

        return None

    item = None

    for letter in letters:

        excel_url = (letter.get("ExcelUrl") or "").strip()

        if not excel_url:
            continue

        report_type = classifier.classify(
            letter.get("LetterCode", ""),
            letter.get("Title", ""),
        )

        if required_report_type and report_type != required_report_type:
            continue

        item = letter

        break

    if item is None:

        print("هیچ گزارش قابل دانلودی پیدا نشد.")

        return None

    print("عنوان:")
    print(item["Title"])
    print()

    print("نوع گزارش:")
    print(
        classifier.classify(
            item.get("LetterCode", ""),
            item.get("Title", ""),
        )
    )
    print()

    print("کد گزارش:")
    print(item["LetterCode"])
    print()

    print("تاریخ:")
    print(item["PublishDateTime"])
    print()

    print("آدرس اکسل:")
    print(item["ExcelUrl"])
    print()

    return _build_report(
        item,
        symbol,
    )