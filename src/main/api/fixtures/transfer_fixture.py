import pytest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.fixture
def transfer_account_request(api_manager, create_user_request, funded_account):

    receiver_account = api_manager.user_steps.create_account(create_user_request)

    transfer_request = TransferAccountRequest(
        fromAccountId=funded_account.id,
        toAccountId=receiver_account.id,
        amount=3000.0
    )
    return transfer_request
