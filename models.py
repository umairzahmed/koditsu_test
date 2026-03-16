import pymongo
from beanie import Document
from pydantic import Field
from datetime import datetime
from typing import List, Optional


class Note(Document):
    title: str
    content: str
    tags: List[str] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Settings:
        name = "notes"
        indexes = [
            [("title", pymongo.TEXT), ("content", pymongo.TEXT)],
        ]
