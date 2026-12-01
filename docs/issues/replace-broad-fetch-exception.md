# Replace the broad fetch exception with targeted error handling

## Context

`collect()` in `backend/main.py` catches `Exception` around Sleeper trend fetches and continues polling. The catch also obscures unexpected programming errors and makes failures harder to diagnose.

## Requested change

Handle expected request failures explicitly, including HTTP and timeout failures, and allow unexpected exceptions to surface or be reported through a structured error path.

## Affected code

- `backend/main.py`: `collect()` fetch loop
- `backend/sleeper.py`: HTTP request wrapper

## Acceptance criteria

- Network and HTTP failures are handled separately from application defects.
- Poll-loop continuation behavior is explicit and test-covered.
- Unexpected exceptions are not silently swallowed.
