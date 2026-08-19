<!--
Sync Impact Report
Version change: template -> 1.0.0
Modified principles: placeholder principles replaced with project-specific principles
Added sections: Educational Project Constraints; Specification-Driven Workflow
Removed sections: none
Templates requiring updates:
- updated: .specify/templates/plan-template.md
- updated: .specify/templates/tasks-template.md
- reviewed: .specify/templates/spec-template.md
- not present: .specify/templates/commands/*.md
Runtime guidance reviewed:
- reviewed: README.md
- updated: DEVELOPMENT_LOG.md
Follow-up TODOs: none
-->

# spec-driven-python-api Constitution

## Core Principles

### I. Educational Clarity

Code, specifications, plans, and tasks MUST prioritize readability and learning.
Implementations MUST use direct, understandable control flow unless a more advanced
approach is explicitly justified in the technical plan. Important decisions MUST be
explained in language a beginner can follow, including why the decision was made
and what simpler alternatives were considered.

Rationale: This project exists to teach AI-assisted Specification-Driven
Development, so the learning value of the code and documentation is part of the
product.

### II. Specification-First Development

No feature implementation MUST begin before its specification, technical plan,
and tasks have been reviewed. Requirements MUST describe what the user or system
needs and why it matters before the plan describes how the solution will be built.
Implementation details MUST NOT be hidden inside requirements when they belong in
the technical plan.

Rationale: The project demonstrates GitHub Spec Kit practices, where clear intent
and reviewed planning guide implementation.

### III. Simplicity and YAGNI

The project MUST introduce only abstractions required by the current
functionality. Repositories, domain layers, CQRS, event buses, databases, caching,
distributed architecture, or similar patterns MUST NOT be added without a
demonstrated requirement in the specification and an explicit justification in
the plan. The smallest maintainable solution MUST be preferred.

Rationale: Beginners learn faster from focused code that solves the present
problem without speculative architecture.

### IV. Testing

Application behavior MUST have automated tests. Tests MUST cover expected
behavior, invalid input, and important failure scenarios. External HTTP
integrations MUST be testable without requiring the real external service, using
test doubles, dependency injection, mocked transports, or equivalent techniques.

Rationale: Automated tests make the educational workflow repeatable and show how
specifications become verifiable behavior.

### V. External Service Reliability

Calls to external APIs MUST use explicit timeouts. Network failures and
unexpected external responses MUST be handled predictably. API errors returned by
this application MUST NOT leak internal implementation details such as stack
traces, library exceptions, private URLs, or raw provider error payloads.

Rationale: Even a small educational API should model responsible integration with
unreliable networks and third-party services.

### VI. Python Code Quality

Python code MUST use type hints where they improve clarity and maintainability.
Modules and functions MUST remain small and focused. Implementations MUST follow
idiomatic Python and FastAPI practices. Abstractions created only to imitate
patterns from other languages MUST NOT be introduced.

Rationale: The project teaches Python and FastAPI, so code quality is measured by
clear Python design rather than pattern-heavy architecture.

### VII. Documentation and Git Traceability

DEVELOPMENT_LOG.md MUST be updated whenever a significant development step is
completed. Documentation MUST remain consistent with the current implementation.
Significant steps SHOULD correspond to clear, focused Git commits that make the
project history useful for study.

Rationale: The repository is intended to be read as a step-by-step learning
artifact through source code, documentation, and Git history.

### VIII. AI-Assisted Development

AI-generated specifications, plans, tasks, and code MUST be reviewed before
acceptance. Generated complexity MUST have a clear justification in the relevant
artifact. AI suggestions are proposals and MUST NOT be treated as architectural
authority without human review.

Rationale: The project teaches responsible use of AI as an assistant in software
development, not as an unchecked decision maker.

## Educational Project Constraints

The project is a small educational FastAPI application for demonstrating
AI-assisted Specification-Driven Development with GitHub Spec Kit, Python,
FastAPI, and Git.

The implementation MUST remain scoped to the feature currently specified and
planned. New dependencies, infrastructure, persistence, background processing,
or deployment mechanisms MUST be added only when the current specification
requires them and the plan explains the tradeoff in beginner-friendly terms.

The API surface MUST keep errors predictable and documented. External HTTP
behavior MUST be isolated enough that tests can exercise success, invalid input,
network failure, timeout, and unexpected provider response scenarios without
calling the real external provider.

## Specification-Driven Workflow

Each feature MUST progress through reviewed specification, plan, tasks,
implementation, tests, documentation update, and Git traceability. The
Constitution Check in each plan MUST explicitly evaluate educational clarity,
specification readiness, simplicity, testing, external service reliability,
Python code quality, documentation impact, and AI-generated complexity.

Tasks MUST include automated testing work for application behavior and MUST keep
user stories independently testable. When a task introduces complexity that would
normally be avoided by this constitution, the plan MUST document the violation,
why it is necessary now, and what simpler alternative was rejected.

## Governance

This constitution governs specifications, plans, tasks, implementation,
documentation, and review practices for this project. Any violation MUST be
explicitly justified in the relevant plan or task artifact before implementation
continues.

Changes to these principles MUST be documented in DEVELOPMENT_LOG.md. Each
amendment MUST include the reason for the change, the affected principles or
sections, and any required updates to Spec Kit templates or runtime guidance.

Versioning follows semantic versioning:

- MAJOR: removes or redefines existing principles in a backward-incompatible way.
- MINOR: adds a new principle or materially expands governance requirements.
- PATCH: clarifies wording, fixes typos, or makes non-semantic refinements.

Compliance MUST be reviewed when creating or updating a feature plan and again
before implementation tasks are accepted as complete.

**Version**: 1.0.0 | **Ratified**: 2026-08-19 | **Last Amended**: 2026-08-19
