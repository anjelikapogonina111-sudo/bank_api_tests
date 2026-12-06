import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.credit_request import CreditRequest
import random
from src.main.api.models.deposit_account_response import DepositAccountResponse


@pytest.fixture
def create_credit_request(funded_credit_account: DepositAccountResponse) -> CreditRequest:

    credit_request = RandomModelGenerator.generate(
        CreditRequest,
        accountId=funded_credit_account.id,
        amount=5000.0
    )

    return credit_request
