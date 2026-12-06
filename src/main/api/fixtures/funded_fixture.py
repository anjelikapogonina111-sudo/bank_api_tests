# пополнение счета и возврат id
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse


@pytest.fixture
def funded_account(api_manager: ApiManager,
                   create_user_request: CreateUserRequest,
                   deposit_account_request: DepositAccountRequest
) -> DepositAccountResponse:
    for _ in range(2):
        deposit_response = api_manager.user_steps.deposit_account(
            create_user_request,
            deposit_account_request
        )

    return deposit_response


@pytest.fixture
def funded_credit_account(
        api_manager: ApiManager,
        create_credit_user: CreateCreditUserRequest,
        deposit_credit_account: DepositAccountRequest,
) -> DepositAccountResponse:
    for _ in range(3):
        deposit_response = api_manager.user_steps.deposit_account(
            create_credit_user,
            deposit_credit_account
        )

    return deposit_response
