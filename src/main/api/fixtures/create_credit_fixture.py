import pytest
from src.main.api.models.credit_request import CreditRequest


@pytest.fixture
def create_credit_request(funded_credit_account):
    credit_request = CreditRequest(
        accountId=funded_credit_account.id,
        amount=5000.0,
        termMonths=12
    )
    return credit_request
