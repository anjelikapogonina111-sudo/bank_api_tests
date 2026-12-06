import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.fixture
def deposit_account_request(create_account_response: CreateAccountResponse) -> DepositAccountRequest:
    deposit_request = DepositAccountRequest(accountId=create_account_response.id, amount=9000.0)
    return deposit_request


@pytest.fixture
def deposit_credit_account(api_manager: ApiManager, credit_account_response) -> DepositAccountRequest:
    deposit_account_request = DepositAccountRequest(accountId=credit_account_response.id, amount=5000.0)
    return deposit_account_request