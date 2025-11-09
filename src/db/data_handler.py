from src.db.mongo_client import raw_collection, clean_collection

def save_raw_data(records: list):
    raw_collection.delete_many({})
    if records:
        raw_collection.insert_many(records)
    return {"status": "ok", "saved": len(records)}

def save_clean_data(records: list):
    clean_collection.delete_many({})
    if records:
        clean_collection.insert_many(records)
    return {"status": "ok", "saved": len(records)}
