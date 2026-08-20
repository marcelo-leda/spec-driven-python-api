import httpx

from app.models import CepResponse


BRASIL_API_CEP_URL = "https://brasilapi.com.br/api/cep/v1/{cep}"
BRASIL_API_TIMEOUT_SECONDS = 5.0


class CepNotFoundError(Exception):
    pass


class BrasilApiUnavailableError(Exception):
    pass


class BrasilApiTimeoutError(Exception):
    pass


class BrasilApiUnexpectedResponseError(Exception):
    pass


class BrasilApiClient:
    async def lookup_cep(self, cep: str) -> CepResponse:
        try:
            async with httpx.AsyncClient(timeout=BRASIL_API_TIMEOUT_SECONDS) as client:
                response = await client.get(BRASIL_API_CEP_URL.format(cep=cep))
        except httpx.TimeoutException as exc:
            raise BrasilApiTimeoutError from exc
        except httpx.RequestError as exc:
            raise BrasilApiUnavailableError from exc

        if response.status_code == 404:
            raise CepNotFoundError

        if response.status_code >= 400:
            raise BrasilApiUnavailableError

        try:
            data = response.json()
            return CepResponse(
                cep=str(data["cep"]),
                state=str(data["state"]),
                city=str(data["city"]),
                neighborhood=str(data.get("neighborhood") or ""),
                street=str(data.get("street") or ""),
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise BrasilApiUnexpectedResponseError from exc
