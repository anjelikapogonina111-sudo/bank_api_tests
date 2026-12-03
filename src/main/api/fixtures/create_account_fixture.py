import pytest



@pytest.fixture
def create_account_response(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)
    return response


@pytest.fixture
def credit_account_response(api_manager, create_credit_user):
    response = api_manager.user_steps.create_account(create_credit_user)
    return response
