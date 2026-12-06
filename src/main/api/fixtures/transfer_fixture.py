import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.fixture
def transfer_account_request(
    api_manager: ApiManager,
    create_user_request: CreateUserRequest,
    funded_account: DepositAccountResponse
) -> TransferAccountRequest:

    receiver_account = api_manager.user_steps.create_account(create_user_request)

    transfer_request = TransferAccountRequest(
        fromAccountId=funded_account.id,
        toAccountId=receiver_account.id,
        amount=3000.0
    )
    return transfer_request
