from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse

from app.brasil_api import (
    BrasilApiClient,
    BrasilApiTimeoutError,
    BrasilApiUnavailableError,
    BrasilApiUnexpectedResponseError,
    CepNotFoundError,
)
from app.models import CepResponse


app = FastAPI()


def get_brasil_api_client() -> BrasilApiClient:
    return BrasilApiClient()


def error_response(status_code: int, error: str, message: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={"error": error, "message": message},
    )


def is_valid_cep(cep: str) -> bool:
    return len(cep) == 8 and cep.isdigit()


@app.get("/ceps/{cep}", response_model=CepResponse)
async def lookup_cep(
    cep: str,
    brasil_api_client: BrasilApiClient = Depends(get_brasil_api_client),
):
    if not is_valid_cep(cep):
        return error_response(400, "invalid_cep", "CEP must contain exactly 8 numeric digits.")

    try:
        return await brasil_api_client.lookup_cep(cep)
    except CepNotFoundError:
        return error_response(404, "cep_not_found", "CEP was not found.")
    except BrasilApiTimeoutError:
        return error_response(504, "provider_timeout", "Address lookup service timed out.")
    except (BrasilApiUnavailableError, BrasilApiUnexpectedResponseError):
        return error_response(502, "provider_error", "Address lookup service is unavailable.")
