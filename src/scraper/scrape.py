import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # adds /src to path

import json
from datetime import datetime, timezone
from pathlib import Path
from src.scraper.utils import fetch_html, parse_interest_table
from src.preprocessing.schema_validator import InterestRateSchema
from src.preprocessing.preprocess import parse_rate
from src.db.data_handler import save_raw_data, save_clean_data

def load_sources() -> list:
    """Loads the scraping sources."""
    src_path = Path(__file__).parent / "sources.json"
    with open(src_path, "r", encoding="utf-8") as f:
        return json.load(f)

def fetch_interest_rates() -> list:
    """
    Scrapes MyFXBook G20 interest rates table and returns structured data.
    """
    sources = load_sources()
    all_data = []

    for src in sources:
        url = src["url"]
        print(f"[INFO] Fetching data from {url}")
        html = fetch_html(url)
        table_data = parse_interest_table(html)

        for entry in table_data:
            entry["source_url"] = url
            entry["scraped_at"] = datetime.now(timezone.utc).isoformat()

        all_data.extend(table_data)

    print(f"[INFO] Total records scraped: {len(all_data)}")
    return all_data

def validate_scraped_data(records):
    validated = []

    for record in records:
        try:
            record["current_rate"] = parse_rate(record.get("current_rate"))
            record["previous_rate"] = parse_rate(record.get("previous_rate"))
            record["change"] = parse_rate(record.get("change"))

            item = InterestRateSchema(**record)
            validated.append(item.model_dump()
)

        except Exception as e:
            print(f"[WARN] Skipping invalid record: {record}")
            print("Reason:", e)

    return validated


if __name__ == "__main__":
    data = fetch_interest_rates()
    validated = validate_scraped_data(data)
    for record in validated:
        print(record)
    
    save_raw_data(data)
    save_clean_data(validated)
    print('data saved')