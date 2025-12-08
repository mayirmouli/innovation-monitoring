from pydantic import BaseModel
from typing import Optional
from datetime import datetime

#For now, we're focusing on the titles on the articles
class Article(BaseModel):
    id: str
    source: str
    title: str
    url: str
    published: Optional[datetime] = None
