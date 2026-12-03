# пополнение счета и возврат id
import pytest



@pytest.fixture
def funded_account(api_manager,
                   create_user_request,
                   create_account_response,
                   deposit_account_request
):
    for _ in range(2):
        api_manager.user_steps.deposit_account(
            create_user_request,
            deposit_account_request
        )

    return create_account_response


@pytest.fixture
def funded_credit_account(
        api_manager,
        create_credit_user,
        deposit_credit_account,
        credit_account_response
):
    for _ in range(3):
        api_manager.user_steps.deposit_account(
            create_credit_user,
            deposit_credit_account
        )

    return credit_account_response
