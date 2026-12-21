# Santa's Workshop: Copilot instructions

## Architecture
- Layers: `app/routers` -> `app/services` -> `app/repositories`. Routers never touch repositories directly.
- Business rules live in services. Routers only translate HTTP to service calls.

## Errors
- Raise a subclass of `AppError` from `app/errors.py`. Never raise `HTTPException`.
- Error responses use `{"error": {"code": "...", "message": "..."}}`, handled in `app/main.py`.

## Style
- Python 3.11, type hints required on all functions, snake_case.
- Money is stored as integer cents (`*_cents`). Never use floats.

## Build and test
- Run tests: `pytest`
- Run locally: `uvicorn app.main:app --reload`

## Out of scope
- Do not add new dependencies without asking.

## Tone
- Error messages and docstrings are friendly and may use light holiday wording, but codes stay machine-readable snake_case.
