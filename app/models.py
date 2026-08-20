from pydantic import BaseModel, ConfigDict


class CepResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    cep: str
    state: str
    city: str
    neighborhood: str = ""
    street: str = ""
