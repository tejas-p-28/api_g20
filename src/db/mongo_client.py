from pymongo import MongoClient
from src.utils.config import settings

client = MongoClient(settings.MONGO_URI)
db = client["g20_interest_rates_db"]

raw_collection = db["raw_interest_rates"]
clean_collection = db["clean_interest_rates"]
