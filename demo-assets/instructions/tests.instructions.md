---
description: Testing conventions
applyTo: "tests/**/*.py"
---
- Use pytest with plain functions, no unittest classes.
- Name tests `test_<unit>_<behavior>_<expected>`.
- Use the `client` and `repository` fixtures from `tests/conftest.py`. Do not hit real storage.
- Cover the success path, one validation failure, and one not-found case.
- Assert on the error body shape, not just the status code.
