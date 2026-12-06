import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def create_account_response(api_manager: ApiManager, create_user_request: CreateUserRequest) -> CreateAccountResponse:
    response = api_manager.user_steps.create_account(create_user_request)
    return response


@pytest.fixture
def credit_account_response(api_manager: ApiManager, create_credit_user: CreateCreditUserRequest) -> CreateAccountResponse:
    response = api_manager.user_steps.create_account(create_credit_user)
    return response
