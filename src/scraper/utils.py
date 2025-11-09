import requests
from bs4 import BeautifulSoup

def fetch_html(url: str, timeout: int = 10) -> str:
    """
    Fetches HTML content from the given URL with a user-agent header.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    try:
        resp = requests.get(url, headers=headers, timeout=timeout)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch {url}: {e}")
        return ""

def parse_interest_table(html: str) -> list:
    """
    Parses MyFXBook Interest Rate table into structured data.
    """
    soup = BeautifulSoup(html, "html.parser")

    # Locate table - MyFXBook tables typically use <table class="economicCalendarTable">
    table = soup.find("table")
    if not table:
        print("[ERROR] No table found in HTML.")
        return []

    rows = table.find_all("tr")[1:]  # Skip header
    data = []

    for row in rows:
        cols = [c.get_text(strip=True) for c in row.find_all("td")]
        if not cols or len(cols) < 3:
            continue

        record = {
            "country": cols[0],
            "central_bank_short_form": cols[1],
            "central_bank": cols[2],
            "current_rate": cols[3] if len(cols) > 3 else None,
            "previous_rate": cols[4] if len(cols) > 4 else None,
            "change": cols[5] if len(cols) > 5 else None,
            "last_updated": cols[6] if len(cols) > 6 else None,
            "next_meeting": cols[-1] if len(cols) > 7 else None,
        }
        data.append(record)

    return data
