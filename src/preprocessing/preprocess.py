import re

def percent_to_float(value: str):
    """
    Converts '4.75%' -> 4.75
    Converts '3.0%'  -> 3.0
    Returns None if invalid.
    """
    if not value:
        return None
    
    if value.endswith("%"):
        try:
            return float(value.replace("%", "").strip())
        except:
            return None
    return None


def bp_to_float(value: str):
    """
    Converts '0bp' -> 0.0
    Converts '-25bp' -> -0.25
    1 bp = 0.01%
    """
    try:
        if value.endswith("bp"):
            num = float(value.replace("bp", "").strip())
            return num * 0.01
    except:
        return None
    return None


def parse_rate(value: str):
    """
    Automatically detects % or bp and converts accordingly.
    """
    if not value:
        return None

    value = value.strip()

    if value.endswith("%"):
        return percent_to_float(value)

    if value.endswith("bp"):
        return bp_to_float(value)

    # fallback if number is plain float-like string
    try:
        return float(value)
    except:
        return None
