---
name: delete-comment
description: 'Audit code comments and docstrings; delete tautology, stale, and excuse comments, move decision records to ADRs, and enforce a ratcheting comment budget.'
argument-hint: '[optional path or scope]'
user-invocable: true
disable-model-invocation: false
---

# Delete Comment

## When to Use

Use this skill to reduce comment debt in a repository or a scoped source directory.

## Procedure

1. Inventory comment tokens and docstrings in the requested scope.
2. Classify each comment:
   - `Tautology`: repeats visible code; delete it.
   - `Excuse`: justifies a workaround or hack; delete it and identify the implementation issue to fix.
   - `Stale`: describes code or behavior that no longer exists; delete it.
   - `Decision Record`: captures a non-obvious product or engineering decision; move it to `docs/adr/`.
3. Delete tautology, stale, and excuse comments.
4. For excuse comments, leave a concise issue description with the affected file and the concrete hack that must be corrected.
5. Move decision context into a dated ADR using the repository's existing ADR format, or create `docs/adr/` when none exists.
6. Preserve existing user changes and do not rewrite unrelated documentation.
7. Run the narrow test suite for touched code.
8. Run `python3 scripts/comment_budget.py`.
9. Report deleted comment lines and whether the implementation changed.

## Ratchet Rule

The repository baseline is the maximum allowed source comment count. New comments must come with removal of at least as many existing comments. A PR may reduce the budget but must not increase it.

## ADR Format

```markdown
# N. Title

- Status: Proposed | Accepted | Superseded
- Date: YYYY-MM-DD

## Context

## Decision

## Consequences
```
