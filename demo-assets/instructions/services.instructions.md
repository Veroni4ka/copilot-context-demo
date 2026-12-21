---
description: Service layer rules
applyTo: "app/services/**/*.py"
---
- Services receive their repository through the constructor.
- Validate business rules here and raise `AppError` subclasses.
- Do not import from `app/routers`.
