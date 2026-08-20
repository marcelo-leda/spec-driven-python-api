# Tasks: CEP Lookup

**Input**: Design documents from `/specs/001-cep-lookup/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/openapi.yaml, quickstart.md

**Tests**: Automated tests are required by the project constitution. Test tasks
come before the implementation tasks for each user story.

**Organization**: Tasks are grouped by user story so each story remains
independently testable.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel when touching different files and not depending on incomplete tasks.
- **[Story]**: Maps the task to a user story from `spec.md`.
- Every task includes exact file paths.

## Phase 1: Setup

**Purpose**: Add only the dependencies and files required by the implementation plan.

- [X] T001 [P] Add HTTPX and pytest dependencies using `uv add` so `pyproject.toml` and `uv.lock` stay synchronized
- [X] T002 Create the planned application and test file structure in `app/__init__.py`, `app/main.py`, `app/models.py`, `app/brasil_api.py`, and `tests/test_ceps.py`

---

## Phase 2: Foundational Test Support

**Purpose**: Prepare shared test replacement for BrasilAPI before writing story tests.

- [X] T003 Prepare reusable fake BrasilAPI test doubles in `tests/test_ceps.py` to be wired to the FastAPI dependency after T007

**Checkpoint**: Test scaffolding is ready; user story tests can now be written before implementation.

---

## Phase 3: User Story 1 - Look up an existing CEP (Priority: P1) MVP

**Goal**: Return a normalized public address response for an existing CEP,
including the case where `neighborhood` or `street` is unavailable.

**Independent Test**: API tests in `tests/test_ceps.py` verify HTTP `200`,
that `GET /ceps/{cep}` works without authentication headers, exact public
response fields, no provider-specific `service` field, and empty strings for
unavailable address fields.

### Tests for User Story 1

- [X] T004 [US1] Add tests for unauthenticated complete and incomplete successful CEP responses in `tests/test_ceps.py`

### Implementation for User Story 1

- [X] T005 [US1] Implement the public CEP response model with only `cep`, `state`, `city`, `neighborhood`, and `street` in `app/models.py`
- [X] T006 [US1] Implement async BrasilAPI CEP v1 lookup, 5 second timeout, and response normalization in `app/brasil_api.py`
- [X] T007 [US1] Implement `GET /ceps/{cep}` success path and replaceable BrasilAPI dependency in `app/main.py`

**Checkpoint**: User Story 1 works independently with fake provider data and returns only the public response shape.

---

## Phase 4: User Story 2 - Reject an invalid CEP before lookup (Priority: P2)

**Goal**: Reject invalid CEP formats locally and avoid any external lookup.

**Independent Test**: API tests in `tests/test_ceps.py` verify HTTP `400`,
`error` and `message`, safe error content with no internal details, and that
the fake BrasilAPI dependency is not called.

### Tests for User Story 2

- [X] T008 [US2] Add invalid CEP tests for letters, punctuation, spaces, too few digits, too many digits, no provider call, and safe HTTP `400` error messages in `tests/test_ceps.py`

### Implementation for User Story 2

- [X] T009 [US2] Add local CEP format validation and HTTP `400` error mapping in `app/main.py`

**Checkpoint**: User Story 2 works independently and invalid CEPs never reach BrasilAPI.

---

## Phase 5: User Story 3 - Handle missing or unavailable CEP data (Priority: P3)

**Goal**: Return predictable public errors for nonexistent CEPs, provider/network
failures, provider timeouts, and unexpected provider responses.

**Independent Test**: API tests in `tests/test_ceps.py` verify HTTP `404`,
`502`, and `504` outcomes, required error body fields, and absence of internal
implementation details in every error response.

### Tests for User Story 3

- [X] T010 [US3] Add tests for nonexistent CEP HTTP `404` with `error`, `message`, and safe error content in `tests/test_ceps.py`
- [X] T011 [US3] Add tests for provider/network failure HTTP `502`, timeout HTTP `504`, unexpected provider response HTTP `502`, and safe error bodies in `tests/test_ceps.py`

### Implementation for User Story 3

- [X] T012 [US3] Translate BrasilAPI not-found, network failure, timeout, and unexpected payload outcomes in `app/brasil_api.py`
- [X] T013 [US3] Map BrasilAPI lookup outcomes to HTTP `404`, `502`, and `504` responses with `error` and `message` in `app/main.py`

**Checkpoint**: All specified success and error outcomes are covered by automated tests without live BrasilAPI calls.

---

## Phase 6: Polish & Cross-Cutting Validation

**Purpose**: Verify the feature, documentation, and educational traceability.

- [X] T014 Run the automated test suite for the feature using `tests/test_ceps.py`
- [X] T015 [P] Validate quickstart scenarios and update any stale command or expected outcome in `specs/001-cep-lookup/quickstart.md`
- [X] T016 [P] Review API contract consistency against implemented behavior in `specs/001-cep-lookup/contracts/openapi.yaml`
- [X] T017 Update the completed implementation step and verification notes in `DEVELOPMENT_LOG.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Start here.
- **Foundational Test Support (Phase 2)**: Depends on T002.
- **User Story 1 (Phase 3)**: Depends on T003.
- **User Story 2 (Phase 4)**: Depends on T003; can be implemented after US1 or alongside it once shared app structure exists.
- **User Story 3 (Phase 5)**: Depends on T003; should be integrated after the base provider lookup exists from US1.
- **Polish (Phase 6)**: Depends on all selected user stories.

### User Story Dependencies

- **US1**: MVP and base success path.
- **US2**: Independent validation behavior; depends only on app route structure.
- **US3**: Extends provider outcome handling; depends on the provider lookup boundary from US1.

### Within Each User Story

- Write tests first and verify they fail before implementing the matching behavior.
- Keep implementation changes in the planned files only.
- Do not add unplanned endpoints, persistence, cache, authentication, retries, or architectural layers.

## Parallel Opportunities

- T001 can run independently from T002.
- T015 and T016 can run in parallel after implementation because they inspect different documentation artifacts.

## Parallel Example: Polish

```text
Task: "T015 [P] Validate quickstart scenarios and update any stale command or expected outcome in `specs/001-cep-lookup/quickstart.md`"
Task: "T016 [P] Review API contract consistency against implemented behavior in `specs/001-cep-lookup/contracts/openapi.yaml`"
```

## Implementation Strategy

### MVP First

1. Complete T001-T003.
2. Complete T004-T007 for US1.
3. Run the US1 tests in `tests/test_ceps.py`.

### Incremental Delivery

1. Add US1 successful lookup.
2. Add US2 local validation.
3. Add US3 failure handling.
4. Run polish validation and update DEVELOPMENT_LOG.md.

## Notes

- Tests must not call live BrasilAPI.
- FastAPI dependency injection should be used only to replace the BrasilAPI lookup dependency in tests.
- Keep code beginner-readable and avoid generic interfaces, factories, service layers, repository patterns, or DDD/CQRS structures.
