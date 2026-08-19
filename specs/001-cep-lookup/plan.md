# Implementation Plan: CEP Lookup

**Branch**: `master` | **Date**: 2026-08-19 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-cep-lookup/spec.md`

**Note**: This template is filled in by the `/speckit-plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

Implement the single `GET /ceps/{cep}` endpoint for Brazilian CEP lookup. The
application will validate the CEP locally, call BrasilAPI CEP v1 only for
correctly formatted CEPs, normalize the public response to five address fields,
and map validation, not-found, provider failure, provider timeout, and unexpected
provider response outcomes to stable HTTP responses.

The implementation will remain intentionally small and educational: one FastAPI
application module, one public response model module, one BrasilAPI integration
module, and one focused test file.

## Technical Context

**Language/Version**: Python 3.12 or higher

**Primary Dependencies**: FastAPI, HTTPX, pytest, uv

**Storage**: N/A - no database, cache, files, or persistence

**Testing**: pytest; tests must exercise the public API without live BrasilAPI calls

**Target Platform**: Local Python web service for educational development

**Project Type**: Single small REST API service

**Performance Goals**: Local validation must reject invalid CEPs before any
external request; outbound BrasilAPI requests must use a 5 second timeout.

**Constraints**: No retries, database, cache, authentication, Docker,
background jobs, repository pattern, CQRS, DDD layers, service layer unless
strictly required, generic interfaces, factories, or additional endpoints.

**Scale/Scope**: One endpoint, one external provider endpoint, one public
response shape, one test module.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Educational clarity**: PASS. The plan uses beginner-readable modules with
  direct responsibilities and avoids hidden framework complexity.
- **Specification-first readiness**: PASS. The current specification and
  clarifications define the endpoint, response fields, local validation,
  provider failure behavior, and scope exclusions. The planning input refines
  external/provider failure to HTTP `502`; the spec is aligned in this planning
  pass before contracts are generated.
- **Simplicity and YAGNI**: PASS. No persistence, cache, repository pattern,
  domain layer, CQRS, event bus, service layer, factories, or additional
  endpoints are introduced.
- **Testing**: PASS. The test plan covers successful lookup, incomplete address,
  invalid CEP, nonexistent CEP, provider/network failure, timeout, unexpected
  provider response, and local validation without live provider calls.
- **External service reliability**: PASS. HTTPX async calls use an explicit 5
  second timeout, provider/network failures are translated to predictable API
  responses, and tests replace the provider dependency.
- **Python code quality**: PASS. Modules are small and focused, use type hints
  where helpful, and follow idiomatic Python/FastAPI practices.
- **Documentation and Git traceability**: PASS. Planning artifacts are generated
  under `specs/001-cep-lookup/`, and DEVELOPMENT_LOG.md records the planning
  milestone.
- **AI-assisted development**: PASS. Generated complexity is reviewed against
  the constitution; no speculative architecture is accepted.

## Project Structure

### Documentation (this feature)

```text
specs/001-cep-lookup/
|-- plan.md
|-- research.md
|-- data-model.md
|-- quickstart.md
|-- contracts/
|   `-- openapi.yaml
|-- checklists/
|   `-- requirements.md
`-- spec.md
```

### Source Code (repository root)

```text
app/
|-- __init__.py
|-- main.py
|-- models.py
`-- brasil_api.py

tests/
`-- test_ceps.py
```

**Structure Decision**: Use the smallest explicit structure that separates the
public API, public response model, external provider communication, and tests.
No service layer is planned because the endpoint has one use case and the
integration module is already a clear boundary.

## Complexity Tracking

No constitution violations. No extra complexity is introduced.

## Phase 0: Research

Research completed in [research.md](./research.md). All technical choices are
resolved and no `NEEDS CLARIFICATION` items remain.

## Phase 1: Design & Contracts

Design artifacts generated:

- [data-model.md](./data-model.md)
- [contracts/openapi.yaml](./contracts/openapi.yaml)
- [quickstart.md](./quickstart.md)

## Post-Design Constitution Check

- **Educational clarity**: PASS. Design artifacts document direct module
  responsibilities and concrete response mappings.
- **Specification-first readiness**: PASS. Plan and contracts are aligned with
  the clarified behavior and current planning input.
- **Simplicity and YAGNI**: PASS. The selected structure remains within the
  requested four application files and one test file.
- **Testing**: PASS. Quickstart and contracts define verifiable behavior without
  live BrasilAPI calls for automated tests.
- **External service reliability**: PASS. Timeout, network failure, unexpected
  provider response, and provider not-found cases are explicitly planned.
- **Python code quality**: PASS. Type hints and focused modules are planned
  without generic interfaces or framework-heavy abstractions.
- **Documentation and Git traceability**: PASS. DEVELOPMENT_LOG.md is updated.
- **AI-assisted development**: PASS. The generated plan rejects unnecessary
  architecture and documents the required tradeoffs.
