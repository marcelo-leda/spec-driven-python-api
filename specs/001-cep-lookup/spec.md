# Feature Specification: CEP Lookup

**Feature Branch**: `master`

**Created**: 2026-08-19

**Status**: Draft

**Input**: User description: "Create the functional specification for GET /ceps/{cep}, allowing a consumer to provide a Brazilian postal code and receive normalized address information from an external CEP data provider."

## Contract Summary

The feature exposes one endpoint:

```http
GET /ceps/{cep}
```

The `{cep}` path value is valid only when it contains exactly 8 characters and
all 8 characters are numeric digits from `0` to `9`. Formatted CEP values with
punctuation, spaces, letters, or any other character are invalid.

A successful response returns normalized address data with this shape:

```json
{
  "cep": "01001000",
  "state": "SP",
  "city": "São Paulo",
  "neighborhood": "Sé",
  "street": "Praça da Sé"
}
```

All successful responses MUST include the same five fields: `cep`, `state`,
`city`, `neighborhood`, and `street`.

`neighborhood` and `street` MAY be unavailable for an existing CEP. When that
happens, the CEP MUST still be treated as found, and the API MUST return a
successful response with those unavailable fields represented as empty strings.
Unavailable address details MUST NOT be interpreted automatically as a
nonexistent CEP.

All error responses MUST include `error` and `message`. The `error` field MUST
contain a stable, client-readable error identifier. The `message` field MUST
contain a safe human-readable explanation that does not expose internal
implementation details.

## Clarifications

### Session 2026-08-19

- Q: Which HTTP status codes should represent each error outcome? -> A: Invalid CEP = `400`, not found = `404`, provider unavailable/unexpected = `503`, timeout = `504`.
- Q: What minimum response body should API errors use? -> A: Error responses always include `error` and `message`.
- Q: Which HTTP status should a successful lookup return? -> A: Successful lookup always returns HTTP `200`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Look up an existing CEP (Priority: P1)

As an API consumer, I want to submit a Brazilian CEP through `GET /ceps/{cep}`
so that I can receive normalized address information for that CEP.

**Why this priority**: This is the only product capability and delivers the
core value of the project.

**Independent Test**: Submit a valid, existing 8-digit CEP and verify that the
response succeeds and includes the normalized address fields defined by this
specification.

**Acceptance Scenarios**:

1. **Given** an existing CEP with all address fields available, **When** the
   consumer requests `GET /ceps/{cep}`, **Then** the API returns a successful
   response containing `cep`, `state`, `city`, `neighborhood`, and `street`.
2. **Given** an existing CEP where `neighborhood` or `street` is unavailable,
   **When** the consumer requests `GET /ceps/{cep}`, **Then** the API returns a
   successful response containing all required fields, with unavailable address
   fields represented as empty strings.

---

### User Story 2 - Reject an invalid CEP before lookup (Priority: P2)

As an API consumer, I want invalid CEP formats to be rejected clearly so that I
can correct the request without waiting for an external lookup.

**Why this priority**: Invalid input is common and must be handled predictably
without unnecessary dependency on an external service.

**Independent Test**: Submit CEP values that are not exactly 8 numeric digits
and verify that each request returns a client validation error without attempting
an external lookup.

**Acceptance Scenarios**:

1. **Given** a CEP containing letters or symbols, **When** the consumer requests
   `GET /ceps/{cep}`, **Then** the API returns a client validation error.
2. **Given** a CEP with fewer or more than 8 digits, **When** the consumer
   requests `GET /ceps/{cep}`, **Then** the API returns a client validation
   error.

---

### User Story 3 - Handle missing or unavailable CEP data (Priority: P3)

As an API consumer, I want predictable error responses when a CEP does not exist
or when address data cannot be retrieved, so that my application can handle those
outcomes safely.

**Why this priority**: Consumers need stable failure behavior for not-found
lookups and external provider failures.

**Independent Test**: Submit a correctly formatted CEP that does not exist, then
simulate provider communication failures and timeouts, and verify that the API
returns predictable error responses without exposing implementation details.

**Acceptance Scenarios**:

1. **Given** a correctly formatted CEP that does not exist, **When** the
   consumer requests `GET /ceps/{cep}`, **Then** the API returns a not-found
   response.
2. **Given** a correctly formatted CEP and a failure communicating with the
   external CEP data provider, **When** the consumer requests `GET /ceps/{cep}`,
   **Then** the API returns a predictable provider-unavailable error response
   that does not expose internal implementation details.
3. **Given** a correctly formatted CEP and a timeout while retrieving address
   data, **When** the consumer requests `GET /ceps/{cep}`, **Then** the API
   returns a predictable timeout error response that does not expose internal
   implementation details.

---

### Edge Cases

- CEP contains non-numeric characters such as punctuation, spaces, or letters.
- CEP has fewer than 8 digits.
- CEP has more than 8 digits.
- CEP is correctly formatted but does not exist.
- CEP exists but some address fields are unavailable from the data source.
- CEP exists and unavailable address fields are returned by the data source; the
  API must not convert this case into a not-found response.
- External CEP data provider cannot be reached.
- External CEP data provider does not respond in time.
- External CEP data provider returns an unexpected or unusable response.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The API MUST expose `GET /ceps/{cep}` as the only feature endpoint
  for CEP lookup.
- **FR-002**: The API MUST receive the CEP value through the URL path.
- **FR-003**: The API MUST treat a CEP as valid only when it contains exactly 8
  characters and every character is a numeric digit from `0` to `9`.
- **FR-003a**: The API MUST reject formatted CEP values containing punctuation,
  spaces, letters, or any other non-numeric character.
- **FR-004**: The API MUST reject invalid CEP formats with a client validation
  error using HTTP status `400`.
- **FR-005**: The API MUST NOT attempt an external lookup when the CEP format is
  invalid.
- **FR-006**: For a successful lookup, the API MUST return HTTP `200` with
  `cep`, `state`, `city`, `neighborhood`, and `street`.
- **FR-007**: For an existing CEP with unavailable `neighborhood` or `street`
  data, the API MUST still return a successful response with all required fields
  present and unavailable fields represented as empty strings.
- **FR-007a**: The API MUST NOT classify an existing CEP as not found only
  because `neighborhood` or `street` is unavailable.
- **FR-008**: For a correctly formatted CEP that does not exist, the API MUST
  return a not-found response using HTTP status `404`.
- **FR-009**: The endpoint MUST NOT require authentication.
- **FR-010**: Failures communicating with the external CEP data provider MUST
  produce predictable API error responses using HTTP status `503`.
- **FR-011**: External provider timeouts MUST produce predictable API error
  responses using HTTP status `504`.
- **FR-012**: Error responses caused by external provider failures or timeouts
  MUST NOT expose internal implementation details.
- **FR-013**: The feature MUST NOT introduce persistence, caching, user
  management, additional endpoints, or unrelated functionality.
- **FR-014**: Every error response MUST include an `error` field containing a
  stable client-readable error identifier.
- **FR-015**: Every error response MUST include a `message` field containing a
  safe human-readable explanation.

### Response Outcomes

| Outcome | Condition | Expected API behavior |
|---------|-----------|-----------------------|
| Successful lookup | CEP has exactly 8 numeric digits and exists | Return HTTP `200` with `cep`, `state`, `city`, `neighborhood`, and `street` |
| Successful lookup with incomplete address | CEP exists, but `neighborhood` or `street` is unavailable | Return HTTP `200` with unavailable fields as empty strings |
| Client validation error | CEP is not exactly 8 numeric digits | Return HTTP `400` with `error` and `message`, and do not attempt an external lookup |
| Not found | CEP has exactly 8 numeric digits but does not exist | Return HTTP `404` with `error` and `message` |
| Provider unavailable | Address data cannot be retrieved because provider communication fails | Return HTTP `503` with `error` and `message`, without internal details |
| Provider timeout | Address data cannot be retrieved before the allowed waiting time ends | Return HTTP `504` with `error` and `message`, without internal details |
| Unexpected provider response | Provider returns unusable data for the lookup | Return HTTP `503` with `error` and `message`, without internal details |

### Key Entities *(include if feature involves data)*

- **CEP**: A Brazilian postal code supplied by the consumer. It is valid for
  this feature only when it contains exactly 8 characters and all characters are
  numeric digits.
- **Normalized Address**: The address information returned for an existing CEP,
  consisting of `cep`, `state`, `city`, `neighborhood`, and `street`. Fields are
  always present in a successful response; `neighborhood` and `street` may be
  empty strings when unavailable.
- **Lookup Outcome**: The result of a CEP lookup request, categorized as
  successful, invalid input, not found, provider unavailable, timeout, or
  unexpected provider response.
- **Error Response**: The response returned for an unsuccessful lookup outcome,
  always containing `error` and `message`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of requests with a valid, existing CEP return HTTP `200`
  with the required normalized address fields.
- **SC-002**: 100% of requests with invalid CEP formats return a client
  validation error with HTTP `400` without requiring an external lookup.
- **SC-003**: 100% of correctly formatted CEPs that do not exist return a
  not-found response with HTTP `404`.
- **SC-004**: 100% of simulated external provider failures and timeouts return
  predictable API error responses without internal implementation details:
  provider failures and unexpected responses use HTTP `503`; timeouts use HTTP
  `504`.
- **SC-005**: The feature can be validated through automated tests covering
  successful lookup, invalid input, not-found CEP, provider failure, timeout, and
  unavailable address fields.
- **SC-006**: 100% of successful responses include exactly the required address
  fields, and tests verify both complete and incomplete address examples.
- **SC-007**: 100% of error responses include `error` and `message`, and no
  error response exposes internal implementation details.

## Assumptions

- API consumers are systems or developers that already know the CEP they want to
  look up.
- The external CEP data provider is the authoritative source for whether a
  correctly formatted CEP exists.
- Empty strings are used for unavailable `neighborhood` or `street` values when
  the CEP itself exists.
- This feature is intentionally limited to a single unauthenticated lookup
  endpoint and does not include persistence, caching, user accounts, bulk lookup,
  search by address, or additional endpoint behavior.
