"""Minimal FastAPI entry point for Agent Exam War Room."""

from fastapi import FastAPI

app = FastAPI(title="Agent Exam War Room", version="0.1.0")


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "name": "Agent Exam War Room",
        "status": "prototype",
        "description": "Multi-agent exam learning workflow prototype.",
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
