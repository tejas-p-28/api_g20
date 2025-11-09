# src/preprocessing/schema_validator.py

from pydantic import BaseModel, Field
from typing import Optional
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # adds /src to path



class InterestRateSchema(BaseModel):
    country: str = Field(..., description="Country name")
    central_bank_short_form: str = Field(..., description="Central bank short form")
    central_bank: str = Field(..., description="Full name of the central bank")
    current_rate: Optional[float]
    previous_rate: Optional[float]
    change: Optional[float]
    last_updated: Optional[str]
    next_meeting: Optional[str]
