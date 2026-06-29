from pydantic import BaseModel

class EmailAnalysis(BaseModel):
    intent: str
    urgency: str
    tone: str
    