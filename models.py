from pydantic import BaseModel, Field
import os
from pymongo import MongoClient

class top_5(BaseModel):
    name: str
    location: str
    danger_rate: int = Field(..., ge=1, le=10)


