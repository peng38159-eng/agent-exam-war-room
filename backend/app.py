"""Minimal FastAPI entry point for Agent Exam War Room."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from backend.agents.roles import AGENT_ROLES
from backend.services.workflow import build_daily_plan, generate_practice, review_answer

VERSION = "0.5.25"

app = FastAPI(
    title="Agent Exam War Room",
    version=VERSION,
    description="Multi-agent exam learning workflow prototype.",
)


class PlanRequest(BaseModel):
    hours: float = Field(default=4.0, ge=0.5, le=12.0)


class ReviewRequest(BaseModel):
    point_id: str
    score: float = Field(ge=0.0, le=1.0)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "name": "Agent Exam War Room",
        "version": VERSION,
        "status": "prototype",
        "description": "Multi-agent exam learning workflow prototype.",
    }


@app.get("/version")
def version() -> dict[str, str]:
    return {"version": VERSION}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": VERSION}


@app.get("/agents")
def agents() -> list[dict[str, str]]:
    return [role.__dict__ for role in AGENT_ROLES]


@app.post("/plan")
def plan(request: PlanRequest) -> dict[str, object]:
    return build_daily_plan(hours=request.hours)


@app.get("/practice")
def practice(limit: int = 3) -> list[dict[str, str]]:
    return [item.__dict__ for item in generate_practice(limit=limit)]


@app.post("/review")
def review(request: ReviewRequest) -> dict[str, object]:
    return review_answer(point_id=request.point_id, score=request.score)
