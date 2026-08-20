# Quickstart: CEP Lookup

This guide validates the planned CEP lookup feature after implementation. It is
not an implementation guide.

## Prerequisites

- Python 3.12 or higher
- uv
- Project dependencies synchronized with uv

## Setup

```powershell
uv sync
```

HTTPX and pytest are declared as project dependencies.

## Run Automated Tests

```powershell
uv run pytest
```

If `uv` is not available on PATH in the current shell but the local environment
already exists, run:

```powershell
.venv\Scripts\python.exe -m pytest
```

Expected result:

- Tests pass without calling the live BrasilAPI service.
- Tests replace the BrasilAPI dependency with controlled responses and failures.

## Run the API Locally

```powershell
uv run fastapi dev app/main.py
```

## Manual Validation Scenarios

### Successful CEP

```powershell
Invoke-RestMethod http://127.0.0.1:8000/ceps/01001000
```

Expected outcome:

- HTTP `200`
- Response contains only `cep`, `state`, `city`, `neighborhood`, and `street`.
- No provider-specific fields such as `service` are returned.

### Existing CEP With Incomplete Address

Use a test double in automated tests to simulate an existing CEP where
`neighborhood` and `street` are unavailable.

Expected outcome:

- HTTP `200`
- `neighborhood` and `street` are empty strings.
- The CEP is not treated as nonexistent.

### Invalid CEP

```powershell
Invoke-RestMethod http://127.0.0.1:8000/ceps/01001-000
```

Expected outcome:

- HTTP `400`
- Response contains `error` and `message`.
- No BrasilAPI request is attempted.

### Nonexistent CEP

Use a test double in automated tests to simulate a valid 8-digit CEP that the
provider reports as nonexistent.

Expected outcome:

- HTTP `404`
- Response contains `error` and `message`.

### Provider or Network Failure

Use a test double in automated tests to simulate provider communication failure.

Expected outcome:

- HTTP `502`
- Response contains `error` and `message`.
- Response does not expose exception names, stack traces, raw provider payloads,
  or internal URLs.

### Provider Timeout

Use a test double in automated tests to simulate a provider timeout.

Expected outcome:

- HTTP `504`
- Response contains `error` and `message`.
- Response does not expose internal implementation details.

## References

- Public API contract: [contracts/openapi.yaml](./contracts/openapi.yaml)
- Data model: [data-model.md](./data-model.md)
- Feature specification: [spec.md](./spec.md)
