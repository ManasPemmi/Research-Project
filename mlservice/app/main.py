from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Forecasting Service")


class ForecastRequest(BaseModel):
    utensil_id: str
    dates: List[str]


class ForecastPoint(BaseModel):
    date: str
    predicted_demand: int


@app.post("/forecast", response_model=List[ForecastPoint])
def forecast(req: ForecastRequest):
    # Stub: evenly distributed simple forecast
    n = len(req.dates)
    base = 10
    return [ForecastPoint(date=d, predicted_demand=base) for d in req.dates]

