# Santa's Workshop Orders API

Use this file instead of `.github/copilot-instructions.md`, not in addition to it. Two copies of the same rules can drift apart.

## Architecture
- Layers: `app/routers` -> `app/services` -> `app/repositories`. Routers never touch repositories directly.
- Business rules live in services. Routers only translate HTTP to service calls.

## Errors
- Raise a subclass of `AppError` from `app/errors.py`. Never raise `HTTPException`.
- Error responses use `{"error": {"code": "...", "message": "..."}}`.

## Style
- Python 3.11, type hints required, snake_case.
- Money is stored as integer cents (`*_cents`). Never use floats.
- Error messages may use light holiday wording, but codes stay snake_case.

## Build and test
- Run tests: `pytest`
- Run locally: `uvicorn app.main:app --reload`
- Tests use plain pytest functions named `test_<unit>_<behavior>_<expected>` and the fixtures in `tests/conftest.py`.

## Out of scope
- Do not add new dependencies without asking.
