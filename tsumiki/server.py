from fastapi import FastAPI
from pydantic import BaseModel

from .models import StackProfile
from .engine import StackEngine

app = FastAPI(title="TsumikiLLM API", version="1.0.0")
_engine = StackEngine()


class ProfileRequest(BaseModel):
    token_address: str
    momentum_1h: float
    momentum_4h: float
    momentum_24h: float
    volume_growth_ratio: float
    holder_stack_rate: float
    wallet_concentration: float
    buy_pressure_index: float
    liquidity_depth_score: float
    social_stack_score: float
    dev_commitment_score: float
    chain_age_days: int
    stack_consistency: float


class BatchRequest(BaseModel):
    profiles: list[ProfileRequest]


def _to_model(r: ProfileRequest) -> StackProfile:
    return StackProfile(**r.model_dump())


@app.post("/build")
def build(req: ProfileRequest):
    return _engine.build(_to_model(req))


@app.post("/build/batch")
def build_batch(req: BatchRequest):
    return _engine.build_batch([_to_model(p) for p in req.profiles])


@app.get("/health")
def health():
    return {"status": "ok", "service": "tsumiki"}
