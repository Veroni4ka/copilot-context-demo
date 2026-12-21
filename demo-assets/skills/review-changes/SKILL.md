---
name: review-changes
description: Review the current changes against this project's conventions. Use when asked to review a diff or pull request.
disable-model-invocation: true
---
# Review changes

Review the changes I have selected, or the current diff.

Check against [the repository instructions](../../copilot-instructions.md):
1. Layer boundaries respected (routers -> services -> repositories)
2. Errors use `AppError` subclasses
3. Money handled as integer cents
4. Tests added or updated

Report findings as a list ordered by severity. Do not rewrite code unless asked.
