from datetime import datetime, timezone
import time


def utc_now():
    """Return current UTC timestamp as ISO string."""
    return datetime.now(timezone.utc).isoformat()


def retry(func, retries=3, delay=1, backoff=2):
    """
    Retry wrapper for unstable operations (e.g., HTTP requests).
    backoff=2 → delay increases [1s, 2s, 4s].
    """
    for attempt in range(1, retries + 1):
        try:
            return func()
        except Exception as e:
            if attempt == retries:
                raise e
            time.sleep(delay)
            delay *= backoff


def safe_get(data: dict, key: str, default=None):
    """Safely fetch a key from dictionary."""
    if not isinstance(data, dict):
        return default
    return data.get(key, default)
