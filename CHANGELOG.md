# Changelog

## v0.5.25

This release turns the repository from a static proposal into a small runnable prototype.

### Added

- `VERSION` file with project version `0.5.25`.
- FastAPI endpoints for version, health, agent role listing, daily planning, practice generation and review feedback.
- Deterministic workflow service that simulates the full Agent loop before external LLM/vector integrations are connected.
- Release note describing the v0.5.25 application scope.

### Changed

- Backend app metadata now reports version `0.5.25`.
- README now presents the repository as the v0.5.25 prototype rather than only a planning document.

### Next

- Replace deterministic sample data with ChromaDB retrieval.
- Add LangGraph orchestration for the six Agent roles.
- Add a lightweight web demo page and screenshots.
