import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.credit_request import CreditRequest


@pytest.fixture
def repay_credit(
        api_manager: ApiManager,
        create_credit_user: CreateCreditUserRequest,
        create_credit_request: CreditRequest,
        funded_credit_account: DepositAccountResponse
) -> RepayCreditRequest:
    credit_response = api_manager.user_steps.credit_account_request(create_credit_user, create_credit_request)

    repay_credit_request = RepayCreditRequest(
        creditId=credit_response.creditId,
        accountId=funded_credit_account.id,
        amount=5000.0
    )
    return repay_credit_request


@pytest.fixture
def invalid_credit_repay(
        api_manager: ApiManager,
        create_credit_user: CreateCreditUserRequest,
        create_credit_request: CreditRequest,
        funded_credit_account: DepositAccountResponse
) -> RepayCreditRequest:

    credit_response = api_manager.user_steps.credit_account_request(create_credit_user, create_credit_request)

    repay_request = RepayCreditRequest(
        creditId=credit_response.creditId,
        accountId=funded_credit_account.id,
        amount=2500.0
    )
    return repay_request
