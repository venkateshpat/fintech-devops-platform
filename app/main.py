from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CreditRequest(BaseModel):
    name: str
    income: int
    business_type: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/credit-score")
def credit_score(data: CreditRequest):
    score = 650 if data.income > 300000 else 550
    return {
        "name": data.name,
        "credit_score": score
    }

