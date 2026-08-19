# Data Model: CEP Lookup

## CEP

Represents the Brazilian postal code supplied in the request path.

Fields:

- `cep`: string

Validation rules:

- Must contain exactly 8 characters.
- Every character must be a numeric digit from `0` to `9`.
- Values containing punctuation, spaces, letters, or any other non-numeric
  character are invalid.
- Invalid values must be rejected before any external provider request.

Relationships:

- Used to request address data from the external CEP provider.
- Maps to either a successful `NormalizedAddress` or an `ErrorResponse`.

## NormalizedAddress

Represents the public successful response returned by the API.

Fields:

- `cep`: string, the normalized 8-digit CEP.
- `state`: string, Brazilian state abbreviation such as `SP`.
- `city`: string, city name.
- `neighborhood`: string, neighborhood name or an empty string when unavailable.
- `street`: string, street name or an empty string when unavailable.

Validation rules:

- All five fields must be present in every HTTP `200` response.
- The public response must not include provider-specific fields such as
  `service`.
- Missing `neighborhood` or `street` data does not mean the CEP is nonexistent.
  These fields must be represented as empty strings when unavailable.

Relationships:

- Produced from a successful BrasilAPI CEP v1 response.

## ErrorResponse

Represents the public error response returned by the API.

Fields:

- `error`: string, stable client-readable error identifier.
- `message`: string, safe human-readable explanation.

Validation rules:

- Every non-success response must include both fields.
- The response must not expose internal implementation details, exception class
  names, stack traces, private URLs, or raw provider payloads.

Expected outcomes:

- Invalid CEP format: HTTP `400`.
- Correctly formatted but nonexistent CEP: HTTP `404`.
- Provider/network failure: HTTP `502`.
- Provider timeout: HTTP `504`.
- Unexpected provider response: HTTP `502`.

## BrasilAPI Provider Payload

Represents the external data shape consumed by the application. This is not part
of the public API response.

Relevant fields:

- `cep`
- `state`
- `city`
- `neighborhood`
- `street`

Ignored fields:

- Any provider-specific fields not listed in `NormalizedAddress`, including
  `service`.

Validation rules:

- Provider data must be translated to `NormalizedAddress` before being returned
  to consumers.
- Unexpected or unusable provider data must be translated to HTTP `502` with an
  `ErrorResponse`.
