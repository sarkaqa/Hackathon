from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Union
from service.insight_sentence_service import InsightSentenceService

app = FastAPI()
service = InsightSentenceService()

class RedCardInput(BaseModel):
    teamName: str
    dismissedPlayerName: Union[str, List[str]]
    teamRedCards: int
    opponentTeamName: str
    style: str = "short"  # Optional, defaults to dramatic

class InsightResponse(BaseModel):
    sentence: str

@app.post("/generate", response_model=InsightResponse)
def generate_insight(request: RedCardInput):
    sentence = service.generate_sentence(request.dict())
    return InsightResponse(sentence=sentence)
