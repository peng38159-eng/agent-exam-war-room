# v0.5.25 Release Notes

v0.5.25 is the first runnable prototype release of Agent Exam War Room.

## What this version proves

The project now has a concrete backend skeleton that exposes the core learning loop through API endpoints. The implementation is intentionally deterministic so the workflow can be inspected and tested without relying on paid model calls.

## Prototype endpoints

- `GET /` project metadata
- `GET /version` current version
- `GET /health` health check
- `GET /agents` six Agent role definitions
- `POST /plan` weak-point based daily plan
- `GET /practice` targeted practice prompts
- `POST /review` simulated Review Agent feedback

## Agent loop represented

1. Ingestion Agent prepares learning material.
2. Retrieval Agent locates relevant points.
3. Reasoning Agent explains and connects concepts.
4. Practice Agent generates focused exercises.
5. Review Agent updates mastery.
6. Planning Agent creates the next study plan.

## Intended MiMo evaluation

This release is ready to use as a baseline for connecting MiMo to a multi-step Agent workflow and comparing its behavior on planning, explanation, code generation, and review feedback tasks.
