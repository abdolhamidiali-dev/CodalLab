import requests


def test_connection():
    url = "https://search.codal.ir"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=30
        )

        print("Status Code:", response.status_code)

    except Exception as e:
        print("خطا:", e)