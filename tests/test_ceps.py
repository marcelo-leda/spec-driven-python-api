import pytest
from fastapi.testclient import TestClient

from app.brasil_api import (
    BrasilApiTimeoutError,
    BrasilApiUnavailableError,
    BrasilApiUnexpectedResponseError,
    CepNotFoundError,
)
from app.main import app, get_brasil_api_client


class FakeBrasilApiClient:
    def __init__(self, response=None, error=None):
        self.response = response
        self.error = error
        self.calls = []

    async def lookup_cep(self, cep: str):
        self.calls.append(cep)
        if self.error is not None:
            raise self.error
        return self.response


def override_brasil_api(fake_client: FakeBrasilApiClient) -> None:
    app.dependency_overrides[get_brasil_api_client] = lambda: fake_client


def clear_overrides() -> None:
    app.dependency_overrides.clear()


def test_lookup_existing_cep_returns_public_address_without_auth_headers():
    fake_client = FakeBrasilApiClient(
        response={
            "cep": "01001000",
            "state": "SP",
            "city": "Sao Paulo",
            "neighborhood": "Se",
            "street": "Praca da Se",
            "service": "brasilapi",
        }
    )
    override_brasil_api(fake_client)

    try:
        response = TestClient(app).get("/ceps/01001000")
    finally:
        clear_overrides()

    assert response.status_code == 200
    assert response.json() == {
        "cep": "01001000",
        "state": "SP",
        "city": "Sao Paulo",
        "neighborhood": "Se",
        "street": "Praca da Se",
    }
    assert "service" not in response.json()
    assert fake_client.calls == ["01001000"]


def test_lookup_existing_cep_returns_empty_strings_for_unavailable_address_fields():
    fake_client = FakeBrasilApiClient(
        response={
            "cep": "69999999",
            "state": "AC",
            "city": "Example City",
            "neighborhood": "",
            "street": "",
        }
    )
    override_brasil_api(fake_client)

    try:
        response = TestClient(app).get("/ceps/69999999")
    finally:
        clear_overrides()

    assert response.status_code == 200
    assert response.json() == {
        "cep": "69999999",
        "state": "AC",
        "city": "Example City",
        "neighborhood": "",
        "street": "",
    }
    assert fake_client.calls == ["69999999"]


@pytest.mark.parametrize(
    "cep",
    ["abc12345", "01001-000", "01001 000", "1234567", "123456789"],
)
def test_invalid_cep_returns_400_without_calling_provider(cep):
    fake_client = FakeBrasilApiClient(
        response={
            "cep": "01001000",
            "state": "SP",
            "city": "Sao Paulo",
            "neighborhood": "Se",
            "street": "Praca da Se",
        }
    )
    override_brasil_api(fake_client)

    try:
        response = TestClient(app).get(f"/ceps/{cep}")
    finally:
        clear_overrides()

    assert response.status_code == 400
    assert response.json() == {
        "error": "invalid_cep",
        "message": "CEP must contain exactly 8 numeric digits.",
    }
    assert "Traceback" not in response.text
    assert "BrasilAPI" not in response.text
    assert fake_client.calls == []


def test_nonexistent_cep_returns_404_with_safe_error_body():
    fake_client = FakeBrasilApiClient(error=CepNotFoundError())
    override_brasil_api(fake_client)

    try:
        response = TestClient(app).get("/ceps/99999999")
    finally:
        clear_overrides()

    assert response.status_code == 404
    assert response.json() == {
        "error": "cep_not_found",
        "message": "CEP was not found.",
    }
    assert "Traceback" not in response.text
    assert "CepNotFoundError" not in response.text
    assert fake_client.calls == ["99999999"]


@pytest.mark.parametrize(
    ("provider_error", "expected_status", "expected_body"),
    [
        (
            BrasilApiUnavailableError(),
            502,
            {
                "error": "provider_error",
                "message": "Address lookup service is unavailable.",
            },
        ),
        (
            BrasilApiUnexpectedResponseError(),
            502,
            {
                "error": "provider_error",
                "message": "Address lookup service is unavailable.",
            },
        ),
        (
            BrasilApiTimeoutError(),
            504,
            {
                "error": "provider_timeout",
                "message": "Address lookup service timed out.",
            },
        ),
    ],
)
def test_provider_failures_return_safe_error_bodies(
    provider_error, expected_status, expected_body
):
    fake_client = FakeBrasilApiClient(error=provider_error)
    override_brasil_api(fake_client)

    try:
        response = TestClient(app).get("/ceps/01001000")
    finally:
        clear_overrides()

    assert response.status_code == expected_status
    assert response.json() == expected_body
    assert "Traceback" not in response.text
    assert provider_error.__class__.__name__ not in response.text
    assert "brasilapi.com.br" not in response.text
    assert fake_client.calls == ["01001000"]
