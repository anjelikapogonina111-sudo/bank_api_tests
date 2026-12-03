import pytest
from src.main.api.models.repay_credit_request import RepayCreditRequest


@pytest.fixture
def repay_credit(
        api_manager,
        create_credit_user,
        create_credit_request,
        funded_credit_account
):
    credit_response = api_manager.user_steps.credit_account_request(create_credit_user, create_credit_request)

    repay_credit_request = RepayCreditRequest(
        creditId=credit_response.creditId,
        accountId=funded_credit_account.id,
        amount=5000.0
    )
    return repay_credit_request


@pytest.fixture
def invalid_credit_repay(
        api_manager,
        create_credit_user,
        create_credit_request,
        funded_credit_account
):

    credit_response = api_manager.user_steps.credit_account_request(create_credit_user, create_credit_request)

    repay_request = RepayCreditRequest(
        creditId=credit_response.creditId,
        accountId=funded_credit_account.id,
        amount=2500.0
    )
    return repay_request
