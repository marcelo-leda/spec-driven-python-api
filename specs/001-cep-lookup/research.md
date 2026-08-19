# Research: CEP Lookup

## Decision: Use Python 3.12 or higher with FastAPI

**Rationale**: The project already uses Python 3.12 and FastAPI. Keeping this
stack supports the educational goal and avoids introducing another framework.

**Alternatives considered**: A different Python web framework was rejected
because it would not match the existing project setup or README.

## Decision: Use HTTPX for async outbound HTTP calls

**Rationale**: HTTPX supports asynchronous requests and explicit timeouts, which
match the requirement to call BrasilAPI asynchronously with a 5 second timeout.

**Alternatives considered**: Synchronous HTTP calls were rejected because the
planning input requires async calls. A generic HTTP abstraction was rejected
because it would add unnecessary complexity.

## Decision: Use BrasilAPI CEP v1 endpoint

**Rationale**: The endpoint `https://brasilapi.com.br/api/cep/v1/{cep}` returns
CEP address data and does not require geolocation, matching the requested scope.

**Alternatives considered**: Other BrasilAPI endpoints or providers were
rejected because the user explicitly selected BrasilAPI CEP v1 and geolocation
is not required.

## Decision: Validate CEP format before calling BrasilAPI

**Rationale**: The specification requires invalid CEPs to return HTTP `400` and
must not attempt an external lookup. Local validation is simpler, faster, and
easier to test.

**Alternatives considered**: Sending all inputs to the provider was rejected
because it violates the specification and creates unnecessary external traffic.

## Decision: Map provider/network failures to HTTP 502 and timeouts to HTTP 504

**Rationale**: The current planning input defines HTTP `502` for external
provider/network failure and HTTP `504` for external provider timeout. This
keeps provider errors distinct from client validation and not-found outcomes.

**Alternatives considered**: HTTP `503` for provider failures was previously
clarified, but the latest planning instruction explicitly asks to preserve
HTTP `502` for provider/network failure.

## Decision: Do not implement retries

**Rationale**: Retries are explicitly out of scope and would add behavior that
requires additional failure-mode decisions and tests.

**Alternatives considered**: Automatic retries were rejected as unnecessary for
the small educational scope.

## Decision: Use FastAPI dependency injection only for provider replacement

**Rationale**: Tests must verify public API behavior without live BrasilAPI
calls. A small dependency function for the BrasilAPI client keeps tests isolated
without introducing generic interfaces or factories.

**Alternatives considered**: Global monkeypatching and a generic provider
interface were rejected. Monkeypatching is less explicit for beginners, while a
generic interface is unnecessary for one provider.

## Decision: Keep one test module

**Rationale**: The project has one endpoint and one behavior surface. A single
`tests/test_ceps.py` file keeps the test suite easy for beginners to follow.

**Alternatives considered**: Separate unit/contract/integration directories were
rejected because they would add ceremony without improving the educational
value for this single feature.
