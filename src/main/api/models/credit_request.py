from typing import Annotated
from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel


class CreditRequest(BaseModel):
    accountId : int
    amount : float
    termMonths: Annotated[int, CreationRule(regex=r'^[1-9]|1[0-2]$')]
